"""
The twelfth mythic wings' bosses (tools/handbuilt_mythic_wings_12.py, tools/mythic_wings_data_12.py; docs/mythic_design.md). As the others (combat/encounters/mythic_wings.py):
only ever met on a mythic run, four mechanics on a wing's first and three phases on its last, and no two in a wing ask for the same pair.
"""
from combat.encounters import boss
from combat.encounters.caverns_deeps import _again, _drain, _hold, _row, _wild
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _summon, _vuln, _wall
from combat.encounters.mythic_wings import LastOne, WingBoss


# ================================================================ THE OLDEST STREET
@boss("Overseer Szalith, Who Found the Street")
class OverseerSzalith(WingBoss):
    MECHS = [_steal("Down the Shaft With You", first=6), _row("Whole Scaffold Goes", first=4), _vuln("Barbed in the Shoulder"), _slow("Silt Up to the Knee", dispel="magic", school="frost", first=2)]


@boss("The Sentinel Nobody Chained")
class TheSentinelNobodyChained(LastOne):
    PHASE_LINES = ("The lamp's gone out in the window. Somebody's drawn the curtain across.", "There are lamps coming on, one after another, all the way down the street. It's turned its back to the door, and it's got both hands on the sword.")
    MECHS = [_blow("Sword Comes Down Flat"), _reflect("Every Tile in the Street", first=6), _hold("Not This Door", school="physical", first=3), _summon("Footsteps in the Silt", "Silt That Remembers Feet", phase=2), _wild("They Aren't Home Yet")]


# ================================================================ THE GRAND SALOON
@boss("Mister Aldous Hale, Purser")
class MisterAldousHale(WingBoss):
    MECHS = [_hold("Kindly Take Your Seats", school="physical", first=3), _slow("Everything's Quite All Right", dispel="magic", school="arcane", first=2), _wall("Shuts the Gate Again", first=6), _blow("Forty Keys at Once")]


@boss("Everyone From Below")
class EveryoneFromBelow(LastOne):
    PHASE_LINES = ("He's dropped the key. He's looked down at it, and he's looked at the gate, and he's kicked it under the carpet.", "Somebody at the back's started to sing. It's going round the room, and they've all got hold of each other.")
    MECHS = [_soak("Whole Deck Lurches", school="physical"), _stack("More of Them Pushing", school="physical", dispel="magic", first=2), _remove("Pulled Into the Crowd", school="physical", first=4), _summon("Come On, It's Open", "Stoker Who Got as Far as the Gate", phase=2), _wild("The Band's Stopped")]


# ================================================================ THE HOUSE OF THE NINE
@boss("Usher Meloue, Who Took Them Their Supper")
class UsherMeloue(WingBoss):
    MECHS = [_doom("Eat Up While It's Hot", school="shadow", dispel="magic", first=4), _steal("Locked In With Them", first=6), _drain("Keeps a Little of Your Light", first=5), _blow("Brings the Tray Round")]


@boss("The Ninth Lamp, Still Gold")
class TheNinthLamp(LastOne):
    PHASE_LINES = ("She's stopped, and she's put her ear to the door at the end. She says, 'One of them's still awake.'", "It's got up on its toes. There's gold coming through the bricks, and there are people out in the street, and they've all turned round.")
    MECHS = [_cast("Every Lamp They Ever Lit", school="holy", first=5), _spread("Paint on Your Hands", school="holy", dispel="magic", first=2), _absorb("Eight Lights Round One", school="holy", first=6), _summon("Something at the Window", "Lamp That Leans on the Glass", phase=2), _wild("It Won't Go Out")]


# ================================================================ THE GIFT HOUSE
@boss("Novice Aelyra, Who Learned Its Name")
class NoviceAelyra(WingBoss):
    MECHS = [_cast("Rings for It to Come", school="arcane", first=5), _spread("Spilled Moonlight", school="frost", dispel="magic", first=2), _absorb("Lamps Drawn In Close", school="holy", first=6), _remove("Come and See It", school="arcane", first=4)]


@boss("The Moon in the Water, as It Was")
class TheMoonInTheWater(LastOne):
    PHASE_LINES = ("She's dropped the bell. It's rung once on the marble, and something under the floor's sat up.", "It's seen the chains. It's looked down through the floor, and it's seen what's on the end of them, and it knows who it is.")
    MECHS = [_reflect("Looks Right Back at You", first=5), _steal("Off to Fetch Something", first=6), _soak("Jumps Up to See", school="frost"), _summon("Everyone Who Ever Came", "Somebody Who's Brought Flowers", phase=2), _wild("Don't Go Home")]


# ================================================================ THE ORANGERY
@boss("Mistress Oriane, With All the Keys")
class MistressOriane(WingBoss):
    MECHS = [_absorb("Behind the Hung Sheets", school="nature", first=6), _steal("Shut in the Linen Cupboard", first=5), _row("Whole Trolley Goes Over", first=4), _vuln("Keys Across the Knuckles")]


@boss("Lord Ilmaren, Who Gave the Party")
class LordIlmaren(LastOne):
    PHASE_LINES = ("There's a bell ringing, back in the glasshouse. She's shut her eyes for a second. Then she's turned round, and she's put her back against the door.", "The band's struck up, a long way off, and it's his. He's got to his feet, and he's holding out his hand.")
    MECHS = [_spread("Nine-Day Fever", school="nature", dispel="disease", first=2), _drain("Leans His Whole Weight on You", first=5), _doom("Shakes You by the Hand", school="nature", dispel="disease", first=4), _summon("Do Come Through, Everyone", "Gentleman Who's Quite All Right", phase=2), _wild("One More Before You Go")]


# ================================================================ THE SHUT GALLERY
@boss("Waxer Tzik, Who Seals the Cracks")
class WaxerTzik(WingBoss):
    MECHS = [_remove("Waxed to the Wall", school="fire", first=4), _spread("Drips Down Your Neck", school="fire", dispel="magic", first=2), _absorb("Coat After Coat", school="fire", first=6), _blow("Ladle, Full Swing")]


@boss("The Scream")
class TheScream(LastOne):
    PHASE_LINES = ("It's put the ladle down. There's a crack, and it isn't filling it. It's leaning in to listen.", "The whole hive's gone quiet above you. Then, a long way up, somebody very old's started doing it too.")
    MECHS = [_cast("All of Them, All at Once", school="nature", first=5), _slow("Can't Hear Yourself Think", dispel="magic", school="nature", first=2), _row("Goes Down the Whole Gallery", first=4), _summon("Bits of It Get Out", "Splinter of the Old Noise", phase=2), _wild("Higher")]


# ================================================================ THE WHITE PASTURE
@boss("Old Hashka, Who Followed the Herd")
class OldHashka(WingBoss):
    MECHS = [_steal("Roped and Led Off", first=5), _row("Turns the Bulls Loose", first=4), _vuln("Hoof to the Ribs"), _spread("Sparks Off the Fire", school="fire", dispel="magic", first=2)]


@boss("The First Mother of the Herd")
class TheFirstMotherOfTheHerd(LastOne):
    PHASE_LINES = ("He's got off the ground, and he's whistling. There's a good deal of heavy breathing out there, all round the edge of the firelight.", "The grass has gone green under her feet, and it isn't a good green. She's calling, and something underneath is calling back, just a little bit after.")
    MECHS = [_wall("Stands Over Them", first=6), _soak("Whole Herd's Moving"), _cast("Lows in the Dark", school="frost", first=5), _summon("They've Come to Her", "Grey Bull of the Outer Herd", phase=2), _wild("It's Doing Her Voice")]


# ================================================================ THE SLIPWAY
@boss("Coxswain Joss Tull")
class CoxswainJossTull(WingBoss):
    MECHS = [_row("Runs Her Straight Down the Slip", first=4), _hold("Hand Under the Keel", school="physical", first=3), _absorb("Turns the Boat Over on Himself", school="physical", first=6), _stack("Pull, and Pull, and Pull", school="physical", dispel="magic", first=2)]


@boss("The Ninth Wave")
class TheNinthWave(LastOne):
    PHASE_LINES = ("There's a bell going up in the boathouse, and there are boots on the hill. He's looked round, and he's said, 'Not yet, lads. Give us a minute.'", "It's moved. It's only an inch. There's a crack running up it, and it's white, and you can hear it now.")
    MECHS = [_soak("A Bit of It Comes Down", school="frost"), _steal("Dragged Out Past the Bar", first=6), _slow("Everything Goes Green", dispel="magic", school="frost", first=2), _summon("Spray Off the Lip", "Foam Off the Top", phase=2), _wild("Coming Down")]
