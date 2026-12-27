"""
The Long Bone's mythic wing (tools/handbuilt_mythic_wings_20.py, tools/mythic_wings_data_20.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row
from combat.encounters.moonglade_deeps import _blow, _doom, _spread, _stack, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Hand That's Still Holding On")
class TheHandStillHolding(WingBoss):
    MECHS = [_hold("Takes You by the Hand", first=2), _blow("Swings You Off Your Feet", first=3), _stack("Rubs It Smooth", first=4), _vuln("Palm Up", first=6)]


@boss("What He's Dreaming About")
class WhatHesDreamingAbout(LastOne):
    PHASE_LINES = ("She's stopped, and she's turned half round. The tide's come in behind you while you weren't looking, and all of the footprints are full of water.",
                   "It's got as far as it ever gets. She's saying something. The light's so bright that you've got to put your hand up. Everything on the beach leans toward her, and holds its breath.")
    MECHS = [_row("Seventh Wave", school="frost", first=3), _doom("Go On Without Me", dispel="magic", school="holy", first=4), _spread("Sun in Your Eyes", dispel="magic", school="holy", first=2), _wall("Just Out of Reach", first=6), _summon("The Tide Turns", "Wave That Comes Back", phase=2), _vuln("Nearly Says It", first=1, phase=3)]
