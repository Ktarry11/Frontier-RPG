#!/usr/bin/env python3
"""The Rootdark's people (project doc claude/caelora_24_48_brief.md): Lanternhang, the town hung off the Mother Root, and
the few out on the mats and in the rock. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_rootdark_people.py

THE HANGFOLK (Kyle, 15 Dec 2026: "Forgotten Aetherians", "The Hangfolk", "Losing a long war"). They're the descendants
of the keepers who tended the islands' roots and anchors, left below and forgotten by Aurelion's houses centuries ago:
pale, root-tattooed, proud. They know the anchors are failing and nobody up top listens. They've held the Gnawers back
for generations, their wardens fell, the Gnawers are chewing toward the crystal heart, and Lanternhang is running out
of rope. Root Speaker Ysolde speaks for the town. Round her are the lamplighter, a fallen warden's widow, the oldest
woman in town, the ropewright and the netmender who can't keep up, the basketmaster on the lift, and one Earthborn
woman who came down the Fields' hoist by mistake and stayed. Out on the mats and in the rock: the Fields' hoist hand at
the bottom, the keeper of the Catch, a mat-weaver, a capfarmer on the Shelves, the chainwatch, a scout in the Warrens,
and the last warden, alone in the Hollow.

They don't say anything about who built the islands with whom. They know roots, rope and Gnawers, and they know their
own forgetting.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_lanternhang as LH  # noqa: E402
from tools import handbuilt_caelora_rootdark as RD  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Lanternhang: the Landing
    "lh_ladderwarden": (LH, "Ladderwarden Corvin Ashbough", "aetherian", M, 7, "down",
                        "You came down the ladder, so you're either lost or brave, and we'll find out which. Mind the "
                        "rungs on the way back up, because the lowest three have been chewed.", {}),
    # ---- Lanternhang: the Collar
    "lh_root_speaker": (LH, "Root Speaker Ysolde Fennarc", "aetherian", F, 19, "down",
                        "I speak for Lanternhang, which means I speak to the root and to the town and nobody up top "
                        "has answered either of us in four hundred years. You're the first topsider in my lifetime to "
                        "climb down on purpose.", {}),
    "lh_lamplighter": (LH, "Lamplighter Tamsin Wick", "aetherian", F, 3, "right",
                       "There are three hundred and twelve lanterns in Lanternhang and I light every one of them each "
                       "night. If one goes out, somebody's walked off a bridge in the dark, so none of them goes out.",
                       {}),
    "lh_warden_widow": (LH, "Merrit Hollin", "aetherian", F, 22, "down",
                        "My husband carried the last warden's lantern into the Hollow. The lantern came back up the "
                        "rope on its own, still lit, and I've kept it lit since.", {}),
    "lh_topsider": (LH, "Dolores Vega", "human", F, 27, "left",
                    "I'm from Oaxaca, and I rode the Fields' hoist down by mistake two years ago thinking it went to "
                    "the capital. These people fed me before they asked my name, so I stayed and learned to tie knots.",
                    {}),
    "mailbox_lh": (LH, "Mailbox", "aetherian", M, 0, "down",
                   "This is Lanternhang's mailbox. The post goes up the ladder in a basket once a day, and the "
                   "Ladderwarden reads the names out loud to make sure they're real.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Lanternhang: the Lamplit Basket
    "lh_innkeeper": (LH, "Innkeeper Hobb Glimmerlace", "aetherian", M, 12, "down",
                     "Welcome to the Low Lamp. We've no sun to tell the hours by, so we keep them by the soup, and "
                     "the soup says it's supper. Sit down and I'll mark you as one of ours.", {}),
    "lh_trainer": (LH, "Warden-Sworn Edric Thale", "aetherian", M, 8, "left",
                   "I took the warden's oath the year before the Hollow fell, and I'm the only one left who took it. "
                   "I can't teach you to be a warden, but I can teach you what you came down here already knowing.",
                   {"trains_class": "*"}),
    # ---- Lanternhang: the Drop Basket
    "lh_basketmaster": (LH, "Basketmaster Orla Tetherby", "aetherian", F, 16, "down",
                        "The lift basket goes down into the dark, out under the islands and back up wherever you "
                        "like. Hold the rope, don't look at your feet, and don't lean over the side to wave.", {}),
    "pt_lanternhang_herbs": (LH, "Capwife Briony Dusk", "aetherian", F, 10, "down",
                             "The glowcaps dry best on the Drop Basket's racks, where the cloud's wind comes up "
                             "through them. Learn the herbs with me, and I'll teach you what to brew from them.",
                             {"trains_profession": ["herbalism", "alchemy"]}),
    # ---- Lanternhang: the Cradle
    "pt_lanternhang_cook": (LH, "Cookmother Pell Rushweave", "aetherian", F, 4, "down",
                            "Everybody in the Cradle eats from my pot, and I've fed four generations of them. I'll "
                            "teach you to cook, and to fish the cloud off the basket's edge, because the fish come up "
                            "to the lanterns.", {"trains_profession": ["cooking", "fishing"]}),
    "lh_grandmother": (LH, "Grandmother Aster", "aetherian", F, 1, "right",
                       "I'm the oldest woman in Lanternhang, and I was a girl when the last warden swore his oath on "
                       "the root. He promised to hold the Hollow till the islands came looking for us. They never did.",
                       {}),
    # ---- Lanternhang: the Weavers' Basket
    "lh_ropewright": (LH, "Ropewright Kell Underly", "aetherian", M, 5, "down",
                      "Every rope in this town came off my walk, and the Gnawers chew through two for every one I "
                      "twist. I've stopped counting the days and started counting the rope.", {}),
    "lh_netmender": (LH, "Netmender Wren Hask", "aetherian", F, 25, "down",
                     "The baskets hang from nets, and I mend the nets. If you see a hole you could put your hand "
                     "through, tell me before you tell anybody else, because I'd rather they didn't panic.", {}),
    # ---- the Rootdark: on the mats
    "rd_hoist_hand": (RD, "Hoist Hand Bram Coyle", "aetherian", M, 9, "left",
                      "I work the bottom of the Fields' hoist and I've never once been this far down before. Those "
                      "lights you can see past the mat are a town, and nobody up top ever told me.", {}),
    "rd_catch_keeper": (RD, "Catchkeeper Nim Ollery", "aetherian", M, 14, "down",
                        "Everything that falls through the Drop lands in my net, and I've sorted it into piles for "
                        "thirty years. Carts, crates, boots, the odd goat and, lately, a lot of chewed rope.", {}),
    "rd_mat_weaver": (RD, "Mat-Weaver Sabine Lowe", "aetherian", F, 11, "right",
                      "The Rootmat's older than the town, and I'm the one who keeps it woven. Walk on the thick parts "
                      "and you'll be fine. Walk on the thin parts and you'll see the sky the hard way.", {}),
    "rd_capfarmer": (RD, "Capfarmer Ilse Moorgrave", "aetherian", F, 2, "down",
                     "These shelves feed Lanternhang, every cap and every spore of them. The Gnawers never used to come "
                     "out this far, and now I find their teeth marks on the stalks every morning.", {}),
    "rd_chainwatch": (RD, "Chainwatch Dunstan Graye", "aetherian", M, 17, "left",
                      "Those chains used to hold the island above us steady. Half of them hang loose now, and I watch "
                      "them because if they all go at once, I'd like somebody to have been looking.", {}),
    "rd_warren_scout": (RD, "Scout Ferra Quill", "aetherian", F, 13, "down",
                        "I go into the Warrens so the town doesn't have to. They've bored deeper this year than in the "
                        "last ten, and they're all digging the same way, toward the heart.", {}),
    "rd_last_warden": (RD, "Warden Halric Moss", "aetherian", M, 20, "down",
                       "I'm the last of the wardens, and I've held this hall alone since the others fell. Don't tell "
                       "them in Lanternhang that I'm still down here, because they'd come for me and I'd rather they "
                       "didn't.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "lh_provisioner": (LH, "Provisioner Mabry Glowe", "aetherian", F, 6, "down", 27, False, FOOD,
                       "Glowcap bread, dried cloudfish, root tea and the Cookmother's spare stew. Topsider coin spends "
                       "fine down here, though most of us still can't believe it's real."),
    "lh_trader": (LH, "Trader Jory Underhand", "aetherian", M, 15, "down", 28, True, GOODS,
                  "Rope, lantern oil, bandages and a few blades the wardens left behind. I'll buy whatever you bring "
                  "back from the Warrens, so long as it isn't still moving."),
}

SERVICES = {"lh_innkeeper": ["inn"], "lh_basketmaster": ["flight"]}
FLIGHT_NODE = ("lanternhang", {"name": "Lanternhang", "zone": "Lanternhang", "master": "lh_basketmaster",
                               "pos": [-32, 108], "continent": "caelora"})

MAPS = (LH, RD)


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
    BASE.SR, BASE.AH = LH, RD
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    print(f"(that was the Rootdark and Lanternhang: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
