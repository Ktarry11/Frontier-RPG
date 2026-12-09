#!/usr/bin/env python3
"""The Black Ordu, the Burning Steppes' home-brew dungeon: creatures, fighting kits, encounter tables, zone levels and
boss loot. Idempotent.

    PYTHONPATH=. python3 tools/build_black_ordu_content.py

The maps are tools/handbuilt_black_ordu.py; the rules each boss plays by are combat/encounters/black_ordu.py; the lore
is data/atlas/lore.json. Kyle, 9 Dec 2026: a home-brew dungeon for the Nine Banners' rep, "11 boss 2 floor dungeon",
55-58.

    THE BLACK ORDU      Ongar the Herd-Burner 55 | Mother Saran, the Felt-Presser 55 | Arslan the Black Bow 56 |
                        Burnfeather 56 | Tulga the Black Drum 57 | Khan Temir of the Tenth Banner 57 (the floor's last)
    THE KILN BELOW      Pyrestoker Vaegrim 57 | Ashmaw the Broodguard 58 | The Remade 58 |
                        Altani, the Dragon's Voice 58 | Ghazrath the Patient 58 (the last)

THE NUMBERS are the Drowned Palace's and Winterspring's (the 54-60 band): boss basic 10L - 200, trash basic 4L - 10,
boss health 2.5 a boss and 2.8 the last of a floor. Every boss carries something dangerous
(tools/qa_dungeon_boss_turns.py).

LOOT. Four items a boss, item level = boss level + 3, spread over every armour type and the six stat templates.

REPUTATION. Every boss kill pays the Nine Banners (tools/build_nine_banners.py writes the faction's dungeon_rep).

SPRITES. The bosses and the Tenth Banner Rider are Kyle's BO1 and BO2 (9 Dec 2026); the rest of the trash borrows the
bandit set, the burning deathcharger and the black flight's art.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff, loot_audit)
from tools.build_plaguelands_dungeons_content import opener, stun_hit, shell, heal, hit_with  # noqa: E402
from tools import handbuilt_black_ordu as O  # noqa: E402

LOOT = ROOT / "data/loot/black_ordu_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
F1, F2 = O.ORDU, O.KILN
ZONE_LEVELS = {F1: [55, 57], F2: [57, 58]}


def B(level):
    return 10 * level - 200


def T(level):
    return 4 * level - 10


#: name -> (template, lo, hi, boss multiplier or None, sprite, floors it walks)
ROSTER = {
    # ---- the ordu: the Tenth Banner's riders, their steeds and their hounds
    "Tenth Banner Rider":         ("humanoid_warrior", 55, 57, None, "bo_tenth_banner_rider", (F1,)),
    "Tenth Banner Bowman":        ("humanoid_ranged", 55, 57, None, "bandit_human_3", (F1,)),
    "Tenth Banner Felt-Burner":   ("humanoid_caster", 55, 57, None, "cultist_robed_5", (F1,)),
    "Black-Branded Steed":        ("beast_fast", 55, 56, None, "strat_deathcharger", (F1,)),
    "Ordu Ash Hound":             ("beast_fast", 55, 57, None, "worg_5", (F1,)),
    "Ongar the Herd-Burner":      ("humanoid_warrior", 55, 55, 2.5, "bo_ongar_the_herd_burner", (F1,)),
    "Mother Saran, the Felt-Presser": ("humanoid_caster", 55, 55, 2.5, "bo_mother_saran", (F1,)),
    "Arslan the Black Bow":       ("humanoid_ranged", 56, 56, 2.5, "bo_arslan_the_black_bow", (F1,)),
    "Burnfeather":                ("beast_fast", 56, 56, 2.5, "bo_burnfeather", (F1,)),
    "Tulga the Black Drum":       ("humanoid_caster", 57, 57, 2.5, "bo_tulga_the_black_drum", (F1,)),
    "Khan Temir of the Tenth Banner": ("humanoid_warrior", 57, 57, 2.8, "bo_khan_temir", (F1,)),
    # ---- the kiln: the dragons who dug it, and what they made
    "Half-Remade Rider":          ("humanoid_warrior", 57, 58, None, "bandit_human_1", (F2,)),
    "Kiln Dragonspawn":           ("humanoid_warrior", 57, 58, None, "black_dragonspawn", (F2,)),
    "Brood Flamecaller":          ("humanoid_caster", 57, 58, None, "black_flamecaller", (F2,)),
    "Kiln Whelp":                 ("beast_fast", 57, 58, None, "black_whelp", (F2,)),
    "Clutch Drake":               ("beast_large", 58, 58, None, "black_drake", (F2,)),
    "Pyrestoker Vaegrim":         ("humanoid_warrior", 57, 57, 2.5, "bo_pyrestoker_vaegrim", (F2,)),
    "Ashmaw the Broodguard":      ("beast_large", 58, 58, 2.5, "bo_ashmaw_the_broodguard", (F2,)),
    "The Remade":                 ("humanoid_warrior", 58, 58, 2.5, "bo_the_remade", (F2,)),
    "Altani, the Dragon's Voice": ("humanoid_caster", 58, 58, 2.5, "bo_altani", (F2,)),
    "Ghazrath the Patient":       ("beast_large", 58, 58, 2.8, "bo_ghazrath_the_patient", (F2,)),
}
BOSSES = [n for n, r in ROSTER.items() if r[3]]
FINALS = {F1: "Khan Temir of the Tenth Banner", F2: "Ghazrath the Patient"}


def summon(name, creature, cooldown, max_alive, max_casts):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": max_alive, "max_casts": max_casts})


def phase(name, level, school="physical", hp=0.35, pct=40):
    return dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                self_only=True, hp_below=hp, stat_mods={"attack_power": int(B(level) * pct / 100)})


def last_gasp(name, level, school="physical", mult=1.6):
    return dict(dmg(name, int(B(level) * mult), cooldown=99, school=school, is_aoe=True), hp_below=0.3)


def boss_kit(level, school, basic, second, heavy, spread, mechanic, phase_name, *, signature, aoe=True, extra=()):
    b = B(level)
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.68), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.36), 5, 4, school=school))
    if mechanic:
        kit.append(mechanic)
    kit.extend(extra)
    kit.extend(signature)
    kit.append(phase(phase_name, level, school))
    return kit


def kits():
    k = {}
    t = T
    # ---- the ordu's trash
    k["Tenth Banner Rider"] = [dmg("Sabre Cut", t(57) + 2), dmg("Ride Them Down", int(t(57) * 0.9), cooldown=3),
                               debuff("Trampled", 5, 3, {"armor": -120})]
    k["Tenth Banner Bowman"] = [dmg("Horn Bow", t(57)), dmg("Volley From the Saddle", int(t(57) * 0.64), cooldown=5,
                                                           is_aoe=True),
                                dot("Burning Arrow", int(t(57) * 0.26), 3, 3, school="fire", dispel_type="magic")]
    k["Tenth Banner Felt-Burner"] = [dmg("Ember Toss", t(57), school="fire"),
                                     dmg("Smouldering Felt", int(t(57) * 0.64), cooldown=5, school="fire", is_aoe=True),
                                     heal("Ash Poultice", int(t(57) * 1.4), school="fire")]
    k["Black-Branded Steed"] = [dmg("Burning Hooves", t(56) + 4, school="fire"),
                                dmg("Rear and Kick", int(t(56) * 0.9), cooldown=3),
                                stun_hit("Bowled Over", int(t(56) * 0.6), cooldown=6)]
    k["Ordu Ash Hound"] = [dmg("Ash-Caked Bite", t(57)), dot("Torn Hamstring", int(t(57) * 0.26), 3, 3,
                                                             dispel_type="bleed"),
                           buff("Pack Howl", 6, 3, {"attack_power": 40})]
    # ---- the kiln's trash
    k["Half-Remade Rider"] = [dmg("Scaled Fist", t(58)), dmg("Half a Dragon's Breath", int(t(58) * 0.64), cooldown=5,
                                                                 school="fire", is_aoe=True),
                              buff("Scales Coming Through", 6, 3, {"armor": 200})]
    k["Kiln Dragonspawn"] = [dmg("Kiln Hammer", t(58)), dmg("Cleave", int(t(58) * 0.64), cooldown=5, is_aoe=True),
                             stun_hit("Pinned to the Anvil", int(t(58) * 0.6), cooldown=6)]
    k["Brood Flamecaller"] = [dmg("Flame Bolt", t(58), school="fire"),
                              dot("Brood Fire", int(t(58) * 0.26), 4, 3, school="fire", dispel_type="magic"),
                              debuff("Soot in the Lungs", 5, 3, {"haste": -15}, school="fire")]
    k["Kiln Whelp"] = [dmg("Snap", t(57)), dmg("Little Flame", int(t(57) * 0.64), cooldown=5, school="fire",
                                                is_aoe=True),
                       buff("Fed on Embers", 6, 3, {"attack_power": 40})]
    k["Clutch Drake"] = [dmg("Raking Claw", t(58) + 4), dmg("Fire Breath", int(t(58) * 0.7), cooldown=5,
                                                             school="fire", is_aoe=True),
                         dmg("Tail Lash", int(t(58) * 0.9), cooldown=4)]
    # ---- the ordu's bosses
    k["Ongar the Herd-Burner"] = boss_kit(           # brands the herds he steals and rides them against their owners
        55, "fire", "Branding Iron", "Burning Lasso", "Iron to the Hide", "Stampede",
        hit_with("Branded", int(B(55) * 0.7), {"healing_power": -40}, 3, school="fire", cooldown=5),
        "The Whole Herd Runs",
        extra=[summon("Bring Me a Horse", "Black-Branded Steed", 5, 2, 4)],
        signature=[dmg("Ride Them Down", int(B(55) * 1.2), cooldown=6, is_aoe=True),
                   last_gasp("Every Horse in the Lines", 55, "physical")])
    k["Mother Saran, the Felt-Presser"] = boss_kit(  # presses black felt from ash and wraps people in it
        55, "fire", "Felting Rod", "Ash Cloud", "Press", "Smoulder",
        hit_with("Wrapped in Felt", int(B(55) * 0.7), {"haste": -15, "spell_power": -40}, 3, school="fire",
                 cooldown=5),
        "The Felt Takes Fire",
        extra=[heal("Grandmother's Poultice", int(B(55) * 1.2), cooldown=6, school="fire")],
        signature=[dmg("A Whole Roll Alight", int(B(55) * 1.3), cooldown=6, school="fire", is_aoe=True),
                   dot("Felt Burns Slow", int(B(55) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Arslan the Black Bow"] = boss_kit(            # the Tenth Banner's best shot, who taught the burners to aim
        56, "physical", "Horn Bow", "Aimed Shot", "Through the Throat", "Volley",
        stun_hit("Pinned", int(B(56) * 0.7), cooldown=6),
        "The Last Quiver",
        extra=[debuff("Marked From the Saddle", 5, 3, {"dodge_rating": -20})],
        signature=[dmg("Rain of Black Arrows", int(B(56) * 1.2), cooldown=6, is_aoe=True),
                   dot("Barbed", int(B(56) * 0.5), 5, 4, dispel_type="bleed")])
    k["Burnfeather"] = boss_kit(                     # the Khan's eagle, which the dragons set alight and which lived
        56, "fire", "Burning Talons", "Stoop", "Carried Off", "Wings of Fire",
        stun_hit("Knocked Flat", int(B(56) * 0.7), cooldown=6, school="fire"),
        "She Won't Land",
        extra=[shell("Too High to Reach", 6, 3, int(B(56) * 1.3), school="fire")],
        signature=[dmg("Firestorm From Above", int(B(56) * 1.2), cooldown=6, school="fire", is_aoe=True),
                   dmg("Talons Through the Back", int(B(56) * 2.0), cooldown=6, school="fire")])
    k["Tulga the Black Drum"] = boss_kit(            # the shaman who drummed the dragons down and made the bargain
        57, "shadow", "Drumstick", "Black Beat", "The Sky Answers", "Dragon Rhythm",
        hit_with("Drummed Out", int(B(57) * 0.7), {"haste": -15, "spell_power": -40}, 3, school="shadow",
                 cooldown=5),
        "Faster",
        extra=[heal("Ancestors, Mend Me", int(B(57) * 1.2), cooldown=6, school="shadow")],
        signature=[dmg("The Drum Splits", int(B(57) * 1.3), cooldown=6, school="shadow", is_aoe=True),
                   dmg("The Last Beat", int(B(57) * 2.0), cooldown=6, school="shadow")])
    k["Khan Temir of the Tenth Banner"] = boss_kit(  # the khan who took the bargain, and rides for it
        57, "physical", "Khan's Sabre", "Charge", "Cut Down", "Riders, Wheel",
        stun_hit("Ridden Over", int(B(57) * 0.75), cooldown=6),
        "For the Herds",
        extra=[summon("Riders, To Me", "Tenth Banner Rider", 5, 2, 4),
               hit_with("Khan's Judgement", int(B(57) * 0.7), {"healing_power": -60, "haste": -10}, 3, cooldown=5)],
        signature=[dmg("The Tenth Banner Rides", int(B(57) * 1.3), cooldown=6, is_aoe=True),
                   dmg("Khan's Verdict", int(B(57) * 2.0), cooldown=6),
                   last_gasp("Burn the Ordu Down", 57, "fire", mult=1.7)])
    # ---- the kiln's bosses
    k["Pyrestoker Vaegrim"] = boss_kit(              # keeps the kiln hot and the branding irons hotter
        57, "fire", "Stoking Bar", "Rake the Coals", "Hammer Blow", "Bellows",
        stun_hit("Held to the Iron", int(B(57) * 0.7), cooldown=6, school="fire"),
        "Hotter",
        extra=[shell("Kiln-Fired Scales", 6, 3, int(B(57) * 1.3), school="fire")],
        signature=[dmg("Open the Kiln", int(B(57) * 1.2), cooldown=6, school="fire", is_aoe=True),
                   dot("Branding", int(B(57) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Ashmaw the Broodguard"] = boss_kit(           # guards the eggs; the eggs answer him
        58, "fire", "Bite", "Tail Sweep", "Crushing Jaws", "Brood Breath",
        stun_hit("Swept Off Your Feet", int(B(58) * 0.75), cooldown=6),
        "For the Clutch",
        extra=[summon("Hatch", "Kiln Whelp", 6, 1, 3)],
        signature=[dmg("Fire Down the Cells", int(B(58) * 1.2), cooldown=6, school="fire", is_aoe=True),
                   dmg("Broodguard's Bite", int(B(58) * 2.0), cooldown=6)])
    k["The Remade"] = boss_kit(                      # a Nine Banners rider the Tenth sold to the kiln, made into this
        58, "physical", "Scaled Fist", "Half-Remembered Sabre", "Rending Claws", "Wings That Don't Work",
        hit_with("Scale Rot", int(B(58) * 0.7), {"armor": -200}, 3, cooldown=5),
        "What's Left of Him",
        extra=[heal("The Kiln Closes the Wounds", int(B(58) * 1.2), cooldown=6, school="fire")],
        signature=[dmg("Dragon's Breath, Badly", int(B(58) * 1.3), cooldown=6, school="fire", is_aoe=True),
                   dmg("He Remembers the Sabre", int(B(58) * 2.0), cooldown=6),
                   last_gasp("Burns Out", 58, "fire")])
    k["Altani, the Dragon's Voice"] = boss_kit(      # the Khan's wife, who speaks for Ghazrath and speaks in fire
        58, "fire", "Fire on the Tongue", "Spoken Flame", "The Dragon Says", "Word of Burning",
        hit_with("Silenced by Smoke", int(B(58) * 0.7), {"haste": -15, "spell_power": -40}, 3, school="fire",
                 cooldown=5),
        "She Stops Translating",
        extra=[heal("He Keeps Me", int(B(58) * 1.2), cooldown=6, school="fire")],
        signature=[dmg("Every Word Burns", int(B(58) * 1.3), cooldown=6, school="fire", is_aoe=True),
                   dot("Words in the Wound", int(B(58) * 0.5), 5, 4, school="fire", dispel_type="magic")])
    k["Ghazrath the Patient"] = boss_kit(            # the black dragon who made the bargain and has waited ever since
        58, "fire", "Claw", "Wing Buffet", "Crushing Bite", "Fire Breath",
        stun_hit("Pressed Into the Ash", int(B(58) * 0.75), cooldown=6),
        "The Patience Ends",
        extra=[summon("Brood, Come", "Clutch Drake", 5, 1, 3),
               hit_with("Terms of the Bargain", int(B(58) * 0.7), {"healing_power": -60, "haste": -10}, 3,
                        school="fire", cooldown=5)],
        signature=[dmg("The Whole Steppe Burns", int(B(58) * 1.3), cooldown=6, school="fire", is_aoe=True),
                   dmg("Ghazrath's Due", int(B(58) * 2.0), cooldown=6, school="fire"),
                   last_gasp("I Can Wait Longer Than You", 58, "fire", mult=1.8)])
    return k


#: boss -> [(item, slot, suffix, (a|w, type) or None, stat template)], four each, spread over every type
POOLS = {
    "Ongar the Herd-Burner": [
        ("Ongar's Branding Iron", "main_hand", "of the Bear", ("w", "mace_1h"), "str_physical"),
        ("Horse-Line Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Stolen-Herd Wristwraps", "wrist", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Brand-Scarred Coif", "head", "of the Wolf", ("a", "mail"), "agi_int_hybrid")],
    "Mother Saran, the Felt-Presser": [
        ("Saran's Felting Rod", "main_hand", "of the Sorcerer", ("w", "staff"), "int_caster"),
        ("Black Felt Mantle", "shoulder", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Press-Weight Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Ash-Pressed Band", "ring", "of the Tiger", None, "agi_physical")],
    "Arslan the Black Bow": [
        ("The Black Bow", "ranged", "of the Tiger", ("w", "bow"), "agi_physical"),
        ("Archer's Saddle Leggings", "legs", "of the Hunt", ("a", "mail"), "agi_int_hybrid"),
        ("Draw-Hand Bracers", "wrist", "of the Gorilla", ("a", "plate"), "str_int_hybrid"),
        ("Fletcher's Black Cowl", "head", "of the Sorcerer", ("a", "cloth"), "int_caster")],
    "Burnfeather": [
        ("Burnfeather's Talon", "main_hand", "of the Monkey", ("w", "dagger"), "agi_physical"),
        ("Singed Plume Cloak", "back", "of the Prophet", None, "spi_healer"),
        ("Eagle-Mews Boots", "feet", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Falconer's Glove", "hands", "of the Invoker", ("a", "cloth"), "int_caster")],
    "Tulga the Black Drum": [
        ("Tulga's Black Drum", "off_hand", "of the Prophet", ("w", "tome"), "spi_healer"),
        ("Drum-Skin Vest", "chest", "of the Wolf", ("a", "leather"), "agi_int_hybrid"),
        ("Rhythm-Bound Girdle", "waist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Bargain-Struck Pendant", "neck", "of the Invoker", None, "int_caster")],
    "Khan Temir of the Tenth Banner": [
        ("Khan Temir's Sabre", "main_hand", "of the Tiger", ("w", "sword_1h"), "agi_physical"),
        ("Tenth Banner Warplate", "chest", "of the Champion", ("a", "plate"), "str_physical"),
        ("Robe of the Black Ordu", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Signet of the Tenth Banner", "ring", "of the Prophet", None, "spi_healer")],
    "Pyrestoker Vaegrim": [
        ("Vaegrim's Stoking Bar", "main_hand", "of the Bear", ("w", "polearm"), "str_physical"),
        ("Kiln-Tender's Gloves", "hands", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Coal-Raked Leggings", "legs", "of the Owl", ("a", "cloth"), "spi_healer"),
        ("Bellows-Hide Belt", "waist", "of the Wolf", ("a", "leather"), "agi_int_hybrid")],
    "Ashmaw the Broodguard": [
        ("Broodguard's Bulwark", "off_hand", "of the Gladiator", ("w", "shield"), "str_physical"),
        ("Eggshell Circlet", "head", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Cell-Warden Spaulders", "shoulder", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Clutch-Warmed Choker", "neck", "of the Gorilla", None, "str_int_hybrid")],
    "The Remade": [
        ("The Half-Remembered Sabre", "main_hand", "of the Champion", ("w", "sword_2h"), "str_physical"),
        ("Scale-Through Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_int_hybrid"),
        ("Remade Rider's Treads", "feet", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Ninth Banner Keepsake", "neck", "of the Prophet", None, "spi_healer")],
    "Altani, the Dragon's Voice": [
        ("Altani's Tongue of Fire", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Voice-Bearer's Vestments", "chest", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Smoke-Woven Gloves", "hands", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Khatun's Girdle", "waist", "of the Gorilla", ("a", "plate"), "str_int_hybrid")],
    "Ghazrath the Patient": [
        ("Ghazrath's Patience", "main_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Bargain-Hall Mantle", "shoulder", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Scale of the Long Wait", "chest", "of the Wolf", ("a", "mail"), "agi_int_hybrid"),
        ("Terms Written in Ash", "ring", "of the Owl", None, "spi_healer")],
}


def build_loot():
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out, rows, moved = {}, [], 0
    for b, items in POOLS.items():
        ilvl = ROSTER[b][2] + 3
        built = []
        for (name, slot, suffix, typ, template) in items:
            kw = {}
            if typ and typ[0] == "a":
                kw["armor_type"] = typ[1]
            elif typ:
                kw["weapon_type"] = typ[1]
            d = make(name, slot, suffix, ilvl, "", **kw)
            d.pop("flavor_text", None)
            d["stat_template"] = template
            d["item_id"] = "bo_" + kit_slug(name)
            r = budget_ratio(d)
            if r is not None and not 0.65 <= r <= 1.45:
                fit_to_curve(d)
                moved += 1
            built.append(d)
            rows.append((name, slot, "weapon" if typ and typ[0] == "w" else "armor", typ[1] if typ else None,
                         template))
        out[b] = built
    return out, rows, moved


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("black_ordu_boss_loot.json"):
            continue
        names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
    return names


def check(k, loot):
    bad = []
    if set(k) != set(ROSTER):
        bad.append(f"kits and roster differ: {sorted(set(k) ^ set(ROSTER))}")
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    if len(BOSSES) != 11:
        bad.append(f"{len(BOSSES)} bosses; Kyle asked for eleven")
    for fl in O.FLOORS:
        placed = set(O.BOSSES[fl])
        ours = {n for n in BOSSES if fl in ROSTER[n][5]}
        if placed != ours:
            bad.append(f"{fl}: bosses on the map {sorted(placed)} differ from the roster {sorted(ours)}")
        on_map = {m for p in O._trash(fl) for (_x, _y, m, _l) in p}
        theirs = {n for n, r in ROSTER.items() if fl in r[5] and not r[3]}
        if on_map - theirs:
            bad.append(f"{fl}: trash on the map that isn't this floor's: {sorted(on_map - theirs)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, (_t, lo_, hi_, _m, sprite, _f) in ROSTER.items():
        prior = existing.get(name)
        if prior and prior.get("level_range") != [lo_, hi_]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite}.png").exists():
            bad.append(f"{name}'s sprite {sprite} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != r[4]:
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {r[4]}")
    return bad


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def main():
    for fl in O.FLOORS:
        O.build_floor(fl)
    k = kits()
    loot, rows, moved = build_loot()
    bad = check(k, loot)
    problems = loot_audit(rows)
    if bad or problems:
        print("FAILED - fix the data, not the check:")
        for b in bad + problems:
            print("  -", b)
        return 1
    creatures = {}
    for name, (template, lo, hi, mult, _s, _f) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in k.items()}, "ability_kits.json")

    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    caves = enc["zones"].setdefault(O.REGION, {"name": O.REGION}).setdefault("caves", {})
    for fl in O.FLOORS:
        caves[fl] = {"name": fl, "creatures": {n: (0 if r[3] else 4) for n, r in ROSTER.items() if fl in r[5]}}
    _write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update(ZONE_LEVELS)
    _write(LEVELS, lv, raw)
    out = {"_notes": ("Boss loot for the Black Ordu (55-58), the Burning Steppes' home-brew dungeon, two floors off the "
                      "West Steppes. ONE item per kill from the boss's four; item_level = boss level + 3. Hand-authored "
                      "in tools/build_black_ordu_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import os
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items "
          f"({moved} put on the item curve)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
