#!/usr/bin/env python3
"""Moonglade's three dungeons: creatures, kits, encounter tables, zone levels, boss loot and the Atlas lore. Idempotent.

    PYTHONPATH=. python3 tools/build_moonglade_deeps_content.py [--dry]

docs/moonglade_deeps.md. The maps are tools/handbuilt_moonglade_deeps.py and the fights combat/encounters/moonglade_deeps.py. The Barrow Dens and the
Empty Glade (58-60) have seven bosses each, and the Drowned Moon (60 only) has seven over two floors. One item a kill from the boss's four at its
level + 3; heroic pays item level 69 (world/heroic.py), the same as Silithus.

The machinery is Silithus's (tools/build_silithus_deeps_content.py), run as a copy of its own on this file's tables.
After this: tools/build_moonglade_deeps_all.py, which runs it in its place.
"""
import importlib.util
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_moonglade_deeps as MD  # noqa: E402

DENS, GLADE, MOON, FULL = MD.FLOORS


def _maps():
    """The maps, answering to the names Silithus's builder asks for."""
    m = types.SimpleNamespace(FLOORS=MD.FLOORS, DUNGEONS=MD.DUNGEONS, LEVELS=MD.LEVELS, REGION=MD.REGION, TOWN=DENS, THROAT=MOON, MOUTHS=FULL,
                              SKIPPED=[], BOSSES={}, PLAN={f: dict(final=p["final"], bosses=p["bosses"], heroic_bosses=[]) for f, p in MD.PLANS.items()})
    m.trash = lambda f: [[(x, y, who, lvl) for (x, y, who) in spots] for lvl, spots in MD.packs(f)]
    m.trash_names = lambda floors=MD.FLOORS: {who for f in floors for p in m.trash(f) for (_x, _y, who, _l) in p}

    def build_all():
        m.BOSSES.clear()
        for f in MD.FLOORS:
            zone, _b = MD.KIT.build(f)
            m.BOSSES.update({n: (f, x, y) for (x, y, n) in zone.boss_positions})
        m.SKIPPED[:] = [s for s in MD.SKIPPED if s[1] in {d[0] for p in MD.PLANS.values() for d in p["dressing"]} and s[1].startswith("md_bed_door")]
    m.build_all = build_all
    return m


spec = importlib.util.spec_from_file_location("moonglade_deeps_machinery", Path(__file__).with_name("build_silithus_deeps_content.py"))
S_ = importlib.util.module_from_spec(spec)
spec.loader.exec_module(S_)
GCC, kit_slug = S_.GCC, S_.kit_slug
dmg, dot, debuff, buff, heal, stun, enrage = S_.dmg, S_.dot, S_.debuff, S_.buff, S_.heal, S_.stun, S_.enrage
W, HR, B, BF, BL, C = S_.W, S_.HR, S_.B, S_.BF, S_.BL, S_.C
D, G, M2 = (DENS,), (GLADE,), (MOON, FULL)

TRASH = {
    "Barefoot Druid": (W, 58, 60, None, "md_sleepwalker", "bruiser", "nature", ["Swings at Nothing", "Mutters", "Walks Into You"], D),
    "Sleepwalking Wakened": (HR, 58, 60, None, "md_sleepwalker_b", "beast", "physical", ["Grabs Your Sleeve", "Late for Work", "Falling Dream"], D),
    "Pillow Root": (B, 58, 60, None, "md_pillow_root", "bruiser", "nature", ["Root Lash", "Under the Blankets", "Tangled Sheets"], D),
    "Low Bear": (BL, 58, 60, None, "md_low_bear", "beast", "physical", ["Drowsy Swipe", "Snoring Bite", "Sits on You"], D),
    "Bedside Shade": (C, 58, 60, None, "md_bedside_shade", "caster", "shadow", ["Cold Hand", "Leans Over You", "Whispered Answer"], D),
    "Green Dream Hound": (BF, 58, 60, None, "md_dream_hound", "beast", "nature", ["Soft Bite", "Runs in Its Sleep", "Dream Mange"], G),
    "Dreamt Stag": (BF, 58, 60, None, "md_dreamt_stag", "beast", "physical", ["Antler Toss", "Bounding Charge", "Trodden On"], G),
    "Dreamt Treant": (B, 58, 60, None, "md_dreamt_treant", "bruiser", "nature", ["Branch Sweep", "Shed Leaves", "Bark Skin of a Dream"], G),
    "Drowsing Drake": (BL, 59, 60, None, "md_drowsing_drake", "beast", "nature", ["Sleepy Claw", "Yawn", "Green Breath"], G),
    "Drifting Thought": (C, 58, 60, None, "md_pollen_thought", "caster", "arcane", ["Half an Idea", "What Was I Saying", "Pollen in the Eye"], G),
    "Empty Robe": (C, 58, 60, None, "md_empty_robe", "caster", "nature", ["Sleeve With Nothing in It", "Page Turned Down", "Nobody's Lesson"], G),
    "Drowned Sentinel": (W, 60, 60, None, "md_drowned_sentinel", "bruiser", "physical", ["Rusted Glaive", "Silver Ward", "Still on Duty"], M2),
    "Drowned Novice": (C, 60, 60, None, "md_drowned_novice", "caster", "arcane", ["Moonlit Bolt", "Lungs Full of Prayer", "Cold Blessing"], M2),
    "Lock Warden": (B, 60, 60, None, "md_lock_warden", "bruiser", "physical", ["Closing Plate", "Turn of the Bolt", "Lock Jaw"], M2),
    "Living Moonwater": (B, 60, 60, None, "md_moonwater", "caster", "frost", ["Bright Wave", "Pulled Under", "Shining Cold"], M2),
    "Blind Cave Eel": (BF, 60, 60, None, "md_blind_eel", "beast", "nature", ["Needle Bite", "Slips Round You", "Stagnant Sting"], (MOON,)),
    "Pale Crayfish": (BL, 60, 60, None, "md_pale_crayfish", "bruiser", "physical", ["Pinch and Hold", "Backs Into a Hole", "Tail Flick"], (MOON,)),
}
BOSSES_ROSTER = {
    "Warden Thornwake": (W, 59, 59, 2.5, "md_boss_thornwake", "boss", "physical", ["Backhand With a Bedpost"], D),
    "Mother Bristle": (BL, 59, 59, 2.5, "md_boss_bristle", "boss", "physical", ["Paw Like a Door"], D),
    "The Nineteen": (W, 59, 59, 2.5, "md_boss_nineteen", "boss", "physical", ["Nineteen Hands"], D),
    "Old Hollin": (W, 60, 60, 2.5, "md_boss_hollin", "boss", "physical", ["Mallet"], D),
    "The Night Nurse": (C, 60, 60, 2.5, "md_boss_nurse", "boss", "holy", ["Cool Palm"], D),
    "Selwyn Duskmantle": (C, 60, 60, 2.5, "md_boss_duskmantle", "boss", "arcane", ["A Word in Darnassian"], D),
    "The Door": (B, 60, 60, 2.8, "md_boss_door", "boss", "shadow", ["Slams on Your Fingers"], D),
    "The Long Way Round": (BL, 59, 59, 2.5, "md_boss_long_way", "boss", "nature", ["Hairpin Bend"], G),
    "Ysolde, Warden of Nobody": (W, 59, 59, 2.5, "md_boss_ysolde", "boss", "physical", ["Halberd, Half Asleep"], G),
    "Nobody's Garden": (B, 60, 60, 2.5, "md_boss_garden", "boss", "nature", ["Trowel"], G),
    "The Lake, Overhead": (B, 60, 60, 2.5, "md_boss_lake", "boss", "frost", ["Slap of Cold Water"], G),
    "The Man Who Went Back to Sleep": (HR, 60, 60, 2.5, "md_boss_went_back", "boss", "nature", ["Kicks in His Sleep"], G),
    "Keeper Remulos, Asleep": (W, 60, 60, 2.5, "md_boss_remulos", "boss", "nature", ["Hand Like a Branch"], G),
    "The Moon's Dream of Itself": (C, 60, 60, 2.8, "md_boss_moondream", "boss", "arcane", ["Moonbeam"], G),
    "The Stair-Keeper": (B, 60, 60, 2.5, "md_boss_stair_keeper", "boss", "physical", ["Fist of Wet Stone"], (MOON,)),
    "High Priestess Ilsaveth": (C, 60, 60, 2.5, "md_boss_ilsaveth", "boss", "arcane", ["Silver Key"], (MOON,)),
    "The Mirror-Wright": (C, 60, 60, 2.5, "md_boss_mirror", "boss", "arcane", ["Sliver"], (MOON,)),
    "The Fish That Listened": (BL, 60, 60, 2.5, "md_boss_fish", "boss", "nature", ["Bite in the Dark"], (MOON,)),
    "The Tide Engine": (B, 60, 60, 2.5, "md_boss_tide_engine", "boss", "frost", ["Wheel"], (MOON,)),
    "The Moon's Guest": (BL, 60, 60, 2.5, "md_boss_guest", "boss", "shadow", ["Jewelled Arm"], (FULL,)),
    "The Other Moon": (B, 60, 60, 2.8, "md_boss_other_moon", "boss", "arcane", ["Loose Chain"], (FULL,)),
}
ROSTER = {**TRASH, **BOSSES_ROSTER}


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

    K = {
        "Warden Thornwake": [hit("Sleeping Arm", 1.5, 4), hit("Moss and Splinters", .6, 5, "nature", True), buff("Pulls Up the Blanket", 7, 2, {"armor": 22 * lvl})],
        "Mother Bristle": [hit("Half-Awake Bite", 1.6, 4), bleed("Winter Claws"), hit("One Enormous Yawn", .6, 5, "nature", True)],
        "The Nineteen": [hit("Pulled In Among Them", 1.5, 4), hit("Feet Everywhere", .6, 5, None, True),
                         debuff("Leaning On You", 6, 2, {"haste": -15}, school="shadow")],
        "Old Hollin": [hit("Chisel", 1.6, 4), bleed("Splinter, Deep"), hit("Mouthful of Pegs", .6, 5, None, True), enrage("Not Straight Yet", int(b * .25))],
        "The Night Nurse": [hit("Fever Check", 1.5, 4, "holy"), heal("Smooths the Sheets", int(b * 1.1), cooldown=8, school="holy"), hit("Tucked Too Tight", .6, 5, "holy", True)],
        "Selwyn Duskmantle": [hit("Starfall, Mumbled", 1.6, 4, "arcane"), hit("Moths Out of His Hair", .6, 5, "nature", True),
                              debuff("Ten Thousand Years of Tired", 6, 2, {"intellect": -2 * lvl}, school="arcane")],
        "The Door": [hit("Bedpost Through the Gap", 1.6, 4), hit("Cold Light", .65, 5, "arcane", True), stun("Pulled to the Gap", int(b * .6), cooldown=6),
                     last_stand("All the Way Open", 1.5, "arcane")],
        "The Long Way Round": [hit("Kerbstone", 1.5, 4), hit("Gravel", .6, 5, None, True), debuff("Footsore", 6, 2, {"haste": -15}, school="nature")],
        "Ysolde, Warden of Nobody": [hit("Sleepy Thrust", 1.6, 4), hit("Breath of the Green", .6, 5, "nature", True), buff("Lily-Pad Shield", 7, 2, {"armor": 22 * lvl})],
        "Nobody's Garden": [hit("Rake to the Shin", 1.5, 4), dot("Nettled", int(b * .3), 4, 3, dispel_type="poison", school="nature"), heal("Waters Itself", int(b * 1.1), cooldown=8, school="nature")],
        "The Lake, Overhead": [hit("One Cold Drop", 1.5, 4, "frost"), hit("Rain, Upward", .6, 5, "frost", True), debuff("Soaked to the Skin", 6, 2, {"spirit": -2 * lvl}, school="frost")],
        "The Man Who Went Back to Sleep": [hit("Rolls Off the Bed", 1.6, 4), hit("Porch Light", .6, 5, "holy", True), enrage("Don't Wake Me", int(b * .25))],
        "Keeper Remulos, Asleep": [hit("Wrath, Half Said", 1.6, 4, "nature"), hit("Roots Where He Treads", .6, 5, "nature", True), heal("Old Moonlight", int(b * 1.1), cooldown=8, school="nature")],
        "The Moon's Dream of Itself": [hit("Looks Straight at You", 1.6, 4, "arcane"), hit("Reflected", .65, 5, "arcane", True), stun("Can't Look Away", int(b * .6), cooldown=6),
                                       last_stand("Nobody Else to Look At", 1.5, "arcane")],
        "The Stair-Keeper": [hit("Stone Elbow", 1.6, 4), hit("Water Off the Shoulders", .6, 5, "frost", True), buff("Set in Place", 7, 2, {"armor": 22 * lvl})],
        "High Priestess Ilsaveth": [hit("Elune's Cold Shoulder", 1.6, 4, "arcane"), hit("Silver Rain", .6, 5, "arcane", True), heal("Forgives Herself", int(b * 1.1), cooldown=8, school="holy")],
        "The Mirror-Wright": [hit("Cut on the Glass", 1.6, 4), bleed("Slivers"), hit("Dropped Pane", .6, 5, "arcane", True)],
        "The Fish That Listened": [hit("Swallows the Sound", 1.6, 4), bleed("Rows of Teeth"), debuff("Heard Your Heart", 6, 2, {"attack_power": -2 * lvl}, school="shadow")],
        "The Tide Engine": [hit("Paddle", 1.6, 4), hit("Spray", .6, 5, "frost", True), enrage("Off Its Bearings", int(b * .25))],
        "The Moon's Guest": [hit("Many Arms", 1.6, 4), hit("Ink", .6, 5, "shadow", True), debuff("Watched While You Sleep", 6, 2, {"intellect": -2 * lvl}, school="shadow")],
        "The Other Moon": [hit("The Weight of It", 1.6, 4, "arcane"), hit("White Light", .65, 5, "arcane", True), stun("Tide in the Blood", int(b * .6), cooldown=6),
                           last_stand("Moonrise", 1.5, "arcane")],
    }[name]
    first = dmg(basic, int(b * 1.2)) if s == "physical" else dmg(basic, int(b * 1.2), school=s)
    return [first] + K


S, A, I, H, SI, AI, a, w = S_.S, S_.A, S_.I, S_.H, S_.SI, S_.AI, S_.a, S_.w
#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    # ---------------------------------------------------------------- the Barrow Dens
    "Warden Thornwake": [
        ("Thornwake's Bedpost", "two_hand", "of the Berserker", w("mace_2h"), S), ("Moss-Shouldered Spaulders", "shoulder", "of the Thornhide", a("leather"), A),
        ("Four Hundred Year Vigil Ring", "ring", "of the Defender", None, S), ("Sleepwalker's Slippers", "feet", "of the Phoenix", a("cloth"), H)],
    "Mother Bristle": [
        ("Bristle's Winter Pelt", "back", "of the Skirmisher", None, A), ("Turf-Covered Hauberk", "chest", "of the Beastmaster", a("mail"), A),
        ("Claw Mother Bristle Broke", "main_hand", "of the Quickblade", w("fist_weapon"), A), ("Honey-Stuck Girdle", "waist", "of the Warlord", a("plate"), S)],
    "The Nineteen": [
        ("Blanket Shared by Nineteen", "back", "of the Lifebloom", None, H), ("Somebody Else's Boots", "feet", "of the Bandit", a("leather"), A),
        ("Nineteenth Bed-Tag", "neck", "of the Invoker", None, I), ("Elbow-Room Vambraces", "wrist", "of the Champion", a("plate"), S)],
    "Old Hollin": [
        ("Hollin's Sleeping Mallet", "main_hand", "of the Grove", w("mace_1h"), H), ("Sawdust Apron", "waist", "of the Tinkerer", a("mail"), AI),
        ("Bed-Slat Longbow", "ranged", "of the Longbow", w("bow"), A), ("Carpenter's Thumb-Guard", "trinket", "of the Soldier", None, S)],
    "The Night Nurse": [
        ("Night Ward Lamp", "off_hand", "of the Oracle", w("tome"), H), ("Folded Sheet Cowl", "head", "of the Dawn", a("cloth"), H),
        ("Quiet-Shoes", "feet", "of the Nightstalker", a("leather"), A), ("Dose at Bedtime", "trinket", "of the Wellspring", None, H)],
    "Selwyn Duskmantle": [
        ("Duskmantle's Unread Page", "off_hand", "of the Mind's Eye", w("tome"), I), ("Moth-Bitten Mantle", "shoulder", "of the Moon", a("cloth"), I),
        ("Idol of the Long Lie-In", "ranged", "of the Tidecaller", w("idol"), I), ("Archdruid's Dream-Leathers", "legs", "of the Restorer", a("leather"), H)],
    "The Door": [
        ("Hinge of the Bed Door", "off_hand", "of the Stalwart", w("shield"), S), ("Moonlight Through the Gap", "main_hand", "of the Torrent", w("dagger"), I),
        ("Lintel-Beam Breastplate", "chest", "of the Templar", a("plate"), SI), ("Threshold Leggings", "legs", "of the Undertow", a("cloth"), I)],
    # ---------------------------------------------------------------- the Empty Glade
    "The Long Way Round": [
        ("Signpost to Nowhere", "two_hand", "of the Hunt", w("polearm"), AI), ("Boots That Know a Short Cut", "feet", "of the Tempest", a("leather"), A),
        ("Milestone Band", "ring", "of the Squire", None, S), ("Footpath Legwraps", "legs", "of the Maelstrom", a("cloth"), I)],
    "Ysolde, Warden of Nobody": [
        ("Ysolde's Lily Shield", "off_hand", "of the Ramparts", w("shield"), S), ("Ysolde's Drowsy Halberd", "two_hand", "of the Executioner", w("polearm"), S),
        ("Green Scale Coif", "head", "of the Marksman", a("mail"), A), ("Warden of Nobody's Bracers", "wrist", "of the Sentinel", a("plate"), S)],
    "Nobody's Garden": [
        ("Trowel of the Empty Bed", "main_hand", "of the Viper", w("dagger"), A), ("Gardening Gloves, One Size Too Big", "hands", "of the Restorer", a("leather"), H),
        ("Seed Nobody Planted", "trinket", "of the Prophet", None, H), ("Trellis Shoulderguards", "shoulder", "of the Thunderhead", a("mail"), AI)],
    "The Lake, Overhead": [
        ("Drop That Fell Up", "neck", "of the Tidecaller", None, I), ("Lakebed Greaves", "feet", "of the Crusade", a("plate"), SI),
        ("Reed-Woven Sash", "waist", "of the Spring Tide", a("cloth"), H), ("Totem of the Upside-Down Lake", "ranged", "of the Wellspring", w("totem"), H)],
    "The Man Who Went Back to Sleep": [
        ("Plaid Robe With Warm Pockets", "chest", "of the Physician", a("cloth"), H), ("Porch-Step Mace", "main_hand", "of the Reaver", w("mace_1h"), S),
        ("Alarm That Didn't Go Off", "trinket", "of the Skirmisher", None, A), ("Buffalo Wool Cloak", "back", "of the Bulwark", None, S)],
    "Keeper Remulos, Asleep": [
        ("Antler Shed in the Grove", "main_hand", "of the Lifebloom", w("mace_1h"), H), ("Mantle of the Sleeping Son", "shoulder", "of the Bandit", a("leather"), A),
        ("Grove-Keeper's Signet", "ring", "of the Phoenix", None, H), ("Fern-Lined Handguards", "hands", "of the Hexblade", a("mail"), AI)],
    "The Moon's Dream of Itself": [
        ("Moon in a Hand Mirror", "trinket", "of the Archmage", None, I), ("Robe of Being Looked At", "chest", "of the Moon", a("cloth"), I),
        ("Staff of the Second Silver", "two_hand", "of the Torrent", w("staff"), I), ("Pillow-Moon Legplates", "legs", "of the Berserker", a("plate"), S)],
    # ---------------------------------------------------------------- the Drowned Moon
    "The Stair-Keeper": [
        ("Stair-Keeper's Kneeplates", "legs", "of the Juggernaut", a("plate"), S), ("Bottom Step", "two_hand", "of the Warmonger", w("mace_2h"), S),
        ("Water-Worn Cord", "waist", "of the Phoenix", a("cloth"), H), ("Ring Worn Smooth by a Thumb", "ring", "of the Longbow", None, A)],
    "High Priestess Ilsaveth": [
        ("Ilsaveth's Silver Key", "main_hand", "of the Dawn", w("mace_1h"), H), ("Wet Velvet Hood", "head", "of the Inquisitor", a("cloth"), I),
        ("Libram of the Lock", "ranged", "of the Crusade", w("libram"), SI), ("Vestment She Drowned In", "chest", "of the Swift Hand", a("cloth"), H)],
    "The Mirror-Wright": [
        ("Glasscutter's Left Hand", "off_hand", "of the Nightstalker", w("dagger"), A), ("Cuffs Full of Slivers", "wrist", "of the Breach", a("cloth"), I),
        ("Lens Ground From the Moon", "trinket", "of the Invoker", None, I), ("Backwards Breastplate", "chest", "of the Reaver", a("plate"), S)],
    "The Fish That Listened": [
        ("Ear of the Listening Fish", "neck", "of the Falcon", None, AI), ("Pale-Scale Legguards", "legs", "of the Sharpshooter", a("mail"), A),
        ("Fin-Spine Skinner", "main_hand", "of Rending", w("dagger"), A), ("Slipwater Gloves", "hands", "of the Skirmisher", a("leather"), A)],
    "The Tide Engine": [
        ("Tide Engine Flywheel", "off_hand", "of the Bastion", w("shield"), S), ("Governor Weight", "trinket", "of the Warder", None, S),
        ("Bearing-Grease Grips", "hands", "of the Vanquisher", a("plate"), S), ("High-Water Hauberk", "chest", "of the Stormcaller", a("mail"), AI)],
}
POOLS.update({
    "The Moon's Guest": [
        ("Crown It Found Down There", "head", "of the Warlord", a("plate"), S), ("Second Arm of the Guest", "main_hand", "of the Tempest", w("fist_weapon"), A),
        ("Borrowed Elven Pearls", "neck", "of the Wellspring", None, H), ("Ink-Dark Wraps", "waist", "of the Grave", a("cloth"), I)],
    "The Other Moon": [
        ("Sliver of the Other Moon", "trinket", "of the Moon", None, I), ("Chain-Link of the Drowned Moon", "main_hand", "of the Gladiator", w("sword_1h"), S),
        ("Moonfall Treads", "feet", "of the Ironfur", a("leather"), A), ("Pauldrons of the Second Tide", "shoulder", "of the Zealot", a("plate"), SI)],
})

LORE_TEXT = {
    DENS: "Druids have slept under this hill for ten thousand years while their minds walked in the Dream. The Wakened who never woke up were laid down "
          "beside them. A month ago all of them got out of bed on the same night. They're still asleep, and they've been building something.",
    GLADE: "The stones of the Dreaming Arch have been warm for weeks, and now there's somewhere on the other side. It's Moonglade the way the moon sees it, which "
           "is upside down and back to front. The moon never paid any attention to people, so it's left them out.",
    MOON: "Long before anybody called it Elune'ara, the elves looked into the lake and saw that the moon in the water was looking back. They caught it, and they "
          "locked it under the lake it had come out of. They built the way down in the shape of the thing itself, so that they wouldn't forget what they'd done. Then "
          "they forgot.",
    FULL: "This is what they locked up. It's as wide as a village and it's very cold to stand on, and it's been lying on its back in the dark since before "
          "the Sundering. It isn't wicked. It was only a reflection, and somebody told it that it was real.",
    "Warden Thornwake": "He was put on the inside of the ward to guard the sleepers, and he nodded off himself in the end. He's still guarding them. He's got hold "
                        "of his own bed by the leg, and he drags it round the ward with him in case he's needed at the door.",
    "Mother Bristle": "She was asleep in this hill before the druids were, and they built round her out of good manners. There are bluebells on her back. She isn't "
                      "dreaming about any door. She'd just like everybody to stop hammering.",
    "The Nineteen": "Nineteen strangers wrote the same dream in the innkeeper's book, and then nineteen of the sleepers got up and went to look for each "
                    "other. They walk in step now. If you wake one of them, the other eighteen turn round.",
    "Old Hollin": "Hollin made the cots in these wards with his own hands. He's taking them apart again, and he's doing beautiful work, and his eyes are shut. "
                  "He's got the plan of it by heart. Nobody ever drew one.",
    "The Night Nurse": "None of the wardens hired her. Every ward has somebody who comes round in the small hours with a candle, and if enough people dream about her "
                       "for long enough, she comes. She's very kind. She doesn't believe that anybody ought to be up.",
    "Selwyn Duskmantle": "The archdruid went into the Dream to find out who the sleepers were talking to. He found out. Now he does both halves of the conversation, and "
                         "every so often he stops to let the other one think.",
    "The Door": "It's made of three hundred beds, and it isn't fixed to anything. Go round the back and there's only a wall. The sleepers all said the same thing in "
                "eleven languages, and what they said was that it opens from underneath.",
    "The Long Way Round": "In a dream the path goes where you're afraid it'll go. This one's been walked by everybody who was ever late, and it's got into the "
                          "habit. It'll take you anywhere you like, so long as you come back past here first.",
    "Ysolde, Warden of Nobody": "The green dragons sent her to keep people out of this part of the Dream, and there weren't any. She's done four thousand years of "
                                "it. She's so pleased to have somebody to stop that she's nearly awake.",
    "Nobody's Garden": "Somebody in the real Moonglade put these beds in and weeds them every morning. The moon's seen the garden and it's never noticed the gardener. "
                       "So the garden's had to learn to do it by itself, and it keeps its own tools.",
    "The Lake, Overhead": "The moon only ever sees the top of the lake, so that's the side that's hanging over you. It's all still up there, with the fish in. It's "
                          "been waiting for somebody to look up and wonder what's holding it.",
    "The Man Who Went Back to Sleep": "Danny Kowalczyk stopped trying to dream his way home. The dream didn't stop. There's a porch in it, and two boys, and a man who got "
                                      "back to them, and he's worked out what happens to him if anybody wakes up.",
    "Keeper Remulos, Asleep": "The Keeper told you not to wake him, whatever the druids said. He went in to look, and this time it didn't turn aside. He's walking in his "
                              "sleep, on four hooves, with his arms out in front of him. Bring him round as gently as you can manage.",
    "The Moon's Dream of Itself": "It's how it remembers being looked at. For one summer every elf in the world came down to the water at night to see it, and it thought "
                                  "that they'd come for it. It's been going over that summer ever since.",
    "The Stair-Keeper": "The elves carved him kneeling at the head of the stair, and they told him not to let anything up. They didn't say a word about down, but he's had "
                        "ten thousand years to think it over, and he's decided that he'd better do both.",
    "High Priestess Ilsaveth": "She locked it in, and then the water came down the stair and she was on the wrong side of the door. She's got the key in her hand. She "
                               "could've left any time. She wanted to be sure.",
    "The Mirror-Wright": "You can't put a chain on a reflection, so they needed somebody who could turn it into a thing. He poured the glass for it, and it was the best "
                         "work he ever did. He's been in front of it ever since, and there's more glass in him now than man.",
    "The Fish That Listened": "There's no light down here and nothing to look at, so the fish in the lock gave up on eyes. It grew ears. It's heard every "
                              "word that's been said on the lake shore for a thousand years, and it knows your step from the stair.",
    "The Tide Engine": "The moon pulls at the water, and there's a second moon down here pulling back. The elves built the Engine to hold the two of them level. It's never been "
                       "oiled, and it's never been late, and it's started to run fast.",
    "The Moon's Guest": "Something came up out of a deeper place to see what the light was, and it liked the company. It wears what the drowned elves left behind. It sits with the "
                        "moon in the dark, and it's been telling it that nobody's coming.",
    "The Other Moon": "It was the moon in the water, and for a while people loved it. Then they were frightened of it, and they put it where it couldn't look at them. It doesn't want "
                      "to hurt anybody. It wants to go up, and there's already one up there.",
}

S_.UD = _maps()
for k, v in dict(TA=DENS, TH=MOON, MO=FULL, ALL=MD.FLOORS, HEROIC_ONLY=(), TRASH=TRASH, ADDS={}, BOSSES_ROSTER=BOSSES_ROSTER, ROSTER=ROSTER, BOSSES=list(BOSSES_ROSTER),
                 FINALS={f: MD.PLANS[f]["final"] for f in MD.FLOORS}, POOLS=POOLS, LORE_TEXT=LORE_TEXT, boss_kit=boss_kit, PREFIX="mdd_",
                 LOOT=ROOT / "data/loot/moonglade_deeps_boss_loot.json",
                 NOTES="Boss loot for Moonglade's three dungeons (58-60). ONE item per kill from the boss's four; item_level = boss level + 3. "
                       "Hand-authored in tools/build_moonglade_deeps_content.py.",
                 RULES_START="    # MOONGLADE'S DUNGEONS (generated by tools/build_moonglade_deeps_content.py; do not edit by hand)\n",
                 RULES_END="    # END MOONGLADE'S DUNGEONS\n").items():
    setattr(S_, k, v)

if __name__ == "__main__":
    sys.exit(S_.main())
