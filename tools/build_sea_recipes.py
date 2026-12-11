#!/usr/bin/env python3
"""The sea's recipes (claude/underwater_zone_brief.md, the finishing list's step 6, stage 2). Idempotent.

    PYTHONPATH=. python3 tools/build_sea_recipes.py

Everything here is trainer-taught and made from the sea's own materials (tools/build_sea_materials.py), so a crafter
who dives can make something of every depth:
  * gear for the six gear trades, four each (engineering three), rare, at item level 66 off the Shallows and the Kelp,
    67 off the Coral and 68 off the Abyss. The two heroic dungeons drop 69, and the factions' shelves (step 8) sit above;
  * curing the hides (leatherworking), cutting the sea stones (jewelcrafting), the Pressure Valve (engineering) and
    grinding Mother-of-Pearl into Pearl Dust (enchanting). Disenchanting item level 66 and up already gives Mulgore's
    dust (world/enchanting.T1_BAND), so the sea's dust is ground, not disenchanted;
  * four enchantments a step under the Unbroken Horn's reputation ones, on boots, cloak, bracer and gloves.
Brewing and cooking wait for their own art (one icon per item) and for how fishing works down here.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402

SHALLOW, CORAL, ABYSS = 66, 67, 68
SKILL = {SHALLOW: 308, CORAL: 315, ABYSS: 322}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# ---------------------------------------------------------------------------------------------------------- gear
#: (id, trade, name, slot, kind, type, identity, item level, flavour)
GEAR = [
    ("sea_brinesilver_breastplate", "blacksmithing", "Brinesilver Breastplate", "chest", "armor", "plate", "tank",
     SHALLOW, "The sea-green never quite comes out of it, and the dents never quite go in."),
    ("sea_reefiron_legplates", "blacksmithing", "Reefiron Legplates", "legs", "armor", "plate", "strength", CORAL,
     "The coral's branching pattern still shows on the greaves, like rust with a plan."),
    ("sea_deepfire_greatsword", "blacksmithing", "Deepfire Greatsword", "main_hand", "weapon", "sword_2h", "strength",
     ABYSS, "Quenched in a black smoker's mouth. The orange veins in the blade never cool."),
    ("sea_deepfire_crown", "blacksmithing", "Deepfire Crown", "head", "armor", "plate", "plate_healer", ABYSS,
     "A ring of dark metal set with a lens of deepglass that holds a little of the Abyss's light."),
    ("sea_sharkskin_jerkin", "leatherworking", "Sharkskin Jerkin", "chest", "armor", "leather", "agility", SHALLOW,
     "Smooth one way and rough the other, so nothing gets a grip on the wearer."),
    ("sea_stingray_grips", "leatherworking", "Stingray Grips", "hands", "armor", "leather", "feral", CORAL,
     "Pebbled with tiny pearly beads, the way the old kings wrapped their sword hilts."),
    ("sea_stingray_hauberk", "leatherworking", "Stingray Hauberk", "chest", "armor", "mail", "hunter", CORAL,
     "Sand-brown scale with blue spots. On the reef floor it's very hard to see."),
    ("sea_leviathan_mantle", "leatherworking", "Leviathan Scale Mantle", "shoulder", "armor", "mail", "tide_healer",
     ABYSS, "Two scales off something that should never have been killed, and the tide still answers to them."),
    ("sea_silk_robe", "tailoring", "Sea Silk Robe", "chest", "armor", "cloth", "caster", SHALLOW,
     "It shimmers like the water over a reef and dries the moment you surface."),
    ("sea_silk_leggings", "tailoring", "Sea Silk Leggings", "legs", "armor", "cloth", "healer", CORAL,
     "Woven loose enough to swim in, which is the first thing a Deepcaller asks of any cloth."),
    ("sea_coralweave_gloves", "tailoring", "Coralweave Gloves", "hands", "armor", "cloth", "arcane_crit", CORAL,
     "Sea silk stitched with red coral beads at every knuckle."),
    ("sea_darklight_cowl", "tailoring", "Darklight Cowl", "head", "armor", "cloth", "shadow", ABYSS,
     "Lined with deepglass threads. In the dark, your eyes are the only thing anyone sees."),
    ("sea_ironkelp_longbow", "woodworking", "Ironkelp Longbow", "ranged", "weapon", "bow", "hunter", SHALLOW,
     "Kelp grown as stiff as timber. It never warps, wet or dry."),
    ("sea_staghorn_staff", "woodworking", "Staghorn Staff", "main_hand", "weapon", "staff", "caster", CORAL,
     "Branched at the top like an antler, light as cork and harder than oak."),
    ("sea_staghorn_war_spear", "woodworking", "Staghorn War-Spear", "main_hand", "weapon", "polearm", "strength_crit",
     CORAL, "Long enough to keep a reef shark at a distance, which is never quite far enough."),
    ("sea_black_coral_rootstaff", "woodworking", "Black Coral Rootstaff", "main_hand", "weapon", "staff", "healer",
     ABYSS, "The polyps along it still glow, faintly, when someone near it is hurt."),
    ("sea_lagoon_pearl_necklace", "jewelcrafting", "Lagoon Pearl Necklace", "neck", "armor", None, "caster", SHALLOW,
     "A string of white pearls from Pearlwatch's own clams, each one chosen by Danilo's rules."),
    ("sea_black_lip_pearl_ring", "jewelcrafting", "Black-lip Pearl Ring", "ring", "armor", None, "agility", CORAL,
     "A single dark pearl in reefiron, peacock green where the light catches it."),
    ("sea_red_coral_band", "jewelcrafting", "Red Coral Band", "ring", "armor", None, "strength", CORAL,
     "Red coral polished to a dome and set in a heavy band. It's warm to the touch."),
    ("sea_darklight_pearl_choker", "jewelcrafting", "Darklight Pearl Choker", "neck", "armor", None, "healer", ABYSS,
     "A deep blue pearl that glows from inside, brightest when someone near it needs it."),
    ("sea_deepglass_goggles", "engineering", "Deepglass Goggles", "head", "armor", "mail", "mail_caster", CORAL,
     "Goblin brass, two deepglass lenses and a pressure valve so your eyes don't pop on the way down."),
    ("sea_pressure_harpoon", "engineering", "Pressure Harpoon", "ranged", "weapon", "gun", "hunter", ABYSS,
     "It fires a barbed bolt on a jet of trapped water. Fizzik insists it's not a gun. It's a gun."),
    ("sea_divers_lenses", "engineering", "Diver's Lenses", "head", "armor", "leather", "agility", ABYSS,
     "One lens sees through the dark, the other through the silt. Nobody's sure which is which."),
]
#: what each trade's sea gear is made of, by depth
GEAR_INPUTS = {
    "blacksmithing": {SHALLOW: {"bar_brinesilver": 10, "gem_abalone_inlay": 1},
                      CORAL: {"bar_reefiron": 12, "gem_red_coral_cabochon": 1},
                      ABYSS: {"bar_deepfire": 14, "gem_deepglass_lens": 1, "tide_essence": 2}},
    "leatherworking": {SHALLOW: {"leather_sharkskin": 10, "bar_brinesilver": 2},
                       CORAL: {"leather_stingray": 12, "bar_reefiron": 2},
                       ABYSS: {"leather_stingray": 10, "leather_leviathan_scale": 4, "tide_essence": 2}},
    "tailoring": {SHALLOW: {"bolt_sea_silk": 8, "gem_abalone_inlay": 1},
                  CORAL: {"bolt_sea_silk": 12, "gem_red_coral_cabochon": 1},
                  ABYSS: {"bolt_sea_silk": 14, "gem_deepglass_lens": 1, "tide_essence": 2}},
    "woodworking": {SHALLOW: {"plank_ironkelp": 10, "bar_brinesilver": 2},
                    CORAL: {"plank_staghorn": 12, "gem_red_coral_cabochon": 1},
                    ABYSS: {"plank_black_coral": 14, "tide_essence": 2}},
    "jewelcrafting": {SHALLOW: {"bar_brinesilver": 3, "gem_lagoon_pearl": 2, "ore_giant_clam": 2},
                      CORAL: {"bar_reefiron": 3, "gem_black_lip_pearl": 2, "gem_red_coral_cabochon": 1},
                      ABYSS: {"bar_deepfire": 3, "gem_darklight_pearl": 2, "tide_essence": 2}},
    "engineering": {CORAL: {"bar_reefiron": 6, "part_pressure_valve": 3, "gem_deepglass_lens": 1},
                    ABYSS: {"bar_deepfire": 8, "part_pressure_valve": 4, "gem_deepglass_lens": 2}},
}
#: the upgrade-kit metal each trade's gear takes (world/upgrade_manager.MATERIAL_KITS: the sea has no kits, so the
#: heroic rungs, as the Horn does)
KIT_TIER = {"blacksmithing": "sylvanite", "engineering": "sylvanite", "jewelcrafting": "sylvanite",
            "leatherworking": "chimera", "tailoring": "chronoweave", "woodworking": "dreamwillow"}

# ---------------------------------------------------------------------------------------------------- processing
#: (id, trade, name, inputs, output material, count, skill, tool)
PROCESS = [
    ("sea_cure_sharkskin", "leatherworking", "Cure Sharkskin", {"leather_reefshark_hide": 2}, "leather_sharkskin", 1,
     302, None),
    ("sea_cure_stingray", "leatherworking", "Cure Stingray Leather", {"leather_stingray_hide": 2}, "leather_stingray",
     1, 315, None),
    ("sea_cut_abalone_inlay", "jewelcrafting", "Abalone Inlay", {"ore_abalone": 2}, "gem_abalone_inlay", 1, 305,
     "jewelers_kit"),
    ("sea_cut_red_coral_cabochon", "jewelcrafting", "Red Coral Cabochon", {"ore_red_coral": 2},
     "gem_red_coral_cabochon", 1, 315, "jewelers_kit"),
    ("sea_cut_deepglass_lens", "jewelcrafting", "Deepglass Lens", {"ore_deepglass": 2, "bar_brinesilver": 1},
     "gem_deepglass_lens", 1, 320, "jewelers_kit"),
    ("sea_pressure_valve", "engineering", "Pressure Valve", {"bar_brinesilver": 3, "ore_deepglass": 1},
     "part_pressure_valve", 1, 315, None),
    ("sea_grind_pearl_dust", "enchanting", "Grind Mother-of-Pearl", {"ore_giant_clam": 2}, "pearl_dust", 1, 305,
     None),
]

# --------------------------------------------------------------------------------------------------- enchantments
#: enchantment id -> (record for enchants.json, scroll icon, inputs)
ENCHANTS = {
    "enchant_boots_current_rider": (
        {"name": "Enchant Boots: Current-Rider", "title": "Current-Rider", "group": "boots", "family": "sea_current",
         "tier": 6, "rank": 1, "level": 60, "skill": 310, "stats": {"stamina": 7, "agility": 7}, "hybrid": True},
        "enchant_scroll_boots_swift_greater", {"pearl_dust": 8, "ore_abalone": 2}),
    "enchant_cloak_tidewall": (
        {"name": "Enchant Cloak: Tidewall", "title": "Tidewall", "group": "cloak", "family": "sea_tidewall",
         "tier": 6, "rank": 1, "level": 60, "skill": 315, "stats": {"stamina": 8, "armor": 30}, "hybrid": True},
        None, {"pearl_dust": 10, "gem_red_coral_cabochon": 1}),
    "enchant_bracer_pearlglow": (
        {"name": "Enchant Bracer: Pearlglow", "title": "Pearlglow", "group": "bracer", "family": "sea_pearlglow",
         "tier": 6, "rank": 1, "level": 60, "skill": 318, "stats": {"intellect": 6, "healing_power": 12},
         "hybrid": True},
        "enchant_scroll_bracer_heal_greater", {"pearl_dust": 10, "gem_lagoon_pearl": 1}),
    "enchant_gloves_darklight": (
        {"name": "Enchant Gloves: Darklight", "title": "Darklight", "group": "gloves", "family": "sea_darklight",
         "tier": 6, "rank": 1, "level": 60, "skill": 322, "stats": {"spell_power": 14}, "hybrid": True},
        None, {"pearl_dust": 12, "tide_essence": 3}),
}


def _book(docs, trade):
    path = ROOT / "data" / {**BFR.TRADE_FILE, "enchanting": "enchanting"}[trade] / "recipes.json"
    d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
    return d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]


def _scroll_icon(group, icons):
    """A greater scroll of the right group: the one named, else the first that exists."""
    return next((i for i in sorted(icons) if i.startswith(f"enchant_scroll_{group}_") and i.endswith("_greater")),
                None)


def build(bad):
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from curve_pass import fix_armour
    C.PICKER = Picker()
    docs = {}
    picks = load("data/items/crafted_icons.json")
    known = set(load("data/gathering/materials.json")["materials"])
    for (rid, trade, name, slot, kind, typ, ident, ilvl, flav) in GEAR:
        inputs = GEAR_INPUTS[trade][ilvl]
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1], "item_level": ilvl,
               "rarity": "rare", "material_tier": KIT_TIER[trade], "identity": ident, "flavor": flav,
               "fixed_item_level": True, "required_level": BFR.WORN_AT}
        gid = ident
        if kind == "weapon":
            out["weapon_type"] = typ
            gid = C.weapon_identity(typ, ident)
        else:
            out["armor_type"] = typ
        item = C.author(rid, {"name": name, "output": dict(out)}, gid, flav)
        bad += C.audit_item("sea recipe", rid, item)
        item["required_level"] = BFR.WORN_AT
        unclash(item)
        fit_to_curve(item)
        fix_armour(item)
        out["item"] = item
        skill = SKILL[ilvl]
        _book(docs, trade)[rid] = {"name": name, "inputs": dict(inputs), "skill_required": skill, "output": out,
                                   "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "trainer",
                                   "sea": True}
        picks["icons"][name] = item.get("icon_id")
    for (rid, trade, name, inputs, mid, n, skill, tool) in PROCESS:
        bad += [f"{rid}: unknown {m}" for m in list(inputs) + [mid] if m not in known]
        rec = {"name": name, "inputs": dict(inputs), "skill_required": skill,
               "output": {"kind": "material", "material_id": mid, **({"count": n} if n > 1 else {})},
               "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "trainer", "sea": True}
        if tool:
            rec["tool"] = tool
        _book(docs, trade)[rid] = rec
    en = load("data/enchanting/enchants.json")
    mats = load("data/gathering/materials.json")
    scrolls = {v["icon_id"] for v in mats["materials"].values() if v.get("material_type") == "enchant_scroll"}
    for eid, (rec, icon, inputs) in ENCHANTS.items():
        icon = icon if icon in scrolls else _scroll_icon(rec["group"], scrolls)
        if not icon:
            bad.append(f"{eid}: no scroll icon for {rec['group']}")
            continue
        bad += [f"{eid}: unknown {m}" for m in inputs if m not in known]
        en["enchants"][eid] = dict(rec)
        what = en["groups"][rec["group"]]["label"].lower()
        mats["materials"][eid] = {"name": rec["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                                  "tier": "endgame", "stack_limit": 20, "sell_price": 2400, "icon_id": icon,
                                  "description": f"A scroll holding an enchantment for {what}s. Read it onto gear "
                                                 f"with the Enchant button in your bags."}
        s = rec["skill"]
        _book(docs, "enchanting")["sea_" + eid] = {
            "name": rec["name"], "inputs": dict(inputs), "skill_required": s,
            "output": {"kind": "material", "material_id": eid}, "tool": ["runed_arcanite_rod"],
            "skill_range": [s, s + 5, s + 10, s + 15], "source": "trainer", "sea": True}
    return docs, picks, en, mats


def main():
    bad = []
    docs, picks, en, mats = build(bad)
    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  ", b)
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    save("data/items/crafted_icons.json", picks)
    save("data/enchanting/enchants.json", en)
    save("data/gathering/materials.json", mats)
    print(f"sea recipes: {len(GEAR)} gear, {len(PROCESS)} processing, {len(ENCHANTS)} enchantments")
    return 0


if __name__ == "__main__":
    sys.exit(main())
