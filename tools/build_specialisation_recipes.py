#!/usr/bin/env python3
"""Crafting specialisations, stage 2: each specialisation's exclusive recipes (idempotent; keyed "spx_" and
"m60_spx_", rewritten on each run).

    PYTHONPATH=. python3 tools/build_specialisation_recipes.py [--dry]

Kyle, 2 Dec 2026, approving the specialisations: "some exclusive recipies", and on where recipes come from: "most of
it is from open world, auction house maybe, hidden vendors...bosses dungeons, even quest rewards". The system is
world/specialisations.py (stage 1); a recipe with "specialisation" is learned and crafted only by that specialist.

THIS PART: the twelve gear specialisations, about ten pieces each, at three steps past the unlock (skill 225):
level 45, 52, and 60. Level 60 is the Master tier like every level 60 craft (blues ilvl 66, one in three an ilvl 68
epic from heroic bosses; tools/qa_master_crafting.py). Every piece is written out below by hand: its name, its slot,
and the identity that sets its stats. They're the best of their kind, so they sit an item level above the general
recipes of the same level (L+3, against the gearing path's L+2). The numbers, the curve fit, the role check, the
materials and the icons are tools/build_crafting_path_dec02's, so the two stay one system.

THE ELEMENTAL LEATHERWORKER'S resistance gear (Kyle: magic resistance after level 45, mostly on tank gear, and never
over 30 before 60): each piece carries one school's resistance on top of its stats (resistances aren't priced in the
item budget), 10 at 45, 12 at 52, 15 at 60.

Sources: below 60, three in ten from the specialisation's own trainer recipes (taught only to that specialist), the
rest world drops and vendors; at 60, the Master rule. The consumable specialisations (Elixir and Potion Masters,
Transmuter, Gem Cutter, Goblin and Gnomish engineers) get theirs in the next part.

RUN ORDER: tools/build_crafting_path_dec02.py, then tools/build_specialisation_recipes.py, then
tools/build_recipe_vendors.py. Each steers its icons around the other's, so the first round after a change can move
a few icons; a second round is steady (checked 2 Dec 2026).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

TAG = "2 Dec 2026 specialisation exclusives (tools/build_specialisation_recipes.py)"
FILES = {
    "tailoring": ("data/crafting/recipes.json", "tailoring"),
    "engineering": ("data/crafting/recipes.json", "engineering"),
    "woodworking": ("data/crafting/recipes.json", "woodworking"),
    "blacksmithing": ("data/blacksmithing/recipes.json", None),
    "leatherworking": ("data/leatherworking/recipes.json", None),
    "jewelcrafting": ("data/jewelcrafting/recipes.json", None),
}
SKILL = {45: 225, 52: 260, 60: 320}

# (level, slot, armour or weapon type, identity, name[, resistance school])
# slot "main_hand" with a weapon type; "shield" goes in off_hand; rings are "ring". At 60 every third piece is the
# heroic epic, and a crafted epic's icon is its own: the game has no polearm or wand art left that no other item
# draws, so those lists put a polearm, a wand, a one-hand mace or a dagger where the epic doesn't fall.
PIECES = {
    # ------------------------------------------------------------------ BLACKSMITHING
    "armorsmith": ("blacksmithing", [
        (45, "chest", "plate", "tank", "Ironbulwark Breastplate"),
        (45, "legs", "plate", "tank_any", "Ironbulwark Legplates"),
        (45, "off_hand", "shield", "shield_tank", "Ironbulwark Tower Shield"),
        (52, "head", "plate", "tank", "Stonewarden Greathelm"),
        (52, "hands", "plate", "tank_any", "Stonewarden Gauntlets"),
        (52, "feet", "plate", "tank", "Stonewarden Sabatons"),
        (60, "chest", "plate", "tank", "Unbroken Breastplate"),
        (60, "legs", "plate", "tank_any", "Unbroken Legplates"),
        (60, "head", "plate", "tank", "Unbroken Greathelm"),
        (60, "shoulder", "plate", "tank_any", "Unbroken Pauldrons"),
        (60, "off_hand", "shield", "shield_tank", "Unbroken Bastion"),
    ]),
    "weaponsmith": ("blacksmithing", [
        (45, "main_hand", "sword_1h", "strength_crit", "Keenedge Longsword"),
        (45, "main_hand", "axe_1h", "strength", "Gutripper Axe"),
        (45, "main_hand", "mace_2h", "strength", "Mauler's Warhammer"),
        (52, "main_hand", "sword_1h", "rogue_crit", "Duelist's Shortblade"),
        (52, "main_hand", "axe_2h", "strength_crit", "Headsman's Greataxe"),
        (52, "main_hand", "fist_weapon", "agility", "Ripclaw Knuckles"),
        (60, "main_hand", "sword_1h", "rogue_crit", "Kingsblood Edge"),
        (60, "main_hand", "dagger", "assassin", "Forgefang Dirk"),
        (60, "main_hand", "sword_2h", "strength_crit", "Masterforged Greatsword"),
        (60, "main_hand", "mace_1h", "tank_weapon", "Anvilheart Mace"),
        (60, "main_hand", "polearm", "strength", "Wardbreaker Halberd"),
    ]),
    "spellforger": ("blacksmithing", [
        (45, "chest", "plate", "crusader", "Runeplate Breastplate"),
        (45, "legs", "plate", "plate_healer", "Runeplate Legguards"),
        (45, "chest", "mail", "tide_healer", "Runelinked Hauberk"),
        (52, "head", "plate", "caster_crit", "Sigilforged Helm"),
        (52, "hands", "plate", "plate_healer", "Sigilforged Gauntlets"),
        (52, "legs", "mail", "mail_caster", "Sigilforged Chain Leggings"),
        (60, "chest", "plate", "crusader", "Sanctum Breastplate"),
        (60, "legs", "plate", "plate_healer", "Sanctum Legplates"),
        (60, "head", "plate", "battlemage", "Sanctum Spellhelm"),
        (60, "chest", "mail", "tide_healer", "Sanctum Chain Vestment"),
        (60, "shoulder", "mail", "mail_caster", "Sanctum Chain Mantle"),
    ]),
    # ------------------------------------------------------------------ LEATHERWORKING
    "scaleworker": ("leatherworking", [
        (45, "chest", "mail", "hunter_crit", "Wyrmscale Hauberk"),
        (45, "legs", "mail", "hunter_precise", "Wyrmscale Leggings"),
        (45, "hands", "mail", "wildheart", "Wyrmscale Gloves"),
        (52, "head", "mail", "hunter_crit", "Drakehide Coif"),
        (52, "feet", "mail", "earthen", "Drakehide Greaves"),
        (52, "shoulder", "mail", "hunter", "Drakehide Spaulders"),
        (60, "chest", "mail", "hunter_crit", "Dragonscale Hauberk"),
        (60, "legs", "mail", "hunter_precise", "Dragonscale Leggings"),
        (60, "head", "mail", "wildheart", "Dragonscale Coif"),
        (60, "shoulder", "mail", "earthen", "Dragonscale Spaulders"),
    ]),
    "tribal": ("leatherworking", [
        (45, "chest", "leather", "feral", "Totemhide Tunic"),
        (45, "legs", "leather", "healer", "Totemhide Leggings"),
        (45, "hands", "leather", "rogue_crit", "Totemhide Gloves"),
        (52, "head", "leather", "wildheart", "Wildspirit Headdress"),
        (52, "waist", "leather", "assassin", "Wildspirit Belt"),
        (52, "feet", "leather", "bear", "Wildspirit Boots"),
        (60, "chest", "leather", "bear", "Primal Tribe Tunic"),
        (60, "legs", "leather", "feral", "Primal Tribe Leggings"),
        (60, "head", "leather", "healer", "Primal Tribe Headdress"),
        (60, "shoulder", "leather", "rogue_crit", "Primal Tribe Shoulderpads"),
        (60, "waist", "leather", "wildheart", "Primal Tribe Belt"),
    ]),
    "elemental": ("leatherworking", [
        (45, "chest", "leather", "bear", "Emberhide Tunic", "fire"),
        (45, "legs", "leather", "bear", "Frosthide Leggings", "frost"),
        (45, "head", "mail", "earthen", "Stormhide Coif", "nature"),
        (52, "hands", "leather", "bear", "Gloomhide Gloves", "shadow"),
        (52, "feet", "mail", "earthen", "Emberscale Greaves", "fire"),
        (52, "shoulder", "leather", "feral", "Frosthide Shoulderpads", "frost"),
        (60, "chest", "leather", "bear", "Elementbound Tunic", "fire"),
        (60, "legs", "leather", "bear", "Elementbound Leggings", "nature"),
        (60, "head", "leather", "bear", "Elementbound Helm", "shadow"),
        (60, "chest", "mail", "earthen", "Elementbound Hauberk", "frost"),
        (60, "hands", "mail", "earthen", "Elementbound Gauntlets", "arcane"),
    ]),
    # ------------------------------------------------------------------ TAILORING
    "moonweaver": ("tailoring", [
        (45, "chest", "cloth", "high_healer", "Moonsilk Vestments"),
        (45, "legs", "cloth", "healer", "Moonsilk Trousers"),
        (45, "back", "cloth", "high_healer", "Moonsilk Shawl"),
        (52, "head", "cloth", "healer", "Moonglow Circlet"),
        (52, "hands", "cloth", "high_healer", "Moonglow Gloves"),
        (52, "feet", "cloth", "spirit_healer", "Moonglow Slippers"),
        (60, "chest", "cloth", "high_healer", "Moonshadow Robe"),
        (60, "legs", "cloth", "healer", "Moonshadow Trousers"),
        (60, "head", "cloth", "high_healer", "Moonshadow Circlet"),
        (60, "shoulder", "cloth", "healer", "Moonshadow Mantle"),
    ]),
    "shadowweaver": ("tailoring", [
        (45, "chest", "cloth", "shadow", "Gloamweave Robe"),
        (45, "legs", "cloth", "fel", "Gloamweave Pants"),
        (45, "hands", "cloth", "dark_haste", "Gloamweave Gloves"),
        (52, "head", "cloth", "void", "Nightshroud Cowl"),
        (52, "shoulder", "cloth", "shadow", "Nightshroud Mantle"),
        (52, "feet", "cloth", "death", "Nightshroud Slippers"),
        (60, "chest", "cloth", "shadow", "Umbral Shadoweave Robe"),
        (60, "legs", "cloth", "void", "Umbral Shadoweave Pants"),
        (60, "head", "cloth", "fel", "Umbral Shadoweave Cowl"),
        (60, "shoulder", "cloth", "dark_haste", "Umbral Shadoweave Mantle"),
    ]),
    "spellweaver": ("tailoring", [
        (45, "chest", "cloth", "fire", "Spellfire Robe"),
        (45, "legs", "cloth", "frost", "Rimeweave Pants"),
        (45, "hands", "cloth", "arcane_crit", "Starthread Gloves"),
        (52, "head", "cloth", "fire", "Spellfire Hood"),
        (52, "shoulder", "cloth", "frost", "Rimeweave Mantle"),
        (52, "waist", "cloth", "arcane", "Starthread Sash"),
        (60, "chest", "cloth", "caster_crit", "Archweaver's Robe"),
        (60, "legs", "cloth", "fire", "Archweaver's Pants"),
        (60, "head", "cloth", "frost", "Archweaver's Hood"),
        (60, "shoulder", "cloth", "arcane_crit", "Archweaver's Mantle"),
    ]),
    # ------------------------------------------------------------------ WOODWORKING
    "bowyer": ("woodworking", [
        (45, "ranged", "bow", "hunter_crit", "Heartstring Longbow"),
        (45, "ranged", "crossbow", "hunter_precise", "Ironwood Arbalest"),
        (45, "main_hand", "polearm", "assassin", "Thornshaft Spear"),
        (52, "ranged", "bow", "hunter_precise", "Windcutter Recurve"),
        (52, "ranged", "crossbow", "hunter_crit", "Stagbone Repeater"),
        (52, "main_hand", "polearm", "rogue_crit", "Wildthorn Pike"),
        (60, "main_hand", "polearm", "assassin", "Hunt-Lord's Spear"),
        (60, "ranged", "bow", "hunter_crit", "Skyfall Greatbow"),
        (60, "ranged", "crossbow", "hunter_precise", "Deadeye Arbalest"),
    ]),
    "carver": ("woodworking", [
        (45, "main_hand", "staff", "caster", "Rune-Etched Staff"),
        (45, "ranged", "wand", "fire", "Charwood Wand"),
        (45, "off_hand", "tome", "healer", "Carved Psalter"),
        (52, "main_hand", "staff", "high_healer", "Lifegrove Staff"),
        (52, "ranged", "idol", "nature", "Moonbark Idol"),
        (52, "ranged", "totem", "storm", "Stormheart Totem"),
        (52, "ranged", "libram", "plate_healer", "Libram of the Carved Saint"),
        (60, "main_hand", "staff", "arcane_crit", "Elderwood Spellstaff"),
        (60, "ranged", "wand", "shadow", "Elderwood Wand"),
        (60, "off_hand", "tome", "caster_crit", "Elderwood Grimoire"),
        (60, "main_hand", "staff", "bear_weapon", "Elderwood Warstaff"),
    ]),
    # ------------------------------------------------------------------ JEWELCRAFTING
    "goldsmith": ("jewelcrafting", [
        (45, "ring", None, "caster_crit", "Goldspun Spellband"),
        (45, "neck", None, "strength", "Goldspun Warchain"),
        (45, "ring", None, "high_healer", "Goldspun Mending Band"),
        (52, "neck", None, "agility", "Filigree Fang Pendant"),
        (52, "ring", None, "tank_any", "Filigree Bulwark Ring"),
        (52, "trinket", None, "caster", "Filigree Orrery Charm"),
        (60, "ring", None, "crusader", "Goldsmith's Signet of Oaths"),
        (60, "neck", None, "high_healer", "Goldsmith's Choker of Grace"),
        (60, "ring", None, "rogue_crit", "Goldsmith's Cutthroat Band"),
        (60, "trinket", None, "strength", "Goldsmith's Seal of the Warlord"),
    ]),
}

#: Trinket procs, by the trinket's identity (sized like tools/build_crafting_path_dec02.proc_for).
TRINKET_PROC = {"caster": "spell_power", "strength": "attack_power"}

ARMOUR_SLOTS = {"head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet", "back"}


def main():
    dry = "--dry" in sys.argv
    import build_crafted_gear as CG
    import build_crafting_path_dec02 as PATH
    from crafted_icon_palette import Picker
    from build_jewelcrafting import skill_range
    from curve_pass import fit_stats, fix_armour
    CG.PICKER = Picker()
    from world import specialisations as S

    docs, recipes, own_names = {}, {}, set()
    for trade, (rel, key) in FILES.items():
        if rel not in docs:
            docs[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        d = docs[rel]
        recipes[trade] = d["professions"][key]["recipes"] if key else d["recipes"]
        for rid in [r for r in recipes[trade] if r.startswith(("spx_", "m60_spx_"))]:
            own_names.add(recipes[trade][rid]["name"])
            del recipes[trade][rid]
    taken = {r["name"] for rs in recipes.values() for r in rs.values()}

    # A CRAFTED EPIC'S ICON IS ITS OWN (tools/qa_crafted_icons.py), and the art runs out: count what's free per
    # kind, and give the heroic epic to the next Master piece when this one's kind has nothing left (2 Dec 2026:
    # every weapon type was already used up, so Weaponsmith's Master pieces are blues until there's art)
    import collections
    import re
    import crafted_icon_palette as CP
    from assign_crafted_icons import icons_used_elsewhere, pack_id, WEAPON_LABEL
    used_icons = collections.Counter(i for n, i in json.loads((ROOT / "data/items/crafted_icons.json").read_text(encoding="utf-8"))
                                     ["icons"].items() if n not in own_names)
    for rs in recipes.values():
        for rid, r in rs.items():
            it = (r.get("output") or {}).get("item")
            if isinstance(it, dict) and it.get("icon_id"):
                used_icons[it["icon_id"]] += 1
    elsewhere = icons_used_elsewhere()
    labels = json.loads((ROOT / "tools/pack_icon_labels.json").read_text(encoding="utf-8"))
    installed = {pack_id(src, k): (k, m) for src, (k, m) in labels.items()
                 if (ROOT / "assets/icons/gear" / f"{pack_id(src, k)}.png").exists()}

    import gear_icons as GI
    every_gear = sorted(GI._all_gear_files())

    def free_epic_icons(slot, armor, weapon):
        kind = WEAPON_LABEL.get(weapon) if weapon else re.sub(r"\d+$", "", slot)
        base = CP.pool(slot, armor, weapon) + sorted(i for i, (k, m) in installed.items()
                                                     if k == kind and (not m or not armor or m == armor))
        free = [i for i in base if not used_icons[i] and not elsewhere.get(i)]
        if free or weapon:
            return free
        # armour and jewellery: the same wider search build_crafting_path_dec02.assign_icons falls back on
        pat = {"head": r"head|helm|hat|cap\b|hood|crown|mask|circlet", "shoulder": r"shoulder",
               "chest": r"chest|robe|tunic|vest", "wrist": r"wrist|bracer", "hands": r"hand|glove|gauntlet",
               "waist": r"belt|waist|girdle", "legs": r"pant|leg", "feet": r"boot|feet|shoe",
               "back": r"cape|cloak|back", "neck": r"neck|amulet|necklace", "ring": r"ring",
               "trinket": r"trinket"}.get(re.sub(r"\d+$", "", slot))
        if not pat:
            return []
        words = {"plate": "plate", "mail": "mail|chain", "leather": "leather", "cloth": "cloth"}
        out = []
        for i in every_gear:
            if i.startswith("gear_epic_crafted_") or not re.search(pat, i) or used_icons[i] or elsewhere.get(i):
                continue
            said = [a for a, w in words.items() if re.search(w, i)]
            if armor and said and armor not in said:
                continue
            out.append(i)
        return out

    bad, written = [], []
    for sid, (trade, pieces) in PIECES.items():
        if S.spec(sid) is None or S.spec(sid)["trade"] != trade:
            bad.append(f"{sid}: not a {trade} specialisation")
            continue
        n60, owed = 0, False
        for k, row in enumerate(pieces):
            L, slot, atype, ident, name = row[:5]
            school = row[5] if len(row) > 5 else None
            if name in taken:
                bad.append(f"{sid}: {name} is already a name")
                continue
            taken.add(name)
            master = L >= 60
            if master:
                n60 += 1
                owed = owed or n60 % 3 == 0          # every third Master piece, or the next one after a miss
            weapon_t = atype if (slot in ("main_hand", "ranged") or atype == "shield"
                                 or (slot == "off_hand" and atype)) else None
            epic = False
            if master and owed and slot != "back":
                free = free_epic_icons(slot, None if weapon_t else atype, weapon_t)
                if free:
                    epic, owed = True, False
                    used_icons[free[0]] += 1          # held for this one
            weapon = slot in ("main_hand", "ranged") or atype == "shield" or (slot == "off_hand" and atype)
            kind = "weapon" if weapon and slot not in ARMOUR_SLOTS else "armor"
            out_armor = None if kind == "weapon" or slot in ("ring", "neck", "trinket") else \
                ("cloth" if slot == "back" else atype)
            sk = SKILL[L]
            # MATERIALS: as the gearing path takes them (the trade's nearest recipe for the same slot and armour,
            # the same role first; a Master piece from a Master recipe; no zone mob reagents)
            pool = []
            for rid, r in recipes[trade].items():
                if master != rid.startswith("m60_") or not r.get("inputs"):
                    continue
                o = r.get("output") or {}
                it = o.get("item") or {}
                r_slot = o.get("slot") or it.get("slot")
                if kind == "weapon":
                    if o.get("kind") != "weapon":
                        continue
                    same = (o.get("weapon_type") or it.get("weapon_type")) == atype
                else:
                    if o.get("kind") not in ("armor", "fixed") and r_slot != "trinket":
                        continue
                    if out_armor and (o.get("armor_type") or it.get("armor_type")) not in (out_armor, None):
                        continue
                    same = r_slot == slot
                pool.append((abs(r.get("skill_required", 0) - sk) + (0 if same else 25), rid, r))
            if not pool:
                bad.append(f"{trade}: no recipe to take materials from for {name}")
                continue
            _s, src_id, src = min(pool, key=lambda x: (x[0], x[1]))
            inputs = {m: n for m, n in src["inputs"].items() if not m.startswith("mob_")}
            tier = (src.get("output") or {}).get("material_tier")
            out = {"kind": kind, "slot": slot, "armor_type": out_armor,
                   "stat_template": CG.IDENTITIES[ident][1],
                   "item_level": (PATH.MASTER_EPIC if epic else PATH.MASTER_BLUE) if master else L + 3,
                   "rarity": "epic" if epic else "rare",
                   "material_tier": tier, "identity": ident, "flavor": ""}
            if kind == "weapon":
                out["weapon_type"] = atype
            if master:
                out["fixed_item_level"] = True
                out["required_level"] = 60
            try:
                item = CG.author(f"spx_{sid}_{k}", {"name": name, "output": out}, ident, "")
            except Exception as exc:
                bad.append(f"{name}: {exc}")
                continue
            fit_stats(item)
            fix_armour(item)
            if school:
                item.setdefault("secondary_stats", {})[f"{school}_resistance"] = {45: 10, 52: 12, 60: 15}[L]
            if slot == "trinket":
                item["proc"] = PATH.proc_for(TRINKET_PROC.get(ident, "attack_power"), L)
            # a relic from 50 does something, like a trinket (the QA gate: "is a stat stick")
            if atype in ("idol", "totem", "libram") and L >= 50:
                role = CG.IDENTITIES[ident][1]
                item["proc"] = PATH.proc_for({"spi_healer": "healing_power", "int_caster": "spell_power",
                                              "str_int_hybrid": "absorb"}.get(role, "attack_power"), L)
            out["item"] = item
            if master:
                source = "heroic" if epic else ["drop", "trainer", "vendor"][n60 % 3]
            else:
                source = ["trainer", "drop", "vendor", "drop", "vendor", "trainer", "drop", "vendor", "drop",
                          "trainer"][k % 10]
            rid = f"{'m60_' if master else ''}spx_{sid}_{slot}_{L}_{k}"
            recipes[trade][rid] = {"name": name, "inputs": inputs, "skill_required": sk,
                                   "skill_range": skill_range(sk), "source": source, "specialisation": sid,
                                   "output": out, "_source": TAG, "_materials_from": src_id}
            written.append((sid, name, L, out["rarity"], source))

    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  -", b)
    from collections import Counter
    print(f"{len(written)} exclusive pieces over {len(PIECES)} specialisations; "
          f"sources {dict(Counter(w[4] for w in written))}; rarity {dict(Counter(w[3] for w in written))}")
    if dry:
        return
    mine = [r["output"]["item"] for rs in recipes.values() for rid, r in rs.items()
            if rid.startswith(("spx_", "m60_spx_"))]
    epic_crafted = {(r.get("output") or {}).get("item", {}).get("icon_id") for rs in recipes.values()
                    for rid, r in rs.items() if not rid.startswith(("spx_", "m60_spx_"))
                    and isinstance((r.get("output") or {}).get("item"), dict)
                    and r["output"]["item"].get("rarity") in ("epic", "legendary")}
    PATH.assign_icons(mine, epic_crafted)
    for rel, d in docs.items():
        (ROOT / rel).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
