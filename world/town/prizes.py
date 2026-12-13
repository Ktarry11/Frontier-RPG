"""Festival prizes and decor: trophies your town earns at its festivals (sheet FP1,
claude/achievement_mounts_festival_prizes_prompts.md).

Kyle, 12 Dec 2026: "A prize prop for each big festival, and an art sheet for festival prizes and decor", then "give me
art for 1 and 2". Each of the four festival games has a gold, a silver and a bronze trophy for its podium, and a
monument for winning it five times. The decor comes from the festivals themselves. They show under Trophies in build
mode once earned, and they're free, like the legendary set pieces.

What earns each one is read off the town's save as it stands (state.games for the games, state.events_seen for the
events), so nothing extra has to be remembered and earned stays earned.
"""
P = "assets/props/town/"

#: game -> (gold, silver, bronze, monument), by prop id
GAME_PRIZES = {
    "race": ("fp_footrace_gold", "fp_footrace_silver", "fp_footrace_bronze", "fp_footrace_monument"),
    "archery": ("fp_archery_gold", "fp_archery_silver", "fp_archery_bronze", "fp_archery_monument"),
    "cooking": ("fp_cooking_gold", "fp_cooking_silver", "fp_cooking_bronze", "fp_cooking_monument"),
    "lanterns": ("fp_lantern_gold", "fp_lantern_silver", "fp_lantern_bronze", "fp_lantern_monument"),
}
#: lanterns found for silver and bronze (gold is every lantern, which is the game's own win)
LANTERN_SILVER, LANTERN_BRONZE = 7, 4
MONUMENT_WINS = 5

#: id -> (name, height in tiles, what earns it). Heights are the most each stands; the town never draws art taller
#: than its picture allows (34 px a tile).
PRIZES = {
    "fp_footrace_gold": ("Golden Boot", 2, "Win the footrace at the Blossom Fair."),
    "fp_footrace_silver": ("Silver Boot", 2, "Come second in the footrace."),
    "fp_footrace_bronze": ("Bronze Boot", 1.5, "Come third in the footrace."),
    "fp_footrace_monument": ("Finishing Arch", 4, "Win the footrace five times."),
    "fp_archery_gold": ("Golden Bullseye", 2, "Win the archery at the Midsummer Bonfire."),
    "fp_archery_silver": ("Silver Bullseye", 2, "Come second in the archery."),
    "fp_archery_bronze": ("Bronze Bullseye", 1.5, "Come third in the archery."),
    "fp_archery_monument": ("Archer's Sun Pillar", 4, "Win the archery five times."),
    "fp_cooking_gold": ("Golden Ladle", 2, "Win the cooking contest at the Harvest Feast."),
    "fp_cooking_silver": ("Silver Ladle", 2, "Come second in the cooking contest."),
    "fp_cooking_bronze": ("Bronze Ladle", 1.5, "Come third in the cooking contest."),
    "fp_cooking_monument": ("Feast Hearth", 3.5, "Win the cooking contest five times."),
    "fp_lantern_gold": ("Golden Lantern", 2, "Find every lantern on Lantern Night."),
    "fp_lantern_silver": ("Silver Lantern", 2, f"Find {LANTERN_SILVER} lanterns on Lantern Night."),
    "fp_lantern_bronze": ("Bronze Lantern", 1.5, f"Find {LANTERN_BRONZE} lanterns on Lantern Night."),
    "fp_lantern_monument": ("Lantern Tree", 4, "Find every lantern five times."),
    "fp_blossom_arch": ("Blossom Arch", 3, "See a whole spring of festivals in your town."),
    "fp_bonfire_ring": ("Bonfire Ring", 1.5, "See a whole summer of festivals in your town."),
    "fp_feast_table": ("Feast Table", 1.5, "See a whole autumn of festivals in your town."),
    "fp_mask_stand": ("Carnival Mask Stand", 2, "Hold Carnaval in your town."),
    "fp_crown_stand": ("Flower Crown Stand", 2, "Hold the Midsummer Bonfire in your town."),
    "fp_harvest_display": ("Harvest Display", 2.5, "Hold Brewfest in your town."),
    "fp_firework_rack": ("Firework Rack", 1.5, "See New Year's Eve in your town."),
    "fp_champion_statue": ("Champion's Pedestal", 3, "Win all four festival games."),
}
#: decor from the events: one event, or every event of a season
EVENT_DECOR = {
    "fp_mask_stand": ("carnaval",), "fp_crown_stand": ("midsummer_bonfire",), "fp_harvest_display": ("brewfest",),
    "fp_firework_rack": ("new_years_eve",),
    "fp_blossom_arch": ("blossom_fair", "paddys_crawl", "carnaval"),
    "fp_bonfire_ring": ("midsummer_bonfire", "fishing_derby", "karaoke_night"),
    "fp_feast_table": ("harvest_feast", "brewfest", "night_of_masks"),
}


def _records(state, game):
    return [d[game] for d in (getattr(state, "games", None) or {}).values() if isinstance(d, dict) and game in d]


def _lanterns_found(rec):
    return len(rec.get("found") or []) if rec.get("place") != 1 else max(len(rec.get("found") or []), 10)


def best_place(state, game):
    """Your best finish at a game: 1, 2, 3, or None. The lantern hunt places by how many you found."""
    best = None
    for rec in _records(state, game):
        if game == "lanterns":
            n = _lanterns_found(rec)
            p = 1 if rec.get("place") == 1 else 2 if n >= LANTERN_SILVER else 3 if n >= LANTERN_BRONZE else None
        else:
            p = rec.get("place")
        if p in (1, 2, 3) and (best is None or p < best):
            best = p
    return best


def wins(state, game):
    return sum(1 for rec in _records(state, game) if rec.get("place") == 1)


def earned(pid, state):
    """Has the town earned this prize?"""
    for game, ids in GAME_PRIZES.items():
        if pid in ids:
            k = ids.index(pid)
            if k == 3:
                return wins(state, game) >= MONUMENT_WINS
            b = best_place(state, game)
            # a gold finish also earns the silver and bronze, so the set is whole
            return b is not None and b <= k + 1
    if pid == "fp_champion_statue":
        return all(wins(state, g) >= 1 for g in GAME_PRIZES)
    if pid in EVENT_DECOR:
        seen = set(getattr(state, "events_seen", None) or [])
        return all(e in seen for e in EVENT_DECOR[pid])
    return False


def prize_for(game, place):
    """The trophy a podium finish sends, by id, or None."""
    ids = GAME_PRIZES.get(game)
    return ids[place - 1] if ids and place in (1, 2, 3) else None


def items():
    """Catalog entries for the Trophies tab (world/town/catalog.py)."""
    return {pid: {"id": pid, "name": name, "sprite": P + f"{pid}.png", "height": h, "solid": 0.3, "tab": "trophies",
                  "style": None, "mirror": True, "prize": True, "earn": how}
            for pid, (name, h, how) in PRIZES.items()}
