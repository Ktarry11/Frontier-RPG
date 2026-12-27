"""
The Long Evening's mythic wing (tools/handbuilt_mythic_wings_23.py, tools/mythic_wings_data_23.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _blow, _doom, _slow, _soak, _spread, _summon
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Week Nobody Went Out")
class TheWeekNobodyWentOut(WingBoss):
    MECHS = [_spread("Wet to the Skin", dispel="magic", school="nature", first=2), _hold("Stuck Indoors", school="nature", first=3), _soak("Gutter Goes", school="nature", first=4), _slow("Bored to Tears", dispel="magic", school="nature", first=6)]


@boss("The Two Hundred and Six")
class TheTwoHundredAndSix(LastOne):
    PHASE_LINES = ("It turns round, and it's a different one. It's somebody's wedding, and it's somebody's funeral, and there's a man calling a dog in. They're all looking at you.",
                   "There isn't any floor, and there isn't any roof. It's only sky, and it's every color, and right down at the bottom there's a thin black line, coming up.")
    MECHS = [_blow("Low Sun, Full in the Face", first=2), _row("From One Side to the Other", school="fire", first=3), _doom("Last of the Light", dispel="magic", school="arcane", first=4), _summon("Another Lid Comes Off", "Evening With the Lid Off", phase=2), _hold("You Did Look", school="fire", first=5), _wild("Before It Gets Dark")]
