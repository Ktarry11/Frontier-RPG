"""
The Undelivered's fights (tools/undelivered_data.py, docs/undelivered_brief.md): the Dead Letter Office (26-30) and the Last Drop in the Inkwell. A boss has two mechanics on
normal here, and the last one has a phase; heroic keeps them, harder, and adds one.

  Something for You to Sign For   Sign Here (all brace); Wrapped Up (burst them free). Heroic: Fragile, stacks on the tank (cover them)
  The Franking Machine            Postage Paid, a warned blow on the tank (brace); Date Stamp, stacks on the back row (dispel the magic). Heroic: Works to Rule (a race)
  A Strongly Worded Letter        And Another Thing, a cast (interrupt it); Shouted Down, a row (brace). Heroic: I'll Have You Know sends spells back (hold them)
  The Poison Pen                  P.S., jumps from one to the next (cure the poison); Under the Skin slows the healer (cure the poison). Heroic: Nearly True, a doom (curse)
  The Postmaster General          Undeliverable, a warned blow (brace); Opens Your Post takes a next turn (be braced); below 40%, the clerks come up (kill them), and it's working late. Heroic: Struck Out, a healing absorb (heal them free)
  The Chain Letter (heroic)       Pass It On, jumping (dispel the magic); Seven Friends, a doom (curse); Bound to Work (burst them free)
  The Last Drop                   Sor, a cast (interrupt it); Runs, stacks on the back row (dispel the magic). Heroic: Blotted Out slows the healer (curse)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Something for You to Sign For")
class SignForIt(Patterned):
    MECHS = [M("soak", "Sign Here", every=(6, 5), first=2, turns=2, power=(0.8, 2.3), school="physical"),
             M("remove", "Wrapped Up", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.2, 0.5), school="physical"),
             M("vuln", "Fragile", heroic=True, every=(0, 2), first=3, per=(0.0, 0.12), cap=(0, 4), power=(0.0, 1.1), spill=(0.0, 0.5), punish=(5, 10))]


@boss("The Franking Machine")
class FrankingMachine(Patterned):
    MECHS = [M("blow", "Postage Paid", at="tank", every=(5, 4), first=3, turns=2, power=(0.8, 2.3), spill=(0.2, 0.45)),
             M("stack", "Date Stamp", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.18), dispel="magic", school="arcane", answer="dispel it (magic)"),
             M("timer", "Works to Rule", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("A Strongly Worded Letter")
class StronglyWorded(Patterned):
    NORMAL = {"kit_damage": 0.82}          # magic goes through a tank's armour
    HEROIC = {}
    MECHS = [M("cast", "And Another Thing", every=(5, 4), first=3, window=2, power=(0.3, 0.9), school="arcane", punish=(3, 10)),
             M("row", "Shouted Down", every=(6, 4), first=2, turns=2, power=(0.4, 1.2), school="arcane"),
             M("reflect", "I'll Have You Know", heroic=True, every=(0, 6), first=5, turns=(2, 2), power=(0.0, 0.8))]


@boss("The Poison Pen")
class PoisonPen(Patterned):
    MECHS = [M("spread", "P.S.", every=(4, 3), first=2, power=(0.16, 0.45), dispel="poison", school="nature"),
             M("slow", "Under the Skin", at="healer", every=(6, 4), first=3, power=(30, 50), turns=(3, 4), dispel="poison", school="nature"),
             M("doom", "Nearly True", heroic=True, every=(0, 6), first=4, turns=(3, 3), power=(0.0, 1.0), spill=(0.0, 0.5), dispel="curse", school="shadow", punish=(3, 10))]


@boss("The Postmaster General")
class PostmasterGeneral(Patterned):
    PHASES = (0.4,)
    PHASE_LINES = ("The hat comes off. There's nothing under it. The coat reaches out, and it feels about on the desk, and it puts the hat back on.",)
    MECHS = [M("blow", "Undeliverable", at="tank", every=(5, 4), first=3, turns=2, power=(0.8, 2.3), spill=(0.2, 0.45)),
             M("steal", "Opens Your Post", every=(7, 5), first=4, turns=(1, 2), punish=(3, 8)),
             M("summon", "Night Shift", phase=2, every=(7, 6), first=1, creature="Sorting Clerk, Night Shift", count=(2, 2), hp=(0.05, 0.05), damage=(0.4, 0.6)),
             M("ramp", "Working Late", phase=2, per=(4, 8), cap=(5, 6)),
             M("absorb", "Struck Out", heroic=True, every=(0, 6), first=4, fill=(0, 0.28), turns=(4, 4), burst=(0, 0.6), school="shadow")]


@boss("The Chain Letter")
class ChainLetter(Patterned):
    MECHS = [M("spread", "Pass It On", every=(4, 3), first=2, power=(0.3, 0.45), dispel="magic", school="shadow"),
             M("doom", "Seven Friends", every=(6, 5), first=3, turns=(3, 3), power=(0.5, 1.1), spill=(0.3, 0.5), dispel="curse", school="shadow"),
             M("remove", "Bound to Work", every=(6, 6), first=5, turns=(3, 3), free=(0.08, 0.1), dot=(0.4, 0.6), school="physical")]


@boss("The Last Drop")
class TheLastDrop(Patterned):
    MECHS = [M("cast", "Sor", every=(5, 4), first=3, window=2, power=(0.3, 0.9), school="shadow", punish=(3, 10)),
             M("stack", "Runs", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.07, 0.18), dispel="magic", school="shadow", answer="dispel it (magic)"),
             M("slow", "Blotted Out", heroic=True, at="healer", every=(0, 4), first=3, power=(0, 50), turns=(0, 4), dispel="curse", school="shadow")]
