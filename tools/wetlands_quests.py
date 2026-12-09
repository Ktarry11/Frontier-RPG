"""
The Wetlands' quests (30-37): Menethil Harbor, Wetlands North, Wetlands South and their two caves. Read by
tools/build_wetlands_quests.py, which holds them to every rule before anything is written. The plan is
claude/wetlands_plan.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: about 30 a zone and more, about 70% given in the town, nobody giving more than four, first
person, five sentences and up, no escorts, chains in and out, a drop-started quest.

THE THREADS:
  THE DRAGONMAW. Envoy Garrak walked out of Grim Batol and Thrall sent him back to talk the rest home. The Watch, then
    the Angerfang Camp, Mokra hiding on the flats with the names of the ones who'd come, the flamebinders who brand
    anyone who tries, and the push on the camp; the Drowned Pens and Grukhar; Grim Batol's door.
  THE REDS. Loose since the water drowned their pens: the nesting isles, Chainscale still chained in the last cell,
    and Kaelthrasa, the brood mother, on the Breeding Floor.
  THE BAYOU FAMILIES. Odile's landing, Thibault's channels, Josette's medicine, old Ambrose and his paddle, Etienne who
    went into the deeps.
  THE OLD WETLANDS. The Bluegills in the bay, the Mosshide in the fen, the raptors on the road, Dun Modr's Dark Irons
    and what they're digging for, and the ooze coming up under Thelgen Rock.

OUT OF THE ZONE: a letter up to Hammerfall, and the Dun Algaz pass east toward the Badlands.

GUARDS: no hidden door or seller is named or pointed at; nothing hints at who caused the Integration; no rare has a
quest built round it.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

MH, WN, WS = "menethil_harbor", "wetlands_north", "wetlands_south"
THELGEN, PENS = "thelgen_rock", "the_drowned_pens"

# ---- Menethil (the hub)
HARBOURMASTER, DOCKHAND, CAPTAIN, CRIER = "mh_harbourmaster", "mh_dockhand", "mh_captain", "mh_crier"
JOSETTE, AMBROSE, ENVOY, GRUNT = "mh_josette", "mh_old_ambrose", "mh_envoy", "mh_grunt"
EAST_GUARD, SOUTH_GUARD, CELESTE, GORIN, WENNA = "mh_east_guard", "mh_south_guard", "pt_mh_fish", "pt_mh_works", \
    "pt_mh_herbs"
HUB_GIVERS = {HARBOURMASTER, DOCKHAND, CAPTAIN, CRIER, JOSETTE, AMBROSE, ENVOY, GRUNT, EAST_GUARD, SOUTH_GUARD,
              CELESTE, GORIN, WENNA}
# ---- out in the zones
HILDA, VARRA, LUCIEN = "wn_span_warden", "wn_modr_scout", "wn_fen_trapper"
ODILE, THIBAULT, MOKRA, GRAZ = "ws_odile", "ws_thibault", "ws_defector", "ws_pens_watcher"
# ---- out of the zone
GATHROK = "hammerfall_commander"

#: every quest pays Orgrimmar (the envoy's people and the Horde's interest in the Dragonmaw carry the zone)
FACTION_BY_GIVER = {g: "orgrimmar" for g in HUB_GIVERS | {HILDA, VARRA, LUCIEN, ODILE, THIBAULT, MOKRA, GRAZ}}

# ---- places (each one is checked walkable from its map's way in)
SPAN_FOOT, MODR_GATE, TOMB, CREEP_EDGE = (150, 14), (158, 40), (130, 70), (100, 146)
LANDING, FLATS_REEDS, DEEPS_HUMMOCK, BATOL_DOOR, ALGAZ = (40, 64), (118, 26), (66, 116), (176, 56), (188, 150)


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
    "Bluegill Oracle": [("wlq_tide_charm", "Bluegill Tide-Charm", "A knot of shells, fish bone and kelp on a cord. "
                         "It's wet, and it stays wet however long you leave it in the sun.")],
    "Bluegill Murloc": [("wlq_waterlogged_crate", "Waterlogged Crate", "A small harbour crate stamped with Menethil's "
                         "anchor. Something's chewed the corners, and it sloshes.")],
    "Bluegill Tidehunter": [("wlq_cypress_paddle", "Carved Cypress Paddle", "A paddle of pale cypress with a heron "
                             "burned into the blade and the initials A.L. under it.", 0.3)],
    "Wetlands Crocolisk": [("wlq_croc_hide", "Crocolisk Hide", "A thick green hide, ridged down the back. Lucien wants "
                            "them whole and not too cut up.")],
    "Dun Modr Squatter": [("wlq_survey_plate", "Dark Iron Survey Plate", "A thin iron plate scratched with a map: a "
                           "shaft, a fork, and a mark at the end of the eastern line.", 0.6)],
    "Creep Gator": [("wlq_gator_tail", "Creep Gator Tail", "A heavy length of alligator tail, the best meat on the "
                     "animal if Celeste is to be believed.")],
    "Bayou Heron": [("wlq_heron_plume", "Heron Plume", "A long grey-blue plume, light as nothing. Thibault ties his "
                     "fishing flies with them.")],
    "Black Water Lurker": [("wlq_lurker_bile", "Lurker Bile", "A stoppered gourd of bitter green bile. Josette swears "
                            "it does more good than it smells like.")],
    "Dragonmaw Flamebinder": [("wlq_muster_roll", "Dragonmaw Muster Roll", "A strip of hide with names burned into "
                               "it in orcish, some of them crossed through with a hot brand.", 0.4)],
    "Alligator Snapper": [("wlq_snapper_meat", "Snapper Meat", "A slab of dark turtle meat, wrapped in a cypress "
                           "leaf to keep it cool.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Dragonmaw Netter": [("wlq_dragonmaw_order", "A Dragonmaw Order", "Orders in orcish, sealed with a red dragon's "
                          "claw pressed into wax. Somebody at the Horde's post in Menethil will want to read this.",
                          0.10)],
}
STARTER_IDS = {"wlq_dragonmaw_order": "wlq_a_dragonmaw_order"}
FACTION_BY_STARTER = {"wlq_a_dragonmaw_order": "orgrimmar"}

_cyc = [71]


def _fits(r, prefix, lo, hi):
    import build_wetlands_quests as B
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


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, nxt=None, zone=MH, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 71
    out = []
    a = out.append

    # =================================================================== WETLANDS NORTH (30-33)
    a(Q("wlq_word_from_the_span", "Word From the Span", HILDA, 30, 30, "Ropewarden's",
        "You came over my bridge, so you've seen what's left of it. The middle of the Thandol Span fell into the "
        "gorge the day the world changed, and every plank you walked on since is rope and timber I put there myself. "
        "Captain Halloran in Menethil pays me to keep it up, and she hasn't had a report from me since the spring "
        "floods. My brother built half the old span, and I'd like to think he'd be proud of the half I built. Carry "
        "my report down the road to the captain at the keep, would you? The road runs west to the harbour, and it's "
        "dry enough for now.",
        [deliver("wlq_span_report", "Span report delivered to Captain Halloran")],
        "It's all in there: what's holding, what's rotting, and what I need. Don't let her skip the last page.",
        "Hilda's still holding that bridge together with her own two hands, and I'm glad of it. This list is long, but I'd rather "
        "pay for rope than lose the only way north.",
        zone=WN, turn_in_npc_id=CAPTAIN,
        grant_items=carry("wlq_span_report", "Hilda's Span Report", "A bundle of damp pages tied with rope, every "
                          "one of them a list of what the Thandol Span needs.")))
    a(Q("wlq_the_raptor_road", "The Raptor Road", EAST_GUARD, 30, 31, "Gatewatch",
        "Every cart that comes down from the span has raptors after it by the time it reaches my gate. The road "
        "floods, the carts slow down, and the raptors out of Sundown Marsh have worked out that a slow cart is an "
        "easy dinner. Last week they took a mule and very nearly the carter. I've stood this gate eleven years, and "
        "the raptors never used to come this close. Thin out the Wetlands Raptors on the road and the Sundown "
        "Rippers that lead them, and the carters might start trusting the road again.",
        [k("Wetlands Raptor", 10, WN), k("Sundown Ripper", 6, WN)],
        "The rippers are the ones with the red crests. Drop those and the rest won't be half so brave.",
        "Wat came through this morning with a full cart and both mules, and he was whistling. You don't know how "
        "long it's been since I heard a carter whistle on this road."))
    a(Q("wlq_gnawed_nets", "Gnawed Nets", DOCKHAND, 30, 31, "Netmender's",
        "Every net on this pier has a hole in it, and every hole has teeth marks round the edge. It's the Bluegills, "
        "the murlocs up along Baradin Shore. They swim in at night, chew through whatever we've left in the water, "
        "and take the catch. My wife brings my dinner out here because I can't leave these nets long enough to go "
        "home for it. Go up the shore to their huts and kill enough Bluegill Murlocs and Bluegill Tidehunters that "
        "they think twice about my pier.",
        [k("Bluegill Murloc", 10, WN), k("Bluegill Tidehunter", 6, WN)],
        "Their huts are up the shore north of the harbour, on stilts in the shallows. You'll hear them before you "
        "see them.",
        "Not a single new hole last night. Agnes says I can come home for supper now, so I'll have to find another "
        "excuse."))
    a(Q("wlq_salvage_from_the_bay", "Salvage From the Bay", DOCKHAND, 30, 31, "Salvager's",
        "When the water came up, half the harbour's stores went into the bay, crates and all. The Bluegills have "
        "been diving for them ever since and hauling them back to their huts like treasure. Most of it's salt "
        "fish and nails, but it's our salt fish and our nails. The harbourmaster's ledger says we're short on "
        "everything, and he blames me for it. Take back the waterlogged crates the Bluegill Murlocs are hoarding up "
        "the shore.",
        [fetch("wlq_waterlogged_crate", 6, "Waterlogged Crates recovered")],
        "They'll have the anchor stamped on the lid. Don't bother with anything that isn't ours.",
        "Salt fish, nails, and a crate of candles that somehow stayed dry. Brannoc can stop shouting at me now."))
    a(Q("wlq_the_tide_charms", "The Tide-Charms", HARBOURMASTER, 31, 32, "Harbourmaster's",
        "My piers used to sit a good six feet above high tide, and now high tide comes up through the planks twice "
        "a day. Some of that's the new water, and some of it's the Bluegill oracles. They wear charms of shell and "
        "kelp, and when they chant over them the tide in the bay comes up higher than it has any right to. I've "
        "been harbourmaster here for thirty years, and I've never seen the sea take orders before. Bring me the "
        "charms off the Bluegill Oracles so I can see what we're dealing with.",
        [fetch("wlq_tide_charm", 6, "Bluegill Tide-Charms")],
        "The oracles keep to the middle of the huts, behind the others. They'll start chanting the moment they see you.",
        "These are still wet, and they've been in your pack all day. I'll lock them in the office and see if the "
        "tide minds.", nxt="wlq_whats_under_thelgen"))
    a(Q("wlq_crocolisk_hides", "Crocolisk Hides", LUCIEN, 30, 31, "Trapper's",
        "Up here the crocolisks are the closest thing to a gator, and they're just as mean about my traps. They "
        "follow the line every morning and eat whatever I've caught before I can get to it. A good hide sells for "
        "plenty in Menethil, though, so I figure they owe me. Back home in Terrebonne my daddy paid our rent in "
        "gator hides for twenty years. Bring me the hides off the Wetlands Crocolisks along the shore and the fen.",
        [fetch("wlq_croc_hide", 6, "Crocolisk Hides")],
        "Go for the soft side under the jaw. It'll save the hide, and it might save your arm.",
        "Those are clean hides, cleaner than mine mostly. Tanner Holloway's going to think I've been practising."))
    a(Q("wlq_mosshide_raiders", "The Mosshide", CAPTAIN, 31, 32, "Keepguard",
        "The Mosshide gnolls have taken the dry ground in the middle of the fen, and they raid the road every time a "
        "cart goes by. My garrison used to ride them down in an afternoon. Now the fen's twice the size it was, the "
        "horses won't go into it, and I've got half the soldiers I had. It's hard to hold a keep and a road with a "
        "town's worth of guards. Go into the fen and kill the Mosshide Gnolls and the Mosshide Mystics who keep "
        "them coming.",
        [k("Mosshide Gnoll", 10, WN), k("Mosshide Mystic", 6, WN)],
        "Kill the mystics first if you can. Without them the rest won't know what to do.",
        "The carters are saying the fen's gone quiet. It won't stay quiet, but I'll take a quiet month when I can "
        "get one."))
    a(Q("wlq_fen_fever", "Fen Fever", JOSETTE, 31, 32, "Fenmender's",
        "Half the children on the Drowned Row are down with fen fever, and it's the mosquitoes that carry it. Back in "
        "Houma I'd have had a pharmacy down the street. Here I've got liferoot, which grows wild in the wet ground up "
        "north, and it brings the fever down if you steep it long enough. My grandmother taught me that before I "
        "ever went to nursing school, and I didn't think I'd ever need it. Gather me liferoot from the fen, and "
        "please wear long sleeves out there.",
        [gather("herb_liferoot", 8, "Liferoot gathered")],
        "Look for it on the wet banks round the pools. If you're an herbalist you'll know it by the red stems.",
        "That's enough for every child on the Row and a few of the parents too. Mawmaw's going to make me eat first, "
        "I just know it."))
    a(Q("wlq_kingsblood_for_the_keep", "Kingsblood for the Keep", WENNA, 31, 32, "Herbwarden's",
        "The garrison's healers have been patching soldiers with nothing but bandages and prayer since the last "
        "supply boat sank. Kingsblood would help. It grows in the Wetlands thicker than I've ever seen it, but my "
        "knees won't carry me through a fen anymore. I've kept this town's medicine chest for forty years, and I "
        "won't have it empty on my watch. Gather kingsblood from the marsh up north and bring it to me.",
        [gather("herb_kingsblood", 8, "Kingsblood gathered")],
        "It likes the drier ground near the road. You won't have to wade far for it, I promise.",
        "Look at the colour on these. The healers will have salves by tomorrow, and the soldiers can stop "
        "complaining about bandages."))
    a(Q("wlq_ambroses_paddle", "Ambrose's Paddle", AMBROSE, 31, 31, "Pirogue",
        "Some frog-faced thing came up out of the bay and took my paddle right off the boardwalk. Cypress, it was, "
        "and I carved it myself the winter my wife passed, with a heron burned in the blade. A man can't pole a "
        "pirogue through this parish without a proper paddle. My grandson says the fish-men are Bluegills and they "
        "live up the shore. Get my paddle back off whichever Bluegill Tidehunter's got it.",
        [fetch("wlq_cypress_paddle", 1, "Ambrose's carved paddle")],
        "It's got A.L. under the heron. If it's got anything else on it, it ain't mine.",
        "That's her, heron and all. Thank you kindly. Now if you'd tell that dwarf on the pier to stop calling this "
        "place Menethil, I'd be obliged."))
    a(Q("wlq_ironbeards_rest", "Ironbeard's Rest", GORIN, 31, 32, "Ironbeard's",
        "Old Ironbeard's tomb sits on the rise in the middle of the Wetlands, and the dwarves of Menethil have "
        "kept it clean for three hundred years. The fen's grown right up over it since the water came, and the fen "
        "creepers have taken root in the stones. I'm a smith and not a priest, but somebody's got to look after the "
        "dead. Go up to the tomb, see what's left of it, and clear out the Fen Creepers growing on it. Ironbeard was a smith too, and I'd like to think he'd do the same for me.",
        [explore(TOMB, "Ironbeard's Tomb", WN), k("Fen Creeper", 8, WN)],
        "It's on the rise off the old road, east of the fen. You'll see the barrow mound from the road.",
        "Grown over, but standing. That's more than I feared. I'll take a hammer and chisel up there on my next day "
        "off and set the stones right."))
    a(Q("wlq_counting_dark_irons", "Counting Dark Irons", VARRA, 32, 32, "Scout's",
        "The envoy wants to know how many Dark Irons are dug into Dun Modr and what they're doing there. I've been "
        "counting from up here for a week, and I keep getting a different number. They come up out of the ground "
        "at shift change like ants. My eyes aren't what they were before the Dragonmaw knocked one of them out. Go "
        "down to Dun Modr's gate, have a look for yourself, and come back and tell me I'm not going mad.",
        [explore(MODR_GATE, "Dun Modr's gate", WN)],
        "Stay off the open ground in front of the gate. Their firecallers don't miss much.",
        "More than I counted, then. I'll send that to the envoy and he can tell Orgrimmar we've got a problem.",
        zone=WN, nxt="wlq_what_they_dig_for"))
    a(Q("wlq_what_they_dig_for", "What They Dig For", VARRA, 32, 33, "Surveyor's",
        "Now we know how many there are, I want to know why they're here at all. Dark Irons don't squat in a ruin "
        "for three years without a reason, and they're carrying survey plates like they're hunting for something. "
        "My guess is something underground. My guess is usually right, and the envoy's learned not to bet against "
        "me. Take the survey plates off the Dun Modr Squatters and carry them to the harbourmaster in Menethil. "
        "Brannoc's a dwarf, and he'll read a dwarven map better than I can.",
        [fetch("wlq_survey_plate", 4, "Dark Iron Survey Plates")],
        "Brannoc's on the pier most days, arguing with somebody. You'll hear him before you find him.",
        "A shaft, a fork, and a dig off the eastern line. That's Thelgen Rock, under the crag. What are they doing "
        "poking about in there?",
        zone=WN, turn_in_npc_id=HARBOURMASTER, requires_quests=["wlq_counting_dark_irons"]))
    a(Q("wlq_squatters_of_dun_modr", "The Squatters of Dun Modr", GRUNT, 32, 33, "Postguard",
        "The scout says Dun Modr's crawling with Dark Irons, and the envoy says the Dark Irons are none of the "
        "Horde's business. I say anyone who sits on the road north is everyone's business. They've been taking "
        "potshots at the carts from the hill, and one of their firecallers nearly burned the roost last month. My "
        "wind rider still won't fly near the hills. Go up to Dun Modr and kill the Dun Modr Squatters and the Dun "
        "Modr Firecallers, and we'll see how brave they feel after that.",
        [k("Dun Modr Squatter", 8, WN), k("Dun Modr Firecaller", 6, WN)],
        "The envoy doesn't need to hear about this until it's done. He's got enough to think about.",
        "The hills have gone quiet. Gashka took her rider up past them this morning, and nobody threw anything."))
    a(Q("wlq_whats_under_thelgen", "What's Under Thelgen Rock", JOSETTE, 32, 33, "Wellspring",
        "The town well's gone green, and anyone who drinks from it comes down sick. Brannoc's tide-charms got me "
        "thinking, so I followed the water back, and the green comes from under Thelgen Rock, the crag north of "
        "the fen. There's ooze coming up out of the rock there, and something under it that's feeding the rest. I "
        "nursed through a hurricane and a boil-water notice, so I know what bad water does to a town. Go down into "
        "Thelgen Rock, kill the Thelgen Oozes, and find whatever's at the bottom of the spring. The families already have a name for it, The Mother of Ooze, and I'd like it to stay a story.",
        [k("Thelgen Ooze", 8, THELGEN), boss("The Mother of Ooze", THELGEN)],
        "Take a lantern and a strong stomach. It's going to smell worse than the well.",
        "The well's running clear this morning. I don't want to know what she looked like, so don't tell me.",
        requires_quests=["wlq_the_tide_charms"]))
    a(Q("wlq_foreman_grisk", "Foreman Grisk", HARBOURMASTER, 33, 33, "Delver's",
        "The Dark Irons' map leads to an old dig in Thelgen Rock, one my own grandfather's clan cut and closed up a "
        "hundred years ago. Something in there was worth sealing. The Dark Irons broke back in, and from what the "
        "scout says, none of them came back out but one, a foreman they call Grisk. Kin or not, I don't like Dark "
        "Irons digging under my harbour. Go into the dig at the end of the eastern passage and put an end to "
        "Foreman Grisk.",
        [boss("Foreman Grisk", THELGEN)],
        "The dig's squared off where the dwarves cut it. If the walls start looking neat, you're close.",
        "So whatever they were after is still down there, and Grisk isn't. My grandfather sealed it for a reason, "
        "and I'll seal it again.", requires_quests=["wlq_what_they_dig_for"]))
    a(Q("wlq_the_creep", "The Creep", CRIER, 32, 32, "Floodwatch",
        "Everybody says the water's coming up from the south, but nobody's been to look, so I'm going to be the one "
        "who knows. Except Mum won't let me past the gate, so you'll have to look for me. The road south runs down "
        "to where the grass turns black and the water goes still. That's the creep, the families call it. Go to the "
        "edge of it and come back and tell me how close it's got.",
        [explore(CREEP_EDGE, "The edge of the creep", WN)],
        "Count how many dead trees you see standing in the water. That's how you know how deep it is.",
        "It's that close already? I'm telling everyone, and I'm going to shout it from the square so they all hear."))
    a(Q("wlq_creep_gators", "Creep Gators", CELESTE, 32, 33, "Gator-Hunter's",
        "The gators have come north with the creep, and the young ones up there are fat on crocolisk and Mosshide "
        "scraps. Gator tail's the best eating in the whole bayou, done slow over a fire with a little pepper. My "
        "daddy took me out after my first gator when I was nine years old, and I cried the whole way home and then "
        "ate three helpings. Hunt the Creep Gators at the south edge of the Wetlands and bring me back their tails. I'll save you the best piece off the fire.",
        [fetch("wlq_gator_tail", 6, "Creep Gator Tails")],
        "Stay out of the deep water. A gator in the shallows is a fair fight, and one in the deep isn't.",
        "Fat tails, every one of them. I'll have these smoked by tonight, and you're welcome at the fire."))
    a(Q("wlq_the_dragonmaw_watch", "The Dragonmaw Watch", ENVOY, 32, 33, "Envoy's",
        "The Dragonmaw have put a watch at the creep's edge, a few scouts and a netter or two, and they're watching "
        "the road and the water both. They're looking for the reds that got loose, and for any of their own who've "
        "decided to leave. I walked out of Grim Batol myself, years ago, and I know exactly what they do to the "
        "ones they catch. I'd rather talk than fight, but nobody's going to listen with a watch post breathing down "
        "the road. Break the watch: kill the Dragonmaw Scouts and the Dragonmaw Netters at the creep's edge.",
        [k("Dragonmaw Scout", 8, WN), k("Dragonmaw Netter", 5, WN)],
        "Don't take any pleasure in it. Some of them are only out there because they were told to be.",
        "The watch is broken, and word will reach Grim Batol that the Horde is here. They should know who's come to "
        "talk.", nxt="wlq_angerfang"))
    a(Q("wlq_a_dragonmaw_order", "A Dragonmaw Order", "item:wlq_dragonmaw_order", 32, 33, "Sealbreaker's",
        "The order is written in orcish, in a heavy hand, under a seal pressed with a red dragon's claw. It names "
        "the netters at the creep and tells them to take any orc they find on the road who isn't wearing the "
        "Dragonmaw's colours. Anyone who runs is to be brought back to Grim Batol in chains. The last line says the "
        "chains will be blessed with fire. Somebody at the Horde's post in Menethil ought to read this.",
        [deliver("wlq_dragonmaw_order", "The order taken to Envoy Garrak")],
        "The seal's still warm somehow. Best not to keep it in your pack long.",
        "Blessed with fire. That's the flamebinders' work, the same brand they put on me. Thank you for bringing "
        "this here and not into the fire.", zone=WN, turn_in_npc_id=ENVOY))

    # =================================================================== WETLANDS SOUTH (33-37)
    a(Q("wlq_the_landing", "The Landing", SOUTH_GUARD, 33, 33, "Bayou-Road",
        "Past this gate the road goes down into the bayou, and the families' landing is the only friendly place in "
        "it. Odile Arceneaux runs it, and she's asked the garrison more than once for help we haven't got to give. "
        "I'd like to send her somebody who can actually do something. My cousin married into that family last "
        "spring, and I promised her I'd look out for them. Go down the road to the landing and tell Odile the keep "
        "sent you.",
        [explore(LANDING, "The families' landing", WS)],
        "Stay on the road and the boardwalks. The landing's on the one dry bank for a mile, west of the flats.",
        "The keep sent you, did they? Well, the keep has finally done something useful. Come in and dry off.",
        turn_in_npc_id=ODILE))
    a(Q("wlq_letters_for_the_landing", "Letters for the Landing", CRIER, 33, 33, "Postrunner's",
        "The families get letters, sometimes, from people who came through somewhere else and found out where they "
        "are. Maudie keeps them behind the bar until someone's going down to the landing, and nobody ever is. "
        "There's a whole sack now, and one of them's been sitting there since the winter. I'd take it myself, but "
        "I'm not allowed past the south gate until I'm taller. Carry the letters down to Odile at the landing.",
        [deliver("wlq_landing_letters", "Letters delivered to Odile")],
        "One of them's got a stamp from Lafayette on it. That's the one Odile's been waiting for.",
        "That one's from Lafayette, in my sister's hand. You don't know what you've just carried down here, and I don't know "
        "how to thank you for it.", turn_in_npc_id=ODILE,
        grant_items=carry("wlq_landing_letters", "Sack of Letters", "A canvas sack of letters, some of them "
                          "addressed to places in Louisiana that aren't anywhere on this world.")))
    a(Q("wlq_cottonmouths", "Cottonmouths", ODILE, 33, 34, "Landing",
        "We lost a boy to a cottonmouth our first week here, before we knew the snakes had come through with us. "
        "They're worse here than at home, bigger, and the sawgrass flats north of the landing are thick with them. "
        "My people won't cut grass or set lines up there anymore, and we need both. I buried that boy myself, and "
        "I'm not burying another one. Clear the Sawgrass Cottonmouths off the flats.",
        [k("Sawgrass Cottonmouth", 10, WS)],
        "They don't run like other snakes. A cottonmouth opens up and waits for you to come to it.",
        "Thibault went up to the flats this morning with a scythe and came back with all his toes. That's the best "
        "news this landing's had all month."))
    a(Q("wlq_heron_plumes", "Heron Plumes", THIBAULT, 33, 34, "Flytier's",
        "I tie my own fishing flies, and nothing works on the fish here like a heron plume. Back home I'd have got "
        "them off a dead bird on the levee. Here the herons are big enough to take a man's eye out, and they've "
        "learned that the flats are full of things to stab. I've lost two good flies to one of them already. Hunt "
        "the Bayou Herons on the sawgrass flats and bring me their plumes.",
        [fetch("wlq_heron_plume", 8, "Heron Plumes")],
        "The long blue ones off the back of the head are what I want. You're welcome to the rest of the bird.",
        "Pretty, every one. I'll tie you a fly with the best of them, and you'll catch more fish than you know "
        "what to do with."))
    a(Q("wlq_clear_the_channels", "Clear the Channels", THIBAULT, 34, 35, "Channel-Runner's",
        "The families live on the water, and the water's how we get anywhere. Black Water's the heart of the bayou, "
        "and the channels through it are full of gators and snappers that've learned a pirogue means food. Last "
        "week a snapper took the end off my cousin's paddle, and the gator behind it nearly took the rest of him. "
        "I've run these channels since I was a boy, and they were never this bad. Kill the Bayou Alligators and "
        "the Alligator Snappers in Black Water.",
        [k("Bayou Alligator", 8, WS), k("Alligator Snapper", 6, WS)],
        "The snappers hide in the mud on the banks, so don't step anywhere you can't see.",
        "I ran the long channel to the camp and back this morning without seeing a single eye on the water. Mama "
        "cried, and she'll deny it."))
    a(Q("wlq_snapper_stew", "Snapper Stew", CELESTE, 34, 35, "Bayou-Cook's",
        "Every family in the bayou has a snapper stew, and every family swears theirs is the right one. Mine's "
        "right, of course. There are snappers in Black Water big enough to feed the whole Drowned Row, and I've "
        "promised Mawmaw Delphine a pot for her birthday. She turns ninety this week, and she's still the "
        "sharpest woman on the Row. Bring me the meat off the Alligator Snappers in Black Water.",
        [fetch("wlq_snapper_meat", 6, "Snapper Meat")],
        "Keep it wrapped in leaves and out of the sun, and don't let anyone tell you to add tomatoes.",
        "There's enough here for Mawmaw's party and half the town besides. You're coming to the party, and you're "
        "bringing an appetite."))
    a(Q("wlq_lurker_bile", "Lurker Bile", JOSETTE, 34, 35, "Bayou-Healer's",
        "Things live in Black Water that we didn't have back home, and the worst of them are the lurkers. Their "
        "bile is foul stuff, but it fights infection better than anything I can make, and wounds go bad fast in "
        "this damp. Half my patients are cut up from the bayou, and I'm running out of everything. Odile's people "
        "won't go near the lurkers, and I don't blame them. Bring me bile from the Black Water Lurkers.",
        [fetch("wlq_lurker_bile", 5, "Lurker Bile")],
        "The bile sac sits behind the jaw. Take it whole if you can, and don't smell it.",
        "Every gourd full. You've probably saved a few legs today, and some of them belong to people you've met."))
    a(Q("wlq_etienne", "Etienne", ODILE, 35, 36, "Etienne's",
        "My nephew Etienne went into the Cypress Deeps after a gator four days ago and hasn't come back. He's "
        "nineteen, he's stubborn, and he thinks he's better on the water than he is. The deeps are the oldest part "
        "of the bayou, and the bog lords grow out of the cypress there and walk. I've got a bad feeling, and I've "
        "never once had a bad feeling turn out wrong. Go into the deeps, find whatever's left of him, and clear the "
        "Cypress Bog Lords from the old stand.",
        [explore(DEEPS_HUMMOCK, "The old cypress in the deeps", WS), k("Cypress Bog Lord", 6, WS)],
        "He was in a green pirogue. If you see that boat, you're close.",
        "You found his hat, and only his hat, on the hummock under the old tree. I'll tell his mother tonight. Thank you for "
        "bringing me something to bury."))
    a(Q("wlq_angerfang", "The Angerfang Camp", ENVOY, 34, 35, "Angerfang",
        "With the watch broken, the Dragonmaw have pulled back to the Angerfang Camp on the edge of the flats, east "
        "of the causeway. That's where the grunts muster and the chain-handlers train their whelps. If the camp's "
        "strong, nobody inside it will dare to leave. I was a chain-handler once, and I know how much of the camp "
        "runs on fear of the handlers. Go to the camp and kill the Dragonmaw Grunts and the Dragonmaw "
        "Chain-Handlers.",
        [k("Dragonmaw Grunt", 10, WS), k("Dragonmaw Chain-Handler", 6, WS)],
        "Every handler you put down is one less hand on a chain. Don't forget it when the fighting gets ugly.",
        "The camp's shaken. I can hear it from here, the way the drums have gone quiet. Now some of them might "
        "listen.", requires_quests=["wlq_the_dragonmaw_watch"], nxt="wlq_the_one_who_ran"))
    a(Q("wlq_the_one_who_ran", "The One Who Ran", ENVOY, 34, 35, "Runaway's",
        "One of the Dragonmaw ran from the camp the night we broke the watch, and the scouts have seen her hiding in "
        "the reeds on the sawgrass flats. Her name is Mokra, and she served under me before I left. If she's waiting "
        "out there, she's waiting for me, and I can't walk into the flats without the whole camp seeing. She was "
        "the best of them, and the bravest. Go to the flats north of the camp and find Mokra, and tell her Garrak "
        "sent you.",
        [explore(FLATS_REEDS, "Mokra's hiding place in the reeds", WS)],
        "She'll have a blade on you before you see her. Say my name first, and say it loud.",
        "Garrak sent you? Then he's real, and he's here. I'd started to think I'd dreamed him.",
        turn_in_npc_id=MOKRA, requires_quests=["wlq_angerfang"], nxt="wlq_the_branded"))
    a(Q("wlq_the_branded", "The Branded", MOKRA, 35, 36, "Brand-Breaker's",
        "There are others in the camp who'd leave if they could, and I know their names. The flamebinders know them "
        "too. They keep a roll of everyone they think might run, and they brand the ones they catch so the dragons "
        "will always know them. I've got a brand on my shoulder from the last time I tried. Kill the Dragonmaw "
        "Flamebinders and bring me their muster rolls, so I know who's left and who they've already taken.",
        [k("Dragonmaw Flamebinder", 6, WS), fetch("wlq_muster_roll", 2, "Dragonmaw Muster Rolls")],
        "The rolls are hide strips with names burned in. The crossed-out ones are already gone, and I don't want to see them.",
        "Eleven names still on it, and only four crossed out. Eleven who might come home. Take this to Garrak, and "
        "tell him I'm ready.", zone=WS, turn_in_npc_id=ENVOY, requires_quests=["wlq_the_one_who_ran"],
        nxt="wlq_open_the_door"))
    a(Q("wlq_open_the_door", "Open the Door", ENVOY, 35, 36, "Homecoming",
        "Mokra's roll has eleven names on it, and every one of them would walk out of the Angerfang Camp tonight if "
        "the bonecrushers and the whelp-riders weren't standing between them and the flats. I've sent word through "
        "the reeds. The ones who want to come home will be waiting for a gap. Twelve years ago somebody made a gap "
        "for me, and I never learned his name. Go back to the camp and kill the Dragonmaw Bonecrushers and the "
        "Dragonmaw Whelp-Riders, and give them their gap.",
        [k("Dragonmaw Bonecrusher", 6, WS), k("Dragonmaw Whelp-Rider", 5, WS)],
        "They'll go west through the reeds while you're fighting. Don't look for them, and don't stop.",
        "Seven of them came in through the south gate an hour ago, wet to the neck, with Mokra out in front. Seven "
        "out of eleven. I'll take seven.", requires_quests=["wlq_the_branded"]))
    a(Q("wlq_the_pens_mouth", "The Pens' Mouth", GRAZ, 35, 36, "Pen-Watcher's",
        "The Dragonmaw go down into the old pens under Grim Batol every night, and they come back up with whelps on "
        "chains. The pens flooded when the bayou came in, and whatever was born down there since has never seen the "
        "sky. I've been watching this hole for a month and writing it all down for the envoy. Somebody has to stop "
        "it before they've raised a whole new brood. Kill the Loose Red Whelps at the pens' mouth and the Dragonmaw "
        "Chain-Handlers bringing them out.",
        [k("Loose Red Whelp", 8, WS), k("Dragonmaw Chain-Handler", 5, WS)],
        "The whelps bite, but it's the chains you want to watch. A handler can pull you off your feet with one.",
        "Nothing's come up out of that hole since you went in. The envoy's going to want to hear what's down "
        "there, though, and so do I.", zone=WS))
    a(Q("wlq_the_pen_master", "The Pen-Master", GRUNT, 36, 36, "Pen-Breaker's",
        "I've heard enough from Graz about the Drowned Pens to know the Dragonmaw are breeding whelps down there. "
        "The pens belong to Pen-Master Grukhar, and he's broken more dragons than anyone in Grim Batol. He's the "
        "one who put the brand on Mokra's shoulder, too, and I've watched her rub at it when she thinks nobody's "
        "looking. I'm a grunt and not an envoy, so I don't have to be polite about it. Go down into the Drowned "
        "Pens, past the cells and through to the handlers' barracks, and kill Pen-Master Grukhar. I'll buy the "
        "first round when you're back.",
        [boss("Pen-Master Grukhar", PENS)],
        "The pens are under Grim Batol's foot, east across the bayou. The barracks are off the middle of the row.",
        "So Grukhar's finally dead. Mokra laughed when I told her. First time I've heard her laugh, and it was worth the "
        "walk."))
    a(Q("wlq_the_last_cell", "The Last Cell", AMBROSE, 36, 36, "Mercy",
        "My grandson went down to look at those dragon pens with the Horde scout, and he came back white as a "
        "sheet. He says there's a drake still chained in the last cell, so old and so mad it's chewed its own leg "
        "to the bone trying to get free. I kept a hound on a chain once, when I was young and foolish, and I've "
        "never forgiven myself for it. Nothing should die in a cell. Go down into the Drowned Pens and give that "
        "poor creature its peace. Chainscale, the boy says they called it.",
        [boss("Chainscale", PENS)],
        "Do it quick and clean, now. It's suffered enough without you making a meal of it.",
        "Then it's over for the poor thing. You did a hard kindness down there, and I won't forget it. Sit with an old man a while."))
    a(Q("wlq_the_brood_mother", "The Brood Mother", CAPTAIN, 37, 37, "Broodbane",
        "The envoy tells me the reds in the bayou came from the Drowned Pens, and all of them from one mother, "
        "Kaelthrasa, who the Dragonmaw kept chained on the breeding floor for longer than this keep has stood. "
        "She's loose now, and she's mad with it, and every drake out on the nesting isles is one of hers. I don't "
        "like killing a thing for what was done to it. I like my town burning even less. Go down to the bottom of "
        "the Drowned Pens and kill Kaelthrasa the Unchained.",
        [boss("Kaelthrasa the Unchained", PENS)],
        "Take healers, and take your time. She's had years to get angry, and she's very good at it now.",
        "It's done, then. I'll write to the envoy, and I'll tell the families the drakes on the isles won't get "
        "any more brothers.", elite=True))
    a(Q("wlq_the_nesting_isles", "The Nesting Isles", THIBAULT, 36, 37, "Isle-Runner's",
        "The loose reds nest out on the islands in the black water, south-east of the landing, and the drakes have "
        "taken to flying the channels at night. They burned a boat with my brother-in-law in it last week. He "
        "jumped clear, and he's been sleeping in our kitchen ever since because his boat was his house. I'm done "
        "being afraid of the dark on my own water. Go out to the nesting isles and kill the Unchained Red Drakes and "
        "the Red Broodguards.",
        [k("Unchained Red Drake", 6, WS), k("Red Broodguard", 6, WS)],
        "Wade out on the shallow side, from the west. The deep water round the isles won't give you a second "
        "chance.",
        "No fire on the channels last night. My brother-in-law's already talking about building a new boat, and I'm "
        "already talking him out of building it near those isles."))
    a(Q("wlq_grim_batols_door", "Grim Batol's Door", CAPTAIN, 36, 37, "Gatebreaker's",
        "Grim Batol's door sits at the east edge of the bayou, under the mountain, sealed since the water came in. "
        "The Dragonmaw guard it anyway, and now there are dragonspawn standing with them, reds who walk upright "
        "and fight like soldiers. I don't want anyone opening that door, and I don't want anyone guarding it who'll "
        "come out swinging when they get bored. My father fought at Grim Batol in the old wars and never talked "
        "about it once. Go to the door and kill the Grim Batol Gatekeepers and the Red Dragonspawn Renegades.",
        [explore(BATOL_DOOR, "Grim Batol's door", WS), k("Grim Batol Gatekeeper", 8, WS),
         k("Red Dragonspawn Renegade", 6, WS)],
        "Don't touch the door, and don't let anyone else touch it either. It's shut, and it stays shut.",
        "The door's still sealed and nobody's standing in front of it. My father would've said that's the best you "
        "can ask of Grim Batol."))
    a(Q("wlq_dun_algaz", "Dun Algaz", SOUTH_GUARD, 36, 37, "Algaz",
        "The old dwarven pass at Dun Algaz runs east out of the bayou, toward the Badlands. Nobody's come through it "
        "in three years except troggs, and lately there are more of them every week, like something's driving them "
        "out of the east. The families say the troggs are running from something. I don't like the idea of "
        "whatever scares a trogg. Go to the pass, see what's coming down it, and kill the Algaz Troggs that have "
        "come through.",
        [explore(ALGAZ, "The Dun Algaz pass", WS), k("Algaz Trogg", 8, WS)],
        "The pass is in the far south-east corner of the bayou, past the nesting isles. Don't follow them into it.",
        "Running from something east, and not from you. When the pass opens again, I want to know what's on the "
        "other side before it's standing at my gate."))
    a(Q("wlq_word_to_hammerfall", "Word to Hammerfall", GRUNT, 33, 34, "Hammerfall",
        "The envoy's reports go to Orgrimmar by wind rider, but Overlord Gath'rok at Hammerfall wants to hear about "
        "the Dragonmaw first. Hammerfall's the closest Horde fortress, and if Grim Batol ever opens, it's Gath'rok's "
        "grunts who'll be marching down the span. My own father served under Gath'rok, and he says the overlord "
        "hates surprises more than anything. Carry the envoy's report north over the Thandol Span and through "
        "Arathi to Hammerfall. The overlord's a hard man, but he's always been fair to the ones who bring him news.",
        [deliver("wlq_envoy_report", "The envoy's report delivered to Overlord Gath'rok")],
        "Up the north road, over the span, then up through the highlands to the fortress. Hilda'll see you across.",
        "Dragonmaw in the south, and an envoy talking them home. That's not a surprise I mind getting. Tell Garrak "
        "Hammerfall's watching his back.", turn_in_npc_id=GATHROK,
        grant_items=carry("wlq_envoy_report", "Envoy Garrak's Report", "A sealed report to Overlord Gath'rok on the "
                          "Dragonmaw in the Wetlands, in the envoy's careful hand.")))
    # a quest's zone is where its giver stands
    for q in out:
        g = q["giver_npc_id"]
        q["zone"] = WN if g in (HILDA, VARRA, LUCIEN) else WS if g in (ODILE, THIBAULT, MOKRA, GRAZ) else \
            WN if g.startswith("item:") else MH
    return out
