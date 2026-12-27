"""
The Vat House's mythic wing (tools/handbuilt_mythic_wings_16.py, tools/mythic_wings_data_16.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _row, _wild
from combat.encounters.moonglade_deeps import _blow, _remove, _slow, _soak, _spread, _stack, _summon
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Fuller, Who Gets Everything Clean")
class TheFuller(WingBoss):
    MECHS = [_blow("Both Mallets", first=3), _stack("Scrubbed Raw", school="physical", first=2), _row("Down the Whole Trough", first=4), _slow("Soap in Your Eyes", school="nature", first=5)]


@boss("Plain Linen")
class PlainLinen(LastOne):
    PHASE_LINES = ("All the strips on the grass lift up at one end, one after another, as if somebody'd called their names.", "It's wrapped itself round twice. You can't see where the green stops. You look down, and your hands have gone very pale.")
    MECHS = [_remove("Wrapped Up", first=3), _spread("Color Coming Out of You", dispel="magic", school="holy", first=4), _soak("Comes Down Over Everybody", school="holy", first=6), _summon("Another Pair of Hands", "Fuller's Hand", phase=2), _wild("Not a Mark on It")]
