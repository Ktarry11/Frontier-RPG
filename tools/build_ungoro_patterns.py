#!/usr/bin/env python3
"""Un'Goro's crafting: seven materials off things that live in the crater, and twenty six recipes made with them.
Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_ungoro_patterns.py

It places its own patterns in data/professions/recipe_finds.json; don't follow it with tools/build_recipe_finds.py.

Kyle, 21 Dec 2026: "we need to ensure crafting is keeping up with everything we build." Counted that day, the thinnest
trades from skill 275 to 299 were blacksmithing, engineering, cooking and alchemy, so those four get the most. Every
recipe is skill 250 to 295 and makes something a crafter wears or drinks at 50 to 56. Twenty two are found, one a rare or
a boss ("found_on", world/recipe_finds.py), and four are taught by any trainer so the materials are worth picking up from
the first day. tools/qa_dropped_materials.py checks that a new zone's materials have recipes that use them.
"""
import json
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_faction_rewards as BFR  # noqa: E402
import build_sea_patterns as SP  # noqa: E402
import build_sea_recipes as SR  # noqa: E402

A, W = "armor", "weapon"
RED, BLUE, GREEN, YELLOW = ("ug_red_power_crystal", "ug_blue_power_crystal", "ug_green_power_crystal",
                            "ug_yellow_power_crystal")
TAR, HIDE, PETAL = "ug_jungle_tar", "ug_devilsaur_hide", "ug_bloodpetal"


def mat(name, price, desc):
    return {"name": name, "material_type": "mob_reagent", "profession": "trade_goods", "tier": "late", "stack_limit": 20,
            "sell_price": price, "source": "drop", "description": desc}


MATERIALS = {
    RED: mat("Red Power Crystal", 420, "A red crystal grown at the foot of a Titan pylon. It's warm, and it hums when there's "
             "another one in the room."),
    BLUE: mat("Blue Power Crystal", 420, "A blue crystal grown at the foot of a Titan pylon. It's cold enough to keep milk by."),
    GREEN: mat("Green Power Crystal", 420, "A green crystal grown at the foot of a Titan pylon. Moss likes to sit on it."),
    YELLOW: mat("Yellow Power Crystal", 420, "A yellow crystal grown at the foot of a Titan pylon. It lights up when you're "
                "about to be late for something."),
    TAR: mat("Jungle Tar", 380, "A lump of live tar from the Lakkari pits. Wrap it well, because it wanders."),
    HIDE: mat("Devilsaur Hide", 900, "A slab of black hide as thick as a doorstep. It'll turn a spear, and most needles."),
    PETAL: mat("Bloodpetal Bloom", 400, "The head of a bloodpetal with its teeth taken out. It's still trying to chew."),
}
#: what drops what: (creature names, material, chance)
CRYSTAL_BEARERS = ["Basin Sorting Drone", "Pylon Sorting Drone", "Garden Sorting Drone", "Hall Drone", "Way-Down Keeper",
                   "Gallery Keeper", "Stone Assessor", "Nursery Attendant", "Glass Crawler"]
BIG_BEASTS = ["Crater Devilsaur", "Run Devilsaur", "Ridge Devilsaur", "Young Tyrant"]
TARRY = ["Lakkari Tar Lurker", "Lakkari Tar Beast", "Cinder Tar Beast", "Seep Lurker", "Seep Crawler", "Burning Tar Crawler"]
FLOWERS = ["Bloodpetal Lasher", "Bloodpetal Snapper", "Lamplit Bloodpetal"]
DROPS = [(CRYSTAL_BEARERS, c, 0.14) for c in (RED, BLUE, GREEN, YELLOW)] + \
        [(BIG_BEASTS, HIDE, 0.55), (TARRY, TAR, 0.45), (FLOWERS, PETAL, 0.45)]

TIER = {"blacksmithing": "thorium", "engineering": "thorium", "jewelcrafting": "thorium", "leatherworking": "rugged",
        "tailoring": "soulcloth", "woodworking": "starleaf"}
#: (id, trade, name, slot, kind, type, identity, item level, skill, inputs, who has it or None for a trainer, flavour)
GEAR = [
    ("ugp_crystal_edged_greatsword", "blacksmithing", "Crystal-Edged Greatsword", "main_hand", W, "sword_2h", "strength_crit", 55, 272,
     {"bar_thorium": 12, RED: 4, "flux_strong": 2}, "Blackmouth", "A strip of red crystal's set along each edge. It hums a little "
     "higher when it's about to hit something."),
    ("ugp_power_crystal_warhelm", "blacksmithing", "Power-Crystal Warhelm", "head", A, "plate", "tank", 56, 276,
     {"bar_thorium": 10, GREEN: 4, "flux_strong": 2}, "Drone Forty", "The crystal over the brow glows whenever something large is "
     "behind you, which makes it hard to relax in."),
    ("ugp_pylon_blue_gauntlets", "blacksmithing", "Pylon-Blue Gauntlets", "hands", A, "plate", "plate_healer", 58, 282,
     {"bar_thorium": 8, BLUE: 4, "flux_strong": 2}, "Pebblecount", "They're cold inside, and people with fevers keep asking you to "
     "hold their heads."),
    ("ugp_stegoplate_shield", "blacksmithing", "Stegoplate Shield", "off_hand", W, "shield", "shield_tank", 54, 268,
     {"bar_thorium": 8, TAR: 3, YELLOW: 2}, None, "It's one plate off a stegodon's back in a thorium rim. The stegodon had plenty."),
    ("ugp_slagheart_hammer", "blacksmithing", "Slagheart Hammer", "main_hand", W, "mace_1h", "strength", 59, 288,
     {"bar_thorium": 10, RED: 3, TAR: 2, "flux_strong": 2}, "Gutterflame", "Tap it on a stone and it rings for a full minute, and the "
     "dog leaves."),
    ("ugp_tar_sealed_longrifle", "engineering", "Tar-Sealed Longrifle", "ranged", W, "gun", "hunter", 55, 274,
     {"bar_thorium": 6, TAR: 6, "part_precision_sight": 1, "part_wooden_stock": 1}, "The Swallowed", "You can fire it underwater. "
     "Somebody's plainly had to."),
    ("ugp_drones_eye_monocle", "engineering", "Drone's-Eye Monocle", "head", A, "cloth", "precise_caster", 58, 284,
     {BLUE: 4, YELLOW: 4, "part_precision_sight": 1, "bar_thorium": 2}, "The Twin Weights", "It puts a little mark over everybody "
     "you look at. You've stopped looking in mirrors."),
    ("ugp_plume_walkers_goggles", "engineering", "Plume-Walker's Goggles", "head", A, "leather", "assassin", 59, 288,
     {RED: 4, TAR: 4, "part_glass_lens": 2, "leather_rugged": 4}, "Clinkerback", "Smoked glass and a tar seal. They keep the ash out "
     "and the sweat in."),
    ("ugp_pylon_regulator", "engineering", "Pylon Regulator", "trinket", A, "accessory", "haste_caster", 57, 280,
     {RED: 2, BLUE: 2, GREEN: 2, YELLOW: 2, "part_resonant_core": 1, "bar_arcanite": 2}, "The Intake Warden", "There's one crystal "
     "in each corner. If you line all four up, it asks you a question."),
    ("ugp_devilsaur_gauntlets", "leatherworking", "Devilsaur Gauntlets", "hands", A, "leather", "rogue_crit", 58, 286,
     {HIDE: 6, "leather_rugged": 6, "thread_silken": 2}, "Uhk'loc's Heir", "Old Tarrow's own pattern. He says the trick is to be "
     "rude to the hide until it gives up."),
    ("ugp_devilsaur_leggings", "leatherworking", "Devilsaur Leggings", "legs", A, "leather", "rogue_crit", 58, 290,
     {HIDE: 10, "leather_rugged": 8, "thread_silken": 3}, "Kilnback", "They creak when you sit down, and nobody's ever laughed "
     "about it twice."),
    ("ugp_frillback_hauberk", "leatherworking", "Frillback Hauberk", "chest", A, "mail", "hunter_crit", 55, 274,
     {HIDE: 5, "leather_rugged": 10, "bar_thorium": 2}, "Rampart", "The shoulders flare out like a frill. It's meant to make you "
     "look bigger, and it does."),
    ("ugp_mossback_boots", "leatherworking", "Mossback Wading Boots", "feet", A, "leather", "mender", 56, 280,
     {TAR: 4, GREEN: 3, "leather_mossback": 6}, "Moss-and-Lantern", "Tar on the outside, moss on the inside. Your feet have never "
     "been so happy."),
    ("ugp_hawk_feather_robe", "tailoring", "Hawk-Feathered Robe", "chest", A, "cloth", "caster_crit", 55, 274,
     {"bolt_soulcloth": 10, YELLOW: 4, "thread_silken": 3}, "Two Sisters' Mother", "The feathers lie flat until you're angry."),
    ("ugp_lamp_moth_slippers", "tailoring", "Lamp-Moth Slippers", "feet", A, "cloth", "high_healer", 57, 282,
     {"bolt_soulcloth": 7, GREEN: 3, PETAL: 2}, "The Glasswing Matron", "They glow, faintly, so you can always find them in the "
     "morning."),
    ("ugp_magnolia_staff", "woodworking", "Magnolia Staff", "main_hand", W, "staff", "healer", 55, 272,
     {"plank_starleaf": 10, PETAL: 4, "resin": 2}, "Grandmother Simmer", "It's cut from a tree nobody's seen in leaf for sixty six "
     "million years, and it flowers in spring."),
    ("ugp_wing_spine_longbow", "woodworking", "Wing-Spine Longbow", "ranged", W, "bow", "marksman", 56, 278,
     {"plank_starleaf": 8, HIDE: 2, "resin": 2}, "The Long Shadow", "The limbs come off the longest finger of the largest thing that "
     "ever flew."),
    ("ugp_four_crystal_pendant", "jewelcrafting", "Four-Crystal Pendant", "neck", A, "accessory", "caster", 57, 280,
     {RED: 1, BLUE: 1, GREEN: 1, YELLOW: 1, "bar_thorium": 3}, "Curator Threnn", "Each crystal thinks it's the important one."),
    ("ugp_fly_in_tar_ring", "jewelcrafting", "Fly-in-Tar Ring", "ring", A, "accessory", "agility", 54, 266,
     {TAR: 4, "bar_thorium": 2}, None, "There's a fly in it. It landed there this morning."),
]


def _c(cid, name, ctype, level, desc, **kw):
    return dict(SR._c(cid, name, ctype, desc, **kw), required_level=level)


ELIXIRS = [
    _c("ug_elixir_open_bloom", "Elixir of the Open Bloom", "elixir", 50, "+44 Healing Power for 30 minutes. Battle elixir: one at a "
       "time.", buff_category="battle", sell_price=360, stat_bonuses={"healing_power": 44}),
    _c("ug_elixir_thick_hide", "Elixir of Thick Hide", "elixir", 53, "+22 Stamina for 30 minutes. Guardian elixir: one at a time.",
       buff_category="guardian", sell_price=380, stat_bonuses={"stamina": 22}),
    _c("ug_elixir_power_crystal", "Power-Crystal Tonic", "elixir", 54, "+26 Spell Power for 30 minutes. Battle elixir: one at a time.",
       buff_category="battle", sell_price=400, stat_bonuses={"spell_power": 26}),
]
MEALS = [
    _c("ug_meal_dinosaur_steak", "Dinosaur Steak", "meal", 50, "It hangs off both sides of the plate. Restores health over 30 seconds "
       "while you rest, and leaves you well fed (+16 Stamina, +16 Attack Power) for 30 minutes.", effect_value=1800,
       effect_duration=30, cooldown_seconds=2, sell_price=110, buff_category="food", stat_bonuses={"stamina": 16, "attack_power": 16}),
    _c("ug_meal_very_large_chicken", "Very Large Chicken Dinner", "meal", 52, "Hanno's recipe, and he won't hear another word about "
       "it. Restores health over 30 seconds while you rest, and leaves you well fed (+14 Agility, +12 Stamina) for 30 minutes.",
       effect_value=1900, effect_duration=30, cooldown_seconds=2, sell_price=115, buff_category="food",
       stat_bonuses={"agility": 14, "stamina": 12}),
    _c("ug_meal_fire_run_ribs", "Fire Run Ribs", "meal", 53, "Cooked over a lava stream, for about four seconds. Restores health over "
       "30 seconds while you rest, and leaves you well fed (+18 Spell Power, +10 Spirit) for 30 minutes.", effect_value=1950,
       effect_duration=30, cooldown_seconds=2, sell_price=115, buff_category="food", stat_bonuses={"spell_power": 18, "spirit": 10}),
]
#: (id, book, name, inputs, consumable, how many, skill, who has it or None for a trainer)
OTHER = [
    ("ugp_brew_open_bloom", "alchemy", ELIXIRS[0], {PETAL: 2, "herb_dreamfoil": 2, "vial_crystal": 1}, 2, 268, "The Vinemother"),
    ("ugp_brew_thick_hide", "alchemy", ELIXIRS[1], {TAR: 2, "herb_golden_sansam": 2, "vial_crystal": 1}, 2, 280, "Smotherpitch"),
    ("ugp_brew_power_crystal", "alchemy", ELIXIRS[2], {YELLOW: 1, "herb_dreamfoil": 2, "herb_blindweed": 1, "vial_crystal": 1}, 2, 286,
     "Cindershriek"),
    ("ugp_cook_dinosaur_steak", "cooking", MEALS[0], {"meat_select": 3, "salt": 1}, 2, 262, None),
    ("ugp_cook_large_chicken", "cooking", MEALS[1], {"meat_select": 3, "cook_roots": 1, "cook_spice": 1}, 2, 276, "The Discard"),
    ("ugp_cook_fire_run_ribs", "cooking", MEALS[2], {"meat_select": 3, "cook_honey": 1, "cook_spice": 1}, 2, 284, "Blazerunner"),
]
#: taught ones among the consumables and gear carry no found_on. The enchantment:
ENCHANT_ID, SCROLL_ICON = "enchant_boots_tar_walker", "enchant_scroll_boots_tar_walker"
ENCHANT = {"name": "Enchant Boots: Tar-Walker", "title": "Tar-Walker", "group": "boots", "family": "ug_tar_walker", "tier": 5,
           "rank": 1, "level": 54, "skill": 278, "stats": {"stamina": 7, "agility": 5}, "hybrid": True}
ENCHANT_IN = {"illusion_dust": 6, "greater_eternal_essence": 2, TAR: 4}
ENCHANT_FROM = "The One That Listens"


def stand_in(folder, name, source):
    out = ROOT / folder / f"{name}.png"
    if not out.exists():
        src = next(iter(sorted((ROOT / "assets").rglob(f"{source}.png"))), None)
        assert src, f"no picture called {source}"
        shutil.copyfile(src, out)


def tinted(folder, name, source, hue):
    """An existing picture in another colour (Kyle: "tinting or reusing existing icons is fine")."""
    from PIL import Image
    out = ROOT / folder / f"{name}.png"
    if out.exists():
        return
    src = next(iter(sorted((ROOT / "assets").rglob(f"{source}.png"))), None)
    assert src, f"no picture called {source}"
    im = Image.open(src).convert("RGBA")
    h, s, v = im.convert("RGB").convert("HSV").split()
    h = h.point(lambda x: (x + hue) % 256)
    rgb = Image.merge("HSV", (h, s, v)).convert("RGB")
    rgb.putalpha(im.getchannel("A"))
    rgb.save(out)


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from world.consumable_prices import floor_for
    C.PICKER = Picker()
    bad, docs = [], {}
    picks = SR.load("data/items/crafted_icons.json")
    mats = SR.load("data/gathering/materials.json")
    M = mats["materials"]
    for mid, rec in MATERIALS.items():
        M[mid] = dict(rec, icon_id=mid)
    known = set(M) | {"vial_crystal", "salt", "cook_spice", "cook_water", "cook_roots", "cook_honey"}
    creatures = SR.load("data/creatures/creatures.json")["creatures"]
    others = {r["name"] for r in M.values()}
    finds, saved_level, saved_tier = {}, BFR.WORN_AT, dict(SR.KIT_TIER)
    SR.KIT_TIER.update(TIER)
    for (rid, trade, name, slot, kind, typ, ident, ilvl, skill, inputs, boss, flav) in GEAR:
        if boss and not (creatures.get(boss) or {}).get("is_boss"):
            bad.append(f"{rid}: no boss {boss}")
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        BFR.WORN_AT = ilvl - 3
        SP.author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, "rare", flav, inputs, skill, boss)
        SR._book(docs, trade)[rid].pop("sea", None)
        if boss:
            finds[boss] = rid
    BFR.WORN_AT = saved_level
    SR.KIT_TIER.update(saved_tier)
    cons = SR.load("data/consumables/consumable_types.json")
    for (rid, trade, rec, inputs, count, skill, boss) in OTHER:
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        if boss and not (creatures.get(boss) or {}).get("is_boss"):
            bad.append(f"{rid}: no boss {boss}")
        r = {"name": rec["name"], "inputs": inputs, "skill_required": skill,
             "output": {"kind": "consumable", "consumable_id": rec["consumable_id"], "count": count},
             "skill_range": [skill, skill + 10, skill + 20, skill + 30], "source": "drop" if boss else "trainer"}
        if boss:
            r["found_on"] = boss
            finds[boss] = rid
        SR._book(docs, trade)[rid] = r
        cat = "elixirs" if trade == "alchemy" else "cooked_meals"
        rec = dict(rec)
        rec["vendor_price"] = int(floor_for(cat, rec) or 0) * 5 // 4
        cons[cat][:] = [x for x in cons[cat] if x.get("consumable_id") != rec["consumable_id"]] + [rec]
    en = SR.load("data/enchanting/enchants.json")
    en["enchants"][ENCHANT_ID] = ENCHANT
    M[ENCHANT_ID] = {"name": ENCHANT["name"], "material_type": "enchant_scroll", "profession": "enchanting", "tier": "late",
                     "stack_limit": 20, "sell_price": 1200, "icon_id": SCROLL_ICON,
                     "description": "A scroll holding an enchantment for boots. Read it onto gear with the Enchant button in your bags."}
    rid = "ugp_" + ENCHANT_ID
    SR._book(docs, "enchanting")[rid] = {
        "name": ENCHANT["name"], "inputs": ENCHANT_IN, "skill_required": ENCHANT["skill"],
        "output": {"kind": "material", "material_id": ENCHANT_ID}, "skill_range": [278, 283, 288, 293], "source": "drop",
        "found_on": ENCHANT_FROM, "tool": ["runed_truesilver_rod"]}
    finds[ENCHANT_FROM] = rid
    drops = SR.load("data/creatures/quest_drops.json")
    for names, mid, chance in DROPS:
        for n in names:
            if n not in creatures:
                bad.append(f"{mid}: no creature {n}")
                continue
            rows = [d for d in drops["drops"].get(n, []) if d.get("item_id") != mid]
            rows.append({"item_id": mid, "name": M[mid]["name"], "category": "material", "chance": chance,
                         "description": M[mid]["description"], "icon_id": mid, "rarity": "uncommon", "sell_price": M[mid]["sell_price"]})
            drops["drops"][n] = rows
    if len(others) and len({r["name"] for r in M.values()}) < 1:
        bad.append("materials went missing")
    for mid in MATERIALS:
        stand_in("assets/gathering_nodes/mob_reagents", mid, mid)
    stand_in("assets/gathering_nodes/enchanting", SCROLL_ICON, "enchant_scroll_weapon_sp_greater")
    for rec, src, hue in ((ELIXIRS[0], "sea_elixir_tides", 110), (ELIXIRS[1], "sea_elixir_tides", 150), (ELIXIRS[2], "sea_elixir_tides", 60),
                          (MEALS[0], "sea_meal_coral_trout", 0), (MEALS[1], "sea_meal_coral_trout", 12), (MEALS[2], "sea_meal_coral_trout", 240)):
        tinted("assets/icons/consumables", rec["consumable_id"], src, hue)
    rf = SR.load("data/professions/recipe_finds.json")
    taken = {b: r for b, r in rf["creatures"].items() if b in finds and not str(r).startswith("ugp_")}
    if taken:
        bad.append(f"already hold a pattern: {taken}")
    rf["creatures"] = dict(sorted({**{b: r for b, r in rf["creatures"].items() if not str(r).startswith("ugp_")}, **finds}.items()))
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, d in (("data/items/crafted_icons.json", picks), ("data/gathering/materials.json", mats),
                 ("data/enchanting/enchants.json", en), ("data/consumables/consumable_types.json", cons),
                 ("data/creatures/quest_drops.json", drops)):
        SR.save(p, d)
    (ROOT / "data/professions/recipe_finds.json").write_text(json.dumps(rf, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(GEAR) + len(OTHER) + 1} recipes ({len(finds)} found on somebody), {len(MATERIALS)} materials")
    return 0


if __name__ == "__main__":
    sys.exit(main())
