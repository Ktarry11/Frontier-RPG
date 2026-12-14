#!/usr/bin/env python3
"""Crafted epic icons, round 2 (sheets CE1-CE3, claude/crafted_epic_icons_round2_ce.md): slice 96, recolour 89.

    PYTHONPATH=. python3 tools/slice_crafted_epics_ce.py

Kyle, 14 Dec 2026: "write prompts for about 96 new pieces of art. (3 sets of 32 - we can use some of these and retint
if needed)". The three sheets (tools/icon_sheets/crafted_epics_ce1..3.png, gitignored) are 8x4 grids on magenta. Each
cell is cut on the gutters, keyed, de-fringed and centred on a 96x96 square at
assets/icons/gear/gear_epic_crafted_<name>.png (build_crafted_gear.epic_icon_id). Then each of the other 89 crafted epics
takes a drawn icon of the same shape, turned to its own colour (RECOLOUR), so all 185 have a picture of their own.

THE KEY IS PURE MAGENTA ONLY. The collection slicer's test (red and blue far above green) also takes violet cloth, and
these sheets are full of it: Voidweave, Umbrite, Imperial Silk. Here a pixel is background only when it's close to
#FF00FF itself.
"""
import colorsys
import os
import sys

import numpy as np
from PIL import Image
from scipy import ndimage

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_crafted_gear import epic_icon_id  # noqa: E402

SHEETS = "tools/icon_sheets/crafted_epics_{}.png"
OUT = "assets/icons/gear"
SIZE = 96

DRAWN = {
    "ce1": ["Chronoweave Vestments", "Imperial Silk Robe", "Mournweave Robe", "Frostweave Overcoat",
            "Starweave Vestments", "Bell-Silk Vestments", "Liquidator's Hazard Suit", "Highbough Spiritweave Vestments",
            "Chimera Hide Jerkin", "Gloamhide Tunic", "Graft-Grown Jerkin", "Shadow Hunter's Vest",
            "Steppe Rider's Harness", "Timbermaw Ancestor Hide", "Chimera-Scale Hauberk", "Pythonscale Hauberk",
            "Counterpart's Mirrored Hauberk", "Sylvanite Breastplate", "Umbrite Breastplate", "Kor'kron Warplate",
            "Thorium Seam-Plate", "Chronoweave Trousers", "Voidweave Leggings", "Crucible-Glass Leggings",
            "Chimera Hide Leggings", "Bloodhoof Warhide Leggings", "Deepkelp Leggings", "Chimera-Scale Legguards",
            "Coil-Scale Leggings", "Sylvanite Bastion Legplates", "Umbrite Legplates", "Gate-Thane's Granite Legplates"],
    "ce2": ["Chronoweave Cowl", "Imperial Silk Hood", "Zero-Glass Seer's Lenses", "Veil of the Waning Sun",
            "Primal Tribe Headdress", "Stalker's Lenses", "Dragonscale Coif", "Sylvanite Gyro-Goggles",
            "Sylvanite Warhelm", "Eclipsed Crown", "Wreck-Diver's Helm", "Mantle of the Walkout",
            "Navigator's Silk Mantle", "Evergrove Shoulderpads", "Mirrorscale Spaulders", "Dawnsworn Pauldrons",
            "Ghostbone Pauldrons", "Spellbinder's Gloves of the Horn", "Wildheart Grips of the Horn",
            "Drowning-Hand Gauntlets", "Sentinel-Forged Gauntlets", "Stormstep Slippers", "Sharkskin Reef-Walkers",
            "Soulbrand Boots", "Detonator's Greaves", "Forgewarden's Sabatons", "Chronoweave Cloak of Hours",
            "Lifebinder's Belt", "Stormcrown Belt", "Soulbrand Bracers", "Detonator's Bracers", "Wavebreaker Vambraces"],
    "ce3": ["Sylvanite Greataxe", "Shadow-Tempered Fang", "Sylvanite Crusader's Hammer", "Bluffbreaker",
            "Bloodbark War-Spear", "Sunheart Staff", "Stormoak Conduit Staff", "Dreamwillow Greatstaff",
            "Darklight Pendant", "Sunscar Pendant", "Torc of the Skald-Lines", "Sunheart Tideguard",
            "Thunderwrought Bulwark", "Elderwood Grimoire", "Bloodbark Longbow", "Stormoak Greatbow",
            "Vortex-Spring Crossbow", "Khaz Varun Siege Rifle", "Steamwheedle Hand Cannon", "Idol of the Stormtide",
            "Libram of the Inner Door", "Totem of the Four Spires", "Violet-Glass Wand", "Seal-Ring of the First House",
            "Eclipse Garnet Band", "Drowned Signet", "Apex Stalker's Lure", "Galvanic Coil", "Pressure Chronometer",
            "Soulbrand Fetish", "Stormoak Heart", "Surveyor's Compass"],
}

#: colour targets: hue in degrees (None keeps the base's hue), saturation and value multipliers
C = {
    "lilac": (285, 0.55, 1.10), "dusk violet": (275, 0.75, 0.85), "sickly violet-green": (110, 0.70, 0.80),
    "silver-blue": (215, 0.40, 1.10), "pale grey": (200, 0.15, 1.15), "crimson": (355, 1.10, 0.90),
    "deep teal": (180, 1.00, 0.75), "pale": (None, 0.60, 1.15), "dark green-brown": (85, 0.80, 0.70),
    "dawn gold": (40, 0.90, 1.10), "forest green": (110, 0.90, 0.85), "oily black-green": (130, 0.60, 0.55),
    "midnight blue": (230, 0.90, 0.70), "teal": (178, 0.95, 0.95), "iron grey": (210, 0.12, 0.85),
    "ash ember": (20, 0.40, 0.75), "molten red": (8, 1.15, 1.00), "pale white-blue": (205, 0.30, 1.25),
    "fel green": (100, 1.15, 0.95), "charcoal red": (355, 0.55, 0.60), "white sky": (205, 0.30, 1.30),
    "black sickly green": (95, 0.70, 0.55), "earth brown": (28, 0.65, 0.85), "grey-violet": (285, 0.45, 0.70),
    "silver gold": (45, 0.35, 1.15), "bronze": (32, 0.85, 0.95), "deep blue": (225, 0.95, 0.85),
    "ghost green": (140, 0.55, 0.65), "white gold": (48, 0.35, 1.25), "violet-black": (275, 0.85, 0.55),
    "deep green bronze": (125, 0.70, 0.75), "storm blue": (215, 0.85, 0.90), "patchwork brown-green": (60, 0.70, 0.85),
    "brass gold": (42, 1.00, 1.05), "crimson black": (355, 1.05, 0.55), "dull iron-red": (10, 0.45, 0.75),
    "violet": (275, 1.00, 0.95), "deep sea blue": (210, 1.00, 0.70), "bone red": (5, 0.35, 1.15),
    "steel navy": (220, 0.50, 0.80), "violet-grey": (270, 0.35, 0.85), "white": (0, 0.05, 1.35),
    "soot brown": (25, 0.45, 0.60), "red-brown": (12, 0.85, 0.80), "dark grey": (210, 0.15, 0.60),
    "teal pearl": (172, 0.60, 1.10), "pearl grey": (220, 0.12, 1.15), "soft gold-green": (75, 0.70, 1.05),
    "iron brass": (38, 0.55, 0.85), "dark red": (355, 0.95, 0.70), "dark brown-green": (65, 0.65, 0.60),
    "living green": (105, 1.05, 1.00), "darker storm grey": (215, 0.30, 0.65), "blue-violet": (268, 0.95, 0.95),
    "crystal white-violet": (275, 0.30, 1.25), "teal-grey": (185, 0.40, 0.85), "pale gold": (48, 0.55, 1.20),
    "emerald": (140, 1.05, 0.95), "silver-green": (130, 0.30, 1.05), "pale lilac": (285, 0.35, 1.20),
    "honey amber": (35, 1.05, 1.05), "green-brown": (70, 0.70, 0.80), "honey gold": (42, 1.00, 1.15),
    "dark steel": (215, 0.20, 0.60), "storm grey": (210, 0.25, 0.85), "iron black": (215, 0.15, 0.45),
    "warm brown": (25, 0.75, 0.90), "copper": (20, 0.90, 1.00), "violet-crimson": (300, 0.90, 0.70),
    "silver": (0, 0.05, 1.15), "blood red": (355, 1.15, 0.80), "gold black": (45, 0.90, 0.70),
    "icy blue": (195, 0.65, 1.20), "violet moonstone": (215, 0.45, 1.05),
}

#: piece -> (drawn base, colour)
RECOLOUR = {
    "Dreamwoven Robe": ("Highbough Spiritweave Vestments", "lilac"),
    "Duskwaking Archivist's Robe": ("Mournweave Robe", "dusk violet"),
    "Hexweaver's Robe": ("Imperial Silk Robe", "sickly violet-green"),
    "Moonweaver's Robe": ("Starweave Vestments", "silver-blue"),
    "Pale Shark Shroud": ("Bell-Silk Vestments", "pale grey"),
    "Sunreach Regalia": ("Imperial Silk Robe", "crimson"),
    "Undertow Robe": ("Bell-Silk Vestments", "deep teal"),
    "Chimera Mending Robe": ("Chimera Hide Jerkin", "pale"),
    "Chimera Wildstalker Tunic": ("Chimera Hide Jerkin", "dark green-brown"),
    "Dawnwatch Jerkin": ("Steppe Rider's Harness", "dawn gold"),
    "Grovewalker's Harness": ("Graft-Grown Jerkin", "forest green"),
    "Seep-Proof Jerkin": ("Gloamhide Tunic", "oily black-green"),
    "Sentinel's Shadowhide Vest": ("Shadow Hunter's Vest", "midnight blue"),
    "Well-Tender's Hauberk": ("Pythonscale Hauberk", "teal"),
    "Wolf-Rider's Chain Hauberk": ("Counterpart's Mirrored Hauberk", "iron grey"),
    "Ashhold Claimant's Warplate": ("Kor'kron Warplate", "ash ember"),
    "Boiling Fist Warplate": ("Thorium Seam-Plate", "molten red"),
    "Night Watch Breastplate": ("Umbrite Breastplate", "midnight blue"),
    "Pale Flame Warplate": ("Sylvanite Breastplate", "pale white-blue"),
    "Felcloth Leggings": ("Voidweave Leggings", "fel green"),
    "Mournweave Trousers": ("Voidweave Leggings", "charcoal red"),
    "Windwool Leggings": ("Chronoweave Trousers", "white sky"),
    "Deathstalker's Leggings": ("Chimera Hide Leggings", "black sickly green"),
    "Hillshell Legguards": ("Bloodhoof Warhide Leggings", "earth brown"),
    "Gloamscale Leggings": ("Coil-Scale Leggings", "grey-violet"),
    "Argent Lightguard Greaves": ("Sylvanite Bastion Legplates", "silver gold"),
    "Ringwarden's Legplates": ("Gate-Thane's Granite Legplates", "bronze"),
    "Archweaver's Hood": ("Imperial Silk Hood", "deep blue"),
    "Deathwhisper Cowl": ("Imperial Silk Hood", "ghost green"),
    "Lightweave Cowl": ("Chronoweave Cowl", "white gold"),
    "Umbral Shadoweave Cowl": ("Chronoweave Cowl", "violet-black"),
    "Verse-Woven Skald's Hood": ("Chronoweave Cowl", "deep green bronze"),
    "Moonshadow Circlet": ("Veil of the Waning Sun", "silver-blue"),
    "Elementbound Helm": ("Primal Tribe Headdress", "storm blue"),
    "Evergrove Cap": ("Primal Tribe Headdress", "forest green"),
    "Chimera-Scale Helm": ("Dragonscale Coif", "patchwork brown-green"),
    "Cartel Arbitrator's Goggles": ("Sylvanite Gyro-Goggles", "brass gold"),
    "Eclipse Goggles": ("Sylvanite Gyro-Goggles", "crimson black"),
    "Astral Sentinel's Helm": ("Sylvanite Warhelm", "violet moonstone"),
    "Sanctum Spellhelm": ("Sylvanite Warhelm", "violet"),
    "Lure-Light Crown": ("Eclipsed Crown", "deep sea blue"),
    "Unbroken Greathelm": ("Eclipsed Crown", "bone red"),
    "Harbour Guard's Greathelm": ("Wreck-Diver's Helm", "steel navy"),
    "Tidewarden's Helm": ("Wreck-Diver's Helm", "teal"),
    "Overseer's Survey Mantle": ("Navigator's Silk Mantle", "violet-grey"),
    "White Felt Mantle": ("Mantle of the Walkout", "white"),
    "Astral Sentinel's Pauldrons": ("Dawnsworn Pauldrons", "silver-blue"),
    "Doorwatch Pauldrons": ("Ghostbone Pauldrons", "iron grey"),
    "Soulcloth Gloves": ("Spellbinder's Gloves of the Horn", "pearl grey"),
    "Windwool Gloves": ("Spellbinder's Gloves of the Horn", "white sky"),
    "Ingot-Handler's Grips": ("Wildheart Grips of the Horn", "soot brown"),
    "Bloodhorn Boots": ("Soulbrand Boots", "red-brown"),
    "Breach-Runner's Treads": ("Sharkskin Reef-Walkers", "dark grey"),
    "Tidemother's Greaves": ("Detonator's Greaves", "teal pearl"),
    "Cloak of Nine Voices": ("Chronoweave Cloak of Hours", "pearl grey"),
    "Bloodhorn Bracers": ("Soulbrand Bracers", "red-brown"),
    "Sylvanite Mace of Mending": ("Sylvanite Crusader's Hammer", "soft gold-green"),
    "Hinge-Pin Maul": ("Bluffbreaker", "iron brass"),
    "Blessed Sunheart Staff": ("Sunheart Staff", "white gold"),
    "Bloodbark Staff": ("Dreamwillow Greatstaff", "dark red"),
    "Elder's Rootstaff": ("Dreamwillow Greatstaff", "dark brown-green"),
    "Reclaimer's Living Staff": ("Stormoak Conduit Staff", "living green"),
    "Stormoak Barkguard Staff": ("Stormoak Conduit Staff", "darker storm grey"),
    "Gloam Sapphire Choker": ("Darklight Pendant", "blue-violet"),
    "Lattice-Cut Choker": ("Darklight Pendant", "crystal white-violet"),
    "Stormtide Pendant": ("Darklight Pendant", "teal-grey"),
    "Pendant of the Hanging Light": ("Sunscar Pendant", "pale gold"),
    "Sylvan Emerald Torc": ("Torc of the Skald-Lines", "emerald"),
    "Sylvanite Aegis": ("Thunderwrought Bulwark", "silver-green"),
    "Dreamwillow Warbow": ("Bloodbark Longbow", "pale lilac"),
    "Honeywood Longbow": ("Bloodbark Longbow", "honey amber"),
    "Greatbough Longbow": ("Stormoak Greatbow", "green-brown"),
    "Sunheart Longbow": ("Stormoak Greatbow", "honey gold"),
    "Deadeye Arbalest": ("Vortex-Spring Crossbow", "dark steel"),
    "Pressure-Bolt Launcher": ("Vortex-Spring Crossbow", "brass gold"),
    "Stormoak Crossbow": ("Vortex-Spring Crossbow", "storm grey"),
    "Siege Repeater": ("Khaz Varun Siege Rifle", "iron black"),
    "Sourdough Sharpshooter": ("Khaz Varun Siege Rifle", "warm brown"),
    "Ilvane's Rivet-Cannon": ("Steamwheedle Hand Cannon", "copper"),
    "Sylvanite Hand Cannon": ("Steamwheedle Hand Cannon", "silver-green"),
    "Umbrite Handcannon": ("Steamwheedle Hand Cannon", "violet-crimson"),
    "Ysandra's Tidecalling Totem": ("Totem of the Four Spires", "teal"),
    "Band of the Second Face": ("Seal-Ring of the First House", "silver"),
    "Dawnsworn Band": ("Seal-Ring of the First House", "white gold"),
    "Bloodmoon Signet": ("Eclipse Garnet Band", "blood red"),
    "Goldsmith's Cutthroat Band": ("Eclipse Garnet Band", "gold black"),
    "Band of the Rising Sea": ("Drowned Signet", "teal"),
    "Sylvanite Signet of Frost": ("Drowned Signet", "icy blue"),
}


def cuts(profile, n, size):
    out = [0]
    for k in range(1, n):
        lo, hi = int(size * k / n - size / 14), int(size * k / n + size / 14)
        out.append(lo + int(np.argmin(profile[lo:hi])))
    return out + [size]


def slice_sheet(path, names, cols=8, rows=4):
    rgb = np.asarray(Image.open(path).convert("RGB")).astype(np.int32)
    r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
    bg = (r > 190) & (b > 190) & (g < 90) & (np.abs(r - b) < 70)
    solid = ~bg
    solid = ndimage.binary_opening(solid, iterations=1)
    H, W = solid.shape
    xs, ys = cuts(solid.sum(axis=0), cols, W), cuts(solid.sum(axis=1), rows, H)
    rgb8 = rgb.astype(np.uint8)
    written = []
    for j in range(rows):
        for i in range(cols):
            name = names[j * cols + i]
            cell = np.zeros_like(solid)
            cell[ys[j]:ys[j + 1], xs[i]:xs[i + 1]] = True
            lab, n = ndimage.label(solid & cell)
            if n == 0:
                raise SystemExit(f"{name}: empty cell")
            # the icon and anything near it (sparks, drips), not specks
            sizes = ndimage.sum(np.ones_like(lab), lab, range(1, n + 1))
            keep = np.isin(lab, [k + 1 for k, s in enumerate(sizes) if s >= max(30, sizes.max() * 0.002)])
            yy, xx = np.where(keep)
            y0, y1, x0, x1 = yy.min(), yy.max() + 1, xx.min(), xx.max() + 1
            alpha = np.where(keep, 255, 0).astype(np.uint8)
            rgba = np.dstack([rgb8, alpha])[y0:y1, x0:x1].copy()
            # de-fringe: pull magenta spill out of the edge pixels
            edge = keep[y0:y1, x0:x1] & ~ndimage.binary_erosion(keep[y0:y1, x0:x1], iterations=2)
            rr, gg, bb = (rgba[..., c].astype(int) for c in range(3))
            spill = edge & (np.minimum(rr, bb) > gg + 40)
            lim = gg + 40
            rgba[..., 0] = np.where(spill, np.minimum(rr, lim), rr)
            rgba[..., 2] = np.where(spill, np.minimum(bb, lim), bb)
            im = Image.fromarray(rgba, "RGBA")
            side = int(max(im.width, im.height) * 1.08)
            sq = Image.new("RGBA", (side, side), (0, 0, 0, 0))
            sq.paste(im, ((side - im.width) // 2, (side - im.height) // 2), im)
            dst = os.path.join(OUT, epic_icon_id(name) + ".png")
            sq.resize((SIZE, SIZE), Image.LANCZOS).save(dst)
            written.append(dst)
    return written


def dominant_hue(rgba):
    a = rgba[..., 3] > 128
    rgbf = rgba[..., :3][a].astype(float) / 255.0
    mx, mn = rgbf.max(axis=1), rgbf.min(axis=1)
    sat = (mx - mn) / np.maximum(mx, 1e-6)
    pick = sat > 0.25
    if pick.sum() < 20:
        return None
    h = np.array([colorsys.rgb_to_hsv(*p)[0] for p in rgbf[pick][::7]])
    ang = h * 2 * np.pi
    return (np.degrees(np.arctan2(np.sin(ang).mean(), np.cos(ang).mean())) % 360)


#: pieces whose base sits too near their colour, or carries two strong colours, for a hue turn to tell them apart
#: (checked by eye, 14 Dec 2026): these are tinted whole to their colour instead, shading kept
TINT = {"Gloam Sapphire Choker", "Eclipse Goggles", "Sanctum Spellhelm", "Umbrite Handcannon", "Bloodmoon Signet",
        "Cartel Arbitrator's Goggles", "Pressure-Bolt Launcher", "Ilvane's Rivet-Cannon", "Goldsmith's Cutthroat Band",
        "Bloodhorn Boots", "Bloodhorn Bracers"}


def recolour(src, dst, target, tint=False):
    hue, smul, vmul = C[target]
    im = Image.open(src).convert("RGBA")
    rgba = np.asarray(im).copy()
    base = dominant_hue(rgba)
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    if tint and hue is not None:
        hsv[..., 0] = hue / 360.0 * 255.0
        hsv[..., 1] = np.maximum(hsv[..., 1], 90.0)
    elif hue is not None and base is not None:
        hsv[..., 0] = (hsv[..., 0] + (hue - base) / 360.0 * 255.0) % 255.0
    hsv[..., 1] = np.clip(hsv[..., 1] * smul, 0, 255)
    hsv[..., 2] = np.clip(hsv[..., 2] * vmul, 0, 255)
    out = np.asarray(Image.fromarray(hsv.astype(np.uint8), "HSV").convert("RGB"))
    Image.fromarray(np.dstack([out, rgba[..., 3]]), "RGBA").save(dst)


def main():
    made = []
    for key, names in DRAWN.items():
        made += slice_sheet(SHEETS.format(key), names)
    for piece, (base, colour) in RECOLOUR.items():
        dst = os.path.join(OUT, epic_icon_id(piece) + ".png")
        recolour(os.path.join(OUT, epic_icon_id(base) + ".png"), dst, colour, tint=piece in TINT)
        made.append(dst)
    print(f"{len(made)} crafted epic icons written ({sum(len(v) for v in DRAWN.values())} drawn, {len(RECOLOUR)} recoloured)")


if __name__ == "__main__":
    main()
