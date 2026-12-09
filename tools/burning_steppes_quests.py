"""
The Burning Steppes' quests (51-60): Flame Crest, the East Steppes, the West Steppes, the Scorch and their three caves.
Read by tools/build_burning_steppes_quests.py, which holds them to every rule before anything is written. The brief is
claude/badlands_gorge_steppes_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: about 30 a zone and more, about 70% given in the town, nobody giving more than four, first
person, five sentences and up, no escorts, chains in and out, a drop-started quest.

THE THREADS:
  THE BURNING GRASS. The steppe came through with its herders, and the black dragonflight keeps it alight. The Nine
    Banners move ahead of the fire; their envoy, their shaman and their riders want the burners put out.
  THE RIDGE. Flame Crest's Commander holds the ridge against the Blackrock orcs, the ogres at the Altar of Storms and
    Dreadmaul Rock, and whatever comes out of the mountain.
  THE KURGANS. The burial mounds that came through with the grass, and the dead in them, who are awake.
  THE SCORCH. The black glass under the mountain, the Blackrock stronghold, and the dragonflight's clutch.

IN: from the Searing Gorge's Cauldron, east onto the Steppes road. OUT: Blackrock Mountain stays a sealed gate.

GUARDS: no hidden door or seller is named or pointed at; no rare has a quest built round it; no quest changes the
world; no escorts. Flame Crest's quests pay Orgrimmar; the herders' pay the Nine Banners.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

FC, EAST, WEST, SCORCH = "flame_crest", "east_steppes", "west_steppes", "scorch"
DEN, KURGAN, CLUTCH = "dreadmaul_den", "kurgan", "ember_clutch"
ORDU, KILN = "black_ordu", "black_ordu:_the_kiln_below"     # the Tenth Banner's dungeon (9 Dec 2026)

# ---- Flame Crest (the hub)
COMMANDER, SCOUTMASTER, LOOKOUT, SEER, RIDER = "fc_commander", "fc_scout_master", "fc_lookout", "fc_shaman", \
    "fc_wind_rider"
NORTH_GUARD, SOUTH_GUARD = "fc_north_guard", "fc_south_guard"
WORKS, CLOTH, WOOD = "pt_fc_works", "pt_fc_cloth", "pt_fc_wood"
ENVOY, HERBS, HIDE, FISH = "fc_envoy", "pt_fc_herbs", "pt_fc_hide", "pt_fc_fish"
HORSES = "fc_herd_master"       # Ganbold, in the Herders' Yard: the Black Ordu's horse quests (9 Dec 2026)
HUB_GIVERS = {COMMANDER, SCOUTMASTER, LOOKOUT, SEER, RIDER, NORTH_GUARD, SOUTH_GUARD, WORKS, CLOTH, WOOD, ENVOY, HERBS,
              HIDE, FISH, HORSES}
# ---- out on the Steppes
ELDER, WATCHER, ROAD_SCOUT = "es_camp_elder", "es_storm_watcher", "es_road_scout"
AIGERIM, SHAMAN, BURN_RIDER, KEEPER = "ws_aigerim", "ws_banners_shaman", "ws_burn_rider", "ws_kurgan_keeper"
GLASS_RIDER, HORDE_SCOUT = "sc_road_rider", "sc_horde_scout"
EAST_PEOPLE, WEST_PEOPLE, SCORCH_PEOPLE = (ELDER, WATCHER, ROAD_SCOUT), (AIGERIM, SHAMAN, BURN_RIDER, KEEPER), \
    (GLASS_RIDER, HORDE_SCOUT)

#: the herders pay the Nine Banners; the Horde pays Orgrimmar
HERDERS = {ENVOY, HERBS, HIDE, FISH, HORSES, ELDER, WATCHER, AIGERIM, SHAMAN, BURN_RIDER, KEEPER, GLASS_RIDER}
FACTION_BY_GIVER = {g: ("nine_banners" if g in HERDERS else "orgrimmar")
                    for g in HUB_GIVERS | set(EAST_PEOPLE) | set(WEST_PEOPLE) | set(SCORCH_PEOPLE)}

# ---- places (each one is checked walkable from its map's way in)
ALTAR, BURN_LINE, KURGANS = (100, 34), (140, 52), (36, 108)
STRONGHOLD_FRONT, BONE_FIELD = (90, 54), (104, 134)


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


def gather(mat, n, label):
    return dict(type="gather", target=mat, count=n, label=label)


def carry(item_id, name, desc):
    return {"on_accept": [dict(item_id=item_id, name=name, description=desc, count=1)]}


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Kopje Basilisk": [("bsq_basilisk_scale", "Kopje Basilisk Scale", "A grey scale flecked with mica that catches "
                        "the light like the granite the basilisk lives on.")],
    "Steppe Wolf": [("bsq_wolf_pelt", "Steppe Wolf Pelt", "A thick grey pelt, coarse on top and soft as felt "
                     "underneath.")],
    "Dreadmaul Brute": [("bsq_stolen_felt", "Stolen Felt", "A roll of white felt with a herder family's mark stitched "
                         "into the corner, filthy now and smelling of ogre.", 0.6)],
    "Altar Stormcaller": [("bsq_storm_fetish", "Storm Fetish", "A bundle of feathers, teeth and copper wire that hums "
                           "when you hold it, like the air before lightning.", 0.6)],
    "Black Dragonspawn Burner": [("bsq_burner_torch", "Burner's Torch", "A black iron torch that's still warm, though "
                                  "the fire in it went out an hour ago.", 0.6)],
    "Kurgan Wight": [("bsq_kurgan_gold", "Kurgan Gold", "A little gold plaque of a stag curled round on itself, the "
                      "kind the old riders sewed on their coats.", 0.6)],
    "Golden Edge Wolf": [("bsq_golden_wolf_fang", "Golden Edge Wolf Fang", "A long yellowed fang. The herders string "
                          "them for children to keep the wolves away.")],
    "Glass Golem": [("bsq_glass_shard", "Scorch Glass Shard", "A shard of black glass with a red light deep inside "
                     "it, as if the fire that made it never quite went out.")],
    "Scorch Drake": [("bsq_drake_scale", "Scorch Drake Scale", "A black scale as big as a hand, hot enough that you'd "
                      "want gloves.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Dragonspawn Hunter": [("bsq_hunting_orders", "Dragonflight Hunting Orders", "A strip of hide branded with "
                            "draconic marks and a crude map of the steppe, with the herders' camps circled.", 0.10)],
}
STARTER_IDS = {"bsq_hunting_orders": "bsq_dragonflight_hunting_orders"}
FACTION_BY_STARTER = {"bsq_dragonflight_hunting_orders": "nine_banners"}

_cyc = [151]


def _fits(r, prefix, lo, hi):
    import build_burning_steppes_quests as B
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


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, nxt=None, zone=FC, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 151
    out = []
    a = out.append

    # =================================================================== THE EAST STEPPES (51-54)
    a(Q("bsq_the_steppes_road", "The Steppes Road", ROAD_SCOUT, 51, 51, "Roadwarden's",
        "You came out of the Cauldron, so you've seen what the Dark Irons left of the road. Past here it's grass, "
        "gold to the edge of the world, and it's on fire in the south-east. The Commander sent me to watch the road "
        "for Blackrock outriders, and I've seen three this week where I used to see none. Somebody on the ridge needs "
        "to hear that before they reach the gate. Carry my report east and south up the ridge road to Commander "
        "Gorrash Bloodfang at Flame Crest.",
        [deliver("bsq_road_report", "The scout's report taken to Commander Gorrash")],
        "Stay on the road and keep the smoke on your right. You'll see the walls before you see the gate.",
        "Three outriders in a week, on a road they never used to touch. Rakka's eyes are good and her temper's "
        "worse, and I trust both of them. Sit down, because I've got work for you.",
        zone=EAST, turn_in_npc_id=COMMANDER,
        grant_items=carry("bsq_road_report", "Rakka's Report", "A strip of hide scratched with tallies and an "
                          "orcish word for riders, underlined twice.")))
    a(Q("bsq_wolves_on_the_road", "Wolves on the Road", NORTH_GUARD, 51, 52, "Gatewatch",
        "Every cart that comes up the ridge road has wolves trailing it and vultures circling over them. The wolves "
        "wait for a wheel to break, and the vultures wait for the wolves to finish. We lost a water cart that way "
        "last week, and half the grunts on the wall went thirsty. Out here a lost cart means a dry wall for days. "
        "Walk the road north and put down every Steppe Wolf and Steppe Ash Vulture that hunts it.",
        [k("Steppe Wolf", 10, EAST), k("Steppe Ash Vulture", 8, EAST)],
        "The wolves run in threes, so when you've seen one, look for the other two.",
        "Two carts came up this morning with every wheel on them. The drivers bought me a drink, which they never "
        "do."))
    a(Q("bsq_wolf_pelts", "Wolf Pelts", HIDE, 51, 52, "Fleece-Lined",
        "On the steppe a winter coat is a wolf pelt lined with felt, and the children here need coats before the "
        "cold comes down off the mountain. The wolves have been taking our lambs since the night we came through, "
        "so I don't feel sorry for them. A good pelt is thick on top and soft underneath, and the steppe wolves "
        "grow the best ones. My mother made forty coats a winter, and I'd like to make half that. Bring me the "
        "pelts off the Steppe Wolves in the east half.",
        [fetch("bsq_wolf_pelt", 6, "Steppe Wolf Pelts")],
        "Cut along the belly and you'll keep the whole back in one piece.",
        "These are good and thick. Six children are going to be warm this winter, and they'll never know who to "
        "thank, so I'll tell them."))
    a(Q("bsq_grassfire", "Grassfire", SEER, 52, 53, "Ashseer's",
        "The fire on the grass isn't wild, and it isn't natural either. When it burns hot enough it stands up and "
        "walks, and the elementals it makes carry it further than the wind ever could. The smoke walks with them, "
        "and it chokes anything that breathes it. The spirits of the grass are screaming about it, and I can't make "
        "them stop. Go into the Smoke Line and put down the Grassfire Elementals and the Smoke-Choked Wraiths.",
        [k("Grassfire Elemental", 10, EAST), k("Smoke-Choked Wraith", 6, EAST)],
        "Wet a cloth and tie it over your face before you go in. You'll thank the herders for that one.",
        "The spirits are quieter tonight, for the first time since I came up the ridge. The fire's still there, "
        "but it's stopped walking."))
    a(Q("bsq_whelps_at_the_first_camp", "Whelps at the First Camp", ELDER, 51, 52, "Firstcamp",
        "This is the first camp, where we stopped the night the sky changed, and somebody always keeps the fire "
        "going here. The black whelps have found it, and they come down at dusk to steal what they can and burn "
        "what they can't. Last night they set a tent alight with a child asleep in it. We got her out, and I don't "
        "want to be that lucky twice. Put down the Camp-Raiding Whelps round the first camp.",
        [k("Camp-Raiding Whelp", 8, EAST)],
        "They come in low over the grass. Watch the horses, because they'll see them first.",
        "No whelps tonight, and the horses are calm. I'll sleep, and so will the girl, which matters more.",
        zone=EAST))
    a(Q("bsq_stolen_felt", "Stolen Felt", ELDER, 52, 53, "Feltworker's",
        "The Dreadmaul ogres raided the camp before we'd even put the tents up, and they took the felt we'd brought "
        "through with us. Felt takes a family a whole summer to press, and some of those rolls were older than me. "
        "The brutes up at their rock sleep on it now, and I'd like it back before they ruin it. Every roll has a "
        "family's mark stitched in the corner. Bring me the stolen felt off the Dreadmaul Brutes.",
        [fetch("bsq_stolen_felt", 5, "Rolls of Stolen Felt")],
        "Not every brute's got some. Look for the ones with something white under them.",
        "That's the Altangerel family's mark, and that one's mine. They'll need washing, and then they'll need "
        "a tent to go round.", zone=EAST))
    a(Q("bsq_mica_scales", "Mica Scales", WORKS, 52, 53, "Micaglint",
        "The basilisks out on the kopjes grow scales full of mica, and mica ground fine makes the best polishing "
        "paste I've ever used on mithril. The orcs laughed at me when I first tried it, and they stopped laughing "
        "when they saw the shine. The basilisks don't like sharing their rocks, and they stare at anyone who gets "
        "close. Don't look them in the eye for long. Bring me the scales off the Kopje Basilisks.",
        [fetch("bsq_basilisk_scale", 6, "Kopje Basilisk Scales")],
        "Keep your eyes on its feet, not its face, and you'll be fine.",
        "Look at that glitter. Every blade on the ridge is going to shine like a mirror, and I'll be insufferable "
        "about it."))
    a(Q("bsq_the_granite_walks", "The Granite Walks", SCOUTMASTER, 52, 53, "Kopjeward",
        "The kopjes out in the grass used to be good lookout posts, piles of granite you could see a day's ride "
        "from. Now some of the granite gets up and walks, and the basilisks have moved into the rest. My scouts can't "
        "climb a kopje without something stony waking up under them. I'd like my lookouts back. Go out to the "
        "Kopjes and put down the Granite Elementals and the Kopje Basilisks.",
        [k("Granite Elemental", 8, EAST), k("Kopje Basilisk", 6, EAST)],
        "The elementals look like rocks until they don't. Throw something at them first.",
        "My scouts are back up on the kopjes, and they can see the whole east half again. They've asked me to "
        "thank you, and I'm doing it badly."))
    a(Q("bsq_dreadmaul_rock", "Dreadmaul Rock", COMMANDER, 52, 54, "Ridgeholder's",
        "The Dreadmaul ogres hold the rock in the north-east, and they've been raiding the herders and my carts "
        "alike since the grass came. They've got a den dug under the rock, and every raid comes out of it. Before I "
        "send anyone down there, I want their camp on top cleared. The brutes, the maulers and their warhounds all "
        "answer to a warlord in the den. Go up to Dreadmaul Rock and put down the Dreadmaul Brutes, the Dreadmaul "
        "Warhounds and the Dreadmaul Maulers.",
        [k("Dreadmaul Brute", 10, EAST), k("Dreadmaul Warhound", 6, EAST), k("Dreadmaul Mauler", 4, EAST)],
        "The warhounds go for your legs. Kill them first or you'll be fighting on your knees.",
        "Their camp's empty and their fires are out. Now there's only the den, and the warlord who sits in it.",
        nxt="bsq_warlord_krull"))
    a(Q("bsq_the_altar_of_storms", "The Altar of Storms", WATCHER, 53, 53, "Stormwatch",
        "I watch the altar for Elder Dorj, because when the ogres call the storm, the grass catches. The stones up "
        "there are older than the ogres, and something's bound into them that comes out when they shout. I need to "
        "know if the binding's breaking, and I can't get close enough to see. The storm spirits drift down off the "
        "hill and set fire to anything they touch. Go up to the Altar of Storms and look, and put down the Bound "
        "Storm Spirits on your way.",
        [explore(ALTAR, "The Altar of Storms", EAST), k("Bound Storm Spirit", 6, EAST)],
        "The spirits crackle before they strike, so when your hair stands up, don't stand still.",
        "The stones are cracked, you say, and the spirits leak out of the cracks. That's worse than I hoped, and "
        "better than I feared.", zone=EAST))
    a(Q("bsq_storm_fetishes", "Storm Fetishes", SEER, 53, 54, "Thunderbound",
        "The ogres who call the storm carry fetishes of feathers, teeth and copper wire, and every one of them "
        "hums with the storm they've caught. If I can read them, I can tell you what's bound in the altar and how "
        "long it'll stay bound. The stormcallers won't hand them over, but I don't think they'll need them much "
        "longer. Mind the lightning, because it doesn't care whose side you're on. Bring me the fetishes off the "
        "Altar Stormcallers.",
        [fetch("bsq_storm_fetish", 5, "Storm Fetishes")],
        "Don't hold them too long. They hum, and then they bite.",
        "Listen to this one. That's not an ogre's storm, it's something older, and it's angry. I'll need a few "
        "nights with these before I tell the Commander."))
    a(Q("bsq_stormcallers", "Stormcallers", SCOUTMASTER, 53, 54, "Galebreaker",
        "Every time the ogres at the altar call the storm, my scouts out in the grass have to run from the fire it "
        "starts. One of them didn't run fast enough last week. The stormcallers do the calling, and the maulers stand "
        "round them while they do it. If the callers go quiet, the grass stays gold a little longer. Go up to the "
        "Altar of Storms and put down the Altar Stormcallers and the Dreadmaul Maulers guarding them.",
        [k("Altar Stormcaller", 8, EAST), k("Dreadmaul Mauler", 6, EAST)],
        "The callers hide behind the maulers, so you'll want to go round, not through.",
        "No storms over the altar tonight, and no fire in the grass. My scouts can walk instead of running, and "
        "they're grateful."))
    a(Q("bsq_outriders_on_the_ridge", "Outriders on the Ridge", RIDER, 53, 54, "Skyrider's",
        "From the air I can see the Blackrock orcs coming up out of the south on wolves, scouting the ridge road. "
        "They're testing us, seeing how far they can come before anyone stops them. So far the answer is all the "
        "way to the gate. I'd like the answer to be shorter. Ride down the ridge road and put down the Ridge "
        "Outrunners and the Ridge Worg Riders.",
        [k("Ridge Outrunner", 8, EAST), k("Ridge Worg Rider", 6, EAST)],
        "The riders charge and the outrunners throw axes. It's the axes that'll catch you.",
        "I flew the ridge this morning and saw nothing on it but grass. That's the best thing I've seen from the "
        "air in a month."))
    a(Q("bsq_sungrass", "Sungrass", HERBS, 51, 52, "Sunbloom",
        "At home we dried steppe sage for tea and for wounds, and here the same hills grow sungrass that does "
        "both better. The orcs use it for a salve, and they're running out, because nobody wants to pick it with "
        "wolves about. I'd go myself, but I'm needed here. It grows in the open grass in the east half, wherever "
        "the sun's been longest. Gather sungrass in the East Steppes and bring it back to me.",
        [gather("herb_sungrass", 8, "Sungrass gathered")],
        "It's the gold stalks with the round heads. Pull it gently, and it'll grow back.",
        "That's enough for a pot of salve and a pot of tea, and both will be gone by tomorrow. Thank you."))
    a(Q("bsq_mithril_from_the_kopjes", "Mithril From the Kopjes", WORKS, 52, 53, "Kopjeminer",
        "The kopjes are full of mithril, and the veins run right up to the surface where the granite's cracked. "
        "Every smith on the ridge is waiting on it, and we're down to scraps. The Blackrock orcs used to mine there "
        "before the grass came, and they left their picks behind. That leaves the veins to anybody with a pick and "
        "the nerve to use it. Mine the mithril out of the veins in the East Steppes and bring it to me.",
        [gather("ore_mithril", 8, "Mithril mined")],
        "Look for the veins where the granite's split. The basilisks like those spots too.",
        "That's good ore, clean and heavy. The forge will be lit all night, and nobody will be complaining about "
        "scraps."))
    # ---- the Dreadmaul Den (53-54), given in town
    a(Q("bsq_into_the_den", "Into the Den", COMMANDER, 53, 54, "Denbreaker",
        "Under Dreadmaul Rock the ogres dug a den that winds round and round and down, like a snail's shell. My "
        "scouts went in to map it and came back dizzy and short a man. The brutes and maulers sleep in the turns, "
        "and the warhounds guard the way down. If we're going to reach the warlord, the turns have to be cleared. "
        "Go down into the Dreadmaul Den and put down the Den Brutes and the Den Maulers.",
        [k("Den Brute", 8, DEN), k("Den Mauler", 6, DEN)],
        "Take a party. It's a long way down, and there's no short way back.",
        "The turns are clear, and my scouts mapped the whole spiral without losing anybody. Now there's the "
        "warlord, sitting in the middle of it."))
    a(Q("bsq_old_spit_and_mokgash", "Old Spit and Mok'gash", ENVOY, 53, 53, "Horsefriend",
        "There are two ogres in the Dreadmaul Den that the herders talk about round every fire. One's a cook they "
        "call Old Spit, who roasts our horses on a spit the size of a tent pole. The other's Mok'gash, who calls the "
        "storm at the altar and sets our grass alight. Aigerim asked the Commander to deal with them, and the "
        "Commander asked me to ask you. Go down into the Dreadmaul Den and finish Old Spit and Stormcaller Mok'gash.",
        [boss("Old Spit", DEN), boss("Stormcaller Mok'gash", DEN)],
        "Take a party. The cook throws hot fat, and the caller's got worse.",
        "No more horses on the spit, and no more storms over the grass. I'll ride to Aigerim tonight, and she'll "
        "remember your name."))
    a(Q("bsq_warlord_krull", "Warlord Krull", COMMANDER, 54, 54, "Commander's",
        "Warlord Krull Dreadmaul sits in the hall at the middle of his spiral, and every raid on the ridge or the "
        "herders starts with an order from him. With his camp gone, he'll have to come out himself or send what's "
        "left of his den. I'd rather he did neither. He's big even for an ogre, and he eats when he's hurt. Go down "
        "into the Dreadmaul Den and finish Warlord Krull Dreadmaul.",
        [boss("Warlord Krull Dreadmaul", DEN)],
        "Take a party, and don't let him get to his food.",
        "The Dreadmaul will spend a year fighting over who's in charge, and they won't have time to raid anyone. "
        "That's good work."))

    # =================================================================== THE WEST STEPPES (54-57)
    a(Q("bsq_down_the_south_gate", "Down the South Gate", SOUTH_GUARD, 54, 55, "Southwatch",
        "Past my gate the road goes down to the west half, where the grass is still gold for a while before the "
        "burn line. The wolves there are bigger than the ones in the east, and the kites take anything smaller than "
        "a sheep. Every rider who goes down comes back with a story about one or the other. I'd like a quieter "
        "road. Go down the south gate and put down every Golden Edge Wolf and Grassland Kite on the road.",
        [k("Golden Edge Wolf", 10, WEST), k("Grassland Kite", 8, WEST)],
        "The kites stoop from straight above, so don't forget to look up.",
        "The last rider came back with no story at all, which is the best kind. Thank you."))
    a(Q("bsq_wolf_fangs", "Wolf Fangs", HIDE, 54, 55, "Fangstrung",
        "The herders string wolf fangs for their children to keep the wolves away, and it works better than you'd "
        "think. A wolf smells its own kind on the string and goes looking for easier meals. The golden edge wolves "
        "grow the longest fangs on the steppe, and the camp's children need new strings. Their old ones burned in "
        "the last fire. Bring me the fangs off the Golden Edge Wolves in the west half.",
        [fetch("bsq_golden_wolf_fang", 6, "Golden Edge Wolf Fangs")],
        "Pull them from the root, and wash them before you're back.",
        "These are long and sound. I'll string them tonight, and every child in the camp will have one by "
        "morning."))
    a(Q("bsq_to_aigerims_camp", "To Aigerim's Camp", ENVOY, 54, 54, "Envoy's",
        "Aigerim sent me to sit on this ridge and talk to the orcs, and now I've got something to tell her that "
        "won't wait for the next rider. The Commander's agreed to send help down to the burn line, and he wants to "
        "know where she needs it. That's more than the Horde has ever offered us, and I'd like her to hear it from "
        "someone she can look in the eye. Her camp's in the north-west of the west half, under the nine banners. "
        "Carry my letter down the south gate to Aigerim.",
        [deliver("bsq_baatars_letter", "Baatar's letter taken to Aigerim")],
        "Follow the road west along the golden edge. You'll see the banners from a long way off.",
        "So the Commander's finally said it out loud. Baatar must have drunk a lot of tea for this. Sit down, "
        "because I've got work for you.",
        turn_in_npc_id=AIGERIM, nxt="bsq_whelps_in_the_grass",
        grant_items=carry("bsq_baatars_letter", "Baatar's Letter", "A letter in a neat hand, folded round a small "
                          "blue silk scarf.")))
    a(Q("bsq_whelps_in_the_grass", "Whelps in the Grass", AIGERIM, 54, 55, "Eagle-Eye",
        "My eagle sees the whelps before any of us, and lately she won't fly at all. They come up out of the burn "
        "line in flocks and dive at the horses, and a horse that panics in the grass can run itself into the fire. "
        "We lost two foals that way this month. I won't lose a third. Put down the Burn Line Whelps round the "
        "camp and the golden edge.",
        [k("Burn Line Whelp", 10, WEST)],
        "They dive at anything that moves fast, so stand still and they'll come to you.",
        "My eagle flew this morning, for the first time in a week. She came back with a whelp's tail feather, and "
        "she's very pleased with herself.", zone=WEST))
    a(Q("bsq_the_burn_line", "The Burn Line", BURN_RIDER, 55, 55, "Linewatch",
        "I ride the burn line every day to see where it's gone, and every day it's closer to the camp. It moves "
        "like a herd, slow and then all at once, and the elementals in it push it along. I need someone to stand on "
        "it and tell me what's driving it, because my horse won't go near. It's hot, but it's not as hot as it "
        "looks. Go to the burn line and stand on it, and put down the Burning Grass Elementals you find there.",
        [explore(BURN_LINE, "The burn line", WEST), k("Burning Grass Elemental", 6, WEST)],
        "Go in where the smoke's thinnest. It's thinnest where the fire's freshest.",
        "Dragonspawn feeding the fire, and elementals walking it forward. So it's not a fire at all, it's an army. "
        "Aigerim needs to hear that.", zone=WEST, nxt="bsq_the_burners"))
    a(Q("bsq_the_burners", "The Burners", AIGERIM, 55, 56, "Firewarden's",
        "The burn line isn't moving on its own. The black dragonflight's spawn walk it, carrying fire, and the "
        "wraiths in the smoke follow them. We don't fight the fire, because fire can't be beaten, it can only be "
        "starved. The burners are another matter. They can be stopped. Go to the burn line and put down the Black "
        "Dragonspawn Burners and the Burn Line Wraiths.",
        [k("Black Dragonspawn Burner", 8, WEST), k("Burn Line Wraith", 6, WEST)],
        "The burners carry torches. Knock the torch away and they're only dragonspawn.",
        "The line didn't move last night, for the first time since we came. We'll let the fire starve now, and the "
        "grass will come back.", zone=WEST))
    a(Q("bsq_burners_torches", "Burners' Torches", ENVOY, 55, 56, "Torchbreaker",
        "The torches the dragonspawn carry never quite go out, and Aigerim wants to know why. If something's "
        "feeding them from the mountain, the fire will never starve, however many burners we stop. Our shaman can "
        "read a fire the way I read a letter, but she needs the torches to read. The burners won't give them up "
        "while they're breathing. Bring me the torches off the Black Dragonspawn Burners at the burn line.",
        [fetch("bsq_burner_torch", 5, "Burners' Torches")],
        "Carry them by the iron, not the head. They're warm for hours.",
        "Still warm, every one. I'll send these down to Enkhjin tonight, and we'll know by morning what's lighting "
        "them."))
    a(Q("bsq_starve_the_fire", "Starve the Fire", SEER, 55, 56, "Embersnuffer",
        "The herders say you can't beat a fire, you can only starve it, and they're right. But the elementals in "
        "the burn line don't need grass to burn, because they carry their own fire with them. While they walk, "
        "the fire never starves. The spirits of the grass are begging me to stop them, and I can't do it from the "
        "ridge. Go to the burn line and put down the Burning Grass Elementals.",
        [k("Burning Grass Elemental", 10, WEST)],
        "Their fists burn through leather, so don't let them land one.",
        "The spirits are singing instead of screaming, for one night at least. I'll take that, and I'll thank you "
        "for it."))
    a(Q("bsq_the_kurgans", "The Kurgans", KEEPER, 55, 55, "Barrowkeeper",
        "The kurgans came through with the grass, and the old riders under them came too. At home we never dug "
        "into them, because you don't, and nobody ever had to tell us twice. Here something's dug out of them from "
        "the inside, and the stone guardians round them have turned to face the camp. I'm too old to walk out "
        "there and look, and too stubborn to let it be. Go out to the kurgans and look, and put down the Kurgan "
        "Archers you find there.",
        [explore(KURGANS, "The kurgans", WEST), k("Kurgan Archer", 6, WEST)],
        "Don't step on the mounds themselves. It's rude, and it's dangerous.",
        "Open from the inside, you say, and the dead walking out in their gold. My grandmother would have known "
        "what to do, and I wish she were here.", zone=WEST, nxt="bsq_the_risen_riders"))
    a(Q("bsq_kurgan_gold", "Kurgan Gold", SHAMAN, 56, 57, "Gravecalm",
        "The old riders were buried with their gold, little plaques of stags and horses sewn on their coats. Now "
        "they're walking, and the gold walks with them. If I can put the gold back in the ground with the right "
        "words, the riders may follow it and lie down again. It's an old way, and I don't know if it works here. "
        "Bring me the gold off the Kurgan Wights in the kurgan field.",
        [fetch("bsq_kurgan_gold", 5, "Pieces of Kurgan Gold")],
        "Take only the gold. Whatever else they're carrying, leave it where it falls.",
        "Stags and horses, curled round on themselves. I'll take these back to the mounds tonight, and we'll see "
        "whether the old ways work here.", zone=WEST))
    a(Q("bsq_the_risen_riders", "The Risen Riders", SCOUTMASTER, 55, 57, "Gravewatch",
        "The herders tell me the dead in the kurgans are awake, and my scouts have seen them riding the black "
        "grass at night. They're in old gold armour and they don't make a sound. Two of my scouts went to look "
        "closer and didn't come back. I don't know what woke them, and I don't need to know to put them back down. "
        "Go to the kurgan field and put down the Kurgan Wights and the Kurgan Barrow-Shades.",
        [k("Kurgan Wight", 10, WEST), k("Kurgan Barrow-Shade", 6, WEST)],
        "The shades wail before they strike. Cover your ears and don't stop swinging.",
        "Quiet on the black grass last night, and my scouts slept. Zhanar says the dead will stay down for a "
        "while, and I'll take her word for it."))
    a(Q("bsq_black_grass_hounds", "Black Grass Hounds", SOUTH_GUARD, 56, 57, "Ashhound",
        "Something's breeding hounds in the black grass, and they're not wolves. They're black as the ash and they "
        "smoulder when they run, and they've started coming up the road to the south gate at night. One of them "
        "bit a grunt on the wall, and the bite's still burning a week later. I want them gone before they come over "
        "the wall. Go out onto the black grass and put down the Black Grass Hounds.",
        [k("Black Grass Hound", 10, WEST)],
        "They burn where they bite, so keep your shield up and don't offer them an arm.",
        "The road's quiet at night again, and the grunt with the bite says it's finally cooling. Thank you."))
    a(Q("bsq_the_warcamp", "The Warcamp", COMMANDER, 56, 57, "Warbreaker",
        "The Blackrock orcs have a warcamp below the mountain, and every outrider and raider on the steppe comes "
        "out of it. They answer to the stronghold on the Scorch, and they carry its orders to the burn line. If the "
        "warcamp falls, the stronghold loses its hands on the grass. I've waited a long time to say that and mean "
        "it. Go to the Blackrock warcamp and put down the Warcamp Grunts, the Warcamp Warcallers and the Warcamp "
        "Warlocks.",
        [k("Warcamp Grunt", 10, WEST), k("Warcamp Warcaller", 6, WEST), k("Warcamp Warlock", 6, WEST)],
        "The warlocks curse from the back, and you'll have to go through the grunts to reach them.",
        "The warcamp's burning, and for once it's their fire and not ours. The stronghold will feel that."))
    a(Q("bsq_emberwood", "Emberwood", WOOD, 55, 56, "Charbark",
        "There's no forest on the steppe, only the odd willow by the river. But where the fire's been, it leaves "
        "stumps that burned so slowly they turned to emberwood, hard as iron and light as pine. It's the best wood "
        "I've worked, and it's lying out on the black grass for anyone who'll fetch it. Nobody will, because of the "
        "hounds. Cut emberwood in the burned ground and bring it back to me.",
        [gather("wood_emberwood_stump", 6, "Emberwood cut")],
        "It's the black stumps that still glow a little. Take a good axe.",
        "Feel how light it is. I'll make shafts out of this that won't break, and I'll make the first one for you."))
    a(Q("bsq_kites_at_the_racks", "Kites at the Racks", FISH, 54, 55, "Kitewing",
        "I dry fish and meat on racks outside the camp for winter, and the kites have learned where the racks are. "
        "They work together, the first drawing the dogs off while the second steals, and they've emptied the racks "
        "twice this week. "
        "A camp that loses its winter stores moves early, and moving early is how families get lost. I'm not "
        "losing anyone to a bird. Put down the Grassland Kites round the golden edge.",
        [k("Grassland Kite", 8, WEST)],
        "They hate noise. Shout at them and they'll come close enough to hit.",
        "The racks are full and the kites are gone. We'll eat well this winter, and you'll eat with us."))
    # ---- the Kurgan (56-57), given in town
    a(Q("bsq_into_the_kurgan", "Into the Kurgan", RIDER, 56, 57, "Tombrider",
        "I've seen it from the air, a mound bigger than all the others with a black hole torn in its side. The "
        "herders say it's the oldest kurgan, and that the first riders lie in it. The dead that ride the black grass "
        "come out of that hole every night. Somebody has to go in and close it from the inside. Go down into the "
        "Kurgan and put down every Kurgan Bone-Guard and Barrow Horseman in the passage.",
        [k("Kurgan Bone-Guard", 8, KURGAN), k("Barrow Horseman", 6, KURGAN)],
        "Take a party. It's a long passage in, and nowhere to run in it.",
        "The passage is clear, and nothing rode out of the hole last night. There's still whatever's in the "
        "middle of it, though."))
    a(Q("bsq_the_warden_and_the_queen", "The Warden and the Queen", ENVOY, 56, 56, "Moundwarden",
        "I sat with Grandmother Zhanar last night, and she says two of the graves in the great kurgan hold guardians. "
        "One's a stone warden, a "
        "balbal like the ones round the mounds, carved to watch the dead forever. The other's a queen buried with "
        "her horses, and her horses are walking too. Aigerim wants them both laid down before anything else comes "
        "out. Go down into the Kurgan, and finish The Balbal Warden and The Horse Queen.",
        [boss("The Balbal Warden", KURGAN), boss("The Horse Queen", KURGAN)],
        "Take a party. The warden doesn't move until you're close, and then it doesn't stop.",
        "The warden's broken and the queen's lying down with her horses. Zhanar will want to say the old words "
        "over them, and so will I."))
    a(Q("bsq_the_gilded_rider", "The Gilded Rider", HERBS, 57, 57, "Gilt-Rider's",
        "My grandfather told us about the Gilded Rider when we were small. He was the first of the riders, buried "
        "in gold from head to foot under the biggest kurgan, and he'd wake if the steppe ever burned. We thought it "
        "was a story to keep us from playing with fire. He's awake now, in the tomb at the middle of the great "
        "kurgan. Go down into the Kurgan and finish Tarqitai, the Gilded Rider.",
        [boss("Tarqitai, the Gilded Rider", KURGAN)],
        "Take a party. He'll ride at you even in a tomb.",
        "So my grandfather's story was true, all of it. I'll tell my own children, and they won't believe me "
        "either."))

    # =================================================================== THE SCORCH (58-60)
    a(Q("bsq_onto_the_glass", "Onto the Glass", GLASS_RIDER, 58, 58, "Glasswalker",
        "This is as far as a horse will go, because past here the ground's glass and it cuts their hooves to "
        "ribbons. The crawlers out there live under the crust and come up when they feel footsteps, and the hounds "
        "follow them. Anyone walking to the stronghold has to cross that first. I'd go with you, but my horse "
        "won't. Put down the Glasshide Crawlers and the Scorch Hounds on the road onto the glass.",
        [k("Glasshide Crawler", 8, SCORCH), k("Scorch Hound", 6, SCORCH)],
        "Walk softly on the glass. The crawlers can't see, but they'll hear heavy feet.",
        "The road's clear as far as I can see, which on the Scorch isn't far. I'll wait here for whoever needs a "
        "horse on the way back.", zone=SCORCH))
    a(Q("bsq_scorch_glass", "Scorch Glass", CLOTH, 58, 59, "Glassweave",
        "Da golems on da Scorch be made of glass dat still has da fire in it, mon. Grind it fine and it holds an "
        "enchantment like nothing else I ever worked. I been wanting some since da first rider came back with a "
        "shard in his boot. Da golems don't give it up easy, and dey don't feel pain. Bring me da shards off da "
        "Glass Golems out on da Scorch.",
        [fetch("bsq_glass_shard", 6, "Scorch Glass Shards")],
        "Wear your gloves, mon. Da edges be sharper dan dey look, and dat's sharp.",
        "Look at da light in dat. I'll have charms on half da ridge's cloaks by da end of da week, and dey'll "
        "thank me in da cold."))
    a(Q("bsq_the_bone_field", "The Bone Field", LOOKOUT, 58, 59, "Bonewatch",
        "From the lookout I can see a field of bones on the Scorch, great white ribs sticking up out of the glass. "
        "The dragons bring down whatever they hunt and leave it there, and the vultures pick it clean. I want to "
        "know what they've been hunting, because some of those bones look too big for anything that walks the "
        "grass. The vultures will come at anyone who gets close. Go to the bone field and look, and put down the "
        "Bone Field Vultures.",
        [explore(BONE_FIELD, "The bone field", SCORCH), k("Bone Field Vulture", 8, SCORCH)],
        "The vultures fight over everything, so let them fight each other first if they'll do it.",
        "Kodo bones, and horse, and something bigger that none of us can name. The dragons are hunting further "
        "than we thought, and I'll tell the Commander."))
    a(Q("bsq_flamewalkers", "Flamewalkers", NORTH_GUARD, 58, 59, "Glassguard",
        "The riders coming back off the Scorch say the glass walks, and they're not joking. There are golems made "
        "of it, and fire elementals that walk across it leaving it hotter behind them. My cousin rides supply to the "
        "scouts out there, and she's had her horse burned twice. Somebody needs to thin them before the next run. "
        "Go out onto the Scorch and put down the Scorch Flamewalkers and the Glass Golems.",
        [k("Scorch Flamewalker", 8, SCORCH), k("Glass Golem", 6, SCORCH)],
        "The golems shatter when they die, so don't be standing next to one.",
        "My cousin's run came back without a burn on it. She says to tell you she owes you a drink, and she "
        "never says that."))
    a(Q("bsq_the_hunting_ground", "The Hunting Ground", HORDE_SCOUT, 59, 60, "Drakewatch",
        "From here I can count the drakes over the hunting ground, and I've stopped, because the number doesn't "
        "help. The dragonspawn hunt on foot below them and drive whatever they find toward the drakes. Nothing gets "
        "across that ground, not wolves, not herders, not my scouts. I'd like to send a scout across and get her "
        "back. Go into the hunting ground and put down the Scorch Drakes and the Dragonspawn Hunters.",
        [k("Scorch Drake", 6, SCORCH), k("Dragonspawn Hunter", 8, SCORCH)],
        "The drakes dive when you're busy with the hunters. Keep looking up.",
        "My scout crossed the hunting ground this morning and came back to tell me about it. That's never "
        "happened before.", zone=SCORCH))
    a(Q("bsq_drake_scales", "Drake Scales", HIDE, 59, 60, "Drakehide",
        "A coat lined with drake scale turns dragonfire, or so the old stories say, and the herders have been "
        "telling the old stories a lot lately. The Scorch drakes are the only ones close enough to get scales from. "
        "I'd like to find out if the stories are true before the dragons come down on the camp. If they are, every "
        "rider gets one. Bring me the scales off the Scorch Drakes.",
        [fetch("bsq_drake_scale", 6, "Scorch Drake Scales")],
        "Let them cool before you carry them. They'll burn through a pack.",
        "Hot still, and hard as iron. I'll line a coat tonight and hold it over the fire, and we'll see whether "
        "the stories hold."))
    a(Q("bsq_the_stronghold", "The Stronghold", LOOKOUT, 59, 59, "Gatewatcher",
        "The Blackrock stronghold sits at the mountain's foot, behind the great gate into Blackrock Mountain itself. "
        "From the lookout I can see the fires, but I can't see how many orcs are behind them. The Commander won't "
        "plan anything until he knows. I need someone to get close enough to count. Go to the front of Blackrock "
        "Stronghold and look.",
        [explore(STRONGHOLD_FRONT, "The front of Blackrock Stronghold", SCORCH)],
        "Keep to the rocks on the left of the road, and nobody at the gate'll look twice.",
        "That many, and the gate behind them still shut. Whatever's in the mountain isn't coming out yet, but the "
        "orcs in front of it are.", nxt="bsq_stronghold_assault"))
    a(Q("bsq_stronghold_assault", "Stronghold Assault", LOOKOUT, 59, 60, "Stronghold-Breaker",
        "The stronghold sends its orders out to every warband on the steppe, and every warband sends back what it "
        "takes. While it stands, the Blackrock orcs have a heart on the Scorch, and the warcamps will keep coming "
        "back. The Commander says we can't take it, but we can bleed it. I'd like to see it bleed. Go to Blackrock "
        "Stronghold and put down the Stronghold Grunts, the Stronghold Shadowcasters and the Stronghold Warcallers.",
        [k("Stronghold Grunt", 10, SCORCH), k("Stronghold Shadowcaster", 6, SCORCH),
         k("Stronghold Warcaller", 6, SCORCH)],
        "Bring some friends. The stronghold doesn't fight one at a time.",
        "Fewer fires at the stronghold tonight than last night. It's still standing, but it knows we're coming "
        "now.", elite=True))
    a(Q("bsq_flamecallers", "Flamecallers", RIDER, 59, 60, "Flamebane",
        "The black dragonflight's flamecallers stand on the hunting ground and call the drakes down on whatever "
        "they've marked. The whelps swarm round them like flies round a carcass. I watched them mark a herder's "
        "string of horses from the air last week, and I couldn't get down in time. I'd like them to know what it's "
        "like to be marked. Go to the hunting ground and put down the Dragonflight Flamecallers and the Brood "
        "Whelps.",
        [k("Dragonflight Flamecaller", 8, SCORCH), k("Brood Whelp", 8, SCORCH)],
        "The flamecallers burn whatever's close. Get in fast and finish them.",
        "I flew over the hunting ground at dusk, and nothing marked me. That's a first, and I'll take it."))
    a(Q("bsq_thorium_on_the_glass", "Thorium on the Glass", WORKS, 59, 60, "Glassforged",
        "The glass on the Scorch has thorium in it, veins of it set in the black like silver in coal. Nobody's "
        "mined it, because nobody's mad enough to stand still out there. I am, but I'm needed at the forge. Every "
        "blade we make from it will be better than anything the Blackrock orcs carry. Mine the thorium out of the "
        "veins on the Scorch and bring it back to me.",
        [gather("ore_thorium", 8, "Thorium mined")],
        "The veins glow green through the glass. Strike them quick and don't stand still.",
        "That's thorium as clean as I've seen. The forge will be lit for a week, and the Blackrock orcs won't like "
        "what comes out of it."))
    # ---- the Ember Clutch (59-60), given in town
    a(Q("bsq_into_the_clutch", "Into the Clutch", SCOUTMASTER, 59, 60, "Clutchbreaker",
        "Under the brood's rise on the Scorch, the black dragonflight keeps its eggs in a nest of hot cells cut "
        "into the rock. Every whelp that raids the herders came out of one of them. My scouts found the way in and "
        "barely found the way out. The guardians in there don't sleep. Go down into the Ember Clutch and put down "
        "the Brood-Cell Whelps and the Clutch Guardians.",
        [k("Brood-Cell Whelp", 8, CLUTCH), k("Clutch Guardian", 6, CLUTCH)],
        "Take a party. The cells all look the same, and they've all got something in them.",
        "The outer cells are clear, and my scouts marked a way through. The deeper ones are hotter, and so is "
        "whatever's in them."))
    a(Q("bsq_scaldmaw_and_the_twins", "Scaldmaw and the Twins", SOUTH_GUARD, 59, 59, "Clutchwarden",
        "My scouts who came back from the Ember Clutch talk about three dragons in there. Two of them are drakes "
        "that guard the eggs, one old and scarred the scouts call Scaldmaw, and a pair that hunt together they call "
        "the Ashwing Twins. They're the ones that come out to hunt the grass when the brood's hungry. If they're gone, "
        "the brood goes hungry. Go down into the Ember Clutch and finish Scaldmaw the Clutchkeeper, and The Ashwing "
        "Twins with him.",
        [boss("Scaldmaw the Clutchkeeper", CLUTCH), boss("The Ashwing Twins", CLUTCH)],
        "Take a party, and watch the twins. When one's in front of you, the other isn't.",
        "Three fewer dragons hunting the grass. The herders will sleep better, and so will my wall."))
    a(Q("bsq_vaelathra", "Vaelathra", RIDER, 60, 60, "Broodbane",
        "At the back of the Ember Clutch, in the hottest cell, the brood's mother sits on the last of her eggs. "
        "The herders call her Vaelathra, and every fire on the steppe started with a whelp she hatched. I've flown "
        "over that rise a hundred times and never dared go lower. The wyverns won't go near it either. Go down into "
        "the Ember Clutch and finish Vaelathra, Brood of the Scorch.",
        [boss("Vaelathra, Brood of the Scorch", CLUTCH)],
        "Take your best. She won't leave her eggs, so you'll have to go all the way in.",
        "She's gone, and her eggs with her. The grass will still burn, but nothing new will hatch to light it. "
        "The whole ridge owes you, and so do the Banners."))
    # ---- the Black Ordu (55-58), the Tenth Banner's camp and the kiln under it: given in the Herders' Yard
    a(Q("bsq_the_herd_burner", "The Herd-Burner", HORSES, 55, 56, "Herdkeeper's",
        "I've kept the Banners' horses all my life, and I know every brand the Nine Banners use. Lately I've been "
        "seeing horses with a brand I don't know, black and still smoking, ridden by men who used to be our "
        "cousins. Ongar the Herd-Burner does the branding himself in the Tenth Banner's horse lines, and he's proud "
        "of it. Arslan the Black Bow rides beside him, and he's the one who taught the burners to shoot fire into "
        "our tents. Go into the Black Ordu and finish Ongar the Herd-Burner and Arslan the Black Bow.",
        [boss("Ongar the Herd-Burner", ORDU), boss("Arslan the Black Bow", ORDU)],
        "Take a full party. The ordu's in the burned hollow off the old herding track in the West Steppes, where "
        "the black ger stands.",
        "Our horses won't come back, I know that. But no more of them will go, and that's worth more to me than "
        "anything you could give me.", elite=True))
    a(Q("bsq_the_tenth_banner", "The Tenth Banner", HORSES, 56, 57, "Banner-Breaker",
        "We came through as ten banners, not nine, and I broke Temir's first warhorse for him. When the dragons came down "
        "on us his clan made a bargain: they'd ride for the dragonflight, and the dragons would leave their herds "
        "alone. He took black horsehair for his standard and Aigerim's mother's eagle for his own, and the dragons "
        "set the bird alight and she lived. Nobody here says his name now, and I'd like to stop thinking it. Go into "
        "the Black Ordu and finish Khan Temir of the Tenth Banner, and put Burnfeather out of her pain.",
        [boss("Khan Temir of the Tenth Banner", ORDU), boss("Burnfeather", ORDU)],
        "The Khan holds court in the great ger at the top of the ordu. The eagle's in the mews on the west side.",
        "So Temir's dead, and the eagle's free of him at last. I'll ride out and tell Aigerim myself, and then I "
        "won't say his name again.", elite=True))
    a(Q("bsq_the_black_drum", "The Black Drum", HERBS, 56, 57, "Drumbreaker",
        "Old Saran taught me which weeds come up first after a burn, when I was a boy carrying her baskets. Now she "
        "presses black felt out of the ash for the Tenth Banner and wraps their dead in it so the dragons can find "
        "them. Tulga drums beside her, the shaman who drummed the dragons down out of the sky on the night of the "
        "bargain, and I heard that drum from forty miles off. I don't want to hear it again. Go into the Black Ordu "
        "and finish Tulga the Black Drum and Mother Saran, the Felt-Presser.",
        [boss("Tulga the Black Drum", ORDU), boss("Mother Saran, the Felt-Presser", ORDU)],
        "Tulga's in the ring of fires on the east side of the ordu, and Saran's at the felt press below him.",
        "The drum's quiet, then, and Saran with it. I'll gather the first weeds after the next burn the way she "
        "taught me, and I won't think of her when I do.", elite=True))
    a(Q("bsq_what_the_kiln_made", "What the Kiln Made", HERBS, 57, 58, "Kilnbreaker",
        "My brother Erlan rode out to look for the Tenth Banner's ordu last spring, and he didn't come back. A rider "
        "who got out of the kiln under it told me what they do down there: they sell our riders to the dragons, and "
        "the dragons put them in the fire until they come out as something else. The thing at the middle of the "
        "kiln wears a Nine Banners keepsake round its neck. I've decided not to wonder whose, and I'm not managing it. "
        "Go down into the kiln under the Black Ordu and finish The Remade, and Pyrestoker Vaegrim who keeps the "
        "fire.",
        [boss("The Remade", KILN), boss("Pyrestoker Vaegrim", KILN)],
        "The kiln's down behind the Khan's great ger. Vaegrim's in the pens at the bottom of the shaft.",
        "Don't tell me what it looked like. If the keepsake's whole, give it to someone who'll wear it.", elite=True))
    a(Q("bsq_the_patient_one", "The Patient One", FISH, 58, 58, "Bargain-Breaker",
        "Altani used to cook beside me at every summer camp, and she made the best mutton broth on the steppe. She "
        "went down into the kiln under the Tenth Banner's ordu of her own will, and now she speaks for the dragon "
        "who made the bargain. He's called Ghazrath, and he's waited three years for our herds to burn. He'll wait "
        "thirty more if he has to, and I don't want my grandchildren growing up under his patience. Go down into "
        "the kiln under the Black Ordu and finish Altani, the Dragon's Voice, and Ghazrath the Patient.",
        [boss("Altani, the Dragon's Voice", KILN), boss("Ghazrath the Patient", KILN)],
        "Take your best. Altani's in the hollow at the south-west of the kiln, and Ghazrath's in the hall past her.",
        "The bargain's broken. The grass will still burn, but nobody will be lighting it on purpose any more. Sit "
        "down, and I'll make you the broth she used to make.", elite=True))
    a(Q("bsq_eggs_in_the_kiln", "Eggs in the Kiln", HIDE, 57, 58, "Eggbreaker",
        "Every whelp I've skinned this season came out of the same clutch, and it isn't on the Scorch, whatever the "
        "Commander thinks. The Tenth Banner keeps eggs for the dragons in the cells under their ordu, and a "
        "broodguard sits on them. Every whelp that comes down on the herders' camps at dusk hatched in those cells. "
        "I'd rather skin something that's done some good in its life. Go down into the kiln under the Black Ordu "
        "and finish Ashmaw the Broodguard, and every Kiln Whelp you find in the cells.",
        [boss("Ashmaw the Broodguard", KILN), k("Kiln Whelp", 8, KILN)],
        "The brood cells are on the east side of the kiln, past the branding pens. You'll smell them first.",
        "No more whelps out of the kiln. I'll still have hides to work, but they'll be honest ones.", elite=True))
    # ---- the golden "!"
    a(Q("bsq_dragonflight_hunting_orders", "Dragonflight Hunting Orders", "item:bsq_hunting_orders", 59, 60,
        "Ordermarked",
        "The strip of hide is branded with draconic marks and a crude map of the steppe. The Nine Banners' camps "
        "are circled on it, every one, and a line runs from each of them to the Ember Clutch. Next to the main camp "
        "someone's drawn a mark that looks like a claw closing. Whatever the dragonflight is planning, the herders "
        "are at the middle of it. Aigerim, at the Banners' camp in the West Steppes, needs to see this.",
        [deliver("bsq_hunting_orders", "The hunting orders taken to Aigerim")],
        "Ride west to the camp under the white standards, and somebody'll take you to her.",
        "Every camp circled, and ours with a claw. We'll move the main camp before the next moon, and we'll keep "
        "moving. Thank you for bringing this.", turn_in_npc_id=AIGERIM))
    # a quest's zone is where its giver stands
    for q in out:
        g = q["giver_npc_id"]
        q["zone"] = (EAST if g in EAST_PEOPLE else WEST if g in WEST_PEOPLE else
                     SCORCH if g in SCORCH_PEOPLE or g.startswith("item:") else FC)
    return out
