"""
The heroic-only bosses of the other thirty-nine dungeons (31 Dec 2026; tools/heroic_bosses_data_2.py has who they are and where they stand, and
tools/build_old_heroic_bosses.py builds them). Kyle: "All Dungeons need heroic boss". The first nineteen are combat/encounters/old_heroic_bosses.py.

Two things each, different from what the rest of their dungeon asks wherever there's anything left that it doesn't. How hard each one hits is fitted, the way
the Caverns' bosses are (tools/fit_heroic_only.py writes data/balance/heroic_only.json). They only fight on heroic and mythic.
"""
import json
from pathlib import Path

from combat.encounters import boss
from combat.encounters.caverns_deeps import _drain, _hold, _row
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _vuln, _wall
from combat.encounters.patterns import Patterned

_SCALE = None


def scale(name):
    global _SCALE
    if _SCALE is None:
        try:
            _SCALE = json.loads((Path(__file__).resolve().parents[2] / "data/balance/heroic_only.json").read_text(encoding="utf-8"))["bosses"]
        except (OSError, ValueError):
            _SCALE = {}
    return _SCALE.get(name) or {"kit": 0.62, "hits": 1.0}


class HeroicOnly2(Patterned):
    def v(self, key):
        return scale(self.boss.name)["kit"] if key == "kit_damage" else super().v(key)

    def set_damage(self, power):
        return int(super().set_damage(power) * scale(self.boss.name)["hits"])


_FIRE, _MAGIC = dict(school="fire"), dict(dispel="magic", answer="dispel it (magic)")
_POISON, _DISEASE = dict(dispel="poison", school="nature", answer="cure it (poison)"), dict(dispel="disease", school="nature", answer="cure it (disease)")

FIGHTS = {
    "Old Bellwether": [_blow("Lowers His Horns"), _row("Runs Down the Row", first=4)],
    "Nettlefang": [_spread("Festering Spider Bite"), _blow("Pounces From the Ceiling")],
    "Housekeeper Adeline Crake": [_cast("Scalding Tea", school="fire"), _slow("Something in Your Cup")],
    "Elder Corwin Blackpine": [_drain("Drinks Your Life"), _reflect("Moonlit Ward")],
    "Old Sawtooth": [_row("Saws Down the Row"), _vuln("Cuts Into the Armor")],
    "Gorrum the Pit Ogre": [_hold("Picked Up and Shaken"), _soak("Jumps on the Floor")],
    "Gorefang": [_blow("Lunges for the Throat"), _stack("Burning Slobber", **{**_FIRE, **_MAGIC})],
    "Marrowjaw": [_remove("Pulled Into a Grave"), _spread("Grave Dirt Rot")],
    "Old Barkback": [_remove("Crushing Bear Hug"), _vuln("Rakes the Armor Off")],
    "Brother Anselm, the Book-Burner": [_stack("Smoldering Robes", **{**_FIRE, **_MAGIC}), _doom("Condemned to Burn", school="fire")],
    "Marksman Jory Hart": [_row("Volley Down the Row"), _slow("Poisoned Bolt")],
    "Kazumba": [_soak("Pounds the Sand"), _remove("Thrown Into the Seats")],
    "Morley the Axe": [_remove("Down the Bilge Hatch"), _stack("Infected Cuts", **_DISEASE)],
    "Foreman Zik Copperbolt": [_remove("Clamped in the Claw"), _stack("Hot Shrapnel", **{**_FIRE, **_MAGIC})],
    "Headsman Dirk Crowe": [_hold("Clapped in Ship's Irons"), _soak("Swings the Axe Right Round")],
    "Hive-Champion Krizzik": [_spread("Jumping Acid"), _remove("Buried in Hive Sand")],
    "Chieftain Grumblepaw": [_blow("Winds Up With the Log"), _spread("Rotten Breath")],
    "Overseer Garrick Rourke": [_cast("Lightning Off the Gantry", school="nature"), _stack("Shock Collar", school="nature", dispel="magic")],
    "Fourfang": [_vuln("Four Bites at Once"), _remove("Carried Off in Its Jaws")],
    "Cavalier Rowan Thatcher": [_remove("Trampled and Pinned"), _stack("Scarlet Light", school="holy", dispel="magic")],
    "Scale-Captain Velkor": [_stack("Creeping Frostbite", school="frost", dispel="magic"), _wall("Cased in Ice")],
    "Edda Moll, the Corpse-Stitcher": [_remove("Sewn to the Floor"), _slow("Poisoned Needle")],
    "Greytalon": [_drain("Picks Off the Weakest", school="physical"), _spread("Feather Mites")],
    "Silverhorn": [_hold("Silver Stare"), _drain("Drinks the Moonlight", school="arcane")],
    "Szorath, the Palace Hydra": [_vuln("All Three Heads at Once"), _slow("Spits Venom")],
    "Cindermaul": [_doom("Infernal Brand", school="fire", dispel="magic"), _wall("Molten Armor")],
    "Sky-Captain Oriel Dane": [_remove("Snatched Into the Air"), _slow("Lance Shock", dispel="magic")],
    "Old Scaldback": [_remove("Held in a Hot Pincer"), _hold("Boiling Bubble")],
    "Razorfin": [_remove("Swims Off With You"), _steal("Quick as a Shark", first=3)],
    "Widow Mercy Coffin": [_hold("Holds Your Hand"), _remove("Pulled Below Deck", school="frost")],
    "Gulpjaw": [_hold("Staring at the Light"), _remove("Gulped Down Whole")],
    "Watch-Captain Ithrienne": [_hold("Bound in Moonlight"), _row("Thrown Glaive", school="arcane")],
    "Count Valere, the Duelist": [_blow("Salutes, Then Lunges"), _row("Showing Off")],
    "Warlord Jhorak": [_hold("Grip of the Barrow"), _spread("Barrow Dust Fever")],
    "Old Nipper": [_remove("Held in the Big Claw"), _vuln("Cracks the Armor")],
    "The Clay Bull": [_blow("Lowers His Clay Horns"), _absorb("Stuck in Wet Clay", school="nature")],
    "Coach Brakk": [_row("Shoulder Charge Drill"), _spread("Mat Burn", school="fire", dispel="magic")],
    "Butcher Gorza": [_vuln("Tenderizes the Armor"), _spread("Spoiled Meat")],
    "Brakkar the Sea Giant": [_remove("Held Over His Head"), _blow("Giant's Haymaker")],
}

for _name, _mechs in FIGHTS.items():
    boss(_name)(type("HO2_" + "".join(c for c in _name if c.isalnum()), (HeroicOnly2,), {"MECHS": _mechs, "__doc__": " ".join(m.name for m in _mechs)}))
