"""STORIED: gear lying about in the world, each piece somebody's, with a story and a place it belongs to (docs/storied_design.md).

Kyle, 24 Dec 2026: "they need to be linked to the area they're in. Like if we are at Rafa's farmhouse, we can find "Rafa's Pitchfork"", "slightly
above budget", "Rafa's Pitchfork might be found at lvl 10, but then needs an upgrade for ilvl 60, 66, 69, 75", "Make exploration be rewarding
for people! Like actually fun".

data/world/storied.json holds every one: what it is at the level it's found, its mix of stats, what it does, and where it lies. This module
makes one at any chapter, knows what a character has found, and what the next chapter asks for.

    make(sid, chapter)            the Item. Chapter 1 is as found; CHAPTERS says what the later ones are
    at(zone, x, y)                the one lying here that this character hasn't picked up, or None
    pick_up(player, sid)          -> (Item or None, words)
    page(player, party, bank)     the character's own Storied pages: every one they've found, and whether they still have it
    buy_back(...)                 one they sold or threw away, for what it sold for, as often as they like, and never while it's still anywhere of theirs
    next_chapter(player, item)    -> what it asks for, and whether they have it
    write_chapter(...)            the upgrade, paid in Waymarks

What a character has found is on the character (Character.storied: {id: the furthest chapter they've reached}), and so are the clears that open the
chapters (Character.storied_deeds). NOBODY IS EVER TOLD WHERE ONE IS: a zone's count and nothing else.
"""
import copy
import json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data/world/storied.json"

#: the word on the card and on the page
WORD = "Storied"
#: the Far Shores: the sea and the Unwound Hours together, the two places past the map (Kyle, 24 Dec 2026: "a better name... More us")
WAYMARK = "callboard_mark"
#: Kyle, 24 Dec 2026: "an upgrade from chapter 1 to chapter 3 is 120. But chapter 2 to 3 is 40", "Ch1 to ch5 is 200, but ch4 to ch5 is 40": the first
#: awakening is 80 and each after it 40, and several can be woken at once for the sum.
#: chapter 2 and on: (item level, the clear it needs, what that is in words, Waymarks). Kyle: "Eventually we will go past 5. As T2, T3", so a new
#: tier is a new row, and everything already found can take it.
CHAPTERS = [
    (60, None, "Reach level 60", 80),
    (66, "heroic", "Clear a heroic dungeon", 40),
    (69, "far", "Clear a heroic on the Far Shores, in the sea or in time", 40),
    (75, "raid", "Clear a raid", 40),
    # Kyle, 27 Dec 2026: "storied upgrades past chapter 5... after clearing Uncharted, Untamed, and Unbound". What those raids drop is these item levels
    (78, "uncharted", "Clear a raid on Uncharted", 40),
    (81, "untamed", "Clear a raid on Untamed", 40),
    (84, "unbound", "Clear a raid on Unbound", 40),
]
#: Kyle, the same day: "just "Chapter 1" and have every 5 chapters be slightly different colour to show increased rarity". The first five keep their rarity's own
#: color, and each five after that has one of these
HUES = ((222, 96, 214), (255, 96, 138), (96, 226, 226))
FIVE = 5
#: Kyle: "minimum ilvl 66 is blue, min ilvl 69 is purple"
LEAST = ((69, "epic"), (66, "rare"))
RANK = ["common", "uncommon", "rare", "epic", "legendary"]
#: Kyle, 24 Dec 2026: "10-15% or so stronger than regulars. Nothing too crazy". Its stats are an ordinary piece's, and what it does is the extra:
#: SHARE of the piece again, whatever slot it's in. A trinket is the exception, since every trinket does something: its stats and its effect are
#: both an ordinary trinket's and OVER_TRINKET more. tools/qa_storied.py measures it.
SHARE = 0.12
OVER_TRINKET = 1.12


# ------------------------------------------------------------------------------------------------ what they are
@lru_cache(maxsize=1)
def everything():
    try:
        return json.loads(PATH.read_text(encoding="utf-8"))["storied"]
    except FileNotFoundError:
        return {}


@lru_cache(maxsize=1)
def by_zone():
    from world.zone_keys import zone_key
    out = {}
    for sid, d in everything().items():
        out.setdefault(zone_key(d["zone"]), []).append(sid)
    return out


def yours(sid, player):
    """Whether it's anywhere at all yet: some of them only are once you've prestiged so many times (`prestige`), and some are in a country that hasn't opened."""
    from world.zone_gates import sealed
    if sealed(everything()[sid]["zone"]):
        return False
    return int(getattr(player, "prestige_level", 0) or 0) >= int(everything()[sid].get("prestige", 0) or 0)


def how_many(player):
    """How many there are to find, for somebody who's got this far."""
    return sum(yours(sid, player) or sid in found(player) for sid in everything())


def in_zone(zone):
    from world.zone_keys import zone_key
    return by_zone().get(zone_key(zone or ""), [])


def level_of(sid, chapter):
    return everything()[sid]["item_level"] if chapter <= 1 else CHAPTERS[min(chapter - 2, len(CHAPTERS) - 1)][0]


def rarity_of(sid, chapter):
    had, il = everything()[sid]["rarity"], level_of(sid, chapter)
    least = next((r for lv, r in LEAST if il >= lv), "common")
    return max(had, least, key=RANK.index)


def shape(base, item_level, rarity, required=None):
    """`base` at another item level: its own mix of stats bought again at that level, its damage, armour and block grown the way everything
    else's grow, and its effect sized to it."""
    from entities.item_budget import PRIMARY, fit_to_curve, gear_level
    from entities.item_effects import RARITY as SIZE, effect
    from world.heroic import _weapon_hit
    from world.jewelcrafting import stat_costs
    costs = stat_costs()
    costs = {**costs, "spell_hit_rating": costs["hit_rating"]}
    d = copy.deepcopy(base)
    old, was = base["item_level"], base["rarity"]
    d["item_level"], d["rarity"] = item_level, rarity
    d["required_level"] = required if required is not None else 60 if item_level >= 60 else max(1, item_level - 3)
    mix = base["mix"]
    d["primary_stats"] = {k: 100 * v / costs[k] for k, v in mix.items() if k in PRIMARY}
    d["secondary_stats"] = {k: 100 * v / costs[k] for k, v in mix.items() if k not in PRIMARY}
    for _ in range(3):
        fit_to_curve(d, OVER_TRINKET if base["slot"] == "trinket" else 1.0)
    d["primary_stats"] = {k: max(1, int(round(v))) for k, v in d["primary_stats"].items()}
    d["secondary_stats"] = {k: max(1, int(round(v))) for k, v in d["secondary_stats"].items()}
    if item_level != old:
        hit = _weapon_hit(gear_level(item_level, rarity)) / _weapon_hit(gear_level(old, was))
        for key in ("weapon_damage_min", "weapon_damage_max"):
            if d.get(key):
                d[key] = max(1, int(round(d[key] * hit)))
        grow = gear_level(item_level, rarity) / gear_level(old, was)
        for key in ("armor_value", "block_value"):
            if d.get(key):
                d[key] = max(1, int(round(d[key] * grow)))
        d["sell_price"] = max(d.get("sell_price", 1), int(item_level * 1.7 * 30))
    d.pop("proc", None)
    d.pop("use", None)
    kind, name, arg = (list(base["does"]) + [None, None])[:3]
    arg, size = tuple(arg) if isinstance(arg, list) else arg, SIZE.get(rarity, 1.0)
    if base["slot"] == "trinket":
        d.update(effect(kind, item_level, size * OVER_TRINKET, name, arg))
        grows(d.get("proc"), OVER_TRINKET, item_level)
        return d
    f = fair(d, costs, size)
    big, fit = effect(kind, item_level, size, name, arg), effect(kind, item_level, size * f, name, arg)
    proc = fit.get("proc")
    if proc and proc["describe"] == big["proc"]["describe"] and proc.get("trigger") != "on_kill":
        proc["chance"] = max(3, int(round(proc["chance"] * f)))          # a share of something can't shrink, so it comes round less often
    grows(proc, f, item_level)
    d.update(fit)
    return d


def grows(proc, f, item_level):
    """A hit or a heal also takes a share of the wearer's own power (combat/status_effects.py proc_power). That share is sized like the rest of the
    effect, and a low-level piece takes less of it, so a level 5 find isn't a level 60 weapon."""
    from combat.status_effects import _FIGHTER_TRIGGERS, PROC_COEF
    if not proc:
        return
    k = f * min(1.0, max(.25, item_level / 60))
    trig = proc.get("trigger")
    if proc.get("damage_flat"):
        kind = "attack" if proc.get("school", "physical") == "physical" or trig == "on_weapon_swing" else "spell"
        proc["power_coef"] = round(proc.get("power_coef", PROC_COEF[kind]) * k, 3)
    if proc.get("heal_flat"):
        proc["heal_power_coef"] = round(proc.get("heal_power_coef", PROC_COEF["health" if trig in _FIGHTER_TRIGGERS else "healing"]) * k, 4)


def fair(d, costs, size):
    """How much of a full-sized effect this piece should carry for it to be worth SHARE of the piece. A full one gives about .8 of a stat for each
    item level, and it's up about a quarter of the time."""
    spent = sum(v * costs.get(k, 0) for g in ("primary_stats", "secondary_stats") for k, v in d[g].items())
    return min(1.3, max(.3, SHARE * spent / (.25 * .8 * max(1, d["item_level"]) * size)))


def make(sid, chapter=1):
    from entities.boss_loot import _item_from_def
    base = everything().get(sid)
    if base is None:
        return None
    chapter = max(1, min(chapter, 1 + len(CHAPTERS)))
    if base.get("use") or base.get("slots"):                # not gear: a flask, a horn, a bag (world/storied_uses.py)
        from world import storied_uses as U
        out = (U.bag if base.get("slots") else U.make)(sid, base, chapter, level_of(sid, chapter), rarity_of(sid, chapter))
        out.storied = {"id": sid, "chapter": chapter}
        if base.get("slots"):
            out.waymark_bound = True
        return out
    d = shape(base, level_of(sid, chapter), rarity_of(sid, chapter), base.get("required_level") if chapter == 1 else None)
    item = _item_from_def(d)
    item.item_id = "storied_" + sid
    item.storied = {"id": sid, "chapter": chapter}
    item.waymark_bound = True                               # it's yours: never on the auction house, never traded
    return item


def of(item):
    """(id, chapter) of a Storied thing, or None."""
    s = getattr(item, "storied", None)
    return (s["id"], int(s.get("chapter", 1))) if s and s.get("id") in everything() else None


def card_lines(item):
    """[(text, kind)] for the card: what it is, under its name, and anything for its foot."""
    got = of(item)
    if got is None:
        return [], []
    sid, ch = got
    head = [(f"{WORD}, Chapter {ch}", "storied")]
    return head, []          # the way on is in the Story Book (ui/story_book.py), and a Storykeeper's work, not small print on a card


# ------------------------------------------------------------------------------------------------ finding them
def found(player):
    if getattr(player, "storied", None) is None:
        player.storied = {}
    return player.storied


def at(zone, x, y, player, reach=1):
    """The one lying within reach of this tile that `player` hasn't had yet."""
    mine = found(player)
    best = None
    for sid in in_zone(zone):
        d = everything()[sid]
        far = max(abs(d["x"] - x), abs(d["y"] - y))
        if far <= reach and sid not in mine and yours(sid, player) and (best is None or far < best[0]):
            best = (far, sid)
    return best[1] if best else None


def lying(zone, player):
    """[(id, x, y)] of what's still out there in this zone, for the renderer. Never for a list, a map or a message."""
    mine = found(player)
    return [(sid, everything()[sid]["x"], everything()[sid]["y"]) for sid in in_zone(zone) if sid not in mine and yours(sid, player)]


def _give(player, item):
    """Into the bags, or in with the potions if it's a thing you use."""
    if getattr(item, "consumable_id", None):
        return player.add_consumable(item)
    return len(player.inventory) < player.inventory_capacity and player.add_to_inventory(item)


def pick_up(player, sid):
    d = everything().get(sid)
    if d is None or sid in found(player):
        return None, ""
    item = make(sid, 1)
    if not _give(player, item):
        return None, "Your bags are full, and you're not leaving this behind."
    found(player)[sid] = 1
    return item, d.get("scene") or f"You pick up {item.name}."


def counts(player):
    """{zone name: (found, how many there are)} for the pages. The count, and never a hint of where."""
    mine, out = found(player), {}
    for sid, d in everything().items():
        if not (yours(sid, player) or sid in mine):
            continue
        a, b = out.get(d["zone"], (0, 0))
        out[d["zone"]] = (a + (sid in mine), b + 1)
    return out


# ------------------------------------------------------------------------------------------------ the pages: keeping them, and buying them back
def _places(player, party=None, bank=None):
    for m in list(getattr(party, "members", None) or [player]) + list(getattr(party, "bench", None) or []):
        yield from (m.inventory or [])
        yield from (getattr(m, "consumables", None) or [])
        worn = getattr(m, "equipment", None)
        yield from (i for i in (worn.slots.values() if worn is not None else []) if i is not None)     # the things, and not the save's words for them
    for tab in (getattr(bank, "tabs", None) or []):
        yield from (i for i in tab if i is not None)


def still_have(player, party=None, bank=None):
    """{id: the Item} for each one that's in somebody's bags, worn, or in the vault."""
    out = {}
    for i in _places(player, party, bank):
        got = of(i)
        if got:
            out[got[0]] = i
    return out


def _saved(d):
    """The ids of any Storied things in a piece of a save, however deep."""
    if isinstance(d, dict):
        for k in ("storied", "storied_use"):
            if isinstance(d.get(k), dict) and d[k].get("id"):
                yield d[k]["id"]
        for v in d.values():
            yield from _saved(v)
    elif isinstance(d, (list, tuple)):
        for v in d:
            yield from _saved(v)


def put_by(player, party=None):
    """{id: where it is, in words} for each one that's still yours and isn't to hand: with a recruit who's gone home, in your cellar or in the post.
    Kyle, 27 Dec 2026: "if we still have the item, we can buy it back... now two players have the same storied item"."""
    out = {}
    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    for rid, saved in rm.dismissed_characters.items():
        for sid in _saved(saved):
            out[sid] = f"{saved.get('name') or rid} has it, and they've gone home for now."
    from world.town.state import own_town
    for sid in _saved(getattr(own_town(), "cellar", None)):
        out[sid] = "It's in your cellar."
    box = getattr(party, "mail", None)
    for letter in list(getattr(box, "letters", None) or []) + list(getattr(box, "outgoing", None) or []):
        for i in letter.goods:
            for sid in ([of(i)[0]] if of(i) else _saved(i)):
                out[sid] = "It's in a letter."
    return out


def page(player, party=None, bank=None):
    """[{id, name, item, chapter, have, price, zone}], what they've found, newest zone names first by level."""
    here, away, out = still_have(player, party, bank), put_by(player, party), []
    for sid, ch in found(player).items():
        if sid not in everything():
            continue
        item = here.get(sid) or make(sid, ch)
        out.append(dict(id=sid, name=item.name, item=item, chapter=ch, have=sid in here, away=None if sid in here else away.get(sid),
                        price=int(item.sell_price), zone=everything()[sid]["zone"]))
    return sorted(out, key=lambda r: (-r["item"].item_level, r["name"]))


def buy_back(player, party, sid, bank=None):
    ch = found(player).get(sid)
    if ch is None:
        return None, "You haven't found that one."
    if sid in still_have(player, party, bank):
        return None, "You still have it."
    if sid in put_by(player, party):
        return None, put_by(player, party)[sid]
    item = make(sid, ch)
    if party.copper < item.sell_price:
        return None, "You can't afford it."
    if not _give(player, item):
        return None, "Your bags are full."
    party.remove_currency(int(item.sell_price))
    from entities.coins import coins
    return item, f"{item.name} is yours again, for {coins(int(item.sell_price))}."


# ------------------------------------------------------------------------------------------------ the chapters
def hue(chapter):
    """The color of the five that this chapter's in, or None for the first five, which are the color of their rarity."""
    k = (int(chapter) - 1) // FIVE
    return HUES[min(k, len(HUES)) - 1] if k > 0 else None


def has_done(player, deed):
    """Whether the clear that opens a chapter's done. A harder raid's kept for the whole account, with the raid's own record (world/raid_tiers.py), and beating one counts for the ones under it."""
    from world.raid_tiers import TIERS, index
    if deed in deeds(player):
        return True
    if str(deed).startswith("t2_"):                            # one of tier 2's raids, on this difficulty or a harder one
        from world import raid
        from world.raid_tiers import beaten
        return any(beaten(i, t) for i, r in raid._load().items() if r.get("tier") == 2 for t in TIERS if index(t) >= index(deed[3:]))
    if deed not in TIERS:
        return False
    from world import atlas
    done = atlas.record().tally
    return any(k.startswith("raid_tier:") and v and index(k.rsplit(":", 1)[1]) >= index(deed) for k, v in list(done.items()))


def deeds(player):
    if getattr(player, "storied_deeds", None) is None:
        player.storied_deeds = []
    return player.storied_deeds


def did(player, deed):
    if deed not in deeds(player):
        deeds(player).append(deed)


FAR = ("sea", "caverns")


def note_boss(player, boss, heroic):
    """A boss is down: the last one of a heroic run is a heroic cleared, and of a raid, a raid."""
    from world import atlas
    for run in atlas.raid_runs():
        if run["bosses"] and boss == run["bosses"][-1]:
            did(player, "raid")
            return
    if not heroic:
        return
    name = atlas.run_of_boss(boss)
    run = next((r for r in atlas.catalogue() if r["run"] == name), None)
    order = atlas.bosses_for(run, "heroic")
    if order and boss == order[-1]:
        did(player, "heroic")
        from world.heroic import HEROIC_ONLY
        if any(HEROIC_ONLY.get(z, 0) >= 69 for z in (run or {}).get("parts") or [name]):
            did(player, "far")


def chapter_to(player, item, to):
    """What waking everything up to chapter `to` asks for: {chapter, item_level, rarity, needs, met, cost, have}, or None if it isn't ahead."""
    got = of(item)
    if got is None or not got[1] < to <= 1 + len(CHAPTERS):
        return None
    sid, ch = got
    steps = CHAPTERS[ch - 1:to - 1]
    short = next((words for _il, deed, words, _c in steps if player.level < 60 or (deed is not None and not has_done(player, deed))), None)
    return dict(chapter=to, item_level=steps[-1][0], rarity=rarity_of(sid, to), needs=short or steps[-1][2], met=short is None,
                cost=sum(c for *_x, c in steps), have=player.get_material_quantity(WAYMARK))


def next_chapter(player, item):
    """The same, for the one after the one it's on. None when there's no more of it written."""
    got = of(item)
    return chapter_to(player, item, got[1] + 1) if got else None


def furthest(player, item):
    """The last chapter this character has earned the right to, whatever it costs."""
    got = of(item)
    to = got[1] if got else 0
    while got and (chapter_to(player, item, to + 1) or {}).get("met"):
        to += 1
    return to


def write_chapter(player, item, to=None):
    """Wakes the next chapter, or everything up to `to`, on the item itself, wherever it is. Its enchantment and its gems stay in it. -> (ok, words)"""
    got = of(item)
    ask = chapter_to(player, item, to or (got[1] + 1 if got else 0))
    if ask is None:
        return False, "There's no more of its story yet."
    if not ask["met"]:
        return False, f"{ask['needs']} first."
    if ask["have"] < ask["cost"]:
        return False, f"That takes {ask['cost']} Waymarks, and you have {ask['have']}."
    sid, ch = got[0], ask["chapter"]
    new = make(sid, ch)
    player.consume_material(WAYMARK, ask["cost"])
    keep = {"enchant_id", "sockets", "attachment"}
    old = {k: copy.deepcopy(getattr(item, k, None)) for k in keep}
    item.__dict__.update({k: v for k, v in new.__dict__.items() if k not in keep})
    for i, s in enumerate(old["sockets"] or []):
        if i < len(item.sockets or []) and isinstance(s, dict) and s.get("gem"):
            item.sockets[i] = s
    found(player)[sid] = max(found(player).get(sid, 1), ch)
    return True, f"Chapter {ch} is awake. {item.name} is item level {item.item_level}."
