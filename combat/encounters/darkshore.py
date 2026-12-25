"""
Darkshore's bosses: the Lamplit House (16-18), Cliffspring Falls (16) and Blackwood Den (17) (docs/darkshore_brief.md, 25 Dec 2026). Under level 20, so each has one thing to deal with on normal, and the
dungeon's last boss has a small twist near the end. Heroic keeps them, harder, and adds two.

  Housekeeper Ysille       Bangs the Shutters, a row (brace). Heroic: Shows You the Door takes a next turn (be braced); Dirty Boots, stacks on the back row (dispel the magic)
  The Evening Choir        Still Holding the Note, a cast (interrupt it). Heroic: Everybody Joins In, all brace; Lost Your Voice, slows the healer (dispel the curse)
  Watch-Captain Theladris  Nobody Goes Down, a blow for the tank (defend). Heroic: Held at the Door: somebody's held (burst them free); Wears You Down, stacks on the tank (cover them)
  The Held Breath          Breathes In, all brace; below 40% the lamp-mist comes in to help it (kill it). Heroic: Can't Get Your Breath, a healing absorb (heal them free); Four Hundred Voices, a doom (dispel the magic)
  Star-Reader Velanor      (heroic only) The Same Night Again, a cast (interrupt it); Written in the Stars, a doom (dispel the magic); Corrects His Sums, spells come back (hold them)
  Lady Vesthra             Lets the Water Go, a row (brace). Heroic: Pulls You Under the Weir: somebody's held (burst them free)
  Den-Mother Urshka        Stands Right Up, a blow for the tank (defend). Heroic: Go to Bed: somebody's held (burst them free)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Housekeeper Ysille")
class Ysille(Patterned):
    KIT = (1.0, 1.0)
    MECHS = [M("row", "Bangs the Shutters", every=(6, 5), first=3, turns=2, power=(0.4, 1.1), school="physical"),
             M("steal", "Shows You the Door", heroic=True, every=(0, 7), first=5, turns=2),
             M("stack", "Dirty Boots", heroic=True, at="back", every=(0, 4), first=2, cap=(0, 3), lasts=(8, 8), power=(0, 0.15), dispel="magic", school="shadow", answer="dispel it (magic)")]


@boss("The Evening Choir")
class EveningChoir(Patterned):
    KIT = (0.95, 1.0)
    MECHS = [M("cast", "Still Holding the Note", every=(6, 5), first=2, window=2, power=(0.28, 0.85), school="shadow", punish=(2, 9)),
             M("soak", "Everybody Joins In", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 1.7), school="shadow"),
             M("slow", "Lost Your Voice", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 50), turns=(0, 4), dispel="curse", school="shadow")]


@boss("Watch-Captain Theladris")
class Theladris(Patterned):
    KIT = (0.95, 1.0)
    MECHS = [M("blow", "Nobody Goes Down", at="tank", every=(6, 5), first=3, turns=2, power=(0.9, 2.1), spill=(0.1, 0.4)),
             M("remove", "Held at the Door", heroic=True, every=(0, 7), first=5, turns=(3, 3), free=(0.0, 0.09), dot=(0.0, 0.4), school="physical"),
             M("vuln", "Wears You Down", heroic=True, every=(0, 3), first=2, per=(0, 0.1), cap=(0, 4), power=(0, 1.1), spill=(0, 0.35), punish=(0, 9))]


@boss("The Held Breath")
class HeldBreath(Patterned):
    KIT = (0.9, 0.95)
    PHASES = (0.4,)
    PHASE_LINES = ("It's shaking. All down the hall the lamps go blue, and they come off their brackets, and they come to see what's the matter.",)
    MECHS = [M("soak", "Breathes In", every=(6, 5), first=3, turns=2, power=(0.7, 1.7), school="frost"),
             M("summon", "Comes Off the Brackets", phase=2, every=(9, 7), first=1, creature="Lamp-Mist", count=(1, 1), hp=(0.06, 0.06), damage=(0.35, 0.5)),
             M("absorb", "Can't Get Your Breath", heroic=True, every=(0, 6), first=4, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.45), school="frost"),
             M("doom", "Four Hundred Voices", heroic=True, every=(0, 7), first=2, turns=(3, 3), power=(0, 1.0), spill=(0, 0.5), dispel="magic", school="frost")]


@boss("Star-Reader Velanor")
class Velanor(Patterned):
    KIT = (0.9, 0.9)
    MECHS = [M("cast", "The Same Night Again", every=(6, 5), first=2, window=2, power=(0.3, 0.85), school="arcane", punish=(3, 9)),
             M("doom", "Written in the Stars", every=(7, 6), first=4, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane"),
             M("reflect", "Corrects His Sums", every=(8, 7), first=5, turns=2, power=(0.2, 0.4))]


@boss("Lady Vesthra of the Weir")
class Vesthra(Patterned):
    KIT = (1.0, 1.0)
    MECHS = [M("row", "Lets the Water Go", every=(6, 5), first=3, turns=2, power=(0.4, 1.1), school="frost"),
             M("remove", "Pulls You Under the Weir", heroic=True, every=(0, 7), first=5, turns=(3, 3), free=(0.0, 0.09), dot=(0.0, 0.42), school="frost")]


@boss("Den-Mother Urshka")
class Urshka(Patterned):
    KIT = (1.0, 1.0)
    MECHS = [M("blow", "Stands Right Up", at="tank", every=(6, 5), first=3, turns=2, power=(0.9, 2.1), spill=(0.1, 0.4)),
             M("remove", "Go to Bed", heroic=True, every=(0, 7), first=4, turns=(3, 3), free=(0.0, 0.09), dot=(0.0, 0.4), school="physical")]
