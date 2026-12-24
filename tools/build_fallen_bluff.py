#!/usr/bin/env python3
"""THE FALLEN BLUFF's creatures and kits (docs/fallen_bluff_raid_design.md). Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_fallen_bluff.py

Writes the raid's creatures (level 60, raid strength), their kits, the sprites they use and each map's encounter table. The
fights are combat/encounters/fallen_bluff.py; health and damage are data/raids/scale.json, fitted by tools/fit_raids.py.

Kyle, 6 Dec 2026: "reuse demons and props when possible". The bosses are his own sheets. The ordinary dead are Mulgore's
creatures under the raid's own names, and the things a fight puts up (a chain, a hide, a rack) are cut from Mulgore's props
into creature pictures here (OBJECTS). It refuses to overwrite a creature or a kit that isn't its own.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero import dmg, dot, debuff, buff, heal, STUN  # noqa: E402,F401

CREATURES = ROOT / "data/creatures/creatures.json"
KITS = ROOT / "data/creatures/ability_kits.json"
SPRITES = ROOT / "data/raids/raid_sprites.json"
ENCOUNTERS = ROOT / "data/creatures/encounters.json"
TAG = "fallen_bluff"
PARENT = "The Fallen Bluff Approach"

WARDEN, PACK, SKORRAG = "The Lift-Warden", "The Hungering Pack", "Skorrag the Tanner"
NAHARI = "Nahari, the Huntress Who Rises"
OROKEN, DRINKER, MOTHER = "Oroken, the Strung Shaman", "The Vision-Drinker", "The Mourning Mother"
CHOIR, ENGINE, NEYANI = "The Choir of Elders", "The Ancestor-Engine", "Neyani Gloomwalker, the Unbloomed"
TOTEM, VORGHAST, IXAVETH = "The Totem of Mouths", "Vorghast, the Butcher of the Bluff", "Ixaveth, Mother of Hooks"
CAIRNE = "Cairne Bloodhoof, Unmade"
BOSSES = [WARDEN, PACK, SKORRAG, NAHARI, OROKEN, DRINKER, MOTHER, CHOIR, ENGINE, NEYANI, TOTEM, VORGHAST, IXAVETH, CAIRNE]
#: what only a fight puts up
ADDS = ("The Lift Chain", "The Wolf's Head", "The Kodo's Head", "The Lion's Head", "Stolen Hide", "A Shape in the Trees",
        "Nahari's Hound", "Hide With Nobody In It", "Totem of Cinders", "Totem of Drowning", "Totem of Grinding", "Totem of Howling", "Loose Eye",
        "Reaching Hand", "One of the Kept", "The One She Held Longest", "The Wheel Itself", "Bound Ancestor", "Bud on the Branch",
        "Risen by the Call", "A Chain Between Two", "Handmaid of Hooks", "Grabbing Hand", "One of His Arms", "The Other Head")
MAPS = {"landing": "The Fallen Bluff", "hunter": "The Fallen Bluff: The Hunter Rise", "spirit": "The Fallen Bluff: The Spirit Rise",
        "elder": "The Fallen Bluff: The Elder Rise", "high": "The Fallen Bluff: The High Rise", "sun": "The Fallen Bluff: The Black Sun"}
STILL = [dmg("Creak", 1)]

#: name -> (template, kit, elite, the map it walks)
ROWS = {
    # ------------------------------------------------------------------ the Landing
    WARDEN: ("elemental_bruiser", [dmg("Trample", 430), dmg("Tail of Chains", 240, 5)], False, "landing"),
    "Risen Bluff-Guard": ("humanoid_warrior", [
        dmg("Broken Runespear", 320), dmg("Shield Shove", 230, 5, rider=STUN),
        debuff("War Cry Gone Wrong", 6, {"attack_power": -60}, 3, aoe=True)], False, "landing"),
    "Chain-Fed Hound": ("demon_hound", [
        dmg("Bite", 300), dot("Hooked Bite", 60, 4, "physical", 3), dmg("Snap at the Heels", 260, 5)], False, "landing"),
    "Lift-Winder": ("humanoid_warrior", [
        dmg("Crank Handle", 340), dmg("Hook and Haul", 250, 5, rider=STUN),
        buff("Wound Tight", 6, {"attack_power": 90}, 3)], True, "landing"),
    # ------------------------------------------------------------------ the Hunter Rise
    PACK: ("beast_fast", [dmg("Three Sets of Teeth", 420), dmg("Knock Down", 240, 6)], False, "hunter"),
    SKORRAG: ("humanoid_warrior", [dmg("Trimming Cut", 410), dmg("Pull the Thread", 250, 6)], False, "hunter"),
    NAHARI: ("humanoid_ranged", [dmg("Hunting Knife", 400), dmg("Low Shot", 260, 5)], False, "hunter"),
    "Trophy Stalker": ("beast_fast", [
        dmg("Skinned Claw", 310), dot("Open Him Up", 65, 4, "physical", 3), dmg("Leap From the Post", 270, 5)],
        False, "hunter"),
    "Risen Huntsman": ("humanoid_ranged", [
        dmg("Dead Man's Arrow", 300), dmg("Arrow Down the Row", 200, 5, is_aoe=True),
        debuff("Hobbling Shot", 5, {"haste": -20}, 3)], False, "hunter"),
    "Tanner's Flayer": ("humanoid_warrior", [
        dmg("Scraping Knife", 320), dmg("Tanning Salts", 95, 5, "nature", is_aoe=True)], False, "hunter"),
    "Hide-Laden Kodo": ("elemental_bruiser", [
        dmg("Horned Head", 350), dmg("Stomp", 240, 5, is_aoe=True)], True, "hunter"),
    # ------------------------------------------------------------------ the Spirit Rise
    OROKEN: ("humanoid_caster", [dmg("Loose Spark", 380, 0, "nature"), dmg("Swinging Kick", 240, 6)], False, "spirit"),
    DRINKER: ("elemental_bruiser", [dmg("Wet Teeth", 410), dmg("Look Away", 200, 6, "arcane", is_aoe=True)], False, "spirit"),
    MOTHER: ("elemental_bruiser", [dmg("Cuff", 400), dmg("Pat on the Head", 260, 6)], False, "spirit"),
    "Drowned Seer": ("humanoid_caster", [
        dmg("Cold Vision", 175, 0, "frost"), dot("Last Breath", 65, 4, "frost", 3, "magic"),
        debuff("Told You So", 6, {"hit_rating": -40}, 3)], False, "spirit"),
    "Strung Wailer": ("humanoid_caster", [
        dmg("Wail", 165, 0, "shadow"), dmg("Wail Together", 80, 5, "shadow", is_aoe=True),
        heal("Hum It Better", 420, 6, "nature")], False, "spirit"),
    "Pool Crawler": ("demon_hound", [
        dmg("Mud Bite", 310), dmg("Out of the Silt", 260, 5, rider=STUN), dot("Pool Rot", 60, 4, "nature", 3)], False, "spirit"),
    "Mourner-in-Chains": ("humanoid_warrior", [
        dmg("Chain Swing", 350), dmg("Long Swing", 230, 5, is_aoe=True), buff("Grief", 6, {"attack_power": 90}, 3)], True, "spirit"),
    # ------------------------------------------------------------------ the Elder Rise
    CHOIR: ("humanoid_caster", [dmg("Wrath, Badly", 640, 0, "nature"), dmg("Swat", 420, 6)], False, "elder"),
    ENGINE: ("elemental_bruiser", [dmg("Turn Over", 640), dmg("Grind Down", 400, 6)], False, "elder"),
    NEYANI: ("elemental_bruiser", [dmg("Bone Branch", 400), dmg("Root Through", 250, 6, "nature")], False, "elder"),
    "Rootbound Elder": ("humanoid_caster", [
        dmg("Splinter", 175, 0, "nature"), debuff("Root Him", 6, {"haste": -25}, 3, "nature", dispel="magic"),
        heal("Sap", 420, 6, "nature")], False, "elder"),
    "Grasping Root": ("elemental_bruiser", [
        dmg("Drag Under", 330), dmg("Whip Round", 220, 5, is_aoe=True), dot("Bark Under the Skin", 60, 4, "nature", 3)], False, "elder"),
    "Wheel-Hand": ("humanoid_warrior", [
        dmg("Spanner", 340), dmg("Put Your Back Into It", 240, 5, rider=STUN), buff("Overtime", 6, {"attack_power": 90}, 3)], True, "elder"),
    "Heartwood Hulk": ("elemental_bruiser", [
        dmg("Trunk", 360), dmg("Timber", 250, 5, is_aoe=True), buff("Ring by Ring", 6, absorb=1100, turns=3, school="nature")], True, "elder"),
    # ------------------------------------------------------------------ the High Rise
    TOTEM: ("elemental_bruiser", [dmg("Bite Down", 400), dmg("All Talking", 210, 6, "shadow", is_aoe=True)], False, "high"),
    VORGHAST: ("humanoid_warrior", [dmg("Chop", 440), dmg("Off the Bone", 260, 6)], False, "high"),
    IXAVETH: ("humanoid_caster", [dmg("Needle", 390), dmg("Tidy", 240, 6, "shadow")], False, "high"),
    "Chieftain's Guard": ("humanoid_warrior", [
        dmg("Halberd Without a Head", 350), dmg("Drive Them Back", 230, 5, rider=STUN),
        buff("For the Chieftain", 6, {"attack_power": 90}, 3)], False, "high"),
    "Butcher's Boy": ("humanoid_warrior", [
        dmg("Little Cleaver", 330), dot("Practice Cut", 65, 4, "physical", 3), dmg("Ask Him Nicely", 250, 5)], False, "high"),
    "Hook Novice": ("humanoid_caster", [
        dmg("Thrown Hook", 300), dmg("Count to Ten", 85, 5, "shadow", is_aoe=True), heal("Mend the Hem", 420, 6, "shadow")], False, "high"),
    "Rack Brute": ("elemental_bruiser", [
        dmg("Rack and All", 370), dmg("Falls On You", 250, 5, is_aoe=True)], True, "high"),
    # ------------------------------------------------------------------ the Black Sun
    CAIRNE: ("humanoid_warrior", [dmg("Swing for Somebody Else", 440), dmg("Whose Hoof Is This", 260, 6)], False, "sun"),
}
for _n, _w in (("Totem of Cinders", "spirit"), ("Totem of Drowning", "spirit"), ("Totem of Grinding", "spirit"), ("Totem of Howling", "spirit"),
               ("Reaching Hand", "spirit"), ("The One She Held Longest", "spirit"), ("The Wheel Itself", "elder"), ("Bud on the Branch", "elder"),
               ("A Chain Between Two", "high"), ("Grabbing Hand", "sun"), ("One of His Arms", "sun"), ("The Other Head", "sun")):
    ROWS[_n] = ("elemental_bruiser", STILL, False, _w)
ROWS["Hide With Nobody In It"] = ("humanoid_warrior", [dmg("Empty Sleeve", 280), dmg("Fold Over", 220, 5)], False, "hunter")
ROWS["Loose Eye"] = ("elemental_caster", [dmg("Stare", 150, 0, "arcane")], False, "spirit")
ROWS["One of the Kept"] = ("humanoid_warrior", [dmg("Don't Leave", 280), dmg("Hold Still", 220, 5)], False, "spirit")
ROWS["Bound Ancestor"] = ("humanoid_warrior", [dmg("Sorry", 290), dmg("Can't Stop It", 230, 5)], False, "elder")
ROWS["Risen by the Call"] = ("humanoid_warrior", [dmg("Broken Runespear", 290)], False, "high")
ROWS["Handmaid of Hooks"] = ("humanoid_caster", [dmg("Stitch", 140, 0, "shadow")], False, "high")
for _n, _k in (("The Wolf's Head", "Worry"), ("The Kodo's Head", "Worry"), ("The Lion's Head", "Worry")):
    ROWS[_n] = ("beast_fast", [dmg(_k, 1)], False, "hunter")
ROWS["The Lift Chain"] = ("elemental_bruiser", STILL, False, "landing")
ROWS["Stolen Hide"] = ("elemental_bruiser", STILL, False, "hunter")
ROWS["A Shape in the Trees"] = ("elemental_bruiser", STILL, False, "hunter")
ROWS["Nahari's Hound"] = ("demon_hound", [dmg("Dead Jaws", 280), dot("Won't Let Go", 60, 4, "physical", 3)], False, "hunter")

SPRITE = {
    WARDEN: "fb_lift_warden", PACK: "fb_hungering_pack", SKORRAG: "fb_tanner", NAHARI: "fb_huntress_who_rises",
    "Risen Bluff-Guard": "fb_risen_brave", "Chain-Fed Hound": "na_seam_hound", "Lift-Winder": "na_chainwarden",
    "Trophy Stalker": "ft_hunter_rise_stalker", "Risen Huntsman": "na_penitent_brave", "Tanner's Flayer": "na_hookwright",
    "Hide-Laden Kodo": "na_patchwork_kodo", "Nahari's Hound": "na_seam_hound",
    "The Wolf's Head": "fb_hungering_pack", "The Kodo's Head": "fb_hungering_pack", "The Lion's Head": "fb_hungering_pack",
    OROKEN: "fb_pain_shaman", DRINKER: "fb_vision_drinker", MOTHER: "fb_mourning_mother", CHOIR: "fb_choir_of_elders",
    ENGINE: "fb_ancestor_engine", NEYANI: "fb_rootflesh_elder", TOTEM: "fb_totem_of_mouths", VORGHAST: "fb_butcher_of_the_bluff",
    IXAVETH: "fb_mother_of_hooks", CAIRNE: "fb_cairne_chained",
    # the four of him, and the end (combat/encounters/fallen_bluff.Cairne, engine "_looks_like")
    "Cairne, Chained": "fb_cairne_chained", "Cairne, Splitting": "fb_cairne_splitting", "Cairne, Two of Him": "fb_cairne_two_of_him",
    "Cairne, Unmade": "fb_cairne_unmade_v2", "Cairne, the Last of Him": "fb_cairne_unmade",
    "Drowned Seer": "na_choir_lantern_bearer", "Strung Wailer": "ft_spirit_rise_wailer", "Pool Crawler": "na_pitborn_crawler",
    "Mourner-in-Chains": "na_leashed_penitent", "Rootbound Elder": "na_choir_cantor", "Grasping Root": "ft_rootflesh_creeper",
    "Wheel-Hand": "na_kennel_keeper", "Heartwood Hulk": "na_unfinished_hulk", "Chieftain's Guard": "ft_bluff_fallen_brave",
    "Butcher's Boy": "na_pitborn_wretch", "Hook Novice": "na_hookwright_pilgrim", "Rack Brute": "na_stitched_brute",
    "Totem of Cinders": "fb_obj_totem_fire", "Totem of Drowning": "fb_obj_totem_water", "Totem of Grinding": "fb_obj_totem_earth",
    "Totem of Howling": "fb_obj_totem_air", "Loose Eye": "fb_obj_eye", "Reaching Hand": "fb_obj_hand", "Grabbing Hand": "fb_obj_hand",
    "One of the Kept": "fb_risen_brave", "The One She Held Longest": "na_covered_one", "The Wheel Itself": "fb_ancestor_engine",
    "Bound Ancestor": "fb_obj_ancestor", "Bud on the Branch": "fb_obj_bud", "Risen by the Call": "ft_bluff_fallen_brave",
    "A Chain Between Two": "fb_obj_chain", "Handmaid of Hooks": "na_hookwright_pilgrim", "One of His Arms": "fb_obj_hand",
    "The Other Head": "fb_cairne_two_of_him",
    "The Lift Chain": "fb_obj_chain", "Stolen Hide": "fb_obj_hide", "Hide With Nobody In It": "fb_obj_hide", "A Shape in the Trees": "fb_obj_trophy",
}
#: creature pictures cut from Mulgore's props: sprite -> prop
OBJECTS = {"fb_obj_totem_fire": "na_chained_spirit_totem", "fb_obj_totem_water": "mu_hakan_totem_defiled",
           "fb_obj_totem_earth": "na_defaced_totem", "fb_obj_totem_air": "mu_rr_spirit_totem", "fb_obj_eye": "mu_orb_growth",
           "fb_obj_hand": "mu_crimson_stalks", "fb_obj_ancestor": "mu_rr_scaffold_slipping", "fb_obj_bud": "na_closed_pod",
           "na_covered_one": "na_covered_body",
           "fb_obj_chain": "na_chain_pillar", "fb_obj_hide": "mu_hide_frame", "fb_obj_trophy": "na_hooked_dummy"}


def kit_id(name):
    return "fb_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def objects():
    from PIL import Image
    for sid, prop in OBJECTS.items():
        out = ROOT / f"assets/creatures/{sid}.png"
        a = Image.open(ROOT / f"assets/tiles/mulgore/props/{prop}.png").convert("RGBA")
        a = a.crop(a.getbbox())
        k = min(236 / a.width, 236 / a.height)
        a = a.resize((max(1, round(a.width * k)), max(1, round(a.height * k))), Image.LANCZOS)
        im = Image.new("RGBA", (256, 256))
        im.paste(a, ((256 - a.width) // 2, 250 - a.height))
        im.save(out)


def build():
    objects()
    cdata = json.loads(CREATURES.read_text(encoding="utf-8"))
    kdata = json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    for name, (template, kit, elite, where) in ROWS.items():
        kid = kit_id(name)
        old = creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't the Fallen Bluff's; rename it")
        if kid in kits and (old is None or old.get("ability_kit") != kid):
            raise SystemExit(f"kit {kid} already exists for something else")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES, "ability_kit": kid, "raid": TAG,
               "quest_only": True, "where": where}
        if name in BOSSES:
            row.update(raid_boss=True, boss_multiplier=5.0)
        if elite:
            row["raid_elite"] = True
        row["tune"] = ({"health": 1.0, "damage": 10} if name in BOSSES or name in ADDS else
                       {"health": 3.4, "damage": 12} if elite else {"health": 2.3, "damage": 10})
        creatures[name] = row
        kits[kid] = kit
    CREATURES.write_text(json.dumps(cdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sprites = json.loads(SPRITES.read_text(encoding="utf-8"))
    sprites.update(SPRITE)
    SPRITES.write_text(json.dumps(sprites, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    caves = enc["zones"].setdefault(PARENT, {}).setdefault("caves", {})
    for where, mapname in MAPS.items():
        caves[mapname] = {"name": mapname, "creatures": {
            n: (0 if n in BOSSES else 4) for n, r in ROWS.items()
            if where in (r[3] if isinstance(r[3], tuple) else (r[3],)) and n not in ADDS}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = [s for s in set(SPRITE.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"The Fallen Bluff: {len(ROWS)} creatures and kits written" + (f"; art to come {missing}" if missing else ""))


if __name__ == "__main__":
    build()
