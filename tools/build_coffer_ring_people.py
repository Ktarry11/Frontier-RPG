#!/usr/bin/env python3
"""The Coffer Ring's people (docs/coffer_ring_brief.md): Farbeacon, the lighthouse post on the ring's north point, and
the few others out round the ring. Idempotent; positions come from the map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_coffer_ring_people.py

THE POST (Kyle, 28 Nov 2026: "Ascendancy depot", "Lighthouse post"). Farbeacon is older than the depot. Lampkeeper
Ivett Quayle has kept its beacon for thirty years and guided every supply skiff in, and for the last year she's kept
her own count of what came off them. A handful of keepers live inside its low wall: the signaller, the skiffmaster, the
hostess, a keeper-at-arms, and an Earthborn mender who washed up on the Ring after the sky broke. Out round the ring: a
Lenswold reader keeping the light bridge, a hunter in the nesting stacks, a watcher on the Gnawed Rim, and a dockhand in
the Tithe Yards who's had enough.

LOOKS follow the White Expanse's rule (tools/build_white_expanse_people.py); the Earthborn wear the Earth townsfolk looks.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_coffer_ring as CR  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Farbeacon
    "cr_lampkeeper": (CR, "Lampkeeper Ivett Quayle", "aetherian", F, 19, "down",
                      "Thirty years I've kept this light, and it's guided every skiff round the Ring. The Ascendancy's "
                      "too. I've counted what came off theirs, and you'd want to see that count.", {}),
    "cr_signaller": (CR, "Signaller Abram Brake", "aetherian", M, 7, "down",
                     "The beacon talks to the skiffs with flashes, and I write down what they flash back. Lately they "
                     "flash back numbers I'm not supposed to understand.", {}),
    "cr_mender": (CR, "Mender Folake Bakare", "human", F, 9, "down",
                  "I was a nurse in Ibadan, and then I was in the sky with a broken arm and no idea why. The keepers "
                  "found me on the rocks. Now I patch up whoever the Ring throws at the door.", {}),
    "cr_skiffmaster": (CR, "Skiffmaster Rhea Esk", "aetherian", F, 12, "down",
                       "Our skiffs go back to the Lenswold and wherever else the wind allows. The depot's skiffs go "
                       "somewhere else, and they don't take passengers.", {}),
    "cr_innkeeper": (CR, "Hostess Bette Dunstan", "aetherian", F, 15, "down",
                     "There's soup on, and a bed upstairs if the wind lets you sleep. Most nights it doesn't. I'll "
                     "mark you as one of ours either way.", {}),
    "cr_trainer": (CR, "Keeper-at-Arms Piet Vire", "aetherian", M, 9, "down",
                   "A post at the edge of the sky gets visitors with teeth. Tell me your discipline, and I'll see "
                   "you're ready for the next lot.", {"trains_class": "*"}),
    "mailbox_cr": (CR, "Mailbox", "aetherian", M, 0, "down",
                   "The post's mailbox. Letters come in on the keepers' skiffs, wet more often than not.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- out round the ring
    "cr_bridge_warden": (CR, "Reader Ysa Ottery", "aetherian", F, 10, "right",
                         "The Lenswold sent me to keep the light bridge and count who crosses it. Mostly I count "
                         "carts, and every cart's going one way.", {}),
    "cr_wrack_hunter": (CR, "Hunter Idony Kerrow", "aetherian", F, 13, "down",
                        "The storms on the Wrack Shore bring the rocs down to nest, and the rocs bring everything "
                        "else. I hunt what I can and leave what I can't.", {}),
    "cr_rim_watcher": (CR, "Watcher Ferris Brennock", "aetherian", M, 6, "left",
                       "The west rim's being eaten from underneath, and I'm the only one who's noticed. Keep your "
                       "weight off the edge, it's thinner than it looks.", {}),
    "cr_docker": (CR, "Dockhand Tobin Ashgrove", "aetherian", M, 8, "down",
                  "I load the depot's skiffs for the Ascendancy, and I've stopped asking what's in the crates. Lately "
                  "the crates have started asking me things back.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "cr_provisioner": (CR, "Provisioner Merit Amery", "aetherian", F, 11, "down", 20, False, FOOD,
                       "Bread, salt fish and hot tea. On the Ring you eat what the skiffs bring, and you're grateful "
                       "when they bring it."),
    "cr_quartermaster": (CR, "Trader Folke Wendle", "aetherian", M, 14, "down", 21, True, GOODS,
                         "Rope, lamp oil, bandages and a few blades. I'll buy what you carry back from round the "
                         "Ring, as long as it isn't stamped with the sunburst."),
}

SERVICES = {"cr_innkeeper": ["inn"], "cr_skiffmaster": ["flight"]}
FLIGHT_NODE = ("farbeacon", {"name": "Farbeacon", "zone": "The Coffer Ring", "master": "cr_skiffmaster",
                             "pos": [-16, 140], "continent": "eastern_kingdoms"})

#: the quest people, for the quest builder
GIVERS = ["cr_lampkeeper", "cr_signaller", "cr_mender", "cr_skiffmaster", "cr_innkeeper", "cr_bridge_warden",
          "cr_wrack_hunter", "cr_rim_watcher", "cr_docker"]


def main():
    BASE.SR, BASE.AH = CR, CR
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE.main()
    print(f"(that was the Coffer Ring and Farbeacon: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
