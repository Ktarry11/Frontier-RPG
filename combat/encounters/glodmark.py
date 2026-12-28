"""
Glodmark's fights (tools/glodmark_data.py, docs/glodmark_brief.md): the Linkworks (60), Inside the Chimney and the Cider Vault.
Step 3, so there's more going on at once. Several mechanics on normal; heroic keeps them, harder, and adds one.

  The Bellows                          In, a shell while it breathes in (break it before it's full), and Out, everybody braces; Creaks at the Seams, a row. Heroic: Sparks in It, spreads (dispel)
  The Hammer                           One, a warned blow; Two, a row; and In Between the Two, everybody braces. Heroic: Faster, builds every turn
  Groa, on Her Third Shift             Left Hand, a warned blow that leaves the tank open; I'll Just Finish This, a cast (interrupt it); More Hands Down Here, adds; below 40% she's nearly done, builds. Heroic: Puts You on the Line, holds somebody
  What's in the Crack                  Gets In at the Join, a doom (dispel); Turns Over, everybody braces; White Heat, stacks on the tank (dispel). Heroic: Goes Down Another Yard, a row
  Brynjulf, Master of the Works        Puts His Back Into It, a warned blow; True as a Die, a cast (interrupt it); Not a Mark on It, a shell that bursts (break it); below 65% he rings for the third shift, adds; below 30% he can hear it, everybody braces. Heroic: Nine Years' Work, stacks on the tank (stop the bleed)
  The Fire From the Mountain           Leans to the West, a row; Wants It Back, everybody braces; Hot Under Your Feet, a doom (dispel); below 50% builds every turn. Heroic all through
  The Smoke That Won't Go Up           Lies Down on You, slows the healer (dispel); Piles In Underneath, everybody braces. Heroic: Down Your Throat, a cast (interrupt it)
  The Barrel From the Good Year        Off Goes the Bung, a warned blow; Goes to Your Knees First, a row. Heroic: Gets Better With Age, builds every turn
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Bellows That Never Breathed Out")
class TheBellows(Patterned):
    KIT = (0.62, 0.94)
    MECHS = [M("absorb", "In", every=(9, 8), first=2, fill=(0.12, 0.24), turns=(4, 4), burst=(0.18, 0.40), school="nature"), M("soak", "And Out", every=(9, 8), first=6, turns=2, power=(0.58, 1.55), school="nature"), M("row", "Creaks at the Seams", every=(6, 5), first=3, turns=2, power=(0.40, 1.0), school="fire"),
             M("spread", "Sparks in It", heroic=True, every=(0, 5), first=4, power=(0, 0.11), dispel="magic", school="fire")]


@boss("The Hammer, With Nobody on the End of It")
class TheHammer(Patterned):
    KIT = (0.73, 0.94)
    MECHS = [M("blow", "One", at="tank", every=(6, 6), first=2, turns=2, power=(0.92, 2.0), spill=(0.2, 0.4)), M("row", "Two", every=(6, 6), first=4, turns=1, power=(0.42, 1.05)), M("soak", "In Between the Two", every=(6, 6), first=5, turns=2, power=(0.56, 1.5)),
             M("ramp", "Faster", heroic=True, per=(0, 3), cap=(0, 7))]


@boss("Groa, on Her Third Shift")
class Groa(Patterned):
    KIT = (0.54, 0.94)
    PHASES = (0.4,)
    PHASE_LINES = ("She wipes her face with her arm, and she looks at the tea. \"I'm nearly done,\" says Groa. \"I'll just *finish* this.\"",)
    MECHS = [M("vuln", "Left Hand", at="tank", every=(4, 3), first=2, per=(0.07, 0.12), cap=(3, 4), power=(0.7, 1.35), spill=(0.2, 0.4)), M("cast", "I'll Just Finish This", every=(7, 5), first=3, window=2, power=(0.34, 0.95), school="fire", punish=(3, 9)), M("summon", "More Hands Down Here", every=(9, 7), first=4, creature="Rivet, Still Hot", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)),
             M("ramp", "Nearly Done", phase=2, per=(3, 5), cap=(6, 6)), M("hold", "Puts You on the Line", heroic=True, every=(0, 7), first=4, count=(0, 1), turns=(0, 2), power=(0, 0.3))]


@boss("What's in the Crack")
class WhatsInTheCrack(Patterned):
    KIT = (0.54, 0.94)
    MECHS = [M("doom", "Gets In at the Join", every=(8, 7), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="fire"), M("soak", "Turns Over", every=(7, 6), first=4, turns=2, power=(0.58, 1.55), school="fire"), M("stack", "White Heat", at="tank", every=(3, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="magic", school="fire"),
             M("row", "Goes Down Another Yard", heroic=True, every=(0, 5), first=3, turns=2, power=(0, 1.05), school="fire")]


@boss("Brynjulf, Master of the Works")
class Brynjulf(Patterned):
    KIT = (0.62, 0.96)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("\"I've got work to *do*,\" says Brynjulf. He reaches up behind him without looking, and he pulls a chain. A long way down there's a whistle, and somebody shouts, \"Third shift!\"",
                   "He's hit something. It wasn't you. He stops, with his head on one side. It goes 'ting,' and it goes 'ting.' \"No,\" says Brynjulf. \"No, there's nothing *wrong* with it.\"")
    MECHS = [M("blow", "Puts His Back Into It", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4)), M("cast", "True as a Die", every=(6, 5), first=3, window=2, power=(0.34, 0.95), school="fire", punish=(3, 9)), M("absorb", "Not a Mark on It", every=(11, 9), first=5, fill=(0.12, 0.22), turns=(4, 4), burst=(0.18, 0.38), school="fire"),
             M("summon", "Rings for the Third Shift", phase=2, every=(8, 7), first=1, creature="Third-Shift Smith", count=(1, 2), hp=(0.05, 0.06), damage=(0.4, 0.5)), M("soak", "He Can Hear It", phase=3, every=(6, 5), first=1, turns=2, power=(0.62, 1.6), school="fire"), M("stack", "Nine Years' Work", heroic=True, at="tank", every=(0, 3), first=3, cap=(0, 4), lasts=(0, 8), power=(0, 0.14), dispel="bleed")]


@boss("The Fire They Took From the Mountain")
class TheFireTheyTook(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("The whole floor leans. All of the hammers and the tongs and the buckets have started to slide, very slowly, toward the west.",)
    MECHS = [M("row", "Leans to the West", every=(6, 5), first=2, turns=2, power=(0.42, 1.0), school="fire"), M("soak", "Wants It Back", every=(7, 6), first=5, turns=2, power=(0.60, 1.5), school="fire"), M("doom", "Hot Under Your Feet", every=(8, 7), first=3, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="fire"), M("ramp", "Older Than Hammers", phase=2, per=(3, 3), cap=(6, 6))]


@boss("The Smoke That Won't Go Up")
class TheSmokeThatWontGoUp(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("slow", "Lies Down on You", at="healer", every=(6, 6), first=2, power=(30, 45), turns=(3, 4), dispel="magic", school="shadow"), M("soak", "Piles In Underneath", every=(7, 6), first=4, turns=2, power=(0.58, 1.5), school="shadow"), M("cast", "Down Your Throat", heroic=True, every=(0, 5), first=3, window=2, power=(0, 0.9), school="shadow", punish=(0, 9))]


@boss("The Barrel From the Good Year")
class TheBarrelFromTheGoodYear(Patterned):
    KIT = (0.88, 0.98)
    MECHS = [M("blow", "Off Goes the Bung", at="tank", every=(5, 5), first=2, turns=2, power=(0.95, 2.0), spill=(0.2, 0.4), school="nature"), M("row", "Goes to Your Knees First", every=(6, 5), first=4, turns=2, power=(0.42, 1.0), school="nature"), M("ramp", "Gets Better With Age", heroic=True, per=(0, 3), cap=(0, 7))]
