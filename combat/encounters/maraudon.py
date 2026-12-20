"""
Maraudon (44-52): Desolace South's dungeon, three wings off one mouth, each its own run (tools/handbuilt_maraudon.py,
tools/build_maraudon_content.py; claude/desolace_brief.md).

No dungeon-wide rule. Two mechanics a boss on normal, a new one on heroic, and inside each wing no normal answer
repeats. Every boss also has a full kit of its own (Kyle: "dont make bosses boring").

THE WICKED GROTTO (44-47)
  The Shrouded Khan        Shadow of the Coven (interrupt it). Satyr's Shroud, a stack on the back row (dispel the
                           magic). Heroic: Khan's Trample, a warned blow that carries through the front row (brace).
  Kolk, the First Khan's   Spectral Stampede on a row (brace it). Grave Chill, a stack on the tank (cure the disease).
  Ghost                    Heroic: Called to the Barrow, a doom (be braced when it lands).
  Meshlok the Harvester    Harvested: someone dragged into the roots (burst them free). Barkskin of Thorns: every blow
                           that lands is answered (stop hitting him). Heroic: Choking Spores slow the healer (cure it).
  Thessala the Thorn-Wed   Open the Pens: the felhounds go for the healer (pull them off). Pen Witch's Hex slows the
                           healer (remove the curse). Heroic: the Satyr Revel, shared by everyone (all brace).
  Lord Vyletongue          Call the Grotto: satyrs come (kill them). Vile Ward: spells come back (hold them). Heroic:
                           Vyletongue's Hex, jumping (remove the curse).
  Celebras the Cursed      Two phases. Bound in Stone: someone held in a healing absorb (heal them free). Weight of the
  (last)                   Grove, stacks on the tank (someone else covers them). From 50%, the Curse Tightens, harder
                           every turn. Heroic: Grief Without End (a race).
  Maraudos (heroic only)   The Four Khans Ride, shared by everyone (all brace), and Ancestor's Toll on whoever's lowest.

FOULSPORE CAVERN (46-49)
  Noxxion                  Noxxion's Spawn (kill them). Noxious Coating, a stack on the tank (cure the poison).
                           Heroic: Burst of Rot, shared by everyone (all brace).
  Razorlash                Razor Strike, a warned blow that carries through the front row (brace). Bristling Hide:
                           every blow that lands is answered (stop hitting him). Heroic: Shredded, stacks on the tank.
  The Sludge Tyrant        Engulfed: someone swallowed (burst them free). Sludge Wave on a row (brace it). Heroic:
                           Corrosive Sludge, a stack on the back row (dispel the magic).
  Veshka, the Blighted     Choked in Blight: someone held in a healing absorb (heal them free). Bloom of Rot
  Daughter                 (interrupt it). Heroic: Daughter's Ward, spells come back (hold them).
  Ashkesh the Rot-Shaman   Spore Kin go for the healer (pull them off). Rot Takes You, a doom (dispel the curse).
                           Heroic: Rot-Shaman's Mark, a stack on the tank (dispel the magic).
  The Foulspore Heart      Three phases. Creeping Spores, jumping (cure the disease); from 60%, Spore Burst, shamblers;
  (last)                   from 25%, It Grows, harder every turn. Heroic: Overgrowth (a race).
  Old Sporethroat (heroic) Sticky Tongue slows the healer (dispel the magic), and Swallow on whoever's lowest.

EARTH SONG FALLS (49-52)
  Tinkerer Gizlock         Bot Swarm (kill them). The Big Bomb (interrupt it). Heroic: Mine Field on a row (brace).
  Glimmerback              Prismatic Shell: spells come back (hold them). Shard Venom, a stack on the back row (cure
                           the poison). Heroic: Glimmer Feed on whoever's lowest.
  Landslide                Landslide's Fist, a warned blow that carries through the front row (brace). Stone Skin:
                           every blow that lands is answered (stop hitting him). Heroic: Rockfall, shared (all brace).
  Meliora, Daughter of     Call the Vines: they go for the healer (pull them off). Weeping Spell slows the healer
  the Falls                (remove the curse). Heroic: the Falls Rise (a race).
  Rotgrip                  Death Roll: someone dragged under (burst them free). Rotting Bite, a stack on the tank (cure
                           the disease). Heroic: Muddied Water slows the healer (dispel the magic).
  Princess Theradras       Three phases. Weight of the Earth, stacks on the tank (someone else covers them); Held in
  (last)                   the Earth, someone in a healing absorb (heal them free); from 60%, her shardlings; from
                           25%, Theradras's Grief, harder every turn. Heroic: Buried Alive, a doom (dispel the magic).
  The Echo of Zaetar       heroic only: Zaetar's Sorrow, jumping (remove the curse), and the Keeper's Ward: spells come
                           back (hold them).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class MaraudonBoss(Patterned):
    KIT = (1.0, 0.8)


# ============================================================================== THE WICKED GROTTO

@boss("The Shrouded Khan")
class TheShroudedKhan(MaraudonBoss):
    KIT = (0.7, 0.7)
    MECHS = [M("cast", "Shadow of the Coven", every=(5, 4), first=3, window=2, power=(0.2, 1.0), school="shadow",
               punish=(2, 10)),
             M("stack", "Satyr's Shroud", at="back", every=(5, 3), first=2, cap=(3, 4), lasts=(8, 8),
               power=(0.06, 0.2), dispel="magic", school="shadow", answer="dispel it (magic)"),
             M("blow", "Khan's Trample", heroic=True, at="tank", every=(0, 5), first=4, turns=2, power=(0.0, 2.6),
               spill=(0.0, 0.45))]


@boss("Kolk, the First Khan's Ghost")
class KolkTheFirstKhansGhost(MaraudonBoss):
    KIT = (0.75, 0.7)
    MECHS = [M("row", "Spectral Stampede", every=(5, 4), first=2, turns=2, power=(0.35, 1.6)),
             M("stack", "Grave Chill", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.08, 0.16), dispel="disease", school="frost", answer="cure the disease"),
             M("doom", "Called to the Barrow", heroic=True, every=(0, 6), first=4, turns=(0, 3), power=(0.0, 1.1),
               spill=(0.0, 0.4), school="frost")]


@boss("Meshlok the Harvester")
class MeshlokTheHarvester(MaraudonBoss):
    KIT = (0.55, 0.7)
    MECHS = [M("remove", "Harvested", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.2), dot=(0.35, 1.3)),
             M("wall", "Barkskin of Thorns", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("slow", "Choking Spores", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 55), turns=(0, 4),
               dispel="poison", school="nature")]


@boss("Thessala the Thorn-Wed")
class ThessalaTheThornWed(MaraudonBoss):
    KIT = (0.8, 0.75)
    MECHS = [M("fixate", "Open the Pens", every=(5, 4), first=3, creatures=["Grotto Felhound"]),
             M("slow", "Pen Witch's Hex", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5),
               dispel="curse", school="shadow"),
             M("soak", "The Satyr Revel", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.0), school="shadow")]


@boss("Lord Vyletongue")
class LordVyletongue(MaraudonBoss):
    KIT = (0.68, 0.7)
    MECHS = [M("summon", "Call the Grotto", every=(7, 6), first=2, creature="Grotto Satyr", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.6, 0.6)),
             M("reflect", "Vile Ward", every=(5, 4), first=4, turns=(2, 2), power=(0.3, 1.0)),
             M("spread", "Vyletongue's Hex", heroic=True, every=(0, 3), first=2, power=(0.0, 0.6), dispel="curse",
               school="shadow")]


@boss("Celebras the Cursed")
class CelebrasTheCursed(MaraudonBoss):
    PHASES = (0.5,)
    PHASE_LINES = ("The stone chains on Celebras pull tighter, and the grove around you goes grey.",)
    KIT = (0.5, 0.8)
    MECHS = [M("absorb", "Bound in Stone", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4), burst=(0.2, 0.7),
               school="nature", punish=(4, 12)),
             M("vuln", "Weight of the Grove", every=(3, 2), first=2, per=(0.08, 0.15), cap=(5, 4), power=(0.6, 1.4),
               spill=(0.35, 0.6), school="nature", punish=(5, 12)),
             M("ramp", "The Curse Tightens", phase=2, per=(6, 9), cap=(6, 6)),
             M("timer", "Grief Without End", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Maraudos, Last of the Four Khans")
class MaraudosLastOfTheFourKhans(MaraudonBoss):
    """Heroic only, in his barrow."""
    KIT = (0.9, 0.55)
    MECHS = [M("soak", "The Four Khans Ride", every=(6, 5), turns=2, power=(1.0, 3.0)),
             M("drain", "Ancestor's Toll", at="lowest", every=(3, 3), first=2, power=(0.5, 1.0), school="physical")]


# ============================================================================== FOULSPORE CAVERN

@boss("Noxxion")
class Noxxion(MaraudonBoss):
    KIT = (0.7, 0.7)
    MECHS = [M("summon", "Noxxion's Spawn", every=(7, 6), first=2, creature="Noxxion's Spawn", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.6, 0.6)),
             M("stack", "Noxious Coating", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.08, 0.16), dispel="poison", school="nature", answer="cure the poison"),
             M("soak", "Burst of Rot", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.0), school="nature")]


@boss("Razorlash")
class Razorlash(MaraudonBoss):
    KIT = (0.7, 0.7)
    MECHS = [M("blow", "Razor Strike", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.6),
               spill=(0.35, 0.45), punish=(5, 10)),
             M("wall", "Bristling Hide", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("vuln", "Shredded", heroic=True, every=(0, 2), first=2, per=(0.0, 0.15), cap=(0, 4), power=(0.0, 1.4),
               spill=(0.0, 0.6), school="physical", punish=(0, 12))]


@boss("The Sludge Tyrant")
class TheSludgeTyrant(MaraudonBoss):
    KIT = (0.9, 0.7)
    MECHS = [M("remove", "Engulfed", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.2), dot=(0.5, 1.3)),
             M("row", "Sludge Wave", every=(5, 4), first=2, turns=2, power=(0.5, 1.6)),
             M("stack", "Corrosive Sludge", heroic=True, at="back", every=(0, 3), first=2, cap=(0, 4), lasts=(8, 8),
               power=(0.0, 0.2), dispel="magic", school="nature", answer="dispel it (magic)")]


@boss("Veshka, the Blighted Daughter")
class VeshkaTheBlightedDaughter(MaraudonBoss):
    KIT = (0.75, 0.6)
    MECHS = [M("absorb", "Choked in Blight", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4),
               burst=(0.2, 0.7), school="nature", punish=(4, 12)),
             M("cast", "Bloom of Rot", every=(5, 4), first=4, window=2, power=(0.2, 1.0), school="nature",
               punish=(3, 10)),
             M("reflect", "Daughter's Ward", heroic=True, every=(0, 5), first=4, turns=(0, 2), power=(0.0, 0.9))]


@boss("Ashkesh the Rot-Shaman")
class AshkeshTheRotShaman(MaraudonBoss):
    KIT = (0.75, 0.7)
    MECHS = [M("fixate", "Spore Kin", every=(5, 4), first=3, creatures=["Spore Shambler"]),
             M("doom", "Rot Takes You", every=(6, 5), first=2, turns=(3, 3), power=(0.45, 1.2), spill=(0.3, 0.5),
               dispel="curse", school="nature", punish=(6, 12)),
             M("stack", "Rot-Shaman's Mark", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5),
               lasts=(8, 8), power=(0.0, 0.18), dispel="magic", school="nature", answer="dispel it (magic)")]


@boss("The Foulspore Heart")
class TheFoulsporeHeart(MaraudonBoss):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The Heart splits open, and shamblers crawl out of it.",
                   "The spores in the air go thick as fog. It's growing.")
    KIT = (0.5, 1.1)
    MECHS = [M("spread", "Creeping Spores", every=(4, 3), first=2, power=(0.2, 0.6), dispel="disease",
               school="nature"),
             M("summon", "Spore Burst", phase=2, every=(6, 5), first=1, creature="Spore Shambler", count=(1, 2),
               hp=(0.06, 0.06), damage=(0.6, 0.6)),
             M("ramp", "It Grows", phase=3, per=(6, 9), cap=(6, 6)),
             M("timer", "Overgrowth", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Old Sporethroat")
class OldSporethroat(MaraudonBoss):
    """Heroic only, in the mire."""
    KIT = (0.9, 0.55)
    MECHS = [M("slow", "Sticky Tongue", at="healer", every=(5, 4), first=2, power=(50, 55), turns=(4, 4),
               dispel="magic", school="nature"),
             M("drain", "Swallow", at="lowest", every=(3, 3), first=2, power=(0.5, 1.0), school="nature")]


# ============================================================================== EARTH SONG FALLS

@boss("Tinkerer Gizlock")
class TinkererGizlock(MaraudonBoss):
    KIT = (0.62, 0.7)
    MECHS = [M("summon", "Bot Swarm", every=(7, 6), first=2, creature="Gizlock's Bot", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.45, 0.6)),
             M("cast", "The Big Bomb", every=(5, 4), first=4, window=2, power=(0.2, 1.1), school="fire",
               punish=(4, 10)),
             M("row", "Mine Field", heroic=True, every=(0, 5), turns=2, power=(0.0, 1.6))]


@boss("Glimmerback")
class Glimmerback(MaraudonBoss):
    KIT = (0.65, 0.7)
    MECHS = [M("reflect", "Prismatic Shell", every=(5, 4), first=3, turns=(2, 2), power=(0.3, 1.0)),
             M("stack", "Shard Venom", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.1, 0.2),
               dispel="poison", school="nature", answer="cure the poison"),
             M("drain", "Glimmer Feed", heroic=True, at="lowest", every=(0, 3), first=2, power=(0.0, 1.0),
               school="arcane")]


@boss("Landslide")
class Landslide(MaraudonBoss):
    KIT = (0.6, 0.7)
    MECHS = [M("blow", "Landslide's Fist", at="tank", every=(5, 4), first=3, turns=2, power=(1.4, 2.8),
               spill=(0.35, 0.45), punish=(5, 10)),
             M("wall", "Stone Skin", every=(6, 5), first=4, power=(-0.6, -0.7), turns=2, thorns=(0.15, 0.3)),
             M("soak", "Rockfall", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.2))]


@boss("Meliora, Daughter of the Falls")
class MelioraDaughterOfTheFalls(MaraudonBoss):
    KIT = (0.9, 0.75)
    MECHS = [M("fixate", "Call the Vines", every=(5, 4), first=3, creatures=["Constrictor Vine"]),
             M("slow", "Weeping Spell", at="healer", every=(5, 4), first=2, power=(45, 55), turns=(4, 5),
               dispel="curse", school="nature"),
             M("timer", "The Falls Rise", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Rotgrip")
class Rotgrip(MaraudonBoss):
    KIT = (1.0, 0.7)
    MECHS = [M("remove", "Death Roll", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.2), dot=(0.5, 1.3)),
             M("stack", "Rotting Bite", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.08, 0.16), dispel="disease", school="nature", answer="cure the disease"),
             M("slow", "Muddied Water", heroic=True, at="healer", every=(0, 5), first=3, power=(0, 55), turns=(0, 4),
               dispel="magic", school="nature")]


@boss("Princess Theradras")
class PrincessTheradras(MaraudonBoss):
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Theradras strikes the floor, and her shardlings climb up out of the stone.",
                   "\"You'll never take him from me.\" The whole cavern starts to shake.")
    KIT = (0.9, 1.1)
    MECHS = [M("vuln", "Weight of the Earth", every=(3, 2), first=2, per=(0.08, 0.15), cap=(5, 4), power=(0.8, 1.4),
               spill=(0.35, 0.6), school="nature", punish=(5, 12)),
             M("absorb", "Held in the Earth", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4), burst=(0.3, 0.7),
               school="nature", punish=(4, 12)),
             M("summon", "Children of the Stone", phase=2, every=(6, 5), first=1, creature="Theradrim Shardling",
               count=(1, 2), hp=(0.06, 0.06), damage=(0.6, 0.6)),
             M("ramp", "Theradras's Grief", phase=3, per=(6, 9), cap=(6, 6)),
             M("doom", "Buried Alive", heroic=True, every=(0, 6), first=4, turns=(0, 3), power=(0.0, 1.2),
               spill=(0.0, 0.5), dispel="magic", school="nature", punish=(0, 12))]


@boss("The Echo of Zaetar")
class TheEchoOfZaetar(MaraudonBoss):
    """Heroic only, at his grave."""
    KIT = (0.9, 0.55)
    MECHS = [M("spread", "Zaetar's Sorrow", every=(4, 3), first=2, power=(0.3, 0.6), dispel="curse",
               school="nature"),
             M("reflect", "The Keeper's Ward", every=(5, 4), first=4, turns=(2, 2), power=(0.3, 0.9))]
