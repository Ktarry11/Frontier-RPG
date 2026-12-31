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
from world.party_trades import label as _trade_label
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
        if not counts.get(_zk(slug)):
            continue                       # no quests to earn it with
        for i, p in enumerate(pieces[:2]):
            out.append(dict(p, achievement=(f"zone_{slug}" if i == 0 else f"zone_all_{slug}")))
    return out


def _zk(slug):
    from world.zone_keys import zone_key
    return zone_key(slug)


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
    from world.zone_gates import sealed
    for slug, zname in sorted(zd.get("zones", {}).items(), key=lambda kv: kv[1]):
        if sealed(zname):
            continue                       # a country that hasn't opened (world/zone_gates.ZONE_NEEDS_RAID)
        n = counts.get(_zk(slug), 0)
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
        pn = _trade_label(prof)
        for rank, (label, rar) in zip((75, 150, 225, 300, 325, 350)[:4 + _past_300(prof)], (("Apprentice", "common"), ("Journeyman", "common"),
                                                          ("Expert", "uncommon"), ("Artisan", "rare"), ("Master", "epic"), ("Grandmaster", "legendary"))):
            _a(out, f"prof_{prof}_{rank}", "Professions", f"{label} {pn}", f"Reach {rank} skill in {pn}.", rar,
               rank, ("prof", prof), f"the Master {pn}" if rank == 300 else None)
    _a(out, "prof_any_three_300", "Professions", "Jack of Three Trades",
       "Reach 300 skill in three different professions.", "epic", 3, ("prof_count", 300), "the Polymath")
    # DUNGEONS
    try:
        from world.atlas import catalogue
        runs = [r for r in catalogue() if not r["hidden"] and r["bosses"] and not sealed(r["run"])]
    except Exception:          # noqa: BLE001
        runs = []
    from world.atlas import bosses_for
    for r in runs:
        # a normal clear is the bosses a normal run meets; the heroic-only ones count on heroic (17 Dec 2026: the
        # Lapidary's "all 7" on normal could never be done, with two of the seven only there on heroic)
        nb = len(bosses_for(r, "normal"))
        _a(out, f"dungeon_{_slug(r['run'])}", "Dungeons", f"Cleared: {r['run']}",
           f"Beat every boss in {r['run']}, all {nb} of them.", "uncommon", nb, ("dungeon", r["run"], "normal"))
        if r["levels"][1] >= 55:
            _a(out, f"heroic_{_slug(r['run'])}", "Dungeons", f"Heroic: {r['run']}",
               f"Beat every boss in {r['run']} on heroic.", "epic", len(bosses_for(r, "heroic")),
               ("dungeon", r["run"], "heroic"))
    from world.mythic import SEASON
    wings = [r for r in runs if r.get("mythic")]
    for r in wings:
        _a(out, f"mythic_{_slug(r['run'])}", "Dungeons", f"Mythic: {r['run']}", f"Beat every boss in {r['run']} on mythic, the wing's two as well.", "legendary",
           len(bosses_for(r, "mythic")), ("dungeon", r["run"], "mythic"))
    for n, title in ((1, None), (4, None), (len(wings), "the Mythic")):
        _a(out, f"mythics_{n if n < len(wings) else 'all'}", "Dungeons", f"{SEASON}: {n} of {len(wings)}",
           f"Clear {'every dungeon' if n == len(wings) else 'one dungeon' if n == 1 else f'{n} different dungeons'} in {SEASON}.", "epic" if n < len(wings) else "legendary", n, ("mythics",), title)
    for n, title in ((5, None), (15, "the Delver"), (30, "the Unbroken")):
        _a(out, f"dungeons_{n}", "Dungeons", f"{n} Dungeons Cleared", f"Clear {n} different dungeons.",
           "rare", n, ("dungeons",), title)
    _raid_achievements(out)
    # BONDS
    for n, title in ((1, None), (5, None), (10, None), (25, "the Well Liked"), (50, None), (100, "the Beloved")):
        _a(out, f"friends_{n}", "Companions", f"{n} {'Friend' if n == 1 else 'Friends'}",
           f"Become friends with {n} {'companion' if n == 1 else 'companions'}.",
           "common" if n < 25 else "rare" if n < 100 else "epic", n, ("bond", 3), title)
    for n, title in ((1, None), (5, None), (10, "the Sworn To"), (25, "Heart of the Company")):
        _a(out, f"sworn_{n}", "Companions", f"{n} Sworn",
           f"Have {n} {'companion' if n == 1 else 'companions'} swear to you.",
           "uncommon" if n < 10 else "epic", n, ("bond", 4), title)
    # FACTIONS: every faction at Honored, Revered and Exalted, and how many you stand well with (Kyle: "we need rep
    # achievements? Like each faction, or a set number etc"). A secret faction is never named.
    try:
        from world.faction_manager import get_faction_manager
        facs = sorted(((fid, f) for fid, f in get_faction_manager().factions.items() if not getattr(f, "secret", False)),
                      key=lambda kv: kv[1].name)
    except Exception:          # noqa: BLE001
        facs = []
    for fid, f in facs:
        for tier, label, rar in (("honored", "Honored", "common"), ("revered", "Revered", "uncommon"),
                                 ("exalted", "Exalted", "rare")):
            _a(out, f"rep_{fid}_{tier}", "Factions", f"{label} by {f.name}",
               f"Reach {label} with {f.name}.", rar, 1, ("rep_tier", fid, tier))
    for tier, label, steps in (("honored", "Honored", (3, 5, 10, 20)), ("revered", "Revered", (3, 5, 10, 20))):
        for n in steps:
            _a(out, f"{tier}_{n}", "Factions", f"{label} with {n}", f"Reach {label} with {n} different factions.",
               "uncommon" if n < 10 else "rare", n, ("rep_count", tier))
    # 25 is a fixed step of its own (the Concord Warstrider's, tools/build_collection.py), so a new faction moves only
    # "Them All" and never takes a mount's achievement away
    for n, title in ((1, None), (3, None), (5, None), (10, "the Ambassador"), (15, None), (20, "Friend of Every Banner"),
                     (25, None), (len(facs), "Beloved of the World")):
        if n > len(facs) or any(x["id"] == f"exalted_{n}" for x in out):
            continue
        _a(out, f"exalted_{n}", "Factions", f"Exalted with {n}" if n < len(facs) else "Exalted with Them All",
           f"Reach Exalted with {n} different factions." if n < len(facs) else
           f"Reach Exalted with every one of the {n} factions.", "rare" if n < 10 else "epic" if n < len(facs)
           else "legendary", n, ("rep_count", "exalted"), title)
    # THE COLLECTION
    # MOUNTS (Kyle: "Also mount collectors. Lots of options"): by count, by rarity, and the riding ranks
    mount_titles = {25: "the Stablemaster", 50: "the Collector", 100: "Lord of the Stables",
                    150: "Keeper of a Thousand Hooves"}
    for n in (1, 5, 10, 15, 20, 25, 35, 50, 75, 100, 125, 150):
        _a(out, f"col_mount_{n}", "Mounts", f"{n} {'Mount' if n == 1 else 'Mounts'}",
           f"Learn {n} {'mount' if n == 1 else 'mounts'} in the Collection.",
           "common" if n < 10 else "uncommon" if n < 25 else "rare" if n < 75 else "epic", n, ("col", "mount"),
           mount_titles.get(n))
    for rar, label, steps in (("uncommon", "Uncommon", (5, 15)), ("rare", "Rare", (1, 5, 15, 30)),
                              ("epic", "Epic", (1, 3, 10, 20))):
        for n in steps:
            _a(out, f"col_mount_{rar}_{n}", "Mounts", f"{n} {label} {'Mount' if n == 1 else 'Mounts'}",
               f"Learn {n} {rar} {'mount' if n == 1 else 'mounts'}.", "rare" if rar != "epic" else "epic", n,
               ("col_rarity", "mount", rar), "the Rider of Legends" if (rar, n) == ("epic", 20) else None)
    for n in (1, 2, 3):
        _a(out, f"riding_{n}", "Mounts", ("First Time in the Saddle", "A Faster Steed", "Master of the Ride")[n - 1],
           f"Learn riding rank {n}.", ("common", "uncommon", "rare")[n - 1], n, ("riding",))
    # every creature's look is a form now (about 1,300), so the form collector goes a long way further
    tops = {("form", 1000): "Who Wore a Thousand Faces", ("form", 250): "the Shapeless", ("title", 100): "the Titled",
            ("heirloom", 50): "Keeper of Heirlooms", ("keepsake", 100): "the Sentimental"}
    for kind, label, steps in (("form", "Forms", (5, 10, 25, 50, 100, 250, 500, 1000)),
                               ("title", "Titles", (5, 10, 25, 50, 100)),
                               ("heirloom", "Heirlooms", (1, 5, 10, 25, 50)),
                               ("keepsake", "Keepsakes", (1, 5, 10, 25, 50, 100))):
        for n in steps:
            _a(out, f"col_{kind}_{n}", "Collection", f"{n:,} {label if n > 1 else label[:-1]}",
               f"Learn {n:,} {(label if n > 1 else label[:-1]).lower()} in the Collection.",
               "uncommon" if n < 25 else "rare" if n < 50 else "epic" if n < 500 else "legendary", n, ("col", kind),
               tops.get((kind, n)))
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
    _challenges(out, runs)
    _more(out)
    _unmapped(out)
    _prestige(out)
    _lately(out)
    _LIST = out
    return out


def _more(out):
    """Exploring, secrets, the hidden feats, every companion sworn, recipes and gold (Kyle: "secrets found, skull zones
    found, frontier zones found....even ???? Achievements that unlock when you kill a frontier boss", "No way we only
    have 475 achievements")."""
    for n, title in ((10, None), (25, None), (50, "the Wanderer of Roads"), (100, None), (150, "the World Walker"),
                     (200, None), (250, "Who Has Been Everywhere")):
        _a(out, f"explore_{n}", "Exploring", f"{n} Places Seen", f"Set foot in {n} different places.",
           "common" if n < 50 else "uncommon" if n < 150 else "rare" if n < 250 else "epic", n, ("visited",), title)
    # SECRETS: counts only, never where (hidden zones are never named)
    for n, title in ((1, None), (10, None), (25, "the Curious"), (50, None), (100, "Finder of Hidden Things"),
                     (200, "Who Walked Into Every Wall")):
        _a(out, f"secrets_{n}", "Secrets", f"{n} {'Secret' if n == 1 else 'Secrets'} Found",
           f"Find {n} of the world's secrets.", "uncommon" if n < 25 else "rare" if n < 100 else "epic", n,
           ("secrets",), title)
    try:
        from world.hidden_zones import registry
        reg = registry()
    except Exception:          # noqa: BLE001
        reg = {}
    kinds = {"skull": sum(1 for v in reg.values() if v.get("kind") == "skull"),
             "frontier": sum(1 for v in reg.values() if v.get("kind") == "frontier"),
             "layer": sum(1 for v in reg.values() if v.get("kind") == "layer")}
    for kind, label, steps, titles in (("skull", "Skull Zone", (1, 5, 10, 20, 32, kinds["skull"]),
                                        {10: "the Skull Seeker", kinds["skull"]: "Who Fears No Skull"}),
                                       # 10 frontiers and 7 depths are fixed steps of their own (the Frontier
                                       # Twinskull's and the Deepdelver Burrower's, tools/build_collection.py), so a
                                       # new hidden place moves only "Every" and never takes a mount's goal away
                                       ("frontier", "Frontier Zone", (1, 3, 5, 10, kinds["frontier"]),
                                        {kinds["frontier"]: "Beyond the Frontier"}),
                                       ("layer", "Hidden Depth", (1, 3, 7, kinds["layer"]),
                                        {kinds["layer"]: "the Deep Delver"})):
        for n in sorted(set(x for x in steps if x)):
            every = n == kinds[kind]
            _a(out, f"found_{kind}_{n}", "Secrets", (f"Every {label}" if every else
                                                     f"{n} {label if n == 1 else label + 's'} Found"),
               f"Find {'every one of the' if every else n} {label.lower() if n == 1 and not every else label.lower() + 's'}"
               f"{' hidden in the world' if every else ''}.", "rare" if not every else "legendary", n,
               ("found", kind), titles.get(n))
    # THE HIDDEN FEATS: every boss of a hidden place, shown as ??? until it's done
    for zname, info in sorted(reg.items()):
        for b in info.get("bosses") or []:
            front = info.get("kind") == "frontier"
            _a(out, f"hidden_{_slug(b)}", "Secrets", f"Slayer of {b}",
               f"Beat {b}, somewhere nobody was supposed to find.", "legendary" if front else "epic", 1, ("killed", b))
            out[-1]["hidden"] = True
    # EVERY COMPANION SWORN
    try:
        from world.town.settlers import lines as _settler_lines
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        rids = sorted(_settler_lines())
        for rid in rids:
            name = bm.name_of(rid) if bm.get(rid) is not None else None
            if not name:
                continue
            _a(out, f"sworn_to_{rid}", "Companions", f"Sworn: {name}", f"Have {name} swear to you.", "rare", 1,
               ("sworn_one", rid))
    except Exception:          # noqa: BLE001
        pass
    for n, title in ((25, None), (50, None), (100, None), (250, "the Artisan"), (500, "Master of Every Craft")):
        _a(out, f"recipes_{n}", "Professions", f"{n} Recipes Known", f"Know {n} recipes across your professions.",
           "uncommon" if n < 100 else "rare" if n < 500 else "epic", n, ("recipes",), title)
    # THE LONG QUEST CHAINS (Kyle: "achievement for long quest chain too...forgot about them"): each of the world chains
    # that leave their zone, named for its first quest so nothing about the ending is given away, and earned by
    # finishing its last; then chains by count
    try:
        import json as _json
        doc = _json.loads((ROOT / "data/quests/world_chains.json").read_text(encoding="utf-8"))
        chains = {}
        for q in doc.get("quests") or []:
            chains.setdefault(q.get("world_chain"), []).append(q)
        ids = {q["quest_id"] for qs in chains.values() for q in qs}
        for cid, qs in sorted(chains.items()):
            if not cid:
                continue
            pointed = {q.get("next_quest_id") for q in qs}
            first = next((q for q in qs if q["quest_id"] not in pointed), qs[0])
            last = next((q for q in qs if not q.get("next_quest_id") or q.get("next_quest_id") not in ids), qs[-1])
            top = max(int(q.get("level_max") or q.get("level_min") or 1) for q in qs)
            _a(out, f"chain_{cid}", "Quest Chains", first["title"],
               f"See the story that starts with {first['title']} through to its end, {len(qs)} quests long.",
               "epic" if len(qs) >= 6 or top >= 50 else "rare", 1, ("quest_done", last["quest_id"]))
        n_chains = len([c for c in chains if c])
        for n, title in ((1, None), (5, "the Long Road Walker"), (10, None), (20, "Who Followed Every Thread"),
                         (n_chains, "the World's Storyteller")):
            every = n == n_chains
            _a(out, f"chains_{'all' if every else n}", "Quest Chains",
               "Every Long Road" if every else f"{n} {'Long Road' if n == 1 else 'Long Roads'}",
               ("Finish the long quest chain that crosses the world." if n == 1 else
                f"Finish {'every one of the' if every else n} long quest chains that cross the world."), "common" if n == 1 else "rare" if n < 10 else "epic" if not every else "legendary", n,
               ("chains_done",), title)
    except Exception:          # noqa: BLE001
        pass
    # THE CALLBOARDS (Kyle: "Callboards, heroic Dungeons, crafting, timewalking .... so many achievements")
    for n, title in ((1, None), (10, None), (50, None), (100, "the Dependable"), (250, None), (500, "Pillar of the Board"),
                     (1000, "Who Read Every Notice")):
        _a(out, f"board_{n}", "Callboards", f"{n} {'Notice' if n == 1 else 'Notices'} Answered",
           f"Hand in {n} callboard {'notice' if n == 1 else 'notices'}.",
           "common" if n < 50 else "uncommon" if n < 250 else "rare" if n < 1000 else "epic", n, ("tally", "callboard"),
           title)
    for tab, label, steps, titles in (
            ("zone", "Zone Work", (10, 50, 150), {150: "the Roadwarden"}),
            ("craft", "Craft Orders", (10, 50, 150), {150: "Maker of Orders"}),
            ("gather", "Gathering Orders", (10, 50, 150), {150: "the Forager"}),
            ("dungeon", "Dungeon Notices", (5, 25, 75), {75: "Who Answers Every Notice"}),
            ("timewalk", "Timewalking Notices", (5, 25, 75), {75: "Walker Out of Time"}),
            ("bounty", "Bounties", (5, 25, 75), {75: "the Bounty Hunter"}),
            ("guild", "Guild Notices", (10, 50, 150), {150: "Friend of the Guilds"}),
            ("envoy", "Envoy Errands", (5, 20, 50), {50: "the Envoy"})):
        for i, n in enumerate(steps):
            _a(out, f"board_{tab}_{n}", "Callboards", f"{label}: {n}", f"Hand in {n} {label.lower()} from the callboards.",
               ("uncommon", "rare", "epic")[i], n, ("tally", "callboard:" + tab), titles.get(n))
    # TIMEWALKING BOSSES
    for n, title in ((1, None), (10, None), (50, None), (100, "the Timewalker"), (250, "Who Was There Before")):
        _a(out, f"timewalk_boss_{n}", "Dungeons", f"Timewalking: {n} {'Boss' if n == 1 else 'Bosses'}",
           f"Beat {n} {'boss' if n == 1 else 'bosses'} on timewalking runs.",
           "common" if n < 10 else "uncommon" if n < 100 else "rare" if n < 250 else "epic", n,
           ("tally", "timewalk_boss"), title)
    # BOSSES, every kind, and the heroic ones
    for n, title in ((10, None), (50, None), (100, None), (200, "the Boss Breaker"), (300, "Who Fears No Boss")):
        _a(out, f"bosses_{n}", "Dungeons", f"{n} Bosses Beaten", f"Beat {n} different dungeon bosses.",
           "common" if n < 100 else "uncommon" if n < 200 else "rare" if n < 300 else "epic", n, ("bosses", "normal"),
           title)
    for n, title in ((10, None), (50, None), (100, "the Heroic"), (150, "Heroic Beyond Measure")):
        _a(out, f"heroic_bosses_{n}", "Dungeons", f"{n} Heroic Bosses", f"Beat {n} different bosses on heroic.",
           "uncommon" if n < 100 else "epic" if n < 150 else "legendary", n, ("bosses", "heroic"),
           title)
    # THINGS MADE
    for n, title in ((1, None), (50, None), (250, None), (1000, "the Industrious"), (2500, None), (5000, "the Workshop")):
        _a(out, f"crafted_{n}", "Professions", f"{n:,} {'Thing' if n == 1 else 'Things'} Made",
           f"Make {n:,} {'thing' if n == 1 else 'things'} with your professions.",
           "common" if n < 250 else "uncommon" if n < 1000 else "rare" if n < 5000 else "epic", n, ("tally", "crafted"),
           title)
    # CAMPS (world/camp.py): the first tent you pitch in each country
    for n, title in ((1, None), (10, None), (25, "the Wayfarer"), (60, None), (120, "Who Sleeps Anywhere")):
        _a(out, f"camps_{n}", "Professions", "A Night Outdoors" if n == 1 else f"Camped in {n} Countries", "Pitch a tent anywhere outdoors." if n == 1 else f"Pitch a tent in {n} different countries.",
           "common" if n < 10 else "uncommon" if n < 25 else "rare" if n < 120 else "epic", n, ("tally", "camps"), title)
    # STAT THRESHOLDS: anyone in the party reaching a number (Kyle: "party member goes over x stat", and "We can have a
    # few ranks. So that way it's fresh, geared, etc"). Four ranks each, set against what a level 60 actually has
    # (tools/sim_matrix.build, measured 12 Dec 2026): FRESH is a new 60 in quest gear, GEARED is a good set of blues,
    # DECKED OUT is the best epics there are, and BEYOND needs gems, enchants and buffs on top of that.
    RANKS = (("Fresh", "uncommon"), ("Geared", "rare"), ("Decked Out", "epic"), ("Beyond", "legendary"))
    for attr, label, steps, pct, title in (
            ("effective_stamina", "Stamina", (150, 300, 500, 750), False, "the Unbreakable"),
            ("effective_strength", "Strength", (75, 125, 200, 300), False, "the Mighty"),
            ("effective_agility", "Agility", (100, 150, 200, 300), False, "the Quick"),
            ("effective_intellect", "Intellect", (150, 300, 500, 750), False, "the Brilliant"),
            ("effective_spirit", "Spirit", (50, 75, 120, 175), False, "the Serene"),
            ("attack_power", "Attack Power", (750, 1250, 2000, 3000), False, None),
            ("spell_power", "Spell Power", (150, 400, 1000, 1500), False, "the Arcane"),
            ("healing_power", "Healing Power", (100, 175, 300, 450), False, "the Lifegiver"),
            ("health", "Health", (3000, 6000, 10000, 15000), False, None),
            ("mana", "Mana", (5000, 10000, 20000, 30000), False, None),
            ("armor", "Armour", (3000, 6000, 12000, 20000), False, "the Bulwark"),
            ("block_value", "Block Value", (75, 150, 300, 450), False, None),
            ("mp5", "Mana a Tick", (5, 15, 30, 50), False, None),
            ("crit_chance_physical", "Physical Crit", (10, 20, 30, 40), True, None),
            ("crit_chance_spell", "Spell Crit", (10, 20, 30, 40), True, None),
            ("dodge", "Dodge", (10, 25, 40, 55), True, "Who Was Never There"),
            ("haste", "Haste", (5, 15, 25, 40), True, None)):
        for i, n in enumerate(steps):
            shown = f"{n}%" if pct else f"{n:,}"
            rank, rar = RANKS[i]
            _a(out, f"stat_{attr}_{n}", "Character", f"{label}, {rank}: {shown}",
               f"Have anyone in your party reach {shown} {label}.", rar, n, ("stat", attr),
               title if i == 3 else None)
    for g, title in ((100, None), (1000, None), (10000, "the Wealthy"), (50000, "Who Owns the Auction House")):
        _a(out, f"gold_{g}", "Character", f"{g:,} Gold", f"Hold {g:,} gold at once.",
           "uncommon" if g < 10000 else "epic", g, ("gold",), title)


def _past_300(prof):
    """How many of the two ranks past 300 this trade has anything to make at: 325 (Master), and 350 once Thunvald's open."""
    try:
        from world.recipe_manager import _load_all_recipes, shut
        most = {}
        for _rid, (trade, r) in _load_all_recipes().items():
            if not shut(r):
                most[trade] = max(most.get(trade, 0), int(r.get("skill_required", 0) or 0))
        from world.zone_gates import sealed
        return (most.get(prof, 0) > 300) + (most.get(prof, 0) > 325 and not sealed("Kongsfall"))
    except Exception:          # noqa: BLE001
        return 0


#: the last quest about each country's old king (tools/expansion_rewards.py)
KINGS = ("skv_verse_one", "vdm_verse_sixty_one", "snv_the_empty_chair", "kvf_the_sign_for_it", "bsk_the_making_of_us", "hgl_off_the_list", "rgn_he_said_hed_do_it", "hlm_in_the_matter_of", "stm_what_did_she_do", "trd_what_the_pins_are", "myr_she_tied_it_there",
         "glo_number_one", "nor_he_never_left_us", "isb_its_only_me", "dyp_ill_be_under_him", "sot_ten_paces", "hja_first_of_the_kings", "kon_what_he_swore")


def _road_sets():
    from world import gear_sets
    return {k: v for k, v in gear_sets.all_sets().items() if v.get("road")}


def _lately(out):
    """What the newer systems never had (30 Dec 2026, Kyle: "We also need to ensure achievements haven't fallen behind, we have reps, mounts, everything etc"): the raids' difficulties, keystones, Storied
    finds, the sets from the road, class weapons, and the kings of Thunvald."""
    from world import mythic, raid, raid_tiers
    from world.zone_gates import sealed
    tiers = raid_tiers.TIERS[1:]
    open_raids = [(rid, r["name"]) for rid, r in raid.raids().items() if not sealed(r["name"])]
    for rid, name in open_raids:
        for tier, rar in zip(tiers, ("epic", "legendary", "legendary")):
            _a(out, f"raid_tier_{rid}_{tier}", "Raids", f"{raid_tiers.name(tier)}: {name}", f"Beat {raid_tiers.last_boss(rid)} on {raid_tiers.name(tier)}.", rar, 1, ("raid_tier", rid, tier))
    for tier, title in zip(tiers, ("of the Uncharted", "of the Untamed", "of the Unbound")):
        _a(out, f"raid_tier_all_{tier}", "Raids", f"Every Raid, {raid_tiers.name(tier)}", f"Beat the last boss of all {len(open_raids)} raids on {raid_tiers.name(tier)}.", "legendary", len(open_raids), ("raid_tiers", tier), title)
    top = mythic.MAX_KEY if not sealed("Kongsfall") else mythic.EARLY_KEY
    for n, title in ((2, None), (4, "the Keyholder"), (8, None), (12, "the Keymaster"), (mythic.MAX_KEY, "Who Ran Out of Keys")):
        if n <= top and not any(x["id"] == f"mythic_key_{n}" for x in out):
            _a(out, f"mythic_key_{n}", "Dungeons", f"Mythic +{n}", f"Beat any dungeon on Mythic +{n}.", "epic" if n < 8 else "legendary", n, ("mythic_key",), title)
    for n, title in ((1, None), (10, None), (25, None), (50, "the Collector of Stories"), (100, None), (250, "Who Picks Things Up"), (500, "Keeper of Every Chapter")):
        _a(out, f"storied_{n}", "Collection", f"{n} Storied {'Find' if n == 1 else 'Finds'}", f"Find {n} Storied {'thing' if n == 1 else 'things'} on one character.", "uncommon" if n < 25 else "rare" if n < 100 else "epic" if n < 500 else "legendary", n, ("storied",), title)
    sets = _road_sets()
    for sid, s in sorted(sets.items(), key=lambda kv: kv[1]["name"]):
        n = len(s["pieces"])
        _a(out, f"suit_{sid}", "Collection", s["name"], f"Have somebody in your party wear {'both pieces' if n == 2 else f'all {n} pieces'} of {s['name'][0].lower() + s['name'][1:] if s['name'].startswith('The ') else s['name']} at the same time.", "uncommon" if n < 4 else "rare", 1, ("tally", f"suit:{sid}"))
    for n, title in ((5, "the Well Dressed"), (15, None), (len(sets), "Who Has a Thing for Every Occasion")):
        if sets:
            _a(out, f"suits_{n if n < len(sets) else 'all'}", "Collection", f"{n} Sets From the Road" if n < len(sets) else "Every Set From the Road", f"Wear {n if n < len(sets) else f'all {n}'} different sets that you find on the way to 60.", "rare" if n < 15 else "epic" if n < len(sets) else "legendary", n, ("suits",), title)
    from world.joined_weapons import everything
    joins = everything()
    for n, title in ((1, None), (len(joins), "the Joiner")):
        if joins:
            _a(out, f"joined_{n if n < len(joins) else 'all'}", "Collection", "It Was Two All Along" if n == 1 else "Nothing Left in Halves", "Join two halves into one weapon." if n == 1 else f"Join all {n} of the weapons that come in halves.", "rare" if n == 1 else "epic", n, ("joined",), title)
    if not sealed("Kongsfall"):
        for n, title in ((1, None), (6, None), (12, None), (18, "Who Knew All Their Names")):
            _a(out, f"kings_{n}", "Quest Chains", "One of the Eighteen" if n == 1 else f"{n} of the Eighteen" if n < 18 else "All Eighteen", f"Find out what {'one' if n == 1 else n if n < 18 else 'all eighteen'} of Thunvald's old kings swore.", _r(n, (1, 6, 12, 18)), n, ("kings",), title)


def _note_suits(player, party):
    """Whose set is whole, told to the account's record once each."""
    from world import gear_sets
    from world.atlas import record
    rec, sets = record(), _road_sets()
    for c in [player] + list(getattr(party, "members", []) or []):
        slots = getattr(getattr(c, "equipment", None), "slots", None) or {}
        for sid in {getattr(i, "set_id", None) for i in slots.values() if i is not None} & set(sets):
            if not rec.count(f"suit:{sid}") and gear_sets.count(c, sid) >= len(sets[sid]["pieces"]):
                rec.bump(f"suit:{sid}")


def _r(n, steps):
    """A rarity by where n sits among the steps: the first fifth common, then uncommon, rare, epic, legendary."""
    i = steps.index(n) / max(1, len(steps) - 1)
    return "common" if i < 0.2 else "uncommon" if i < 0.45 else "rare" if i < 0.7 else "epic" if i < 0.95 \
        else "legendary"


def _prestige(out):
    """Prestige, the sky and the challenges (Kyle, 26 Dec 2026: "Titles are good too and achievements")."""
    from world import challenges as CH
    cat = "Prestige"
    S = (1, 3, 5, 10, 15, 20, 30, 50)
    for n, title in zip(S, ("the Reborn", None, "Five Times Over", "Child of the Night Sky", None, "the Constellation", None, "Older Than the Stars")):
        _a(out, f"prestige_{n}", cat, "Look Down" if n == 1 else f"Prestige {n}", f"Go back to level 1 and begin again{'' if n == 1 else f' {n} times'}.", _r(n, S), n, ("prestige",), title)
    S = (25, 100, 250, 500, 1000)
    for n, title in zip(S, (None, "the Starlit", None, "Lamplighter of the Sky", "Who Lit the Night")):
        _a(out, f"stars_{n}", cat, f"{n:,} Stars", f"Have {n:,} stars lit at the same time.", _r(n, S), n, ("stars",), title)
    for n, title in ((1, None), (3, "the Borrower")):
        _a(out, f"borrow_{n}", cat, "Can I Keep It?" if n == 1 else "Never Gave Them Back", f"Have {'an ability' if n == 1 else '3 abilities'} borrowed from {'another class' if n == 1 else 'other classes'}.", "uncommon" if n == 1 else "rare", n, ("borrowed",), title)
    S = (3, 10, 31)
    for n, title in zip(S, (None, "the Jack of All Skies", "Every Class at Once")):
        _a(out, f"skywalk_{n}", cat, f"Stars of {n} Classes", f"Have stars lit in {n if n < 31 else 'all 31'} classes' parts of the sky.", _r(n, S), n if n < 31 else 30, ("sky_classes",), title)
    S = (1, 5, 15, 40)
    for n, title in zip(S, (None, None, None, "the Disciplined")):
        _a(out, f"disciplines_{n}", cat, f"{n} Discipline{'s' if n > 1 else ''}", f"Have {n} discipline{'s' if n > 1 else ''} of the outer sky lit.", _r(n, S), n, ("disciplines",), title)
    S = (1, 5, 20)
    for n, title in zip(S, (None, None, "Shepherd of the Reborn")):
        _a(out, f"crew_prestige_{n}", cat, f"{n} Reborn Companion{'s' if n > 1 else ''}", f"Have {n} companion{'s' if n > 1 else ''} who {'have' if n > 1 else 'has'} prestiged.", _r(n, S), n, ("crew_prestige",), title)
    for c in CH.C.values():
        _a(out, f"challenge_{c['id']}", "Challenges", c["name"], f"Reach level 60 with this challenge on: {c['text']}", "epic" if c["points"] > 3 else "rare" if c["points"] > 1 else "uncommon", 1, ("challenge", c["id"]), c["title"])
    S = (3, 8, len(CH.C))
    for n, title in zip(S, (None, "the Contrary", "Who Did It the Hard Way")):
        _a(out, f"challenges_{n if n < len(CH.C) else 'all'}", "Challenges", f"{n} Challenges Kept" if n < len(CH.C) else "Every Challenge Kept", f"Keep {n if n < len(CH.C) else f'all {n}'} different challenges to level 60, on any number of climbs.", _r(n, S), n, ("challenges",), title)
    S = (3, 5, 8)
    for n, title in zip(S, (None, "the Glutton for Punishment", "Who Should Have Known Better")):
        _a(out, f"challenge_stack_{n}", "Challenges", f"{n} at Once", f"Reach level 60 with {n} challenges on at the same time.", _r(n, S), n, ("challenge_stack",), title)


def _sky_measure(k, m, player, party):
    from world import challenges as CH, constellation as S
    if k == "prestige":
        return int(getattr(player, "prestige_level", 0) or 0)
    if k == "stars":
        return len(getattr(player, "stars", None) or ())
    if k == "borrowed":
        return len(S.borrowed(player)) if getattr(player, "stars", None) else 0
    if k == "sky_classes":
        return S.classes_lit(player) if getattr(player, "stars", None) else 0
    if k == "disciplines":
        st = S.sky()["stars"] if getattr(player, "stars", None) else {}
        return sum(1 for s in getattr(player, "stars", None) or () if s in st and st[s]["kind"] in ("discipline", "beyond"))
    if k == "crew_prestige":
        from world.recruit_manager import get_recruit_manager
        crew = [x for x in (list(party.members) + list(party.bench) if party is not None else []) if x is not player]
        return sum(1 for x in crew if getattr(x, "prestige_level", 0)) + sum(1 for x in get_recruit_manager().dismissed_characters.values() if x.get("prestige_level"))
    s = CH.state(party)
    if k == "challenge":
        return int(s["kept"].get(m[1], 0) > 0)
    return len(s["kept"]) if k == "challenges" else int(s.get("most", 0) or 0)


def _unmapped(out):
    """THE UNMAPPED (Kyle, 13 Dec 2026: "we will need to update achievements for the unmapped", "Have more in between.
    People are achievement whores"). The design's big depth titles sit at 50, 100, 200 and 300 on the level-60 track,
    with "the Unmapped" at 100. Counted in world/unmapped/run.records and stats. What a Hollow Chest is stays hidden
    until you've met one, and the originals only appear once they're in the game."""
    cat = "The Unmapped"

    def add(aid, name, blurb, steps, n, measure, title=None, hidden=False):
        if n == 1:
            for one, a in ((" 1 different ", " a "), (" with 1 affix ", " with an affix "), (" 1 ", " a ")):
                blurb = blurb.replace(one, a)
            blurb = blurb.replace(" a event", " an event")
            name = {"1 Curio Bought": "A Curio Bought", "1 Checkpoint Banked": "Banked", "1 Affix at Once": "One Affix",
                    "1 Curse Taken": "Cursed", "1 Chest Opened": "A Chest in the Dark", "1 Strange Thing":
                    "Something Strange", "1 Merchant Met": "A Merchant in the Dark",
                    "1 Blessing Bought": "Blessed"}.get(name, name)
        _a(out, aid, cat, name, blurb, _r(n, steps), n, measure, title)
        if hidden:
            out[-1]["hidden"] = True

    steps = [1, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 75, 80, 90, 100, 110, 125, 150, 175, 180, 200, 225,
             250, 275, 300]
    titles = {50: "the Far-Gone", 100: "the Unmapped", 200: "the Deep-Charted", 300: "the Bottomless"}
    for n in steps:
        add(f"um_depth60_{n}", f"Depth {n}" if n > 1 else "Through the Gate",
            f"Clear depth {n} of the Unmapped at level 60." if n > 1 else "Clear your first depth of the Unmapped at "
            "level 60.", steps, n, ("um_best", "60"), titles.get(n))
    lsteps = [1, 5, 10, 15, 20, 25, 30, 40, 50, 60, 75, 100]
    for n in lsteps:
        add(f"um_depthlv_{n}", f"Young and Unmapped: Depth {n}" if n > 1 else "Young and Unmapped",
            f"Clear depth {n} of the Unmapped before you reach level 60." if n > 1 else
            "Clear your first depth of the Unmapped before you reach level 60.", lsteps, n, ("um_best", "levelling"),
            "the Young Delver" if n == 50 else None)
    rsteps = [1, 5, 10, 25, 50, 100, 250, 500, 1000]
    rtitles = {250: "the Regular", 1000: "Who Always Goes Back"}
    for n in rsteps:
        add(f"um_runs_{n}", f"{n} Runs Through the Gate" if n > 1 else "The First Run",
            f"Go through the Unmapped gate {n} times." if n > 1 else "Go through the Unmapped gate for the first time.", rsteps, n, ("um_runs",),
            rtitles.get(n))
    dsteps = [10, 25, 50, 100, 250, 500, 1000, 2500, 5000]
    for n in dsteps:
        add(f"um_depths_{n}", f"{n:,} Depths Cleared", f"Clear {n:,} depths of the Unmapped, counting every run.",
            dsteps, n, ("um_stat", "depths"), "the Tireless" if n == 5000 else None)
    csteps = [1, 10, 25, 50, 100, 250]
    for n in csteps:
        add(f"um_checkpoints_{n}", f"{n} {'Checkpoint' if n == 1 else 'Checkpoints'} Banked",
            f"Reach {n} {'checkpoint' if n == 1 else 'checkpoints'} and bank what you found.", csteps, n,
            ("um_stat", "checkpoints"))
    fsteps = [100, 1000, 5000, 10000, 25000, 50000, 100000, 250000]
    for n in fsteps:
        add(f"um_fragments_{n}", f"{n:,} Charted Fragments", f"Bank {n:,} Charted Fragments over all your runs.",
            fsteps, n, ("um_stat", "fragments"), "the Fragment-Rich" if n == 100000 else None)

    # affixes and curses
    from world.unmapped import affixes as AF, curses as CK, events as EV, loadout as LO
    asteps = [1, 2, 3, 4, 5]
    for n in asteps:
        add(f"um_affixes_at_once_{n}", f"{n} {'Affix' if n == 1 else 'Affixes'} at Once",
            f"Clear a depth with {n} {'affix' if n == 1 else 'affixes'} up.", asteps, n, ("um_stat", "most_affixes"),
            "Unbothered" if n == 5 else None)
    every = len(AF.AFFIXES)
    bsteps = sorted({5, 10, 15, 20, every})
    for n in bsteps:
        add(f"um_affixes_{n}", "Every Affix Beaten" if n == every else f"{n} Affixes Beaten",
            "Clear a depth under every affix there is." if n == every else
            f"Clear depths under {n} different affixes.", bsteps, n, ("um_set", "affixes"),
            "Who Has Seen It All Before" if n == every else None)
    every = len(CK.CURSES)
    ksteps = sorted({1, 5, 10, 15, every})
    for n in ksteps:
        add(f"um_curses_{n}", "Every Curse Taken" if n == every else
            f"{n} {'Curse' if n == 1 else 'Curses'} Taken",
            "Take every curse there is, at least once." if n == every else
            f"Take {n} different {'curse' if n == 1 else 'curses'}.", ksteps, n, ("um_set", "curses"),
            "the Accursed" if n == every else None)
    hsteps = [2, 3, 4, 5, 6, 8]
    for n in hsteps:
        add(f"um_curses_at_once_{n}", f"{n} Curses Carried", f"Clear a depth while carrying {n} curses at once.",
            hsteps, n, ("um_stat", "most_curses"), "Who Asked for More" if n == 8 else None)

    # chests, events, gilded doors
    xsteps = [1, 10, 25, 50, 100, 250, 500]
    for n in xsteps:
        add(f"um_chests_{n}", f"{n} {'Chest' if n == 1 else 'Chests'} Opened",
            f"Open {n} {'chest' if n == 1 else 'chests'} in the Unmapped.", xsteps, n, ("um_stat", "chests"),
            "Who Opens Everything" if n == 500 else None)
    msteps = [1, 5, 10, 25, 50, 100]
    for n in msteps:
        add(f"um_mimics_{n}", "It Was a Hollow Chest" if n == 1 else f"{n} Hollow Chests Beaten",
            "Beat a Hollow Chest." if n == 1 else f"Beat {n} Hollow Chests.", msteps, n, ("um_stat", "mimics"),
            None, hidden=True)
    esteps = [1, 10, 25, 50, 100, 250]
    for n in esteps:
        add(f"um_events_{n}", f"{n} Strange {'Thing' if n == 1 else 'Things'}",
            f"Deal with {n} {'event' if n == 1 else 'events'} in the Unmapped.", esteps, n, ("um_stat", "events"))
    every = len([e for e in EV.EVENTS if e not in EV.SPECIAL])
    vsteps = sorted({3, 6, 9, every})
    for n in vsteps:
        add(f"um_event_kinds_{n}", "Every Strange Thing" if n == every else f"{n} Kinds of Strange",
            "Meet every kind of event the Unmapped has." if n == every else
            f"Meet {n} different kinds of event in the Unmapped.", vsteps, n, ("um_set", "event_kinds"),
            "Who Has Seen Strange Things" if n == every else None)
    tsteps = [1, 10, 25]
    for n in tsteps:
        add(f"um_merchants_{n}", f"{n} {'Merchant' if n == 1 else 'Merchants'} Met",
            f"Do business with {n} {'merchant' if n == 1 else 'merchants'} in the Unmapped.", tsteps, n,
            ("um_stat", "merchants"))
    gsteps = [1, 10, 25, 50, 100]
    for n in gsteps:
        add(f"um_gilded_{n}", "Through a Gilded Door" if n == 1 else f"{n} Gilded Doors",
            "Clear a depth behind a gilded door." if n == 1 else f"Clear {n} depths behind gilded doors.", gsteps, n,
            ("um_stat", "gilded"), "the Gilded" if n == 100 else None)

    # warped bosses and the Nemesis (U5)
    wsteps = [1, 10, 25, 50, 100]
    for n in wsteps:
        add(f"um_warped_{n}", "Something Wrong with It" if n == 1 else f"{n} Warped Bosses Beaten",
            "Beat a warped boss." if n == 1 else f"Beat {n} warped bosses.", wsteps, n, ("um_stat", "warped"),
            "the Unwarped" if n == 100 else None)
    nsteps = [1, 5, 10, 25, 50]
    for n in nsteps:
        add(f"um_nemesis_{n}", "Settled It" if n == 1 else f"{n} Nemeses Put Down",
            "Beat a Nemesis." if n == 1 else f"Beat {n} Nemeses.", nsteps, n, ("um_stat", "nemeses"),
            "Who Holds No Grudges" if n == 50 else None)

    # the Outpost
    every = len(LO.BLESSINGS)
    osteps = sorted({1, 5, 10, 25, 50, every})
    for n in osteps:
        add(f"um_blessings_{n}", "Every Blessing" if n == every else
            f"{n} {'Blessing' if n == 1 else 'Blessings'} Bought",
            "Own every blessing the Outpost sells." if n == every else
            f"Own {n} {'blessing' if n == 1 else 'blessings'} from the Outpost.", osteps, n, ("um_owned",),
            "Blessed Beyond Reason" if n == every else None)
    for rank, label in ((5, "Halfway There"), (10, "Fully Blessed")):
        add(f"um_rank_{rank}", label, f"Raise a blessing to rank {rank}.", [5, 10], rank, ("um_top_rank",))
    nsteps = [5, 10, 25]
    for n in nsteps:
        add(f"um_rank10_{n}", f"{n} Blessings at Rank 10", f"Raise {n} blessings to rank 10.", nsteps, n,
            ("um_rank10",))
    lsteps = [4, 5, 6, 7, 8]
    for n in lsteps:
        add(f"um_loaded_{n}", f"{n} Blessings Loaded", f"Have {n} blessings loaded at once.", lsteps, n,
            ("um_loaded",), "the Well Prepared" if n == 8 else None)
    from world.unmapped import curios as CU
    every = len([c for c in CU.shelf() if c["kind"] != "seal"])
    usteps = sorted({1, 5, 10, every})
    for n in usteps:
        add(f"um_curios_{n}", "Every Curio" if n == every else f"{n} {'Curio' if n == 1 else 'Curios'} Bought",
            "Buy every title, form, mount and piece of decor the Outpost sells." if n == every else
            f"Buy {n} {'curio' if n == 1 else 'curios'} from the Outpost.", usteps, n, ("um_curios",),
            "the Outpost's Best Customer" if n == every else None)

    # the originals, once they're in the game
    from world.unmapped.run import ORIGINALS
    every = len(ORIGINALS())
    if every:
        gsteps = sorted({1, 5, 10, 15, every})
        for n in gsteps:
            add(f"um_originals_{n}", "Every Original" if n == every else
                f"{n} {'Original' if n == 1 else 'Originals'} Beaten",
                "Beat every one of the Unmapped's own originals." if n == every else
                f"Beat {n} of the Unmapped's own originals.", gsteps, n, ("um_set", "originals"),
                "Hunter of Originals" if n == every else None)


#: the mounts only a raid's bosses carry (tools/build_collection.py RAID_MOUNTS, the ones that don't need a heroic run)
RAID_MOUNT_IDS = ("unhinged", "shade_of_the_hush", "caged_thunder", "eclipse_kodo", "pearl_ray_of_the_lee", "elk_of_every_window", "anchor_backed_turtle", "marble_destrier", "least_coil", "red_glass_destrier",
                  "wolf_that_fell_upward")


def _raid_achievements(out):
    """RAIDS (24 Dec 2026): each raid, the leviathans and the Seven Under the Lodge cleared, and cleared with nobody
    down; a few for one boss; and the mounts only they carry. A raid boss counts once, whichever week it was."""
    from world.atlas import raid_runs
    from world.zone_gates import sealed
    try:
        runs = [r for r in raid_runs() if r["bosses"] and not sealed(r["run"])]
    except Exception:          # noqa: BLE001
        runs = []
    for r in runs:
        slug, name, nb = _slug(r["run"]), r["run"], len(r["bosses"])
        the = name[0].lower() + name[1:] if name.startswith("The ") else name
        who = f"all of {the}" if "seven" in slug else f"all {nb} bosses of {the}"
        _a(out, f"raid_clear_{slug}", "Raids", f"Cleared: {name}",
           f"Beat {who}. It doesn't have to be in one week.", "epic", nb, ("raid", name))
        _a(out, f"raid_flawless_{slug}", "Raids", f"Everyone Came Home: {name}",
           f"Beat {who} with nobody in your party down when each one falls.", "legendary", nb,
           ("raid_flawless", name))
    if runs:
        _a(out, "raid_count_1", "Raids", "Bigger Than a Dungeon", "Clear any raid.", "epic", 1, ("raids_cleared",), "the Raider")
        _a(out, "raid_count_all", "Raids", "Nothing Left Standing", f"Clear all {len(runs)} raids.", "legendary", len(runs),
           ("raids_cleared",), "the Last One Standing")
    for aid, name, blurb, boss, title in (
            *([] if sealed("Himmelhval") else [("raid_boss_himmelhval", "In Her Own Time", "Take the iron off the Heart of Himmelhval.", "The Heart of Himmelhval", "Who Let Her Sleep")]),
            *([] if sealed("The Eighteen Thrones") else [("raid_boss_eighteen_thrones", "You Can Let Go Now", "Bring down the Oath of Eighteen.", "The Oath of Eighteen", "Who Told the Kings")]),
            *([] if sealed("Longfall") else [("raid_boss_longfall", "Four Miles Down", "Make Uthgar let go.", "Uthgar, King of the Deep", "Who Went Over the Edge")]),
            *([] if sealed("The Three Nights") else [("raid_boss_three_nights", "All the Way to the End", "Get to the end of the third night.", "Himmelhval, the Broken Chain", "Who Sang It Back")]),
            ("raid_boss_cairne", "Rest Now, Old Bull", "Beat Cairne Bloodhoof on the Fallen Bluff.",
             "Cairne Bloodhoof, Unmade", "Who Climbed the Bluff"),
            ("raid_boss_champion", "She Expected More", "Beat Morrigan's Champion.", "Morrigan's Champion",
             "Morrigan's Disappointment"),
            ("raid_boss_thrundvar", "Full at Last", "Beat Thrundvar in the Underforge of the First House.",
             "Thrundvar, the Engine That Hungers", None),
            ("raid_boss_tethys", "Only a Shadow", "Beat the Shadow of Tethys in the Sunless Call.", "Shadow of Tethys",
             None),
            ("raid_boss_hinge", "Left the Door Open", "Beat the Hinge in Gallery Zero.", "The Hinge", None)):
        _a(out, aid, "Raids", name, blurb, "epic" if title is None else "legendary", 1, ("raid_boss", boss), title)
    n = len(RAID_MOUNT_IDS)
    _a(out, "raid_mounts_1", "Raids", "It Followed Me Home", "Learn a mount that only a raid boss carries.", "epic", 1,
       ("raid_mounts",))
    _a(out, "raid_mounts_all", "Raids", "The Strangest Stable", f"Learn all {n} mounts that only raid bosses carry.",
       "legendary", n, ("raid_mounts",), "the Stablemaster of Terrible Things")


def _challenges(out, runs):
    """CHALLENGES (Kyle: "challenges / harder achievements are good too"): feats you have to go out of your way for.
    Flawless means nobody in the party is down when the boss falls; alone means nobody but you."""
    heroic = [r for r in runs if r["levels"][1] >= 55]
    # Dire Maul (21 Dec 2026): the Gordok's tribute (world/gordok_tribute.py) and the library (world/class_books.py)
    _a(out, "gordok_tribute", "Challenges", "Nobody Got Hurt, Mostly",
       "Beat King Gordok on heroic with at least three of his guards still standing.", "rare", 1, ("tally", "gordok_tribute"))
    _a(out, "gordok_tribute_all", "Challenges", "Long Live the King",
       "Beat King Gordok on heroic with all five of his guards still standing.", "legendary", 1,
       ("tally", "gordok_tribute_all"), "King of the Gordok")
    # The giants that walk (22 Dec 2026, world/roaming.py)
    _a(out, "giant_king_mosh", "Challenges", "The King Stood Aside", "Beat King Mosh, wherever he's walking.", "rare", 1,
       ("tally", "giant:King Mosh"))
    _a(out, "giant_the_duchess", "Challenges", "She'll Remember You", "Beat the Duchess on the Terror Run.", "rare", 1,
       ("tally", "giant:The Duchess"))
    for n, title in ((1, None), (10, "the Fleet of Foot")):
        _a(out, f"giants_lost_{n}", "Challenges", "Too Wide for the Trees" if n == 1 else "Still Faster Than Lunch",
           f"Get away from a giant that's chasing you{'' if n == 1 else f' {n} times'}.", "uncommon" if n == 1 else "epic",
           n, ("tally", "giants_lost"), title)
    for n, title in ((1, None), (5, None), (15, "the Librarian")):
        _a(out, f"class_books_{n}", "Challenges", "Returned to the Library" if n == 1 else f"{n} Books Returned",
           f"Have Lorekeeper Lydros rebind {'a class book' if n == 1 else f'{n} class books'} in Dire Maul.",
           "rare" if n == 1 else "epic", n, ("tally", "class_book"), title)
    for r in heroic:
        _a(out, f"flawless_{_slug(r['run'])}", "Challenges", f"Flawless: Heroic {r['run']}",
           f"Beat every boss in {r['run']} on heroic with nobody in your party down when each one falls.", "legendary",
           len(r["bosses"]), ("flawless_run", r["run"]))
    for n, title in ((1, None), (5, "the Untouchable"), (10, "the Flawless")):
        _a(out, f"flawless_runs_{n}", "Challenges", f"{n} Flawless Heroic {'Dungeon' if n == 1 else 'Dungeons'}",
           f"Earn the flawless challenge of {n} heroic {'dungeon' if n == 1 else 'dungeons'}.",
           "epic" if n == 1 else "legendary", n, ("flawless_runs",), title)
    for n, title in ((10, None), (50, "Not a Scratch"), (150, None)):
        _a(out, f"flawless_bosses_{n}", "Challenges", f"{n} Bosses Without a Fall",
           f"Beat {n} different dungeon bosses with nobody in your party down at the end.",
           "rare" if n < 50 else "epic", n, ("flawless_bosses",), title)
    for n, title in ((1, None), (10, None), (25, "the Lone Wolf"), (60, "Army of One")):
        _a(out, f"solo_{n}", "Challenges", f"Alone: {n} Dungeon {'Boss' if n == 1 else 'Bosses'}",
           f"Beat {n} different dungeon {'boss' if n == 1 else 'bosses'} with no companions at your side.",
           "rare" if n < 10 else "epic" if n < 60 else "legendary", n, ("solo_bosses",), title)
    for n, title in ((10, None), (25, "the Completionist"), (50, "Who Read Every Word")):
        _a(out, f"every_tale_{n}", "Challenges", f"Every Tale, {n} Times Over",
           f"Finish every quest in {n} different zones.", "epic" if n < 50 else "legendary", n, ("every_tale",), title)
    for aid, name, blurb, measure, rar, title in (
            ("archery_45", "Bullseye Summer", "Score 45 or more at the Midsummer archery.", ("game_score", "archery", 45),
             "epic", None),
            ("archery_50", "Five in the Gold", "Score a perfect 50 at the Midsummer archery.",
             ("game_score", "archery", 50), "legendary", "Deadeye"),
            ("race_fast", "Wind at Your Heels", "Run the Blossom Fair footrace close to the fastest it can be run.",
             ("race_fast", 1.08), "epic", None),
            ("cooking_50", "A Feast for the Judges", "Score a perfect 50 in the Harvest Feast's cooking contest.",
             ("game_score", "cooking", 50), "legendary", "the Feastmaker"),
            ("perfect_year", "A Perfect Year", "Win the footrace, the archery and the cooking contest, and find every "
             "lantern, all in the same year.", ("perfect_year",), "legendary", "Pride of the Town")):
        _a(out, aid, "Challenges", name, blurb, rar, 1, measure, title)


def _slug(s):
    import re
    return re.sub(r"[^a-z0-9]+", "_", s.lower()).strip("_")


def _zone_counts():
    try:
        from world.quest_manager import get_quest_manager
        from world.zone_keys import zone_key
        out = {}
        for q in get_quest_manager().quests.values():
            z = zone_key(getattr(q, "zone", None) or "")          # "the_abyssal_sands" and "abyssal_sands" are one place
            if z:
                out[z] = out.get(z, 0) + 1
        return out
    except Exception:          # noqa: BLE001
        return {}


_BY_ID = None
_PREFIXED = {}


def _ids_with(prefix, but_not=None):
    """The ids starting with prefix (and not with but_not), worked out once: progress() counted them by walking every
    achievement each time."""
    key = (prefix, but_not, len(all_achievements()))
    if key not in _PREFIXED:
        _PREFIXED[key] = [x["id"] for x in all_achievements() if x["id"].startswith(prefix)
                          and not (but_not and x["id"].startswith(but_not))]
    return _PREFIXED[key]


def get(aid):
    # a dict, built once: the Collection's Achievements tab looks up every card every frame, and a scan of 1,248 per
    # lookup made the tab cost ~35 ms a frame (Kyle, 19 Dec 2026: "Ensure no massive lag spikes")
    global _BY_ID
    if _BY_ID is None or len(_BY_ID) != len(all_achievements()):
        _BY_ID = {a["id"]: a for a in all_achievements()}
    return _BY_ID.get(aid)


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


_ZONE_DONE = {"key": None, "counts": {}}


def _zone_done_counts():
    """Quests finished in each zone, counted in one pass and kept until a quest's status changes. Counting it again
    for each of the 266 zone achievements made every check half a second, a stutter every four seconds anywhere in the
    world (Kyle, 16 Dec 2026: "a lot of zones are stuttering badly")."""
    from world.quest_manager import get_quest_manager
    from world.quest import Quest, QuestStatus
    from world.zone_keys import zone_key
    qm = get_quest_manager()
    key = (id(qm), len(qm.quests), Quest.STATUS_VERSION)
    if _ZONE_DONE["key"] != key:
        counts = {}
        for q in qm.quests.values():
            if q.ever_done:
                z = zone_key(getattr(q, "zone", None) or "")
                counts[z] = counts.get(z, 0) + 1
        _ZONE_DONE["key"], _ZONE_DONE["counts"] = key, counts
    return _ZONE_DONE["counts"]


_LEARNED = {"key": None, "by_kind": {}}


def _learned_of_kind(kind):
    """The Collection's learned entries of one kind, sorted once per change to the Collection rather than once per
    achievement that counts them."""
    from world.collection import entries
    col = _col()
    key = (id(col), len(col.learned))
    if _LEARNED["key"] != key:
        by_kind = {}
        for e in entries():
            if col.has(e["id"]):
                by_kind.setdefault(e["kind"], []).append(e)
        _LEARNED["key"], _LEARNED["by_kind"] = key, by_kind
    if kind is None:
        return [e for group in _LEARNED["by_kind"].values() for e in group]
    return _LEARNED["by_kind"].get(kind, [])


def progress(a, player=None, party=None):
    """How far along you are: a number to compare with a["need"]."""
    m = a["measure"]
    k = m[0]
    try:
        if k == "zone":
            return _zone_done_counts().get(_zk(m[1]), 0)
        if k == "stories":
            return sum(1 for aid in _ids_with("zone_", "zone_all_") if done(aid))
        if k in ("prestige", "stars", "borrowed", "sky_classes", "disciplines", "crew_prestige", "challenge", "challenges", "challenge_stack"):
            return _sky_measure(k, m, player, party)
        if k == "level":
            return int(getattr(player, "level", 0) or 0)
        if k == "prof":
            return int((getattr(player, "profession_skills", None) or {}).get(m[1], 0) or 0)
        if k == "prof_count":
            return sum(1 for v in (getattr(player, "profession_skills", None) or {}).values() if v >= m[1])
        if k == "dungeon":
            from world.atlas import catalogue, record, bosses_for
            run = next((r for r in catalogue() if r["run"] == m[1]), None)
            rec = record()
            return sum(1 for b in bosses_for(run, m[2]) if rec.has_killed(b, m[2]))
        if k in ("raid", "raid_flawless"):
            from world.atlas import raid_runs, record
            run = next((r for r in raid_runs() if r["run"] == m[1]), None)
            rec = record()
            has = rec.has_killed if k == "raid" else rec.has_flawless
            return sum(1 for b in (run or {}).get("bosses", []) if has(b, "normal") or has(b, "heroic"))
        if k == "raids_cleared":
            return sum(1 for aid in _ids_with("raid_clear_") if done(aid))
        if k == "raid_boss":
            from world.atlas import record
            return 1 if record().has_killed(m[1], "normal") or record().has_killed(m[1], "heroic") else 0
        if k == "raid_mounts":
            from world.collection import learned
            return sum(1 for x in RAID_MOUNT_IDS if learned(x))
        if k == "mythics":
            return sum(1 for a in all_achievements() if a["measure"][0] == "dungeon" and a["measure"][2] == "mythic" and done(a["id"]))
        if k == "dungeons":
            return sum(1 for aid in _ids_with("dungeon_") if done(aid))
        if k == "bond":
            from world.bond_manager import get_bond_manager
            bm = get_bond_manager()
            return sum(1 for b in _bonds(bm) if b.stage >= m[1])
        if k == "exalted":
            from world.faction_manager import get_faction_manager
            return sum(1 for f in get_faction_manager().factions.values() if f.tier_id() == "exalted")
        if k == "col":
            return len(_learned_of_kind(m[1]))
        if k == "col_rarity":
            return sum(1 for e in _learned_of_kind(m[1]) if e.get("rarity") == m[2])
        if k == "riding":
            from world.travel_manager import get_travel_manager
            return int(getattr(get_travel_manager(), "riding_rank", 0) or 0)
        if k == "rep_tier":
            from world.faction_manager import get_faction_manager
            return 1 if get_faction_manager().at_least(m[1], m[2]) else 0
        if k == "rep_count":
            from world.faction_manager import get_faction_manager
            fm = get_faction_manager()
            return sum(1 for fid, f in fm.factions.items() if not getattr(f, "secret", False)
                       and fm.at_least(fid, m[1]))
        if k == "flawless_run":
            from world.atlas import catalogue, record
            run = next((r for r in catalogue() if r["run"] == m[1]), None)
            rec = record()
            return sum(1 for b in (run or {}).get("bosses", []) if rec.has_flawless(b, "heroic"))
        if k == "flawless_runs":
            return sum(1 for x in all_achievements() if x["id"].startswith("flawless_") and
                       x["measure"][0] == "flawless_run" and done(x["id"]))
        if k == "flawless_bosses":
            from world.atlas import record
            return len(record().flawless)
        if k == "solo_bosses":
            from world.atlas import record
            return len(record().solo)
        if k == "stat":
            side = [player] + list(getattr(party, "members", []) or [])
            return int(max(float(getattr(c, m[1], 0) or 0) for c in side if c is not None))
        if k == "quest_done":
            from world.quest_manager import get_quest_manager
            from world.quest import QuestStatus
            q = get_quest_manager().quests.get(m[1])
            return 1 if q is not None and q.ever_done else 0
        if k == "chains_done":
            return sum(1 for aid in _ids_with("chain_") if done(aid))
        if k == "tally":
            from world.atlas import record
            if m[1].startswith("suit:"):
                _note_suits(player, party)
            return record().count(m[1])
        if k == "suits":
            from world.atlas import record
            return sum(1 for sid in _road_sets() if record().count(f"suit:{sid}"))
        if k == "joined":
            from world.atlas import record
            from world.joined_weapons import everything
            return sum(1 for w in everything() if record().count(f"joined:{w}"))
        if k == "raid_tier":
            from world.raid_tiers import beaten
            return int(beaten(m[1], m[2]))
        if k == "raid_tiers":
            return sum(1 for x in all_achievements() if x["measure"][0] == "raid_tier" and x["measure"][2] == m[1] and done(x["id"]))
        if k == "mythic_key":
            from world.mythic import highest_key
            return highest_key()
        if k == "storied":
            return len(getattr(player, "storied", None) or {})
        if k == "kings":
            from world.quest_manager import get_quest_manager
            quests = get_quest_manager().quests
            return sum(1 for q in KINGS if q in quests and quests[q].ever_done)
        if k == "bosses":
            from world.atlas import record, run_of_boss
            rec = record()
            return sum(1 for b in rec.killed if rec.has_killed(b, m[1]) and run_of_boss(b))
        if k == "visited":
            from world.travel_manager import get_travel_manager
            from world.hidden_zones import is_hidden
            return sum(1 for z in getattr(get_travel_manager(), "visited_zones", set()) if not is_hidden(z))
        if k == "secrets":
            from world.secrets import get_secrets
            return len(get_secrets().found)
        if k == "found":
            from world.travel_manager import get_travel_manager
            from world.hidden_zones import registry
            seen = getattr(get_travel_manager(), "visited_zones", set())
            return sum(1 for z, v in registry().items() if v.get("kind") == m[1] and z in seen)
        if k == "killed":
            from world.atlas import record
            rec = record()
            return 1 if (rec.has_killed(m[1], "normal") or rec.has_killed(m[1], "heroic")) else 0
        if k == "sworn_one":
            from world.bond_manager import get_bond_manager
            b = get_bond_manager().get(m[1])
            return 1 if b is not None and b.stage >= 4 else 0
        if k == "recipes":
            return len(getattr(player, "known_recipes", ()) or ())
        if k == "gold":
            from entities.coins import whole_gold
            return whole_gold(getattr(party, "copper", 0))
        if k == "every_tale":
            return sum(1 for x in all_achievements() if x["id"].startswith("zone_all_") and done(x["id"]))
        if k.startswith("um_"):
            return _um_progress(m)
        from world.town.state import own_town
        t = own_town()                      # your own town's progress, never a friend's you're visiting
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
        if k == "game_score":
            return 1 if any(float((day.get(m[1]) or {}).get("score", -1)) >= m[2] for day in t.games.values()) else 0
        if k == "race_fast":
            return 1 if any(0 < float((day.get("race") or {}).get("shown", 99)) <= m[1] for day in t.games.values()) \
                else 0
        if k == "perfect_year":
            years = {}
            for day, games in t.games.items():
                y = int(day) // 120
                for g in ("race", "archery", "cooking", "lanterns"):
                    if (games.get(g) or {}).get("place") == 1:
                        years.setdefault(y, set()).add(g)
            return 1 if any(len(v) == 4 for v in years.values()) else 0
        if k == "furniture":
            return sum(len(v) for v in t.interiors.values())
        if k == "walls":
            return sum(len(v) for v in t.interior_walls.values())
    except Exception:          # noqa: BLE001
        return 0
    return 0


def _um_progress(m):
    """The Unmapped's counts (world/unmapped/run.records and stats, world/unmapped/loadout, curios)."""
    from world.unmapped import run as R
    k = m[0]
    if k == "um_best":
        return int(R.records()["best"].get(m[1], 0))
    if k == "um_runs":
        return int(R.records().get("runs", 0))
    if k == "um_stat":
        return int(R.stats()[m[1]])
    if k == "um_set":
        return len(R.stats()[m[1]])
    from world.unmapped import loadout as LO
    if k == "um_owned":
        return len(LO.owned())
    if k == "um_top_rank":
        return max(LO.owned().values() or [0])
    if k == "um_rank10":
        return sum(1 for v in LO.owned().values() if v >= LO.MAX_RANK)
    if k == "um_loaded":
        return len(LO.loaded())
    if k == "um_curios":
        from world.unmapped import curios as CU
        return sum(1 for c in CU.shelf() if c["kind"] != "seal" and CU.owned(c["id"]))
    return 0


def _bonds(bm):
    for attr in ("bonds", "_bonds", "records"):
        d = getattr(bm, attr, None)
        if isinstance(d, dict):
            return list(d.values())
    return []


def mount_of(aid):
    """The Collection mount an achievement gives (tools/build_collection.ACHIEVEMENT_MOUNTS, sheets AM1 and AM2), or
    None. Kyle, 12 Dec 2026: unique mounts as rewards for the hardest achievements."""
    from world import collection as C
    for e in C.entries():
        if e["kind"] == "mount" and (e.get("effect") or {}).get("achievement") == aid:
            return e
    return None


def check(player=None, party=None):
    """Earn every achievement that's now complete. Returns [achievement] newly earned (with its rewards given)."""
    new = []
    col = _col()
    changed = False
    # an achievement can count others (titles, mounts, achievements earned), so one earned in a pass can complete
    # another: go round again until a pass earns nothing, so a single check gives everything that's now complete
    for _round in range(10):
        earned_now = False
        for a in all_achievements():
            if done(a["id"]):
                continue
            if progress(a, player, party) >= a["need"]:
                _award(col, a)
                new.append(a)
                changed = earned_now = True
        if not earned_now:
            break
    if changed:
        col.save()
    return new


_CURSOR = 0


def _award(col, a):
    col.learned[PREFIX + a["id"]] = int(time.time())
    if a["title"]:
        col.learned[title_id(a["id"])] = int(time.time())
    m = mount_of(a["id"])
    if m is not None:
        col.learned[m["id"]] = int(time.time())


def check_step(player=None, party=None, budget=0.002):
    """check() a slice at a time. Kyle, 19 Dec 2026: "Ensure no massive lag spikes (checking for achievements...)".
    A whole pass reads the progress of every achievement not yet earned, up to ~100 ms on a mid-game save, and the
    overworld ran one in a single frame every four seconds. This walks the list from where it stopped last time and
    stops when `budget` seconds are used, so a full pass is spread over a few frames and no frame waits on it. One
    earned in this slice can complete another further on; the walk reaches it, and one behind is caught next lap."""
    global _CURSOR
    L = all_achievements()
    if not L:
        return []
    new, col = [], _col()
    start = time.perf_counter()
    looked = 0
    while looked < len(L):
        a = L[_CURSOR % len(L)]
        _CURSOR = (_CURSOR + 1) % len(L)
        looked += 1
        if not done(a["id"]) and progress(a, player, party) >= a["need"]:
            _award(col, a)
            new.append(a)
        if looked % 8 == 0 and time.perf_counter() - start > budget:
            break
    if new:
        col.save()
    return new


def earned_line(a):
    """What to say when it's earned."""
    bits = [f"Achievement earned: {a['name']}."]
    if a.get("piece"):
        bits.append(f"{a['piece']['name']} can stand in your town now.")
    if a.get("title"):
        bits.append(f"You've earned a title: {a['title']}.")
    m = mount_of(a["id"])
    if m is not None:
        bits.append(f"A new mount is yours: the {m['effect']['mount_name']}.")
    return " ".join(bits)


#: the picture on a card with no set piece to show, by what it measures (the town's interior art)
ART = {"zone": "ip_map_table", "stories": "ip_book_stall", "level": "ip_armour_display", "prof": "ip_anvil",
       "prof_count": "ip_engineer_bench", "dungeon": "ip_dragon_skull", "dungeons": "ip_weapon_mount",
       "raid": "ip_dragon_skull", "raid_flawless": "ip_shield_wall", "raids_cleared": "ip_weapon_mount",
       "raid_boss": "ip_weapon_rack", "raid_mounts": "ip_saddle_stand",
       "bond": "ip_tea_table", "exalted": "ip_tapestry", "col": "ip_trophy_cabinet", "town_rank": "ip_globe",
       "settlers": "ip_bed_double", "buildings": "ip_carpenter_bench", "raids": "ip_weapon_rack",
       "seasons": "ip_crystal_lamp", "game": "ip_lute_stand", "games_all": "ip_trophy_cabinet",
       "furniture": "ip_armchair", "walls": "ip_crates", "rep_tier": "ip_tapestry", "rep_count": "ip_tapestry",
       "col_rarity": "ip_saddle_stand", "riding": "ip_saddle_stand", "flawless_run": "ip_dragon_skull",
       "flawless_runs": "ip_armour_display", "flawless_bosses": "ip_shield_wall", "solo_bosses": "ip_weapon_rack",
       "every_tale": "ip_bookcase", "game_score": "ip_trophy_cabinet", "race_fast": "ip_trophy_cabinet",
       "perfect_year": "ip_trophy_cabinet", "visited": "ip_map_table", "secrets": "ip_chest_small",
       "found": "ip_shard_case", "killed": "ip_dragon_skull", "sworn_one": "ip_tea_table", "recipes": "ip_book_stall",
       "gold": "ip_gold_table", "tally": "ip_notice_board", "bosses": "ip_weapon_rack",
       "stat": "ip_armour_stand",
       "quest_done": "ip_map_table", "chains_done": "ip_map_table", "raid_tier": "ip_dragon_skull", "raid_tiers": "ip_weapon_mount", "mythic_key": "ip_weapon_mount", "storied": "ip_book_stall",
       "suits": "ip_armour_display", "joined": "ip_weapon_rack", "kings": "ip_tapestry"}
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
    if m[0] == "col" and m[1] == "mount":
        return "assets/props/interiors/ip_saddle_stand.png"
    if m[0].startswith("um_"):
        if m[-1] == "mimics":
            return "assets/creatures/um_hollow_chest.png"
        if m[-1] == "chests":
            return "assets/tiles/stranglethorn/props/stv_strongbox.png"
        try:
            from world.town.catalog import BUILDINGS
            b = "unmapped_outpost" if m[0] in ("um_owned", "um_top_rank", "um_rank10", "um_loaded", "um_curios") \
                else "unmapped_gate"
            return BUILDINGS[b]["sprite"]
        except Exception:          # noqa: BLE001
            pass
    return f"assets/props/interiors/{ART.get(m[0], 'ip_trophy_cabinet')}.png"


# ---------------------------------------------------------------------- for the Collection's tab
CATS = ["Zones", "Quest Chains", "Dungeons", "Raids", "Callboards", "Challenges", "Prestige", "Exploring", "Secrets", "Character", "Professions", "Companions", "Factions",
        "Mounts", "Collection", "Your Town", "The Unmapped"]


#: achievement points by rarity, in tens (Kyle: "Slap an achievement score on each achievement lmao. Like increments
#: of 10")
POINTS = {"common": 10, "uncommon": 20, "rare": 30, "epic": 40, "legendary": 50}


def points(a):
    return POINTS.get(a["rarity"], 10)


def score():
    """(points earned, points there are)."""
    L = all_achievements()
    return sum(points(a) for a in L if done(a["id"])), sum(points(a) for a in L)


def entries():
    """The tab's cards, as Collection-shaped entries. A hidden feat shows as ??? until it's done, so the tab never says
    what or where it is."""
    out = []
    for a in all_achievements():
        secret = a.get("hidden") and not done(a["id"])
        out.append({"id": PREFIX + a["id"], "ach": a["id"], "name": "???" if secret else a["name"],
                    "blurb": "A hidden feat. You'll know it when it happens." if secret else a["blurb"],
                    "rarity": a["rarity"], "kind": "achievement", "cat": a["cat"], "effect": {}, "icon_id": None,
                    "secret": bool(secret)})
    return out
