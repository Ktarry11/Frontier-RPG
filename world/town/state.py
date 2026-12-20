"""Your town's state, saved with the character (claude/unmapped_town_design.md).

One town per character, held here and written into the save's "world" block beside the secrets and cutscenes
(core/save_system.py). Nothing here draws anything: world/town/town_map.py turns this into a map.

LAND is in chunks of CHUNK x CHUNK tiles, keyed by chunk coordinates that can go negative, because the land grows
outward in every direction and never stops (Kyle: "No limit"). The first clearing is the 3 x 3 chunks round (0, 0).
Everything placed is kept in WORLD tiles (chunk * CHUNK + offset), so the map can grow without anything moving.
"""

CHUNK = 12
#: The first clearing: 3 x 3 chunks round the middle.
START_CHUNKS = [(cx, cy) for cy in (-1, 0, 1) for cx in (-1, 0, 1)]
#: Where the first tent goes, and the waystone home (world tiles).
TENT_AT = (-3, -4)
WAYSTONE_AT = (2, 2)
GATE_AT = (-8, 12)


class TownState:
    def __init__(self):
        self.reset()

    def reset(self):
        #: the deed has come (the level 25 letter); until then the capitals' waystones are cold
        self.deed = False
        #: the biome chosen at founding (world/town/biomes.py), None until founded
        self.biome = None
        #: what the town is called (the player can rename it later)
        self.name = "The Claim"
        #: open land, as a set of chunk coordinates
        self.chunks = set()
        #: everything placed, in world tiles: [{"uid", "item", "x", "y", "rot"}]
        self.placed = []
        self._next_uid = 1
        #: where the waystone home sends you back to: (zone, x, y) of the capital you came from
        self.return_to = None
        #: build mode's quick bar: the last things placed, and the ones starred
        self.recent = []
        self.favourites = []
        #: chunks being cleared: {"cx,cy": market hour it's done} (world/town/works.py)
        self.clearing = {}
        #: props bought with Charted Fragments; once bought, placed freely
        self.unlocked = []
        #: what's happened in town since you were last there (finished buildings, cleared land)
        self.news = []
        #: recruits living in town: {rid: {"home": uid, "since": market hour, "met": bool, "said": n}}
        #: (world/town/settlers.py)
        self.settlers = {}
        #: warm recruits who've already written asking to move in
        self.asked = []
        #: settlers out on errands: {rid: {"kind", "back_at", "chunk"?}} (world/town/errands.py)
        self.errands = {}
        #: the highest rank the town has reached, so each rank's land opens once (world/town/rank.py)
        self.rank_reached = 0
        #: the last market day rent was paid (world/town/rent.py); -1 until the town starts counting
        self.rent_day = -1
        #: the last market day the working buildings made their goods (world/town/production.py)
        self.made_day = -1
        #: a rank-up celebration: {"rank": r, "day": market day or None until it's set} (world/town/festival.py)
        self.festival = None
        #: the last market week a travelling merchant was announced (world/town/visitors.py)
        self.visitor_week = -1
        #: what the travelling merchant has sold this week: {"merchant id:week": {material id: n}}
        self.merchant_sold = {}
        #: the market day the land was claimed; the town's calendar (seasons, years, events) counts from it
        self.start_day = None
        #: the last market day the town was told who'd come to look round (world/town/guests.py)
        self.guest_day = -1
        #: townsfolk who've moved in (world/town/townsfolk.py): [{id, trade, surname, adult, home, since}]
        self.folk = []
        self.folk_next = 1
        #: a townsperson looking round today ({..., "day": d}), and the last day one was sent
        self.folk_caller = None
        self.folk_day = -1
        #: trainers the town has already been told about (world/town/trainers.py)
        self.trainers_told = []
        #: the last faction whose envoy was in town (world/town/visitors.last_envoy)
        self.envoy_last = None
        #: factions whose envoys have visited: their banners are in build mode (world/town/catalog.BANNERS)
        self.envoys_seen = []
        self.raids_won = 0             # for the fantasy meadows (world/town/roads.py FANTASY)
        self.seasons_seen = 0
        self.covers_earned = []        # fantasy meadows earned (world/town/roads.py FANTASY)
        #: the last week an envoy was announced, and the last day their faction's standing was raised
        self.envoy_week = -1
        self.envoy_day = -1
        #: painted road, {"x,y" world tile: surface id} (world/town/roads.py)
        self.roads = {}
        #: the last market day a season's festival was planned (world/town/seasons.py)
        self.season_day = -1
        self.event_day = -1           # the last market day an event was planned for (world/town/seasons.plan)
        #: the festival games (world/town/games.py): {"<market day>": {game: {"score", "place", ...}}}, and the wins
        self.games = {}
        #: your best ever at each festival game, wherever you played it (your town or a friend's, co-op):
        #: {game: {"score", "shown", "where", "seconds"?}} (world/town/games.note_best)
        self.game_bests = {}
        self.events_seen = []          # every event held in town, by id (world/town/prizes.py festival decor)
        #: furniture you've placed inside buildings (world/town/interiors.py): {"<uid>": [{"id", "prop", "x", "y"}]}
        self.interiors = {}
        #: walls you've built inside rooms to split them up: {"<room key>": [[x, y], ...]}
        self.interior_walls = {}
        #: a raid waiting at the edge of town, the last day one came and was rolled for, and happiness knocks
        #: (world/town/raids.py)
        #: YOUR HOUSE (world/town/house.py): which placed building it is, its cellar (a Bank's save), and the last
        #: market day the party slept in it
        #: THE UNMAPPED (world/unmapped/run.py): deepest depth per track, runs, the gate's waiting things, recent runs
        self.unmapped = {}
        self.house_uid = None
        self.cellar = None
        self.slept_day = -1
        self.raid = None
        self.raid_last = -100
        self.raid_rolled = -1
        self.mood_hits = []
        self.mood_lifts = {}            # Settler's Charm (world/unmapped/run.py): rid -> {"points", "until"}

    @property
    def founded(self):
        return self.biome is not None

    def found(self, biome_id):
        """Found the town: the first clearing opens and the first tent goes up."""
        self.biome = biome_id
        self.chunks = set(START_CHUNKS)
        # the town's calendar starts the day you claim the land: spring, day 1, year 1 (Kyle, 18 Dec 2026)
        if getattr(self, "start_day", None) is None:
            from world.town.works import now
            self.start_day = int(now() // 24)
        self.rank_reached = max(self.rank_reached, 1)
        if not any(p["item"] == "first_tent" for p in self.placed):
            self.place("first_tent", *TENT_AT)
        self._ensure_waystone()
        # the way into the Unmapped stands from the first day, so people know it's there; it moves like anything else
        # (Kyle, 18 Dec 2026). Only a new town gets one: an old town is never handed a building it didn't place.
        if not any(p["item"] == "unmapped_gate" for p in self.placed):
            self.place("unmapped_gate", *GATE_AT)

    def _ensure_waystone(self):
        """Your waystone is a placed thing you can move (an older save's town gets one where it always stood)."""
        if self.biome is not None and not any(p["item"] == "waystone" for p in self.placed):
            self.place("waystone", *WAYSTONE_AT)

    def waystone_at(self):
        """Where your waystone stands now (world tiles, the middle of its base)."""
        rec = next((p for p in self.placed if p["item"] == "waystone"), None)
        return (rec["x"], rec["y"]) if rec is not None else WAYSTONE_AT

    def place(self, item_id, x, y, rot=0):
        rec = {"uid": self._next_uid, "item": item_id, "x": int(x), "y": int(y), "rot": int(rot) % 4}
        self._next_uid += 1
        self.placed.append(rec)
        return rec

    def remove(self, uid):
        before = len(self.placed)
        self.placed = [p for p in self.placed if p["uid"] != uid]
        return len(self.placed) != before

    def is_open(self, wx, wy):
        return (wx // CHUNK, wy // CHUNK) in self.chunks

    def bounds(self):
        """(min_cx, min_cy, max_cx, max_cy) of the open land."""
        xs = [c[0] for c in self.chunks] or [0]
        ys = [c[1] for c in self.chunks] or [0]
        return min(xs), min(ys), max(xs), max(ys)

    # ------------------------------------------------------------------ save
    def to_dict(self):
        return {"deed": self.deed, "biome": self.biome, "name": self.name,
                "chunks": sorted([list(c) for c in self.chunks]), "placed": [dict(p) for p in self.placed],
                "next_uid": self._next_uid, "return_to": list(self.return_to) if self.return_to else None,
                "recent": list(self.recent), "favourites": list(self.favourites), "clearing": dict(self.clearing),
                "unlocked": list(self.unlocked), "news": list(self.news),
                "settlers": {k: dict(v) for k, v in self.settlers.items()}, "asked": list(self.asked),
                "errands": {k: dict(v) for k, v in self.errands.items()},
                "rank_reached": self.rank_reached, "rent_day": self.rent_day, "made_day": self.made_day,
                "festival": dict(self.festival) if self.festival else None, "visitor_week": self.visitor_week, "start_day": self.start_day,
                "merchant_sold": {k: dict(v) for k, v in (self.merchant_sold or {}).items()},
                "envoy_week": self.envoy_week, "envoy_day": self.envoy_day, "roads": dict(self.roads),
                "season_day": self.season_day, "event_day": self.event_day, "raid": dict(self.raid) if self.raid else None,
                "raid_last": self.raid_last, "raid_rolled": self.raid_rolled,
                "mood_hits": [dict(h) for h in self.mood_hits],
                "mood_lifts": {k: dict(v) for k, v in (self.mood_lifts or {}).items()}, "guest_day": self.guest_day,
                "folk": [dict(f) for f in self.folk], "folk_next": self.folk_next,
                "folk_caller": dict(self.folk_caller) if self.folk_caller else None, "folk_day": self.folk_day, "trainers_told": list(self.trainers_told), "envoy_last": self.envoy_last, "envoys_seen": list(self.envoys_seen), "raids_won": self.raids_won, "seasons_seen": self.seasons_seen, "covers_earned": list(self.covers_earned),
                "games": {k: dict(v) for k, v in self.games.items()},
                "game_bests": {k: dict(v) for k, v in self.game_bests.items()},
                "events_seen": list(self.events_seen),
                "interiors": {k: [dict(p) for p in v] for k, v in self.interiors.items()},
                "interior_walls": {k: [list(w) for w in v] for k, v in self.interior_walls.items()},
                "house_uid": self.house_uid, "unmapped": dict(self.unmapped), "cellar": self.cellar, "slept_day": self.slept_day}

    def load_dict(self, d):
        self.reset()
        d = d or {}
        self.deed = bool(d.get("deed", False))
        self.biome = d.get("biome")
        self.name = d.get("name") or "The Claim"
        self.chunks = {tuple(c) for c in d.get("chunks") or []}
        self.placed = [dict(p) for p in d.get("placed") or []]
        self._next_uid = int(d.get("next_uid") or (max((p["uid"] for p in self.placed), default=0) + 1))
        rt = d.get("return_to")
        self.return_to = tuple(rt) if rt else None
        self.recent = list(d.get("recent") or [])
        self.favourites = list(d.get("favourites") or [])
        self.clearing = dict(d.get("clearing") or {})
        self.unlocked = list(d.get("unlocked") or [])
        self.news = list(d.get("news") or [])
        self.settlers = {k: dict(v) for k, v in (d.get("settlers") or {}).items()}
        self.asked = list(d.get("asked") or [])
        self.errands = {k: dict(v) for k, v in (d.get("errands") or {}).items()}
        self.rank_reached = int(d.get("rank_reached") or 0)
        self.rent_day = int(d.get("rent_day", -1))
        self.made_day = int(d.get("made_day", -1))
        self.festival = dict(d["festival"]) if d.get("festival") else None
        self.visitor_week = int(d.get("visitor_week", -1))
        self.start_day = d.get("start_day")
        if self.start_day is None and d.get("biome"):
            # a town from before the calendar counted from its claiming starts its calendar now
            try:
                from world.town.works import now
                self.start_day = int(now() // 24)
            except Exception:                 # noqa: BLE001
                self.start_day = 0
        self.merchant_sold = {k: dict(v) for k, v in (d.get("merchant_sold") or {}).items()}
        self.envoy_week = int(d.get("envoy_week", -1))
        self.envoy_day = int(d.get("envoy_day", -1))
        self.roads = {str(k): str(v) for k, v in (d.get("roads") or {}).items()}
        self.season_day = int(d.get("season_day", -1))
        self.event_day = int(d.get("event_day", -1))
        self.raid = dict(d["raid"]) if d.get("raid") else None
        self.raid_last = int(d.get("raid_last", -100))
        self.raid_rolled = int(d.get("raid_rolled", -1))
        self.mood_hits = [dict(h) for h in d.get("mood_hits") or []]
        self.mood_lifts = {k: dict(v) for k, v in (d.get("mood_lifts") or {}).items()}
        self._ensure_waystone()
        self.guest_day = int(d.get("guest_day", -1))
        self.folk = [dict(f) for f in d.get("folk") or []]
        self.folk_next = int(d.get("folk_next") or (max((f["id"] for f in self.folk), default=0) + 1))
        self.folk_caller = dict(d["folk_caller"]) if d.get("folk_caller") else None
        self.folk_day = int(d.get("folk_day", -1))
        self.trainers_told = list(d.get("trainers_told") or [])
        self.envoy_last = d.get("envoy_last")
        self.envoys_seen = list(d.get("envoys_seen") or [])
        self.raids_won = int(d.get("raids_won") or 0)
        self.seasons_seen = int(d.get("seasons_seen") or 0)
        self.covers_earned = list(d.get("covers_earned") or [])
        self.games = {str(k): dict(v) for k, v in (d.get("games") or {}).items()}
        self.game_bests = {str(k): dict(v) for k, v in (d.get("game_bests") or {}).items()}
        self.events_seen = list(d.get("events_seen") or [])
        self.interiors = {str(k): [dict(p) for p in v] for k, v in (d.get("interiors") or {}).items()}
        self.interior_walls = {str(k): [list(w) for w in v] for k, v in (d.get("interior_walls") or {}).items()}
        self.house_uid = d.get("house_uid")
        self.unmapped = dict(d.get("unmapped") or {})
        self.cellar = d.get("cellar")
        self.slept_day = int(d.get("slept_day", -1))


_TOWN = None

# A FRIEND'S TOWN (co-op, claude/coop_design.md #17). While you visit, get_town() answers with a copy of their town,
# sent over by their game, so the map, the buildings, their insides, the townsfolk and the shops are all the town's
# own code showing their town, exactly as they see it. Nothing of yours is touched: the save, your town's quests,
# achievements and your town's ticking all go through own_town(), and the copy is thrown away when you leave.
_VISIT = None        # {"state": TownState, "owner": name, "pid": peer id, "offset": their clock - yours, "back": (zone, x, y)}


def get_town():
    if _VISIT is not None:
        return _VISIT["state"]
    return own_town()


def own_town():
    """Your own town, even while you're visiting a friend's."""
    global _TOWN
    if _TOWN is None:
        _TOWN = TownState()
    return _TOWN


def visiting():
    """The visit you're on ({"owner", "pid", "offset", "back", "state"}), or None in your own world."""
    return _VISIT


def start_visit(data, owner, pid=None, offset=0.0, back=None):
    """Stand in a friend's town: `data` is their TownState.to_dict(). Anything there that would change the town for
    real (a raid on its walls) is left out of the copy."""
    global _VISIT
    t = TownState()
    t.load_dict(data)
    t.raid = None
    t.games = {}           # the owner's goes at the festival games are theirs: a visitor gets their own (world/town/games)
    t.game_bests = {}
    _VISIT = {"state": t, "owner": str(owner), "pid": pid, "offset": float(offset or 0.0), "back": back}
    return t


def end_visit():
    """Back to your own town. Returns the visit that ended (or None)."""
    global _VISIT
    v, _VISIT = _VISIT, None
    return v


def reset_town():
    """A new character starts with no town (and isn't visiting anybody's)."""
    end_visit()
    own_town().reset()
    return own_town()
