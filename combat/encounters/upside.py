"""
The Upside-Down Forest's fights (tools/upside_data.py, docs/upside_down_brief.md): the Crown (33-34), the Larder (32) and Under the Pond (33).
Several mechanics on normal; heroic keeps them, harder, and adds one.

  Old Hollow                     Drops a Bough, a warned blow; Shuts You Inside, takes somebody out (break them free). Heroic: Bark Over the Knot, a wall (stop hitting it)
  The Owl Who Sleeps Standing Up Opens One Eye, takes somebody's turn; Comes Down Feet First, a warned blow; Heroic: Asks Who, a cast (interrupt it)
  Puddle That Fell In            Rains Upward, everybody braces; In Your Boots, spreads (dispel the magic). Heroic: Soaks It Up, a healing absorb
  The Star-Moss                  Lights Up, a cast (interrupt it); Clings, stacks (dispel the poison). Heroic: Burns Out, a row
  What's Eating the Blossom      Has a Bite, a warned blow; Spins You Up, holds somebody; below 65% it calls the mites; below 30% it's still hungry. Heroic: Green All Over, everybody braces
  The Squirrel (heroic)          Nut From a Great Height, a row; Buries You for Later, takes somebody out; below 50% it remembers where everything is
  The One Who's Been Counting    Loses Its Place, a cast; Throws the Hazels, a row. Heroic: Starts Again From One, faster each time
  The Newt on the Ceiling        Tongue, holds somebody; Drops In, everybody braces. Heroic: Blinks, slows the healer
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


@boss("Old Hollow")
class OldHollow(Patterned):
    KIT = (0.82, 0.95)
    MECHS = [M("blow", "Drops a Bough", at="tank", every=(5, 5), first=3, turns=2, power=(0.8, 1.9), spill=(0.2, 0.4)), M("remove", "Shuts You Inside", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.1, 0.38), school="nature"),
             M("wall", "Bark Over the Knot", heroic=True, every=(0, 6), first=5, power=(0, -0.6), turns=2, thorns=(0, 0.25))]


@boss("The Owl Who Sleeps Standing Up")
class TheOwl(Patterned):
    KIT = (0.82, 0.95)
    MECHS = [M("steal", "Opens One Eye", every=(7, 6), first=4, turns=2), M("blow", "Comes Down Feet First", at="tank", every=(5, 5), first=2, turns=2, power=(0.85, 1.9), spill=(0.2, 0.4)),
             M("cast", "Asks Who", heroic=True, every=(0, 6), first=3, window=2, power=(0, 0.9), school="arcane", punish=(0, 9))]


@boss("Puddle That Fell In")
class ThePuddle(Patterned):
    KIT = (0.82, 0.95)
    MECHS = [M("soak", "Rains Upward", every=(6, 6), first=4, turns=2, power=(0.6, 1.6), school="frost"), M("spread", "In Your Boots", every=(5, 4), first=2, power=(0.05, 0.12), dispel="magic", school="frost"),
             M("absorb", "Soaks It Up", heroic=True, every=(0, 7), first=5, fill=(0, 0.26), turns=(4, 4), burst=(0, 0.42), school="frost")]


@boss("The Star-Moss")
class TheStarMoss(Patterned):
    KIT = (0.84, 0.95)
    MECHS = [M("cast", "Lights Up", every=(6, 5), first=2, window=2, power=(0.3, 0.88), school="arcane", punish=(3, 9)), M("stack", "Clings", at="back", every=(4, 3), first=3, cap=(3, 4), lasts=(8, 8), power=(0.06, 0.16), dispel="poison", school="nature"),
             M("row", "Burns Out", heroic=True, every=(0, 6), first=5, turns=2, power=(0, 1.1), school="fire")]


@boss("What's Eating the Blossom")
class WhatsEatingTheBlossom(Patterned):
    KIT = (0.62, 1.05)
    PHASES = (0.65, 0.3)
    PHASE_LINES = ("It stops chewing. It looks round at you with every one of its eyes, and there's a rustle, all through the leaves, and it's the little ones coming to see what there is.",
                   "It's got a petal hanging out of its mouth, and it's as long as a sail. There are four left. It looks at them, and it looks at you.")
    MECHS = [M("blow", "Has a Bite", at="tank", every=(5, 5), first=3, turns=2, power=(0.9, 1.9), spill=(0.2, 0.4)), M("hold", "Spins You Up", every=(7, 6), first=4, count=(1, 1), turns=(2, 2), power=(0.1, 0.3), school="nature"),
             M("summon", "The Little Ones Come", phase=2, every=(8, 7), first=1, creature="Leaf Mite, Well Fed", count=(1, 2), hp=(0.05, 0.05), damage=(0.35, 0.5)), M("ramp", "Still Hungry", phase=3, per=(4, 5), cap=(4, 5)),
             M("soak", "Green All Over", heroic=True, every=(0, 7), first=5, turns=2, power=(0, 1.6), school="nature")]


@boss("The Squirrel Who Remembers Where")
class TheSquirrel(Patterned):
    KIT = (0.8, 0.82)
    PHASES = (0.5,)
    PHASE_LINES = ("It stops dead, with one paw up. You can see it remembering. It's every nut that it ever put anywhere, all at the same time, and one of them's behind you.",)
    MECHS = [M("row", "Nut From a Great Height", every=(5, 4), first=3, turns=2, power=(0.5, 1.1)), M("remove", "Buries You for Later", every=(8, 6), first=4, turns=(3, 3), free=(0.06, 0.09), dot=(0.12, 0.38)), M("stack", "Cheeks Full", at="tank", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8), power=(0.08, 0.16)),
             M("ramp", "Remembers Where Everything Is", phase=2, per=(4, 5), cap=(5, 5))]


@boss("The One Who's Been Counting")
class TheCounter(Patterned):
    KIT = (0.85, 0.96)
    MECHS = [M("cast", "Loses Its Place", every=(6, 5), first=3, window=2, power=(0.3, 0.88), punish=(3, 9)), M("row", "Throws the Hazels", every=(5, 4), first=2, turns=2, power=(0.4, 1.1)), M("ramp", "Starts Again From One", heroic=True, per=(0, 5), cap=(0, 5))]


@boss("The Newt on the Ceiling")
class TheNewt(Patterned):
    KIT = (0.86, 0.98)
    MECHS = [M("hold", "Tongue", every=(7, 6), first=3, count=(1, 1), turns=(2, 2), power=(0.1, 0.3)), M("soak", "Drops In", every=(6, 6), first=5, turns=2, power=(0.6, 1.6), school="frost"),
             M("slow", "Blinks One Eye and Then the Other", heroic=True, at="healer", every=(0, 6), first=2, power=(0, 45), turns=(0, 4), dispel="magic", school="nature")]
