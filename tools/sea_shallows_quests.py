"""
The Shallows' quests (level 60): the letter that brings you east, Pearlwatch, the Pearl Lagoon and the Outer Reef. Read
by tools/build_sea_shallows_quests.py, which holds them to every rule before anything is written. The brief is
claude/underwater_zone_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: first person, five sentences and up, contractions, nobody giving more than four, about 70% given
in the town, no escorts, nothing in the world moves when a quest ends, a drop-started quest.

THE THREADS:
  THE BREATH. Nenek Sari Laut, the eldest of the pearl divers, and the breath-pearl: Danilo Tan chooses your pearl from
    the clam beds' tally, Nenek sets it, and the lagoon opens. It holds a breath as deep as the Shallows, and no deeper
    (the Kelp Forest's chain deepens it, build order step 4).
  THE REEF. The lagoon's own trouble (murlocs prying the clams, crabs cracking the young ones, jellies and rays in the
    nets), the blue holes humming, and out on the Outer Reef the old wrecks nobody has charts for.
  THE COURT. Queen Sythara's Brine Court, scouting the Drop-off: the first naga anyone at Pearlwatch has seen.
  THE DEEP (hinted only, Kyle: "eventually T2 later"): the blue holes hum, something in the wrecks whispers.

IN: the letter at level 60, and Booty Bay's salvage boat. OUT: the Drop-off, toward the Kelp Forest.

GUARDS: no hidden door or seller is named or pointed at; no rare has a quest built round it; no quest changes the
world; no escorts. Every quest pays the Deepcallers once their faction exists (build order step 5).
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

PW, LAGOON, REEF = "pearlwatch", "pearl_lagoon", "outer_reef"

# ---- Pearlwatch (the hub)
GRINDLA, RIZZLE, PAZZIK, NOKKO = "pw_salvage_boss", "pw_boat_captain", "pw_dockmaster", "pw_shipwright"
NENEK, DANILO, IKA, LOLO = "pw_elder_diver", "pw_pearl_reader", "pw_young_diver", "pw_net_mender"
ZABARI, KOJO = "pw_troll_elder", "pw_troll_hunter"
OTTILIE, COOKIE = "pw_castaway_captain", "pw_castaway_cook"
RAFIQ, HANA = "pt_pw_trade", "pt_pw_fish"
HUB_GIVERS = {GRINDLA, RIZZLE, PAZZIK, NOKKO, NENEK, DANILO, IKA, LOLO, ZABARI, KOJO, OTTILIE, COOKIE, RAFIQ, HANA}
#: the Deepcallers' faction comes with the sea's other factions (build order step 5); until then nothing pays rep
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_GIVER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_GIVER  # noqa: E402

# ---- places (each one is checked walkable from its map's way in)
DIVING_PLATFORM = (70, 49)
CLAM_BEDS, BLUE_HOLE_LIP = (30, 76), (94, 39)
BRASS_GRAVEYARD, DROP_OFF = (30, 97), (124, 62)


def k(target, n, zone):
    return kill(target, n, zone=zone)


def explore(xy, label, zone, radius=5):
    return dict(type="explore", target=zone, target_x=xy[0], target_y=xy[1], radius=radius, label=label)


def fetch(item, n, label):
    return dict(type="fetch", target=item, count=n, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


def carry(item_id, name, desc):
    return {"on_accept": [dict(item_id=item_id, name=name, description=desc, count=1)]}


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Clambed Crab": [("pwq_crab_claw", "Clambed Crab Claw", "A heavy claw, pink inside and chipped at the tip where "
                      "it's been working at a clam that didn't want to open.")],
    "Lagoon Jelly": [("pwq_jelly_lens", "Jelly Lens", "A disc of clear jelly from the bell's heart. Held up to the "
                      "light, it bends the whole lagoon into a little bright world.")],
    "Seagrass Ray": [("pwq_ray_wing", "Seagrass Ray Wing", "A pale wing of ray, firm and clean, the kind of meat that "
                      "cooks in the time it takes to say so.")],
    "Wreck Lurker": [("pwq_brass_fitting", "Barnacled Brass Fitting", "A brass coupling crusted with barnacles. "
                      "Under the crust the metal's bright, and the threads aren't cut the way anybody cuts them.")],
    "Barnacled Lurker": [("pwq_brass_fitting", "Barnacled Brass Fitting", "A brass coupling crusted with barnacles. "
                          "Under the crust the metal's bright, and the threads aren't cut the way anybody cuts "
                          "them.")],
    "Spur Crab": [("pwq_spur_shell", "Spur Crab Shell", "A curved plate of shell, ridged like the reef it hides on "
                   "and hard enough to turn a knife.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Brine Court Sea-Witch": [("pwq_brine_order", "A Brine Court Order", "A strip of pale sharkskin inked in a "
                               "flowing hand, sealed with a stamp of a crowned eel.", 0.12)],
}
#: the starter items: the dropped order, and the letter the post brings at level 60 (data/quests/mail_starters.json)
STARTER_IDS = {"pwq_brine_order": "pwq_the_crowned_eel", "pwq_salvage_letter": "pw_a_berth_east"}
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_STARTER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_STARTER  # noqa: E402

_cyc = [211]


def _fits(r, prefix, lo, hi):
    import build_sea_shallows_quests as B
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


def Q(qid, title, giver, prefix, desc, objs, accept, done, nxt=None, zone=PW, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, 60, 60))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


#: the post at level 60 (written into data/quests/mail_starters.json by the builder)
LETTER = {
    "id": "pearlwatch_invite",
    "quest_id": "pw_a_berth_east",
    "trigger": {"level": 60},
    "sender": "Boss Grindla Sprocketsea",
    "subject": "Work for somebody who can swim",
    "body": ("You don't know me, but half of Booty Bay knows you, and that's the half I listen to. There's a sea east "
             "of the Eastern Kingdoms that isn't on anybody's charts, and an atoll in it called Pearlwatch where I run "
             "the salvage. Under the water there are wrecks older than any map and things living round them that "
             "the divers won't name. I need hands that can fight, and the divers need somebody who can go deeper than "
             "they can. My boat ties up at the end of Booty Bay's long quay, and this letter is your berth. Show it "
             "to Rizzle's mate and he'll take you out."),
    "item": {"id": "pwq_salvage_letter", "name": "Grindla's Letter",
             "description": "A goblin's letter on oilcloth, offering a berth on the salvage run east to a place "
                            "called Pearlwatch. It smells of brine and engine grease.",
             "icon": "qi_letter"},
    "delay_hours": 0,
}


def build():
    _cyc[0] = 211
    out = []
    a = out.append

    # =================================================================== ARRIVAL
    a(Q("pw_a_berth_east", "A Berth East", "item:pwq_salvage_letter", "Salvager's",
        "Grindla Sprocketsea's letter is short and smells of engine grease. She runs the salvage on an atoll called "
        "Pearlwatch, out past the edge of every chart in the eastern sea. There are wrecks under the water there "
        "that nobody can date, and the divers who work the reef need somebody who can fight. Her boat ties up at "
        "the far end of Booty Bay's long quay, and this letter's your berth on it. Take the salvage boat east and "
        "hand the letter to Grindla when you're ashore.",
        [deliver("pwq_salvage_letter", "Grindla's letter handed back to her at Pearlwatch")],
        "The boat's at the far end of the long quay, and Rizzle doesn't wait for anybody.",
        "So you came, and you didn't get seasick on my deck, or not much. Welcome to the edge of the map. Get your "
        "feet under you, because nobody here goes in the water until the divers say so.",
        turn_in_npc_id=GRINDLA))
    a(Q("pw_the_divers_eldest", "The Divers' Eldest", GRINDLA, "Platform",
        "I run the salvage and the goblins, but I don't run the water, and anybody who thinks I do ends up "
        "floating. The water belongs to the divers, and the divers belong to Nenek Sari Laut. She's the oldest of "
        "them and the best, and she decides who goes under and who stays on the boardwalks. Walk out along the "
        "boardwalk to the Diving Platform in the middle of the lagoon. Find Nenek and tell her I sent you, and "
        "don't call her ma'am.",
        [explore(DIVING_PLATFORM, "The Diving Platform", PW, radius=4)],
        "Straight out along the west boardwalk, and you'll see her on the platform mending a cord.",
        "Grindla sent you, did she? She always sends me the ones with the most scars. Sit on the edge here and "
        "let me look at you, because the sea's going to.",
        turn_in_npc_id=NENEK, nxt="pw_a_pearl_chosen"))

    # =================================================================== THE FIRST BREATH
    a(Q("pw_a_pearl_chosen", "A Pearl Chosen", NENEK, "Cordwoven",
        "Nobody holds their breath long enough for this sea, not even me, and I was born on a boat. The giant "
        "clams in our lagoon grow pearls that hold a breath for you, if they're chosen right and worn right. Danilo "
        "keeps the tally of every pearl that's come up since the reef came through with us. He'll know which one "
        "is yours, because a pearl chooses back. Take him this cord I've knotted for you, and he'll know what it "
        "means.",
        [deliver("pwq_divers_cord", "Nenek's cord taken to Danilo Tan")],
        "Danilo's on the platform with his ledger. Don't let him talk you into the pretty one.",
        "Nenek's knot, and she tied it tight. She likes you, then. Give me a moment with the tally, because a "
        "pearl that's wrong for you is worse than no pearl at all.",
        turn_in_npc_id=DANILO, nxt="pw_first_breath",
        grant_items=carry("pwq_divers_cord", "Nenek's Knotted Cord", "A cord of plaited fibre with a single knot "
                          "tied in a way you couldn't undo if you tried. It's warm from her hands.")))
    a(Q("pw_first_breath", "The First Breath", DANILO, "Firstbreath",
        "This one's yours, and you can argue with me if you like, but you'll lose. It came up from the clam beds "
        "last spring, small and grey and stubborn, and it's sat in my tally ever since waiting for somebody. A "
        "breath-pearl holds what you give it, and it gives back when you need it. It'll carry you as deep as the "
        "Shallows go, and no deeper, so don't test it at the Drop-off. Take it to Nenek, and she'll set it on the "
        "cord and show you how to breathe.",
        [deliver("pwq_chosen_pearl", "The chosen pearl taken to Nenek Sari")],
        "Carry it in your hand, not your bag. It's got to get used to you.",
        "Ah, the grey one. Danilo's been saving it for somebody stubborn. Hold still while I set it, then breathe "
        "out, all of it, and let the pearl breathe in for you. The lagoon's open to you now.",
        turn_in_npc_id=NENEK, nxt="pw_down_the_anchor_line",
        grant_items=carry("pwq_chosen_pearl", "A Grey Pearl", "A small grey pearl, not round and not pretty, that "
                          "feels heavier than it should and very slightly cold.")))

    # =================================================================== THE PEARL LAGOON
    a(Q("pw_down_the_anchor_line", "Down the Anchor Line", NENEK, "Anchorline",
        "Your first dive's for looking, not for fighting, whatever your hands are telling you. Go down the anchor "
        "line under the platform and swim the lagoon floor. Out to the south-west you'll find the Clam Beds, where "
        "we've worked the giant clams since the reef came through. To the north-east there are blue holes in the "
        "floor, and you'll want to look down one so you know what deep looks like. Come back up and tell me what "
        "you saw, and tell me true.",
        [explore(CLAM_BEDS, "The Clam Beds", LAGOON), explore(BLUE_HOLE_LIP, "The lip of a blue hole", LAGOON)],
        "Breathe out on the way down. The pearl'll do the rest, if you let it.",
        "You looked down the hole, didn't you, and it looked back up. Good, because now you'll respect it. The "
        "clam beds need you more than the holes do, so start there. Take my old turtle, too, because your horse won't "
        "swim and she knows every current in the lagoon.", zone=LAGOON))
    a(Q("pw_pearlthieves", "Pearlthieves", DANILO, "Tallykeeper's",
        "My tally's been short every week for a month, and it isn't the divers. Murlocs have come into the Clam "
        "Beds, prying the clams open with spears and leaving them gaping to die. A clam that's pried doesn't grow "
        "another pearl, and every one of them we lose is a breath somebody won't get. Their brinecallers sing the "
        "clams open, which is worse, because then the pearl comes out whole. Go down to the Clam Beds and drive off "
        "the Pearlthief Murlocs and the Murloc Brinecallers.",
        [k("Pearlthief Murloc", 10, LAGOON), k("Murloc Brinecaller", 6, LAGOON)],
        "The brinecallers first, if you can. A clam that's been sung open doesn't close again.",
        "The clams are closing again, I can see it in the colour of the water over the beds. My tally will be "
        "honest this week, for once.", zone=LAGOON, requires_quests=["pw_first_breath"]))
    a(Q("pw_cracking_the_crackers", "Cracking the Crackers", IKA, "Clamdiver's",
        "Nenek won't let me take you to the deep spots yet, so we're going crab hunting instead. The big crabs in "
        "the Clam Beds have learned to crack the young clams, the ones too small to have a pearl. They sit on them "
        "and work the shell with their claws until it gives, and then the bed's poorer for twenty years. Zabari's "
        "people use the claws for bait, so they won't go to waste. Bring me claws off the Clambed Crabs, and the "
        "young clams can grow up.",
        [fetch("pwq_crab_claw", 8, "Clambed Crab Claws")],
        "Go for the soft joint under the big claw. They can't stand that.",
        "That's a good haul, and look at the chips on these from the shells. Kojo's going to be insufferable with "
        "this much bait.", zone=LAGOON, requires_quests=["pw_first_breath"]))
    a(Q("pw_stung_in_the_grass", "Stung in the Grass", LOLO, "Netmender's",
        "My nets go out over the seagrass every morning and come back full of things that sting. The jellies drift "
        "into the mesh and the rays bury themselves under it, and then I'm sitting here till dark picking barbs "
        "out of rope. Sixty years I've mended nets, and these are the first that have fought me back. The meadows "
        "to the north of the lagoon are where it's worst. Thin out the Lagoon Jelly swarms and the Seagrass Rays in the "
        "Seagrass Meadows, so my old hands get some rest.",
        [k("Lagoon Jelly", 8, LAGOON), k("Seagrass Ray", 8, LAGOON)],
        "Mind the rays when they're buried. You won't see one until you've stood on it.",
        "Not one barb in the mesh this morning, and only two jellies, both small. My hands feel ten years "
        "younger, which still makes them old.", zone=LAGOON, requires_quests=["pw_first_breath"]))
    a(Q("pw_the_holes_hum", "The Holes Hum", ZABARI, "Tidespeaker's",
        "My grandmother used to say da sea's quiet where it's deep, and she was right everywhere but here. Da blue "
        "holes in da lagoon floor hum at night, low, like somebody singin' wit' deir mouth closed. Da morays came "
        "up out of dem when da hummin' started, and dey bite anyt'ing dat swims over da lip. My people won't fish "
        "dere now, and dey were da best water we had. Go down to da Blue Holes and kill da Blue Hole Morays.",
        [k("Blue Hole Moray", 10, LAGOON)],
        "Don't look down da hole too long. You'll start listenin', and you won't want to stop.",
        "Da morays are gone, and my nets can go back over da holes. Da hummin' is still dere, though, and it "
        "got louder last night. I don't like dat at all.", zone=LAGOON, requires_quests=["pw_first_breath"]))
    a(Q("pw_jelly_glass", "Jelly Glass", RAFIQ, "Lensground",
        "Goblin goggles fog up after a minute under the water, and a diver who can't see is a diver who's lunch. "
        "The jellies in the lagoon have a clear disc in the middle of the bell, and it bends light better than any "
        "glass I've cut. Set in a brass rim with a pearl-dust seal, it'll never fog at all. Gemcutting's my trade, "
        "but I'll learn lens-making if the sea wants me to. Bring me lenses out of the Lagoon Jellies, and the "
        "divers get to keep their eyes.",
        [fetch("pwq_jelly_lens", 6, "Jelly Lenses")],
        "Slice under the bell and lift. A torn lens isn't worth the swim.",
        "Perfect discs, and not a scratch on them. The first pair of goggles goes to Ika, because she'll break "
        "them fastest and tell me why.", zone=LAGOON, requires_quests=["pw_first_breath"]))
    a(Q("pw_ray_wing_supper", "Ray Wing Supper", COOKIE, "Galley",
        "Sixty castaways ate fish stew every night for a year, and they've never let me forget it. Now there's a "
        "goblin with pepper and a troll with limes, and I want to make the supper I used to make on the Leeward "
        "Star. Ray wing, seared hot, with butter and capers, and I'll find something that passes for capers. The "
        "rays in the lagoon's seagrass are as good as any I bought in Cairns. Bring me wings off the Seagrass Rays, "
        "and the whole wreck eats like a ship again.",
        [fetch("pwq_ray_wing", 6, "Seagrass Ray Wings")],
        "Keep them cold if you can. I'll know if you didn't.",
        "Lovely, firm and white. Captain Marsh is going to cry into her plate, and she'll deny it to her grave.",
        zone=LAGOON, requires_quests=["pw_first_breath"]))

    # =================================================================== THE OUTER REEF
    a(Q("pw_the_brass_graveyard", "The Brass Graveyard", OTTILIE, "Leeward",
        "The Leeward Star came through the rift with sixty of us aboard, and we woke up broken over this atoll. We "
        "weren't the first, though, because the reef outside the lagoon is covered in wrecks. My bosun swam out to "
        "them in the first week and came back white as paper, saying the ships were older than anything he'd ever "
        "seen. He wouldn't go back, and he wouldn't say why. Swim out through the lagoon's mouth to the Brass "
        "Graveyard, and tell me what's lying there.",
        [explore(BRASS_GRAVEYARD, "The Brass Graveyard", REEF)],
        "Out through the lagoon's mouth and south along the back reef. You can't miss them.",
        "No masts, no names and brass that hasn't gone green in who knows how long. My bosun was right to be "
        "frightened. Grindla's going to want every scrap of that brass, and I'm not sure she should have it.",
        zone=REEF, requires_quests=["pw_down_the_anchor_line"]))
    a(Q("pw_brass_and_barnacles", "Brass and Barnacles", GRINDLA, "Brasswright's",
        "The wrecks on the outer reef are full of brass, and it's the best brass I've ever put a file to. It "
        "doesn't corrode and it doesn't fatigue, and it holds a thread like it wants to. The trouble is that "
        "something's nesting in the hulls, big things with barnacles on their backs. They come out at anybody who "
        "touches a fitting. Swim out to the Brass Graveyard and bring me fittings off the Wreck Lurkers and the "
        "Barnacled Lurkers, since they've grown into half of them.",
        [fetch("pwq_brass_fitting", 8, "Barnacled Brass Fittings")],
        "Chip the barnacles off on the boat, not down there. The noise'll bring more of them.",
        "Look at those threads, cut finer than any goblin could manage. Whoever made this brass knew things we "
        "don't. I'll find out what, and then I'll sell it.", zone=REEF, requires_quests=["pw_the_brass_graveyard"]))
    a(Q("pw_what_whispers_in_the_hull", "What Whispers in the Hull", NOKKO, "Hullsworn",
        "I went out to the wrecks to measure a hull for my boat, and I came back without my tape. The lurkers in "
        "the Brass Graveyard aren't the trouble, or they aren't all of it. When you're inside one of those hulls, "
        "something whispers, very low, in a language that sounds like water going down a drain. The barnacled ones "
        "seem to like it, and they sit in the dark holds listening. Go out to the Brass Graveyard and kill the "
        "Wreck Lurkers and the Barnacled Lurkers, so a goblin can measure a hull in peace.",
        [k("Wreck Lurker", 8, REEF), k("Barnacled Lurker", 6, REEF)],
        "Don't go into the holds. Whatever's whispering, it's not talking to you.",
        "The hulls are quiet, mostly. I'll fetch my tape tomorrow, in daylight, with you somewhere nearby.",
        zone=REEF, requires_quests=["pw_the_brass_graveyard"]))
    a(Q("pw_spur_runners", "Spur Runners", KOJO, "Sharkstalker's",
        "My shark won't swim out along da spurs, and she's afraid of nothin'. Da morays and da serpents have da "
        "grooves between da spurs, and dey come out at anyt'ing dat swims over. A shark's got to hunt somewhere, "
        "and da reef's where da fish are. I raised her from a pup, and I won't feed her to a moray. Go out onto "
        "da Spurs and kill da Reef Morays and da Spur Serpents.",
        [k("Reef Moray", 10, REEF), k("Spur Serpent", 8, REEF)],
        "Stay on top of da spurs. Down in da grooves, you're in deir house.",
        "She went out along da middle spur dis mornin' and came back fat and pleased wit' herself. Dat's my girl, "
        "and she owes you one now.", zone=REEF, requires_quests=["pw_down_the_anchor_line"]))
    a(Q("pw_shell_for_the_pilings", "Shell for the Pilings", PAZZIK, "Pilingwright's",
        "The boardwalks stand on palm pilings, and the shipworm's been eating them since the day we drove them in. "
        "The divers say the crabs on the outer reef wear a shell that nothing in the sea can bore through. Lash a "
        "plate of it round a piling at the waterline, and the shipworm goes hungry. I've done the sums, and it's "
        "cheaper than rebuilding the village every five years. Bring me shells off the Spur Crabs, and Pearlwatch "
        "stays standing.",
        [fetch("pwq_spur_shell", 6, "Spur Crab Shells")],
        "The big ones are on the back reef. The small ones aren't worth the swim.",
        "Good thick plates, these, and not a worm-hole in any of them. I'll have the Platform's pilings done "
        "before the next spring tide.", zone=REEF, requires_quests=["pw_down_the_anchor_line"]))

    # =================================================================== THE COURT
    a(Q("pw_scales_at_the_drop", "Scales at the Drop", ZABARI, "Driftwatcher's",
        "Ika came up from the outer reef last night shakin', and she don't shake. She saw naga at da Drop-off, "
        "where da reef ends and da wall goes down to da kelp. Dey had tridents and witches wit' dem, and dey were "
        "watchin' da reef like it already belonged to dem. My people know naga from da old stories, and none of "
        "dem end well for fishermen. Go out to da Drop-off and kill da Brine Court Scouts and da Brine Court "
        "Sea-Witches you find dere.",
        [k("Brine Court Scout", 8, REEF), k("Brine Court Sea-Witch", 6, REEF)],
        "Da witches freeze da water round you. Keep movin', and don't let dem get behind you.",
        "Brine Court, dey called demselves, and dey wear a crowned eel on deir shields. Dat's no name from da old "
        "stories, and dat worries me more.", zone=REEF, requires_quests=["pw_spur_runners"],
        nxt="pw_the_edge_of_the_shallows"))
    a(Q("pwq_the_crowned_eel", "The Crowned Eel", "item:pwq_brine_order", "Eelsealed",
        "The order's written on sharkskin in a hand that flows like seaweed, and the seal's a crowned eel. Most of "
        "it's beyond you, but one name comes up again and again: Queen Sythara. Whoever she is, she's sent her "
        "Brine Court to count the reef, and she wants to know who lives above it. Tide-Speaker Zabari's people "
        "remember the old naga, so she might read more of it than you can. Take the order back to Pearlwatch and "
        "show it to Zabari.",
        [deliver("pwq_brine_order", "The Brine Court's order shown to Tide-Speaker Zabari")],
        "Zabari's in the Troll Quarter on the south arm. She'll want to see the seal.",
        "Sythara, is it? My grandmother's grandmother never said dat name, and she said all of dem. Dis is somebody "
        "new, and she's countin' us. I'll keep dis, and I'll keep watchin'.", turn_in_npc_id=ZABARI, zone=REEF))
    a(Q("pw_the_edge_of_the_shallows", "The Edge of the Shallows", NENEK, "Edgewatch",
        "Zabari tells me there are naga on the wall, and you tell me the holes hum. My grandmother's grandmother "
        "had a word for water that's paying attention, and I haven't needed it till now. Before anybody goes any "
        "deeper, I want you to see where the Shallows stop. Swim to the end of the middle spur, to the Drop-off, "
        "and look down the wall at the kelp. Don't go over, because your pearl will let you down long before the "
        "bottom does.",
        [explore(DROP_OFF, "The Drop-off", REEF)],
        "Look all you like from the lip, then swim home. I'll be on the platform, worrying.",
        "Green, all the way down, with light in it like a church. That's the Kelp Forest, and your pearl's too "
        "shallow for it yet. We'll make it deeper, you and I, but not today.", zone=REEF))
    return out
