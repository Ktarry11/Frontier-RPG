#!/usr/bin/env python3
"""Two more rares on each of the sea's ten open maps, so every map has three. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_sea_more_rares.py

Kyle, 11 Dec 2026: "I want the zones to be fun", "open world... Things to do", and the callboard, whose open-world set
wants one of a map's three rares for its group notice (tools/callboard_content.py). The tiers' own builders
(tools/build_sea_*_content.py) gave each map one.

WHERE THEY LIVE. Each one is placed from its own side with "rare_in" (world/creature_manager._rares_in), in a subzone
the map's first rare doesn't use, so the tier builders' encounter tables don't need to know about them and rerunning a
tier builder doesn't lose them.

SPRITES. Each is a recolour of one of its map's own creatures (Kyle, 11 Dec 2026: "some of these can be recoloured as
needed"), drawn a touch larger, written to assets/creatures/sea_rare_<slug>.png.

LOOT. Five pieces each at the tier's rare item level (the Shallows and the Kelp 66, the Coral 67, the Abyss 68), one a
kill, spread across armour types and roles (data/loot/sea_more_rares_loot.json).
"""
import colorsys
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

from tools.build_return_voyage_content import CREATURES, KITS, kit_slug, merge_json, dmg  # noqa: E402
from tools.build_tempest_openworld import enrage, stun, shield  # noqa: E402

LOOT = ROOT / "data/loot/sea_more_rares_loot.json"
SPRITES = ROOT / "creature_sprites.py"
A, W = "armor", "weapon"
LAG, REEF, CAN, HALLS, HOLD = "The Pearl Lagoon", "The Outer Reef", "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts"
WALL, GARD, MARCH, PLAINS, TRENCH = ("The Reef Wall", "The Coral Gardens", "The Brine Marches", "The Glow Plains",
                                     "The Lantern Trench")
ILVL = {LAG: 66, REEF: 66, CAN: 66, HALLS: 66, HOLD: 66, WALL: 67, GARD: 67, MARCH: 67, PLAINS: 68, TRENCH: 68}

#: name -> (map, subzone, base sprite, hue shift (0-1), saturation x, template, school, four ability names)
RARES = {
    # ------------------------------------------------------------------ the Pearl Lagoon (Old Shellgrin: the Bommies)
    "Chief Gurgleglint": (LAG, "The Clam Beds", "sea_pearlthief_murloc", 0.12, 1.3, "humanoid_warrior", "frost",
                          ["Pearl-Studded Club", "Mrrgl of the Beds", "Shell Snap", "Every Pearl Is Mine"]),
    "Old Mudsnout": (LAG, "The Blue Holes", "sea_blue_hole_moray", 0.55, 0.8, "beast_fast", "nature",
                     ["Mud-Bite", "Out of the Hole", "Clamped Jaw", "Older Than the Lagoon"]),
    # ------------------------------------------------------------------ the Outer Reef (Ironjaw: the Spurs)
    "The Brass Widow": (REEF, "The Brass Graveyard", "sea_wreck_lurker", 0.08, 1.4, "beast_large", "shadow",
                        ["Brass-Barbed Claw", "Rattle the Hull", "Held in the Hold", "She Remembers the Wreck"]),
    "Sea-Witch Ilvenna": (REEF, "The Drop-off", "sea_brine_court_sea_witch", 0.78, 1.2, "humanoid_caster", "frost",
                          ["Brine Lance", "Current Twist", "Drowning Hex", "The Queen's Favourite"]),
    # ------------------------------------------------------------------ the Sunlit Canopy (the Drifting Queen)
    "Tangleking Mrrglash": (CAN, "The Tangle", "kelp_kelpstrider_murloc", 0.6, 1.3, "humanoid_warrior", "nature",
                            ["Kelp-Crowned Spear", "Rally the Tangle", "Wrapped in Fronds", "The King of the Tangle"]),
    "Old Goldenwing": (CAN, "The Sunshafts", "kelp_frond_ray", 0.97, 1.5, "beast_fast", "nature",
                       ["Golden Barb", "Wing of Light", "Dazzled", "Into the Sunshaft"]),
    # ------------------------------------------------------------------ the Kelp Halls (Seven-Fangs: the Long Hall)
    "Hymnback": (HALLS, "The Cathedral", "kelp_kelp_lurker", 0.72, 0.9, "beast_large", "shadow",
                 ["Cathedral Rend", "The Hymn It Hears", "Listening Still", "It Sings Back"]),
    "Stalk-Mistress Vashra": (HALLS, "The Bladder Grotto", "kelp_kelp_stalker", 0.9, 1.3, "humanoid_warrior",
                              "nature", ["Venomed Trident", "Out of the Stalks", "Snared in Kelp",
                                         "The Court's Huntress"]),
    # ------------------------------------------------------------------ the Holdfasts (Commander Ithrissa)
    "Tidehunter Zhaliss": (HOLD, "The Tide-Spire Outpost", "kelp_brine_court_tidehunter", 0.35, 1.3,
                           "humanoid_warrior", "frost",
                           ["Spire-Spear", "Undertow", "Pinned by the Tide", "Guardian of the Spire"]),
    "Rootgrinder": (HOLD, "The Silt Fields", "kelp_holdfast_crawler", 0.04, 1.4, "beast_large", "physical",
                    ["Root-Grinding Claw", "Silt Storm", "Crushed Under Shell", "It's Been Eating Holdfasts"]),
    # ------------------------------------------------------------------ the Reef Wall (Old Hammerhead: the Shark's Run)
    "The Duchess of Spines": (WALL, "The Fan Ledges", "coral_ledge_lionfish", 0.85, 1.4, "beast_fast", "nature",
                              ["Venom Spine", "Fan of Spines", "Spine-Struck", "She Won't Be Touched"]),
    "Kingband": (WALL, "The Lip", "coral_banded_sea_krait", 0.15, 1.3, "beast_fast", "nature",
                 ["King's Bite", "Through the Links", "Paralysing Venom", "The Chains Are His"]),
    # ------------------------------------------------------------------ the Coral Gardens (Mother Thornback)
    "Eight-Hands Ola": (GARD, "The Spawning Terraces", "coral_garden_octopus", 0.45, 1.3, "beast_large", "physical",
                        ["Eight Hands at Once", "Ink Cloud", "Pulled Under", "She Keeps What She Takes"]),
    "Barnaby the Bumphead": (GARD, "The Garden Gate", "coral_bumphead_brute", 0.62, 1.2, "beast_large", "physical",
                             ["Headbutt", "Coral-Crunch", "Rammed Senseless", "Barnaby's Bad Mood"]),
    # ------------------------------------------------------------------ the Brine Marches (Captain Nerezza)
    "Eelmaster Szoth": (MARCH, "The Spawning Pens", "coral_brine_court_eelmaster", 0.3, 1.3, "humanoid_warrior",
                        "nature", ["Eel-Goad", "Loose the Eels", "Bound by the Goad", "Every Eel Answers"]),
    "The Unbowed Sentinel": (MARCH, "The Crowned Way", "coral_throne_sentinel", 0.58, 0.9, "elemental_bruiser",
                             "arcane", ["Carved Fist", "Older Than the Court", "Stone Grip", "It Won't Kneel"]),
    # ------------------------------------------------------------------ the Glow Plains (the Vent King)
    "The Long Lantern": (PLAINS, "The Rift", "abyss_darklight_siphonophore", 0.25, 1.4, "elemental_caster",
                         "arcane", ["Lantern-Sting", "Chain of Lights", "Lit From Within", "It Stretches Across"]),
    "Captain Abernathy Cole": (PLAINS, "The Sinkholes", "abyss_drowned_deepcaller", 0.12, 1.1, "undead_warrior",
                               "frost", ["Waterlogged Cutlass", "All Hands Lost", "Dragged to the Hole",
                                         "He Still Gives Orders"]),
    # ------------------------------------------------------------------ the Lantern Trench (the Hollow Diver)
    "Hagmother": (TRENCH, "The Trench Lip", "abyss_trench_hagfish", 0.82, 1.2, "beast_large", "nature",
                  ["Slime Lash", "Knotted Coil", "Smothered", "Mother of the Trench"]),
    "The Dimmed Lamp": (TRENCH, "The Descent", "abyss_whisper_wisp", 0.5, 0.2, "elemental_caster", "shadow",
                        ["Cold Glow", "Light Going Out", "Dimmed", "It Used to Be Someone"]),
}

#: rare -> five (name, slot, kind, type, identity)
POOLS = {
    "Chief Gurgleglint": [
        ("Gurgleglint's Pearl-Studded Club", "main_hand", W, "mace_1h", "strength_crit"),
        ("Clam-Bed Waders", "legs", A, "leather", "agility"),
        ("Pearlthief's Necklace", "neck", A, None, "caster"),
        ("Glinting Scale Girdle", "waist", A, "mail", "tide_healer"),
        ("Chieftain's Shell Pauldrons", "shoulder", A, "plate", "tank")],
    "Old Mudsnout": [
        ("Mudsnout's Tooth", "main_hand", W, "dagger", "rogue_crit"),
        ("Blue Hole Wrap", "chest", A, "cloth", "healer"),
        ("Silty Mail Gauntlets", "hands", A, "mail", "hunter"),
        ("Lagoon-Floor Sabatons", "feet", A, "plate", "strength"),
        ("Mudsnout-Hide Cloak", "back", A, None, "bear")],
    "The Brass Widow": [
        ("Widow's Brass Bracers", "wrist", A, "plate", "crusader"),
        ("Hold-Dweller's Hood", "head", A, "cloth", "shadow"),
        ("Barnacled Jerkin", "chest", A, "leather", "feral"),
        ("Wreck-Brass Signet", "ring", A, None, "strength_hit"),
        ("Graveyard Gaff", "main_hand", W, "polearm", "trailblazer")],
    "Sea-Witch Ilvenna": [
        ("Ilvenna's Brine Lance", "main_hand", W, "staff", "frost"),
        ("Drop-off Mantle", "shoulder", A, "mail", "mail_caster"),
        ("Witch-Silk Slippers", "feet", A, "cloth", "spirit_healer"),
        ("Current-Twisted Belt", "waist", A, "leather", "assassin"),
        ("Favourite's Pendant", "neck", A, None, "haste_caster")],
    "Tangleking Mrrglash": [
        ("Kelp-Crowned Spear", "main_hand", W, "polearm", "bruiser"),
        ("Tangle-Woven Gloves", "hands", A, "cloth", "caster_crit"),
        ("Murloc King's Mail", "chest", A, "mail", "earthen"),
        ("Frond-Lashed Bracers", "wrist", A, "leather", "healer"),
        ("Tangleking's Tower Shield", "off_hand", W, "shield", "bulwark")],
    "Old Goldenwing": [
        ("Goldenwing Barb", "main_hand", W, "sword_1h", "agility"),
        ("Sunshaft Circlet", "head", A, "leather", "wildheart"),
        ("Gilded Ray-Skin Leggings", "legs", A, "mail", "hunter_crit"),
        ("Sunlit Cord", "waist", A, "cloth", "holy"),
        ("Goldenwing Band", "ring", A, None, "mender")],
    "Hymnback": [
        ("Cathedral Chain Coif", "head", A, "mail", "tide_healer"),
        ("Hymnback's Hide Leggings", "legs", A, "leather", "bear"),
        ("Chorister's Robe", "chest", A, "cloth", "void"),
        ("Plate of the Still Listener", "hands", A, "plate", "warden"),
        ("Hymnal of the Cathedral", "off_hand", W, "tome", "nature")],
    "Stalk-Mistress Vashra": [
        ("Vashra's Venomed Trident", "main_hand", W, "polearm", "strength_haste"),
        ("Huntress's Kelp Cowl", "head", A, "cloth", "precise_caster"),
        ("Stalker-Scale Boots", "feet", A, "mail", "skirmisher"),
        ("Grotto Jerkin", "chest", A, "leather", "rogue_crit"),
        ("Court Huntress's Cloak", "back", A, None, "hunter")],
    "Tidehunter Zhaliss": [
        ("Spire-Spear of Zhaliss", "ranged", W, "thrown", "deadeye"),
        ("Undertow Breastplate", "chest", A, "plate", "vanguard"),
        ("Tide-Spire Treads", "feet", A, "leather", "feral"),
        ("Zhaliss's Wrapped Bracers", "wrist", A, "cloth", "frost"),
        ("Guardian's Tide-Ring", "ring", A, None, "tank_any")],
    "Rootgrinder": [
        ("Rootgrinder's Claw", "main_hand", W, "fist_weapon", "trailblazer"),
        ("Silt-Crusted Legplates", "legs", A, "plate", "shield_tank"),
        ("Holdfast Bark Mantle", "shoulder", A, "leather", "healer"),
        ("Grinder-Shell Vest", "chest", A, "mail", "marksman"),
        ("Silt-Field Sash", "waist", A, "cloth", "nature")],
    "The Duchess of Spines": [
        ("Duchess's Spine Wand", "ranged", W, "wand", "fire"),
        ("Fan-Ledge Gloves", "hands", A, "leather", "assassin"),
        ("Lionfish Scale Coif", "head", A, "mail", "hunter_precise"),
        ("Spined Pauldrons", "shoulder", A, "plate", "strength_crit"),
        ("Duchess's Choker", "neck", A, None, "spirit_healer")],
    "Kingband": [
        ("Kingband's Fang", "main_hand", W, "dagger", "caster_crit"),
        ("Banded Leggings", "legs", A, "cloth", "dark_haste"),
        ("Lip-Diver's Gauntlets", "hands", A, "mail", "mail_caster"),
        ("Chain-Link Girdle", "waist", A, "plate", "tank"),
        ("Krait-Skin Cloak", "back", A, None, "rogue_crit")],
    "Eight-Hands Ola": [
        ("Ola's Ink-Black Mace", "main_hand", W, "mace_1h", "high_healer"),
        ("Eight-Armed Wrap", "chest", A, "leather", "skirmisher"),
        ("Terrace-Diver's Gloves", "hands", A, "cloth", "arcane"),
        ("Suckered Bracers", "wrist", A, "mail", "hunter_crit"),
        ("Pulled-Under Ring", "ring", A, None, "agility")],
    "Barnaby the Bumphead": [
        ("Bumphead Maul", "main_hand", W, "mace_2h", "bruiser"),
        ("Coral-Crunch Helm", "head", A, "plate", "bulwark"),
        ("Garden Gate Leggings", "legs", A, "leather", "feral"),
        ("Bad-Mood Mantle", "shoulder", A, "cloth", "fire"),
        ("Barnaby's Lucky Scale", "neck", A, None, "tank_any")],
    "Eelmaster Szoth": [
        ("Szoth's Eel-Goad", "main_hand", W, "staff", "storm"),
        ("Pen-Keeper's Hauberk", "chest", A, "mail", "tide_healer"),
        ("Eel-Handler's Gloves", "hands", A, "plate", "crusader_crit"),
        ("Spawning-Pen Boots", "feet", A, "cloth", "caster"),
        ("Goad-Wrapped Belt", "waist", A, "leather", "bear")],
    "The Unbowed Sentinel": [
        ("Sentinel's Carved Bulwark", "off_hand", W, "shield", "tank_weapon"),
        ("Crowned Way Greathelm", "head", A, "plate", "plate_healer"),
        ("Unbowed Leggings", "legs", A, "mail", "sharpshooter"),
        ("Carved-Stone Circlet", "head", A, "cloth", "arcane_crit"),
        ("Older Than the Court", "ring", A, None, "caster")],
    "The Long Lantern": [
        ("Long Lantern Tome", "off_hand", W, "tome", "holy"),
        ("Chain-of-Lights Vest", "chest", A, "leather", "hunter_precise"),
        ("Lit-From-Within Robe", "chest", A, "cloth", "mender"),
        ("Rift-Glow Bracers", "wrist", A, "mail", "storm"),
        ("Stretched-Light Cloak", "back", A, None, "caster_crit")],
    "Captain Abernathy Cole": [
        ("Cole's Waterlogged Cutlass", "main_hand", W, "sword_1h", "warblade"),
        ("Captain's Drowned Greatcoat", "chest", A, "leather", "agility"),
        ("Sinkhole Plate Boots", "feet", A, "plate", "tank"),
        ("Officer's Sea-Silk Gloves", "hands", A, "cloth", "shadow_sturdy"),
        ("Deepcaller's Old Compass", "neck", A, None, "hunter")],
    "Hagmother": [
        ("Hagmother's Knotted Lash", "main_hand", W, "fist_weapon", "agility"),
        ("Slime-Slick Leggings", "legs", A, "mail", "tide_healer"),
        ("Trench-Lip Treads", "feet", A, "leather", "bear"),
        ("Smothering Shroud", "chest", A, "cloth", "dark_haste"),
        ("Hagmother's Spine Pauldrons", "shoulder", A, "plate", "warden")],
    "The Dimmed Lamp": [
        ("Dimmed Lamp Wand", "ranged", W, "wand", "void"),
        ("Cold-Glow Gloves", "hands", A, "leather", "healer"),
        ("Light-Gone-Out Helm", "head", A, "mail", "mail_caster"),
        ("Descent Girdle", "waist", A, "plate", "strength_hit"),
        ("Someone's Last Ring", "ring", A, None, "spirit_healer")],
}


def B(level):
    return int(303 + 4 * (min(level, 47) - 37) + 1.5 * max(0, level - 47))


def kit(name):
    """The sea's rare shape (tools/build_sea_kelp_content.kit's last branch)."""
    s, names = RARES[name][6], RARES[name][7]
    b = B(60)
    last = (shield(names[3], int(b * 1.2), school=s) if s in ("arcane", "frost") else enrage(names[3], int(b * 0.15), s))
    return [dmg(names[0], b, school=s), dmg(names[1], int(b * 0.8), cooldown=4, school=s, is_aoe=True),
            stun(names[2], int(b * 0.85), cooldown=5, school=s),
            dmg(f"{names[0]}, Again", int(b * 1.7), cooldown=5, school=s), last]


def sprite_id(name):
    return "sea_rare_" + kit_slug(name)


def recolour(name):
    from PIL import Image
    _m, _s, base, hue, sat, *_r = RARES[name]
    img = Image.open(ROOT / f"assets/creatures/{base}.png").convert("RGBA")
    px = img.load()
    for y in range(img.height):
        for x in range(img.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            h, ls, s = colorsys.rgb_to_hls(r / 255, g / 255, b / 255)
            h = (h + hue) % 1.0
            s = min(1.0, s * sat)
            rr, gg, bb = colorsys.hls_to_rgb(h, ls, s)
            px[x, y] = (int(rr * 255), int(gg * 255), int(bb * 255), a)
    w, h = img.size
    img = img.resize((int(w * 1.12), int(h * 1.12)), Image.LANCZOS)
    img.save(ROOT / f"assets/creatures/{sprite_id(name)}.png")


def build_loot(bad):
    import build_crafted_gear as C
    import build_faction_rewards as BFR
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    C.PICKER = Picker()
    out = {}
    for rare, rows in POOLS.items():
        ilvl = ILVL[RARES[rare][0]]
        built = []
        for (nm, slot, kind, typ, ident) in rows:
            iid = "searare_" + kit_slug(nm)
            d, b = BFR.author_unique(iid, nm, slot, kind, typ, ident, ilvl, "rare", "", 0)
            bad += [f"{rare}: {x}" for x in b]
            for k in ("price", "faction", "flavor_text"):
                d.pop(k, None)
            d["item_id"] = iid
            unclash(d)
            fit_to_curve(d)
            built.append(d)
        out[rare] = built
    return out


def check():
    bad = []
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))["zones"]
    cr = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    taken = {}
    for n, r in RARES.items():
        zone, sub = r[0], r[1]
        subs = (enc.get(zone) or {}).get("subzones") or {}
        if sub not in subs:
            bad.append(f"{n}: {zone} has no subzone {sub}")
            continue
        if any((cr.get(c) or {}).get("is_boss") and not (cr.get(c) or {}).get("quest_only")
               for c in subs[sub].get("creatures", {})):
            bad.append(f"{n}: {sub} already has a rare")
        if (zone, sub) in taken:
            bad.append(f"{n}: shares {sub} with {taken[(zone, sub)]}")
        taken[(zone, sub)] = n
        if n in cr and not cr[n].get("rare_in"):
            bad.append(f"{n}: the name's already a creature")
        if n not in POOLS or len(POOLS[n]) != 5:
            bad.append(f"{n}: five pieces of loot")
    return bad


def main():
    bad = check()
    loot = build_loot(bad)
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for n in RARES:
        recolour(n)
    creatures = {}
    for n, r in RARES.items():
        creatures[n] = {"template": r[5], "level_range": [60, 60], "is_boss": True, "ability_kit": kit_slug(n),
                        "boss_multiplier": 1.8, "rare_in": [[r[0], r[1]]]}
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in RARES}, "ability_kits.json")
    # their sprites: one exact rule each, after the sea's own block
    src = SPRITES.read_text(encoding="utf-8")
    anchor = '    (r"^captain\\ nerezza$", "coral_captain_nerezza"),\n'
    assert anchor in src
    block = "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite_id(n)}"),\n' for n in RARES
                    if f'"{sprite_id(n)}"' not in src)
    if block:
        src = src.replace(anchor, anchor + "    # ---- the sea's second and third rares a map (tools/build_sea_more_rares.py)\n"
                          + block, 1)
        SPRITES.write_text(src, encoding="utf-8")
    LOOT.write_text(json.dumps(dict({"_notes": "The sea's second and third rares a map (tools/build_sea_more_rares.py): "
                                               "one of five a kill, at the tier's rare item level."}, **loot),
                               indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the armour line (fit_to_curve sets the stats; the curve pass sets armour the way every other item's is)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(RARES)} rares, {sum(len(v) for v in loot.values())} items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
