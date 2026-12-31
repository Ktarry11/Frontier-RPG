"""
Full Fathom Five's mythic wing (tools/handbuilt_mythic_wings_17.py, tools/mythic_wings_data_17.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _cast, _doom, _remove, _soak, _spread, _steal, _summon
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Whirl, Let Go")
class TheWhirl(WingBoss):
    MECHS = [_remove("Down the Middle of It", school="frost", first=3), _row("Everybody Goes Round", school="frost", first=2), _steal("Which Way's Up", first=5), _soak("Lets Go of All of It", school="frost", first=6)]


@boss("Something Rich and Strange")
class SomethingRichAndStrange(LastOne):
    PHASE_LINES = ("It changes. It was green, and now it's rose, and there are a great many hands in it, and every one of them's waving.", "There's a bell. It's coming from inside it, and it's very slow, and you find that you've been counting.")
    MECHS = [_doom("Those Are Pearls", dispel="magic", school="arcane", first=2), _spread("Turning to Coral", dispel="disease", school="nature", first=3), _cast("Rings the Knell", school="arcane", first=5), _hold("Made of Your Bones", school="nature", first=4), _summon("More of the Crew", "Rib That's Coral Now", phase=2), _wild("Every Hour, on the Hour")]
