"""
The Round Road's mythic wing (tools/handbuilt_mythic_wings_15.py, tools/mythic_wings_data_15.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py): only ever met on a
mythic run, four mechanics on the first and three phases on the last.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _hold, _row, _wild
from combat.encounters.moonglade_deeps import _blow, _cast, _soak, _stack, _steal, _summon
from combat.encounters.mythic_wings import LastOne, WingBoss


@boss("The Man Who Turned Round")
class TheManWhoTurnedRound(WingBoss):
    MECHS = [_steal("Is It You?", first=3), _cast("Says He's Sorry, Very Loudly", first=2), _hold("Won't Let You Past", school="physical", first=5), _blow("Then Why Did You Come This Way", first=6)]


@boss("The Road, Coming the Other Way")
class TheRoadItself(LastOne):
    PHASE_LINES = ("It's found its feet. There are about nine thousand of them, and they've all started off at once.", "All the lanterns have gone out, one after another, from the bottom of the hill to the top. You can still hear it coming.")
    MECHS = [_row("Goes Straight Over You", first=3), _stack("Blisters", school="physical", first=2), _soak("The Whole Hill Comes Down With It", school="nature", first=6), _summon("Somebody It Picked Up on the Way", "Walker, Heading Home", phase=2), _wild("Nearly Where It Started")]
