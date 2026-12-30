"""
Portal connection registry. Maps a specific portal tile (zone, x, y) to a
specific destination (zone, spawn_x, spawn_y), so stepping on a portal takes
you to a sensible spot in the destination zone rather than always dropping
you at that zone's center.

REBUILT FROM SCRATCH (post-Haiku-expansion cleanup)
====================================================
The previous version of this file had drifted badly from the actual tile
placements in the zone generators - registry entries pointed at coordinates
that didn't exist, whole zones (Camp Taurajo, Ashenvale, Silverpine, Fenris
Isle, Tirisfal Glades) had no path in from the reachable world at all, two
dungeons (Ragefire Chasm, Plague Depths) had no exit tile whatsoever, and
Python silently dropped half the Silverpine South / Fenris Isle entries
because the dict had each key defined TWICE (second definition wins).

Every (x, y) pair below was verified against the real, currently-generated
tile position by running create_all_zones() and scanning each tilemap's
interaction layer for "portal" tiles - not eyeballed from the generator
source. If a zone's generator changes a portal's position, this file must
be updated to match, or the portal will silently do nothing (get_destination
returns None and try_use_portal() fails safe rather than teleporting
somewhere undefined).

"Walkable" alone is not "correct". The old Drygulch Ravine (26,42) and Skull
Rock (27,44) arrival points were both technically walkable floor tiles - the
_find_nearest_walkable() safety net in zone_manager.py had nothing to fix -
but both sat in a cramped, disconnected pocket on the map's far west edge,
nowhere near the cave's actual entrance mouth (confirmed by ASCII-dumping
each tilemap's walkability grid). That reads to the player as "spawned in
the wrong place" even though no wall-clip occurred. Fixed by spawning one
tile off each cave's own exit portal instead (46,70 for Drygulch, 54,85 for
Skull Rock) - that's the real, generator-confirmed entrance chamber, not
just the nearest technically-open tile.

WORLD GEOGRAPHY (Kalimdor core, per Kyle's map)
================================================
Durotar (rectangular, N-S):
  Orgrimmar (N) - Zeppelin Tower + Skull Rock (NE) - Razor Hill (centre)
  - Valley of Trials (SW) - Echo Isles crossing (SE) - Sen'jin (S)
  - road west of Razor Hill, above the Valley spur, leads to Central Barrens

The Barrens (the dominant landmass - Northern/Central/Southern):
  Central Barrens: Crossroads (own zone, dead centre), oases NW/SW/SE
  (Wailing Caverns sits in the SW oasis), NE road up to Durotar, SE to
  Ratchet, N to Northern Barrens, S to Camp Taurajo.
  Camp Taurajo sits between Central and Southern Barrens.
  Northern Barrens continues north to Ashenvale East (Splintertree Post).
  Southern Barrens holds Bael Modan, Field of Giants, Razorfen Kraul - only
  reachable via Camp Taurajo, not directly from Central Barrens.

Ashenvale (West/East) - Silverpine (North/South) - Fenris Isle chain:
  Ashenvale East <-> Ashenvale West <-> (coast: Zoram Strand, Blackfathom
  Deeps). Ashenvale West also connects north to Silverpine North -> South,
  and Silverpine South's Sepulcher has a boat to Fenris Isle.

DIRECTIONAL LINKS (One-way)
===========================
Links are ONE-WAY ONLY. Two zones that connect both directions get two
separate entries (one under each zone's key), which is more verbose but
never has the "both directions must always agree" ambiguity that a
symmetric-link system runs into with hub tiles.

The Zeppelin Towers are cross-shaped hubs (one beside Orgrimmar, one in Tirisfal). Each arm is its own gate with
one static, correct destination, so no origin-tracking logic is needed: the stair arm leads to the ground and the
north berth leads to the other tower. East/west berths are reserved for future routes.
"""


class PortalManager:
    """Registry of portal tile positions and their destinations (ONE-WAY ONLY)."""

    def __init__(self):
        # One-way directional links only.
        # Format: zone_name -> {(x, y): (dest_zone, dest_x, dest_y)}
        self._links = {
            # ===== VALLEY OF TRIALS (starter zone) =====
            "Valley of Trials": {
                (115, 60): ("Durotar", 28, 150),
                (40, 30): ("The Den", 42, 66),
                (95, 22): ("Burning Blade Coven", 50, 81),
            },
            "The Den": {
                (42, 66): ("Valley of Trials", 40, 30),
            },
            "Burning Blade Coven": {
                (50, 81): ("Valley of Trials", 95, 22),
            },

            # ===== DUROTAR (core hub zone) =====
            "Durotar": {
                (123, 86): ("Firstlight Spire", 94, 58),       # the Dawnhaven boat, off the north-east pier
                # Was (100,192) - that's actually the Zeppelin Tower
                # platform's own portal tile inside Orgrimmar's walls, 4
                # rows north of the real south gate. Walking in from
                # Durotar skipped the gate entirely and dropped the
                # player onto the zeppelin platform (Kyle: "gets the
                # player stuck arriving INSIDE the Org gates"). Repointed
                # at the new dedicated arrival tile just inside the real
                # gate opening.
                (65, 26): ("Orgrimmar", 100, 197),
                (95, 25): ("Drygulch Ravine", 47, 71),
                (112, 35): ("Zeppelin Tower", 32, 57),
                (118, 60): ("Skull Rock", 55, 86),
                (120, 40): ("Sunken Grotto of the Deep", 55, 92),
                (5, 85): ("Central Barrens", 270, 30),
                (65, 108): ("Razor Hill", 30, 55),
                (40, 130): ("Dustwind Cave", 40, 61),
                (28, 150): ("Valley of Trials", 115, 60),
                (110, 150): ("Echo Isles", 80, 8),
                (95, 178): ("Tiragarde Keep", 45, 76),
                (55, 45): ("Thunder Ridge", 45, 86),
            },
            "Razor Hill": {
                (30, 55): ("Durotar", 65, 108),
            },
            "Drygulch Ravine": {
                (47, 71): ("Durotar", 95, 25),
            },
            "Skull Rock": {
                (55, 86): ("Durotar", 118, 60),
            },
            "Thunder Ridge": {
                (45, 86): ("Durotar", 55, 45),
            },
            "Sunken Grotto of the Deep": {
                (55, 92): ("Durotar", 120, 40),
            },
            "Dustwind Cave": {
                (40, 61): ("Durotar", 40, 130),
            },
            "Tiragarde Keep": {
                (45, 76): ("Durotar", 95, 178),
            },
            "Echo Isles": {
                (80, 8): ("Durotar", 110, 150),
                # South dock used to point at the exact same Durotar
                # coordinates as the north dock - two separate landings on
                # the island both dumping you in the identical spot, which
                # is why it felt wrong ("goes back to Durotar" with no
                # distinction). Durotar only has ONE tile that actually
                # leads to Echo Isles (110,150), so rather than inventing a
                # brand new portal tile on Durotar's map, the south dock now
                # arrives at the existing "Scuttle Coast" clearing (105,150)
                # a few tiles south - a real, already-named part of
                # Durotar's SE coast, giving it a genuinely distinct
                # landing instead of a duplicate.
                #
                # All 4 of this zone's own coordinates below rescaled from
                # a 100x100 map to 160x160 (Kyle: "yes, resize bigger...
                # for real breathing room between islands" during this
                # session's full rebuild) - same proportional scale
                # (x1.6) applied to every one, not eyeballed individually.
                (80, 152): ("Durotar", 105, 150),
                (24, 98): ("Sunken Temple Grotto", 60, 92),
                (141, 117): ("Zalazane's Hollow", 14, 74),
            },
            "Sunken Temple Grotto": {
                (60, 92): ("Echo Isles", 24, 98),
            },
            "Zalazane's Hollow": {
                (14, 74): ("Echo Isles", 141, 117),
            },

            # ===== ORGRIMMAR / ZEPPELIN =====
            "Orgrimmar": {
                # Real south gate arrival/exit tile (added this session -
                # see Durotar's own (65,26) entry above for the full
                # story). Replaces the old (100,192) "Zeppelin" tile,
                # which was a mislabeled duplicate exit 4 rows further
                # north with no real distinct destination of its own.
                (100, 197): ("Durotar", 65, 26),
                # The north gate (17 Nov 2026): up the canyon between the Magic Quarter and the Valley of Honor to Azshara.
                (134, 1): ("West Azshara", 120, 196),       # arrive (120,194), on the Orgrimmar road
                # Ragefire Chasm: lava-mouth in the south wall of the Cleft of
                # Shadow (tools/handbuilt_orgrimmar.RAGEFIRE).  Arrival is 2
                # tiles north of the registered tile, on the Cleft's main street.
                (34, 184): ("Ragefire Chasm", 120, 214),
            },
            "Ragefire Chasm": {
                (120, 214): ("Orgrimmar", 34, 184),
            },
            # Zeppelin Tower = a 4-arm cross (tools/handbuilt_zeppelin_tower.py). S arm = the stair down to the
            # ground, N arm = airship berth to the twin tower, E arm = the Stranglethorn run to Grom'gol (the
            # berth was reserved for exactly this). W (6,32) is still reserved (Thunder Bluff).
            # Destinations below are written 2 tiles SOUTH of where you land (the transition lands 2 tiles north).
            "Zeppelin Tower": {
                (32, 58): ("Durotar", 112, 35),
                (32, 6): ("Undercity Zeppelin Tower", 32, 11),
                (58, 32): ("Grom'gol Zeppelin Tower", 32, 11),
                (6, 32): ("Aurelion", 232, 62),                     # the west berth: the airship up to Aurelion
            },
            "Undercity Zeppelin Tower": {
                (32, 58): ("Eastern Tirisfal", 21, 97),
                (32, 6): ("Zeppelin Tower", 32, 11),
                (58, 32): ("Aurelion", 231, 72),                    # the east berth: the airship up to Aurelion
            },

            # ===== THE BARRENS =====
            "Central Barrens": {
                (150, 4): ("Northern Barrens", 150, 256),
                (270, 30): ("Durotar", 5, 86),   # portal is (5,85); arrival = 2 north of this = (5,84) on the road (2 north of the portal is a cliff)
                (150, 150): ("Crossroads", 35, 65),
                (75, 223): ("Wailing Caverns", 120, 210),
                (285, 270): ("Ratchet", 2, 30),
                (150, 296): ("Camp Taurajo", 32, 2),
            },
            "Crossroads": {
                (35, 65): ("Central Barrens", 150, 150),
            },
            "Wailing Caverns": {
                (120, 210): ("Central Barrens", 75, 223),
            },
            "Ratchet": {
                (2, 30): ("Central Barrens", 285, 270),
                # The dock. (64,30) was a "boat" interaction tile with no registered link since Ratchet was
                # built - flavour only. It is the route south now: claude/integration_geography.md took the
                # land road to Stranglethorn away, so the goblins' shipping IS the road.
                (64, 30): ("Booty Bay", 62, 36),
            },
            "Camp Taurajo": {
                (32, 2): ("Central Barrens", 150, 296),
                (32, 53): ("Southern Barrens", 130, 2),
                # the walk west into Mulgore, level 60 (world/zone_gates.py; docs/mulgore_brief.md)
                (1, 25): ("Eclipsed Taurajo", 92, 40),
            },
            # MULGORE (30 Nov 2026).
            "Eclipsed Taurajo": {
                (94, 40): ("Camp Taurajo", 3, 25),
                (1, 40): ("The Quillboar Ground", 213, 80),
                (77, 35): ("The Bloodhoof Approach", 72, 65),        # Velanthe's door, lit at Act 4's end
            },
            "The Quillboar Ground": {
                (216, 80): ("Eclipsed Taurajo", 4, 40),
                (4, 118): ("Narache", 192, 140),                     # the Narache Road (Act 3)
            },
            # NARACHE (Mulgore Act 3, tools/handbuilt_mulgore_narache.py) and the survivors' cave under it
            "Narache": {
                (196, 140): ("The Quillboar Ground", 7, 118),
                (66, 166): ("The Survivors' Cave", 45, 75),
                (100, 18): ("The Bloodhoof Approach", 80, 122),      # Ottavin's bridge, after Across
            },
            # THE BLOODHOOF APPROACH (Mulgore Act 4, tools/handbuilt_mulgore_bloodhoof.py)
            "The Bloodhoof Approach": {
                (80, 126): ("Narache", 102, 22),
                (72, 62): ("Eclipsed Taurajo", 77, 37),
                (2, 86): ("Western Mulgore", 192, 92),               # the west road (Act 6)
                (80, 2): ("The Fallen Bluff Approach", 90, 193),     # the north bridge (Act 7)
            },
            # THE FALLEN BLUFF APPROACH (Mulgore Act 7, tools/handbuilt_mulgore_north.py)
            "The Fallen Bluff Approach": {
                (90, 197): ("The Bloodhoof Approach", 80, 6),
                (90, 43): ("The Fallen Bluff", 70, 124),             # the lift pad: blow the horn (world/raid.py)
            },
            # THE FALLEN BLUFF (tools/handbuilt_fallen_bluff.py): the Landing's the hub. Three rises off it in any order once
            # the Lift-Warden's dead, then the stair, and the Black Sun off the top of that (raids.json "doors").
            "The Fallen Bluff": {
                (70, 129): ("The Fallen Bluff Approach", 90, 46),
                (0, 64): ("The Fallen Bluff: The Hunter Rise", 90, 190),
                (139, 64): ("The Fallen Bluff: The Spirit Rise", 85, 6),
                (139, 112): ("The Fallen Bluff: The Elder Rise", 90, 193),
                (70, 0): ("The Fallen Bluff: The High Rise", 80, 203),
            },
            "The Fallen Bluff: The Hunter Rise": {(90, 195): ("The Fallen Bluff", 6, 64)},
            "The Fallen Bluff: The Spirit Rise": {(85, 0): ("The Fallen Bluff", 133, 64)},
            "The Fallen Bluff: The Elder Rise": {(90, 199): ("The Fallen Bluff", 133, 112)},
            "The Fallen Bluff: The High Rise": {
                (80, 209): ("The Fallen Bluff", 70, 6),
                (80, 0): ("The Fallen Bluff: The Black Sun", 70, 133),
            },
            "The Fallen Bluff: The Black Sun": {(70, 139): ("The Fallen Bluff: The High Rise", 80, 6)},
            # THE EIGHTEEN THRONES (tools/handbuilt_eighteen_thrones.py), T2's large raid: a hall with four doors at the end of it (raids.json "doors")
            "Kongsfall": {(171, 30): ("The Eighteen Thrones", 88, 6)},
            "The Eighteen Thrones": {(88, 0): ("Kongsfall", 171, 35), (24, 195): ("The Eighteen Thrones: The Low Thrones", 98, 6), (66, 195): ("The Eighteen Thrones: The High Thrones", 95, 6),
                                     (110, 195): ("The Eighteen Thrones: The Lit Thrones", 90, 6), (152, 195): ("The Eighteen Thrones: The Last Throne", 85, 6)},
            "The Eighteen Thrones: The Low Thrones": {(98, 0): ("The Eighteen Thrones", 24, 187)}, "The Eighteen Thrones: The High Thrones": {(95, 0): ("The Eighteen Thrones", 66, 187)},
            "The Eighteen Thrones: The Lit Thrones": {(90, 0): ("The Eighteen Thrones", 110, 187)}, "The Eighteen Thrones: The Last Throne": {(85, 0): ("The Eighteen Thrones", 152, 187)},
            # HIMMELHVAL (tools/handbuilt_himmelhval.py), the first T2 raid: up the ladder in Hjarteslag, and then down, and down (raids.json "doors")
            "Hjarteslag": {(188, 146): ("Himmelhval", 44, 113)},
            "Himmelhval": {(44, 121): ("Hjarteslag", 188, 150), (166, 121): ("Himmelhval: The Cutting Floor", 90, 6)},
            "Himmelhval: The Cutting Floor": {(90, 0): ("Himmelhval", 166, 113), (90, 189): ("Himmelhval: The Red Halls", 100, 6)},
            "Himmelhval: The Red Halls": {(100, 0): ("Himmelhval: The Cutting Floor", 90, 181), (100, 203): ("Himmelhval: The Heart", 95, 6)},
            "Himmelhval: The Heart": {(95, 0): ("Himmelhval: The Red Halls", 100, 195)},
            # WESTERN MULGORE (Mulgore Act 6, tools/handbuilt_mulgore_west.py) and the Venture Co. Mine under it
            "Western Mulgore": {
                (196, 92): ("The Bloodhoof Approach", 6, 86),
                (14, 78): ("The Venture Co. Mine", 40, 66),
            },
            "The Venture Co. Mine": {
                (40, 68): ("Western Mulgore", 18, 78),
            },
            "The Survivors' Cave": {
                (45, 77): ("Narache", 66, 162),
            },
            "Northern Barrens": {
                (150, 256): ("Central Barrens", 150, 4),
                (150, 4): ("Ashenvale East", 110, 195),
                (255, 45): ("Boulder Lode Mine", 50, 76),
                (60, 150): ("Serena's Hollow", 42, 71),
                (4, 92): ("Stonetalon East", 196, 96),        # west out of the Dry Hills
            },
            "Boulder Lode Mine": {
                (50, 76): ("Northern Barrens", 255, 45),
            },
            "Serena's Hollow": {
                (42, 77): ("Northern Barrens", 60, 150),
            },
            "Southern Barrens": {
                (130, 2): ("Camp Taurajo", 32, 53),
                (55, 175): ("Razorfen Kraul", 120, 208),
                (225, 220): ("The Broodspiral", 152, 220),
                # South out of Kalimdor's twenties, onto the Barrens floor under the new range. (140, 236)
                # is the one gap in the south edge wide enough to stand in - rows 237+ are solid.
                (140, 236): ("The Aspen Wilderness", 105, 11),
            },

            # ===== NORTHERN THOUSAND NEEDLES =====
            # The Pass at (104, 173) is carved into the headwall but deliberately NOT registered here: it
            # fails safe as dead-end scenery until Southern Thousand Needles exists. Same pattern the Deep
            # Bloom used while the Underdark cluster was half-built.
            "The Aspen Wilderness": {
                (105, 5): ("Southern Barrens", 140, 233),
                (145, 48): ("The Weeping Ice", 48, 124),
                # The pass over the divide. Carved with the zone and left unregistered until there was
                # something on the far side; Southern Thousand Needles now exists.
                (104, 176): ("Southern Thousand Needles", 110, 12),
                (48, 35): ("Rocky Pass", 52, 186),           # the cleft up to the summit
                (204, 150): ("The Shimmering Flats", 6, 40),  # east, where the range bleeds out
                # west, where the Rockies come down into Feralas (19 Nov 2026): arrive (213,80) at the foot of the descent
                (4, 154): ("The High Wilderness", 213, 82),
            },

            # ===== SOUTHERN THOUSAND NEEDLES =====
            # (168, 88) sits on TOP of Freewind North, at the head of its ramp - the settlement is up
            # there, so the climb is the way in.
            "Southern Thousand Needles": {
                (110, 4): ("The Aspen Wilderness", 104, 172),
                (168, 88): ("Freewind Post", 96, 26),
                # A hole at the foot of Broadback that swallows a wash and gives nothing back. The zone's
                # WASHES are the channels the annual flood cuts on the surface; this is where it goes.
                (104, 112): ("The Drowning Floor", 66, 102),
                # The "flats" road, carved with the zone and left hanging at the map edge for
                # two zones until there was something on the far side of it.
                (214, 150): ("The Shimmering Flats", 6, 132),
            },
            "Freewind Post": {
                (96, 20): ("Southern Thousand Needles", 168, 92),
            },
            "The Weeping Ice": {
                (48, 126): ("The Aspen Wilderness", 145, 51),
            },
            "The Drowning Floor": {
                # Declared y 110: _offset_spawn takes 2 off and transition_to_zone adds 3 back for
                # leaving_cave, so the player lands on (104, 111) - one tile NORTH of the soak at
                # (104, 112), clear of Broadback's rim at y 116-118 and not standing on the portal.
                (66, 104): ("Southern Thousand Needles", 104, 110),
            },
            "The Broodspiral": {
                (152, 220): ("Southern Barrens", 225, 220),
            },
            "Razorfen Kraul": {
                (120, 208): ("Southern Barrens", 55, 175),
            },

            # ===== STRANGLETHORN =====
            # Reached ONLY by transport: the zeppelin into Grom'gol at the top, the Ratchet boat into Booty
            # Bay at the bottom. There is no land route in from anywhere - the north edge of Northern
            # Stranglethorn is the range itself. The three wilderness zones are one road end to end.
            # The tower is OUTSIDE the palisade now (Kyle, 29 Oct). Its N berth is the far end of the
            # Durotar run and its S arm is the stair down into the camp, which is the same shape the
            # Orgrimmar tower has had since it was built.
            "Grom'gol Zeppelin Tower": {
                (32, 6): ("Zeppelin Tower", 55, 34),            # the Durotar E berth: arrival (55,32)
                (32, 58): ("Grom'gol", 32, 8),                  # the stair down: arrival (32,6)
            },
            "Grom'gol": {
                (32, 4): ("Grom'gol Zeppelin Tower", 32, 57),   # up the stair: arrival (32,55)
                (32, 53): ("Northern Stranglethorn", 54, 96),
                (10, 33): ("Rootwater Isle", 167, 94),              # the boat to the World Tree: arrive (167,92)
            },
            "Northern Stranglethorn": {
                (54, 96): ("Grom'gol", 32, 53),
                (150, 40): ("Rotvine Hollow", 32, 10),
                # The tunnel the worlds' merging cracked through the fen's eastern shoulder (18 Nov 2026,
                # docs/deadwind_brief.md): Deadwind Pass at the other end. Arrive (34,175), at its foot.
                (182, 115): ("Deadwind West", 34, 177),
                (100, 177): ("Central Stranglethorn", 100, 7),  # seam: land on (100,5), not on the portal
            },
            "Central Stranglethorn": {
                (100, 3): ("Northern Stranglethorn", 100, 177),
                (100, 177): ("Southern Stranglethorn", 100, 7),
                (40, 58): ("Veilfall Cave", 32, 10),
                (150, 100): ("Gurbashi Arena", 52, 12),
            },
            "Southern Stranglethorn": {
                (100, 3): ("Central Stranglethorn", 100, 177),
                (36, 150): ("Booty Bay", 35, 8),
                (170, 116): ("The Drowned Shrine", 32, 10),
            },
            # The caves and the gauntlet. A cave exit declares the OVERWORLD portal tile: _offset_spawn
            # takes 2 off and transition_to_zone adds 3 back for leaving_cave, so the player lands one
            # tile south of the mouth rather than on top of it.
            "Rotvine Hollow": {
                (32, 10): ("Northern Stranglethorn", 150, 40),
            },
            "Veilfall Cave": {
                (32, 10): ("Central Stranglethorn", 40, 58),
            },
            "Gurbashi Arena": {
                (52, 12): ("Central Stranglethorn", 150, 100),
            },
            "The Drowned Shrine": {
                (32, 10): ("Southern Stranglethorn", 170, 116),
            },
            "Booty Bay": {
                (35, 4): ("Southern Stranglethorn", 36, 150),
                # THE ASYMMETRY. Ratchet -> Booty Bay is still the direct boat (see "Ratchet"
                # above, unchanged). Booty Bay -> Ratchet is not: you arrive ON the boat,
                # mid-crossing, with two Bloodsail ships on you. Going south is travel; coming
                # north is an event, and a player who has only ever sailed one way never learns
                # this is here. tools/verify_return_voyage.py asserts BOTH directions, so a later
                # tidy-up cannot quietly make them symmetrical again.
                (64, 34): ("The Crossing", 98, 50),             # arrive aft, the way we came
                # the goblin salvage boat out to Pearlwatch, off the far end of the long quay (opens with the letter
                # at 60: world/zone_gates.PORTAL_NEEDS_QUEST)
                (100, 36): ("Pearlwatch", 7, 52),
            },

            # ===== THE EASTERN SEA (claude/underwater_zone_brief.md) =====
            # Pearlwatch, the atoll off the east coast: the salvage boat in from Booty Bay on the west, and the dive
            # into the Shallows off the Diving Platform in the lagoon (gated by the breath-pearl).
            "Pearlwatch": {
                (2, 52): ("Booty Bay", 97, 36),                  # back to Booty Bay: arrive on the quay
                (70, 52): ("The Pearl Lagoon", 70, 56),          # the dive, off the Diving Platform
            },
            "The Pearl Lagoon": {
                (104, 33): ("The Humming Hole", 64, 6),          # down the crack in the blue hole: a cave
                (70, 52): ("Pearlwatch", 66, 52),                # up the anchor line to the platform
                (138, 56): ("The Outer Reef", 6, 60),            # out through the lagoon's mouth
            },
            "The Outer Reef": {
                (1, 60): ("The Pearl Lagoon", 134, 56),          # back in through the mouth
                (130, 62): ("The Sunlit Canopy", 6, 60),         # the Long Drop down the wall (the second breath)
                (24, 100): ("The Drowned Fleet", 100, 142),      # into the wrecks: the heroic-only dungeon
            },
            "The Sunlit Canopy": {
                (69, 29): ("The Bladder Grotto", 6, 58),         # into the stems under the bladders: a cave
                (1, 60): ("The Outer Reef", 124, 62),            # back up the wall to the Drop-off
                (12, 44): ("Bellmoor", 55, 76),                  # up the strand to Bellmoor, the Kelp's town
                (118, 116): ("The Kelp Halls", 24, 6),           # the Way Down, into the halls
            },
            "The Kelp Halls": {
                (24, 1): ("The Sunlit Canopy", 118, 110),        # up through the Gate of Stalks to the canopy
                (70, 118): ("The Holdfasts", 40, 6),             # down out of the Hollow to the forest floor
            },
            "The Holdfasts": {
                (40, 1): ("The Kelp Halls", 70, 112),            # up the Root-Stair to the Hollow
                (100, 110): ("The Reef Wall", 80, 6),            # over the Brink and down the wall (the third breath)
                (126, 34): ("The Tide-Spire", 90, 163),          # into the Tide-Spire: the heroic-only dungeon
            },
            "The Reef Wall": {
                (80, 1): ("The Holdfasts", 100, 104),            # back up over the Brink to the forest floor
                (158, 108): ("The Coral Gardens", 6, 60),        # east along the foot to the gardens
                (60, 128): ("The Brine Marches", 60, 6),         # south onto the Brine Court's ground
            },
            "The Brine Marches": {
                (60, 1): ("The Reef Wall", 60, 122),             # back up to the foot of the wall
                (80, 116): ("The Coral Throne", 85, 183),        # through the Throne Door: the heroic-only dungeon
            },
            "The Coral Gardens": {
                (127, 97): ("The Pale Meander", 12, 6),           # into the brain coral off the shelf: a cave
                (1, 60): ("The Reef Wall", 152, 108),            # back west to the foot of the wall
                (84, 46): ("Tidelight", 60, 82),                 # through the Lantern Grove to the Oaren's city
                (146, 88): ("The Glow Plains", 60, 6),           # off the Lightless Shelf into the dark (the fourth breath)
            },
            "The Glow Plains": {
                (60, 1): ("The Coral Gardens", 140, 86),         # back up the shelf to the gardens
                (90, 12): ("Lastglow", 50, 6),                   # up the Shelf Stair to the Oaren's vigil
                (110, 128): ("The Lantern Trench", 70, 6),       # down into the trench
                (158, 22): ("The Black Chimneys", 20, 152),      # under the vents: the heroic-only dungeon
            },
            # THE SEA'S FOUR CAVES (tools/handbuilt_sea_caves.py), level 60: one door each, back out to its map
            "The Humming Hole": {(64, 1): ("The Pearl Lagoon", 104, 30)},
            "The Bladder Grotto": {(1, 58): ("The Sunlit Canopy", 69, 26)},
            "The Pale Meander": {(12, 1): ("The Coral Gardens", 127, 94)},
            "The Whale Fall": {(1, 58): ("The Lantern Trench", 87, 102)},
            # THE SEA'S FIVE DUNGEONS (tools/handbuilt_sea_dungeons.py), heroic only: a door and a fast exit each,
            # both out to the map they open off
            "The Drowned Fleet": {(100, 149): ("The Outer Reef", 24, 97), (186, 8): ("The Outer Reef", 24, 97)},
            "The Tide-Spire": {(90, 169): ("The Holdfasts", 126, 31), (174, 152): ("The Holdfasts", 126, 31)},
            "The Coral Throne": {(85, 189): ("The Brine Marches", 80, 112), (85, 2): ("The Brine Marches", 80, 112)},
            "The Black Chimneys": {(20, 159): ("The Glow Plains", 158, 19), (186, 8): ("The Glow Plains", 158, 19)},
            "The Drowned Lantern": {(95, 189): ("The Lantern Trench", 70, 145),
                                    (95, 62): ("The Lantern Trench", 70, 145)},
            "Lastglow": {
                (50, 1): ("The Glow Plains", 90, 16),            # down the Shelf Stair to the plains
            },
            "Tidelight": {
                (60, 88): ("The Coral Gardens", 84, 50),         # down the Grove Path to the Lantern Grove
            },
            "Bellmoor": {
                (55, 82): ("The Sunlit Canopy", 14, 48),         # down the Landing Strand to the canopy
            },
            "Longfall": {(96, 0): ("The Lantern Trench", 90, 134), (96, 169): ("Longfall: The Ship on Her Side", 85, 6)},
            "Longfall: The Ship on Her Side": {(85, 0): ("Longfall", 96, 161)},
            "The Lantern Trench": {
                (97, 131): ("Longfall", 96, 6),                   # over the edge of the floor, down a very long rope (raids.json "doors")
                (87, 105): ("The Whale Fall", 6, 58),            # in through the whale's tail: a cave
                (70, 1): ("The Glow Plains", 110, 122),          # back up to the plains
                (70, 148): ("The Drowned Lantern", 95, 183),     # through the sealed door: the heroic-only dungeon
            },

            # ===== THE SHIMMERING FLATS, and the hive under it =====
            # TWO MOUTHS INTO ONE CAVE, which nothing else in this game does. Kyle: "the cave will
            # have two entrances in the overworld and each entrance will take us to a different part
            # in the cave." The Crustfall drops you in the shallow galleries at the west end; the
            # Deep Shaft, most of the way across the pan under the oldest hive on the map, drops you
            # straight into the deep end. tools/handbuilt_deep_caves.py keeps them at either end:
            # they really are opposite ends - 132 tiles apart by path - because it is exactly the
            # kind of property that quietly stops being true when a chamber moves.
            "The Shimmering Flats": {
                (6, 40): ("The Aspen Wilderness", 204, 150),
                (6, 132): ("Southern Thousand Needles", 214, 150),
                (92, 140): ("The Undercrust", 16, 66),      # the Crustfall, by Crustbreak
                (172, 113): ("The Undercrust", 104, 54),    # the Deep Shaft, under the Deep Mound
                (104, 56): ("Saltwheel", 16, 50),           # the Raceway spur, into the town
                (120, 176): ("Northern Tanaris", 92, 2),   # THE SOUTH PASS, down into Tanaris
            },
            # The goblin town, off the end of the Raceway spur road. One way in, one way out,
            # and no flight point at either end of it - see tools/sync_saltwheel_npcs.py.
            "Saltwheel": {
                (16, 50): ("The Shimmering Flats", 104, 56),
            },

            # ===== TANARIS. Three zones; this is the first, and the only one built. =====
            # Kyle drew the region: the top strip is the way in, the Abyssal Sands (44-47) are the
            # southwest and Glittervein (46-49) the southeast. The south pass out of this zone is
            # carved and walkable and NOT registered until the Sands exist - exactly what the Flats
            # did with the pass that now points here, for two zones before Tanaris was built.
            "Northern Tanaris": {
                (92, 2): ("The Shimmering Flats", 120, 176),
                (60, 108): ("The Abyssal Sands", 60, 2),   # the one way south, on the west
                (216, 56): ("Steamwheedle Port", 5, 47),
                (200, 88): ("The Drownbell", 16, 12),
                # THE SOUTHSEA COVE, up the coast from the port. Kyle asked for the Southsea's
                # proper home in Tanaris, as against the Drownbell, which is a small sea cave
                # under a headland with an entirely different crew in it.
                (222, 26): ("The Lashings", 68, 112),
            },
            "Steamwheedle Port": {
                (5, 47): ("Northern Tanaris", 216, 56),
            },
            # Fourth Peg, the survey town, off the northeast flat of the Abyssal Sands (Kyle, 16 Nov 2026)
            "Fourth Peg": {
                (48, 70): ("The Abyssal Sands", 140, 26),
            },
            "The Drownbell": {
                (16, 12): ("Northern Tanaris", 200, 88),
            },
            "The Lashings": {
                (68, 112): ("Northern Tanaris", 222, 26),
            },
            # Zone 2. Its SOUTH gate (toward Uldum) is still carved, walkable and deliberately
            # unregistered until that zone exists. The east gate now goes to Glittervein.
            "The Abyssal Sands": {
                (60, 2): ("Northern Tanaris", 60, 108),
                (176, 96): ("Glittervein", 6, 96),
                (46, 157): ("The Lakkari Basin", 184, 19),   # the south gate: down into Un'Goro
                (26, 138): ("The Long Lodge", 75, 121),      # the Stair down to the Unwound Hours
                (140, 22): ("Fourth Peg", 48, 69),      # the town's south gate (tools/handbuilt_fourth_peg.py)
                # SIX SINKHOLES, ONE UNDERGROUND. Kyle, 13 Nov 2026: "another underground layer
                # entered by each sinkhole that links up underground." Each pit's centre goes down
                # to the chamber under it, and each chamber's shaft comes back up the same pit.
                (44, 34): ("The Dry Deep", 26, 20),      # The First Hole
                (104, 48): ("The Dry Deep", 62, 29),      # Nineteen Mile Pit
                (62, 66): ("The Dry Deep", 37, 40),      # The Wide Sink
                (36, 92): ("The Dry Deep", 22, 55),      # The Throat
                (84, 112): ("The Dry Deep", 50, 67),      # The Long Collapse
                (148, 116): ("The Dry Deep", 89, 70),      # Underlight
            },
            "The Dry Deep": {
                (26, 20): ("The Abyssal Sands", 44, 34),      # up The First Hole
                (62, 29): ("The Abyssal Sands", 104, 48),      # up Nineteen Mile Pit
                (37, 40): ("The Abyssal Sands", 62, 66),      # up The Wide Sink
                (22, 55): ("The Abyssal Sands", 36, 92),      # up The Throat
                (50, 67): ("The Abyssal Sands", 84, 112),      # up The Long Collapse
                (89, 70): ("The Abyssal Sands", 148, 116),      # up Underlight
                # "at the end of the descent" (Kyle): the last room, and the stair in it
                (98, 40): ("The Black Strand", 20, 14),
                # the Zukk'ash tunnel from Feralas, in the Brine Seep's west wall (19 Nov 2026): arrive (52,119)
                (3, 37): ("The Zukk'ash Hive", 74, 141),
            },
            # Under the Dry Deep, and the town behind its gate.
            "The Black Strand": {
                (20, 11): ("The Dry Deep", 95, 40),
                (84, 52): ("Onyxhollow", 50, 76),
                # the floor of the Royal Cell goes down into the hive the queen came from
                (138, 115): ("The Royal Hive", 70, 10),
            },
            "The Royal Hive": {
                (70, 6): ("The Black Strand", 138, 112),
            },
            "Onyxhollow": {
                (50, 80): ("The Black Strand", 84, 55),
            },
            # Zone 3, the cenote, and the end of the five-zone water chain. Three doors on the
            # surface map: the gate west back to the Sands, the dig mouth on the isle that is the
            # way INTO the dungeon, and THE OUTFLOW, which is the way out of the far end of it.
            #
            # The outflow is not a convenience. The water in the pool was pulled down to the
            # Cistern and pushed back up, and the channel it takes is the one the party walks out
            # through - so a group that fights from the dig head to the heart surfaces beside the
            # camp it started from. Kyle: "at the very end (after the last boss) brings you back
            # out to Lastwater."
            "Glittervein": {
                (6, 96): ("The Abyssal Sands", 176, 96),
                (86, 100): ("The Mother Vein", 60, 104),
                # NO WAY IN AT THE OUTFLOW. The Cistern's far door (60,7) surfaces here at
                # (82,101), and for a while this map linked straight back down it - so a
                # party could walk in at the END of the dungeon, past every boss. Kyle,
                # 10 Nov: "i didnt mean that you can ALSO enter at the END of the dungeon
                # ....the portal outside is one way." The exit is one-way: the Cistern keeps
                # its link out; there is no tile here that leads back.
            },
            "The Mother Vein": {
                (60, 104): ("Glittervein", 86, 100),
                (46, 10): ("The Cistern", 46, 122),
            },
            "The Cistern": {
                (46, 122): ("The Mother Vein", 46, 10),
                (60, 7): ("Glittervein", 82, 101),
            },
            "The Undercrust": {
                (16, 66): ("The Shimmering Flats", 92, 140),
                # Moved off (172,116): a cave exit lands ONE TILE SOUTH of the declared tile
                # (_offset_spawn takes 2, transition_to_zone adds 3 back), and the tile
                # south of the old mouth was the Deep Mound's own wall - so climbing out
                # of the Deep Shaft put the player inside rock. The arrival tile is the
                # one nothing writes down and the only reason this was caught is that the
                # check tests it rather than testing the portal tile.
                (104, 54): ("The Shimmering Flats", 172, 113),
            },

            # ===== ROCKY PASS - the summit of the range above the Aspen Wilderness =====
            # The cleft is in the Rim's WEST escarpment, deliberately the opposite end of the
            # range from the Weeping Ice: a zone's two ways into the mountain should not share a
            # hillside. (tools/handbuilt_rocky_pass.py)
            "Rocky Pass": {
                (52, 186): ("The Aspen Wilderness", 48, 35),
            },

            # ===== THE RETURN VOYAGE =====
            # The hub, and the two Bloodsail ships on it (tools/handbuilt_return_voyage.py,
            # handbuilt_bloodsail_raider.py, handbuilt_bloodsail_galleon.py).
            "The Crossing": {
                (24, 50): ("Ratchet", 62, 32),                  # forward, on to Ratchet
                (98, 50): ("Booty Bay", 64, 34),                # aft, back the way we came
                (58, 32): ("The Bloodsail Raider", 94, 35),     # the north plank
                (60, 80): ("The Bloodsail Anchorage", 54, 112), # off the sand bar
            },
            "The Bloodsail Raider": {
                (94, 35): ("The Crossing", 58, 32),
                (18, 35): ("The Raider's Hold", 18, 35),        # the bow hatch, down
            },
            "The Raider's Hold": {
                (18, 35): ("The Bloodsail Raider", 18, 35),     # back up the hatch
                # THE LAP CLOSES HERE. The cabin is under the quarterdeck you boarded over, so the
                # tile past the Captain comes out on our own deck - Kyle: "another portal right
                # after the last boss that returns us to our ship so we don't back pedal".
                (92, 35): ("The Crossing", 58, 32),
            },
            "The Bloodsail Anchorage": {
                (54, 112): ("The Crossing", 60, 80),
                (48, 30): ("The Galleon's Weather Deck", 52, 56),   # up the ramp, amidships
            },
            "The Galleon's Weather Deck": {
                (52, 56): ("The Bloodsail Anchorage", 48, 30),
                (24, 40): ("The Galleon's Hold", 24, 40),       # the forward hatch
            },
            "The Galleon's Hold": {
                (24, 40): ("The Galleon's Weather Deck", 24, 40),
                (110, 40): ("The Captain's Cabin", 30, 42),     # the cabin door, aft
            },
            "The Captain's Cabin": {
                (30, 42): ("The Galleon's Hold", 110, 40),
                (30, 12): ("The Crossing", 60, 80),             # the stern gallery, home
            },

            # ===== ASHENVALE / SILVERPINE / FENRIS ISLE CHAIN =====
            "Ashenvale East": {
                (4, 100): ("Ashenvale West", 215, 100),
                (165, 175): ("Grom's Rest", 120, 205),
                (110, 195): ("Northern Barrens", 150, 4),
                (200, 40): ("Howling Barrows", 47, 76),
                (110, 160): ("Splintertree Post", 45, 66),
                (40, 4): ("South Felwood", 74, 196),           # the Warsong camp's north road
                (215, 102): ("West Azshara", 4, 104),          # the east road past the Barrow (17 Nov 2026)
            },
            # ===== AZSHARA (docs/azshara_brief.md, 17 Nov 2026) =====
            "West Azshara": {
                (4, 104): ("Ashenvale East", 215, 102),        # arrive (215,100), on the Azshara road
                (120, 196): ("Orgrimmar", 134, 7),             # arrive (134,5), inside the north gate
                (40, 150): ("Talrendis Landing", 30, 7),       # arrive (30,5), under the Landing's gate
                (62, 4): ("Timbermaw Hold", 120, 196),         # arrive (120,194), inside the Hold's south gate
                (196, 96): ("Central Azshara", 4, 96),         # arrive (6,96), on the west road in (18 Nov 2026)
                (166, 154): ("Haldarr Den", 70, 131),           # the satyrs' cave (tools/handbuilt_azshara_caves.py)
            },
            "Central Azshara": {
                # tools/handbuilt_azshara_central.py.
                (4, 96): ("West Azshara", 196, 96),            # arrive (194,96), on West's east road
                (196, 130): ("East Azshara", 4, 130),          # arrive (4,128), on the coast road in (18 Nov 2026)
                (186, 58): ("Hetaera's Grotto", 80, 129),       # the naga's sea cave (tools/handbuilt_azshara_caves.py)
            },
            "East Azshara": {
                # tools/handbuilt_azshara_east.py
                (4, 130): ("Central Azshara", 196, 130),       # arrive (196,128), on Central's east road
                (178, 92): ("The Drowned Palace", 90, 143),    # the door in the Drowned Court: arrive (90,144)
            },
            "Timbermaw Hold": {
                # The Timbermaw's caldera city (tools/handbuilt_timbermaw_hold.py, 17 Nov 2026).
                (120, 198): ("West Azshara", 62, 9),           # arrive (62,7), under the totem gate at the pass top
                (1, 108): ("Timbermaw Tunnel", 174, 154),      # arrive (174,152), at the end of the East Passage
                (129, 96): ("The Rotroot Deeps", 22, 8),       # the deep gate: arrive (22,6), on the stair down
            },
            # The dungeon under the Hold (tools/handbuilt_rotroot_deeps.py): its door is at the top of the map
            "The Rotroot Deeps": {(22, 3): ("Timbermaw Hold", 129, 100)},   # arrive (129,98), before the deep gate
            # The Drowned Palace (tools/handbuilt_drowned_palace.py): two floors, a stair between, a fast exit
            "The Drowned Palace": {
                (90, 149): ("East Azshara", 178, 96),                    # out to the Drowned Court: arrive (178,94)
                (162, 12): ("The Drowned Palace: The Queen's Vault", 20, 8),   # the flooded stair down: arrive (20,6)
            },
            "The Drowned Palace: The Queen's Vault": {
                (20, 2): ("The Drowned Palace", 162, 16),                # back up the stair: arrive (162,14)
                (164, 117): ("East Azshara", 178, 96),                   # the fast exit past the Echo of the Queen
            },
            "Talrendis Landing": {
                (30, 1): ("West Azshara", 40, 150),            # arrive (40,148), outside the Landing's gate
            },
            # ===== DEADWIND PASS (docs/deadwind_brief.md, 18 Nov 2026) =====
            "Deadwind West": {
                (34, 177): ("Northern Stranglethorn", 182, 119),  # arrive (182,117), out of the tunnel's mouth
                (96, 74): ("Ariden's Watch", 48, 7),               # arrive (48,5), inside the Watch's gate
                (196, 62): ("Deadwind East", 4, 62),               # arrive on East's west road
                (150, 24): ("The Widows' Nest", 68, 133),           # the spiders' cave (tools/handbuilt_deadwind_caves.py)
            },
            "Deadwind East": {
                (4, 62): ("Deadwind West", 196, 62),               # arrive on West's east road
                (152, 93): ("The Exclusion Zone", 100, 194),       # the door at the wheel's foot: arrive (100,192)
                (30, 145): ("The Drowned Seep", 24, 129),           # the drain under the Drowned Hollow
            },
            "Ariden's Watch": {
                (48, 1): ("Deadwind West", 96, 74),                # arrive (96,72), outside the Watch's gate
            },
            "The Widows' Nest": {(68, 137): ("Deadwind West", 150, 24)},
            "The Drowned Seep": {(24, 133): ("Deadwind East", 30, 145)},
            # The Exclusion Zone (tools/handbuilt_exclusion_zone.py): three floors, a stair down each hub, a fast exit
            "The Exclusion Zone": {
                (100, 196): ("Deadwind East", 152, 93),            # back up into the crater under the wheel
                (100, 100): ("The Exclusion Zone: The Reactor Hall", 90, 10),   # down the axle: arrive (90,8)
            },
            "The Exclusion Zone: The Reactor Hall": {
                (90, 4): ("The Exclusion Zone", 100, 104),         # back up the axle: arrive on its island (100,102)
                (92, 72): ("The Exclusion Zone: The Foot", 75, 8),  # down beside the Lid: arrive (75,6)
            },
            "The Exclusion Zone: The Foot": {
                (75, 2): ("The Exclusion Zone: The Reactor Hall", 92, 78),   # back up into the Lid: arrive (92,76)
                (36, 84): ("Deadwind East", 152, 93),              # the fast exit past the Wound's Heart, one way
            },
            # Azshara's caves: one door each, back out to the mouth (arrive two tiles north of it)
            "Haldarr Den": {(70, 135): ("West Azshara", 166, 154)},
            # ===== DAWNHAVEN (docs/dawnhaven_brief.md, 21 Nov 2026): the blood elves' isle =====
            "Amberleaf Glade": {
                (75, 4): ("Dawnrest", 45, 69),                 # up the road into Dawnrest's south gate
                (126, 94): ("Brinecoil Grotto", 58, 109),       # the naga's sea cave
                (34, 20): ("The Quiet Vault", 60, 119),         # the garrison crypt under the Silent Barrow
            },
            "Duskfall Woods": {
                (80, 136): ("Dawnrest", 45, 6),                # back down the road into Dawnrest's north gate
                (80, 4): ("Firstlight Spire", 52, 86),         # inside the Spire's south gate
                (20, 32): ("Saltspine Hollow", 65, 127),        # the naga's hold
                (124, 44): ("The Lightwell Deep", 62, 121),     # under the Lightwell
            },
            "Dawnrest": {
                (45, 73): ("Amberleaf Glade", 75, 7),          # down the road to the Glade
                (45, 2): ("Duskfall Woods", 80, 133),          # on up the road into the woods
            },
            "Firstlight Spire": {
                (52, 90): ("Duskfall Woods", 80, 7),           # out of the gate, onto the Spire road
                (98, 58): ("Durotar", 121, 86),                # the boat to Durotar's north-east pier
            },
            # ===== THE WHITE EXPANSE (claude/white_expanse_brief.md): the Aetherian start zone, 1-6 =====
            "The White Expanse": {
                (94, 49): ("Lumen Reach", 62, 102),             # through the Reach Gate: arrive (62,100) off the gangway
                (112, 52): ("The Wellstone Cistern", 56, 121),   # down the Spillgate into the waterworks
                (22, 124): ("The Shardlight Grotto", 62, 119),   # into the crystal under the Glasswater Terraces
                (98, 168): ("The Shattered Reaches", 100, 7),   # down the Southspan: arrive (100,5) on its end
            },
            "Lumen Reach": {(62, 103): ("The White Expanse", 94, 54)},     # back out of the gate: arrive (94,52)
            "The Wellstone Cistern": {(56, 125): ("The White Expanse", 112, 55)},
            "The Shardlight Grotto": {(62, 123): ("The White Expanse", 22, 127)},
            # ===== THE SHATTERED REACHES (docs/shattered_reaches_brief.md): the route's second map, 6-11 =====
            "The Shattered Reaches": {
                (100, 2): ("The White Expanse", 98, 167),       # back up the Southspan: arrive (98,165)
                (62, 52): ("Anchorhold", 60, 88),               # up the ramp through the Breach: arrive (60,86)
                (122, 110): ("The Severed Vein", 64, 129),       # down into the crack under the Pylon Fields
                (134, 162): ("The Hanging Deep", 90, 7),        # down the Tether's chains onto Veyl: arrive (90,5)
                (116, 178): ("The Gilded Canopy", 108, 7),      # across the Long Bough: arrive (108,5)
                (1, 144): ("The North Shardcut", 75, 7),        # west over the Cutters' Span: arrive (75,5)
            },
            # ===== THE GILDED CANOPY (docs/gilded_canopy_brief.md): the route's third map, 10-16 =====
            "The Gilded Canopy": {
                (108, 2): ("The Shattered Reaches", 116, 177),  # back over the Long Bough: arrive (116,175)
                (98, 58): ("Loftwood", 60, 103),                # up the lift into the Sunmother: arrive (60,101)
                (22, 96): ("The Glimmerpools", 68, 133),         # down into the pool grotto under the Sanctuary
                (60, 150): ("Rootmother's Hollow", 74, 137),     # down among the fastest tree's roots
                (110, 178): ("The Lenswold", 100, 7),           # down the Long Branch: arrive (100,5)
            },
            # ===== THE LENSWOLD (docs/lenswold_brief.md): the route's fourth map, 15-20 =====
            "The Lenswold": {
                (100, 2): ("The Gilded Canopy", 110, 177),      # back up the Long Branch: arrive (110,175)
                (66, 27): ("Lowstair", 126, 45),                # through the gatehouse: arrive (124,45)
                (22, 118): ("The Specimen Vaults", 72, 123),     # down into the old labs under the Specimen Steps
                (58, 188): ("The Undercroft", 74, 141),          # down the stair under the Athenaeum's terrace
                (100, 200): ("The Meridian Athenaeum", 85, 134),  # the Athenaeum's door: arrive (85,134)
                (198, 123): ("The Coffer Ring", 5, 46),         # out along the light bridge off Drift B: arrive (5,46)
                (1, 32): ("The South Shardcut", 152, 146),      # west over the Hoist Bridge: arrive (152,144)
                (130, 218): ("The Crownlands", 100, 7),         # down the Crown Stair: arrive (100,5)
            },
            # ===== THE COFFER RING (docs/coffer_ring_brief.md): the island off the Lenswold, 18-22 =====
            "The Coffer Ring": {
                (1, 46): ("The Lenswold", 193, 122),            # back along the light bridge to Drift B
                (16, 112): ("The Underhang", 72, 127),           # down under the Gnawed Rim
                (48, 160): ("The Bonded Vaults", 18, 117),        # down the loading stair under the Tithe Yards
                (184, 186): ("The Crownlands", 193, 234),       # up the Sunward Causeway: arrive (193,232)
            },
            "The Underhang": {(72, 131): ("The Coffer Ring", 19, 112),
                              (72, 62): ("The Rootdark", 30, 173)},       # down the rope through the Drop: arrive (30,171)
            # ===== THE ROOTDARK (claude/caelora_24_48_brief.md): under Caelora and into it, 25-31 =====
            "The Rootdark": {
                (218, 168): ("The Tilting Fields", 30, 158),    # up the hoist: arrive (30,156) on the Sinking Pasture
                (30, 166): ("The Underhang", 72, 67),           # up the rope into the Drop: arrive on the neck
                (118, 198): ("Lanternhang", 60, 7),             # down the ladder off the Rootmat: arrive (60,5)
                (24, 80): ("The Spore Gallery", 120, 127),        # into the spore beds off the Shelves
                (228, 120): ("The Chain Socket", 66, 133),        # into the old anchor socket off the Chainwood
                (80, 19): ("The Wardens' Deep", 74, 133),        # down the wardens' stair: arrive on it
                (108, 12): ("The Marrow Shaft", 80, 145),       # up the bore from the Crystal Heart
                (1, 40): ("The Stonefallen", 242, 112),          # up the hollow stair into the cold
            },
            # ===== THE STONEFALLEN (claude/caelora_24_48_brief.md): the giants' islands frozen, 31-38 =====
            "The Stonefallen": {
                (247, 112): ("The Rootdark", 5, 40),             # back down the hollow stair
                (160, 112): ("Kindlewatch", 121, 64),            # through the camp's gate: arrive inside the cut
                (150, 18): ("The Sleeping Tomb", 64, 135),        # down into the giants' tomb off the Steps
                (176, 196): ("The Rime Cellars", 66, 6),         # down into the grain cellars under the Rimefields
                (70, 128): ("The Snapped Chain", 6, 58),         # down where the chain tore out
                (40, 26): ("Vorgrun Hall: The Upper Hall", 75, 132),    # through the great doors
                (26, 66): ("Vorgrun Hall: The Frozen Deep", 75, 6),     # down the Breath's mouth under the hall
                (1, 46): ("The Veyrward March", 226, 44),         # west down the road to the March
            },
            "The Sleeping Tomb": {(64, 139): ("The Stonefallen", 150, 22)},
            # Vorgrun Hall (tools/handbuilt_vorgrun_upper.py, tools/handbuilt_vorgrun_deep.py): two wings, two doors
            "Vorgrun Hall: The Upper Hall": {
                (75, 139): ("The Stonefallen", 40, 31),          # back out of the great doors
                (148, 26): ("The Stonefallen", 40, 31),          # the fast exit past Queen Asvra
            },
            "Vorgrun Hall: The Frozen Deep": {
                (75, 1): ("The Stonefallen", 26, 70),            # back up the Breath's throat
                (75, 91): ("The Stonefallen", 26, 70),           # the fast exit from the Binding, past Hrimthal
            },
            "The Rime Cellars": {(66, 1): ("The Stonefallen", 176, 192)},
            "The Snapped Chain": {(1, 58): ("The Stonefallen", 70, 124)},
            "Kindlewatch": {(127, 64): ("The Stonefallen", 160, 117)},   # back out of the gate
            "Lanternhang": {(60, 1): ("The Rootdark", 118, 195)},   # back up the ladder: arrive (118,193)
            "The Spore Gallery": {(120, 131): ("The Rootdark", 28, 82)},
            "The Chain Socket": {(66, 137): ("The Rootdark", 224, 121)},
            "The Wardens' Deep": {(74, 137): ("The Rootdark", 80, 24)},
            # The Marrow Shaft (tools/handbuilt_marrow_shaft.py): the Rootdark's dungeon, a fast exit past the Marrowmaw
            "The Marrow Shaft": {
                (80, 149): ("The Rootdark", 108, 17),            # back down the bore: arrive (108,16)
                (158, 22): ("The Rootdark", 108, 17),            # the fast exit past the Marrowmaw
            },
            "The Bonded Vaults": {(18, 121): ("The Coffer Ring", 50, 157)},
            # ===== THE SHARDCUT (docs/shardcut_brief.md): the crystal quarries, 9-17, cut in half by Low Hoist =====
            "The North Shardcut": {
                (75, 1): ("The Shattered Reaches", 5, 146),     # back over the Cutters' Span: arrive (5,144)
                (75, 198): ("Low Hoist", 35, 7),                # down the haul road into town: arrive (35,5)
                (26, 160): ("The Old Workings", 30, 125),         # into the abandoned mine off the haul road
            },
            "Low Hoist": {
                (35, 1): ("The North Shardcut", 75, 196),       # back up the haul road: arrive (75,194)
                (118, 72): ("The South Shardcut", 5, 42),       # out the east gate: arrive (5,40)
            },
            "The South Shardcut": {
                (1, 40): ("Low Hoist", 114, 74),                # back to town: arrive (114,72)
                (152, 148): ("The Lenswold", 5, 34),            # over the Hoist Bridge: arrive (5,32)
                (186, 96): ("The Seam Heart", 124, 5),          # down along the vein under the Brightvein
                (110, 56): ("The Lapidary", 12, 106),           # down the crews' blast hole under the camp
            },
            "The Old Workings": {(30, 129): ("The North Shardcut", 29, 160)},
            "The Seam Heart": {(124, 0): ("The South Shardcut", 183, 96)},
            # the Founders' Deep (tools/handbuilt_founders_deep.py): the Crownlands' dungeon, a fast exit past the founder
            "The Founders' Deep": {
                (76, 129): ("The Crownlands", 184, 192),
                (76, 0): ("The Crownlands", 184, 192),          # up the apse's stair, past Casimir Ardenne
            },
            # the Lapidary (tools/handbuilt_lapidary.py): the Shardcut's dungeon, a fast exit past Maud Varrow
            "The Lapidary": {
                (12, 111): ("The South Shardcut", 110, 52),
                (149, 56): ("The South Shardcut", 110, 52),     # the fast exit past the Crew-Boss
            },
            # ===== THE CROWNLANDS (docs/crownlands_brief.md): the route's last map, 18-24, on to Aurelion =====
            "The Crownlands": {
                (100, 2): ("The Lenswold", 130, 216),           # back up the Crown Stair: arrive (130,214)
                (194, 114): ("Ardenhall", 5, 52),               # through House Ardenne's gate: arrive (5,50)
                (20, 86): ("The Folly Grottoes", 70, 125),        # down into the grottoes under the Hanging Gardens
                (28, 214): ("The Levy Vaults", 72, 135),         # down the stair under the Valcrest Bastide
                (100, 258): ("Aurelion", 130, 10),               # through the north gate: arrive (130,8)
                (198, 232): ("The Coffer Ring", 180, 185),      # down the Sunward Causeway: arrive (180,183)
                (184, 196): ("The Founders' Deep", 76, 124),    # down the Ascendancy's dig on the middle founder's islet
            },
            "Ardenhall": {(1, 50): ("The Crownlands", 189, 116)},
            "The Folly Grottoes": {(70, 129): ("The Crownlands", 22, 90)},
            "The Levy Vaults": {(72, 139): ("The Crownlands", 30, 210)},
            # The Meridian Athenaeum (tools/handbuilt_meridian_athenaeum.py): two floors, a stair between, a fast exit
            "The Meridian Athenaeum": {
                (85, 139): ("The Lenswold", 100, 198),          # out of the door: arrive (100,197)
                (85, 2): ("The Meridian Athenaeum: The Sealed Wing", 20, 6),   # the stair down: arrive (20,6)
            },
            "The Meridian Athenaeum: The Sealed Wing": {
                (20, 2): ("The Meridian Athenaeum", 85, 6),     # back up the stair: arrive (85,6)
                (158, 111): ("The Lenswold", 100, 198),         # the fast exit past Archmagister Solenne
            },
            "The Specimen Vaults": {(72, 127): ("The Lenswold", 22, 123)},
            "The Undercroft": {(74, 145): ("The Lenswold", 63, 188)},
            "Lowstair": {(127, 45): ("The Lenswold", 72, 28)},  # back out of the gate: arrive (70,28)
            "The Glimmerpools": {(68, 137): ("The Gilded Canopy", 22, 101)},
            "Rootmother's Hollow": {(74, 141): ("The Gilded Canopy", 60, 155)},
            "Loftwood": {(60, 104): ("The Gilded Canopy", 98, 63)},       # back down the lift: arrive (98,61)
            "Anchorhold": {(60, 89): ("The Shattered Reaches", 62, 57)},    # back down the ramp: arrive (62,55)
            "The Severed Vein": {(64, 133): ("The Shattered Reaches", 122, 115)},
            "The Hanging Deep": {
                (90, 3): ("The Shattered Reaches", 134, 161),   # back up the chains: arrive (134,159)
                (128, 146): ("The Shattered Reaches", 126, 152),  # the fast exit past the Underjaw, one way
            },
            "Brinecoil Grotto": {(58, 113): ("Amberleaf Glade", 126, 97)},
            "The Quiet Vault": {(60, 123): ("Amberleaf Glade", 34, 23)},
            "Saltspine Hollow": {(65, 131): ("Duskfall Woods", 20, 35)},
            "The Lightwell Deep": {(62, 125): ("Duskfall Woods", 124, 47)},
            "Hetaera's Grotto": {(80, 133): ("Central Azshara", 186, 58)},
            # ===== FELWOOD (claude/felwood_brief.md): north out of Ashenvale East =====
            "South Felwood": {
                (74, 196): ("Ashenvale East", 40, 4),
                (100, 118): ("Emerald Sanctuary", 3, 44),
                (70, 4): ("North Felwood", 70, 176),
            },
            # The Timbermaw tunnel (94,4) goes in when Winterspring exists.
            "North Felwood": {
                (70, 176): ("South Felwood", 70, 4),
                (19, 106): ("Jaedenar", 80, 183),
                (94, 4): ("Timbermaw Tunnel", 90, 196),            # the tunnel up: arrive (90,194), at its south mouth
            },
            "Jaedenar": {
                (80, 189): ("North Felwood", 19, 106),
            },
            "Emerald Sanctuary": {
                (3, 44): ("South Felwood", 100, 118),
            },
            "Splintertree Post": {
                (45, 66): ("Ashenvale East", 110, 160),
            },
            "Howling Barrows": {
                (47, 76): ("Ashenvale East", 200, 40),
            },
            "Grom's Rest": {
                (120, 205): ("Ashenvale East", 165, 175),
            },
            "Ashenvale West": {
                (215, 100): ("Ashenvale East", 4, 100),
                (30, 20): ("Blackfathom Deeps", 120, 205),
                (110, 82): ("Moonwell Hollow", 42, 66),
                (110, 160): ("Astranaar", 55, 85),
                (15, 30): ("Zoram Strand", 50, 25),
                (68, 196): ("Stonetalon East", 172, 4),       # the Talondeep Path
            },
            # ===== STONETALON (docs/stonetalon_brief.md): south of Ashenvale West, west of Northern Barrens =====
            "Stonetalon East": {
                (4, 118): ("Stonetalon West", 196, 118),         # the Cutline
                (188, 44): ("Windshear Mine", 72, 131),
                (196, 96): ("Northern Barrens", 4, 92),
                (172, 4): ("Ashenvale West", 68, 196),
                (144, 93): ("Sun Rock Retreat", 3, 46),
            },
            "Sun Rock Retreat": {
                (3, 46): ("Stonetalon East", 144, 93),
            },
            # UN'GORO CRATER (docs/ungoro_brief.md, tools/handbuilt_ungoro_*.py)
            "The Lakkari Basin": {
                (186, 14): ("The Abyssal Sands", 46, 153),  # up the Slope: arrive (46,153)
                (96, 12): ("Marshal's Refuge", 56, 86),     # the Refuge's gate: arrive (56,86)
                (3, 92): ("The Terror Run", 193, 92),       # west: arrive (193,92)
                (96, 167): ("Fire Plume Ridge", 104, 7),    # south: arrive (104,7)
                (188, 82): ("The Dripping Seep", 4, 46),
            },
            "Marshal's Refuge": {(56, 90): ("The Lakkari Basin", 96, 17)},   # out the gate: arrive (96,17)
            "The Terror Run": {
                (197, 92): ("The Lakkari Basin", 7, 92),    # east: arrive (7,92)
                (150, 167): ("Fire Plume Ridge", 50, 7),    # south: arrive (50,7)
                (8, 42): ("The Understory", 13, 18),        # the old way down
                (120, 10): ("The Steaming Hollow", 56, 87),
            },
            "Fire Plume Ridge": {
                (104, 3): ("The Lakkari Basin", 96, 163),   # north: arrive (96,163)
                (50, 3): ("The Terror Run", 150, 163),      # north-west: arrive (150,163)
                (100, 90): ("The Plume's Throat", 90, 171), # into the volcano
                (191, 102): ("The Glass Pipes", 4, 42),
                (130, 150): ("The Understory", 150, 126),   # down the hive's hole
                (3, 128): ("The Salt Road", 193, 52),       # west through the pass to Silithus
            },
            # THE CAVERNS OF TIME (docs/caverns_of_time_brief.md, tools/handbuilt_caverns_*.py)
            "The Long Lodge": {
                (75, 126): ("The Abyssal Sands", 26, 143),        # up the Stair
                (16, 18): ("The Unnamed Shore", 12, 148),         # the First Door
                (134, 18): ("The Lantern Provinces", 10, 96),     # the Second Door
                (75, 5): ("The Quiet Azeroth", 104, 169),         # the Third Door
                (118, 42): ("The Three Nights", 24, 111),         # at the back of the Late Camp (tools/handbuilt_three_nights.py, raids.json "doors")
            },
            "The Three Nights": {(24, 119): ("The Long Lodge", 118, 47), (190, 119): ("The Three Nights: No Lamps Lit", 95, 6)},
            "The Three Nights: No Lamps Lit": {(95, 0): ("The Three Nights", 190, 111), (95, 199): ("The Three Nights: The Last of the Ground", 30, 175)},
            "The Three Nights: The Last of the Ground": {(30, 183): ("The Three Nights: No Lamps Lit", 95, 191)},
            "The Unnamed Shore": {(6, 148): ("The Long Lodge", 21, 21), (196, 18): ("The Unfinished Hills", 10, 150), (9, 94): ("First Fire", 115, 54)},
            "The Unfinished Hills": {(4, 150): ("The Unnamed Shore", 191, 19), (150, 176): ("The Stopped Sea", 10, 90), (176, 14): ("The Makers' Yard", 110, 191)},
            "The Lantern Provinces": {(13, 40): ("Lanternwake", 123, 60), (4, 96): ("The Long Lodge", 129, 21), (206, 70): ("The Moon Road", 10, 96)},
            "The Moon Road": {(4, 96): ("The Lantern Provinces", 201, 70), (104, 20): ("The Festival House", 108, 181), (214, 104): ("The Long Burning", 201, 70)},
            "The Quiet Azeroth": {(104, 174): ("The Long Lodge", 75, 10), (158, 6): ("The Grown-Over City", 100, 191)},
            # the ages underneath, and where all three roads meet
            "The Stopped Sea": {(4, 90): ("The Unfinished Hills", 150, 171), (194, 72): ("The Red Court", 198, 96), (176, 146): ("The Hour That Stuck", 86, 163)},
            "The Long Burning": {(142, 10): ("The Ninth Generation", 105, 187), (206, 70): ("The Moon Road", 208, 104), (4, 96): ("The Red Court", 10, 104)},
            "The Grown-Over City": {(44, 146): ("The Last Open Shop", 58, 95), (100, 197): ("The Quiet Azeroth", 158, 11), (34, 184): ("Under the Drag", 15, 122)},
            "Under the Drag": {(86, 134): ("The Old Drag", 100, 181), (10, 126): ("The Grown-Over City", 34, 179), (168, 14): ("The Red Court", 106, 188)},
            "The Red Court": {(4, 104): ("The Long Burning", 10, 95), (106, 194): ("Under the Drag", 166, 20), (204, 96): ("The Stopped Sea", 188, 72)},
            # and a town behind each
            "First Fire": {(120, 54): ("The Unnamed Shore", 14, 94)},
            "Lanternwake": {(128, 60): ("The Lantern Provinces", 18, 40)},
            "The Last Open Shop": {(58, 100): ("The Grown-Over City", 44, 150)},
            # the ages' five dungeons (tools/handbuilt_caverns_deeps.py), heroic only: a door, and a short way out past the last boss
            "The Makers' Yard": {(110, 199): ("The Unfinished Hills", 176, 19), (218, 112): ("The Unfinished Hills", 176, 19)},
            "The Hour That Stuck": {(86, 171): ("The Stopped Sea", 176, 151), (86, 8): ("The Hour That Stuck: Half Past", 86, 11)},
            "The Hour That Stuck: Half Past": {(86, 3): ("The Hour That Stuck", 86, 15), (8, 86): ("The Hour That Stuck: One Minute To", 11, 86)},
            "The Hour That Stuck: One Minute To": {(3, 86): ("The Hour That Stuck: Half Past", 15, 86), (86, 170): ("The Stopped Sea", 176, 151)},
            "The Festival House": {(108, 189): ("The Moon Road", 104, 25), (86, 2): ("The Moon Road", 104, 25)},
            "The Ninth Generation": {(105, 195): ("The Long Burning", 142, 15), (82, 2): ("The Long Burning", 142, 15)},
            "The Old Drag": {(100, 189): ("Under the Drag", 86, 128), (84, 14): ("The Old Drag: The First Camp", 92, 171)},
            "The Old Drag: The First Camp": {(92, 179): ("The Old Drag", 84, 22), (92, 2): ("Under the Drag", 86, 128)},
            # SILITHUS (docs/silithus_brief.md, tools/handbuilt_silithus_*.py)
            "The Salt Road": {
                (197, 52): ("Fire Plume Ridge", 7, 128),    # east: arrive (7,128)
                (92, 14): ("Cenarion Hold", 56, 86),        # the Hold's gate: arrive (56,86)
                (120, 167): ("The Drowned Dunes", 120, 7),  # south: arrive (120,7)
                (3, 96): ("The Hivelands", 193, 96),        # west: arrive (193,96)
            },
            "Cenarion Hold": {(56, 90): ("The Salt Road", 92, 19)},          # out the gate: arrive (92,19)
            "The Drowned Dunes": {
                (120, 3): ("The Salt Road", 120, 163),      # north: arrive (120,163)
                (58, 122): ("Tin Tamat", 98, 163),          # down through the roof
                (3, 84): ("The Hivelands", 142, 163),       # west: arrive (142,163)
            },
            "The Hivelands": {
                (197, 96): ("The Salt Road", 7, 96),        # east: arrive (7,96)
                (142, 167): ("The Drowned Dunes", 7, 84),   # south: arrive (7,84)
                (48, 66): ("The Hive's Throat", 100, 179),  # down into the hive
            },
            "Tin Tamat": {(98, 167): ("The Drowned Dunes", 58, 127)},
            "The Hive's Throat": {(100, 183): ("The Hivelands", 48, 71),
                                  (100, 44): ("The Hive's Throat: The Hundred Mouths", 88, 163)},      # down the hole
            "The Hive's Throat: The Hundred Mouths": {(88, 167): ("The Hive's Throat", 100, 50)},
            "The Understory": {
                (10, 14): ("The Terror Run", 12, 45),
                (154, 130): ("Fire Plume Ridge", 126, 146),
                (152, 16): ("The Hall of Sorting", 104, 163),
            },
            "The Hall of Sorting": {(104, 167): ("The Understory", 149, 20)},
            "The Plume's Throat": {(90, 175): ("Fire Plume Ridge", 100, 95)},
            "The Dripping Seep": {(0, 46): ("The Lakkari Basin", 185, 85)},
            "The Steaming Hollow": {(56, 91): ("The Terror Run", 120, 14)},
            "The Glass Pipes": {(0, 42): ("Fire Plume Ridge", 187, 104)},
            # DESOLACE (claude/desolace_brief.md, tools/handbuilt_desolace_*.py)
            "Desolace North": {
                (197, 120): ("Stonetalon West", 6, 150),    # east up the road to Stonetalon: arrive (6,150)
                (94, 168): ("Desolace Middle", 94, 5),      # south down the road: arrive (94,5)
                (36, 30): ("Hoofrock Hollow", 44, 139),     # down into the Kolkar's den: arrive (44,139)
                (100, 22): ("Thunder Axe Fortress", 85, 156),   # through the fortress gate: arrive (85,156)
            },
            "Desolace Middle": {
                (94, 2): ("Desolace North", 94, 165),       # north up the road: arrive (94,165)
                (20, 96): ("Shadowprey Village", 115, 50),  # west down to the coast: arrive (115,50)
                (106, 177): ("Desolace South", 106, 5),     # south down the road: arrive (106,5)
                (162, 150): ("The Salt Sink", 76, 135),       # down the sinkhole under the Saltglass: arrive (76,135)
                (156, 58): ("The Hollow Below: The Ancient Burial Grounds", 75, 123),   # down under the oldest graves
            },
            "Desolace South": {
                (106, 2): ("Desolace Middle", 106, 174),    # north up the road: arrive (106,174)
                (155, 168): ("The Twin Colossals", 60, 5),  # south into Feralas: arrive (60,5)
                (150, 84): ("The Hollow of Masks", 74, 5),  # down under the Coven's rim: arrive (74,5)
                (36, 34): ("Maraudon", 48, 68),             # through the crystal door: arrive (48,68)
            },
            # Desolace's caves (tools/handbuilt_desolace_caves.py)
            "Hoofrock Hollow": {(44, 143): ("Desolace North", 36, 33)},
            "The Salt Sink": {(76, 139): ("Desolace Middle", 162, 147)},
            "The Hollow of Masks": {(74, 0): ("Desolace South", 150, 87)},
            # The Hollow Below (tools/handbuilt_hollow_below.py): three layers down, heroic only. Each layer's far end is
            # the way down to the next, and the last one's comes back up onto the Bone Fields beside the door.
            "The Hollow Below: The Ancient Burial Grounds": {(75, 129): ("Desolace Middle", 156, 61),
                                                             (75, 0): ("The Hollow Below: The Hidden Depths", 84, 132)},
            "The Hollow Below: The Hidden Depths": {(84, 139): ("The Hollow Below: The Ancient Burial Grounds", 75, 5),
                                                    (80, 0): ("The Hollow Below: The Forgotten Sanctuary", 78, 143)},
            "The Hollow Below: The Forgotten Sanctuary": {(78, 149): ("The Hollow Below: The Hidden Depths", 80, 5),
                                                          (80, 0): ("Desolace Middle", 161, 61)},
            # Maraudon (tools/handbuilt_maraudon.py): the mouth and its three wings, each wing its own run
            "Maraudon": {
                (48, 71): ("Desolace South", 36, 37),       # back out through the crystal door
                (1, 36): ("Maraudon: The Wicked Grotto", 105, 169),
                (95, 36): ("Maraudon: Foulspore Cavern", 105, 169),
                (48, 1): ("Maraudon: Earth Song Falls", 119, 205),
            },
            "Maraudon: The Wicked Grotto": {(105, 173): ("Maraudon", 4, 36)},
            "Maraudon: Foulspore Cavern": {(105, 173): ("Maraudon", 92, 36)},
            "Maraudon: Earth Song Falls": {(119, 209): ("Maraudon", 48, 4)},
            # Thunder Axe Fortress (tools/handbuilt_thunder_axe_fortress.py): the gate, and the fast exit past Kazhrok,
            # one way, out onto the ridge beside the gate
            "Thunder Axe Fortress": {(85, 159): ("Desolace North", 100, 25), (169, 16): ("Desolace North", 108, 26)},
            "Shadowprey Village": {
                (118, 50): ("Desolace Middle", 23, 96),     # out the east gate: arrive (23,96)
                (8, 50): ("Feathermoon Stronghold", 111, 52),   # the boat down the coast: arrive on the pier
            },
            # Stonetalon West: the closed road west opened onto Desolace North (20 Dec 2026)
            "Stonetalon West": {
                (4, 150): ("Desolace North", 194, 120),     # west down the old road: arrive (194,120)
                (196, 118): ("Stonetalon East", 4, 118),
                (150, 40): ("The Ashvent", 74, 131),
                (96, 70): ("The Eldest Sequoia", 50, 118),
            },
            # THE ELDEST SEQUOIA (tools/handbuilt_eldest_sequoia.py): in at the foot of the trunk, up through
            # it, out onto the crown. The crown's far end (56,3) is ONE WAY back down to the foot of the tree:
            # after the Eldest you leave, and there is no tile outside that drops you in at the top.
            "The Eldest Sequoia": {
                (50, 123): ("Stonetalon West", 96, 70),
                (50, 3): ("The Eldest's Crown", 56, 96),
            },
            "The Eldest's Crown": {
                (56, 96): ("The Eldest Sequoia", 50, 3),
                (56, 3): ("Stonetalon West", 100, 72),
            },
            # ===== THE SCARLET MONASTERY (tools/handbuilt_scarlet_monastery.py) =====
            # The gate in Eastern Tirisfal opens on the grounds; the grounds hold the four wings' doors. Each
            # wing is one map with one door, so it needs no fast exit (world/hidden_zones.py, qa_dungeon_fast_exits).
            "Scarlet Monastery Grounds": {
                (32, 50): ("Eastern Tirisfal", 70, 34),          # back out through the gate (lands south of it)
                (12, 34): ("Scarlet Monastery: Graveyard", 64, 105),
                (14, 13): ("Scarlet Monastery: Library", 70, 115),
                (32, 13): ("Scarlet Monastery: Armory", 70, 111),
                (50, 13): ("Scarlet Monastery: Cathedral", 75, 135),
            },
            "Scarlet Monastery: Graveyard": {(64, 111): ("Scarlet Monastery Grounds", 12, 36)},
            "Scarlet Monastery: Library": {(70, 121): ("Scarlet Monastery Grounds", 14, 15)},
            "Scarlet Monastery: Armory": {(70, 117): ("Scarlet Monastery Grounds", 32, 15)},
            "Scarlet Monastery: Cathedral": {(75, 141): ("Scarlet Monastery Grounds", 50, 15)},
            "The Ashvent": {
                (74, 135): ("Stonetalon West", 150, 40),
            },
            "Windshear Mine": {
                (72, 135): ("Stonetalon East", 188, 44),
            },
            "Astranaar": {
                (55, 85): ("Ashenvale West", 110, 160),
            },
            "Zoram Strand": {
                (50, 25): ("Ashenvale West", 15, 30),
                (4, 19): ("Rootwater Isle", 17, 48),                # the boat to the World Tree: arrive (17,46)
            },
            "Moonwell Hollow": {
                (42, 66): ("Ashenvale West", 110, 82),
            },
            "Blackfathom Deeps": {
                (120, 205): ("Ashenvale West", 30, 20),
            },
            # Hand-built Silverpine North (tools/handbuilt_silverpine_north.py): Tirisfal border at the top, the Sepulcher's gate on the
            # sea cliffs (west), the spider cave in the east wall, the trunk road out to Silverpine South at the bottom.
            "Silverpine North": {
                (80, 5): ("Eastern Tirisfal", 16, 134),            # arrive (16,132)
                (32, 98): ("The Sepulcher", 44, 65),               # arrive (44,63), inside the south gate
                (150, 84): ("Widow's Lair", 65, 106),               # arrive (65,104)
                (80, 156): ("Silverpine South", 80, 11),               # arrive (80,9)
            },
            "Widow's Lair": {
                (65, 106): ("Silverpine North", 150, 84),          # cave exit: +3 -> arrive (150,85), south of the mouth
            },
            "Silverpine South": {
                # Hand-built (tools/handbuilt_silverpine_south.py): the road in from North at the top, Shadowfang's portcullis under the
                # SW ridge, the Ambermill waygate in the east, the Decrepit Ferry pier into Lordamere.
                (80, 5): ("Silverpine North", 80, 154),            # arrive (80,152)
                (138, 90): ("Ambermill Tower", 75, 128),
                (48, 144): ("Shadowfang Keep", 100, 172),
                (151, 44): ("Fenris Isle", 80, 129),               # the ferry: arrive (80,127) on the pier
                # The south-east pass out of Lordaeron into Hillsbrad. Silverpine borders Hillsbrad's north-WEST, so
                # this lands in the WESTERN half (Kyle: "Players enter from the west bro").
                (138, 155): ("Western Hillsbrad", 40, 11),         # arrive (40,9), clear of the pass portal
            },

            # ===== HILLSBRAD (2 zones) - the first green country after the blight =====
            "Western Hillsbrad": {
                # Hand-built (tools/handbuilt_hillsbrad_west.py): the Silverpine pass at the top, Southpoint Tower just
                # down the road as the player's hub, and the east road on to Tarren Mill.
                (40, 5): ("Silverpine South", 138, 153),           # arrive (138,151), clear of the pass portal
                (155, 86): ("Eastern Hillsbrad", 8, 88),           # arrive (8,86), clear of the west gate
                (33, 60): ("Azurelode Mine", 55, 86),              # the mine mouth in the western rock
                (94, 128): ("Southshore", 48, 10),                 # the town's gate: arrive (48,8), under its gatehouse
            },
            "Timbermaw Tunnel": {
                # The Timbermaw's tunnel above North Felwood (tools/handbuilt_timbermaw_tunnel.py, 17 Nov 2026).
                (90, 196): ("North Felwood", 94, 9),                # arrive (94,7), at the foot of the tunnel
                (177, 152): ("Timbermaw Hold", 4, 110),             # the East Passage: arrive (4,108), in the Hold
                (12, 34): ("Moonglade", 156, 167),                  # the Moonglade passage: arrive (156,165)
                (146, 8): ("Winterspring West", 20, 174),           # the Winterspring passage: arrive (20,174)
            },
            # ===== WINTERSPRING (docs/winterspring_brief.md, 4 Dec 2026): four zones round Everlook =====
            "Winterspring West": {
                (20, 177): ("Timbermaw Tunnel", 146, 11),           # back down the passage: arrive (146,11)
                (2, 40): ("Moonglade", 187, 40),                    # over the pass: arrive (187,40)
                (197, 92): ("Everlook", 4, 60),                     # Everlook's west gate: arrive (4,60)
                (176, 2): ("Winterspring North", 30, 174),          # the north way: arrive (30,174)
                (176, 177): ("Winterspring South", 30, 5),          # the south way: arrive (30,5)
                (130, 152): ("The Frostfire Grotto", 70, 125),       # down under the springs: arrive (50,85)
            },
            "Everlook": {
                (1, 60): ("Winterspring West", 194, 92),            # out of the west gate: arrive (194,92)
                (158, 60): ("Winterspring East", 5, 92),            # out of the east gate: arrive (5,92)
            },
            "Winterspring East": {
                (2, 92): ("Everlook", 155, 60),                     # Everlook's east gate: arrive (155,60)
                (26, 2): ("Winterspring North", 170, 174),          # the north way: arrive (170,174)
                (26, 177): ("Winterspring South", 170, 5),          # the south way: arrive (170,5)
                (170, 140): ("The Ice Thistle Caves", 72, 133),      # into the yetis' cave: arrive (50,91)
            },
            "Winterspring North": {
                (30, 177): ("Winterspring West", 176, 5),           # down to West's north way: arrive (176,5)
                (170, 177): ("Winterspring East", 26, 5),           # down to East's north way: arrive (26,5)
                (44, 148): ("The Winterfall Deeps", 34, 139),       # the Deeps' west door: arrive (34,139)
                (156, 148): ("The Winterfall Deeps", 146, 139),     # the Deeps' east door: arrive (146,139)
                (45, 30): ("The Long Thaw", 30, 87),                # in the bowl of Frostsaber Rock: Atlas's cave (world/prestige.py)
            },
            # Winterspring's caves (tools/handbuilt_winterspring_caves.py)
            "The Frostfire Grotto": {(70, 129): ("Winterspring West", 130, 155)},
            "The Ice Thistle Caves": {(72, 137): ("Winterspring East", 170, 143)},
            "The Long Thaw": {(30, 91): ("Winterspring North", 45, 33)},
            "The Winterfall Deeps": {
                (34, 143): ("Winterspring North", 44, 151),         # out the west door
                (146, 143): ("Winterspring North", 156, 151),       # out the east door: one cave, two doors
            },
            "Winterspring South": {
                (30, 2): ("Winterspring West", 176, 174),           # up to West's south way: arrive (176,174)
                (170, 2): ("Winterspring East", 26, 174),           # up to East's south way: arrive (26,174)
                (42, 92): ("Mazthoril", 80, 124),                   # the crystal rift: arrive (80,124)
                (124, 158): ("Darkwhisper Gorge", 85, 114),         # the fel cave at the gorge's end: arrive (85,114)
            },
            # Winterspring's dungeons (tools/handbuilt_winterspring_dungeons.py): two floors each, a stair, a fast exit
            "Mazthoril": {
                (80, 129): ("Winterspring South", 42, 95),          # out onto the Slopes
                (150, 10): ("Mazthoril: The Deep Lair", 20, 6),     # the stair down
            },
            "Mazthoril: The Deep Lair": {
                (20, 2): ("Mazthoril", 150, 14),                    # back up the stair
                (147, 92): ("Winterspring South", 42, 95),          # the fast exit past Azurmaw
            },
            "Darkwhisper Gorge": {
                (85, 119): ("Winterspring South", 124, 161),        # out onto the Approach
                (150, 14): ("Darkwhisper Gorge: The Rift", 20, 6),  # the stair down into the rift
            },
            "Darkwhisper Gorge: The Rift": {
                (20, 2): ("Darkwhisper Gorge", 150, 18),            # back up the stair
                (147, 100): ("Winterspring South", 124, 161),       # the fast exit past Lord Ixarath
            },
            # ===== THE WORLD TREE (docs/worldtree_brief.md, 19 Nov 2026): the island, by boat from either continent =====
            "Rootwater Isle": {
                (170, 92): ("Grom'gol", 12, 35),                    # the boat back to Stranglethorn: arrive (12,33)
                (14, 46): ("Zoram Strand", 4, 23),                  # the boat across to Ashenvale: arrive (4,21)
                (114, 46): ("The Lower Boughs", 40, 22),            # up the Root Stair: arrive (40,20) on the ledge
            },
            "The Lower Boughs": {
                (40, 16): ("Rootwater Isle", 114, 51),              # down the Root Stair: arrive (114,49) at its foot
                (62, 16): ("The Knothollow", 72, 5),                # into the trunk: arrive (72,5) inside the knot
                (130, 16): ("The Great Settlement", 24, 20),        # up the Great Lift: arrive (24,18) at the Liftfoot
                (80, 16): ("Mossroof", 50, 66),                     # up the ladders: arrive (50,64) at the Ladderfoot
            },
            "Mossroof": {
                (50, 69): ("The Lower Boughs", 80, 22),             # back down the ladders: arrive (80,20) on the ledge
            },
            "The Great Settlement": {
                (24, 14): ("The Lower Boughs", 130, 22),            # down the Great Lift: arrive (130,20) on the ledge
                (162, 14): ("The Middle Boughs", 20, 130),          # up the High Lift: arrive (20,128) on the terraces
            },
            "The Knothollow": {
                (72, 0): ("The Lower Boughs", 62, 22),              # out of the knot: arrive (62,20) on the ledge
            },
            "The Middle Boughs": {
                (16, 128): ("The Great Settlement", 162, 20),       # down the High Lift: arrive (162,18) at its foot
                (16, 82): ("Shriekhollow", 72, 5),                  # into the hollow: arrive (72,5) inside the split
                (16, 18): ("The Upper Boughs", 76, 91),             # up the Root Stair: arrive (76,89) on the ring
                (44, 42): ("Heartwatch", 46, 66),                   # into the hold: arrive (46,64) at the Watch Gate
            },
            "Heartwatch": {
                (46, 69): ("The Middle Boughs", 44, 48),            # back out of the hold: arrive (44,46) on the platform
            },
            "Shriekhollow": {
                (72, 0): ("The Middle Boughs", 20, 84),             # out of the hollow: arrive (20,82) on the terraces
            },
            "The Upper Boughs": {
                (74, 86): ("The Middle Boughs", 20, 20),            # down the Root Stair: arrive (20,18) on the terraces
                (68, 66): ("The Stormsplit", 52, 6),                # into the lightning split
                (90, 52): ("The Cloudbreak", 32, 118),              # up the Cloud Way: arrive (32,116) on the last branches
                (90, 105): ("Highrest", 48, 8),                     # out over the cloud: arrive (48,6) at the Windgate
            },
            "Highrest": {
                (48, 2): ("The Upper Boughs", 90, 103),             # back to the ring: arrive (90,101) on the platform
            },
            "The Stormsplit": {
                (52, 1): ("The Upper Boughs", 65, 70),              # out of the split: arrive (65,68) on the ring
            },
            "The Cloudbreak": {
                (32, 120): ("The Upper Boughs", 90, 57),            # back down the Cloud Way: arrive (90,55) on the ring
                (32, 13): ("The Sunward Crown", 100, 171),          # through the broken mural: arrive (100,169) at the gate
            },
            "The Sunward Crown": {
                (100, 164): ("The Cloudbreak", 32, 18),             # back down through the mural: arrive (32,16)
                (295, 130): ("Lenswatch", 7, 48),                   # over the gangway: arrive (7,46) on the Landing
                (36, 121): ("Spearhold", 40, 58),                   # into the war camp: arrive (40,56) on the way in
                (178, 63): ("The Underforge of the First House", 75, 6),  # down the crack in the Sunken Seal (world/raid.py)
            },

            # The Underforge of the First House, the Celestial raid (tools/handbuilt_underforge.py): the Breach is the
            # hub, the Watch and the Foundry are its wings, and the Storm Heart opens once both are done (raids.json).
            "The Underforge of the First House": {
                (75, 0): ("The Sunward Crown", 178, 65),                 # back up the seal stair
                (0, 70): ("The Underforge: The Thanes' Watch", 135, 166),  # west, up the Kharad stair
                (149, 70): ("The Underforge: The Foundry", 5, 44),        # east, along the glass road
                (75, 139): ("The Underforge: The Storm Heart", 80, 6),     # south, through the First House's door
            },
            "The Underforge: The Thanes' Watch": {
                (141, 166): ("The Underforge of the First House", 5, 70),
            },
            "The Underforge: The Foundry": {
                (0, 44): ("The Underforge of the First House", 144, 70),
            },
            "The Underforge: The Storm Heart": {
                (80, 0): ("The Underforge of the First House", 75, 135),
                (80, 209): ("The Sunward Crown", 178, 65),                # the fast way out, past the Engine
            },
            "Spearhold": {
                (40, 61): ("The Sunward Crown", 38, 128),           # back out of the camp: arrive (38,126) on the road
            },
            "Lenswatch": {
                (2, 46): ("The Sunward Crown", 289, 132),           # back over the gangway: arrive (289,130) at the dock
                (119, 13): ("The Celestial Expanse", 96, 208),      # the skiff off the Roost: arrive (96,206) on Crashfall
            },
            "The Celestial Expanse": {
                (103, 206): ("Lenswatch", 114, 16),                 # the skiff back: arrive (114,14) on the Roost
                (90, 156): ("The Golem Vault", 70, 5),              # down into the Kharad's vault: arrive (70,5)
                (295, 30): ("The Anchorfields", 10, 76),            # east along the aqueduct arm: arrive (10,74)
                (226, 2): ("Aurelion", 130, 243),                   # up the sky-bridge: arrive (130,241) at the Bridgefoot
                (196, 74): ("Halcyon Rest", 7, 50),                 # through the Rest's gate: arrive (7,48) at the Rest Gate
                (2, 136): ("The Drydock Reach", 220, 96),           # west off the Silent Forge to the Reach's Foundry
            },
            "Halcyon Rest": {
                (2, 48): ("The Celestial Expanse", 196, 79),        # back out of the gate: arrive (196,77) on the island
            },
            "Aurelion": {
                (130, 246): ("The Celestial Expanse", 226, 9),      # down the sky-bridge: arrive (226,7) at its foot
                (230, 87): ("The Ascendant Bastions", 10, 208),     # the free skiff from the Skydocks: arrive (10,206) at the wreck
                (130, 4): ("The Crownlands", 100, 255),             # out of the north gate: arrive (100,253)
                # the airships down to the Horde (Kyle, 29 Nov 2026), landing on the towers' free berths (written 2
                # tiles south of where you land, as the towers' own entries are)
                (237, 60): ("Zeppelin Tower", 9, 34),               # to Orgrimmar's tower, its west berth
                (236, 70): ("Undercity Zeppelin Tower", 55, 34),    # to the Undercity's tower, its east berth
                (1, 176): ("The Tilting Fields", 213, 106),         # out of the West Gate: arrive (213,104) on the Gatefield
                (35, 38): ("The Eighth Ring", 6, 108),              # down the Rest's old hoist line off the stub's tip
                (115, 62): ("The Oubliette", 85, 6),                # the houses' stair down beside the Council Hall
                (114, 113): ("The Spire's Root", 85, 6),            # into the palace's foundations
            },
            # the Spire's Root (tools/handbuilt_spires_root.py): Aurelion's pure-60 dungeon, three floors, a fast exit
            "The Spire's Root": {
                (85, 0): ("Aurelion", 114, 118),           # back up onto the palace isle
                (85, 123): ("The Spire's Root: The Brace Halls", 90, 6),        # down to the brace halls
            },
            "The Spire's Root: The Brace Halls": {
                (90, 0): ("The Spire's Root", 85, 119),    # back up to the Foundation Gate
                (179, 71): ("The Spire's Root: The Anchor Heart", 5, 20),       # down to the anchor
            },
            "The Spire's Root: The Anchor Heart": {
                (0, 20): ("The Spire's Root: The Brace Halls", 175, 73),        # back up to the Aetherian brace
                (169, 95): ("Aurelion", 114, 118),         # the fast exit past the Hierarch
            },
            # the Oubliette (tools/handbuilt_oubliette.py): Aurelion's second dungeon, two floors and a fast exit
            "The Oubliette": {
                (85, 0): ("Aurelion", 115, 65),            # back up the stair to the Council Ring
                (0, 114): ("The Oubliette: The Forgetting", 4, 24),     # down in the Chain Lift
            },
            "The Oubliette: The Forgetting": {
                (0, 22): ("The Oubliette", 4, 116),        # back up in the lift
                (169, 26): ("Aurelion", 115, 65),          # the fast exit past the Lord-Keeper
            },
            # the Eighth Ring (tools/handbuilt_eighth_ring.py): Aurelion's first dungeon, a fast exit past the Anchor
            "The Eighth Ring": {
                (0, 110): ("Aurelion", 35, 41),
                (199, 92): ("Aurelion", 35, 41),           # back up the cable, past the Eighth Anchor
            },
            "The Tilting Fields": {
                (219, 104): ("Aurelion", 6, 178),                   # back over the West Gate's span: arrive (6,176)
                (126, 100): ("Bracewell", 60, 7),                   # through Bracewell's gate: arrive (60,5)
                (30, 160): ("The Rootdark", 214, 174),              # down the Sinking Pasture's hoist: arrive (214,172)
                (150, 30): ("The Seedvault", 64, 111),               # down the hatch
                (196, 176): ("Slip Hollow", 6, 54),                 # into the tear
                (30, 24): ("The Anchor Pit", 70, 6),                # down the works
                (1, 44): ("The Stormbelt", 194, 88),                # west over the span into the storm
            },
            # ===== THE STORMBELT (claude/caelora_24_48_brief.md): a hurricane of islands, 29-33 =====
            "The Stormbelt": {
                (199, 88): ("The Tilting Fields", 5, 44),          # back east out of the storm
                (174, 104): ("Rodhaven", 7, 22),                   # through Rodhaven's gate
                (41, 99): ("Strikeglass Hollow", 66, 6),            # down the bolt's hole into the glass
                (36, 46): ("The Flooded Adit", 6, 14),              # into the drowned mine
                (100, 82): ("The Thunderwell", 3, 112),            # down the Eye into the Ascendancy's well
                (0, 88): ("The Veyrward March", 226, 140),          # west off the outer arm to the March
            },
            # ===== THE VEYRWARD MARCH (claude/caelora_24_48_brief.md): the siege line, 36-41 =====
            "The Veyrward March": {
                (231, 44): ("The Stonefallen", 6, 46),           # back east up the road into the cold
                (231, 140): ("The Stormbelt", 5, 88),            # back east into the storm
                (154, 100): ("Wardenrise", 124, 48),            # in at Wardenrise's east gate
                (124, 100): ("Wardenrise", 5, 48),              # in at the west gate, from the Trenches
                (139, 8): ("The Sallyports", 70, 6),            # down the North Bastion's sally stair
                (139, 188): ("The Bastion Undercroft", 60, 6),  # down under the Fallen Bastion
                (24, 14): ("The Hollow Nest", 64, 135),          # into the foot of the tallest spire
                (196, 0): ("The Drydock Reach", 5, 40),         # north out of the Supply Yards to the shipyards
                (139, 150): ("The Sundered Bastion: The Keep", 80, 6),       # in at the keep's gate
                (131, 178): ("The Sundered Bastion: The Footings", 75, 6),   # down the stair to the footings
            },
            # the Sundered Bastion (tools/handbuilt_sundered_bastion.py): two wings, separate runs, each a fast exit
            "The Sundered Bastion: The Keep": {
                (80, 0): ("The Veyrward March", 139, 155),       # back out of the gate
                (159, 118): ("The Veyrward March", 139, 155),    # the fast exit past the Castellan
            },
            "The Sundered Bastion: The Footings": {
                (75, 0): ("The Veyrward March", 131, 183),       # back up the stair
                (149, 128): ("The Veyrward March", 131, 183),    # the fast exit past the Engineer-Commander
            },
            "The Sallyports": {(70, 1): ("The Veyrward March", 139, 12)},
            "The Bastion Undercroft": {(60, 1): ("The Veyrward March", 139, 183)},
            "The Hollow Nest": {(64, 139): ("The Veyrward March", 24, 18)},
            # Wardenrise (tools/handbuilt_caelora_wardenrise.py): the fortress in the wall, a gate on each side
            "Wardenrise": {
                (129, 48): ("The Veyrward March", 160, 100),     # out of the east gate into the Supply Yards' side
                (0, 48): ("The Veyrward March", 118, 100),       # out of the west gate onto the Trenches' span
            },
            # the Drydock Reach (tools/handbuilt_caelora_drydock_reach.py): the Admiralty's shipyards, 40-47
            "The Drydock Reach": {
                (0, 40): ("The Veyrward March", 196, 5),         # back down the road to the March's Supply Yards
                (225, 96): ("The Celestial Expanse", 5, 136),    # east, off the Foundry, to the Silent Forge
                (66, 100): ("Ribhold", 137, 42),                # up the bow's gangway into Ribhold
                (14, 186): ("The Hollow Bole", 10, 6),           # into the fallen trunk at the Felling's foot
                (110, 4): ("The Ballast Hold", 74, 6),          # up the condemned hull's gangway
                (219, 126): ("The Slag Run", 72, 6),            # down the drain-keepers' stair
                (104, 193): ("The Admiralty Yards: The Slipways", 75, 124),    # under the yard's furnace hall
                (150, 189): ("The Admiralty Yards: The Flagship", 85, 104),    # up into the Rootcutter's cradle
            },
            "Ribhold": {(143, 42): ("The Drydock Reach", 71, 100)},  # down the bow's gangway onto the Long Slips
            "The Hollow Bole": {(10, 1): ("The Drydock Reach", 14, 181)},
            "The Ballast Hold": {(74, 1): ("The Drydock Reach", 110, 9)},
            "The Slag Run": {(72, 1): ("The Drydock Reach", 214, 124)},
            # the Admiralty Yards (tools/handbuilt_admiralty_slipways.py, tools/handbuilt_admiralty_flagship.py):
            # two wings, two doors on the Great Slip, a fast exit out of each past its last boss
            "The Admiralty Yards: The Slipways": {
                (75, 129): ("The Drydock Reach", 104, 188),
                (0, 116): ("The Drydock Reach", 104, 188),       # the fast exit past Commodore Sarth
            },
            "The Admiralty Yards: The Flagship": {
                (85, 109): ("The Drydock Reach", 150, 193),
                (0, 55): ("The Drydock Reach", 150, 193),        # out of the stern windows, past the Rear Admiral
            },
            "Rodhaven": {(2, 22): ("The Stormbelt", 171, 105)},     # back out onto the Breakwater
            "Strikeglass Hollow": {(66, 1): ("The Stormbelt", 41, 102)},
            "The Flooded Adit": {(1, 14): ("The Stormbelt", 36, 49)},
            # The Thunderwell (tools/handbuilt_thunderwell.py): the Stormbelt's dungeon, a fast exit past the Heart
            "The Thunderwell": {
                (0, 112): ("The Stormbelt", 100, 85),            # back up into the Eye
                (149, 40): ("The Stormbelt", 100, 85),           # the fast exit past the Thunderwell's Heart
            },
            "The Seedvault": {
                (64, 115): ("The Tilting Fields", 150, 36),          # up the hatch: arrive (150,34)
            },
            "Slip Hollow": {
                (1, 54): ("The Tilting Fields", 192, 178),          # out of the tear: arrive (192,176)
            },
            "The Anchor Pit": {
                (70, 1): ("The Tilting Fields", 30, 30),            # up out of the works: arrive (30,28)
            },
            "Bracewell": {
                (60, 1): ("The Tilting Fields", 126, 107),          # back out of the gate: arrive (126,105)
            },
            "The Ascendant Bastions": {
                (4, 206): ("Aurelion", 224, 88),                    # the free skiff home: arrive (224,86) on the Skydocks
                (160, 124): ("The Gravity Foundry", 90, 136),       # the citadel's south gate: arrive (90,134)
                (160, 54): ("The Ascendant Spire", 90, 7),          # the citadel's north gate: arrive (90,5)
                (160, 4): ("The Fading Firmament", 122, 253),       # up the Firmament Road: arrive (122,251) at its top
                (40, 209): ("Dawnspear Wreck", 60, 10),             # through the wreck's gate: arrive (60,8) on the Gangway
            },
            "Dawnspear Wreck": {
                (60, 3): ("The Ascendant Bastions", 40, 207),       # back out of the gate: arrive (40,205) on the islet
            },
            "The Fading Firmament": {
                (122, 257): ("The Ascendant Bastions", 160, 10),    # back down the Firmament Road: arrive (160,8)
                (100, 190): ("Lastlight", 60, 90),                  # through Lastlight's gate: arrive (60,88) on the Lamp Walk
                # the two doors stand out on the Firmament itself, not in the 120x96 town, and their way back lands here
                (178, 14): ("The Hearthdeep", 74, 5),               # down into the Threefold Forge's roots: arrive (74,5)
                (244, 50): ("The Hollow Engine", 74, 5),            # in through the dead engine's hatch: arrive (74,5)
            },
            "Lastlight": {
                (60, 93): ("The Fading Firmament", 100, 196),       # back out of the gate: arrive (100,194) at the road's end
            },
            "The Hearthdeep": {
                (74, 0): ("The Fading Firmament", 178, 20),         # back up to the Threefold Forge: arrive (178,18)
                (74, 145): ("The Wellspring", 71, 5),                # down the Deep Stair: arrive (71,5)
            },
            "The Wellspring": {
                (71, 0): ("The Hearthdeep", 74, 141),                # back up the Deep Stair: arrive (74,141)
            },
            "The Hollow Engine": {
                (74, 0): ("The Fading Firmament", 244, 56),         # back out of the hatch: arrive (244,54)
            },
            # The Citadel of Ascent's two dungeons (tools/handbuilt_gravity_foundry.py, handbuilt_ascendant_spire.py):
            # two floors each, a stair between, a fast exit out past the last boss
            "The Gravity Foundry": {
                (90, 138): ("The Ascendant Bastions", 160, 130),    # back out the south gate: arrive (160,128)
                (90, 3): ("The Gravity Foundry: The Keelworks", 90, 8),   # the lift down: arrive (90,6)
            },
            "The Gravity Foundry: The Keelworks": {
                (90, 2): ("The Gravity Foundry", 90, 9),            # back up the lift: arrive (90,7)
                (176, 136): ("The Ascendant Bastions", 160, 130),   # the fast exit past the Warheart
            },
            "The Ascendant Spire": {
                (90, 1): ("The Ascendant Bastions", 160, 50),       # back out the north gate: arrive (160,48)
                (90, 147): ("The Ascendant Spire: The Command Spire", 90, 145),   # the great stair up: arrive (90,143)
            },
            "The Ascendant Spire: The Command Spire": {
                (90, 147): ("The Ascendant Spire", 90, 145),        # back down the great stair: arrive (90,143)
                (90, 2): ("The Ascendant Bastions", 160, 50),       # the fast exit past the Exarch
            },
            "The Anchorfields": {
                (3, 74): ("The Celestial Expanse", 290, 32),        # back west along the arm: arrive (290,30) on the Spillway
                (188, 206): ("The Keel", 74, 5),                    # down into the third anchor's keel: arrive (74,5)
                (168, 88): ("Keelstone", 60, 94),                  # through Keelstone's gate: arrive (60,92) at the Gate Stair
            },
            "Keelstone": {
                (60, 97): ("The Anchorfields", 168, 86),            # back out of the gate: arrive (168,84) on the plaza
            },
            "The Golem Vault": {
                (70, 0): ("The Celestial Expanse", 90, 161),        # back up to the Golem Fields: arrive (90,159)
                (70, 141): ("The Storm-Well", 74, 5),                # down the Deep Stair: arrive (74,5)
            },
            "The Storm-Well": {
                (74, 0): ("The Golem Vault", 70, 137),               # back up the Deep Stair: arrive (70,137)
            },
            "The Keel": {
                (74, 0): ("The Anchorfields", 188, 212),            # back up to the Slipping Anchor: arrive (188,210)
            },
            # ===== FERALAS (docs/feralas_brief.md, 19 Nov 2026): the arrival is always two tiles north of the target =====
            "The High Wilderness": {
                (216, 80): ("The Aspen Wilderness", 6, 154),        # back up the descent: arrive (6,152)
                (160, 86): ("Camp Mojache", 62, 93),                # arrive (62,91), inside the gate
                (4, 110): ("The Forgotten Coast", 193, 112),        # arrive (193,110)
                (176, 142): ("The Zukk'ash Hive", 74, 5),           # arrive (74,5), on the mouth's landing
                (84, 61): ("Dire Maul", 52, 80),                    # through the gate: arrive in the Broken Court
            },
            # DIRE MAUL (tools/handbuilt_dire_maul.py, 21 Dec 2026): the mouth, its three wings and the evening under the
            # city, each its own run. The great stair is a story door (world/zone_gates.PORTAL_NEEDS_QUEST).
            "Dire Maul": {
                (52, 83): ("The High Wilderness", 84, 65),          # back out of the gate
                (103, 44): ("Dire Maul: The Warpwood Quarter", 5, 98),
                (0, 44): ("Dire Maul: The Capital Gardens", 214, 128),
                (30, 0): ("Dire Maul: The Gordok Commons", 100, 171),
                (52, 18): ("Dire Maul: The Evening Before", 98, 163),
            },
            "Dire Maul: The Warpwood Quarter": {(0, 98): ("Dire Maul", 98, 45)},
            "Dire Maul: The Capital Gardens": {(219, 128): ("Dire Maul", 5, 45)},
            "Dire Maul: The Gordok Commons": {(100, 175): ("Dire Maul", 30, 5)},
            "Dire Maul: The Evening Before": {(98, 167): ("Dire Maul", 52, 23)},
            "Camp Mojache": {(62, 95): ("The High Wilderness", 160, 91)},       # arrive (160,89), outside the gate
            "The Forgotten Coast": {
                (196, 110): ("The High Wilderness", 7, 112),        # arrive (7,110)
                (112, 4): ("The Twin Colossals", 112, 215),         # arrive (112,213)
                (62, 118): ("Feathermoon Stronghold", 111, 54),     # the boat: arrive (111,52) on the pier
            },
            "Feathermoon Stronghold": {(116, 52): ("The Forgotten Coast", 65, 120),
                                       (109, 50): ("Shadowprey Village", 12, 50)},  # the Shadowprey boat (20 Dec 2026)   # the boat back: arrive (65,118)
            "The Twin Colossals": {(112, 216): ("The Forgotten Coast", 112, 9),        # arrive (112,7)
                                   (60, 2): ("Desolace South", 155, 165)},       # north up the coast into Desolace
            "The Zukk'ash Hive": {
                (74, 0): ("The High Wilderness", 176, 142),         # up and out (leaving a cave lands a step south)
                (74, 145): ("The Dry Deep", 6, 39),                 # through the tunnel: arrive (6,37) in the Brine Seep
            },
            "Moonglade": {
                # The druids' valley (tools/handbuilt_moonglade.py, 18 Nov 2026): one way in, up from the tunnel.
                (156, 169): ("Timbermaw Tunnel", 12, 38),           # arrive (12,36), at the top of the passage
                (190, 40): ("Winterspring West", 5, 40),            # the pass, open since 4 Dec 2026: arrive (5,40)
                (30, 149): ("The Barrow Dens", 100, 178),           # the three dungeons (23 Dec 2026)
                (100, 19): ("The Empty Glade", 100, 176),           # through the Dreaming Arch
                (100, 93): ("The Drowned Moon", 34, 168),           # down the island's stair
            },
            "The Barrow Dens": {(100, 185): ("Moonglade", 30, 154)},
            "The Empty Glade": {(100, 183): ("Moonglade", 100, 25)},
            "The Drowned Moon": {(34, 175): ("Moonglade", 100, 97),
                                 (186, 150): ("The Drowned Moon: The Full", 92, 176)},       # down again
            "The Drowned Moon: The Full": {(92, 183): ("The Drowned Moon", 186, 143)},
            "Southshore": {
                # Its own map since 17 Nov 2026 (tools/handbuilt_southshore.py); the gate on the trunk road.
                (48, 1): ("Western Hillsbrad", 94, 125),            # arrive (94,123), on the road clear of the gatehouse
            },
            "Azurelode Mine": {
                (55, 86): ("Western Hillsbrad", 33, 63),           # cave exit: +3 -> arrive (33,61), south of the adit
            },
            # ===== ARATHI HIGHLANDS =====
            # Thoradin's Wall was built, dressed and SHUT in Eastern Hillsbrad long before there was
            # anything behind it - Ada Rook stands at the gap and has never seen the far side. This is
            # the far side. Every pair below is registered BOTH ways; portal_qa checks for that.
            "Arathi West": {
                (4, 118): ("Eastern Hillsbrad", 136, 150),   # back through the wall
                (176, 84): ("Arathi Central", 6, 86),
                (44, 34): ("Boulder'gor", 70, 123),           # the ogre hold on the moor
                (36, 140): ("Stromgarde Keep", 84, 144),     # the ruined archway, 31-34
            },
            "Arathi Central": {
                (4, 84): ("Arathi West", 174, 86),
                (186, 92): ("Arathi East", 6, 94),
                (38, 40): ("Boulderfist Hall", 74, 133),
                (170, 114): ("Drywhisker Deeps", 76, 154),   # the kobold mine, 37-40
                # The Hammerfall gate. The town used to BE this patch of moor; now it is
                # a door in it, which is the whole point of giving it its own zone.
                (138, 62): ("Hammerfall", 52, 85),
                (128, 168): ("Wetlands North", 150, 5),      # the Thandol Span, 8 Dec 2026: arrive (150,5)
            },
            "Arathi East": {
                (4, 92): ("Arathi Central", 184, 94),
                (34, 38): ("The Drowned Barrow", 71, 129),
                (150, 60): ("Wrackline Hold", 30, 131),       # sea cave, under Gallowmast
                (160, 132): ("The Tidewrack", 72, 121),       # sea cave, the southern rocks
                # Saltspur became its own zone on 7 Nov; the beachhead is a door now.
                (50, 96): ("Saltspur Landing", 2, 28),
            },
            # Leaving a cave arrives at the destination tile +3, which is why each of these sits three
            # tiles north of the overworld mouth it came out of.
            "Boulder'gor": {(70, 127): ("Arathi West", 44, 31)},
            # ===== THE WETLANDS (claude/wetlands_plan.md, 8 Dec 2026): North 30-33, Menethil, South 33-37 =====
            # Menethil Harbor, Wetlands South and Thelgen Rock go in as each map is built; until then their tiles
            # on this map fail safe, the same as Thoradin's Wall did.
            "Wetlands North": {
                (150, 2): ("Arathi Central", 128, 165),      # back over the Thandol Span: arrive (128,165)
                (2, 112): ("Menethil Harbor", 145, 52),      # Menethil's east gate: arrive (145,52)
                (124, 168): ("Wetlands South", 124, 5),      # the south road into the bayou: arrive (124,5)
                (96, 44): ("Thelgen Rock", 73, 129),          # down under the crag: arrive (73,129)
            },
            "Menethil Harbor": {
                (148, 52): ("Wetlands North", 5, 112),       # out of the east gate: arrive (5,112)
                (112, 108): ("Wetlands South", 5, 30),       # out of the south gate: arrive (5,30)
            },
            "Wetlands South": {
                (124, 2): ("Wetlands North", 124, 165),      # up the north road: arrive (124,165)
                (2, 30): ("Menethil Harbor", 112, 105),      # Menethil's south gate: arrive (112,105)
                (168, 70): ("The Drowned Pens", 5, 66),     # down into the pens: arrive (5,66)
                (196, 150): ("Badlands North", 5, 80),       # east through the Dun Algaz pass: arrive (5,80)
            },
            # the Wetlands' caves (tools/handbuilt_wetlands_caves.py)
            "Thelgen Rock": {(73, 133): ("Wetlands North", 96, 47)},
            "The Drowned Pens": {(0, 66): ("Wetlands South", 168, 73)},
            # ===== THE BADLANDS (claude/badlands_gorge_steppes_brief.md, 8 Dec 2026): North 35-41, Kargath, South =====
            # Kargath, Uldaman and the Dustbelch Grotto go in as each map is built; until then their tiles fail safe.
            "Badlands North": {
                (2, 80): ("Wetlands South", 193, 150),       # back west through the Dun Algaz pass: arrive (193,150)
                (46, 168): ("Kargath", 70, 5),               # down the Kargath road to the north gate: arrive (70,5)
                (176, 24): ("Dustbelch Grotto", 64, 139),    # down into the ogres' warren: arrive (64,139)
                (46, 16): ("Uldaman", 80, 113),              # through the titan doors at the top of the dig: arrive (80,116)
            },
            "Kargath": {
                (70, 2): ("Badlands North", 46, 165),        # out of the north gate: arrive (46,165)
                (138, 72): ("Badlands South", 5, 60),        # out of the east gate: arrive (5,60)
            },
            "Badlands South": {
                (2, 60): ("Kargath", 135, 72),               # back to Kargath's east gate: arrive (135,72)
                (172, 16): ("The Bone Hollow", 5, 66),       # down into the cult's hollow: arrive (5,66)
                (2, 150): ("The Gorge Rim", 195, 124),       # west through the Gorge pass: arrive (195,124)
            },
            # the Badlands' caves (tools/handbuilt_badlands_caves.py)
            "Dustbelch Grotto": {(64, 143): ("Badlands North", 176, 27)},
            "The Bone Hollow": {(0, 66): ("Badlands South", 172, 19)},
            # ===== THE SEARING GORGE (claude/badlands_gorge_steppes_brief.md, 8 Dec 2026): the Rim 44-48, Thorium
            # Point, the Cauldron 48-52. Thorium Point and the Slave Tunnels go in as each map is built; until then
            # their tiles fail safe.
            "The Gorge Rim": {
                (198, 124): ("Badlands South", 5, 150),      # back east through the Gorge pass: arrive (5,150)
                (60, 168): ("Thorium Point", 70, 5),         # down the Thorium road to the north gate: arrive (70,5)
                (172, 18): ("The Slave Tunnels", 20, 131),    # down the mine head into the slave workings: arrive (20,131)
            },
            "Thorium Point": {
                (70, 2): ("The Gorge Rim", 60, 165),         # out of the north gate: arrive (60,165)
                (70, 108): ("The Cauldron", 100, 5),         # down through the Cauldron gate: arrive (100,5)
            },
            "The Cauldron": {
                (100, 2): ("Thorium Point", 70, 105),        # back up to Thorium Point's south gate: arrive (70,105)
                (184, 120): ("The Seam Below", 74, 131),     # down the fissure into the lava tube: arrive (74,131)
                (198, 150): ("The East Steppes", 5, 64),     # east out onto the Steppes road: arrive (5,64)
            },
            # ===== THE BURNING STEPPES (claude/badlands_gorge_steppes_brief.md, 8 Dec 2026): the East Steppes 51-54,
            # Flame Crest, the West Steppes 54-57, the Scorch 58-60. Each way goes in as its map is built; until then
            # its tile fails safe.
            "The East Steppes": {
                (2, 64): ("The Cauldron", 195, 150),         # back west into the Cauldron: arrive (195,150)
                (110, 168): ("Flame Crest", 70, 5),          # up the ridge road to the north gate: arrive (70,5)
                (168, 20): ("The Dreadmaul Den", 74, 123),   # down the ogres' mound
            },
            "Flame Crest": {
                (70, 2): ("The East Steppes", 110, 165),     # out of the north gate: arrive (110,165)
                (70, 108): ("The West Steppes", 150, 5),     # down through the south gate: arrive (150,5)
            },
            "The West Steppes": {
                (150, 2): ("Flame Crest", 70, 105),          # back up to the south gate: arrive (70,105)
                (198, 60): ("The Scorch", 5, 145),           # east under the mountain onto the glass: arrive (5,145)
                (22, 124): ("The Kurgan", 70, 127),          # into the burial mound
                (100, 164): ("The Black Ordu", 95, 134),     # through the black ger into the Tenth Banner's ordu
            },
            # The Black Ordu (tools/handbuilt_black_ordu.py): two floors, a way down, a fast exit (9 Dec 2026)
            "The Black Ordu": {
                (95, 138): ("The West Steppes", 100, 160),   # back out through the black ger
                (118, 4): ("The Black Ordu: The Kiln Below", 20, 6),   # down behind the Khan's great ger
            },
            "The Black Ordu: The Kiln Below": {
                (20, 2): ("The Black Ordu", 118, 8),         # back up the shaft
                (166, 126): ("The West Steppes", 100, 160),  # the fast exit past Ghazrath
            },
            "The Scorch": {
                (2, 145): ("The West Steppes", 195, 60),     # back west off the glass: arrive (195,60)
                (176, 18): ("The Ember Clutch", 22, 127),    # down into the brood's rise
            },
            # the Burning Steppes' caves (tools/handbuilt_burning_steppes_caves.py)
            "The Dreadmaul Den": {(74, 127): ("The East Steppes", 168, 23)},
            "The Kurgan": {(70, 131): ("The West Steppes", 25, 124)},
            "The Ember Clutch": {(22, 131): ("The Scorch", 176, 21)},
            # the Searing Gorge's caves (tools/handbuilt_searing_gorge_caves.py)
            "The Slave Tunnels": {(20, 135): ("The Gorge Rim", 172, 21)},
            "The Seam Below": {(74, 135): ("The Cauldron", 184, 123)},
            # Uldaman (tools/handbuilt_uldaman.py): two floors, a stair, a fast exit
            "Uldaman": {
                (80, 119): ("Badlands North", 46, 19),       # back out through the titan doors
                (150, 8): ("Uldaman: The Hall of Records", 20, 6),   # the stair down to the vault
            },
            "Uldaman: The Hall of Records": {
                (20, 2): ("Uldaman", 146, 9),                # back up the stair
                (147, 100): ("Badlands North", 46, 19),      # the fast exit past Archaedas
            },
            # ===== TEMPEST ISLE =====
            # The boat. Saltspur's berth tile (52,28) shipped UNREGISTERED on 7 Nov precisely
            # until there was somewhere to sail to - an unregistered portal tile fails safe,
            # the same property that let Thoradin's Wall stay shut for weeks.
            # The two passes and the dungeon door are deliberately NOT here yet: the Ashen
            # Reach and Khaz Varun do not exist, and a link to a zone that is not built is
            # how you walk in and never walk out. They fail safe until those land.
            "Tempest Shallows": {
                (74, 66): ("Saltspur Landing", 50, 28),
                # The two passes, round the volcano's west and east flanks. The volcano sits ON
                # the border, so these are the only two ways between the halves of the isle.
                (58, 4): ("The Ashen Reach", 58, 154),
                (176, 4): ("The Ashen Reach", 176, 154),
                (102, 76): ("Khaz Varun, the Black Hollow", 95, 194),
            },

            "The Ashen Reach": {
                (58, 156): ("Tempest Shallows", 58, 6),
                (176, 156): ("Tempest Shallows", 176, 6),
                (176, 98): ("Cinderwharf", 5, 44),       # moved inland 14 Nov: the gate stood in the sea
                (115, 132): ("The Emberdeep", 85, 10),
                (78, 8): ("The Sunless Call", 94, 35),      # the boat at the end of the north jetty (world/raid.py)
            },

            # The Sunless Call, the Tempest raid (tools/handbuilt_sunless_call.py): the boat, the rim, the descent, the
            # naga's floor and his Hush. Each way on opens once that map's boss is down (raids.json "doors").
            "The Sunless Call": {
                (94, 35): ("The Ashen Reach", 78, 11),             # back off the boat onto the jetty
                (18, 35): ("The Sunless Call: The Rim", 96, 145),  # over the bow, onto the landing
            },
            "The Sunless Call: The Rim": {
                (96, 151): ("The Sunless Call", 20, 35),           # back aboard
                (96, 0): ("The Sunless Call: The Descent", 20, 6), # over the Lip, into the vortex
            },
            "The Sunless Call: The Descent": {
                (20, 0): ("The Sunless Call: The Rim", 96, 6),
                (76, 199): ("The Sunless Call: The Floor", 85, 6),     # down out of the bottom of the vortex
            },
            "The Sunless Call: The Floor": {
                (85, 0): ("The Sunless Call: The Descent", 76, 193),
                (85, 175): ("The Sunless Call: The Hush", 76, 6),
            },
            "The Sunless Call: The Hush": {
                (76, 0): ("The Sunless Call: The Floor", 85, 169),
                (76, 171): ("The Ashen Reach", 78, 11),            # the fast way out, past him
            },

            "The Emberdeep": {
                # The door is on the volcano's NORTH face, so the dungeon's own exit is at the
                # TOP of its map and the run descends south from it.
                (85, 6): ("The Ashen Reach", 115, 134),
            },

            "Khaz Varun, the Black Hollow": {(95, 199): ("Tempest Shallows", 102, 78),
            },

            "Cinderwharf": {
                (2, 42): ("The Ashen Reach", 173, 98),
            },

            "Boulderfist Hall": {(74, 137): ("Arathi Central", 38, 37)},
            "The Drowned Barrow": {(71, 133): ("Arathi East", 34, 35)},
            "Wrackline Hold": {(30, 135): ("Arathi East", 150, 57)},
            "The Tidewrack": {(72, 125): ("Arathi East", 160, 129)},
            "Stromgarde Keep": {(84, 144): ("Arathi West", 36, 137)},
            "Drywhisker Deeps": {(76, 154): ("Arathi Central", 170, 111)},

            "Eastern Hillsbrad": {
                # Hand-built (tools/handbuilt_hillsbrad_east.py): Tarren Mill, Durnholde, and the shut Arathi wall.
                (5, 86): ("Western Hillsbrad", 152, 88),           # arrive (152,86), clear of the east gate
                (62, 28): ("Tarren Mill", 34, 82),                 # the town gate off the mill square: arrive (34,80)
                (109, 74): ("Durnholde Keep", 70, 112),            # the keep's fallen archway
                (95, 138): ("Dun Garok", 55, 96),                  # the fort door cut into the southern ridge
                # THORADIN'S WALL, finally open. Shipped shut with the zone and left unregistered
                # until there was something on the far side of it - an unregistered portal tile fails
                # safe, which is why Ada Rook could stand there for weeks without a bug.
                (136, 148): ("Arathi West", 6, 120),
                (116, 7): ("The Frostward Descent", 60, 134),       # arrive (60,132), inside the entry hall
            },
            "Dun Garok": {
                # The fort door faces NORTH - the ridge rock it is cut into starts at y=139 - so the usual
                # "+3, arrive just south of the door" does not work here; south of this door is solid rock.
                (55, 96): ("Eastern Hillsbrad", 95, 138),           # arrive (95,136), on the road side
            },
            "Durnholde Keep": {
                (70, 112): ("Eastern Hillsbrad", 109, 77),         # dungeon exit: +3 -> arrive (109,75)
            },
            "The Frostward Descent": {
                # Out, back up to Hillsbrad: +3 so the player lands one tile south of the fissure.
                (60, 134): ("Eastern Hillsbrad", 116, 10),          # arrive (116,11), clear below the mouth
                (58, 8): ("The Crystalline Underdark", 85, 12),     # out onto the shelf above the cavern floor
            },
            "The Crystalline Underdark": {
                (150, 62): ("The Hollow Geode", 55, 102),          # arrive (55,100), inside the crack
                (85, 12): ("The Frostward Descent", 58, 11),        # arrive just inside the threshold
                (72, 80): ("Kael's Bastion", 48, 84),               # arrive (48,82), inside the gate
                (34, 142): ("The Deep Bloom", 65, 142),           # arrive (65,140), inside the Portico
            },
            "The Deep Bloom": {
                (65, 144): ("The Crystalline Underdark", 34, 146),  # dungeon exit: arrive (34,147), clear of the mouth
            },
            "The Hollow Geode": {
                (55, 104): ("The Crystalline Underdark", 150, 65),  # cave exit: arrive (150,63), below the crack
            },
            "Kael's Bastion": {
                (48, 86): ("The Crystalline Underdark", 72, 84),    # arrive (72,82), on the forecourt
                (82, 69): ("Gallery Zero", 90, 6),                  # down Dig Site Zero's shaft (world/raid.py seals it)
            },
            # Gallery Zero, the Underdark raid (tools/handbuilt_gallery_zero.py): the stair up, and the fast way out
            "Gallery Zero": {
                (90, 0): ("Kael's Bastion", 82, 72),                # back up the shaft: arrive (82,70)
                (136, 222): ("Kael's Bastion", 82, 72),             # the fast way out past the Hinge
            },
            "Hammerfall": {
                # The one hole in the stockade rim - see handbuilt_hammerfall.cliff_field,
                # which cuts the gate column AFTER forcing the map rim to rock so a later
                # edit cannot reopen the back of the town by accident.
                (52, 85): ("Arathi Central", 138, 62),           # arrive (138,64), on the basin road
            },
            "Saltspur Landing": {
                (52, 28): ("Tempest Shallows", 77, 68),
                # The bluff cut - the one hole in the rim, carved after it is forced.
                (2, 28): ("Arathi East", 50, 96),               # arrive (50,98), on the coast road
            },
            "Tarren Mill": {
                # The town's south gate sits on the WEST bank - the race runs x=43..49 at that latitude, so a
                # gate on the map's centre line would have been underwater.
                (34, 84): ("Eastern Hillsbrad", 62, 32),           # arrive (62,30), on the square's flagstones
            },
            "The Sepulcher": {
                (44, 67): ("Silverpine North", 32, 102),           # arrive (32,100), south of the gate
            },
            "Ambermill Tower": {
                (75, 128): ("Silverpine South", 138, 90),          # cave exit: +3 -> arrive (138,91), south of the waygate
            },
            "Shadowfang Keep": {
                # Was pointing back to Silverpine North's portal (100,10)
                # instead of the actual Sepulcher-side entrance you walked
                # in from (100,155) - so leaving the dungeon dumped you
                # clear across the map instead of back at the door.
                (100, 172): ("Silverpine South", 48, 144),         # cave exit: +3 -> arrive (48,145), south of the gate
            },
            "Fenris Isle": {
                (30, 55): ("Shadowpine Altar", 75, 115),
                (80, 129): ("Silverpine South", 149, 46),   # boat return: arrive (149,44) on the pier
                # Bloodmoon Village became its own small map on 17 Nov 2026; this is its gatehouse.
                (58, 104): ("Bloodmoon Village", 23, 35),   # arrive (23,33), on the lane inside the gate
            },
            "Bloodmoon Village": {
                (23, 35): ("Fenris Isle", 58, 104),         # arrive (58,102), just past the gatehouse on the isle
            },
            "Shadowpine Altar": {
                (75, 115): ("Fenris Isle", 30, 55),             # cave exit: +3 -> arrive (30,56), south of the ridge arch
            },

            # ===== TIRISFAL / UNDERCITY =====
            "Deathknell": {
                # Hand-built valley (tools/handbuilt_deathknell.py): NW goldmine cave, NE Scarlet crypt, east pass out.
                (17, 21): ("Night Web's Hollow", 45, 71),
                (83, 19): ("Scarlet Crypt", 47, 76),
                # Per the real Tirisfal Glades map: Deathknell sits SW of
                # the region, Brill sits central/east near Undercity. This
                # zone's "Western Tirisfal" is the one that actually has
                # Brill on it, so Deathknell - being further southwest -
                # should connect through THIS zone, not Eastern Tirisfal.
                (96, 47): ("Western Tirisfal", 64, 106),
            },
            "Night Web's Hollow": {
                (45, 71): ("Deathknell", 17, 21),
            },
            "Scarlet Crypt": {
                (47, 76): ("Deathknell", 83, 19),
            },
            # Hand-built on the real Tirisfal map (tools/handbuilt_{western,eastern}_tirisfal.py, handbuilt_brill.py):
            # Deathknell -> Western -> Brill's west gate; Brill's east gate -> Eastern; a bypass road joins Western and Eastern
            # north of town; Eastern holds the zeppelin landing, the Undercity gate, the Silverpine road and the Scourge Cave.
            "Eastern Tirisfal": {
                (4, 62): ("Western Tirisfal", 112, 62),
                (6, 86): ("Brill", 87, 44),
                (21, 97): ("Undercity Zeppelin Tower", 32, 57),
                (10, 112): ("Undercity", 100, 17),      # arrive (100,15) at the foot of the Long Descent
                (16, 136): ("Silverpine North", 80, 11),             # arrive (80,9)
                (52, 112): ("Scourge Cave", 45, 68),
                # east to the Bulwark's west gate, and through it to the Plaguelands (docs/plaguelands_towns_plan.md)
                (88, 126): ("The Bulwark", 6, 40),
                # the Scarlet Monastery's gate, into its grounds (tools/handbuilt_scarlet_monastery.py)
                (70, 29): ("Scarlet Monastery Grounds", 32, 50),
            },
            # ===== THE PLAGUELANDS (51-60, docs/plaguelands_design.md). The doors north, to the Alterac
            # foothills, to the Undercity sewer and to Scholomance are cut in the ground and go live with
            # their maps (tools/handbuilt_wpl_south.LATER_PORTALS). =====
            # The Plaguelands' towns are their own maps (docs/plaguelands_towns_plan.md, Kyle 16 Nov 2026: "when a town
            # is made it's always a seperate map"). The road from Tirisfal runs through the Bulwark.
            "The Bulwark": {
                (3, 40): ("Eastern Tirisfal", 84, 126),
                (100, 40): ("Western Plaguelands South", 7, 84),
            },
            "The Pale Watch": {(85, 36): ("Western Plaguelands North", 83, 112)},
            "Light's Hope Chapel": {(48, 77): ("Eastern Plaguelands East", 128, 75)},
            "Western Plaguelands South": {
                (3, 84): ("The Bulwark", 97, 40),
                (96, 3): ("Western Plaguelands North", 96, 133),
                (150, 53): ("The Writhing Deep", 66, 119),           # the zone's cave (tools/handbuilt_plaguelands_caves.py)
                (156, 128): ("Scholomance", 78, 122),                # down under Caer Darrow
            },
            "Western Plaguelands North": {
                (96, 137): ("Western Plaguelands South", 96, 7),
                (176, 70): ("Eastern Plaguelands West", 7, 80),     # over the Thondroril
                (146, 28): ("The Weeping Cave", 16, 99),
                (80, 112): ("The Pale Watch", 82, 36),
                (100, 6): ("Hearthglen", 70, 105),                  # the gate at the top of the King's Road
            },
            "Eastern Plaguelands West": {
                (3, 80): ("Western Plaguelands North", 172, 70),
                (167, 80): ("Eastern Plaguelands East", 7, 80),
                (66, 122): ("The Marris Crypt", 62, 119),
                (40, 5): ("Stratholme", 30, 143),                   # the Main Gate: the Scarlet side
                (88, 5): ("Stratholme: Service Entrance", 166, 123),  # the service gate: the Scourge's side
            },
            # ===== THE PLAGUELANDS' DUNGEONS (docs/plaguelands_dungeons_structure.md). Every multi-floor one ends on
            # a ONE-WAY fast exit past its last boss (Kyle: "ensure these end of dungeon portals are ONE WAY"): no
            # tile outside leads back onto it. Stratholme's living side is one floor: you walk back out the gate.
            "Scholomance": {
                (78, 127): ("Western Plaguelands South", 156, 133),  # up onto Caer Darrow
                (130, 9): ("Scholomance: Lower Halls", 78, 10),      # the Laboratory's stair down
            },
            "Scholomance: Lower Halls": {
                (78, 4): ("Scholomance", 130, 14),                  # back up to the Laboratory
                (78, 127): ("Western Plaguelands South", 156, 133),  # past Gandling, one way out
            },
            "Stratholme": {(30, 149): ("Eastern Plaguelands West", 40, 10)},
            "Stratholme: Service Entrance": {
                (166, 129): ("Eastern Plaguelands West", 88, 10),
                (8, 95): ("Stratholme: Slaughter Square", 70, 117),  # the portcullis down
            },
            "Stratholme: Slaughter Square": {
                (70, 123): ("Stratholme: Service Entrance", 13, 88),
                (98, 19): ("Eastern Plaguelands West", 88, 10),      # past the Baron, one way out
            },
            "Hearthglen": {
                (70, 111): ("Western Plaguelands North", 100, 10),
                (112, 12): ("Hearthglen: Mardenholde Keep", 60, 93),  # up to the keep
            },
            "Hearthglen: Mardenholde Keep": {
                (60, 99): ("Hearthglen", 112, 16),
                (108, 10): ("Western Plaguelands North", 100, 10),   # past Hale, one way out
            },
            "Eastern Plaguelands East": {
                (3, 80): ("Eastern Plaguelands West", 163, 80),
                (106, 60): ("The Bone Mines", 78, 155),
                (128, 72): ("Light's Hope Chapel", 48, 74),
            },
            # the Plaguelands' caves: one door each, back out to the mouth (arrive two tiles north of it)
            "The Writhing Deep": {(66, 123): ("Western Plaguelands South", 150, 53)},
            "The Weeping Cave": {(16, 103): ("Western Plaguelands North", 146, 28)},
            "The Marris Crypt": {(62, 123): ("Eastern Plaguelands West", 66, 122)},
            "The Bone Mines": {(78, 159): ("Eastern Plaguelands East", 106, 60)},
            "Scourge Cave": {
                (45, 68): ("Eastern Tirisfal", 52, 116),
            },
            "Western Tirisfal": {
                (60, 106): ("Deathknell", 94, 49),
                (113, 84): ("Brill", 9, 44),
                (116, 62): ("Eastern Tirisfal", 8, 62),
            },
            "Brill": {
                (5, 44): ("Western Tirisfal", 110, 88),
                (91, 44): ("Eastern Tirisfal", 10, 88),
            },
            "Undercity": {
                (100, 11): ("Eastern Tirisfal", 10, 108),     # the Ruins elevator (tools/handbuilt_undercity.py)
                (100, 185): ("Plague Depths", 120, 205),      # the Deeps Gate (arrive (120,203))
            },
            "Plague Depths": {
                (120, 205): ("Undercity", 100, 185),        # back up to the Deeps Gate (arrive (100,183))
            },
        }

        # SECRET DOORS to hidden zones (world/secrets.py, world/hidden_zones.py) come from
        # data/world/secrets.json, both ways: the door in the parent map, and the hidden zone's own
        # way out back to it. Kept out of the table above so nothing here says where they are.
        try:
            from world.secrets import get_secrets
            for (zone, x, y, to, tx, ty) in get_secrets().doors():
                self._links.setdefault(zone, {})[(x, y)] = (to, tx, ty)
                self._links.setdefault(to, {})[(tx, ty)] = (zone, x, y)
        except Exception:
            pass
        # THE MYTHIC WINGS' DOORS (world/mythic.py): shut on every other run (world/zone_gates.door_refusal)
        from world.mythic import links as _wings
        for (zone, x, y, to, tx, ty) in _wings():
            self._links.setdefault(zone, {})[(x, y)] = (to, tx, ty)
        # THE HOMEBREW LEVELLING ZONES (world/homebrew_zones.py), and the holes that lead down to them
        from world.homebrew_zones import links as _homebrew
        for (zone, x, y, to, tx, ty) in _homebrew():
            self._links.setdefault(zone, {})[(x, y)] = (to, tx, ty)
        # FAST EXITS past a hidden level's last boss, ONE WAY: nothing outside leads back in
        # (world/hidden_zones.fast_exits, Kyle: "a fast exit from the dungeon to outside in the open world").
        try:
            from world.hidden_zones import fast_exits
            for (zone, x, y, to, tx, ty) in fast_exits():
                self._links.setdefault(zone, {})[(x, y)] = (to, tx, ty)
        except Exception:
            pass

        # Build fast lookup
        self._lookup = {}
        for zone, portals in self._links.items():
            for (x, y), (dest_zone, dest_x, dest_y) in portals.items():
                self._lookup[(zone, x, y)] = (dest_zone, *self._offset_spawn((dest_x, dest_y)))

        # Out of a hidden place you come back into the secret's own hollow, and it isn't always two tiles tall above its door:
        # four of them put you in the rock (24 Dec 2026). Stand on the hollow's own ground, off the door.
        try:
            from world.secrets import get_secrets
            for s in get_secrets().secrets:
                d = s.get("door")
                ground = {tuple(p) for p in list(s.get("area") or []) + list(s.get("passage") or [])}
                if not d or not ground or (d["x"], d["y"] - 2) in ground:
                    continue
                here = (d["x"], d["y"])
                off = [p for p in ground if max(abs(p[0] - here[0]), abs(p[1] - here[1])) >= 1]
                best = min(off, key=lambda p: (abs(abs(p[0] - here[0]) + abs(p[1] - here[1]) - 2), abs(p[0] - here[0]), p[1]))
                if (d["to"], d["tx"], d["ty"]) in self._lookup:
                    self._lookup[(d["to"], d["tx"], d["ty"])] = (s["zone"], *best)
        except Exception as exc:                            # noqa: BLE001 - a door must open whatever happens here
            print(f"[Portals] hollows: {exc}")

    def _offset_spawn(self, pos):
        """Spawn just north of destination portal so player doesn't re-trigger it."""
        return (pos[0], max(0, pos[1] - 2))

    def get_destination(self, zone_name, x, y):
        """Look up portal destination. Returns (dest_zone, spawn_x, spawn_y) or None."""
        return self._lookup.get((zone_name, x, y))

    def get_portal_positions(self, zone_name):
        """Return all (x, y) portal positions in a zone."""
        positions = []
        for (z, x, y) in self._lookup.keys():
            if z == zone_name:
                positions.append((x, y))
        return positions
