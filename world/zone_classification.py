"""
Canonical zone classification - which zones are real Dungeons.

WHY THIS FILE EXISTS
---------------------
"Is this zone a Dungeon?" turned out to be a real, recurring question
that the zone generation code doesn't answer cleanly on its own -
`is_cave` is True for both plain mining caves (The Den, Dustwind Cave)
AND full lore-built dungeons (Wailing Caverns, Shadowfang Keep) alike,
and code comments guessing at the distinction have been wrong before
(zone_generator.py's own comment implied Sunken Grotto of the Deep was
"not a dungeon carver" zone, similar to Drygulch Ravine - Kyle corrected
this directly: Sunken Grotto of the Deep IS a Dungeon, Drygulch Ravine is
NOT). Rather than re-deriving this by inference again the next time a
feature needs it (loot tables, difficulty scaling, fast-travel rules,
gathering-node eligibility, ...), it's recorded here once, confirmed
directly by Kyle, 2026-09-12.

WHAT COUNTS AS A DUNGEON
--------------------------
A lore-built, boss-populated instance with a real encounter table -
distinct from a plain mining/monster cave (cave_specs in
zone_generator.py - The Den, Skull Rock, Tiragarde Keep, Boulder Lode
Mine, etc.) and distinct from open-air non-dungeon zones like Drygulch
Ravine (a canyon, explicitly NOT run through the dungeon carver per its
own generator docstring).

Gathering nodes (see gathering_manager.py's CAVE_TO_PARENT_ZONE / ore
density logic) deliberately never spawn in any zone on this list -
Kyle: "caves (and keeps) are fine, just not dungeons."
"""

#: The complete, Kyle-confirmed list of real Dungeons in Frontier RPG.
#: Update this list directly if a new dungeon is added - don't infer
#: dungeon status from is_cave, zone name patterns, or generator
#: function names elsewhere in the codebase; ask/confirm and add it here.
DUNGEONS = [
    "Ragefire Chasm",
    "Plague Depths",
    "Blackfathom Deeps",
    "Grom's Rest",
    "Widow's Lair",
    "Shadowfang Keep",
    "Ambermill Tower",
    "Shadowpine Altar",
    # Added 2026-10-27 with the Hillsbrad cluster. A lore-built, boss-populated keep, so no ore in it -
    # Azurelode Mine next door is deliberately NOT on this list, because a mine should have ore.
    "Durnholde Keep",
    "Wailing Caverns",
    "Razorfen Kraul",
    "The Broodspiral",
    "Sunken Grotto of the Deep",
    # Added 2026-10-27 with the Crystalline Underdark cluster. The Hollow Geode next door is deliberately NOT
    # on this list - it is a cave, so it keeps the Underdark's ore and herbs. The Deep Bloom is a grown thing
    # with fixed packs and nothing in it worth gathering.
    "The Deep Bloom",
    # Added 2026-10-29 with Stranglethorn. The arena is a five-boss gauntlet, so no gathering in it.
    # Rotvine Hollow, Veilfall Cave and The Drowned Shrine are deliberately NOT on this list - they are
    # caves, so they keep their ore and herbs.
    "Gurbashi Arena",
    # Added 2026-10-30 with Glittervein. Both halves of the cenote dungeon: fixed packs, seven
    # hand-placed bosses and nothing in them worth gathering. The Drownbell next door is
    # deliberately NOT on this list - it is a cave, so it keeps Northern Tanaris's ore.
    #
    # A SEAM FULL OF CRYSTAL IS THE OBVIOUS PLACE TO WANT ORE, and it still gets none: the player
    # mines the seams on the WALL of the cenote, in the open zone, which is where vein_field puts
    # them and where the node pool is. Putting ore down here too would make the dungeon a farm.
    "The Mother Vein",
    "The Cistern",
    # Added 2026-10-30 with the Southsea cove. Nine hulls lashed together with five hand-placed
    # bosses on them. The Drownbell next door is deliberately NOT on this list - it is a cave, so
    # it keeps Northern Tanaris's ore, and a fleet of rotting decks has nothing to mine anyway.
    "The Lashings",
    # Added 2026-11-15, found by the Felwood audit: these were built as dungeons (fixed packs, hand-placed
    # bosses, a T0 token or a trash-pack table) and never listed, so they could grow ore, never fired the
    # dungeon-clear banter, and counted a wipe at their door as an open-world one.
    "Jaedenar",                         # Felwood: eight bosses, the T0 hands
    "Khaz Varun, the Black Hollow",     # Tempest Isle: the T0 bracers and belt
    "The Emberdeep",                    # Tempest Isle: the T0 legs
    "The Royal Hive",                   # Tanaris: the T0 shoulders
    "Stromgarde Keep",                  # Arathi: in data/dungeons/trash_packs.json
    # Added 2026-11-16: the Scarlet Monastery's four wings, each its own dungeon. The grounds are not one.
    "Scarlet Monastery: Graveyard",
    "Scarlet Monastery: Library",
    "Scarlet Monastery: Armory",
    "Scarlet Monastery: Cathedral",
    # Added 2026-11-16: the Plaguelands' dungeons (tools/build_plaguelands_dungeons_content.py)
    "Scholomance", "Scholomance: Lower Halls",
    "Stratholme", "Stratholme: Service Entrance", "Stratholme: Slaughter Square",
    "Hearthglen", "Hearthglen: Mardenholde Keep",
    # Added 2026-11-18: Azshara's first dungeon, under Timbermaw Hold (tools/build_rotroot_deeps_content.py)
    "The Rotroot Deeps",
    "The Drowned Palace", "The Drowned Palace: The Queen's Vault",   # Azshara's last (tools/build_drowned_palace_content.py)
    "Mazthoril", "Mazthoril: The Deep Lair",                         # Winterspring's two (tools/build_winterspring_dungeons_content.py)
    "Darkwhisper Gorge", "Darkwhisper Gorge: The Rift",
    "The Gravity Foundry", "The Gravity Foundry: The Keelworks",     # the Citadel of Ascent's two dungeons on the
    "The Ascendant Spire", "The Ascendant Spire: The Command Spire",  # Ascendant Bastions (tools/build_citadel_dungeons_content.py)
    "The Meridian Athenaeum", "The Meridian Athenaeum: The Sealed Wing",   # the Lenswold's, 18-23, nine bosses
    "Uldaman", "Uldaman: The Hall of Records",                       # the Badlands', 40-45 (tools/build_uldaman_content.py)
    "The Black Ordu", "The Black Ordu: The Kiln Below",              # the Steppes' home brew, 55-58 (tools/build_black_ordu_content.py)
    # the wings that only open on a mythic run (tools/handbuilt_mythic_wings.py, world/mythic.py, 24 Dec 2026)
    "Ragefire Chasm: The Drained Lake", "Wailing Caverns: The Dreamers' Meadow", "Shadowfang Keep: The Howling Cellar", "Blackfathom Deeps: The Dry Side",
    "The Meridian Athenaeum: Late Returns", "Scarlet Monastery: The Confessional", "Uldaman: The Empty Cell", "The Gravity Foundry: The Upside Floor",
    "Razorfen Kraul: The God's Hollow", "Durnholde Keep: The Fighting Pit", "The Thunderwell: The Breaking Cages", "Thunder Axe Fortress: The Axe Barrow",
    "Scholomance: The Examination Hall", "The Eighth Ring: The Ninth Ring", "The King's Second Funeral: The Waiting Crypt", "The Pumphouse: The Ninth Tank",
    "Stromgarde Keep: The Held Gate", "Widow's Lair: The Husbands' Gallery", "The Plume's Throat: The Rising Chamber", "The Black Ordu: The Burned Herd",
    "Stratholme: The Toymaker's Workshop", "Ambermill Tower: The Sealed Study", "Vorgrun Hall: Where Winter Started", "Maraudon: Zaetar's Grave",
    "The Lapidary: The Eleventh Hall", "The Dead Letter Office: The Unsent Room", "The Eldest Sequoia: The Heartwood Hollow", "The Foundations: The Other Light",
    "Scarlet Monastery: The Sealed Stacks", "The Oubliette: The Unnamed Cells", "Dire Maul: The Overgrown Terrace", "Khaz Varun: The Singers' Hollow", "The Drover's Rest: The Blind Canyon", "Scarlet Monastery: The Relic Vault", "The Admiralty Yards: The Condemned Slip", "Maraudon: The Satyr Cellars",
    "The Cabinet of Stars: The Dark Room", "The Mother Vein: The Far Workings", "The Exclusion Zone: The Fourth Reactor", "Hearthglen: The Vigil", "The House That Stayed: The Root Cellar", "The Weather House: The Storm Vault", "The Clutch: Where They Fell", "Jaedenar: The One They Got Wrong",
    "The Marrow Shaft: The Old Bones", "Stratholme: The Carters' Rest", "Grom's Rest: The Deep Cut", "The First Spring: The Dry Font",
    "The Great Cat's Den: Behind the Wall", "The Unanswered: The First Lamp", "The Big One: The Drowned Fleet", "Gurbashi Arena: The Champions' Vault",
    "The Bloodsail Raider: The Flooded Hold", "Mazthoril: The Buried Court", "Darkwhisper Gorge: The Far Side", "Scarlet Graveyard: The Fever Pit",
    "Jintha'Alor: Above the Last Step", "The Stair Under the Stair: The White Roost", "The Dipping House: The Chapel of Stubs", "The Last Lamp: The Lower Store",
    "The Hall of Sorting: The Struck Gallery", "The Royal Hive: The Nursery", "The Founders' Deep: The Eighth Tomb", "Tin Tamat: The Caravanserai",
    "Sunken Grotto of the Deep: The Low-Tide Stair", "The Hanging Deep: The Granary of Veyl", "The Lamplit House: The Empty Chair", "The Broodspiral: The Bottom of the Dig", "Shadowpine Altar: The Asking Room", "Plague Depths: The Volunteers' Ward", "Vorgrun Hall: The Kings' Row", "The Deep Bloom: The Room It Got Right",
    "The Sundered Bastion: The Signal Loft", "The Sundered Bastion: The Ninth Pier", "The Lashings: The Tenth Hull", "The Admiralty Yards: The Keel Bay", "Maraudon: The Bitter Spring", "The Galleon's Weather Deck: The Prisoners' Deck", "The Emberdeep: The Far Landing", "The Rotroot Deeps: The Clean Den",
    "Dire Maul: The Hall of Beaten Kings", "Dire Maul: The Locked Garden", "The Barrow Dens: Underneath", "The Empty Glade: The House With a Light On", "The Drowned Palace: The Handmaidens' Gallery", "Dire Maul: The Morning After", "The Ascendant Spire: The General's Rooms", "The Black Chimneys: Survey Camp Nine",
    "The Coral Throne: The Oldest Street", "The Drowned Fleet: The Grand Saloon", "The Drowned Lantern: The House of the Nine", "The Drowned Moon: The Gift House", "The Festival House: The Orangery", "The Hive's Throat: The Shut Gallery", "The Hollow Below: The White Pasture", "The Hour That Stuck: The Slipway",
    "The Long Evening: The Cold Shelves", "The Makers' Yard: The Clay Pit", "The Ninth Generation: The Museum", "The Old Drag: The River Gate", "The Spire's Root: The Founders' Table", "The Tide-Spire: The Harbor Book", "The Cut: The Slow Room", "The Eighty-Eighth: The Other Way Round", "The Vat House: The Fulling Room", "Full Fathom Five: The Sea-Change", "The Crown: The Next One Along", "Evensong: The Stair", "The Long Bone: The Dream", "The Well of Embers: The Other Noon", "The Warmworks: The Hold",
    # the Unwound Hours' five, heroic only (tools/build_caverns_deeps.py, 24 Dec 2026)
    "The Hour That Stuck: Half Past", "The Hour That Stuck: One Minute To", "The Hour That Stuck", "The Makers' Yard",
    "The Festival House", "The Ninth Generation", "The Old Drag: The First Camp", "The Old Drag",
    # the sea's five, heroic only at item level 69 (tools/build_sea_dungeons.py, world/heroic.HEROIC_ONLY; 10 Dec 2026)
    "The Drowned Fleet", "The Tide-Spire", "The Coral Throne", "The Black Chimneys", "The Drowned Lantern",
    "The Exclusion Zone", "The Exclusion Zone: The Reactor Hall", "The Exclusion Zone: The Foot",   # Deadwind's,
                                     # under the wheel, three floors: the last T0 token (tools/handbuilt_exclusion_zone.py)
    # Added 2026-11-21 (Kyle: "ensure all Dungeons are counting as Dungeons"): the boss maps that were dungeons in all but
    # name (world/dungeon_packs.ALSO_DUNGEONS), so they get heroics, the Revered cap and everything else a dungeon gets.
    # The Return Voyage's two Bloodsail ships (the Raider and its hold; the Galleon's deck, hold and captain's cabin)
    # and Stonetalon's Eldest Sequoia (the trunk and the crown).
    "The Bloodsail Raider", "The Raider's Hold",
    "The Galleon's Weather Deck", "The Galleon's Hold", "The Captain's Cabin",
    "The Eldest Sequoia", "The Eldest's Crown",
    # Added 2026-11-28: the Shattered Reaches' dungeon, under the fallen island Veyl (Kyle: "One cave + 5-player
    # dungeon", "10-12 works bro... 5 bosses"; tools/handbuilt_caelora_reaches_caves.py)
    "The Hanging Deep",
    # Added 2026-12-15: the Rootdark's dungeon, bored up to the island's marrow (tools/handbuilt_marrow_shaft.py)
    "The Marrow Shaft",
    # Added 2026-12-15: the Stonefallen's dungeon in two wings (tools/handbuilt_vorgrun_upper.py, _deep.py)
    "Vorgrun Hall: The Upper Hall",
    "Vorgrun Hall: The Frozen Deep",
    # Added 2026-12-15: the Stormbelt's dungeon, the Ascendancy's storm-well under the Eye (tools/handbuilt_thunderwell.py)
    "The Thunderwell",
    "The Admiralty Yards: The Slipways",
    "The Lapidary",
    "The Founders' Deep",
    "The Admiralty Yards: The Flagship",
    "The Eighth Ring",                       # Aurelion's first dungeon (17 Dec 2026)
    "The Oubliette", "The Oubliette: The Forgetting",   # Aurelion's second, two floors (17 Dec 2026)
    "The Spire's Root", "The Spire's Root: The Brace Halls", "The Spire's Root: The Anchor Heart",   # the pure-60 one
    "The Sundered Bastion: The Keep", "The Sundered Bastion: The Footings",   # the Veyrward March's, two wings (17 Dec 2026)
    "Thunder Axe Fortress",                  # Desolace North's, the Burning Blade's stronghold, 34-38 (20 Dec 2026)
    "Maraudon: The Wicked Grotto", "Maraudon: Foulspore Cavern", "Maraudon: Earth Song Falls",   # Desolace South's,
    "Dire Maul: The Warpwood Quarter", "Dire Maul: The Capital Gardens", "Dire Maul: The Gordok Commons",
    "Dire Maul: The Evening Before",         # the High Wilderness's, 58-60, four runs off one mouth (21 Dec 2026)
    "The Barrow Dens", "The Empty Glade",    # Moonglade's, 58-60 (23 Dec 2026)
    "The Drowned Moon: The Full",            # its third's lower floor
    "The Drowned Moon",                      # under Lake Elune'ara, 60 only
    "Tin Tamat",                             # under the Drowned Dunes, the buried town, 58-60 (22 Dec 2026)
    "The Hive's Throat: The Hundred Mouths",   # its lower floor
    "The Hive's Throat",                     # under the Hivelands, 60 only (22 Dec 2026)
    "The Hall of Sorting",                   # under Un'Goro, the Titans' ruin, 53-55 (21 Dec 2026)
    "The Plume's Throat",                    # inside Un'Goro's volcano, 52-55 (21 Dec 2026)
    "The Hollow Below: The Ancient Burial Grounds", "The Hollow Below: The Hidden Depths",
    "The Hollow Below: The Forgotten Sanctuary",   # under the Bone Fields, 60, heroic only (20 Dec 2026)
                                     # three wings off one mouth, counted separately like Scarlet Monastery (20 Dec 2026)
]
from world.homebrew_zones import dungeons as _homebrew  # noqa: E402  (the homebrew levelling zones' dungeons, 24 Dec 2026)
DUNGEONS += _homebrew()
from world.mythic import WING_ZONES as _WINGS  # noqa: E402  (every mythic wing is a floor of its dungeon, so none can be left off by hand)
DUNGEONS += [z for z in _WINGS if z not in DUNGEONS]
# Drywhisker Deeps has fixed packs too, but it's the kobolds' MINE with its own ore pool, so like Azurelode
# Mine it stays off this list and keeps its ore.


def is_dungeon(zone_name):
    """True if zone_name is a real Dungeon (see DUNGEONS above), False
    for everything else - plain caves, canyons, overworld zones, towns.
    Case-sensitive exact match against the canonical list on purpose:
    zone names elsewhere in this codebase are always used as exact
    display strings (see ZoneManager.transition_to_zone, cave_specs,
    node_pools.json's zone keys which normalize separately for lookup
    purposes only) - silently fuzzy-matching here would risk a typo'd
    zone name quietly resolving to "not a dungeon" instead of failing
    loudly.

    The hidden levels under dungeons (world/hidden_zones.py, kind "layer") are dungeons too; they
    are listed in data/world/hidden_zones.json rather than here so this file doesn't name them."""
    if zone_name in DUNGEONS:
        return True
    from world.hidden_zones import kind, registry
    if kind(zone_name) == "layer":
        return True
    info = registry().get(zone_name) or {}
    return info.get("kind") == "frontier" and info.get("frontier_type", "deep") == "deep"


def _key(name):
    return str(name or "").lower().replace(" ", "_").replace("'", "").replace(":", "")


def dungeon_name(zone):
    """The dungeon's display name for `zone`, given either its display name or the key combat uses
    ("wailing_caverns", ui/screens/combat_screen.py), or None if it isn't one of DUNGEONS. Combat only ever has the
    key, so anything that asks "is this fight in a dungeon" from inside combat goes through here."""
    if zone in DUNGEONS:
        return zone
    k = _key(zone)
    for d in DUNGEONS:
        if _key(d) == k:
            return d
    return None


def run_name(zone):
    """The dungeon that a map belongs to: its own name, or for a second floor ("The Drumhold: The Drumskin") the first
    floor's, when that's a dungeon too. A wing of Maraudon stays itself, since there's no dungeon called Maraudon."""
    name = dungeon_name(zone)
    first = (name or "").split(":")[0]
    return first if first in DUNGEONS else name


def is_dungeon_any(zone):
    """is_dungeon for a display name or a combat key."""
    if is_dungeon(zone):
        return True
    name = dungeon_name(zone)
    if name:
        return True
    from world.hidden_zones import registry
    k = _key(zone)
    for hz in registry():
        if _key(hz) == k:
            return is_dungeon(hz)
    return False

