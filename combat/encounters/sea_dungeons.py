"""
The sea's five dungeons, heroic only at item level 69 (tools/handbuilt_sea_dungeons.py, tools/build_sea_dungeons.py).
Every fight here is a heroic fight, so every mechanic below runs, the heroic twists included.

NO DUNGEON RULES. Kyle, 11 Dec 2026: "for high end Dungeons we don't need a rule. We can have complexity too. Rules are
for beginning Dungeons." The complexity is in the bosses instead: each one has three mechanics and a heroic twist,
and each dungeon's last boss three phases.

The 18 Dec 2026 audit (Kyle): no answer more than twice in a dungeon and never in neighbouring fights; tuned to heroic's
bar (careless mostly loses, smart mostly wins); walls hit back (thorns=), so the answer is to stop hitting.
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class SD(Patterned):
    """Level 60, elite, heroic: the kit's share is the Black Ordu's heroic share, a touch under it for the casters."""
    KIT = (0.62, 0.85)


# ====================================================================== THE DROWNED FLEET
@boss("Bosun Corrigan, the Barnacle-Bound")
class BosunCorrigan(SD):
    MECHS = [M("blow", "Anchor Chain", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9),
               answer="defensive cooldown", punish=(8, 12)),
             M("fixate", "Boarding Party", every=(5, 5), first=3, creatures=("Drowned Deck-Crewman",)),
             M("stack", "Barnacle Crust", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               cure="magic"),
             M("row", "Swab the Deck", every=(5, 5), turns=2, power=(0.25, 0.5), punish=(8, 12))]


@boss("The Weeping Figurehead")
class TheWeepingFigurehead(SD):
    MECHS = [M("cast", "Lament of the Bow", every=(5, 4), power=(0.2, 0.4), school="frost"),
             M("absorb", "Broken Chains", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="frost", punish=(8, 15)),
             M("reflect", "Her Painted Smile", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("spread", "Brine Tears", every=(4, 4), power=(0.035, 0.04), school="frost", dispel="curse")]


@boss("Old Grindtooth")
class OldGrindtooth(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("vuln", "Out of the Muzzle", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("spread", "Rusted Teeth", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed"),
             M("wall", "Back Into the Barrel", heroic=True, every=(5, 5), power=(-0.6, -0.7), turns=2,
               thorns=(0.25, 0.3)),
             M("drain", "Feeding", every=(4, 4), at="lowest", power=(0.2, 0.45))]


@boss("Number Nine")
class NumberNine(SD):
    MECHS = [M("soak", "Drill Sweep", every=(6, 6), turns=(2, 2), power=(1.2, 1.54)),
             M("stack", "Pressure Leak", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="nature",
               cure="magic"),
             M("doom", "The Bends", heroic=True, every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               dispel="disease", school="nature", punish=(8, 12)),
             M("absorb", "Grabber Claw", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               punish=(8, 15))]


@boss("The Drowned Chaplain")
class TheDrownedChaplain(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "The Bell Tolls", every=(5, 4), power=(0.2, 0.4), school="shadow"),
             M("drain", "Last Rites", every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("slow", "Lantern Snuffed", heroic=True, every=(5, 5), first=2, at="healer", power=(60, 60),
               turns=(4, 4), dispel="curse"),
             M("spread", "Funeral Water", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="poison")]


@boss("Ezra Vane, the Whaler's Ghost")
class EzraVane(SD):
    MECHS = [M("blow", "Harpoon Through", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), school="frost"),
             M("doom", "Whale-Rot", every=(6, 6), first=3, turns=(3, 3), power=(0.6, 0.6), dispel="disease",
               school="nature", punish=(8, 12)),
             M("soak", "Try-Pot Boils Over", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="fire"),
             M("spread", "Flensed", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed")]


@boss("The Tallyman")
class TheTallyman(SD):
    MECHS = [M("spread", "Tally Marks", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="poison"),
             M("wall", "Ledger Closed", every=(5, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("reflect", "Every Debt Repaid", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("vuln", "Struck Off", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3), spill=(0.3, 0.5),
               punish=(8, 15))]


@boss("Admiral Halloway Grey")
class AdmiralGrey(SD):
    KIT = (0.6, 0.85)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"All hands to the guns!\" Drowned crewmen climb up out of the floor of the cabin.",
                   "\"If she goes down, she goes down with all of us.\" The hull groans and the water rises.")
    MECHS = [M("blow", "Admiral's Cutlass", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25),
               punish=(8, 12)),
             M("row", "Broadside", every=(4, 4), turns=2, power=(0.25, 0.5), punish=(8, 12)),
             M("summon", "All Hands to the Guns", phase=2, every=(1, 1), creature="Barnacled Marine", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Down With the Ship", phase=3, per=(6, 9), cap=(6, 6))]


# ====================================================================== THE TIDE-SPIRE
@boss("Spire-Captain Nethiss")
class SpireCaptainNethiss(SD):
    MECHS = [M("blow", "Four-Armed Rend", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), punish=(8, 12)),
             M("adds", "Myrmidons, Hold", creatures=("Spire Myrmidon",), per=(10, 15)),
             M("hold", "Shield Bash", heroic=True, every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("spread", "Whirling Blades", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed")]


@boss("Hisska the Brood-Tender")
class HisskaTheBroodTender(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("fixate", "The Hatchlings Are Hungry", every=(5, 5), first=3, creatures=("Coilspawn Broodling",)),
             M("spread", "Brood Venom", every=(4, 4), power=(0.035, 0.04), school="nature", dispel="poison"),
             M("doom", "Brood-Rot", heroic=True, every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               dispel="disease", school="nature", punish=(8, 12)),
             M("absorb", "Wrapped in Egg-Silk", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="nature", punish=(8, 15))]


@boss("The Holdfast Colossus")
class TheHoldfastColossus(SD):
    MECHS = [M("row", "Frond Sweep", every=(4, 4), turns=2, power=(0.25, 0.5), school="nature", punish=(8, 12)),
             M("wall", "Bladders Fill", every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("soak", "The Roots Let Go", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54),
               school="nature"),
             M("hold", "Rooted", every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("Siren Lyssara")
class SirenLyssara(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Drowning Song", every=(5, 4), power=(0.2, 0.4), school="arcane", punish=(8, 12)),
             M("slow", "Lured Away", every=(5, 5), first=2, at="healer", power=(60, 60), turns=(4, 4),
               dispel="curse"),
             M("drain", "Hush", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45), school="arcane"),
             M("reflect", "Echo of the Song", every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("Tidehunter Vashaal")
class TidehunterVashaal(SD):
    MECHS = [M("absorb", "Weighted Net", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               punish=(8, 15)),
             M("vuln", "Harpoon Throw", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("spread", "Shark-Tooth Bleed", heroic=True, every=(4, 4), power=(0.035, 0.04), school="physical",
               dispel="bleed"),
             M("timer", "Blood in the Water", after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("The Column-Warden")
class TheColumnWarden(SD):
    MECHS = [M("stack", "Spiral Weight", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="arcane",
               cure="curse"),
             M("reflect", "The Carvings Wake", every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("wall", "Older Than the Court", heroic=True, every=(8, 8), first=4, power=(-0.6, -0.7), turns=2,
               thorns=(0.25, 0.3)),
             M("row", "Column Fall", every=(5, 5), turns=2, power=(0.25, 0.5), school="arcane", punish=(8, 12))]


@boss("Lady Iskarra, the Queen's Hand")
class LadyIskarra(SD):
    KIT = (0.6, 0.85)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Spire, to me.\" Tidehunters come down the walls on lines of kelp.",
                   "\"The queen won't have it said I fell.\" The water round her goes cold and violet.")
    MECHS = [M("blow", "The Queen's Hand", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), school="frost"),
             M("cast", "Eel-Staff Torrent", every=(5, 4), power=(0.2, 0.4), school="frost"),
             M("summon", "Spire, To Me", phase=2, every=(1, 1), creature="Spire Tidehunter", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Cold Water Rising", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Queen's Displeasure", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="frost")]


# ====================================================================== THE CORAL THRONE
@boss("Gate-Captain Zhaal")
class GateCaptainZhaal(SD):
    MECHS = [M("wall", "Tower Shield", every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("blow", "Spear Through the Gap", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), punish=(8, 12)),
             M("adds", "Close the Gate", heroic=True, creatures=("Throne Royal Guard",), per=(10, 15)),
             M("row", "Gate Sweep", every=(5, 5), turns=2, power=(0.25, 0.5), punish=(8, 12))]


@boss("Eelmaster Ssorvek")
class EelmasterSsorvek(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("fixate", "Kessa Knows Your Smell", every=(5, 5), first=3, creatures=("Pit Eel",)),
             M("stack", "Hooked Rod", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="nature",
               cure="poison"),
             M("doom", "Eel-Rot", heroic=True, every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               dispel="disease", school="nature", punish=(8, 12)),
             M("absorb", "Dragged Under", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               punish=(8, 15))]


@boss("Tidecaller Nyssa")
class TidecallerNyssa(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Song of the Deep Court", every=(5, 4), power=(0.2, 0.4), school="arcane", punish=(8, 12)),
             M("spread", "A Note That Stays", every=(4, 4), power=(0.035, 0.04), school="arcane", dispel="magic"),
             M("reflect", "The Conch Answers", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("slow", "Hush of the Court", every=(5, 5), first=2, at="healer", power=(60, 60), turns=(4, 4),
               dispel="curse")]


@boss("The Coral Executioner")
class TheCoralExecutioner(SD):
    MECHS = [M("vuln", "The Headsman's Swing", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("row", "Chain Sweep", every=(5, 5), turns=2, power=(0.25, 0.5), punish=(8, 12)),
             M("drain", "Sentence Carried Out", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("soak", "Chained to the Block", every=(6, 6), turns=(2, 2), power=(1.2, 1.54))]


@boss("Court Sorceress Ilvaree")
class CourtSorceressIlvaree(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Four Pearls", every=(5, 4), power=(0.2, 0.4), school="arcane", punish=(8, 12)),
             M("absorb", "Sealed in a Pearl", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4),
               burst=(0.6, 0.8), school="arcane", punish=(8, 15)),
             M("slow", "Court Silence", heroic=True, every=(5, 5), first=2, at="healer", power=(60, 60), turns=(4, 4),
               dispel="curse"),
             M("spread", "Pearl Burn", every=(4, 4), power=(0.035, 0.04), school="arcane", dispel="magic")]


@boss("The First Sentinel")
class TheFirstSentinel(SD):
    MECHS = [M("blow", "Stone Fist", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True, punish=(8, 12)),
             M("doom", "The Old Script Burns", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               dispel="disease", school="arcane", punish=(8, 12)),
             M("timer", "It Remembers Its Makers", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5)),
             M("wall", "Old Stone", every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3))]


@boss("Prince Thalassar")
class PrinceThalassar(SD):
    KIT = (0.55, 0.8)                  # fast blades: two swings for one of anyone else's
    MECHS = [M("spread", "Twin Coral Cuts", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed"),
             M("soak", "Royal Disdain", every=(6, 6), turns=(2, 2), power=(1.2, 1.54)),
             M("drain", "Too Fast to Hit", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("vuln", "Princely Riposte", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15))]


@boss("Queen Sythara")
class QueenSythara(SD):
    KIT = (0.6, 0.9)
    NORMAL = {"kit_health": 0.8}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"Guard!\" Every door in the throne room opens at once.",
                   "\"Under me is a city you'll never see.\" The throne cracks, and something old and cold comes up "
                   "through it.")
    MECHS = [M("blow", "Trident of the Court", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25)),
             M("row", "Six-Handed Tide", every=(4, 4), turns=2, power=(0.25, 0.5), school="frost"),
             M("adds", "Guard!", phase=2, creatures=("Throne Royal Guard",), per=(15, 25)),
             M("ramp", "The Old City Wakes", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Kneel", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68), school="frost")]


# ====================================================================== THE BLACK CHIMNEYS
@boss("Chimney-Mother")
class ChimneyMother(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("fixate", "The Eggs Hatch", every=(5, 5), first=3, creatures=("Vent Scuttler",)),
             M("blow", "Crushing Claw", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), punish=(8, 12)),
             M("spread", "Bacterial Bloom", heroic=True, every=(4, 4), power=(0.035, 0.04), school="nature",
               dispel="disease"),
             M("wall", "Shell Up", every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3))]


@boss("Smoulderheart")
class Smoulderheart(SD):
    MECHS = [M("row", "Black Smoke", every=(4, 4), turns=2, power=(0.25, 0.5), school="fire", punish=(8, 12)),
             M("stack", "Sulphur Crust", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="fire",
               dispel="magic", answer="dispel the magic"),
             M("soak", "The Stack Blows", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="fire"),
             M("absorb", "Choking Smoke", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="fire", punish=(8, 15))]


@boss("Expedition Leader Sefa Tuilagi")
class SefaTuilagi(SD):
    MECHS = [M("vuln", "Pressure Harpoon", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("adds", "The Expedition Answers", creatures=("Drowned Expeditioner",), per=(10, 15), focus=False),
             M("slow", "Something Else Is Talking", heroic=True, every=(5, 5), first=2, at="healer", power=(60, 60),
               turns=(4, 4), dispel="curse"),
             M("cast", "Harpoon Volley", every=(5, 4), power=(0.2, 0.4), punish=(8, 12))]


@boss("The Gulper King")
class TheGulperKing(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("absorb", "Swallowed Whole", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               punish=(8, 15)),
             M("row", "Tail-Light Lash", every=(5, 5), turns=2, power=(0.25, 0.5), punish=(8, 12)),
             M("drain", "Digesting", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("blow", "Hinged Jaw", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), punish=(8, 12))]


@boss("The Long Chain")
class TheLongChain(SD):
    MECHS = [M("spread", "Stinging Line", every=(4, 4), power=(0.035, 0.04), school="nature", dispel="poison"),
             M("cast", "Every Bell Lights", every=(5, 4), power=(0.2, 0.4), school="nature", punish=(8, 12)),
             M("wall", "It Coils Up", heroic=True, every=(7, 7), first=3, power=(-0.6, -0.7), turns=2,
               thorns=(0.25, 0.3)),
             M("doom", "Paralysing Sting", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6), dispel="disease",
               school="nature", punish=(8, 12))]


@boss("The Deepglass Warden")
class TheDeepglassWarden(SD):
    MECHS = [M("vuln", "Glass Blade", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), punish=(8, 15)),
             M("reflect", "Faceted", every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("stack", "Shards in the Wound", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               school="physical", cure="magic"),
             M("soak", "Shard Storm", every=(6, 6), turns=(2, 2), power=(1.2, 1.54))]


@boss("Kettleheart, the Vent's Core")
class Kettleheart(SD):
    KIT = (0.6, 0.9)
    NORMAL = {"kit_health": 0.8}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The chimneys round the Kettle roar, and scald sprites boil up out of them.",
                   "The pressure's past bearing. Every crack in the floor starts to glow.")
    MECHS = [M("blow", "Magma Fist", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), school="fire",
               open=(0.2, 0.25)),
             M("row", "Boil Over", every=(4, 4), turns=2, power=(0.25, 0.5), school="fire"),
             M("summon", "The Chimneys Roar", phase=2, every=(1, 1), creature="Scald Sprite", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Past Bearing", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Kettle Bursts", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68), school="fire")]


# ====================================================================== THE DROWNED LANTERN
@boss("The Door-Warden Who Waited")
class TheDoorWarden(SD):
    MECHS = [M("vuln", "Pale Glaive", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3), spill=(0.3, 0.5),
               punish=(8, 15)),
             M("wall", "She Doesn't Move", every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("stack", "Silt of Centuries", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               school="physical", cure="magic"),
             M("row", "Silt Storm", every=(5, 5), turns=2, power=(0.25, 0.5), punish=(8, 12))]


@boss("The Last Lamplighter")
class TheLamplighter(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("spread", "Wrong Light", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="poison"),
             M("adds", "Light the Lamps", creatures=("Lantern Wisp",), per=(10, 15), focus=False),
             M("fixate", "Moths to It", heroic=True, every=(5, 5), first=3, creatures=("Lantern Wisp",)),
             M("cast", "Cage Flare", every=(5, 4), power=(0.2, 0.4), school="shadow", punish=(8, 12))]


@boss("The Dimmed Chorister")
class TheDimmedChorister(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("doom", "The Stitched Song", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6), dispel="curse",
               school="shadow", punish=(8, 12)),
             M("absorb", "Hush, Now", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("reflect", "The Note Comes Back", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("spread", "A Throat Full of Light", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="magic")]


@boss("The Hollow Archivist")
class TheHollowArchivist(SD):
    MECHS = [M("slow", "Filed Away", every=(5, 5), first=2, at="healer", power=(60, 60), turns=(4, 4),
               dispel="disease"),
             M("row", "Spilled Script", every=(5, 5), turns=2, power=(0.25, 0.5), school="arcane", punish=(8, 12)),
             M("timer", "The Record Is Nearly Full", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5)),
             M("vuln", "Written Into Stone", every=(2, 2), cap=(4, 4), per=(0.15, 0.2), power=(0.9, 1.3),
               spill=(0.3, 0.5), school="arcane", punish=(8, 15))]


@boss("The Keeper Who Stayed")
class TheKeeperWhoStayed(SD):
    MECHS = [M("drain", "He Keeps Your Light", every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("soak", "Too Much Light", every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="holy"),
             M("wall", "Swollen", heroic=True, every=(7, 7), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3)),
             M("cast", "The Light Comes Out", every=(5, 4), power=(0.2, 0.4), school="holy", punish=(8, 12))]


@boss("The Thrall-Mother")
class TheThrallMother(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("adds", "More of Them", creatures=("Sealed-City Thrall",), per=(10, 15), focus=False),
             M("absorb", "Many Arms", every=(6, 6), first=3, fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.8),
               school="shadow", punish=(8, 15)),
             M("spread", "The Drowning Spreads", heroic=True, every=(4, 4), power=(0.035, 0.04), school="shadow",
               dispel="disease"),
             M("fixate", "Pulled Under", every=(5, 5), first=4, creatures=("Sealed-City Thrall",))]


@boss("The Elder of the Unlit Light")
class TheElderOfTheUnlitLight(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("doom", "The Council Has Decided", every=(6, 6), first=4, turns=(3, 3), power=(0.6, 0.6),
               dispel="poison", school="shadow", punish=(8, 12)),
             M("stack", "No Light Left", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="shadow",
               dispel="curse", answer="remove the curse"),
             M("timer", "Silence in Council", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5)),
             M("soak", "Unlit", every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="shadow")]


@boss("The First Lantern")
class TheFirstLantern(SD):
    KIT = (0.6, 0.9)
    NORMAL = {"kit_health": 0.78}
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("The tendrils lift, and the wardens who stayed with it climb up out of the well.",
                   "The light inside the cage stops pulsing and starts counting.")
    MECHS = [M("blow", "Coral Bars Close", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), school="shadow",
               open=(0.2, 0.25)),
             M("row", "Tendril Sweep", every=(4, 4), turns=2, power=(0.25, 0.5), school="shadow"),
             M("summon", "Those Who Stayed", phase=2, every=(1, 1), creature="Dimmed Warden", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "It Counts", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "The Lantern Opens", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68),
               school="shadow")]
