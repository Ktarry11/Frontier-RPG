"""
Winterspring's quests (55-60): Everlook, the four zones round it, the three caves and the two dungeons. Read by
tools/build_winterspring_quests.py, which holds them to every rule before anything is written. The plan is
docs/winterspring_quest_plan.md, the brief docs/winterspring_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle, 4 Dec 2026: about 120 quests, about 70% given in Everlook, nobody giving more than four.

THE THREE THREADS, kept apart (Kyle: the threats are separate):
  THE WINTERFALL ROT. Ruuk's cord to Hruk, the hollow, Ghala's slow spirits (it came up from underneath), Burr and his
    uncle, Dr. Mercier's sample (it grows toward warmth), Orrin's two doors, the bark letter, and down into the
    Deeps: Grumbar, Vosh, Snowmaw. The Winterfall who still know their names come home.
  MAZTHORIL. Eske's glacier that grows, Vael's watch on the slopes, the frozen eggshell, and Ilana's four: Ylthas,
    Neltheria, Rimescale, Azurmaw. The eggs stay where they are, and nobody decides about them yet.
  DARKWHISPER. Ryn's whispering wraiths and the word from the south, Ise holding the mouth, the broken ward-stone, and
    Shaela's four: Zhaarok, the Whisperer, the Bound Watcher, Ixarath.

THE TRANSPLANTS (the Yukon and Alaska, plus Tomas from Caraz): Silas, Rosalie, Bud, Karin, Dr. Mercier, Sabine, June,
Mattie, Eske, and the postmaster's letters addressed to places that aren't there any more.

GUARDS: no hidden door, hidden seller or hidden zone is named or pointed at; no explore point near either hidden door.
The Hyjal border stays shut and unexplained. Nothing hints at who caused the Integration.
"""
from tools import winterspring_quests_common as C
from tools import winterspring_quests_west, winterspring_quests_east, winterspring_quests_north, \
    winterspring_quests_south
from tools.winterspring_quests_common import (  # noqa: F401  (the builder reads these off this module)
    HUB_GIVERS, FACTION_BY_GIVER, FACTION_BY_STARTER, FETCH_DROPS, STARTER_DROPS, STARTER_IDS,
    EV, WW, WE, WN, WS, GROTTO, THISTLE, DEEPS, MAZ, MAZ_LAIR, DWG, RIFT)


def build():
    C._cyc[0] = 151
    out = []
    for part in (winterspring_quests_west, winterspring_quests_east, winterspring_quests_north,
                 winterspring_quests_south):
        part.build(out.append)
    return out
