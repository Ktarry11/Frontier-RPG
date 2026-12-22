#!/usr/bin/env python3
"""Silithus's two dungeons: creatures, kits, encounter tables, zone levels, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_silithus_deeps_content.py [--dry]

docs/silithus_brief.md. The maps are tools/handbuilt_silithus_deeps.py and the fights combat/encounters/silithus_deeps.py.
Tin Tamat (58-60) has six bosses and one more on heroic; the Hive's Throat (60 only) has seven over two floors, and one more. Bosses at x2.5, a dungeon's
last at x2.8. LOOT: one item a kill from the boss's four at its level + 3, no stat line more than twice in a dungeon. On
heroic both pay item level 69 (world/heroic.py; Kyle, 22 Dec 2026: "Heroic Ilvl 69 to match water zone").

After this: tools/build_silithus_all.py, which runs it in its place.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_dire_maul_content as DMC  # noqa: E402  (the kit helpers and the loot shorthands)
from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools import handbuilt_silithus_deeps as UD  # noqa: E402
from tools.build_plaguelands_dungeons_content import heal  # noqa: E402
from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg, dot, debuff, buff)
from tools.build_tempest_openworld import enrage, stun  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402

LOOT = ROOT / "data/loot/silithus_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
TA, TH, MO = UD.TOWN, UD.THROAT, UD.MOUTHS
ALL = UD.FLOORS
FINALS = {f: UD.PLAN[f]["final"] for f in ALL}
HEROIC_ONLY = ("The Understudy", "Ninth-of-Many")
W, HR, B, BF, BL = "humanoid_warrior", "humanoid_rogue", "elemental_bruiser", "beast_fast", "beast_large"
C = "humanoid_caster"

#: name -> (template, lo, hi, boss multiplier or None, sprite, kit shape, school, [ability names], where it lives)
TRASH = {
    "Tamat Neighbour": (HR, 58, 60, None, "si_borrowed_man", "beast", "nature", ["Shake Hands", "How Are the Children", "Stay for Supper"], (TA,)),
    "Tamat Watchman": (W, 58, 60, None, "si_borrowed_guard", "bruiser", "physical", ["Wrong End of the Spear", "Nothing to See", "Moved Along"], (TA,)),
    "Floorboard Scuttler": (BF, 58, 60, None, "si_scuttler", "beast", "nature", ["Nip", "Out From Under the Boards", "Itch"], (TA,)),
    "Prize Pupil": (BF, 59, 60, None, "si_scuttler", "beast", "physical", ["Me, Me, Pick Me", "Know the Answer", "Sharp Pencil"], (TA,)),
    "Tamat Houseguest": (C, 59, 60, None, "si_borrowed_man", "caster", "shadow", ["Lovely Home", "What a Lot of Rooms", "We Couldn't Possibly"], (TA,)),
    "Sand-Drowned Drift": (B, 58, 60, None, "si_haboob", "bruiser", "nature", ["Falling Sand", "Through the Roof", "Mouthful of Dune"], (TA,)),
    "Throat Digger": (BL, 60, 60, None, "si_digger", "bruiser", "physical", ["Spade Claw", "Wider, Wider", "Dug Out From Under"], (TH, MO)),
    "Throat Shieldhead": (BL, 60, 60, None, "si_shieldhead", "bruiser", "physical", ["Flat of the Head", "Shut", "Stay Shut"], (TH, MO)),
    "Throat Spitter": (BL, 60, 60, None, "si_spitter", "beast", "nature", ["Spit", "We Saved You Some", "Still Warm"], (TH, MO)),
    "Throat Wasp": (BF, 60, 60, None, "si_wasp", "beast", "nature", ["Sting", "Darting Sting", "Swelling Venom"], (TH, MO)),
    "Throat Longleg": (BF, 60, 60, None, "si_longleg", "beast", "physical", ["Pinprick Foot", "Down the Wall", "Stuck Through"], (TH, MO)),
    "Word-Carrier": (BF, 60, 60, None, "si_scuttler", "caster", "shadow", ["One Word", "The Same Word", "Said Too Often"], (TH, MO)),
}
ADDS = {}
BOSSES_ROSTER = {
    "The Night Watch": (W, 59, 59, 2.5, "si_borrowed_guard", "boss", "physical", ["Butt of the Spear"], (TA,)),
    "Fair Price": (HR, 59, 59, 2.5, "si_borrowed_man", "boss", "nature", ["Slab of Salt"], (TA,)),
    "The Teacher": (BL, 60, 60, 2.5, "si_boss_teacher", "boss", "shadow", ["Pointing Claw"], (TA,)),
    "The Thing in the Well": (BL, 60, 60, 2.5, "si_boss_well", "boss", "nature", ["Wet Stone"], (TA,)),
    "Eight O'Clock": (BL, 60, 60, 2.5, "si_longleg", "boss", "physical", ["Clapper"], (TA,)),
    "The Mayor of Tin Tamat": (BL, 60, 60, 2.8, "si_boss_mayor", "boss", "physical", ["Firm Handshake"], (TA,)),
    "The Understudy": (HR, 60, 60, 2.5, "si_borrowed_man", "boss", "shadow", ["Your Own Move"], (TA,)),
    "Doorkeeper Ikkat": (BL, 60, 60, 2.5, "si_shieldhead", "boss", "physical", ["Slam"], (TH,)),
    "Amberheart": (BL, 60, 60, 2.5, "si_boss_crystal", "boss", "arcane", ["Amber Scythe"], (TH,)),
    "Aunt Many-Knees": (BL, 60, 60, 2.5, "si_longleg", "boss", "physical", ["Kiss on the Cheek"], (TH,)),
    "Clerk Ossik": (BL, 60, 60, 2.5, "si_digger", "boss", "shadow", ["Inky Spade"], (TH,)),
    "The Low Note": (BF, 60, 60, 2.5, "si_wasp", "boss", "nature", ["Long Needle"], (TH,)),
    "Swallower Uzzit": (BL, 60, 60, 2.5, "si_spitter", "boss", "nature", ["Swollen Throat"], (MO,)),
    "The Throat": (BL, 60, 60, 2.8, "si_boss_throat", "boss", "shadow", ["Nearest Mouth"], (MO,)),
    "Ninth-of-Many": (BL, 60, 60, 2.5, "si_caller", "boss", "nature", ["Broken Pipe"], (MO,)),
}
ROSTER = {**TRASH, **ADDS, **BOSSES_ROSTER}
BOSSES = list(BOSSES_ROSTER)


def lives_in(name):
    return ROSTER[name][8]


def sprite(name):
    return ROSTER[name][4]


def boss_kit(name):
    """Each boss's own kit. The script's mechanics come on top; no kit name repeats a mechanic's."""
    lvl = ROSTER[name][2]
    b = GCC.B(lvl)
    basic, s = ROSTER[name][7][0], ROSTER[name][6]

    def hit(n, x, cd, sc=None, aoe=False):
        kw = {"school": sc} if sc else {}
        return dmg(n, int(b * x), cooldown=cd, is_aoe=True, **kw) if aoe else dmg(n, int(b * x), cooldown=cd, **kw)

    def bleed(n, sc=None, kind="bleed"):
        return dot(n, int(b * .3), 4, 3, dispel_type=kind, **({"school": sc} if sc else {}))

    def last_stand(n, x, sc=None):
        return dict(hit(n, x, 99, sc, True), hp_below=0.25)

    def call(ability, creature, casts=4):
        return dict(name=ability, kind="summon", amount=0, cooldown=6, mana_cost=0,
                    summon={"name": creature, "template": ROSTER[creature][0], "kit": kit_slug(creature), "count": 1,
                            "level_offset": -1, "max_alive": 2, "max_casts": casts})

    K = {
        "The Night Watch": [hit("Halt, Friend", 1.5, 4), hit("Lantern in the Face", .6, 5, "fire", True),
                            buff("Coat Done Up Wrong", 7, 2, {"armor": 22 * lvl})],
        "Fair Price": [hit("Walk Away, Come Back", 1.5, 4), bleed("Salt in the Cut", "nature", "poison"),
                       hit("Tip Over the Stall", .6, 5, None, True), heal("My Children Will Starve", int(b * 1.1), cooldown=8, school="nature")],
        "The Teacher": [hit("Wrong Answer", 1.6, 4, "shadow"), hit("Chalk Dust", .6, 5, "shadow", True),
                        debuff("Not Good Enough", 6, 2, {"intellect": -2 * lvl}, school="shadow"), enrage("Hands Up, Everybody", int(b * .25))],
        "The Thing in the Well": [hit("Armful of Bucket", 1.6, 4), hit("Splash of Dark Water", .6, 5, "nature", True),
                                  debuff("Cold to the Bone", 6, 2, {"haste": -15}, school="nature"), enrage("They Left It Here", int(b * .25))],
        "Eight O'Clock": [hit("Down the Bell Rope", 1.6, 4), stun("Rung", int(b * .6), cooldown=6),
                          hit("Six Feet on the Stairs", .6, 5, None, True)],
        "The Mayor of Tin Tamat": [hit("Kiss the Chain", 1.6, 4), hit("A Few Short Words", .65, 5, "shadow", True),
                                   stun("Guest of Honour", int(b * .6), cooldown=6), last_stand("Vote of Thanks", 1.5, "shadow")],
        "The Understudy": [hit("You, But Quicker", 1.5, 4), bleed("Your Own Knife"), debuff("Off-Putting", 6, 2, {"attack_power": -2 * lvl}, school="shadow")],
        "Doorkeeper Ikkat": [hit("Wide Swing of the Head", 1.6, 4), hit("Off Its Hinges", .6, 5, None, True),
                             buff("Bolted", 7, 2, {"armor": 22 * lvl})],
        "Amberheart": [hit("Heart of Glass", 1.6, 4, "arcane"), hit("Ringing Facets", .6, 5, "arcane", True), bleed("Chipped"),
                       enrage("Cracked Through", int(b * .25))],
        "Aunt Many-Knees": [hit("Pinch", 1.6, 4), bleed("Heel Through the Foot"), hit("Dance With Me", .6, 5, None, True)],
        "Clerk Ossik": [hit("Pressed Too Hard", 1.5, 4, "shadow"), debuff("Blotted", 6, 2, {"haste": -15}, school="shadow"),
                        hit("Thrown Inkpot", .6, 5, "shadow", True)],
        "The Low Note": [hit("Straight Down", 1.6, 4), bleed("Humming Venom", "nature", "poison"), buff("Hard to Look At", 7, 2, {"dodge": 12})],
        "Swallower Uzzit": [hit("Mouthful of You", 1.6, 4), hit("Brings It Back Up", .6, 5, "nature", True),
                            debuff("Can't Find the Word", 6, 2, {"intellect": -2 * lvl}, school="nature")],
        "The Throat": [hit("Bitten by Nine", 1.6, 4), hit("Breathes Out", .65, 5, "nature", True),
                       stun("Swallowed a Little", int(b * .6), cooldown=6), last_stand("Every Word It Has", 1.5, "shadow")],
        "Ninth-of-Many": [hit("Not Its Own Arm", 1.5, 4), hit("One Long Note", .6, 5, "nature", True),
                          debuff("Out of Tune", 6, 2, {"spirit": -2 * lvl}, school="nature")],
    }[name]
    first = dmg(basic, int(b * 1.2)) if s == "physical" else dmg(basic, int(b * 1.2), school=s)
    return [first] + K


def kit(name):
    if ROSTER[name][3]:
        return boss_kit(name)
    saved = GCC.ALL
    GCC.ALL = {n: (r[0], r[1], r[2], r[3], r[4], r[4], r[5], r[6], r[7]) for n, r in ROSTER.items()}
    try:
        return GCC.kit(name)
    finally:
        GCC.ALL = saved


S, A, I, H, SI, AI = DMC.S, DMC.A, DMC.I, DMC.H, DMC.SI, DMC.AI
a, w = DMC.a, DMC.w
#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "The Night Watch": [
        ("Night Watch Lantern-Shield", "off_hand", "of the Stalwart", w("shield"), S), ("Coat Buttoned to the Wrong Hole", "chest", "of the Falcon", a("leather"), A),
        ("Watchman's Dropped Whistle", "neck", "of the Physician", None, H), ("Gloves With Six Fingers", "hands", "of the Pyre", a("cloth"), I)],
    "Fair Price": [
        ("The Merchant's Thumb", "trinket", "of the Skirmisher", None, A), ("Scale-Weight Mace", "main_hand", "of the Prophet", w("mace_1h"), H),
        ("Salt-Bleached Girdle", "waist", "of the Champion", a("plate"), S), ("Unhappy Customer's Slippers", "feet", "of the Hourglass", a("cloth"), I)],
    "The Teacher": [
        ("The Teacher's Pointer", "ranged", "of the Archmage", w("wand"), I), ("Class Register", "off_hand", "of the Oracle", w("tome"), H),
        ("Chalk-Lined Mantle", "shoulder", "of the Grave", a("cloth"), I), ("Corner-Stander's Boots", "feet", "of the Marksman", a("mail"), A)],
    "The Thing in the Well": [
        ("Well-Rope Cinch", "waist", "of the Grove", a("leather"), H), ("Blue Rag From the Bottom", "back", "of the Quickblade", None, A),
        ("Broken Ring-Stone", "ring", "of the Defender", None, S), ("Well-Frame Greatstaff", "two_hand", "of the Undertow", w("staff"), I)],
    "Eight O'Clock": [
        ("Clapper of the School Bell", "main_hand", "of the Gladiator", w("mace_1h"), S), ("Bell-Tower Treads", "legs", "of the Bandit", a("leather"), A),
        ("Bell-Metal Vambraces", "wrist", "of the Templar", a("plate"), SI), ("Morning Register Ring", "ring", "of the Hierophant", None, H)],
    "The Mayor of Tin Tamat": [
        ("Silver Chain of Tin Tamat", "neck", "of the Vanquisher", None, S), ("The Mayor's Split Robe", "chest", "of the Invoker", a("cloth"), I),
        ("Speech-Giver's Totem", "ranged", "of the Tidecaller", w("totem"), I), ("Ribbon-Cutter", "two_hand", "of the Berserker", w("sword_2h"), S)],
    "The Understudy": [
        ("Face It Was Practising", "trinket", "of the Invoker", None, I), ("Understudy's Second Knife", "main_hand", "of the Duelist", w("dagger"), A),
        ("Borrowed Smile Mask", "head", "of the Restorer", a("leather"), H), ("Rehearsal Hauberk", "chest", "of the Stormcaller", a("mail"), AI)],
    "Doorkeeper Ikkat": [
        ("Ikkat's Forehead", "off_hand", "of the Bulwark", w("shield"), S), ("Hinge-Pin Dirk", "main_hand", "of Rending", w("dagger"), A),
        ("Lintel Pauldrons", "shoulder", "of the Juggernaut", a("plate"), S), ("Threshold Sash", "waist", "of the Swift Hand", a("cloth"), H)],
    "Amberheart": [
        ("Heart of Amber", "trinket", "of the Oracle", None, H), ("Facet-Cut Hood", "head", "of the Witchfire", a("cloth"), I),
        ("Seed-Bed Gauntlets", "hands", "of the Reaver", a("plate"), S), ("Idol of the Planted Ear", "ranged", "of the Hunt", w("idol"), AI)],
    "Aunt Many-Knees": [
        ("Aunt's Longest Shin", "two_hand", "of the Beastmaster", w("polearm"), A), ("Tuck-In Blanket", "back", "of the Lifebloom", None, H),
        ("Many-Kneed Legguards", "legs", "of the Sharpshooter", a("mail"), A), ("Loft-Dust Cuffs", "wrist", "of the Void", a("cloth"), I)],
    "Clerk Ossik": [
        ("Ossik's Copybook", "off_hand", "of the Mind's Eye", w("tome"), I), ("Ink-Stained Wraps", "hands", "of the Phoenix", a("cloth"), H),
        ("Paperweight of Black Resin", "main_hand", "of the Squire", w("mace_1h"), S), ("Crossed-Out Signet", "ring", "of the Necromancer", None, I)],
    "The Low Note": [
        ("Wing-Case Longbow", "ranged", "of the Longbow", w("bow"), A), ("Hum-Proof Helm", "head", "of the Warlord", a("plate"), S),
        ("Bell of Small Wings", "neck", "of the Moon", None, I), ("Smoke-Wing Leggings", "legs", "of the Prophet", a("cloth"), H)],
    "Swallower Uzzit": [
        ("Uzzit's Second Stomach", "waist", "of the Marksman", a("mail"), A), ("Half-Swallowed Hymnal", "off_hand", "of the Restorer", w("tome"), H),
        ("Kept-Word Band", "ring", "of the Hourglass", None, I), ("Gullet-Ridge Sabatons", "feet", "of the Warlord", a("plate"), S)],
    "The Throat": [
        ("The Throat's First Word", "trinket", "of the Soldier", None, S), ("Voicebox of the Hive", "off_hand", "of the Spring Tide", w("tome"), H),
        ("Swallow-Ridge Breastplate", "chest", "of the Crusade", a("plate"), SI), ("Tooth of the Hundredth Mouth", "main_hand", "of the Viper", w("fist_weapon"), A)],
    "Ninth-of-Many": [
        ("Ninth's Broken Pipe", "main_hand", "of the Grove", w("mace_1h"), H), ("Sung-Through Shroud", "back", "of the Maelstrom", None, I),
        ("White-Shell Tunic", "chest", "of the Nightstalker", a("leather"), A), ("Scarf of Its Own", "waist", "of the Longbow", a("mail"), A)],
}

LORE_TEXT = {
    TA: "Tin Tamat stood on the salt road for four hundred years, with a market, a school and a mayor who liked to be asked. It "
        "came through from the Sahara in one piece, and the dune came down on it the same night. The hive found it before the "
        "caravan could dig, and it's been keeping the place open ever since.",
    TH: "All the hives in Silithus used to scream. Now they've got one voice between them, and it's kept down here. The hive "
        "brings it every word it hears. It chews them over, and it sends them back up to be tried out on somebody.",
    MO: "Under the Throat there's another Throat. This is where the words end up, once they've been copied and corrected and "
        "said until they're smooth. The walls are full of mouths, and every one of them's been given one to look after.",
    "The Night Watch": "There was a man who walked the street with a lantern and called out that all was well. The hive kept the "
                       "coat, the lantern and the walk. It's still working on what all is, and on what well is.",
    "Fair Price": "It learned to haggle by listening to Old Akli, and it's good at it. What it's never understood is that you're "
                  "supposed to stop. It'll go on until one of you hasn't got anything left.",
    "The Teacher": "Somebody has to teach the rest of them to talk, and this one's the oldest and the strictest. It found a "
                   "schoolroom with the lesson still up on the wall. It's been setting the same one every morning, and nobody's "
                   "passed.",
    "The Thing in the Well": "It went down for water the night the Unjoined left, and they didn't know it was missing until they'd "
                             "counted. There isn't any water. It's been in the dark by itself for a year, with one word, and it's forgotten "
                             "which one.",
    "Eight O'Clock": "The bell over the school hasn't got a clapper, so something's climbed up inside and does the job itself. It's "
                     "never late. The whole town stands up when it hears it, and so did Moussa Diallo.",
    "The Mayor of Tin Tamat": "A town has a mayor, so the hive made one. It put the fattest of them in the best robe and gave it the "
                              "silver chain. It shakes hands and it makes speeches, and it's truly delighted that you've come. "
                              "It'd like you to stay for good.",
    "The Understudy": "On a heroic run the guest room's door is open, and there's somebody in there practising. It's been watching "
                      "you since the hole in the roof. It's got your walk and it's got your voice, and it only needs the one more look.",
    "Doorkeeper Ikkat": "The hive doesn't build doors, it grows them. Ikkat's been shut for as long as anyone's looked, and it takes "
                        "real pride in it. Broken-Left used to stand beside it.",
    "Amberheart": "They planted the crystals in rows to listen with, and this one was digging in the row when the row grew. It can "
                  "hear everything in Silithus now. It'd give a lot to have five minutes' peace.",
    "Aunt Many-Knees": "She looks after the young ones up in the loft, and she's learned from the caravan that an aunt's a person who "
                       "pinches your cheek and tells you that you've got thin. She means it kindly. She's got a great many knees.",
    "Clerk Ossik": "Every word the hive's ever heard gets written on the wall by Ossik, and then corrected. It's got through nine "
                   "walls. It keeps a separate list for names, and it's asked everybody how to spell yours.",
    "The Low Note": "You'll hear it for a long time before you see it, and then you'll wish that you'd stopped at hearing it. It keeps the "
               "whole hive in time. When it goes up a note, everything in the tunnels moves at once.",
    "Swallower Uzzit": "Some words the hive doesn't want said yet, and it gives them to Uzzit to look after. It keeps them where nobody'd "
                       "go looking. If you lean on it in the wrong place, you'll hear a whole conversation that somebody had last spring.",
    "The Throat": "This is what's been saying hello. It's never seen the sky or walked on the sand, and all it knows about anybody is "
                  "what they've said out there. It's got ten thousand words and it's lonely, and it hasn't got a word for that.",
    "Ninth-of-Many": "On a heroic run you can hear somebody singing at the back. Ninth-of-Many got as far as the edge of the dunes "
                     "before the hive caught it. They've put it back in the voice, and it's been trying to sing one note wrong ever "
                     "since.",
}

RULES_START = "    # SILITHUS'S DUNGEONS (generated by tools/build_silithus_deeps_content.py; do not edit by hand)\n"
RULES_END = "    # END SILITHUS'S DUNGEONS\n"


def write_sprite_rules():
    import re
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        i, j = s.index(RULES_START), s.index(RULES_END) + len(RULES_END)
        s = s[:i] + block + s[j:]
    else:
        s = s.replace("_RULES = [\n", "_RULES = [\n" + block, 1)
    path.write_text(s, encoding="utf-8")


def check(loot):
    bad = []
    if set(POOLS) != set(BOSSES):
        bad.append(f"loot pools and bosses differ: {sorted(set(POOLS) ^ set(BOSSES))}")
    UD.build_all()
    if UD.SKIPPED:
        bad.append(f"props with no floor: {UD.SKIPPED}")
    if set(UD.BOSSES) != set(BOSSES):
        bad.append(f"bosses on the maps differ from the roster: {sorted(set(UD.BOSSES) ^ set(BOSSES))}")
    for n, (f, _x, _y) in UD.BOSSES.items():
        if f not in lives_in(n):
            bad.append(f"{n} stands in {f} but is rostered to {lives_in(n)}")
    if {n for f in ALL for (_x, _y, n) in UD.PLAN[f]["heroic_bosses"]} != set(HEROIC_ONLY):
        bad.append("the maps' heroic-only bosses aren't HEROIC_ONLY")
    if UD.trash_names() ^ set(TRASH):
        bad.append(f"trash on the maps and the roster differ: {sorted(UD.trash_names() ^ set(TRASH))}")
    for f in ALL:
        for p in UD.trash(f):
            if not (4 if f in UD.DUNGEONS else 3) <= len(p) <= 5:
                bad.append(f"a pack of {len(p)} in {f}")
            for (_x, _y, c, lvl) in p:
                if f not in lives_in(c) or not ROSTER[c][1] <= lvl <= ROSTER[c][2]:
                    bad.append(f"{c} at {lvl} in {f} is outside its roster line")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in BOSSES if n not in SCRIPTED]
    for n in BOSSES:
        mech = {m.name for m in getattr(SCRIPTED.get(n), "MECHS", []) if m.kind not in ("fixate", "adds")}
        clash = mech & {x["name"] for x in boss_kit(n)}
        if clash:
            bad.append(f"{n}'s kit shares a name with its mechanics, which silences them: {sorted(clash)}")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    from entities.monster import Monster
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and (prior.get("ability_kit"), prior.get("template")) != (kit_slug(name), r[0]) or \
                prior and abs(prior["level_range"][1] - r[2]) > 2:      # the kit id alone let a namesake through once
            bad.append(f"{name} already exists elsewhere; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name: {n}" for n, c in Counter(names).items() if c > 1]
    import glob
    import re
    others = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if not p.endswith("silithus_boss_loot.json"):
            others.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8", errors="ignore")))
    clash = sorted(set(names) & others)
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    for f in ALL:
        lines = Counter(tuple(sorted({**(i.get("primary_stats") or {}), **(i.get("secondary_stats") or {})}))
                        for b, items in loot.items() if f in lives_in(b) for i in items if i.get("weapon_type") != "shield")
        over = [k for k, c in lines.items() if c > 2]
        if over:
            bad.append(f"{f}: a stat line on more than two pieces: {over}")
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    import importlib
    import creature_sprites
    importlib.reload(creature_sprites)
    loot, rows = build_loot(POOLS, ROSTER, 3, "sid_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} creatures")
        return 1 if bad else 0
    creatures = {}
    for name, (template, lo, hi, mult, *_rest) in ROSTER.items():
        e = {"template": template, "level_range": [lo, hi], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        if name in HEROIC_ONLY:
            e["heroic_only"] = True
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for f in ALL:
        parent = UD.REGION[f]
        caves = enc["zones"].setdefault(parent, {"name": parent}).setdefault("caves", {})
        packs = sorted({m for p in UD.trash(f) for (_x, _y, m, _l) in p})
        order = [n for (_x, _y, n) in UD.PLAN[f]["bosses"] + UD.PLAN[f]["heroic_bosses"]] + \
            [n for n in ADDS if f in lives_in(n)]
        caves[f] = {"name": f, "creatures": {**{n: 4 for n in packs}, **{n: 0 for n in order}}}
    GCC._write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: list(v) for f, v in UD.LEVELS.items()})
    GCC._write(LEVELS, lv, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for Silithus's two dungeons (58-60). ONE item per kill from the boss's four; "
                      "item_level = boss level + 3. Hand-authored in tools/build_silithus_deeps_content.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    for t in ("whole_number_gear.py", "curve_pass.py"):
        subprocess.run([sys.executable, str(ROOT / "tools" / t)], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} creatures ({len(BOSSES)} bosses); {sum(len(v) for v in loot.values())} boss items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
