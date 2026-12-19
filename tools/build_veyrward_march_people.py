#!/usr/bin/env python3
"""The Veyrward March's people (project doc claude/caelora_24_48_brief.md): Wardenrise, the fortress in the wall, and the
few out on the line. Idempotent; positions come from each map's NPC_POSITIONS.

    PYTHONPATH=. python3 tools/build_veyrward_march_people.py

Kyle, 15 Dec 2026: "Siege line", "Veyr warbands", "A fortress on the wall", "Breached in places", and "Light on veyr".
Wardenrise is a garrison town that has been at war for longer than its youngest soldiers have been alive. Warden-Commander
Ysolde Carrow holds it; her adjutant does the work nobody else will. Round them: the two gatewardens (the west gate is
shut at dusk), the wallwarden, a field surgeon and the hospital's herbalist, the inn, the cookhouse, a drillmaster, the
ballista master, the armourer, the skymaster, an Earthborn soldier who signed up, and a Veyr prisoner in the stockade.
Out on the line: the Supply Yards' quartermaster, the road warden, the North Bastion's captain, the last sergeant in the
Trenches, a scout watching the Fallen Bastion, and a Veyr deserter who's had enough of the war on both sides.

The two Veyr are drawn as themselves, from the sky sheet's Veyr. Nobody here says who built the islands with whom.
"""
import sys
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_shattered_reaches_people import FOOD, GOODS, M, F  # noqa: E402
from tools import build_shattered_reaches_people as BASE  # noqa: E402
from tools import handbuilt_caelora_wardenrise as WR  # noqa: E402
from tools import handbuilt_caelora_veyrward_march as VM  # noqa: E402

#: npc_id -> the Veyr figure they're drawn from
VEYR = {"wr_veyr_prisoner": "vy_scout", "vm_veyr_deserter": "vy_veteran"}

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # ---- Wardenrise: the Inner Ward
    "wr_gatewarden_e": (WR, "Gatewarden Osric Fell", "aetherian", M, 9, "left",
                        "This is the east gate, the home side. Everyone who comes through it's either going to the "
                        "wall or coming back from it, and I can usually tell which by their face.", {}),
    "wr_commander": (WR, "Warden-Commander Ysolde Carrow", "aetherian", F, 19, "down",
                     "I've held this wall for eleven years, and this is the first season we've lost a bastion. I don't "
                     "intend to lose another, and I intend to take that one back.", {}),
    "wr_adjutant": (WR, "Adjutant Pell Waverly", "aetherian", M, 22, "down",
                    "The commander gives the orders, and I make sure there's bread, bolts and boots behind every one "
                    "of them. If you've come to help, you've come to the right desk.", {}),
    "mailbox_wr": (WR, "Mailbox", "aetherian", M, 0, "down",
                   "This is Wardenrise's mailbox. The post goes out with the supply carts, and half of it's letters "
                   "home that nobody wants to write.",
                   {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "wr_innkeeper": (WR, "Innkeeper Bettany Rook", "aetherian", F, 4, "down",
                     "Welcome to the Last Rampart. The beds are hard, the ale's weak and the roof's sound, which is "
                     "more than you'll get anywhere west of here. I'll mark you down as one of ours.", {}),
    "pt_wardenrise_cook": (WR, "Cook Hamish Gilchrist", "aetherian", M, 14, "down",
                           "I feed four hundred soldiers twice a day out of one kitchen, and nobody's starved yet. I'll "
                           "teach you to cook, and to fish off the wall-walks, because the sky fish rise at dusk.",
                           {"trains_profession": ["cooking", "fishing"]}),
    "pt_wardenrise_herbs": (WR, "Herbalist Marisol Vance", "aetherian", F, 11, "down",
                            "The hospital's garden keeps the surgeon in poultices, and I keep the garden. Learn the "
                            "herbs with me, and I'll teach you what to brew from them.",
                            {"trains_profession": ["herbalism", "alchemy"]}),
    "wr_surgeon": (WR, "Surgeon Aldous Penhallow", "aetherian", M, 16, "down",
                   "If you're bleeding, sit down, and if you're not, stand out of the way. I've sewn up half this "
                   "garrison, and the other half will be in here before the season's out.", {}),
    "wr_skymaster": (WR, "Skymaster Coralie Hask", "aetherian", F, 13, "down",
                     "The skiffs fly east, away from the front, and nobody's ever complained about that. Tell me "
                     "where you're going and I'll get you there, as long as it isn't west.", {}),
    "wr_earthborn": (WR, "Corporal Dele Adeyemi", "human", M, 12, "down",
                     "I was a paramedic in Lagos before I woke up on these islands. The Aetherians were short of "
                     "soldiers and I was short of anything to do, so I signed up. I still patch people up between "
                     "shifts on the wall.", {}),
    # ---- Wardenrise: the Rampart
    "wr_wallwarden": (WR, "Wallwarden Garrick Soames", "aetherian", M, 7, "left",
                      "Every stone in this wall has a name in my ledger, and I know which ones are cracked. Since the "
                      "south bastion went, I've stopped sleeping more than four hours a night.", {}),
    # ---- Wardenrise: the Outer Ward
    "wr_trainer": (WR, "Drillmaster Tamsin Royce", "aetherian", F, 25, "right",
                   "The muster ground's where I turn farmers into soldiers, and soldiers into ones who come back. "
                   "Whatever you fight with, I'll teach you to do it better.", {"trains_class": "*"}),
    "wr_ballista_master": (WR, "Ballista Master Corwen Ashby", "aetherian", M, 20, "right",
                           "My ballistae put a bolt through a war-bird at four hundred paces, if the wind's kind. "
                           "The wind out here is never kind, so we've learned to be better than it.", {}),
    "wr_armourer": (WR, "Armourer Juna Halloway", "aetherian", F, 23, "down",
                    "Every soldier who goes out the west gate goes out in something I've mended. I'd like them all to "
                    "come back in it, so mind you look after yours.", {}),
    "wr_gatewarden_w": (WR, "Gatewarden Mabry Thorne", "aetherian", M, 3, "right",
                        "This is the west gate. Past it's the Trenches, and past those are the Veyr, and I shut this "
                        "gate at dusk whether you're back or not. Don't make me choose.", {}),
    "wr_veyr_prisoner": (WR, "Skirra Ashwing", "human", F, 0, "down",
                         "You're staring at me. I'm the first of my people you've seen with their wings tied, I expect. My "
                         "warband left me on the wall when the bastion fell, and I'd like to know why.", {}),
    # ---- the Veyrward March: out on the line
    "vm_quartermaster": (VM, "Quartermaster Halvard Grieg", "aetherian", M, 5, "down",
                         "Two roads bring everything the wall eats, burns and shoots, and both of them end in my "
                         "yards. Whatever you need, I've probably got it, and whatever I haven't got is on a cart "
                         "somewhere.", {}),
    "vm_road_warden": (VM, "Road Warden Ilse Marrow", "aetherian", F, 9, "left",
                       "This road comes in from the Stormbelt, and so does everything wet and half-starved that walks "
                       "it. Get yourself to the yards, and then to Wardenrise, before the light goes.", {}),
    "vm_bastion_captain": (VM, "Captain Rowena Lisle", "aetherian", F, 22, "down",
                           "The North Bastion is still ours, and I mean to keep it. Since the south one fell, every "
                           "warband on the March thinks we're next, and they might be right.", {}),
    "vm_trench_sergeant": (VM, "Sergeant Bram Okonkwo", "human", M, 14, "right",
                           "I'm from Leeds, and the last time I saw a trench it was in a history book. Now I live in "
                           "one. Keep your head below the boards and you'll do fine.", {}),
    "vm_breach_scout": (VM, "Scout Wren Tallis", "aetherian", F, 6, "left",
                        "From here I can see the whole of the Fallen Bastion, and the Veyr can see me if I'm careless. "
                        "I count their fires every night, and there are more of them every night.", {}),
    "vm_veyr_deserter": (VM, "Kesh Greyquill", "human", M, 0, "down",
                         "Put your weapon down. I left my warband three nights ago, and I've no wish to die between "
                         "two armies that would both hang me. Talk to me, and you might learn something.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "wr_provisioner": (WR, "Provisioner Eda Blackwood", "aetherian", F, 5, "down", 37, False, FOOD,
                       "Hard bread, salt meat and dried apples, the same as every garrison since walls were invented. "
                       "It isn't good, but it keeps."),
    "wr_smith": (WR, "Smith Tobias Wrenfield", "aetherian", M, 23, "down", 38, True, GOODS,
                 "I forge for the wall and nothing else. Buy what you like, and sell me any Veyr steel you take off "
                 "the warbands, because their smiths are better than they've any right to be."),
}

SERVICES = {"wr_innkeeper": ["inn"], "wr_skymaster": ["flight"]}
FLIGHT_NODE = ("wardenrise", {"name": "Wardenrise", "zone": "Wardenrise", "master": "wr_skymaster",
                              "pos": [-58, 112], "continent": "caelora"})

MAPS = (WR, VM)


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


def _veyr_figures():
    """The Veyr stand among the people as themselves: their creature figure, facing each way."""
    for nid, art in VEYR.items():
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
    BASE.SR, BASE.AH = WR, VM
    BASE.AMBIENT, BASE.VENDORS, BASE.SERVICES, BASE.FLIGHT_NODE = AMBIENT, VENDORS, SERVICES, FLIGHT_NODE
    BASE._check = _check
    BASE.main()
    _veyr_figures()
    print(f"(that was Wardenrise and the March: {len(AMBIENT) + len(VENDORS)} people, {len(VEYR)} of them Veyr)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
