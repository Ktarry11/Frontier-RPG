"""
Versioned save/load system. Ensures saves survive feature additions across phases.

A save is a single JSON document:

    {
      "version": 7,
      "character": {...},          # the player
      "party":     {...},          # companions, bench, rows
      "recruits":  {...},          # which recruit NPCs have been taken
      "world":     {...},          # zone name + tile the player is standing on
      "quests":    {...},          # quest progress
      "travel":    {...},          # hearth bind/cooldown, flight nodes, riding + mounts (v7)
      "factions":  {...}           # reputation standing per faction (v9)
    }

Every block except "character" is optional, so a v4/v5 save still loads; the
missing pieces simply fall back to their defaults (empty party, everyone
un-recruited, start of Valley of Trials).
"""
import json
import re
from pathlib import Path
from config import SAVE_VERSION



#: the seven zones behind a prestige had working titles until 27 Dec 2026, and saves keep zones by name
NEW_NAMES = {"Round Road": "Wendway", "Colorless Country": "Madderfell", "Petrified Sea": "Malachar", "Upside-Down Forest": "Underbough", "Drowned Cathedral": "Vespermere", "Bone Country": "Ossara",
             "World Below the World": "Nadir"}


def new_names(text):
    """A save's text, with every zone that's been renamed under the name that it has now. A picture's path keeps its folder."""
    for old, new in NEW_NAMES.items():
        slug = old.lower().replace(" ", "_")
        for was, now in ((old, new), (slug, new.lower()), (slug.replace("-", "_"), new.lower())):
            if was in text:
                text = re.sub(rf"(?<![\w/])(?:[Tt]he[ _])?{re.escape(was)}(?![\w/.])", now, text)
    return text


class SaveSystem:
    """Handles character save/load with versioning."""

    def __init__(self):
        self.save_dir = Path(__file__).parent.parent / "data" / "saves"
        self.save_dir.mkdir(parents=True, exist_ok=True)

    # ------------------------------------------------------------------
    # Writing
    # ------------------------------------------------------------------

    def save_character(self, character, filename="character.json",
                       party=None, recruit_manager=None, zone_manager=None,
                       quest_manager=None, travel_manager=None, faction_manager=None):
        """
        Write a full save.

        `party`, `recruit_manager`, `zone_manager`, and `quest_manager`
        are all optional so any older call site still works, but a save
        written without them is lossy: no companions, every recruit
        respawned, the player dropped back at the Valley of Trials start
        tile on load, and - the gap Kyle found live - every quest's
        progress silently reset to not-started on reload, since nothing
        was ever writing it out at all.
        """
        save_data = {
            "version": SAVE_VERSION,
            "character": character.to_dict(),
        }
        if party is not None:
            save_data["party"] = party.to_dict()
        if recruit_manager is not None:
            save_data["recruits"] = recruit_manager.to_dict()
        if zone_manager is not None:
            save_data["world"] = self._world_state(zone_manager)
        if quest_manager is not None:
            save_data["quests"] = quest_manager.to_dict()
        if travel_manager is not None:
            save_data["travel"] = travel_manager.to_dict()
        if faction_manager is not None:
            save_data["factions"] = faction_manager.to_dict()

        save_path = self.save_dir / filename
        # Serialise first, then write. json.dump straight into the open file truncated the old
        # save before it found out something couldn't be written, so a failed save destroyed the
        # good one it was replacing.
        text = json.dumps(save_data, indent=2)
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(text)

        return save_path

    @staticmethod
    def _world_state(zone_manager):
        """
        Where the player is standing.

        Only the zone NAME and tile are stored - never the tilemap itself.
        Zones are procedurally regenerated identically on startup, so storing
        them would bloat the save by megabytes and, worse, would pin old
        saves to an outdated terrain layout.
        """
        zone = getattr(zone_manager, "current_zone", None)
        if zone is None:
            return None
        state = {
            "zone": zone.name,
            "x": zone_manager.player_x,
            "y": zone_manager.player_y,
        }
        # saved while visiting a friend's town (co-op): their town isn't yours to load into, so you're saved where
        # you put your hand on the waystone to go there
        from world.town.state import visiting as _visiting
        _v = _visiting()
        if _v is not None and _v.get("back"):
            state["zone"], state["x"], state["y"] = _v["back"][0], int(_v["back"][1]), int(_v["back"][2]) + 1
        # Which chests have been opened. Not the tilemap - just the handful of tiles that are no
        # longer what the generator would put there.
        chests = getattr(zone_manager, "chest_manager", None)
        if chests is not None:
            state["chests"] = chests.to_dict()
        from world.secrets import get_secrets
        state["secrets"] = get_secrets().to_dict()
        from world.cutscenes import get_cutscenes
        state["cutscenes"] = get_cutscenes().to_dict()
        from world.town.state import own_town
        state["town"] = own_town().to_dict()            # your town (world/town), never a friend's you're visiting
        from world import speedruns
        state["speedruns"] = speedruns.to_dict()       # your speed run times (world/speedruns.py)
        from world.roaming import get_roaming
        state["roamers"] = get_roaming().to_dict()     # the giants that walk, and how long a beaten one stays away
        return state

    # ------------------------------------------------------------------
    # Reading
    # ------------------------------------------------------------------

    def load_character(self, filename="character.json"):
        """Load just the player's character block from a save."""
        save_data = self.load_full_save(filename)
        if save_data is None:
            return None
        return save_data.get("character")

    def load_full_save(self, filename="character.json"):
        """
        Load the whole save payload (character + party + recruits + world).

        Returns the raw dict, or None if the file is absent or unreadable. A
        corrupt save returns None rather than raising, so a bad file can't
        take the whole game down at the main menu.
        """
        save_path = self.save_dir / filename
        if not save_path.exists():
            return None
        try:
            with open(save_path, "r", encoding="utf-8") as f:
                save_data = json.loads(new_names(re.sub(r"\basher_col[a-z]+", "asher", f.read())))        # one recruit's id got shorter, 26 Dec 2026
        except (json.JSONDecodeError, OSError) as exc:
            print(f"Could not read save '{filename}': {exc}")
            return None

        version = save_data.get("version", 1)
        if version > SAVE_VERSION:
            print(f"Warning: save version {version} is NEWER than this build "
                  f"({SAVE_VERSION}); some data may be ignored.")
        elif version < SAVE_VERSION:
            print(f"Note: upgrading save from version {version} to {SAVE_VERSION}.")

        return save_data

    # ------------------------------------------------------------------
    # Discovery
    # ------------------------------------------------------------------

    def has_save(self, filename="character.json"):
        """True if a save file exists (used to grey out the Load button)."""
        return (self.save_dir / filename).exists()

    def describe_save(self, filename="character.json"):
        """
        Short one-line summary for the menu ("Kyle - Level 12 Warrior"), or
        None when there's nothing to load.
        """
        data = self.load_full_save(filename)
        if not data:
            return None
        char = data.get("character") or {}
        name = char.get("name", "Unknown")
        level = char.get("level", 1)
        char_class = char.get("class", "?")
        party = data.get("party") or {}
        companions = len(party.get("members", [])) + len(party.get("bench", []))
        summary = f"{name} - Level {level} {char_class}"
        if companions:
            summary += f" (+{companions})"
        return summary

    _CARDS = {}

    def save_card(self, filename="character.json"):
        """What the slot picker shows for a save: name, level, class, looks, where they are and how many are with
        them, or None for an empty slot. Read once per change of the file (cached on its modified time), since the
        picker draws every frame."""
        path = self.save_dir / filename
        try:
            stamp = path.stat().st_mtime
        except OSError:
            self._CARDS.pop(filename, None)
            return None
        hit = self._CARDS.get(filename)
        if hit and hit[0] == stamp:
            return hit[1]
        data = self.load_full_save(filename)
        card = None
        if data:
            char = data.get("character") or {}
            party = data.get("party") or {}
            card = {"name": char.get("name", "Unknown"), "level": char.get("level", 1),
                    "class": char.get("class", "?"), "race": char.get("race", "human"),
                    "gender": char.get("gender", "male"), "variant": char.get("appearance_variant", 0),
                    "zone": (data.get("world") or {}).get("zone") or "",
                    "companions": len(party.get("members", [])) + len(party.get("bench", []))}
        self._CARDS[filename] = (stamp, card)
        return card

    def delete_save(self, filename="character.json"):
        """Delete a save file. Returns True if a file was removed.

        Kyle, 7 Nov: "ability to delete a character. Obviously delete will
        require confirmation." The confirmation lives in the menu, not here -
        this is the plumbing and it is deliberately dumb.

        A missing file returns False rather than raising, so a double-click
        on the confirm button cannot take the game down; and only the
        filename is accepted, never a path, so this can never be pointed
        outside the save directory.
        """
        name = Path(filename).name
        save_path = self.save_dir / name
        if not save_path.exists():
            return False
        try:
            save_path.unlink()
        except OSError as exc:
            print(f"Could not delete save '{name}': {exc}")
            return False
        return True

    def get_save_files(self):
        """Return list of available save files."""
        if not self.save_dir.exists():
            return []
        return [f.stem for f in self.save_dir.glob("*.json")]
