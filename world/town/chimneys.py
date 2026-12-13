"""Chimney smoke in your town (Kyle's friend's review, 12 Dec 2026: "chimney smoke, lanterns at night").

Every town building whose picture has a chimney has the top of it marked here, as a share of the picture's width and
height (read off the art: tools rough-marked by eye, then snapped to the topmost pixel of the stack). NOT EVERY CHIMNEY SMOKES (Kyle, 12 Dec 2026: "Not every building gets a chimney or that'd be a lot of smoke pollution").
Smoke means somebody's fire is lit, so:
  * a home smokes only while a settler or townsperson lives there and is at home (early morning, evening and night); empty homes
    are cold, and the manor smokes in the evening;
  * the fire trades (smithy, bakery, cookhouse, smokehouse, brewery, alchemist) smoke in working hours;
  * an inn smokes in the evening;
  * nothing else does, whatever its picture has on the roof.
A building smokes from one stack (its tallest), a little harder in winter. A mirrored building's chimney is mirrored
with it. Buildings going up and plans don't smoke.

The smoke is drawn by ui/tilemap_renderer.py right after the building, so anything standing in front still covers it.
"""
import math

#: item id -> [(x, y)] chimney tops, shares of the picture
CHIMNEYS = {
    "cabin": [(0.638, 0.197)],
    "house": [(0.369, 0.019), (0.691, 0.019)],
    "manor": [(0.33, 0.2), (0.609, 0.17)],
    "inn_timber": [(0.718, 0.0)],
    "inn_stone": [(0.252, 0.049), (0.767, 0.0)],
    "inn_orcish_troll": [(0.246, 0.167), (0.758, 0.009)],
    "inn_frost_hewn": [(0.63, 0.168)],
    "farm_orcish_troll": [(0.665, 0.005)],
    "smithy_timber": [(0.636, 0.02)],
    "smithy_elven": [(0.616, 0.022)],
    "smithy_frost_hewn": [(0.462, 0.012)],
    "smithy_adobe": [(0.619, 0.006)],
    "home_stone_1": [(0.764, 0.005)],
    "home_stone_2": [(0.511, 0.005)],
    "home_stone_3": [(0.732, 0.0)],
    "home_stone_4": [(0.479, 0.004), (0.155, 0.146)],
    "home_adobe_1": [(0.684, 0.022)],
    "home_adobe_2": [(0.708, 0.005)],
    "home_adobe_4": [(0.568, 0.0)],
    "home_stilted_1": [(0.801, 0.0)],
    "home_stilted_4": [(0.634, 0.0)],
    "home_frost_1": [(0.7, 0.0)],
    "home_frost_2": [(0.367, 0.072), (0.709, 0.0)],
    "home_frost_3": [(0.405, 0.046), (0.646, 0.004)],
    "home_frost_4": [(0.629, 0.004), (0.177, 0.116)],
    "home_elven_1": [(0.573, 0.03)],
    "home_timber_1": [(0.692, 0.005)],
    "home_timber_3": [(0.639, 0.0)],
    "home_timber_4": [(0.701, 0.013)],
    "alchemist_lab": [(0.687, 0.2)],
    "tailor_loft": [(0.597, 0.005)],
    "tannery": [(0.64, 0.0)],
    "carpenter": [(0.643, 0.0)],
    "engineer_shop": [(0.31, 0.19)],
    "jeweller": [(0.679, 0.005)],
    "rune_yard": [(0.272, 0.074)],
    "cookhouse": [(0.663, 0.167)],
    "smokehouse": [(0.608, 0.167)],
    "hunting_lodge": [(0.446, 0.0)],
    "bakery": [(0.667, 0.009)],
    "brewery": [(0.633, 0.004)],
    "barracks": [(0.828, 0.09)],
    "bathhouse": [(0.731, 0.131)],
    "healer_house": [(0.717, 0.03)],
    "um_cottage": [(0.629, 0.03)],
    "um_house": [(0.693, 0.0)],
    "um_inn": [(0.644, 0.05)],
}

#: puffs in the air per chimney at once, and how long one takes to rise and fade (seconds)
PUFFS = 8
LIFE = 4.5
#: how high a puff rises and how far the wind takes it, in tiles
RISE = 2.6
DRIFT = 0.9
#: winter fires burn harder
WINTER = 1.35


#: which fires burn when, by market hour: (from, until)
WORK = (6, 17)
EVENING = (17, 24)
FIRE_TRADES = ("smithy", "bakery", "cookhouse", "smokehouse", "brewery", "alchemist_lab")


def top(item_id, mirror=False):
    """The one stack that smokes: the tallest. None if the picture has no chimney."""
    spots = CHIMNEYS.get(item_id)
    if not spots:
        return None
    x, y = min(spots, key=lambda p: p[1])
    return (1.0 - x, y) if mirror else (x, y)


def _within(hour, span):
    return span[0] <= hour < span[1]


def smokes(rec, hour, state=None):
    """Is this placed building's fire lit at this market hour?"""
    item = rec["item"]
    if item not in CHIMNEYS:
        return False
    from world.town.works import status
    if status(rec) != "done":
        return False
    from world.town.catalog import kind_of
    kind = kind_of(item)
    from world.town.house import is_house
    if item == "manor" or is_house(rec, state):
        return _within(hour, EVENING)          # your own house, the manor or not, has its fire lit of an evening
    from world.town.settlers import is_home
    if is_home(item):
        from world.town.state import get_town
        t = state or get_town()
        who = [rid for rid, s in t.settlers.items() if s["home"] == rec["uid"]]
        if any(f["home"] == rec["uid"] for f in t.folk):      # townsfolk are home outside working hours
            from world.town.townsfolk import WORK as FOLK_WORK
            if not _within(hour, FOLK_WORK):
                return True
        if not who:
            return False
        from world.town.settlers import place_of
        from world.town.works import now
        at = int(float(now()) // 24) * 24.0 + float(hour)
        return any(place_of(rid, at, t)[1] == "home" and rid not in t.errands for rid in who)
    if kind in FIRE_TRADES or item in FIRE_TRADES:
        return _within(hour, WORK)
    if kind == "inn":
        return _within(hour, EVENING)
    return False


def puffs(seconds, seed=0, season=None):
    """[(dx, dy, radius, alpha)] for one chimney at this moment: offsets from the chimney top in tiles (dy up is
    negative), radius in tiles, alpha 0 to 255."""
    out = []
    life = LIFE / (WINTER if season == "winter" else 1.0)
    strength = WINTER if season == "winter" else 1.0
    for i in range(PUFFS):
        p = (seconds / life + i / PUFFS + (seed % 97) / 97.0) % 1.0
        wobble = math.sin((p * 2.2 + i * 0.7 + seed) * math.pi) * 0.08
        dx = p * DRIFT + wobble
        dy = -p * RISE * strength
        r = 0.22 + 0.55 * p
        fade_in = min(1.0, p * 6.0)
        a = int(170 * fade_in * (1.0 - p) ** 1.2)
        if a > 2:
            out.append((dx, dy, r, a))
    return out


_LIT = {"key": None, "lit": {}}


def lit(state=None):
    """{placed uid: (x, y) chimney top} for every fire lit right now. Kept until the market clock moves a tenth of an
    hour or the town changes, because the renderer asks every frame."""
    from world.town.state import get_town
    from world.town.works import now
    t = state or get_town()
    when = float(now())
    key = (round(when, 1), id(t), t._next_uid, len(t.placed), tuple(sorted(t.settlers)), tuple(sorted(t.errands)), len(t.folk),
           sum(1 for r in t.placed if r.get("plan") or r.get("done_at") is not None))
    if _LIT["key"] != key:
        hour = when % 24.0
        out = {}
        for r in t.placed:
            if smokes(r, hour, t):
                from world.town.catalog import get
                it = get(r["item"]) or {}
                spot = top(r["item"], bool(r.get("mirror") and it.get("mirror", True)))
                if spot is not None:
                    out[r["uid"]] = spot
        _LIT["key"], _LIT["lit"] = key, out
    return _LIT["lit"]
