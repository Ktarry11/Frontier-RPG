#!/usr/bin/env python3
"""LONGFALL's creatures and kits, the third raid of tier 2 (docs/longfall_raid.md). Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_longfall.py

The fights are combat/encounters/longfall.py, the pictures are tools/longfall_art.py's and Kyle's own, and the writing out is tools/raid_builder.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_gallery_zero import STUN, buff, debuff, dmg, dot  # noqa: E402
from tools import raid_builder  # noqa: E402

TAG, PARENT = "longfall", "The Lantern Trench"
GHOLM, MORAGH, VELISSA, UTHGAR = "Gholm Shellbreaker", "Moragh the Lurker", "Velissa Blacktide", "Uthgar, King of the Deep"
BOSSES = [GHOLM, MORAGH, VELISSA, UTHGAR]
ADDS = ("Shell He Got Out Of", "Lure of Moragh", "Harp of Drowned Hair", "Trident, Stuck Fast", "Stolen Voice", "Drowned Hand")
MAPS = {"field": "Longfall", "ship": "Longfall: The Ship on Her Side"}
STILL = [dmg("Groan", 1)]
ROWS = {
    # ------------------------------------------------------------------ where it all comes down
    GHOLM: ("beast_fast", [dmg("Elbow the Size of a Cart", 430), dmg("Sideways Into You", 250, 5)], False, "field"),
    MORAGH: ("beast_fast", [dmg("Teeth Before the Rest of Her", 430), dmg("Brush of a Fin", 250, 5)], False, "field"),
    "Hermit in a Longboat": ("beast_fast", [dmg("Pinch From Under the Seat", 310), dmg("Charge, Sideways", 230, 5, rider=STUN)], False, "field"),
    "Tower Gunner": ("humanoid_ranged", [dmg("Old Shot, Still Good", 300), dmg("Two From the Window", 210, 5, is_aoe=True)], False, "field"),
    "Little Kitchen Light": ("beast_fast", [dmg("Small Quick Teeth", 290), dot("Hangs On by the Lip", 9, 4, "physical", 3)], False, "field"),
    "Long Gulper": ("beast_fast", [dmg("Tent Flap Shuts", 350), dmg("Tail Comes Round Later", 240, 5)], True, "field"),
    "Deckhand Who Went Over": ("humanoid_warrior", [dmg("Boathook, Bent", 320), debuff("Don't Let Go", 6, {"hit_rating": -40}, 3)], False, "field"),
    # ------------------------------------------------------------------ and what he's made of the ship
    VELISSA: ("elemental_caster", [dmg("Long Black Nails", 420), dmg("One Low String", 230, 5)], False, "ship"),
    UTHGAR: ("humanoid_warrior", [dmg("Butt of the Trident", 440), dmg("Coral Knuckles", 250, 5)], False, "ship"),
    "Somebody's Lost Voice": ("elemental_caster", [dmg("Said It in Your Ear", 32, 0, "shadow"), dmg("Everybody's Name but Yours", 14, 5, "shadow", is_aoe=True)], False, "ship"),
    "Velissa's Understudy": ("elemental_caster", [dmg("Scales in More Than One Sense", 330), debuff("Stage Whisper", 5, {"haste": -20}, 3)], True, "ship"),
    "Loose Undertow": ("elemental_bruiser", [dmg("Pulls the Floor Along", 310), dmg("Cold as Far as the Knees", 22, 5, "frost")], False, "ship"),
    "Drowned Huscarl": ("humanoid_warrior", [dmg("Coral-Edged Axe", 330), buff("Heave, All of You", 6, {"attack_power": 90}, 3)], False, "ship"),
}
for _n, _w in zip(ADDS, ("field", "field", "ship", "ship", "ship", "ship")):
    ROWS[_n] = ("elemental_bruiser", STILL, False, _w)
SPRITE = {
    GHOLM: "t2_boss_shellbreaker", MORAGH: "t2_boss_lurker", VELISSA: "t2_boss_siren", UTHGAR: "t2_boss_deep_king", "Hermit in a Longboat": "lf_hermit", "Tower Gunner": "lf_gunner", "Little Kitchen Light": "lf_light",
    "Long Gulper": "lf_gulper", "Deckhand Who Went Over": "lf_deckhand", "Somebody's Lost Voice": "lf_voice", "Velissa's Understudy": "lf_understudy", "Loose Undertow": "lf_undertow", "Drowned Huscarl": "lf_huscarl",
    "Shell He Got Out Of": "lf_shell", "Lure of Moragh": "lf_lure", "Harp of Drowned Hair": "lf_harp", "Trident, Stuck Fast": "lf_trident", "Stolen Voice": "lf_stolen", "Drowned Hand": "lf_hand",
}
RAID = {
    "name": "Longfall", "item_level": 86, "tier": 2, "maps": list(MAPS.values()), "bosses": BOSSES,
    "unlock_quest": "skv_a_hand_lower",
    "sealed": "There's a place here where the floor of the trench stops. Things keep coming down past you in the dark, quite slowly: a chair, and a bucket, and somebody's hat. You drop a stone after them, and you never hear it land. You'd want a much longer "
              "rope, and somebody who could tell you what's at the bottom.",
    "key_name": "A Very Long Rope", "key_text": "There's four miles of it, and it's got a knot every yard, and somebody in Skarhavn's written a number on every knot. It goes all the way down.", "key_icon": "raid_key_longfall",
    "loot": "data/loot/raid_longfall_loot.json", "trash_epic_chance": 0.01, "material_chance": 0.15,
    "doors": {"Longfall|96,169": {"after": [GHOLM, MORAGH], "sealed": "You can see the ship from here, down in the last of the dark. You can't get to her. There's something between you and it that hasn't finished with you yet."}},
}


def build():
    raid_builder.creatures(TAG, "lf", PARENT, ROWS, SPRITE, RAID, MAPS, ADDS)


if __name__ == "__main__":
    build()
