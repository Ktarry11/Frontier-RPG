"""
Evensong's mythic wing (tools/handbuilt_mythic_wings_19.py, tools/mythic_wings_data_19.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row
from combat.encounters.moonglade_deeps import _blow, _doom, _spread, _stack, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Very Bottom Step")
class TheVeryBottomStep(WingBoss):
    MECHS = [_blow("Brings the Edge Down", first=2), _stack("Worn Away in the Middle", first=3), _hold("Foot Caught in the Scraper", first=4), _vuln("Trips Over Itself", first=6)]


@boss("The Last Step but One")
class TheLastStepButOne(LastOne):
    PHASE_LINES = ("It's got taller. There's a parlor on top of it now, with the fire still going, and they've come out onto the hearth with their trowels to see what the noise is.",
                   "It's reached up. There's light all down the front of it, and all the doors have come open at once, every one of them, on nothing.")
    MECHS = [_row("Goes Up by One", first=3), _doom("You're the Next One", dispel="magic", school="holy", first=4), _spread("Mortar on Your Skin", dispel="disease", first=2), _wall("Pointed All the Way Round", first=6), _summon("The Night Shift Comes On", "Mason on the Night Shift", phase=2), _blow("Drops the Whole Flight", first=1, phase=3)]
