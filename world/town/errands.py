"""Sending settlers on errands (claude/unmapped_town_design.md, section 4).

Kyle: "Errands are chosen by length, with more settlers out at once as the town grows. Results come by mail."

You send a settler from their talk screen at home. While they're out they aren't on their doorstep, and they can't
be hired or written to. When they're back, a parcel from them arrives in the mail with what they found (and a line
in their own voice, data/town/settlers.json "errand_back"), and they're home again.

    gather      4 market hours     a small haul of timber and stone, and a few herbs
    supply      1 market day       cloth, iron fittings and gold from a capital
    clearing    1 market day       they clear a wild stretch next to your land for the same gold as clearing it yourself
                                   (it used to be free, which made paying pointless: Kyle, 18 Dec 2026), and it pays as
                                   usual
    expedition  2.5 market days    a big haul of every good, herbs and ore, a few Charted Fragments and gold
    venture     7 market days      the biggest haul there is

How many can be out at once grows with the town: one, plus one more for every three settlers (OUT_PER).
"""
import random

from world.town.state import get_town

KINDS = {
    "gather": {"name": "Short gather", "hours": 4.0,
               "goods": {"town_timber": (6, 10), "town_stone": (3, 6)}, "herbs": (2, 4)},
    "supply": {"name": "Supply run", "hours": 24.0,
               "goods": {"town_cloth": (6, 10), "town_iron": (4, 8)}, "gold": (60, 120)},
    "clearing": {"name": "Clear land", "hours": 24.0, "goods": {}},
    "expedition": {"name": "Expedition", "hours": 60.0,
                   "goods": {"town_timber": (25, 40), "town_stone": (20, 30), "town_cloth": (8, 12),
                             "town_iron": (8, 12), "charted_fragment": (3, 6)},
                   "herbs": (4, 8), "ore": (4, 8), "gold": (120, 220)},
    "venture": {"name": "Venture", "hours": 168.0,
                "goods": {"town_timber": (60, 90), "town_stone": (50, 70), "town_cloth": (20, 30),
                          "town_iron": (20, 30), "charted_fragment": (10, 15)},
                "herbs": (8, 14), "ore": (8, 14), "gold": (400, 700)},
}
ORDER = ["gather", "supply", "clearing", "expedition", "venture"]
#: what each one brings, as the errand list says it
SUMMARY = {"gather": "timber, stone and a few herbs",
           "supply": "cloth, iron fittings and gold",
           "clearing": "clears wild land next to yours, for the usual clearing price",
           "expedition": "every good, herbs, ore and Fragments",
           "venture": "the biggest haul there is"}
OUT_PER = 3


def describe(kind, level=25, state=None):
    """What an errand can bring back, as ranges (Kyle, 18 Dec 2026: "the description of send for errand is....weird.
    lets say what can be brought? like a range?")."""
    from world.town import economy as E
    k = KINDS[kind]
    if kind == "clearing":
        return f"Clears the wild land next to yours for {E.clear_gold(state or get_town())}g, and brings back what " \
               f"stood on it."
    parts = []
    for g, (lo, hi) in k.get("goods", {}).items():
        name = E.GOODS[g]["name"].replace(" Fittings", "")
        parts.append(f"{lo} to {hi} {name}" + ("s" if g == "charted_fragment" else ""))
    for key, word in (("herbs", "herbs"), ("ore", "ore")):
        if key in k:
            parts.append(f"{k[key][0]} to {k[key][1]} {word}")
    if "gold" in k:
        lo, hi = (int(level) * n * 10 / E.GOLD for n in k["gold"])
        parts.append(f"{lo:.0f} to {hi:.0f} gold" if hi >= 2 else f"{lo * 100:.0f} to {hi * 100:.0f} silver")
    return ", ".join(parts)


def slots(state=None):
    t = state or get_town()
    return 1 + len(t.settlers) // OUT_PER


def out(state=None):
    t = state or get_town()
    return len(t.errands)


def away(rid):
    from world.town.state import own_town          # your recruits run your town's errands, wherever you're standing
    return rid in own_town().errands


def back_at(rid):
    from world.town.state import own_town
    e = own_town().errands.get(rid)
    return None if e is None else float(e["back_at"])


def clearing_spot(state=None):
    """The wild chunk a settler would clear: the one touching your land nearest the middle, not already underway."""
    from world.town import works as W
    t = state or get_town()
    best = None
    for (cx, cy) in t.chunks:
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            c = (cx + dx, cy + dy)
            if W.can_clear(t, *c) is None and not any(e.get("chunk") == list(c) for e in t.errands.values()):
                d = c[0] * c[0] + c[1] * c[1]
                if best is None or (d, c) < best[0]:
                    best = ((d, c), c)
    return best[1] if best else None


def why_not(rid, kind, state=None):
    """None if this settler can go on this errand now, else why not."""
    from world.town.settlers import settled
    t = state or get_town()
    if kind not in KINDS:
        return "no such errand"
    if not settled(rid):
        return "they don't live in town"
    if rid in t.errands:
        return "they're already out"
    from world.bond_manager import get_bond_manager
    b = get_bond_manager().get(rid)
    if b is not None and b.in_party:
        return "they're with you"
    if out(t) >= slots(t):
        n = slots(t)
        return f"you can only have {n} settler{'s' if n != 1 else ''} out at once for now"
    if kind == "clearing" and clearing_spot(t) is None:
        return "there's no wild land next to yours to clear"
    if kind == "clearing":
        from world.town import economy as E
        from world.town.works import live_wallet
        w = live_wallet()
        if w is not None and w.short(gold=E.clear_gold(t)):
            return f"clearing it costs {E.clear_gold(t)}g, and you're short"
    return None


def send(rid, kind, clock):
    """Send them. None on success, else why not."""
    t = get_town()
    why = why_not(rid, kind, t)
    if why:
        return why
    e = {"kind": kind, "back_at": float(clock) + KINDS[kind]["hours"]}
    if kind == "clearing":
        from world.town import economy as E
        from world.town.works import live_wallet
        w = live_wallet()
        if w is not None:
            w.pay(gold=E.clear_gold(t))
        cx, cy = clearing_spot(t)
        e["chunk"] = [cx, cy]
        t.clearing[f"{cx},{cy}"] = e["back_at"]       # works.tick clears it and pays, as if you'd paid for it
    t.errands[rid] = e
    return None


def _pick_gathered(kind_word, level, n, rng):
    """n of one herb or ore for the party's level (by skill range: level x 5)."""
    from world.gathering_manager import get_gathering_node_manager
    gm = get_gathering_node_manager()
    skill = max(1, int(level) * 5)
    fits = [(mid, d) for mid, d in gm.materials.items()
            if d.get("material_type") == kind_word and d.get("skill_range") and d["skill_range"][0] <= skill]
    if not fits:
        return None
    top = max(d["skill_range"][0] for _m, d in fits)
    near = [mid for mid, d in fits if d["skill_range"][0] >= top - 50] or [m for m, _d in fits]
    return rng.choice(sorted(near)), n


def haul(kind, level, rng=None):
    """What an errand brings back: ({material id: n}, copper)."""
    rng = rng or random.Random()
    k = KINDS[kind]
    got = {g: rng.randint(lo, hi) for g, (lo, hi) in k.get("goods", {}).items()}
    for word, key in (("herb", "herbs"), ("ore", "ore")):
        if key in k:
            pick = _pick_gathered(word, level, rng.randint(*k[key]), rng)
            if pick:
                got[pick[0]] = got.get(pick[0], 0) + pick[1]
    copper = 0
    if "gold" in k:
        copper = int(level) * rng.randint(*k["gold"]) * 10      # level 30 on a supply run: about 2 to 4 gold
    return got, copper


def _parcel(got):
    from world.gathering_manager import get_gathering_node_manager
    from world.market import goods as G
    gm = get_gathering_node_manager()
    out_goods = []
    for mid, n in got.items():
        while n > 0:
            mat = gm.make_material_instance(mid)
            if mat is None:
                break
            take = min(n, int(getattr(mat, "stack_limit", 20) or 20))
            mat.quantity = take
            out_goods.append(G.pack(mat))
            n -= take
    return out_goods


def process(clock, party, mail, rng=None):
    """Bring everyone home whose errand is done, with their parcel in the mail. Returns the rids back."""
    t = get_town()
    if mail is None:
        return []
    from world.mail import Letter
    from world.town.settlers import lines, _name
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    level = int(getattr(hero, "level", 25) or 25)
    back = []
    for rid, e in sorted(t.errands.items()):
        if float(e["back_at"]) > clock:
            continue
        kind = e["kind"]
        words = (lines().get(rid) or {}).get("errand_back") or {}
        said = words.get(kind) or words.get("any") or ""
        if kind == "clearing":
            body = said
            mail.deliver(Letter(_name(rid), "Back from clearing", body=body, kind="letter", sent_at=clock,
                                sender_kind="recruit"))
        else:
            got, copper = haul(kind, level, rng)
            from world.town.happiness import share
            cut = share(rid, t)
            if cut < 1.0:                     # an unhappy settler brings back less (world/town/happiness.py)
                got = {m: max(1, int(n * cut)) for m, n in got.items()}
                copper = int(copper * cut)
            mail.deliver(Letter(_name(rid), f"Back from the {KINDS[kind]['name'].lower()}", body=said,
                                copper=copper, goods=_parcel(got), kind="parcel", sent_at=clock,
                                sender_kind="recruit"))
        del t.errands[rid]
        t.news.append(f"{_name(rid)} has cleared a stretch of wild land." if kind == "clearing"
                      else f"{_name(rid)} is back from the {KINDS[kind]['name'].lower()}.")
        back.append(rid)
    return back
