#!/usr/bin/env python3
"""Crafting 325 to 350 (tools/build_thunvald_crafting.py): shut until Thunvald's open, and all there when it is.

    PYTHONPATH=.:tools python3 tools/qa_thunvald_crafting.py
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
os.chdir(ROOT)
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)

    with contextlib.redirect_stdout(io.StringIO()):
        import build_thunvald_crafting as B
        from entities import material_tiers as T, recipe_drops
        from entities.character import Character
        from entities.item_budget import budget_ratio
        from world import profession_manager as PM, raid_craft as RC, raid_tiers, recipe_finds, recipe_manager as R, zone_gates as Z
        from world.crafting_sources import obtainable
        from world.gathering_manager import get_gathering_node_manager
        from world.material_sources import lines
        from entities.boss_loot import _item_from_def as made
    raid_tiers.beaten = lambda *a, **k: False
    every = R._load_all_recipes()
    ours = {rid: v for rid, v in every.items() if v[1].get("needs_zone") == "Skarhavn"}
    # the eleven factions' own patterns (tools/build_thunvald_factions.py, held to qa_faction_rewards): only their quartermasters have those
    for rid in [r for r in ours if r.startswith("rep_")]:
        check(rid not in recipe_drops._thunvald() and rid not in recipe_drops.eligible(60), f"{rid}: a quartermaster's pattern drops off something")
        ours.pop(rid)
    import build_retaliation as BR
    for rid in [r for r in ours if r.startswith(("fa_", "fishm_"))]:          # First Aid's and the fish: tools/qa_first_aid.py, tools/qa_fishing.py
        ours.pop(rid)
    for rid in ["rc_rune_retaliation_4", "rc_rune_flinch_4", "ench_weapon_and_one_back", "jc_cut_spiteful_wyrmheart_ruby", "jc_cut_grudging_ebon_spinel", "alch_ret_elixir_slammed_door", *(f"ench_{g}_stormborn_retaliation" for g in BR.SCROLL_SLOTS)]:
        check(ours.pop(rid, None) is not None, f"{rid} isn't Thunvald's (tools/build_retaliation.py)")
    check(len(ours) == len(B.GEAR) + len(B.PROCESS) + 1 + len(B.ENCHANTS) + len(B.RECIPES) + len(B.RUNES) + 12 + 40, f"{len(ours)} recipes marked as Thunvald's")
    trades = sorted({p for p, _r in ours.values()})
    with contextlib.redirect_stdout(io.StringIO()):
        who = Character(name="QA", char_class="Warrior", level=60)
    who.known_professions = list(trades)
    who.profession_skills = {t: 325 for t in trades}
    who.profession_tiers = {t: 4 for t in trades}

    def taught(t):
        return {o["recipe_id"] for o in PM.recipe_offers(who, t)}

    for t in trades:
        check(not taught(t) & set(ours), f"{t}: taught before Thunvald's open")
        check(not [r for r in PM.offers(who, t) if r["kind"] == "advance"], f"{t}: Grandmaster's offered before Thunvald's open")
    check("Skarhavn" not in " ".join(sum((lines(m) for m in ("ore_thorium", "ore_stormveined", "herb_starpetal_bloom", "herb_dreamfoil", "wood_sylvanheart_tree", "ore_sunforged_gold")), [])), "a tooltip names a country that's shut")
    raid_tiers.beaten = lambda *a, **k: True
    for t in trades:
        up = [r for r in PM.offers(who, t) if r["kind"] == "advance"]
        check(up and up[0]["enabled"] and "350" in up[0]["sub"], f"{t}: no Grandmaster to train")
        who.profession_tiers[t], who.profession_skills[t] = 5, 350
        check(who.profession_cap(t) == 350, f"{t}: the cap's {who.profession_cap(t)}")
        want = {rid for rid, (p, r) in ours.items() if p == t and r["source"] == "trainer"}
        check(want and want <= taught(t), f"{t}: not taught: {sorted(want - taught(t))}")
    can, mats, pool = obtainable(), get_gathering_node_manager(), {rid for _s, rid in recipe_drops._pool()}
    names = {}
    for rid, (_p, r) in ours.items():
        check(all(i in can for i in r["inputs"]), f"{rid}: {[i for i in r['inputs'] if i not in can]} can't be had")
        check(all(mats.get_material_def(i) for i in r["inputs"]), f"{rid}: an input that isn't a material")
        check(325 <= r["skill_required"] <= 350, f"{rid}: skill {r['skill_required']}")
        if r["source"] != "trainer" and not r.get("found_on"):          # it turns up on anybody up there, and on nobody down here
            check(rid in recipe_drops._thunvald() and rid not in recipe_drops.eligible(60), f"{rid}: nobody has it, or somebody down here does")
        elif r["source"] != "trainer":
            check(Z.sealed is not None and recipe_finds.data()["creatures"].get(r["found_on"]) == rid, f"{rid}: {r['found_on']} doesn't have it")
            check(rid not in pool, f"{rid}: any monster could drop it")
        it = r["output"].get("item")
        if it:
            ratio = budget_ratio(it)
            check(ratio is None or .8 <= ratio <= 1.25, f"{rid}: {ratio} of the curve")
            check((ROOT / f"assets/icons/gear/{it['icon_id']}.png").exists(), f"{rid}: no picture")
            check(it["name"] not in names, f"{it['name']}: twice")
            names[it["name"]] = 1
            if it["rarity"] == "epic":
                x = made(it)
                x.is_crafted = True
                check(RC.can_be_raised(x) and RC.skill_for(x) == 350 and RC.cost(x)[1] >= 6, f"{rid}: embers {RC.can_be_raised(x)} {RC.cost(x)}")
    # what comes off people and beasts there, and what grows
    from entities import cloth_drops, skinning_drops
    rng = random.Random(3)
    for z in ("Skarhavn", "Kongsfall", "The Night Hall", "Himmelhval"):
        T.set_active_zone(z)
        check({"cloth_stormweave", "cloth_titanweave", "cloth_ghostgauze"} <= {cloth_drops._pick_material(60, rng, False) for _ in range(120)}, f"{z}: a cloth that nobody drops")
        check({"leather_behemoth", "leather_frostwyrm", "leather_thunderlizard"} <= {skinning_drops._pick_material(60, rng, False) for _ in range(120)}, f"{z}: a hide that's off nothing")
    for z in ("Durotar", "Mulgore", None):
        T.set_active_zone(z)
        check(not {"cloth_stormweave", "cloth_titanweave", "cloth_ghostgauze", "leather_behemoth", "leather_frostwyrm", "leather_thunderlizard"} & {f(60, rng, h) for f in (cloth_drops._pick_material, skinning_drops._pick_material) for h in (0, 1) for _ in range(150)}, f"{z}: Thunvald's cloth or hide turned up")
    T.set_active_zone(None)
    for z in B.COUNTRIES:
        t = (mats.node_pools.get(mats._zone_key(z)) or {}).get("table", {})
        ores, herbs = set(t) & {m for m, _w, _n in B.GROWS if m.startswith("ore_")}, set(t) & {m for m, _w, _n in B.GROWS if m.startswith("herb_")}
        check(len(ores) >= 2 and len(herbs) >= 2, f"{z}: {ores} and {herbs}")
    for z, p in mats.node_pools.items():
        for m in p.get("table", {}):
            check(mats.get_material_def(m), f"{z}: {m} isn't a material")
            check(m not in {g[0] for g in B.GROWS} or z in {mats._zone_key(c) for c in B.COUNTRIES}, f"{z}: has {m}")
    print(f"{len(ours)} recipes in {len(trades)} trades, {len(names)} pieces")
    for b in bad:
        print("  -", b)
    print("Thunvald's crafting: OK" if not bad else f"FAIL ({len(bad)})")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
