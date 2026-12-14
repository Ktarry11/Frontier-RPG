#!/usr/bin/env python3
"""The two Act 6 stalls' own enchanting formulas. Idempotent.

    PYTHONPATH=. python3 tools/build_act6_enchants.py

Kyle, 14 Dec 2026, on the Act 6 shelves (tools/mulgore_act6_shelves.py): they were meant to sell "recipes nobody else
sells", but the thirteen patterns on them were the rep quartermasters' own (Orgrimmar's Valor, Thunder Bluff's
Stormcaller, the Pale Flame's Healing...), so after Act 6 anyone could buy those for gold with no standing. He chose
"new patterns of their own": six for the Liquidators' seal crew in Bloodhoof (the bury path) and seven for the
Conclave's quartermaster in Eclipsed Taurajo (the hand-over path), and the rep patterns go back to rep only.

Each one is held to the trainers' formula (tools/qa_enchanting.py: level x 0.36 x 1.3 x the slot's share, through
each stat's cost), level 58 like the patterns they replace, one rank, its own family. Between them they cover
fighters, casters, healers and a tank on each side ("a direction, not a cage"). Each scroll gets its own icon: the
slot's scroll recoloured to the colours tools/enchant_recipe_art.py gives its stats (an icon sits on one item).

Writes data/enchanting/enchants.json, data/enchanting/recipes.json, data/gathering/materials.json, the icons in
assets/gathering_nodes/enchanting/, and the two shelves (vendors.json "sells"; mulgore_act6_shelves.SHELVES is the
source the Mulgore people builder reads).
"""
import colorsys
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
ICONS = ROOT / "assets/gathering_nodes/enchanting"
LEVEL = 58

GROUP_WORDS = {"weapon": "weapons", "2h": "two-handed weapons", "cloak": "cloaks", "gloves": "gloves",
               "boots": "boots", "bracer": "bracers"}
GROUP_TITLE = {"weapon": "Weapon", "2h": "2H Weapon", "cloak": "Cloak", "gloves": "Gloves", "boots": "Boots",
               "bracer": "Bracer"}

#: id -> (stall, group, title, {stat: share of the points}, skill, base icon, hue in degrees)
ENCHANTS = {
    # the seal crew (the bury path): people who dig, carry and seal, and the medics who walk with them
    "act6_cloak_sealed_seams": ("bt_seal_crew", "cloak", "Sealed Seams", {"stamina": 0.5, "dodge_rating": 0.5},
                                286, "enchant_scroll_cloak_agi_greater", 350),
    "act6_weapon_gravediggers_swing": ("bt_seal_crew", "weapon", "Gravedigger's Swing",
                                       {"strength": 0.6, "hit_rating": 0.4}, 296, "enchant_scroll_weapon_sp_greater", 24),
    "act6_2h_gravediggers_heft": ("bt_seal_crew", "2h", "Gravedigger's Heft",
                                  {"strength": 0.6, "crit_chance_physical": 0.4}, 297, "enchant_scroll_2h_sp_greater", 12),
    "act6_weapon_fence_runners_edge": ("bt_seal_crew", "weapon", "Fence Runner's Edge",
                                       {"agility": 0.6, "hit_rating": 0.4}, 297, "enchant_scroll_weapon_sp_greater", 85),
    "act6_2h_long_shift": ("bt_seal_crew", "2h", "The Long Shift", {"agility": 0.5, "stamina": 0.5}, 296,
                           "enchant_scroll_2h_sp_greater", 130),
    "act6_gloves_steady_hands": ("bt_seal_crew", "gloves", "Steady Hands", {"healing_power": 0.6, "spirit": 0.4}, 288,
                                 "enchant_scroll_gloves_sp_greater", 52),
    # the Conclave (the hand-over path): the sun and the eclipse, their scholars and their healers
    "act6_weapon_dawnquill": ("et_conclave_qm", "weapon", "Dawnquill", {"spell_power": 0.6, "crit_chance_spell": 0.4},
                              298, "enchant_scroll_weapon_sp_greater", 315),
    "act6_boots_sunwalkers_stride": ("et_conclave_qm", "boots", "Sunwalker's Stride",
                                     {"intellect": 0.5, "spirit": 0.5}, 291, "enchant_scroll_boots_storm_greater", 200),
    "act6_weapon_eclipse_focus": ("et_conclave_qm", "weapon", "Eclipse Focus", {"spell_power": 0.5, "intellect": 0.5},
                                  295, "enchant_scroll_weapon_sp_greater", 222),
    "act6_2h_eclipse_focus": ("et_conclave_qm", "2h", "Eclipse Focus", {"spell_power": 0.5, "intellect": 0.5}, 296,
                              "enchant_scroll_2h_sp_greater", 222),
    "act6_weapon_heart_handed_over": ("et_conclave_qm", "weapon", "The Heart Handed Over",
                                      {"healing_power": 0.7, "mp5": 0.3}, 296, "enchant_scroll_weapon_sp_greater", 178),
    "act6_bracer_quill_hand": ("et_conclave_qm", "bracer", "Quill Hand", {"healing_power": 0.5, "intellect": 0.5},
                               294, "enchant_scroll_bracer_int_greater", 165),
    "act6_boots_long_road_home": ("et_conclave_qm", "boots", "The Long Road Home",
                                  {"stamina": 0.5, "defense_rating": 0.5}, 290, "enchant_scroll_boots_storm_greater", 2),
}
#: the rep patterns that leave the two stalls (they stay on their factions' quartermasters)
REP_PATTERNS = {"ench_cloak_major_warding", "ench_weapon_major_valor", "ench_2h_major_valor",
                "ench_weapon_major_wildheart", "ench_2h_major_wildheart", "ench_gloves_major_healing",
                "ench_weapon_major_stormcaller", "ench_boots_major_stormcaller", "ench_weapon_major_spell_power",
                "ench_2h_major_spell_power", "ench_weapon_major_healing", "ench_bracer_major_healing",
                "ench_boots_major_vigor"}


def stats_for(group, shares, groups, costs):
    want = LEVEL * 0.36 * 1.3 * groups[group]["share"]
    return {k: max(1, round(want * f / costs.get(k, 1.0))) for k, f in shares.items()}


def recolour(base, hue, out):
    """The base scroll with its glow and glyph turned to `hue`; the parchment and the gold frame are left alone."""
    from PIL import Image
    im = Image.open(ICONS / f"{base}.png").convert("RGBA")
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if not a:
                continue
            h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
            deg = h * 360
            if s < 0.3 or 18 <= deg <= 58:      # parchment, gold, wood, highlights
                continue
            r2, g2, b2 = colorsys.hsv_to_rgb((hue % 360) / 360, s, v)
            px[x, y] = (int(r2 * 255), int(g2 * 255), int(b2 * 255), a)
    im.save(out)


def main():
    from world import enchanting as E
    from world import jewelcrafting as J
    costs = dict(J.stat_costs())
    groups = E.data()["groups"]

    ep = ROOT / "data/enchanting/enchants.json"
    ed = json.loads(ep.read_text(encoding="utf-8"))
    rp = ROOT / "data/enchanting/recipes.json"
    rd = json.loads(rp.read_text(encoding="utf-8"))
    mp = ROOT / "data/gathering/materials.json"
    md = json.loads(mp.read_text(encoding="utf-8"))
    vp = ROOT / "data/npcs/vendors.json"
    vd = json.loads(vp.read_text(encoding="utf-8"))

    shelves = {}
    for eid, (stall, group, title, shares, skill, base, hue) in ENCHANTS.items():
        name = f"Enchant {GROUP_TITLE[group]}: {title}"
        stats = stats_for(group, shares, groups, costs)
        ed["enchants"][eid] = {"name": name, "title": title, "group": group, "family": eid[5:], "tier": 5, "rank": 1,
                               "level": LEVEL, "skill": skill, "stats": stats, "hybrid": len(stats) > 1}
        icon = f"enchant_scroll_{eid}"
        recolour(base, hue, ICONS / f"{icon}.png")
        md["materials"][eid] = {"name": name, "material_type": "enchant_scroll", "profession": "enchanting",
                                "tier": "early",
                                "description": f"A scroll holding an enchantment for {GROUP_WORDS[group]}. Read it "
                                               f"onto gear with the Enchant button in your bags.",
                                "stack_limit": 20, "sell_price": 464, "icon_id": icon}
        rid = f"ench_{eid}"
        rd["recipes"][rid] = {"name": name,
                              "inputs": {"illusion_dust": 5 if group in ("weapon", "2h") else 4,
                                         "greater_eternal_essence": 2 if group == "2h" else 1,
                                         "large_brilliant_shard": 1},
                              "skill_required": skill, "output": {"kind": "material", "material_id": eid},
                              "tool": ["runed_arcanite_rod"], "skill_range": [skill, skill + 10, skill + 20, skill + 30],
                              "source": "vendor"}
        shelves.setdefault(stall, []).append(rid)
        print(f"  {stall:15} {name:44} {stats}")

    for v in vd["vendors"]:
        if v["vendor_id"] in shelves:
            keep = [s for s in v.get("sells", []) if s not in REP_PATTERNS and s not in shelves[v["vendor_id"]]]
            v["sells"] = keep + shelves[v["vendor_id"]]

    ep.write_text(json.dumps(ed, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    rp.write_text(json.dumps(rd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    mp.write_text(json.dumps(md, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    vp.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(ENCHANTS)} Act 6 formulas written, on {len(shelves)} stalls")


if __name__ == "__main__":
    main()
