"""Every faction's shoulder inscriptions and leg wraps (tools/faction_enchants.py; Kyle, 11 Dec 2026: "Shoulder
enchants and legs can be from rep, one use items. All around similar strength. Blue at revered and purple at
exhaulted", "For ALL factions").

    PYTHONPATH=. python3 tools/qa_faction_enchants.py

Every faction with a quartermaster sells all five roles on both slots, blue at Revered and purple at Exalted; each
faction mixes its own stats and names its own roles (Kyle: "They should all be different right. Don't cheap out"), at
the same points as every other; a purple is never weaker than its blue on any stat and is worth more; every scroll has
an icon, a rarity and a price; nobody makes one; and in play a leg wrap needs its standing, goes on legs and nothing
else, and is used up.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def _load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def findings():
    import faction_enchants as FE
    bad = []
    ench = _load("data/enchanting/enchants.json")
    mats = _load("data/gathering/materials.json")["materials"]
    facs = _load("data/factions/factions.json")["factions"]
    recipes = _load("data/enchanting/recipes.json")["recipes"]
    made = {(r.get("output") or {}).get("material_id") for r in recipes.values()}
    icons = {v.get("icon_id") for v in mats.values() if v.get("material_type") == "enchant_scroll"}
    if "legs" not in ench["groups"]:
        bad.append("no legs group in enchants.json: run tools/faction_enchants.py")
    with_shelf = {fid for fid, f in facs.items() if ((f.get("rewards") or {}).get("vendor_stock"))}
    missing = sorted(with_shelf - set(FE.WORDS))
    if missing:
        bad.append(f"factions with a quartermaster but no shoulder or leg scrolls: {missing}")
    by_role = {}
    for (fid, slot, role, q, sid) in FE.rows():
        e = ench["enchants"].get(sid)
        m = mats.get(sid)
        if not e or not m:
            bad.append(f"{sid} missing: run tools/faction_enchants.py")
            continue
        tier = "revered" if q == "rare" else "exalted"
        stock = facs[fid]["rewards"]["vendor_stock"]
        if sid not in [i for t in stock.values() for i in t.get(tier, [])]:
            bad.append(f"{sid} isn't on {fid}'s {tier.title()} shelf: run tools/faction_enchants.py")
        if e["group"] != slot or e.get("faction") != fid or e.get("quality") != q:
            bad.append(f"{sid}: wrong group, faction or quality")
        if m.get("rarity") != q or m.get("icon_id") not in icons or not m.get("vendor_price"):
            bad.append(f"{sid}: needs rarity {q}, a scroll icon and a price")
        if sid in made:
            bad.append(f"a formula makes {sid}")
        by_role.setdefault((slot, role, q), set()).add(json.dumps(e["stats"], sort_keys=True))
    # every faction's scroll is worth the same points (tools/qa_enchanting.py holds each to the formula); here: each
    # faction's mix is its own (Kyle: "They should all be different right. Don't cheap out")
    seen = {}
    for fid in FE.WORDS:
        for role in FE.ROLES:
            sh, lg = FE.mix(fid, "shoulder", role), FE.mix(fid, "legs", role)
            if sh == lg:
                bad.append(f"{fid} {role}: the shoulders and the legs give the same mix")
            key = (role, json.dumps(sh, sort_keys=True), json.dumps(lg, sort_keys=True))
            if key in seen:
                bad.append(f"{fid} and {seen[key]} sell the same {role} scrolls")
            seen.setdefault(key, fid)
        titles = [FE.title(fid, r) for r in FE.ROLES]
        if len(set(titles)) != len(titles):
            bad.append(f"{fid}: two roles share a name")
    costs = FE._costs()
    costs["armor"] /= FE.ARMOR_SCALE
    worth = lambda st: sum(v * costs.get(k, 1.0) for k, v in st.items())
    for (fid, slot, role, q, sid) in FE.rows():
        if q != "epic":
            continue
        a = ench["enchants"].get(FE.scroll_id(fid, slot, role, "rare"), {}).get("stats", {})
        b = ench["enchants"].get(sid, {}).get("stats", {})
        if not all(b.get(k, 0) >= v for k, v in a.items()) or worth(b) <= worth(a):
            bad.append(f"{sid}: the purple isn't stronger than the blue")
    bad += _in_play()
    return bad


def _in_play():
    bad = []
    import contextlib
    import io
    with contextlib.redirect_stdout(io.StringIO()):
        import pygame
        pygame.init()
        from entities.character import Character
        from entities.loot_generator import LootGenerator
        from world import enchanting as E
        from world.faction_manager import get_faction_manager, reset_faction_manager
        reset_faction_manager()
        from world.gathering_manager import get_gathering_node_manager
        hero = Character(name="Ench", char_class="Warrior", level=60)
        gen = LootGenerator()
        legs = gen.generate_armor_piece("legs", "plate", "str_physical", 60, "rare")
        pads = gen.generate_armor_piece("shoulder", "plate", "str_physical", 60, "rare")
    sid = "legwrap_oaren_warding_greater"
    scroll = get_gathering_node_manager().make_material_instance(sid)
    scroll.quantity = 2
    hero.add_material(scroll)
    if not E.fits(legs, sid) or E.fits(pads, sid):
        bad.append(f"a leg wrap fits {E.groups_for(pads)} or misses legs {E.groups_for(legs)}")
    ok, msg = E.apply(hero, legs, sid)
    if ok or "Exalted" not in msg:
        bad.append(f"a leg wrap went on without Exalted: {msg}")
    get_faction_manager().award("oaren", 999999, "qa")
    ok, msg = E.apply(hero, legs, sid)
    want = E.enchant(sid)["stats"]
    if not ok or E.stats(legs) != want or hero.get_material_quantity(sid) != 1:
        bad.append(f"the leg wrap didn't go on at Exalted, or wasn't used up: {msg}")
    if scroll.get_rarity_color() != (163, 53, 238):
        bad.append("an Exalted scroll doesn't show purple")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join(out) or "faction enchants OK")
    sys.exit(1 if out else 0)
