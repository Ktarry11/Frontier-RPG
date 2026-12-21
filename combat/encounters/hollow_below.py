"""
The Hollow Below: level 60, heroic only, three layers under Desolace's Bone Fields (tools/handbuilt_hollow_below.py,
tools/build_hollow_below_content.py; claude/hollow_below_brief.md, Kyle's spec of 20 Dec 2026).

Every fight here is a heroic fight, so every mechanic below runs, the heroic twists included. Each boss has two
mechanics and a heroic twist, and each layer's last boss has three phases. NO ANSWER REPEATS ON A LAYER: each layer asks
thirteen different things of the party (Kyle, 20 Dec 2026, and the 18 Dec sea audit). Kyle, 17 Dec 2026: "If the theme
is disease, every boss drops a disease", so the bosses don't share a theme's one trick either.

THE ANCIENT BURIAL GROUNDS
  Gravemaw                 Grave Stomp, a warned blow that carries through the front row (brace). Gravemould, a stack
                           on the tank (cure the disease). Heroic: The Herd Remembers, shared by everyone (all brace).
  The Bone Collector       Loose Bones: calves of bone come (kill them). Taken for the Pile: someone dragged in (burst
                           them free). Heroic: Ribcage Shell, every blow that lands is answered (stop hitting him).
  Kharzul the Unburied     Riders of the Barrow go for the healer (pull them off). Warlord's Weight, stacks on the tank
                           (someone else covers them). Heroic: Old Kraal Hex slows the healer (remove the curse).
  Spiritcaller Yorga       Three phases. Call the Well (interrupt it). Bound to the Well: someone held in a healing absorb
  (last)                   (heal them free). From 60%, the Spirit Stampede on a row (brace it); from 25%, the Well
                           Overflows, harder every turn. Heroic: Taken by the Herd, a doom (dispel the magic).

THE HIDDEN DEPTHS
  The Deep Tangle          Dragged Into the Roots (burst them free). Tangle Sprouts (kill them). Heroic: Rootrot, a
                           stack on the back row (cure the poison).
  High Shaman Tharok       The Fouled Chant (interrupt it). Mark of the Fouled Spring, jumping (remove the curse).
                           Heroic: Spring Ward, spells come back (hold them).
  The Crystal Devourer     Crystal Grind, stacks on the tank (someone else covers them). Feeds on the Glow, on whoever's
                           lowest. Heroic: Amber Shatter on a row (brace it).
  Stonewarden Korgath      Three phases. The Warden's Hammer, a warned blow (brace). Fused With the Stone: every blow
  (last)                   is answered (stop hitting him). From 60%, the Gate Comes Down, shared (all brace); from 25%,
                           the Last Warden, harder every turn. Heroic: Weight of Ages slows the healer (dispel the magic).

THE FORGOTTEN SANCTUARY
  King Tharaz              The Court Rises: courtiers go for the healer (pull them off). The King's Sentence, a doom
                           (remove the curse). Heroic: Royal Weight, stacks on the tank (someone else covers them).
  The Blackened Oracle     Black Mirror, spells come back (hold them). Blackening, jumping (dispel the magic). Heroic:
                           Prophecy of Ruin (interrupt it).
  The Chained Abomination  Chain-Snap, a warned blow (brace). Chain-Bound Horrors (kill them). Heroic: Festering Links,
                           a stack on the tank (cure the disease).
  The Heart Below          Three phases. Drawn Down: someone held in a healing absorb (heal them free). It Calls, on
  (last)                   whoever's lowest. From 60%, the Heart Beats, shared (all brace); from 25%, It Wakes, harder
                           every turn. Heroic: Green Fire on a row (brace it).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class HB(Patterned):
    """Level 60, elite, heroic: the sea dungeons' share (the other heroic-only dungeons at item level 69)."""
    KIT = (0.62, 0.95)


# ============================================================================== THE ANCIENT BURIAL GROUNDS

@boss("Gravemaw")
class Gravemaw(HB):
    MECHS = [M("blow", "Grave Stomp", every=(4, 4), first=3, at="tank", turns=2, power=(0.45, 1.5),
               spill=(0.3, 0.6), punish=(8, 16)),
             M("stack", "Gravemould", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.06), school="nature",
               dispel="disease", answer="cure the disease"),
             M("soak", "The Herd Remembers", heroic=True, every=(6, 4), turns=(2, 2), power=(1.2, 2.6))]


@boss("The Bone Collector")
class TheBoneCollector(HB):
    MECHS = [M("summon", "Loose Bones", every=(7, 6), first=2, creature="Bone Kodo Calf", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("remove", "Taken for the Pile", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.12),
               dot=(0.3, 0.45)),
             M("wall", "Ribcage Shell", heroic=True, every=(5, 5), first=3, power=(-0.6, -0.7), turns=2,
               thorns=(0.25, 0.3))]


@boss("Kharzul the Unburied")
class KharzulTheUnburied(HB):
    KIT = (0.6, 1.0)
    MECHS = [M("fixate", "Riders of the Barrow", every=(5, 5), first=3, creatures=("Unburied Rider",)),
             M("vuln", "Warlord's Weight", every=(2, 2), cap=(4, 4), per=(0.15, 0.3), power=(0.9, 2.6),
               spill=(0.3, 0.6), school="physical", punish=(8, 25)),
             M("slow", "Old Kraal Hex", heroic=True, every=(5, 5), first=2, at="healer", power=(60, 60),
               turns=(4, 4), dispel="curse", school="shadow")]


@boss("Spiritcaller Yorga")
class SpiritcallerYorga(HB):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Yorga strikes her staff on the well's rim, and the dead herd answers. You can hear them coming.",
                   "The well spills over. Blue light runs out across the floor, and the spirits in it won't stop.")
    KIT = (0.55, 1.0)
    MECHS = [M("cast", "Call the Well", every=(5, 4), first=3, window=2, power=(0.2, 0.4), school="frost",
               punish=(6, 10)),
             M("absorb", "Bound to the Well", every=(6, 6), first=4, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="frost", punish=(8, 15)),
             M("row", "Spirit Stampede", phase=2, every=(4, 4), turns=2, power=(0.25, 0.5), punish=(8, 12)),
             M("ramp", "The Well Overflows", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "Taken by the Herd", heroic=True, every=(6, 6), first=5, turns=(3, 3), power=(0.6, 0.6),
               spill=(0.3, 0.4), dispel="magic", school="frost", punish=(8, 12))]


# ============================================================================== THE HIDDEN DEPTHS

@boss("The Deep Tangle")
class TheDeepTangle(HB):
    KIT = (0.62, 1.05)
    MECHS = [M("remove", "Dragged Into the Roots", every=(6, 5), first=3, turns=(3, 3), free=(0.08, 0.12),
               dot=(0.3, 0.45)),
             M("summon", "Tangle Sprouts", every=(7, 6), first=4, creature="Tangle Sprout", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("stack", "Rootrot", heroic=True, at="back", every=(4, 3), first=2, cap=(4, 4), lasts=(8, 8),
               power=(0.03, 0.045), dispel="poison", school="nature", answer="cure the poison")]


@boss("High Shaman Tharok")
class HighShamanTharok(HB):
    MECHS = [M("cast", "The Fouled Chant", every=(5, 4), first=3, window=2, power=(0.2, 0.4), school="nature",
               punish=(6, 10)),
             M("spread", "Mark of the Fouled Spring", every=(4, 4), first=2, power=(0.035, 0.04), dispel="curse",
               school="nature"),
             M("reflect", "Spring Ward", heroic=True, every=(6, 6), first=4, turns=(2, 2), power=(0.1, 0.2))]


@boss("The Crystal Devourer")
class TheCrystalDevourer(HB):
    KIT = (0.6, 0.9)
    MECHS = [M("vuln", "Crystal Grind", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), school="arcane", punish=(8, 15)),
             M("drain", "Feeds on the Glow", every=(4, 4), first=3, at="lowest", power=(0.2, 0.45), school="arcane"),
             M("row", "Amber Shatter", heroic=True, every=(5, 5), first=4, turns=2, power=(0.25, 0.5),
               punish=(8, 12))]


@boss("Stonewarden Korgath")
class StonewardenKorgath(HB):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Korgath steps back into the gate, and the arch over it starts to come down on top of you.",
                   "The crystal in Korgath's chest goes white. Whatever made him, it's spending the last of itself.")
    KIT = (0.55, 1.0)
    MECHS = [M("blow", "The Warden's Hammer", every=(4, 4), first=3, at="tank", turns=2, power=(0.45, 1.2),
               spill=(0.3, 0.4), punish=(8, 12)),
             M("wall", "Fused With the Stone", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2,
               thorns=(0.25, 0.3)),
             M("soak", "The Gate Comes Down", phase=2, every=(6, 6), turns=(2, 2), power=(1.2, 1.5)),
             M("ramp", "The Last Warden", phase=3, per=(6, 9), cap=(6, 6)),
             M("slow", "Weight of Ages", heroic=True, every=(5, 5), first=2, at="healer", power=(60, 60),
               turns=(4, 4), dispel="magic", school="arcane")]


# ============================================================================== THE FORGOTTEN SANCTUARY

@boss("King Tharaz")
class KingTharaz(HB):
    KIT = (0.62, 1.05)
    MECHS = [M("fixate", "The Court Rises", every=(5, 5), first=3, creatures=("Throne Courtier",)),
             M("doom", "The King's Sentence", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               spill=(0.3, 0.4), dispel="curse", school="shadow", punish=(8, 12)),
             M("vuln", "Royal Weight", heroic=True, every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), school="physical", punish=(8, 15))]


@boss("The Blackened Oracle")
class TheBlackenedOracle(HB):
    MECHS = [M("reflect", "Black Mirror", every=(6, 6), first=3, turns=(2, 2), power=(0.1, 0.2)),
             M("spread", "Blackening", every=(4, 4), first=2, power=(0.035, 0.04), dispel="magic", school="shadow"),
             M("cast", "Prophecy of Ruin", heroic=True, every=(5, 4), first=4, window=2, power=(0.2, 0.4),
               school="shadow", punish=(6, 10))]


@boss("The Chained Abomination")
class TheChainedAbomination(HB):
    KIT = (0.6, 1.0)
    MECHS = [M("blow", "Chain-Snap", every=(4, 4), first=3, at="tank", turns=2, power=(0.45, 1.6), spill=(0.3, 0.6),
               punish=(8, 16)),
             M("summon", "Chain-Bound Horrors", every=(7, 6), first=4, creature="Chain-Bound Horror", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("stack", "Festering Links", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.06),
               dispel="disease", school="nature", answer="cure the disease")]


@boss("The Heart Below")
class TheHeartBelow(HB):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Heart beats once, and the whole sanctuary shakes with it. Somewhere far above, a kodo lies down.",
                   "Green fire runs up the black crystal. It isn't trying to hold you here any more. It's waking up.")
    KIT = (0.55, 0.6)
    MECHS = [M("absorb", "Drawn Down", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.6),
               school="shadow", punish=(8, 15)),
             M("drain", "It Calls", every=(4, 4), first=2, at="lowest", power=(0.2, 0.3), school="shadow"),
             M("soak", "The Heart Beats", phase=2, every=(6, 6), turns=(2, 2), power=(1.2, 1.5), school="shadow"),
             M("ramp", "It Wakes", phase=3, per=(6, 9), cap=(6, 6)),
             M("row", "Green Fire", heroic=True, every=(5, 5), first=4, turns=2, power=(0.25, 0.5), school="fire",
               punish=(8, 12))]
