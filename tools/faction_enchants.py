"""
Every faction's shoulder inscriptions and leg wraps. Kyle, 11 Dec 2026: "Shoulder enchants and legs can be from rep,
one use items. All around similar strength. Blue at revered and purple at exhaulted", "For ALL factions", then:

    "each faction will be as follows. 4 legging and 4 shoulders (2 blue and 2 purple). The legging and shoulders can
    be different. We won't deal with tank stuff being all Stam or caster stuff being int. We will have variety. ...
    the Pale Flame could have a spirit based healer legging, a agi based tank legging, then a caster pet based
    shoulders envhant, and a plate based hybrid dps shoulder"

and his answers: a purple is the stronger version of a blue ("purple will give more stats than blue and sometimes even
an additional stat"), it doesn't upgrade the blue; stats only, any armour; "Lore first but DONT pigeonhole factions
into just one type"; pet stats on gear and small procs are in.

SO, PER FACTION: two shoulder designs and two leg designs (DESIGNS), each sold as a blue at Revered and a purple at
Exalted. Four designs a faction, a hundred in all, each aimed at a kind of spec (its "for"), lore first, never four of
one role. The purple is worth 1.5 times the blue's points and either gives more of the same, adds a stat, or adds a
small proc (exact chance, cooldown and numbers; the purple's stats give up a tenth for it, as an item's do).

NUMBERS. The formula every enchantment is held to (tools/qa_enchanting.py): level 60 x 0.36 x 1.3 x the slot's share.
Shoulders 0.5 (14 points), legs 0.65 (18). Pet damage and pet health are percent, priced a point each (the formula's
default), and read by entities/pet.py off the owner's gear.

    PYTHONPATH=. python3 tools/faction_enchants.py

install() is idempotent. plaguelands_inscriptions.install() calls it, so tools/build_enchanting.py and
tools/build_plaguelands_rewards.py keep these. The shelves are written by many builders; tools/qa_faction_enchants.py
(in the gate) fails if a rebuild drops them, and rerunning this puts them back. The Argent Dawn's and the Pale Flame's
old Revered inscriptions stay in enchants.json (gear already wearing one keeps it) but leave the shelves.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENCH = ROOT / "data/enchanting/enchants.json"
MATS = ROOT / "data/gathering/materials.json"
FACS = ROOT / "data/factions/factions.json"

LEVEL = 60
ARMOR_SCALE = 8         # armour on an enchantment is priced 8x cheaper (world/enchanting.ENCHANT_ARMOR_SCALE)
SHARES = {"shoulder": 0.5, "legs": 0.65}
EPIC = 1.5           # Kyle, 11 Dec 2026: "Raise purples to 1.5x"
GROW = 1.2           # every stat a purple shares with its blue grows this much; the rest buys its extra
DRIP = 0.125         # no stat worth under an eighth of its scroll's points ("Don't do drip stats bro")
PROC_TAKES = 0.9        # a purple with a proc gives up a tenth of its stats for it
#: (slot, quality) -> price in copper. Legs carry more points than shoulders, so they cost a step more.
PRICE = {("shoulder", "rare"): 200000, ("shoulder", "epic"): 500000,     # 20 gold, 50 gold
         ("legs", "rare"): 250000, ("legs", "epic"): 600000}             # 25 gold, 60 gold
SELL = {"rare": 2500, "epic": 5000}
#: the old Revered shoulder inscriptions (tools/plaguelands_inscriptions.py), now off the shelves
LEGACY = ("inscription_argent_vengeance", "inscription_argent_discipline", "inscription_argent_faith",
          "inscription_argent_warding", "inscription_pale_crusader", "inscription_pale_pathfinder",
          "inscription_pale_ember", "inscription_pale_zealot")

#: stat shorthand in DESIGNS
ABBR = {"ap": "attack_power", "str": "strength", "agi": "agility", "sta": "stamina", "int": "intellect",
        "spi": "spirit", "sp": "spell_power", "hp": "healing_power", "mp5": "mp5", "hit": "hit_rating",
        "crit": "crit_chance_physical", "scrit": "crit_chance_spell", "haste": "haste", "pen": "spell_penetration",
        "def": "defense_rating", "dodge": "dodge_rating", "parry": "parry_rating", "block": "block_value",
        "armor": "armor", "fire": "fire_spell_power", "frost": "frost_spell_power",
        "arcane": "arcane_spell_power", "shadow": "shadow_spell_power", "nature": "nature_spell_power",
        "holy": "holy_spell_power", "pet": "pet_damage_pct", "pethp": "pet_health_pct"}

#: what a design is for: the kinds of spec (data/items/spec_gear.json, by role and stat template, plus the pet specs)
FOR = {
    "caster": "spell casters (int)", "healer": "healers", "agi_melee": "agility melee", "str_melee": "strength melee",
    "agi_ranged": "agility ranged", "agi_tank": "agility tanks", "str_tank": "strength tanks",
    "str_int_tank": "strength and intellect tanks", "str_int_melee": "strength and intellect melee",
    "str_int_ranged": "strength and intellect casters", "agi_int_melee": "agility and intellect melee",
    "agi_int_ranged": "agility and intellect ranged", "int_melee": "intellect melee",
    "pet_phys": "beast and gadget pets", "pet_caster": "demon and undead pets", "pet_hybrid": "nature pets",
}


def P(trigger, chance, icd, name, stats, turns=3):
    """A purple's small proc: (trigger, chance %, cooldown turns, buff name, {stat: amount}, turns)."""
    return (trigger, chance, icd, name, stats, turns)


#: faction -> (the line every scroll of theirs carries,
#:             [(slot, title, for, blue mix, purple: an extra stat, a proc, or None for just stronger)])
#: A mix's weights are its shares of the points. Every faction's four are its own, and never four of one role.
DESIGNS = {
    "crimson_codex": ("Written in a hand that's still arguing with itself.", [
        ("shoulder", "Arcane Fire", ("caster",), "arcane2 fire2 int1", "scrit"),
        ("shoulder", "the Bloodbound Quill", ("str_int_ranged", "str_int_tank"), "sp2 str1 int1", "sta"),
        ("legs", "the Stacks Runner", ("agi_melee",), "ap2 agi1 haste1", "crit"),
        ("legs", "the Archivist's Patience", ("healer",), "hp3 spi1 int1",
         P("on_heal_cast", 10, 4, "Second Reading", {"spirit": 45})),
    ]),
    "orgrimmar": ("Stamped in red clay by a quartermaster who's seen everything.", [
        ("shoulder", "Grommash", ("str_melee",), "ap2 str1 crit1", "hit"),
        ("shoulder", "the Far Seer", ("healer",), "hp2 mp5 1 int1", "haste"),
        ("legs", "the Kor'kron Stance", ("str_tank", "str_int_tank"), "sta2 parry1 def1", "block"),
        ("legs", "the Wolfbond", ("pet_phys", "agi_ranged"), "ap2 agi1 pet1", "pethp"),
    ]),
    "darkspear_tribe": ("Smells faintly of the islands, and of whoever tried to take them.", [
        ("shoulder", "the Shadow Hunter", ("agi_int_ranged", "agi_int_melee"), "ap1 sp1 agi1 int1", "haste"),
        ("shoulder", "the Echo Isle Raptor", ("agi_tank",), "agi2 sta1 dodge1", "armor"),
        ("legs", "the Voodoo Stitch", ("caster",), "shadow1 nature1 int1",
         P("on_damage_cast", 10, 4, "Loa's Whisper", {"spell_power": 70})),
        ("legs", "Troll's Blood", ("healer",), "hp2 spi2 sta1", "mp5"),
    ]),
    "the_forsaken": ("The ink is an apothecary's, and you'd rather not ask what's in it.", [
        ("shoulder", "the Plague Cauldron", ("pet_caster",), "shadow1 frost1 pet1", "int"),
        ("shoulder", "the Deathstalker", ("agi_melee",), "ap2 agi1 crit1", "haste"),
        ("legs", "the Grave Chill", ("caster", "int_melee"), "shadow1 frost1 pen1", "scrit"),
        ("legs", "the Royal Apothecary", ("str_int_tank",), "sta2 int1 def1", "sp"),
    ]),
    "steamwheedle_cartel": ("Comes with a receipt, and the receipt has terms.", [
        ("shoulder", "the Hired Gun", ("agi_ranged",), "ap2 agi1 hit1", "crit"),
        ("shoulder", "the Insured Shipment", ("healer",), "hp2 sta1 haste1", "spi"),
        ("legs", "the Clockwork Escort", ("pet_phys",), "ap2 pet1 haste1", "pethp"),
        ("legs", "the Bulk Discount", ("agi_int_ranged", "agi_int_melee"), "ap1 sp1 agi1 hit1", "int"),
    ]),
    "thunder_bluff": ("Blessed on the mesa, by people who still call it home.", [
        ("shoulder", "the Earthmother's Rain", ("healer",), "hp2 spi1 mp5 1", "int"),
        ("shoulder", "the Bloodhoof Charge", ("str_int_melee", "str_int_tank"), "ap1 sp1 str1 int1", "crit"),
        ("legs", "the Plainstrider", ("agi_tank",), "agi1 sta2 armor1", "dodge"),
        ("legs", "Mesa Thunder", ("caster",), "nature1 arcane1 int1", "haste"),
    ]),
    "booty_bay_authority": ("Port Authority seal, three signatures, one of them forged.", [
        ("shoulder", "the Cutlass", ("agi_melee",), "ap2 agi2 hit1",
         P("on_crit", 15, 3, "Plunder", {"agility": 60})),
        ("shoulder", "the Harbour Light", ("caster",), "fire1 arcane1 scrit1", "int"),
        ("legs", "the Dockmaster's Hold", ("str_tank",), "sta2 str1 def1", "parry"),
        ("legs", "the Ship's Surgeon", ("healer",), "hp3 int1", "mp5"),
    ]),
    "the_ashclaim": ("Still warm from the forge, and legally somebody else's.", [
        ("shoulder", "Slagforged", ("str_melee",), "ap2 str1 sta1", "crit"),
        ("shoulder", "the Molten Deed", ("str_int_ranged", "pet_hybrid"), "fire2 str1 sta1", "int"),
        ("legs", "the Firewatch", ("caster",), "fire1 shadow1 int1",
         P("on_damage_cast", 10, 4, "Slagstorm", {"haste": 60})),
        ("legs", "the Anvilback", ("str_int_tank",), "sta2 str1 int1", "def"),
    ]),
    "emerald_reclamation": ("Pressed from a leaf off a grove the Legion doesn't have any more.", [
        ("shoulder", "the Grovewarden", ("healer",), "hp2 spi1 int1", "haste"),
        ("shoulder", "the Treant's Bark", ("agi_tank", "str_tank"), "sta2 armor1 dodge1", "agi"),
        ("legs", "the Felbane", ("agi_int_melee", "agi_int_ranged"), "ap1 sp1 agi1 crit1", "int"),
        ("legs", "Wild Growth", ("pet_hybrid",), "ap1 sp1 pet1 sta1", "pethp"),
    ]),
    "pale_flame": ("It stays warm, and it doesn't burn the thinking dead.", [
        ("shoulder", "the Pale Servitor", ("pet_caster",), "sp2 pet1 int1", "pethp"),
        ("shoulder", "the Pale Crusader", ("str_int_melee", "str_int_tank"), "ap2 sp1 str1",
         P("on_weapon_swing", 10, 3, "Pale Zeal", {"strength": 45, "spell_power": 35})),
        ("legs", "the Pale Candle", ("healer",), "hp2 spi2", "mp5"),
        ("legs", "the Pale Watch", ("agi_tank",), "agi2 sta2 dodge1", "def"),
    ]),
    "argent_dawn": ("Light's Hope doesn't ask who you used to be, and neither does this.", [
        ("shoulder", "the Light's Hope Vigil", ("str_int_tank",), "sta2 def2 int1", "block"),
        ("shoulder", "the Dawnblade", ("str_melee",), "ap2 str1 hit1", "crit"),
        ("legs", "Argent Mercy", ("healer",), "hp3 int1 mp5 1",
         P("on_heal_cast", 10, 4, "Dawn's Mercy", {"healing_power": 70})),
        ("legs", "the Scourgebane", ("caster",), "holy1 shadow1 int1", "scrit"),
    ]),
    "timbermaw_hold": ("Smells of pine and honey and a cousin you mean to bring home.", [
        ("shoulder", "the Furbolg's Hide", ("agi_tank",), "sta2 agi1 dodge1", "armor"),
        ("shoulder", "the Totemkeeper", ("healer",), "hp2 spi1 sta1", "mp5"),
        ("legs", "the Deadwood Hunter", ("agi_ranged",), "ap2 agi1 crit1 sta1", "hit"),
        ("legs", "the Hold Shaman", ("caster",), "nature1 frost1 spi1", "int"),
    ]),
    "sunreach_conclave": ("Lit at Firstlight Spire, and meant for the coast they lost.", [
        ("shoulder", "Firstlight", ("caster",), "arcane1 fire1 haste1", "scrit"),
        ("shoulder", "the Blood Knight", ("str_int_tank", "str_int_melee"), "sta2 str1 int1 def2", "block"),
        ("legs", "the Spellbreaker", ("agi_melee", "str_melee"), "ap2 hit1 crit1", "agi"),
        ("legs", "the Dawnwell", ("healer",), "hp2 haste1 int1", "spi"),
    ]),
    "the_liquidators": ("Checked with a counter before it left the pass. It clicks a little.", [
        ("shoulder", "the Hazmat Seal", ("str_tank", "agi_tank"), "sta3 armor1", "parry"),
        ("shoulder", "Half-Life", ("caster",), "shadow1 nature1 pen1", "int"),
        ("legs", "the Decon Crew", ("healer",), "hp2 sta1 mp5 1", "spi"),
        ("legs", "the Scavenger", ("agi_ranged", "agi_melee"), "ap2 agi1 sta1", "haste"),
    ]),
    "cenarion_circle": ("Moonglade's dew, for whoever's still keeping the sick lands.", [
        ("shoulder", "the Moonkin Feather", ("caster",), "arcane1 nature1 spi1", "scrit"),
        ("shoulder", "the Claw of Cenarius", ("agi_melee",), "ap2 agi2 sta1",
         P("on_crit", 15, 3, "Feral Instinct", {"attack_power": 80})),
        ("legs", "Ursoc's Hide", ("agi_tank",), "sta2 agi1 hit1", "dodge"),
        ("legs", "the Glade Keeper", ("healer",), "hp3 spi1", "haste"),
    ]),
    "the_wakened": ("You'll swear the writing moved while you weren't looking.", [
        ("shoulder", "the Lucid Dream", ("healer",), "hp2 spi1 scrit1", "int"),
        ("shoulder", "the Dreamstalker", ("agi_int_ranged",), "ap1 sp1 agi1 haste1", "int"),
        ("legs", "the Sleepwalker", ("int_melee", "str_int_melee"), "sp2 int1 sta1", "haste"),
        ("legs", "the Emerald Nightmare", ("caster",), "nature1 shadow1 haste1", "pen"),
    ]),
    "feathermoon_sentinels": ("Sealed with a Sentinel's feather, older than the merge.", [
        ("shoulder", "the Sentinel's Arrow", ("agi_ranged",), "ap3 agi1 haste1", "crit"),
        ("shoulder", "the Moonglaive", ("agi_tank",), "agi1 sta1 dodge1 def1", "armor"),
        ("legs", "the Priestess of Elune", ("healer",), "hp2 int1 haste1 spi1", "mp5"),
        ("legs", "the Huntress's Owl", ("pet_phys",), "ap1 agi1 pet1 hit1", "pethp"),
    ]),
    "highbough_tribes": ("Carved into bark from the Great Settlement, high up the Tree.", [
        ("shoulder", "the Canopy Leap", ("agi_melee", "str_melee"), "ap2 crit1 haste1", "agi"),
        ("shoulder", "the Sky-Root", ("str_int_ranged", "pet_hybrid"), "sp2 str1 haste1", "int"),
        ("legs", "the Heartwood", ("str_tank",), "sta2 armor1 str1", "def"),
        ("legs", "the Sap-Tender", ("healer",), "hp2 mp5 1 haste1", "int"),
    ]),
    "aetherians": ("Annotated by the House of the Patient Lens, in three colours.", [
        ("shoulder", "the Patient Lens", ("caster", "int_melee"), "arcane1 frost1 hit1", "scrit"),
        ("shoulder", "the Cloudstrider", ("agi_int_melee", "agi_int_ranged"), "ap1 sp1 agi2", "haste"),
        ("legs", "the Scholar-Knight", ("str_int_melee",), "ap1 sp1 str1 crit1", "int"),
        ("legs", "the Upper Air Familiar", ("pet_caster",), "sp2 pet1 haste1", "int"),
    ]),
    "everlook": ("Kept by the stove so the ink doesn't freeze.", [
        ("shoulder", "the Trapper's Wolf", ("pet_phys",), "ap2 pet1 sta1", "agi"),
        ("shoulder", "the Everlook Guard", ("str_tank", "str_int_tank"), "sta2 def2 str1", "parry"),
        ("legs", "the Frostfire Lantern", ("caster",), "frost1 fire1 int1",
         P("on_damage_cast", 10, 4, "Lantern Flare", {"haste": 60})),
        ("legs", "the Hearthfire", ("healer",), "hp2 sta2", "mp5"),
    ]),
    "unbroken_horn": ("Sworn at Eclipsed Taurajo, for the climb up the bluff.", [
        ("shoulder", "Bluff Climber", ("str_melee",), "ap2 str1 haste1", "crit"),
        ("shoulder", "the Eclipse Mender", ("healer",), "hp2 int1 sta1", "spi"),
        ("legs", "the Taurajo Wall", ("str_int_tank",), "sta2 int1 block1", "def"),
        ("legs", "the Gloomwalker", ("caster",), "shadow1 holy1 haste1", "int"),
    ]),
    "thorium_brotherhood": ("Etched by a Brotherhood smith, checked by an Icelandic engineer.", [
        ("shoulder", "the Vent Rune", ("caster",), "fire1 frost1 pen1", "scrit"),
        ("shoulder", "Thorium Plating", ("str_tank",), "sta2 armor2", "block"),
        ("legs", "the Brotherhood Smith", ("str_melee",), "ap1 str1 crit1 sta1", "hit"),
        ("legs", "the Engineer's Remote", ("pet_phys",), "ap1 agi1 pet2", "pethp"),
    ]),
    "nine_banners": ("Stitched with horsehair, and blessed under an eagle.", [
        ("shoulder", "the Eagle Rider", ("agi_ranged", "pet_phys"), "ap1 agi2 hit1", "crit"),
        ("shoulder", "the Steppe Shaman", ("healer",), "hp2 spi1 haste1", "mp5"),
        ("legs", "the Khan's Charge", ("str_melee",), "ap3 str1",
         P("on_weapon_swing", 10, 3, "Thundering Hooves", {"haste": 60})),
        ("legs", "the Felt Wall", ("agi_tank",), "agi1 sta2 def1", "dodge"),
    ]),
    "the_unjoined": ("Scratched by each of them in turn, so no two lines of it match.", [
        ("shoulder", "the First Person", ("caster", "int_melee"), "sp2 int1 hit1", "scrit"),
        ("shoulder", "the Shut Door", ("str_tank",), "armor2 sta1 parry1", "str"),
        ("legs", "the Kept Stone", ("healer",), "hp1 spi2 haste1", "mp5"),
        ("legs", "the Long Run", ("agi_melee", "agi_ranged"), "agi2 ap1 sta1", "crit"),
    ]),
    "the_long_hunt": ("Burnt in at the lodge fire, in a hand from no year that you know.", [
        ("shoulder", "the Tracker's Patience", ("agi_melee", "agi_ranged"), "ap1 agi1 hit1 crit1", "haste"),
        ("shoulder", "the Lodge Fire", ("healer",), "hp2 int2 mp5 1", "spi"),
        ("legs", "the Doorwarden", ("str_tank",), "sta2 def1 block1", "str"),
        ("legs", "the Second Look", ("caster", "int_melee"), "sp2 int1 scrit1", "haste"),
    ]),
    "the_revantusk": ("Knotted into a bit of net at Revantusk. You read it with your thumb.", [
        ("shoulder", "the Nineteen", ("healer",), "hp1 spi2 mp5 1", "sta"),
        ("shoulder", "the Cliff Path", ("agi_tank",), "agi1 dodge2 hit1", "sta"),
        ("legs", "the Bean Rows", ("caster", "int_melee"), "sp1 int2 scrit1", "spi"),
        ("legs", "the Boat-Bearer", ("str_melee", "str_tank"), "str2 sta1 hit1", "ap"),
    ]),
    "the_long_table": ("It's a dinner invitation, and there's an enchantment on the back.", [
        ("shoulder", "the First Course", ("str_melee",), "ap1 str2 crit1", "hit"),
        ("shoulder", "the Second Helping", ("pet_phys", "pet_hybrid"), "ap1 pet2 sta1", "agi"),
        ("legs", "the Clean Napkin", ("healer",), "hp1 int2 scrit1", "haste"),
        ("legs", "the Kept Seat", ("str_int_tank", "str_tank"), "sta1 parry2 block1", "def"),
    ]),
    "the_kept_flame": ("Written on candle paper. Hold it up to a light, and then don't hold it any closer.", [
        ("shoulder", "the Long Wick", ("caster",), "fire2 int1 haste1", "scrit"),
        ("shoulder", "the Forty Pockets", ("agi_int_ranged", "agi_int_melee"), "ap1 int2 hit1", "agi"),
        ("legs", "the Seven Flames", ("healer",), "hp2 haste1 scrit1", "spi"),
        ("legs", "the Poured Guard", ("str_tank",), "armor2 def1 str1", "sta"),
    ]),
    "the_fold": ("It's all in raised stitches. Shut your eyes, and start from the left.", [
        ("shoulder", "the Long Rope", ("healer",), "hp1 int1 spi1 mp5 1", "haste"),
        ("shoulder", "the Listening", ("agi_tank", "agi_melee"), "agi1 sta1 hit2", "dodge"),
        ("legs", "the Bellwether", ("str_tank", "str_melee"), "str1 sta2 crit1", "parry"),
        ("legs", "the First Look", ("caster", "int_melee"), "sp1 spi1 scrit2", "int"),
    ]),
    "the_unclaimed": ("Stitched at Freewater, with no clan's mark anywhere on it.", [
        ("shoulder", "the Deserter's Ride", ("agi_melee", "agi_ranged"), "ap1 agi2 haste1", "crit"),
        ("shoulder", "the Water Carrier", ("healer",), "hp2 int1 mp5 2", "sta"),
        ("legs", "the Unpainted Shaman", ("caster", "str_int_melee"), "sp1 nature2 int1", "scrit"),
        ("legs", "the Unraised Guard", ("str_tank",), "sta2 str1 parry1", "def"),
    ]),
    "deepcallers": ("Rung under the sea before it was sold. It hums when you're near water.", [
        ("shoulder", "the Diver's Knife", ("agi_melee",), "ap1 agi1 hit1 haste1", "crit"),
        ("shoulder", "the Bell-Tone", ("caster", "int_melee"), "arcane1 frost1 spi1", "int"),
        ("legs", "the Salvage Rig", ("str_int_ranged", "str_int_melee"), "sp2 str1 hit1", "int"),
        ("legs", "the Pearl Diver's Lung", ("healer",), "hp2 spi2 mp5 1", "int"),
    ]),
    "oaren": ("It glows softly in the dark, the way the Oaren talk.", [
        ("shoulder", "Speaks-in-Light", ("healer",), "hp3 haste1", "spi"),
        ("shoulder", "the Trench Watch", ("agi_tank",), "agi2 sta2", "dodge"),
        ("legs", "the Coral Gardener", ("pet_hybrid", "pet_caster"), "ap1 sp1 pet1 int1", "pethp"),
        ("legs", "the Slow Tide", ("caster",), "holy1 arcane1 int1",
         P("on_damage_cast", 10, 4, "Lightspeak", {"spell_power": 70})),
    ]),
}
#: Thunvald's eleven (30 Dec 2026, tools/thunvald_factions_data.py), and how much more their scrolls are worth: they go on gear ten to twenty item levels up
if str(ROOT / "tools") not in sys.path:
    sys.path.insert(0, str(ROOT / "tools"))
from thunvald_factions_data import ROWS as _TH  # noqa: E402
DESIGNS.update({fid: R["scrolls"] for fid, R in _TH.items()})
STEP_UP = {fid: 1.0 + (R["ilvl"][1] - 68) * 0.03 for fid, R in _TH.items()}
WORDS = {fid: fid for fid in DESIGNS}


def _costs():
    import sys
    sys.path.insert(0, str(ROOT))
    from world.jewelcrafting import stat_costs
    c = dict(stat_costs())
    c["armor"] = c.get("armor", 1.0) / ARMOR_SCALE
    return c


def _parse(text):
    out = {}
    for tok in text.replace("mp5 ", "mp5:").split():
        if tok.startswith("mp5:"):
            k, w = "mp5", float(tok[4:])
        else:
            n = len(tok.rstrip("0123456789"))
            k, w = tok[:n], float(tok[n:])
        out[ABBR[k]] = out.get(ABBR[k], 0) + w
    return out


def designs():
    """[(faction, index, slot, title, for, blue weights, purple)] for all hundred."""
    return [(fid, i, *row) for fid, (_line, rows) in DESIGNS.items() for i, row in enumerate(rows)]


def mix(weights):
    tot = sum(weights.values())
    return {k: w / tot for k, w in weights.items()}


def stats_for(slot, weights, purple, quality, costs=None, up=1.0):
    """Whole-number stats worth the slot's points. A purple is worth 1.5 times its blue, and every stat the blue has
    grows (at least a point, about 20%); what's left buys the purple's extra stat (Kyle: "purple
    will give more stats than blue and sometimes even an additional stat"), or the proc, or more of the same."""
    costs = costs or _costs()
    pts = LEVEL * 0.36 * 1.3 * SHARES[slot] * up
    m = mix(weights)
    blue = {k: max(1, round(pts * sh / costs.get(k, 1.0))) for k, sh in m.items()}
    if quality != "epic":
        return blue
    if purple is None:
        return {k: max(v + 1, round(pts * EPIC * m[k] / costs.get(k, 1.0))) for k, v in blue.items()}
    import math
    grown = {k: math.ceil(v * GROW - 1e-9) if v * GROW > v + 0.5 else v + 1 for k, v in blue.items()}
    if isinstance(purple, tuple):
        return grown                    # the proc is the rest
    extra = ABBR[purple]
    left = pts * EPIC - sum(v * costs.get(k, 1.0) for k, v in grown.items())
    left = max(left, pts * (EPIC - GROW) * 0.9)        # never a drip: at least most of its share of the points
    grown[extra] = grown.get(extra, 0) + max(1, round(left / costs.get(extra, 1.0)))
    # back on the formula: trim the biggest grown stat, never down to the blue's number
    worth = lambda st: sum(v * costs.get(k, 1.0) for k, v in st.items())
    while worth(grown) - pts * EPIC > 0.5:
        room = [k for k in blue if k != extra and grown[k] > blue[k] + 1]
        if not room:
            break
        k = max(room, key=lambda k: grown[k] * costs.get(k, 1.0))
        grown[k] -= 1
    return grown


#: titles that got plainer ones on 31 Dec 2026. The ids (and so every save and recipe) are still made from the first title.
FIRST = {'Arcane Fire': 'Margin of Error',
         'Grommash': "Grommash's Due",
         'the Bluff Climber': 'Up the Bluff'}


def slug(title):
    title = FIRST.get(title, FIRST.get("the " + title, title))
    return re.sub(r"[^a-z0-9]+", "_", title.lower().replace("the ", "", 1).replace("'", "")).strip("_")


def scroll_id(fid, slot, title, quality):
    base = "inscription" if slot == "shoulder" else "legwrap"
    return f"{base}_{fid}_{slug(title)}" + ("_greater" if quality == "epic" else "")


def scroll_name(slot, title, quality):
    greater = "Greater " if quality == "epic" else ""
    return f"{greater}Inscription of {title}" if slot == "shoulder" else f"{greater}Runic Legwrap of {title}"


def rows():
    """[(faction, slot, title, quality, id)] for every scroll."""
    return [(fid, slot, title, q, scroll_id(fid, slot, title, q))
            for (fid, _i, slot, title, *_r) in designs() for q in ("rare", "epic")]


def _proc(fid, title, purple):
    trig, chance, icd, name, stats, turns = purple
    when = {"on_heal_cast": "Your heals", "on_damage_cast": "Your damaging spells", "on_crit": "Your critical hits",
            "on_weapon_swing": "Your attacks"}[trig]
    from world.jewelcrafting import stat_text
    eid = f"ench_{fid}_{slug(title)}"
    return {"trigger": trig, "chance": chance, "icd": icd,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns,
                             "stat_mods": dict(stats), "on_target": False},
            "describe": f"{when} have a {chance}% chance to grant {name}: {stat_text(stats)} for {turns} turns "
                        f"({icd}-turn cooldown)."}


def shelf_ids(fid, tier):
    q = "rare" if tier == "revered" else "epic"
    return [scroll_id(fid, slot, title, q) for (f, _i, slot, title, *_r) in designs() if f == fid]


def install():
    """Upsert the groups, every faction's scrolls and their shelf entries; clear the earlier pass's. -> scrolls."""
    costs = _costs()
    d = json.loads(ENCH.read_text(encoding="utf-8"))
    d["groups"]["shoulder"] = {"label": "Shoulder", "share": SHARES["shoulder"]}
    d["groups"]["legs"] = {"label": "Legs", "share": SHARES["legs"]}
    md = json.loads(MATS.read_text(encoding="utf-8"))
    mats = md["materials"]
    fd = json.loads(FACS.read_text(encoding="utf-8"))
    keep = {sid for *_r, sid in rows()}
    stale = {k for k, v in d["enchants"].items() if str(v.get("family", "")).startswith("rep_") and k not in keep}
    for k in stale:
        d["enchants"].pop(k, None)
        mats.pop(k, None)
    n = 0
    for (fid, _i, slot, title, for_, blue, purple) in designs():
        weights = _parse(blue)
        f = fd["factions"][fid]
        for q in ("rare", "epic"):
            sid = scroll_id(fid, slot, title, q)
            rec = {"name": scroll_name(slot, title, q), "title": title[4:] if title.startswith("the ") else title,
                   "group": slot, "family": f"rep_{fid}_{slug(title)}", "tier": 6 if q == "epic" else 5,
                   "rank": 2 if q == "epic" else 1, "level": LEVEL, "skill": 1,
                   "stats": stats_for(slot, weights, purple, q, costs, STEP_UP.get(fid, 1.0)),
                   "hybrid": len({"attack_power", "spell_power"} & set(weights)) == 2 or
                             ("intellect" in weights and ("strength" in weights or "agility" in weights)),
                   "faction": fid, "quality": q, "for": list(for_)}
            if fid in _TH:
                rec["needs_zone"] = "Skarhavn"
            if q == "epic" and isinstance(purple, tuple):
                rec["proc"] = _proc(fid, title, purple)
            d["enchants"][sid] = rec
            tier = "exalted" if q == "epic" else "revered"
            where = "shoulders" if slot == "shoulder" else "legs"
            mats[sid] = {"name": rec["name"], "material_type": "enchant_scroll", "profession": "enchanting",
                         "tier": "endgame", "rarity": q,
                         "description": f"{DESIGNS[fid][0]} {f['name']} sells this to those it holds "
                                        f"{tier.title()}. Read it onto your {where} with the Enchant button in your "
                                        f"bags; the scroll is used up.",
                         "stack_limit": 20, "sell_price": SELL[q], "vendor_price": PRICE[(slot, q)],
                         "icon_id": icon_for(slot, weights)}
            n += 1
    for fid, fac in fd["factions"].items():
        for vid, tiers in ((fac.get("rewards") or {}).get("vendor_stock") or {}).items():
            for tier, items in tiers.items():
                items[:] = [i for i in items if i not in stale and i not in LEGACY]
    for fid in DESIGNS:
        stock = fd["factions"][fid].setdefault("rewards", {}).setdefault("vendor_stock", {})
        qm = next(iter(stock))
        for tier in ("revered", "exalted"):
            shelf = stock[qm].setdefault(tier, [])
            shelf += [i for i in shelf_ids(fid, tier) if i not in shelf]
    ENCH.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MATS.write_text(json.dumps(md, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    FACS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return n


#: the scroll's icon by its leading stat (scrolls share icons; these read the role at a glance)
_ICON_BY_STAT = {
    "attack_power": "str", "strength": "str", "agility": "agi", "stamina": "sta", "defense_rating": "sta",
    "dodge_rating": "agi", "parry_rating": "str", "armor": "sta", "block_value": "sta", "intellect": "int",
    "spirit": "spi", "spell_power": "sp", "healing_power": "heal", "mp5": "mp5", "pet_damage_pct": "wild",
    "pet_health_pct": "wild", "hit_rating": "valor", "haste": "agi"}


def icon_for(slot, weights):
    lead = max(weights, key=weights.get)
    kind = _ICON_BY_STAT.get(lead, "sp" if lead.endswith("_spell_power") else "valor")
    group = "bracer" if slot == "shoulder" else "gloves"
    for g in (group, "bracer", "weapon"):
        icon = f"enchant_scroll_{g}_{kind}_greater"
        if icon in _scroll_icons():
            return icon
    return "enchant_scroll_bracer_sta_greater"


_ICONS = None


def _scroll_icons():
    global _ICONS
    if _ICONS is None:
        mats = json.loads(MATS.read_text(encoding="utf-8"))["materials"]
        _ICONS = {v.get("icon_id") for v in mats.values() if v.get("material_type") == "enchant_scroll"}
    return _ICONS


if __name__ == "__main__":
    print(f"faction enchants: {install()} scrolls across {len(DESIGNS)} factions")
