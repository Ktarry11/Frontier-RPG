"""
The Dungeon Atlas (docs/dungeon_atlas_design.md, agreed with Kyle 30 Nov 2026).

Two halves:

THE CATALOGUE (what exists). Every dungeon run by level: its parts (a part with a door from the open world is its own
run, a wing; a part only reached from inside is a floor of the run it hangs off), its parent zone, its level range, its
bosses in order, and every drop each boss can give on normal and on heroic. Built from the game's own data: the zone
classification, the portal table, the encounter lists, the boss loot tables, the named epics, the set tokens and the
heroic-only items. Hidden dungeons are in the catalogue but never shown until discovered (Kyle: "hidden Dungeons only
show after you've discovered them and they'll say parent dungeon").

THE RECORD (what this player has learned), ACCOUNT-WIDE (Kyle: "Atlas is saved across account"): a file outside every
save slot, data/saves/account_atlas.json, like the collection and the guild bank. It holds only knowledge, so unlike
those two it needs no transaction: a character rolled back still saw what they saw.

  discovered   hidden dungeons the player has been inside
  fought       boss -> {"normal": time, "heroic": time}       a boss is "???" until fought
  abilities    boss -> {"normal": [name], "heroic": [name]}   an ability shows once it's been used
  drops        boss -> {"normal": [item], "heroic": [item]}   a drop counts when it drops (looted or not)
  rules        run -> [name]                                   a dungeon's rule, once it has fired

The exact text for an ability comes from data/atlas/abilities.json (tools/build_atlas_abilities.py, which sets up the
real fight for every boss and reads the numbers off it); the lore from data/atlas/lore.json.
"""
import json
import os
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PATH = ROOT / "data" / "saves" / "account_atlas.json"
ABILITIES = ROOT / "data" / "atlas" / "abilities.json"
LORE = ROOT / "data" / "atlas" / "lore.json"

DIFFS = ("normal", "heroic", "mythic")


#: a raid has these on top of Normal
RAID_TIERS = ("uncharted", "untamed", "unbound")


def _d(heroic):
    """The page a thing's written on: False, True or "mythic" -> normal, heroic or mythic. A raid's harder difficulties (world/raid_tiers.py) go by their own names."""
    if heroic in RAID_TIERS:
        return heroic
    return "mythic" if heroic == "mythic" else "heroic" if heroic else "normal"


# ====================================================================== THE RECORD
class AtlasRecord:
    def __init__(self, data=None):
        from world.zone_renames import attack, creature
        d = dict(data or {})
        # what somebody learned under an old name, they still know
        for part in ("fought", "abilities", "drops", "killed", "flawless"):
            d[part] = {creature(k): v for k, v in (d.get(part) or {}).items()}
        self.discovered = set(d.get("discovered") or [])
        self.fought = {k: dict(v) for k, v in (d.get("fought") or {}).items()}
        self.abilities = {k: {x: list({attack(n): 1 for n in y}) for x, y in v.items()} for k, v in (d.get("abilities") or {}).items()}
        self.drops = {k: {x: list(y) for x, y in v.items()} for k, v in (d.get("drops") or {}).items()}
        from entities.item import new_name
        self.drops = {b: {d2: list({new_name(n): 1 for n in names}) for d2, names in t.items()} for b, t in self.drops.items()}
        self.rules = {k: list(v) for k, v in (d.get("rules") or {}).items()}
        #: boss -> {"normal": time, "heroic": time} the first time it was beaten (world/achievements.py dungeon clears)
        self.killed = {k: dict(v) for k, v in (d.get("killed") or {}).items()}
        #: boss -> {diff: time} beaten with nobody in the party down at the end (the achievements' challenges)
        self.flawless = {k: dict(v) for k, v in (d.get("flawless") or {}).items()}
        #: bosses beaten with nobody but you in the party
        self.solo = {creature(n) for n in d.get("solo") or []}
        #: running counts for the achievements: callboard dailies by tab, timewalking bosses, things crafted
        self.tally = {k: int(v) for k, v in (d.get("tally") or {}).items()}

    # ------------------------------------------------------------------ learning (each saves only when it's new)
    def _add(self, table, key, diff, value):
        lst = table.setdefault(key, {}).setdefault(diff, [])
        if value in lst:
            return False
        lst.append(value)
        self.save()
        return True

    def note_fought(self, boss, heroic=False):
        diff = _d(heroic)
        if diff in self.fought.get(boss, {}):
            return False
        self.fought.setdefault(boss, {})[diff] = int(time.time())
        self.save()
        return True

    def note_ability(self, boss, name, heroic=False):
        return self._add(self.abilities, boss, _d(heroic), name)

    def note_drop(self, boss, item_name, heroic=False):
        return self._add(self.drops, boss, _d(heroic), item_name)

    def note_rule(self, run, name):
        lst = self.rules.setdefault(run, [])
        if name in lst:
            return False
        lst.append(name)
        self.save()
        return True

    def note_discovered(self, zone):
        if zone in self.discovered:
            return False
        self.discovered.add(zone)
        self.save()
        return True

    # ------------------------------------------------------------------ reading
    def has_fought(self, boss, diff=None):
        f = self.fought.get(boss) or {}
        return bool(f) if diff is None else diff in f

    def seen_abilities(self, boss, diff):
        mine = self.abilities.get(boss) or {}
        if diff in RAID_TIERS:                           # what it does on one it does on them all, and the page only lists what this one has
            return list({n: 1 for d in ("normal",) + RAID_TIERS for n in mine.get(d) or []})
        return list(mine.get(diff) or [])

    def seen_drops(self, boss, diff):
        return list((self.drops.get(boss) or {}).get("normal" if diff in RAID_TIERS else diff) or [])       # the same things drop on all four

    # ------------------------------------------------------------------ the file
    def note_killed(self, boss, heroic=False, flawless=False, solo=False):
        diff = _d(heroic)
        new = False
        if diff not in self.killed.get(boss, {}):
            self.killed.setdefault(boss, {})[diff] = int(time.time())
            new = True
        if flawless and diff not in self.flawless.get(boss, {}):
            self.flawless.setdefault(boss, {})[diff] = int(time.time())
            new = True
        if solo and boss not in self.solo:
            self.solo.add(boss)
            new = True
        if new:
            self.save()
        return new

    def bump(self, key, n=1):
        self.tally[key] = self.tally.get(key, 0) + int(n)
        self.save()

    def count(self, key):
        return self.tally.get(key, 0)

    def has_flawless(self, boss, diff="heroic"):
        return diff in self.flawless.get(boss, {})

    def has_killed(self, boss, diff="normal"):
        return diff in self.killed.get(boss, {})

    def to_dict(self):
        return {"discovered": sorted(self.discovered), "fought": self.fought, "abilities": self.abilities,
                "drops": self.drops, "rules": self.rules, "killed": self.killed, "flawless": self.flawless,
                "solo": sorted(self.solo), "tally": self.tally}

    def save(self):
        try:
            PATH.parent.mkdir(parents=True, exist_ok=True)
            fd, tmp = tempfile.mkstemp(dir=str(PATH.parent), prefix=".atlas_", suffix=".json")
            with os.fdopen(fd, "w", encoding="utf-8") as f:
                json.dump(self.to_dict(), f, indent=1)
            os.replace(tmp, PATH)
            return True
        except OSError as exc:
            print(f"WARNING: the Atlas couldn't be saved: {exc}")
            return False

    @classmethod
    def load(cls):
        try:
            return cls(json.loads(PATH.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            return cls()


_RECORD = None


def record():
    global _RECORD
    if _RECORD is None:
        _RECORD = AtlasRecord.load()
    return _RECORD


def use_path(path):
    """Point the record somewhere else (tests), and forget the cached one."""
    global PATH, _RECORD
    PATH = Path(path)
    _RECORD = None


# ====================================================================== THE CATALOGUE
_CAT = None


def _links():
    from world.portal_manager import PortalManager
    return PortalManager()._links


def _encounter_bosses():
    """zone -> [boss] in the order the encounter data lists them."""
    enc = json.loads((ROOT / "data/creatures/encounters.json").read_text(encoding="utf-8"))
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    out = {}

    def walk(node, key):
        if isinstance(node, dict):
            nm = node.get("name") or key
            if isinstance(node.get("creatures"), dict):
                for c in node["creatures"]:
                    if (cre.get(c) or {}).get("is_boss") and c not in out.setdefault(nm, []):
                        out[nm].append(c)
            for k, v in node.items():
                walk(v, k)
    walk(enc, None)
    return out, cre


def build_catalogue():
    """[{run, parts, parent, levels, bosses, hidden, under}] by level. Pure data: no record involved."""
    from world.zone_classification import DUNGEONS, is_dungeon
    from world.hidden_zones import registry, parent as hidden_parent
    from world.zone_levels import band
    from world.mythic import WING_ZONES
    hidden = {z for z in registry() if is_dungeon(z)}
    zones = list(DUNGEONS) + sorted(hidden)
    zone_set = set(zones)
    links = _links()
    # who leads into each dungeon zone
    sources = {z: set() for z in zones}
    for src, table in links.items():
        for dest in table.values():
            d = dest[0]
            if d in sources and d != src:
                sources[d].add(src)
    for z, info in registry().items():          # hidden layers' doors are written outside the portal table
        if z in sources and info.get("parent"):
            sources[z].add(info["parent"])
    # A part with its own door from the open world starts a run (a wing); so does a hidden dungeon. Everything you can
    # walk to from that door without going through another door is a floor of it (Kyle: "1 entrance = 1 dungeon").
    # Walked forward from each door, nearest first, because floors link both ways (a deck and its cabin).
    doors = [z for z in zones if z in hidden or any(s not in zone_set for s in sources.get(z, ()))]
    run_of = {d: d for d in doors}
    frontier = list(doors)
    while frontier:
        cur = frontier.pop(0)
        for dest in (links.get(cur) or {}).values():
            d = dest[0]
            if d in zone_set and d not in run_of and d not in hidden:
                run_of[d] = run_of[cur]
                frontier.append(d)
    for z in zones:
        run_of.setdefault(z, z)
    enc_bosses, cre = _encounter_bosses()
    runs = {}
    for z in zones:
        r = run_of[z]
        runs.setdefault(r, []).append(z)
    out = []
    for r, parts in runs.items():
        # parts in the order you walk them: the entrance first, then each floor after the floor that leads to it
        ordered, walk = [r], [r]
        while walk:
            cur = walk.pop(0)
            for p in parts:
                if p not in ordered and cur in sources.get(p, ()):
                    ordered.append(p)
                    walk.append(p)
        ordered += [p for p in parts if p not in ordered]
        bosses, mythic = [], []
        for p in ordered:
            if p in WING_ZONES:                 # the wing that's only there on a mythic run (world/mythic.py)
                mythic += [b for b in enc_bosses.get(p, []) if (cre.get(b) or {}).get("is_boss")]
                continue
            names = (registry().get(p) or {}).get("bosses") if p in hidden else None
            for b in (names or enc_bosses.get(p, [])):
                if b not in bosses and (cre.get(b) or {}).get("is_boss"):
                    bosses.append(b)
        lv = [band(p) for p in ordered if band(p) and p not in WING_ZONES]
        if lv:
            levels = (min(x[0] for x in lv), max(x[1] for x in lv))
        else:
            bl = [cre[b]["level_range"] for b in bosses if b in cre]
            levels = (min(x[0] for x in bl), max(x[1] for x in bl)) if bl else (0, 0)
        is_hidden = r in hidden
        parent = None
        if is_hidden:
            parent = hidden_parent(r)
            while parent and parent not in zone_set and hidden_parent(parent):
                parent = hidden_parent(parent)
        else:
            outside = sorted(s for s in sources.get(r, ()) if s not in zone_set)
            parent = outside[0] if outside else None
        out.append({"run": r, "parts": ordered, "parent": parent, "levels": list(levels), "bosses": bosses,
                    "hidden": is_hidden, **({"mythic": mythic} if mythic else {})})
    out.sort(key=lambda d: (d["levels"][0], d["levels"][1], d["run"]))
    return out


#: the leviathans' page: seven bosses in seven maps, with nothing to walk into
LEVIATHANS = "The Seven Leviathans"
#: where a page of bosses who stand out in the open is
PAGE_IS_IN = {"The Nine of Thunvald": "All over Thunvald"}
_RAIDS = None


def raid_runs():
    """The raids and the leviathans, in the shape of a run (24 Dec 2026). They're kept out of catalogue(), which the
    callboards, the speedrun boards, timewalking, the achievements and the heroic rewards all read as "every dungeon"."""
    global _RAIDS
    if _RAIDS is None:
        from world import raid
        links = _links()
        _RAIDS = []
        for r in raid._load().values():
            maps = list(r["maps"])
            outside = sorted(src for src, table in links.items() if src not in maps
                             and any(dest[0] == maps[0] for dest in table.values()))
            _RAIDS.append({"run": r["name"], "parts": maps, "parent": outside[0] if outside else None, "levels": [60, 60],
                           "bosses": list(r["bosses"]), "hidden": False, "kind": "raid"})
        cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
        lev = [n for n, d in cre.items() if d.get("raid_boss") and d.get("is_boss") and not d.get("raid") and not d.get("raid_page")]
        _RAIDS.append({"run": LEVIATHANS, "parts": [LEVIATHANS], "parent": "Under the sea", "levels": [60, 60],
                       "bosses": lev, "hidden": False, "kind": "raid"})
        # a page of bosses who stand out in the open somewhere else: "raid_page" on the creature (the Unwound Hours' seven)
        for page in sorted({d["raid_page"] for d in cre.values() if d.get("raid_page")}):
            _RAIDS.append({"run": page, "parts": [page], "parent": PAGE_IS_IN.get(page, "The Unwound Hours"), "levels": [60, 60],
                           "bosses": [n for n, d in cre.items() if d.get("raid_page") == page], "hidden": False, "kind": "raid"})
    return _RAIDS


def book():
    """Every page of the Atlas: the dungeons by level, then the raids."""
    return catalogue() + raid_runs()


def catalogue():
    global _CAT
    if _CAT is None:
        _CAT = build_catalogue()
    return _CAT


_RUN_OF = None


def _run_index():
    """{"zone": {part: run}, "boss": {boss: run}}, first match wins as the old walks did. Built once per catalogue:
    the achievements asked run_of_boss thousands of times a pass, each a walk of every dungeon."""
    global _RUN_OF
    cat = catalogue()
    if _RUN_OF is None or _RUN_OF[0] is not cat:
        zones, bosses = {}, {}
        for d in cat:
            for p in d["parts"]:
                zones.setdefault(p, d["run"])
            for b in d["bosses"] + d.get("mythic", []):
                bosses.setdefault(b, d["run"])
        _RUN_OF = (cat, zones, bosses)
    return _RUN_OF


def run_of_zone(zone):
    return _run_index()[1].get(zone)


def run_of_boss(boss):
    return _run_index()[2].get(boss)


def page_of_boss(boss):
    """The page of the Atlas a boss is on, raids and leviathans included."""
    return run_of_boss(boss) or next((d["run"] for d in raid_runs() if boss in d["bosses"]), None)


def visible(rec=None):
    """The list as this account sees it: every visible dungeon, and a hidden one only once discovered."""
    rec = rec or record()
    from world.zone_gates import sealed
    return [d for d in book() if not sealed(d["run"]) and (not d["hidden"] or d["run"] in rec.discovered
            or any(p in rec.discovered for p in d["parts"]))]


# ------------------------------------------------------------------ drops
def possible_drops(boss, diff):
    """Every item `boss` can drop on `diff`, by name, in a stable order. The boss's own loot table (heroic: the same
    pieces rebuilt for heroic), its named epics, its set tokens, and on heroic the run's heroic-only item. A boss
    whose hoard belongs to another boss has none of his own (see hoard_of)."""
    from entities.boss_loot import _load_boss_loot_tables, shares_hoard
    if shares_hoard(boss):
        return []
    names = []
    for d in _load_boss_loot_tables().get(boss, []):
        n = d.get("name")
        if n and n not in names:
            names.append(n)
    try:
        from entities.epic_drops import _pool
        for d in _pool().get("dungeon", []):
            if d.get("boss") == boss and d.get("name") not in names:
                names.append(d["name"])
    except Exception:
        pass
    try:
        from world import set_tokens
        spec = set_tokens.data()["bosses"].get(boss)
        if spec:
            tier = str(spec.get("tier", "T0")).lower()
            for slot in (spec.get("slots") or [spec.get("slot")]):
                for t in spec.get("types") or []:
                    tok = set_tokens.token(f"{tier}_token_{slot}_{t}")
                    if tok and tok["name"] not in names:
                        names.append(tok["name"])
    except Exception:
        pass
    if diff in ("heroic", "mythic"):
        try:
            from world.heroic import rewards
            from world.vendor_stock import make_unique
            iid = (rewards().get("heroic_only") or {}).get(boss)
            if iid:
                it = make_unique(iid)
                if it is not None and it.name not in names:
                    names.append(it.name)
        except Exception:
            pass
    return names


def drop_info(boss, diff):
    """{name: rarity} for possible_drops, so a found item shows in its colour. Heroic loot is blue at the least."""
    from entities.boss_loot import _load_boss_loot_tables
    rar = {d.get("name"): d.get("rarity", "rare") for d in _load_boss_loot_tables().get(boss, [])}
    out = {}
    for name in possible_drops(boss, diff):
        r = rar.get(name, "epic")             # the rest are named epics, tokens and heroic-only pieces
        if diff == "heroic" and r in ("common", "uncommon"):
            r = "rare"
        if diff == "mythic":
            r = "epic"
        out[name] = r
    return out


def drop_item(boss, diff, name):
    """The item `boss` drops as `name` on `diff`, built the way the drop is (heroic: rebuilt at the heroic level), for
    the Atlas's hover card (Kyle, 30 Nov 2026: "allow players to hover over the items to see stats"). None for a token
    or anything else that isn't gear."""
    try:
        from entities.boss_loot import _load_boss_loot_tables, _item_from_def, _heroic as _rebuild
        from world.heroic import item_level_for
        for d in _load_boss_loot_tables().get(boss, []):
            if d.get("name") == name:
                if diff in RAID_TIERS:
                    from world.raid_tiers import tier_def
                    return _item_from_def(tier_def(d, diff))
                if diff == "mythic":
                    from world.mythic import item_level_for as mythic_level, mythic_def
                    return _item_from_def(mythic_def(d, mythic_level(run_of_boss(boss))))
                return _item_from_def(_rebuild(d, item_level_for(run_of_boss(boss)) if diff == "heroic" else None))
        from entities.epic_drops import _pool, _item
        for d in _pool().get("dungeon", []):
            if d.get("boss") == boss and d.get("name") == name:
                return _item(d)
        if diff in ("heroic", "mythic"):
            from world.heroic import rewards
            from world.vendor_stock import make_unique
            iid = (rewards().get("heroic_only") or {}).get(boss)
            it = make_unique(iid) if iid else None
            if it is not None and it.name == name:
                return it
    except Exception as exc:
        print(f"WARNING: atlas couldn't build {name}: {exc}")
    return None


#: names the Atlas shows for a run whose zone name reads oddly on its own (Kyle can rename these)
DISPLAY = {"The Galleon's Weather Deck": "The Galleon"}


def display_name(run):
    return DISPLAY.get(run, run)


def hoard_of(boss):
    """The boss whose table this boss's drops come from, if not his own."""
    from entities.boss_loot import SHARED_HOARD
    return SHARED_HOARD.get(boss)


_HEROIC_ONLY = None


def heroic_only():
    """The bosses that fight only on a heroic run ("heroic_only" in creatures.json; Kyle, 17 Dec 2026: "an extra boss or
    two in Dungeons" on heroic). A normal clear doesn't count them: a normal run never meets them."""
    global _HEROIC_ONLY
    if _HEROIC_ONLY is None:
        try:
            cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
            _HEROIC_ONLY = frozenset(n for n, d in cre.items() if isinstance(d, dict) and d.get("heroic_only"))
        except (OSError, ValueError, KeyError):
            _HEROIC_ONLY = frozenset()
    return _HEROIC_ONLY


def bosses_for(run, diff):
    """A run's bosses on this difficulty: a normal run's leave out the heroic-only ones."""
    bosses = list((run or {}).get("bosses") or [])
    if diff == "mythic":                       # everybody, and the two in the wing
        return bosses + list((run or {}).get("mythic") or [])
    return bosses if diff == "heroic" else [b for b in bosses if b not in heroic_only()]


# ------------------------------------------------------------------ abilities and lore
_ABIL = None
_LORE = None


def ability_text():
    """{boss: {"normal": [{name, text}], "heroic": [...]}, "_rules": {run: [{name, text}]}}"""
    global _ABIL
    if _ABIL is None:
        try:
            _ABIL = json.loads(ABILITIES.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _ABIL = {}
    return _ABIL


def lore():
    """{"dungeons": {run: text}, "bosses": {boss: text}}"""
    global _LORE
    if _LORE is None:
        try:
            _LORE = json.loads(LORE.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _LORE = {}
    return _LORE


def reset_caches():
    global _CAT, _ABIL, _LORE, _HEROIC_ONLY, _RAIDS
    _RAIDS = None
    _CAT = _ABIL = _LORE = _HEROIC_ONLY = None


# ====================================================================== HOOKS (called by the engine; never raise)
def _heroic(engine):
    """A heroic run: the engine's flag, or any boss in the fight spawned heroic. "mythic" on a mythic one."""
    if getattr(engine, "mythic", False):
        return "mythic"
    for e in getattr(engine, "enemies", []) or []:
        if getattr(e, "is_boss", False) and getattr(e, "_raid_tier", None) in RAID_TIERS:
            return e._raid_tier
    return bool(getattr(engine, "heroic", False)) or any(
        getattr(e, "_heroic", False) for e in getattr(engine, "enemies", []) or [] if getattr(e, "is_boss", False))

def on_boss_fight(engine):
    try:
        rec = record()
        for e in getattr(engine, "enemies", []) or []:
            if getattr(e, "is_boss", False) and not getattr(e, "is_summoned", False) and page_of_boss(e.name):
                rec.note_fought(e.name, _heroic(engine))
    except Exception as exc:
        print(f"WARNING: atlas fight hook: {exc}")


def on_ability(engine, caster, ability_name):
    try:
        if getattr(caster, "is_boss", False) and not getattr(caster, "is_summoned", False) and page_of_boss(caster.name):
            record().note_ability(caster.name, ability_name, _heroic(engine))
    except Exception as exc:
        print(f"WARNING: atlas ability hook: {exc}")


def on_mechanic(engine, boss, name):
    """A script's mechanic fired (combat/encounters): the boss it belongs to and the mechanic's name."""
    try:
        if boss is not None and page_of_boss(getattr(boss, "name", "")):
            record().note_ability(boss.name, name, _heroic(engine))
    except Exception as exc:
        print(f"WARNING: atlas mechanic hook: {exc}")


def on_rule(engine, zone, name):
    try:
        run = run_of_zone(zone) if zone else None
        if run is None:
            from world.zone_classification import dungeon_name
            run = run_of_zone(dungeon_name(zone) or "")
        if run:
            record().note_rule(run, name)
    except Exception as exc:
        print(f"WARNING: atlas rule hook: {exc}")


def on_drop(engine, boss, item_name):
    """boss: the boss's name, or the boss."""
    try:
        name = boss if isinstance(boss, str) else getattr(boss, "name", "")
        if page_of_boss(name):
            how = _heroic(engine)
            record().note_drop(name, item_name, False if how in RAID_TIERS else how)
    except Exception as exc:
        print(f"WARNING: atlas drop hook: {exc}")


def on_zone_entered(zone):
    try:
        from world.hidden_zones import registry
        from world.zone_classification import is_dungeon
        if zone in registry() and is_dungeon(zone):
            record().note_discovered(zone)
    except Exception as exc:
        print(f"WARNING: atlas zone hook: {exc}")
