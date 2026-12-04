#!/usr/bin/env python3
"""The Lenswold's people (docs/lenswold_brief.md): the scholars and wardens out on the slope, and Lowstair, the Lower
College on its terraces: the Provost and the dean who disagree about the Athenaeum, the college's services and the
skiff dock. Idempotent; positions come from the maps' NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_lenswold_people.py

THE COLLEGE (Kyle, 28 Nov 2026: "A sealed academy reopens", "Academy on terraces"). The Lower College has taught at the
foot of the slope for four hundred years in the shadow of the Meridian Athenaeum, which shut its doors one winter and
never opened them. Now the Athenaeum is working again on its own. Provost Ilane Verrow wants it opened and studied;
Dean Corvin Ashe wants it left shut, because whatever shut it is still in there. The Ascendancy's Warden Line has
orders to keep it shut and carry its contents to the capital, and Reader Isaura Ambry has been reading its last letters.

LOOKS follow the White Expanse's rule (tools/build_white_expanse_people.py); the Earthborn wear the Earth townsfolk looks.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_lenswold as LZ  # noqa: E402
from tools import handbuilt_caelora_lowstair as LS  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # the Horde envoy (Kyle, 29 Nov 2026: "a sprinkle" of other races)
    "ls_envoy": (LS, "Apothecary Halloran Pike", "forsaken", M, 4, "down",
        "The Undercity sent me to trade notes with the Lenswold's scholars. They've been very polite about not staring at me, and I've been very polite about staring at their specimens.", {}),
    # ---- out on the slope
    "lz_landing_porter": (LZ, "Porter Ewan Tarrow", "aetherian", M, 8, "down",
                          "Welcome to the Lenswold. Lowstair's through the gatehouse on your right, and the climb's "
                          "straight ahead. Don't go past the wardens' line without a reason they'll like.", {}),
    "lz_gardener": (LZ, "Gardener Imogen Vale", "aetherian", F, 14, "left",
                    "The constructs started tending these gardens again a month ago, the way they did four hundred "
                    "years ago. They clip the hedges beautifully. They also clip anyone who stands in the hedges.", {}),
    "lz_specimen_keeper": (LZ, "Keeper Bastian Orme", "aetherian", M, 12, "down",
                           "Something opened the old specimen cases from the inside. I've counted the empty ones three "
                           "times now, and I keep getting a different number.", {}),
    "lz_platform_reader": (LZ, "Reader Selka Dunmere", "aetherian", F, 9, "right",
                           "The platforms' instruments are pointing down, not up. Every one of them, all at once, the "
                           "night the Athenaeum's lamps came on. I'd like to know what they're measuring.", {}),
    "lz_warden_deserter": (LZ, "Warden Ivo Kessel", "aetherian", M, 6, "down",
                           "I'm meant to keep people away from the Athenaeum. Some nights I hear it working behind the "
                           "doors, and I'm not sure who I'm keeping away from whom.", {}),
    "lz_isaura": (LZ, "Reader Isaura Ambry", "aetherian", F, 11, "down",
                  "The Athenaeum's last letters are in the college's reading room, and nobody's read them in four "
                  "hundred years, until I read them last month. They mention something under Caelora the scholars were measuring the winter "
                  "they shut the doors.", {}),
    # ---- Lowstair: the college
    "ls_porter": (LS, "Head Porter Aldous Penn", "aetherian", M, 5, "down",
                  "Lowstair's four terraces, four courts, and a flight of steps between each one. The refectory's on "
                  "the second, the halls on the third, and the observatory's at the top, if your knees allow.", {}),
    "ls_provost": (LS, "Provost Ilane Verrow", "aetherian", F, 21, "down",
                   "The greatest academy in Caelora has started working again after four hundred years, and the "
                   "Ascendancy wants it locked. I want it opened, studied and understood, and I'll need help.", {}),
    "ls_dean": (LS, "Dean Corvin Ashe", "aetherian", M, 13, "right",
                "The Provost wants the Athenaeum open. I've read the same records she has. Its scholars shut those "
                "doors themselves, from the inside, and I'd like to know why before anyone opens them.", {}),
    "ls_astronomer": (LS, "Astronomer Rennick Blythe", "aetherian", M, 11, "down",
                      "Every instrument in the Lenswold turned to point at the ground the same night. Astronomy isn't "
                      "meant to work like that. I'd very much like someone to tell me why it does now.", {}),
    "ls_physician": (LS, "Physician Mara Oduya", "human", F, 14, "down",
                     "I was a junior doctor in Lagos, and now I'm the college physician, which mostly means stitching "
                     "students who touched something in the gardens. Sit down if you're bleeding.", {}),
    "ls_librarian": (LS, "Librarian Ottoline Grey", "aetherian", F, 18, "down",
                     "The reading room's open to anyone who whispers. The Athenaeum's own books are behind the wardens' "
                     "line, more's the pity, and some of ours have started floating, which isn't in the rules.", {}),
    # ---- Lowstair: the services
    "ct_lowstair": (LS, "Master-at-Arms Sorrel Vane", "aetherian", M, 9, "down",
                    "The college keeps a fencing hall and a casting yard, and I keep both. Tell me your discipline, and "
                    "we'll see what the lecture hall can teach you.", {"trains_class": "*"}),
    "ls_innkeeper": (LS, "Steward Hedda Larch", "aetherian", F, 16, "down",
                     "The refectory feeds the whole college, so it can feed you. There's a bed in the guest rooms if "
                     "you want one, and I'll mark you as one of ours.", {}),
    "mailbox_ls_porter": (LS, "Mailbox", "aetherian", M, 0, "down",
                          "The porters' lodge mailbox. Letters come up the Long Branch with the students.",
                          {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "ls_banker": (LS, "MerchantTusk", "troll", M, 3, "down",
                  "Even de college needs a bank, mon. De scholars keep dere books wit me, and I keep dere gold. Hand "
                  "me ya things.", {"is_banker": True, "sprite_scale": 2.0, "art_of": "org_banker"}),
    "pt_low_forge": (LS, "Artificer Joss Hammond", "aetherian", M, 10, "down",
                     "Iron and silver from the old workings under the terraces. Bring me ore and I'll teach you the "
                     "hammer, or the pick if you'd rather dig.", {"trains_profession": ["blacksmithing", "mining"]}),
    "pt_low_herbs": (LS, "Physic Gardener Wren Aubert", "aetherian", F, 15, "down",
                     "The physic garden grew the college's medicines for four hundred years. Learn the herbs, and I'll "
                     "teach you what to brew from them.", {"trains_profession": ["herbalism", "alchemy"]}),
    "pt_low_cloth": (LS, "Robemaker Fennick Sorrow", "aetherian", M, 7, "down",
                     "Gowns, gloves and satchels for the college, and hides from the gardens' escaped beasts lately. "
                     "I'll teach you to skin, cure and stitch.", {"trains_profession": ["tailoring", "leatherworking",
                                                                                         "skinning"]}),
    "pt_low_hearth": (LS, "Cook Bertil Maund", "aetherian", M, 13, "right",
                      "Four hundred students and every one of them hungry. There are fish in the old reflecting pools "
                      "if you can catch them. I'll teach you to catch them and cook them.",
                      {"trains_profession": ["cooking", "fishing"]}),
    "ls_stablemaster": (LS, "Stablemaster Wren Ashby", "aetherian", F, 11, "right",
                        "The college keeps a few beasts for the surveyors, and there's always one spare. Learn to sit "
                        "a saddle on the terraces first, because the stairs are a poor place to fall off.", {}),
    "ls_skiffmaster": (LS, "Skiffmaster Della Corran", "aetherian", F, 10, "left",
                       "The skiffs leave from the observatory's dock, back to Loftwood and wherever else is safe. The "
                       "view over the terraces on the way out is the best in the Lenswold.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "ls_provisioner": (LS, "Provisioner Agnes Wrey", "aetherian", F, 17, "down", 17, False, FOOD,
                       "Bread from the refectory ovens and tea from the physic garden. Scholars live on both, and "
                       "complain about both."),
    "ls_trader": (LS, "Trader Linus Fitch", "aetherian", M, 8, "down", 18, True, GOODS,
                  "Ink, rope, lanterns and bandages, and whatever else the students forget to bring. I'll buy what you "
                  "carry down from the slope, if it isn't still ticking."),
}

SERVICES = {"ls_innkeeper": ["inn"], "ls_skiffmaster": ["flight"], "ls_stablemaster": ["mounts", "riding"]}
FLIGHT_NODE = ("lowstair", {"name": "Lowstair", "zone": "Lowstair", "master": "ls_skiffmaster",
                            "pos": [-24, 134], "continent": "caelora"})

#: the quest people, for the quest builder
GIVERS = ["lz_landing_porter", "lz_gardener", "lz_specimen_keeper", "lz_platform_reader", "lz_warden_deserter",
          "lz_isaura", "ls_provost", "ls_dean", "ls_astronomer", "ls_physician", "ls_librarian"]


def main():
    BASE.SR, BASE.AH = LZ, LS
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE.main()
    print(f"(that was the Lenswold and Lowstair: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
