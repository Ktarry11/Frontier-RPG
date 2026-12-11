"""
The sea's five dungeons, heroic only at item level 69 (tools/handbuilt_sea_dungeons.py, tools/build_sea_dungeons.py).
Every fight here is a heroic fight, so every mechanic below runs, the heroic twists included. Each dungeon has a rule,
each boss two or three mechanics and a heroic twist, and each dungeon's last boss three phases.

THE RULES
  The Drowned Fleet      The Count: every few boss turns something in the holds counts someone. A curse that drains
                         them for three turns; remove the curse.
  The Tide-Spire         The Kelp Takes Hold: every few boss turns the kelp winds round someone and slows them. Dispel
                         the magic.
  The Coral Throne       The Queen's Eye: every few boss turns the queen's sight lands on someone, and everything hits
                         them harder. Dispel the magic.
  The Black Chimneys     Scalding Water: every few boss turns a vent opens under someone and scalds them; a poison of
                         the vent's minerals. Cure the poison.
  The Drowned Lantern    The Dimming: every few boss turns someone's light goes dim, and they heal and are healed for
                         less. Dispel the magic.
"""
from combat.encounters import boss, rule
from combat.encounters.base import BossRule, warn, unwarn
from combat.encounters.patterns import M, Patterned


class SD(Patterned):
    """Level 60, elite, heroic: the kit's share is the Black Ordu's heroic share, a touch under it for the casters."""
    KIT = (0.62, 0.85)


class _SeaRule(BossRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "", "", "", "shadow", "magic"
    MODS = None
    NORMAL = {"every": 5, "turns": 3, "burn": 0.03}
    HEROIC = {"every": 4, "turns": 3, "burn": 0.045}
    LINE = "{t}"

    def boss_turn(self):
        if self.every(self.v("every"), 2):
            t = self.pick()
            if t:
                self.effect_on(t, self.EID, self.NAME, self.v("turns"), kind="dot",
                               potency=self.set_damage(self.v("burn")), school=self.SCHOOL, dispel=self.DISPEL,
                               stat_mods=self.MODS)
                warn(self.engine, self.EID, f"{self.NAME} on {t.name}: {self.ANSWER}", None, t)
                self.say(self.LINE.format(t=t.name))
        return False

    def tick(self, actor):
        if not any(self.effect(a, self.EID) for a in getattr(self.engine, "allies", [])):
            unwarn(self.engine, self.EID)

    def hint(self, out):
        for a in self.allies():
            if self.effect(a, self.EID):
                out["dispel"].append((a, self.DISPEL))


@rule("The Drowned Fleet")
class TheCount(_SeaRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "enc_the_count", "The Count", "remove the curse", "shadow", "curse"
    ATLAS_NAME = "The Count"
    ATLAS = (("The Count", "Every {v:every} boss turns something in the holds counts one party member down, draining "
                           "them for {v:turns} turns. Remove the curse."),)
    LINE = "Somewhere in the hulls a voice counts, and the number it says is {t}'s."


@rule("The Tide-Spire")
class TheKelpTakesHold(_SeaRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "enc_kelp_takes_hold", "The Kelp Takes Hold", "dispel the magic", "nature", \
        "magic"
    MODS = {"haste": -15}
    ATLAS_NAME = "The Kelp Takes Hold"
    ATLAS = (("The Kelp Takes Hold", "Every {v:every} boss turns the spire's kelp winds round one party member, "
                                     "slowing and squeezing them for {v:turns} turns. Dispel the magic."),)
    LINE = "The kelp in the walls moves, and winds itself round {t}."


@rule("The Coral Throne")
class TheQueensEye(_SeaRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "enc_queens_eye", "The Queen's Eye", "dispel the magic", "frost", "magic"
    MODS = {"armor": -250}
    NORMAL = {"every": 5, "turns": 3, "burn": 0.02}
    HEROIC = {"every": 4, "turns": 3, "burn": 0.03}
    ATLAS_NAME = "The Queen's Eye"
    ATLAS = (("The Queen's Eye", "Every {v:every} boss turns Sythara's sight falls on one party member for {v:turns} "
                                 "turns: their armour fails and the cold gets in. Dispel the magic."),)
    LINE = "Every crowned eel in the walls turns its head toward {t}."


@rule("The Black Chimneys")
class ScaldingWater(_SeaRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "enc_scalding_water", "Scalding Water", "cure the poison", "fire", "poison"
    ATLAS_NAME = "Scalding Water"
    ATLAS = (("Scalding Water", "Every {v:every} boss turns a vent opens under one party member and scalds them with "
                                "mineral-thick water for {v:turns} turns. Cure the poison."),)
    LINE = "The floor cracks under {t}, and the water that comes up is boiling."


@rule("The Drowned Lantern")
class TheDimming(_SeaRule):
    EID, NAME, ANSWER, SCHOOL, DISPEL = "enc_the_dimming", "The Dimming", "dispel the magic", "shadow", "magic"
    MODS = {"healing_power": -60}
    ATLAS_NAME = "The Dimming"
    ATLAS = (("The Dimming", "Every {v:every} boss turns one party member's light goes dim for {v:turns} turns: they "
                             "fade, and heal and are healed for less. Dispel the magic."),)
    LINE = "{t}'s light gutters like a lamp in a draught."


# ====================================================================== THE DROWNED FLEET
@boss("Bosun Corrigan, the Barnacle-Bound")
class BosunCorrigan(SD):
    MECHS = [M("blow", "Anchor Chain", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9),
               answer="defensive cooldown"),
             M("adds", "All Hands", creatures=("Drowned Deck-Crewman",), per=(10, 15)),
             M("stack", "Barnacle Crust", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               cure="magic")]


@boss("The Weeping Figurehead")
class TheWeepingFigurehead(SD):
    MECHS = [M("cast", "Lament of the Bow", every=(5, 4), power=(0.2, 0.4), school="frost"),
             M("hold", "Broken Chains", every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("reflect", "Her Painted Smile", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("Old Grindtooth")
class OldGrindtooth(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("blow", "Out of the Muzzle", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("spread", "Rusted Teeth", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed"),
             M("wall", "Back Into the Barrel", heroic=True, every=(5, 5), power=(-0.6, -0.7), turns=2)]


@boss("Number Nine")
class NumberNine(SD):
    MECHS = [M("row", "Drill Sweep", every=(4, 4), turns=2, power=(0.25, 0.5)),
             M("stack", "Pressure Leak", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="nature",
               cure="magic"),
             M("timer", "The Helmet Glows Brighter", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("Ezra Vane, the Whaler's Ghost")
class EzraVane(SD):
    MECHS = [M("blow", "Harpoon Through", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), school="frost"),
             M("remove", "Hauled In", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06), dot=(0.03, 0.05),
               school="frost"),
             M("row", "Try-Pot Steam", heroic=True, every=(5, 5), power=(0.3, 0.4), school="fire")]


@boss("The Drowned Chaplain")
class TheDrownedChaplain(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "The Bell Tolls", every=(5, 4), power=(0.2, 0.4), school="shadow"),
             M("drain", "Last Rites", every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("cast", "Lantern Snuffed", heroic=True, every=(6, 5), at="healer", effect="silence", turns=(2, 2))]


@boss("The Tallyman")
class TheTallyman(SD):
    MECHS = [M("spread", "Tally Marks", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="curse"),
             M("hold", "Counted Out", every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("ramp", "The Count Goes Down", heroic=True, per=(6, 9), cap=(6, 6))]


@boss("Admiral Halloway Grey")
class AdmiralGrey(SD):
    KIT = (0.6, 0.85)
    PHASES = (0.6, 0.25)
    PHASE_LINES = ("\"All hands to the guns!\" Drowned crewmen climb up out of the floor of the cabin.",
                   "\"If she goes down, she goes down with all of us.\" The hull groans and the water rises.")
    MECHS = [M("blow", "Admiral's Cutlass", every=(4, 4), at="tank", turns=1, power=(0.4, 0.85), open=(0.2, 0.25)),
             M("row", "Broadside", every=(4, 4), turns=2, power=(0.25, 0.5)),
             M("summon", "All Hands to the Guns", phase=2, every=(1, 1), creature="Barnacled Marine", count=(2, 2),
               hp=(0.05, 0.06), damage=(0.5, 0.6)),
             M("ramp", "Down With the Ship", phase=3, per=(6, 9), cap=(6, 6)),
             M("soak", "Fire as She Bears", heroic=True, every=(6, 6), turns=(2, 2), power=(1.4, 1.68))]


# ====================================================================== THE TIDE-SPIRE
@boss("Spire-Captain Nethiss")
class SpireCaptainNethiss(SD):
    MECHS = [M("blow", "Four-Armed Rend", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("adds", "Myrmidons, Hold", creatures=("Spire Myrmidon",), per=(10, 15)),
             M("hold", "Shield Bash", heroic=True, every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("Hisska the Brood-Tender")
class HisskaTheBroodTender(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("adds", "Wake the Brood", creatures=("Coilspawn Broodling",), per=(10, 15)),
             M("spread", "Brood Venom", every=(4, 4), power=(0.035, 0.04), school="nature", dispel="poison"),
             M("fixate", "The Hatchlings Are Hungry", heroic=True, creatures=("Coilspawn Broodling",))]


@boss("The Holdfast Colossus")
class TheHoldfastColossus(SD):
    MECHS = [M("row", "Frond Sweep", every=(4, 4), turns=2, power=(0.25, 0.5), school="nature"),
             M("wall", "Bladders Fill", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("soak", "The Roots Let Go", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54),
               school="nature")]


@boss("Siren Lyssara")
class SirenLyssara(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Drowning Song", every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("remove", "Lured Away", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06), dot=(0.03, 0.05),
               school="arcane"),
             M("cast", "Hush", heroic=True, every=(6, 5), at="healer", effect="silence", turns=(2, 2))]


@boss("Tidehunter Vashaal")
class TidehunterVashaal(SD):
    MECHS = [M("hold", "Weighted Net", every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("blow", "Harpoon Throw", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("spread", "Shark-Tooth Bleed", heroic=True, every=(4, 4), power=(0.035, 0.04), school="physical",
               dispel="bleed")]


@boss("The Column-Warden")
class TheColumnWarden(SD):
    MECHS = [M("stack", "Spiral Weight", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="arcane",
               cure="magic"),
             M("reflect", "The Carvings Wake", every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("timer", "Older Than the Court", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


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
    MECHS = [M("wall", "Tower Shield", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("blow", "Spear Through the Gap", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("adds", "Close the Gate", heroic=True, creatures=("Throne Royal Guard",), per=(10, 15))]


@boss("Eelmaster Ssorvek")
class EelmasterSsorvek(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("adds", "Loose the Eels", creatures=("Pit Eel",), per=(10, 15)),
             M("stack", "Hooked Rod", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="physical",
               cure="magic"),
             M("fixate", "Kessa Knows Your Smell", heroic=True, creatures=("Pit Eel",))]


@boss("Tidecaller Nyssa")
class TidecallerNyssa(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Song of the Deep Court", every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("spread", "A Note That Stays", every=(4, 4), power=(0.035, 0.04), school="arcane", dispel="magic"),
             M("reflect", "The Conch Answers", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Coral Executioner")
class TheCoralExecutioner(SD):
    MECHS = [M("blow", "The Headsman's Swing", every=(4, 4), at="tank", turns=2, power=(0.5, 0.95)),
             M("row", "Chain Sweep", every=(5, 5), turns=2, power=(0.25, 0.5)),
             M("drain", "Sentence Carried Out", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45))]


@boss("Court Sorceress Ilvaree")
class CourtSorceressIlvaree(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "Four Pearls", every=(5, 4), power=(0.2, 0.4), school="arcane"),
             M("remove", "Sealed in a Pearl", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06),
               dot=(0.03, 0.05), school="arcane"),
             M("cast", "Court Silence", heroic=True, every=(6, 5), at="healer", effect="silence", turns=(2, 2))]


@boss("The First Sentinel")
class TheFirstSentinel(SD):
    MECHS = [M("blow", "Stone Fist", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9), stun=True),
             M("row", "The Old Script Burns", every=(5, 5), turns=2, power=(0.3, 0.5), school="arcane"),
             M("timer", "It Remembers Its Makers", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("Prince Thalassar")
class PrinceThalassar(SD):
    KIT = (0.55, 0.8)                  # fast blades: two swings for one of anyone else's
    MECHS = [M("spread", "Twin Coral Cuts", every=(4, 4), power=(0.035, 0.04), school="physical", dispel="bleed"),
             M("hold", "Royal Disdain", every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("wall", "Too Fast to Hit", heroic=True, every=(5, 5), power=(-0.6, -0.7), turns=2)]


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
    MECHS = [M("adds", "The Eggs Hatch", creatures=("Vent Scuttler",), per=(10, 15)),
             M("blow", "Crushing Claw", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("spread", "Bacterial Bloom", heroic=True, every=(4, 4), power=(0.035, 0.04), school="nature",
               dispel="disease")]


@boss("Smoulderheart")
class Smoulderheart(SD):
    MECHS = [M("row", "Black Smoke", every=(4, 4), turns=2, power=(0.25, 0.5), school="fire"),
             M("stack", "Sulphur Crust", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="fire",
               dispel="magic", answer="dispel the magic"),
             M("soak", "The Stack Blows", heroic=True, every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="fire")]


@boss("Expedition Leader Sefa Tuilagi")
class SefaTuilagi(SD):
    MECHS = [M("blow", "Pressure Harpoon", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("adds", "The Expedition Answers", creatures=("Drowned Expeditioner",), per=(10, 15)),
             M("hold", "Something Else Is Talking", heroic=True, every=(6, 6), count=(1, 2), turns=(1, 1))]


@boss("The Gulper King")
class TheGulperKing(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("remove", "Swallowed Whole", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06),
               dot=(0.03, 0.05), school="physical"),
             M("row", "Tail-Light Lash", every=(5, 5), turns=2, power=(0.25, 0.5)),
             M("drain", "Digesting", heroic=True, every=(4, 4), at="lowest", power=(0.2, 0.45))]


@boss("The Long Chain")
class TheLongChain(SD):
    MECHS = [M("spread", "Stinging Line", every=(4, 4), power=(0.035, 0.04), school="nature", dispel="poison"),
             M("cast", "Every Bell Lights", every=(5, 4), power=(0.2, 0.4), school="nature"),
             M("wall", "It Coils Up", heroic=True, every=(5, 5), power=(-0.6, -0.7), turns=2)]


@boss("The Deepglass Warden")
class TheDeepglassWarden(SD):
    MECHS = [M("blow", "Glass Blade", every=(4, 4), at="tank", turns=2, power=(0.5, 0.95)),
             M("reflect", "Faceted", every=(6, 6), turns=(2, 2), power=(0.1, 0.2)),
             M("stack", "Shards in the Wound", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               school="physical", cure="magic")]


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
    MECHS = [M("blow", "Pale Glaive", every=(4, 4), at="tank", turns=2, power=(0.45, 0.9)),
             M("wall", "She Doesn't Move", every=(5, 5), power=(-0.6, -0.7), turns=2),
             M("stack", "Silt of Centuries", heroic=True, every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045),
               school="physical", cure="magic")]


@boss("The Last Lamplighter")
class TheLamplighter(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("spread", "Wrong Light", every=(4, 4), power=(0.035, 0.04), school="shadow", dispel="magic"),
             M("adds", "Light the Lamps", creatures=("Lantern Wisp",), per=(10, 15)),
             M("fixate", "Moths to It", heroic=True, creatures=("Lantern Wisp",))]


@boss("The Dimmed Chorister")
class TheDimmedChorister(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "The Stitched Song", every=(5, 4), power=(0.2, 0.4), school="shadow"),
             M("cast", "Hush, Now", every=(6, 5), at="healer", effect="silence", turns=(1, 2)),
             M("reflect", "The Note Comes Back", heroic=True, every=(6, 6), turns=(2, 2), power=(0.1, 0.2))]


@boss("The Hollow Archivist")
class TheHollowArchivist(SD):
    MECHS = [M("remove", "Filed Away", every=(6, 6), first=3, turns=(2, 2), free=(0.05, 0.06), dot=(0.03, 0.05),
               school="arcane"),
             M("row", "Spilled Script", every=(5, 5), turns=2, power=(0.25, 0.5), school="arcane"),
             M("timer", "The Record Is Nearly Full", heroic=True, after=(12, 10), per=(10, 8), cap=(8, 5))]


@boss("The Keeper Who Stayed")
class TheKeeperWhoStayed(SD):
    MECHS = [M("drain", "He Keeps Your Light", every=(4, 4), at="lowest", power=(0.2, 0.45)),
             M("soak", "Too Much Light", every=(6, 6), turns=(2, 2), power=(1.2, 1.54), school="holy"),
             M("wall", "Swollen", heroic=True, every=(5, 5), power=(-0.6, -0.7), turns=2)]


@boss("The Thrall-Mother")
class TheThrallMother(SD):
    KIT = (0.5, 0.75)
    MECHS = [M("adds", "More of Them", creatures=("Sealed-City Thrall",), per=(10, 15)),
             M("hold", "Many Arms", every=(6, 6), count=(1, 2), turns=(1, 1)),
             M("spread", "The Drowning Spreads", heroic=True, every=(4, 4), power=(0.035, 0.04), school="shadow",
               dispel="disease")]


@boss("The Elder of the Unlit Light")
class TheElderOfTheUnlitLight(SD):
    KIT = (0.55, 0.8)
    MECHS = [M("cast", "The Council Has Decided", every=(5, 4), power=(0.2, 0.4), school="shadow"),
             M("stack", "No Light Left", every=(3, 3), at="tank", cap=(4, 4), power=(0.03, 0.045), school="shadow",
               dispel="magic", answer="dispel the magic"),
             M("cast", "Silence in Council", heroic=True, every=(6, 5), at="healer", effect="silence", turns=(2, 2))]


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
