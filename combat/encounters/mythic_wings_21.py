"""
The Well of Embers' mythic wing (tools/handbuilt_mythic_wings_21.py, tools/mythic_wings_data_21.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _blow, _doom, _spread, _stack, _summon, _vuln
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("Your Own Two Feet")
class YourOwnTwoFeet(WingBoss):
    MECHS = [_blow("Does It Just Before You", first=2), _hold("Holds You to the Ground", school="shadow", first=3), _stack("Wears You Down", first=4), _vuln("Back to Back", first=6)]


@boss("The Sun, From Behind")
class TheSunFromBehind(LastOne):
    PHASE_LINES = ("It's shifted its weight. All across the plain the grass has started to smoke, and there's a white line running through it, toward you.",
                   "It's looked round. You've got your arm up over your eyes, and you can see the bones in it.")
    MECHS = [_row("Straight Down", school="fire", first=3), _spread("Sunstroke", dispel="magic", school="fire", first=2), _doom("Shadow Taken Off You", dispel="curse", school="shadow", first=4), _summon("The Grass Goes Up", "Grass Fire, Standing Up", phase=2), _blow("Lets It Slip a Little", first=6), _wild("No Shade at All")]
