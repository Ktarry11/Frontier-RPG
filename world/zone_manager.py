"""
Zone manager. Manages all zones, tilemaps, and player movement.
"""
import random
from entities.monster import Monster
from world.zone_generator import create_all_zones
from world.creature_manager import CreatureManager
from world.cave_spawns import CaveSpawnManager
from world.portal_manager import PortalManager
from world.vendor_manager import get_vendor_manager
from world.gathering_manager import get_gathering_node_manager
from world.forge_manager import get_forge_manager
from world.sawmill_manager import get_sawmill_manager
from world.chest_manager import get_chest_manager
from ui.sprite_loader import prewarm_chunk_sprites
from world.tile_textures import TILE_SIZE
from world.zone_keys import zone_key as _zk



#: the most recently made ZoneManager (the game makes one)
LIVE = None


_HEROIC_FILE = None


def _heroic_file():
    """data/dungeons/heroic_only_bosses.json: {dungeon: [[x, y, name], ...]}, for the older dungeons, whose maps are
    generated or baked rather than hand-specced (tools/build_old_heroic_bosses.py writes it). A hand-built map lists
    its own in zone.heroic_boss_positions instead."""
    global _HEROIC_FILE
    if _HEROIC_FILE is None:
        import json as _json
        from pathlib import Path as _Path
        try:
            raw = _json.loads((_Path(__file__).resolve().parent.parent / "data/dungeons/heroic_only_bosses.json")
                              .read_text(encoding="utf-8"))
            _HEROIC_FILE = {k: [tuple(e) for e in v] for k, v in raw.items() if not k.startswith("_")}
        except (OSError, ValueError):
            _HEROIC_FILE = {}
    return _HEROIC_FILE


def heroic_boss_positions(zone):
    """A dungeon's boss chambers for this run. Kyle, 17 Dec 2026: "heroics continue mechanisms of regular dungeon but an
    extra boss or two in Dungeons and old bosses have stronger + new mechanics." A map lists its heroic-only bosses in
    zone.heroic_boss_positions, [(x, y, name)], and they join the boss list only when the party walks in on a heroic run
    (world/heroic.active). On a normal run those chambers stay empty."""
    base = list(getattr(zone, "boss_positions", None) or [])
    if not base and getattr(zone, "boss_position", None):
        base = [tuple(zone.boss_position)]          # a single-chamber map keeps its one boss beside the extra
    extra = list(getattr(zone, "heroic_boss_positions", None) or []) or _heroic_file().get(getattr(zone, "name", None), [])
    if not extra:
        return base or None
    try:
        from world.heroic import active
        on = active(getattr(zone, "name", None))
    except Exception:                      # noqa: BLE001
        on = False
    return (base + extra) if on else (base or None)

class ZoneManager:
    """Manages all zones and player movement."""
    
    def __init__(self):
        # the live zone manager, for code that asks "where is the player standing" without being handed one
        # (world/faction_manager.discount: a town's reputation discount)
        global LIVE
        LIVE = self
        self.zones = {}
        self.current_zone = None
        self.player_x = 0
        self.player_y = 0
        self.player_facing = "down"  # last movement direction - "down"/"up"/"left"/"right",
        # used only for sprite selection (see tilemap_renderer.py). Not a gameplay-affecting
        # value, purely which way the player's sprite faces when standing still.

        self.creature_manager = CreatureManager()

        # Fixed cave spawns. Caves do NOT use the random encounter roll -
        # you see the mob, you fight the mob, and nothing respawns until you
        # leave and come back (bestiary design rule).
        self.cave_spawns = CaveSpawnManager(self.creature_manager)
        self.pending_spawn = None  # SpawnPoint the player just walked into
        self.portal_manager = PortalManager()
        self.vendor_manager = get_vendor_manager()  # Phase 6: vendor NPCs
        self.gathering_manager = get_gathering_node_manager()
        self.forge_manager = get_forge_manager()
        self.sawmill_manager = get_sawmill_manager()
        self.chest_manager = get_chest_manager()
        self.dungeon_entry = None   # (zone, x, y) the party walked into the current dungeon by
        # every saved copy of a map can have its layers packed, whichever file it's read from, so say how to open them before any is
        from world import packed_layers
        packed_layers.install()
        self._initialize_zones()
    
    def _initialize_zones(self):
        """Create all zones with tilemaps."""
        # THE READY WORLD (world/ready_world.py): the maps as the passes below leave them, saved, so a launch
        # skips about three seconds of work that gives the same answer every time.
        from world import ready_world as RW
        from world.zone_generator import current_key
        use_ready = RW.genuine()
        ready_key = RW.key(current_key()) if use_ready else None
        ready = RW.load(ready_key)
        if ready is not None:
            all_zones = ready["zones"]
            for zone_name, tilemap in all_zones.items():
                self.zones[zone_name] = {"tilemap": tilemap}
            self.cave_names = {name for name, tm in all_zones.items() if getattr(tm, "is_cave", False)}
            for attr, value in ready["stats"].items():
                setattr(self, attr, value)
        else:
            with RW.recording() as rec:
                all_zones = self._run_passes()
            if use_ready:
                stats = {a: getattr(self, a) for a in ("exit_props_cleared", "zones_with_effects", "exit_frames",
                                                       "props_thinned", "props_cleared_off_npcs",
                                                       "props_cleared_off_props")}
                RW.save(current_key(), {"zones": all_zones, "stats": stats}, rec.opened)
        from world.prop_clearance import save_footprints
        save_footprints()
        self._finish_zones()

    def _run_passes(self):
        """Load the maps and run every pass over them; returns {name: tilemap}."""
        all_zones = create_all_zones()
        
        # No prop over a door, on any map, whichever generator built it - see
        # world/portal_art.clear_exits. The total is kept so the QA can report it.
        from world.portal_art import clear_exits
        self.exit_props_cleared = 0
        for zone_name, tilemap in all_zones.items():
            self.exit_props_cleared += clear_exits(tilemap)
            self.zones[zone_name] = {
                "tilemap": tilemap,
            }

        # Light, shade, fog, drifting particles and passing birds (world/zone_effects.py).
        from world.zone_effects import apply as apply_zone_effects
        self.zones_with_effects = apply_zone_effects(all_zones)

        # Caves declare a parent zone in .region; overworld zones don't point
        # at another map. Used to tag encounters as location_type="cave".
        self.cave_names = {
            name for name, tm in all_zones.items() if getattr(tm, "is_cave", False)
        }
        
        # Carve every tile a recruit could ever stand on, in any zone, from
        # recruits.json - both their wild spawn AND their home town. Zones
        # are generated once at launch but a dismissal can happen at any
        # time, so the home tile has to be walkable up front.
        self._place_recruit_tiles()

        # Same carve-on-load treatment for ambient flavor NPCs (guards,
        # townsfolk, etc from ambient_npcs.json) - previously MISSING
        # entirely, meaning any ambient NPC whose hand-picked coordinate
        # happened to land on terrain-scatter rock/wall/water was
        # silently unreachable forever (get_npc_at_location is a pure
        # coordinate match with no walkability dependency, so this bug
        # would never surface as a crash, only as "I walked there and
        # nothing happened"). Added alongside the Durotar-cluster NPC
        # population expansion since that's ~30 new hand-placed
        # coordinates at once - exactly the scenario that bit vendors
        # before this pattern existed for them.
        self._place_ambient_npc_tiles()

        # Every exit is framed by something that looks like a way out. Hand-placed entrance
        # art is left alone; this fills in the links nobody drew (world/exit_frames.py). Done
        # AFTER the NPC tiles above so a frame can step round somebody standing by the gate.
        from world.exit_frames import frame_exits
        self.exit_frames = frame_exits(all_zones, self.portal_manager, self.cave_names)

        # Maps that were swamped with props lose a share of the repeated filler
        # (world/prop_thinning.py) - before the NPC pass, which removes for its own reason.
        from world.prop_thinning import thin_all
        self.props_thinned = thin_all(self.zones)

        # ...and now that everybody is standing where they will stand, no tree, banner or
        # crate is drawn over any of them. See world/npc_clearance.py.
        from world.npc_clearance import clear_props_over_npcs
        self.props_cleared_off_npcs = sum(
            clear_props_over_npcs(entry["tilemap"]) for entry in self.zones.values())

        # ...and no two props stand on the same ground - the pillar dropped on a tent, the
        # lantern post inside a well. See world/prop_clearance.py.
        from world.prop_clearance import clear_props_through_props
        self.props_cleared_off_props = sum(
            clear_props_through_props(entry["tilemap"]) for entry in self.zones.values())
        return all_zones

    def _finish_zones(self):
        """What runs on every launch, after the maps are ready."""

        # Hidden paths, hidden sellers, one-time caches and the map's lies about them
        # (world/secrets.py). Last, so nothing above moves a cache or a passage after it is laid.
        from world.secrets import get_secrets
        get_secrets().apply_all({name: entry["tilemap"] for name, entry in self.zones.items()})
        self.last_secret_found = None
        # the one-way ways out past a hidden level's last boss (world/hidden_zones.fast_exits)
        from world.hidden_zones import apply_fast_exits
        apply_fast_exits({name: entry["tilemap"] for name, entry in self.zones.items()})
        from world.mythic import install_doors
        install_doors({name: entry["tilemap"] for name, entry in self.zones.items()})
        from world.homebrew_zones import install_doors as homebrew_doors
        homebrew_doors({name: entry["tilemap"] for name, entry in self.zones.items()})
        # and last, every gate, cave and way out gets the look of its own country (world/door_looks.py)
        from world.door_looks import dress
        self.doors_dressed = dress({name: entry["tilemap"] for name, entry in self.zones.items()})

        # Start player in the default start zone (world/start_zones.py). ZoneManager is built once per
        # process, before any character exists, so there is nothing to ask here - the real choice is
        # applied by reset_to_start() when a character is created.
        from world.start_zones import get_start, DEFAULT_START_ID
        _start = get_start(DEFAULT_START_ID)
        self.start_id = _start.start_id
        self.current_zone = self.zones[_start.zone_name]["tilemap"]
        self.player_x = _start.x
        self.player_y = _start.y  # Near the zone's level-1 quest giver
        # Pre-scale every chunk sprite for the starting zone up front -
        # see prewarm_chunk_sprites' docstring for why (fixes "I step
        # once and a chunk just pops into existence", a cold
        # smoothscale happening inside the render loop instead of here).
        prewarm_chunk_sprites(self.current_zone, TILE_SIZE)

        # Roll the initial gathering node layout for the starting zone -
        # transition_to_zone() handles every LATER zone entry, but the
        # very first zone is set directly above rather than via a
        # transition, so it needs its own populate() call here or the
        # player would start in a zone with zero nodes until they left
        # and came back once.
        self.gathering_manager.populate(self.current_zone, self.current_zone.name)
    
    def set_banter_party(self, party):
        """Tell the zone manager which party is travelling, so arrivals can produce banter.

        ZoneManager does not own the party - the state manager does - and reaching across for it would
        couple the world to the UI layer. The overworld sets this each frame; until it does, arrivals
        are silent rather than broken.
        """
        self._banter_party = party
        from world.bond_manager import get_bond_manager
        get_bond_manager().party = party

    def reset_to_start(self, start_id=None):
        """Snap back to the real starting position - Valley of Trials,
        the same spot __init__ sets up. Real bug this fixes: OverworldScreen
        (and this ZoneManager) is constructed ONCE at GameStateManager
        startup and lives for the whole process (see
        core/game_state.py's eager `states` dict), not rebuilt per
        character. So starting a brand NEW character after already
        having played and moved around in the same running session
        silently carried the OLD character's last position into the new
        character's save file the moment CharacterCreationScreen called
        save_game() - "new level 1 character starts exactly where the
        old one left off", reported live. Called from
        CharacterCreationScreen._create_character right before saving, so
        a genuinely new character always saves with a genuinely fresh
        starting position, regardless of where the previous character
        left the world.

        start_id picks WHICH start (world/start_zones.py). Omitted, it keeps the default, so every
        existing caller behaves exactly as it did before start zones existed."""
        from world.start_zones import get_start
        start = get_start(start_id or getattr(self, "start_id", None))
        self.start_id = start.start_id
        self.current_zone = self.zones[start.zone_name]["tilemap"]
        self.player_x = start.x
        self.player_y = start.y
        self.player_facing = "down"
        prewarm_chunk_sprites(self.current_zone, TILE_SIZE)
        # The new zone needs its own node roll for the same reason __init__ does: this is a direct
        # assignment, not a transition, so nothing else will populate it. Without this a character
        # starting in Deathknell saw zero gathering nodes until they left the zone and came back.
        self.gathering_manager.populate(self.current_zone, self.current_zone.name)

    def _place_recruit_tiles(self):
        """
        Mark and carve recruit tiles from the single source of truth.

        Every hand-placed feature that must be reachable gets a carved
        landing first - vendors once shipped standing on tiles that terrain
        scatter had sealed off, and the entire vendor system silently did
        nothing as a result.
        """
        from world.zone_generator import ZoneGenerator
        from world.recruit_manager import get_recruit_manager

        manager = get_recruit_manager()
        lookup = {self._normalize_zone_key(name): data["tilemap"]
                  for name, data in self.zones.items()}

        for zone_name, x, y in manager.all_world_positions():
            tilemap = lookup.get(self._normalize_zone_key(zone_name))
            if tilemap is None:
                print(f"Recruit tile references unknown zone '{zone_name}'; skipped.")
                continue
            if not (0 <= x < tilemap.width and 0 <= y < tilemap.height):
                print(f"Recruit tile ({x},{y}) is outside '{zone_name}'; skipped.")
                continue
            ZoneGenerator._carve_landing(tilemap, x, y, radius=1)
            tilemap.set_tile(x, y, "npc", "interaction")

    def _place_ambient_npc_tiles(self):
        """
        Mark and carve ambient NPC tiles from the single source of truth,
        identical pattern to _place_recruit_tiles above - see
        AmbientNPCManager.all_world_positions' docstring for why this was
        a real gap, not a defensive no-op.
        """
        from world.zone_generator import ZoneGenerator
        from world.ambient_npc_manager import get_ambient_npc_manager

        manager = get_ambient_npc_manager()
        lookup = {self._normalize_zone_key(name): data["tilemap"]
                  for name, data in self.zones.items()}

        for zone_name, x, y in manager.all_world_positions():
            tilemap = lookup.get(self._normalize_zone_key(zone_name))
            if tilemap is None:
                print(f"Ambient NPC tile references unknown zone '{zone_name}'; skipped.")
                continue
            if not (0 <= x < tilemap.width and 0 <= y < tilemap.height):
                print(f"Ambient NPC tile ({x},{y}) is outside '{zone_name}'; skipped.")
                continue
            ZoneGenerator._carve_landing(tilemap, x, y, radius=1)
            tilemap.set_tile(x, y, "npc", "interaction")

    @staticmethod
    def _normalize_zone_key(zone):
        """Match RecruitManager's normalization ("Valley of Trials" -> valley_of_trials)."""
        return _zk(zone)

    def get_current_zone(self):
        """Get current zone tilemap."""
        return self.current_zone
    
    def get_zone_by_name(self, zone_name):
        """Get a zone by name."""
        if zone_name in self.zones:
            return self.zones[zone_name]["tilemap"]
        return None
    
    def move_player(self, dx, dy):
        """Try to move player. Returns True if successful."""
        new_x = self.player_x + dx
        new_y = self.player_y + dy

        # Facing updates on any directional input, even if the move itself
        # gets blocked below (bounds/walkability/collision) - real games
        # let you turn to face a wall without needing to actually step
        # into it, and it costs nothing to set here regardless of outcome.
        if dx > 0:
            self.player_facing = "right"
        elif dx < 0:
            self.player_facing = "left"
        elif dy > 0:
            self.player_facing = "down"
        elif dy < 0:
            self.player_facing = "up"
        
        # Check bounds
        if not (0 <= new_x < self.current_zone.width and 0 <= new_y < self.current_zone.height):
            return False
        
        # Check walkability
        if not self.current_zone.is_walkable(new_x, new_y):
            return False
        
        # Check collision layer
        collision = self.current_zone.get_tile(new_x, new_y, "collision")
        if collision and (new_x, new_y) not in getattr(self.current_zone, "secret_walkable", ()):
            return False
        
        self.player_x = new_x
        self.player_y = new_y

        # A secret's ground, stood on for the first time (world/secrets.py).
        from world.secrets import get_secrets
        found = get_secrets().on_step(self.current_zone, new_x, new_y)
        if found:
            self.last_secret_found = found

        # A cutscene's trigger, stepped on for the first time by this character (world/cutscenes.py).
        from world.cutscenes import get_cutscenes
        cs = get_cutscenes().on_step(self.current_zone.name, new_x, new_y)
        if cs:
            self.pending_cutscene = cs

        # Hearthstone cooldown is counted in overworld steps.
        from world.travel_manager import get_travel_manager
        get_travel_manager().on_step()

        # Position-gated EXPLORE quest objectives (e.g. "reach the
        # hallway", not just "enter the cave") - see
        # QuestManager.record_position_reached. Cheap no-op for the
        # common case (no active quest has a position gate).
        if self.current_zone:
            from world.quest_manager import get_quest_manager
            from world.zone_keys import zone_slug
            get_quest_manager().record_position_reached(
                zone_slug(self.current_zone.name), new_x, new_y)

        return True
    
    def get_player_pos(self):
        """Get player position."""
        return (self.player_x, self.player_y)
    
    def check_interaction(self):
        """Check if player is on an interaction tile."""
        interaction = self.current_zone.get_interaction(self.player_x, self.player_y)
        return interaction
    
    def _tracked(self):
        """(what you're tracking, how many times as often) or None (world/tracking.py)."""
        from world import tracking
        name = tracking.following(self.current_zone.name)
        if not name:
            return None
        from world.market.market import _LIVE
        party = _LIVE.get("party")
        hero = getattr(party, "player", None)
        level = tracking.skill(hero, party) if hero is not None else 0
        return (name, tracking.how_much(level)) if level else None

    def trigger_encounter(self, player_level=1, allow_hunt=True):
        """Trigger a random encounter scaled to player level.
        
        Args:
            player_level: Current player level
        
        Returns:
            Monster object (enemy) or None
        """
        # Caves are their own map, but their encounter table lives under the
        # PARENT zone in encounters.json (Durotar -> caves -> Skull Rock), so
        # the lookup must use the parent name, not the cave's own name.
        location_type, subzone_key = self.get_location_context()
        zone_name = (self.current_zone.region if self.is_in_cave()
                     else self.current_zone.name)
        targets = self.active_kill_targets()
        # A QUEST HUNT first: a creature that walks here only while a quest wants it (world/creature_manager.quest_hunt)
        hunted = self.creature_manager.quest_hunt(zone_name, subzone_key, targets) if targets and allow_hunt else None
        if hunted is not None:
            hunted.location_type = location_type
            return hunted
        enemy = self.creature_manager.get_random_creature(
            zone_name, location_type=location_type, subzone_name=subzone_key, quest_targets=targets,
            beast_lure=getattr(self, "beast_lure_pct", 0), tracked=self._tracked())

        # Fall back to the open-zone table if a subzone has no table entry, so a geographic region
        # without encounter data never yields None - EXCEPT for a subzone flagged safe, where
        # "nothing spawned" is the answer rather than a gap to be filled. Without this exception
        # the flag would do nothing at all: get_encounter_table returns {} and this line
        # immediately rolls the parent zone's table instead.
        if (enemy is None and location_type != "open_zone"
                and not self.creature_manager.is_safe_subzone(zone_name, subzone_key)):
            enemy = self.creature_manager.get_random_creature(
                zone_name, location_type="open_zone")
        return enemy

    #: Per-step chance of a random encounter, by where you are standing.  Subzones are the themed hunting
    #: grounds quests send you to, so they roll much more often than the open zone (2% per step meant
    #: ~170 steps per Marsh Skimmer - quest targets simply never seemed to spawn).
    #: Kyle, 2026-10-31: "turn down encounter rate in caves by about 20%". 0.030 -> 0.024, which is
    #: ~42 steps between ambushes instead of ~33. Only the random-roll caves (Skull Rock, Dustwind
    #: and friends) feel this: a real dungeon has has_fixed_spawns() True and never rolls at all.
    ENCOUNTER_CHANCE = {"open_zone": 0.02, "subzone": 0.05, "cave": 0.024}

    def encounter_chance(self):
        """Per-step random-encounter chance for the player's current tile."""
        location_type, _ = self.get_location_context()
        chance = self.ENCOUNTER_CHANCE.get(location_type, 0.02)
        # Riding shaves the ambush rate (TravelManager.encounter_mult is 1.0 on foot). Caves never see a mounted player.
        from world.travel_manager import get_travel_manager
        return chance * get_travel_manager().encounter_mult()

    def active_kill_targets(self):
        """Names of creatures an active, unfinished quest still needs killed (incl. alternates)."""
        from world.quest_manager import get_quest_manager
        from world.quest import ObjectiveType
        names = set()
        for quest in get_quest_manager().get_active_quests():
            for o in quest.objectives:
                if o.objective_type in (ObjectiveType.KILL, ObjectiveType.KILL_BOSS) and o.progress < o.count:
                    if o.target:
                        names.add(o.target)
                    names.update(getattr(o, "alt_targets", None) or [])
                # WHATEVER CARRIES THE THING YOU WERE SENT FOR counts too. Only KILL quests were
                # weighted up, so "bring me six coral" did nothing for the crab that drops it -
                # which is the quest a playtester called out for its spawn rate (12 Nov).
                elif (o.objective_type in (ObjectiveType.FETCH, ObjectiveType.GATHER)
                        and o.progress < o.count and o.target):
                    names.update(self._carriers_of(o.target))
        return names

    _carriers = None

    def _carriers_of(self, item_id):
        """Creatures whose quest drops include this item (data/creatures/quest_drops.json)."""
        if ZoneManager._carriers is None:
            import json
            from pathlib import Path
            table = {}
            try:
                data = json.loads((Path(__file__).parent.parent / "data/creatures/quest_drops.json").read_text(encoding="utf-8"))
                for creature, drops in data.get("drops", {}).items():
                    for d in drops:
                        table.setdefault(d.get("item_id"), set()).add(creature)
            except (OSError, ValueError):
                pass
            ZoneManager._carriers = table
        return ZoneManager._carriers.get(item_id, ())

    def trigger_encounter_group(self, player_level=1, party_size=1):
        """
        Roll a GROUP of enemies scaled to how many people are in the party.

        A five-person party against a single boar is not a fight, it's an
        execution - so encounter size tracks party size. Caves and subzones
        add an extra body on top of that, which is the difficulty lever that
        makes those tiers actually feel more dangerous rather than just
        higher-level.

        Returns a list of Monsters (never empty unless the zone has no
        encounter data at all).
        """
        location_type, _subzone = self.get_location_context()

        # Roughly one enemy per two party members, so a full party of 5 faces
        # 3 enemies rather than 5 - the party should still have the edge in
        # an open-zone trash pull.
        count = max(1, (party_size + 1) // 2)
        if location_type == "cave":
            count += 1
        elif location_type == "subzone":
            count += 1 if party_size >= 4 else 0

        enemies = []
        hunt_ok = True
        for _ in range(count):
            enemy = self.trigger_encounter(player_level, allow_hunt=hunt_ok)
            if enemy:
                enemies.append(enemy)
                # a quest hunt's named creature comes once a pull (the rest are whatever lives here)
                if self.creature_manager.creatures.get(enemy.name, {}).get("quest_only"):
                    hunt_ok = False
        return enemies

    def get_location_context(self):
        """Return (location_type, subzone_key) for the player's current tile.

        This is the missing link that makes the subzone/cave XP multipliers
        real. They were built, tested and correct, but trigger_encounter()
        hardcoded location_type="open_zone" because nothing could tell what
        region the player was standing in - so cave and subzone bonuses have
        never fired in actual play.
        """
        if not self.current_zone:
            return ("open_zone", None)

        # A cave is its own map. generate_cave() registers one subzone
        # covering the whole map, keyed to the cave's encounter table.
        if self.is_in_cave():
            return ("cave", self.current_zone.name)

        sz = self.current_zone.get_subzone_at(self.player_x, self.player_y)
        if sz:
            return ("subzone", sz["table_key"])
        return ("open_zone", None)

    def is_underwater(self):
        """True on a sea map (world/underwater_effects.apply marks them): only sea mounts work here."""
        return bool(getattr(self.current_zone, "underwater", None))

    def is_in_cave(self):
        """True if the current map is a cave rather than an overworld zone."""
        return self.current_zone.name in self.cave_names

    def has_fixed_spawns(self):
        """True if the current cave should use fixed spawn points (a real
        dungeon/mini-dungeon) rather than random per-tile encounter rolls
        (a cave-like pocket - Skull Rock, Dustwind Cave, etc). Only
        meaningful when is_in_cave() is True; overworld zones always roll
        random regardless of this.
        """
        return self.is_in_cave() and getattr(self.current_zone, "fixed_spawns", True)

    def get_location_name(self):
        """Human-readable current location, for the map screen and HUD."""
        if not self.current_zone:
            return ""
        if self.is_in_cave():
            return self.current_zone.name
        sz = self.current_zone.get_subzone_at(self.player_x, self.player_y)
        return sz["name"] if sz else self.current_zone.name
    
    #: Asher never leaves this cave. See _enforce_asher_leash.
    ASHER_ZONE = "Burning Blade Coven"

    def _enforce_asher_leash(self, leaving, new_zone):
        """Asher waits in the Coven. He does not come out, and he is there when you go back.

        Kyle, 2026-10-31: "to prevent cheesing, don't let asher leave the demon cave. When you
        leave the cave with him, he needs some kind of line to indicate that he will wait behind
        until the filth is purged."

        The cheese is real: Asher is a hand-authored level-5 Paladin with a fixed kit the player
        cannot alter or outgrow, picked up in a level 3-5 cave. Walking him out into the open
        world is a free second character carrying a dungeon's worth of power through content
        built for one.

        This uses the EXISTING dismiss/restore machinery rather than a new "benched" concept.
        dismiss() snapshots the whole Character - gear, level, everything the player did with
        him - and build_or_restore() rebuilds from that snapshot, so a leashed Asher comes back
        exactly as he left rather than being regenerated. The leash flag only records that it was
        the cave that sent him away and not the player clicking Dismiss, because those two have
        to behave differently: the player cannot dismiss him at all (see party_screen.py), so
        without the flag a re-entry could not tell "waiting for you inside" from "never recruited".
        """
        try:
            from world.recruit_manager import get_recruit_manager
            from world.banter_manager import get_banter_manager
        except Exception:
            return
        party = getattr(self, "_banter_party", None)
        if party is None:
            return
        rm = get_recruit_manager()
        left_name = getattr(leaving, "name", None)
        here = getattr(new_zone, "name", None)

        if left_name == self.ASHER_ZONE and here != self.ASHER_ZONE:
            asher = next((m for m in party.members
                          if getattr(m, "recruit_id", None) == "asher"), None)
            if asher is not None:
                rm.dismiss(asher)
                party.remove_member(asher)
                self._asher_leashed = True
                get_banter_manager().say(
                    "asher", asher.name,
                    "\"I'll hold here, brother. That filth don't get to wander out "
                    "behind us while we're off somewhere else.\" He settles in facing "
                    "the dark. \"Come back when you're ready. I'll be right here.\"",
                    hold=7.5)
            return

        if here == self.ASHER_ZONE and getattr(self, "_asher_leashed", False):
            if any(getattr(m, "recruit_id", None) == "asher" for m in party.members):
                self._asher_leashed = False
                return
            recruit = rm.recruits.get("asher")
            if recruit is None:
                return
            char = rm.build_or_restore(recruit, getattr(party.player, "level", None))
            if char is not None and party.add_member(char):
                rm.mark_recruited("asher")
                self._asher_leashed = False
                get_banter_manager().say(
                    "asher", char.name,
                    "\"Knew you'd be back.\" Asher is already on his feet. "
                    "\"Let's finish it.\"",
                    hold=6.0)

    def transition_to_zone(self, zone_name, spawn_x=None, spawn_y=None, via_portal=True):
        """
        Move player to a new zone. If spawn_x/spawn_y are given, the player
        lands there; otherwise falls back to zone center (used only when no
        portal data specifies an exact arrival point).

        via_portal=False for a TELEPORT - a hearthstone or a flight path. The cave-mouth nudge
        below is about walking out of an opening that faces south; somebody vanishing out of a
        dungeon and reappearing at an innkeeper is not walking out of anything, and nudging them
        a tile puts them a tile off the bind they set. It only mattered once the hearth became
        usable inside caves (Kyle, 2026-10-31) - before that, leaving a cave was always a walk.
        """
        leaving = self.current_zone          # the zone being left, for the banter hook below
        try:                                 # anywhere but a friend's town and its buildings ends the visit there
            from world.town.visit import leave_if_away
            leave_if_away(self, zone_name)
        except Exception as exc:             # noqa: BLE001
            print(f"WARNING: town visit hook failed: {exc}")
        try:                                 # the walk out of a dungeon finder's run goes back to where you asked (world/dungeon_finder.py)
            from world.dungeon_finder import way_out
            back = way_out(getattr(leaving, "name", None), zone_name, via_portal)
            if back:
                (zone_name, spawn_x, spawn_y), via_portal = back, False
        except Exception as exc:             # noqa: BLE001
            print(f"WARNING: dungeon finder hook failed: {exc}")
        new_zone = self.get_zone_by_name(zone_name)
        if new_zone:
            try:                             # leaving the Unmapped any way but its gate ends the run
                from world.unmapped.run import on_zone_change as _um_zone
                _um_zone(getattr(leaving, "name", None), zone_name)
            except Exception as exc:         # noqa: BLE001
                print(f"WARNING: unmapped zone hook failed: {exc}")
            try:                             # a speed run starts at a dungeon's or raid's way in (world/speedruns.py)
                from world import speedruns as _speed
                _speed.on_zone(zone_name, getattr(leaving, "name", None))
            except Exception as exc:         # noqa: BLE001
                print(f"WARNING: speed run hook failed: {exc}")
            # Cave exits register their arrival point as the exact overworld
            # entrance tile (portal_manager.py's coordinate for "walk out of
            # the cave" and "walk into the cave" is the same tile, since it's
            # the cave-mouth mouth_offset spot - see zone_generator.py). The
            # mouth landmark's footprint extends NORTH from that tile (the
            # opening faces south, per mouth_offset=(1,2)), so landing
            # exactly on it puts the player pressed up against the cave
            # structure instead of a step clear of it. Nudge one tile south
            # only when leaving a cave into the overworld - entering a cave
            # should still land on its own authored entrance chamber
            # unchanged, and non-cave portals (boats, town gates) aren't
            # cave mouths and shouldn't be shifted.
            leaving_cave = (via_portal
                             and self.current_zone is not None
                             and getattr(self.current_zone, "is_cave", False)
                             and not getattr(new_zone, "is_cave", False)
                             and spawn_x is not None and spawn_y is not None)

            self.current_zone = new_zone
            from world.travel_manager import get_travel_manager
            if new_zone.name in self.cave_names:
                get_travel_manager().force_dismount()   # no riding in caves/dungeons
            # the surface is a hard line: ground mounts don't swim, sea mounts don't walk (Kyle, 10 Dec 2026)
            get_travel_manager().entered_map(self.is_underwater())
            # Same prewarm as __init__/reset_to_start - see that call's
            # comment. This is the path that actually matters most in
            # practice (every portal/cave transition during real play),
            # not just the one-time game start.
            prewarm_chunk_sprites(self.current_zone, TILE_SIZE)
            target_x = spawn_x if spawn_x is not None else new_zone.width // 2
            target_y = spawn_y if spawn_y is not None else new_zone.height // 2

            if leaving_cave:
                # portal_manager offsets the spawn 2 tiles NORTH of the
                # portal tile (the right call when entering a cave), which
                # on the overworld side is up inside the cave-mouth
                # landmark - the walkability net below then snapped the
                # player ONTO the portal tile itself. Land one tile
                # SOUTH of the portal tile instead (spawn_y + 3), clear of
                # the mouth and of the trigger.
                target_y += 3

            # Safety net: portal_manager.py's coordinates are static data
            # authored against a generator's output at some point in time.
            # Every time a zone/cave generator changes shape (a resize, a
            # re-carved entrance, ...), any registry entry pointing at it
            # can go stale and land the player on solid rock or off in an
            # unrelated pocket of the map - exactly what was happening in
            # several caves after their resize pass. Rather than trusting
            # the static coordinate blindly, verify it's actually walkable
            # and, if not, search outward for the nearest walkable tile
            # instead of teleporting the player into a wall.
            if not new_zone.is_walkable(target_x, target_y):
                found = self._find_nearest_walkable(new_zone, target_x, target_y)
                if found:
                    target_x, target_y = found

            self.player_x = target_x
            self.player_y = target_y

            # WHERE A WIPE SENDS YOU BACK TO. Walking in from the open world marks the start of
            # the dungeon; going deeper (deck to hold, Cistern to Mother Vein) keeps the mark on
            # the first door, because "the start of the dungeon" is where you came in, not the
            # top of whichever level you died on. See respawn_point().
            came_from_cave = leaving is not None and getattr(leaving, "name", None) in self.cave_names
            if new_zone.name in self.cave_names:
                if not came_from_cave or getattr(self, "dungeon_entry", None) is None:
                    self.dungeon_entry = (new_zone.name, target_x, target_y)
            else:
                self.dungeon_entry = None

            # Advance any active EXPLORE quest objective targeting this
            # zone. zone_slug, NOT zone_key: the quest system keys explore
            # objectives on the unstripped slug, so ten Underdark
            # objectives really are authored `the_crystalline_underdark`
            # and friends. This comment used to claim the raw chain here
            # was the "same slug normalization every other zone-keyed
            # lookup uses (VendorManager._zone_key, ...)" - it is not, and
            # world/zone_keys.py now spells out where the two part ways.
            # Fires on every successful transition, including re-entering
            # a zone already explored - record_zone_entered is itself
            # idempotent (is_complete() guards it), so this is safe to
            # call unconditionally rather than needing a "have I already
            # told the quest system about this zone" check here too.
            from world.quest_manager import get_quest_manager
            from world.zone_keys import zone_slug
            get_quest_manager().record_zone_entered(zone_slug(new_zone.name))
            # the world maps lift their fog off a zone once you've stood in it (ui/screens/map_screen, world mode)
            try:
                from world.travel_manager import get_travel_manager
                tm_ = get_travel_manager()
                if not hasattr(tm_, "visited_zones"):
                    tm_.visited_zones = set()
                tm_.visited_zones.add(new_zone.name)
            except Exception:
                pass

            # A HEROIC RUN ends when the party walks out of the dungeons (world/heroic.py)
            try:
                from world.heroic import on_zone_change
                on_zone_change(getattr(leaving, "name", None), new_zone.name)
            except Exception:
                pass
            # ...and a TIMEWALKING run puts everybody back at the same door (world/timewalking.py)
            try:
                from world.timewalking import on_zone_change as _tw_zone_change
                _tw_zone_change(getattr(leaving, "name", None), new_zone.name)
            except Exception as _e:                     # noqa: BLE001
                print(f"WARNING: timewalking zone change failed: {_e}")
            # THE DUNGEON ATLAS: a hidden dungeon appears in the Atlas once the account has been inside it
            try:
                from world.atlas import on_zone_entered
                on_zone_entered(new_zone.name)
            except Exception:
                pass

            # BANTER. A town gets the town trigger and everywhere else gets the zone one; leaving a
            # dungeon whose boss is down is its own beat. The manager decides whether anybody actually
            # speaks - it is on a cooldown and most of these calls do nothing, which is the point.
            # The party lives on the state manager, not here, so the caller hands it in via
            # set_banter_party(). No party, no banter, and no exception - a blanket try/except round
            # this would have hidden a NameError in this very block for as long as the feature
            # existed, which is exactly what it did on the first attempt.
            party = getattr(self, "_banter_party", None)
            if party is not None:
                from world.banter_manager import get_banter_manager
                from world.zone_classification import is_dungeon
                banter = get_banter_manager()
                left_cleared = (is_dungeon(getattr(leaving, "name", ""))
                                and getattr(leaving, "boss_defeated", False))
                if left_cleared:
                    banter.fire("dungeon_clear", party, zone=new_zone.name)
                elif getattr(new_zone, "is_town", False):
                    banter.fire("town_arrive", party, zone=new_zone.name)
                else:
                    banter.fire("zone_arrive", party, zone=new_zone.name)

            # FRIENDSHIP: a dungeon left with its boss down is an outing, a town is a safe point,
            # and a zone well above someone's level wears on them (world/bond_manager.py).
            if party is not None:
                from world.bond_manager import get_bond_manager
                get_bond_manager().on_zone(new_zone, party, left_cleared_dungeon=left_cleared)
                # LETTERS: a town with a mailbox becomes a meeting place, and anyone waiting here joins
                # (world/recruit_mail.py)
                from world import recruit_mail
                recruit_mail.note_town(get_bond_manager(), new_zone)
                recruit_mail.meet(party, new_zone)

            self._enforce_asher_leash(leaving, new_zone)
            try:                             # out of the dungeons: the finder's run is over, and everybody it found goes home
                from world.dungeon_finder import on_zone_change as _finder_zone
                _finder_zone(new_zone.name, party)
            except Exception as exc:         # noqa: BLE001
                print(f"WARNING: dungeon finder hook failed: {exc}")

            # Entering a cave lays out a fresh set of fixed spawns; leaving
            # clears them. Because populate() wipes the previous layout, this
            # single call is what implements "no respawns until you exit and
            # re-enter" - the layout only ever regenerates on entry.
            # place_trash follows the zone's own fixed_spawns flag: real
            # dungeons get full fixed trash (place_trash=True), cave-like
            # pockets get ONLY their boss chamber(s) placed here and rely
            # on the random per-tile roll (trigger_encounter_group) for
            # trash instead - see has_fixed_spawns()/OverworldScreen.
            # Opened chests here get their chance to have come back (world/chest_manager.py).
            self.chest_manager.on_enter_zone(new_zone, is_dungeon=self.is_in_cave())

            if self.is_in_cave():
                self.cave_spawns.populate(
                    new_zone,
                    new_zone.region,
                    boss_position=getattr(new_zone, "boss_position", None),
                    boss_positions=heroic_boss_positions(new_zone),
                    place_trash=self.has_fixed_spawns(),
                )
                try:                        # what's dead stays dead until you're outside (world/dungeon_memory.py)
                    from world.dungeon_memory import on_enter as _run_enter
                    _run_enter(self)
                except Exception as exc:    # noqa: BLE001
                    print(f"WARNING: dungeon memory: {exc}")
                # A RAID keeps the week's kills (world/raid.py): what's dead stays dead until the reset
                try:
                    from world.raid import on_enter as _raid_enter
                    _raid_enter(self)
                except Exception as exc:    # noqa: BLE001
                    print(f"WARNING: raid save not applied: {exc}")
            else:
                self.cave_spawns.clear()
                self.run_memory = None

            # Gathering nodes: always call populate(), overworld or cave -
            # populate() itself now decides what a zone gets (real ore
            # table for overworld zones, a synthesized ore-only table for
            # mining caves via CAVE_TO_PARENT_ZONE, a hard no-op for any
            # real Dungeon or any zone with no pool entry at all - see
            # GatheringNodeManager.populate()'s is_dungeon() guard and
            # world/zone_classification.py for the confirmed Dungeon
            # list). Kyle, 2026-09-12: "caves (and keeps) are fine, just
            # not dungeons" - so the old blanket "clear in every cave"
            # branch this replaced was actually wrong once ore-in-caves
            # became a real ask, not just an oversimplification that
            # happened to work before dungeons and mining caves needed
            # different treatment. populate() unconditionally wipes and
            # re-rolls first regardless of outcome, which is itself the
            # "reroll a % of nodes every time you leave and come back"
            # behavior Kyle asked for originally.
            self.gathering_manager.populate(new_zone, new_zone.name)

            # CO-OP: a shared dungeon run keeps one layout for everyone in it (coop/dungeon.py)
            try:
                from coop.dungeon import get_runs
                get_runs().on_zone(self)
            except Exception as exc:    # noqa: BLE001
                print(f"co-op run: {exc}")

            self.pending_spawn = None
            return True
        return False

    # ------------------------------------------------------------------
    # Where the party wakes after a wipe
    # ------------------------------------------------------------------

    def respawn_point(self):
        """(zone_name, x, y, plain-words label) for where a wiped party is put back.

        Kyle, 12 Nov 2026: "they go back to either the start of the dungeon, start of the
        cave, or if theyre in open world then they go back to the nearest town entrance."

          * In a cave or dungeon: the tile the party first walked in on (dungeon_entry). A save
            loaded mid-dungeon has no such mark, so it falls back to any door into this map.
          * In the open world: the nearest town entrance. A town is either its own map reached
            by a gate on this one (you wake just inside the gate) or a settlement inside this
            map (you wake at its nearest edge). No town on this map: the closest one by road.

        Kyle, 16 Nov 2026: "dying in VoT flings me to cross roads." A starting zone's camp is a
        town for this (world/start_zones.py: where a new character first stands), and the walk
        outward stops at the first map with ANY settlement on it, not only a walled town, so a
        wipe in West EPL wakes you at the next map's camp instead of in Brill.
        """
        zone = self.current_zone
        name = zone.name
        px, py = self.player_x, self.player_y

        # A CO-OP GROUP FIGHT LOST IN THE WORLD: where the fight's host wakes, so the group wakes together
        # (coop/fight.py; Kyle's answer #14). Used once, and only for a map this world has.
        wake = self.__dict__.pop("coop_wake", None)
        if wake and not self.is_in_cave():
            try:
                wz, wx, wy, label = wake[0], int(wake[1]), int(wake[2]), str(wake[3])
                if wz in self.zones:
                    return (wz, wx, wy, label)
            except (TypeError, ValueError, IndexError):
                pass

        from world.unmapped import UNMAPPED_ZONE
        if name == UNMAPPED_ZONE:
            from world.unmapped.run import respawn as _unmapped_respawn
            return _unmapped_respawn()      # a party that falls in the Unmapped wakes in its own town

        if name in self.cave_names:
            entry = getattr(self, "dungeon_entry", None)
            if entry is None or entry[0] not in self.zones:
                entry = self._any_door_into(name) or (name, px, py)
            return (entry[0], entry[1], entry[2], f"the entrance of {entry[0]}")

        if getattr(zone, "is_town", False):
            door = self._any_door_into(name, near=(px, py))
            if door:
                return (name, door[1], door[2], f"the gates of {name}")
            return (name, px, py, name)

        # A STARTING ZONE WAKES YOU IN ITS OWN CAMP (qa_revival): dying in a far corner of Amberleaf Glade put you
        # through the nearer gate into Dawnrest, and the White Expanse's into Lumen Reach, a map away from home
        here = self._settlement_on(name, px, py)
        from world.start_zones import START_ZONES
        home = next((st for st in START_ZONES if st.zone_name == name), None)
        if home is not None:
            return (name, home.x, home.y, home.camp or f"the camp in {home.label}")

        best = None   # (distance, zone, x, y, label)
        for (x, y) in self.portal_manager.get_portal_positions(name):
            dest = self.portal_manager.get_destination(name, x, y)
            if not dest or dest[0] not in self.zones:
                continue
            # a boat is not a gate: the Dawnhaven boat off Echo Isles woke a troll a sea away in Firstlight Spire
            if self._is_crossing(name, x, y):
                continue
            if self._is_town_map(dest[0]):
                d = abs(x - px) + abs(y - py) + self._wake_level_penalty(name, dest[0])
                if best is None or d < best[0]:
                    best = (d, dest[0], dest[1], dest[2], f"the gates of {dest[0]}")
        if here and (best is None or here[0] < best[0]):
            best = here
        if best:
            return best[1:]

        # No town on this map: walk the roads outward and take the nearest town or settlement by
        # the tiles you'd walk (door to door across each map), not the first one in the door list.
        import heapq
        heap, done, n = [(0, 0, name, px, py, None)], set(), 0
        while heap:
            cost, _n, z, ax, ay, goal = heapq.heappop(heap)
            if goal:
                return goal
            if z in done:
                continue
            done.add(z)
            for (x, y) in self.portal_manager.get_portal_positions(z):
                dest = self.portal_manager.get_destination(z, x, y)
                if not dest or dest[0] in done or dest[0] not in self.zones or dest[0] in self.cave_names:
                    continue
                c = cost + abs(x - ax) + abs(y - ay)
                src_map = self.zones[z]["tilemap"]
                if self._is_crossing(z, x, y):
                    c += self.WAKE_BOAT_DETOUR
                n += 1
                if self._is_town_map(dest[0]):
                    c += self._wake_level_penalty(name, dest[0])
                    heapq.heappush(heap, (c, n, dest[0], dest[1], dest[2],
                                          (dest[0], dest[1], dest[2], f"the gates of {dest[0]}")))
                    continue
                there = self._settlement_on(dest[0], dest[1], dest[2])
                if there:
                    # a camp loses a near tie to a walled town: the Monastery's grounds wake you in Brill,
                    # not at the Bulwark on the Plaguelands' side of the same walk
                    heapq.heappush(heap, (c + there[0] + 20, n, dest[0], dest[1], dest[2], there[1:]))
                heapq.heappush(heap, (c, n, dest[0], dest[1], dest[2], None))
        # NO ROAD OUT (a place whose only link runs one way in): step back out through the door that leads here and
        # take the nearest town from there, never stand the party up on the spot it fell
        if not getattr(self, "_waking_from_outside", False):
            ways_in = [(sz, sx, sy, dz) for (sz, sx, sy), (dz, _dx, _dy) in self.portal_manager._lookup.items()]
            try:    # a hidden place's door lives with the secrets, not the portal links (world/secrets.py)
                from world.secrets import get_secrets
                ways_in += [(sz, sx, sy, dz) for (sz, sx, sy, dz, _tx, _ty) in get_secrets().doors()]
            except Exception:
                pass
            # out through the door, and out again while that only leads into a cave, to the first open ground
            src, target, seen = None, name, {name}
            for _ in range(4):
                hop = next(((sz, sx, sy) for (sz, sx, sy, dz) in ways_in
                            if dz == target and sz not in seen and sz in self.zones), None)
                if hop is None:
                    break
                if hop[0] not in self.cave_names:
                    src = hop
                    break
                seen.add(hop[0])
                target = hop[0]
            if src:
                saved = (self.current_zone, self.player_x, self.player_y)
                self._waking_from_outside = True
                try:
                    self.current_zone = self.zones[src[0]]["tilemap"]
                    self.player_x, self.player_y = src[1], src[2]
                    got = self.respawn_point()
                finally:
                    self.current_zone, self.player_x, self.player_y = saved
                    self._waking_from_outside = False
                if got[0] != src[0] or (got[1], got[2]) != (src[1], src[2]):
                    return got
        return (name, px, py, name)

    #: Tiles a boat crossing adds to the walk home after a wipe: a boat links places a sea apart, so the town
    #: at the far end only wins when there is no road to anything nearer.
    WAKE_BOAT_DETOUR = 200

    #: Sea and air crossings drawn as plain portal tiles rather than "boat" ones. The Dawnhaven boat is the one
    #: that mattered: from Echo Isles it outran the road to Razor Hill and woke a troll party in Firstlight Spire.
    WAKE_CROSSINGS = {("Durotar", 123, 86), ("Firstlight Spire", 98, 58)}

    def _is_crossing(self, zone_name, x, y):
        tm = self.zones.get(zone_name, {}).get("tilemap")
        return ((zone_name, x, y) in self.WAKE_CROSSINGS
                or (tm is not None and tm.get_interaction(x, y) == "boat"))

    def _wake_level_penalty(self, died_in, town):
        """Tiles added to a town's distance when it serves much higher levels than where you fell. The Monastery's
        grounds (28-41) wake you in Brill, not at the Bulwark a few tiles nearer. Ten tiles a level past five levels
        of gap, read off the town's top level: a crossroads town inherits a wide band from both sides (the Bulwark
        reads 7-54), and its low end says nothing about who it is for."""
        from world.zone_levels import band
        hb, tb = band(died_in), band(town)
        if hb and tb and tb[1] > hb[1] + 5:
            return 10 * (tb[1] - hb[1] - 5)
        return 0

    #: Towns built before tilemap.is_town existed and never flagged. Not flagged here either, because
    #: is_town also picks their door art and gathering rules; this list only says you can wake in them.
    UNFLAGGED_TOWNS = {"Razor Hill", "Orgrimmar"}

    def _is_town_map(self, zone_name):
        """A map you wake in after a wipe: a town (tilemap.is_town), or one of the towns built
        without the flag. Razor Hill and Orgrimmar were the ones missing, so a wipe in Durotar
        walked straight past both of them to the Crossroads."""
        if zone_name in self.cave_names or zone_name not in self.zones:
            return False
        return (getattr(self.zones[zone_name]["tilemap"], "is_town", False)
                or zone_name in self.UNFLAGGED_TOWNS)

    def _settlement_on(self, zone_name, px, py):
        """(distance, zone, x, y, label) of the nearest settlement inside an open map to (px, py):
        a subzone flagged safe (you wake at its nearest edge) or a starting zone's camp (you wake
        where a new character first stands). None if the map has neither."""
        tm = self.zones.get(zone_name, {}).get("tilemap")
        if tm is None:
            return None
        best = None
        for sz in getattr(tm, "subzones", []) or []:
            if not self.creature_manager.is_safe_subzone(zone_name, sz.get("table_key")):
                continue
            ex = min(max(px, sz["x"]), sz["x"] + sz["w"] - 1)
            ey = min(max(py, sz["y"]), sz["y"] + sz["h"] - 1)
            d = abs(ex - px) + abs(ey - py)
            if best is None or d < best[0]:
                best = (d, zone_name, ex, ey, f"the edge of {sz.get('name') or 'town'}")
        from world.start_zones import START_ZONES
        for st in START_ZONES:
            if st.zone_name == zone_name:
                d = abs(st.x - px) + abs(st.y - py)
                if best is None or d < best[0]:
                    best = (d, zone_name, st.x, st.y, st.camp or f"the camp in {st.label}")
        return best

    def _any_door_into(self, zone_name, near=None):
        """(zone, x, y) of an arrival point into zone_name, preferring one from outside a cave
        and, if `near` is given, the closest to that tile. None if nothing leads here."""
        found = []
        for (src, _x, _y), (dest, dx, dy) in self.portal_manager._lookup.items():
            if dest == zone_name:
                found.append((src in self.cave_names,
                              abs(dx - near[0]) + abs(dy - near[1]) if near else 0, dx, dy))
        if not found:
            return None
        found.sort()
        return (zone_name, found[0][2], found[0][3])

    def send_to_respawn(self):
        """Put the party at respawn_point(). Returns the label, for the message.

        Inside the same map this is a plain move, NOT a transition: a transition lays the
        dungeon's spawns out again, and a wipe must not bring back what the party already
        killed on the way in.
        """
        zone_name, x, y, label = self.respawn_point()
        if zone_name == self.current_zone.name:
            if not self.current_zone.is_walkable(x, y):
                x, y = self._find_nearest_walkable(self.current_zone, x, y) or (x, y)
            self.player_x, self.player_y = x, y
            self.pending_spawn = None
        else:
            keep = getattr(self, "dungeon_entry", None)
            self.transition_to_zone(zone_name, x, y, via_portal=False)
            if zone_name in self.cave_names and keep and keep[0] == zone_name:
                self.dungeon_entry = keep
        return label

    @staticmethod
    def _find_nearest_walkable(zone, x, y, max_radius=None):
        """Spiral outward from (x, y) and return the nearest walkable tile,
        or None if nothing on the whole map is. It used to give up after fifteen
        tiles, and the middle of a map that's a chasm or a harbor is further from land than
        that, so you were left standing in the wall (the tourist monkey, 24 Dec 2026)."""
        if max_radius is None:
            max_radius = max(zone.width, zone.height)
        if zone.is_walkable(x, y):
            return (x, y)
        for radius in range(1, max_radius + 1):
            for dx in range(-radius, radius + 1):
                for dy in range(-radius, radius + 1):
                    # Only check the ring at exactly this radius, so closer
                    # tiles are always tried (and found) before farther ones.
                    if max(abs(dx), abs(dy)) != radius:
                        continue
                    nx, ny = x + dx, y + dy
                    if 0 <= nx < zone.width and 0 <= ny < zone.height:
                        if zone.is_walkable(nx, ny):
                            return (nx, ny)
        return None

    def check_fixed_spawn(self):
        """In a cave, return the Monster for a spawn point the player has
        stepped onto (and consume it), else None.

        OverworldScreen calls this INSTEAD of the random encounter roll when
        in a cave - that's what makes caves finite mini-dungeons rather than
        infinite grind spots.
        """
        if not self.is_in_cave():
            return None
        sp = self.cave_spawns.spawn_at(self.player_x, self.player_y)
        if not sp:
            return None
        monster = self.cave_spawns.build_monster(sp)
        self.cave_spawns.consume(sp)
        self.pending_spawn = sp
        return monster

    def check_fixed_spawn_group(self):
        """Like check_fixed_spawn but returns the WHOLE pack (list of Monsters) - dungeon pulls of 3-4 fight together."""
        if not self.is_in_cave():
            return []
        sp = self.cave_spawns.spawn_at(self.player_x, self.player_y)
        if not sp:
            return []
        monsters = self.cave_spawns.build_monsters(sp)
        self.cave_spawns.consume(sp)
        self.pending_spawn = sp
        return monsters

    def portal_destination(self):
        """(zone, x, y) the portal or boat the player stands on leads to, or None. What try_use_portal would do,
        without doing it, so the overworld can ask Normal or Heroic at a dungeon's door first."""
        interaction = self.current_zone.get_interaction(self.player_x, self.player_y)
        if interaction not in ("portal", "boat"):
            return None
        return self._portal_leads()[0]

    def _portal_leads(self):
        """((zone, x, y), what to say) of the portal underfoot. A wing's way out goes back into the dungeon while its last boss is standing (world/dungeon_memory.py)."""
        name = self.current_zone.name
        dest = self.portal_manager.get_destination(name, self.player_x, self.player_y)
        try:
            from world.dungeon_memory import onward
            return onward(self, name, self.player_x, self.player_y, dest)
        except Exception as exc:                            # noqa: BLE001 - a door always opens
            print(f"WARNING: the way out of {name}: {exc}")
            return dest, None

    def link_destination(self):
        """(landing x, landing y, kind) if the player stands on a link's pad (world/links.py), else None."""
        if not self.current_zone or self.current_zone.get_interaction(self.player_x, self.player_y) != "link":
            return None
        from world.links import destination
        return destination(self.current_zone, self.player_x, self.player_y)

    def try_use_link(self):
        """Cross a link: put the player beside its partner pad on the same map, no zone change. Returns the kind
        crossed, or None."""
        dest = self.link_destination()
        if dest is None:
            return None
        x, y, kind = dest
        if not self.current_zone.is_walkable(x, y):
            found = self._find_nearest_walkable(self.current_zone, x, y)
            if found is None:
                return None
            x, y = found
        self.player_x, self.player_y = x, y
        return kind

    def try_use_portal(self):
        """
        Check if the player is standing on a portal or boat tile and, if so,
        use the PortalManager registry to find exactly where it leads.
        Returns True if a transition happened, False otherwise (not on a
        portal/boat, or this tile has no registered link).

        "boat" is a real interaction type (Silverpine South <-> Fenris Isle,
        Ratchet's dock, ...) registered in portal_manager.py exactly like a
        portal - it was being silently ignored here, so every boat crossing
        in the game failed outright despite being fully wired up everywhere
        else (the tile existed, the registry had the link, only this check
        never looked for it).
        """
        interaction = self.current_zone.get_interaction(self.player_x, self.player_y)
        if interaction not in ("portal", "boat"):
            return False

        destination, self.portal_said = self._portal_leads()
        if destination is None:
            # Portal tile exists but has no registered destination - fail safe
            # rather than teleporting somewhere undefined.
            return False

        dest_zone, spawn_x, spawn_y = destination
        came_from = self.current_zone.name
        went = self.transition_to_zone(dest_zone, spawn_x, spawn_y)
        if went:
            from world.cutscenes import get_cutscenes
            self.pending_cutscene = get_cutscenes().on_arrive(came_from, dest_zone) or getattr(self, "pending_cutscene", None)
        return went

    def get_vendor_at_location(self):
        """Check if there's a vendor NPC at the player's current location."""
        if not self.current_zone:
            return None
        return self.vendor_manager.get_vendor_at_location(
            self.current_zone.name, self.player_x, self.player_y
        )

    def get_forge_at_location(self):
        """Check if there's a Forge at the player's current location -
        same coordinate-only lookup pattern as get_vendor_at_location,
        no tilemap layer involved (see forge_manager.py's docstring)."""
        if not self.current_zone:
            return None
        from world.town.house import station_at
        home = station_at(self.current_zone.name, self.player_x, self.player_y, "forge")
        if home is not None:
            return home                    # your house's workshop forge (world/town/house.py)
        return self.forge_manager.get_forge_at_location(
            self.current_zone.name, self.player_x, self.player_y
        )

    def get_sawmill_at_location(self):
        """Sawmill within reach of the player (same lookup as the Forge)."""
        if not self.current_zone:
            return None
        from world.town.house import station_at
        home = station_at(self.current_zone.name, self.player_x, self.player_y, "sawmill")
        if home is not None:
            return home
        return self.sawmill_manager.get_forge_at_location(
            self.current_zone.name, self.player_x, self.player_y
        )

    def get_recruit_at_location(self):
        """Check for a recruitable companion at the player's current tile."""
        if not self.current_zone:
            return None
        from world.recruit_manager import get_recruit_manager
        return get_recruit_manager().get_recruit_at_location(
            self.current_zone.name, self.player_x, self.player_y
        )

    def get_ambient_npc_at_location(self):
        """Check for a flavor/ambient NPC at the player's current tile -
        same lookup pattern as vendor/recruit. Ambient NPCs only ever
        show a greeting (see AmbientNPC), never open a shop or recruit
        screen, so callers just need to know one exists to print its line."""
        if not self.current_zone:
            return None
        from world.ambient_npc_manager import get_ambient_npc_manager
        return get_ambient_npc_manager().get_npc_at_location(
            self.current_zone.name, self.player_x, self.player_y
        )

    def get_gathering_node_at_location(self):
        """Check for an active, ungathered node at the player's current
        tile - same lookup pattern as vendor/recruit/ambient NPC."""
        if not self.current_zone:
            return None
        return (self.gathering_manager.get_node_at(self.player_x, self.player_y)
                or self.gathering_manager.fishing_node_near(self.player_x, self.player_y))

    def gather_node(self, node):
        """Gather the given node, returning the material_id it dropped
        (or None if it was already gathered). Clears its interaction tile
        via GatheringNodeManager.gather so the player can't double-dip."""
        if not self.current_zone:
            return None
        return self.gathering_manager.gather(node, self.current_zone)

    #: How close (in tiles) a chest must be to the zone's own
    #: boss_position to count as a "boss chest" (floored rarity,
    #: guaranteed drop) rather than a regular side-room chest. Loose
    #: enough to cover every existing generator's chest offset (all
    #: currently place it within 2-7 tiles of boss_position - e.g.
    #: Skull Rock's boss[1]-3, Tiragarde's great_hall[1]-5) without
    #: needing every generator's exact offset hardcoded here.
    BOSS_CHEST_RADIUS = 8

    def get_chest_at_location(self):
        """Check for a real, unlooted chest tile at the player's current
        location - same lookup pattern as vendor/recruit/gathering node."""
        if not self.current_zone:
            return None
        if self.chest_manager.get_chest_at_location(self.current_zone, self.player_x, self.player_y):
            return (self.player_x, self.player_y)
        return None

    def _is_boss_chest(self, x, y):
        boss_pos = getattr(self.current_zone, "boss_position", None)
        if boss_pos is None:
            return False
        dx, dy = x - boss_pos[0], y - boss_pos[1]
        return (dx * dx + dy * dy) ** 0.5 <= self.BOSS_CHEST_RADIUS

    def open_chest(self, chest_pos, player_level):
        """Open the chest at chest_pos (from get_chest_at_location),
        returning an Item or None (empty chest - a real, intended
        outcome, see chest_manager.py's docstring)."""
        if not self.current_zone:
            return None
        x, y = chest_pos
        from world.secrets import get_secrets
        if get_secrets().is_cache(self.current_zone.name, x, y):
            return self.chest_manager.open_secret_cache(self.current_zone, x, y, player_level)
        is_boss = self._is_boss_chest(x, y)
        return self.chest_manager.open_chest(
            self.current_zone, x, y, player_level, is_boss_chest=is_boss
        )

    def handle_portal(self, zone_name):
        """Legacy entry point - kept for backward compatibility, but prefer
        try_use_portal() which reads the actual portal tile you're standing
        on instead of trusting a caller-provided zone_name."""
        return self.transition_to_zone(zone_name)
