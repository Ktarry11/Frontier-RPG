#!/usr/bin/env python3
"""The Gilded Canopy's people (docs/gilded_canopy_brief.md): the keepers out in the forest, and Loftwood, the hanging
village in the Sunmother's boughs: the Keepers of the Bough split down the middle, the archivist, the mender, the
services and the flight point. Idempotent; positions come from the maps' NPC_POSITIONS (a person in one and not the
other stops it).

    PYTHONPATH=. python3 tools/build_gilded_canopy_people.py

THE KEEPERS (Kyle, 28 Nov 2026: "Tree-keepers", "split"). The Keepers of the Bough have tended the Canopy longer than
Loftwood has hung in it. Since the surge they've split: the Bloomwardens under Elder-Keeper Sylvane Rook say the forest
is the sky healing and must be let grow; the Pruners under Shearwarden Halden Moor say it'll strangle itself and
everything in it, and they cut. Archivist Oriel Fane keeps the order's records and sits between them. Both sides are
partly right. The Ascendancy's Felling Camp cuts the gold-wood for the capital's engines whatever either side says.

LOOKS are the White Expanse's rule (tools/build_white_expanse_people.py): an Aetherian man's index is 4 + his place on
AE-M, a woman's her place on AE-W less one; the Earthborn wear the Earth townsfolk looks.

RECRUITS. Ines in the Sanctuary, Andres Villalobos at the Felling Camp's edge, Nadim Saab in the infirmary's burns ward
(RECRUIT_SPOTS on the maps); placed after the route's zones (Kyle: "then wire in the recruits").
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_gilded_canopy as GC  # noqa: E402
from tools import handbuilt_caelora_loftwood as LW  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # the Horde envoy (Kyle, 29 Nov 2026: "a sprinkle" of other races)
    "lw_envoy": (LW, "Envoy Tahko Skyhoof", "tauren", M, 5, "down",
        "Elder Longtread sent me from Camp Taurajo to learn about the great tree. My people lost a city when the world changed, so we listen carefully when someone tells us their home is dying.", {}),
    # ---- out in the Canopy
    "gc_branch_pruner": (GC, "Pruner Wren Talley", "aetherian", F, 8, "left",
                         "This bough wasn't here last spring. It grew right across the gap and the Longspan's anchor "
                         "with it, and if I don't cut it back it'll pull the whole span down.", {}),
    "gc_wilds_hunter": (GC, "Huntress Kesta Varr", "aetherian", F, 15, "down",
                        "Everything out here's twice the size it was a year ago. The squirrels are the size of wolves "
                        "and the wolves have gone somewhere I don't want to follow.", {}),
    "gc_bloomwarden": (GC, "Bloomwarden Aster Lune", "aetherian", M, 11, "down",
                       "The vines are taking the sanctuary, and the Pruners want me to burn them off it, and I won't do it. "
                       "Something's growing here that hasn't grown since before the sky broke.", {}),
    "gc_defector": (GC, "Joren Reyne", "aetherian", M, 7, "right",
                    "I swung an axe for the Felling Camp until the day the tree I was cutting screamed. Don't tell the "
                    "overseer where I am. He'd call it desertion, and he'd be right.", {}),
    "gc_root_watcher": (GC, "Rootwatcher Bryn Calloway", "aetherian", F, 13, "down",
                        "The roots started breaking the surface a month ago, all along the south edge. Then the "
                        "chewing started underneath them. You can hear it at night if you put your ear to the bark.",
                        {}),
    # ---- Loftwood: the keepers
    "lw_lift_keeper": (LW, "Liftkeeper Odran Bell", "aetherian", M, 9, "down",
                       "Mind the gap as you step off. Loftwood's hung in the Sunmother for nine hundred years, and "
                       "every year it's had to hang a little higher.", {}),
    "lw_sylvane": (LW, "Elder-Keeper Sylvane Rook", "aetherian", F, 21, "down",
                   "The forest is healing, child. The sky broke and now it's mending, and the trees are how it mends. "
                   "Halden calls that a sickness. I call it the first good thing in a long time.", {}),
    "lw_halden": (LW, "Shearwarden Halden Moor", "aetherian", M, 5, "down",
                  "Sylvane's a good woman and she's wrong. A forest that grows like this chokes itself, and everything "
                  "living in it. My Pruners cut so there's still a forest next year.", {}),
    "lw_oriel": (LW, "Archivist Oriel Fane", "aetherian", M, 13, "down",
                 "I keep the order's records of every tree in the Canopy. The numbers say they're both right, which "
                 "pleases neither of them. Sit down if you'd like to see the numbers.", {}),
    "lw_petra": (LW, "Gardener Petrel Quill", "aetherian", F, 10, "down",
                 "These gardens grow as they like now. I just keep the paths open and tell the roses where not to go. "
                 "They mostly listen.", {}),
    "lw_garrick": (LW, "Cutter Garrick Holm", "aetherian", M, 7, "right",
                   "Shears, saws and a strong back. That's a Pruner. If you've got the back, I've got work.", {}),
    "lw_mender": (LW, "Mender Rosalind Lark", "human", F, 12, "down",
                  "I was a nurse in Cork before all this, and now I run a ward in a treehouse. The sap burns badly, so "
                  "if you've been near the Felling Camp, let me see your hands.", {}),
    # ---- Loftwood: the services
    "ct_loftwood": (LW, "Trainer Faelan Rook", "aetherian", M, 9, "down",
                    "I trained the keepers' wardens before the order split, and I train whoever climbs the lift now. "
                    "Tell me your discipline and we'll begin.", {"trains_class": "*"}),
    "lw_innkeeper": (LW, "Keeper Aurel Quan", "aetherian", F, 16, "down",
                     "The Treehouse Inn sways when the wind's up, so hold the rail on the stairs. There's a bed if you "
                     "want one, and I'll mark you as one of mine.", {}),
    "mailbox_lw_innkeeper": (LW, "Mailbox", "aetherian", M, 0, "down",
                             "The Treehouse Inn's mailbox, hung on a bough. The letters come up on the lift with the "
                             "bread.", {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "lw_banker": (LW, "MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me, even up a tree in de sky. Hand me ya things "
                  "and don't drop dem over de side.", {"is_banker": True, "sprite_scale": 2.0, "art_of": "org_banker"}),
    "pt_loft_forge": (LW, "Smith Bram Ellery", "aetherian", M, 10, "down",
                      "Tin and rough iron from under the roots, where they've heaved the rock open. Bring me ore and "
                      "I'll teach you the hammer, or the pick if you'd rather.",
                      {"trains_profession": ["blacksmithing", "mining"]}),
    "pt_loft_herbs": (LW, "Herbalist Linnet Saye", "aetherian", F, 15, "down",
                      "Briarthorn and bruiseweed grow wild in the gardens now. Learn to find them, and I'll teach you "
                      "to brew something worth drinking.", {"trains_profession": ["herbalism", "alchemy"]}),
    "pt_loft_cloth": (LW, "Leatherworker Hollis Wade", "aetherian", M, 7, "down",
                      "The beasts are bigger, so the hides are bigger. I'll teach you to skin them, cure them and "
                      "stitch them, and the cloth besides.",
                      {"trains_profession": ["tailoring", "leatherworking", "skinning"]}),
    "pt_loft_hearth": (LW, "Cook Ada Fenwright", "aetherian", F, 13, "right",
                       "There's fish in the pools on the forest floor, if you don't mind the climb. I'll teach you to "
                       "catch them and cook them.", {"trains_profession": ["cooking", "fishing"]}),
    "lw_skiffmaster": (LW, "Skiffmaster Talia Brook", "aetherian", F, 10, "left",
                       "The skiffs fly from the Sunmother's top bough, back to Anchorhold and wherever else is safe. "
                       "Hold on when we clear the canopy, the wind up there's something else.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "lw_provisioner": (LW, "Provisioner Corin Hale", "aetherian", M, 9, "down", 12, False, FOOD,
                       "Bread from the Sunmother's ovens and fruit from the gardens, and there's plenty of fruit now. "
                       "It's the one thing nobody here's complaining about."),
    "lw_trader": (LW, "Trader Imke Sollen", "aetherian", F, 17, "down", 13, True, GOODS,
                  "Rope, satchels and bandages, and whatever else comes up on the lift. I'll buy what you bring back "
                  "from the forest, if it's not still moving."),
}

SERVICES = {"lw_innkeeper": ["inn"], "lw_skiffmaster": ["flight"]}
FLIGHT_NODE = ("loftwood", {"name": "Loftwood", "zone": "Loftwood", "master": "lw_skiffmaster",
                            "pos": [-24, 122], "continent": "eastern_kingdoms"})

#: the quest people, for the quest builder
GIVERS = ["gc_branch_pruner", "gc_wilds_hunter", "gc_bloomwarden", "gc_defector", "gc_root_watcher", "lw_sylvane",
          "lw_halden", "lw_oriel", "lw_petra", "lw_garrick", "lw_mender"]


def main():
    """The Reaches' builder does the writing; it reads its module globals at call time, so point them here."""
    BASE.SR, BASE.AH = GC, LW
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE.main()
    print(f"(that was the Gilded Canopy and Loftwood: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
