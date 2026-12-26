"""
The Old Light's mythic wing (tools/handbuilt_mythic_wings_14.py, tools/mythic_wings_data_14.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _soak, _stack, _steal, _summon
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Runner, Nearly There")
class TheRunner(WingBoss):
    MECHS = [_row("Straight Through the Middle", first=4), _stack("Out of Breath", school="nature", dispel="magic", first=2), _steal("Hands You the Cord", first=6), _blow("Last Hill, at a Sprint")]


@boss("What the Salt Has Kept")
class WhatTheSaltHasKept(LastOne):
    PHASE_LINES = ("There's a long clear note, and it goes on, and on. One of the beams has cracked from end to end, and somebody inside it's opened their eyes.", "The runner's gone by you, on the left. She didn't look round. It's put out an arm after her, and it's missed, and it's never missed before.")
    MECHS = [_hold("Grown Over, Very Carefully", school="physical", first=3), _soak("Every Beam at Once", school="frost"), _absorb("Closes Up by the Morning", school="frost", first=6), _summon("Lets One of Them Out", "Traveler, Kept", phase=2), _wild("Put Away Properly")]
