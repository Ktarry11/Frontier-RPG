"""
The Kelp Forest's quests (level 60): the pearl's second breath, the Air-Bell, the Sunlit Canopy, the Kelp Halls and the
Holdfasts. Read by tools/build_sea_kelp_quests.py, which holds them to every rule before anything is written. The
brief is claude/underwater_zone_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: first person, five sentences and up, contractions, nobody giving more than four (Nenek and Danilo
count their Shallows quests too), about 70% given in a hub (Pearlwatch and Bellmoor), no escorts, nothing in the
world moves when a quest ends, a drop-started quest.

THE THREADS:
  THE BREATH. Nenek deepens the pearl with pearls the Blue Hole Morays swallowed (the second breath, the Long Drop),
    and with the kelp's heart-resin from the Holdfasts (the third breath, the Brink and the Deep Coral beyond).
  THE AIR-BELL. Fizzik's diving bell, the Kelp's waystation, and the four who work the forest from it.
  THE COIL. Grandmother Coil, the Kelp's leviathan: Ama'zuri tracks her, and a group can take her.
  THE COURT. The Brine Court's two outposts on the floor, and a siren's song-shell with Queen Sythara's voice on it.
  THE DEEP (hinted only): the lurkers came down from the wrecks, and the whispering came with them.

IN: the Long Drop off the Outer Reef. OUT: the Brink, toward the Deep Coral.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

PW, LAGOON = "pearlwatch", "pearl_lagoon"
CAN, HALLS, HOLD = "sunlit_canopy", "kelp_halls", "holdfasts"

NENEK, DANILO = "pw_elder_diver", "pw_pearl_reader"
FIZZIK, RANGI, AMAZURI, PETE = "kb_bellwright", "kb_diver_rangi", "kb_shadow_hunter", "kb_bosun"
#: Bellmoor's own Oaren (tools/build_sea_kelp_people.py); Bellmoor is the Kelp's town, so they give in a hub
WEAVER, WELL_KEEPER = "bm_weaver", "bm_well_keeper"
#: Bellmoor's townsfolk who give the second tide's quests (11 Dec 2026)
GLIMMER, LACHIE, ERIN, DIEGO = "bm_tf_oaren_child", "bm_tf_earth_chef", "bm_tf_earth_navigator", "bm_tf_earth_welder"
POCKET, SINGER, QUIET_ONE = "bm_tf_goblin_riveter", "bm_tf_oaren_light_singer", "bm_tf_oaren_mourner"
STRAND_WARDEN = "bm_tf_oaren_strand_warden"
HUB_GIVERS = {NENEK, DANILO, FIZZIK, RANGI, AMAZURI, PETE, WEAVER, WELL_KEEPER, GLIMMER, LACHIE, ERIN, DIEGO, POCKET,
              SINGER, QUIET_ONE, STRAND_WARDEN}
#: the Deepcallers' faction comes in build order step 5; until then nothing pays rep
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_GIVER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_GIVER  # noqa: E402

# ---- places (each one is checked walkable from its map's way in)
LANDING, SUNSHAFTS = (12, 58), (70, 84)
CATHEDRAL, HOLLOW = (76, 50), (70, 104)
TIDE_SPIRE, BRINK = (116, 40), (96, 104)


def k(target, n, zone):
    return kill(target, n, zone=zone)


def boss(target, zone):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone}


def explore(xy, label, zone, radius=5):
    return dict(type="explore", target=zone, target_x=xy[0], target_y=xy[1], radius=radius, label=label)


def fetch(item, n, label):
    return dict(type="fetch", target=item, count=n, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Blue Hole Moray": [("kfq_swallowed_pearl", "Swallowed Pearl", "A pearl gone smoky grey from a moray's gut, cold "
                         "as the bottom of the blue hole it came out of.", 0.35)],
    "Bladder Jelly": [("kfq_gas_sac", "Bladder Gas Sac", "A swollen sac of the kelp's own gas, swallowed whole by a "
                       "jelly and still taut. It bobs in your hand like it wants to go up."),
                      ("kfq_jelly_filament", "Glowing Filament", "A long thread off a bladder jelly's bell, fine as hair "
                       "and lit along its whole length.", 0.6)],
    "Kelpstrider Murloc": [("kfq_tangle_weave", "Tangle Weave", "A hand's width of the murlocs' woven kelp, knotted in "
                            "a pattern that's cleverer than it looks.", 0.6)],
    "Kelp Lurker": [("kfq_wreck_salvage", "Wreck Salvage", "A fistful of brass from a wreck's fittings, green with "
                     "age. Something's scratched marks into it, over and over.", 0.6)],
    "Holdfast Crawler": [("kfq_kelpheart_resin", "Kelpheart Resin", "A lump of amber resin from the heart of a "
                          "holdfast, warm, sticky and smelling of the sea."),
                         ("kfq_crawler_plate", "Crawler Back-Plate", "A broad, flat plate off a crawler's back, light "
                          "as cork and too hot to hold for long after a spark hits it.")],
    # the second tide (11 Dec 2026)
    "Kelp Crab": [("kfq_sweet_crab", "Sweet Kelp Crab", "A canopy crab's big claw, still in the shell, as sweet as "
                   "anything that lives up where the light is.")],
    "Brine Court Myrmidon": [("kfq_bell_rivets", "A Pouch of Bell-Rivets", "A pouch of Bellmoor's own copper rivets, "
                              "every head stamped with Pocket's little mark. Someone's been filing them into scales.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Brine Court Siren": [("kfq_song_shell", "A Siren's Song-Shell", "A spiral shell that hums when you hold it to "
                           "your ear. Under the hum, a woman's voice is speaking.", 0.12)],
    "Kelp Stalker": [("kfq_stalker_tally", "A Stalker's Tally-Stick", "A stick of black coral notched along its whole "
                      "length, a notch for each of something, with a crowned eel cut into the end.", 0.12)],
}
STARTER_IDS = {"kfq_song_shell": "kfq_the_queens_voice", "kfq_stalker_tally": "kfq_counted"}
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_STARTER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_STARTER  # noqa: E402

_cyc = [307]


def _fits(r, prefix, lo, hi):
    import build_sea_kelp_quests as B
    q = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=lo, level_max=hi, _prefix=prefix, _rewards=r)
    return not B.author_rewards(q, set())[3]


def R(prefix=None, lo=None, hi=None):
    r = None
    for _ in range(len(CYCLE)):
        r = list(CYCLE[_cyc[0] % len(CYCLE)])
        _cyc[0] += 1
        if prefix is None or _fits(r, prefix, lo, hi):
            return r
    return r


def Q(qid, title, giver, prefix, desc, objs, accept, done, nxt=None, zone=CAN, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, 60, 60))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 307
    out = []
    a = out.append
    IN = ["kf_down_the_long_drop"]

    # =================================================================== THE SECOND BREATH
    a(Q("pw_the_second_breath", "The Second Breath", NENEK, "Deepbreath",
        "You've looked down the wall, and now your pearl has to learn to go there. A pearl deepens by taking in "
        "something that's already been deep, and in our lagoon that's the blue holes. The morays down there swallow "
        "the pearls that fall in, and a pearl that's sat in a moray's belly at the bottom of a hole has learned "
        "cold and dark. Bring me a few of those swallowed pearls from the Blue Hole Morays. I'll grind them into "
        "yours, and the Long Drop will open to you.",
        [fetch("kfq_swallowed_pearl", 3, "Swallowed Pearls")],
        "Not every moray's eaten one, so be patient. The ones that have swim slower.",
        "Grey as smoke and cold as the hole. Hold your pearl out, and breathe in when I say. There, it's deeper now, "
        "and the wall won't stop you.", zone=LAGOON, requires_quests=["pw_the_edge_of_the_shallows"]))
    a(Q("kf_down_the_long_drop", "Down the Long Drop", DANILO, "Longdrop",
        "The goblins have moored a whole town of diving bells on top of the kelp, at the foot of the wall below "
        "the Drop-off. Fizzik built the first one out of a salvage tank, and against every rule of sense it's held "
        "air for three months. Now it's Bellmoor, where the divers live when they work the forest, and there's a "
        "hearth in the Air-Bell. Go down the Long Drop off the end of the middle spur, and take the strand up from "
        "the Landing to Bellmoor. Tell Fizzik I sent you, and he might give you the good chair.",
        [explore(LANDING, "The Landing, below Bellmoor", CAN)],
        "It's a long way down, so don't look. Well, look a little, because it's beautiful.",
        "The pearl reader sent you, so you're either very good or very unlucky. There's no good chair, because "
        "every chair in Bellmoor is the same bad chair. Grab some floor.", turn_in_npc_id=FIZZIK, requires_quests=["pw_the_second_breath"]))

    # =================================================================== THE SUNLIT CANOPY
    a(Q("kf_air_for_the_bell", "Air for the Bell", FIZZIK, "Bellwright's",
        "The bell's air comes from the kelp's gas bladders, which is clever, and the jellies eat the bladders, "
        "which isn't. Every bladder a jelly swallows is a breath I don't get to put in the tank. The jellies in "
        "the Bladder Fields have been gorging, and they float round fat and smug with their bellies full of my "
        "air. I want it back. Bring me the gas sacs out of the Bladder Jellies, and I'll bleed them into the bell.",
        [fetch("kfq_gas_sac", 8, "Bladder Gas Sacs")],
        "Pop one and it'll take you up a yard or two. Try not to do that.",
        "Look at the needle on that gauge climb. That's a week of air you've brought me, and I've said nice "
        "things about you to the bell.", requires_quests=IN))
    a(Q("kf_tether_cutters", "Tether Cutters", FIZZIK, "Tetherwright's",
        "The bell's tied to the kelp with four tethers, and the crabs on the Landing think the tethers are food. "
        "They snip at them all night with those big claws, and every morning I'm out there splicing. If they cut "
        "two at once, the bell goes up like a cork, and so does everybody in it. I'd rather it didn't. Clear the "
        "Kelp Crabs off the Landing and the mats round it, so I can sleep through a night.",
        [k("Kelp Crab", 10, CAN)],
        "Watch the big claw. They'll snip fingers as happily as rope.",
        "Not one fresh cut on the tethers this morning, and I slept till the stove went cold. You're good for a "
        "bellwright's health.", requires_quests=IN))
    a(Q("kf_light_in_the_sunshafts", "Light in the Sunshafts", RANGI, "Sunshaft",
        "The sunshafts are where the light comes down through the canopy in pools, and they're the prettiest "
        "place I've seen in two worlds. They're also where the rays bury themselves, flat under the fronds, and "
        "wait. Two of our divers have taken barbs there this week. Nenek wants the pools charted, because a diver "
        "lost in the kelp can steer by them. Swim out to the Sunshafts, chart them, and deal with the Frond Rays "
        "while you're there.",
        [explore(SUNSHAFTS, "The Sunshafts", CAN), k("Frond Ray", 8, CAN)],
        "Shuffle your feet as you go. A ray you've kicked is a ray that swims away.",
        "Every pool charted, and the rays thinned out. My grandfather would've liked these, because he steered by "
        "light his whole life.", requires_quests=IN))
    a(Q("kf_the_tangle_tribe", "The Tangle Tribe", RANGI, "Tanglewise",
        "There's a murloc tribe living in the Tangle, the oldest and most knotted kelp on the canopy. They've been "
        "cutting stalks to build their huts, and a cut stalk dies all the way down to its holdfast. Their "
        "bladdercallers pop the gas bladders to frighten us off, and it works, because the noise travels for "
        "miles. Nenek says the forest can't spare the stalks. Go into the Tangle and drive out the Kelpstrider "
        "Murlocs and the Murloc Bladdercallers.",
        [k("Kelpstrider Murloc", 10, CAN), k("Murloc Bladdercaller", 6, CAN)],
        "The bladdercallers are the loud ones. Get to them first, and the rest'll lose heart.",
        "The Tangle's quiet, and nobody's cutting. The kelp they took will grow back in a year, which is fast for "
        "a forest.", requires_quests=IN))

    # =================================================================== THE KELP HALLS
    a(Q("kf_into_the_halls", "Into the Halls", RANGI, "Hallward",
        "Below the canopy the forest closes in, and there are halls down there between walls of kelp you can't "
        "swim through. The biggest one, the Cathedral, is as tall as anything on land, with light coming down in "
        "threads. Nobody's mapped the halls, because nobody comes back from them with steady hands. I'll go if "
        "you'll go first. Take the Way Down at the south-east of the canopy and find the Cathedral.",
        [explore(CATHEDRAL, "The Cathedral", HALLS)],
        "The Way Down's past the Sunshafts, to the south-east. You'll feel the water go cold.",
        "You found it, and you came back with steady hands. That makes one of us. Ama'zuri will want to hear "
        "what you saw moving in the walls.", turn_in_npc_id=AMAZURI, requires_quests=IN))
    a(Q("kf_stalkers_in_the_stalks", "Stalkers in the Stalks", AMAZURI, "Stalkbane",
        "Da naga have hunters in da halls, and dey wrap demselves in kelp so you see dem too late. Dey call "
        "demselves stalkers, and dey're hunting da same t'ing I am. If dey find Grandmother first, dey'll lead "
        "her up to us, and dat's a war we lose. I won't share my hunt wit' dem. Go down into da Kelp Halls and "
        "kill da Kelp Stalkers before dey find her.",
        [k("Kelp Stalker", 8, HALLS)],
        "Look for kelp dat moves against da current. Dat's a stalker.",
        "Dey won't find her now, not dis season. You hunt like a troll, and I mean dat kindly.",
        zone=HALLS, requires_quests=["kf_into_the_halls"], nxt="kf_grandmother_coil"))
    a(Q("kf_morays_and_coilspawn", "Morays and Coilspawn", AMAZURI, "Coilwatch",
        "Grandmother lays her young in da halls, and da young don't stay young. Dey hunt in da corridors wit' da "
        "morays, and between dem nothin' small lives down dere any more. Every coilspawn dat grows up is another "
        "Grandmother in a hundred years. I can't stop dat, but I can slow it down. Go down into da halls and kill "
        "da Hall Morays and da Coilspawn.",
        [k("Hall Moray", 8, HALLS), k("Coilspawn", 8, HALLS)],
        "Da coilspawn travel in pairs. If you see one, da other's behind you.",
        "Fewer young in da corridors, and da little fish are comin' back. Grandmother won't know who to blame, "
        "which is how I like it.", zone=HALLS, requires_quests=IN))
    # RAID LEVEL since 11 Dec 2026 (Kyle: "Make leviathan raid level perhaps"): this one finds her bed, and the kill is
    # Trader Skeezle's weekly (tools/build_leviathan_raids.py)
    a(Q("kf_grandmother_coil", "Grandmother Coil", AMAZURI, "Coilsworn",
        "I've tracked her for t'ree months, and I know her ways now. She sleeps in da Serpent's Coil, curled round "
        "da oldest stalks, and when she wakes she comes up anywhere in da halls wit'out a sound. I sent five good "
        "hunters after her at da last moon, and two of dem came back to da bell. She's older dan Pearlwatch and "
        "bigger dan da bell, and a few brave friends ain't gonna be enough. Go down to da Serpent's Coil while she's "
        "out huntin', find her bed, and kill da Coilspawn dat keep it, so we know dat ground before anybody tries her "
        "again.",
        [explore((123, 95), "Find Grandmother Coil's bed in the Serpent's Coil", HALLS), k("Coilspawn", 6, HALLS)],
        "If da kelp goes still while you're in her bed, she's come home early. Don't fight her, swim.",
        "Now we know her bed, and dat's more dan anybody knew yesterday. Killin' her is a job for a war party, not a "
        "hunt. When you've got one, Skeezle's payin' for her scales every week, and I'll be dere to watch.",
        zone=HALLS, elite=True))
    a(Q("kf_what_the_bosun_saw", "What the Bosun Saw", PETE, "Bosun's",
        "Those barnacled things in the wrecks, the ones that sit in the holds and listen, have come down into the "
        "halls. I saw one in the Cathedral yesterday, sitting in the dark with its head cocked like it was "
        "hearing music. The whispering's down here now too, and it's louder. I ran from those wrecks once, and "
        "I'm not running again. Go into the Kelp Halls and kill the Kelp Lurkers before they settle in.",
        [k("Kelp Lurker", 10, HALLS)],
        "Don't stop to listen. That's how they get you, I'm sure of it.",
        "The halls are quiet again, mostly. I'd like to say the whispering stopped, but it only got further "
        "away.", zone=HALLS, requires_quests=IN))

    # =================================================================== THE HOLDFASTS
    a(Q("kf_the_crowned_eel_camp", "The Crowned Eel Camp", PETE, "Eelbreaker",
        "There's a Brine Court camp on the forest floor, under the halls, with a shrine and a banner with the "
        "crowned eel on it. The myrmidons drill there every morning, and the sirens sing over the shrine at "
        "night. It's close enough to Bellmoor that I can hear the singing when the water's still. I don't "
        "like what it does to my sleep. Go down to the Crowned Eel Camp and break the Brine Court Myrmidons and "
        "the Brine Court Sirens.",
        [k("Brine Court Myrmidon", 10, HOLD), k("Brine Court Siren", 6, HOLD)],
        "Stop up your ears if the sirens start. I'm serious, because their song pulls.",
        "No singing last night, for the first time since I came down. I slept like a sailor in harbour.",
        zone=HOLD, requires_quests=["kf_into_the_halls"]))
    a(Q("kf_the_tide_spire", "The Tide-Spire", PETE, "Spirewatch",
        "The naga have a second outpost on the floor, a watch round a spire of old columns to the east. Their "
        "tidehunters go out from it every day, and they come back with maps of the floor scratched on shell. "
        "They're charting the way down to the reef wall, and that means the Court's going deeper. I want to know "
        "what they've seen. Get into the Tide-Spire Outpost and put down the Brine Court Tidehunters who chart "
        "the floor.",
        [explore(TIDE_SPIRE, "The Tide-Spire Outpost", HOLD), k("Brine Court Tidehunter", 8, HOLD)],
        "The spire's columns are old, older than the naga. Don't let them tell you otherwise.",
        "Their maps go all the way to the Brink and stop there, at the edge. Whatever's below, they haven't "
        "dared it yet.", zone=HOLD, requires_quests=["kf_the_crowned_eel_camp"], nxt="kf_the_brink"))
    a(Q("kfq_the_queens_voice", "The Queen's Voice", "item:kfq_song_shell", "Songshell",
        "The shell hums against your ear, and under the hum a woman's voice speaks, low and patient. She calls "
        "herself Queen Sythara, and she tells the siren who carried it to sing the surface people to sleep and "
        "count them while they dream. Then she says something about the deep, and the light in it, and the voice "
        "goes so cold you take the shell away from your ear. Ama'zuri reads the old signs better than anyone in "
        "Bellmoor. Take the song-shell back up to her.",
        [deliver("kfq_song_shell", "The song-shell taken to Shadow-Hunter Ama'zuri")],
        "Ama'zuri's in Bellmoor, up the strand from the canopy's Landing. Don't listen to it on the way.",
        "Count dem while dey dream, she says. Dat's a queen who wants to know what she's buyin'. I'll send dis "
        "up to Zabari, and she'll want to hear it too.", turn_in_npc_id=AMAZURI, zone=HOLD))
    a(Q("kf_the_brink", "The Brink", RANGI, "Brinkwalker",
        "The tidehunters' maps stop at the Brink, at the south of the floor where the kelp ends. Past it the "
        "great reef wall falls away, and somewhere down there's the Deep Coral, where Nenek says the old ones "
        "live. My grandfather used to say you never steer for a reef you haven't looked at. Go down to the Brink "
        "and look over it, and then come back and tell me what's below. Don't go over, because your pearl won't "
        "take you there yet.",
        [explore(BRINK, "The Brink", HOLD)],
        "South across the floor, past the Silt Fields. You'll know the edge when the floor stops.",
        "Lights down there, you say, in colours, moving slow. That's no fish I know of. We'll need the pearl "
        "deeper again before anybody goes to see.", zone=HOLD, nxt="kf_the_third_breath"))
    a(Q("kf_the_third_breath", "Heart of the Kelp", FIZZIK, "Kelpheart",
        "Nenek sent word down the line, and she says your pearl needs the kelp's heart to go deeper. The giant "
        "kelp grips the floor with holdfasts as big as my bell, and in the heart of every holdfast there's resin, "
        "amber and warm. The crawlers on the floor chew the holdfasts open for it, so they carry it in their jaws. "
        "Nenek wants the resin to set into your pearl. Bring the Kelpheart Resin off the Holdfast Crawlers up to "
        "Nenek at Pearlwatch, and she'll give you your third breath.",
        [fetch("kfq_kelpheart_resin", 5, "Kelpheart Resin")],
        "The big crawlers carry the most. Nenek's on the Diving Platform, as ever.",
        "The kelp's own heart, warm as the day it went into the holdfast. Hold still while I work it in. That's "
        "your third breath, and the Brink is open to you, if you're brave enough to go over it.",
        turn_in_npc_id=NENEK, zone=HOLD))
    # =================================================================== BELLMOOR (the Kelp's town, 10 Dec 2026)
    a(Q("kf_threads_of_light", "Threads of Light", WEAVER, "Lightwoven",
        "Bellmoor's mats are woven from kelp, but the light in them comes from the jellies' threads. Each thread is "
        "fine as hair and lit along its whole length, and it keeps its light for a year if it's woven tight. The "
        "old mats are going dim, and the children can't find their way home after dark. It's a small thing to ask, "
        "but it's how we've always mended our town. Bring me Glowing Filaments from the Bladder Jellies on the "
        "canopy.",
        [fetch("kfq_jelly_filament", 8, "Glowing Filaments")],
        "They're drifting over the Bladder Fields. Don't let the bells sting you, the threads are what I want.",
        "These will light the whole north mat. When you walk across it tonight, you'll see your own work glowing "
        "under your feet.", requires_quests=IN))
    a(Q("kf_murloc_weaving", "Murloc Weaving", WEAVER, "Weaver's",
        "Don't laugh, but the murlocs in the Tangle weave better than half the surface folk I've met. Their huts are "
        "knotted in a pattern we've never seen, tighter than ours, and it holds even when the current pulls. If I "
        "could learn it, our mats would last twice as long. Rangi says you've been among them already. Their huts stand in the Sunshafts, south-east of here. Bring me "
        "pieces of Tangle Weave from the Kelpstrider Murlocs.",
        [fetch("kfq_tangle_weave", 6, "Tangle Weave")],
        "They carry scraps of it everywhere. I'm sure they won't miss a few, though they'll complain loudly.",
        "There, that knot, and that one under it. It's simple once you see it, and it'd taken me two hundred years "
        "not to. I'll teach the whole mat by the next tide.", requires_quests=["kf_the_tangle_tribe"]))
    a(Q("kf_silt_in_the_well", "Silt in the Well", WELL_KEEPER, "Wellclear",
        "The silt falls all the time down here, and the Lightwell's the only thing that keeps the town from going "
        "dark. Lately the silt eels have been stirring up the floor round the holdfasts, and the clouds drift up "
        "and settle in the well. Every cloud I clear, two more come up behind it. Somebody has to stop them at the "
        "source. Go down to the Silt Fields in the Holdfasts and kill the Silt Eels.",
        [k("Silt Eel", 10, HOLD)],
        "They'll bury themselves in the silt, so watch for it moving. A still patch is a safe one.",
        "The well's clearer than it's been all season, and the light's reaching the far mats again. You've "
        "spared me a great deal of sweeping.", zone=HOLD, requires_quests=["kf_the_crowned_eel_camp"]))
    a(Q("kf_roots_of_the_holdfasts", "Roots of the Holdfasts", WELL_KEEPER, "Rootguard",
        "Bellmoor's moored to the kelp, and the kelp's moored to the holdfasts on the floor. The crawlers there "
        "are eating at the roots, and if enough of them go, a whole stalk will float off with a mat still tied to "
        "it. That's happened once in my lifetime, and we didn't find the mat for a month. Nobody on it was hurt, "
        "but nobody's forgotten it either. Go down to the Holdfasts and kill the Holdfast Crawlers.",
        [k("Holdfast Crawler", 8, HOLD)],
        "They'll be wrapped round the biggest roots, chewing. Their shells are hard, so hit them where they bend.",
        "The roots will hold, and the town's still tied to the sea floor where it belongs. I'll sleep a little "
        "better for it, and so will the weavers.", zone=HOLD, requires_quests=["kf_the_crowned_eel_camp"]))
    a(Q("kf_stinging_weather", "Stinging Weather", FIZZIK, "Stingproof",
        "The jellies have been swarming the canopy like a storm, and they sting the bell's tethers till the "
        "rope rots. I've replaced three tethers this week, and I'm running out of rope. Skeezle wants a fortune for "
        "his, and he'll tell you about it for an hour. Thin them out, would you, before the bell floats off. Go up to "
        "the Bladder Fields and kill every Bladder Jelly that's drifting near the tethers.",
        [k("Bladder Jelly", 10, CAN)],
        "They drift, so don't chase them. Let them come to you and swat them.",
        "Not a sting on the tethers since you went up. I'll buy a bit of Skeezle's rope anyway, just so he stops "
        "asking.", requires_quests=["kf_air_for_the_bell"]))
    a(Q("kf_the_hollow", "The Hollow", AMAZURI, "Hollowtracker",
        "Da Coil had a place she rested, mon, a hollow at da south of da halls where da kelp grows thin. I "
        "tracked her dere once and found her old skins piled up like a heap of sails. Since she moved her bed to da "
        "Serpent's Coil, somet'ing else has been usin' it, and it don't leave tracks I know. Dat worries me more dan da Coil ever did. Go "
        "down to da Hollow in da Kelp Halls and tell me what's dere.",
        [explore(HOLLOW, "The Hollow", HALLS)],
        "It's south of da Cathedral, past da chasms. Go quiet, and don't touch da skins.",
        "Scratches on da stalks, you say, in circles, like somet'ing countin'. Dat's da whisper's mark, mon. It's "
        "come up dis far, and I'll be watchin' da halls a lot closer now.", zone=HALLS,
        requires_quests=["kf_grandmother_coil"]))
    a(Q("kf_wreck_salvage", "Wreck Salvage", PETE, "Salvager's",
        "The lurkers came down from the wrecks, and they brought bits of the wrecks with them. They carry brass "
        "fittings about like treasure, and every piece I've seen has marks scratched into it. They're the same marks, "
        "over and over, like somebody counting. I want to know if it's the same count on every piece. Bring me Wreck "
        "Salvage off the Kelp Lurkers in the halls.",
        [fetch("kfq_wreck_salvage", 5, "Wreck Salvage")],
        "They hide in the kelp walls and grab whoever's passing. Keep your back to the open water.",
        "The same count on every one, and it's going down, not up. I don't know what it's counting to, and I don't "
        "want to be here when it gets there.", zone=HALLS, requires_quests=["kf_what_the_bosun_saw"]))

    # =================================================================== THE SECOND TIDE (11 Dec 2026)
    # Kyle: "abundant quests. Things to do... I want the zones to be fun". Bellmoor's townsfolk, in their own voices.
    a(Q("kf_bladder_cake", "Bladder Cake", GLIMMER, "Glimmer's",
        "The goblin cook gives me bladder cake every time I flash at her, and I've never given her anything back. "
        "My mother says a gift that only goes one way is a current with no return, and that's a sad sort of current. "
        "So I'm going to make a cake for her, a big one, and it needs the gas from inside the bladders to make it "
        "rise. The Bladder Jellies swallow the sacs whole up in the fields, and I'm not allowed up there on my own "
        "yet. Please bring me Bladder Gas Sacs, and don't tell Marta, because it's a surprise!",
        [fetch("kfq_gas_sac", 6, "Bladder Gas Sacs")],
        "Hold them tight or they'll float off to the surface. I lost one once, and I cried for an hour.",
        "It rose like a little sun. It's lopsided and it's mostly gas, and Marta laughed so hard she had to sit down. She ate the "
        "whole slice anyway, and then she glowed at me, which surface folk can't do, so she did it with her face.",
        zone=CAN, nxt="kf_too_bright_to_whisper"))
    a(Q("kf_too_bright_to_whisper", "Too Bright to Whisper", GLIMMER, "Brightling",
        "Everybody says my light's too bright, and my mother says it's because I was born in the Sunshafts, where "
        "the light comes all the way down from the top. I've never been back to see them. The Frond Rays dive at "
        "anything small that glows up there, and I'm small, and I glow a lot. Could you clear the rays out of the "
        "Sunshafts and see if it's as bright as Mother says? Then I'll know what I'm supposed to look like when "
        "I'm grown.",
        [k("Frond Ray", 8, CAN), explore(SUNSHAFTS, "See the light in the Sunshafts", CAN)],
        "Look straight up when you get there. Mother says that's where the brightness lives.",
        "As bright as that? Then I'm not too bright at all, I'm exactly right, and I'm telling everyone. I'm "
        "going to whisper it, but they'll all see anyway.", zone=CAN, requires_quests=["kf_bladder_cake"]))
    a(Q("kf_tucker_on_the_canopy", "Tucker on the Canopy", LACHIE, "Galleyhand's",
        "The Oaren won't eat a thing I cook, mate, but they sit round the fire every night and watch it like it's "
        "a play. I reckon if I can make something smell good enough, one of them will crack and have a taste. The "
        "Kelp Crabs up on the canopy are sweet as anything, sweeter than any mud crab I ever pulled out of a "
        "Queensland creek. Get up to the Landing and bring me the big claws, and kill as many of the crabs as you "
        "like while you're at it. Tonight's the night, I can feel it.",
        [k("Kelp Crab", 8, CAN), fetch("kfq_sweet_crab", 6, "Sweet Kelp Crab claws")],
        "Big claws only, mate. The little ones are all shell, and they're a disappointment.",
        "Chilli crab on a goblin stove, and an old Oaren called the Haggler took a bite. He thought about it for "
        "about an hour, and then he glowed something the others said was rude. He's having another bit tomorrow.",
        zone=CAN))
    a(Q("kf_plotting_the_halls", "Plotting the Halls", ERIN, "Navigator's",
        "I was the Leeward Star's navigator, and I can't abide a place I can't chart. The Kelp Halls are the worst "
        "I've ever met, because every hall looks like the last one and the walls move with the current. The Oaren "
        "taught me to read their light, and they've hung little lamps at the ends of some of the halls, so if I "
        "can fix where those lamps are, I can draw the rest. Swim to the Gate of Stalks, the Long Hall and the "
        "Bladder Grotto and note what the lamps are doing at each. Your eyes are my sextant today.",
        [explore((24, 17), "Fix the lamp at the Gate of Stalks", HALLS),
         explore((131, 40), "Fix the lamp in the Long Hall", HALLS),
         explore((29, 72), "Fix the lamp in the Bladder Grotto", HALLS)],
        "Count your strokes between halls. I'll turn the counts into distances, which is half the fun of my job.",
        "Gate to Grotto is shorter than anybody thought, and the Long Hall bends north, not east. I've drawn the "
        "first true chart of the halls, and I've put a little ship in the corner, because every chart needs one.",
        zone=HALLS, nxt="kf_a_course_for_home"))
    a(Q("kf_a_course_for_home", "A Course for Home", ERIN, "Homeward",
        "I've plotted a course to everywhere in this sea except home, and that's because home isn't in this sea, "
        "or this world. At night on the Star I'd fix our place by the stars, and down here I can't see a single "
        "one. The Sunshafts are where the sun comes through, and if I watch where it crosses over a day, I can work "
        "out which way is east, at least. Every Bladder Jelly in the shafts drifts about stinging anyone who sits "
        "still long enough to watch. Clear them out and sit in the Sunshafts a while for me, and I'll do the sums.",
        [k("Bladder Jelly", 8, CAN), explore(SUNSHAFTS, "Watch the sun cross in the Sunshafts", CAN)],
        "Note the time the light's brightest. That's noon, and noon's where every course starts.",
        "East is that way, through the kelp, past Pearlwatch and a long way further. It doesn't get me home, but "
        "I know which way home would be, and a navigator can live on that for a good while.", zone=CAN,
        requires_quests=["kf_plotting_the_halls"]))
    a(Q("kf_pressure_welds", "Pressure Welds", DIEGO, "Welder's",
        "I welded oil platforms off Brazil for twenty years, and I never once welded anything this deep. A weld "
        "underwater spits and pops, and the sparks burn through any glove I've got. The crawlers on the forest "
        "floor have flat plates on their backs that don't burn, and they're light enough to strap to a forearm. "
        "Fizzik wants the bell's new tanks sealed by the end of the week, and I'm not losing another glove to it. "
        "Go down to the Holdfasts and bring me Crawler Back-Plates, and kill the Silt Eels that keep biting my "
        "cables while you're there.",
        [fetch("kfq_crawler_plate", 6, "Crawler Back-Plates"), k("Silt Eel", 6, HOLD)],
        "The Holdfast Crawlers have the flat ones. Leave the curved leg plates, they're no good for this.",
        "Strapped on and tested, and I held a weld for a full minute without feeling a thing. The tanks are sealed. "
        "My mother still wouldn't believe me, but at least I've got proof now.", zone=HOLD))
    a(Q("kf_every_rivet", "Every Rivet by My Hand", POCKET, "Riveter's",
        "Every rivet in Bellmoor went in by my hand, and I stamp every one of them with my mark, a little pocket. "
        "So you can imagine how I felt when Pete brought back a naga shield with my rivets filed into scales on the "
        "front of it. The Brine Court Myrmidons have been raiding the supply strand for them, a pouch at a time. "
        "A rivet that's in a naga's shield isn't in my bell, and my bell needs every one. Go down to the Crowned Eel "
        "Camp and get my rivets back off the myrmidons.",
        [k("Brine Court Myrmidon", 8, HOLD), fetch("kfq_bell_rivets", 5, "Pouches of Bell-Rivets")],
        "If you see one with my mark on its armour, hit that one first. I'll know, somehow.",
        "Most of them are still good, and the rest will melt down. The Oaren watched me count them back into the "
        "box, and they glowed when I got to the last one. Sparks or no sparks, they like a happy goblin.",
        zone=HOLD))
    a(Q("kf_louder_than_the_sirens", "Louder Than the Sirens", SINGER, "Lightsinger's",
        "At night we sing in light round the Lightwell, and the whole town glows with it. For a month now the "
        "sirens down at the Crowned Eel Camp have sung over us, and their song pulls at the young ones until they "
        "lose the tune. A light-song with a gap becomes a broken thing, and it hurts to sing. I'd like one night "
        "of singing with nothing underneath it. Go down to the Holdfasts and silence the Brine Court Sirens, and the "
        "Brine Court Tidehunters who guard them.",
        [k("Brine Court Siren", 8, HOLD), k("Brine Court Tidehunter", 6, HOLD)],
        "Stop your ears if you have to. Their song works on surface folk too, it's just slower.",
        "We sang the whole night through, every verse, and not one young one lost the tune. You were asleep, I "
        "think, but the light got through your eyelids. That's how we wanted you to hear it.", zone=HOLD))
    a(Q("kf_someone_who_went_down", "Someone Who Went Down", QUIET_ONE, "Mourner's",
        "My light's dim because I'm mourning, and we mourn for a long time. The one I loved went down past the edge "
        "of the forest, over the Brink, and didn't come back up. I can't go to the edge myself, because the naga "
        "patrol it now, and because I'm afraid of what I'd do when I got there. Would you go to the Brink for me "
        "and stand at the edge a while? Kill the Brine Court Myrmidons who walk it, so nobody disturbs you.",
        [k("Brine Court Myrmidon", 6, HOLD), explore(BRINK, "Stand a while at the Brink", HOLD)],
        "You don't have to do anything there. Just be still for a moment, and look down.",
        "Thank you for standing where I couldn't. My light's a little brighter tonight, and I'll let it stay that "
        "way for a day or two.", zone=HOLD))
    a(Q("kf_the_long_strand", "The Long Strand", WEAVER, "Strandwoven",
        "I'm weaving a strand from Bellmoor all the way down to the Gate of Stalks, so the young ones can follow it "
        "into the halls and back without getting lost. It's the longest strand anyone's woven since my mother's "
        "time, and it'll take a year. The Hall Morays bite through it as fast as I tie it, and the Kelp Lurkers "
        "sit at the end of it and listen. Clear them from the halls so I can finish the last stretch. My mother "
        "would have done it faster, but she was always showing off.",
        [k("Hall Moray", 8, HALLS), k("Kelp Lurker", 6, HALLS)],
        "Swim along the strand, not across it. If you tangle it, I'll know, and I'll glow at you.",
        "The strand reaches the Gate now, glowing all the way down. The young ones have already used it to get "
        "lost on purpose, just to find their way back. That's exactly what it's for.", zone=HALLS))
    a(Q("kf_a_lamp_for_the_hollow", "A Lamp for the Hollow", WELL_KEEPER, "Lamplit",
        "Every lamp in Bellmoor was lit from the Lightwell, and every hall in the forest used to have one of our "
        "lamps at its end. The Hollow's lamp went out a season ago, and nobody has been brave enough to relight "
        "it. The Kelp Stalkers have made the Hollow their own since then, and a dark hall full of naga is a hall "
        "we've lost. I'd like it back. Go down to the Hollow, kill the stalkers there, and stand where the lamp "
        "used to hang so I know the way is open.",
        [k("Kelp Stalker", 8, HALLS), explore(HOLLOW, "Stand where the Hollow's lamp used to hang", HALLS)],
        "The old lamp-post's still there, a stalk with a ring of shell round it. Stand beside it and I'll know.",
        "I felt it the moment you got there, a little warmth at the end of the dark. I'll send a lamp down "
        "tomorrow with the young ones, and they'll go together, because that's how we relight things.", zone=HALLS))
    a(Q("kf_slow_down_goblins", "Slow Down, Goblins", STRAND_WARDEN, "Strandwarden's",
        "I watch the strand down to the canopy so nobody falls off it, and mostly I glow very brightly at the "
        "goblins until they slow down. They don't slow down. They race the supply crates down the strand at a speed "
        "I can only call disrespectful, and now the murlocs have learned to wait at the bottom and knock them off. "
        "Half the crates end up in the Tangle, and the Kelpstrider Murlocs and Murloc Bladdercallers open them like "
        "presents. Go to the Tangle and teach the murlocs some manners, and I'll keep working on the goblins.",
        [k("Kelpstrider Murloc", 8, CAN), k("Murloc Bladdercaller", 6, CAN)],
        "Don't tell the goblins I asked for this. They'll take it as permission to go faster.",
        "Three crates arrived whole today, and one goblin actually slowed down at the bottom. I glowed at him so "
        "warmly that he fell off anyway, but that's progress.", zone=CAN))
    a(Q("kfq_counted", "Counted", "item:kfq_stalker_tally", "Tally-Breaker",
        "The stick is black coral, notched along its whole length, with a crowned eel carved into the end. There "
        "are a great many notches, and the newest ones are fresh and pale. The stalker was counting something, and "
        "the count stops just short of the end of the stick. Shadow-Hunter Ama'zuri knows the Court's stalkers "
        "better than anyone in Bellmoor. Take it back to her and see what she makes of it.",
        [deliver("kfq_stalker_tally", "The tally-stick shown to Shadow-Hunter Ama'zuri")],
        "Ama'zuri's in Bellmoor, near the Lightwell. Keep the stick out of the water's light if you can.",
        "Dey be countin' us, mon, every diver who goes down da Root-Stair. One notch each. Dis is how da Court "
        "knows how many of us dere are. I'll keep dis, and I'll start countin' dem back.",
        turn_in_npc_id=AMAZURI, zone=HALLS))
    # THE WALKING HILL (11 Dec 2026, Kyle: "how about we add 3 new leviathans"): this one finds its bed, and the kill
    # is Riveter Pocket's weekly (tools/build_leviathan_raids.py)
    a(Q("kf_the_walking_hill", "The Walking Hill", WELL_KEEPER, "Shellwise",
        "There's a hill on the Silt Fields that wasn't there when I was young, and last spring it moved. It's a turtle "
        "older than the kelp, with a whole forest of holdfasts grown up on its shell, and the crawlers live in that "
        "forest like fleas in a coat. When it turns over in its sleep, the silt rises and the Lightwell goes grey for "
        "days. The old keepers called it the Walking Hill, and not one of them ever tried to wake it. I'm not asking "
        "you to wake it either, not yet. Go out to the Silt Fields, find where it lies, and kill the Holdfast Crawlers "
        "living on its shell so we can see how it sleeps.",
        [explore((40, 96), "Find where the Walking Hill lies in the Silt Fields", HOLD), k("Holdfast Crawler", 6, HOLD)],
        "Walk softly on its shell. If the ground under you breathes, you're standing on its back.",
        "So it sleeps with its head toward Bellmoor, and it hasn't moved in a month. That's a comfort and a worry at "
        "once. Riveter Pocket wants the plates off its shell, and she'll pay a war party every week to go and take "
        "them.", zone=HOLD, requires_quests=["kf_roots_of_the_holdfasts"], elite=True))
    # THE BLADDER GROTTO (11 Dec 2026, Kyle: "build some caves"): the Kelp's cave (tools/handbuilt_sea_caves.py)
    a(Q("kf_the_bladder_grotto", "The Bladder Grotto", SINGER, "Combsinger",
        "When I sing to the canopy, the bladders hum back, every one of them, and I know them all by their note. "
        "Lately the big ones under the Bladder Fields have gone quiet, as if something inside them is listening "
        "instead of singing. The murlocs have hollowed them into a comb down there, and they don't come up to the "
        "light any more. I sang into the split in the stems and something sang my own song back to me, a breath "
        "behind. The Listener in the Stem is down there, in the heart of the comb. Go down into "
        "the Bladder Grotto, kill the Comb Bladdercallers, and end it.",
        [k("Comb Bladdercaller", 8, "bladder_grotto"),
         boss("The Listener in the Stem", "bladder_grotto")],
        "Don't sing while you're down there. It learns your voice, and then it uses it.",
        "The bladders sang back to me this morning, every one of them, and none of them were a breath behind. "
        "Thank you. I'll sing something for you tonight, and I'll sing it well.", zone=CAN, elite=True))
    return out
