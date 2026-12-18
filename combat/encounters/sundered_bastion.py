"""
The Sundered Bastion (39-43): the Veyrward March's dungeon, two wings that are separate runs
(tools/handbuilt_sundered_bastion.py, tools/build_sundered_bastion_content.py). Kyle, 17 Dec 2026: "The fallen bastion",
"Two wings".

No dungeon-wide rule. Two mechanics a boss on normal, a new one on heroic, and inside each wing no answer repeats.
Every boss also has a full kit of its own (Kyle: "dont make bosses boring").

THE KEEP (39-41)
  Sergeant-at-Arms Brunn Halloway  Muster the Levies (kill them). Portcullis Drop, a warned blow on the tank (its
                                   defensive). Heroic: Murder Holes, a row (brace).
  Quartermaster Wynne Harrow       Spoiled Rations, a stack on the healer (cure the poison). Let the Dogs Loose: the
                                   hounds go for the healer (taunt). Heroic: Count the Stores (interrupt).
  Skyreaver Talvesh                Talon Hex, jumping person to person (remove the curse). Wings Folded: blows glance
                                   off (hold your burst). Heroic: Carried Off (burst to free).
  Castellan Odo Brevard            Branded a Deserter, a stack on the back row (dispel the magic). From 30%, No
                                   Surrender (a race). Heroic: The Last Order, a shared soak.
  Brother Anselm Croy              heroic only: Infirmary Cough on the tank (cure the disease), and Sanctified Ground:
                                   spells come back (hold them).
THE FOOTINGS (41-43)
  Chief Sapper Maudie Renn         Bring Down the Gallery, a row (brace). Buried in Rubble (burst to free). Heroic:
                                   Blackpowder Lungs on the tank (cure the disease).
  The Cistern Keeper               Sodden, a stack on the back row (dispel the magic). Still Water: blows glance off
                                   (hold your burst). Heroic: Drowned Man's Curse, jumping (remove the curse).
  The Cracked Keystone             The Keystone Drops, a warned blow on the tank (its defensive). Crystal Facets:
                                   spells come back (hold them). Heroic: The Stone Settles, a shared soak.
  Engineer-Commander Lysander Quell  Demolition Crews (kill them). Detonation Order (interrupt). Heroic: The Charges
                                   Are Set (a race).
  The Wind in the Crack            heroic only: Loose the Gale, hounds on the healer (taunt), and Breath Stolen on
                                   whoever's lowest (keep everyone topped up).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class BastionBoss(Patterned):
    KIT = (1.3, 1.0)


# ============================================================================== THE KEEP

@boss("Sergeant-at-Arms Brunn Halloway")
class SergeantHalloway(BastionBoss):
    """Muster the Levies: the garrison's levies come to the gate. Portcullis Drop: a warned blow on the tank."""
    KIT = (0.8, 0.65)
    MECHS = [M("summon", "Muster the Levies", every=(7, 6), first=2, creature="Bastion Levy", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.75, 0.6)),
             M("blow", "Portcullis Drop", at="tank", every=(5, 4), first=4, turns=2, power=(2.4, 4.8)),
             M("row", "Murder Holes", heroic=True, every=(0, 5), turns=2, power=(0.0, 2.3))]


@boss("Quartermaster Wynne Harrow")
class QuartermasterHarrow(BastionBoss):
    """Spoiled Rations: it builds in the healer until it's cured. Let the Dogs Loose: the kennel goes for the healer
    until someone pulls it off."""
    KIT = (1.9, 1.0)
    MECHS = [M("stack", "Spoiled Rations", at="healer", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.15, 0.2), dispel="poison", school="nature", answer="cure the poison"),
             M("fixate", "Let the Dogs Loose", every=(5, 4), first=3, creatures=["Kennel Hound"]),
             M("cast", "Count the Stores", heroic=True, every=(0, 5), first=4, window=2, power=(0.0, 1.2),
               school="physical")]


@boss("Skyreaver Talvesh")
class SkyreaverTalvesh(BastionBoss):
    """Talon Hex: a curse that jumps to someone new every turn until it's removed. Wings Folded: most blows glance off
    while it holds."""
    KIT = (1.6, 0.9)
    MECHS = [M("spread", "Talon Hex", every=(4, 3), first=2, power=(0.2, 0.5), dispel="curse", school="shadow"),
             M("wall", "Wings Folded", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("remove", "Carried Off", heroic=True, every=(0, 5), first=4, turns=(0, 3), free=(0.0, 0.22),
               dot=(0.0, 1.2))]


@boss("Castellan Odo Brevard")
class CastellanBrevard(BastionBoss):
    """Branded a Deserter: it builds on the back row until it's dispelled. From 30%, No Surrender: worse every turn.
    Heroic: the Last Order, one great blow on the whole party, shared."""
    PHASES = (0.3,)
    PHASE_LINES = ("Brevard throws down his shield. \"No surrender!\"",)
    KIT = (1.6, 0.75)
    MECHS = [M("stack", "Branded a Deserter", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8),
               power=(0.14, 0.25), dispel="magic", school="holy", answer="dispel it (magic)"),
             M("ramp", "No Surrender", phase=2, cap=(6, 6), per=(8, 12)),
             M("soak", "The Last Order", heroic=True, every=(0, 6), turns=2, power=(0.0, 4.0))]


@boss("Brother Anselm Croy")
class BrotherCroy(BastionBoss):
    """Heroic only, in the Chapel Tower. Infirmary Cough: it builds in the tank until it's cured. Sanctified Ground:
    spells cast at him come back."""
    KIT = (0.9, 0.55)          # a caster's hits land past armour
    MECHS = [M("stack", "Infirmary Cough", at="tank", every=(3, 2), first=2, cap=(4, 5), lasts=(8, 8),
               power=(0.08, 0.14), dispel="disease", school="nature", answer="cure the disease"),
             M("reflect", "Sanctified Ground", every=(5, 4), first=4, turns=(2, 2), power=(0.15, 0.8))]


# ============================================================================== THE FOOTINGS

@boss("Chief Sapper Maudie Renn")
class ChiefSapperRenn(BastionBoss):
    """Bring Down the Gallery: across a row. Buried in Rubble: someone pinned until the party digs them out."""
    KIT = (1.8, 0.65)
    MECHS = [M("row", "Bring Down the Gallery", every=(5, 4), first=2, turns=2, power=(0.6, 1.1)),
             M("remove", "Buried in Rubble", every=(6, 5), first=4, turns=(3, 3), free=(0.08, 0.2), dot=(0.6, 1.4)),
             M("stack", "Blackpowder Lungs", heroic=True, at="tank", every=(0, 2), first=2, cap=(0, 5),
               lasts=(8, 8), power=(0.0, 0.2), dispel="disease", school="nature", answer="cure the disease")]


@boss("The Cistern Keeper")
class TheCisternKeeper(BastionBoss):
    """Sodden: it builds on the back row until it's dispelled. Still Water: most blows glance off while it holds."""
    KIT = (1.2, 0.85)          # a caster's hits land past armour
    MECHS = [M("stack", "Sodden", at="back", every=(4, 3), first=2, cap=(3, 4), lasts=(8, 8), power=(0.11, 0.25),
               dispel="magic", school="frost", answer="dispel it (magic)"),
             M("wall", "Still Water", every=(6, 5), power=(-0.6, -0.7), turns=2),
             M("spread", "Drowned Man's Curse", heroic=True, every=(0, 3), first=2, power=(0.0, 0.5),
               dispel="curse", school="shadow")]


@boss("The Cracked Keystone")
class TheCrackedKeystone(BastionBoss):
    """The Keystone Drops: a warned blow on the tank. Crystal Facets: spells come back. Heroic: the Stone Settles, the
    bastion's weight on the whole party, shared."""
    KIT = (0.85, 0.75)
    MECHS = [M("blow", "The Keystone Drops", at="tank", every=(5, 4), first=3, turns=2, power=(2.7, 4.2)),
             M("reflect", "Crystal Facets", every=(5, 4), first=4, turns=(2, 2), power=(0.95, 1.4)),
             M("soak", "The Stone Settles", heroic=True, every=(0, 6), turns=2, power=(0.0, 3.8))]


@boss("Engineer-Commander Lysander Quell")
class EngineerCommanderQuell(BastionBoss):
    """Demolition Crews: his crews come to finish the job. Detonation Order: the whole party pays if he gets it off.
    Heroic: the Charges Are Set, harder every turn once they are."""
    KIT = (1.3, 0.7)
    MECHS = [M("summon", "Demolition Crews", every=(7, 6), first=2, creature="Demolition Crewman", count=(2, 3),
               hp=(0.05, 0.05), damage=(0.6, 0.6)),
             M("cast", "Detonation Order", every=(6, 5), first=4, window=2, power=(0.3, 1.2), school="fire"),
             M("timer", "The Charges Are Set", heroic=True, after=(0, 12), per=(0, 10), cap=(0, 8))]


@boss("The Wind in the Crack")
class TheWindInTheCrack(BastionBoss):
    """Heroic only, on the Windward Ledge. Loose the Gale: hounds on the healer until they're pulled off. Breath
    Stolen: it drinks from whoever's lowest."""
    KIT = (0.9, 0.65)
    MECHS = [M("fixate", "Loose the Gale", every=(5, 4), first=3, creatures=["Gale Hound"]),
             M("drain", "Breath Stolen", at="lowest", every=(3, 3), first=2, power=(0.5, 1.1), school="nature")]
