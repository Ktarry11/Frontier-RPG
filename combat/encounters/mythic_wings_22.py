"""
The Warmworks' mythic wing (tools/handbuilt_mythic_wings_22.py, tools/mythic_wings_data_22.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _blow, _doom, _spread, _stack, _summon, _vuln
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Flake That Didn't Land")
class TheFlakeThatDidntLand(WingBoss):
    MECHS = [_spread("Settles on You", dispel="magic", school="fire", first=2), _row("All Six Arms", school="fire", first=3), _stack("Cuts Very Fine", first=4), _vuln("Holds You Up to the Light", first=6)]


@boss("The Quiet Before the Knock")
class TheQuietBeforeTheKnock(LastOne):
    PHASE_LINES = ("You can't hear your own feet. You say something, and you see somebody's head turn, and there's no sound to it at all.",
                   "It's leaned right down over you. You know that there's a number, and you know that it's your turn to say it, and you can't think what it was.")
    MECHS = [_blow("Presses Down", first=2), _hold("Stopped Where You Stood", school="frost", first=3), _doom("Never Came", dispel="curse", school="frost", first=4), _summon("It's Got In Behind You", "White, Coming Over the Roof", phase=2), _row("From the North", school="frost", first=5), _wild("Four Hundred and Thirty")]
