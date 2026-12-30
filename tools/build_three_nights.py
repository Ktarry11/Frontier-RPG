#!/usr/bin/env python3
"""THE THREE NIGHTS' creatures and kits, the second raid of tier 2. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_three_nights.py

Writes the raid's creatures (level 60, item level 86), their kits, the sprites they use, each map's encounter table and its entry in data/raids/raids.json. The fights are combat/encounters/three_nights.py; health and damage are
data/raids/scale.json, fitted by tools/fit_raids.py. The pictures are tools/three_nights_art.py's and Kyle's own.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from tools.build_gallery_zero import dmg, dot, debuff, buff, heal, STUN  # noqa: E402,F401

CREATURES, KITS = ROOT / "data/creatures/creatures.json", ROOT / "data/creatures/ability_kits.json"
SPRITES, ENCOUNTERS, RAIDS = ROOT / "data/raids/raid_sprites.json", ROOT / "data/creatures/encounters.json", ROOT / "data/raids/raids.json"
TAG, PARENT = "three_nights", "The Long Lodge"

HALDAN, CHAMPIONS, EYSTEIN = "Haldan, the Forge King", "The Kings' Champions", "High King Eystein"
NIDGRIM, AURVALD, MORKVIND = "Nidgrim, the House-Eater", "Aurvald, the Lantern King", "Morkvind, the Night Lord"
VIGMAR, HER = "Vigmar, the Last Giant", "Himmelhval, the Broken Chain"
BOSSES = [HALDAN, CHAMPIONS, EYSTEIN, NIDGRIM, AURVALD, MORKVIND, VIGMAR, HER]
#: what only a fight puts up (the Kingsguard, Lamp-Sitters and Cloud Whelps walk about as well)
ADDS = ("Great Bellows", "Swallowed House", "King's Lamp", "Shape in the Dark")
MAPS = {"one": "The Three Nights", "two": "The Three Nights: No Lamps Lit", "three": "The Three Nights: The Last of the Ground"}
STILL = [dmg("Groan", 1)]

#: name -> (template, kit, elite, the map it walks)
ROWS = {
    # ------------------------------------------------------------------ the first night: the chain goes on
    HALDAN: ("humanoid_warrior", [dmg("Swing From the Anvil", 430), dmg("Shoulder Into It", 250, 5)], False, "one"),
    CHAMPIONS: ("humanoid_warrior", [dmg("Whoever's in Front", 430), dmg("Quick Second One", 250, 5)], False, "one"),
    EYSTEIN: ("humanoid_warrior", [dmg("Sword With a Chain On", 440), dmg("Royal Elbow", 250, 5)], False, "one"),
    "Prentice of the First Link": ("humanoid_warrior", [dmg("Tongs to the Ribs", 310), dmg("Bucket of Clinker", 22, 5, "fire", is_aoe=True)], False, "one"),
    "Oath-Night Hauler": ("humanoid_warrior", [dmg("Haul Him In", 320), dmg("Rope Round the Ankles", 230, 5, rider=STUN)], False, "one"),
    "Guest at the Wrong Feast": ("humanoid_warrior", [dmg("Knife Off the Table", 310), debuff("Awkward Toast", 6, {"hit_rating": -40}, 3)], False, "one"),
    "Second to the Champions": ("humanoid_warrior", [dmg("Practiced Cut", 350), buff("Next in Line", 6, {"attack_power": 90}, 3)], True, "one"),
    "Kingsguard of the Feast": ("humanoid_warrior", [dmg("Halberd at Rest", 330), dmg("Mind the King", 240, 5)], False, "one"),
    # ------------------------------------------------------------------ the second night: it never did
    NIDGRIM: ("beast_fast", [dmg("Teeth Like Rafters", 430), dmg("Wing Through a Wall", 260, 5)], False, "two"),
    AURVALD: ("elemental_caster", [dmg("Swing of the Lanterns", 420), dmg("Reach for the Light", 230, 5)], False, "two"),
    MORKVIND: ("humanoid_warrior", [dmg("Long Slow Scythe", 440), dmg("Point of the Antler", 250, 5)], False, "two"),
    "Gloom Hound": ("beast_fast", [dmg("Bite You Don't See", 300), dot("Teeth Left In", 9, 4, "physical", 3)], False, "two"),
    "Lamp-Sitter": ("elemental_bruiser", [dmg("Lean on It", 310), dmg("Out Like That", 28, 5, "shadow")], False, "two"),
    "Neighbor With the Lamp Out": ("humanoid_warrior", [dmg("Kitchen Poker", 300), debuff("Hold Onto Your Sleeve", 5, {"haste": -20}, 3)], False, "two"),
    "Cloud Whelp": ("beast_fast", [dmg("Mouthful of Gutter", 300)], False, "two"),
    "Thing From Under the Stairs": ("elemental_bruiser", [dmg("Hand Out of the Cupboard", 340), dmg("All the Coats at Once", 230, 5, is_aoe=True)], True, "two"),
    # ------------------------------------------------------------------ the third night: she got loose
    VIGMAR: ("humanoid_warrior", [dmg("Old Soldier's Cut", 440), dmg("Boot, Then Knee", 250, 5)], False, "three"),
    HER: ("elemental_bruiser", [dmg("Side of Her", 440), dmg("Links Coming Down", 250, 5)], False, "three"),
    "Giant With Nowhere to Stand": ("humanoid_warrior", [dmg("Doorpost", 350), dmg("Lean on You", 240, 5)], True, "three"),
    "Lightning Off Her Back": ("elemental_caster", [dmg("Little White Fork", 34, 0, "nature"), dmg("All the Hair Up", 14, 5, "nature", is_aoe=True)], False, "three"),
    "Harpooner Who Can't Stop": ("humanoid_ranged", [dmg("Another Harpoon", 310), dmg("And Another", 230, 5)], False, "three"),
    "Echo of the Song": ("elemental_caster", [dmg("Half a Bar", 34, 0, "nature")], False, "three"),
    "Rubble That Used to Be a Town": ("elemental_bruiser", [dmg("Kitchen Wall", 320), dmg("Chimney Pot", 230, 5)], False, "three"),
}
for _n, _w in (("Great Bellows", "one"), ("Swallowed House", "two"), ("King's Lamp", "two"), ("Shape in the Dark", "two")):
    ROWS[_n] = ("elemental_bruiser", STILL, False, _w)

SPRITE = {
    HALDAN: "t2_boss_young_king", CHAMPIONS: "tn_champs_all", "Champions, All Three": "tn_champs_all", "Ingvild of the Two Spears": "t2_boss_champion_harpoon", "Torgeir Sunshield": "t2_boss_champion_flail",
    "Eldrun Stormhand": "t2_boss_champion_storm", "Champions, Eldrun and Ingvild": "tn_champs_ei", "Champions, Eldrun and Torgeir": "tn_champs_et", "Champions, Ingvild and Torgeir": "tn_champs_it",
    EYSTEIN: "t2_boss_high_king", NIDGRIM: "t2_boss_house_eater", AURVALD: "t2_boss_dark_lantern", MORKVIND: "t2_boss_night_lord", VIGMAR: "t2_boss_last_giant", "Vigmar, Both Hands": "tn_vigmar_two",
    "Vigmar, Nothing but Fists": "tn_vigmar_three", HER: "t2_boss_himmelhval_raging", "Himmelhval, First Night": "t2_boss_himmelhval_raging", "Himmelhval, Second Night": "tn_her_second", "Himmelhval, Third Night": "tn_her_third",
    "Prentice of the First Link": "tn_prentice", "Oath-Night Hauler": "tn_hauler", "Guest at the Wrong Feast": "tn_guest", "Second to the Champions": "tn_second", "Kingsguard of the Feast": "tn_kingsguard",
    "Gloom Hound": "tn_hound", "Lamp-Sitter": "tn_sitter", "Neighbor With the Lamp Out": "tn_neighbor", "Cloud Whelp": "tn_whelp", "Thing From Under the Stairs": "tn_stairs",
    "Giant With Nowhere to Stand": "tn_nowhere", "Lightning Off Her Back": "tn_lightning", "Harpooner Who Can't Stop": "tn_harpooner", "Echo of the Song": "tn_echo", "Rubble That Used to Be a Town": "tn_rubble",
    "Great Bellows": "tn_bellows", "Swallowed House": "tn_house", "King's Lamp": "tn_lamp", "Shape in the Dark": "tn_shape",
}
RAID = {
    "name": "The Three Nights", "item_level": 86, "tier": 2, "maps": list(MAPS.values()), "bosses": BOSSES,
    "unlock_quest": "hja_three_dreams",
    "sealed": "It's three cracks, one inside another, and they won't hold still. You put your hand out, and you're holding a cup at somebody's feast, and then there's no feast, and then there's no floor. You'd better ask at the Lodge which one's safe.",
    "key_name": "The Lamp That Stays Lit", "key_text": "It's a small green lamp, and it's burning in all three of them. Hold it up, and the cracks stand still for long enough to walk through.", "key_icon": "raid_key_three_nights",
    "loot": "data/loot/raid_three_nights_loot.json", "trash_epic_chance": 0.01, "material_chance": 0.15,
    "doors": {
        "The Three Nights|190,119": {"after": [HALDAN, CHAMPIONS, EYSTEIN], "sealed": "The feast isn't over. The crack at the end of the hall won't open until there's nobody left who'll give the order."},
        "The Three Nights: No Lamps Lit|95,199": {"after": [NIDGRIM, AURVALD, MORKVIND], "sealed": "You can't find the crack. It's too dark, and there's still something out here that likes it that way."},
    },
}


def kit_id(name):
    return "tn_" + "".join(ch if ch.isalnum() else "_" for ch in name.lower()).strip("_")


def build():
    cdata, kdata = json.loads(CREATURES.read_text(encoding="utf-8")), json.loads(KITS.read_text(encoding="utf-8"))
    creatures, kits = cdata["creatures"], kdata["kits"]
    for name, (template, kit, elite, where) in ROWS.items():
        kid, old = kit_id(name), creatures.get(name)
        if old is not None and old.get("raid") != TAG:
            raise SystemExit(f"{name} is already a creature that isn't this raid's; rename it")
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
    print(f"The Three Nights: {len(ROWS)} creatures and kits written" + (f"; art to come {missing}" if missing else ""))


if __name__ == "__main__":
    build()
