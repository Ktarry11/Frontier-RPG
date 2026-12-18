"""Raids on your town (claude/unmapped_town_design.md, 3.7). Kyle's calls:
  * real fights: 2 to 3 waves, then a named leader, as normal turn-based fights;
  * raiders are biome locals, things that followed you out of the Unmapped, bandits, or a faction's enemies;
  * a raid only happens while you're in town, rolled every few market days; you never have to rush back for one;
  * ignore it or leave and your settlers drive it off: no reward, happiness dips slightly, no rent lost;
  * win and you get spoils (materials); lose a fight you took on and you lose that market day's rent and yields, and
    your settlers are shaken;
  * nothing you built is ever destroyed.

HOW IT RUNS. Each market day the town is RAID_RANK or more, it's been GAP days since the last raid and you're in
town, there's a CHANCE of raiders. They gather at the edge of your land (the town news and a notice say where) and
wait there until the end of the next market day. Walk up to them and the fight starts, run by the scripted-fight
runner (world/quest_fights.py, fight id FIGHT_ID): the waves back to back, then the leader. The raiders are always
at your party's level.

WHO COMES. Twelve kinds of raider. At first the land the town is on decides (BY_BIOME): murlocs and naga on the
coast, wolves and quilboar in the woods, yetis in the snow. As the town's rank grows, word spreads and the other kinds
open up a few at a time, until any of them can come (kinds_for, ALL_OPEN_RANK). Each kind has two named leaders of their own (Kyle's
RL1 art, tools/build_town_raid_leaders.py), and the raid brings one of them, a little above the party's level, with
one of their own beside them. Their kits are written for level 40 and follow the party's level up or down, and so do
the everyday creatures in the waves (rescale_kits, world/quest_fights.py). Raiders from the Unmapped (the Stitched
Captain, HELD) and faction enemies come with the Unmapped and envoys' quarrels.
"""
import random

from world.town.state import get_town

FIGHT_ID = "town_raid"
RAID_RANK = 3
GAP = 4
CHANCE = 0.5
LEADER_LEVELS = 2
#: how long the raiders wait before your settlers see them off, in market days after the one they came
WAIT = 1
#: happiness: settlers shaken by a lost fight, or a little unsettled by raiders your settlers had to drive off
SHAKEN = (-8, 2)          # (points, market days)
UNSETTLED = (-3, 1)
SPOILS = {"goods": (12, 20), "gathered": (3, 6), "copper_per_level": 60}

KINDS = {
    "bandits": {"name": "bandits", "waves": [["Road Bandit", "Road Bandit"], ["Bandit Cutthroat", "Bandit Outrider"],
                                              ["Bandit Bombardier", "Road Bandit", "Bandit Cutthroat"]],
                "helper": "Bandit Cutthroat",
                "leaders": [("Mara Coldhand", "A woman in a red hooded coat steps out with a hooked knife in each "
                                              "hand. That'll be Mara Coldhand."),
                            ("Old Dace Fennick", "An old one-eyed man in a battered hat levels a crossbow the size "
                                                 "of a door. Old Dace Fennick never misses twice.")],
                "news": "Bandits have been seen gathering at the edge of town. They're after whatever isn't nailed "
                        "down.",
                "intro": "The bandits see you coming and draw their knives.",
                "between": ["More of them come out of the trees.", "Their leader's men close ranks."],
                "won": "The last of the bandits breaks and runs. Your settlers come out to see them off."},
    "quilboar": {"name": "quilboar", "waves": [["Bristleback Raider", "Bristleback Raider"],
                                                ["Bristleback Battleboar", "Bristleback Raider Shaman"],
                                                ["Bristleback Raider", "Bristleback Raider Shaman",
                                                 "Bristleback Battleboar"]],
                 "helper": "Bristleback Battleboar",
                 "leaders": [("Tuskmother Grukka", "A huge grey quilboar with brambles woven through her quills "
                                                   "plants her staff. Tuskmother Grukka has come for her share."),
                             ("Bristlechief Oggar", "A quilboar in spiked bark armour shoves to the front, one iron "
                                                    "tusk gleaming. Bristlechief Oggar wants a fight.")],
                 "news": "A quilboar war band is massing at the edge of town, squealing and beating their shields.",
                 "intro": "The quilboar charge, tusks first.",
                 "between": ["Another band comes crashing through the brush.", "Their war chief's guard closes in."],
                 "won": "The war band scatters back into the wild. The town is quiet again."},
    "wolves": {"name": "wolves", "waves": [["Rabid Wolf", "Rabid Wolf"], ["Blackneedle Wolf", "Rabid Wolf"],
                                            ["Blackneedle Wolf", "Blackneedle Wolf", "Rabid Wolf"]],
               "helper": "Blackneedle Wolf",
               "leaders": [("Old Greyjaw", "A wolf far too big to be a wolf comes out of the dark, a broken chain "
                                           "dragging from its collar. The pack calls him Old Greyjaw."),
                           ("Hollowmother", "A pale she-wolf walks out with frost on her breath and her eyes like "
                                            "cold water. The others make way for the Hollowmother.")],
               "news": "A pack of wolves has come down from the wild, hungry and bold, and it's circling the edge of "
                       "town.",
               "intro": "The wolves spread out to surround you.",
               "between": ["More eyes shine in the dark beyond.", "The pack draws in tighter."],
               "won": "The pack slinks back into the wild. Nobody will be losing any livestock tonight."},
    "harpies": {"name": "harpies", "waves": [["Harpy", "Harpy"], ["Witchwing Harpy", "Harpy Windcaller"],
                                              ["Harpy", "Witchwing Harpy", "Harpy Windcaller"]],
                "helper": "Harpy Windcaller",
                "leaders": [("Skraeva Stormshriek", "Thunder cracks overhead and a harpy in a bone diadem drops out "
                                                    "of it with sparks between her talons. Skraeva Stormshriek has "
                                                    "arrived."),
                            ("Widow Kessra", "A black-feathered harpy in a torn lace veil lands on the nearest roof "
                                             "and leers down at you. Widow Kessra likes shiny things.")],
                "news": "Harpies are circling over the edge of town, shrieking at each other. They've spotted "
                        "something they like.",
                "intro": "The harpies dive at you, talons first.",
                "between": ["More of them wheel down out of the sky.", "The flock screams and closes in."],
                "won": "The harpies scatter into the clouds, still screeching. The sky goes quiet."},
    "ogres": {"name": "ogres", "waves": [["Ogre Maul-Hand", "Boulderfist Ogre"],
                                          ["Boulderfist Ogre", "Dustbelch Ogre-Mage"],
                                          ["Ogre Maul-Hand", "Boulderfist Ogre", "Dustbelch Ogre-Mage"]],
              "helper": "Ogre Maul-Hand",
              "leaders": [("Gorvul the Gate-Breaker", "A two-headed ogre comes stomping up with a log bound in "
                                                       "iron. One head's furious and the other's grinning. That's "
                                                       "Gorvul the Gate-Breaker."),
                          ("Mother Mogga", "A fat old ogre with a cooking pot for a helmet waddles forward, a "
                                           "burning skull on her staff. Mother Mogga is hungry.")],
              "news": "Ogres are stamping about at the edge of town, arguing loudly about who gets to eat what.",
              "intro": "The ogres stop arguing long enough to charge.",
              "between": ["Two more come lumbering up behind them.", "The ground shakes as the big ones come."],
              "won": "The ogres lumber off, still arguing about whose fault it was."},
    "murlocs": {"name": "murlocs", "waves": [["Murloc Tidehunter", "Murloc Netcaster"],
                                              ["Murloc Spearfisher", "Murloc Oracle"],
                                              ["Murloc Flesheater", "Murloc Tidehunter", "Murloc Oracle"]],
                "helper": "Murloc Spearfisher",
                "leaders": [("Glurrga the Deep", "A huge old murloc crusted with barnacles hauls itself up with a "
                                                 "whalebone harpoon. The rest of them call it Glurrga the Deep."),
                            ("Tide-Mother Sshalva", "Water rises around a tall naga with four arms and a trident. "
                                                    "The murlocs bow to the Tide-Mother Sshalva.")],
                "news": "Murlocs have come up out of the water at the edge of town, and they're making that noise.",
                "intro": "The murlocs gurgle and rush you.",
                "between": ["More of them slap up out of the shallows.", "The whole tribe comes splashing in."],
                "won": "The murlocs flee back to the water, gurgling. Someone will have to wash the road."},
    "naga": {"name": "naga", "waves": [["Naga Warrior", "Naga Myrmidon"], ["Naga Coastguard", "Naga Siren"],
                                        ["Naga Warrior", "Naga Tidecaller", "Naga Siren"]],
             "helper": "Naga Warrior",
             "leaders": [("Ssarvok Riptide", "A broad naga in coral and iron plate rises up with a glaive as long "
                                             "as he is. Ssarvok Riptide doesn't waste words."),
                         ("Tide-Mother Sshalva", "Water rises around a tall naga with four arms and a trident. The "
                                                 "Tide-Mother Sshalva has come to see your town for herself.")],
             "news": "Naga have come up from the sea and they're coiled at the edge of town, watching your settlers.",
             "intro": "The naga raise their weapons and slither forward.",
             "between": ["More of them glide up out of the surf.", "Their guard closes round their leader."],
             "won": "The naga slip back into the sea. The tide goes out a little further than usual."},
    "centaurs": {"name": "centaurs", "waves": [["Kolkar Raider", "Kolkar Outrunner"],
                                                ["Kolkar Marauder", "Kolkar Windseer"],
                                                ["Kolkar Raider", "Kolkar Marauder", "Kolkar Stormer"]],
                 "helper": "Kolkar Scoutrider",
                 "leaders": [("Kolrah Sunscorch", "A tall centaur in war paint rides up with a long spear and a "
                                                  "shield hung with feathers. Kolrah Sunscorch has come for your "
                                                  "horses."),
                             ("Hagga Dustmane", "A grey-maned centaur with beads in her braids draws a bow nearly "
                                                "as tall as she is. Hagga Dustmane is already aiming.")],
                 "news": "Centaur raiders are riding circles at the edge of town, whooping and kicking up dust.",
                 "intro": "The centaurs wheel round and come at you at a gallop.",
                 "between": ["Another band rides in out of the dust.", "Their riders close round in a ring."],
                 "won": "The centaurs gallop off into the dust. You can hear them for a long time."},
    "yetis": {"name": "yetis", "waves": [["Mountain Yeti", "Mountain Yeti"], ["Hoarfrost Yeti", "Rimefist Yeti"],
                                          ["Meltwater Yeti", "Hoarfrost Yeti", "Rimefist Yeti"]],
              "helper": "Mountain Yeti",
              "leaders": [("Old Hoarmaw", "A huge old yeti with broken tusks and icicles in his beard comes out of "
                                          "the snow dragging a tree trunk. Old Hoarmaw is in a mood."),
                          ("The Rime King", "A blue-white yeti in a crown of ice and a whole bear's pelt walks out "
                                            "of the cold. The Rime King wants your stores.")],
              "news": "Yetis have come down out of the cold to the edge of town. They can smell the food stores.",
              "intro": "The yetis roar and come at you.",
              "between": ["Two more shoulder out of the snow.", "The biggest ones come down last."],
              "won": "The yetis lumber back into the cold. The snow covers their tracks before long."},
    "satyrs": {"name": "satyrs", "waves": [["Satyr Trickster", "Satyr Cultist"], ["Satyr Ravager", "Satyr Soulstealer"],
                                            ["Moonless Satyr", "Satyr Ravager", "Satyr Soulstealer"]],
               "helper": "Satyr Ravager",
               "leaders": [("Horned Vessir", "A satyr with long curling horns strolls out grinning, purple smoke "
                                             "curling off one hand. Horned Vessir thinks this is funny."),
                           ("The Lady of Thorns", "A satyr with antlers hung with dead flowers steps out of the "
                                                  "trees. The Lady of Thorns doesn't smile.")],
               "news": "Satyrs are lurking in the trees at the edge of town. You can hear them laughing.",
               "intro": "The satyrs stop laughing and draw their blades.",
               "between": ["More of them slip out of the shadows.", "The air smells of smoke and rot."],
               "won": "The satyrs melt back into the trees. The laughing stops."},
    "troggs": {"name": "troggs", "waves": [["Stonevault Trogg", "Dig Trogg"],
                                            ["Stonevault Bonesnapper", "Stonevault Oracle"],
                                            ["Stonevault Brute", "Stonevault Ambusher", "Stonevault Oracle"]],
               "helper": "Stonevault Brute",
               "leaders": [("Grubnash the Deepdigger", "A squat trogg with ore growing out of his hide comes up "
                                                       "with a pick in each fist. Grubnash the Deepdigger has "
                                                       "smelled your iron."),
                           ("Maw-of-Stone", "A hunched old trogg with crystals growing from his back raises a "
                                            "glowing staff. The others go quiet for Maw-of-Stone.")],
               "news": "Troggs have dug their way up at the edge of town. They're after your stone and your iron.",
               "intro": "The troggs grunt and charge you.",
               "between": ["More of them climb up out of the ground.", "The earth cracks as the big ones come up."],
               "won": "The troggs scramble back down their holes. Your settlers fill them in behind them."},
    "gnolls": {"name": "gnolls", "waves": [["Mudsnout Gnoll", "Mosshide Gnoll"], ["Mosshide Gnoll", "Mudsnout Shaman"],
                                            ["Mosshide Gnoll", "Mosshide Mystic", "Dustmane Hyena"]],
               "helper": "Mosshide Gnoll",
               "leaders": [("Raggah One-Ear", "A tall gnoll with one ear and a flail of chains comes up cackling. "
                                              "Raggah One-Ear has brought a pot to carry things away in."),
                           ("The Packmaster", "A gnoll in stolen guard armour comes up with two hyenas straining "
                                              "on their leashes. The Packmaster lets them go.")],
               "news": "Gnolls are yipping and cackling at the edge of town. They've come to see what they can carry.",
               "intro": "The gnolls howl and rush you.",
               "between": ["More of them come loping out of the brush.", "The hyenas start to howl."],
               "won": "The gnolls scatter, yipping. Your settlers count the chickens and find none missing."},
}
#: OUT OF THE UNMAPPED (claude/town_raid_leaders_rl1_prompt.md): things that followed you back through the gate, led
#: by the Stitched Captain. They can come to any town once you've been UNMAPPED_FROM deep on either track, alongside
#: whatever else the land and the rank allow.
UNMAPPED_FROM = 25
KINDS["unmapped"] = {
    "name": "things from the Unmapped",
    "waves": [["Lost Light", "Lost Light"], ["Hollow Chest", "Lost Light"],
              ["Fading Wisp", "Hollow Chest", "Lost Light"]],
    "helper": "Lost Light",
    "leaders": [("The Stitched Captain", "A tall figure in a captain's coat steps out of the dark. One of his arms "
                                         "doesn't match the other, and the seam between them glows gold. The Stitched "
                                         "Captain has followed you home."),
                # RL2 (claude/town_raid_leaders_rl2_prompt.md): sixteen more that came through behind you
                ("The Gatekeeper of Nowhere", "A huge armoured doorman walks up carrying a whole door as a shield. "
                                              "Through its little window you can see a blue sky that isn't this one. The "
                                              "Gatekeeper of Nowhere has come to collect."),
                ("Mirelle of the Two Tides", "A woman steps out of the dark with seawater dripping off one side of her "
                                             "and desert sand blowing off the other. Mirelle of the Two Tides levels "
                                             "her glaive at you."),
                ("The Compass-Eater", "Something long-armed scuttles forward, bristling with brass needles that all "
                                      "swing round to point at you. The Compass-Eater has found its way here."),
                ("Old Stitchwife", "A bent old woman in a shawl of a hundred cloths shuffles up, gold thread trailing "
                                   "from her fingers. Old Stitchwife wants to sew something new."),
                ("The Borrowed Bear", "A bear rears up, its hide sewn together from tigers, leopards and wolves. The "
                                      "Borrowed Bear roars with every one of their voices."),
                ("The Empty Helm", "A suit of armour walks out of the dark with violet mist pouring from its joints. "
                                   "The Empty Helm has nobody inside it, and it doesn't seem to mind."),
                ("The Seamlight Lamplighter", "A tall thin figure in a wide hat strolls up, lighting violet lamps "
                                              "that hang in the air around it. The Seamlight Lamplighter tips its "
                                              "hat to you."),
                ("The Wandering Isle", "A crab the size of a cart drags itself forward, a chunk of floating land on its "
                                       "back with a little tree still growing on it. The Wandering Isle has wandered "
                                       "into your town."),
                ("The Seam-Hound", "A hound made of torn air pads forward, and through its body you can see the stars. "
                                   "The Seam-Hound has your scent."),
                ("The Tollkeeper", "A squat grey creature with a strongbox chained to its back rattles a flail of coins "
                                   "at you. The Tollkeeper says there's a toll, and you haven't paid it."),
                ("Bramble-and-Bone", "A figure of roots and old bones in a long coat steps out with a hooked sickle. "
                                     "Bramble-and-Bone looks at your town like it's a field ready for cutting."),
                ("The Hourglass Warden", "A robed figure walks up with violet sand pouring through the hourglass in "
                                         "its chest. The Hourglass Warden says your time's nearly up."),
                ("The King of No Kingdom", "A gaunt old king in five crowns welded into one sweeps forward. The King "
                                           "of No Kingdom has decided your town will do."),
                ("The Gilded Golem", "A golem of mismatched stone held together with gold stomps up, carrying the front "
                                     "of somebody's cottage as a shield. The Gilded Golem wants more walls."),
                ("The Weathervane", "A great iron rooster on a twisted post creaks toward you, the wind turning round "
                                    "it. The Weathervane points at you and stops."),
                ("The First Who Followed", "A tired traveller with a walking stick comes up the path. Behind him his "
                                           "shadow stands up off the ground on its own. The First Who Followed has "
                                           "finally caught up with you.")],
    "news": "Something has come through from the Unmapped and gathered at the edge of town. Lights are drifting "
            "over the grass, and nobody's sure where they came from.",
    "intro": "The lights drift toward you, and one of the chests by them opens its lid.",
    "between": ["More lights come drifting over the grass.", "The air at the edge of town goes thin and strange."],
    "won": "The last of the lights goes out. Your settlers stand there for a while, looking at the dark.",
}
HELD = ()
#: who raids which land: the town's biome (world/town/biomes.py) picks the kinds; any other land gets any of them
BY_BIOME = {
    "island": ["murlocs", "naga", "bandits"],
    "coast": ["murlocs", "naga", "bandits"],
    "desert": ["centaurs", "gnolls", "bandits"],
    "forest": ["wolves", "quilboar", "gnolls", "bandits"],
    "autumn": ["wolves", "satyrs", "gnolls", "bandits"],
    "swamp": ["murlocs", "ogres", "bandits"],
    "jungle": ["ogres", "satyrs", "bandits"],
    "tundra": ["yetis", "wolves", "bandits"],
    "mountain": ["harpies", "troggs", "ogres", "bandits"],
    "glowcap": ["troggs", "murlocs"],
    "moonlit": ["satyrs", "harpies", "wolves"],
    "ashen": ["troggs", "ogres", "gnolls"],
    "canopy": ["harpies", "satyrs"],
    "sky_shelf": ["harpies"],
    "seam_waste": ["bandits", "harpies"],
}


#: WHO COMES, AS THE TOWN GROWS (Kyle, 12 Dec 2026: "biome dictacts what raider styles you get in the begining, but then
#: as town rank goes up all options eventually open up"). At RAID_RANK only the land's own kinds come; each rank after
#: that opens a share of the others, in an order fixed for each land (far_kinds), until every kind can come at
#: ALL_OPEN_RANK. The land's own kinds stay twice as likely as the rest (HOME_WEIGHT, my call), so a coastal town
#: still mostly gets murlocs and naga.
ALL_OPEN_RANK = 8
HOME_WEIGHT = 2


def home_kinds(biome):
    return list(BY_BIOME.get(biome) or sorted(k for k in KINDS if k != "unmapped"))


def far_kinds(biome):
    """The kinds that aren't the land's own, in the order they open for it (the same every time for that land)."""
    home = set(home_kinds(biome))
    rest = sorted(k for k in KINDS if k not in home and k != "unmapped")
    random.Random(f"raiders:{biome}").shuffle(rest)
    return rest


def kinds_for(biome, rank_now=None):
    """Who can raid a town on this land at this rank (no rank: only the land's own)."""
    home = home_kinds(biome)
    if rank_now is None or rank_now <= RAID_RANK:
        return home
    far = far_kinds(biome)
    steps = ALL_OPEN_RANK - RAID_RANK
    n = len(far) if rank_now >= ALL_OPEN_RANK else -(-len(far) * (rank_now - RAID_RANK) // steps)
    return home + far[:n]


def opened_at(biome, rank_now):
    """The kinds this rank opens on this land (for the rank-up news)."""
    if rank_now <= RAID_RANK:
        return []
    before = set(kinds_for(biome, rank_now - 1))
    return [k for k in kinds_for(biome, rank_now) if k not in before]


def unmapped_open(state=None):
    """Things can follow you out of the Unmapped once you've been UNMAPPED_FROM deep on either track."""
    try:
        from world.unmapped.run import records
        return max(records(state)["best"].values() or [0]) >= UNMAPPED_FROM
    except Exception:          # noqa: BLE001
        return False


def pick_kind(biome, rank_now, rng=random, state=None):
    home = set(home_kinds(biome))
    pool = kinds_for(biome, rank_now)
    if unmapped_open(state):
        pool = pool + ["unmapped"]
    return rng.choice([k for k in pool for _ in range(HOME_WEIGHT if k in home else 1)])


def leader_of(raid):
    """The raid's named leader (an older save's raid, from before they had one, gets its kind's first)."""
    k = KINDS[raid["kind"]]
    name = raid.get("leader")
    names = [n for n, _ in k["leaders"]]
    return name if name in names else names[0]


def leader_wave(raid):
    """The last wave: the leader and one of their own."""
    return [leader_of(raid), KINDS[raid["kind"]]["helper"]]


def _arrives(raid):
    k = KINDS[raid["kind"]]
    return dict(k["leaders"]).get(leader_of(raid))


def _day(clock):
    return int(float(clock) // 24)


def spot(state=None):
    """Where raiders gather (world tiles): in front of your War Banner if you've put one up, else the southernmost open
    ground near the waystone's line with room round it for the whole band. They used to stand on whatever was there,
    houses included (Kyle, 18 Dec 2026)."""
    t = state or get_town()
    from world.town.town_map import box, to_map
    from world.town.roads import is_water
    banner = next((r for r in t.placed if r["item"] == "war_banner"), None)
    blocked = set()
    for rec in t.placed:
        try:
            ax, ay, w, h = box(rec)
        except Exception:                   # noqa: BLE001
            continue
        blocked |= {(x, y) for x in range(ax, ax + w) for y in range(ay, ay + h)}

    def clear(x, y):
        for dx in range(-3, 4):
            for dy in range(-4, 2):
                wx, wy = x + dx, y + dy
                if not t.is_open(wx, wy) or is_water(t, wx, wy) or to_map(wx, wy) in blocked:
                    return False
        return True

    if banner is not None:
        for dy in range(2, 6):
            for dx in (0, -1, 1, -2, 2):
                if clear(banner["x"] + dx, banner["y"] + dy):
                    return banner["x"] + dx, banner["y"] + dy
    wx0, wy0 = t.waystone_at()
    from world.town.state import CHUNK
    best = None
    for (cx, cy) in t.chunks:
        for y in range(cy * CHUNK, cy * CHUNK + CHUNK):
            for x in range(cx * CHUNK, cx * CHUNK + CHUNK):
                if y < wy0 + 3:
                    continue
                score = (y, -abs(x - wx0))
                if (best is None or score > best[0]) and clear(x, y):
                    best = (score, (x, y))
    if best:
        return best[1]
    return wx0, wy0 + 4


def armed(state=None):
    t = state or get_town()
    return bool(t.raid and t.raid.get("state") == "coming")


def _register(state=None):
    """Put the waiting raid into the scripted-fight table, so stepping up to it starts the fight."""
    t = state or get_town()
    from world import quest_fights as QF
    QF.fights()
    if not armed(t):
        QF._FIGHTS.pop(FIGHT_ID, None)
        return
    from world.town.town_map import TOWN_ZONE, to_map
    k = KINDS[t.raid["kind"]]
    mx, my = to_map(*t.raid["at"])
    QF._FIGHTS[FIGHT_ID] = {"zone": TOWN_ZONE, "at": [mx, my], "radius": 3, "scales": True,
                            "level": int(t.raid.get("level") or 1),
                            "waves": [list(w) for w in k["waves"]] + [leader_wave(t.raid)],
                            "intro": k["intro"], "between": list(k["between"]) + [_arrives(t.raid)], "won": k["won"],
                            "leader_levels": LEADER_LEVELS, "rescale_kits": True}


def roll(clock, in_town, state=None, rng=random):
    """Once a market day: maybe raiders come (only while you're in town). Also sees off a raid nobody fought.
    Returns a news line, or None."""
    t = state or get_town()
    if not t.founded:
        return None
    day = _day(clock)
    said = None
    if t.raid and t.raid.get("state") == "coming" and day > int(t.raid["day"]) + WAIT:
        t.raid = None
        hit(UNSETTLED, day, t)
        said = "Your settlers drove the raiders off without you. Everyone's a little on edge."
    if t.raid is None and in_town and day != getattr(t, "raid_rolled", -1):
        t.raid_rolled = day
        from world.town.rank import rank
        if rank(t) >= RAID_RANK and day - int(getattr(t, "raid_last", -GAP)) >= GAP and rng.random() < CHANCE:
            kind = pick_kind(t.biome, rank(t), rng, t)
            leader = rng.choice([n for n, _ in KINDS[kind]["leaders"] if n not in HELD])
            t.raid = {"kind": kind, "leader": leader, "day": day, "at": list(spot(t)), "state": "coming",
                      "level": _party_level()}
            t.raid_last = day
            said = KINDS[kind]["news"] + (" They've gathered in front of your war banner."
                                          if any(r["item"] == "war_banner" for r in t.placed)
                                          else " They've gathered at the southern edge of your land.")
    _register(t)
    return said


def _party_level():
    """The party's level, for the raiders (25, the town's own level, if there's no party to ask)."""
    try:
        from world.market.market import _LIVE
        party = _LIVE.get("party")
        if party is None:
            return 25
        from combat.difficulty import party_average_level
        return max(1, int(party_average_level(party)))
    except Exception:          # noqa: BLE001
        return 25


def hit(what, day, state=None):
    """Settlers' happiness knocked by `what` = (points, days) from `day`."""
    t = state or get_town()
    pts, days = what
    t.mood_hits = [h for h in getattr(t, "mood_hits", []) if int(h["until"]) >= day] + \
        [{"points": int(pts), "until": day + int(days)}]


def won(clock, party, mail, rng=random):
    """The leader's down: spoils by mail, and the raid's over."""
    t = get_town()
    t.raid = None
    t.raids_won = int(getattr(t, "raids_won", 0) or 0) + 1
    _register(t)
    t.news = (list(t.news) + ["You beat the raiders back. The spoils are in your mail."])[-8:]
    if mail is None:
        return None
    from world.town.errands import _pick_gathered, _parcel
    from world.mail import Letter
    hero = getattr(party, "player", None) or (getattr(party, "members", None) or [None])[0]
    level = int(getattr(hero, "level", 25) or 25)
    got = {}
    for g in rng.sample(["town_timber", "town_stone", "town_cloth", "town_iron"], 2):
        got[g] = rng.randint(*SPOILS["goods"])
    pick = _pick_gathered(rng.choice(("herb", "ore")), level, rng.randint(*SPOILS["gathered"]), rng)
    if pick:
        got[pick[0]] = pick[1]
    mail.deliver(Letter("Your settlers", "What the raiders left behind",
                        body="They left in a hurry and didn't take much with them. Here's what we found where they "
                             "were camped, and it's yours. Thank you for standing up for the town.",
                        copper=level * SPOILS["copper_per_level"], goods=_parcel(got), kind="parcel",
                        sent_at=clock))
    return got


def lost(clock):
    """A fight you took on and lost: that market day's rent and yields are gone, and everyone's shaken. The raiders
    take what they came for and leave; nothing you built is touched."""
    t = get_town()
    day = _day(clock)
    t.raid = None
    _register(t)
    for attr in ("rent_day", "made_day"):
        cur = int(getattr(t, attr, -1))
        setattr(t, attr, day if cur < day else day + 1)
    hit(SHAKEN, day, t)
    t.news = (list(t.news) + ["The raiders got what they came for. Today's rent and goods are gone, and everyone's "
                              "shaken, but nothing's been burned."])[-8:]
