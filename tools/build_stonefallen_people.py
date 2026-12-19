#!/usr/bin/env python3
"""The Stonefallen's people (project doc claude/caelora_24_48_brief.md): Kindlewatch, the thaw camp round the furnace,
and the few still out in the cold. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_stonefallen_people.py

Kyle, 15 Dec 2026: "A bound frost titan", "A thaw camp", "make the camp like frostpunk style". The Kharad giants lit
their old forge-core again when the titan's breath came down, and everyone still alive on the islands came and built
round it: the Kharad who keep the fire, Earthborn who woke up on the islands after the Integration (people who knew
cold before, a steward from Tromso, a furnace man from Indiana, a yardboss from Norilsk), and Aetherians from the
farms and the skiff runs. Steward Ingrid Halvorsen decides who gets coal. Round her are the furnace crew, the
infirmary, the cookhouse, the workshop, the Last Coal, and the tentwarden who speaks for the outer ring. Out in the
cold: a lookout at the Hollow Stair, a fuel runner, a young Kharad on the Steps, the last farmer on the Rimefields, a
cloudwalker, the Kharad who counts the chains, and the watcher at Vorgrun's doors.

The Kharad here are drawn from their own figures (assets/creatures/kh_*.png, copied to assets/npcs/leaders/<id>/ by
this script) at giant scale. Nobody here says anything about who built the islands with whom: the Kharad know their
chains and their dead, and the rest know cold.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_kindlewatch as KW  # noqa: E402
from tools import handbuilt_caelora_stonefallen as SF  # noqa: E402

GIANT = 1.55
#: npc_id -> the Kharad figure they're drawn from
KHARAD = {"kw_furnace_warden": "kh_mason", "kw_kharad_elder": "kh_elder", "sf_chain_keeper": "kh_stonewarden",
          "sf_step_mason": "kh_youngling"}

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Kindlewatch: the Furnace
    "kw_furnace_warden": (KW, "Hearthwarden Durmok", "human", M, 0, "down",
                          "My grandfathers lit this forge to shape the chains that hold the thing under Vorgrun. "
                          "Now it's the only fire left on the islands, and I've fed it every hour since the Breath "
                          "came down.", {"sprite_scale": GIANT}),
    "kw_stoker": (KW, "Stoker Joe Kowalczyk", "human", M, 14, "left",
                  "I ran a blast furnace in Gary, Indiana, for nineteen years before I woke up here. Turns out a "
                  "giant's forge burns about the same, it just eats a whole lot more coal.", {}),
    "kw_kharad_elder": (KW, "Elder Haskarn", "human", M, 0, "right",
                        "I was young when Vorgrun's fires were still lit and the chains were sung over every winter. "
                        "Nobody's sung over them in a long while, and you can feel it in the air.",
                        {"sprite_scale": GIANT}),
    "mailbox_kw": (KW, "Mailbox", "human", M, 0, "down",
                   "This is Kindlewatch's mailbox. The post goes out on the skiffs when the runners aren't frozen, "
                   "and it sits by the furnace so the ink doesn't freeze in the meantime.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    # ---- Kindlewatch: the Inner Ring
    "kw_healer": (KW, "Mender Isolde Varrow", "aetherian", F, 18, "down",
                  "Most of what comes through my door is frostbite and coughs, and people who stayed out too long "
                  "past the braziers. Sit by the stove and I'll take a look at you.", {}),
    "pt_kindlewatch_cook": (KW, "Cook Rosa Batista", "human", F, 9, "down",
                            "The pot never leaves the fire, so the soup's never cold, and that's the only promise I "
                            "make in this camp. I'll teach you to cook, and to fish the holes by the wall, because "
                            "the cloudfish come up under the ice.", {"trains_profession": ["cooking", "fishing"]}),
    "kw_steward": (KW, "Steward Ingrid Halvorsen", "human", F, 21, "down",
                   "I grew up in Tromso, so I was the only one here who knew what a real winter does to people. They "
                   "made me steward because of it, and now I'm the one who decides who gets coal.", {}),
    "kw_innkeeper": (KW, "Innkeeper Corwin Ashgate", "aetherian", M, 11, "down",
                     "Welcome to the Last Coal. We named it that the first week as a joke, and nobody's laughed at it "
                     "since. Sit near the stove and I'll mark you down as one of ours.", {}),
    "kw_trainer": (KW, "Sergeant Halden Crewe", "aetherian", M, 6, "left",
                   "I trained lancers for the Ascendancy before I decided I'd rather keep people alive than send them "
                   "off cliffs. I can't teach you anything the cold won't, but I can teach you faster.",
                   {"trains_class": "*"}),
    # ---- Kindlewatch: the Middle Ring
    "pt_kindlewatch_herbs": (KW, "Herbalist Petra Novak", "human", F, 15, "down",
                             "Nothing grows out there anymore, so I dry what's left over the pipes before it "
                             "freezes. Learn the herbs with me, and I'll teach you to brew what keeps people warm.",
                             {"trains_profession": ["herbalism", "alchemy"]}),
    "kw_skiffmaster": (KW, "Skiffmaster Orrin Tallow", "aetherian", M, 3, "right",
                       "The skiffs run out on sled rails over the ice and lift off at the edge, as long as the "
                       "runners don't freeze. Tell me where you're headed and hold on, because they don't slow down "
                       "for the drop.", {}),
    # ---- Kindlewatch: the Outer Ring
    "kw_tentwarden": (KW, "Tentwarden Grace Mulroney", "human", F, 24, "down",
                      "I speak for the outer ring, the ones in tents and lean-tos, because somebody has to. The "
                      "braziers out here go cold first, and when the coal runs short it's always our ring that "
                      "waits.", {}),
    "kw_coal_boss": (KW, "Yardboss Dmitri Volkov", "human", M, 19, "left",
                     "I'm from Norilsk, so I thought I knew cold, and I was wrong. Every lump of coal and every "
                     "crystal that comes into this camp goes on my scale first, and my scale doesn't lie.", {}),
    "kw_icewatch": (KW, "Icewatch Pell Varn", "aetherian", M, 13, "left",
                    "I drive a stake at the foot of the wall every morning and see how far the ice has moved by "
                    "night. It took the outer ring on this side in a week, and it's coming faster now.", {}),
    # ---- the Stonefallen: out in the cold
    "sf_tunnel_warden": (SF, "Lookout Daria Quell", "aetherian", F, 7, "left",
                         "Most people come up out of that tunnel half frozen and asking where the fire is. Follow "
                         "the smoke across the span, and don't stop to look at the statues on the way.", {}),
    "sf_fuel_runner": (SF, "Fuel Runner Matt Delgado", "human", M, 22, "down",
                       "I haul crystal off the Rimefields and coal off the Steps, two sacks a run and six runs a day. "
                       "If I stop moving out here for longer than it takes to breathe, the cold gets into my boots.",
                       {}),
    "sf_step_mason": (SF, "Young Torgun", "human", M, 0, "down",
                      "My grandfather's grandfather carved that kneeling one with the broken hand. The elders say the "
                      "statues are praying, and I'd like to know who to, because it isn't working.",
                      {"sprite_scale": GIANT}),
    "sf_rime_farmer": (SF, "Farmer Gethin Lloyd", "human", M, 8, "right",
                       "I kept sheep in Wales before all this, and I've farmed these terraces since. The barley froze "
                       "in the ground the night the Breath came, and it's still standing in its rows like it's "
                       "waiting for something.", {}),
    "sf_cloud_walker": (SF, "Cloudwalker Senna Rook", "aetherian", F, 20, "down",
                        "The cloud froze the same night the barley did, and I've walked it ever since because it's "
                        "the shortest way to anywhere. Step where it's white and never where it's grey, and you'll "
                        "keep your feet.", {}),
    "sf_chain_keeper": (SF, "Chain-Keeper Vohrd", "human", M, 0, "down",
                        "My line has kept the chains longer than the Aetherians have kept books. Every link I count "
                        "tonight is one fewer than I counted last winter, and the ones that are left have started to "
                        "hum.", {"sprite_scale": GIANT}),
    "sf_hall_watcher": (SF, "Watcher Ilsabet Fenn", "aetherian", F, 10, "down",
                        "I watch Vorgrun's doors because the steward asked me to, and because somebody ought to see "
                        "it when they open. The cold that comes out of them gets worse every night, and some nights "
                        "something knocks.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "kw_provisioner": (KW, "Provisioner Yusuf Demir", "human", M, 16, "down", 33, False, FOOD,
                       "Bread, salt meat, dried cloudfish and broth in a jar. The steward sets the prices so nobody "
                       "starves, so please don't haggle with me, because I'm not allowed to."),
    "kw_tinker": (KW, "Tinker Sela Quarrow", "aetherian", F, 12, "right", 34, True, GOODS,
                  "Every heater in the camp runs off the furnace's pipes, and every pipe leaks. I'll sell what I can "
                  "spare, and I'll buy any scrap you drag back, the more iron in it the better."),
}

SERVICES = {"kw_innkeeper": ["inn"], "kw_skiffmaster": ["flight"]}
FLIGHT_NODE = ("kindlewatch", {"name": "Kindlewatch", "zone": "Kindlewatch", "master": "kw_skiffmaster",
                               "pos": [-40, 104], "continent": "caelora"})

MAPS = (KW, SF)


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
    """The Kharad stand in the camp as themselves: their creature figure, facing each way."""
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
    BASE.SR, BASE.AH = KW, SF
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    _kharad_figures()
    print(f"(that was the Stonefallen and Kindlewatch: {len(AMBIENT) + len(VENDORS)} people, "
          f"{len(KHARAD)} of them Kharad)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
