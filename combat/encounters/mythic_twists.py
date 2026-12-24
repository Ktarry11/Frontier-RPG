"""
What every boss in a mythic dungeon learns (docs/mythic_design.md; Kyle, 24 Dec 2026: "For Dungeons a mix of affixes, new abilities"). One new ability each,
written for who they are, and asking for something that their own fight doesn't already ask. It runs beside the boss's own script and never instead of it.

A dungeon that isn't here has no mythic yet (world/mythic.WINGS). The bosses in the wings themselves have full scripts of their own
(combat/encounters/mythic_wings.py).
"""
from combat.encounters.caverns_deeps import _drain, _hold, _row
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _vuln, _wall
from combat.encounters.patterns import Patterned

_F = dict(school="fire")
TWISTS = {
    # ---------------------------------------------------------------- Ragefire Chasm
    "Oggleflint": _steal("Trips You Up"),
    "Taragaman the Hungerer": _absorb("Swallowed Whole", first=4, **_F),
    "Jergosh the Invoker": _doom("Signed in Your Blood", first=4),
    "Bazzalan": _remove("Behind You", first=4),
    "Grulgash the Pitbreaker": _vuln("Breaks Your Guard"),
    "Acolyte Zhurra Bloodhex": _hold("Pins in the Doll", first=5),
    "Cinderfang": _row("Runs Along the Wall", first=4, **_F),
    "Grokk the Pit-Drummer": _slow("Off the Beat", dispel="curse", school="shadow"),
    # ---------------------------------------------------------------- Wailing Caverns
    "Lady Anacondra": _doom("Seed in the Heart", first=4, school="nature"),
    "Lord Cobrahn": _steal("Struck While You Blinked"),
    "Kresh": _row("Rolls Downhill", first=4),
    "Lord Pythas": _absorb("Nightmare Growth", school="nature", first=4),
    "Skum": _stack("Wet Through", school="nature", first=4),
    "Lord Serpentis": _reflect("Shed Skin", first=5),
    "Verdan the Everliving": _absorb("Overgrown", school="nature", first=5),
    "Mutanus the Devourer": _slow("Gill Rot", dispel="disease", school="nature", first=4),
    "Old Hissfang": _spread("Venom in the Water", dispel="poison"),
    "Drowsyroot the Dreamer": _row("Root Through the Floor", school="nature", first=4),
    "Sporeback the Bloated": _soak("Bursts", school="nature", first=5),
    "The Dreamed Serpent": _wall("Scales Up", first=5),
    # ---------------------------------------------------------------- the Meridian Athenaeum
    "The Proctor": _stack("Marks Deducted", first=4),
    "Astronomer Venn's Echo": _steal("Lost the Light", first=5),
    "The Keeper of the Index": _slow("Please Wait Quietly", dispel="curse", school="arcane", first=4),
    "The Masterwork": _vuln("Measured for Parts", first=4),
    "Dean Aurelian Vey": _reflect("See Me Afterwards", first=5),
    "The Founding Specimen": _spread("Something in the Jar", first=4),
    "The Breach-Queen": _stack("Acid in the Seams", school="nature", dispel="poison", answer="cure it (poison)", first=4),
    "The Downward Lens": _soak("The Whole Beam", school="holy", first=5),
    "Archmagister Solenne": _doom("The Four Hundred and First Year", school="arcane", first=5),
    # ---------------------------------------------------------------- Shadowfang Keep
    "Rethilgore": _remove("Into the Kennel", first=4),
    "Razorclaw the Butcher": _drain("Best Cut", school="physical", first=4),
    "Baron Silverlaine": _doom("Named in the Will", first=4),
    "Fenrus the Devourer": _steal("Out of the Dark", first=4),
    "Archmage Arugal": _reflect("Read Your Next Move", first=5),
    "Ashenmaw, Mother of the Pack": _wall("Hackles Up", first=5),
    # ---------------------------------------------------------------- Blackfathom Deeps
    "Ghamoo-ra": _soak("Slides Down the Steps", first=5),
    "Lady Sarevess": _slow("Salt on the Tongue", first=4),
    "Gelihast": _stack("Bilge in Your Boots", dispel="disease", answer="cure it (disease)", school="nature", first=4),
    "Lorgus Jett": _steal("Current Takes You", first=4),
    "Old Serra'kis": _drain("Smells Blood", school="physical", first=4),
    "Twilight Lord Kelris": _absorb("Somebody Else's Nightmare", first=5),
    "Aku'mai": _row("Three Heads at Once", first=5),
    "Tidecaller Nessara": _hold("Held Below", school="frost", first=5),
    # ---------------------------------------------------------------- the Scarlet Cathedral
    "Brother Garrick Thorne": _spread("Greenfly", first=4),
    "Captain Elric Stane": _cast("Orders of the Day", school="physical", first=5),
    "High Inquisitor Aldric": _absorb("Under the Slab", first=4),
    "Brother Corwin Ashe": _doom("Preached At", school="holy", dispel="magic", first=4),
    "High Inquisitor Whitemane": _slow("Vow of Silence", dispel="magic", school="holy", first=5),
    "Scarlet Commander Mograine": _vuln("Every Blow Counted", first=4),
    "Pyre-Abbess Margarethe Strand": _soak("The Whole Bonfire", first=5, **_F),
    # ---------------------------------------------------------------- Uldaman
    "Revelosh": _steal("Tunnel Under You", first=4),
    "Galgann Firehammer": _absorb("Cast in Iron", first=5, **_F),
    "Ironaya": _cast("Awaken the Stair", school="arcane", first=5),
    "Custodian Tabulus": _doom("Entered in Error", school="arcane", first=4),
    "The Obsidian Sentinel": _reflect("Black Mirror", first=5),
    "The Archivist": _spread("Ink in the Blood", school="arcane", dispel="magic", first=4),
    "Archaedas": _soak("The Ceiling, Then", first=5),
    # ---------------------------------------------------------------- the Gravity Foundry
    "Intake-Warden Brannoc Teal": _vuln("Papers, Then the Shield", first=4),
    "The Slag Colossus": _drain("Drinks the Heat", first=4, **_F),
    "Pourmaster Ilka": _stack("Hot Glass", first=4, **_F),
    "Pourmaster Dov": _row("Tips the Trough", school="frost", first=5),
    "Prototype Nine": _doom("Marked for Testing", school="arcane", first=5),
    "Foundry-Master Cassor Vane": _absorb("Poured Into a Mould", first=5, **_F),
    "Gantry-Chief Dessa Marn": _steal("Mind the Edge", first=5),
    "Gravity-Wright Iselle Varr": _slow("Heavy Tongue", dispel="magic", school="arcane", first=4),
    "The Coreless": _spread("Leak", school="arcane", dispel="magic", first=4),
    "The Warheart": _soak("Point Blank", first=5),
}


class Twist(Patterned):
    """One mechanic for one boss, beside whatever the boss runs already. It never touches the boss's kit or its size."""

    def __init__(self, engine, monster):
        self.MECHS = [TWISTS[monster.name]]
        super().__init__(engine, monster)

    def scale_kit(self):
        pass


def twist_for(engine, monster):
    return Twist(engine, monster) if getattr(monster, "name", None) in TWISTS and not getattr(monster, "is_summoned", False) else None
