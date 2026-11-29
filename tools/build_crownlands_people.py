#!/usr/bin/env python3
"""The Crownlands' people (docs/crownlands_brief.md): Ardenhall, House Ardenne's estate, and the few out on the Sun Road
and its islands. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_crownlands_people.py

THE HOUSE (Kyle, 29 Nov 2026: "Houses vs Ascendancy", "A great estate"). House Ardenne has sat on Aurelion's council
for nine hundred years. It paid the Ascendancy's levy like every house on the Sun Road, and then it opened its gates to
the people coming down from the broken north, which the Ascendancy hasn't forgiven. Matriarch Corisande Ardenne runs the
estate; round her are her steward, who keeps the levy accounts, the house archivist, the guard captain, the head
gardener, the master-at-arms, the refugees' elder and an Earthborn mender in the meadow, and an Ascendancy assessor at
the gate who counts every person who comes in. Out on the road: an Ardenne footman meeting arrivals at the Crown Stair,
the sun temple's last priest, a gardener whose house fled, a refugee at the Middle Plaza, the monument keeper, a
Valcrest maid who slips out at the bridge, and the north gate's old clerk.

LOOKS follow the White Expanse's rule (tools/build_white_expanse_people.py); the Earthborn wear the Earth townsfolk looks.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_ardenhall as AD  # noqa: E402
from tools import handbuilt_caelora_crownlands as CL  # noqa: E402

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # the Horde envoy (Kyle, 29 Nov 2026: "a sprinkle" of other races)
    "ad_envoy": (AD, "Magister Saevin Sunmere", "blood_elf", M, 3, "down",
        "The Sunreach Conclave sent me to study how the Aetherians bind magic into stone. Their magic's older than Quel'Thalas, and I'd like to learn from it before the Ascendancy burns through it all.", {}),
    # ---- Ardenhall: the Forecourt
    "ad_gate_captain": (AD, "Captain Hollis Varne", "aetherian", M, 10, "right",
                        "House Ardenne's guard keeps this gate, whatever the assessor beside me thinks. Come in, keep "
                        "your weapons sheathed in the gardens, and mind the children in the meadow.", {}),
    "ad_assessor": (AD, "Assessor Pell Wyncote", "aetherian", M, 7, "right",
                    "Name, origin, and anything you're carrying that the levy should know about. The Lord-Warden "
                    "likes to know who the Matriarch is feeding, so I write everyone down.", {}),
    "ad_innkeeper": (AD, "Housekeeper Mirelle Aske", "aetherian", F, 15, "down",
                     "The guesthouse was for the house's guests, and now it's for anyone the Matriarch lets through "
                     "the gate. There's a bed and a hot supper, and I'll mark you as one of ours.", {}),
    "mailbox_ad": (AD, "Mailbox", "aetherian", M, 0, "down",
                   "The estate's mailbox. The house's letters go out with the skiffs, and the assessor reads half of "
                   "them first.", {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Ardenhall: the Refugees' Meadow
    "ad_refugee_elder": (AD, "Elder Tomas Quintrell", "aetherian", M, 5, "down",
                         "We walked down from Lowmere and the broken north with what we could carry. The city shut "
                         "its gate on us, and this house opened its own. We owe it more than we can pay.", {}),
    "ad_mender": (AD, "Mender Leila Nasser", "human", F, 11, "down",
                  "I was a midwife in Amman, and I woke up on an island with nobody to deliver. Now I've a meadow "
                  "full of people who walked too far on too little, and that's work I understand.", {}),
    # ---- Ardenhall: the Parterre
    "ad_trainer": (AD, "Master-at-Arms Gereon Thale", "aetherian", M, 12, "down",
                   "I trained the house's sons with a blade for thirty years. Now I train whoever wants it, because "
                   "the road outside belongs to the Ascendancy. Tell me your discipline.", {"trains_class": "*"}),
    "ad_steward": (AD, "Steward Ottilie Fenmore", "aetherian", F, 16, "down",
                   "I keep the house's accounts, and these days that means the levy. Every season the Lord-Warden "
                   "asks for more, and every season I find it somewhere, and I don't know how long I can.", {}),
    # ---- Ardenhall: the Old Orchard
    "ad_gardener": (AD, "Head Gardener Bramwell Oake", "aetherian", M, 6, "down",
                    "These trees were planted by the Matriarch's great-grandmother, and they still bear. Half of what "
                    "they bear goes to the levy now, and the other half feeds the meadow.", {}),
    "pt_arden_herbs": (AD, "Still-Room Mistress Agathe Pryce", "aetherian", F, 14, "down",
                       "The still-room's made the house's cordials and medicines for centuries. Learn the herbs from "
                       "me, and I'll teach you what to brew from them.",
                       {"trains_profession": ["herbalism", "alchemy"]}),
    "pt_arden_cloth": (AD, "Tailor Fennimore Gault", "aetherian", M, 9, "down",
                       "Livery for the house, coats for the meadow, and hides off the beasts that got loose from the "
                       "estates. I'll teach you to skin, cure and stitch.",
                       {"trains_profession": ["tailoring", "leatherworking", "skinning"]}),
    # ---- Ardenhall: the Manor Terrace
    "ad_matriarch": (AD, "Matriarch Corisande Ardenne", "aetherian", F, 19, "down",
                     "Welcome to Ardenhall. My house has sat on the council for nine hundred years, and these days "
                     "it sits there without a voice, because the Lord-Warden holds our seal. I'd like it back.", {}),
    "ad_archivist": (AD, "Archivist Lucan Merriweather", "aetherian", M, 8, "right",
                     "Every house on the Sun Road has a seal, and every seal has a seat on the council. I keep the "
                     "record of ours, and the record of who's been holding it lately, which isn't us.", {}),
    "ad_skiffmaster": (AD, "Skiffmaster Wren Castellane", "aetherian", F, 10, "left",
                       "The house's skiffs fly from the terrace's edge, and the Ascendancy hasn't grounded them yet. "
                       "Hold on tight, the wind off the drop is strong.", {}),
    # ---- the Crownlands: on the road and the islands
    "cl_stair_footman": (CL, "Footman Rowan Ellery", "aetherian", M, 7, "down",
                         "Welcome to the Crownlands. House Ardenne sends someone to the foot of the stair every day, "
                         "because the road's held by the Ascendancy and travellers need a friendly face.", {}),
    "cl_temple_priest": (CL, "Sun-Priest Isolde Varran", "aetherian", F, 13, "down",
                         "The sun temple's kept its light for a thousand years. The levy took the gold off the altar "
                         "last spring, and the light's still burning, which I think proves something.", {}),
    "cl_gardener": (CL, "Gardener Edwin Lusk", "aetherian", M, 4, "down",
                    "My house fled to the city when the levy came, and they left me behind with the gardens. I've "
                    "kept the paths open, but the beasts they kept have the run of everything else.", {}),
    "cl_road_pilgrim": (CL, "Mara Coyle", "aetherian", F, 12, "down",
                        "I walked all the way from the Shattered Reaches to see the capital. They told me at the gate "
                        "to wait, and I've been waiting at this fountain for eleven days.", {}),
    "cl_gatewarden": (CL, "Gatewarden Sabine Saltire", "aetherian", F, 11, "right",
                      "This is House Ardenne's island, and the estate's through the gate behind me. You're welcome, "
                      "as long as you're not here to count anyone.", {}),
    "cl_monument_keeper": (CL, "Keeper Aldric Ostrand", "aetherian", M, 3, "down",
                           "I've polished the founders for forty years, and last month they started moving. I keep "
                           "polishing them anyway, as long as they let me near.", {}),
    "cl_valcrest_maid": (CL, "Linnet Marrick", "aetherian", F, 8, "left",
                         "I'm in service at the Bastide, and I'm not supposed to be out here. The household's "
                         "frightened of the garrison, and the Lady's frightened of losing the Lord-Warden's favour.",
                         {}),
    "cl_gate_clerk": (CL, "Gate-Clerk Barnaby Stowe", "aetherian", M, 6, "right",
                      "I've written down everyone who came through the north gate for fifty years. Since the "
                      "Ascendancy took the road, I mostly write down the people they turn away.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "ad_provisioner": (AD, "Provisioner Hesketh Kettlewell", "aetherian", M, 13, "down", 21, False, FOOD,
                       "Bread from the house ovens, orchard fruit, salt pork and tea. The meadow eats first, so take "
                       "what you need and leave the rest."),
    "ad_trader": (AD, "Trader Ysolde Vantress", "aetherian", F, 9, "down", 23, True, GOODS,
                  "Rope, lamp oil, bandages and a few good blades. I'll buy what you bring back from the road, as "
                  "long as the assessor doesn't see me do it."),
}

SERVICES = {"ad_innkeeper": ["inn"], "ad_skiffmaster": ["flight"]}
FLIGHT_NODE = ("ardenhall", {"name": "Ardenhall", "zone": "Ardenhall", "master": "ad_skiffmaster",
                             "pos": [-20, 150], "continent": "eastern_kingdoms"})

MAPS = (AD, CL)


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
    BASE.SR, BASE.AH = AD, CL
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    print(f"(that was the Crownlands and Ardenhall: {len(AMBIENT) + len(VENDORS)} people)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
