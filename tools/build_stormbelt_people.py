#!/usr/bin/env python3
"""The Stormbelt's people (project doc claude/caelora_24_48_brief.md): Rodhaven, the miners' canal town, and the few out
in the storm. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_stormbelt_people.py

Kyle, 15 Dec 2026: "Endless thunderstorm", crystal mines run by Ascendancy press-gangs. Rodhaven is the one place in
the storm a person can sleep. Rodmaster Elin Harrowgate keeps the rods and speaks for the town. Round her are the
gatewarden, the Dry Bed's innkeeper, the cook who knows forty ways with an eel, a miner's widow, the smith making blades
again, a skiff captain turned trainer, the herbalist, the skiffwright on the spillway, an Earthborn electrical engineer
who's the only one who understands the rods, and a runaway from the press yards. Out in the storm: the stormwarden at
the Breakwater, a glass picker, the last family on the terraces, an escaped miner hiding in the spoil, a Kharad
rodkeeper in the Rod Forest (drawn as himself, from the Kharad thunder mage's figure), and a watcher in the Eye.

Nobody here says who built the islands with whom: the Kharad rodkeeper knows his towers, and the rest know the rain.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_rodhaven as RH  # noqa: E402
from tools import handbuilt_caelora_stormbelt as SB  # noqa: E402

GIANT = 1.55
#: npc_id -> the Kharad figure they're drawn from
KHARAD = {"sb_rodkeeper": "kh_thunder_mage"}

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Rodhaven: the Gate Quay
    "rh_gatewarden": (RH, "Gatewarden Teodor Vasko", "aetherian", M, 9, "right",
                      "Everyone comes through this gate wet, and I write down who. If your name's on the Ascendancy's "
                      "list, I've already lost the page, so come in and get dry.", {}),
    # ---- Rodhaven: the Rodyard
    "rh_rodmaster": (RH, "Rodmaster Elin Harrowgate", "aetherian", F, 19, "down",
                     "Every roof in Rodhaven has a rod, every rod has a cable, and every cable runs into the rock, and "
                     "I know where every one of them goes. That's why the lightning hits us all day long and nobody's "
                     "been killed by it in ten years.", {}),
    "rh_runaway": (RH, "Kasimir Doyle", "human", M, 22, "left",
                   "I woke up on these islands two years ago, and the Ascendancy had me down a mine by the end of the "
                   "week. I got out through a flooded shaft with two others. They didn't make it, and I'm not going "
                   "back.", {}),
    "mailbox_rh": (RH, "Mailbox", "aetherian", M, 0, "down",
                   "This is Rodhaven's mailbox. The post goes out on the skiffs from the spillway, wrapped in oilcloth, "
                   "and it arrives damp, but it arrives.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Rodhaven: the West Bank
    "rh_innkeeper": (RH, "Innkeeper Marta Quill", "aetherian", F, 4, "down",
                     "Welcome to the Dry Bed, the only dry bed in the Stormbelt, and I'll argue with anybody who says "
                     "different. Hang your coat by the stove and I'll mark you down as one of ours.", {}),
    "pt_rodhaven_cook": (RH, "Cook Ambrose Fenwick", "aetherian", M, 14, "down",
                         "The canals bring the eels in with the rain, and I've learned forty ways to cook an eel, and "
                         "two of them are good. I'll teach you to cook, and to fish the canals, because the eels bite "
                         "best in a downpour, and it's always a downpour.",
                         {"trains_profession": ["cooking", "fishing"]}),
    "rh_widow": (RH, "Hannelore Brisk", "aetherian", F, 25, "right",
                 "My husband went down the Ascendancy's mine with a press-gang's hand on his collar, and they sent his "
                 "boots back. I keep them by the door so I don't forget who to hate.", {}),
    # ---- Rodhaven: the East Bank
    "rh_trainer": (RH, "Captain Rhys Talloway", "aetherian", M, 7, "left",
                   "I flew escort for the skiffs before the storm closed in, and now I teach anyone who wants to fight "
                   "the press-gangs how to stay alive while they're doing it.", {"trains_class": "*"}),
    "pt_rodhaven_herbs": (RH, "Herbalist Wren Mallory", "aetherian", F, 11, "down",
                          "Things grow in the wet that won't grow anywhere else, and most of them are good for "
                          "something. Learn the herbs with me, and I'll teach you what to brew from them.",
                          {"trains_profession": ["herbalism", "alchemy"]}),
    # ---- Rodhaven: the Spillway
    "rh_skiffwright": (RH, "Skiffwright Doran Pike", "aetherian", M, 16, "down",
                       "The skiffs launch off the spillway's edge with the falls, and they climb out of the storm before "
                       "the lightning finds them, mostly. Tell me where you're going, and keep your head down till "
                       "we're above the clouds.", {}),
    "rh_earthborn": (RH, "Priya Raman", "human", F, 18, "down",
                     "I was an electrical engineer in Chennai, which makes me the only person here who understands "
                     "what these rods actually do. The Kharad built them better than anything I ever worked on, and "
                     "I'd love to meet whoever designed them.", {}),
    # ---- the Stormbelt: out in the storm
    "sb_stormwarden": (SB, "Stormwarden Hale Brennick", "aetherian", M, 3, "left",
                       "This is where the storm starts, and you'll be wet from here till you leave. Rodhaven's the "
                       "only place out here with a roof the lightning respects, so get under it before dark.", {}),
    "sb_glass_picker": (SB, "Glass Picker Odette Lark", "aetherian", F, 13, "down",
                        "The lightning fuses the sand into glass where it lands, and the clear pieces sell in Aurelion "
                        "for a small fortune. I pick them up before the next bolt lands in the same spot, which it "
                        "does more often than you'd think.", {}),
    "sb_terrace_keeper": (SB, "Ansel Drummond", "aetherian", M, 20, "down",
                          "My family's farmed these terraces for nine generations, and the rain's drowned every one of "
                          "them in three years. We're the last ones up here, and I'm not leaving till the terraces "
                          "do.", {}),
    "sb_escaped_miner": (SB, "Gideon Marsh", "human", M, 12, "right",
                         "I'm from Cape Town, and I've been hiding in this spoil heap for two days waiting for the "
                         "press-gang to move on. If you're not with them, keep your voice down, because they're closer "
                         "than they look.", {}),
    "sb_rodkeeper": (SB, "Rodkeeper Ghorvald", "human", M, 0, "down",
                     "My people raised these towers to keep the storms off our islands, and they did for longer than "
                     "anyone remembers. Now the old well's pulling the storm down instead, and my towers are all "
                     "that stands between it and everything else.", {"sprite_scale": GIANT}),
    "sb_eye_watcher": (SB, "Watcher Lysa Corran", "aetherian", F, 6, "down",
                       "In here it's quiet and the sun's out, and I hate it. The quiet's the engine drawing everything "
                       "in toward it. Stand still and you can feel it humming under your feet.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "rh_provisioner": (RH, "Provisioner Bertil Ashcombe", "aetherian", M, 5, "down", 30, False, FOOD,
                       "Smoked eel, rain-bread and tea strong enough to stand a spoon in. Everything here's been wet "
                       "at least once, so please don't ask."),
    "rh_smith": (RH, "Smith Oona Ferris", "human", F, 23, "left", 31, True, GOODS,
                 "I forge the miners' picks and the clamps for the rods, and I've started making blades again since "
                 "the press-gangs came closer. Buy what you like, and sell me any Ascendancy steel you take off them."),
}

SERVICES = {"rh_innkeeper": ["inn"], "rh_skiffwright": ["flight"]}
FLIGHT_NODE = ("rodhaven", {"name": "Rodhaven", "zone": "Rodhaven", "master": "rh_skiffwright",
                            "pos": [-40, 118], "continent": "caelora"})

MAPS = (RH, SB)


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


def _kharad_figures():
    """The Kharad stand among the people as themselves: their creature figure, facing each way."""
    for nid, art in KHARAD.items():
        src = ROOT / "assets/creatures" / f"{art}.png"
        out = ROOT / "assets/npcs/leaders" / nid
        out.mkdir(parents=True, exist_ok=True)
        im = Image.open(src).convert("RGBA")
        im = im.crop(im.getbbox())
        im.save(out / "down.png")
        im.save(out / "right.png")
        im.save(out / "up.png")
        ImageOps.mirror(im).save(out / "left.png")


def main():
    BASE.SR, BASE.AH = RH, SB
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    _kharad_figures()
    print(f"(that was the Stormbelt and Rodhaven: {len(AMBIENT) + len(VENDORS)} people, {len(KHARAD)} of them Kharad)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
