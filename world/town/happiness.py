"""How happy your settlers are (claude/unmapped_town_design.md, section 4).

Kyle: settlers have "real happiness. It rises with their home and favourite spots, the town growing, and who lives
near them (neighbours they like versus rivals). Low happiness means worse errand hauls, complaints with a hint at why,
and lower rent." And from the Unmapped section: going deeper "never affects happiness".

It isn't stored. It's worked out fresh from the town as it stands, so building the thing they're missing fixes it
straight away, and nothing you do can leave a settler stuck unhappy.

    BASE                         45   (Kyle: starting neutral is fine, so a new settler in a cabin is content)
    their home                   cottage +4, cabin +5, family house +6, house or two-storey +10, large house +14
                                 (bigger homes, happier settlers; the manor is yours alone)
    the inn                      +8   (they all spend their evenings there, world/town/settlers.DAY)
    a market stall               +5   (and their middays)
    a well                       +3
    expectations                 a growing town is expected to have these: from rank 3 no inn costs -12,
                                 from rank 4 no market -8, from rank 5 no well -5
    their favourite work         +6   if a kind of building their class likes is standing (production.FITS)
    comforts                     a bakery, brewery, bathhouse, healer's house, schoolhouse, shrine, bandstand,
                                 stage, festival pavilion, gazebo, apiary or sparring ring, each counted once
                                 (COMFORTS), up to +12
    the town growing             +2 a rank, up to +16
    neighbours they like         +5 each living within NEAR tiles, up to +10
    neighbours who grate         -8 each living within NEAR tiles

BANDS. Under 30 they're miserable, under 45 unhappy, under 65 content, and happy above that. Miserable and unhappy
settlers pay less rent and bring back smaller hauls (SHARE), and when you visit an unhappy settler at home, every
other visit they'll tell you what's wrong (data/town/moods.json). Content and happy settlers pay in full. Being happy
never pays more than the cap, because rent and hauls must never beat the open world.
"""
import json
from pathlib import Path

from world.town.state import get_town

BASE = 45
HOME = {"cabin": 5, "house": 10}
#: round-2 homes by size: a bigger home, a happier settler (Kyle, 12 Dec 2026)
HOME_SIZE = {1: 4, 2: 6, 3: 10, 4: 14}


def home_points(item_id):
    if item_id in HOME:
        return HOME[item_id]
    from world.town.catalog import get
    return HOME_SIZE.get((get(item_id) or {}).get("size"), 5)
PLACES = {"inn": 8, "market": 5, "well": 3}
#: as the town grows, people start to expect these: from this rank on, not having one costs MISSING points
EXPECT = {"inn": 3, "market": 4, "well": 5}
MISSING = {"inn": 12, "market": 8, "well": 5}
FAVOURITE = 6
#: comforts: things that make a town a nicer place to live, each kind counted once, up to COMFORT_CAP in all
COMFORTS = {"bakery": 3, "brewery": 3, "bathhouse": 3, "healer_house": 3, "schoolhouse": 2, "shrine": 2,
            "bandstand": 2, "stage": 2, "festival_pavilion": 2, "gazebo": 1, "apiary": 1, "sparring_ring": 1}
COMFORT_CAP = 12
PER_RANK, RANK_CAP = 2, 16
LIKE, LIKE_CAP = 5, 10
GRATE = -8
NEAR = 24

BANDS = ((30, "miserable"), (45, "unhappy"), (65, "content"), (101, "happy"))
SHARE = {"miserable": 0.7, "unhappy": 0.85, "content": 1.0, "happy": 1.0}

DATA = Path(__file__).resolve().parents[2] / "data" / "town" / "moods.json"
_LINES = None


def mood_lines():
    global _LINES
    if _LINES is None:
        try:
            _LINES = json.loads(DATA.read_text(encoding="utf-8")).get("hints", {})
        except (OSError, ValueError):
            _LINES = {}
    return _LINES


def _kinds_standing(t):
    from world.town.catalog import kind_of
    from world.town.works import status
    return {kind_of(r["item"]) for r in t.placed if status(r) == "done"}


def _pairs():
    try:
        return json.loads((DATA.parents[1] / "npcs" / "bonds.json").read_text(encoding="utf-8")).get("pairs", [])
    except (OSError, ValueError):
        return []


def _neighbours(rid, t):
    """(liked, grating) settlers living within NEAR tiles of rid's home."""
    from world.town.settlers import home_of
    mine = home_of(rid, t)
    if mine is None:
        return [], []
    liked, grating = [], []
    for p in _pairs():
        other = p["b"] if p.get("a") == rid else p["a"] if p.get("b") == rid else None
        if other is None or other not in t.settlers:
            continue
        theirs = home_of(other, t)
        if theirs is None or abs(theirs["x"] - mine["x"]) + abs(theirs["y"] - mine["y"]) > NEAR:
            continue
        (grating if p.get("feel") == "grate" else liked).append(other)
    return liked, grating


def parts(rid, state=None):
    """[(reason, points)] behind a settler's happiness, so the overview and the hints can say why."""
    from world.town.rank import rank
    from world.town.settlers import home_of
    from world.town.production import FITS, _class_of
    t = state or get_town()
    out = [("base", BASE)]
    home = home_of(rid, t)
    if home is not None:
        out.append(("home", home_points(home["item"])))
    standing = _kinds_standing(t)
    r = rank(t)
    for kind, pts in PLACES.items():
        out.append((kind, pts if kind in standing else -MISSING[kind] if r >= EXPECT[kind] else 0))
    likes = FITS.get(_class_of(rid) or "", [])
    if likes:
        # any of the kinds they like counts, not only the first (Kyle, 18 Dec 2026: "everyone just says no work in town
        # all the time")
        out.append(("favourite", FAVOURITE if any(k in standing for k in likes) else 0))
    out.append(("comforts", min(COMFORT_CAP, sum(p for k, p in COMFORTS.items() if k in standing))))
    out.append(("rank", min(RANK_CAP, PER_RANK * r)))
    from world.town.works import now as _now
    today = int(float(_now()) // 24)
    knocks = sum(int(h["points"]) for h in getattr(t, "mood_hits", []) if int(h["until"]) >= today)
    if knocks:
        out.append(("raid", knocks))           # shaken or unsettled by a raid (world/town/raids.py)
    charm = (getattr(t, "mood_lifts", None) or {}).get(rid)
    if charm and int(charm.get("until", -1)) >= today:
        out.append(("charm", int(charm["points"])))   # Settler's Charm: back from the Unmapped (world/unmapped)
    from world.town.events import mood as _event_mood
    lift = _event_mood(t)
    if lift:
        out.append(("festival", lift))        # a festival, a smaller event or a rank-up party today (events.py)
    liked, grating = _neighbours(rid, t)
    out.append(("liked", min(LIKE_CAP, LIKE * len(liked))))
    if grating:
        out.append(("grating", GRATE * len(grating)))
    return out


def score(rid, state=None):
    return max(0, min(100, sum(p for _r, p in parts(rid, state))))


def band(rid, state=None):
    s = score(rid, state)
    return next(name for top, name in BANDS if s < top)


def share(rid, state=None):
    """What share of their rent and errand haul an unhappy settler still brings in."""
    return SHARE[band(rid, state)]


def town_share(state=None):
    """Settlers' rent weight: the sum of everyone's share (a town of happy settlers counts each as one)."""
    t = state or get_town()
    return sum(share(rid, t) for rid in t.settlers)


def worst(rid, state=None):
    """The thing most worth fixing for this settler, as a hint key, or None if nothing's missing."""
    from world.town.production import FITS, _class_of
    t = state or get_town()
    got = dict(parts(rid, t))
    if got.get("grating", 0) < 0:
        return "rival"
    for kind in PLACES:                       # what a town this size is expected to have comes first
        if got.get(kind, 0) < 0:
            return kind
    if got.get("inn", 0) <= 0:
        return "inn"
    if got.get("home", 0) < HOME["house"]:
        return "cabin"                       # wants a bigger home
    if got.get("market", 0) <= 0:
        return "market"
    if "favourite" in got and got["favourite"] == 0:
        likes = FITS.get(_class_of(rid) or "", [])
        return f"work_{likes[0]}" if likes else None
    if got.get("well", 0) <= 0:
        return "well"
    if got.get("rank", 0) < RANK_CAP:
        return "small"
    return None


def complaint(rid, state=None):
    """A hint line for an unhappy settler, or None if they're content."""
    t = state or get_town()
    if band(rid, t) not in ("unhappy", "miserable"):
        return None
    key = worst(rid, t)
    if not key:
        return None
    own = _own_line(rid, key, t)
    if own:
        return own
    pool = mood_lines().get(key, [])
    if not pool:
        return None
    s = t.settlers.get(rid) or {}
    return pool[int(s.get("said", 0)) % len(pool)]


#: the settler's own complaint for a hint key, in data/town/settlers.json "complain" (their own voice)
OWN_KEY = {"cabin": "home"}


def _own_line(rid, key, t):
    """This settler's own complaint, in their own voice, or None if theirs isn't written yet. The rival line names
    the neighbour who grates, and the work line names the building they'd like."""
    from world.town.settlers import lines
    own = (lines().get(rid) or {}).get("complain") or {}
    if key.startswith("work_"):
        text = own.get("work")
        what = WANTS.get(key, "").replace("wants ", "", 1)
        return text.replace("{building}", what) if text and what else None
    text = own.get(OWN_KEY.get(key, key))
    if not text:
        return None
    if "{name}" in text:
        _liked, grating = _neighbours(rid, t)
        if not grating:
            return None
        from world.bond_manager import get_bond_manager
        who = get_bond_manager().name_of(sorted(grating)[0]) or "them"
        text = text.replace("{name}", who.split()[0])
    return text


#: what the overview says an unhappy settler is missing (the same order as worst())
WANTS = {"rival": "a neighbour grates", "inn": "wants an inn", "cabin": "wants a house", "market": "wants a market",
         "well": "wants a well", "small": "wants the town to grow", "work_sawmill": "wants a sawmill",
         "work_quarry": "wants a quarry", "work_farm": "wants a farm", "work_smithy": "wants a smithy",
         "work_dock": "wants a dock", "work_mine": "wants a mine", "work_woodcutter": "wants a woodcutter's yard",
         "work_workshop": "wants a workshop", "work_tailor_loft": "wants a tailor's loft"}

WORDS = {"miserable": "miserable", "unhappy": "unhappy", "content": "content", "happy": "happy"}
COLOURS = {"miserable": (220, 110, 100), "unhappy": (225, 170, 110), "content": (190, 200, 170),
           "happy": (150, 215, 150)}
