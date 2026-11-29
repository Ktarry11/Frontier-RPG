#!/usr/bin/env python3
"""The Shardcut's people (docs/shardcut_brief.md): Low Hoist, the quarry camp at the corner of the L; the Cutters' Post
at the top of the North Shardcut; and the few still working out on both halves. Idempotent; positions come from each
map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_shardcut_people.py

THE CAMP (Kyle, 29 Nov 2026: "Crystal quarries", "Mining camp"). Low Hoist has cut the Brightvein for nine hundred
years, and every anchor holding Caelora up came out of its walls. Quarrymaster Imogen Stirrat runs it on half the crews
she had a year ago: the rest walked off to strip the seam and sell it as the Splitstone crews, and the crystal that's
left is going dull from inside. Round her: the foreman, the liftmaster, the assayer and the tally clerk who counts
every block that leaves for the anchors, an anchor-warden come from the Reaches to chase the quota, a Lenswold reader
studying the pit, a Splitstone cutter who came back, and an Earthborn miner who knew a pit when he woke up in one.

LOOKS follow the White Expanse's rule (tools/build_white_expanse_people.py); the Earthborn wear the Earth townsfolk looks.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_low_hoist as LH  # noqa: E402
from tools import handbuilt_caelora_shardcut_north as SN  # noqa: E402
from tools import handbuilt_caelora_shardcut_south as SS  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Low Hoist: the Cutters' Row
    "sc_quarrymaster": (LH, "Quarrymaster Imogen Stirrat", "aetherian", F, 17, "down",
                        "Every anchor in the sky came out of these walls, and every island wants a new one this week. "
                        "I've got half the crews I had last year. If you can swing a pick or a sword, I'll find you "
                        "work.", {}),
    "sc_innkeeper": (LH, "Messkeeper Arno Tilby", "aetherian", M, 11, "down",
                     "The mess feeds the crews at dawn and dusk, and whoever else wanders in between. Beds are in the "
                     "bunkhouse, and the dust gets into everything, so don't bother shaking it out.", {}),
    "sc_mender": (LH, "Mender Rodrigo Saavedra", "human", M, 6, "down",
                  "I worked the copper at Chuquicamata for twenty years. Then I woke up in a pit in the sky with a "
                  "lamp still on my helmet. A pit's a pit, and crews get hurt the same way here as anywhere.", {}),
    "sc_foreman": (LH, "Foreman Cuthbert Lomax", "aetherian", M, 9, "right",
                   "I've lost two crews to the Splitstone gangs and one to the Old Workings. The ones I've got left "
                   "cut twice as hard and talk half as much. Mind the ledges, they've been cracking.", {}),
    "sc_trainer": (LH, "Keeper-at-Arms Wenna Polglaze", "aetherian", F, 13, "down",
                   "A quarry's full of edges, and half of them want to cut you. Tell me your discipline, and I'll "
                   "make sure you're the sharper one.", {"trains_class": "*"}),
    "mailbox_sc": (LH, "Mailbox", "aetherian", M, 0, "down",
                   "The camp's mailbox. Letters come down the lift with the bread, and they're dusty when they land.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Low Hoist: the Pit
    "sc_liftmaster": (LH, "Liftmaster Cobb Ainsley", "aetherian", M, 7, "down",
                      "The lifts take the cut blocks up and the crews down, and they don't care which. Keep your hands "
                      "inside the cage, the gorge doesn't give anything back.", {}),
    "sc_seam_reader": (LH, "Reader Annis Threlkeld", "aetherian", F, 10, "right",
                       "The Lenswold sent me to read the pit's walls. The seam's going grey from the inside, and none "
                       "of my instruments can tell me why. That worries me more than I'd like.", {}),
    "sc_turncoat": (LH, "Cutter Nell Spratt", "aetherian", F, 14, "down",
                    "I walked off with the Splitstone crews, and I walked back three months later. The camp hasn't "
                    "forgiven me, but the camp still needs cutters, and I know where the crews sleep.", {}),
    "pt_hoist_forge": (LH, "Smith Doran Quarles", "aetherian", M, 12, "down",
                       "Copper, tin and the odd seam of iron come out with the crystal, and somebody has to make "
                       "picks from them. I'll teach you the hammer, or the pick itself if you'd rather dig.",
                       {"trains_profession": ["blacksmithing", "mining"]}),
    # ---- Low Hoist: the Assay Yard
    "sc_assayer": (LH, "Assayer Philippa Gorst", "aetherian", F, 15, "down",
                   "I test every block before it goes up the lift. A year ago I passed nine in ten. This month I'm "
                   "passing four, and the rest ring dull when I strike them.", {}),
    "sc_tally_clerk": (LH, "Tally Clerk Oswin Pettibone", "aetherian", M, 8, "down",
                       "Every block that leaves for an anchor goes in my book, with the island it's for and the day "
                       "it went. The book's getting longer, and the blocks are getting fewer.", {}),
    "sc_anchor_warden": (LH, "Anchor-Warden Osric Bellamy", "aetherian", M, 10, "left",
                         "Anchorhold sent me for crystal, and I'm not leaving without it. The Reaches lose another "
                         "island every season we wait, so forgive me if I'm short with people.", {}),
    "sc_skiffmaster": (LH, "Skiffmaster Jory Penrose", "aetherian", M, 9, "left",
                       "The skiffs run the cut stone out to the islands, and they'll run you too if there's room on "
                       "top. Hold on to the straps, the wind off the gorge is rough.", {}),
    # ---- the North Shardcut: the Cutters' Post and the ledges
    "sn_post_foreman": (SN, "Post Foreman Hilde Varley", "aetherian", F, 12, "down",
                        "Welcome to the Shardcut. The post's only a few huts and a winch, so the real camp's Low "
                        "Hoist, down the haul road where the gorge turns. I've got work here before you go, though.",
                        {}),
    "sn_lift_keeper": (SN, "Lift Keeper Bram Siddall", "aetherian", M, 8, "down",
                       "This winch drops cutters down to the ledges and pulls the blocks back up. Lately it pulls up "
                       "more broken cutters than blocks.", {}),
    "sn_post_cook": (SN, "Cook Mabli Hughes", "aetherian", F, 16, "down",
                     "Stew, bread and tea that'll strip paint. The post eats what the haul road brings up from Low "
                     "Hoist, and the haul road's been slow.", {}),
    "sn_ledge_cutter": (SN, "Cutter Ansel Wick", "aetherian", M, 5, "down",
                        "I've cut this face for eleven years, and I'll cut it till it's gone. The stone's started "
                        "getting up and walking off, though, and that's new.", {}),
    "sn_spoil_warden": (SN, "Warden Petra Holgate", "aetherian", F, 11, "right",
                        "Nine hundred years of waste rock piled on the west rim, and the cutting's woken it. I keep an "
                        "eye on the heaps, and lately the heaps keep an eye on me.", {}),
    "sn_haul_driver": (SN, "Carter Lew Daggett", "aetherian", M, 7, "down",
                       "I drive the blocks down to Low Hoist. Or I did, till the Splitstone crews started taking the "
                       "carts. Now I mostly drive empty ones back up.", {}),
    # ---- the South Shardcut
    "ss_rim_scout": (SS, "Scout Kasia Ostrow", "aetherian", F, 13, "down",
                     "The Splitstone crews keep lookouts all along the South Rim. I keep a list of them, and I'm "
                     "glad of anyone who'd like to shorten it.", {}),
    "ss_shed_keeper": (SS, "Old Cutter Hamish Brack", "aetherian", M, 4, "down",
                       "Those sheds were mine, and my father's before me. The Splitstone crews took them in a night, "
                       "and they're cutting my seam with my saws.", {}),
    "ss_seam_warden": (SS, "Seam-Warden Liesl Faro", "aetherian", F, 9, "left",
                       "I'm the last warden still on the Brightvein. Something's eating the seam from inside, and you "
                       "can hear it at night if you put your ear to the wall.", {}),
    "ss_bridge_keeper": (SS, "Bridge Keeper Silas Endicott", "aetherian", M, 10, "down",
                         "This is Hoistfall, where the gorge opens up. The bridge goes over to the Lenswold, and I "
                         "keep it standing, which is harder than it sounds with the stone falling off the mouth.",
                         {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "sc_provisioner": (LH, "Provisioner Agnes Lowry", "aetherian", F, 14, "down", 13, False, FOOD,
                       "Bread, salt meat and water that's only a little gritty. The crews eat it, so you can too."),
    "sc_trader": (LH, "Trader Hal Brunt", "aetherian", M, 6, "down", 14, True, GOODS,
                  "Rope, lamp oil, bandages and the odd blade off a crew that won't need it. I'll buy what you bring "
                  "back up from the ledges."),
}

SERVICES = {"sc_innkeeper": ["inn"], "sc_skiffmaster": ["flight"]}
FLIGHT_NODE = ("low_hoist", {"name": "Low Hoist", "zone": "Low Hoist", "master": "sc_skiffmaster",
                             "pos": [-34, 128], "continent": "eastern_kingdoms"})

#: the quest people, for the quest builder
HUB_GIVERS = ["sc_quarrymaster", "sc_foreman", "sc_liftmaster", "sc_seam_reader", "sc_turncoat", "sc_assayer",
              "sc_tally_clerk", "sc_anchor_warden", "sc_mender", "sc_innkeeper"]
POST_GIVERS = ["sn_post_foreman", "sn_lift_keeper", "sn_post_cook"]
FIELD_GIVERS = ["sn_ledge_cutter", "sn_spoil_warden", "sn_haul_driver", "ss_rim_scout", "ss_shed_keeper",
                "ss_seam_warden", "ss_bridge_keeper"]
MAPS = (LH, SN, SS)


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
    BASE.SR, BASE.AH = LH, SN
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    print(f"(that was the Shardcut: Low Hoist, the Cutters' Post and the field, {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
