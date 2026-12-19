#!/usr/bin/env python3
"""The Tilting Fields' people (project doc claude/caelora_24_48_brief.md): Bracewell, the town on a tilt, and the few out
on the islands. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_tilting_fields_people.py

THE TOWN (Kyle, 14 Dec 2026: "Who's tipping them", "A town on a tilt"). Bracewell has grown the capital's grain for a
thousand years, and lately its islands have started to lean. Reeve Hester Dunmore runs it with the farmers' council;
round her are the Plumbwarden who reads the lean every dawn, the ropewright who keeps the town tied on, the winchmaster,
the innkeeper, an Earthborn farmer who has taken to sky barley, and the Ascendancy's land assessor with resettlement
papers for anyone who'll sign. Out on the islands: the toll sergeant at the West Gate, a Gatefield flower farmer, the
Furrows' miller, the Leaning Acre's orchard keeper, the Ascendancy's surveyor at the Millwater camp, the last shepherd on
the Sinking Pasture, and the foreman of the "salvage" works in the Anchor Yards.

Nobody here says yet who is tipping the islands. The farms blame the Gnawers, the assessor blames the weather, and the
foreman blames nobody at all, which is the first thing about him that's wrong.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_bracewell as BW  # noqa: E402
from tools import handbuilt_caelora_tilting_fields as TF  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Bracewell: the Upper Terrace
    "bw_gate_ward": (BW, "Gate-Ward Tobin Harrowfield", "aetherian", M, 4, "down",
                     "Welcome to Bracewell. Keep to the stair road going down, because the grass on the slope is "
                     "steeper than it looks, and it was steeper yesterday than the day before.", {}),
    "bw_reeve": (BW, "Reeve Hester Dunmore", "aetherian", F, 17, "down",
                 "My family has kept Bracewell's grain books for six hundred years, and the town has never once missed "
                 "a harvest. If the islands keep leaning, this will be the first year we do.", {}),
    "bw_innkeeper": (BW, "Innkeeper Corra Fentiman", "aetherian", F, 21, "down",
                     "This is the Level Best, the only floor in Bracewell that's still flat, because my husband shims "
                     "it every morning. Sit down, eat something, and I'll mark you as one of ours.", {}),
    "bw_trainer": (BW, "Sergeant Dele Okafor", "human", M, 23, "left",
                   "I fought fires in Lagos for twelve years before I woke up on a cloud. The drill's the same here: "
                   "stay calm, stay low, and know which way you'll run. Tell me your discipline.",
                   {"trains_class": "*"}),
    # ---- Bracewell: the Plumb Terrace
    "bw_plumbwarden": (BW, "Plumbwarden Ossian Tell", "aetherian", M, 2, "down",
                       "Every dawn I read the Plumb and chalk the lean on the board, and every dawn the line's a "
                       "little further from the post. My grandfather never had to change the chalk.", {}),
    "bw_assessor": (BW, "Land Assessor Calloway Brisk", "aetherian", M, 11, "right",
                    "The crown can offer every family on a leaning island a house in Aurelion's outer rings and a "
                    "fair price for the land. It's a generous offer, and it won't be made twice.", {}),
    "mailbox_bw": (BW, "Mailbox", "aetherian", M, 0, "down",
                   "This is Bracewell's mailbox. The post goes up the West Gate with the grain carts, so the letters "
                   "smell of barley by the time they arrive.", {"is_mailbox": True,
                                                       "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Bracewell: the Stilts
    "bw_ropewright": (BW, "Ropewright Maudie Crane", "aetherian", F, 6, "down",
                      "Every rope that ties this town to its anchors came through my hands. I've doubled them twice "
                      "this season, and I'm starting to wonder what's pulling harder than I am.", {}),
    "bw_earthborn": (BW, "Kwame Asante", "human", M, 31, "down",
                     "Back home in Ghana my family grew cocoa on a hillside, so a farm on a slope doesn't frighten me. "
                     "A farm that's getting steeper every week is a different problem.", {}),
    "pt_bracewell_cook": (BW, "Smokemaster Gideon Rusk", "aetherian", M, 14, "down",
                          "The smokehouse feeds the whole terrace through the winter. I'll teach you to cook what you "
                          "catch, and to catch something worth cooking off the edge of the Lip.",
                          {"trains_profession": ["cooking", "fishing"]}),
    # ---- Bracewell: the Low Lip
    "bw_winchmaster": (BW, "Winchmaster Abel Strake", "aetherian", M, 9, "right",
                       "The winches keep the town tied on, and the skiff at the end of the deck flies to the capital "
                       "and back. Hold the rail when you board, because the wind comes up off the drop.", {}),
    "pt_bracewell_herbs": (BW, "Herbwife Agnes Thorley", "aetherian", F, 24, "down",
                           "The drying racks on the Lip catch the best wind in the Fields. Learn the herbs with me, "
                           "and I'll teach you what to brew from them.",
                           {"trains_profession": ["herbalism", "alchemy"]}),
    # ---- the Tilting Fields: on the islands
    "tf_gate_sergeant": (TF, "Sergeant Lirra Vosk", "aetherian", F, 13, "left",
                         "Toll's paid at the West Gate, one copper a cart and nothing for walkers. Since the islands "
                         "started leaning, there are a lot more carts going out than coming in.", {}),
    "tf_wheat_farmer": (TF, "Edda Fernhill", "aetherian", F, 5, "down",
                        "The tulips go up to the capital's markets every morning, and they pay for the grain we can't "
                        "sell. The Gatefield's still level, and I mean to keep it that way.", {}),
    "tf_furrow_miller": (TF, "Miller Barnabas Hale", "aetherian", M, 18, "down",
                         "The Long Furrows have never leaned a hair. The mills are turning, the fair's on, and the "
                         "maze has caught three children and a goat this week.", {}),
    "tf_orchard_widow": (TF, "Widow Sorrel Ambry", "aetherian", F, 20, "down",
                         "My husband planted these trees, and I'll pick them until they slide off the edge. The pears "
                         "on the low side have started falling sideways, which isn't how pears fall.", {}),
    "tf_surveyor": (TF, "Surveyor Ilse Varrick", "aetherian", F, 12, "right",
                    "I measure the islands for the crown, every chain and every degree of lean. The numbers are very "
                    "precise, and I'm not permitted to tell you any of them.", {}),
    "tf_shepherd": (TF, "Old Garrow Penn", "aetherian", M, 1, "down",
                    "The flock went down with the east side of the pasture, and the cold came up to meet it. I stay "
                    "because somebody should be here when the rest of it goes.", {}),
    "tf_yard_foreman": (TF, "Foreman Daxton Pike", "aetherian", M, 15, "left",
                        "Salvage works, by order of the crown. The farm fell, the anchor's worth something, and the "
                        "crown's having it. Nobody's to blame for any of it, so don't go looking.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "bw_provisioner": (BW, "Provisioner Nell Haverstock", "aetherian", F, 22, "down", 26, False, FOOD,
                       "Barley bread, cheese from the Pasture while it lasted, honey off the Millwater hives and the "
                       "first cider of the fair. Take what you need, the harvest's still coming in."),
    "bw_trader": (BW, "Trader Osric Wendell", "aetherian", M, 16, "down", 27, True, GOODS,
                  "Rope by the fathom, lamp oil, bandages and a few good blades. I'll buy what you bring back from "
                  "the islands, and I won't ask which ones are still level."),
}

SERVICES = {"bw_innkeeper": ["inn"], "bw_winchmaster": ["flight"]}
FLIGHT_NODE = ("bracewell", {"name": "Bracewell", "zone": "Bracewell", "master": "bw_winchmaster",
                             "pos": [-30, 116], "continent": "caelora"})

MAPS = (BW, TF)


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
    BASE.SR, BASE.AH = BW, TF
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    print(f"(that was the Tilting Fields and Bracewell: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
