"""
The Badlands' quests (35-47): Kargath, Badlands North, Badlands South, their two caves and Uldaman. Read by
tools/build_badlands_quests.py, which holds them to every rule before anything is written. The brief is
claude/badlands_gorge_steppes_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: about 30 a zone and more, about 70% given in the town, nobody giving more than four, first
person, five sentences and up, no escorts, chains in and out, a drop-started quest.

THE THREADS:
  THE DOUBLED LAND. Dr. Ayer and her assistant reading two deserts' rock stacked on top of each other; the slot
    canyons, the buttes, the hoodoos; the dinosaur in the rock by the Kargath road.
  THE KEEPERS. The stone keepers out of Uldaman, cataloguing; the first statues; the catalogue ground and the woman
    waiting by the statue she says is her husband; Uldaman itself, Ironaya and Archaedas.
  THE OLD BADLANDS. The troggs out of the dig, the Shadowforge after the vault's iron and dug into Angor, the Dustbelch
    ogres and their warren, the black dragonflight's cult in the Scar.
  KARGATH. The Warlord's canyon town, its scouts, wind riders and kodo pens, and the Earthborn of the Wash Camp.

IN: from the Dun Algaz pass (the scout at the Algaz road). OUT: the Gorge pass, west toward the Searing Gorge.

GUARDS: no hidden door or seller is named or pointed at; the keepers' records show that two worlds met, never why,
and never point at the player; no rare has a quest built round it; no quest changes the world.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

KG, BN, BS = "kargath", "badlands_north", "badlands_south"
GROTTO, HOLLOW = "dustbelch_grotto", "bone_hollow"
ULD, HALL = "uldaman", "uldaman:_the_hall_of_records"

# ---- Kargath (the hub)
WARLORD, SCOUTMASTER, CRIER, RIDER = "kg_warlord", "kg_scout_master", "kg_crier", "kg_wind_rider"
AYER, CAL, KODO = "kg_dr_ayer", "kg_river_guide", "kg_kodo_master"
HERBS, FISH, HIDE, WORKS, CLOTH, WOOD = "pt_kg_herbs", "pt_kg_fish", "pt_kg_hide", "pt_kg_works", "pt_kg_cloth", \
    "pt_kg_wood"
NORTH_GUARD, EAST_GUARD = "kg_north_guard", "kg_east_guard"
HUB_GIVERS = {WARLORD, SCOUTMASTER, CRIER, RIDER, AYER, CAL, KODO, HERBS, FISH, HIDE, WORKS, CLOTH, WOOD,
              NORTH_GUARD, EAST_GUARD}
# ---- out in the zones
ALGAZ_SCOUT, FOREMAN, PRIYA = "bn_algaz_scout", "bn_dig_foreman", "bn_geologist"
BONES, SPY, STONE_WIFE = "bs_bone_reader", "bs_fortress_spy", "bs_stone_wife"

#: every quest pays Orgrimmar (Kargath's)
FACTION_BY_GIVER = {g: "orgrimmar" for g in HUB_GIVERS | {ALGAZ_SCOUT, FOREMAN, PRIYA, BONES, SPY, STONE_WIFE}}

# ---- places (each one is checked walkable from its map's way in)
DIG_DOORS, SLOT_HEART, FIRST_STATUES, BUTTES = (46, 28), (96, 100), (150, 106), (160, 128)
DINOSAUR, ANGOR_GATE, CATALOGUE, SCAR_BONES, GORGE_PASS = (32, 60), (112, 100), (150, 134), (160, 44), (10, 150)
HOODOO_HEART = (60, 108)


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
    "Crag Lizard": [("bdq_crag_hide", "Crag Lizard Hide", "A rough red hide studded with little stones the lizard "
                     "grew into its own skin. Urska says it makes a sole that never wears through.")],
    "Kargath Road Scorpid": [("bdq_venom_sac", "Scorpid Venom Sac", "A pale sac of venom, still warm. Handle it by "
                              "the stalk end.")],
    "Shadowforge Slagcaller": [("bdq_survey_notes", "Shadowforge Survey Notes", "Sheets of thin iron scratched with "
                                "dwarven runes: depths, bearings, and a word that keeps coming up, underlined "
                                "every time.", 0.6)],
    "Redstone Basilisk": [("bdq_basilisk_crystal", "Basilisk Crystal", "A crystal grown out of a basilisk's back, "
                           "the colour of a sunset and harder than steel.")],
    "Butte Scorpid": [("bdq_scorpid_tail", "Butte Scorpid Tail", "A thick length of scorpid tail with the sting cut "
                       "off. Bertie swears it eats like lobster.")],
    "Titan Stone Keeper": [("bdq_tablet_fragment", "Keeper's Tablet Fragment", "A shard of carved stone covered in "
                            "tiny, perfect script. Part of it's a list of animals, and some of them aren't from "
                            "here.", 0.6)],
    "Hoodoo Basilisk": [("bdq_hoodoo_hide", "Hoodoo Basilisk Hide", "A banded hide in red and cream, the same "
                         "stripes as the hoodoos the basilisk lived among.")],
    "Catalogue Keeper": [("bdq_keepers_lens", "Keeper's Lens", "A disc of clear stone taken from a keeper's chest. "
                          "Look through it and the light comes out cold.", 0.5)],
    "Scar Drake": [("bdq_drake_scale", "Scar Drake Scale", "A black scale the size of a hand, still warm, and "
                    "streaked red along the edge.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Shadowforge Ambusher": [("bdq_shadowforge_requisition", "A Shadowforge Requisition", "An iron plate of orders "
                              "stamped with the Shadowforge's anvil. Somebody in Kargath will want to know what it "
                              "says.", 0.10)],
}
STARTER_IDS = {"bdq_shadowforge_requisition": "bdq_a_shadowforge_requisition"}
FACTION_BY_STARTER = {"bdq_a_shadowforge_requisition": "orgrimmar"}

_cyc = [113]


def _fits(r, prefix, lo, hi):
    import build_badlands_quests as B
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


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, nxt=None, zone=KG, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 113
    out = []
    a = out.append

    # =================================================================== BADLANDS NORTH (35-41)
    a(Q("bdq_the_road_to_kargath", "The Road to Kargath", ALGAZ_SCOUT, 35, 35, "Pathrunner's",
        "You came through Dun Algaz, so you've already seen it. The Badlands ran red from here to the horizon when "
        "I first scouted them, and now there are striped cliffs standing on top of the red like somebody stacked two "
        "deserts. The Warlord sent me to watch the pass, and she hasn't had a word from me in a week. My legs are "
        "younger than my eyes, but I'm not leaving this post with the troggs this close. Carry my report south down "
        "the Kargath road to Warlord Steelhide, and you'll find the only walls in the Badlands worth sleeping "
        "behind.",
        [deliver("bdq_pass_report", "The scout's report delivered to Warlord Steelhide")],
        "It's a long walk on a dry road, so fill your waterskins at the spring before you set off.",
        "Turga's still out there on her own, and still counting, which is good to hear. The report says the troggs are thicker than "
        "she's ever seen them, which tells me where to send you next.",
        zone=BN, turn_in_npc_id=WARLORD,
        grant_items=carry("bdq_pass_report", "Turga's Report", "A folded hide covered in tally marks and a few lines "
                          "of orcish in a cramped hand.")))
    a(Q("bdq_buzzards_and_hyenas", "Buzzards and Hyenas", NORTH_GUARD, 35, 36, "Gatewatch",
        "Every caravan that comes down the north road has buzzards circling it and hyenas trailing it by the time it "
        "reaches my gate. The hyenas wait for a kodo to stumble, and the buzzards wait for the hyenas to finish. "
        "Last week they took a water cart and half the water with it. Out here a lost water cart is a lost "
        "caravan. Go up the road and kill the Badlands Hyenas and the Badlands Buzzards that hunt it.",
        [k("Badlands Hyena", 10, BN), k("Badlands Buzzard", 8, BN)],
        "The hyenas laugh before they rush you, so when you hear it, don't wait to turn round.",
        "The last two carts came in without a single bite out of them. The drivers bought me a drink, which they "
        "never do."))
    a(Q("bdq_lizard_hide_soles", "Lizard-Hide Soles", HIDE, 35, 36, "Hidestitch",
        "Crag lizards grow stones into their own hides, and a boot soled with one will walk the Badlands for a year "
        "without wearing through. The grunts here go through boots faster than I can stitch them. The road north is "
        "full of the lizards, sunning themselves on the rocks like they own the place. My mother tanned hides in "
        "Durotar, and she'd have killed for hides this tough. Bring me the hides off the Crag Lizards along the "
        "Algaz road.",
        [fetch("bdq_crag_hide", 6, "Crag Lizard Hides")],
        "They're fast, but they won't leave a warm rock. Catch them basking.",
        "Feel how stiff these are. Every grunt on the wall gets a new pair of soles, and they can stop "
        "complaining about blisters."))
    a(Q("bdq_venom_for_the_cure", "Venom for the Cure", HERBS, 36, 36, "Antidote",
        "Scorpids on the Kargath road have stung three kodos and a goblin this month, and the goblin wouldn't stop "
        "telling us about it. Back home in Tucson I knew a woman who made antivenom for a living, and I watched her "
        "do it often enough to try it here. It starts with the venom itself. You milk the sac, thin it down, and "
        "build up the cure from there. Bring me the venom sacs off the Kargath Road Scorpids south of town.",
        [fetch("bdq_venom_sac", 6, "Scorpid Venom Sacs")],
        "Cut the sac free at the stalk and don't squeeze it. Trust me on that.",
        "These are full and fresh. Give me a few days and the next kodo that gets stung walks home on its own."))
    a(Q("bdq_the_trogg_runs", "The Trogg Runs", SCOUTMASTER, 36, 37, "Tunnelbane",
        "Before the Integration the troggs stayed down in the dig and the dwarves stayed on top of it. When the "
        "titan doors opened, the troggs came boiling up out of the deep galleries like something was chasing them. "
        "They've made a run of the ground west of the dig, and my scouts can't get past it to the north. Every one "
        "of them is armed with whatever the dwarves left behind. Go into the Trogg Runs and kill the Stonevault "
        "Troggs and the Stonevault Bonesnappers holding it.",
        [k("Stonevault Trogg", 10, BN), k("Stonevault Bonesnapper", 6, BN)],
        "They're west of the dig road, between the spring and the quarry face. You'll smell them first.",
        "My scouts walked straight through the runs this morning, and nothing came up out of the ground at them. "
        "That hasn't happened since spring.", nxt="bdq_revelosh"))
    a(Q("bdq_the_doors_opened", "The Doors Opened", FOREMAN, 37, 37, "Excavator's",
        "Twenty years the League dug at those doors, and we never even scratched them. Then one night they swung "
        "open on their own, quiet as anything, and the troggs came out before the dust settled. My crew ran, and "
        "I'm the only one who came back. Everything we owned is still lying round the doors with troggs sleeping "
        "on it. Go up to the titan doors at the top of the dig, see if they're still open, and clear out the Dig "
        "Troggs camped round them.",
        [explore(DIG_DOORS, "The titan doors", BN), k("Dig Trogg", 8, BN)],
        "Up the dig road, past the scaffolds. You can't miss the doors. They're the only thing out here nobody "
        "built.",
        "Still open, then. I didn't think they'd ever close again, but some part of me hoped. Kargath needs to know "
        "what's down there.", zone=BN, nxt="bdq_the_shadowforge_surveys"))
    a(Q("bdq_the_shadowforge_surveys", "The Shadowforge Surveys", FOREMAN, 37, 38, "Surveyor's",
        "The Shadowforge Dark Irons turned up at the dig a week after the doors opened, and they came prepared. "
        "They've got surveyors at the doors and slagcallers watching their backs, and they're mapping something "
        "underneath. I'd give my good hand to see those maps. Dr. Ayer at the Wash Camp in Kargath reads rock "
        "better than any dwarf I know, and she can read a map off a rock face. Kill the Shadowforge Diggers, take "
        "the survey notes off the Shadowforge Slagcallers, and carry them to Dr. Ayer.",
        [k("Shadowforge Digger", 8, BN), fetch("bdq_survey_notes", 3, "Shadowforge Survey Notes")],
        "The slagcallers stand back from the diggers, so go for them before they've set the ground on fire.",
        "These depths are wrong for a dwarven dig. They're measuring a hollow under the hollow, and they've "
        "underlined the same word every time: vault.",
        zone=BN, turn_in_npc_id=AYER, requires_quests=["bdq_the_doors_opened"]))
    a(Q("bdq_awakened_sentries", "Awakened Sentries", WARLORD, 38, 39, "Stonebreaker's",
        "Kargath held this canyon against the Dark Irons and the ogres for years, and I knew both of those enemies "
        "well. Stone that gets up and walks is new. The dig's sentries were statues the dwarves dug round for "
        "twenty years, and now they patrol the quarry like they never stopped. My grunts can't dent them with an "
        "axe. Go up to the dig and break every Awakened Stone Sentry up there, and bring me back proof they can fall.",
        [k("Awakened Stone Sentry", 8, BN)],
        "Hit them where the stone's already cracked, because every one of them has a seam somewhere.",
        "So they break like any other rock if you hit them hard enough. My grunts will sleep better knowing that, and so will I."))
    a(Q("bdq_slot_canyon_rattlers", "Slot Canyon Rattlers", CAL, 37, 38, "Canyonrunner's",
        "Back home I used to run trips through the slot canyons near Page, and the rule was always to watch the "
        "sky, because a storm twenty miles off can fill a slot in a minute. These canyons are the same rock and the "
        "same shape, only somebody's filled them with rattlesnakes the size of a man's leg. My clients are orcs now "
        "and they won't go in. That's a shame, because there's water at the heart of the slots. Go into the Slot "
        "Canyons, find the pool at the heart of them, and kill the Slot Canyon Rattlers on the way.",
        [explore(SLOT_HEART, "The heart of the slot canyons", BN), k("Slot Canyon Rattler", 8, BN)],
        "Go in from the road side and keep to the middle slot, and if you hear rain, don't wait to climb.",
        "Still a pool in there, and still clean? That's the best news I've had since I got here. I'm running a "
        "water trip next week."))
    a(Q("bdq_cougar_country", "Cougar Country", KODO, 37, 38, "Kodo-Herder's",
        "Something's been taking my kodos out of the canyons at night, and it isn't the slot canyons this time. "
        "It's the cougars. They came through with the new cliffs, they're bigger than any cat in Durotar, and they "
        "drop on a kodo's back from the rocks before it knows they're there. I've lost two this month and I "
        "can't spare a third. Go out into the slot canyons and kill the Canyon Cougars hunting there.",
        [k("Canyon Cougar", 8, BN)],
        "They don't wait on the ground. Look up at the ledges before you walk under them.",
        "The herd slept through last night without a single bellow. That's worth more to me than the kodos you "
        "saved, and it's worth a lot."))
    a(Q("bdq_dust_devils", "Dust Devils", RIDER, 38, 39, "Windcutter's",
        "When it storms over the slot canyons, the sand gets up and walks. The goblins call them dust devils, and "
        "they've knocked two of my wyverns out of the sky this month. A wyvern can fly through a sandstorm. It "
        "can't fly through a sandstorm that's trying to grab it. Go out where the canyons meet the flats and put "
        "down the Flash-Flood Dust Devils before they catch another rider.",
        [k("Flash-Flood Dust Devil", 8, BN)],
        "They come apart when they're hit hard enough, so keep hitting until the sand stays down.",
        "Clear sky over the canyons this morning, and my riders went up without arguing. That doesn't happen "
        "often round here."))
    a(Q("bdq_reading_the_rock", "Reading the Rock", AYER, 37, 38, "Fieldworker's",
        "Twenty years I mapped the Navajo Sandstone out of Moab, and now it's sitting on top of rock that's a "
        "completely different age, with no contact zone between them. That shouldn't be possible, and I want to "
        "see the places where it's most impossible. There are two of them: the heart of the slot canyons, and the "
        "buttes south-east of the statues. Nobody else in Kargath will understand what they're looking at. Go and "
        "look anyway, and tell me how the stripes meet the red at each.",
        [explore(SLOT_HEART, "The heart of the slot canyons", BN), explore(BUTTES, "The buttes", BN)],
        "Look at where the stripes stop. That's the line I want described.",
        "A clean line both times, like the stripes were laid down yesterday on top of rock a hundred million years "
        "older. I'm going to need a bigger notebook."))
    a(Q("bdq_basilisk_crystals", "Basilisk Crystals", WORKS, 38, 39, "Crystalcutter's",
        "The basilisks out by the buttes grow crystals on their backs, and the crystals are harder than anything I "
        "can smelt. Set one in a drill bit and it'll go through granite like butter. Kargath's walls are cut "
        "straight into the canyon, and I could use bits that don't snap every second day. My father dug the first "
        "cellar under this town with a pick and a bad temper. Bring me the crystals off the Redstone Basilisks "
        "round the buttes.",
        [fetch("bdq_basilisk_crystal", 6, "Basilisk Crystals")],
        "Don't meet their eyes. That's not a joke. Grunts have come back stiff for a day.",
        "Look at the edge on this one. I'll have new bits cut by tomorrow, and the cellar will be twice as deep "
        "by spring."))
    a(Q("bdq_scorpid_tail_supper", "Scorpid Tail Supper", FISH, 38, 39, "Campfire",
        "My granddad used to say that anything with a shell is a lobster if you cook it right. The butte scorpids "
        "out east have tails as thick as my arm, and once you cut the sting off, the meat's sweet as anything. The "
        "Wash Camp's been eating beans for a month and folks are getting mean. A good fire and a big supper would "
        "fix that faster than anything. Bring me the tails off the Butte Scorpids out by the buttes.",
        [fetch("bdq_scorpid_tail", 6, "Butte Scorpid Tails")],
        "Mind the sting when you cut it off, because it still works for a while after it's off.",
        "Now that's a supper. Bring your appetite tonight, because I'm cooking every one of these on a hot rock."))
    a(Q("bdq_firebloom_for_the_burns", "Firebloom for the Burns", HERBS, 38, 39, "Burnsalve",
        "Half the grunts on the wall have sunburns that'd make a lobster blush, and the other half have burns from "
        "the Shadowforge's slag. Firebloom draws the heat out of a burn better than aloe ever did back home. It "
        "grows all over the Badlands if you know where to look, mostly in the cracks along the red ground. I'd go "
        "myself, but somebody's got to mind the camp's medicine. Gather firebloom out on the flats and bring it "
        "back to me.",
        [gather("herb_firebloom", 8, "Firebloom gathered")],
        "It's a little red flower that looks like it's on fire. You'll know it when you see it.",
        "That's enough to coat every grunt on the wall. They'll smell like flowers, but they'll stop whining."))
    a(Q("bdq_timber_from_the_canyon", "Timber From the Canyon", WOOD, 37, 38, "Canyonwright",
        "Every board in Kargath came a long way, and the wyverns are tired of carrying them. The bloodroot that "
        "grows in the canyon cracks is twisted and ugly, but it's hard as iron and it doesn't rot. My master taught "
        "me never to waste a stick of wood, and I've never had to take that so seriously. The town needs new "
        "shutters before the next sandstorm. Cut bloodroot out in the Badlands and bring the wood back to me.",
        [gather("wood_bloodroot_stump", 8, "Bloodroot cut")],
        "Look for the stumps in the cracks of the red rock. They're stubborn, so bring a sharp axe.",
        "Twisted, but sound. These'll be shutters by the end of the week, and they'll outlast the walls."))
    a(Q("bdq_the_dustbelch", "The Dustbelch", WARLORD, 39, 40, "Mound-Breaker's",
        "The Dustbelch ogres have held the mounds north-east of the canyons longer than Kargath's stood. We had an "
        "understanding: they stayed on their mounds and we stayed out of their way. Since the doubling they've "
        "lost half their hunting ground to the new cliffs, and now they raid our caravans to make up for it. I "
        "don't blame them, but I won't feed them either. Go to the Dustbelch Mounds and kill the Dustbelch Ogres "
        "and the Dustbelch Maulers.",
        [k("Dustbelch Ogre", 10, BN), k("Dustbelch Mauler", 6, BN)],
        "Their mounds are up the north-east road. You'll hear them before you see them, and you'll smell them "
        "before you hear them.",
        "That'll keep them on their mounds for a season. My scouts say there's a warren under the mounds, though, "
        "and the worst of them live down there."))
    a(Q("bdq_dustbelch_brutes", "Dustbelch Brutes", SCOUTMASTER, 40, 41, "Brute-Breaker's",
        "The ogres you killed on the mounds were the ones with sense. The brutes are the ones without, and they "
        "guard the way down into the Dustbelch Grotto. One of them threw a scout of mine clean over a wall last "
        "week. She lived, but she won't go back. Before anybody goes down into that warren, the brutes at the door "
        "have to go. Kill the Dustbelch Brutes on the mounds, near the mouth of the grotto.",
        [k("Dustbelch Brute", 8, BN)],
        "They're slower than they look, but not by much. Don't let one get its hands on you.",
        "The door's open. Now somebody's got to go through it, and I've got a feeling it'll be you.",
        nxt="bdq_into_the_grotto"))
    a(Q("bdq_into_the_grotto", "Into the Grotto", SCOUTMASTER, 41, 41, "Warren-Breaker's",
        "Under the Dustbelch Mounds the ogres dug two great hollows, one on top of the other, joined by a neck of "
        "rock so tight they have to squeeze through it. The bottom one is a brawling pit, run by a pit fighter "
        "called Urg, and behind that's the chieftain's den. The chieftain is one ogre with two heads, Krog and "
        "Vagga, and they argue about everything but raiding us. Every raid this year started in that den. Go "
        "down into the Dustbelch Grotto, put Brawlmaster Urg down, and finish Krog and Vagga, the Two Heads.",
        [boss("Brawlmaster Urg", GROTTO), boss("Krog and Vagga, the Two Heads", GROTTO)],
        "Take a party. The pit's ringed with ogres who'll want to watch, and then join in.",
        "So you got both heads. The Dustbelch will be arguing over who's in charge for a year, and they won't have time "
        "to raid anyone.", requires_quests=["bdq_dustbelch_brutes"]))
    a(Q("bdq_gorlash", "Gorlash", KODO, 40, 40, "Herdguard",
        "One of the ogres down in the Dustbelch Grotto is called Gorlash, and he's eaten four of my kodos. Not "
        "killed, eaten, the whole kodo in one sitting, and he left the bones on my fence as a joke. The scouts say "
        "he sits in the feasting hall at the top of the warren and never leaves the fire. I've never wanted to "
        "kill anything as much as I want to kill that ogre. Go down into the Dustbelch Grotto and finish Gorlash "
        "the Glutton.",
        [boss("Gorlash the Glutton", GROTTO)],
        "He's in the upper hall, past the neck. He'll be eating. He's always eating.",
        "He's finished, then. Now go and get yourself something to eat. I can't, because I keep thinking about my kodos."))
    a(Q("bdq_the_first_statues", "The First Statues", PRIYA, 39, 40, "Field-Assistant's",
        "Dr. Ayer sent me out here to map the statues, but every time I come back to one it's moved. They're not "
        "statues, or not only statues. They were travellers, mostly animals and troggs, and a couple of people, "
        "and something turned them to stone and set them up out here in rows. Some of them still walk. Go and look "
        "at the first statues south of the mounds, and put down the Petrified Wanderers that won't stay still.",
        [explore(FIRST_STATUES, "The first statues", BN), k("Petrified Wanderer", 6, BN)],
        "Count the rows if you can, because I've lost count every time they move.",
        "In rows, then, like somebody's filing them. I'll tell Dr. Ayer, and she'll want to know who's doing the "
        "filing.", zone=BN, nxt="bdq_the_keepers"))
    a(Q("bdq_the_keepers", "The Keepers", AYER, 40, 41, "Cataloguer's",
        "Priya's right, and I hate it. Something walked up out of Uldaman when the doors opened, and it's been "
        "turning everything it can't account for into stone. The orcs call them keepers. They carry tablets, and "
        "they write on them while they work. I need to read one of those tablets. Kill the Titan Stone Keepers and "
        "each Keeper's Stone Sentry at the first statues, and bring me back the tablet fragments they carry.",
        [k("Titan Stone Keeper", 6, BN), k("Keeper's Stone Sentry", 6, BN),
         fetch("bdq_tablet_fragment", 3, "Keeper's Tablet Fragments")],
        "Don't let them shine that light on you for long. It slows you down, and then it stops you.",
        "This is a list of animals: a hyena, a buzzard, a crag lizard. Then a coyote, a mule deer, a "
        "javelina. Half of them are from home, and I don't like what that means.",
        requires_quests=["bdq_the_first_statues"]))

    # =================================================================== ULDAMAN (40-45)
    a(Q("bdq_revelosh", "Revelosh", SCOUTMASTER, 40, 40, "Oraclebane",
        "Every trogg that's come up out of the dig answers to one old oracle, Revelosh. My scouts have heard him "
        "drumming under the ground at night, and so have I. He holds the warrens on the west side of the "
        "Excavation, inside Uldaman, and he calls the lightning down through the rock. As long as he's alive, the "
        "troggs will keep coming up. Take a party into Uldaman and put an end to Revelosh.",
        [boss("Revelosh", ULD)],
        "Go in through the titan doors and take the west way at the dig face, where you'll hear the drums.",
        "The trogg runs have gone quiet. Without him calling them up, the rest are staying down in the dark "
        "where they belong.", requires_quests=["bdq_the_trogg_runs"]))
    a(Q("bdq_galgann_firehammer", "Galgann Firehammer", WORKS, 41, 41, "Forgebreaker's",
        "The Shadowforge have set up a forge in the east cut of the Excavation, and they're stripping the vault's "
        "metal faster than any miner I've ever seen. It's iron like nothing I've ever worked, and they're carrying "
        "it off to their masters by the cartload. Their foreman's called Galgann Firehammer, and he works that "
        "forge from dawn to dusk. Every bar he smelts is a bar that'll be swung at us one day. Go into Uldaman's "
        "east cut and end Galgann Firehammer.",
        [boss("Galgann Firehammer", ULD)],
        "Watch the anvil, because anybody who's stood too close to it comes away branded.",
        "Bring me a scrap of that metal next time you're in there. I'd love to see what it does under my hammer."))
    a(Q("bdq_ironaya", "Ironaya", WARLORD, 42, 42, "Stairbreaker's",
        "At the top of the Excavation there's a sealed stair, and in front of it stands the first thing in Uldaman "
        "that woke. I've sent grunts up to it, and they came back on stretchers. The League calls her Ironaya. She hasn't let anything past her since the doors opened, not the "
        "troggs and not the Dark Irons. Dr. Ayer says everything the keepers carry out of the vault comes up that "
        "stair. Go into Uldaman, get past the Long Gallery, and bring Ironaya down.",
        [boss("Ironaya", ULD)],
        "She calls the custodians out of the walls when she's pressed. Break them before they swarm you.",
        "Then the stair's open, and we can see what she was guarding. Dr. Ayer's already packed a lantern.",
        nxt="bdq_the_hall_of_records"))
    a(Q("bdq_the_hall_of_records", "The Hall of Records", AYER, 43, 44, "Archivist's",
        "Under the sealed stair there's a hall of stone tablets, hundreds of them, and the keepers are still "
        "writing on them. The oldest ones describe this world. The newest ones describe somewhere with one moon, "
        "and I've read enough of them now to know which world that is. A glassy sentinel guards the galleries, "
        "and there's a thing in the Reading Room that never stops writing. Go down into the Hall of Records, put "
        "down The Obsidian Sentinel, and stop The Archivist before it writes anything else.",
        [boss("The Obsidian Sentinel", HALL), boss("The Archivist", HALL)],
        "If it starts writing your name, don't let it finish.",
        "I won't ask what it was writing. I've got a feeling I already know, and I'd rather not be right.",
        requires_quests=["bdq_ironaya"]))
    a(Q("bdq_archaedas", "Archaedas", WARLORD, 45, 45, "Vaultbreaker's",
        "Every keeper walking the Badlands reports to one master, down in the Chamber of Khaz'mul at the bottom of "
        "Uldaman. The tablets call him Archaedas, and they say he woke the rest. As long as he's sending them out, "
        "they'll keep coming, and they'll keep turning my scouts to stone. Dr. Ayer wants him studied, and I want "
        "him broken. We've agreed to disagree. Take your strongest party to the bottom of Uldaman and bring "
        "Archaedas down.",
        [boss("Archaedas", HALL)],
        "He wakes the vault when he's pressed. Expect everything in that chamber to stand up.",
        "So he's broken at last. Dr. Ayer says the keepers out on the flats may never notice he's gone, so my scouts will keep "
        "their distance from the statues anyway.", requires_quests=["bdq_the_hall_of_records"]))

    # =================================================================== BADLANDS SOUTH (41-47)
    a(Q("bdq_the_east_road", "The East Road", EAST_GUARD, 41, 42, "Eastwatch",
        "The east road goes down into the south half, past the hoodoos and on to the dragon bones. The ridge "
        "hyenas hunt it in packs, and the vultures follow the hyenas the way they do up north. Down there the "
        "hyenas are bigger, and the vultures are braver. I lost a runner on that road last month. Go down the east "
        "road and kill the Ridge Huntresses and the Badlands Vultures that work it.",
        [k("Ridge Huntress", 8, BS), k("Badlands Vulture", 8, BS)],
        "The road splits past the hoodoos. Stay on the east fork until you've cleared it.",
        "A runner came up from the south this morning without a scratch on her. That's the first one in a month."))
    a(Q("bdq_supplies_for_the_bone_reader", "Supplies for the Bone Reader", CRIER, 41, 41, "Bonecart",
        "There's a woman out past the east gate digging up bones, and not the dragon kind. She says they're older "
        "than dragons, and she's been out there a week on one waterskin. Mum says I can't go past the gate, so you "
        "get to carry her the supplies instead. She's by the Kargath road in the south half, where the rock split "
        "open. Take her this pack and tell her the town says hello.",
        [deliver("bdq_bone_reader_supplies", "The supplies delivered to Dr. Okafor")],
        "She's the only person out there with a brush instead of a sword. You'll spot her.",
        "Water, beans and fresh brushes? You're a lifesaver, and so is that kid at the gate. Now come and look at "
        "this before you go.",
        turn_in_npc_id=BONES,
        grant_items=carry("bdq_bone_reader_supplies", "Pack of Supplies", "A canvas pack with three waterskins, a "
                          "bag of beans and a bundle of soft brushes tied with string.")))
    a(Q("bdq_the_dinosaur", "The Dinosaur", BONES, 41, 42, "Fossil-Hunter's",
        "When the two deserts landed on top of each other, the rock split open right here and showed me something "
        "I'd have spent my whole career looking for back home. It's an allosaur, nearly complete, lying in the "
        "Morrison Formation like it went to sleep. The hoodoo lizards have decided the skeleton's a good place to "
        "nest, and they don't like me brushing round their eggs. Clear the Hoodoo Lizards off the site so I can "
        "work. Then come back and help me see what else the rock has to show us.",
        [k("Hoodoo Lizard", 8, BS)],
        "They're on the bones and in the rocks round the site. Don't step on the skeleton.",
        "Look at that skull. A hundred and fifty million years old, and I can finally get a brush on it. Kargath "
        "should know it has a dinosaur.", zone=BS))
    a(Q("bdq_hoodoo_hides", "Hoodoo Hides", HIDE, 42, 43, "Bandhide",
        "The basilisks down in the hoodoo fields have stripes on their hides, red and cream, the same as the "
        "hoodoos they live among. I've never seen a hide like it. A cloak of that would hide you anywhere in the "
        "south half. The scouts asked me for one each, and I said I'd see. Bring me the hides off the Hoodoo "
        "Basilisks.",
        [fetch("bdq_hoodoo_hide", 6, "Hoodoo Basilisk Hides")],
        "Same as the ones up north. Don't meet their eyes.",
        "Look at those stripes. The scouts are going to be impossible to find, and I'm going to be impossible to "
        "live with."))
    a(Q("bdq_hoodoo_rumblers", "Hoodoo Rumblers", CAL, 42, 43, "Hoodoo-Walker's",
        "Back in Bryce Canyon the hoodoos stood still, and that was the whole point of them. Down in the south half "
        "some of them get up and walk. They're rock elementals that've grown into the hoodoos, and they come apart "
        "and put themselves back together when you're not looking. I was going to run walking tours through the "
        "fields, and now I'll settle for running. Go into the Hoodoo Fields and break the Hoodoo Rumblers.",
        [explore(HOODOO_HEART, "The heart of the hoodoo fields", BS), k("Hoodoo Rumbler", 8, BS)],
        "The real hoodoos don't move. If one does, hit it.",
        "The ones that should be standing are still standing. I'll put up a sign saying the hoodoos that move aren't part of the tour."))
    a(Q("bdq_the_scorpid_wash", "The Scorpid Wash", HERBS, 42, 43, "Washwarden's",
        "North of the hoodoos there's a dry wash, and it's crawling with scorpids bigger than the ones on the "
        "Kargath road. They've taken over the best sage patch in the Badlands. Sage was the first thing I "
        "recognised when I got here, and I'm not giving it up to a bug. Every one of those scorpids is sitting on "
        "something I need. Go into the Scorpid Wash and kill the Wash Scorpids.",
        [k("Wash Scorpid", 10, BS)],
        "They bury themselves in the gravel, so if the ground moves, don't wait to step back.",
        "The sage is mine again. I'll pick it this week, and the camp will smell like home."))
    a(Q("bdq_carrion_and_dust", "Carrion and Dust", RIDER, 43, 44, "Skyclearer's",
        "The wash has its own dust devils, and the carrion vultures fly with them, picking off whatever the storm "
        "knocks down. One of my riders went down in the wash last week. She walked out, but her wyvern didn't. I've "
        "flown this route for six years, and it's never been this bad. Clear the sky over the Scorpid Wash of "
        "Carrion Vultures and the Wash Dust Devils they follow.",
        [k("Carrion Vulture", 8, BS), k("Wash Dust Devil", 6, BS)],
        "Kill the dust devils first. The vultures won't fly without them.",
        "Clear sky over the wash this morning. My riders are already arguing about who gets the south route."))
    a(Q("bdq_angor_fortress", "Angor Fortress", SPY, 44, 45, "Gatecrasher's",
        "The Shadowforge have held Angor Fortress since before the Integration, and it was always a thorn in "
        "Kargath's side. Since the doors opened in the dig, it's become their staging post. Everything they strip "
        "out of Uldaman comes through here on its way east. I've been lying in this ditch for a week counting "
        "carts, and there are too many. Go to Angor's gate, see the walls for yourself, and kill the Shadowforge "
        "Warriors holding it.",
        [explore(ANGOR_GATE, "Angor's gate", BS), k("Shadowforge Warrior", 10, BS)],
        "Stay clear of the gate itself and come at them round the side, where the wall's fallen.",
        "So now you've seen it. The Warlord will want to hear this from someone who's been close, and that's "
        "you.", zone=BS))
    a(Q("bdq_ambushers_in_the_rocks", "Ambushers in the Rocks", SPY, 44, 45, "Shadowcatcher's",
        "Every time I move to a new hiding place, I find a Shadowforge ambusher already there. They've been "
        "watching me watch them, and I don't like it at all. They hide in the rocks round the fortress and pick "
        "off anybody who comes close. One of them put a knife in my scouting partner last month. Clear out the "
        "Shadowforge Ambushers round Angor, and I'll get back to counting.",
        [k("Shadowforge Ambusher", 8, BS)],
        "They stay in the shadows of the rocks, so throw a stone in before you've walked in after it.",
        "My new hiding place is mine for once, and I've counted three more carts already.", zone=BS))
    a(Q("bdq_the_wardens_of_angor", "The Wardens of Angor", EAST_GUARD, 45, 46, "Wardbreaker's",
        "The scout at Angor says the fortress is held by wardens and flame keepers, and that the wardens are the "
        "ones who give the orders. Break the wardens and the rest scatter. The Warlord wants the fortress kept "
        "quiet, not taken, because we can't hold it. A quiet fortress is a fortress that isn't sending carts east. "
        "Go into Angor and kill the Angor Wardens and the Shadowforge Flame Keepers.",
        [k("Angor Warden", 6, BS), k("Shadowforge Flame Keeper", 6, BS)],
        "The flame keepers stand behind the wardens. Get past the wardens and they won't last long.",
        "Angor's gone quiet. They'll send more, but it'll take them a season, and we'll be ready."))
    a(Q("bdq_the_catalogue_ground", "The Catalogue Ground", STONE_WIFE, 44, 45, "Waiting",
        "My husband walked out here a month ago to look for water, and the keepers found him first. He's the third "
        "statue in the second row, with his hat still on and his hand up like he's waving. I come out every day "
        "and stand by him. The keepers walk right past me, because I'm not the one they're looking for. Go and "
        "walk the rows of the catalogue ground and put down the Petrified Husks that walk them. Some of them "
        "aren't people anymore, and they don't stop when you ask.",
        [explore(CATALOGUE, "The rows of the catalogue ground", BS), k("Petrified Husk", 8, BS)],
        "Don't touch the ones standing still. One of them is Hank.",
        "Hank's still waving. I told him you came by, and I like to think he heard me.", zone=BS,
        nxt="bdq_the_keepers_lens"))
    a(Q("bdq_the_keepers_lens", "The Keeper's Lens", STONE_WIFE, 45, 46, "Lensbearer",
        "Every keeper carries a lens in its chest, a disc of clear stone, and they look through it before they turn "
        "anything to stone. If I had one of those lenses, maybe I could see what they see when they look at Hank. "
        "Maybe I could see how to bring him back. Everybody in Kargath tells me I can't, and I've stopped "
        "listening to them. Bring me lenses from the Catalogue Keepers.",
        [fetch("bdq_keepers_lens", 3, "Keeper's Lenses")],
        "They're on the catalogue ground. They don't stop walking, so you'll have to stop them.",
        "It's cold, and everything I look at through it looks like a list. I'll keep looking anyway, because Hank would.",
        zone=BS, requires_quests=["bdq_the_catalogue_ground"]))
    a(Q("bdq_constructs_on_the_ground", "Constructs on the Ground", CLOTH, 45, 46, "Loomwarden's",
        "My weaving partner went out to the catalogue ground to gather cactus silk and came back on a cart, made of "
        "stone. The keepers there have constructs that do the heavy work, sorting what's been caught and stacking "
        "it in rows. I can't fight them myself. I can make sure somebody who can is well dressed when they do. Go "
        "to the catalogue ground and break the Cataloguing Constructs and the Catalogue Keepers that run them.",
        [k("Cataloguing Construct", 6, BS), k("Catalogue Keeper", 6, BS)],
        "They're slow to sort anything that won't stand still, so keep moving the whole time.",
        "Fewer of them out there now, and fewer rows going up. That's all I wanted."))
    a(Q("bdq_the_scar", "The Scar", EAST_GUARD, 45, 46, "Scarwatch",
        "North-east of the catalogue ground there's a ravine full of old dragon bones that the orcs call the Scar. "
        "The black dragonflight has moved in, and they've got whelps nesting in the ribs. The scouts say the bones "
        "are standing a little straighter every week, which I don't believe, but I don't disbelieve it either. "
        "I want someone to look. Go to the Scar, see the bones for yourself, and kill the Scar Whelps nesting in "
        "them.",
        [explore(SCAR_BONES, "The dragon bones in the Scar", BS), k("Scar Whelp", 8, BS)],
        "Go in along the wash road. It's the only way in that doesn't mean climbing.",
        "Standing straighter, you say? Then the Warlord needs to hear about that cult before the bones get up."))
    a(Q("bdq_the_cult_of_the_scar", "The Cult of the Scar", CAL, 46, 47, "Cultbreaker's",
        "There's a cult camped in the Scar, flamecallers and dragonspawn, and they've dug into the rock under the "
        "dragon bones. I watched them from the rim last week while I was looking for a way down to water. They "
        "chant to the bones every night, and something under the ground chants back. I'm a river guide, not a "
        "soldier, and I know when to turn back. Go down into the Scar and kill the Scar Flamecallers and the Scar "
        "Dragonspawn.",
        [k("Scar Flamecaller", 8, BS), k("Scar Dragonspawn", 6, BS)],
        "The flamecallers stand round the fires. Put the fires out and they'll come to you.",
        "Quieter on the rim already. Whatever's chanting under the ground is still there, mind you."))
    a(Q("bdq_ashvex", "Ashvex", RIDER, 46, 47, "Broodbane",
        "Something under the Scar has been hunting my wyverns at night. It's black and it's big, and it comes up "
        "out of a crack in the ravine floor. The cult calls it Ashvex, Brood of the Scar, and they've been feeding "
        "it. Their flamecaller, Ozrath, keeps a fire in the hollow under the bones and calls it up out of the dark. "
        "Take a party down into the Bone Hollow, put out Flamecaller Ozrath's fire, and kill Ashvex.",
        [boss("Flamecaller Ozrath", HOLLOW), boss("Ashvex, Brood of the Scar", HOLLOW)],
        "The hollow follows a dragon's spine down to its skull. Ashvex sleeps in the skull.",
        "My wyverns went out over the Scar last night and every one of them came back. You've no idea what that "
        "means to a rider."))
    a(Q("bdq_cinderwing", "Cinderwing", KODO, 46, 46, "Chainbreaker's",
        "The cult in the Bone Hollow has a red drake chained in one of the ribs. They call it Cinderwing, and they "
        "burn it every day to feed the fire. I've kept animals my whole life, and I know what a beast that's been "
        "chained too long sounds like. It's past saving. Go down into the Bone Hollow and give Cinderwing a clean "
        "end.",
        [boss("Cinderwing", HOLLOW)],
        "It's in the last rib before the skull. It'll fight you, because it doesn't know any better.",
        "It's done, then. That's the kindest thing anybody's done in that hollow for a long time."))
    a(Q("bdq_drake_scales", "Drake Scales", WORKS, 46, 47, "Scaleforged",
        "The drakes in the Scar have scales harder than anything the Shadowforge are stealing out of Uldaman, and "
        "they've got the advantage of being free. Well, nearly free. A breastplate faced with those scales would "
        "turn a Dark Iron axe. I've wanted to try it ever since the first scale fell out of the sky onto the "
        "market. Bring me scales off the Scar Drakes.",
        [fetch("bdq_drake_scale", 5, "Scar Drake Scales")],
        "Go for the drakes on the ravine floor. The ones in the air will come down when they've heard the fight.",
        "Still warm, every one. I'll have the first plate faced by the end of the week, and you'll get first look."))
    a(Q("bdq_the_gorge_pass", "The Gorge Pass", EAST_GUARD, 46, 47, "Passwarden's",
        "South-west of the hoodoos the Badlands run out at a pass, and past it's the Searing Gorge. The ground "
        "there's black, and Blackrock orcs have started coming through it, scouting our way. Basalt things have "
        "come up out of the rock to meet them. I'd like to know what's on the other side before it comes to us. Go "
        "to the Gorge pass, kill the Blackrock Outrunners scouting it and the Gorge Pass Basalt Elementals, and "
        "look west.",
        [explore(GORGE_PASS, "The Gorge pass", BS), k("Blackrock Outrunner", 6, BS),
         k("Gorge Pass Basalt Elemental", 6, BS)],
        "Take the south-west road out of the hoodoos and keep walking until the ground's turned black.",
        "Black rock and smoke, and the Blackrock coming through it. The Warlord will want to know the Gorge is "
        "awake."))
    a(Q("bdq_a_shadowforge_requisition", "A Shadowforge Requisition", "item:bdq_shadowforge_requisition", 44, 45,
        "Requisitioner's",
        "The iron plate is stamped with the Shadowforge's anvil, and the runes are a requisition. It asks Angor for "
        "more carts, more guards and more slag-pots, for a dig under Uldaman that's going deeper than planned. At "
        "the bottom is a list of names for the work crews. Some of them have been crossed out, and one of them has "
        "been crossed out twice. Somebody in Kargath will want to read this, and the scout-master is the one who'd "
        "know what to do with it.",
        [deliver("bdq_shadowforge_requisition", "The requisition taken to Scout-Master Ruuk")],
        "The scout-master's on the Warlord's Ledge in Kargath. He'll know what it means.",
        "More carts and a deeper dig. They're not leaving, then. I'll send this to the Warlord, and she won't like "
        "it any more than I do.", turn_in_npc_id=SCOUTMASTER))
    # a quest's zone is where its giver stands
    for q in out:
        g = q["giver_npc_id"]
        q["zone"] = BN if g in (ALGAZ_SCOUT, FOREMAN, PRIYA) else BS if g in (BONES, SPY, STONE_WIFE) else \
            BS if g.startswith("item:") else KG
    return out
