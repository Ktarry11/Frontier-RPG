"""The dungeon finder: a dungeon you've already cleared, with somebody in every place that your party's missing.

Kyle, 25 Dec 2026: "Kind of like a dungeon finder for Dungeons you've already done. You register you and your party and then the dungeon
finder will match up with whoever is missing and slot you into a dungeon you've cleared before. For when players are feeling lazy."
And, the same evening: friends first, then strangers; the normal loot and nothing extra.

WHERE. In the Dungeon Atlas (J), on the page of any dungeon that's been cleared, on Normal, Heroic or Mythic, whichever tab you're on. Never a
hidden place or a raid: those you walk to. And at the top of the Atlas, "Random Dungeon", "Random Heroic" and "Random Mythic" (Kyle: "Random
dungeon finder too. Random heroic and mythic too"): one of the places you've cleared on that difficulty and could go to now (`any_of`).

WHO. A full party is a tank, a healer and three who hit things. Whatever's missing is filled in this order:
  1. somebody on your own bench who does that job
  2. a friend at home who does it (you've been out together, they aren't on a break, and they'll follow you at your level), closest first
  3. a stranger (data/npcs/finder_strangers.json): in their own gear, for the one run, and nobody's recruit
A friend counts it as an outing like any other. A stranger's gear can't be touched.

THERE AND BACK. You're put down inside the dungeon's front door, and when you walk out again you're back where you were standing when you
asked. The friends and the strangers go home then. Hearthing out ends it too.

The run in progress is TravelManager.finder: {"run", "diff", "back": [zone, x, y], "friends": [ids], "from_bench": [ids]}, saved with the game.
"""
import json
import random
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "npcs" / "finder_strangers.json"
DIFFS = ("normal", "heroic", "mythic")
PARTY = ("tank", "healer", "dps", "dps", "dps")
_STRANGERS = None


def _tm():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def strangers():
    global _STRANGERS
    if _STRANGERS is None:
        _STRANGERS = {s["id"]: s for s in json.loads(PATH.read_text(encoding="utf-8"))["strangers"]}
    return _STRANGERS


def state(tm=None):
    return getattr(tm or _tm(), "finder", None)


# ------------------------------------------------------------------------------------------------ which dungeons
def cleared(d, diff):
    """Whether this Atlas entry has been cleared on this difficulty: every boss of it, by anybody on the account."""
    from world import atlas
    rec, bosses = atlas.record(), atlas.bosses_for(d, diff)
    return bool(bosses) and all(rec.has_killed(b, diff) for b in bosses)


def door(d):
    """(zone, x, y) just inside the dungeon's front door: the way in from somewhere that isn't a dungeon."""
    from world.atlas import _links
    from world.zone_classification import is_dungeon
    parts = [d["run"]] + [p for p in d.get("parts") or () if p != d["run"]]
    for part in parts:
        for zone, table in _links().items():
            if is_dungeon(zone):
                continue
            for to in table.values():
                if to[0] == part:
                    return tuple(to[:3])
    return None


def offered(d, diff):
    """Whether the finder has anything to say about this page at all."""
    return d.get("kind") != "raid" and not d.get("hidden") and diff in DIFFS and cleared(d, diff) and door(d) is not None


def why_not(d, diff, sm):
    """None when you can go now, else a line saying why you can't."""
    from world import challenges
    if any("most" in c or c["id"] == "kin" for c in challenges.active()):
        return "Your challenge says who can come with you, so the finder can't fill your party."
    from world.zone_classification import is_dungeon
    zm, hero = sm._live_zone_manager(), sm.player
    if state():
        return "You're already on a run from the finder."
    here = getattr(zm.current_zone, "name", "") if zm is not None else ""
    if zm is None or is_dungeon(here) or here in zm.cave_names:
        return "You'll have to come out into the open first."
    try:
        from coop.group import get_groups
        if get_groups().mates():
            return "You're in a group with other players. The finder's for when you're on your own."
    except Exception:                                               # noqa: BLE001 - no co-op running
        pass
    need = 60 if diff != "normal" else d["levels"][0]
    if hero.level < need:
        return f"You need to be level {need} for this one."
    from world.zone_gates import min_prestige, needs_raid
    shut = next((r for r in (needs_raid(z) for z in [d["run"], *d["parts"]]) if r), None)
    if shut:
        return "This one opens once you've beaten {} on {}.".format(*shut)
    times = max((min_prestige(z) for z in [d["run"], *d["parts"]]), default=0)
    if int(getattr(hero, "prestige_level", 0) or 0) < times:
        return f"This one opens at prestige {times}."
    if diff == "heroic":
        from world import heroic
        if heroic.locked_today(door(d)[0], heroic.market_clock(sm.get_party())):
            return "You've already done this one on heroic today."
    if diff == "mythic":
        from world import heroic, mythic
        no = mythic.why_not(d["run"], heroic.market_clock(sm.get_party()))
        if no:
            return no
    if not any(m.is_alive() for m in sm.get_party().members):
        return "Everybody's dead."
    return None


def any_of(diff, sm, rng=None, but=None):
    """(a dungeon, None) for one of the ones you've cleared on this difficulty, or (None, why there isn't one). On Normal it's one that's
    near your level, when there are any. `but`: the run that you've just been offered."""
    from world.atlas import catalogue
    rng = rng or random
    known = [d for d in catalogue() if offered(d, diff)]
    if not known:
        what = {"normal": "a dungeon", "heroic": "a heroic dungeon", "mythic": "a mythic dungeon"}[diff]
        return None, f"You haven't cleared {what} yet. The finder only goes to places that you've cleared."
    able, no = [], None
    for d in known:
        w = why_not(d, diff, sm)
        if w is None:
            able.append(d)
        else:
            no = w
    if not able:
        return None, no if len(known) == 1 or "today" not in no else f"You've done every {diff} that you've cleared today."
    able = [d for d in able if d["run"] != but] or able
    if diff == "normal":
        lv = sm.player.level
        able = [d for d in able if d["levels"][1] >= min(lv, 60) - 8] or able
    return rng.choice(able), None


# ------------------------------------------------------------------------------------------------ who's coming
def missing(party):
    """The places nobody in the party fills, tank first."""
    from combat.party_role import role_of
    left = list(PARTY)
    for m in party.members:
        r = role_of(m)
        if r in left:
            left.remove(r)
        elif left:
            left.remove("dps" if "dps" in left else left[-1])
    return left[:max(0, len(PARTY) - len(party.members))]


def _role_of_spec(spec, theme=None):
    from world.spec_gear_needs import SPEC_GEAR
    if theme in ("tank", "healer"):
        return theme
    first = (SPEC_GEAR.get(spec) or (0, 0, "dps"))[2].split("/")[0]
    return first if first in ("tank", "healer") else "dps"


def _friends(party, level):
    """Friends at home who could come, closest first: (recruit, role)."""
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import get_recruit_manager
    bm, rm, out = get_bond_manager(), get_recruit_manager(), []
    with_you = {getattr(m, "recruit_id", None) for m in party.members + party.bench}
    for rid, r in rm.recruits.items():
        b = bm.get(rid)
        if b is None or not b.stints or rid in with_you or rm.is_recruited(rid) or rid == "asher" or b.angry or getattr(b, "invite", None):
            continue
        if not bm.can_hire(rid)[0] or not r.is_available() or rm.block_reason(r, level):
            continue
        out.append((b.stage, r, _role_of_spec(r.spec, r.gear_theme)))
    return out


def pick(party, rng=None, but=()):
    """Who the finder's found: [{"kind": "bench"|"friend"|"stranger", "who", "name", "role", "about"}], one for every place that's missing.
    `but`: strangers and friends you've already said no to, who won't be asked again unless there's nobody else."""
    from combat.party_role import role_of
    from world.bond_manager import STAGES, STAGE_NAMES
    rng = rng or random.Random()
    level, out, used = party.player.level, [], set(but)
    bench = [m for m in party.bench if m.is_alive()]
    friends = _friends(party, level)
    for role in missing(party):
        m = next((m for m in bench if role_of(m) == role), None)
        if m is not None:
            bench.remove(m)
            out.append({"kind": "bench", "who": m, "name": m.name, "role": role, "about": f"Level {m.level} {m.char_class}, off your bench"})
            continue
        able = [f for f in friends if f[2] == role and f[1].recruit_id not in used]
        if able:
            top = max(f[0] for f in able)
            stage, r, _role = rng.choice([f for f in able if f[0] == top])
            used.add(r.recruit_id)
            out.append({"kind": "friend", "who": r, "name": r.name, "role": role, "about": f"{r.char_class}, {STAGE_NAMES[STAGES[stage]]}"})
            continue
        pool = [s for s in strangers().values() if s["role"] == role]
        s = rng.choice([s for s in pool if s["id"] not in used] or [s for s in pool if s["id"] not in {o["who"]["id"] for o in out if o["kind"] == "stranger"}])
        used.add(s["id"])
        out.append({"kind": "stranger", "who": s, "name": s["name"], "role": role, "about": f"{s['race'].capitalize()} {s['class'].lower() if s['class'].islower() else s['class']}, a stranger"})
    return out


def stranger_character(s, level):
    """The stranger, as somebody who can stand in a party: their class and spec, trained, in gear that's right for the level."""
    from world.recruit_manager import RecruitNPC
    npc = RecruitNPC({"recruit_id": "finder_" + s["id"], "name": s["name"], "char_class": s["class"], "spec": s["spec"], "level": level,
                      "gear_theme": s["role"] if s["role"] in ("tank", "healer") else _theme(s["spec"]), "gender": s["gender"],
                      "row": "front" if s["role"] == "tank" or _theme(s["spec"]) == "melee_dps" and s["role"] == "dps" else "back"})
    c = npc.build_character()
    c.recruit_id = None
    c.finder_guest = s["id"]
    c.party_role = s["role"]
    return c


def _fresh(c):
    """Nobody turns up already hurt."""
    c.current_health = c.health
    if getattr(c, "mana", 0):
        c.current_mana = c.mana


def _theme(spec):
    from world.spec_gear_needs import SPEC_GEAR
    return "ranged_dps" if "ranged" in (SPEC_GEAR.get(spec) or (0, 0, ""))[2] else "melee_dps"


# ------------------------------------------------------------------------------------------------ there
def go(sm, d, diff, found):
    """Everybody in, and through the door. -> (ok, line)."""
    no = why_not(d, diff, sm)
    if no:
        return False, no
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import get_recruit_manager
    zm, party, tm = sm._live_zone_manager(), sm.get_party(), _tm()
    to = door(d)
    if diff == "mythic":
        from world import heroic, mythic
        ok, msg = mythic.start(d["run"], heroic.market_clock(party), tm)
        if not ok:
            return False, msg
    elif diff == "heroic":
        from world import heroic
        only = heroic.heroic_only(to[0])
        ok, msg = (heroic.walk_in_heroic_only if only else heroic.start)(to[0], heroic.market_clock(party), tm)
        if not ok:
            return False, msg
    else:
        from world import heroic, timewalking
        heroic.leave(tm)
        timewalking.leave(party, tm)
    rm, bm, came, bench = get_recruit_manager(), get_bond_manager(), [], []
    for f in found:
        if party.is_full():
            break
        if f["kind"] == "bench":
            if party.activate_member(f["who"]):
                bench.append(f["who"].recruit_id)
        elif f["kind"] == "friend":
            c = rm.build_or_restore(f["who"], party.player.level)
            if c is not None and party.add_member(c):
                rm.mark_recruited(f["who"].recruit_id)
                bm.on_joined(f["who"].recruit_id)
                came.append(f["who"].recruit_id)
                _fresh(c)
        else:
            c = stranger_character(f["who"], party.player.level)
            _fresh(c)
            party.add_member(c)
    here = zm.current_zone
    tm.finder = {"run": d["run"], "diff": diff, "back": [here.name, int(zm.player_x), int(zm.player_y)], "friends": came, "from_bench": bench}
    zm.transition_to_zone(to[0], to[1], to[2], via_portal=False)
    said = [(f["name"], f["who"]["hello"]) for f in found if f["kind"] == "stranger"]
    if said:
        name, words = random.choice(said)
        return True, f"{name}: \"{words}\""
    return True, f"The finder puts you down inside {d['run']}."


# ------------------------------------------------------------------------------------------------ and back
def way_out(from_zone, to_zone, via_portal):
    """Called before every zone change: (zone, x, y) to go to instead when this is the walk out of a finder's run, else None."""
    from world.zone_classification import is_dungeon
    st = state()
    if not st or not via_portal or not is_dungeon(from_zone or "") or is_dungeon(to_zone or ""):
        return None
    from world.hidden_zones import registry
    if to_zone in registry():
        return None                                     # a hidden place found inside: the run waits for you
    return tuple(st["back"])


def on_zone_change(to_zone, party):
    """Called after every zone change: out of the dungeons, however that happened, the run's over and everybody goes home."""
    from world.hidden_zones import registry
    from world.zone_classification import is_dungeon
    if state() and party is not None and not is_dungeon(to_zone or "") and to_zone not in registry():
        finish(party)


def finish(party):
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import get_recruit_manager
    tm = _tm()
    st, tm.finder = state(tm), None
    if not st:
        return
    rm, bm, byes = get_recruit_manager(), get_bond_manager(), []
    for m in list(party.members) + list(party.bench):
        rid, guest = getattr(m, "recruit_id", None), getattr(m, "finder_guest", None)
        if guest:
            party.remove_member(m)
            byes.append((m.name, strangers().get(guest, {}).get("bye")))
        elif rid in st.get("friends", []):
            b = bm.get(rid)
            if b is not None and b.in_party:            # home, with no hard feelings, and no break to wait out
                b.in_party, b.last_with_you = False, bm.deeds
            rm.dismiss(m)
            party.remove_member(m)
    for m in list(party.members):
        if getattr(m, "recruit_id", None) in st.get("from_bench", []) and m is not party.player:
            party.bench_member(m)
    byes = [b for b in byes if b[1]]
    if byes:
        _say(*random.choice(byes))


def on_fight(party, won, boss):
    """A stranger has something to say about the last boss going down, or about everybody dying."""
    st = state()
    if not st:
        return
    from world import atlas
    who = [m for m in party.members if getattr(m, "finder_guest", None)]
    if not who:
        return
    if won:
        d = next((x for x in atlas.catalogue() if x["run"] == st["run"]), None)
        if not d or boss != atlas.bosses_for(d, st["diff"])[-1]:
            return
    m = random.choice(who)
    line = strangers().get(m.finder_guest, {}).get("won" if won else "wipe")
    if line:
        _say(m.name, line)


def _say(name, line):
    """Up on the screen, for long enough to read."""
    try:
        from world.bond_manager import get_bond_manager
        get_bond_manager()._toast(f"{name}: \"{line}\"")
    except Exception:                                               # noqa: BLE001
        pass
