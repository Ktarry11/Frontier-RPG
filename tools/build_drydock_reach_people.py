#!/usr/bin/env python3
"""The Drydock Reach's people (project doc claude/caelora_24_48_brief.md): Ribhold, the yard workers' town inside the
hull that never launched, and the crews out in the yards. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_drydock_reach_people.py

Kyle, 15 Dec 2026: "Hulls in the sky" and "The yard workers": the town belongs to the shipwrights who build the
Admiralty's warships, and they're starting to ask what the ships are for.

Ribhold is a working town. The Keel Guild speaks for the crews (Steward Wynn Farrow), the master shipwright runs the
slips (Adair Coll), and the old man who laid the town's keel forty years ago still lives at its stern (Elias
Mortlake). The Admiralty keeps one man in town, behind the only gold door in Ribhold: Overseer Lucan Ferrers, who pays
the wages and doesn't like questions. Round them: the bow-warden, the skymaster, the inn, the cookhouse, the herb
boxes, the bunkhouses, the smith, the chandlery, the sailmaker, a riveter who lost her hand to the flagship, the
Guild's tallyman, the yard's drillmaster, and an Earthborn rigger who ran cranes in a port at home. Out in the yards:
the Timberyards' tally clerk, the Felling's boss, the slipmaster, the breakers' foreman, the master founder, the
Academy's porter, and the dockwarden who won't let anyone near the flagship.

No Kharad and no Veyr: this is the Aetherians' own industry (Kyle, 15 Dec: "not much kharad or veyr"). Nobody here
says who built the islands with whom.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_ribhold as RH  # noqa: E402
from tools import handbuilt_caelora_drydock_reach as DR  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Ribhold: the Bow
    "rb_bow_warden": (RH, "Bow-Warden Ottilie Wren", "aetherian", F, 9, "left",
                      "This is the bow, and the gangway down to the Long Slips. Forty years this hull's been pointed "
                      "at the drop and never gone down it, and I'm the one who keeps the door.", {}),
    "rb_skymaster": (RH, "Skymaster Bram Kettering", "aetherian", M, 13, "down",
                     "The skiffs come up the side of the tower and go wherever the Admiralty isn't looking. Tell me "
                     "where you're bound, and I'll have you there before the next shift bell.", {}),
    # ---- Ribhold: the Forward Frames
    "rb_overseer": (RH, "Overseer Lucan Ferrers", "aetherian", M, 22, "down",
                    "I'm the Admiralty's representative in Ribhold. I pay the wages, I sign the orders and I keep the "
                    "work moving, so if you're here to help with the work, we'll get along.", {}),
    "rb_wright": (RH, "Master Shipwright Adair Coll", "aetherian", M, 16, "down",
                  "Every hull on the Long Slips came off my drawing board. I've built warships for thirty years and "
                  "I've never once asked who they were for, and lately I can't stop asking.", {}),
    "mailbox_rb": (RH, "Mailbox", "aetherian", M, 0, "down",
                   "This is Ribhold's mailbox. The post goes out on the timber carts, and half of what comes back is "
                   "the Admiralty telling us to work faster.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "rb_riveter": (RH, "Riveter Sabine Lark", "aetherian", F, 11, "right",
                   "The flagship took my hand when a plate came loose off the gantry, and the Admiralty sent a "
                   "letter and a month's pay. I still rivet with the other one, and I'm still faster than most.", {}),
    # ---- Ribhold: the Midships
    "rb_innkeeper": (RH, "Innkeeper Maudie Cask", "aetherian", F, 4, "down",
                     "Welcome to the Dry Berth, the only inn in the Reach where nobody's going to sail off in the "
                     "night. Sit down, eat something, and I'll mark you down as one of ours.", {}),
    "pt_ribhold_cook": (RH, "Cook Ambrose Penry", "aetherian", M, 14, "down",
                        "I feed three shifts a day out of one kitchen, and the crews eat like they're laying keels, "
                        "because they are. I'll teach you to cook, and to fish off the bow at dusk.",
                        {"trains_profession": ["cooking", "fishing"]}),
    "pt_ribhold_herbs": (RH, "Herbalist Linnet Grey", "aetherian", F, 21, "down",
                         "Every bunkhouse roof in Ribhold has a box of herbs on it, and I tend them all. Learn the "
                         "herbs with me, and I'll teach you what to brew from them for burns, because there are a lot "
                         "of burns.",
                         {"trains_profession": ["herbalism", "alchemy"]}),
    "rb_bunkmother": (RH, "Bunkmother Rosalind Thatch", "aetherian", F, 19, "down",
                      "Six hundred bunks between these frames, and I know who sleeps in every one. If a crew's "
                      "unhappy, I hear it first, and right now every crew in Ribhold is unhappy.", {}),
    "rb_earthborn": (RH, "Rigger Mateo Quiroga", "human", M, 12, "down",
                     "I ran cranes in the port at Valparaiso before I woke up on a sky island. A scholar house found "
                     "me, and the yards found I could rig a hull faster than their own crews, so here I am.", {}),
    "rb_sailmaker": (RH, "Sailmaker Ione Hardwick", "aetherian", F, 23, "down",
                     "The sails aren't really sails, not on a ship that flies on crystal, but they steer, and every "
                     "one of them's stitched in this hull. I've stitched forty this year, which is more than ever.", {}),
    "rb_trainer": (RH, "Yardmaster Corin Maddox", "aetherian", M, 25, "right",
                   "A yard crew that can't defend itself doesn't last out here, so I train them, and I'll train you. "
                   "Whatever you fight with, I'll teach you to do it better.", {"trains_class": "*"}),
    # ---- Ribhold: the Stern
    "rb_guild_steward": (RH, "Steward Wynn Farrow", "aetherian", F, 7, "down",
                         "I speak for the Keel Guild, which is every crew that works the Reach. We build what the "
                         "Admiralty orders, and we've always been proud of it, but proud isn't what the crews are "
                         "feeling lately.", {}),
    "rb_old_wright": (RH, "Elias Mortlake", "aetherian", M, 3, "down",
                      "I laid this keel forty years ago, and I'll die in its stern, which is more than the Admiralty "
                      "planned for either of us. Sit down, I've got stories, and some of them are even true.", {}),
    "rb_tallyman": (RH, "Tallyman Josiah Penn", "aetherian", M, 20, "down",
                    "I keep the Guild's tallies: what every crew's earned, what they've been paid, and the "
                    "difference, which is getting larger. The numbers don't lie, even when the Admiralty does.", {}),
    # ---- the Drydock Reach: out in the yards
    "yd_tally_clerk": (DR, "Tally Clerk Prudence Holt", "aetherian", F, 5, "down",
                       "Every cart that comes up the March road gets counted, and so does every log that goes down "
                       "to the slips. Ribhold's on the spine to the east, if you're looking for a bed.", {}),
    "yd_feller_boss": (DR, "Feller-Boss Garth Ingram", "aetherian", M, 18, "down",
                       "This is the last windwood on the Reach, and the Admiralty wants every tree of it for keels. "
                       "My grandfather planted half of these, so you'll forgive me if I'm slow with the saw.", {}),
    "yd_slipmaster": (DR, "Slipmaster Odette Fairley", "aetherian", F, 22, "down",
                      "Eight slips, eight hulls, and every one of them due before the season turns. I walk the spine "
                      "from end to end twenty times a day, and the hulls are still going up faster than I can count.",
                      {}),
    "yd_breaker_foreman": (DR, "Breaker Foreman Silas Drum", "aetherian", M, 8, "down",
                           "We take the old hulls apart for their fittings, and lately we've been taking apart some "
                           "that aren't very old. Mind the scrap, and mind the things living in the scrap.", {}),
    "yd_founder": (DR, "Master Founder Agnes Coldridge", "aetherian", F, 16, "down",
                   "Every plate and every rivet on the Long Slips was poured here. The furnaces haven't gone cold in "
                   "two years, and neither have my crews, so if you've come to help, pick up a rake.", {}),
    "yd_academy_porter": (DR, "Porter Nell Ashcombe", "aetherian", F, 9, "left",
                          "The Admiralty Academy trains the officers who'll sail what Ribhold builds. I keep the "
                          "gate, and I hear everything that's said through it, which is more than they'd like.", {}),
    "yd_dockwarden": (DR, "Dockwarden Ulric Stavely", "aetherian", M, 6, "left",
                      "That's the flagship, and you're as close to it as you're going to get. The Admiralty wants "
                      "nobody on the Great Slip who isn't on its rolls, and I'm paid to make sure of it.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "rb_chandler": (RH, "Chandler Fenwick Rowe", "aetherian", M, 5, "down", 42, False, FOOD,
                    "Rope, pitch, lamp oil, hard bread and salt pork, all the things a crew runs on. If I haven't "
                    "got it, it's on a cart, and if it isn't on a cart, the Admiralty's taken it."),
    "rb_smith": (RH, "Smith Hedda Strand", "aetherian", F, 23, "down", 43, True, GOODS,
                 "I forge for the crews, not the hulls, which means tools, blades and the odd bit of armour. Buy what "
                 "you like, and sell me what you don't need."),
}

SERVICES = {"rb_innkeeper": ["inn"], "rb_skymaster": ["flight"]}
FLIGHT_NODE = ("ribhold", {"name": "Ribhold", "zone": "Ribhold", "master": "rb_skymaster",
                           "pos": [-47, 126], "continent": "caelora"})

MAPS = (RH, DR)


def _check():
    for mod in MAPS:
        mine = {k for k, v in AMBIENT.items() if v[0] is mod} | {k for k, v in VENDORS.items() if v[0] is mod}
        if mine != set(mod.NPC_POSITIONS):
            raise SystemExit(f"{mod.NAME}: roster and layout disagree: {sorted(mine ^ set(mod.NPC_POSITIONS))}")
    from tools.build_tempest_quests import voice_problems
    texts = [(k, v[6]) for k, v in AMBIENT.items()] + [(k, v[9]) for k, v in VENDORS.items()]
    bad = [f"{k}: {p}" for k, t in texts for p in voice_problems(t)]
    bad += [f"{k}: not ASCII" for k, t in texts if not t.isascii()]
    if bad:
        raise SystemExit("FAILED, fix the words:\n  " + "\n  ".join(bad))


def main():
    BASE.SR, BASE.AH = RH, DR
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    print(f"(that was Ribhold and the Reach: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
