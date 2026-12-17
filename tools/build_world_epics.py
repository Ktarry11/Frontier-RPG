#!/usr/bin/env python3
"""Hand-built level 60 world epics, added to data/loot/epic_drops.json's "world" pool. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=.:tools python3 tools/build_world_epics.py

Kyle, 11 Dec 2026: "I know we have a lack of world drop epics too", "general epics should feel different and fun",
"So when I'm thinking cool epics I think like this. Like wild shit" (WoW's Elemental Mage Staff: two schools, two
resistances, spell penetration), and "Not everything needs to be wild. But not everything needs to be a boring ass
stat stick". The standing target (frontier loot rules): about 30 world epics at level 60, covering every class and
spec. The pool had 18 at required level 59-60, nearly all plain stat lines, a few of them incoherent.

These 30 are written the way the leviathans' are (tools/handbuilt_epic.py): each its own stat mix, about half with
an Equip: proc that suits its stats (exact numbers, % chance, cooldown), caster pieces on two schools a class casts
together (Kyle: "nature alone would fuck ele shamans who use lavaburst"), spread across tank, healer, caster and
physical and across slots and weapon kinds. Item level 62 at required level 60, like the pool's other 60s. They roll
the same way as every world epic (entities/epic_drops.py: one roll in about 400 kills, picked by the zone's band).

A rerun of tools/build_epic_drops.py rewrites epic_drops.json; run this after it (tools/qa_world_epics.py fails
in the gate if they're gone).
"""
import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

from handbuilt_epic import A, W, buff, make  # noqa: E402

EPICS = ROOT / "data/loot/epic_drops.json"
#: what an existing epic keeps across a rebuild
STAT_KEYS = ("primary_stats", "secondary_stats", "armor_value", "weapon_damage_min", "weapon_damage_max",
             "attack_speed", "block_value")
PREFIX = "wepic60_"
ILVL, REQ = 62, 60

ROWS = [
    # ---- tanks
    ("Shieldwall of the Last Pass", "off_hand", W, "shield", "shield_tank",
     "Every dent in it is a name. The garrison that carried it held the pass for nine days and didn't fall back once.",
     {"stamina": .5, "block_value": .3, "defense_rating": .2},
     dict(buff("wep_hold_the_pass", "Hold the Pass", "on_block", 15, 4, {"armor_pct": 15}),
          describe="When you block, you have a chance to Hold the Pass: 15% more armour for 3 turns.")),
    ("Collar of the Sleeping Bear", "neck", A, None, "bear",
     "Braided from the fur of a bear that slept through three winters and woke up angry about every one of them.",
     {"stamina": .4, "agility": .3, "dodge_rating": .3}, None),
    ("The Unmoving Stone", "trinket", A, None, "tank",
     "A river stone worn smooth on one side only. The river went round it for a thousand years and it didn't budge.",
     {"stamina": .6, "defense_rating": .4},
     dict(buff("wep_become_the_mountain", "Become the Mountain", "on_damage_taken", 8, 8,
               {"damage_taken_pct": -0.25}, 2),
          describe="When you're struck, you have a chance to Become the Mountain and take 25% less damage for 2 "
                   "turns.")),
    ("Grips of the Grey Tide", "hands", A, "plate", "tank",
     "Salt-greyed plate from a shore garrison that stood its ground until the sea itself gave up.",
     {"stamina": .45, "parry_rating": .3, "defense_rating": .25}, None),
    ("Thornhide Greatcloak", "back", A, None, "tank_any",
     "A cloak of bramble-hide that grows back its own thorns. Whatever hits you remembers it.",
     {"stamina": .5, "dodge_rating": .3, "agility": .2},
     {"trigger": "on_damage_taken", "chance": 10, "icd": 3, "damage_flat": 60, "school": "nature",
      "describe": "When you're struck, you have a chance to prick your attacker with Thornhide for 60 nature damage."}),
    # ---- healers
    ("Morningsong", "main_hand", W, "staff", "healer",
     "A staff that hums the first bars of a dawn hymn when it's held. Nobody has ever heard the song finish.",
     {"healing_power": .55, "intellect": .25, "spirit": .2},
     {"trigger": "on_heal_cast", "chance": 8, "icd": 6, "reset_cooldown": {"all": True, "turns": 2},
      "describe": "Your heals have a chance to make The Song Carry, knocking 2 turns off every cooldown you have."}),
    ("Tear of the Weeping Saint", "trinket", A, None, "healer",
     "A single tear set in silver. The saint wept it for a village she couldn't save, and it's been saving others since.",
     {"healing_power": .6, "mp5": .4},
     {"trigger": "on_heal_cast", "chance": 10, "icd": 5, "smart_heal_pct": 40,
      "describe": "Your heals have a chance to make the Saint Weep, sending 40% as much again to your most wounded "
                  "ally."}),
    ("Lifebinder's Sash", "waist", A, "leather", "healer",
     "Green leather knotted with living vine. The knots loosen on their own when the wearer is tired.",
     {"healing_power": .5, "intellect": .3, "spirit": .2}, None),
    ("Censer-Chain Hauberk", "chest", A, "mail", "tide_healer",
     "Links taken from a temple's censer chains. It still smells faintly of incense, and of smoke.",
     {"healing_power": .5, "intellect": .3, "haste": .2}, None),
    ("Lantern of the Long Night", "off_hand", W, "tome", "healer",
     "A shuttered lantern carried by the last night-warden of a town that's not on any map now.",
     {"healing_power": .55, "intellect": .25, "mp5": .2},   # first roll; the 14 Dec sweep moved the mp5 into healing
     {"trigger": "on_heal_cast", "chance": 10, "icd": 4, "grant_resource": {"resource": "mana", "amount": 110},
      "describe": "Your heals have a chance to draw on the Kept Light, restoring 110 mana."}),
    # ---- casters (two schools a class casts together)
    ("The Two Seasons", "main_hand", W, "staff", "caster",
     "One end is always warm and the other is always cold. Mages argue about which end is the top.",
     {"fire_spell_power": .3, "frost_spell_power": .2, "intellect": .2, "spell_penetration": .15, "haste": .15,
      "fire_resistance": 10, "frost_resistance": 10},
     {"trigger": "on_damage_cast", "chance": 10, "icd": 3, "damage_flat": 100, "school": "frost",
      "describe": "Your damaging spells have a chance to make Winter Answer Summer for 100 frost damage."}),
    ("Hexbound Grimoire", "off_hand", W, "tome", "caster",
     "Its pages are chained shut, and it reads itself to you anyway, in a voice you'd rather not hear twice.",
     {"shadow_spell_power": .3, "fire_spell_power": .2, "intellect": .25, "crit_chance_spell": .25},
     {"trigger": "on_damage_cast", "chance": 8, "icd": 4, "grant_resource": {"resource": "mana", "amount": 100},
      "describe": "Your damaging spells have a chance to make the Pages Turn Themselves, restoring 100 mana."}),
    ("Stormcaller's Circlet", "head", A, "mail", "mail_caster",
     "A ring of copper that's been struck by lightning so often it's started to expect it.",
     {"nature_spell_power": .3, "fire_spell_power": .2, "intellect": .3, "haste": .2}, None),
    ("Mantle of the Moonlit Grove", "shoulder", A, "leather", "caster",
     "Moth-silver leather from a grove where the moon is always full. It glows faintly on cloudy nights.",
     {"arcane_spell_power": .3, "nature_spell_power": .2, "intellect": .3, "crit_chance_spell": .2},
     dict(buff("wep_eclipse", "Eclipse", "on_crit", 15, 5, {"haste": 50}),
          describe="Your critical strikes have a chance to bring an Eclipse: 50 Haste Rating for 3 turns.")),
    ("Ring of Seven Candles", "ring", A, None, "haste_caster",
     "Seven tiny flames burn round the band and never go out. Count them twice and there are eight.",
     {"spell_power": .45, "haste": .3, "intellect": .25}, None),
    ("Shroud of the Last Vigil", "back", A, "cloth", "caster",
     "Worn by the priests who sat with the dying, half in the light and half out of it.",
     {"holy_spell_power": .3, "shadow_spell_power": .2, "intellect": .3, "crit_chance_spell": .2}, None),
    # ---- physical
    ("Kingsfall", "main_hand", W, "sword_2h", "strength_crit",
     "The blade that ended a dynasty. The king's crest on the pommel has been filed off, but not very well.",
     {"strength": .4, "attack_power": .3, "crit_chance_physical": .3},
     {"trigger": "on_crit", "chance": 20, "icd": 3, "damage_flat": 140, "school": "physical",
      "describe": "Your critical strikes have a chance to land a Kingsfall blow for 140 physical damage."}),
    ("Twinfang", "main_hand", W, "dagger", "assassin",
     "Two fangs from the same serpent, forged into one blade. It bites twice and only one of them shows.",
     {"agility": .4, "attack_power": .35, "crit_chance_physical": .25},
     {"trigger": "on_weapon_swing", "chance": 10, "icd": 0, "damage_flat": 60, "school": "nature",
      "describe": "Your attacks have a chance to inject Twin Venom for 60 nature damage."}),
    ("Sister-Blade", "off_hand", W, "sword_1h", "agility",
     "A short off-hand sword made to fight beside another. On its own, it feels like it's waiting for someone.",
     {"agility": .4, "hit_rating": .3, "attack_power": .3}, None),
    ("Greysinew Longbow", "ranged", W, "bow", "deadeye",
     "A hunter's bow strung with grey sinew. The arrows leave it without a sound, and so do the hunters.",
     {"agility": .4, "attack_power": .35, "crit_chance_physical": .25},
     dict(buff("wep_held_breath", "Held Breath", "on_crit", 15, 4, {"crit_chance_physical": 60}),
          describe="Your critical strikes have a chance to make you hold your breath: 60 Crit Rating for 3 turns.")),
    ("Wolfhead Helm", "head", A, "leather", "agility",
     "A wolf's head worn over your own. In a fight, it's hard to say which one is doing the thinking.",
     {"agility": .4, "attack_power": .35, "crit_chance_physical": .25}, None),
    ("Bloodtithe Gauntlets", "hands", A, "plate", "strength_crit",
     "Every blow pays a tithe back to the hand that struck it. The church that made them doesn't talk about it.",
     {"strength": .4, "crit_chance_physical": .3, "hit_rating": .3},
     {"trigger": "on_crit", "chance": 15, "icd": 3, "heal_flat": 120,
      "describe": "Your critical strikes have a chance to take the Bloodtithe, healing you for 120."}),
    ("Signet of the Unkind Hand", "ring", A, None, "strength_hit",
     "A heavy iron signet. Whoever wore it before you pressed it into a lot of wax, and a lot of faces.",
     {"strength": .4, "hit_rating": .35, "attack_power": .25}, None),
    ("The Hunter's Patience", "trinket", A, None, "agility",
     "A knot of rawhide tied by a hunter who waited three days for one shot, and didn't miss it.",
     {"agility": .5, "crit_chance_physical": .5},
     dict(buff("wep_second_wind", "Second Wind", "on_weapon_swing", 8, 6, {"haste": 70}),
          describe="Your attacks have a chance to find a Second Wind: 70 Haste Rating for 3 turns.")),
    # ---- the gaps a spec check found (Kyle: "dont forget we have many classes + specs", "do we have defense mail...
    # for shaman tank or venomancer tank"): mail tanks (Venomancer Fortitude, Reaper Domination, Witch Hunter Black
    # Knight, the shaman tank), an agility tank's two-hander, a caster's shield, an agility staff, strength leather
    ("Wyrmscale Battle-Harness", "chest", A, "mail", "bear",
     "Green-black scale off a wyrm that lost a fight with something worse. The harness kept the scales; it was "
     "the wyrm that didn't hold.",
     {"stamina": .45, "agility": .3, "dodge_rating": .25},
     dict(buff("wep_scales_close", "The Scales Close", "on_avoid", 15, 4, {"armor_pct": 15}),
          describe="When you dodge or parry, you have a chance to close the Scales: 15% more armour for 3 turns.")),
    ("Greaves of the Iron Vow", "legs", A, "mail", "tank",
     "Mail made for knights who swore never to take a step back, and lived long enough to regret the wording.",
     {"stamina": .45, "agility": .3, "defense_rating": .25}, None),
    ("The Gravewarden's Maul", "main_hand", W, "mace_2h", "bear_weapon",
     "A two-handed maul for guarding the dead. It's heavy enough that the dead have stopped trying.",
     {"stamina": .4, "agility": .3, "dodge_rating": .3},
     {"trigger": "on_damage_taken", "chance": 10, "icd": 5, "heal_flat": 150,
      "describe": "When you're struck, you have a chance to find the Gravewarden's Patience and heal for 150."}),
    ("Mirror of the Seventh Sigil", "off_hand", W, "shield", "caster",
     "A spellguard's shield, polished to a mirror. Seven sigils round the rim, and the seventh changes every night.",
     {"spell_power": .45, "intellect": .3, "crit_chance_spell": .25}, None),
    ("Sky-Herder's Staff", "main_hand", W, "staff", "agility",
     "A herder's crook from the high plains, iron-shod at both ends for the wolves that follow the herds.",
     {"agility": .4, "attack_power": .35, "crit_chance_physical": .25}, None),
    ("Warpaint Harness", "chest", A, "leather", "strength",
     "Hide straps painted in a dozen tribes' colours, one for every chieftain its wearer didn't kneel to.",
     {"strength": .4, "attack_power": .3, "crit_chance_physical": .3},
     dict(buff("wep_war_cry", "War Cry", "on_crit", 15, 4, {"strength": 100}),
          describe="Your critical strikes have a chance to let out a War Cry: 100 Strength for 3 turns.")),
]


def main():
    bad, names, built = [], set(), []
    for row in ROWS:
        built.append(make(row, ILVL, PREFIX, bad, names, required_level=REQ))
    from handbuilt_epic import assign_icons
    data = json.loads(EPICS.read_text(encoding="utf-8"))
    prev = {i["name"]: i for i in data["world"] if str(i.get("item_id", "")).startswith(PREFIX)}
    assign_icons(built, PREFIX, keep={n: i.get("icon_id") for n, i in prev.items()})
    # An epic already in the file keeps its numbers, as tools/build_epic_drops.py keeps its own: fixes made to the
    # item itself (the 14 Dec QA sweep's drips) used to be rolled back by every rebuild. A new row is rolled.
    for it in built:
        old = prev.get(it["name"])
        if old:
            for k in STAT_KEYS:
                if k in old:
                    it[k] = old[k]
    old = {i["name"] for i in data["world"] if not str(i.get("item_id", "")).startswith(PREFIX)}
    old |= {i["name"] for i in data.get("dungeon", [])}
    bad += [f"{n}: already a world or dungeon epic" for n in names & old]
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    data["world"] = [i for i in data["world"] if not str(i.get("item_id", "")).startswith(PREFIX)] + built
    EPICS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the armour line, the way every other item's is set
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    at60 = sum(1 for i in data["world"] if i.get("required_level", 0) >= 59)
    print(f"{len(built)} hand-built world epics at item level {ILVL}; {at60} world epics at 59-60 in all")
    return 0


if __name__ == "__main__":
    sys.exit(main())
