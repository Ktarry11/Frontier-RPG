"""
The Low Sky's fights (tools/low_sky_data.py, docs/low_sky_brief.md): the Cabinet of Stars (47-50), the Flue's corker (46) and Auntie (48). As Dustwallow's: several mechanics on normal,
and heroic keeps them, harder, and adds one.

  The Night Porter        Boots You Out, a warned blow (brace); Lamp in Your Face slows the healer (dispel the magic); Rings the Bell, more porters (kill them). Heroic: No Admittance, he answers every blow (stop)
  Miss Pinn               Pinned, holds somebody (burst them free); Your Number, a doom (dispel the magic); Mind the Glass, a cast (interrupt). Heroic: Filed Under You, spells come back (hold them)
  The Jar                 Fumes, stacks on the back row (cure the poison); Spills, a row (brace); below 40% it's fizzing over, faster every turn. Heroic: Lid On, a healing absorb
  Wouldn't Keep Still     Batters the Glass, all brace; Wing-Dust, jumps (dispel the magic); below 40% pulls the pin out, a race. Heroic: Straight Through You, takes a next turn
  The Astronomer Royal    One, Two, Three, a cast (interrupt); You Don't Count, a doom (curse); Fixed Point, a warned blow on the tank (brace); below 45% he starts again: assistants (kill them) and faster. Heroic: Royal
                          Correction, a healing absorb
  The First Star (heroic) Very Bright, all brace; Afterimage, stacks on the back row (dispel the magic); The Light Goes Out, a doom (dispel the magic)
  Whoever Put the Cork In Bung, a warned blow (brace); Shuts the Door, slows the healer (curse). Heroic: Hammers, a cast
  Auntie                  Round and Round, holds somebody (burst them free); Sticky, stacks (dispel the magic); below 40% the little ones come to help (kill them)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("The Night Porter")
class NightPorter(Patterned):
    MECHS = [M("blow", "Boots You Out", at="tank", every=(5, 4), first=3, turns=2, power=(1.0, 2.2), spill=(0.25, 0.45)),
             M("slow", "Lamp in Your Face", at="healer", every=(6, 4), first=2, power=(35, 50), turns=(3, 4), dispel="magic", school="holy"),
             M("summon", "Rings the Bell", every=(9, 8), first=5, creature="Under-Porter", count=(1, 2), hp=(0.05, 0.05), damage=(0.4, 0.55)),
             M("wall", "No Admittance", heroic=True, every=(0, 6), first=4, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("Miss Pinn, Who Does the Labels")
class MissPinn(Patterned):
    KIT = (0.7, 0.82)                       # magic goes through a tank's armour
    MECHS = [M("remove", "Pinned", every=(8, 7), first=3, turns=(3, 3), free=(0.06, 0.08), dot=(0.2, 0.42), school="arcane"),
             M("doom", "Your Number", every=(7, 6), first=5, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="magic", school="arcane"),
             M("cast", "Mind the Glass", every=(6, 5), first=2, window=2, power=(0.32, 0.8), school="arcane", punish=(3, 8)),
             M("reflect", "Filed Under You", heroic=True, every=(0, 6), first=4, turns=2, power=(0, 0.4))]


@boss("The Jar That Was Left Open")
class OpenJar(Patterned):
    KIT = (0.72, 0.78)
    PHASES = (0.4,)
    PHASE_LINES = ("It's fizzing, and it's coming over the top.",)
    MECHS = [M("stack", "Almonds", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.17), dispel="poison", school="nature", answer="cure it (poison)"),
             M("row", "Spills", every=(5, 4), first=3, turns=2, power=(0.55, 1.3), school="nature"),
             M("ramp", "Fizzing Over", phase=2, per=(5, 8), cap=(5, 6)),
             M("absorb", "Lid On", heroic=True, every=(0, 6), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.55), school="nature")]


@boss("The One That Wouldn't Keep Still")
class WouldntKeepStill(Patterned):
    PHASES = (0.4,)
    PHASE_LINES = ("He gets hold of the pin, and he pulls it out, and he hits you with it.",)
    MECHS = [M("soak", "Batters the Glass", every=(6, 5), first=3, turns=2, power=(0.8, 1.9), school="physical"),
             M("spread", "Wing Dust", every=(5, 4), first=2, power=(0.2, 0.4), dispel="magic", school="arcane"),
             M("vuln", "Pin It Pulled Out", phase=2, every=(3, 2), first=1, per=(0.05, 0.1), cap=(4, 5), power=(0.6, 1.2), spill=(0.0, 0.3), punish=(5, 10)),
             M("steal", "Straight Through You", heroic=True, every=(0, 6), first=4, turns=(0, 2), punish=(0, 8))]


@boss("The Astronomer Royal, Still Counting")
class AstronomerRoyal(Patterned):
    KIT = (0.72, 0.84)
    PHASES = (0.45,)
    PHASE_LINES = ("\"I've lost it,\" he says. \"You've made me lose it. One,\" he says. \"Two.\"",)
    MECHS = [M("cast", "One, Two, Three", every=(5, 4), first=2, window=2, power=(0.45, 0.95), school="arcane", punish=(4, 10)),
             M("doom", "You Don't Count", every=(7, 6), first=4, turns=(3, 3), power=(0.5, 1.0), spill=(0.25, 0.5), dispel="curse", school="shadow"),
             M("blow", "Fixed Point", at="tank", every=(6, 5), first=3, turns=2, power=(0.9, 2.1), spill=(0.25, 0.45)),
             M("summon", "Help Me Count", phase=2, every=(8, 6), first=1, creature="Assistant Counter", count=(2, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("ramp", "Starts Again", phase=2, per=(3, 7), cap=(5, 6)),
             M("absorb", "Royal Correction", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.55), school="arcane")]


@boss("The First Star")
class FirstStar(Patterned):
    KIT = (0.72, 0.72)
    MECHS = [M("soak", "Very Bright", every=(6, 5), first=2, turns=2, power=(1.0, 1.5), school="arcane"),
             M("stack", "Afterimage", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("doom", "The Light Goes Out", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="arcane")]


@boss("Whoever Put the Cork In")
class Corker(Patterned):
    MECHS = [M("blow", "Bangs It In", at="tank", every=(5, 4), first=2, turns=2, power=(0.95, 2.1), spill=(0.2, 0.4)),
             M("slow", "Shuts the Door on You", at="healer", every=(6, 5), first=4, power=(35, 50), turns=(3, 4), dispel="curse", school="shadow"),
             M("cast", "Feels a Draft", heroic=True, every=(0, 5), first=3, window=2, power=(0, 0.9), school="frost", punish=(0, 10))]


@boss("Auntie, Who's Nearly Done")
class Auntie(Patterned):
    KIT = (0.85, 0.74)
    PHASES = (0.4,)
    PHASE_LINES = ("\"Come and hold this end for me, dears,\" she says, and they all come.",)
    MECHS = [M("remove", "Round and Round", every=(7, 6), first=3, turns=(3, 3), free=(0.08, 0.1), dot=(0.28, 0.48), school="nature"),
             M("stack", "Loose Ends", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.17), dispel="magic", school="nature", answer="dispel it (magic)"),
             M("summon", "Hold This End", phase=2, every=(7, 6), first=1, creature="Nursery Grub", count=(2, 2), hp=(0.04, 0.04), damage=(0.35, 0.5))]
