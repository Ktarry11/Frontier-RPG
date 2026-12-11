#!/usr/bin/env python3
"""
Mulgore's farming: the Horn's bounty board at Bloodhoof, its named elites, and hand-crafted loot for every one of
Mulgore's rares (docs/mulgore_act4_plan.md, The Mulgore callboard).

    PYTHONPATH=. python3 tools/build_mulgore_bounties.py

Kyle, 5 Dec 2026: "I want to have mulgore hold all its farming potential even with the phased building / choices",
"so special callboards here works - good idea", and the board pays gold, the elites' own loot, Callboard Marks, and
Unbroken Horn standing under the Horn's ceiling. "Keep in mind players are loot whores."

WHAT IT WRITES (its own entries only, every run):
  - data/creatures/creatures.json, ability_kits.json: the twelve bounty elites. Each is a named version of a creature
    Mulgore already has (REUSE: its sprite and its kit, plus an enrage), quest_only, so it walks only while someone holds
    its bounty, and placed by rare_in (world/creature_manager reads it) so no zone builder has to know about it.
  - data/loot/mulgore_rare_loot.json: three or four hand-crafted rares for every Mulgore rare and every bounty elite.
    Before this, none of Mulgore's rares dropped anything of their own.
  - data/quests/callboard_mulgore.json: the bounties, on the board's own tab ("Horn Bounties", only on Bloodhoof's
    board; world/callboard.tabs_for). Four a day from the twelve, the same four for everyone, turning over with the
    market day. Each pays gold, Marks and Horn standing (factions.json, under the Horn's cap_standing).
  - data/npcs/ambient_npcs.json: the board itself, in Bloodhoof by the totem, once the count's been read
    (mq4_the_count).

CHOICE-PROOF: the list is the same on every path, and no choice takes an elite or a rare off it (the Pit-Warden and the
Never-Finished both drop full tables, and Act 5's breaches will add, never replace). Prestige never resets any of it.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_mulgore_creatures import enrage  # noqa: E402

TAB = "bounty"
BOARD = "callboard_bloodhoof"
OUT_QUESTS = ROOT / "data/quests/callboard_mulgore.json"
OUT_LOOT = ROOT / "data/loot/mulgore_rare_loot.json"
SIGN = "Signed, Tracker Hesta Windmane, for the Unbroken Horn."
GOLD, MARKS, REP = 16000, 4, 100
ELITE_ILVL, RISEN_ILVL, RARE_ILVL = 66, 68, 66

#: zone display name -> (zone key, map)
ZONES = {"The Quillboar Ground": "quillboar_ground", "Narache": "narache",
         "The Bloodhoof Approach": "bloodhoof_approach", "Western Mulgore": "western_mulgore",
         "The Fallen Bluff Approach": "the_fallen_bluff_approach"}

# (name, slot, suffix, ("a", armour) | ("w", weapon) | None, flavour)
#: THE BOUNTY ELITES: name -> (base creature, template, zone, subzone, level, boss multiplier, notice, accept, turn-in,
#: loot). Each is a named one of a kind Mulgore already has, and wears its sprite.
ELITES = {
    # ---------------------------------------------------------------- the Quillboar Ground
    "Gorehide Butcher-Chief": (
        "Gorehide Brute", "humanoid_warrior", "The Quillboar Ground", "The Gorefields", 61, 2.2,
        "A notice with a cleaver drawn on it in charcoal: the biggest Gorehide on the Gorefields has started hanging "
        "what it kills on the old fence posts, and the scouts going west won't pass it. It's twice the size of the "
        "others and it carries a butcher's cleaver it took off somebody's cart. The Horn wants it down, and nobody "
        "should go alone. " + SIGN,
        "It works the fence line on the Gorefields' east side. Bring friends, because it calls the others when it's "
        "hurt.",
        "That's the cleaver, and the fence posts can come down now. The Horn's pouch is under the board.",
        [("Butcher-Chief's Cleaver", "main_hand", "of the Bear", ("w", "axe_1h"), "It's been sharpened on bone."),
         ("Gorefield Fence-Wire Belt", "waist", "of the Monkey", ("a", "leather"), "Barbed, and wound round twice."),
         ("Hog-Hide Hauberk", "chest", "of the Prophet", ("a", "mail"), "Thick, rank and very hard to cut.")]),
    "Mother Thornspit": (
        "Thornspitter", "humanoid_ranged", "The Quillboar Ground", "Brambleblade Ravine", 61, 2.2,
        "A notice pinned with a thorn as long as a finger: an old Thornspitter sow in Brambleblade Ravine has taught "
        "the young ones to shoot at anything that moves on the ravine road. She shoots first and best, and she never "
        "comes out of the brambles. Two of our runners have come back full of thorns. The Horn wants her quiet. " + SIGN,
        "She sits high in the ravine's north brambles. Rush her, because she'll shoot you full of holes at range.",
        "The young ones scattered when she fell, and the ravine road's open again. Your pouch is under the board.",
        [("Mother Thornspit's Longbow", "ranged", "of the Hunt", ("w", "bow"), "Strung with something that sings."),
         ("Bramble-Ravine Stalker Hood", "head", "of the Tiger", ("a", "leather"), "It smells of sap and old blood."),
         ("Thornspit Sash", "waist", "of the Sorcerer", ("a", "cloth"), "Every thorn in it points outward.")]),
    "Old Splithorn": (
        "Splithorn Kodo", "beast_large", "The Quillboar Ground", "Red Rocks", 61, 2.2,
        "A notice with a hoofprint stamped on it in red clay: the oldest Splithorn kodo in Mulgore walks the Red "
        "Rocks, and its horn has split all the way to the skull. The tauren say it was the Red Rocks' own herd bull "
        "before the eclipse. It charges anything on two legs now. The Horn wants it put to rest, properly. " + SIGN,
        "It circles the Red Rocks at dusk. Don't stand in front of it when it lowers its head.",
        "The old bull's at rest, and the tauren at the pyres sang for it last night. Your pouch is under the board.",
        [("Split Herd-Horn Maul", "main_hand", "of the Champion", ("w", "mace_2h"), "Half a horn, bound to a haft."),
         ("Red Rocks Herd-Hide Boots", "feet", "of the Owl", ("a", "mail"), "Worn soft by a long, long walk."),
         ("Old Bull's Shoulderguards", "shoulder", "of the Defender", ("a", "plate"), "Heavy as the bull was.")]),
    "Hesk Thornmaw, Risen": (
        "Chieftain Hesk Thornmaw", "humanoid_warrior", "The Quillboar Ground", "The Line", 62, 2.4,
        "A notice in Grenna's square hand, pinned dead centre: Hesk Thornmaw got up again. The scouts saw him on the "
        "Line last night, walking the same ground we killed him on, with the brambles grown back through him. The "
        "dead keep rising out here, and he was always going to be one of them. Kill him again, and keep killing him "
        "every time he gets up. Bring a group. " + SIGN,
        "He walks where the Line was, and he still fights like a chieftain. Don't let him get his back to the brambles.",
        "Down again. He'll get up again, too, and when he does, he'll be back on the board. Your pouch is under it.",
        [("Thornmaw's Risen War-Tusk", "main_hand", "of the Bear", ("w", "polearm"), "Brambles grow from the haft."),
         ("Bramble-Grown Legguards", "legs", "of the Monkey", ("a", "mail"), "The thorns grow back every night."),
         ("Twice-Fallen Chieftain's Crown", "head", "of the Prophet", ("a", "plate"), "It was his. It is again.")]),
    # ---------------------------------------------------------------- Narache
    "The Chain-Father": (
        "Chainwarden", "humanoid_warrior", "Narache", "The Hook Orchard", 61, 2.2,
        "A notice with a chain link drawn on it: something in the Hook Orchard wears more chain than any Chainwarden, "
        "and the others bow to it. The scouts call it the Chain-Father. It drags its chains through the Orchard every "
        "night, and the sound carries all the way to the camp. The Horn wants it silent. " + SIGN,
        "It's slow until it's close, and then it isn't. Stay out of its chains' reach, or it'll pull you in.",
        "The Orchard's quiet at night now. I didn't know quiet could sound like that. Your pouch is under the board.",
        [("Chain-Father's Flail", "main_hand", "of the Champion", ("w", "mace_1h"), "Three chains, and no handle left."),
         ("Links of the Chain-Father", "waist", "of the Defender", ("a", "plate"), "Every link is a different iron."),
         ("Orchard-Iron Bracers", "wrist", "of the Hunt", ("a", "mail"), "Cold, and they stay cold.")]),
    "Cantor of the Last Hymn": (
        "Choir Cantor", "demon_caster", "Narache", "The Hook Orchard", 61, 2.2,
        "A notice that somebody's scrawled over twice: there's a Cantor in the Hook Orchard that sings louder than "
        "the rest, one long note that doesn't end. Casters who hear it can't get a word out for a breath or two after. "
        "Our healers won't go into the Orchard while it's singing. Make it stop. " + SIGN,
        "It hushes casters first. If you've got a healer, keep them behind something solid.",
        "The note's stopped. Half the camp woke up when it did, because nobody remembered what silence was like.",
        [("Last Hymn's Dirge-Staff", "main_hand", "of the Invoker", ("w", "staff"), "It hums the note, very faintly."),
         ("Cantor's Choir-Robe", "chest", "of the Prophet", ("a", "cloth"), "Stitched with lines of music."),
         ("Hymn-Hushed Gloves", "hands", "of the Sorcerer", ("a", "leather"), "Your fingers feel very quiet.")]),
    "The Kennel-Master": (
        "Kennel-Keeper", "humanoid_warrior", "Narache", "Camp Narache", 61, 2.2,
        "A notice with a broken leash nailed through it: the Kennel-Keepers in Camp Narache answer to one bigger than "
        "the rest, and it keeps more Penitents than all of them together. Brother Bertrand burned the ones we found. "
        "This one's breeding more. The Horn wants it dead, and its leashes cut. " + SIGN,
        "It slips every leash it's holding when it sees you. Cut the Penitents down fast, then go for the master.",
        "Every leash in the camp's cut, and the Penitents it held are at rest. Bertrand would have liked that.",
        [("Kennel-Master's Goad", "main_hand", "of the Monkey", ("w", "polearm"), "Barbed, and well used."),
         ("Leash-Cut Gauntlets", "hands", "of the Bear", ("a", "plate"), "There's a cut leash still knotted to one."),
         ("Keeper's Hide Mantle", "shoulder", "of the Owl", ("a", "leather"), "Too many hides, sewn too close.")]),
    "The Stitch-Twins": (
        "Stitched Pair", "undead_warrior", "Narache", "The Engine Ledge", 61, 2.2,
        "A notice with two figures drawn back to back: the Stitched on the Engine Ledge have made something new out of "
        "two of their own, sewn together at the back, so it never has a blind side. It tears at the bridge's anchor "
        "ropes every night. Ottavin built that bridge, and the Horn won't see it come down. " + SIGN,
        "It's got no back to get behind, so don't try. Split its attention, and it gets confused.",
        "The ropes are holding, and they'll keep holding. He'd have been very rude about how we put them back.",
        [("Twin-Stitched Cleavers", "main_hand", "of the Tiger", ("w", "sword_1h"), "Sewn at the pommel, once."),
         ("Back-to-Back Breastplate", "chest", "of the Defender", ("a", "plate"), "There's a second one on the back."),
         ("Seamwire Cord", "waist", "of the Invoker", ("a", "cloth"), "It's still threaded with iron wire.")]),
    "The Midwife, Risen": (
        "The Midwife of Hooks", "demon_caster", "Narache", "The Spawning Pits", 62, 2.4,
        "A notice with a hook drawn on it in red, pinned upside down: the Midwife of Hooks is back in the Great Pit. "
        "The dead keep rising out here, and she was always going to be one of them. Sealed or not, the pit's got her "
        "again, and she's delivering. Kill her again, and keep killing her. Bring a group. " + SIGN,
        "She drags people into the pit on her hooks. Don't stand near its edge when she pulls.",
        "She's down again, and nothing climbed out after. She'll get up again, and she'll be back on the board.",
        [("Delivering Hook, Risen", "main_hand", "of the Assassin", ("w", "fist_weapon"), "Shaped to draw up."),
         ("Pit-Born Swaddling Wraps", "legs", "of the Sorcerer", ("a", "cloth"), "Far too soft for what they held."),
         ("Midwife's Iron Apron", "chest", "of the Monkey", ("a", "leather"), "Hooked at the hem, and heavy.")]),
    # ---------------------------------------------------------------- the Bloodhoof Approach
    "Gaunt Seam-Mother": (
        "Seam Hound", "demon_hound", "The Bloodhoof Approach", "The Approach", 61, 2.2,
        "A notice with a pawprint the size of a hand: the Seam Hounds on the approach have a mother, gaunt and "
        "stitched up the middle, and she still hunts our pickets every night. The scouts say she circles the bridgehead "
        "and waits for someone to stand alone. Kill her before she teaches the litter. " + SIGN,
        "She hunts whoever's alone. Stay together, and she'll come to you.",
        "The pickets slept last night, every one of them. That's the first time since we crossed.",
        [("Seam-Mother's Fang", "main_hand", "of the Assassin", ("w", "dagger"), "Still sharp at the seam."),
         ("Gaunt-Hide Leggings", "legs", "of the Wolf", ("a", "leather"), "Stitched up the middle, like her."),
         ("Pack-Mother's Hood", "head", "of the Restorer", ("a", "mail"), "It hears what you can't.")]),
    "The Penitent Chief": (
        "Penitent Brave", "undead_warrior", "The Bloodhoof Approach", "The Approach", 61, 2.2,
        "A notice in tauren script, with a horn painted beside it: one of the Penitents on the approach still wears a "
        "chief's paint, and the others follow it. The tauren at the pyres think they know who it was. They won't say "
        "the name. Give it rest, and bring back its paint for the pyres. " + SIGN,
        "It still fights like a chief, braves at its back. Don't let it call them all at once.",
        "The paint's at the pyres, and they've sung for it. Nobody said the name, and nobody will.",
        [("Penitent Chief's Spear", "main_hand", "of the Champion", ("w", "polearm"), "Its feathers are still bright."),
         ("Chief's Painted Bracers", "wrist", "of the Owl", ("a", "leather"), "The paint won't come off."),
         ("Bloodhoof War-Mantle", "shoulder", "of the Bear", ("a", "mail"), "It was made for a great chief.")]),
    "The Hearth-Taker, Risen": (
        "The Hearth-Taker", "demon_caster", "The Bloodhoof Approach", "The Approach", 62, 2.4,
        "A notice burned rather than written, the edges black: the Hearth-Taker's got up again, out on the approach, "
        "with a fire in its chest and nowhere to sit. It walks toward the town every night and the watch turns it back. "
        "The dead keep rising, and it was always going to be one of them. Put it out again. Bring a group. " + SIGN,
        "It drags people to the fire with that poker. Stay out of its reach, and keep your healer behind you.",
        "It's out again. It'll get up again, too, and the board will have it when it does.",
        [("Hearth-Taker's Risen Poker", "main_hand", "of the Bear", ("w", "polearm"), "Hooked, and never cold."),
         ("Ember-Chest Vestments", "chest", "of the Sorcerer", ("a", "cloth"), "Warm over the heart, always."),
         ("False Chief's Headdress, Risen", "head", "of the Prophet", ("a", "leather"), "Feathers, ash and horn.")]),
    # ---------------------------------------------------------------- Western Mulgore (Act 6, docs/mulgore_act6_plan.md)
    "The Ridge Mother": (
        "Windfury Shrieker", "humanoid_caster", "Western Mulgore", "Windfury Ridge", 61, 2.2,
        "A notice weighted down with a harpy's skull: with the Matriarch gone, the oldest shrieker on Windfury Ridge "
        "has taken the biggest aerie for herself, and she's calling the flock back together. Her scream carries "
        "across the plains at night. Keiko's scouts won't go near the ridge while she's singing. The Horn wants her "
        "quiet. " + SIGN,
        "She screams at anyone who casts, so get in close and keep her busy.",
        "The ridge is quiet again, for now. Your pouch is under the board.",
        [("Ridge Mother's Talon-Wand", "ranged", "of the Sorcerer", ("w", "wand"), "Tipped with a black talon."),
         ("Aerie-Feather Mantle", "shoulder", "of the Hunt", ("a", "mail"), "Every feather a different bird."),
         ("Skull-Strung Girdle", "waist", "of the Owl", ("a", "cloth"), "Small skulls, very light, very many.")]),
    "The Thing Under Bael'dun, Risen": (
        "The Thing Under Bael'dun", "elemental_bruiser", "Western Mulgore", "Bael'dun Digsite", 62, 2.4,
        "A notice in Halyna's careful hand, pinned dead centre: the dig's given something back. Whatever was left of "
        "Joost Vos has climbed out of the rock again, lamp and all, and the stakes or the Conclave's wards haven't "
        "kept it down. The dead keep rising, and he was always going to be one of them. Put him to rest again, and "
        "bring a group. " + SIGN,
        "He fights like a rockfall and calls up the others from the ledger. Keep them off your healer.",
        "He's down again, and the lamp's out. He'll get up again too, and the board will have him when he does.",
        [("Geologist's Risen Rock-Hammer", "main_hand", "of the Champion", ("w", "mace_2h"), "Still flecked with ore."),
         ("Ore-Veined Breastplate", "chest", "of the Defender", ("a", "plate"), "The veins in it still glow, faintly."),
         ("Cracked-Lamp Coif", "head", "of the Wellspring", ("a", "mail"), "There's a dead lamp at the brow.")]),
    # ---------------------------------------------------------------- the Fallen Bluff Approach (Act 7)
    "The Hornbreaker, Risen": (
        "The Hornbreaker", "elemental_bruiser", "The Fallen Bluff Approach", "The Foot", 62, 2.4,
        "A notice nailed through a broken horn: the thing that killed Grenna is standing at the foot of the lifts "
        "again, on the same spot, as if it never fell. The braves won't sleep while it's out there. Thrall wants it "
        "down again, and he wants it down every time it stands. Bring a group, and bring Grenna's name. " + SIGN,
        "It hits like the counterweight it carries, and the dead come down off the cliffs to help it.",
        "It's down again. It'll stand again too, and the board will have it when it does.",
        [("Counterweight Maul", "main_hand", "of the Champion", ("w", "mace_2h"), "An iron weight on a lift's chain."),
         ("Horn-Plated Pauldrons", "shoulder", "of the Defender", ("a", "plate"), "Broken war-horns, grown into iron."),
         ("Grenna's Vengeance", "main_hand", "of the Tiger", ("w", "axe_1h"), "An orc's axe, carried by somebody else.")]),
}

#: MULGORE'S RARES: every one gets its own table (before this, none of them dropped anything of their own)
RARES = {
    "Gorefather Trask": [
        ("Gorefather's Tusk-Axe", "main_hand", "of the Bear", ("w", "axe_2h"), "Two tusks, and a lot of iron."),
        ("Trask's Gorefield Brigandine", "chest", "of the Monkey", ("a", "leather"), "It's been patched with hide."),
        ("Brood-Father's Gauntlets", "hands", "of the Defender", ("a", "plate"), "Too big, and that's the point."),
        ("Gorefield Fetish", "neck", "of the Sorcerer", None, "A carved bone on a cord of bramble.")],
    "Broodmother Vashka": [
        ("Vashka's Brood-Staff", "main_hand", "of the Invoker", ("w", "staff"), "It wriggles, very faintly."),
        ("Broodmother's Shawl", "shoulder", "of the Prophet", ("a", "cloth"), "Woven from something's hair."),
        ("Gorefield Crawler Leggings", "legs", "of the Hunt", ("a", "mail"), "The plates overlap like a shell."),
        ("Ring of the Brood", "ring", "of the Owl", None, "There's a tiny tooth set in it.")],
    "The Torn Elder": [
        ("Torn Elder's Spirit-Staff", "main_hand", "of the Wellspring", ("w", "staff"), "It still answers to a name."),
        ("Wrapping of the Torn Elder", "chest", "of the Owl", ("a", "leather"), "Burial wraps, unwrapped."),
        ("Torn Edge Spaulders", "shoulder", "of the Bear", ("a", "plate"), "Pulled off the chasm's lip."),
        ("Elder's Bone-Bead Necklace", "neck", "of the Sorcerer", None, "Each bead is a different bone.")],
    "Old Palemane": [
        ("Palemane's Ritual Knife", "main_hand", "of the Assassin", ("w", "dagger"), "Ivory, and very old."),
        ("Pale Mane Cloak-Wraps", "back", "of the Monkey", None, "White fur, and none of it clean."),
        ("Palemane Rock Greaves", "feet", "of the Champion", ("a", "plate"), "Scuffed by a lot of climbing."),
        ("Howler-Hide Gloves", "hands", "of the Prophet", ("a", "mail"), "They hum when the moon's up.")],
    "The Well-Thing": [
        ("Old Well Bucket-Chain", "waist", "of the Bear", ("a", "plate"), "It went down. Something came up."),
        ("Well-Water Robe", "chest", "of the Prophet", ("a", "cloth"), "It's damp, and it doesn't dry."),
        ("Drowned Brave's Spear", "main_hand", "of the Hunt", ("w", "polearm"), "Found at the bottom of the well."),
        ("Narache Well-Stone", "ring", "of the Sorcerer", None, "Cut from the well's lip.")],
    "The Horned Hookwright": [
        ("Horned Hookwright's Hook", "main_hand", "of the Tiger", ("w", "sword_1h"), "Hooked, and carved at the hilt."),
        ("Hook-Hung Shoulderplates", "shoulder", "of the Defender", ("a", "plate"), "There's a hook on each."),
        ("Orchard-Hide Leggings", "legs", "of the Owl", ("a", "leather"), "Taken from the Orchard's racks."),
        ("Hookwright's Iron Charm", "neck", "of the Monkey", None, "A small hook, worn round the neck.")],
    "The Never-Finished": [
        ("Never-Finished Hand-Axe", "main_hand", "of the Champion", ("w", "axe_1h"), "It grew out of something."),
        ("Unfinished Flesh-Weave Robe", "chest", "of the Sorcerer", ("a", "cloth"), "Some threads aren't thread."),
        ("Pit-Grown Grips", "hands", "of the Monkey", ("a", "leather"), "There are too many fingers' worth."),
        ("Halfmade Pendant", "neck", "of the Prophet", None, "Half a shape, and it won't finish.")],
    "Kyle the Frenzied": [
        ("Kyle's Collar", "neck", "of the Monkey", None, "Worn leather, with a little brass tag that still says KYLE."),
        ("Lakeshore Fetching Gloves", "hands", "of the Hunt", ("a", "mail"), "Chewed at the fingertips, lovingly."),
        ("Ahab's Wide-Brimmed Hat", "head", "of the Owl", ("a", "leather"), "He waited by it for three years."),
        ("Good Boy's Chew-Stick", "main_hand", "of the Bear", ("w", "mace_1h"), "It's a very big stick.")],
    "The Breach-Born": [
        ("Breach-Born Doorsplitter", "main_hand", "of the Champion", ("w", "axe_2h"), "It came through the door with it."),
        ("Threshold Silk Robe", "chest", "of the Invoker", ("a", "cloth"), "It shimmers like the door does."),
        ("Light-Hungry Grips", "hands", "of the Restorer", ("a", "leather"), "They lean toward any lamp."),
        ("Conclave Doorwarden's Band", "ring", "of the Defender", None, "Paid out to whoever held the door.")],
    "The Windfury Matriarch": [
        ("Matriarch's Hooked Talon", "main_hand", "of the Tiger", ("w", "fist_weapon"), "Hooked iron, grown into bone."),
        ("Carrion-Queen's Feathermail", "chest", "of the Hunt", ("a", "mail"), "Half the feathers have fallen out."),
        ("Crown of Little Skulls", "head", "of the Sorcerer", ("a", "cloth"), "Bird skulls, strung on rusted chain."),
        ("Windfury Aerie Pendant", "neck", "of the Owl", None, "A single black feather, bound in wire.")],
    "The Pit-Warden": [
        ("Pit-Warden's Seal-Breaker", "main_hand", "of the Bear", ("w", "mace_2h"), "It's been battered on iron."),
        ("Warden's Iron Cage-Plate", "chest", "of the Defender", ("a", "plate"), "Barred, like a cage."),
        ("Seal-Scraped Wristguards", "wrist", "of the Prophet", ("a", "mail"), "Scraped raw against the seal."),
        ("Liquidator's Lost Signet", "ring", "of the Sorcerer", None, "A Liquidator crew mark, very worn.")],
}

#: the templates the item builder fits each suffix's stats to (data/items/stat_templates.json)
TEMPLATE = {
    "of the Bear": "str_physical", "of the Champion": "str_physical", "of the Defender": "str_physical",
    "of the Monkey": "agi_physical", "of the Tiger": "agi_physical", "of the Hunt": "agi_physical",
    "of the Assassin": "agi_physical", "of the Wolf": "agi_int_hybrid", "of the Sorcerer": "int_caster",
    "of the Invoker": "int_caster", "of the Prophet": "spi_healer", "of the Owl": "spi_healer",
    "of the Physician": "spi_healer", "of the Wellspring": "spi_healer", "of the Restorer": "spi_healer",
}


def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def _items(rows, ilvl, prefix):
    from tools.build_durotar_content import make
    from entities.item_budget import budget_ratio, fit_to_curve
    out = []
    for (name, slot, suffix, typ, flavour) in rows:
        kw = {}
        if typ and typ[0] == "a":
            kw["armor_type"] = typ[1]
        elif typ:
            kw["weapon_type"] = typ[1]
        d = make(name, slot, suffix, ilvl, flavour, **kw)
        d["stat_template"] = TEMPLATE[suffix]
        d["item_id"] = prefix + slug(name)
        r = budget_ratio(d)
        if r is not None and not 0.65 <= r <= 1.45:
            fit_to_curve(d)
        # then onto the game's one curve, as tools/curve_pass.py holds every item (stats, armour, weapon damage)
        import curve_pass as CP
        CP.fit_stats(d)
        CP.fix_armour(d)
        # whole numbers on every stat (Kyle, 11 Dec 2026: a healer staff read "80.8 healing")
        for key in ("primary_stats", "secondary_stats"):
            d[key] = {k: int(round(v)) if isinstance(v, float) else v for k, v in (d.get(key) or {}).items()}
        out.append(d)
    return out


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    bad = []

    # ---- the elites: named versions of what Mulgore already has
    for name, (base, template, zone, sub, lvl, mult, *_rest) in ELITES.items():
        b = C["creatures"].get(base)
        if b is None:
            bad.append(f"{name}: no base creature {base}")
            continue
        if name in C["creatures"] and not C["creatures"][name].get("bounty"):
            bad.append(f"{name}: that name already belongs to another creature")
            continue
        kid = "mb_" + slug(name)
        K["kits"][kid] = list(K["kits"][b["ability_kit"]]) + [enrage("Won't Stay Down", 24)]
        C["creatures"][name] = {
            "template": template, "level_range": [lvl, lvl], "is_boss": True, "boss_multiplier": mult,
            "ability_kit": kid, "zone_tag": "mulgore", "quest_only": True, "bounty": True,
            "rare_in": [[zone, sub]],
            "tune": TUNE.get(name, {"health": 1.0, "damage": 22.0}),
        }
    for p, d in ((cpath, C), (kpath, K)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # ---- the loot
    loot = {"_notes": "Mulgore's rares and the Horn's bounty elites (tools/build_mulgore_bounties.py). Kyle, 5 Dec 2026: "
                      "'keep in mind players are loot whores'. Hand-crafted, three or four each, item level 66 (the "
                      "risen story bosses 68)."}
    for rare, rows in RARES.items():
        if rare not in C["creatures"]:
            bad.append(f"rare {rare} isn't a creature")
        loot[rare] = _items(rows, RARE_ILVL, "mr_")
    for name, e in ELITES.items():
        loot[name] = _items(e[9], RISEN_ILVL if name.endswith(", Risen") else ELITE_ILVL, "mb_")
    names = [i["name"] for k, v in loot.items() if not k.startswith("_") for i in v]
    if len(names) != len(set(names)):
        bad.append("an item name repeats")
    OUT_LOOT.write_text(json.dumps(loot, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")

    # ---- the bounties
    quests = []
    for i, (name, (base, template, zone, sub, lvl, mult, notice, accept, turn_in, _loot)) in enumerate(ELITES.items()):
        zk = ZONES[zone]
        quests.append({
            "quest_id": "cbm_" + slug(name), "title": f"Bounty: {name}",
            "giver_npc_id": "callboard", "turn_in_npc_id": "callboard", "zone": zk,
            "level_min": 60, "level_max": 60, "description": notice,
            "objectives": [{"type": "kill_boss", "target": name, "count": 1, "zone": zk,
                            "label": f"Kill {name} in {sub}"}],
            "accept_text": accept, "turn_in_text": turn_in + " Signed, Windmane.",
            "repeatable": True, "reward_gold": GOLD * (2 if name.endswith(", Risen") else 1), "reward_exp": 0,
            "callboard": {"tab": TAB, "zone": zk, "slot": i, "group": True,
                          "marks": MARKS * (2 if name.endswith(", Risen") else 1)},
        })
        # the west's notices wait for the west road (Act 6): nobody's sent where they can't go yet
        # (on the notice, not the quest: the board shows the same notices to everyone; world/callboard.why_not says
        # "not yet" to anyone the story hasn't sent that far)
        if zk == "western_mulgore":
            quests[-1]["callboard"]["after"] = ["mq5_a_town_standing"]
        if zk == "the_fallen_bluff_approach":
            quests[-1]["callboard"]["after"] = ["mq7_taking_the_foot"]
    OUT_QUESTS.write_text(json.dumps({
        "_about": "The Horn's bounty board at Bloodhoof (world/callboard.py tab 'bounty'). Built by "
                  "tools/build_mulgore_bounties.py; edit that, not this.",
        "zones": {v: k for k, v in ZONES.items()}, "quests": quests}, indent=1, ensure_ascii=False) + "\n",
        encoding="utf-8")

    # ---- the Horn's standing for each bounty, under the Horn's cap_standing
    fp = ROOT / "data/factions/factions.json"
    fd = json.loads(fp.read_text(encoding="utf-8"))
    qr = fd["factions"]["unbroken_horn"]["quest_rep"]
    caps = {k: v for k, v in qr.get("capstones", {}).items() if not k.startswith("cbm_")}
    caps.update({q["quest_id"]: REP for q in quests})
    qr["capstones"] = caps
    fp.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    # ---- the board, in Bloodhoof by the totem, once the count's been read
    ap = ROOT / "data/npcs/ambient_npcs.json"
    amb = json.loads(ap.read_text(encoding="utf-8"))
    amb["npcs"] = [n for n in amb["npcs"] if n.get("npc_id") != BOARD]
    amb["npcs"].append({
        "npc_id": BOARD, "name": "The Horn's Bounty Board", "zone": "bloodhoof_approach", "x": 86, "y": 56,
        "greeting": "The Horn's bounty board, a slab of a fallen lodge's door stood up by the totem. Tracker Windmane "
                    "pins a fresh notice every morning, because the dead out here keep rising. The other boards' work "
                    "is on it too.",
        "prop": "assets/buildings/cb_board_field.png",          # the army's field board, reused
        "facing": "down", "is_callboard": True, "callboard": True, "appears_after": ["mq4_the_count"]})
    ap.write_text(json.dumps(amb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  -", b)
        return 1
    print(f"{len(ELITES)} bounty elites, {len(RARES)} rares' tables, {len(names)} items, {len(quests)} bounties")
    return 0


#: fitted with tools/tune_mulgore.py --bounties (5 Dec 2026, 8 fights a step): an item level 66 party alone wins 81 to
#: 94%, fresh 60s in dungeon blues mostly lose (they're group notices). The Butcher-Chief (69% at the fit) and the
#: risen Midwife (56%) are eased by hand below the fitted factor.
TUNE = {
    "Gorehide Butcher-Chief": {"health": 1.0, "damage": 26.0},
    "Mother Thornspit": {"health": 1.0, "damage": 25.35},
    "Old Splithorn": {"health": 1.0, "damage": 28.87},
    "Hesk Thornmaw, Risen": {"health": 1.0, "damage": 11.62},
    "The Chain-Father": {"health": 1.0, "damage": 28.87},
    "Cantor of the Last Hymn": {"health": 1.0, "damage": 20.2},
    "The Kennel-Master": {"health": 1.0, "damage": 45.5},
    "The Stitch-Twins": {"health": 1.0, "damage": 22.26},
    "The Midwife, Risen": {"health": 1.0, "damage": 6.0},
    "Gaunt Seam-Mother": {"health": 1.0, "damage": 62.97},
    "The Penitent Chief": {"health": 1.0, "damage": 20.86},
    "The Hearth-Taker, Risen": {"health": 1.0, "damage": 7.14},
    # Act 6 (tools/tune_mulgore.py --bounties --only): fitted below
    "The Ridge Mother": {"health": 1.0, "damage": 11.0},      # fitted 11.62 at 75%, eased to ~82%
    "The Thing Under Bael'dun, Risen": {"health": 1.0, "damage": 32.0},
    "The Hornbreaker, Risen": {"health": 1.0, "damage": 19.0},     # fitted 20.2, eased to ~82%   # fitted 36.24 at 69%, eased
}

#: for tools/sim_mulgore.py and tools/tune_mulgore.py --bounties: (template, levels, kit id, kit, extra)
CREATURES = {n: (e[1], [e[4], e[4]], "mb_" + slug(n), [], {"is_boss": True, "boss_multiplier": e[5]})
             for n, e in ELITES.items()}
ZONE = "Mulgore bounties"


if __name__ == "__main__":
    sys.exit(build())
