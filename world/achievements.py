"""Achievements, in the Collection (Kyle, 12 Dec 2026: "So we need a wild amount of achievements at some point. We can
get titles, set pieces, unique mounts, collectibles etc", "Achievement can be under collection tab", and for a
zone's set piece: "if a zone has 100 quests, only 80 need to be done").

ACCOUNT-WIDE, like the rest of the Collection: once any character earns one it's earned for good, kept in the
Collection's own file (entities/account_collection.py) as "ach:<id>". Progress is read from whoever is playing.

WHAT THERE IS (all built here from the game's own data, so new zones, dungeons and professions bring their own):
  * every zone with at least ZONE_MIN quests: its stories at 80% of them (ZONE_SHARE), and all of them. The first
    earns the zone's legendary set piece for your town, the second its second piece where it has one
    (tools/build_legendary_setpieces.py, data/achievements/zones.json);
  * the stories counted across the world, with titles;
  * levels, every profession's four ranks, every dungeon cleared on normal and on heroic, friends and the Sworn, Exalted
    factions, the Collection itself, and the town: its rank, settlers, buildings, raids, years, festival games,
    furniture and walls.
Rewards are titles (Collection title entries made here, merged into world/collection.data) and set pieces (town
catalogue entries, world/town/catalog.items). Hidden zones and hidden dungeons are never named.
"""
import json
import math
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ZONES = ROOT / "data" / "achievements" / "zones.json"
ZONE_MIN = 10
ZONE_SHARE = 0.8
PREFIX = "ach:"

_ZD = None
_LIST = None


def zone_data():
    global _ZD
    if _ZD is None:
        try:
            _ZD = json.loads(ZONES.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _ZD = {"zones": {}, "setpieces": {}}
    return _ZD


def setpieces():
    """[piece] for the town's catalogue: {"id", "name", "sprite", "height", "from", "achievement"}."""
    out = []
    counts = _zone_counts()
    for slug, pieces in zone_data().get("setpieces", {}).items():
        if not counts.get(slug):
            continue                       # no quests to earn it with
        for i, p in enumerate(pieces[:2]):
            out.append(dict(p, achievement=(f"zone_{slug}" if i == 0 else f"zone_all_{slug}")))
    return out


# ---------------------------------------------------------------------- the list
def _a(out, aid, cat, name, blurb, rarity, need, measure, title=None, piece=None):
    out.append({"id": aid, "cat": cat, "name": name, "blurb": blurb, "rarity": rarity, "need": int(need),
                "measure": measure, "title": title, "piece": piece})


def _ord(n):
    return {10: "Ten", 20: "Twenty", 30: "Thirty", 40: "Forty", 50: "Fifty", 60: "Sixty"}.get(n, str(n))


def all_achievements():
    global _LIST
    if _LIST is not None:
        return _LIST
    out = []
    # ZONES: stories at 80%, and every quest
    counts = _zone_counts()
    zd = zone_data()
    pieces = zd.get("setpieces", {})
    for slug, zname in sorted(zd.get("zones", {}).items(), key=lambda kv: kv[1]):
        n = counts.get(slug, 0)
        p = pieces.get(slug) or []
        if n < ZONE_MIN and not (p and n):
            continue                       # a zone with a set piece counts however few quests it has
        need = math.ceil(n * ZONE_SHARE)
        _a(out, f"zone_{slug}", "Zones", f"Stories of {zname}",
           f"Finish {need} of the {n} quests in {zname}.", "uncommon", need, ("zone", slug),
           piece=p[0] if p else None)
        _a(out, f"zone_all_{slug}", "Zones", f"Every Tale of {zname}",
           f"Finish all {n} quests in {zname}.", "rare", n, ("zone", slug),
           piece=p[1] if len(p) > 1 else None)
    for n, title in ((5, None), (10, "the Storyteller"), (25, "the Chronicler"), (50, "Keeper of Tales"),
                     (100, "the Living Saga")):
        _a(out, f"stories_{n}", "Zones", f"{n} Zones of Stories",
           f"Earn the stories of {n} different zones.", "rare" if n < 50 else "epic", n, ("stories",), title)
    # LEVELS
    for lv in (10, 20, 30, 40, 50, 60):
        _a(out, f"level_{lv}", "Character", f"{_ord(lv)} Levels Down", f"Reach level {lv}.",
           "common" if lv < 40 else "uncommon" if lv < 60 else "rare", lv, ("level",),
           "the Seasoned" if lv == 60 else None)
    # PROFESSIONS
    try:
        from world.collection import all_professions
        profs = sorted(all_professions())
    except Exception:          # noqa: BLE001
        profs = []
    for prof in profs:
        pn = prof.replace("_", " ").title()
        for rank, (label, rar) in zip((75, 150, 225, 300), (("Apprentice", "common"), ("Journeyman", "common"),
                                                          ("Expert", "uncommon"), ("Artisan", "rare"))):
            _a(out, f"prof_{prof}_{rank}", "Professions", f"{label} {pn}", f"Reach {rank} skill in {pn}.", rar,
               rank, ("prof", prof), f"the Master {pn}" if rank == 300 else None)
    _a(out, "prof_any_three_300", "Professions", "Jack of Three Trades",
       "Reach 300 skill in three different professions.", "epic", 3, ("prof_count", 300), "the Polymath")
    # DUNGEONS
    try:
        from world.atlas import catalogue
        runs = [r for r in catalogue() if not r["hidden"] and r["bosses"]]
    except Exception:          # noqa: BLE001
        runs = []
    for r in runs:
        nb = len(r["bosses"])
        _a(out, f"dungeon_{_slug(r['run'])}", "Dungeons", f"Cleared: {r['run']}",
           f"Beat every boss in {r['run']}, all {nb} of them.", "uncommon", nb, ("dungeon", r["run"], "normal"))
        if r["levels"][1] >= 55:
            _a(out, f"heroic_{_slug(r['run'])}", "Dungeons", f"Heroic: {r['run']}",
               f"Beat every boss in {r['run']} on heroic.", "epic", nb, ("dungeon", r["run"], "heroic"))
    for n, title in ((5, None), (15, "the Delver"), (30, "the Unbroken")):
        _a(out, f"dungeons_{n}", "Dungeons", f"{n} Dungeons Cleared", f"Clear {n} different dungeons.",
           "rare", n, ("dungeons",), title)
    # BONDS
    for n, title in ((1, None), (5, None), (10, None), (25, "the Well Liked"), (50, None), (100, "the Beloved")):
        _a(out, f"friends_{n}", "Companions", f"{n} {'Friend' if n == 1 else 'Friends'}",
           f"Become friends with {n} {'companion' if n == 1 else 'companions'}.",
           "common" if n < 25 else "rare" if n < 100 else "epic", n, ("bond", 3), title)
    for n, title in ((1, None), (5, None), (10, "the Sworn To"), (25, "Heart of the Company")):
        _a(out, f"sworn_{n}", "Companions", f"{n} Sworn",
           f"Have {n} {'companion' if n == 1 else 'companions'} swear to you.",
           "uncommon" if n < 10 else "epic", n, ("bond", 4), title)
    # FACTIONS
    for n, title in ((1, None), (5, None), (10, "the Ambassador"), (20, "Friend of Every Banner")):
        _a(out, f"exalted_{n}", "Factions", f"Exalted with {n}", f"Reach Exalted with {n} "
           f"{'faction' if n == 1 else 'factions'}.", "rare" if n < 10 else "epic", n, ("exalted",), title)
    # THE COLLECTION
    for kind, label, steps in (("mount", "Mounts", (5, 10, 25, 50, 100)), ("form", "Forms", (5, 10, 25)),
                               ("title", "Titles", (5, 10, 25, 50))):
        for n in steps:
            _a(out, f"col_{kind}_{n}", "Collection", f"{n} {label}", f"Learn {n} {label.lower()} in the Collection.",
               "uncommon" if n < 25 else "rare" if n < 50 else "epic", n, ("col", kind),
               "the Collector" if (kind, n) == ("mount", 50) else None)
    # YOUR TOWN
    ranks = ["Claim", "Camp", "Steading", "Hamlet", "Village", "Town", "Large Town", "City", "Grand City",
             "Frontier City"]
    try:
        from world.town.rank import name as rank_name
        ranks = [rank_name(i) for i in range(1, 11)]
    except Exception:          # noqa: BLE001
        pass
    for i in range(2, 11):
        _a(out, f"town_rank_{i}", "Your Town", f"A {ranks[i - 1]}", f"Grow your town to a {ranks[i - 1].lower()}.",
           "common" if i < 5 else "uncommon" if i < 8 else "epic", i, ("town_rank",),
           "Founder of the Frontier" if i == 10 else None)
    for n, title in ((1, None), (5, None), (10, None), (25, "the Good Neighbour"), (50, None)):
        _a(out, f"settlers_{n}", "Your Town", f"{n} {'Settler' if n == 1 else 'Settlers'}",
           f"Have {n} {'settler' if n == 1 else 'settlers'} living in your town.", "uncommon", n, ("settlers",), title)
    for n in (10, 25, 50, 100):
        _a(out, f"buildings_{n}", "Your Town", f"{n} Buildings", f"Finish {n} buildings in your town.",
           "uncommon" if n < 50 else "rare", n, ("buildings",), "the Builder" if n == 100 else None)
    for n, title in ((1, None), (10, None), (25, "the Defender"), (50, "Wall of the Frontier")):
        _a(out, f"raids_{n}", "Your Town", f"{n} {'Raid' if n == 1 else 'Raids'} Beaten",
           f"Beat {n} {'raid' if n == 1 else 'raids'} on your town.", "uncommon" if n < 25 else "epic", n,
           ("raids",), title)
    for seasons, label, title in ((4, "A Year in Town", None), (12, "Three Years in Town", None),
                                  (28, "Seven Years in Town", "Old Hand of the Frontier")):
        _a(out, f"seasons_{seasons}", "Your Town", label, f"See {seasons} seasons turn in your town.",
           "uncommon" if seasons < 28 else "epic", seasons, ("seasons",), title)
    for game, label, verb in (("race", "Fleetest in Town", "Win the footrace at the Blossom Fair"),
                              ("archery", "Sharpest Eye in Town", "Win the archery at the Midsummer Bonfire"),
                              ("cooking", "Best Cook in Town", "Win the cooking contest at the Harvest Feast"),
                              ("lanterns", "Finder of Lanterns", "Find every lantern on Lantern Night")):
        _a(out, f"game_{game}_1", "Your Town", label, f"{verb}.", "uncommon", 1, ("game", game))
        _a(out, f"game_{game}_5", "Your Town", f"{label}, Five Years Over", f"{verb} five times.", "epic", 5,
           ("game", game))
    _a(out, "games_all", "Your Town", "The Festival Champion",
       "Win the footrace, the archery and the cooking contest, and find every lantern.", "epic", 4, ("games_all",),
       "the Festival Champion")
    for n in (10, 50, 150):
        _a(out, f"furnish_{n}", "Your Town", f"{n} Pieces of Furniture", f"Place {n} pieces of furniture indoors.",
           "uncommon" if n < 150 else "rare", n, ("furniture",), "the Homemaker" if n == 150 else None)
    _a(out, "walls_25", "Your Town", "Room to Breathe", "Build 25 lengths of wall inside your buildings.", "uncommon",
       25, ("walls",))
    _LIST = out
    return out


def _slug(s):
    import re
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def _zone_counts():
    try:
        from world.quest_manager import get_quest_manager
        out = {}
        for q in get_quest_manager().quests.values():
            z = getattr(q, "zone", None)
            if z:
                out[z] = out.get(z, 0) + 1
        return out
    except Exception:          # noqa: BLE001
        return {}


def get(aid):
    return next((a for a in all_achievements() if a["id"] == aid), None)


def title_id(aid):
    return f"title_ach_{aid}"


def titles():
    """Collection title entries for every achievement that gives one (merged into world/collection.data)."""
    out = []
    for a in all_achievements():
        if not a["title"]:
            continue
        t = a["title"]
        shown = ("{name} " + t) if t.startswith("the ") else ("{name}, " + t)
        out.append({"id": title_id(a["id"]), "name": f"Title: {t}", "kind": "title", "price": 0,
                    "rarity": a["rarity"], "blurb": f"Shown with your name: {shown.replace('{name}', 'You')}. "
                    f"Earned with the achievement {a['name']}.", "effect": {"title": shown},
                    "icon_id": "col_title_rare", "art": "col_title_rare", "needs_art": False, "found_only": True,
                    "source": f"achievement:{a['id']}"})
    return out


# ---------------------------------------------------------------------- earned
def _col():
    from entities.account_collection import get_collection
    return get_collection()


def done(aid):
    try:
        return _col().has(PREFIX + aid)
    except Exception:          # noqa: BLE001
        return False


def done_at(aid):
    try:
        return _col().learned.get(PREFIX + aid)
    except Exception:          # noqa: BLE001
        return None


def progress(a, player=None, party=None):
    """How far along you are: a number to compare with a["need"]."""
    m = a["measure"]
    k = m[0]
    try:
        if k == "zone":
            from world.quest_manager import get_quest_manager
            from world.quest import QuestStatus
            return sum(1 for q in get_quest_manager().quests.values()
                       if getattr(q, "zone", None) == m[1] and q.status == QuestStatus.COMPLETED)
        if k == "stories":
            return sum(1 for x in all_achievements() if x["id"].startswith("zone_") and
                       not x["id"].startswith("zone_all_") and done(x["id"]))
        if k == "level":
            return int(getattr(player, "level", 0) or 0)
        if k == "prof":
            return int((getattr(player, "profession_skills", None) or {}).get(m[1], 0) or 0)
        if k == "prof_count":
            return sum(1 for v in (getattr(player, "profession_skills", None) or {}).values() if v >= m[1])
        if k == "dungeon":
            from world.atlas import catalogue, record
            run = next((r for r in catalogue() if r["run"] == m[1]), None)
            rec = record()
            return sum(1 for b in (run or {}).get("bosses", []) if rec.has_killed(b, m[2]))
        if k == "dungeons":
            return sum(1 for x in all_achievements() if x["id"].startswith("dungeon_") and done(x["id"]))
        if k == "bond":
            from world.bond_manager import get_bond_manager
            bm = get_bond_manager()
            return sum(1 for b in _bonds(bm) if b.stage >= m[1])
        if k == "exalted":
            from world.faction_manager import get_faction_manager
            return sum(1 for f in get_faction_manager().factions.values() if f.tier_id() == "exalted")
        if k == "col":
            from world.collection import learned_entries
            return len(learned_entries(m[1]))
        from world.town.state import get_town
        t = get_town()
        if not t.founded:
            return 0
        if k == "town_rank":
            from world.town.rank import rank
            return rank(t)
        if k == "settlers":
            return len(t.settlers)
        if k == "buildings":
            from world.town.catalog import get as item
            from world.town.works import status
            return sum(1 for r in t.placed if (item(r["item"]) or {}).get("tab") == "buildings"
                       and status(r) == "done")
        if k == "raids":
            return int(getattr(t, "raids_won", 0))
        if k == "seasons":
            return int(getattr(t, "seasons_seen", 0))
        if k == "game":
            return sum(1 for day in t.games.values() if (day.get(m[1]) or {}).get("place") == 1)
        if k == "games_all":
            return sum(1 for g in ("race", "archery", "cooking", "lanterns")
                       if any((day.get(g) or {}).get("place") == 1 for day in t.games.values()))
        if k == "furniture":
            return sum(len(v) for v in t.interiors.values())
        if k == "walls":
            return sum(len(v) for v in t.interior_walls.values())
    except Exception:          # noqa: BLE001
        return 0
    return 0


def _bonds(bm):
    for attr in ("bonds", "_bonds", "records"):
        d = getattr(bm, attr, None)
        if isinstance(d, dict):
            return list(d.values())
    return []


def check(player=None, party=None):
    """Earn every achievement that's now complete. Returns [achievement] newly earned (with its rewards given)."""
    new = []
    col = _col()
    changed = False
    for a in all_achievements():
        if done(a["id"]):
            continue
        if progress(a, player, party) >= a["need"]:
            col.learned[PREFIX + a["id"]] = int(time.time())
            if a["title"]:
                col.learned[title_id(a["id"])] = int(time.time())
            new.append(a)
            changed = True
    if changed:
        col.save()
    return new


def earned_line(a):
    """What to say when it's earned."""
    bits = [f"Achievement earned: {a['name']}."]
    if a.get("piece"):
        bits.append(f"{a['piece']['name']} can stand in your town now.")
    if a.get("title"):
        bits.append(f"You've earned a title: {a['title']}.")
    return " ".join(bits)


#: the picture on a card with no set piece to show, by what it measures (the town's interior art)
ART = {"zone": "ip_map_table", "stories": "ip_book_stall", "level": "ip_armour_display", "prof": "ip_anvil",
       "prof_count": "ip_engineer_bench", "dungeon": "ip_dragon_skull", "dungeons": "ip_weapon_mount",
       "bond": "ip_tea_table", "exalted": "ip_tapestry", "col": "ip_trophy_cabinet", "town_rank": "ip_globe",
       "settlers": "ip_bed_double", "buildings": "ip_carpenter_bench", "raids": "ip_weapon_rack",
       "seasons": "ip_crystal_lamp", "game": "ip_lute_stand", "games_all": "ip_trophy_cabinet",
       "furniture": "ip_armchair", "walls": "ip_crates"}
GAME_ART = {"race": "assets/icons/quest_items/qi_pennant.png", "archery": "assets/icons/coa/archery_master.png",
            "cooking": "assets/icons/consumables/high_table_feast.png", "lanterns": "assets/props/interiors/ip_crystal_lamp.png"}
PROF_ART = {"alchemy": "ip_alchemy_table", "blacksmithing": "ip_anvil", "enchanting": "ip_enchant_table",
            "engineering": "ip_contraption", "tailoring": "ip_loom", "leatherworking": "ip_leather_bench",
            "jewelcrafting": "ip_jeweller_bench", "cooking": "ip_cook_range", "fishing": "ip_fishing_gear",
            "mining": "ip_ore_cart", "herbalism": "ip_herb_rack", "skinning": "ip_pelt_rack",
            "woodworking": "ip_carpenter_bench", "woodcutting": "ip_woodpile", "runecrafting": "ip_rune_altar",
            "first_aid": "ip_healer_cabinet"}


def art_of(a):
    """The picture for an achievement's card: its set piece, else something from the town's art that fits it."""
    if a.get("piece"):
        return a["piece"]["sprite"]
    m = a["measure"]
    if m[0] == "game":
        return GAME_ART.get(m[1], "assets/props/interiors/ip_trophy_cabinet.png")
    if m[0] == "prof":
        return f"assets/props/interiors/{PROF_ART.get(m[1], 'ip_anvil')}.png"
    return f"assets/props/interiors/{ART.get(m[0], 'ip_trophy_cabinet')}.png"


# ---------------------------------------------------------------------- for the Collection's tab
CATS = ["Zones", "Dungeons", "Character", "Professions", "Companions", "Factions", "Collection", "Your Town"]


def entries():
    """The tab's cards, as Collection-shaped entries."""
    out = []
    for a in all_achievements():
        out.append({"id": PREFIX + a["id"], "ach": a["id"], "name": a["name"], "blurb": a["blurb"],
                    "rarity": a["rarity"], "kind": "achievement", "cat": a["cat"], "effect": {}, "icon_id": None})
    return out
