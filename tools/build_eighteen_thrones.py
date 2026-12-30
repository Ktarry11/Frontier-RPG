#!/usr/bin/env python3
"""The Eighteen Thrones, tier 2's large raid (docs/eighteen_thrones_raid.md): the twelve kings and the Oath, their household, and the raid's own entry in raids.json. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_eighteen_thrones.py

The fights are combat/encounters/eighteen_thrones.py, the pictures are tools/eighteen_thrones_art.py's and Kyle's own, and the writing out is tools/raid_builder.py.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from tools.build_gallery_zero import STUN, buff, debuff, dmg, dot  # noqa: E402
from tools import raid_builder  # noqa: E402

TAG, PARENT = "eighteen_thrones", "Kongsfall"
VEMUND, SIGVAT, SVERKER, ARNBJORN, ROALD = "Vemund, the Marble King", "Sigvat, the Drowned King", "Sverker, the Weeping King", "Arnbjorn, the Mire King", "Roald, the Harvest King"
EIRVIND, HRODGAR, THORKEL = "Eirvind Hartsblood", "Hrodgar Stormcrown", "Thorkel, the Winter King"
HALDAN, AURVALD, VARDULF = "Haldan Emberhand", "Aurvald, Light of Lysby", "Vardulf Chainbearer"
NOBODY, OATH = "Nobody's King", "The Oath of Eighteen"
BOSSES = [VEMUND, SIGVAT, SVERKER, ARNBJORN, ROALD, EIRVIND, HRODGAR, THORKEL, HALDAN, AURVALD, VARDULF, NOBODY, OATH]
MAPS = {"hall": "The Eighteen Thrones", "low": "The Eighteen Thrones: The Low Thrones", "high": "The Eighteen Thrones: The High Thrones", "lit": "The Eighteen Thrones: The Lit Thrones", "last": "The Eighteen Thrones: The Last Throne"}
STILL = [dmg("Groan", 1)]
ADDS = {"Marble Kingsman": ("hall", "et_kingsman"), "Sluice of the Low Hall": ("low", "et_sluice"), "Marsh Light": ("low", "et_marsh_light"), "Kind Light": ("low", "et_kind_light"), "Marsh Hands": ("low", "et_marsh_hands"), "Standing Sheaf": ("low", "et_sheaf"),
        "Thicket of Thorns": ("high", "et_thicket"), "Ball of Lightning": ("high", "et_ball"), "Block of Old Ice": ("high", "et_ice"), "New Link": ("lit", "et_new_link"), "Lamp of Lysby": ("lit", "et_lamp"), "Chain Hand": ("lit", "et_chain_hand"), "Facet of the Oath": ("last", "et_facet")}
#: what a king calls in that can fight for itself
CALLED = {"Crewman of the Low Hall": ("low", "et_crewman"), "Hartsblood Hound": ("high", "et_hound")}
ROWS = {
    # ------------------------------------------------------------------ behind the doors
    VEMUND: ("elemental_bruiser", [dmg("Marble Knuckles", 450), dmg("Butt of the Long Spear", 255, 5)], False, "hall"),
    "Footman of the Eighteen": ("humanoid_warrior", [dmg("White Glove, Closed", 325), dmg("Shown the Door, Firmly", 215, 5, rider=STUN)], False, "hall"),
    "Marble Courtier": ("elemental_bruiser", [dmg("Fan Like a Slate", 320), debuff("Looked Up and Down", 6, {"attack_power": -60}, 3)], False, "hall"),
    "Tapestry Lion": ("beast_fast", [dmg("Woolen Teeth", 330), dot("Pulled Thread", 9, 4, "physical", 3)], False, "hall"),
    "Lady of the Long Wait": ("elemental_caster", [dmg("Darning Needle", 300), debuff("Sewn to the Chair", 6, {"haste": -20}, 3)], False, "hall"),
    "Halberdier of the Long Hall": ("humanoid_warrior", [dmg("Wrong End of the Halberd", 365), dmg("Present Arms", 230, 5)], True, "hall"),
    # ------------------------------------------------------------------ the Low Thrones
    SIGVAT: ("elemental_bruiser", [dmg("Fist Like a Wet Rope", 450), dmg("Fluke of the Anchor", 255, 5)], False, "low"),
    SVERKER: ("humanoid_warrior", [dmg("Curved Sword, Dripping", 440), dmg("Leans His Head on You", 250, 5)], False, "low"),
    ARNBJORN: ("elemental_bruiser", [dmg("Stick With a Stone In", 440), dmg("Mud to the Elbow", 250, 5)], False, "low"),
    ROALD: ("humanoid_warrior", [dmg("Flail, Short End", 450), dmg("Back of the Ladle", 250, 5)], False, "low"),
    "Drowned Harbormaster": ("humanoid_warrior", [dmg("Wet Ledger", 325), dmg("Mooring Fee", 22, 5, "frost")], False, "low"),
    "Rain-Sodden Mourner": ("elemental_caster", [dmg("Handkerchief Full of Pebbles", 305), dmg("So Very Sorry", 30, 4, "frost")], False, "low"),
    "Bog Candle": ("elemental_caster", [dmg("Hot to the Touch", 30, 0, "fire"), debuff("Come This Way", 6, {"hit_rating": -40}, 3)], False, "low"),
    "Mire Ox": ("beast_large", [dmg("Horn With a Primrose On", 370), dmg("Leans on You, Slowly", 230, 5)], True, "low"),
    "Straw Reaper": ("humanoid_warrior", [dmg("Pitchfork, All Three", 330), dmg("Handful of Chaff", 210, 5)], False, "low"),
    # ------------------------------------------------------------------ the High Thrones
    EIRVIND: ("humanoid_ranged", [dmg("Bow Across the Chin", 440), dmg("Two on the String", 250, 5)], False, "high"),
    HRODGAR: ("elemental_bruiser", [dmg("Empty Gauntlet", 450), dmg("Shoulder With Nobody In", 255, 5)], False, "high"),
    THORKEL: ("humanoid_warrior", [dmg("Flat of the Winter Sword", 455), dmg("Snow Off the Sleeve", 255, 5)], False, "high"),
    "Huntress of the Red Wood": ("humanoid_ranged", [dmg("Arrow You Never Heard", 320), dmg("Knife for the Finishing", 220, 5)], False, "high"),
    "Stag of Four Seasons": ("beast_fast", [dmg("Blossom Side First", 325), dmg("Then the Snow Side", 24, 4, "frost")], False, "high"),
    "Stormcrown Lancer": ("humanoid_warrior", [dmg("Blue Spur", 365), dmg("Crackles When He Walks", 14, 5, "nature", is_aoe=True)], True, "high"),
    "Straggler From the Ring": ("humanoid_warrior", [dmg("Ice Spear, Used as a Stick", 330), dmg("Stamps His Feet", 22, 5, "frost")], False, "high"),
    "White Owl of the Watch": ("beast_fast", [dmg("Never Heard Her Coming", 315), dmg("White Feather in the Ear", 210, 5)], False, "high"),
    # ------------------------------------------------------------------ the Lit Thrones
    HALDAN: ("elemental_bruiser", [dmg("Small Hammer, for Now", 455), dmg("Tongs Round the Wrist", 255, 5)], False, "lit"),
    AURVALD: ("humanoid_warrior", [dmg("Hot Brass", 440), dmg("Swings the Whole String of Them", 250, 5)], False, "lit"),
    VARDULF: ("humanoid_warrior", [dmg("Fist and a Yard of Chain", 460), dmg("Head Down, and Pushes", 260, 5)], False, "lit"),
    "Emberhand Smith": ("elemental_bruiser", [dmg("Anvil, Lifted", 370), dmg("Sparks in Your Beard", 14, 5, "fire", is_aoe=True)], True, "lit"),
    "Lamp That Won't Go Out": ("elemental_caster", [dmg("Spits Hot Oil", 28, 0, "fire"), debuff("Spots Before Your Eyes", 6, {"hit_rating": -40}, 3)], False, "lit"),
    "Wax Chamberlain": ("humanoid_warrior", [dmg("Candlestick in the Hall", 325), dot("Wax Down the Collar", 9, 4, "fire", 3)], False, "lit"),
    "Loose Length of Chain": ("elemental_bruiser", [dmg("Swings Round Again", 325), dmg("Clinks, and Then Hits You", 215, 5)], False, "lit"),
    "Hauler of the Fourth Chain": ("humanoid_warrior", [dmg("Hard Hands", 335), buff("Heave, and Again", 6, {"attack_power": 90}, 3)], False, "lit"),
    # ------------------------------------------------------------------ the Last Throne
    NOBODY: ("elemental_bruiser", [dmg("One of the Two Hands", 455), dmg("And the Left One", 260, 5)], False, "last"),
    OATH: ("elemental_bruiser", [dmg("Bound to Hit You", 465), dmg("Edge of a Hard Promise", 265, 5)], False, "last"),
    "Guard in a Coat of Stars": ("humanoid_warrior", [dmg("Small Hard Star", 370), dmg("Shield With the Moon On", 235, 5)], True, "last"),
    "Promise With Nobody In It": ("elemental_caster", [dmg("Cross My Heart", 30, 0, "arcane"), dmg("Hope to Die", 300, 4)], False, "last"),
    "One of Eighteen Voices": ("elemental_caster", [dmg("Loud in One Ear", 30, 0, "arcane"), dmg("Word That Won't Bend", 305, 4)], False, "last"),
    "Splinter of the Crown": ("elemental_bruiser", [dmg("Gold Edge", 330), dmg("The Other Edge", 215, 5)], False, "last"),
    "Weigher of Oaths": ("elemental_bruiser", [dmg("Brass Weight, Dropped", 340), dmg("Thumb on the Scales", 225, 5)], False, "last"),
}
for _n, (_w, _s) in ADDS.items():
    ROWS[_n] = ("elemental_bruiser", STILL, False, _w)
ROWS["Crewman of the Low Hall"] = ("humanoid_warrior", [dmg("Boarding Pike, Rusted Through", 300), dmg("Makes Room for Himself", 200, 5)], False, "low")
ROWS["Hartsblood Hound"] = ("beast_fast", [dmg("Bite With Leaves In", 300), dmg("Has You by the Hem", 200, 5)], False, "high")
SPRITE = {
    VEMUND: "th_boss_king_marble", SIGVAT: "th_boss_king_drowned", SVERKER: "th_boss_king_rain", ARNBJORN: "th_boss_king_fen", ROALD: "th_boss_king_harvest", EIRVIND: "th_boss_king_forest", HRODGAR: "th_boss_king_storm", THORKEL: "th_boss_king_winter",
    HALDAN: "th_boss_king_forge", AURVALD: "th_boss_king_lantern", VARDULF: "th_boss_king_chain", NOBODY: "th_boss_king_nobody", OATH: "th_boss_eighteen", "The Oath, Breaking": "th_boss_eighteen_breaking",
    "Footman of the Eighteen": "et_footman", "Marble Courtier": "et_courtier", "Tapestry Lion": "et_lion", "Lady of the Long Wait": "et_lady", "Halberdier of the Long Hall": "et_halberdier", "Drowned Harbormaster": "et_harbormaster", "Rain-Sodden Mourner": "et_mourner",
    "Bog Candle": "et_bog_candle", "Mire Ox": "et_ox", "Straw Reaper": "et_reaper", "Huntress of the Red Wood": "et_huntress", "Stag of Four Seasons": "et_stag", "Stormcrown Lancer": "et_lancer", "Straggler From the Ring": "et_straggler",
    "White Owl of the Watch": "et_owl", "Emberhand Smith": "et_smith", "Lamp That Won't Go Out": "et_lamp_imp", "Wax Chamberlain": "et_wax", "Loose Length of Chain": "et_loose_chain", "Hauler of the Fourth Chain": "et_hauler", "Guard in a Coat of Stars": "et_star_guard",
    "Promise With Nobody In It": "et_promise", "One of Eighteen Voices": "et_voice", "Splinter of the Crown": "et_splinter", "Weigher of Oaths": "et_weigher", **{n: s for n, (_w, s) in {**ADDS, **CALLED}.items()},
}
_WINGS = [SIGVAT, SVERKER, ARNBJORN, ROALD, EIRVIND, HRODGAR, THORKEL, HALDAN, AURVALD, VARDULF]
_SHUT = "The doors on this side don't have a handle. \"One moment,\" says somebody behind you, in a voice like a millstone. He'd like to know who you are first."
RAID = {
    "name": "The Eighteen Thrones", "item_level": 89, "tier": 2, "maps": list(MAPS.values()), "bosses": BOSSES, "token_bosses": [THORKEL, VARDULF, OATH],
    "unlock_quest": "kon_the_whole_of_it",
    "sealed": "They're as high as a mast, and there are eighteen holes round the edge, and they're all dark but three. You put your ear against the gold. There are people breathing, right on the other side. They're waiting for you to say the rest of it.",
    "key_name": "The Whole of the Promise", "key_text": "It's in Basil's best hand, with a ruled margin. There are eighteen lines, and there's a name by each of them. He's put a small tick next to every one.", "key_icon": "raid_key_eighteen_thrones",
    "loot": "data/loot/raid_eighteen_thrones_loot.json", "trash_epic_chance": 0.01, "material_chance": 0.15,
    "doors": {**{f"The Eighteen Thrones|{x},195": {"after": [VEMUND], "sealed": _SHUT} for x in (24, 66, 110)},
              "The Eighteen Thrones|152,195": {"after": [VEMUND, *_WINGS], "sealed": "It's a plain door, and there's no name over it. There's somebody on the other side. \"Not yet,\" he says. \"They haven't all put it down.\""}},
}


def build():
    raid_builder.creatures(TAG, "et", PARENT, ROWS, SPRITE, RAID, MAPS, (*ADDS, *CALLED))


if __name__ == "__main__":
    build()
