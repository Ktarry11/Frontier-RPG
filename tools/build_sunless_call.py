#!/usr/bin/env python3
"""THE SUNLESS CALL, the Tempest raid (claude/raid_tier1_design.md, claude/raid_sunless_call_creatures_prompts.md).
Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_sunless_call.py

Kyle, 13 Dec 2026: "First a boat, you fight off the chorus of nine as they try to sink the boat. then we arrive at the
edge of the whirlpool and clear trash then the boss....then we go under and fight trash, boss, trash, boss,
trash...incomplete god being summoned." The god is Shadow of Tethys, and the naga have it wrong: they don't know what
he looks like, they tried to force him into their own idea of a god, and even his shadow won't take the shape.

    the boat        The Chorus of Nine, singing the hull apart
    the rim         trash, then Tidewarden Ssarath
    the descent     trash, then the Drowning Hand
    the floor       trash, High Tidecaller Ysandra, trash, Shadow of Tethys

This writes the raid's creatures (level 60, raid strength), their kits, their sprites and their encounter tables. Every
trash kind has three or four abilities and most have a trick (combat/encounters/sunless_call.py). Health and damage are
each creature's own "tune", fitted with the sims (tools/sim_sunless_call.py). It refuses to overwrite a creature or a
kit that isn't its own.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero import dmg, dot, debuff, buff, heal, STUN  # noqa: E402

CREATURES = ROOT / "data/creatures/creatures.json"
KITS = ROOT / "data/creatures/ability_kits.json"
SPRITES = ROOT / "data/raids/raid_sprites.json"
ENCOUNTERS = ROOT / "data/creatures/encounters.json"
TUNE_PATH = ROOT / "data/raids/sunless_call_tune.json"
TAG = "sunless_call"
#: the maps' parent, for their encounter tables: the raid's way in is on the Ashen Reach's north tip
PARENT = "The Ashen Reach"

CHORUS, SSARATH, HAND = "The Chorus of Nine", "Tidewarden Ssarath", "The Drowning Hand"
YSANDRA, SHADOW = "High Tidecaller Ysandra", "Shadow of Tethys"
BOSSES = [CHORUS, SSARATH, HAND, YSANDRA, SHADOW]
LOW, HIGH, BROKEN = "Chorus Siren, the Low Voice", "Chorus Siren, the High Voice", "Chorus Siren, the Broken Voice"
#: what only a fight calls in
ADDS = (LOW, HIGH, BROKEN, "Spawn of the Shadow", "Finger of the Deep", "Black Pearl", "The Cracked Crown")

SILENCE = {"effect": "debuff", "duration": 1, "stat_mods": {"silenced": 1}}

#: name -> (template, kit, elite, the map it walks)
ROWS = {
    # ------------------------------------------------------------------ the bosses
    CHORUS: ("humanoid_caster", [
        dmg("The First Note", 330, 0, "nature"),
        dmg("Song of the Deep", 240, 4, "nature", is_aoe=True),
        debuff("Drowned Hearing", 5, {"spell_power": -60, "attack_power": -60}, 3, "nature", dispel="magic"),
        heal("Undertone", 1400, 6, "nature"),
    ], False, "boat"),
    SSARATH: ("humanoid_warrior", [
        dmg("Barbed Trident", 420),
        dmg("Breaker", 300, 4, is_aoe=True),
        dot("Barb Wound", 110, 4, "physical", 4, "bleed"),
        buff("Turtle-Shell Guard", 6, {"armor": 600}, 2),
    ], False, "rim"),
    HAND: ("elemental_bruiser", [
        dmg("Open Hand", 400, 0, "frost"),
        dmg("Churn", 290, 4, "frost", is_aoe=True),
        dmg("Held Under", 260, 6, "frost", rider=STUN),
        dot("Saltwater Lungs", 100, 4, "frost", 4),
    ], False, "descent"),
    YSANDRA: ("humanoid_caster", [
        dmg("Black Water Bolt", 380, 0, "shadow"),
        dmg("Tide of Black Water", 280, 4, "shadow", is_aoe=True),
        dot("Ink in the Veins", 110, 4, "shadow", 4, "magic"),
        heal("Tidecaller's Mending", 1800, 6, "shadow"),
    ], False, "floor"),
    SHADOW: ("humanoid_warrior", [
        dmg("A Man's Hand", 460, 0, "frost"),
        dmg("The Deep Presses", 320, 4, "frost", is_aoe=True),
        debuff("Unheard", 5, {"silenced": 1}, 1, "frost", dispel="magic"),
        dot("Sunless Cold", 45, 4, "frost", 4, "magic"),
    ], False, "hush"),
    # ------------------------------------------------------------------ the Chorus's voices (the boat's fight)
    LOW: ("humanoid_caster", [
        dmg("Low Note", 220, 0, "nature"),
        heal("Undertone", 900, 5, "nature"),
        buff("Steady Voice", 6, {"spell_power": 60}, 3, "nature"),
    ], False, "add"),
    HIGH: ("humanoid_caster", [
        dmg("Piercing Note", 230, 0, "nature"),
        dmg("Shatter Glass", 160, 4, "nature", is_aoe=True),
        debuff("Ringing Ears", 5, {"haste": -25}, 2, "nature", dispel="magic"),
    ], False, "add"),
    BROKEN: ("humanoid_caster", [
        dmg("Cracked Shriek", 240, 0, "nature"),
        dmg("Splitting Scream", 190, 5, "nature", rider=STUN),
        dot("Ragged Voice", 60, 4, "nature", 3, "magic"),
    ], False, "add"),
    # ------------------------------------------------------------------ the rim
    "Sunless Myrmidon": ("humanoid_warrior", [
        dmg("Coral Blades", 260),
        dot("Black Coral Cut", 60, 3, "physical", 3, "bleed"),
        buff("Shield Wall of Gold", 6, {"armor": 300}, 2),
    ], False, ("rim", "floor")),
    "Sunless Wavecaller": ("humanoid_caster", [
        dmg("Dark Wave", 240, 0, "frost"),
        dmg("Undertow Bolt", 180, 4, "frost", rider={"effect": "debuff", "duration": 2, "stat_mods": {"haste": -20}}),
        heal("Brine Mending", 800, 5, "nature"),
    ], False, "rim"),
    "Tide Hound": ("beast_fast", [
        dmg("Needle Jaws", 220),
        dot("Saltwater Bite", 55, 3, "physical", 3, "bleed"),
        dmg("Pounce from the Surf", 250, 5, rider={"effect": "debuff", "duration": 2,
                                                   "stat_mods": {"agility": -25}}),
    ], False, "rim"),
    "Breakwater Golem": ("elemental_bruiser", [
        dmg("Anchor Fist", 330),
        dmg("Breakwater Stomp", 210, 4, is_aoe=True),
        buff("Barnacled", 6, {"armor": 500}, 2),
        dmg("Moored", 260, 6, rider=STUN),
    ], True, "rim"),
    "Dragged-Down Deckhand": ("undead_warrior", [
        dmg("Boat Hook", 230),
        debuff("Rope Round the Ankle", 5, {"agility": -30, "haste": -15}, 3),
        dot("Saltwater Rot", 55, 4, "nature", 3, "disease"),
    ], False, "rim"),
    "Spume Elemental": ("elemental_caster", [
        dmg("Spray Lash", 200, 0, "frost"),
        dmg("Burst of Foam", 150, 4, "frost", is_aoe=True),
        debuff("Salt in the Eyes", 5, {"attack_power": -50}, 2, "frost"),
    ], False, "rim"),
    # ------------------------------------------------------------------ the descent
    "Deepwater Lurker": ("beast_large", [
        dmg("Glass Fangs", 260),
        dmg("Coil and Strike", 300, 5, rider={"effect": "debuff", "duration": 1, "is_stun": True, "stat_mods": {}}),
        dot("Deep Venom", 70, 4, "nature", 3, "poison"),
    ], False, "descent"),
    "Glassfin Shoal": ("vermin_swarm", [
        dmg("Thousand Fins", 130, 0, "physical", is_aoe=True),
        dot("Glass Cuts", 45, 3, "physical", 3, "bleed"),
        debuff("Flash of Scales", 4, {"attack_power": -45, "spell_power": -45}, 2),
    ], False, "descent"),
    "Sunless Angler": ("humanoid_warrior", [
        dmg("Needle Underbite", 240),
        debuff("The Lure", 5, {"haste": -20, "dodge_rating": -40}, 2, "nature", dispel="magic"),
        dot("Abyssal Bite", 60, 3, "physical", 3, "bleed"),
    ], False, "descent"),
    "Crushed Wraith": ("undead_caster", [
        dmg("Folded Scream", 230, 0, "shadow"),
        debuff("The Weight Above", 5, {"physical_damage_taken_pct": 15, "magic_damage_taken_pct": 15}, 3,
               "shadow", dispel="magic"),
        dmg("Silent Wail", 160, 4, "shadow", is_aoe=True),
    ], False, ("descent", "hush")),
    "Wreck-Crab Matriarch": ("beast_large", [
        dmg("Crushing Claw", 340),
        dmg("Sweeping Claws", 220, 4, is_aoe=True),
        buff("Into the Wreck", 6, {"armor": 700}, 2),
        dmg("Pinned", 260, 6, rider=STUN),
    ], True, "descent"),
    # ------------------------------------------------------------------ the floor
    "Sunless Acolyte": ("humanoid_caster", [
        dmg("Black Water", 260, 0, "shadow"),
        heal("Prayer to the Wrong God", 1000, 5, "shadow"),
        debuff("Veiled", 6, {"silenced": 1}, 1, "shadow", dispel="magic"),
        dmg("Hymn of Pressure", 170, 4, "shadow", is_aoe=True),
    ], True, "floor"),
    "Pearl-Warden": ("humanoid_warrior", [
        dmg("Short Spear", 300),
        buff("Black Pearl Shield", 5, absorb=1100, turns=3, school="shadow"),
        dmg("Shield Bash", 220, 4, rider=STUN),
    ], True, "floor"),
    "Finger of the Deep": ("elemental_bruiser", [buff("Holds Tight", 99, {"armor": 0}, 1)], False, "add"),
    "Black Pearl": ("elemental_bruiser", [buff("Hangs There", 99, {"armor": 0}, 1)], False, "add"),
    "The Cracked Crown": ("elemental_bruiser", [buff("Sits Crooked", 99, {"armor": 0}, 1)], False, "add"),
    "Spawn of the Shadow": ("undead_warrior", [
        dmg("Cold Hand", 240, 0, "frost"),
        dot("Black Water Grip", 70, 3, "frost", 3),
        debuff("Hush", 5, {"silenced": 1}, 1, "frost", dispel="magic"),
    ], False, "hush"),
    "Hushed Drowner": ("undead_caster", [
        dmg("Seeping Touch", 230, 0, "frost"),
        debuff("Swallowed Sound", 5, {"silenced": 1}, 2, "frost", aoe=False, dispel="magic"),
        dot("Black Water in the Lungs", 65, 3, "frost", 3),
    ], False, "hush"),
}

ELITE_SET = {n for n, r in ROWS.items() if r[2]}

#: creature -> its sprite (assets/creatures/<id>.png, Kyle's sheets SC1 and SC2)
SPRITE = {CHORUS: "sun_siren_low", SSARATH: "sun_ssarath", HAND: "sun_drowning_hand", YSANDRA: "sun_ysandra",
          SHADOW: "sun_shadow_of_tethys", LOW: "sun_siren_low", HIGH: "sun_siren_high", BROKEN: "sun_siren_broken",
          "Sunless Myrmidon": "sun_myrmidon", "Sunless Wavecaller": "sun_wavecaller", "Tide Hound": "sun_tide_hound",
          "Breakwater Golem": "sun_breakwater_golem", "Dragged-Down Deckhand": "sun_deckhand",
          "Spume Elemental": "sun_spume_elemental", "Deepwater Lurker": "sun_deepwater_lurker",
          "Glassfin Shoal": "sun_glassfin_shoal", "Sunless Angler": "sun_angler", "Crushed Wraith": "sun_crushed_wraith",
          "Wreck-Crab Matriarch": "sun_wreck_crab", "Sunless Acolyte": "sun_acolyte", "Pearl-Warden": "sun_pearl_warden",
          "Spawn of the Shadow": "sun_spawn_of_shadow", "Hushed Drowner": "sun_hushed_drowner",
          "Finger of the Deep": "sun_finger", "Black Pearl": "sun_black_pearl", "The Cracked Crown": "sun_cracked_crown"}

#: the raid's maps (tools/handbuilt_sunless_call.py), and which creatures walk each
MAPS = {"boat": "The Sunless Call", "rim": "The Sunless Call: The Rim",
        "descent": "The Sunless Call: The Descent", "floor": "The Sunless Call: The Floor",
        "hush": "The Sunless Call: The Hush"}


def kit_id(name):
    return "sun_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_").replace("__", "_")


def build():
    cdata = json.loads(CREATURES.read_text(encoding="utf-8"))
    kdata = json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    tune = json.loads(TUNE_PATH.read_text(encoding="utf-8")) if TUNE_PATH.exists() else {}
    for name, (template, kit, elite, where) in ROWS.items():
        kid = kit_id(name)
        old = creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't the Sunless Call's; rename it")
        if kid in kits and (old is None or old.get("ability_kit") != kid):
            raise SystemExit(f"kit {kid} already exists for something else")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES, "ability_kit": kid,
               "raid": TAG, "quest_only": True, "where": where}
        if name in BOSSES:
            row["raid_boss"] = True
            row["boss_multiplier"] = 5.0
        if elite:
            row["raid_elite"] = True
        row["tune"] = dict(tune.get(name) or {"health": 1.0, "damage": 1.0})
        creatures[name] = row
        kits[kid] = kit
    CREATURES.write_text(json.dumps(cdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sprites = json.loads(SPRITES.read_text(encoding="utf-8")) if SPRITES.exists() else {}
    sprites.update(SPRITE)
    SPRITES.write_text(json.dumps(sprites, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # one encounter table a map: its boss pinned to its room, its trash laid out by the map's authored packs
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    caves = enc["zones"].setdefault(PARENT, {}).setdefault("caves", {})
    for where, mapname in MAPS.items():
        caves[mapname] = {"name": mapname, "creatures": {n: (0 if n in BOSSES else 4) for n, r in ROWS.items()
                                                         if where in (r[3] if isinstance(r[3], tuple) else (r[3],))
                                                         and n not in ADDS}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = [s for s in set(SPRITE.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"The Sunless Call: {len(ROWS)} creatures and kits written" + (f"; missing art {missing}" if missing else ""))


if __name__ == "__main__":
    build()
