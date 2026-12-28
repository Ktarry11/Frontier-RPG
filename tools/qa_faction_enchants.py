"""Every faction's shoulder inscriptions and leg wraps (tools/faction_enchants.py; Kyle, 11 Dec 2026).

    PYTHONPATH=. python3 tools/qa_faction_enchants.py

Each faction with a quartermaster sells two shoulder designs and two leg designs, each a blue at Revered and its
stronger purple at Exalted (more of the same, an extra stat, or a small proc with its chance and cooldown). A faction's
four designs are aimed at different kinds of spec ("Lore first but DONT pigeonhole factions into just one type"), no
two designs anywhere share a mix, and every one of the 97 specs has at least three designs it can use. Every scroll
has a scroll icon, a rarity and a price; nobody makes one; the old Plaguelands inscriptions are off the shelves. In
play: a leg wrap needs its standing, goes on legs and nothing else, is used up, and a pet scroll makes the pet hit
harder.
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

#: spec id prefix -> the pet kind it fields (combat/pet_templates.py and the summoning abilities, 11 Dec 2026). Some
#: are talents (Mage's Water Elemental, Druid's treants, Shaman's Feral Spirit, Stormbringer's Air Elemental); the
#: Cultist's two are 30-turn summons.
PET_SPECS = {"hunter": "pet_phys", "ranger": "pet_phys", "witch_hunter": "pet_phys", "tinker_mechanics": "pet_phys",
             "shaman": "pet_phys", "barbarian_ancestry": "pet_phys", "reaper": "pet_phys",
             "warlock": "pet_caster", "necromancer": "pet_caster", "stormbringer_wind": "pet_caster",
             "mage": "pet_caster", "knight_of_xoroth": "pet_caster", "felsworn": "pet_caster", "cultist": "pet_caster",
             "primalist": "pet_hybrid", "druid": "pet_hybrid"}
KIND = {("ranged_dps", "int_caster"): "caster", ("melee_dps", "int_caster"): "int_melee",
        ("healer", "spi_healer"): "healer", ("melee_dps", "agi_physical"): "agi_melee",
        ("ranged_dps", "agi_physical"): "agi_ranged", ("melee_dps", "str_physical"): "str_melee",
        ("tank", "agi_physical"): "agi_tank", ("tank", "str_physical"): "str_tank",
        ("tank", "str_int_hybrid"): "str_int_tank", ("ranged_dps", "agi_int_hybrid"): "agi_int_ranged",
        ("melee_dps", "agi_int_hybrid"): "agi_int_melee", ("ranged_dps", "str_int_hybrid"): "str_int_ranged",
        ("melee_dps", "str_int_hybrid"): "str_int_melee",
        # the Tideweaver (20 Dec 2026) is spirit-led in every spec: its casters wear what casters wear, and its
        # Leviathan, a spell-power tank on stamina and intellect, what the strength and intellect tanks wear
        ("ranged_dps", "str_physical"): "str_melee", ("ranged_dps", "spi_healer"): "caster", ("tank", "spi_healer"): "str_int_tank"}
#: the broad role a kind of spec plays, for "never four of one type"
ROLE = {"caster": "caster", "int_melee": "caster", "str_int_ranged": "caster", "healer": "healer",
        "agi_melee": "physical", "agi_ranged": "physical", "str_melee": "physical", "agi_int_melee": "hybrid",
        "agi_int_ranged": "hybrid", "str_int_melee": "hybrid", "agi_tank": "tank", "str_tank": "tank",
        "str_int_tank": "tank", "pet_phys": "pet", "pet_caster": "pet", "pet_hybrid": "pet"}


def _load(rel):
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def spec_kinds(spec_id, s):
    out = {KIND[(s["role"], s["stat_template"])]}
    out |= {k for p, k in PET_SPECS.items() if spec_id.startswith(p)}
    return out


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
    if sorted(with_shelf - set(FE.DESIGNS)):
        bad.append(f"factions with a quartermaster but no shoulder or leg scrolls: {sorted(with_shelf - set(FE.DESIGNS))}")
    shelved = {i for f in facs.values() for t in ((f.get("rewards") or {}).get("vendor_stock") or {}).values()
               for items in t.values() for i in items if isinstance(i, str)}
    for old in FE.LEGACY:
        if old in shelved:
            bad.append(f"{old} is still on a shelf")
    # four designs a faction: two per slot, never one type
    seen = {}
    for fid, (_line, rows) in FE.DESIGNS.items():
        slots = [r[0] for r in rows]
        if slots.count("shoulder") != 2 or slots.count("legs") != 2:
            bad.append(f"{fid}: wants two shoulder designs and two leg designs")
        roles = {ROLE[r[2][0]] for r in rows}
        if len(roles) < 3:
            bad.append(f"{fid}: its four designs cover only {sorted(roles)}")
        for (slot, title, for_, blue, purple) in rows:
            unknown = [k for k in for_ if k not in FE.FOR]
            if unknown:
                bad.append(f"{fid} {title}: unknown kind {unknown}")
            key = json.dumps(FE.mix(FE._parse(blue)), sort_keys=True)
            if key in seen:
                bad.append(f"{fid} {title} has the same mix as {seen[key]}")
            seen.setdefault(key, f"{fid} {title}")
    # every spec has at least three designs it can use
    count = {}
    for row in FE.designs():
        for k in row[4]:
            count[k] = count.get(k, 0) + 1
    for sid, s in _load("data/items/spec_gear.json").items():
        n = max(count.get(k, 0) for k in spec_kinds(sid, s))
        if n < 3:
            bad.append(f"{sid}: only {n} faction shoulder or leg designs suit it")
    costs = FE._costs()
    worth = lambda st: sum(v * costs.get(k, 1.0) for k, v in st.items())
    for (fid, slot, title, q, sid) in FE.rows():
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
        # no drip stats (Kyle: "Don't do drip stats bro"): every stat carries a real share of the scroll
        total = worth(e["stats"])
        for k, v in e["stats"].items():
            if v * costs.get(k, 1.0) < FE.DRIP * total:
                bad.append(f"{sid}: +{v} {k} is a drip stat ({v * costs.get(k, 1.0):.1f} of {total:.1f} points)")
        pr = e.get("proc")
        if pr and not (pr.get("chance") and pr.get("icd") and pr.get("describe") and
                       f"{pr['chance']}%" in pr["describe"] and "cooldown" in pr["describe"]):
            bad.append(f"{sid}: a proc without its chance, cooldown or words")
        if q == "epic":
            blue = ench["enchants"].get(FE.scroll_id(fid, slot, title, "rare"), {}).get("stats", {})
            if not pr and (not all(e["stats"].get(k, 0) >= v for k, v in blue.items())
                           or worth(e["stats"]) <= worth(blue)):
                bad.append(f"{sid}: the purple isn't stronger than the blue")
            if pr and not all(e["stats"].get(k, 0) >= v for k, v in blue.items()):
                bad.append(f"{sid}: the purple's stats fall under the blue's")
    bad += _in_play()
    return bad


def _in_play():
    bad = []
    import contextlib
    import io
    import faction_enchants as FE
    with contextlib.redirect_stdout(io.StringIO()):
        import pygame
        pygame.init()
        from entities.character import Character
        from entities.loot_generator import LootGenerator
        from world import enchanting as E
        from world.faction_manager import get_faction_manager, reset_faction_manager
        from world.gathering_manager import get_gathering_node_manager
        reset_faction_manager()
        hero = Character(name="Ench", char_class="Warrior", level=60)
        gen = LootGenerator()
        legs = gen.generate_armor_piece("legs", "plate", "str_physical", 60, "rare")
        pads = gen.generate_armor_piece("shoulder", "plate", "str_physical", 60, "rare")
    sid = FE.scroll_id("pale_flame", "legs", "the Pale Watch", "epic")
    scroll = get_gathering_node_manager().make_material_instance(sid)
    scroll.quantity = 2
    hero.add_material(scroll)
    if not E.fits(legs, sid) or E.fits(pads, sid):
        bad.append(f"a leg wrap fits {E.groups_for(pads)} or misses legs {E.groups_for(legs)}")
    ok, msg = E.apply(hero, legs, sid)
    if ok or "Exalted" not in msg:
        bad.append(f"a leg wrap went on without Exalted: {msg}")
    get_faction_manager().award("pale_flame", 999999, "qa")
    ok, msg = E.apply(hero, legs, sid)
    if not ok or E.stats(legs) != E.enchant(sid)["stats"] or hero.get_material_quantity(sid) != 1:
        bad.append(f"the leg wrap didn't go on at Exalted, or wasn't used up: {msg}")
    if scroll.get_rarity_color() != (163, 53, 238):
        bad.append("an Exalted scroll doesn't show purple")
    # a pet scroll: the pet hits harder off its owner's gear
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            from entities.pet import Pet
            from combat.pet_templates import PET_TEMPLATES
            tid = next(t for t, v in PET_TEMPLATES.items() if v.get("pet_type") == "hunter")
            owner = Character(name="Pets", char_class="Hunter", level=60)
            before = Pet("Wolf", tid, owner).attack_power
            pid = FE.scroll_id("orgrimmar", "legs", "the Wolfbond", "rare")
            get_faction_manager().award("orgrimmar", 999999, "qa")
            s2 = get_gathering_node_manager().make_material_instance(pid)
            owner.add_material(s2)
            pants = gen.generate_armor_piece("legs", "mail", "agi_physical", 60, "rare")
            ok, msg = E.apply(owner, pants, pid)
            owner.equipment.slots["legs"] = pants
            after = Pet("Wolf", tid, owner).attack_power
        if not ok or after <= before:
            bad.append(f"a pet scroll didn't make the pet hit harder ({before} -> {after}; {msg})")
    except Exception as ex:          # the check itself must run
        bad.append(f"the pet scroll check couldn't run: {ex!r}")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join(out) or "faction enchants OK")
    sys.exit(1 if out else 0)
