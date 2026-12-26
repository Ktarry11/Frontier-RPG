"""The Prestige constellation: who's got which stars, what they cost, how deep you may go, and what they do.

The sky itself is data/prestige/constellation.json (tools/build_constellation.py, from tools/stars/). Kyle, 25 Dec 2026: "very PoE like..so
absolutely monstrous in size. For you and recruits. Everyone will start different zones."

A CHARACTER HAS   char.stars (a list of ids, the class's first star always in it for free) and char.star_picks ({id: which half of a choice}).
POINTS            5 a prestige, and a few more from big clears (`cleared_points`); a companion needs one prestige of their own first.
HOW DEEP          a star's gate is what you have to have cleared (GATES). Nothing's hidden: you can look at all of it from the first day.
WHAT THEY DO      the same pool that talents and runes feed (Character.get_talent_effects), procs hung on the character like a talent's
                  (`sync_procs`), and combat/laws.py for the rules that a number can't say.
TAKING ONE BACK   a gold a point, as long as nothing else hangs on it. All of it's free once after every prestige.
"""
import heapq
import json
from functools import lru_cache
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "prestige" / "constellation.json"
POINTS_A_PRESTIGE = 5
PROC_PREFIX = "star_proc_"
REFUND_COPPER = 10000
#: gate -> (what opens it, the short name)
GATES = {1: ("Clear a heroic dungeon", "Heroic"), 2: ("Clear a mythic dungeon", "Mythic"), 3: ("Clear a tier one raid", "Tier 1"),
         4: ("Clear the Fallen Bluffs", "Tier 1.5"), 5: ("Clear a tier two raid", "Tier 2"), 6: ("Clear a tier three raid", "Tier 3")}
TIER_ONE = ("gallery_zero", "sunless_call", "underforge")


@lru_cache(maxsize=1)
def sky():
    """{"stars": {id: star}, "near": {id: [ids]}, ...} from the file."""
    d = json.loads(PATH.read_text(encoding="utf-8"))
    near = {}
    for a, b in d["lines"]:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    return {"stars": {s["id"]: s for s in d["stars"]}, "near": near, "lines": d["lines"], "ring": d["ring"], "corridors": d["corridors"], "districts": d["districts"]}


def star(sid):
    return sky()["stars"].get(sid)


def home(character):
    """The star that a class begins on."""
    return f"{str(character.char_class).lower().replace(' ', '_')}.start"


def owned(character):
    s = getattr(character, "stars", None)
    if not isinstance(s, list):
        s = []
        character.stars = s
    return s


def picks(character):
    p = getattr(character, "star_picks", None)
    if not isinstance(p, dict):
        p = {}
        character.star_picks = p
    return p


# ------------------------------------------------------------------------------------------------ how deep, and how many
def _record():
    from world import atlas
    return atlas.record()


def _runs_done(diff):
    """How many different dungeons have had their last boss beaten on this difficulty."""
    from world import atlas, mythic
    rec, n = _record(), 0
    for d in atlas.catalogue():
        if d.get("kind") == "raid" or d.get("hidden"):
            continue
        if diff == "mythic":
            last = (d.get("mythic") or [None])[-1]
        else:
            last = mythic.final_boss(d["run"]) if d.get("mythic") else (atlas.bosses_for(d, "heroic") or [None])[-1]
        if last and rec.has_killed(last, diff):
            n += 1
    return n


def _raids_done():
    from world import raid
    rec = _record()
    return {r for r in raid.raids() if rec.has_killed(raid.final_boss(r), "normal")}


_CLEARS = {"at": None, "got": None}


def clears():
    """{"heroic": n, "mythic": n, "raids": {ids}}, worked out again only when a boss has been beaten since."""
    rec = _record()
    at = (id(rec), sum(len(v) for v in rec.killed.values()))
    if _CLEARS["at"] != at:
        _CLEARS["at"], _CLEARS["got"] = at, {"heroic": _runs_done("heroic"), "mythic": _runs_done("mythic"), "raids": _raids_done()}
    return _CLEARS["got"]


#: the testing menu's "Open the whole sky" (world/testing.py): not saved
OPEN_TO = 0


def depth():
    """The deepest gate that's open to everybody in this game."""
    c = clears()
    g = 0
    if c["heroic"]:
        g = 1
    if c["mythic"]:
        g = 2
    if c["raids"] & set(TIER_ONE):
        g = max(g, 3)
    if "fallen_bluff" in c["raids"]:
        g = 4
    return max(g, OPEN_TO)


def cleared_points():
    """The few more that big clears give: [(what for, points)]."""
    c, out = clears(), []
    if c["heroic"]:
        out.append(("Your first heroic", 1))
    if c["heroic"] >= 20:
        out.append((f"{c['heroic'] // 20 * 20} different heroics", c["heroic"] // 20))
    if c["mythic"]:
        out.append(("Your first mythic", 1))
    if c["mythic"] >= 20:
        out.append((f"{c['mythic'] // 20 * 20} different mythics", c["mythic"] // 20))
    from world import raid
    for r in raid.raids():
        if r in c["raids"]:
            out.append((raid.get(r)["name"], 5 if r == "fallen_bluff" else 3))
    return out


def is_open(character):
    """Whether this one may have stars at all: Atlas has taught you, and a companion's been through a prestige of their own."""
    from world import prestige
    if getattr(character, "recruit_id", None):
        return getattr(character, "prestige_level", 0) > 0
    return prestige.taught()


def points(character):
    """Everything they've ever earned."""
    if not is_open(character):
        return 0
    return POINTS_A_PRESTIGE * int(getattr(character, "prestige_level", 0) or 0) + sum(n for _w, n in cleared_points())


def spent(character):
    st = sky()["stars"]
    return sum(st[s]["cost"] for s in owned(character) if s in st)


def left(character):
    return points(character) - spent(character)


# ------------------------------------------------------------------------------------------------ taking them
def why_not(character, sid, gate=None):
    s = star(sid)
    if s is None:
        return "There's no star there."
    if not is_open(character):
        if getattr(character, "recruit_id", None):
            return f"{character.name} hasn't prestiged yet."
        return "Nobody's taught you how yet."
    if s["gate"] > (depth() if gate is None else gate):
        return GATES[s["gate"]][0] + " to reach this far."
    return None


def path(character, sid):
    """The cheapest way from what they've got to this star: ([ids in order], points), or (None, 0) when there isn't one."""
    st, near, deep = sky()["stars"], sky()["near"], depth()
    have = set(owned(character)) | {home(character)}
    if sid in have:
        return [], 0
    if sid not in st or st[sid]["gate"] > deep:
        return None, 0
    dist, back, heap = {h: 0 for h in have}, {}, [(0, h) for h in have]
    heapq.heapify(heap)
    while heap:
        d, at = heapq.heappop(heap)
        if d > dist.get(at, 1 << 30):
            continue
        if at == sid:
            break
        for b in near.get(at, ()):
            if st[b]["gate"] > deep:
                continue
            nd = d + (0 if b in have else st[b]["cost"])
            if nd < dist.get(b, 1 << 30):
                dist[b], back[b] = nd, at
                heapq.heappush(heap, (nd, b))
    if sid not in dist:
        return None, 0
    way, at = [], sid
    while at not in have:
        way.append(at)
        at = back[at]
    return way[::-1], dist[sid]


def take(character, sid, pick=None):
    """Buy the way to a star and the star. -> (ok, line)."""
    no = why_not(character, sid)
    if no:
        return False, no
    if sid in owned(character) or star(sid).get("start"):
        return False, f"{character.name} has that one."
    way, cost = path(character, sid)
    if way is None:
        return False, "You can't get there from here yet."
    if cost > left(character):
        return False, f"That's {cost} points away, and there {'is' if left(character) == 1 else 'are'} {left(character)} to spend."
    owned(character).extend(way)
    for s in way:
        if star(s).get("options"):
            picks(character)[s] = pick if s == sid and pick is not None else picks(character).get(s, 0)
    refresh(character)
    return True, f"{star(sid)['name']}." if len(way) == 1 else f"{star(sid)['name']}, and the {len(way) - 1} on the way."


def choose(character, sid, pick):
    """The other half of a choice that's already been made: free, whenever you like, out of a fight."""
    if sid not in owned(character) or not star(sid).get("options"):
        return False
    picks(character)[sid] = int(pick)
    refresh(character)
    return True


def hangs_on(character, sid):
    """The stars that would be cut off if this one went."""
    have = set(owned(character)) - {sid}
    near, seen, todo = sky()["near"], {home(character)}, [home(character)]
    while todo:
        for b in near.get(todo.pop(), ()):
            if b in have and b not in seen:
                seen.add(b)
                todo.append(b)
    return have - seen


def give_back(character, sid, payer=None):
    """-> (ok, line). A gold a point, from the player's purse."""
    if sid not in owned(character):
        return False, "That one isn't yours."
    cut = hangs_on(character, sid)
    gone = [sid, *cut]
    price = sum(star(s)["cost"] for s in gone) * REFUND_COPPER
    if payer is not None:
        if payer.copper < price:
            from entities.coins import coins
            return False, f"It'd cost {coins(price)}."
        payer.remove_currency(price)
    for s in gone:
        owned(character).remove(s)
        picks(character).pop(s, None)
    refresh(character)
    return True, "Let go." if len(gone) == 1 else f"Let go, and {len(gone) - 1} that hung on it."


def reset(character, payer=None):
    """All of it back. Free once after each prestige (char.free_sky), and otherwise a gold a point."""
    if not owned(character):
        return False, "There's nothing to give back."
    price = 0 if getattr(character, "free_sky", False) else spent(character) * REFUND_COPPER
    if payer is not None and price:
        if payer.copper < price:
            from entities.coins import coins
            return False, f"It'd cost {coins(price)}."
        payer.remove_currency(price)
    character.stars, character.star_picks, character.free_sky = [], {}, False
    refresh(character)
    return True, "The sky's empty again."


def reset_price(character):
    return 0 if getattr(character, "free_sky", False) else spent(character) * REFUND_COPPER


def spec_of(character):
    """The spec their points say they are: a companion's own, or the tree with the most in it."""
    if getattr(character, "locked_spec", None):
        return character.locked_spec
    trees = sorted(getattr(character, "talent_trees", {}).items(), key=lambda kv: (-kv[1].total_points_spent(), kv[0]))
    return trees[0][0] if trees else None


def suggest(character):
    """Spend what they've got sensibly (world/star_advice.py). How many stars it took."""
    from world.star_advice import suggest as spend
    return spend(character)


# ------------------------------------------------------------------------------------------------ what they do
def _live(character):
    """[(key, name, thing with effects and procs)] of every star that's lit."""
    st, out = sky()["stars"], []
    for sid in owned(character):
        s = st.get(sid)
        if s is None:
            continue
        if s.get("options"):
            i = picks(character).get(sid, 0)
            o = s["options"][i if 0 <= i < len(s["options"]) else 0]
            out.append((sid, o["name"], o))
        else:
            out.append((sid, s["name"], s))
    return out


def effects(character):
    """Everything the lit stars add to the talent pool. Kept until a star changes."""
    if not getattr(character, "stars", None):
        return {}
    key = (tuple(character.stars), tuple(sorted(picks(character).items())))
    kept = getattr(character, "_star_effects", None)
    if kept is None or kept[0] != key:
        out = {}
        for _k, _n, thing in _live(character):
            for k, v in (thing.get("effects") or {}).items():
                out[k] = round(out.get(k, 0) + v, 4)
        kept = character._star_effects = (key, out)
    return kept[1]


def sync_procs(character):
    """Hang each lit star's proc on the character, as a talent's is (Character._recalculate_derived_stats)."""
    have = [e for e in character._effects() if str(getattr(e, "effect_id", "")).startswith(PROC_PREFIX)]
    if not have and not getattr(character, "stars", None):
        return
    from combat.status_effects import EffectType, StatusEffect
    wanted = {}
    for sid, name, thing in _live(character):
        for j, p in enumerate(thing.get("procs") or ()):
            wanted[f"{PROC_PREFIX}{sid}_{j}"] = (name, p)
    stale = {e.effect_id for e in have if e.effect_id not in wanted or e.proc != wanted[e.effect_id][1]}
    if stale:
        character.active_effects = [e for e in character._effects() if e.effect_id not in stale]
    here = {e.effect_id for e in have} - stale
    for eid, (name, p) in wanted.items():
        if eid not in here:
            character.active_effects.append(StatusEffect(effect_id=eid, name=name, effect_type=EffectType.BUFF, duration=999999, stat_mods={},
                                                         source_name=name, real_time_seconds=None, proc=dict(p)))


def refresh(character):
    character._star_effects = None
    if hasattr(character, "_recalculate_derived_stats"):
        hp = character.current_health / max(1, character.health)
        character._recalculate_derived_stats()
        character.current_health = max(1, min(character.health, int(round(character.health * hp)))) if character.current_health > 0 else character.current_health
        character.current_mana = min(character.current_mana, character.mana)
    for pet in getattr(character, "all_pets", None) or ():
        if hasattr(pet, "_apply_template_stats"):
            hp = pet.current_health / max(1, pet.max_health)
            pet._apply_template_stats()
            pet.current_health = int(round(pet.max_health * hp))


def totals(character):
    """[(what, how much)] for the side of the screen: everything numeric that the stars add up to, in words."""
    out = []
    for k, v in sorted(effects(character).items()):
        if k.startswith(("law_", "ability_")):
            continue
        out.append((k, v))
    return out
