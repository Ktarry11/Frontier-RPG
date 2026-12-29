"""
Ambient NPC manager - lightweight flavor NPCs that populate towns and
cities without the overhead of a full VendorNPC (shop inventory, gear
stock rolling) or RecruitNPC (a real Character, gear themes, background
sections). Kyle's ask: "cities and towns ACTUALLY populated" - a capital
with 2 vendors and nothing else reads empty regardless of how good those
2 vendors are. These are the "everyone else": guards, citizens, someone
standing by the forge - bodies that make a place feel lived-in.

An ambient NPC has just enough to stand somewhere, look like something
(via the same race_registry sprite system every other NPC uses), and
optionally say one line when interacted with. No shop, no recruitment,
no combat. Mirrors VendorManager/RecruitManager's load-and-index-by-zone
shape so ZoneManager's lookup pattern stays consistent across all three
NPC types.
"""
import json
from pathlib import Path
from world.zone_keys import zone_key as _zk


class AmbientNPC:
    """A non-interactive-or-lightly-interactive flavor NPC - a guard, a
    townsperson, a blacksmith standing at their forge. No inventory, no
    recruitment, no combat stats."""

    def __init__(self, data):
        self.npc_id = data["npc_id"]
        self.name = data["name"]
        self.zone = data["zone"]
        self.x = data["x"]
        self.y = data["y"]
        self._greeting = data.get("greeting", "")
        self._after_raid = data.get("greeting_after_raid") or {}     # {raid id: what they say once you've cleared it}

        # Appearance - defaults to the zone's default race the same way
        # VendorNPC does, so a plain {"npc_id":..., "name":..., "zone":...,
        # "x":..., "y":...} entry with nothing else still renders as a
        # sensible race for wherever it's placed.
        from world.race_registry import get_zone_default_race
        self.race = data.get("race") or get_zone_default_race(self.zone)
        self.gender = data.get("gender", "male")
        from world.faces import look_of                  # one that fits, and not the third of its kind in town
        self.appearance_variant = look_of(data.get("npc_id"), data.get("appearance_variant", 0))
        self.facing = data.get("facing", "down")
        # Class trainer (data/training/trainers.json lists the same ids): every town defines a trainer for ALL 18 classes on one
        # shared tile, but only the one for the player's own class is shown - see AmbientNPCManager.set_viewer_class.
        self.trains_class = data.get("trains_class")
        self.trains_profession = data.get("trains_profession")
        #: nothing drawn: something you built is the picture (your town's board, world/town/townsfolk.town_board)
        self.invisible = bool(data.get("invisible"))
        #: MerchantTusk. A flag rather than an npc_id check, so the bank is a ROLE a record can carry
        #: and not a hardcoded list of three names in the UI layer.
        self.is_banker = bool(data.get("is_banker", False))
        #: Per-NPC multiplier on the drawn sprite height, 1.0 being everyone else. For a figure
        #: who should read as physically larger than the crowd around him - MerchantTusk at 2.0,
        #: on Kyle's instruction. The renderer bottom-aligns sprites, so a bigger one grows
        #: upward rather than sinking into the floor.
        self.sprite_scale = float(data.get("sprite_scale", 1.0) or 1.0)
        # another NPC's own art (assets/npcs/leaders/<art_of>/): MerchantTusk is one troll banking in every town, so
        # every town's banker wears Orgrimmar's banker's picture instead of each needing its own copy
        self.art_of = data.get("art_of")
        #: a whole art folder of its own (a friend's settler, drawn as the recruit they are: world/town/visit.py)
        self.art_dir = data.get("art_dir")
        #: A mailbox is an "NPC" you walk up to that opens the mail (world/mail.py), drawn as a prop rather than a
        #: person: `prop` is the image (assets/ui/auction/icons/mailbox_<culture>.png until Kyle's prop sheet).
        self.is_mailbox = bool(data.get("is_mailbox", False))
        self.prop = data.get("prop")
        #: Not on the map and no marker (map_screen skips hidden service NPCs); the five's barrel uses it.
        self.hidden = bool(data.get("hidden", False))
        #: Flips the five's lock for this character (world/five_lock.py).
        self.toggles_five = bool(data.get("toggles_five", False))
        #: A waystone to or from your town (world/town): "capital" in a great city, "home" in the town itself.
        self.town_waystone = data.get("town_waystone")
        #: a festival game's station in your town (world/town/games.py): "race", "archery" or "cooking"
        self.town_game = data.get("town_game")
        #: a room in your own house (world/town/house.py): "bedroom", "cellar", "workshop" and the rest
        self.house_room = data.get("house_room")
        #: the Unmapped: its gate in town (world/town home_npcs) and the way on at the end of a depth
        self.unmapped_gate = bool(data.get("unmapped_gate", False))
        self.unmapped_way = bool(data.get("unmapped_way", False))
        self.unmapped_chest = bool(data.get("unmapped_chest", False))
        self.unmapped_event = bool(data.get("unmapped_event", False))
        self.unmapped_outpost = bool(data.get("unmapped_outpost", False))
        self.unmapped_wall = bool(data.get("unmapped_wall", False))
        self.house_piece = data.get("house_piece")
        #: A thing you walk up to that plays a cutscene again (docs/crown_cutscene.md, "Watching it again"): the fallen
        #: piece of the mural on the Sunward Crown. A replay never moves you and never marks anything seen.
        self.plays_cutscene = data.get("plays_cutscene")
        #: Someone who arrives with the story (Mulgore's Act 2, 5 Dec 2026: Torvah walks in after Hesk falls, the Act 2
        #: allies come down after the Turn): not in the world until every quest listed here is completed.
        self.prestige = int(data.get("prestige") or 0)             # only there for somebody who's prestiged this many times
        self.appears_after = list(data.get("appears_after") or [])
        #: Someone who leaves with the story (Mulgore's Act 3: Joel is gone from the survivors' cave once you take him):
        #: out of the world as soon as ANY quest listed here is completed.
        self.gone_after = list(data.get("gone_after") or [])

    @property
    def greeting(self):
        """What they say when you talk to them. Some say something else once you've killed a raid's last boss (the siege
        camp under the Fallen Bluff: the camp reacts the first time, and the dead go on getting up)."""
        if self._after_raid:
            try:
                from world.travel_manager import get_travel_manager
                done = getattr(get_travel_manager(), "raid_first_kills", None) or ()
                for rid, line in self._after_raid.items():
                    if rid in done:
                        return line
            except Exception:                       # noqa: BLE001
                pass
        return self._greeting

    @greeting.setter
    def greeting(self, line):
        self._greeting = line


class AmbientNPCManager:
    """Loads and indexes ambient NPCs from data/npcs/ambient_npcs.json,
    same zone-indexing shape as VendorManager/RecruitManager."""

    def __init__(self):
        self.npcs = {}              # npc_id -> AmbientNPC
        self.npcs_by_zone = {}      # normalized zone key -> list of AmbientNPC
        self._load_npcs()

    def _load_npcs(self):
        npcs_path = Path(__file__).parent.parent / "data" / "npcs" / "ambient_npcs.json"
        try:
            with open(npcs_path, 'r', encoding="utf-8") as f:
                data = json.load(f)

            for npc_def in data.get("npcs", []):
                npc = AmbientNPC(npc_def)
                self.npcs[npc.npc_id] = npc

                key = self._zone_key(npc.zone)
                if key not in self.npcs_by_zone:
                    self.npcs_by_zone[key] = []
                self.npcs_by_zone[key].append(npc)

            # THE FIVE'S BARREL lives in code, not in ambient_npcs.json, so no builder that rewrites that file can
            # drop it (world/five_lock.py).
            from world.five_lock import BARREL
            from world.town import waystones
            for rec in [BARREL] + waystones():       # the town's waystones live in code too (world/town)
                if rec["npc_id"] not in self.npcs:
                    npc = AmbientNPC(rec)
                    self.npcs[npc.npc_id] = npc
                    self.npcs_by_zone.setdefault(self._zone_key(npc.zone), []).append(npc)

            # GREETINGS REWRITTEN IN THE QUEST OVERHAUL live in data/npcs/greetings/<zone>.json
            # ({npc_id: text}) and are laid over the file above, the same way quest text has an
            # overlay: ambient_npcs.json is written by several placement tools, and a line of
            # dialogue should not be lost because somebody moved the person who says it.
            for path in sorted((npcs_path.parent / "greetings").glob("*.json")):
                try:
                    for npc_id, text in json.loads(path.read_text(encoding="utf-8")).items():
                        if npc_id in self.npcs and text:
                            self.npcs[npc_id].greeting = text
                        elif not npc_id.startswith("_"):
                            print(f"WARNING: greeting overlay {path.name} names unknown NPC {npc_id}")
                except (OSError, ValueError) as e:
                    print(f"ERROR: greeting overlay {path.name}: {e}")

        except FileNotFoundError:
            # No ambient NPCs authored yet is a valid, quiet state (not
            # every zone needs them, and the file may not exist at all
            # until the first batch is added) - degrade to "none loaded"
            # rather than crashing zone load.
            pass
        except json.JSONDecodeError as e:
            print(f"ERROR: Failed to parse ambient NPC JSON: {e}")

    @staticmethod
    def _zone_key(zone):
        """The shared normalisation (world/zone_keys.py).

        This function used to lowercase and swap spaces only, while claiming in its own docstring to
        match VendorManager - which strips apostrophes. It did not, and that one missing character
        made every ambient NPC in Grom'gol and Kael's Bastion unreachable, plus the Sepulcher's over
        the leading article. Nothing crashed; you just walked up to people and nothing happened."""
        return _zk(zone)

    def set_viewer_class(self, char_class):
        """The player's class: class trainers for any OTHER class are hidden (18 trainers per town would bury the plaza)."""
        self.viewer_class = char_class

    def get_npcs_in_zone(self, zone):
        """All ambient NPCs in a zone (accepts display name or slug). Trainers of other classes are not listed."""
        npcs = self.npcs_by_zone.get(self._zone_key(zone), [])
        npcs = npcs + self._townsfolk(zone) + self._unmapped(zone)
        viewer = getattr(self, "viewer_class", None)
        # "*" is a UNIVERSAL class trainer - one per town, teaches everybody - so it is always shown.
        # The per-class records this filter was written for are gone; it stays for older save data.
        return [n for n in npcs
                if (not n.trains_class or n.trains_class == "*" or n.trains_class == viewer) and self._arrived(n)]

    def _unmapped(self, zone):
        """The way on at the end of a depth of the Unmapped (world/unmapped/run.py)."""
        try:
            from world.unmapped import UNMAPPED_ZONE
            if zone != UNMAPPED_ZONE:
                return []
            from world.unmapped.run import way_on_npc
            return [AmbientNPC(r) for r in way_on_npc(zone)]
        except Exception:          # noqa: BLE001
            return []

    def _townsfolk(self, zone):
        """The townsfolk living in your town (world/town/townsfolk.py): where they stand follows the market clock, so
        they're made fresh from the town whenever it moves on, not loaded with everyone else."""
        try:
            from world.town.town_map import TOWN_ZONE
            from world.town.interiors import uid_of_zone
            if self._zone_key(zone) != self._zone_key(TOWN_ZONE) and uid_of_zone(zone) is None:
                return []
            from world.town.townsfolk import people
            recs = people()
            from world.town.visit import settler_npcs
            settlers = settler_npcs()           # in a friend's town, their settlers (yours aren't placed there)
        except Exception:          # noqa: BLE001
            return []
        cache = self.__dict__.setdefault("_folk_cache", {"src": None, "set": None, "npcs": []})
        if cache["src"] is not recs or cache["set"] is not settlers:
            cache["src"], cache["set"] = recs, settlers
            cache["npcs"] = [AmbientNPC(r) for r in list(recs) + list(settlers)]
        # inside a building (world/town/interiors.py) only the people in there; in town only the people outside
        want = self._zone_key(zone)
        return [n for n in cache["npcs"] if self._zone_key(n.zone) == want]

    @staticmethod
    def _arrived(npc):
        """False until the quests a story NPC arrives after are completed (AmbientNPC.appears_after), and again once
        any quest they leave after is (AmbientNPC.gone_after)."""
        if str(getattr(npc, "npc_id", "")).startswith("asher_"):                         # he's only at a camp of his while there's work there (world/asher.py)
            from world.asher import at_camp, gone
            here = at_camp(npc.npc_id)
            if here is not None:
                return here
            if npc.npc_id.startswith("asher_foot") and gone(True):
                return False
        if getattr(npc, "prestige", 0):
            from world.quest_manager import _prestige_level
            if _prestige_level() < npc.prestige:
                return False
        if not npc.appears_after and not getattr(npc, "gone_after", None):
            return True
        try:
            from world.quest_manager import get_quest_manager
            from world.quest import QuestStatus
            qm = get_quest_manager()
        except Exception:
            return True
        for qid in npc.appears_after:
            # "ready:<quest>": they're there as soon as it's done, because they're who it's handed in to (tools/class_weapon_chains/druid.py)
            ready = qid.startswith("ready:")
            q = qm.quests.get(qid.removeprefix("ready:"))
            if q is None or not (q.status == QuestStatus.COMPLETED or ready and q.status == QuestStatus.READY_TO_TURN_IN):
                return False
        for qid in getattr(npc, "gone_after", None) or ():
            q = qm.quests.get(qid)
            if q is not None and q.status == QuestStatus.COMPLETED:
                return False
        return True

    def get_npc_at_location(self, zone, x, y):
        """Ambient NPC at a specific tile, if any."""
        for npc in self.get_npcs_in_zone(zone):
            if npc.x == x and npc.y == y:
                return npc
        return None

    def all_world_positions(self):
        """Every (zone, x, y) an ambient NPC stands on - mirrors
        RecruitManager.all_world_positions() so ZoneManager can carve
        landings for ambient NPCs the same way it already does for
        recruits. Added because ambient NPC tiles were never carved at
        all before this - get_npc_at_location works on pure coordinate
        match regardless of terrain, so a hand-placed ambient NPC that
        happened to land on a rock/wall/water tile from terrain scatter
        would be permanently unreachable (same failure mode the vendor
        system hit before recruit/vendor carving existed)."""
        return [(npc.zone, npc.x, npc.y) for npc in self.npcs.values()]


_ambient_npc_manager = None


def get_ambient_npc_manager():
    """Module-level singleton, same access pattern as
    world.recruit_manager.get_recruit_manager()."""
    global _ambient_npc_manager
    if _ambient_npc_manager is None:
        _ambient_npc_manager = AmbientNPCManager()
    return _ambient_npc_manager
