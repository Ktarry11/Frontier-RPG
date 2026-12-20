"""
Thunder Axe Fortress (34-38): Desolace North's dungeon, the Burning Blade's stronghold on the ridge
(tools/handbuilt_thunder_axe_fortress.py, tools/build_thunder_axe_fortress_content.py; claude/desolace_brief.md).

No dungeon-wide rule. Two mechanics a boss on normal, a new one on heroic, and no answer repeats anywhere in the
dungeon. Every boss also has a full kit of its own (Kyle: "dont make bosses boring").

  Gate-Burner Urzog       Ram the Gate, a warned blow on the tank that carries through the front row (brace).
                          Hold the Gate: his reavers come (kill them). Heroic: Burning Pitch on a row (brace it).
  Houndmaster Skarra      Sic Them: the kennel goes for the healer (pull it off). Mana Gnaw, a venom that slows the
                          healer (cure the poison). Heroic: the Hunting Howl, jumping (remove the curse).
  Felweaver Ishkara       Drawn Through the Well, someone held in a healing absorb (heal them free). Foul the Well
                          (interrupt it). Heroic: the Well's Ward, spells come back (hold them).
  Blademaster Torvash     Answering Stance: every blow that lands is answered (stop hitting him). Opened Up, stacks on
                          the tank (someone else covers them). Heroic: Marked for the Axe, a doom (dispel the magic).
  Warlord Kazhrok (last)  Three phases. The Pit Answers, one great blow shared by everyone (all brace); from 60%, Call
                          the Pit, infernals; from 25%, Open the Pit Wide, harder every turn. Heroic: No Way Back (a
                          race).
  Archivist Sael'thera    heroic only, in the Sunken Library: Bookrot on the back row (cure the disease), and Unwritten:
                          she drinks from whoever's lowest (keep everyone topped up).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class FortressBoss(Patterned):
    KIT = (1.0, 0.85)


@boss("Gate-Burner Urzog")
class GateBurnerUrzog(FortressBoss):
    """Ram the Gate: a warned blow on the tank, and unbraced it carries through to the front row. Hold the Gate: his
    reavers come to the gate."""
    KIT = (0.7, 0.45)
    MECHS = [M("blow", "Ram the Gate", at="tank", every=(5, 4), first=3, turns=2, power=(1.3, 2.4),
               spill=(0.35, 0.4), punish=(5, 10)),
             M("summon", "Hold the Gate", every=(7, 6), first=2, creature="Gate Reaver", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.7, 0.6)),
             M("row", "Burning Pitch", heroic=True, every=(0, 5), turns=2, power=(0.0, 1.6))]


@boss("Houndmaster Skarra")
class HoundmasterSkarra(FortressBoss):
    """Sic Them: the kennel locks on the healer until someone pulls it off. Mana Gnaw: the felhounds' venom slows the
    healer until it's cured."""
    KIT = (1.5, 0.5)
    MECHS = [M("fixate", "Sic Them", every=(5, 4), first=3, creatures=["Kennel Felhound"]),
             M("slow", "Mana Gnaw", at="healer", every=(5, 4), first=2, power=(55, 55), turns=(5, 5),
               dispel="poison", school="nature"),
             M("spread", "Hunting Howl", heroic=True, every=(0, 3), first=2, power=(0.0, 0.8), dispel="curse",
               school="shadow")]


@boss("Felweaver Ishkara")
class FelweaverIshkara(FortressBoss):
    """Drawn Through the Well: someone held inside a healing absorb until the healer fills it. Foul the Well: the whole
    party pays if she finishes it."""
    KIT = (0.6, 0.6)          # a caster's hits land past armour
    MECHS = [M("absorb", "Drawn Through the Well", every=(7, 6), first=3, fill=(0.2, 0.3), turns=(4, 4),
               burst=(0.15, 0.7), school="fire", punish=(4, 12)),
             M("cast", "Foul the Well", every=(5, 4), first=4, window=2, power=(0.2, 1.1), school="fire",
               punish=(3, 12)),
             M("reflect", "The Well's Ward", heroic=True, every=(0, 5), first=4, turns=(0, 2), power=(0.0, 0.9))]


@boss("Blademaster Torvash")
class BlademasterTorvash(FortressBoss):
    """Answering Stance: every blow that lands on him is answered. Opened Up: each cut leaves the tank open to the next,
    until someone else covers them."""
    KIT = (0.9, 0.85)
    MECHS = [M("wall", "Answering Stance", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2,
               thorns=(0.18, 0.3)),
             M("vuln", "Opened Up", every=(3, 2), first=2, per=(0.08, 0.15), cap=(5, 4), power=(0.85, 1.4),
               spill=(0.4, 0.6), school="physical", punish=(6, 12)),
             M("doom", "Marked for the Axe", heroic=True, every=(0, 6), first=4, turns=(0, 3), power=(0.0, 1.2),
               spill=(0.0, 0.5), dispel="magic", school="physical", punish=(0, 12))]


@boss("Warlord Kazhrok")
class WarlordKazhrok(FortressBoss):
    """Three phases. The Pit Answers: one great blow on everyone, shared, and shrunk for everyone braced. From 60%,
    Call the Pit: infernals. From 25%, Open the Pit Wide: harder every turn. Heroic: No Way Back, harder every turn
    once the fight runs long."""
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("Kazhrok drives the Thunder Axe into the floor, and the pit's edge cracks open round him.",
                   "\"Then all of it comes up!\" Green fire pours out of the pit.")
    KIT = (0.95, 1.3)
    MECHS = [M("soak", "The Pit Answers", every=(6, 5), first=3, turns=(2, 2), power=(0.75, 3.2), school="fire"),
             M("summon", "Call the Pit", phase=2, every=(6, 5), first=1, creature="Pit Infernal", count=(1, 2),
               hp=(0.06, 0.06), damage=(0.6, 0.6)),
             M("ramp", "Open the Pit Wide", phase=3, per=(6, 9), cap=(6, 6)),
             M("timer", "No Way Back", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 6))]


@boss("Archivist Sael'thera")
class ArchivistSaelthera(FortressBoss):
    """Heroic only, in the Sunken Library. Bookrot: it builds on the back row until it's cured. Unwritten: she drinks
    from whoever's lowest."""
    KIT = (0.9, 0.5)
    MECHS = [M("stack", "Bookrot", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.12, 0.22),
               dispel="disease", school="nature", answer="cure the disease"),
             M("drain", "Unwritten", at="lowest", every=(3, 3), first=2, power=(0.5, 1.0), school="arcane")]
