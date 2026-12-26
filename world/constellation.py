"""The Prestige constellation: who's got which stars, what they cost, how deep you may go, and what they do.

The sky itself is data/prestige/constellation.json (tools/build_constellation.py, from tools/stars/). Kyle, 25 Dec 2026: "very PoE like..so
absolutely monstrous in size. For you and recruits. Everyone will start different zones."

A CHARACTER HAS   char.stars (a list of ids, the class's first star always in it for free) and char.star_picks ({id: which half of a choice}).
POINTS            5 a prestige, and a few more from big clears (`cleared_points`); a companion needs one prestige of their own first.
HOW DEEP          a star's gate is what you have to have cleared (GATES). Nothing's hidden: you can look at all of it from the first day.
WHAT THEY DO      the same pool that talents and runes feed (Character.get_talent_effects), procs hung on the character like a talent's
                  (`sync_procs`), and combat/laws.py for the rules that a number can't say.
BORROWED           a star beside each class's beginning lends one of its abilities (kind "borrow"). BORROW_MOST at once, and each costs more than the
                  one before (BORROW_MORE). `sync_borrowed` puts them in the book, paid for with whatever that person fights with.
BOTH WAYS          a choice can be had twice: another of its options as well, for SECOND_TIMES what the star costs, once you're deep enough
                  (`also`, char.star_seconds).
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
         4: ("Clear the Fallen Bluffs", "Tier 1.5"), 5: ("Clear a tier two raid", "Tier 2"), 6: ("Clear a tier three raid", "Tier 3"), 7: ("Clear a tier four raid", "Tier 4"), 8: ("Clear a tier five raid", "Tier 5")}
#: abilities from other classes: how many, and what each one costs on top of the star
BORROW_MOST, BORROW_MORE = 3, (0, 6, 14)
#: a second option of the same choice: how many times the star's price, and the gate that has to be open
SECOND_TIMES, SECOND_GATE = 3, 3
TIER_ONE = ("gallery_zero", "sunless_call", "underforge")


@lru_cache(maxsize=1)
def sky():
    """{"stars": {id: star}, "near": {id: [ids]}, ...} from the file."""
    d = json.loads(PATH.read_text(encoding="utf-8"))
    near = {}
    for a, b in d["lines"]:
        near.setdefault(a, []).append(b)
        near.setdefault(b, []).append(a)
    for a in d["landings"]:                              # any landing to any other, in a step
        near[a] += [b for b in d["landings"] if b != a]
    return {"landings": d["landings"], "stars": {s["id"]: s for s in d["stars"]}, "near": near, "lines": d["lines"], "ring": d["ring"], "corridors": d["corridors"], "districts": d["districts"]}


def star(sid):
    return sky()["stars"].get(sid)


def slug(cls):
    return str(cls).lower().replace(" ", "_")


def seconds(character):
    p = getattr(character, "star_seconds", None)
    if not isinstance(p, dict):
        p = character.star_seconds = {}
    return p


def lent_by_others(character, stars=None):
    """The lit stars that lend them something, in the order they were lit (a second option of one counts again)."""
    st, me, out = sky()["stars"], slug(character.char_class), []
    for sid in owned(character) if stars is None else stars:
        s = st.get(sid)
        if s and s["kind"] == "borrow" and slug(s["lender"]) != me:
            out.append(sid)
            if stars is None and sid in seconds(character):
                out.append(sid)
    return out


def borrowed(character):
    """The ids of the abilities they've borrowed."""
    out = []
    for sid in dict.fromkeys(lent_by_others(character)):
        o = star(sid)["options"]
        for i in (picks(character).get(sid, 0), seconds(character).get(sid)):
            if i is not None and 0 <= i < len(o):
                out.append(o[i]["borrow"])
    return out[:BORROW_MOST]


def classes_lit(character):
    """How many other classes they've lit stars of."""
    st, me = sky()["stars"], slug(character.char_class)
    return len({s.split(".")[0] for s in owned(character) if s in st and st[s]["region"] in sky()["ring"] and not st[s].get("start") and st[s]["kind"] != "landing"} - {me})


def price(character, sid):
    """What this star would cost them now, by itself."""
    s = star(sid)
    n = len(lent_by_others(character)) if s["kind"] == "borrow" and slug(s["lender"]) != slug(character.char_class) else 0
    return s["cost"] + (BORROW_MORE[min(n, BORROW_MOST - 1)] if s["kind"] == "borrow" else 0)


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
    return POINTS_A_PRESTIGE * int(getattr(character, "prestige_level", 0) or 0) + sum(n for _w, n in cleared_points()) + int(getattr(character, "challenge_points", 0) or 0)


def spent(character):
    st = sky()["stars"]
    return (sum(st[s]["cost"] for s in owned(character) if s in st) + sum(BORROW_MORE[min(i, BORROW_MOST - 1)] for i in range(len(lent_by_others(character))))
            + sum(st[s]["cost"] * SECOND_TIMES for s in seconds(character) if s in st))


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
    if s["kind"] == "borrow" and sid not in owned(character) and slug(s["lender"]) != slug(character.char_class) and len(lent_by_others(character)) >= BORROW_MOST:
        return f"{character.name} already has {BORROW_MOST} borrowed abilities, and that's the most anybody can have."
    return None


def path(character, sid, also=(), any_depth=False):
    """The cheapest way from what they've got to this star: ([ids in order], points), or (None, 0) when there isn't one. `also`: stars to count as theirs
    (a plan's). `any_depth`: as if every gate were open."""
    st, near, deep = sky()["stars"], sky()["near"], 99 if any_depth else depth()
    have = set(owned(character)) | {home(character)} | set(also)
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
    return way[::-1], dist[sid] + price(character, sid) - st[sid]["cost"]


def take(character, sid, pick=None):
    """Buy the way to a star and the star. -> (ok, line)."""
    no = why_not(character, sid)
    if no:
        return False, no
    if sid in owned(character) or star(sid).get("start"):
        return False, f"{character.name} has that one."
    way, cost = path(character, sid)
    if way is None:
        return False, "None of your stars lead there yet."
    if cost > left(character):
        return False, f"That costs {cost} points, and you have {left(character)}."
    owned(character).extend(way)
    for s in way:
        if star(s).get("options"):
            picks(character)[s] = pick if s == sid and pick is not None else picks(character).get(s, 0)
    refresh(character)
    return True, f"{star(sid)['name']}." if len(way) == 1 else f"{star(sid)['name']}, and the {len(way) - 1} leading to it."


# ------------------------------------------------------------------------------------------------ planning it
def plan(character):
    """{"stars": [ids in the order they'd be lit], "picks": {id: option}}: what they mean to do, however far off it is. Kept with a save."""
    p = getattr(character, "star_plan", None)
    if not isinstance(p, dict) or "stars" not in p:
        p = character.star_plan = {"stars": [], "picks": {}}
    if any(s in owned(character) for s in p["stars"]):
        p["stars"] = [s for s in p["stars"] if s not in owned(character)]
    return p


def plan_to(character, sid, pick=None):
    """Put a star and the way to it in the plan, whatever it costs. -> (ok, line)."""
    p, s = plan(character), star(sid)
    if s is None or sid in owned(character) or s.get("start"):
        return False, "That one's lit already."
    if sid not in p["stars"]:
        others = [x for x in p["stars"] if star(x)["kind"] == "borrow" and slug(star(x)["lender"]) != slug(character.char_class)]
        if s["kind"] == "borrow" and slug(s["lender"]) != slug(character.char_class) and len(others) + len(lent_by_others(character)) >= BORROW_MOST:
            return False, f"That'd be more than {BORROW_MOST} borrowed abilities."
        way, _cost = path(character, sid, p["stars"], any_depth=True)
        if way is None:
            return False, "There's no way there."
        p["stars"] += way
    if pick is not None:
        p["picks"][sid] = int(pick)
    return True, f"{s['name']}: planned."


def unplan(character, sid):
    """Take a star out of the plan, and whatever only hung on it."""
    p = plan(character)
    p["stars"] = [s for s in p["stars"] if s != sid]
    near, seen, todo = sky()["near"], set(owned(character)) | {home(character)}, list(set(owned(character)) | {home(character)})
    want = set(p["stars"])
    while todo:
        for b in near.get(todo.pop(), ()):
            if b in want and b not in seen:
                seen.add(b)
                todo.append(b)
    p["stars"] = [s for s in p["stars"] if s in seen]
    p["picks"] = {k: v for k, v in p["picks"].items() if k in p["stars"]}


def plan_cost(character):
    st, p = sky()["stars"], plan(character)
    n = len(lent_by_others(character))
    lent = [s for s in p["stars"] if st[s]["kind"] == "borrow" and slug(st[s]["lender"]) != slug(character.char_class)]
    return sum(st[s]["cost"] for s in p["stars"] if s in st) + sum(BORROW_MORE[min(n + i, BORROW_MOST - 1)] for i in range(len(lent)))


BUILDS_MOST = 6


def builds(character):
    """[{"name", "stars", "picks", "seconds"}]: whole skies they've put by, to change into outside a fight (Kyle, 26 Dec 2026)."""
    b = getattr(character, "star_builds", None)
    if not isinstance(b, list):
        b = character.star_builds = []
    return b


def save_build(character, name, at=None):
    """Put what's lit by, as a new one or over an old one. -> (ok, line)."""
    row = {"name": (name or "").strip()[:24] or f"Build {len(builds(character)) + 1}", "stars": list(owned(character)), "picks": dict(picks(character)), "seconds": dict(seconds(character))}
    if at is None:
        if len(builds(character)) >= BUILDS_MOST:
            return False, f"You can keep {BUILDS_MOST} builds. Save over one, or delete one."
        builds(character).append(row)
    else:
        builds(character)[at] = row
    return True, f"Saved as {row['name']}."


def use_build(character, at):
    """Change into one: free. Anything it can't pay for or can't reach any more is left out. -> (ok, line)."""
    b, st = builds(character)[at], sky()["stars"]
    character.stars, character.star_picks, character.star_seconds = [], {}, {}
    todo, left_out = [s for s in b["stars"] if s in st], 0
    again = True
    while again and todo:                                            # in the order they join up, so that nothing's lit hanging in the air
        again = False
        have = set(owned(character)) | {home(character)}
        for sid in list(todo):
            if any(n in have for n in sky()["near"].get(sid, ())) and why_not(character, sid) is None and price(character, sid) <= left(character):
                owned(character).append(sid)
                have.add(sid)
                if st[sid].get("options"):
                    picks(character)[sid] = min(int(b["picks"].get(sid, 0)), len(st[sid]["options"]) - 1)
                todo.remove(sid)
                again = True
    for sid, i in (b.get("seconds") or {}).items():
        if sid in owned(character) and i != picks(character).get(sid, 0) and why_not_also(character, sid) is None:
            seconds(character)[sid] = int(i)
        else:
            left_out += 1
    refresh(character)
    left_out += len(todo)
    return True, f"{b['name']} is on." + (f" {left_out} star{'s' if left_out != 1 else ''} of it couldn't be lit." if left_out else "")


def drop_build(character, at):
    return builds(character).pop(at)["name"]


def follow_plan(character):
    """Light as much of the plan as they can pay for and get to, in the order it was made. -> how many."""
    p, n = plan(character), 0
    for sid in list(p["stars"]):
        if why_not(character, sid):
            continue
        way, cost = path(character, sid)
        if way is None or len(way) != 1 or cost > left(character):
            continue
        owned(character).append(sid)
        if star(sid).get("options"):
            picks(character)[sid] = p["picks"].get(sid, 0)
        n += 1
    if n:
        plan(character)
        refresh(character)
    return n


def planned_totals(character):
    """The numbers of the whole plan together with what's lit, for the side of the screen: {key: amount}."""
    st, p, out = sky()["stars"], plan(character), dict(effects(character))
    for sid in p["stars"]:
        s = st[sid]
        x = s["options"][p["picks"].get(sid, 0)] if s.get("options") else s
        if "borrow" in x:
            x = {"effects": x["own"]} if slug(s["lender"]) == slug(character.char_class) else {}
        _add(out, x, knows(character), getattr(character, "level", 60))
    return out


def choose(character, sid, pick):
    """The other half of a choice that's already been made: free, whenever you like, out of a fight."""
    if sid not in owned(character) or not star(sid).get("options"):
        return False
    if seconds(character).get(sid) == int(pick):             # they've both of them: they change places
        seconds(character)[sid] = picks(character).get(sid, 0)
    picks(character)[sid] = int(pick)
    refresh(character)
    return True


def why_not_also(character, sid):
    """Why they can't have a second option of a choice they've made, or None."""
    s = star(sid)
    if sid in seconds(character):
        return "You have two of these, and that's the most."
    if (depth() < SECOND_GATE):
        return f"{GATES[SECOND_GATE][0]} to have two at once."
    if s["kind"] == "borrow" and slug(s["lender"]) != slug(character.char_class) and len(lent_by_others(character)) >= BORROW_MOST:
        return f"{character.name} already has {BORROW_MOST} borrowed abilities."
    if also_price(character, sid) > left(character):
        return f"A second one at the same time costs {also_price(character, sid)} points, and you have {left(character)}."
    return None


def also_price(character, sid):
    s = star(sid)
    return s["cost"] * SECOND_TIMES + price(character, sid) - s["cost"]


def also(character, sid, pick):
    """Take a second option of a choice as well. -> (ok, line)."""
    if sid not in owned(character) or not star(sid).get("options") or pick == picks(character).get(sid, 0):
        return False, "Pick a different one."
    no = why_not_also(character, sid)
    if no:
        return False, no
    seconds(character)[sid] = int(pick)
    refresh(character)
    return True, f"{star(sid)['options'][pick]['name']} as well."


def drop_second(character, sid, payer=None):
    """Give the second one back, a gold a point like anything else. -> (ok, line)."""
    if sid not in seconds(character):
        return False, "There's no second one."
    cost = star(sid)["cost"] * SECOND_TIMES * REFUND_COPPER
    if payer is not None:
        if payer.copper < cost:
            from entities.coins import coins
            return False, f"It'd cost {coins(cost)}."
        payer.remove_currency(cost)
    seconds(character).pop(sid)
    refresh(character)
    return True, "You gave the second one back."


def hangs_on(character, sid):
    """The stars that would be cut off if this one went."""
    have = set(owned(character)) - {sid}
    near, seen, todo = sky()["near"], {home(character)}, [home(character)]
    if not have:
        return set()
    while todo:
        for b in near.get(todo.pop(), ()):
            if b in have and b not in seen:
                seen.add(b)
                todo.append(b)
    return have - seen


def give_back_price(character, sid):
    """What letting go of a star, and of whatever hangs on it, costs."""
    gone = {sid, *hangs_on(character, sid)}
    before, kept = spent(character), (character.stars, seconds(character))
    character.stars = [s for s in kept[0] if s not in gone]
    character.star_seconds = {s: i for s, i in kept[1].items() if s not in gone}
    cost = (before - spent(character)) * REFUND_COPPER
    character.stars, character.star_seconds = kept
    return cost


def give_back(character, sid, payer=None):
    """-> (ok, line). A gold a point, from the player's purse."""
    if sid not in owned(character):
        return False, "That one isn't yours."
    cut = hangs_on(character, sid)
    gone = [sid, *cut]
    price = give_back_price(character, sid)
    if payer is not None:
        if payer.copper < price:
            from entities.coins import coins
            return False, f"It'd cost {coins(price)}."
        payer.remove_currency(price)
    for s in gone:
        owned(character).remove(s)
        picks(character).pop(s, None)
        seconds(character).pop(s, None)
    refresh(character)
    return True, "You gave that star back." if len(gone) == 1 else f"You gave back that star and {len(gone) - 1} that needed it."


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
    character.stars, character.star_picks, character.star_seconds, character.free_sky = [], {}, {}, False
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
    st, me, out = sky()["stars"], slug(character.char_class), []
    for sid in owned(character):
        s = st.get(sid)
        if s is None:
            continue
        if s.get("options"):
            i, j = picks(character).get(sid, 0), seconds(character).get(sid)
            o = s["options"][i if 0 <= i < len(s["options"]) else 0]
            for tag, x in ((sid, o), *(((sid + "+", s["options"][j]),) if j is not None and 0 <= j < len(s["options"]) else ())):
                if "borrow" in x:                          # its own class gets more out of it, and everybody else gets the ability
                    x = {"name": x["name"], "effects": x["own"]} if slug(s["lender"]) == me else {"name": x["name"]}
                out.append((tag, x["name"], x))
        else:
            out.append((sid, s["name"], s))
    return out


#: a stat by itself ("raw_*", as much as it is at level 60) -> (the talent pool's name for it, what one point is there): the pool's spell power and healing
#: are lifted onto the item scale afterward (entities/power_scale.py), and it counts crit and haste in percent
RAW_INTO = {"crit_rating": ("crit_chance", 0.1), "haste_rating": ("haste", 0.1), "spell_power": ("spell_power", 1 / 1.875), "healing_power": ("healing_power", 1 / 2.5)}


def knows(character):
    """The ids of the abilities they can use, for the stars about one ability. Worked out again whenever the book changes (Character calls `sync_borrowed`)."""
    k = getattr(character, "_star_knows", None)
    if k is None:
        book = getattr(character, "ability_book", None)
        k = character._star_knows = frozenset(a.ability_id for a in book.get_all_abilities() if getattr(a, "is_learned", True)) if book else frozenset()
    return k


def _add(out, thing, known, level):
    others = thing.get("else") or {}
    lost = [i for i in others if i not in known]
    for k, v in (thing.get("effects") or {}).items():
        if k.startswith("raw_"):
            into, one = RAW_INTO.get(k[4:], (k[4:], 1))
            k, v = into, max(1, round(v * min(60, level) / 60)) * one
        elif any(k.startswith(f"ability_{i}_") for i in lost):
            continue
        out[k] = round(out.get(k, 0) + v, 5)
    for i in lost:
        for k, v in others[i].items():
            out[k] = round(out.get(k, 0) + v, 5)


def star_key(character):
    return (len(character.stars), character.stars[-1], getattr(character, "_star_turn", 0), knows(character), getattr(character, "level", 60))


def effects(character):
    """Everything the lit stars add to the talent pool. Kept until a star changes."""
    if not getattr(character, "stars", None):
        return {}
    known, level, key = knows(character), getattr(character, "level", 60), star_key(character)
    kept = getattr(character, "_star_effects", None)
    if kept is None or kept[0] != key:
        out = {}
        for _k, _n, thing in _live(character):
            _add(out, thing, known, level)
        kept = character._star_effects = (key, out)
    return kept[1]


def sync_procs(character):
    """Hang each lit star's proc on the character, as a talent's is (Character._recalculate_derived_stats)."""
    have = [e for e in character._effects() if str(getattr(e, "effect_id", "")).startswith(PROC_PREFIX)]
    if not have and not getattr(character, "stars", None):
        return
    from combat.status_effects import EffectType, StatusEffect
    wanted, known = {}, knows(character)
    for sid, name, thing in _live(character):
        for j, p in enumerate(thing.get("procs") or ()):
            only = p.get("ability_filter")
            if only and not any(i in known for i in only):
                p = p.get("else")
            if p:
                wanted[f"{PROC_PREFIX}{sid}_{j}"] = (name, {k: v for k, v in p.items() if k != "else"})
    stale = {e.effect_id for e in have if e.effect_id not in wanted or e.proc != wanted[e.effect_id][1]}
    if stale:
        character.active_effects = [e for e in character._effects() if e.effect_id not in stale]
    here = {e.effect_id for e in have} - stale
    for eid, (name, p) in wanted.items():
        if eid not in here:
            character.active_effects.append(StatusEffect(effect_id=eid, name=name, effect_type=EffectType.BUFF, duration=999999, stat_mods={},
                                                         source_name=name, real_time_seconds=None, proc=dict(p)))


def sync_borrowed(character):
    """Put what they've borrowed in their book, take out what they've given back, and note what they know (Character._sync_talent_unlocked_abilities)."""
    book = getattr(character, "ability_book", None)
    if book is None:
        return
    want = borrowed(character) if getattr(character, "stars", None) else []
    have = [a for a in book.get_all_abilities() if getattr(a, "borrowed_from", None)]
    gone = [a for a in have if a.ability_id not in want]
    for a in gone:
        del book.abilities[a.ability_id]
    fresh = [i for i in want if i not in book.abilities]
    for i in fresh:
        a = _lend(character, i)
        if a is not None:
            book.add_ability(a)
    for a in book.get_all_abilities():
        if getattr(a, "borrowed_from", None):
            a.refresh_rank_for_level(character.level)
            _price(character, a)
    character._star_knows = None
    if gone and hasattr(character, "_prune_unlearned_hotbar"):
        character._prune_unlearned_hotbar()
    if fresh and hasattr(character, "_autofill_hotbar"):
        character._autofill_hotbar()


#: what an ability leaves behind when it's borrowed: whatever only its own class has
NOT_LENT = ("requires_form", "secondary_cost", "generates", "specs", "requires_talent", "tide", "pressure", "current", "wave", "spends_all", "per_stack_damage", "per_stack_norm", "trainable")


def _lender_of(aid):
    return next((c for c in sorted(sky()["ring"], key=len, reverse=True) if aid.startswith(slug(c) + "_")), None)


def _lend(character, aid):
    from combat.abilities import _ability_from_data, _load_class_ability_data
    cls = _lender_of(aid)
    row = next((r for r in _load_class_ability_data(cls) if r.get("ability_id") == aid), None)
    if row is None:
        return None
    a = _ability_from_data({k: v for k, v in row.items() if k not in NOT_LENT})
    a.requires_talent, a.talent_unlocked, a.trainable = True, True, False          # known at once, whatever level it's learned at
    a.borrowed_from, a.borrowed_level = cls, a.ranks[0]["level_req"]
    a._lent_ranks, a._lent_resource = [dict(r) for r in a.ranks], a.resource_type
    return a


@lru_cache(maxsize=512)
def lent_ability(aid):
    """One of the abilities on the shelves, as its own class has it, for a picture or a tooltip."""
    from combat.abilities import get_class_abilities
    cls = _lender_of(aid)
    return get_class_abilities(cls).get_ability(aid) if cls else None


def _middle_cost(abilities, resource, level):
    """What an ordinary ability of a class costs at a level, in one of its resources."""
    out = []
    for a in abilities:
        if a.resource_type != resource or getattr(a, "borrowed_from", None):
            continue
        r = [r["cost"] for r in getattr(a, "_lent_ranks", None) or a.ranks if r["level_req"] <= level and r.get("cost")]
        if r:
            out.append(r[-1])
    out.sort()
    return out[len(out) // 2] if out else 0


@lru_cache(maxsize=256)
def _native_cost(cls, resource, level):
    from combat.abilities import get_class_abilities
    return _middle_cost(get_class_abilities(cls).get_all_abilities(), resource, level) or 25


def _price(character, a):
    """A borrowed ability's paid for with what its borrower fights with, and costs them as much of it as it would cost its own class."""
    from combat.abilities import get_class_resource
    mine = get_class_resource(character.char_class)
    level = max(10, character.level)
    usual = _middle_cost(character.ability_book.get_all_abilities(), mine, level) or 25
    a.resource_type = mine
    for r, was in zip(a.ranks, a._lent_ranks):
        c = was.get("cost") or 0
        at = max(level, r["level_req"])
        r["cost"] = max(1, round(usual * max(0.4, min(2.5, c / _native_cost(a.borrowed_from, a._lent_resource, at))))) if c else 0


def refresh(character):
    character._star_turn = getattr(character, "_star_turn", 0) + 1
    character._star_effects = None
    if getattr(character, "ability_book", None) is not None:
        sync_borrowed(character)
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
