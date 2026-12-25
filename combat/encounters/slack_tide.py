"""
The Slack Tide's fights (tools/slack_tide_data.py, docs/slack_tide_brief.md): the Office of Tomorrow's Weather (44-46), the Last of the Tide (44) in the Puddle and Perfectly Calm (46) in the
Still Middle. As the Low Sky's: several mechanics on normal, and heroic keeps them, harder, and adds one.

  Scattered Showers     Heavy Rain, a row (brace); Soaked Through, stacks on the back row (dispel the magic); Over There Now, one more drizzle (kill it). Heroic: Sets In, a healing absorb
  The Cold Front        Moves In, a warned blow on the tank (brace); Chilled, slows the healer (dispel the magic); Wind Chill, all brace. Heroic: Doesn't Take His Coat Off, he answers every blow (stop)
  The Man Who Said      It Won't Rain, a cast (interrupt it); I'm Never Wrong, a doom (curse); Taps the Map, takes a next turn (be braced). Heroic: As I Said, spells come back (hold them)
  Director Fayre        Isn't It Lovely, a cast (interrupt it); Sunstroke, stacks on the back row (dispel the magic); Holds Your Hands, somebody's held (burst them free); below 45% more sunbeams (kill them) and it's
                        getting hotter. Heroic: Nobody's Unhappy Here, a healing absorb
  Red Sky (heroic)      All the Way Across, all brace; Caught the Sun, stacks on the tank (cover them); Take Warning, a doom (dispel the magic)
  The Last of the Tide  Rolls In, a row (brace); Hangs On to You, holds somebody (burst them free). Heroic: Lost in It, slows the healer (dispel the magic)
  Perfectly Calm        Breathes Out, all brace; Have a Seat, holds somebody (burst them free); below 40% it isn't calm: the wind comes in (kill it). Heroic: Don't Fuss, a doom (curse)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Scattered Showers")
class ScatteredShowers(Patterned):
    KIT = (0.72, 0.66)                      # cold goes through a tank's armour
    MECHS = [M("row", "Heavy Rain", every=(5, 5), first=3, turns=2, power=(0.45, 0.95), school="frost"),
             M("stack", "Soaked Through", at="back", every=(4, 3), first=2, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.14), dispel="magic", school="frost", answer="dispel it (magic)"),
             M("summon", "Over There Now", every=(9, 8), first=5, creature="Bit of Drizzle", count=(1, 1), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("absorb", "Sets In for the Weekend", heroic=True, every=(0, 6), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.4), school="frost")]


@boss("The Cold Front")
class ColdFront(Patterned):
    MECHS = [M("blow", "Moves In", at="tank", every=(5, 4), first=3, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("slow", "Chilled to the Bone", at="healer", every=(6, 5), first=2, power=(35, 50), turns=(3, 4), dispel="magic", school="frost"),
             M("soak", "Wind Chill", every=(7, 6), first=5, turns=2, power=(0.8, 1.8), school="frost"),
             M("wall", "Still Got His Coat On", heroic=True, every=(0, 6), first=4, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The Man Who Said It Wouldn't Rain")
class WouldntRain(Patterned):
    KIT = (0.7, 0.82)
    MECHS = [M("cast", "It Won't Rain", every=(6, 5), first=2, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("doom", "I'm Never Wrong", every=(7, 6), first=4, turns=(3, 3), power=(0.45, 1.0), spill=(0.2, 0.5), dispel="curse", school="shadow"),
             M("steal", "Look at the Map", every=(8, 6), first=6, turns=(1, 2), punish=(3, 8)),
             M("reflect", "As I Said", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 0.4))]


@boss("Director Fayre, Who Only Does Fine")
class DirectorFayre(Patterned):
    KIT = (0.6, 0.65)
    PHASES = (0.45,)
    PHASE_LINES = ("\"It's going to be lovely,\" she says, and she's holding the pen in both hands. \"It's going to be lovely every day.\"",)
    MECHS = [M("cast", "Isn't It Lovely", every=(6, 4), first=2, window=2, power=(0.32, 0.85), school="holy", punish=(3, 9)),
             M("stack", "Sunstroke", at="back", every=(5, 4), first=3, cap=(3, 3), lasts=(8, 8), power=(0.08, 0.17), dispel="magic", school="fire", answer="dispel it (magic)"),
             M("remove", "Holds Both Your Hands", every=(8, 6), first=5, turns=(3, 3), free=(0.06, 0.09), dot=(0.16, 0.36), school="holy"),
             M("summon", "More Sunshine", phase=2, every=(8, 6), first=1, creature="Sunbeam, On Duty", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("ramp", "Hotter Tomorrow", phase=2, per=(3, 5), cap=(4, 5)),
             M("absorb", "Nobody's Unhappy Here", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="holy")]


@boss("Red Sky in the Morning")
class RedSky(Patterned):
    KIT = (0.76, 0.76)
    MECHS = [M("soak", "Right Across the Sky", every=(6, 5), first=2, turns=2, power=(1.1, 1.7), school="fire"),
             M("vuln", "Caught the Sun", every=(3, 2), first=3, per=(0.05, 0.11), cap=(4, 4), power=(0.6, 1.2), spill=(0.2, 0.45), punish=(5, 10)),
             M("doom", "Take Warning", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="fire")]


@boss("The Last Bit of the Tide")
class LastOfTheTide(Patterned):
    KIT = (0.8, 0.85)
    MECHS = [M("row", "Rolls In", every=(5, 4), first=2, turns=2, power=(0.45, 1.2), school="frost"),
             M("remove", "Won't Let Go of You", every=(7, 6), first=4, turns=(3, 3), free=(0.07, 0.09), dot=(0.2, 0.45), school="frost"),
             M("slow", "Lost in the Fog", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 50), turns=(0, 4), dispel="magic", school="frost")]


@boss("Perfectly Calm")
class PerfectlyCalm(Patterned):
    KIT = (0.76, 0.8)
    PHASES = (0.4,)
    PHASE_LINES = ("She puts her cup down. \"You've let the draft in,\" she says.",)
    MECHS = [M("soak", "Lets Her Breath Go", every=(6, 5), first=3, turns=2, power=(0.8, 1.8), school="nature"),
             M("remove", "Do Have a Seat", every=(7, 6), first=4, turns=(3, 3), free=(0.07, 0.09), dot=(0.2, 0.45), school="nature"),
             M("summon", "Lets the Wind In", phase=2, every=(8, 7), first=1, creature="Outer Wind", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("doom", "Don't Fuss", heroic=True, every=(0, 6), first=5, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="curse", school="shadow")]
