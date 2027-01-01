#!/usr/bin/env python3
"""Heroic-only bosses for the dungeons that were built without one (17 Dec 2026; the Sunken Grotto's and thirty-nine more came 31 Dec). Idempotent.

    PYTHONPATH=. python3 tools/build_old_heroic_bosses.py [--dry]

docs/heroic_design.md's stage 3 always meant "now and then a heroic-only boss", and none of the older dungeons got one.
Kyle, 17 Dec 2026: "heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old bosses
have stronger + new mechanics", then "audit old Dungeons + heroics". One boss each in eighteen dungeons outside Caelora,
spread across the levels and both continents. Each stands somewhere its dungeon had no boss, picked from the live maps
(open floor, at least 14 tiles from every other boss and 12 from the door, well into the run) and checked by eye on a
render of all eighteen, and each asks for two things, mixed across the set so no two in a row ask the same.

The older maps are generated or baked, not hand-specced, so their positions go in data/dungeons/heroic_only_bosses.json,
which world/zone_manager.heroic_boss_positions reads for a zone with no list of its own. The fights are in
combat/encounters/old_heroic_bosses.py. Each boss: a lean kit (basic and one heavier hit, and the summon an adds or fixate
mechanic needs), "heroic_only" in creatures.json (a normal clear doesn't count it), four items (ONE a kill, item level =
level + 3, rebuilt at 66 on heroic like every heroic drop), Atlas lore through tools/atlas_lore.py, a weight-0 row in its
dungeon's encounter table, and a sprite: its own "hb_" art when sheet HB1 lands (project doc claude/route_heroic_bosses_art_prompt.md), a stand-in
until then.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402

LOOT = ROOT / "data/loot/old_heroic_bosses_loot.json"
SPOTS = ROOT / "data/dungeons/heroic_only_bosses.json"

#: name -> (template, level, meant art, stand-in, school, basic, heavy, dungeon, (x, y), summon or None)
#: summon: (ability name = the script's adds/fixate mechanic, creature, max_casts)
ROSTER = {
    "Grokk the Pit-Drummer": ("humanoid_warrior", 17, "hb_grokk", "trogg", "physical", "Drumstick Smash",
                              "Pit Drum Crash", "Ragefire Chasm", (96, 169), ("Drum Up the Deep", "Ragefire Trogg", 3)),
    "The Dreamed Serpent": ("elemental_caster", 24, "hb_dreamed_serpent", "mutated_thing_1", "nature", "Dream-Fang",
                            "Coil of Sleep", "Wailing Caverns", (97, 166), None),
    "Ashenmaw, Mother of the Pack": ("humanoid_warrior", 25, "hb_ashenmaw", "worgen_1", "physical", "Rending Claws",
                                     "Pounce", "Shadowfang Keep", (167, 54), ("Feed the Pups", "Keep Worg", 3)),
    "The Deep Mandible": ("beast_large", 24, "hb_deep_mandible", "silithid_worker_1", "physical", "Mandible Snap",
                          "Burrow Strike", "The Broodspiral", (194, 146), None),
    "Tidecaller Nessara": ("humanoid_caster", 26, "hb_nessara", "naga_myrmidon_1", "frost", "Tidal Lash",
                           "Undertow Bolt", "Blackfathom Deeps", (152, 160), None),
    "The Ridge Thorn": ("elemental_bruiser", 34, "hb_ridge_thorn", "cs_thorn_bramble", "nature", "Thorn Lash",
                        "Briar Crush", "Razorfen Kraul", (120, 176), None),
    "The First Trial": ("undead_warrior", 34, "hb_first_trial", "abomination_1", "nature", "Stitched Fist", "Vat Slam",
                        "Plague Depths", (127, 68), ("Feed the Vats", "Plague Zombie", 3)),
    "Ambrose Vell, the Writ-Forger": ("humanoid_caster", 34, "hb_writ_forger", "syndicate_rogue_1", "arcane",
                                      "Inked Quill", "Sealing Wax Burn", "Stromgarde Keep", (147, 70), None),
    "Pyre-Abbess Margarethe Strand": ("humanoid_caster", 42, "hb_pyre_abbess", "sc_chaplain", "fire", "Censer Swing",
                                      "Brand of Purity", "Scarlet Monastery: Cathedral", (100, 69),
                                      ("Zealots, Seize Them", "Scarlet Monk", 3)),
    "The Appendix": ("elemental_caster", 40, "hb_appendix", "elemental_air_1", "nature", "Spore Footnote",
                     "Cross-Reference", "The Deep Bloom", (99, 31), ("Further Reading", "Spore Scribe", 3)),
    "Custodian Tabulus": ("elemental_bruiser", 45, "hb_tabulus", "kh_temple_guardian", "physical", "Tablet Slam",
                          "Weight of Record", "Uldaman", (69, 104), None),
    "Bilge-Mother Hettie Crane": ("humanoid_warrior", 49, "hb_hettie", "pirate_cutthroat_1", "physical", "Gutting Knife",
                                  "Bilge Bucket", "The Lashings", (79, 66), None),
    "The Mason Who Stayed": ("undead_warrior", 54, "hb_mason", "dark_iron_digger", "physical", "Mason's Maul",
                             "Mortar and Stone", "Khaz Varun, the Black Hollow", (54, 84), None),
    "Mor'vash the Gatekeeper": ("demon_caster", 55, "hb_morvash", "fw_felguard", "physical", "Gatekeeper's Glaive",
                                "Black Gate Slam", "Jaedenar", (37, 58), None),
    "The Firstborn Ember": ("elemental_caster", 58, "hb_firstborn_ember", "elemental_fire_1", "fire", "Ember Lash",
                            "Magma Gout", "The Emberdeep", (113, 140), None),
    "Smokewing, Keeper of the Bargain": ("beast_large", 57, "hb_smokewing", "black_drake", "physical", "Raking Talons",
                                         "Wing Buffet", "The Black Ordu", (66, 72), None),
    "Lecturer Morlaine Vosk": ("humanoid_caster", 58, "hb_vosk", "pl_cult_lieutenant", "shadow", "Pointer of Bone",
                               "Graded Harshly", "Scholomance", (36, 112),
                               ("Practical Demonstration", "Reanimated Corpse", 3)),
    "Bellringer Aldous": ("undead_caster", 59, "hb_bellringer", "banshee", "shadow", "Bell-Rope Lash", "Toll",
                          "Stratholme", (134, 72), ("Answer the Bell", "Ghostly Citizen", 2)),
    "Inkmaw": ("beast_large", 13, "hb_inkmaw", "dn_rare_kraken", "physical", "Sucker Slap", "Eight-Armed Squeeze",
               "Sunken Grotto of the Deep", (93, 78), None),
}

#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Grokk the Pit-Drummer": [
        ("Pit-Drummer's Mallet", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Vent-Scorched Wraps", "wrist", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Drumskin Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Troggbone Fetish", "neck", "of the Physician", None, "spi_healer")],
    "The Dreamed Serpent": [
        ("Dreamscale Leggings", "legs", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Sleepwalker's Staff", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Coil-Patterned Hauberk", "chest", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Waking Fang", "main_hand", "of the Sorcerer", ("w", "dagger"), "int_caster")],
    "Ashenmaw, Mother of the Pack": [
        ("Den-Mother's Mantle", "shoulder", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Pack-Hide Cloak", "back", "of the Defender", None, "str_physical"),
        ("Moonlit Fang Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Ashen Pelt Gauntlets", "hands", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "The Deep Mandible": [
        ("Spiral-Digger's Cleaver", "two_hand", "of the Champion", ("w", "axe_2h"), "str_physical"),
        ("Resin-Sealed Girdle", "waist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Chitin-Plated Boots", "feet", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Spiral Ring", "ring", "of the Sorcerer", None, "int_caster")],
    "Tidecaller Nessara": [
        ("Tidecaller's Scepter", "main_hand", "of the Physician", ("w", "mace_1h"), "spi_healer"),
        ("Drowned Temple Robe", "chest", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Naga-Scale Greaves", "legs", "of the Defender", ("a", "plate"), "str_physical"),
        ("Undertow Bracers", "wrist", "of the Monkey", ("a", "leather"), "agi_physical")],
    "The Ridge Thorn": [
        ("Thornheart Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Barbed Vine Belt", "waist", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Ridge-Grown Bow", "ranged", "of the Hunt", ("w", "bow"), "agi_physical"),
        ("Bramblewoven Hood", "head", "of the Prophet", ("a", "cloth"), "spi_healer")],
    "The First Trial": [
        ("Trial Subject's Shackles", "wrist", "of the Champion", ("a", "plate"), "str_physical"),
        ("Apothecary's Vial Belt", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Stitched Leather Leggings", "legs", "of the Assassin", ("a", "leather"), "agi_physical"),
        ("Plaguewater Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster")],
    "Ambrose Vell, the Writ-Forger": [
        ("Forged Seal Ring", "ring", "of the Invoker", None, "int_caster"),
        ("Writ-Forger's Ledger", "off_hand", "of the Prophet", ("w", "tome"), "spi_healer"),
        ("Syndicate Courier Boots", "feet", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Counterfeit Crest Spaulders", "shoulder", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Pyre-Abbess Margarethe Strand": [
        ("Pyre-Abbess's Censer", "main_hand", "of the Physician", ("w", "mace_1h"), "spi_healer"),
        ("Pale Flame Vestments", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Zealot's Iron Sabatons", "feet", "of the Champion", ("a", "plate"), "str_physical"),
        ("Kindling Gloves", "hands", "of the Tiger", ("a", "leather"), "agi_physical")],
    "The Appendix": [
        ("Footnoted Grimoire", "off_hand", "of the Invoker", ("w", "tome"), "int_caster"),
        ("Mycelium-Bound Spaulders", "shoulder", "of the Defender", ("a", "plate"), "str_physical"),
        ("Margin-Inked Wraps", "wrist", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Spore-Stitched Gloves", "hands", "of the Restorer", ("a", "cloth"), "spi_healer")],
    "Custodian Tabulus": [
        ("Ledger-Stone Maul", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Catalogue Keeper's Belt", "waist", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Petrified Tablet", "off_hand", "of the Sorcerer", ("w", "tome"), "int_caster"),
        ("Custodian's Signet", "ring", "of the Prophet", None, "spi_healer")],
    "Bilge-Mother Hettie Crane": [
        ("Bilge-Mother's Ladle", "main_hand", "of the Physician", ("w", "mace_1h"), "spi_healer"),
        ("Tar-Stiffened Coat", "chest", "of the Monkey", ("a", "leather"), "agi_physical"),
        ("Lashing Rope Belt", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Barnacled Greathelm", "head", "of the Defender", ("a", "plate"), "str_physical")],
    "The Mason Who Stayed": [
        ("Mason's Last Chisel", "main_hand", "of the Assassin", ("w", "dagger"), "agi_physical"),
        ("Mason's Mortar Gauntlets", "hands", "of the Champion", ("a", "plate"), "str_physical"),
        ("Hollow-Dark Hood", "head", "of the Invoker", ("a", "cloth"), "int_caster"),
        ("Sixth Day Cloak", "back", "of the Owl", None, "agi_int_hybrid")],
    "Mor'vash the Gatekeeper": [
        ("Black Gate Glaive", "two_hand", "of the Champion", ("w", "polearm"), "str_physical"),
        ("Pactbinder's Wraps", "wrist", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Gatekeeper's Chain Leggings", "legs", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Fel-Bound Amulet", "neck", "of the Sorcerer", None, "int_caster")],
    "The Firstborn Ember": [
        ("Firstborn Cinder Staff", "two_hand", "of the Invoker", ("w", "staff"), "int_caster"),
        ("Lake-Glass Pauldrons", "shoulder", "of the Hunt", ("a", "mail"), "agi_physical"),
        ("Cooled Basalt Girdle", "waist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Ember-Heart Charm", "neck", "of the Prophet", None, "spi_healer")],
    "Smokewing, Keeper of the Bargain": [
        ("Smokewing's Talon", "main_hand", "of the Tiger", ("w", "fist_weapon"), "agi_physical"),
        ("Black Horsehair Mantle", "shoulder", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Bargain-Branded Vest", "chest", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Ash-Scaled Legplates", "legs", "of the Champion", ("a", "plate"), "str_physical")],
    "Lecturer Morlaine Vosk": [
        ("Lecturer's Bone Pointer", "ranged", "of the Invoker", ("w", "wand"), "int_caster"),
        ("Graded Exam Robes", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Darrowmere Chain Boots", "feet", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Demonstrator's Gloves", "hands", "of the Monkey", ("a", "leather"), "agi_physical")],
    "Bellringer Aldous": [
        ("Bell-Rope Flail", "main_hand", "of the Champion", ("w", "mace_1h"), "str_physical"),
        ("Tolling Bell Shield", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Belfry Silk Leggings", "legs", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Purge-Day Cloak", "back", "of the Hunt", None, "agi_physical")],
    "Inkmaw": [
        ("Inkmaw's Beak", "main_hand", "of the Tiger", ("w", "dagger"), "agi_physical"),
        ("Ink-Stained Robe", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Kelp Garden Belt", "waist", "of the Physician", ("a", "cloth"), "spi_healer"),
        ("Octopus Eye Pendant", "neck", "of the Champion", None, "str_physical")],
}

LORE_TEXT = {
    "Grokk the Pit-Drummer": "Grokk beats the war drum in the lower spurs, and every trogg in the chasm comes when it "
                             "sounds. On a heroic run he's down there drumming, and the troggs keep climbing up out of "
                             "the dark to stand with him, each of them making him bolder. When the vents roar he marks "
                             "someone to stand over the worst of them, and the heat builds under them until it bursts "
                             "out round them, unless the mark's lifted or they're braced when it goes.",
    "The Dreamed Serpent": "Naralex dreamed a serpent, and on a heroic run it has crawled out of the dream and into the "
                           "great cavern. It sings someone down into a dream of drowning, and they can't wake until "
                           "enough healing pulls them back out. It winds its coils tighter round whoever holds it, and "
                           "if nobody else shields them in time it crushes them.",
    "Ashenmaw, Mother of the Pack": "Ashenmaw was the first of Pyrewood's people to come out of Arugal's door on four "
                                    "legs, and every worgen in the valley is her get. On a heroic run she's in a "
                                    "room off the keep's north-east with her pups, and they go straight for whoever's keeping the "
                                    "party alive. She drags someone off to her den when she can, and they don't come "
                                    "back unless the party hurts her enough to make her drop them.",
    "The Deep Mandible": "The spiral goes somewhere, and on a heroic run the beast that dug it waits on the outer turn. "
                         "Its mandibles sweep a whole row of the party at once. It buries someone under the spoil it "
                         "digs, and only healing brings them back out. If the fight drags on, the hive stirs behind it.",
    "Tidecaller Nessara": "Nessara called the dark water into the temple, and on a heroic run she's still in the "
                          "great hall calling it. She lays a drowning curse on someone that jumps to the next person "
                          "every time it's left alone. When she raises the tide around her, every spell thrown at her "
                          "comes back on its caster.",
    "The Ridge Thorn": "The ranger's four winters of measurements were right: the thorn on the ridge grows because "
                       "something wants it to, and on a heroic run that something has stood up. It pulls a thicket "
                       "round itself that turns most blows aside for a while. Its barbs work deeper into whoever "
                       "holds it until they're drawn out.",
    "The First Trial": "Before the Royal Apothecary Society sealed these rooms, they tried their first plague on "
                       "something, and on a heroic run it's still in the upper hall. It holds someone down for "
                       "observation, and only enough healing gets them loose before it bursts over everyone else. It "
                       "keeps the vats fed with the dead, and every zombie that climbs out of them drives it harder.",
    "Ambrose Vell, the Writ-Forger": "Every beautiful forged writ that says Stromgarde belongs to the Syndicate was "
                                     "written by Ambrose Vell. On a heroic run he's at his desk in a chamber off the "
                                     "east side, and he seals a writ against one of the party that comes due a few "
                                     "moments later, unless it's lifted or they're braced when it does. He can write a "
                                     "person out of the keep altogether, and they stay written out until the party "
                                     "makes him regret it.",
    "Pyre-Abbess Margarethe Strand": "Margarethe Strand lit the pyres on the Darrowmere road, and on a heroic run "
                                     "she's in the fountain courtyard lighting another. Her zealots seize whoever's "
                                     "keeping the party alive and won't let go until they're pulled off. When she "
                                     "starts the prayer that lights the pyre, somebody had better stop her before it's "
                                     "finished.",
    "The Appendix": "Every library has an appendix, and the Bloom built one. On a heroic run it fills a reading room "
                    "off the upper stacks, and it sends its scribes out for further reading, each of them making it "
                    "hit harder. While it's making a note in the margin, every spell thrown at it gets copied straight "
                    "back at its caster.",
    "Custodian Tabulus": "Tabulus kept the dig's ledger in stone, and on a heroic run it stands at the dig's mouth "
                         "cataloguing everyone who comes in. It writes someone into its tablets a line at a time, and "
                         "the stone creeps over them until a dispel scrapes it off. Now and then it brings every "
                         "tablet in the dig down at once, and the party that's braced for it shares the weight far "
                         "better.",
    "Bilge-Mother Hettie Crane": "Hettie Crane has kept the Lashings' bilges for thirty years, and on a heroic run "
                                 "she's in the fourth hull with her buckets. She slops bilge muck over herself, and "
                                 "while it's on her every blow that lands splashes back on whoever struck it. She drags "
                                 "someone down into the bilge, and they stay under until the party hurts her enough to "
                                 "let them go.",
    "The Mason Who Stayed": "The first party the Thane sent into Khaz Varun had a mason with it, and he got six days "
                            "in. On a heroic run he's still there in the long hall, building. He walls someone in where "
                            "they stand, and they stay walled in until the party breaks him off it. The hollow closes "
                            "round the fight while he works, so don't let it run long.",
    "Mor'vash the Gatekeeper": "The Shadow Council keep a demon at the Black Gate's inner door, and on a heroic run "
                               "Mor'vash is standing in a side cave to the west. When it raises its pact shield, blows "
                               "glance off, and the shield bites back at whoever keeps swinging. It puts the "
                               "summoning's mark on someone, and the mark burns its way to a blast unless it's lifted "
                               "or they're braced when it goes.",
    "The Firstborn Ember": "Everything in the Emberdeep came out of the lake, and on a heroic run the first thing that "
                           "ever did is waiting on the south shore. When it calls the lake up the whole party takes "
                           "the heat together, and it's far kinder to a party that's ready for it. Its skin cools to "
                           "glass now and then, and spells cast at it then come straight back.",
    "Smokewing, Keeper of the Bargain": "Smokewing is the black drake the dragons sent to hold Khan Temir to his "
                                        "bargain, and on a heroic run it has come down into the ordu's long hall. It "
                                        "snatches someone up into the smoke, and they don't come down until the party "
                                        "hurts it enough to make it let go. It brands whoever's holding it with the "
                                        "bargain's mark, and the brand burns hotter until someone dispels it.",
    "Lecturer Morlaine Vosk": "Morlaine Vosk teaches the first-year practical in Scholomance, and on a heroic run she "
                              "has brought her class to the south lecture room. Her corpses go straight for whoever's "
                              "keeping the party alive, and they won't stop until someone pulls them off. She sets one "
                              "of the party a final examination, and when the time runs out it goes badly for them and "
                              "everyone near them, unless the paper's taken away or they're braced for it.",
    "Bellringer Aldous": "Aldous rang the bell on the morning of the purge, and on a heroic run he's still ringing it "
                         "in the east hall. The tolling passes from one of the party to the next until it's "
                         "dispelled. The city's ghosts answer the bell and stand round him, and while they stand they "
                         "take the blows meant for him.",
    "Inkmaw": "The Kelp Garden belongs to an old octopus the naga named Inkmaw, and they feed it so it leaves them alone. On "
              "a heroic run it's hungry. It drags someone down into the kelp and holds them under until the party hurts "
              "it enough to let go. Its ink is poison, and it builds up on whoever's holding it until somebody cures it.",
}


#: THE OTHER THIRTY-NINE (31 Dec 2026). Kyle: "All Dungeons need heroic boss". Who they are is in tools/heroic_bosses_data_2.py, and each wears a recolored,
#: turned-round copy of a creature the game already had ("hb2_" in assets/creatures), so none of them looks like the thing it's cut from.
SUFFIX = {"int_caster": ("of the Sorcerer", "of the Invoker"), "spi_healer": ("of the Physician", "of the Prophet", "of the Restorer"), "agi_int_hybrid": ("of the Owl",),
          "str_int_hybrid": ("of the Eagle",), "agi_physical": ("of the Tiger", "of the Monkey", "of the Assassin")}


def _second_set():
    from tools.heroic_bosses_data_2 import BOSSES
    for n, (who, d) in enumerate(BOSSES.items()):
        art = "hb2_" + kit_slug(who)
        ROSTER[who] = (d["template"], d["level"], art, d["art"][0], d["school"], d["basic"], d["heavy"], d["dungeon"], tuple(d["at"]), None)
        LORE_TEXT[who], POOLS[who] = d["lore"], []
        for i, row in enumerate(d["loot"]):
            name, slot, kind, stats = (x.strip() for x in row.split("|"))
            typ = None if kind == "-" else ("a" if kind in ("cloth", "leather", "mail", "plate") else "w", kind)
            if stats == "str_physical":
                suffix = "of the Defender" if kind in ("shield", "plate") else "of the Champion"
            elif kind in ("mail", "bow", "crossbow") and stats == "agi_physical":
                suffix = "of the Hunt"
            else:
                suffix = SUFFIX[stats][(n + i) % len(SUFFIX[stats])]
            POOLS[who].append((name, slot, suffix, typ, stats))


_second_set()


def paint():
    """The second set's pictures, for any that aren't there yet: turned round, the hue moved, more or less color, lighter or darker."""
    from PIL import Image, ImageOps
    from tools.heroic_bosses_data_2 import BOSSES
    for who, d in BOSSES.items():
        out = ROOT / "assets/creatures" / f"hb2_{kit_slug(who)}.png"
        if out.exists():
            continue
        src, hue, sat, val = d["art"]
        im = ImageOps.mirror(Image.open(ROOT / "assets/creatures" / f"{src}.png").convert("RGBA"))
        alpha = im.getchannel("A")
        h, s, v = im.convert("RGB").convert("HSV").split()
        h = h.point(lambda x, k=round(hue * 255 / 360): (x + k) % 256)
        s = s.point(lambda x, k=sat: min(255, int(x * k)))
        v = v.point(lambda x, k=val: min(255, int(x * k)))
        im = Image.merge("HSV", (h, s, v)).convert("RGB")
        im.putalpha(alpha)
        im.save(out)


def sprite(name):
    meant, standin = ROSTER[name][2], ROSTER[name][3]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


def kit(name):
    r = ROSTER[name]
    b = GCC.B(r[1])
    k = [dmg(r[5], int(b * 1.25), school=r[4]), dmg(r[6], int(b * 1.6), cooldown=4, school=r[4])]
    if r[9]:
        ability, creature, casts = r[9]
        cre = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"][creature]
        k.append({"name": ability, "kind": "summon", "amount": 0, "cooldown": 6, "mana_cost": 0,
                  "summon": {"name": creature, "template": cre["template"], "kit": cre.get("ability_kit"),
                             "count": 1, "level_offset": -1, "max_alive": 2, "max_casts": casts}})
    return k


def _dungeon_rows(enc, dungeon):
    """The dungeon's own table: the row under a zone's "caves" (Stromgarde Keep and Jaedenar are also overworld
    subzones of the same name, with tables of their own)."""
    found = []

    def walk(node, key=None, parent=None):
        if isinstance(node, dict):
            if (node.get("name") or key) == dungeon and isinstance(node.get("creatures"), dict) and parent == "caves":
                found.append(node)
            for k, v in node.items():
                walk(v, k, key)
    walk(enc)
    return found


RULES_START = "    # OLDER DUNGEONS' HEROIC-ONLY BOSSES (generated by tools/build_old_heroic_bosses.py; do not edit by hand)\n"
RULES_END = "    # END OLDER DUNGEONS' HEROIC-ONLY BOSSES\n"


def write_sprite_rules():
    from tools import build_admiralty_yards_content as AY
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a, b = s.index(RULES_START), s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert AY.RULES_START in s
        s = s.replace(AY.RULES_START, block + AY.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def check(loot):
    import importlib
    bad = []
    if set(POOLS) != set(ROSTER) or set(LORE_TEXT) != set(ROSTER):
        bad.append("pools, lore and the roster differ")
    if len({r[7] for r in ROSTER.values()}) != len(ROSTER):
        bad.append("two heroic-only bosses in one dungeon")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in ROSTER if n not in SCRIPTED]
    enc = json.loads(ENCOUNTERS.read_text(encoding="utf-8"))
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        if len(_dungeon_rows(enc, r[7])) != 1:
            bad.append(f"{r[7]}: {len(_dungeon_rows(enc, r[7]))} encounter rows")
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[1]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
        if r[9] and r[9][1] not in existing:
            bad.append(f"{name} summons {r[9][1]}, who doesn't exist")
    from entities.monster import Monster
    for name, r in ROSTER.items():
        try:
            Monster(name, r[0], r[1])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name {n}" for n, c in Counter(names).items() if c > 1]
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    importlib.reload(CS)
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    paint()
    write_sprite_rules()
    roster = {n: (r[0], r[1], r[1], 2.5) for n, r in ROSTER.items()}
    loot, rows = build_loot(POOLS, roster, 3, "ohb_")
    filed = json.loads(LOOT.read_text(encoding="utf-8")) if LOOT.exists() else {}
    for who in loot:                                     # what's on file has been through the game's own gear passes since: only a new boss's is written
        if [i["name"] for i in filed.get(who) or []] == [i[0] for i in POOLS[who]]:
            loot[who] = filed[who]
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} heroic-only bosses")
        return 1 if bad else 0
    creatures = {n: {"template": r[0], "level_range": [r[1], r[1]], "is_boss": True, "ability_kit": kit_slug(n),
                     "boss_multiplier": 2.5, "heroic_only": True} for n, r in ROSTER.items()}
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for name, r in ROSTER.items():
        _dungeon_rows(enc, r[7])[0]["creatures"][name] = 0      # a boss: never rolled as trash
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore
    write_lore(LORE_TEXT)
    spots = {"_notes": ("Heroic-only boss positions for the older dungeons, whose maps are generated or baked "
                        "(world/zone_manager.heroic_boss_positions reads this for a zone with no list of its own). "
                        "Written by tools/build_old_heroic_bosses.py.")}
    spots.update({r[7]: [[r[8][0], r[8][1], n]] for n, r in ROSTER.items()})
    SPOTS.write_text(json.dumps(spots, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    out = {"_notes": ("Boss loot for the heroic-only bosses placed by file. ONE item per kill from the boss's "
                      "four; item_level = boss level + 3 (a heroic run rebuilds it at 66). Hand-authored in "
                      "tools/build_old_heroic_bosses.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/plain_attacks.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} heroic-only bosses; {sum(len(v) for v in loot.values())} items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
