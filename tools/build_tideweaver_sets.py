#!/usr/bin/env python3
"""Add the Tideweaver's T0 and T1 sets to data/items/gear_sets.json (idempotent), with their icons.

    PYTHONPATH=. python3 tools/build_tideweaver_sets.py

Kyle, 20 Dec 2026: the Tideweaver's remaining scope is "new class, T0 armor, T1 armor".

THE NUMBERS ARE THE GAME'S OWN. tools/build_t0_sets.py and tools/build_t1_sets.py can't simply be run again: the
file has been tuned by hand since (4-piece spell power 47, healing 100, T1 at item level 75), and a rebuild would
undo it for every class. So each Tideweaver piece is cloned from the matching cloth piece already in the file and
only its stat SPLIT is turned to spirit, the Tideweaver's main stat:

    T0 (eight pieces, rare, 53-59)   caster  <- the Chronomancer's spirit caster version, as it is
                                     healer  <- the Chronomancer's healer version, spirit and intellect swapped
                                     tank    <- the Cultist's cloth hybrid tank, strength turned to spirit, each
                                                piece scaled to the caster piece's worth
    T1 (six pieces, epic, 75)        one version per spec, from the Chronomancer's T1 (caster, healer) and the
                                     Druid's bear (tank); 2-, 4- and 6-piece bonuses written for the Tideweaver
                                     (the caster and healer 2-pieces are the ones every caster and healer T1 has)

ICONS: a recolour of the Chronomancer's set art; T0 gets one per version, T1 one for all versions as every T1 does (Kyle, 19 Dec 2026: "an item doesn't need a brand-new
icon; colour-tinting or reusing existing icons is fine"), in the Tideweaver's own palettes. Each version gets its
own picture (world/gear_sets.icon_for; tools/qa_t0_set_icons.py claim 2).
"""
import colorsys
import copy
import json
import sys
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data" / "items" / "gear_sets.json"
ICONS = ROOT / "assets" / "icons" / "gear"

T0_NAME, T0_WORD = "Brineward Vestments", "Brineward"
T1_NAME, T1_WORD = "Raiment of the Deep Tide", "Deeptide"

T0_WORDS = {
    "caster": ["Circlet", "Mantle", "Vestments", "Bindings", "Gloves", "Sash", "Trousers", "Slippers"],
    "healer": ["Cowl", "Shoulderpads", "Robe", "Wraps", "Handwraps", "Cord", "Kilt", "Sandals"],
    "tank": ["Greathood", "Shoulderguards", "Chestwrap", "Vambraces", "Handguards", "Waistwrap", "Legwraps", "Footguards"],
}
T0_SLOTS = ["head", "shoulder", "chest", "wrist", "hands", "waist", "legs", "feet"]
T1_SLOTS = ["head", "shoulder", "chest", "hands", "legs", "feet"]
T1_WORDS = {
    "leviathan": ["Crown", "Shellguards", "Carapace", "Grips", "Legguards", "Treads"],
    "wellspring": ["Diadem", "Spaulders", "Vestments", "Handwraps", "Leggings", "Sandals"],
    "abyss": ["Hood", "Mantle", "Robes", "Gloves", "Trousers", "Slippers"],
    "tempest": ["Coif", "Epaulets", "Raiment", "Mitts", "Kilt", "Boots"],
}

CASTER_TWO = {"text": "Your critical strikes have a 25% chance to refund 15% of that ability's cost.",
              "proc": {"trigger": "on_damage_cast", "chance": 25, "icd": 0, "crit_only": True,
                       "refund_cost_pct": 0.15}}
HEALER_TWO = {"text": "Your heals on an ally below 35% health are 15% stronger.",
              "effects": {"low_health_healing_pct": 0.15}}

T1_BONUSES = {
    "leviathan": {
        "2": {"text": "Leviathan's Blood heals you 10% more each turn.", "effects": {"tideweaver_blood_pct": 0.10}},
        "4": {"text": "Barnacle Skin's shell absorbs 15% more.", "effects": {"tideweaver_shell_pct": 0.15}},
        "6": {"text": "Bleed the Tide heals you 25% more.", "effects": {"tideweaver_bleed_pct": 0.25}},
    },
    "wellspring": {
        "2": HEALER_TWO,
        "4": {"text": "Cleansing Current heals 15% more.", "effects": {"ability_tideweaver_current_healing": 0.15}},
        "6": {"text": "The shields Spring Tide leaves are 25% larger. The cap stays.",
              "effects": {"tideweaver_spring_shield": 0.25}},
    },
    "abyss": {
        "2": CASTER_TWO,
        "4": {"text": "Fathom Pressure and Blackwater Lance deal 15% more.",
              "effects": {"ability_tideweaver_fathom_pressure_damage": 0.15,
                          "ability_tideweaver_blackwater_lance_damage": 0.15}},
        "6": {"text": "Hadal Collapse deals 20% more.", "effects": {"ability_tideweaver_hadal_collapse_damage": 0.20}},
    },
    "tempest": {
        "2": CASTER_TWO,
        "4": {"text": "Salt Spray and Shorebreak deal 15% more.",
              "effects": {"ability_tideweaver_salt_spray_damage": 0.15,
                          "ability_tideweaver_shorebreak_damage": 0.15}},
        "6": {"text": "Rogue Wave deals 20% more.", "effects": {"ability_tideweaver_rogue_wave_damage": 0.20}},
    },
}

#: hue (degrees), saturation scale and value scale for each version's icon recolour
T0_TINT = {"caster": (185, 1.0, 1.0), "healer": (205, 0.9, 1.05), "tank": (150, 0.55, 1.0)}
#: T1 has one picture for all four versions, so it takes the class's sea-teal rather than one spec's colour
T1_TINT = {"abyss": (185, 1.0, 1.0)}


def _spirit_first(stats, swap):
    """A primary-stat dict with stats renamed (swap: {old: new}), spirit put first."""
    out = {}
    for k, v in stats.items():
        out[swap.get(k, k)] = out.get(swap.get(k, k), 0) + v
    keys = sorted(out, key=lambda k: (k != "spirit", -out[k]))
    return {k: out[k] for k in keys}


def _match_totals(pieces, like):
    """Scale each piece's primary stats to the same total as `like`'s piece in that slot (tools/qa_gear_sets: an
    exchange between versions must never be an upgrade), keeping its proportions; rounding goes to the main stat."""
    for slot, piece in pieces.items():
        want = sum(like[slot]["primary_stats"].values())
        have = sum(piece["primary_stats"].values())
        if have == want or have <= 0:
            continue
        stats = {k: int(v * want / have) for k, v in piece["primary_stats"].items()}
        main = max(stats, key=stats.get)
        stats[main] += want - sum(stats.values())
        piece["primary_stats"] = {k: v for k, v in stats.items() if v > 0}
    return pieces


def _pieces(src_variant, slots, word, words, swap, sec_swap=None):
    out = {}
    for i, slot in enumerate(slots):
        sp = src_variant["pieces"][slot]
        sec = dict(sp.get("secondary_stats") or {})
        if sec_swap:
            sec = {sec_swap.get(k, k): v for k, v in sec.items()}
        out[slot] = {"name": f"{word} {words[i]}", "primary_stats": _spirit_first(sp["primary_stats"], swap),
                     "secondary_stats": sec}
    return out


def build(sets):
    chrono0, cult0, priest0 = sets["t0_chronomancer"], sets["t0_cultist"], sets["t0_priest"]
    t0 = {
        "name": T0_NAME, "class": "Tideweaver", "tier": "T0", "rarity": "rare", "armor_type": "cloth",
        "slots": copy.deepcopy(priest0["slots"]),
        "variants": {
            "caster": {"label": "Abyss / Tempest", "profile": "caster_spi",
                       "pieces": _pieces(chrono0["variants"]["caster"], T0_SLOTS, T0_WORD, T0_WORDS["caster"], {}),
                       "bonuses": copy.deepcopy(chrono0["variants"]["caster"]["bonuses"])},
            "healer": {"label": "Wellspring", "profile": "healer_spi",
                       "pieces": _pieces(chrono0["variants"]["healer"], T0_SLOTS, T0_WORD, T0_WORDS["healer"],
                                         {"intellect": "spirit", "spirit": "intellect"}),
                       "bonuses": {"2": {"stats": {"spirit": 30}}, "4": {"stats": {"healing_power": 100}}}},
            "tank": {"label": "Leviathan", "profile": "tank_spi",
                     "pieces": _match_totals(_pieces(cult0["variants"]["tank"], T0_SLOTS, T0_WORD, T0_WORDS["tank"],
                                                     {"strength": "spirit"}), chrono0["variants"]["caster"]["pieces"]),
                     # power of one kind (tools/qa_gear_sets), the caster's 47: the Leviathan's threat is its spells
                     "bonuses": {"2": {"stats": {"stamina": 30}}, "4": {"stats": {"spell_power": 47}}}},
        },
    }
    chrono1, druid1 = sets["t1_chronomancer"], sets["t1_druid"]
    t1 = {
        "name": T1_NAME, "class": "Tideweaver", "tier": "T1", "rarity": "epic", "armor_type": "cloth",
        "slots": copy.deepcopy(chrono1["slots"]),
        "variants": {
            "abyss": {"label": "Abyss", "profile": "caster_spi",
                      "pieces": _pieces(chrono1["variants"]["damage"], T1_SLOTS, T1_WORD, T1_WORDS["abyss"], {}),
                      "bonuses": copy.deepcopy(T1_BONUSES["abyss"])},
            "tempest": {"label": "Tempest", "profile": "caster_spi",
                        "pieces": _pieces(chrono1["variants"]["damage"], T1_SLOTS, T1_WORD, T1_WORDS["tempest"], {}),
                        "bonuses": copy.deepcopy(T1_BONUSES["tempest"])},
            "wellspring": {"label": "Wellspring", "profile": "healer_spi",
                           "pieces": _pieces(chrono1["variants"]["time"], T1_SLOTS, T1_WORD, T1_WORDS["wellspring"],
                                             {"intellect": "spirit", "spirit": "intellect"}),
                           "bonuses": copy.deepcopy(T1_BONUSES["wellspring"])},
            "leviathan": {"label": "Leviathan", "profile": "tank_spi",
                          "pieces": _pieces(druid1["variants"]["tank"], T1_SLOTS, T1_WORD, T1_WORDS["leviathan"],
                                            {"agility": "spirit"}, {"dodge_rating": "spell_power"}),
                          "bonuses": copy.deepcopy(T1_BONUSES["leviathan"])},
        },
    }
    return t0, t1


def _tint(src, dst, hue, sat_k, val_k):
    im = Image.open(src).convert("RGBA")
    a = np.asarray(im).astype(np.float32) / 255.0
    rgb, alpha = a[..., :3], a[..., 3:]
    flat = rgb.reshape(-1, 3)
    hsv = np.array([colorsys.rgb_to_hsv(*p) for p in flat])
    hsv[:, 0] = hue / 360.0
    hsv[:, 1] = np.clip(hsv[:, 1] * sat_k, 0, 1)
    hsv[:, 2] = np.clip(hsv[:, 2] * val_k, 0, 1)
    back = np.array([colorsys.hsv_to_rgb(*p) for p in hsv]).reshape(rgb.shape)
    out = np.concatenate([back, alpha], axis=-1)
    Image.fromarray((out * 255).clip(0, 255).astype(np.uint8), "RGBA").save(dst)


SHEET = ROOT / "tools" / "icon_sheets" / "tideweaver_sets.png"


def _sheet_icons():
    """The fourteen pieces Kyle's sheet painted (21 Dec 2026), cut the way every set sheet is cut
    (tools/slice_t0_set_icons.py): row one the T0 set's eight, row two the T1 set's six."""
    sys.path.insert(0, str(ROOT / "tools"))
    import slice_t0_set_icons as S
    rgb = np.asarray(Image.open(SHEET).convert("RGB")).astype(np.float64)
    rows = S.find_icons(rgb)
    flat = [f for r in rows for f in r]
    flat.sort(key=lambda f: (f[1][0].start // 100, f[1][1].start))
    if len(flat) != len(T0_SLOTS) + len(T1_SLOTS):
        raise SystemExit(f"{SHEET.name}: found {len(flat)} icons, want {len(T0_SLOTS) + len(T1_SLOTS)}")
    img = np.asarray(Image.open(SHEET).convert("RGB"))
    cut = [S.cut(img, m, sl) for m, sl in flat]
    return dict(zip(T0_SLOTS, cut[:8])), dict(zip(T1_SLOTS, cut[8:]))


def icons(t0, t1):
    """One picture per piece for every version, as painted: T1 like every class's T1 (Kyle, 5 Dec 2026: "So each
    token we only use identical looks"), and T0 too (Kyle, 21 Dec 2026: "Lets not recolor T0 to save icon space").
    Before the sheet arrived, the Chronomancer's art was recoloured instead."""
    made = 0
    if SHEET.exists():
        p0, p1 = _sheet_icons()
        # one picture for all three T0 versions too (Kyle, 21 Dec 2026: "Lets not recolor T0 to save icon space");
        # tools/qa_t0_set_icons.py lists the set in SHARED_PICTURE
        for slot in T0_SLOTS:
            p0[slot].save(ICONS / f"t0_tideweaver_{slot}.png")
            made += 1
        for slot in T1_SLOTS:
            p1[slot].save(ICONS / f"t1_tideweaver_{slot}.png")
            made += 1
        return made
    for tier, set_id, src_id, slots, tints in (("T0", "t0_tideweaver", "t0_chronomancer", T0_SLOTS, T0_TINT),
                                               ("T1", "t1_tideweaver", "t1_chronomancer", T1_SLOTS, T1_TINT)):
        definition = t0 if tier == "T0" else t1
        kinds = list(definition["variants"])
        if tier == "T1":
            kinds = kinds[:1]
        for vi, kind in enumerate(kinds):
            hue, sk, vk = tints[kind]
            for slot in slots:
                src = ICONS / f"{src_id}_{slot}.png"
                name = f"{set_id}_{slot}" if vi == 0 else f"{set_id}_{slot}__{kind}"
                _tint(src, ICONS / f"{name}.png", hue, sk, vk)
                made += 1
    return made


def main():
    raw = PATH.read_text(encoding="utf-8")
    doc = json.loads(raw)
    sets = doc["sets"]
    t0, t1 = build(sets)
    sets["t0_tideweaver"] = t0
    sets["t1_tideweaver"] = t1
    PATH.write_text(json.dumps(doc, indent=1) + "\n", encoding="utf-8")
    n = icons(t0, t1)
    print(f"t0_tideweaver: {len(t0['variants'])} versions; t1_tideweaver: {len(t1['variants'])} versions; {n} icons")


if __name__ == "__main__":
    sys.exit(main())
