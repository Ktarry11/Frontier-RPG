#!/usr/bin/env python3
"""HIMMELHVAL's creatures and kits (docs/himmelhval_raid.md). Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_himmelhval.py

Writes the raid's creatures (level 60, item level 86), their kits, the sprites they use, each map's encounter table and its entry in data/raids/raids.json. The fights are
combat/encounters/himmelhval.py; health and damage are data/raids/scale.json, fitted by tools/fit_raids.py. The pictures are tools/himmelhval_art.py's and Kyle's own.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero import dmg, dot, debuff, buff, heal, STUN  # noqa: E402

CREATURES, KITS = ROOT / "data/creatures/creatures.json", ROOT / "data/creatures/ability_kits.json"
SPRITES, ENCOUNTERS, RAIDS = ROOT / "data/raids/raid_sprites.json", ROOT / "data/creatures/encounters.json", ROOT / "data/raids/raids.json"
TAG, PARENT = "himmelhval", "Hjarteslag"

HRAFNIR, ULFGRIM, SLIGRA = "Hrafnir Ironhook", "Harvestmaster Ulfgrim", "Sligra, the Lamprey Queen"
JARNKETT, BLODVARR = "Jarnkett, the Chain Colossus", "Blodvarr, the Red Tide"
PERLIND, VARGRIND, HEART = "Perlind, the Pearl Warden", "Vargrind, the Iron Warden", "The Heart of Himmelhval"
BOSSES = [HRAFNIR, ULFGRIM, SLIGRA, JARNKETT, BLODVARR, PERLIND, VARGRIND, HEART]
#: what only a fight puts up (Loose Hook, Sligra's Young and Drum-Smith walk about as well)
ADDS = ("Rigging Line", "Powder Barrel", "Tar Barrel", "Blood Barrel", "Winch Cable", "Sligra's Young", "Chain Serpent", "Boiling Current", "Frozen Current", "Iron Rivet", "Iron Clamp", "Iron Band")
MAPS = {"ship": "Himmelhval", "floor": "Himmelhval: The Cutting Floor", "halls": "Himmelhval: The Red Halls", "heart": "Himmelhval: The Heart"}
STILL = [dmg("Groan", 1)]
#: at item level 86 armor takes nearly all of a plain blow, and nothing takes much off a burn, a chill or a bleed. So the ordinary creatures' are a good deal smaller than their blows are

#: name -> (template, kit, elite, the map it walks)
ROWS = {
    # ------------------------------------------------------------------ the Night Watch
    HRAFNIR: ("humanoid_warrior", [dmg("Long Iron Thrust", 430), dmg("Boot Off the Deck", 250, 5)], False, "ship"),
    "Ironhook Harpooner": ("humanoid_ranged", [dmg("Short Harpoon", 310), dmg("Two in a Row", 210, 5, is_aoe=True), dot("Barbed Head", 9, 4, "physical", 3)], False, "ship"),
    "Loose Hook": ("beast_fast", [dmg("Swing Past", 290), dot("Snagged and Dragged", 9, 4, "physical", 3)], False, "ship"),
    "Ironhook Winchman": ("humanoid_warrior", [dmg("Tarred Rope", 350), dmg("Cable Whip", 240, 5, is_aoe=True), buff("Rolled Sleeves", 6, {"attack_power": 90}, 3)], True, "ship"),
    "Carrion Gull": ("beast_fast", [dmg("Beak Full of Hooks", 300), debuff("Black Wings Everywhere", 5, {"hit_rating": -40}, 3)], False, "ship"),
    # ------------------------------------------------------------------ the Cutting Floor
    ULFGRIM: ("humanoid_warrior", [dmg("Long Knife", 430), dmg("Short Knife", 260, 5)], False, "floor"),
    "Deck Flenser": ("humanoid_warrior", [dmg("Blubber Hook", 320), dmg("Follow the Line", 260, 5)], False, "floor"),
    "Barrel Runner": ("humanoid_warrior", [dmg("Barrel to the Shins", 320), dmg("Mind Your Backs", 230, 5, rider=STUN)], False, "floor"),
    "Deck Foreman": ("humanoid_warrior", [dmg("Whip Handle", 350), debuff("No Lunch Break", 6, {"haste": -20}, 3, aoe=True)], True, "floor"),
    "Deck Chainguard": ("humanoid_warrior", [dmg("Fist of Chain", 330), dmg("Shoulder In", 240, 5, rider=STUN), buff("Heels Down", 6, absorb=900, turns=3, school="physical")], False, "floor"),
    # ------------------------------------------------------------------ the Red Halls
    SLIGRA: ("beast_fast", [dmg("Eleven Rings of Teeth", 430), dmg("Lunge Off the Wall", 260, 5)], False, "halls"),
    JARNKETT: ("elemental_bruiser", [dmg("Fist of Links", 440), dmg("Loose End", 250, 5)], False, "halls"),
    BLODVARR: ("elemental_caster", [dmg("Red Hand", 410, 0, "frost"), dmg("Pull of the Tide", 240, 6, "frost")], False, "halls"),
    "Wound Lamprey": ("beast_fast", [dmg("Sucking Bite", 310), dot("Won't Close Up", 9, 4, "physical", 3)], False, "halls"),
    "Sligra's Young": ("beast_fast", [dmg("Little Teeth", 260)], False, "halls"),
    "Red Droplet": ("elemental_caster", [dmg("Splash Up", 41, 0, "frost"), dot("Clinging Red", 9, 4, "frost", 3, "magic")], False, "halls"),
    "Red Current": ("elemental_bruiser", [dmg("Slow Roll", 25, 0, "fire"), dmg("Fold Over the Top", 14, 5, "fire", is_aoe=True)], True, "halls"),
    "Broken Link": ("elemental_bruiser", [dmg("Iron Drop", 330), dmg("Swing by the End", 230, 5, is_aoe=True)], False, "halls"),
    # ------------------------------------------------------------------ the Heart
    PERLIND: ("humanoid_warrior", [dmg("Spear of the Door", 430, 0, "holy"), dmg("Rim of the Shield", 250, 5)], False, "heart"),
    VARGRIND: ("elemental_bruiser", [dmg("Iron Foot", 440), dmg("Clamp Shut", 260, 5)], False, "heart"),
    HEART: ("elemental_bruiser", [dmg("Surge of Light", 420, 0, "nature"), dmg("Shaken Floor", 200, 5, "nature", is_aoe=True)], False, "heart"),
    "Pearl Sentinel": ("humanoid_warrior", [dmg("Pearl Halberd", 28, 0, "holy"), dmg("Turn You Round", 230, 5, rider=STUN)], False, "heart"),
    "Mother-of-Pearl Ray": ("elemental_caster", [dmg("Cold Wing", 40, 0, "arcane"), dmg("Glide Through", 14, 5, "arcane", is_aoe=True)], False, "heart"),
    "Iron Crawler": ("elemental_bruiser", [dmg("Red-Hot Pincer", 25, 0, "fire"), dot("Burned Through", 9, 4, "fire", 3)], False, "heart"),
    "Drum-Sworn": ("humanoid_warrior", [dmg("Padded Beater", 350), buff("Kept Time", 6, {"attack_power": 90}, 3)], True, "heart"),
    "Drum-Smith": ("humanoid_warrior", [dmg("Band-Smith's Hammer", 320), dmg("Rivet Off the Tongs", 22, 5, "fire")], False, "heart"),
}
for _n, _w in (("Rigging Line", "ship"), ("Powder Barrel", "floor"), ("Tar Barrel", "floor"), ("Blood Barrel", "floor"), ("Winch Cable", "floor"), ("Iron Rivet", "heart"), ("Iron Clamp", "heart"), ("Iron Band", "heart")):
    ROWS[_n] = ("elemental_bruiser", STILL, False, _w)
ROWS["Chain Serpent"] = ("beast_fast", [dmg("Iron Coil", 300), dmg("Hook and Eye", 240, 5)], False, "halls")
ROWS["Boiling Current"] = ("elemental_caster", [dmg("Hot Splash", 150, 0, "fire")], False, "halls")
ROWS["Frozen Current"] = ("elemental_caster", [dmg("Ice-Cold Splash", 150, 0, "frost")], False, "halls")

_own = lambda sid, other: sid if (ROOT / f"assets/creatures/{sid}.png").exists() else other
SPRITE = {
    HRAFNIR: _own("th_boss_hrafnir", "hv_boss_hrafnir"), ULFGRIM: _own("th_boss_ulfgrim", "hv_boss_ulfgrim"), SLIGRA: "th_boss_lamprey_queen", JARNKETT: "th_boss_link_colossus", BLODVARR: "th_boss_red_flood",
    PERLIND: "th_boss_pearl_warden", VARGRIND: "th_boss_iron_clamp", HEART: "th_boss_heart_bound", "The Heart, Bound": "th_boss_heart_bound", "The Heart, Awake": "th_boss_heart_awake",
    "Ironhook Harpooner": "hv_harpooner", "Loose Hook": "hv_hook", "Ironhook Winchman": "hv_winchman", "Carrion Gull": "hv_gull", "Deck Flenser": "hv_flenser", "Barrel Runner": "hv_runner", "Deck Foreman": "hv_foreman",
    "Deck Chainguard": "hv_chainguard", "Wound Lamprey": "hv_lamprey", "Sligra's Young": "hv_young", "Red Droplet": "hv_droplet", "Red Current": "hv_current", "Broken Link": "hv_link", "Pearl Sentinel": "hv_sentinel",
    "Mother-of-Pearl Ray": "hv_ray", "Iron Crawler": "hv_crawler", "Drum-Sworn": "hv_drumsworn", "Drum-Smith": "hv_smith", "Rigging Line": "hv_line", "Winch Cable": "hv_cable", "Powder Barrel": "hv_barrel_powder",
    "Tar Barrel": "hv_barrel_tar", "Blood Barrel": "hv_barrel_blood", "Chain Serpent": "hv_serpent", "Boiling Current": "hv_hot_half", "Frozen Current": "hv_cold_half", "Iron Rivet": "hv_rivet", "Iron Clamp": "hv_clamp",
    "Iron Band": "hv_band",
}
RAID = {
    "name": "Himmelhval", "item_level": 86, "tier": 2, "maps": list(MAPS.values()), "bosses": BOSSES,
    "unlock_quest": "hja_the_night_watch",
    "sealed": "There's a rope ladder let down beside the seal, and it goes up into the dark. You put a foot on it, and somebody a long way up shouts down, \"Who's that?\" You haven't got an answer that he'd like. You'd better talk to Ansgar first.",
    "key_name": "The First Band", "key_text": "It's an iron band, and it's been struck off. Hold it up at the foot of the ladder, and nobody up there will ask you who you are.", "key_icon": "raid_key_himmelhval",
    "loot": "data/loot/raid_himmelhval_loot.json", "trash_epic_chance": 0.01, "material_chance": 0.15,
    "doors": {
        "Himmelhval|166,121": {"after": HRAFNIR, "sealed": "The hoist's been locked off, and Hrafnir's got the pin for it on his belt."},
        "Himmelhval: The Cutting Floor|90,189": {"after": ULFGRIM, "sealed": "You can't get down past the boards while Ulfgrim's still rolling barrels over them."},
        "Himmelhval: The Red Halls|100,203": {"after": [SLIGRA, JARNKETT, BLODVARR], "sealed": "The way on's shut tight. It opens for a moment, and it flinches, and it shuts again. There's still something in these halls that's hurting her."},
    },
}


def kit_id(name):
    return "hv_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def build():
    cdata, kdata = json.loads(CREATURES.read_text(encoding="utf-8")), json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    for name, (template, kit, elite, where) in ROWS.items():
        kid, old = kit_id(name), creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't Himmelhval's; rename it")
        if kid in kits and (old is None or old.get("ability_kit") != kid):
            raise SystemExit(f"kit {kid} already exists for something else")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in BOSSES, "ability_kit": kid, "raid": TAG, "quest_only": True, "where": where}
        if name in BOSSES:
            row.update(raid_boss=True, boss_multiplier=5.0)
        if elite:
            row["raid_elite"] = True
        row["tune"] = {"health": 1.0, "damage": 10} if name in BOSSES or name in ADDS else {"health": 3.4, "damage": 12} if elite else {"health": 2.3, "damage": 10}
        creatures[name], kits[kid] = row, kit
    CREATURES.write_text(json.dumps(cdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kdata, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sprites = json.loads(SPRITES.read_text(encoding="utf-8"))
    sprites.update(SPRITE)
    SPRITES.write_text(json.dumps(sprites, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    caves = enc["zones"].setdefault(PARENT, {}).setdefault("caves", {})
    for where, mapname in MAPS.items():
        caves[mapname] = {"name": mapname, "creatures": {n: (0 if n in BOSSES else 4) for n, r in ROWS.items() if r[3] == where and n not in ADDS}}
    ENCOUNTERS.write_text(json.dumps(enc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    raids = json.loads(RAIDS.read_text(encoding="utf-8"))
    raids["raids"][TAG] = RAID
    RAIDS.write_text(json.dumps(raids, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    missing = [s for s in set(SPRITE.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"Himmelhval: {len(ROWS)} creatures and kits written" + (f"; art to come {missing}" if missing else ""))


if __name__ == "__main__":
    build()
