"""
The Backwater's fights (tools/backwater_data.py, docs/backwater_brief.md): the First Cup (22-24), the Convenience (23) in the Pump House and the Landlord (20) in the Old Mouth. A boss
has two mechanics on normal here, and the last one has a phase; heroic keeps them, harder, and adds one.

  Mags Rustbucket             Lead Boot Coming Down, a warned blow on the tank (brace); Bagged, holds somebody (burst them free). Heroic: Finders Keepers, takes a next turn (be braced)
  The Shoal                   Turns All at Once, a row (brace); Scales in Your Eyes, jumps (dispel the magic). Heroic: More of Them, herring (kill them)
  Captain Oakes               Abandon Ship, all brace; Down With Me, a doom (curse). Heroic: No Quarter, he answers every blow (stop)
  Old Mother Tarn             Come Here, holds somebody (burst them free); Cold Water, a cast (interrupt it); below 40% the river comes in, waves (kill them) and faster. Heroic: Mine, a healing absorb (heal them free)
  The First Drop (heroic)     All the Way Down, a warned blow (brace); Runs Together, stacks on the back row (dispel the magic); Round the World, a doom (dispel the magic)
  The Convenience             Both Pistons Down, a warned blow (brace); Steam, a row (brace). Heroic: Pulls Harder, a race
  The Landlord                Rent Day, a warned blow (brace); Notice to Quit, slows the healer (curse). Heroic: Bailiffs, tenants (kill them)
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Mags Rustbucket, in the Big Suit")
class BigSuit(Patterned):
    MECHS = [M("blow", "Lead Boot Coming Down", at="tank", every=(5, 4), first=3, turns=2, power=(0.8, 2.3), spill=(0.2, 0.45)),
             M("remove", "Bagged", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.16, 0.45), school="physical"),
             M("steal", "Finders, Keepers", heroic=True, every=(0, 6), first=5, turns=(0, 2), punish=(0, 8))]


@boss("The Shoal, All Together")
class Shoal(Patterned):
    KIT = (0.62, 0.72)                      # magic goes through a tank's armour
    MECHS = [M("row", "Turns All at Once", every=(5, 4), first=2, turns=2, power=(0.32, 1.0), school="frost"),
             M("spread", "Scales in Your Eyes", every=(5, 4), first=3, power=(0.14, 0.4), dispel="magic", school="frost"),
             M("summon", "More of Them", heroic=True, every=(0, 7), first=4, creature="Hill Herring", count=(0, 2), hp=(0, 0.05), damage=(0, 0.55))]


@boss("Captain Oakes, Still Going Down")
class CaptainOakes(Patterned):
    KIT = (0.78, 0.95)
    MECHS = [M("soak", "Abandon Ship", every=(6, 5), first=3, turns=2, power=(0.7, 2.1), school="shadow"),
             M("doom", "Down With Me", every=(7, 6), first=4, turns=(3, 3), power=(0.4, 1.0), spill=(0.2, 0.5), dispel="curse", school="shadow"),
             M("wall", "No Quarter", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("Old Mother Tarn, Who Wants It Back")
class OldMotherTarn(Patterned):
    KIT = (0.68, 0.84)                      # magic goes through a tank's armour
    PHASES = (0.4,)
    PHASE_LINES = ("She holds her arms out, and you can hear it a long way off, and it's getting louder. \"There you all are,\" she says.",)
    MECHS = [M("remove", "Come Here", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.1), dot=(0.16, 0.45), school="frost"),
             M("cast", "Cold Water", every=(6, 4), first=2, window=2, power=(0.2, 0.85), school="frost", punish=(1, 9)),
             M("summon", "The River Comes In", phase=2, every=(7, 6), first=1, creature="Homeward Drop", count=(2, 2), hp=(0.05, 0.05), damage=(0.35, 0.55)),
             M("ramp", "Rising", phase=2, per=(2, 7), cap=(4, 6)),
             M("absorb", "Mine", heroic=True, every=(0, 6), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.55), school="frost")]


@boss("The First Drop")
class FirstDrop(Patterned):
    KIT = (0.85, 0.85)
    MECHS = [M("blow", "All the Way Down", at="tank", every=(5, 4), first=3, turns=2, power=(1.5, 2.2), spill=(0.3, 0.45)),
             M("stack", "Runs Together", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.08, 0.16), dispel="magic", school="frost", answer="dispel it (magic)"),
             M("doom", "Round the World", every=(7, 6), first=5, turns=(3, 3), power=(0.6, 1.0), spill=(0.3, 0.5), dispel="magic", school="frost")]


@boss("The Convenience")
class Convenience(Patterned):
    KIT = (0.85, 1.0)
    MECHS = [M("blow", "Both Pistons Down", at="tank", every=(5, 4), first=3, turns=2, power=(0.8, 2.3), spill=(0.2, 0.45)),
             M("row", "Steam", every=(6, 5), first=2, turns=2, power=(0.35, 1.1), school="fire"),
             M("timer", "Pulls Harder", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("The Landlord of the Low Tide")
class Landlord(Patterned):
    MECHS = [M("blow", "Rent Is Due", at="tank", every=(5, 4), first=2, turns=2, power=(0.75, 2.2), spill=(0.15, 0.4)),
             M("slow", "Seven Days' Notice", at="healer", every=(6, 5), first=4, power=(30, 50), turns=(3, 4), dispel="curse", school="shadow"),
             M("summon", "Bailiffs", heroic=True, every=(0, 7), first=4, creature="Paying Tenant", count=(0, 2), hp=(0, 0.05), damage=(0, 0.55))]
