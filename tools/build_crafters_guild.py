#!/usr/bin/env python3
"""The Crafters' Guild (docs/crafters_guild.md): Crafter Commendations, the guild's contracts, a desk and a
quartermaster in each of its five halls, and the quartermasters' shelf. Idempotent.

    PYTHONPATH=. python3 tools/build_crafters_guild.py [--check]

Kyle, 7 Dec 2026: "crafting should be on par with raids and people don't need to raid to get raid gear if they can
craft... some kind of 'crafting only' playstyle should be legitimate", "we can have entire crafter paths for rep
too....rather than heroic dungeon grinding", "not JUST for raid, it can be for heroics too etc. ... why not tokens from
crafting. Like crafter commendations", "We can have a crafter's guild too". His answers: halls in Everlook, Booty Bay,
the Undercity, Orgrimmar and Aurelion ("mostly main hubs and neutral ones"); the shelf trades for full T1 tier tokens
and heroic gear and tokens; the weekly cap is a heroic week's; the raid will drop a few bonus patterns (when it opens).

What it is:
  * CONTRACTS (data/quests/callboard_guild.json): callboard notices on the guild's own tab (world/callboard.GUILD_*),
    shown only at a guild desk. Orders for one trade's level 60 work, gathering orders for level 60 goods, and one
    big commission a day. Each is taken once a day. They pay Crafter Commendations, never more than WEEK_CAP a week,
    and a tabard sends each Commendation's worth of rep to its faction, as a heroic boss's kill does.
  * THE SHELF: every Frontier Quartermaster's Heroic line at the same prices, every T0 set token at a heroic piece's
    price, and every T1 set token at three and a half heroic pieces (a full item level 75 T1 set is about six weeks of contracts).
"""
import json
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_recruit_quests as B                      # noqa: E402
from build_specialisation_quests import free_tile     # noqa: E402
from world.zone_keys import zone_key                  # noqa: E402

OUT = ROOT / "data/quests/callboard_guild.json"
AMBIENT = ROOT / "data/npcs/ambient_npcs.json"
VENDORS = ROOT / "data/npcs/vendors.json"
MATS = ROOT / "data/gathering/materials.json"
CUR = "crafter_commendation"
CUR_DEF = {"name": "Crafter Commendation", "material_type": "reagent", "profession": "trade_goods", "tier": "endgame",
           "description": "A brass seal stamped with a hammer, a needle and a mortar, given by the Crafters' Guild for "
                          "contract work. The guild's quartermasters in Everlook, Booty Bay, the Undercity, Orgrimmar "
                          "and Aurelion trade for nothing else.",
           "stack_limit": 500, "vendor_price": 0, "sell_price": 0, "icon_id": CUR}

#: hall -> (vendor id, name, race, gender, variant, anchor npc, board art, greeting)
HALLS = {
    "Everlook": ("cg_everlook", "Guildmaster Fizzla Sprocketwhit", "goblin", "female", 2, "pt_ev_engineering", "goblin",
                 "The guild pays for good work and it pays in Commendations. Bring me enough of them and you can have "
                 "anything on this shelf, raid set tokens included. Nobody has to swing a sword for it."),
    "Booty Bay": ("cg_booty_bay", "Guildmaster Rikko Brassfuse", "goblin", "male", 3, "bootybay_trader", "goblin",
                  "Contracts come in off every ship in the bay, and the guild pays for every one you fill. I'll trade "
                  "your Commendations for anything up there. It's the same gear the heroes bleed for, and it's honest."),
    "Undercity": ("cg_undercity", "Guildmaster Aldous Vey", "forsaken", "male", 2, "fq_undercity", "forsaken",
                  "The dead make very patient crafters, and the guild rewards patience. Commendations buy what's on my "
                  "shelf, and that includes the set tokens the raiders fight over. I'd call that a fair trade."),
    "Orgrimmar": ("cg_orgrimmar", "Guildmaster Gorza Ironhand", "orc", "female", 4, "org_market_jewelcrafter", "orc",
                  "The Horde runs on what its crafters make, and the guild makes sure they're paid for it. Your "
                  "Commendations are good here for heroic gear and for set tokens. You've earned them the hard way."),
    "Aurelion": ("cg_aurelion", "Guildmaster Caelith Morrow", "aetherian", "female", 5, "pt_au_forge", "aetherian",
                 "The houses keep a guild for the crafters who keep the city standing, and I keep its shelf. "
                 "Commendations buy anything on it, set tokens included. I'll be glad to see what you've made."),
}
BOARD_NAME = "Crafters' Guild Contracts"
#: each desk's own last line, so no two read the same
BOARD_LOCAL = {
    "Everlook": "A goblin clerk has stamped every notice twice, once for the guild and once for the Cartel.",
    "Booty Bay": "The desk smells of tar and fish, and the notices are weighted down with a ship's lead.",
    "Undercity": "The ink on the oldest contracts has gone green in the damp, but the seals are still sharp.",
    "Orgrimmar": "Someone's nailed a worn smith's apron to the side, and nobody's dared take it down.",
    "Aurelion": "The contracts are pinned with gold tacks, and each one is signed by a house's steward.",
}
BOARD_GREETING = ("The Crafters' Guild's contract board: work orders from every hall, stamped and numbered. Today's "
                  "contracts are pinned along the front, and every guild desk shows the same.")

CRAFT_TRADES = ("blacksmithing", "leatherworking", "tailoring", "alchemy", "engineering", "woodworking",
                "jewelcrafting", "enchanting", "runecrafting", "cooking")
ORDERS_PER_TRADE = 5
GATHER_ORDERS = 15
COMMISSIONS = 12
RARE = {"herb_black_lotus", "herb_voidpetal", "gem_bloodmoon_diamond"}
PAY = {"order": 4, "gather": 3, "commission": 10}
GOLD = {"order": 19200, "gather": 12000, "commission": 48000}

TABS = [["cloth", "Cloth"], ["leather", "Leather"], ["mail", "Mail"], ["plate", "Plate"], ["jewelry", "Jewelry"],
        ["main_hand", "Main Hand"], ["off_hand", "Off Hand"], ["ranged", "Ranged"]]
LINES = [["heroic", "Heroic"], ["t0", "T0 Tokens"], ["t1", "T1 Tokens"]]

TITLES_ORDER = ["A Guild Order for {trade}", "Wanted at the Guild: {trade}", "{trade} for the Halls",
                "A Contract in {trade}", "Stamped and Numbered: {trade}"]
TITLES_GATHER = ["Raw Goods for the Guild", "The Guild's Storeroom Is Short", "Off the Land for the Halls",
                 "A Gatherer's Contract", "Stock for the Workshops"]
TITLES_COMMISSION = ["A Guild Commission", "The Big Contract", "A Commission from the Halls",
                     "The Guildmaster's Order", "A Full Commission"]
DESC = [
    "The Crafters' Guild has stamped this one twice, which means somebody important wants it: {list}. It's level sixty "
    "work, and the guild won't take anything less than right. Hand the lot in at any guild desk. The guild pays in "
    "Commendations, and it keeps an honest ledger. Wear a tabard and the guild sends word of your work to its people "
    "too.",
    "A clerk's neat hand lists exactly what the halls need: {list}. The guild's workshops have run short, and the "
    "orders keep coming in. Any guild desk will take it. You'll be paid in Commendations the moment it's counted. "
    "If you're wearing a tabard, the guild makes sure its faction hears who did the work.",
    "This order came in from the guild's other halls, and it's been waiting a day already: {list}. Nobody asks how "
    "you came by it, only that it's sound. Bring it to any guild desk. The Commendations are counted out on the spot. "
    "A tabard on your back means the guild puts in a good word with its faction as well.",
    "The guild's ledger shows a gap, and this notice is how it plans to fill it: {list}. It's the kind of work the "
    "halls trust only to a crafter who knows the trade. Any guild desk will take it in. The pay is Commendations, and "
    "the guild has never been late with them. Wear a tabard and its faction gets told about you too.",
]
DESC_COMMISSION = [
    "A long commission with the guildmaster's own seal at the bottom: {list}. Some of it's off the land and some of "
    "it's off a workbench, and the guild needs every piece. It goes in whole or not at all, at any guild desk. The "
    "Commendations on this one are well over the usual. A tabard sends word of it to that faction as well.",
    "The halls have pooled their orders into one big contract: {list}. It's a week's worth of shortages, and the "
    "guild would rather one good crafter filled it than ten careless ones. Bring the whole bundle to any guild desk. "
    "The pay is the best on the board. Your tabard's faction will hear about it too.",
]
ACCEPT = [
    "Make it or gather it, then bring it to any guild desk. The desk takes it out of your bags when you hand it in, so "
    "keep anything you're wearing well clear of it.",
    "Any guild desk will take this one. It comes out of your bags when you hand it in, so don't wear what you mean to "
    "deliver.",
    "Take your time with it, because the guild only pays for sound work. Any guild desk will count it in.",
]
ACCEPT_COMMISSION = ("It's a big one, so it goes in whole or not at all. Any guild desk will take the bundle, and the "
                     "desk takes it out of your bags when you do.")
TURN_IN = [
    "That's all of it, and the guild's clerk can't find a fault in it. Your Commendations are stamped and waiting.",
    "The guild's ledger is square again, and that's down to you. Here are your Commendations, counted twice.",
    "It's good work, and the halls will put it to use by tonight. Your Commendations are under the desk.",
]
TURN_IN_COMMISSION = ("That's the whole commission, and it's right down to the last piece. The guildmaster will want "
                      "to know your name. Your Commendations are waiting, and there are a lot of them.")


def _trade_name(t):
    return t.replace("_", " ").title()


def _postgame_ok():
    """Material ids a level 60 crafter can actually get: the pre-60 ladders' top (skill 300 and under), the heroic
    two rungs, Mulgore's own, and what they're processed into. Not the staged rungs."""
    from entities.material_tiers import LEVEL60_TOP, is_postgame
    import build_mulgore_t1 as T1
    mats = json.loads(MATS.read_text(encoding="utf-8"))["materials"]
    ok = set(T1.MATERIALS)
    for ids in LEVEL60_TOP.values():
        ok.update(ids)
    for mid in list(ok):
        base = mid.split("_", 1)[1] if "_" in mid else mid
        for stem in (base, base.replace("_tree", "").replace("_stump", "")):
            for pre in ("bar_", "bolt_", "plank_"):
                if pre + stem in mats:
                    ok.add(pre + stem)
    for mid, d in mats.items():
        sr = d.get("skill_range") or [0]
        if sr[0] <= 300 and not is_postgame(mid, mats):
            ok.add(mid)
    return ok, mats


def _goods_pools(floor=280):
    """(crafted, gathered): crafted is {trade: [(target, label)]} of level 60 trainer work made only from things a
    crafter can get; gathered is [(target, label)] of level 60 raw goods."""
    from world.recipe_manager import _load_all_recipes
    ok, mats = _postgame_ok()
    crafted = {t: [] for t in CRAFT_TRADES}
    seen = set()
    for rid, (prof, r) in sorted(_load_all_recipes().items()):
        if prof not in crafted or r.get("source", "trainer") != "trainer" or rid.startswith("_") or "kit" in rid:
            continue
        sk = int(r.get("skill_required") or 0)
        if not (250 if prof == "runecrafting" else floor) <= sk <= 325:     # runes top out under 280
            continue
        if any(i in mats and i not in ok for i in (r.get("inputs") or {})):
            continue
        out = r.get("output") or {}
        kind = out.get("kind")
        if kind in ("armor", "weapon", "fixed"):
            name = (out.get("item") or {}).get("name") or r.get("name")
            target = "gear:" + name
        elif kind == "consumable" and out.get("consumable_id"):
            target, name = "con:" + out["consumable_id"], r.get("name")
        elif kind == "material" and out.get("material_id") and "upgrade" not in out["material_id"]:
            target, name = "mat:" + out["material_id"], r.get("name")
        else:
            continue
        if target in seen:
            continue
        seen.add(target)
        crafted[prof].append((target, f"{name} ({_trade_name(prof)})", kind in ("armor", "weapon", "fixed")))
    gathered = []
    prof_name = {"ore": "Mining", "herb": "Herbalism", "leather": "Skinning", "cloth": "Cloth", "wood": "Woodcutting",
                 "fish": "Fishing", "gem": "Mining"}
    for mid in sorted(ok):
        d = mats.get(mid) or {}
        if mid in RARE or d.get("material_type") == "gem":
            continue                       # a rare find by the dozen isn't an order, it's a month
        if d.get("material_type") in prof_name and (d.get("skill_range") or [0])[0] >= 275:
            gathered.append((f"mat:{mid}", f"{d['name']} ({prof_name[d['material_type']]})"))
    return crafted, gathered


def _count(rng, gear, raw=False):
    if gear:
        return rng.randint(1, 2)
    return rng.randint(8, 14) if raw else rng.randint(3, 6)


def _listing(objs):
    parts = [f"{o['count']} {o['label'].rsplit(' (', 1)[0]}" for o in objs]
    return ", ".join(parts[:-1]) + " and " + parts[-1] if len(parts) > 1 else parts[0]


def _quest(qid, title, kind, objs, rng, trade=None):
    desc_pool = DESC_COMMISSION if kind == "commission" else DESC
    return {
        "quest_id": qid, "title": title, "giver_npc_id": "callboard", "turn_in_npc_id": "callboard",
        "zone": "everlook", "level_min": 60, "level_max": 60,
        "description": rng.choice(desc_pool).format(list=_listing(objs)),
        "objectives": [{"type": "fetch", **o} for o in objs],
        "accept_text": ACCEPT_COMMISSION if kind == "commission" else rng.choice(ACCEPT),
        "turn_in_text": TURN_IN_COMMISSION if kind == "commission" else rng.choice(TURN_IN),
        "repeatable": True, "reward_gold": GOLD[kind], "reward_exp": 0,
        "callboard": {"tab": "guild", "band": kind, "trade": trade, "commendations": PAY[kind],
                      **({"bundle": "commission"} if kind == "commission" else {})}}


def contracts(bad):
    rng = random.Random(20261207)
    crafted, gathered = _goods_pools()
    out = []
    for trade in CRAFT_TRADES:
        pool = crafted[trade]
        if len(pool) < 2:
            bad.append(f"{trade}: only {len(pool)} level 60 recipes to order")
            continue
        for i in range(ORDERS_PER_TRADE):
            picks = rng.sample(pool, 2)
            objs = [{"target": t, "count": _count(rng, g), "label": lab} for t, lab, g in picks]
            out.append(_quest(f"cg_{trade}_{i + 1}", rng.choice(TITLES_ORDER).format(trade=_trade_name(trade)),
                              "order", objs, rng, trade))
    for i in range(GATHER_ORDERS):
        picks = rng.sample(gathered, 2)
        objs = [{"target": t, "count": _count(rng, False, True), "label": lab} for t, lab in picks]
        out.append(_quest(f"cg_gather_{i + 1}", rng.choice(TITLES_GATHER), "gather", objs, rng))
    for i in range(COMMISSIONS):
        trades = rng.sample([t for t in CRAFT_TRADES if len(crafted[t]) >= 1], 2)
        objs = []
        for t in trades:
            tgt, lab, g = rng.choice(crafted[t])
            objs.append({"target": tgt, "count": _count(rng, g), "label": lab})
        for tgt, lab in rng.sample(gathered, 2):
            objs.append({"target": tgt, "count": _count(rng, False, True), "label": lab})
        out.append(_quest(f"cg_commission_{i + 1}", rng.choice(TITLES_COMMISSION), "commission", objs, rng))
    for q in out:
        bad += B._text_problems(f"{q['quest_id']} description", q["description"], desc=True)
        bad += B._text_problems(f"{q['quest_id']} accept", q["accept_text"])
        bad += B._text_problems(f"{q['quest_id']} turn in", q["turn_in_text"])
    return out


def desks(bad):
    zm, pm = B._world()
    amb = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads(VENDORS.read_text(encoding="utf-8"))["vendors"]
    by_id = {r["npc_id"]: r for r in amb["npcs"]}
    for v in vendors:
        by_id.setdefault(v.get("vendor_id"), v)
    boards, qms = [], []
    for hall, (vid, name, race, gender, var, anchor, art, greet) in HALLS.items():
        t = B._tilemap(zm, hall)
        if t is None:
            bad.append(f"no town {hall}")
            continue
        k = zone_key(hall)
        nid = "callboard_guild_" + k
        a = by_id.get(anchor)
        if a is None:
            bad.append(f"{hall}: no anchor {anchor}")
            continue
        occ = {(r["x"], r["y"]) for r in amb["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != nid}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k and v["vendor_id"] != vid}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        old = by_id.get(nid)
        if old and free_tile(t, old["x"], old["y"], occ, portals):
            spot = (old["x"], old["y"])
        else:
            spot = B._near_free(t, a["x"] + 3, a["y"] + 2, occ, portals)
        if spot is None:
            bad.append(f"{hall}: no free tile for the desk")
            continue
        occ.add(spot)
        boards.append({"npc_id": nid, "name": BOARD_NAME, "zone": k, "x": spot[0], "y": spot[1],
                       "greeting": BOARD_GREETING + " " + BOARD_LOCAL[hall], "prop": f"assets/buildings/cb_board_{art}.png", "facing": "down",
                       "is_callboard": True, "guild_board": True})
        oldq = by_id.get(vid)
        if oldq and free_tile(t, oldq["x"], oldq["y"], occ, portals):
            qspot = (oldq["x"], oldq["y"])
        else:
            qspot = B._near_free(t, spot[0] + 2, spot[1], occ, portals)
        if qspot is None:
            bad.append(f"{hall}: no free tile for the quartermaster")
            continue
        bad += B._text_problems(f"{vid} greeting", greet)
        qms.append(dict(vendor_id=vid, name=name, zone=k, x=qspot[0], y=qspot[1], tile_sprite="npc",
                        buys_from_player=False, faction="neutral", gear_level=60, sells_gear=False, race=race,
                        gender=gender, appearance_variant=var, facing="down", greeting=greet))
    return boards, qms, amb


def shelf():
    """[(sells id, price, line, tab)]."""
    sys.path.insert(0, str(ROOT / "tools"))
    from build_heroic_rewards import HEROIC_PRICE
    # Kyle, 7 Dec 2026: T1 went to item level 75, and "crafting reward should be hard earned and slow": a T1 token is
    # three and a half heroic pieces, so a full set is about six weeks of contracts at the weekly cap
    T1_PRICE = {k: int(round(v * 3.5)) for k, v in HEROIC_PRICE.items()}
    from world.vendor_stock import resolve_vendor_item
    vd = json.loads(VENDORS.read_text(encoding="utf-8"))["vendors"]
    fq = next(v for v in vd if v["vendor_id"] == "fq_orgrimmar")
    rows = []
    for sid in fq["sells"]:
        if fq.get("line_by_id", {}).get(sid) != "heroic":
            continue
        item = resolve_vendor_item(sid)
        if item is None:
            continue
        slot = getattr(item, "slot", None)
        tab = ("jewelry" if slot in ("neck", "ring", "back", "trinket") else slot
               if slot in ("main_hand", "off_hand", "ranged") else getattr(item, "armor_type", None) or "jewelry")
        rows.append((sid, fq["barter"]["prices"][sid], "heroic", tab))
    toks = json.loads((ROOT / "data/items/set_tokens.json").read_text(encoding="utf-8"))["tokens"]
    for tid, t in sorted(toks.items()):
        tier = t.get("tier", "T0").lower()
        price = (T1_PRICE if tier == "t1" else HEROIC_PRICE).get(t["slot"], 20)
        rows.append((f"token:{tid}", price, tier, t["armor_type"]))
    return rows


def write_currency():
    mats = json.loads(MATS.read_text(encoding="utf-8"))
    mats["materials"][CUR] = dict(CUR_DEF)
    MATS.write_text(json.dumps(mats, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    from PIL import Image, ImageEnhance
    for src, dst in (("assets/gathering_nodes/reagents/frontier_mark.png", f"assets/gathering_nodes/reagents/{CUR}.png"),
                     ("assets/icons/ui/frontier_mark.png", f"assets/icons/ui/{CUR}.png")):
        if (ROOT / dst).exists() and "--recolour" not in sys.argv:
            continue                       # Kyle's own art replaces this stand-in; don't paint over it
        im = Image.open(ROOT / src).convert("RGBA")
        r, g, b, a = im.split()
        grey = Image.merge("RGB", (r, g, b)).convert("L")
        # only if Kyle's seal (tools/slice_crafters_guild_icons.py) is missing: the Frontier Mark in verdigris brass
        brass = Image.merge("RGB", (grey.point(lambda v: int(v * 0.78)), grey.point(lambda v: min(255, int(v * 1.0) + 6)),
                                    grey.point(lambda v: int(v * 0.72))))
        brass = ImageEnhance.Contrast(brass).enhance(1.12)
        Image.merge("RGBA", (*brass.split(), a)).save(ROOT / dst)


def main():
    check = "--check" in sys.argv
    bad = []
    qs = contracts(bad)
    boards, qms, amb = desks(bad)
    rows = shelf()
    if bad:
        print(f"FAILED ({len(bad)}):")
        for b in bad:
            print("  -", b)
        return 1
    print(f"Crafters' Guild: {len(qs)} contracts, {len(boards)} desks, {len(qms)} quartermasters, "
          f"{len(rows)} on the shelf")
    if check:
        return 0
    OUT.write_text(json.dumps({"_about": "The Crafters' Guild's contracts (world/callboard.GUILD_*). Built by "
                                         "tools/build_crafters_guild.py; edit that, not this.",
                               "quests": qs}, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    amb["npcs"] = [r for r in amb["npcs"] if not r.get("guild_board")] + boards
    AMBIENT.write_text(json.dumps(amb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    vd = json.loads(VENDORS.read_text(encoding="utf-8"))
    vd["vendors"] = [v for v in vd["vendors"] if not v["vendor_id"].startswith("cg_")]
    for q in qms:
        vd["vendors"].append(dict(q, sells=[r[0] for r in rows], tabs=TABS, shelf="frontier", lines=LINES,
                                  line_by_id={r[0]: r[2] for r in rows},
                                  barter={"currency": CUR, "name": "Crafter Commendations", "icon": CUR,
                                          "default": 20, "prices": {r[0]: r[1] for r in rows}}))
    VENDORS.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_currency()
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
