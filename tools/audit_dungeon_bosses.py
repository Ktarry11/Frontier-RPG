#!/usr/bin/env python3
"""The old-dungeon audit (docs/encounter_rollout.md, "The old-dungeon audit"): each boss's kit written for who it is,
and the Atlas lore that describes its fight kept true. Idempotent. Dungeons are added low to high as they're done.

    PYTHONPATH=. python3 tools/audit_dungeon_bosses.py [--dry]

Kyle, 17 Dec 2026: "dont make bosses boring. Each dungeon should be memorable!" and, on dungeon-wide rules, "for
teaching maybe about 25-30% of the fights max? I do want variety". The fights themselves are in each dungeon's own
script under combat/encounters/; this file holds what those scripts don't: the kits and the lore.

The old kits came out of tools/generate_creatures.py, tools/rework_boss_kits.py and tools/fix_dungeon_boss_turns.py,
so neighbouring bosses shared the same generic moves (Crushing Blow, Enrage, Shadow Rend, Wave of Dread, Searing
Blast, Inferno Surge), and some kits carried a move with the same name as the boss's own mechanic, which the script
silences (Grulgash's and Taragaman's basic attacks among them). Each kit here is the boss's own: a basic attack, the
moves that make it who it is, a desperation move late in the fight, and any summon its script needs. The amounts
keep each boss's old weight, so the fights' tuning still holds; the script's KIT weight tunes the rest.

Every ability is tagged boss_rework "audit", and the kit's cached original is dropped from tools/boss_kits_base.json,
so tools/rework_boss_kits.py treats it as authored and never rebuilds it from the generic one.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools.build_return_voyage_content import KITS, dmg, dot  # noqa: E402
from tools.build_tempest_openworld import stun  # noqa: E402
from tools.build_plaguelands_dungeons_content import heal  # noqa: E402

BASE = ROOT / "tools/boss_kits_base.json"
TAG = "audit"


def phase(name, ap, school="physical", below=0.35):
    """The desperation move: once, late, the boss hits harder for the rest of the fight."""
    return dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                self_only=True, hp_below=below, stat_mods={"attack_power": ap})


def summon(name, creature, template, kit, count=1, max_alive=2, casts=3, cooldown=6):
    return dict(name=name, kind="summon", amount=0, cooldown=cooldown, mana_cost=0,
                summon={"name": creature, "template": template, "kit": kit, "count": count, "level_offset": -1,
                        "max_alive": max_alive, "max_casts": casts})


# ============================================================================== RAGEFIRE CHASM (13-17)
# The Searing Blade's rule now reaches two fights of eight (Jergosh and Grulgash), and no boss's own fight asks for
# kill priority any more: Oggleflint's troggs go for the healer (taunt), Bazzalan poisons the tank (cure), Zhurra's
# hex jumps (remove the curse), Cinderfang sprays a row (brace).
RAGEFIRE = {
    "oggleflint": [
        dmg("Trogg Cleaver", 95), dmg("Boulder Maul", 156, cooldown=3),
        stun("Thick-Skulled Headbutt", 70, cooldown=6),
        dot("Filthy Claws", 20, 4, 3, school="nature", dispel_type="disease"),
        summon("Warband Bellow", "Ragefire Trogg", "humanoid_warrior", "ragefire_trogg", count=2, cooldown=5),
        phase("Last Trogg Standing", 40)],
    "taragaman_the_hungerer": [
        dmg("Infernal Claw", 103, school="fire"), dmg("Lava Burst", 179, cooldown=4, school="fire"),
        dot("Hungering Flames", 26, 3, 3, school="fire", dispel_type="magic"),
        dmg("Devour Heat", 120, cooldown=5, school="fire", lifesteal=0.5),
        phase("Gorged on Fire", 45, school="fire")],
    "jergosh_the_invoker": [
        dmg("Shadow Bolt", 92, school="shadow"), dmg("Searing Pain", 150, cooldown=4, school="fire"),
        dot("Immolate", 24, 3, 3, school="fire", dispel_type="magic"),
        dot("Curse of Agony", 18, 5, 5, school="shadow", dispel_type="curse"),
        dmg("Invoker's Pact", 70, cooldown=5, school="shadow", is_aoe=True)],
    "bazzalan": [
        dmg("Sinister Strike", 111), dmg("Gouging Cut", 160, cooldown=3),
        stun("Kidney Shot", 70, cooldown=6),
        dmg("Void Shroud", 90, cooldown=4, school="shadow"),
        phase("Blade of the Searing Blade", 45)],
    "grulgash_pitbreaker": [
        dmg("Hammer Swing", 108), dmg("Bone-Breaker", 184, cooldown=5),
        dmg("Miner's Fury", 87, cooldown=4, is_aoe=True),
        dmg("Thrown Ore", 120, cooldown=4),
        phase("Seam-Rage", 40)],
    "zhurra_bloodhex": [
        dmg("Blood Bolt", 95, school="shadow"), dmg("Sanguine Lash", 150, cooldown=4, school="shadow"),
        dot("Leeching Rite", 22, 4, 4, school="shadow", dispel_type="magic"),
        dmg("Bloodletting", 68, cooldown=5, school="shadow", is_aoe=True)],
    "cinderfang": [
        dmg("Searing Fangs", 103, school="fire"), dmg("Molten Pounce", 140, cooldown=4, school="fire"),
        dot("Cinderstorm", 24, 3, 3, school="fire", dispel_type="magic"),
        dmg("Tail Lash", 90, cooldown=4),
        phase("Kindled", 40, school="fire")],
}
RAGEFIRE_LORE = {
    "Bazzalan": "Every cult needs a blade, and the Searing Blade's is Bazzalan. He sits on an obsidian throne at the "
                "far end of the chasm, in a hall that was an orc shrine long before the cult took it, and he waits "
                "there far more than he moves. He hates the troggs with a patience that frightens his own people. He "
                "coats his blades in a venom of his own making, and it builds in whoever's standing in front of him "
                "until somebody cures it. He doesn't shout and he doesn't pose. He waits for you to look at the wrong "
                "corner of the room.",
    "Acolyte Zhurra Bloodhex": "The Searing Blade doesn't burn its offerings for show. The ash is a reagent, the "
                               "reagent is a curse, and Acolyte Zhurra Bloodhex is the hand that lays it. She's the "
                               "cult's priestess in all but title, and her blood hex doesn't stay where she puts it: "
                               "it jumps from one of you to the next until somebody lifts it. Zurm, the alchemist who "
                               "traced the ash back to her, says she's the most careful person in the whole cult. He "
                               "means it as a warning, because somebody that careful with curses has usually been at "
                               "it a long time.",
    "Cinderfang": "Cinderfang is a salamander the size of a wolf, and it wasn't on the lava lake's shore a year ago. "
                  "Since the lake started burning hotter it has grown fast and mean and taken the whole shore for "
                  "itself. The troggs named it and give it a wide berth. Rethok, a hunter who only hunts what "
                  "threatens the herds, has put it on his list of animals he means to bring home. It's a short list, "
                  "and he'd like to keep it that way. When it rears back, it sprays burning cinders across a whole "
                  "line of whoever's in front of it.",
}

# ============================================================================== SUNKEN GROTTO OF THE DEEP (7-12)
# The tide used to come in during all three fights; it runs only in Captain Blackwake's now, in the flooded wreck.
# The three fights already asked for three different answers (hold burst through the shell, a defensive on the
# marked player, kill the Coralspeaker), so only the kits change: all three shared Crushing Blow and Enrage, and
# Ironshell's and Blackwake's carried a move their own script silences.
GROTTO = {
    "crab_giant": [
        dmg("Claw Snap", 86), dmg("Barnacle Grind", 113, cooldown=4),
        dmg("Sideways Scuttle", 70, cooldown=3, is_aoe=True),
        stun("Shell Slam", 80, cooldown=6),
        phase("Molting Rage", 30)],
    "undead_pirate_captain": [
        dmg("Cutlass Slash", 83), dmg("Boarding Axe", 106, cooldown=4),
        dot("Rotting Wound", 16, 3, 3, school="nature", dispel_type="disease"),
        dmg("Broadside Sweep", 60, cooldown=5, is_aoe=True),
        stun("Keelhaul Kick", 60, cooldown=6),
        phase("Dead Man's Fury", 30)],
    "naga_shrine_guardian": [
        dmg("Trident Thrust", 80), dmg("Coral Spear", 103, cooldown=4),
        dmg("Tail Sweep", 90, cooldown=3, is_aoe=True),
        dmg("Riptide Hex", 53, cooldown=4, school="shadow"),
        phase("Wrath of the Shrine", 30, school="shadow")],
}
GROTTO_LORE = {}

# ============================================================================== WAILING CAVERNS (16-24)
# The dreaming ran in every fight; it runs in Anacondra's, Cobrahn's and Verdan's now. Four fights asked for an
# interrupt: Mutanus keeps his only on heroic, Drowsyroot's pollen is cured (disease) and Sporeback's spores are
# cured (poison). The kits shared Thorned Lash (four bosses), Wild Surge (four), Lightning Bolt (three), Crushing
# Blow and Enrage (three) and Thorn Burst (two); each boss has its own now.
WAILING = {
    "lady_anacondra": [
        dmg("Lightning Bolt", 157, school="nature"), dmg("Serpent's Lash", 200, cooldown=4, school="nature"),
        heal("Fang Druid's Mending", 90, cooldown=5, school="nature"),
        stun("Entangling Roots", 80, cooldown=6, school="nature"),
        dict(name="Call the Broodlings", kind="summon", amount=0, cooldown=7, mana_cost=0,
             summon={"name": "Deviate Broodling", "template": "vermin_swarm", "kit": "deviate_broodling", "count": 2,
                     "level_offset": -2, "max_alive": 3, "max_casts": 2})],
    "lord_cobrahn": [
        dmg("Venom Spit", 166, school="nature"), dmg("Cobrahn's Lightning", 223, cooldown=4, school="nature"),
        dot("Cobra's Venom", 38, 4, 4, school="nature", dispel_type="poison"),
        dmg("Hood Flare", 110, cooldown=5, school="nature", is_aoe=True),
        phase("Cold-Blooded", 50, school="nature"),
        dict(name="Call the Pythons", kind="summon", amount=0, cooldown=7, mana_cost=0,
             summon={"name": "Deviate Python", "template": "vermin_sneaky", "kit": "deviate_python", "count": 2,
                     "level_offset": -2, "max_alive": 3, "max_casts": 2})],
    "kresh": [
        dmg("Shell Slam", 151), dmg("Water Jet", 209, cooldown=4, school="nature"),
        dot("Barnacle Rend", 34, 5, 3),
        stun("Shell Bash", 100, cooldown=6),
        phase("Old Shell's Fury", 50)],
    "lord_pythas": [
        dmg("Storm Bolt", 175, school="nature"), dmg("Pythas' Wrath", 226, cooldown=4, school="nature"),
        dmg("Slumber", 113, cooldown=5, school="nature"),
        dmg("Thorn Burst", 166, cooldown=5, school="nature", is_aoe=True)],
    "skum": [
        dmg("Slam", 124), dmg("Crackling Bite", 150, cooldown=3, school="nature"),
        dmg("Tail Thrash", 100, cooldown=5, is_aoe=True),
        dot("Deviate Bite", 30, 4, 3, school="nature", dispel_type="poison"),
        phase("Bloated Rage", 50)],
    "lord_serpentis": [
        dmg("Fang Bolt", 182, school="nature"), dmg("Serpentis' Strike", 237, cooldown=4, school="nature"),
        dot("Wrath of the Fang", 42, 4, 4, school="nature", dispel_type="magic"),
        dmg("Coil of the Fang", 146, cooldown=6, school="nature"),
        dmg("Venom Nova", 173, cooldown=5, school="nature", is_aoe=True)],
    "verdan_the_everliving": [
        dmg("Root Slam", 184), dmg("Skull Crack", 331, cooldown=4),
        dmg("Stomp", 140, cooldown=3, is_aoe=True),
        dmg("Everliving Bark", 147, cooldown=5, school="nature"),
        phase("Everliving Wrath", 60)],
    "mutanus_the_devourer": [
        dmg("Maw", 207), dmg("Gnashing Teeth", 176, cooldown=6),
        dmg("Terrifying Screech", 135, cooldown=5, school="nature"),
        dmg("Whirlwind", 197, cooldown=5, is_aoe=True),
        phase("Devourer's Hunger", 65)],
    "old_hissfang": [
        dmg("Hissing Bite", 135), dmg("Savage Rend", 230, cooldown=5),
        dot("Venom Fangs", 32, 3, 3, school="nature", dispel_type="poison"),
        dmg("Tail Sweep", 96, cooldown=5, is_aoe=True),
        phase("Cornered Fury", 45)],
    "drowsyroot_the_dreamer": [
        dmg("Dream Thorn", 146, school="nature"), dmg("Briar Lash", 189, cooldown=4, school="nature"),
        heal("Rootmend", 80, cooldown=5, school="nature"),
        dot("Drowsyroot's Venom", 53, 5, 3, school="nature", dispel_type="poison"),
        dmg("Thorn Spray", 139, cooldown=5, school="nature", is_aoe=True)],
    "sporeback_the_bloated": [
        dmg("Bloated Slam", 147), dmg("Gorge", 265, cooldown=4),
        dmg("Belly Flop", 103, cooldown=5, is_aoe=True),
        stun("Bloated Bash", 110, cooldown=6),
        phase("Fit to Burst", 55)],
}
WAILING_LORE = {
    "Skum": "Skum is an old thunder lizard who holds the north end of the ring, and he's simpler than the druids around "
        "him in every way that matters. He doesn't serve the Fang and he doesn't dream. He took the north end because "
        "it was warm and wet and nobody stopped him, and the nightmare in the water has made him bigger and louder ever "
        "since. The storm lives in his hide now. When it's crackling, any spell thrown at him snaps straight back at "
        "whoever threw it, and the casters who've fought him learned to wait it out.",
    "Drowsyroot the Dreamer": "Drowsyroot the Dreamer was one of the Druids of the Fang, and of all of them he went "
        "furthest into Naralex's dream without ever coming out. He's asleep, and he has been for years. He walks the "
        "dark between the pools anyway, eyes shut and murmuring, and a yellow pollen drifts off him wherever he goes. "
        "Breathe enough of it and your hands get slow and your eyes get heavy, and a healer who breathes it can't keep "
        "anyone standing. On a bad night he sings the lullaby the dream taught him, and anyone who hears the end of it "
        "goes down where they stand. He may think the party is only something he's dreaming.",
    "Sporeback the Bloated": "Sporeback the Bloated is a fungal grazer that wandered into the warren's dampest hollow "
        "and fed on the nightmare-soaked water until it couldn't stop growing. Now it barely fits the hollow. The "
        "spores it sheds settle into whoever stands closest and fester there, and they hang in the air for hours after "
        "a fight. When it's really angry it starts to swell with every breath, heavier and meaner the longer the fight "
        "goes on. It doesn't belong to the Fang or to the dream. It's simply the worst thing that can happen to a "
        "mushroom that drinks from the wrong pool.",
}

# ============================================================================== WIDOW'S LAIR (17-19)
# The lair venom ran in all three fights; it runs in Silka's now. Velaxis's Widow's Kiss asked for the same poison
# cure, so her fight is Brood Call (hatchlings on the healer, taunt them off) and the kiss is in her kit. The three
# kits shared Crushing Blow, Enrage and two cleaves; each spider has her own now.
WIDOW = {
    "broodmother_silka": [
        dmg("Venomous Fang", 104, school="nature"), dmg("Egg-Sac Slam", 136, cooldown=4),
        dot("Brood Poison", 24, 3, 4, school="nature", dispel_type="poison"),
        dmg("Spray of Silk", 73, cooldown=5, is_aoe=True),
        phase("Mother's Fury", 40, below=0.4)],
    "weaver_skitter": [
        dmg("Silk Lash", 113), dmg("Hanging Bite", 148, cooldown=4, school="nature"),
        dot("Weaver's Curse", 41, 5, 4, school="shadow", dispel_type="curse"),
        dmg("Skitter Frenzy", 92, cooldown=4),
        phase("Larder Hunger", 45)],
    "matriarch_velaxis": [
        dmg("Widow's Bite", 135, school="nature"), dmg("Spire-Leg Strike", 174, cooldown=4),
        dot("Widow's Kiss", 30, 4, 4, school="nature", dispel_type="poison"),
        dmg("Smothering Web", 89, cooldown=4, school="nature", is_aoe=True),
        dict(name="Brood Call", kind="summon", amount=0, cooldown=5, mana_cost=0,
             summon={"name": "Lair Hatchling", "template": "vermin_swarm", "kit": "lair_hatchling", "count": 2,
                     "level_offset": -2, "max_alive": 3, "max_casts": 4})],
}
WIDOW_LORE = {
    "Matriarch Velaxis": "Matriarch Velaxis nests in the spire above the Web Heart. She's older than Silka, larger "
        "than Skitter and not fond of company, which in anything else would be a personality and in her is a warning. "
        "She's the head of the hive. Silka is its source and Skitter its keeper, and both of them answer upward to her, "
        "which Corvane didn't believe spiders could do until he watched it happen. The spire is lit by her eyes. She "
        "doesn't fight alone if she can help it. Her hatchlings drop from the dark and go for whoever is keeping the "
        "party alive, because she taught them to. Cut her off and the hive is a great many legs with nothing left "
        "arranging them.",
}

# ============================================================================== THE BROODSPIRAL (18-24)
# The hive clock ran in every fight; it runs in the Warden's and Amberwing's now. The Broodkeeper's Tenders and the
# Queen's Royal Guardians are heroic only, since the Broodguard's screen already asks for the adds to die. The kits
# shared Crushing Blow (four), Enrage (four), Sweeping Cleave, Thorned Lash, Thrashing Storm and Wild Surge (two each).
# The Queen's kit no longer calls the Guardians itself (that brought them back on normal), and the Warden's drones
# went with the hive clock coming to her fight. The Broodkeeper's kit heal had her mechanic's name; it's her own now.
BROOD = {
    "carapace_warden": [
        dmg("Chitin Slam", 157), dmg("Mandible Clamp", 203, cooldown=4),
        dot("Rending Mandibles", 30, 4, 4),
        dot("Carapace's Curse", 57, 5, 4, school="shadow", dispel_type="curse"),
        dmg("Plated Sweep", 110, cooldown=5, is_aoe=True),
        phase("Shell Splits", 40)],
    "the_broodkeeper": [
        dmg("Venom Bolt", 175, school="nature"), dmg("Hatching Call", 226, cooldown=4, school="nature"),
        heal("Resin Salve", 95, cooldown=6, school="nature"),
        dot("Caustic Cloud", 38, 4, 4, school="nature", dispel_type="poison"),
        dmg("Egg-Burst", 124, cooldown=5, school="nature", is_aoe=True),
        phase("Mother of the Clutch", 45, school="nature")],
    "larval_broodguard": [
        dmg("Acid Spit", 191, school="nature"), dmg("Venom Barrage", 250, cooldown=4, school="nature"),
        stun("Paralytic Ichor", 125, cooldown=6, school="nature"),
        dmg("Larval Molt", 155, cooldown=5),
        phase("Last of the Screen", 50)],
    "broodspiral_queen": [
        dmg("Queen's Rend", 233), dmg("Royal Mandible", 305, cooldown=4),
        dot("Corrosive Ichor", 47, 4, 4, school="nature", dispel_type="poison"),
        dmg("Resin Spray", 150, cooldown=4, school="nature", is_aoe=True),
        dmg("Hive-Shaker", 188, cooldown=5, is_aoe=True)],
    "mother_amberwing": [
        dmg("Amberwing Lash", 151), dmg("Egg-Mother's Rage", 198, cooldown=4),
        dmg("Wingbeat Gale", 122, cooldown=4, school="nature", is_aoe=True),
        dmg("Amber Sting", 143, cooldown=5, school="nature"),
        phase("Mother's Wrath", 40)],
    "gnash_hollow_maw": [
        dmg("Hollow Maw", 184), dmg("Gnash Frenzy", 239, cooldown=4),
        dot("Bone-Crunch", 35, 3, 4),
        dmg("Thrashing Tail", 129, cooldown=5, is_aoe=True),
        phase("Still Hungry", 50)],
    "chitterlord_skrix": [
        dmg("Chitter Bolt", 193, school="nature"), dmg("Corrosive Spit", 347, cooldown=5, school="nature"),
        dot("Skrix's Swarm", 42, 3, 4, school="nature"),
        dmg("Chitin Veil", 156, cooldown=4),
        dmg("Buzzing Storm", 134, cooldown=5, school="nature", is_aoe=True),
        phase("Lord of the Cloud", 45, school="nature")],
}
BROOD_LORE = {
    "Broodspiral Queen": "Something massive rules the centre of the spiral, and everything down there answers to her. "
        "That's what turns a nest into a problem. An unorganised hive eats what's near it and grows where the ground "
        "allows, and people can live beside one for a generation if they're careful about which fields they plant. The "
        "Broodspiral Queen has dug a spiral toward something, tended her eggs and armoured her workers against a "
        "threat she saw coming, and nobody knows what she was expecting. Her screech goes straight through a "
        "caster's concentration, and at the end she goes into a frenzy that grows worse for every moment it lasts. "
        "Kill her and the hive loses its reason to keep growing.",
}

# ============================================================================== SHADOWPINE ALTAR (21-24)
# The Curse of Fenris ran in all three fights; it runs in Fenris's now, where his howl feeds on it. Tael's Moonbane
# still lays it, but his answer is the interrupt. The three shared Crushing Blow and Enrage, and Tael's kit carried a
# plain curse DoT named after the rule, which asked for decursing in a fight that's no longer about it.
SHADOWPINE = {
    "bonewarden_aldric": [
        dmg("Bone Hammer", 153),
        dict(dot("Grave Rot", 34, 3, 4, school="shadow", dispel_type="disease"), authored_mechanic="curse"),
        dmg("Warden's Ward", 124, cooldown=4, school="shadow",
            rider={"effect": "buff", "duration": 4, "stat_mods": {"armor": 50}}),
        dmg("Marrow Shatter", 124, cooldown=3, is_aoe=True),
        dmg("Ossuary Blow", 200, cooldown=4),
        dmg("Ground Slam", 145, cooldown=5, is_aoe=True),
        phase("The Circle Leans In", 40)],
    "curse_keeper_tael": [
        dmg("Curse Bolt", 162, school="shadow"),
        dot("Moonstone Ache", 36, 3, 4, school="shadow"),
        dmg("Moonbane", 107, cooldown=3, school="shadow",
            rider={"effect": "debuff", "duration": 3, "stat_mods": {"attack_power": -22}}),
        dmg("Lunar Eruption", 132, cooldown=3, school="arcane", is_aoe=True),
        dmg("Keeper's Lash", 210, cooldown=4, school="shadow"),
        dmg("Grave Vigil", 154, cooldown=5, school="shadow", is_aoe=True),
        dict(name="Dark Frenzy", kind="buff", amount=0, cooldown=99, mana_cost=0, school="shadow", duration=30,
             self_only=True, hp_below=0.35, stat_mods={"attack_power": 26})],
    "alpha_fenris": [
        dmg("Cursed Maw", 180),
        dot("Lycan Rend", 39, 3, 4),
        dmg("Howl of the Curse", 117, cooldown=3, school="shadow",
            rider={"effect": "debuff", "duration": 3, "stat_mods": {"armor": -30}}),
        dict(dmg("Moonfire Frenzy", 143, cooldown=4,
                 rider={"effect": "debuff", "duration": 1, "stat_mods": {"attack_power": 32}, "is_stun": True}),
             authored_mechanic="stun"),
        dmg("First Bite", 233, cooldown=4),
        dmg("Bone-Breaker", 324, cooldown=4)],
}
SHADOWPINE_LORE = {}
RFK_LORE = {
    "Charlga Razorflank": "Charlga Razorflank sits at the top of the Kraul on a platform of bones, in a hut of thorn and "
        "tusk, and nothing that happens in the hill below her is a secret from her. The hill's heart is hers. The "
        "ranger has four winters of measurements that say the thorn on that ridge grows because she wants it to, and "
        "that it'll wither by spring once she's gone. Her totemics plant their wards around her as fast as anyone can "
        "cut them down. When she's pressed she calls her spearhides up the hill, and at the end she tears the thorns "
        "themselves loose.",
}
DURNHOLDE_LORE = {
    "Magister Yvaine": "The Syndicate's binders are trained, and training needs a trainer. Magister Yvaine holds the west "
        "tower with a staff of Alterac work that somebody re-cut with less patience than its first maker, and she's the "
        "reason a scrap camp in the hills can field wizards at all. Her postings name who the Syndicate sent where. In "
        "a fight she hexes whoever is keeping the party alive, and on her worst days she pulls the mana out of every "
        "caster in the room and into herself.",
    "Baron Aliden Perenolde": "Baron Aliden Perenolde sits in the Lord's Hall of a keep his family never owned, holding "
        "court for a kingdom that was dissolved fifteen years ago. A smuggler's ledger named who paid, Yvaine's postings "
        "named who was sent and a remnant in Silverpine named what a dispossessed noble will do to get a country back, "
        "and all three threads run to him. He bleeds a party slowly, a cut at a time, and at the end he stops holding "
        "back. Alterac is gone. He doesn't believe it.",
}
GROMS_LORE = {
    "Lord Nightmare": "At the heart of Grom's Rest there's a throne, and Lord Nightmare is what all of this has been "
        "feeding. The satyrs, the imps, the hounds and the bindings in the eastern hall were never a garrison. They were "
        "a household keeping something alive. The interrogator calls it an eldritch horror and admits the words are "
        "imprecise, because the precise ones would take an hour. Its corruption seeps into everyone in reach, the dead "
        "climb up to stand beside it, and at the end it reaches for a dread that consumes the whole party. The "
        "interrogator's only advice is to never look straight at it.",
}
SEQUOIA_LORE = {
    "The Eldest": "The Eldest is the great tree's spirit, and it was awake when it came through the Integration. It has "
        "been bored, tapped, climbed and cut for so long that it lashes out at anything that moves. Its roots close over "
        "the feet of anyone who stands still too long, and when it's pressed it leans its whole weight down on the "
        "party. Spiritwalker Tohana doesn't want it destroyed. The tree will go on standing, and the spirit only needs "
        "to sleep, but the one way left to give it sleep is to beat it down.",
}
BFD_LORE = {
    "Aku'mai": "At the bottom of Blackfathom, under all of it, Aku'mai sleeps. The naga call it the Devourer. They call the "
        "turtle a god, and they don't call this one anything so small. Everything in the Deeps, the garrison, the "
        "tide-callers and Kelris whispering in the heart, has been an apparatus around this one sleeping thing. If it "
        "wakes, the Strand will be the least of the world's worries. As it comes to its senses it thrashes harder at "
        "whoever stands in front of it, and at the end it slams the temple floor until nothing in the room can stand.",
}

# ============================================================================== SHADOWFANG KEEP (21-25)
# The keep's ghosts haunted all five fights; they haunt Baron Silverlaine's now (his keep, his officers). The kits were
# already mostly their own; only the generic moves change, by name and nothing else, so the fights' tuning holds.
RENAMES = {
    "rethilgore": {"Crushing Blow": "Kennel-Master's Maul", "Enrage": "Kennel Rage"},
    "razorclaw": {"Crushing Blow": "Cleaver Chop", "Enrage": "Butcher's Temper"},
    "baron_silverlaine": {"Shadow Rend": "Lordly Rebuke", "Dark Frenzy": "The Baron's Grief"},
    "fenrus_devourer": {"Crushing Blow": "Jaws of the Pack", "Enrage": "Blood in the Water"},
    "archmage_arugal": {"Shadow Rend": "Void Lash", "Dark Frenzy": "The Archmage Unbound"},
    # Ambermill Tower (21-23): the wards' Arcane Overload runs in Hawren's fight only now; two kits carried a move by
    # that name, which read as the rule in fights it's no longer part of
    "magister_hawren": {"Arcane Overload": "Ward Spark"},
    "apothecary_helbrim": {"Thorned Lash": "Caustic Lash", "Wild Surge": "Second Bottle"},
    "archmage_atiesh": {"Arcane Overload": "Orrery Overload"},
    # Blackfathom Deeps (24-27): the kits shared Crushing Blow, Sweeping Cleave, Enrage, Thorned Lash and Wild Surge
    "ghamoo_ra": {"Crushing Blow": "Shell-Ram", "Sweeping Cleave": "Flipper Sweep", "Enrage": "Old Shell's Anger"},
    "lady_sarevess": {"Thorned Lash": "Coral Spear", "Wild Surge": "Tide-Fury"},
    "gelihast": {"Thorned Lash": "Barbed Hook", "Thrashing Storm": "Spray of Bilge", "Wild Surge": "Murloc Frenzy",
                 "Thorn Burst": "Net-Weight Swing"},
    "lorgus_jett": {"Thorned Lash": "Venom-Tipped Strike", "Wild Surge": "Storm in the Blood"},
    "old_serrakis": {"Crushing Blow": "Jaws of the Deep", "Sweeping Cleave": "Tail Lash", "Enrage": "Deepwater Fury"},
    "twilight_lord_kelris": {"Shadow Rend": "Whispered Ruin", "Dark Frenzy": "The Hammer Falls"},
    "akumai": {"Crushing Blow": "Devourer's Maw", "Sweeping Cleave": "Thrashing Coils", "Enrage": "Fully Awake"},
    # Scarlet Monastery (30-42): the kits were already each boss's own but for one Holy Fire too many
    "brother_corwin_ashe": {"Holy Fire": "Censer Fire"},
    # Razorfen Kraul (25-34): seven generic moves were shared; Aggem's kit Spirit Ward read as the rule's
    "roogug": {"Brutal Cleave": "Tusk Cleave", "Crushing Blow": "Warren Smash", "Crushing Blow II": "Second Smash",
               "Enrage": "Roogug Angry"},
    "blind_hunter": {"Crushing Blow": "Hunter's Haft", "Sweeping Cleave": "Blind Sweep", "Enrage": "Smells Blood",
                     "Bone-Breaker": "Pinning Shot"},
    "aggem_thorncurse": {"Spirit Ward": "Boar-Spirit Ward", "Thorned Lash": "Curse-Thorn Lash",
                         "Wild Surge": "Thorncurse Surge"},
    "earthcaller_halmgar": {"Thorned Lash": "Root Whip", "Thrashing Storm": "Dust Storm"},
    "thornjaw_the_gorger": {"Crushing Blow": "Gorger's Bite", "Sweeping Cleave": "Thorn-Back Swipe",
                            "Enrage": "Still Hungry", "Brutal Cleave": "Gnashing Cleave"},
    "overlord_ramtusk": {"Crushing Blow": "Overlord's Tusks", "Enrage": "Ramtusk's Pride", "Bone-Breaker": "Hoof Stamp"},
    "agathelos_the_raging": {"Crushing Blow": "Raging Gore", "Enrage": "Beyond Raging", "Brutal Cleave": "Tusk Rake"},
    "charlga_razorflank": {"Thorned Lash": "Chieftain's Lash", "Thrashing Storm": "Storm of Thorns"},
    # Durnholde Keep (26-30): Crushing Blow, Enrage and Brutal Cleave were shared
    "warden_stillwater": {"Crushing Blow": "Warden's Verdict", "Enrage": "No Parole"},
    "sergeant_varth": {"Enrage": "Hold the Gate!"},
    "houndmaster_sable": {"Crushing Blow": "Kennel Cudgel", "Enrage": "Loose the Kennels"},
    "the_turnkey": {"Crushing Blow": "Ring of Keys", "Enrage": "Lock Them All In", "Brutal Cleave": "Cell-Door Slam"},
    "baron_perenolde": {"Crushing Blow": "Baron's Riposte", "Enrage": "Alterac's Last Lord", "Brutal Cleave": "Family Blade"},
    # Grom's Rest (26-32): Shadow Rend and Dark Frenzy were shared three ways
    "groms_void_handmaiden": {"Shadow Rend": "Hollowing Touch", "Dark Frenzy": "Void Hunger"},
    "groms_felguard_overseer": {"Shadow Rend": "Fel Lash", "Dark Frenzy": "Overseer's Wrath"},
    "groms_lord_nightmare": {"Shadow Rend": "Unmaking", "Dark Frenzy": "The Dream Turns"},
    # Plague Depths (30-34): Shadow Rend and Dark Frenzy again
    "pd_plagueweaver_vex": {"Shadow Rend": "Threadbare Touch", "Dark Frenzy": "Weave Faster"},
    "pd_infected_noble": {"Dark Frenzy": "Noblesse Rots"},
    "pd_plague_keeper_voss": {"Shadow Rend": "Archivist's Grip"},
    "pd_vile_plague_abomination": {"Dark Frenzy": "Stitches Pop"},
    "pd_dark_sorcerer_zulketh": {"Shadow Rend": "Necrotic Lash", "Dark Frenzy": "The Plague Heart Beats"},
    # Stromgarde Keep (31-34): Enrage was shared, and Mollis's summon was "Call the Watchmans"
    "grevan_gatekeeper": {"Crushing Blow": "Gatekeeper's Haft", "Enrage": "The Gate Holds"},
    "lord_falconcrest": {"Enrage": "Pride of Alterac"},
    "sister_mollis": {"Call the Watchmans": "Call the Watchmen"},
    # Gurbashi Arena (36-38)
    "rakjan_ribcracker": {"Enrage": "The Crowd Wants More"},
    "zulgar_hammerfall": {"Enrage": "Three Generations Deep"},
    # the Deep Bloom (36-40): Arcane Burst, Arcane Overload and Wild Surge were shared
    "the_index": {"Arcane Burst": "Footnote Flare", "Arcane Overload": "Overdue Notice"},
    "the_second_copy": {"Thorned Lash": "Smudged Lash", "Wild Surge": "Third Pass"},
    "the_scriptor": {"Crushing Blow": "Heavy Quill", "Sweeping Cleave": "Margin Sweep"},
    "errata": {"Arcane Burst": "Misprint Burst", "Arcane Overload": "Running Ink"},
    "the_deep_bloom": {"Wild Surge": "Bloom Surge"},
    # the Lashings (46-49): Crushing Blow and Enrage were in four kits, with Searing Blast, Fire Nova, Inferno Surge,
    # Whirlwind and Cleaving Sweep besides
    "bosun_grell_tarpot": {"Crushing Blow": "Gangway Shove", "Enrage": "Thirty Years on the Plank"},
    "sailmaker_oona_flay": {"Crushing Blow": "Bolt of Canvas", "Enrage": "Twenty Years Idle", "Whirlwind": "Net Spin"},
    "powder_master_juss_wick": {"Searing Blast": "Powder Flash", "Fire Nova": "Barrel Burst",
                                "Inferno Surge": "Forty-One Barrels"},
    "quartermaster_nadd_kell": {"Crushing Blow": "Ledger Slam", "Enrage": "Articles Enforced",
                                "Cleaving Sweep": "Even Shares"},
    "captain_ardessa_rake": {"Crushing Blow": "Captain's Hilt", "Enrage": "Twenty-Two Years"},
    # the Mother Vein (50-51)
    "pitboss_grebble_vask": {"Crushing Blow": "Shift Hammer", "Enrage": "Eleven Thousand",
                             "Brutal Cleave": "Gallery Sweep"},
    "the_sump": {"Frost Lance": "Drowned Lance", "Frost Nova": "Cold Rising"},
    # the Cistern (52-53): Arcane Burst, Overload, Storm and Wave were in all four kits
    "resonance": {"Arcane Burst": "Struck Too Hard", "Arcane Overload": "Every Scale at Once",
                  "Arcane Storm": "The Seam Rings"},
    "the_siphon": {"Arcane Burst": "Pressure Burst", "Arcane Wave": "Backwash", "Arcane Overload": "Full Draw",
                   "Mana Lance": "Drawn Lance"},
    "the_standing_wave": {"Frost Lance": "Ice Spine", "Blizzard": "Freezing Spray"},
    "the_thirst": {"Arcane Burst": "Gulp", "Arcane Wave": "Heat Shimmer", "Arcane Overload": "The Fourth Year",
                   "Arcane Storm": "Dust Storm"},
    # Hearthglen (57-60)
    "scarlet_commander_marjhan": {"Flame Wave": "Mardenholde Fire"},
    # Khaz Varun (52-54)
    "gatewarden_hrun": {"Whirlwind": "Gate Sweep"},
    "the_crusher": {"Brutal Cleave": "Plate Shear"},
    "powderkeg_nix": {"Flame Wave": "Blast Wave"},
    "overseer_grall": {"Whirlwind": "Round the Hall"},
    "forge_lord_darrok": {"Flame Lance": "Anvil Spark"},
    "the_iron_mask": {"Savage Rend": "Rivet Gun"},
    "the_rock_borer_queen": {"Cleaving Sweep": "Mandible Sweep"},
    "flamespeaker_maud": {"Flame Lance": "Tongue of Fire"},
    "the_shadow_of_the_forge": {"Shadow Burst": "Soot Burst"},
    # Jaedenar (53-55)
    "inquisitor_xelthas": {"Shadow Burst": "Penitent Burst"},
    "the_duskwhisper_sisters": {"Shadow Burst": "Twin Burst", "Curse of Agony": "Whispered Agony",
                                "Drain Life": "Drink of the Sister"},
    "zethrak_the_pactbound": {"Searing Blast": "Pactfire"},
    "the_entropic_horror": {"Wave of Dread": "Wave of Unmaking"},
    "doomlord_kazrak": {"Flame Wave": "Legion Fire"},
    "grimbark_the_chained": {"Corrosive Spit": "Fel Sap"},
    # the Royal Hive (54-56)
    "hive_warden_kaszar": {"Brutal Cleave": "Threshold Cleave"},
    "resin_mother_vexith": {"Thorn Burst": "Resin Burst"},
    "tunnel_king_ruzzak": {"Whirlwind": "Tunnel Spin"},
    "royal_consort_zhirak": {"Crushing Blow": "Scythe Crush"},
    # the Emberdeep (55-58)
    "pack_alpha_cinderhound": {"Searing Blast": "Cinder Snap"},
    "basalt_guardian_vok": {"Whirlwind": "Column Spin"},
    "the_molten_serpent": {"Flame Lance": "Magma Spit"},
    "flame_oracle_ysmel": {"Flame Wave": "Ash Sermon"},
    "the_mountains_heart": {"Flame Wave": "Heartbeat Heat"},
    # the galleon (49-52)
    "mastmaster_corbin_ake": {"Crushing Blow": "Topgallant Drop"},
    "keelwarden_orso_brann": {"Skull Crack": "Keel Hammer"},
    "fleet_captain_orin_dace": {"Savage Rend": "Sabre Flourish", "Opened Up": "Blackwater Cut"},
    "glassmaw": {"Crushing Blow": "Crystal Jaw", "Sweeping Cleave": "Facet Sweep", "Enrage": "Glass Hunger",
                 "Brutal Cleave": "Vug Rake"},
}

# ============================================================================== THE BLOODSAIL RAIDER (40-42)
# The powder kegs ran in all four fights and three of the four asked the party to kill swabs; the kegs are Greave's
# now, and nobody else calls swabs. Each fight answers to something different (cover the tank, brace or decurse, heal
# a captive free, interrupt and cure), heroic included. The amounts keep the old kits' weight.
BLOODSAIL = {
    "bosun_harl_greave": [
        dmg("Bosun's Starter", 383),
        stun("Crack of the Rope", 342, cooldown=4),
        dmg("Lay About You", 302, cooldown=5, is_aoe=True),
        dmg("Belaying Pin", 330, cooldown=3),
        phase("All Hands", 40)],
    "topman_yanni_sear": [
        dmg("Rigging Hook", 399),
        dot("Rigging Knife", 69, 3, 3),
        dmg("Swing Across", 349, cooldown=4),
        dmg("Cut the Lines", 339, cooldown=5, rider={"effect": "debuff", "duration": 3, "stat_mods": {"agility": -38}}),
        dmg("Marlinspike", 678, cooldown=5),
        phase("Nothing Below but Water", 40)],
    "first_mate_oskar_vane": [
        dmg("First Mate's Sabre", 404),
        dmg("Press-Gang Shove", 333, cooldown=3),
        dot("Sabre Cut", 113, 5, 4),
        dmg("Hatch Cover", 687, cooldown=5),
        phase("Hold the Hatch", 40)],
    "captain_ruel_scuttler": [
        dmg("Scuttler's Cutlass", 420),
        dmg("Sweep the Cabin", 323, cooldown=5, is_aoe=True),
        dmg("Boarding Axe", 358, cooldown=3),
        dict(name="Ruel's Ward", kind="buff", amount=0, cooldown=6, mana_cost=0, school="physical", duration=4,
             self_only=True, stat_mods={}, absorb=630, authored_mechanic="shield")],
}
BLOODSAIL_LORE = {
    "Bosun Harl Greave": "Bosun Harl Greave runs the raider's weather deck with a rope's end and a voice that carries "
        "across two hulls. He lays that rope across whoever stands in front of him, again and again, until someone "
        "steps in to take it off them. His swabs run powder kegs up from the hold while he works, and they don't much "
        "care whose row the keg goes off in. There isn't a hand on that ship who hasn't felt the rope. Most of them "
        "would tell you it made them better sailors, and a few would tell you it made them pirates.",
    "Topman Yanni Sear": "Topman Yanni Sear lives in the raider's rigging and comes down out of it like a dropped knife. "
        "He picks someone from above and lands on them, and whoever stands beside them gets the rest of it. He curses "
        "the ones he hasn't dropped on yet, an old topman's curse that comes down when it's ready. When the deck gets "
        "too hot he goes back up the mast, out of reach, and waits. He's the first one over the rail in every "
        "boarding, and he has never once used the plank.",
    "First Mate Oskar Vane": "First Mate Oskar Vane holds the raider's hatchway, and he holds it the way first mates do, "
        "as though the ship would sink if he moved. He clears the hatch with his sabre when anyone crowds it. Anyone "
        "who gets too close he press-gangs, clapped in irons where they stand, and a healer has to work to get them "
        "back. No one passes him. That isn't a boast, it's the job, and he's been very good at the job for a long time.",
    "Captain Ruel Scuttler": "Captain Ruel Scuttler commands the raider from a cabin under the quarterdeck, and he took "
        "the name from the first ship he ever sank. He keeps a pistol at his belt and takes his time aiming it, and "
        "he'll put it into whoever looks weakest. When the fight starts to go against him he fights for the ship, "
        "harder every moment, and at the very end the rot on his old blade goes from one of you to the next. She's "
        "his, and he'll go down with her before he gives her up.",
}

# ============================================================================== ULDAMAN (40-45)
# The kits are the handbuilt ones (Revelosh's Chain Lightning, Ironaya's Knock Away, Galgann's Fire Nova are what they
# used in Classic) and stay. Ironaya's custodians and Archaedas's stewards go: each floor asks for kill priority once
# (Revelosh's brutes, the warders), and Ironaya's fight answers to a healing absorb now.
DROPS = {
    "ironaya": ("Custodians, Wake",),
    "archaedas": ("Rise, Stewards",),
    # Hearthglen: Tarsen's hounds were a taunt check, Marjhan's knights a second kill-the-adds
    "high_protector_tarsen": ("Loose the Mastiffs",),
    "scarlet_commander_marjhan": ("To Arms!",),
    # Scholomance: the student rule is Malicia's class; her own students were a second kill-the-adds
    "instructor_malicia": ("Class Is in Session",),
    # the Rotroot Deeps: Mossjaw's clan is the deeps' one kill-the-adds
    "mother_sporeheart": ("Seed the Air",),
    "rotwarden_kazthul": ("Open the Cages",),
    # the Royal Hive: the swarm is the Brood Nurse's own now; her larva were a second kill-the-adds
    "the_brood_nurse": ("Wake the Clutch",),
    # the Lashings: Rake's fight answers to a curse and a disease now; her rats were a taunt check
    "captain_ardessa_rake": ("Call the Rats",),
}
EIGHTH_LORE = {
    "The Old Bellwether": "The Eighth's herds went down with the ring, and the old lead ram has kept them together ever "
        "since. When he turns the herd, he picks out whoever's keeping the party alive and the rams run them down, and "
        "anyone standing beside them gets trampled too. When the whole herd stampedes, the party takes it together, and "
        "it's far kinder to a party that's ready for it.",
    "Sorrowgill, the Cloud Eel": "Something has been feeding on the wreck from the cloud, and on a heroic run it's "
        "coiled in its nest off the magistracy's edge. It drags someone off into the cloud and holds them there, and "
        "only healing pulls them back out before the cloud gives up what it's holding all at once. Its bite leaves a "
        "venom that builds in whoever's holding it.",
}
ULDAMAN_LORE = {
    "Ironaya": "Ironaya was the first thing in Uldaman to wake. She stands at the sealed stair at the top of the dig, and "
        "she hasn't let anyone past it since the doors opened, not the troggs, not the Dark Irons and not the League. "
        "She brings her verdict down on whoever stands in front of her, and the vault records the rest of you while "
        "she does. Pressed hard, she lets the floor run up over one of you and seal them in stone, and the longer it "
        "goes on the harder her own stone becomes. Whatever she's guarding, she doesn't think anyone who's come so far "
        "is fit to read it.",
}

AUDITED = {**RAGEFIRE, **GROTTO, **WAILING, **WIDOW, **BROOD, **SHADOWPINE, **BLOODSAIL}
LORE = {**RAGEFIRE_LORE, **GROTTO_LORE, **WAILING_LORE, **WIDOW_LORE, **BROOD_LORE, **BFD_LORE, **RFK_LORE, **DURNHOLDE_LORE, **GROMS_LORE, **SEQUOIA_LORE, **BLOODSAIL_LORE, **ULDAMAN_LORE, **EIGHTH_LORE}


def tagged(kit):
    return [dict(a, boss_rework=TAG) for a in kit]


def main():
    dry = "--dry" in sys.argv
    raw = KITS.read_text(encoding="utf-8")
    doc = json.loads(raw)
    missing = [k for k in list(AUDITED) + list(RENAMES) + list(DROPS) if k not in doc["kits"]]
    if missing:
        print("no such kits:", missing)
        return 1
    from tools.build_tempest_quests import voice_problems
    bad = [f"lore {k}: {p}" for k, t in LORE.items() for p in voice_problems(t)]
    if bad:
        print("\n".join(bad))
        return 1
    if dry:
        print(f"dry run clean: {len(AUDITED)} kits, {len(LORE)} lore entries")
        return 0
    for k, kit in AUDITED.items():
        doc["kits"][k] = tagged(kit)
    for k, names in DROPS.items():
        doc["kits"][k] = tagged([a for a in doc["kits"][k] if a["name"] not in names])
    for k, names in RENAMES.items():
        doc["kits"][k] = tagged([dict(a, name=names.get(a["name"], a["name"])) for a in doc["kits"][k]])
    from tools import build_gilded_canopy_content as GCC
    GCC._write(KITS, doc, raw)
    if BASE.exists():
        base = json.loads(BASE.read_text(encoding="utf-8"))
        gone = [k for k in list(AUDITED) + list(RENAMES) + list(DROPS) if base.pop(k, None) is not None]
        if gone:
            BASE.write_text(json.dumps(base, indent=1) + "\n", encoding="utf-8")
    from tools.atlas_lore import write_lore
    write_lore(LORE)
    print(f"{len(AUDITED)} boss kits authored, {len(RENAMES)} renamed, {len(LORE)} lore entries written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
