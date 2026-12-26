"""
The thirteenth mythic wings' bosses (tools/handbuilt_mythic_wings_13.py, tools/mythic_wings_data_13.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE CLAY PIT
@boss("The Digger, Who Wasn't Called In")
class TheDigger(WingBoss):
    MECHS = [_blow("Flat of the Spade"), _steal("Up in the Barrow With You", first=6), _row("Whole Bank Comes Down", first=4), _wall("Digs Itself In", first=6)]


@boss("The Rest of the Clay")
class TheRestOfTheClay(LastOne):
    PHASE_LINES = ("It's stopped, with the spade up. It thought that it heard somebody shout. It was only you.", "It's got a face. It's got it nearly right. It's somebody that you know.")
    MECHS = [_reflect("Has a Go at Being You", first=5), _absorb("Folds Over on Itself", school="nature", first=6), _stack("Drying on Your Skin", school="nature", dispel="magic", first=2), _summon("Tries Again, Smaller", "Lump With One Good Arm", phase=2), _wild("Finish Me")]


# ================================================================ THE MUSEUM
@boss("Curator Yazreth, Do Not Touch")
class CuratorYazreth(WingBoss):
    MECHS = [_hold("Pinned to a Board", school="physical", first=3), _doom("Card With Your Dates On", school="shadow", dispel="curse", first=2), _absorb("Steps Behind the Glass", school="arcane", first=6), _cast("Every Case at Once", school="shadow", first=5)]


@boss("The Last Soldier, Under Glass")
class TheLastSoldier(LastOne):
    PHASE_LINES = ("There's a bell going, and the guard's awake. He's put himself between you and the round room, and he's whispered, 'Be careful of the green one.'", "He's looked down. He's standing on carpet. He's looked at his sword, and he's looked at you, and he's lifted it up again anyway.")
    MECHS = [_vuln("Under the Guard, Like They Taught Him"), _wall("Holds the Wall", first=6), _row("Clears the Ladder", first=4), _summon("They're Over the Top", "Infernal Off a Plinth", phase=2), _wild("One More Hour")]


# ================================================================ THE RIVER GATE
@boss("Warden Grekka, Both Hands on the Wheel")
class WardenGrekka(WingBoss):
    MECHS = [_blow("Crank Slips Its Pin"), _slow("Up You Go, Don't Look Back", dispel="magic", school="frost", first=2), _steal("Pushed Up the Steps", first=6), _wall("Whole Weight on the Spokes", first=6)]


@boss("The River, Leaning on the Door")
class TheRiver(LastOne):
    PHASE_LINES = ("There's somebody on the steps. She's turned her head, and she's said, 'Five hundred and ninety-eight.' It's the porter.", "There's a brick gone. It's a small one, and it was the one that mattered.")
    MECHS = [_row("In Through the Gap", first=4), _soak("Gate Gives an Inch", school="frost"), _spread("Cold to the Bone", school="frost", dispel="magic", first=2), _summon("Runs In Under the Door", "Red Water, Running", phase=2), _wild("One More Brick")]


# ================================================================ THE FOUNDERS' TABLE
@boss("Paymaster Orsine Kelt")
class PaymasterOrsineKelt(WingBoss):
    MECHS = [_steal("Sold to the Next Cart", first=6), _stack("Interest on the Debt", school="physical", dispel="magic", first=2), _row("Tips the Strongbox", first=4), _reflect("Silver Tray Held Up", first=6)]


@boss("Old Bramwold, Who Laid the Table")
class OldBramwold(LastOne):
    PHASE_LINES = ("There's a sound like a mountain clearing its throat. Everybody's stopped with their hands full.", "He's got up. He'd been sitting down. He's taken his apron off, and he's folded it, and he's put it over the back of the chair.")
    MECHS = [_hold("Your Place Is Here", school="physical", first=3), _blow("Fist Down on the Table"), _cast("Every Candle in the Hall", school="fire", first=5), _summon("More of Them at the Door", "Bailiff With an Inventory", phase=2), _wild("Who's Had the Spoons?")]


# ================================================================ THE HARBOR BOOK
@boss("Scribe Vezhari, Who Can Read Some of It")
class ScribeVezhari(WingBoss):
    MECHS = [_doom("Reads Yours Out", school="arcane", dispel="magic", first=2), _spread("Wet Ink", school="shadow", dispel="magic", first=4), _steal("Sent to Fetch the Ladder", first=6), _cast("Whole Wall Lights Up", school="arcane", first=5)]


@boss("The Harbormaster")
class TheHarbormaster(LastOne):
    PHASE_LINES = ("She's found her place again. She's put her finger on it, and she's gone very pale for a naga, and she's turned round so that you can't see it.", "The light's stopped going round. It's found a place on the wall, and it's a blank one, and it's waiting for you to say who you are.")
    MECHS = [_row("Boom Comes Round", first=4), _soak("Tide's on the Turn", school="frost"), _absorb("Light at Full Height", school="holy", first=6), _summon("Something Out There Answers", "Name That Came Loose", phase=2), _wild("Tide Won't Wait")]
