"""
The rebuilt caves' bosses (Kyle, 22 Dec 2026: "revamping old Dungeons and caves"). Two mechanics each, no heroic, and inside
one cave no answer repeats.

THE WRITHING DEEP
  Broodlord Szarak       The brood hatches round him (kill them); Up Through the Floor, a warned blow that carries (brace).
  The Silken Bride       Wrapped for the Table takes a guest (burst them free); Something Borrowed jumps (cure the poison).
THE WEEPING CAVE
  The Weeper             Held Close, somebody she won't let go of (heal them free); Calling Them In (interrupt it).
  The Drowned Hermit     The Net Comes Round on a row (brace); Eleven Years of Damp jumps (cure the disease).
THE MARRIS CRYPT
  Sexton Hollowell       This One's Yours, a doom (dispel the magic); In You Go (burst them free).
  The Bone Choir         The Last Verse mends them all (interrupt it); Stuck in Your Head jumps (remove the curse).
THE BONE MINES
  Overseer Marrowgrim    Weighed, stacks on the tank (cover them); Tip the Cart, shared by everyone (all brace).
  The Ossifier           Set Hard: every blow that lands is answered (stop hitting him); Turning to Bone jumps (remove the curse).
"""
from combat.encounters import boss
from combat.encounters.patterns import M, Patterned


class OldCaveBoss(Patterned):
    KIT = (0.8, 0.8)


# ============================================================================== THE PLAGUELANDS
@boss("Broodlord Szarak")
class BroodlordSzarak(OldCaveBoss):
    MECHS = [M("summon", "The Brood Hatches", every=(7, 6), first=2, creature="Haunt Larva", count=(2, 2), hp=(0.05, 0.05),
               damage=(0.5, 0.6)),
             M("blow", "Up Through the Floor", at="tank", every=(5, 4), first=3, turns=2, power=(1.0, 1.8), spill=(0.3, 0.4),
               punish=(4, 8))]


@boss("The Silken Bride")
class TheSilkenBride(OldCaveBoss):
    MECHS = [M("remove", "Wrapped for the Table", every=(6, 6), first=2, turns=(3, 3), free=(0.08, 0.13), dot=(0.35, 0.7),
               school="nature"),
             M("spread", "Something Borrowed", every=(4, 3), first=3, power=(0.2, 0.4), dispel="poison", school="nature")]


@boss("The Weeper")
class TheWeeper(OldCaveBoss):
    MECHS = [M("absorb", "Held Close", every=(7, 6), first=3, fill=(0.16, 0.26), turns=(4, 4), burst=(0.25, 0.6),
               school="shadow", punish=(3, 8)),
             M("cast", "Calling Them In", every=(5, 4), first=2, window=2, power=(0.4, 0.9), school="shadow", punish=(3, 8))]


@boss("The Drowned Hermit")
class TheDrownedHermit(OldCaveBoss):
    MECHS = [M("row", "The Net Comes Round", every=(5, 4), first=2, turns=2, power=(0.5, 1.2), school="physical"),
             M("spread", "Eleven Years of Damp", every=(4, 3), first=3, power=(0.2, 0.4), dispel="disease", school="nature")]


@boss("Sexton Hollowell")
class SextonHollowell(OldCaveBoss):
    MECHS = [M("doom", "This One's Yours", every=(6, 5), first=2, turns=(3, 3), power=(0.5, 1.0), spill=(0.3, 0.4),
               dispel="magic", school="shadow", punish=(4, 8)),
             M("remove", "In You Go", every=(7, 6), first=4, turns=(3, 3), free=(0.08, 0.13), dot=(0.35, 0.7), school="physical")]


@boss("The Bone Choir")
class TheBoneChoir(OldCaveBoss):
    MECHS = [M("cast", "The Last Verse", every=(5, 4), first=2, window=2, power=(0.45, 0.9), school="shadow", punish=(3, 8)),
             M("spread", "Stuck in Your Head", every=(4, 3), first=3, power=(0.2, 0.4), dispel="curse", school="shadow")]


@boss("Overseer Marrowgrim")
class OverseerMarrowgrim(OldCaveBoss):
    MECHS = [M("vuln", "Weighed", every=(2, 2), first=2, cap=(5, 4), per=(0.08, 0.13), power=(0.7, 1.2), spill=(0.3, 0.4), punish=(4, 8)),
             M("soak", "Tip the Cart", every=(6, 5), first=3, turns=2, power=(1.4, 2.6), school="physical")]


@boss("The Ossifier")
class TheOssifier(OldCaveBoss):
    MECHS = [M("wall", "Set Hard", every=(6, 5), first=3, power=(-0.6, -0.7), turns=2, thorns=(0.12, 0.25)),
             M("spread", "Turning to Bone", every=(4, 3), first=2, power=(0.2, 0.4), dispel="curse", school="shadow")]
