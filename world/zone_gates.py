"""Level gates on zones: who may go in, and where a refused player is put instead.

Mulgore is the first pure 60 zone (docs/mulgore_brief.md). Kyle, 30 Nov 2026: "The portal will require lvl 60, yes."
Every way into a gated zone asks here: the portal tile (the walk west from Camp Taurajo, ui/screens/overworld_screen),
both hearthstones, the teleport menu, and prestige, which drops a level 60 back to level 1 wherever they stand.
"""

#: zone -> the level you need to go in
ZONE_MIN_LEVEL = {
    "Eclipsed Taurajo": 60,
    "The Quillboar Ground": 60,
    "Narache": 60,
    "The Bloodhoof Approach": 60,
    "The Survivors' Cave": 60,
    "Western Mulgore": 60,
    "The Venture Co. Mine": 60,
    "The Fallen Bluff Approach": 60,
    # the eastern sea (claude/underwater_zone_brief.md): a level 60 zone from its first step ashore
    "Pearlwatch": 60,
    "The Pearl Lagoon": 60,
    "The Outer Reef": 60,
    "The Sunlit Canopy": 60,
    "The Kelp Halls": 60,
    "The Holdfasts": 60,
    "The Reef Wall": 60,
    "The Coral Gardens": 60,
    "The Brine Marches": 60,
    "The Glow Plains": 60,
    "The Lantern Trench": 60,
    "Bellmoor": 60,
    "Tidelight": 60,
    "Lastglow": 60,
    'The White Reef': 60,
    # the Unwound Hours (docs/caverns_of_time_brief.md)
    "The Long Lodge": 60, "The Unnamed Shore": 60, "The Unfinished Hills": 60, "The Lantern Provinces": 60, "The Moon Road": 60, "The Quiet Azeroth": 60,
    "First Fire": 60, "Lanternwake": 60, "The Last Open Shop": 60, "The Stopped Sea": 60, "The Long Burning": 60, "The Grown-Over City": 60, "Under the Drag": 60, "The Red Court": 60,
    "The Makers' Yard": 60, "The Hour That Stuck": 60, "The Hour That Stuck: Half Past": 60, "The Hour That Stuck: One Minute To": 60, "The Festival House": 60,
    "The Ninth Generation": 60, "The Old Drag": 60, "The Old Drag: The First Camp": 60,
    "The Drowned Moon": 60, "The Drowned Moon: The Full": 60,      # Moonglade's third dungeon (23 Dec 2026)
    "The Hive's Throat: The Hundred Mouths": 60,
    "The Hive's Throat": 60,                               # Silithus's second dungeon (Kyle, 22 Dec 2026: "one is 60 only")
    "The Drowned Fleet": 60,                              # a sea dungeon, heroic only
    "The Tide-Spire": 60,                              # a sea dungeon, heroic only
    "The Coral Throne": 60,                              # a sea dungeon, heroic only
    "The Black Chimneys": 60,                              # a sea dungeon, heroic only
    "The Drowned Lantern": 60,                              # a sea dungeon, heroic only
    "The Bakunawa's Cradle": 60,
    "Ryugu's Ruin": 60,
    "The Taniwha's Deep": 60,
    'The Challenger Deep': 60,
}

#: zone -> how many times you've to have prestiged to go in (Kyle, 26 Dec 2026: "As the world grows. Eventually I'll want prestige only zones etc.")
ZONE_MIN_PRESTIGE = {
    "Wendway": 1, "The Eighty-Eighth": 1, "The Whirl": 1, "The Kitchen on the Pass": 1,          # docs/round_road_brief.md
    "Madderfell": 1, "The Vat House": 1, "The Hare Warren": 1, "The Ochre Pit": 1,          # docs/colorless_country_brief.md
    "Underbough": 1, "The Crown": 1, "The Larder": 1, "Under the Pond": 1,          # docs/upside_down_brief.md
    "Malachar": 1, "Full Fathom Five": 1, "The Air Pocket": 1, "The Swim-Through": 1,          # docs/petrified_sea_brief.md
    "Vespermere": 5, "Evensong": 5, "The Attic": 5, "The Font": 5,          # docs/drowned_cathedral_brief.md
    "Ossara": 5, "The Long Bone": 5, "The Ear": 5, "The Knuckle": 5,          # docs/bone_country_brief.md
    "Erythra": 5, "The Warmworks": 5, "The Long Flue": 5, "The Cold Cellar": 5,          # docs/erythra_brief.md
    "Nadir": 5, "The Well of Embers": 5, "The Deepest Well": 5, "The Kodo Road": 5,          # docs/world_below_brief.md
}

#: THUNVALD (docs/thunvald_plan.md). It's in the game, and it's shut. Kyle, 27 Dec 2026: "you can wire in the portals and lock it behind clearing Fallen Bluffs on Unbound. Just so people
#: don't go there." zone -> (the raid, the difficulty that you've to have beaten its last boss on). Every map that belongs to one of its zones is here, so nothing in it can be got at another way round.
#: Until it's open its places aren't on the world map's tabs, in the Atlas, or among the achievements and the Storied pages either (`sealed`).
_THUNVALD = ("fallen_bluff", "unbound")
ZONE_NEEDS_RAID = {z: _THUNVALD for z in (
    "Skarhavn", "The Upturned Keel", "The Upturned Keel: Under the Shelf", "The Salting Cellar", "The Bell Pool",          # docs/skarhavn_brief.md
    "Vidmark", "The Hollow Reeve", "The Hollow Reeve: Inside His Head", "Under Her Apron", "The Short One's Quarry",          # docs/vidmark_brief.md
    "Sunnavang", "The Tithe Barn", "The Tithe Barn: The Rafters", "The Mole Run", "The Turnip Cellar",          # docs/sunnavang_brief.md
    "Barskog", "The Night Hall", "The Night Hall: The Ride", "Inside the Grandmother", "The Winter Den",          # docs/barskog_brief.md
    "Kvernfoss", "The Ninth Mill", "The Ninth Mill: The Wheel's Back", "Behind the Last Fall", "The Old Race",          # docs/kvernfoss_brief.md
    "Haugland", "The Long Barrow", "The Long Barrow: The House of Kings", "The Hanging Graves", "The Crowned Sett",          # docs/haugland_brief.md
    "Stenhald", "The Long Feast", "The Long Feast: The King's End", "The Chimney Stair", "Under the Boards",          # docs/stenhald_brief.md
    "Regndal", "The Rain-Wives' Hall", "The Rain-Wives' Hall: The Low Water", "Where It Turns Round", "Inside Old Drip",          # docs/regndal_brief.md
    "Holmgang", "The Losers' Hall", "The Losers' Hall: Under the Lake", "What Was Sworn", "The Shield Cellar",          # docs/holmgang_brief.md
    "Stenmel", "Behind the Face", "Behind the Face: The Gallery", "Under the Dune", "The Reject Pile",          # docs/stenmel_brief.md
    "Tordenvik", "The Jar House", "The Jar House: The Roof", "Where It Went In", "Where the Thunder Goes",          # docs/tordenvik_brief.md
    "Myrvann", "The Sunk Muster", "The Sunk Muster: The Officers' End", "Where It Grows Back", "The Hollow Bank",          # docs/myrvann_brief.md
    "Glodmark", "The Linkworks", "The Linkworks: The Casting Floor", "Inside the Chimney", "The Cider Vault",          # docs/glodmark_brief.md
    "Nordglim", "The Unlit", "The Unlit: Where It Sat Down", "Under the Drum", "Old Hibbe's Sleep",          # docs/nordglim_brief.md
    "Isbrodd", "The Last Hut", "The Last Hut: The Path Outside", "The Ice Chimney", "The Nest Under the Ledge",          # docs/isbrodd_brief.md
    "Dypnatt", "Under the Dropped Stitch", "Under the Dropped Stitch: The Eye of the Needle", "The King's Side of the Loft", "Inside the Hollow Root",          # docs/dypnatt_brief.md
    "Sotviken", "The Long Store", "The Long Store: The Offices", "Down the Runs", "Down the Runs: The Cistern", "The Lamp Cellar",          # docs/sotviken_brief.md
    "Hjarteslag", "The Drumhold", "The Drumhold: The Drumskin", "Behind the Gills", "The First Hook", "The First Hook: The Barb",          # docs/hjarteslag_brief.md
    "Kongsfall", "The Long Audience", "The Long Audience: The Cloakroom", "Under the Gold", "The Cave With No Rock in It",          # docs/kongsfall_brief.md
    "Himmelhval", "Himmelhval: The Cutting Floor", "Himmelhval: The Red Halls", "Himmelhval: The Heart",          # the first T2 raid (docs/himmelhval_raid.md)
    "The Three Nights", "The Three Nights: No Lamps Lit", "The Three Nights: The Last of the Ground",          # and the second
    "Longfall", "Longfall: The Ship on Her Side",          # and the third
    "The Eighteen Thrones", "The Eighteen Thrones: The Low Thrones", "The Eighteen Thrones: The High Thrones", "The Eighteen Thrones: The Lit Thrones", "The Eighteen Thrones: The Last Throne",          # the large one
    "The Nine of Thunvald",          # not a map: the Atlas's page for the nine who stand out in the open (docs/t2_hunts.md)
    # the mythic wings (docs/mythic_design.md)
    "The Upturned Keel: The Crow's Nest", "The Hollow Reeve: The Right-Hand Pocket", "The Tithe Barn: The Tenth Part", "The Ninth Mill: The Old Pair",
    "The Night Hall: The Outside of the Door", "The Long Barrow: The First Grave", "The Long Feast: Under the Table", "The Rain-Wives' Hall: The Bowls",
    "The Losers' Hall: The Winners' Room", "Behind the Face: The Back of His Mind", "The Jar House: Inside the Big One", "The Sunk Muster: The Kit Store",
    "The Linkworks: The Pattern Floor", "The Unlit: What It's Dreaming About", "The Last Hut: The Wardens' Room", "Under the Dropped Stitch: The Wool Basket",
    "The Long Store: The Tin Room", "The Drumhold: The Pipe Loft", "The Long Audience: Number Three",
)}
#: what each of the ways in looks like until then
_RAID_REFUSALS = {
    "The Eighteen Thrones": "They're as high as a mast, and they're shut. There isn't a handle. You put your ear against the gold, and there are people breathing, right on the other side.",
    "Barskog": "It's a stair. It goes up the side of the mountain, and every step's taller than you are. You get your fingers over the edge of the first one, and you hang there for a bit, and you drop off again. You'd want to be a good deal stronger than this. There's a long scratch in the stone, up at the top, where somebody else gave up.",
    "Sunnavang": "There's a zeppelin tied up here that hasn't got a number on it. You get as far as the ladder, and a goblin leans out. \"We go at noon,\" he says. You wait until noon. \"We go when it *clears,*\" he says, and he looks at the sky, and he pulls up the ladder. There's one very big cloud up there, and it hasn't moved all day.",
    "The Three Nights": "There's a crack in the wall back here, and there are two more inside it. They won't hold still. You put your hand out, and it's cold, and then it's warm, and then somebody pulls you back by the collar. \"Not that one,\" they say. \"Not yet.\"",
    "Longfall": "The floor of the trench stops here. Things keep coming down past you in the dark, quite slowly: a chair, and a bucket, and somebody's hat. You drop a stone after them, and you count to a hundred, and you never do hear it land.",
    "Skarhavn": "There's a little skiff tied up here, and a sign that says to help yourself. You take it out past the last of the lamps, and you sit there for an hour with the wind in your ears. Something very big goes by, a long way over your head. It doesn't stop.",
}


def needs_raid(zone_name, player=None):
    """(the raid's name, the difficulty's name) that you still have to beat to go in, or None."""
    need = ZONE_NEEDS_RAID.get(zone_name)
    if not need:
        return None
    from world import raid, raid_tiers
    if raid_tiers.beaten(*need):
        return None
    return (raid.get(need[0]) or {}).get("name", need[0]), raid_tiers.name(need[1])


def sealed(zone_name):
    """Is this somewhere that isn't open yet, and that nothing should mention? (Thunvald, until its raid's been beaten.)"""
    return bool(ZONE_NEEDS_RAID.get(zone_name)) and needs_raid(zone_name) is not None


#: what you're told at the door until then: what it looks like, and then what to do about it
_PRESTIGE_REFUSALS = {
    "Erythra": "There are two old tusks standing up against the cliff, gray and pitted, and there's a gap in the rock behind them. You go in as far as you can, and it stops. There's a warm draft coming from somewhere, and a bit of something red has blown in and melted on your sleeve. It might be different for somebody who's started again as often as you'd need to. (Opens at prestige {n}.)",
    "Nadir": "It's an old well with a good rope. You climb down for a while, and your boots touch the bottom, and it's dry. You put your hand on the ground. You could swear that somebody'd just put theirs up against it. It might be different for somebody who's started again as often as you'd need to. (Opens at prestige {n}.)",
    "Ossara": "There are two white tusks coming up out of the sand, and they meet at the top. You go in under them, and there's some more sand. You've got a feeling, though, as if you'd just walked past somebody asleep. It might be different for somebody who's started again as often as you'd need to. (Opens at prestige {n}.)",
    "Vespermere": "It's a rowing boat, tied up on the mud, with a lantern in the bow. You get in, and you row right out to the middle, and you look over the side. It's black, and there's nothing down there, and after a while you row back. It might be different for somebody who's started again as often as you'd need to. (Opens at prestige {n}.)",
    "Wendway": "It's an old red gate with moss on it, and you can see straight through to the trees on the other side. You walk through it, and you're in Ashenvale. It might be different for somebody who's been round once already. (Opens at prestige {n}.)",
    "Malachar": "It's the front half of a ship, and it's run up on something. You walk round the bow, and there's only the beach, and ordinary waves coming in. It might be different for somebody who's started again once already. (Opens at prestige {n}.)",
    "Underbough": "Two big roots have come up out of the grass, and they've met over your head, like an arch. You go under it, and you're in Hillsbrad. It might be different for somebody who's started again once already. (Opens at prestige {n}.)",
    "Madderfell": "It's an arch of grey stones, and the grass is grey for a yard or so all round it. There's nothing on the other side but more of Feralas. It might be different for somebody who's started again once already. (Opens at prestige {n}.)",
}

#: Where a player who is in a gated zone without the level for it (prestige) is put: outside its front door.
ZONE_FALLBACK = {
    **{z: ("Hinterlands West", 194, 26) for z in ("Barskog", "The Night Hall", "The Night Hall: The Ride", "Inside the Grandmother", "The Winter Den", "Haugland", "The Long Barrow", "The Long Barrow: The House of Kings", "The Hanging Graves", "The Crowned Sett", "Stenhald", "The Long Feast", "The Long Feast: The King's End", "The Chimney Stair", "Under the Boards", "Regndal", "The Rain-Wives' Hall", "The Rain-Wives' Hall: The Low Water", "Where It Turns Round", "Inside Old Drip", "Holmgang", "The Losers' Hall", "The Losers' Hall: Under the Lake", "What Was Sworn", "The Shield Cellar", "Stenmel", "Behind the Face", "Behind the Face: The Gallery", "Under the Dune", "The Reject Pile", "Tordenvik", "The Jar House", "The Jar House: The Roof", "Where It Went In", "Where the Thunder Goes", "Myrvann", "The Sunk Muster", "The Sunk Muster: The Officers' End", "Where It Grows Back", "The Hollow Bank", "Glodmark", "The Linkworks", "The Linkworks: The Casting Floor", "Inside the Chimney", "The Cider Vault", "Nordglim", "The Unlit", "The Unlit: Where It Sat Down", "Under the Drum", "Old Hibbe's Sleep", "Isbrodd", "The Last Hut", "The Last Hut: The Path Outside", "The Ice Chimney", "The Nest Under the Ledge", "Kongsfall", "The Long Audience", "The Long Audience: The Cloakroom", "Under the Gold", "The Cave With No Rock in It", "Hjarteslag", "The Drumhold", "The Drumhold: The Drumskin", "Behind the Gills", "The First Hook", "The First Hook: The Barb", "Himmelhval", "Himmelhval: The Cutting Floor", "Himmelhval: The Red Halls", "Himmelhval: The Heart", "Sotviken", "The Long Store", "The Long Store: The Offices", "Down the Runs", "Down the Runs: The Cistern", "The Lamp Cellar", "Dypnatt", "Under the Dropped Stitch", "Under the Dropped Stitch: The Eye of the Needle", "The King's Side of the Loft", "Inside the Hollow Root")},
    **{z: ("Durotar", 103, 42) for z in ("Sunnavang", "The Tithe Barn", "The Tithe Barn: The Rafters", "The Mole Run", "The Turnip Cellar", "Kvernfoss", "The Ninth Mill", "The Ninth Mill: The Wheel's Back", "Behind the Last Fall", "The Old Race")},
    **{z: ("Aurelion", 222, 98) for z in ("Skarhavn", "The Upturned Keel", "The Upturned Keel: Under the Shelf", "The Salting Cellar", "The Bell Pool", "Vidmark", "The Hollow Reeve", "The Hollow Reeve: Inside His Head", "Under Her Apron", "The Short One's Quarry")},
    **{z: ("The Undelivered", 148, 16) for z in ("Erythra", "The Warmworks", "The Long Flue", "The Cold Cellar")},
    **{z: ("Central Barrens", 176, 136) for z in ("Nadir", "The Well of Embers", "The Deepest Well", "The Kodo Road")},
    **{z: ("The Abyssal Sands", 156, 140) for z in ("Ossara", "The Long Bone", "The Ear", "The Knuckle")},
    **{z: ("Eastern Plaguelands East", 80, 59) for z in ("Vespermere", "Evensong", "The Attic", "The Font")},
    **{z: ("Ashenvale East", 62, 174) for z in ("Wendway", "The Eighty-Eighth", "The Whirl", "The Kitchen on the Pass")},
    **{z: ("The Twin Colossals", 60, 70) for z in ("Madderfell", "The Vat House", "The Hare Warren", "The Ochre Pit")},
    **{z: ("East Azshara", 150, 168) for z in ("Malachar", "Full Fathom Five", "The Air Pocket", "The Swim-Through")},
    **{z: ("Eastern Hillsbrad", 26, 136) for z in ("Underbough", "The Crown", "The Larder", "Under the Pond")},
    "Eclipsed Taurajo": ("Camp Taurajo", 3, 25),
    "The Quillboar Ground": ("Camp Taurajo", 3, 25),
    "Narache": ("Camp Taurajo", 3, 25),
    "The Bloodhoof Approach": ("Camp Taurajo", 3, 25),
    "The Survivors' Cave": ("Camp Taurajo", 3, 25),
    "Western Mulgore": ("Camp Taurajo", 3, 25),
    "The Venture Co. Mine": ("Camp Taurajo", 3, 25),
    "The Fallen Bluff Approach": ("Camp Taurajo", 3, 25),
    "Pearlwatch": ("Booty Bay", 97, 36),
    "The Pearl Lagoon": ("Booty Bay", 97, 36),
    "The Outer Reef": ("Booty Bay", 97, 36),
    "The Sunlit Canopy": ("Booty Bay", 97, 36),
    "The Kelp Halls": ("Booty Bay", 97, 36),
    "The Holdfasts": ("Booty Bay", 97, 36),
    "The Reef Wall": ("Booty Bay", 97, 36),
    "The Coral Gardens": ("Booty Bay", 97, 36),
    "The Brine Marches": ("Booty Bay", 97, 36),
    "The Glow Plains": ("Booty Bay", 97, 36),
    "The Lantern Trench": ("Booty Bay", 97, 36),
    **{z: ("Kongsfall", 171, 35) for z in ("The Eighteen Thrones", "The Eighteen Thrones: The Low Thrones", "The Eighteen Thrones: The High Thrones", "The Eighteen Thrones: The Lit Thrones", "The Eighteen Thrones: The Last Throne")},
    **{z: ("The Lantern Trench", 90, 134) for z in ("Longfall", "Longfall: The Ship on Her Side")},
    "Bellmoor": ("Booty Bay", 97, 36),
    "Tidelight": ("Booty Bay", 97, 36),
    "Lastglow": ("Booty Bay", 97, 36),
    'The White Reef': ("Booty Bay", 97, 36),
    "The Long Lodge": ("The Abyssal Sands", 26, 143),
    **{z: ("The Long Lodge", 118, 47) for z in ("The Three Nights", "The Three Nights: No Lamps Lit", "The Three Nights: The Last of the Ground")},
    "The Makers' Yard": ("The Abyssal Sands", 26, 143), "The Hour That Stuck": ("The Abyssal Sands", 26, 143), "The Hour That Stuck: Half Past": ("The Abyssal Sands", 26, 143), "The Hour That Stuck: One Minute To": ("The Abyssal Sands", 26, 143),
    "The Festival House": ("The Abyssal Sands", 26, 143), "The Ninth Generation": ("The Abyssal Sands", 26, 143), "The Old Drag": ("The Abyssal Sands", 26, 143), "The Old Drag: The First Camp": ("The Abyssal Sands", 26, 143),
    "First Fire": ("The Abyssal Sands", 26, 143), "Lanternwake": ("The Abyssal Sands", 26, 143), "The Last Open Shop": ("The Abyssal Sands", 26, 143),
    "The Unnamed Shore": ("The Abyssal Sands", 26, 143),
    "The Unfinished Hills": ("The Abyssal Sands", 26, 143),
    "The Lantern Provinces": ("The Abyssal Sands", 26, 143),
    "The Moon Road": ("The Abyssal Sands", 26, 143),
    "The Quiet Azeroth": ("The Abyssal Sands", 26, 143),
    "The Stopped Sea": ("The Abyssal Sands", 26, 143),
    "The Long Burning": ("The Abyssal Sands", 26, 143),
    "The Grown-Over City": ("The Abyssal Sands", 26, 143),
    "Under the Drag": ("The Abyssal Sands", 26, 143),
    "The Red Court": ("The Abyssal Sands", 26, 143),
    "The Hive's Throat": ("The Hivelands", 48, 71),
    "The Drowned Moon": ("Moonglade", 100, 97), "The Drowned Moon: The Full": ("Moonglade", 100, 97),
    "The Hive's Throat: The Hundred Mouths": ("The Hivelands", 48, 71),
    "The Drowned Fleet": ("Booty Bay", 97, 36),
    "The Tide-Spire": ("Booty Bay", 97, 36),
    "The Coral Throne": ("Booty Bay", 97, 36),
    "The Black Chimneys": ("Booty Bay", 97, 36),
    "The Drowned Lantern": ("Booty Bay", 97, 36),
    "The Bakunawa's Cradle": ("Booty Bay", 97, 36),
    "Ryugu's Ruin": ("Booty Bay", 97, 36),
    "The Taniwha's Deep": ("Booty Bay", 97, 36),
    'The Challenger Deep': ("Booty Bay", 97, 36),
}

_REFUSALS = {
    "Eclipsed Taurajo": ("The road west runs under the eclipse, and the braves at the line won't let you past it. "
                         "You'll need to be level {level} to cross."),
}


def min_level(zone_name):
    return ZONE_MIN_LEVEL.get(zone_name, 0)


def min_prestige(zone_name):
    return ZONE_MIN_PRESTIGE.get(zone_name, 0)


def refusal(zone_name, player):
    """The message a player gets when they're turned away from zone_name, or None if they may go in."""
    # A RAID (world/raid.py) opens at 60, once you've unlocked it (and one that's in a country that's shut is shut with it)
    shut = needs_raid(zone_name, player)
    try:
        if shut and zone_name in ZONE_NEEDS_RAID:
            raise LookupError
        from world.raid import refusal as _raid_refusal
        r = _raid_refusal(zone_name, player)
        if r:
            return r
    except Exception:                       # noqa: BLE001
        pass
    raid_first = needs_raid(zone_name, player)
    if raid_first:
        told = _RAID_REFUSALS.get(zone_name)
        return (told + " " if told else "") + "(It opens once you've beaten {0} on {1}.)".format(*raid_first)
    times = min_prestige(zone_name)
    if times and player is not None and int(getattr(player, "prestige_level", 0) or 0) < times:
        return _PRESTIGE_REFUSALS.get(zone_name, "You can't get into {zone} yet. It opens at prestige {n}.").format(zone=zone_name, n=times)
    need = min_level(zone_name)
    if not need or player is None or getattr(player, "level", 0) >= need:
        return None
    text = _REFUSALS.get(zone_name, "You're not ready for {zone} yet. You'll need to be level {level} to go in.")
    return text.format(level=need, zone=zone_name)


#: STORY GATES ON A DOOR, not a zone (Mulgore's Acts 3 and 4): (map, x, y) of the portal tile -> (the quest that opens
#: it, what you're told until then). Ottavin's bridge carries you north once Across is done, and Velanthe's door links
#: Eclipsed Taurajo and Bloodhoof once it's lit. Prestige never resets Mulgore's quests, so a door stays open.
PORTAL_NEEDS_QUEST = {
    ("Narache", 100, 18): ("mq3_across", "Ottavin's bridge isn't finished, and the crew won't let anyone onto it yet."),
    ("Eclipsed Taurajo", 77, 35): ("mq4_the_door_opens",
                                   "Velanthe's door is dark. The Grand Magister says it needs something to hold it "
                                   "open on the far side first."),
    ("The Bloodhoof Approach", 72, 62): ("mq4_the_door_opens", "Velanthe's door is dark, and the pad is cold."),
    # DIRE MAUL (21 Dec 2026): the great stair behind the stopped clock, once its three hands are back
    ("Dire Maul", 52, 18): ("dm_the_stopped_clock",
                            "The clock over the stair has stopped, and all three of its hands are gone. The stair "
                            "behind it just ends in stone. Somebody in the court might know where the hands went."),
    # Act 6: the west road opens once the south is done (docs/mulgore_act6_plan.md)
    # Act 7: the north bridge opens once the west is home (docs/mulgore_act7_plan.md)
    ("The Bloodhoof Approach", 80, 2): ("mq6_a_full_town",
                                        "Torvah's braves hold the north bridge. Nobody crosses it until every pocket "
                                        "we can reach is home."),
    ("The Bloodhoof Approach", 2, 86): ("mq5_a_town_standing",
                                        "Torvah's braves have the west road blocked. Thrall wants the south done "
                                        "before anyone goes west."),
    # THE EASTERN SEA (claude/underwater_zone_brief.md). A third field, "taken", opens the door as soon as the quest is
    # in your log rather than when it's done: the salvage boat sails for anyone the letter at level 60 has sent.
    # THE CAVERNS OF TIME (Kyle, 23 Dec 2026: the way in is "A letter from yourself")
    ("The Abyssal Sands", 26, 138): ("cv_in_your_own_hand",
                                     "There's an old stair here with sand running down it. You look again and the sand's "
                                     "running up. You're quite sure that you're not supposed to be here yet.", "taken"),
    # and the three cracks that go further down, once he's told you her name
    ("The Unfinished Hills", 150, 176): ("cv_her_name",
                                         "The riverbed's cracked right across, and there's a red light a long way down in it. It's warm, and it "
                                         "smells of the sea. You don't know enough yet to go down there."),
    ("The Moon Road", 214, 104): ("cv_her_name",
                                  "The crack's as wide as a door, and something's burning on the other side of it. You don't know enough yet to go "
                                  "through."),
    ("The Quiet Azeroth", 158, 6): ("cv_her_name",
                                    "There's a crack in the gate, and there are leaves growing through it from the other side. You don't know "
                                    "enough yet to go in after them."),
    ("Booty Bay", 100, 36): ("pw_a_berth_east",
                             "The salvage boat's goblin looks you up and down. \"Charter only, pal. If Grindla wanted "
                             "you out east, she'd have written.\"", "taken"),
    # THE BREATH-PEARL (the brief's hard tier gates): the dive opens once Nenek Sari has given you your first pearl
    ("Pearlwatch", 70, 52): ("pw_first_breath",
                             "You look down into the lagoon. Without a breath-pearl you'd get as far as the clam beds "
                             "and no further, and Nenek Sari won't let anyone go down without one."),
    # the second breath: down the Long Drop to the Kelp Forest
    ("The Outer Reef", 130, 62): ("pw_the_second_breath",
                                  "You look over the edge at the green far below and feel the pearl at your throat go "
                                  "tight. It's a Shallows pearl, and the wall goes deeper than it can take you."),
    # the third breath: over the Brink and down the reef wall to the Deep Coral
    ("The Holdfasts", 100, 110): ("kf_the_third_breath",
                                  "You lean out over the Brink and the pearl goes cold against your throat. The wall "
                                  "drops further than a Kelp pearl can carry you."),
    # the fourth breath: off the Lightless Shelf down to the Darklight Abyss
    ("The Coral Gardens", 146, 88): ("cw_the_fourth_breath",
                                     "You look down off the end of the Shelf into the dark, and the pearl goes cold. "
                                     "Your pearl's breath stops at the coral, and the dark goes deeper than that."),
    # the fifth and last: down from the Glow Plains' Trench Mouth into the Lantern Trench
    ("The Glow Plains", 110, 128): ("db_a_spark_of_the_glow",
                                    "You look down into the trench and the pearl goes cold as ice at your throat. "
                                    "Nothing down there has ever seen light, and your pearl hasn't either."),
}


def door_refusal(zone_name, x, y):
    """The message for a story-gated portal tile that hasn't opened yet, or None."""
    try:                                     # the way into a mythic wing (world/mythic.py), shut on any other run
        from world.mythic import door_refusal as _wing
        r = _wing(zone_name, x, y)
        if r:
            return r
    except Exception:                       # noqa: BLE001
        pass
    # a RAID's door that waits on a boss this week (world/raid.door_refusal: the Sunless Call's boat sails on once
    # the Chorus is dead)
    try:
        from world.raid import door_refusal as _raid_door
        r = _raid_door(zone_name, x, y)
        if r:
            return r
    except Exception:                       # noqa: BLE001
        pass
    gate = PORTAL_NEEDS_QUEST.get((zone_name, x, y))
    if not gate:
        return None
    try:
        from world.quest_manager import get_quest_manager
        from world.quest import QuestStatus
        q = get_quest_manager().quests.get(gate[0])
    except Exception:
        return None
    if q is None:
        return gate[1]
    if len(gate) > 2 and gate[2] == "taken":
        return None if q.status != QuestStatus.NOT_STARTED or q.ever_done else gate[1]
    return None if q.ever_done else gate[1]


def fallback_for(zone_name):
    """(zone, x, y) just outside a gated zone, or None if the zone isn't gated. A mythic wing's is its dungeon's."""
    from world.mythic import run_of_wing
    return ZONE_FALLBACK.get(zone_name) or ZONE_FALLBACK.get(run_of_wing(zone_name))
