"""
The Crown's mythic wing (tools/handbuilt_mythic_wings_18.py, tools/mythic_wings_data_18.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _blow, _doom, _spread, _stack, _summon, _vuln
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Gardener's Shadow")
class TheGardenersShadow(WingBoss):
    MECHS = [_row("Rakes the Bed", first=2), _doom("Marked for the Compost", first=3), _vuln("Pruned Right Back", first=5), _blow("Spade, Edge On", first=4)]


@boss("The Seed, Which Has Its Own Ideas")
class TheSeed(LastOne):
    PHASE_LINES = ("It goes up, and it goes down, and it goes sideways, all in about a second. There's a leaf in your hair. All round the room, things have started to come up in rows.", "It's touched the roof. It's had a look at it, and it's coming back.")
    MECHS = [_stack("Puts Down Roots", school="nature", first=2), _hold("Grows Round You", school="nature", first=4), _spread("Goes to Seed", dispel="disease", first=3), _row("Roots Coming Up in Rows", school="nature", first=6), _summon("Something Else Comes Up", "Weed With a Lawyer", phase=2), _wild("In Every Direction")]
