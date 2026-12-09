"""
Callboard dailies, batch G: the Burning Steppes, East, West and the Scorch (tools/callboard_content.py has the rules).

Kyle, 9 Dec 2026: "do we have cycleable callboard quests for burning stepps? since its 52+" and "we have callboard at lvl
60 but they can send to zones 52+". A set is one elite (one of the map's three rares), two kill notices, one gather and
one other. The posters are Flame Crest's people (Commander Gorrash Bloodfang, Scout-Master Vashka, Seer Utakh, Wind
Rider Oshka, Lookout Grenth, Grunt Morga, Tanner Dulma, Herbalist Altan, Cook Saule, Miner Grolt Deepvein, Weaver
Zazji) and the Nine Banners (Aigerim, Baatar, Herd-Master Ganbold, Grandmother Zhanar, Rider Daulet, Shaman Enkhjin),
saying only what they already say in their own quests.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

ES, WS, SC = "The East Steppes", "The West Steppes", "The Scorch"

# =====================================================================================================================
# THE EAST STEPPES (51-54). Rares: Old Greymane (the Kopjes), Volchan (the Smoke Line), Gorgon'och (the Altar).
# =====================================================================================================================
ZONES["east_steppes"] = dict(name="The East Steppes", sets=[
    [
        dict(id="cb_es_greymane", title="Wanted: Old Greymane", group=True,
             desc=("A bounty notice with a wolf's head drawn on it, badly, by somebody who has clearly never stood close "
                   "to a wolf: Old Greymane leads the packs on the kopjes, and he's grown cunning enough to cut a herd in "
                   "half and run one half off a ledge. The herders have lost forty head to him since the thaw. He's grey "
                   "to the muzzle and he won't come at a single rider, only at a crowd. Take a crowd, then, and finish "
                   "him. Signed by Herd-Master Ganbold, Flame Crest."),
             objectives=[BOSS("Old Greymane", ES, "Kill Old Greymane on the Kopjes")],
             accept=("He dens among the kopjes in the middle of the grass. If he runs, don't chase him into the rocks, "
                     "because that's what he wants."),
             done=("Greymane's pelt is on the yard fence, and the remounts slept through the night for the first time "
                   "this month. Your pay's under the board, from Ganbold.")),
        dict(id="cb_es_cart_road", title="Everything Wants the Carts",
             desc=("Pinned by the Commander's own hand, in an orc's square letters pressed hard enough to tear the paper: "
                   "the supply carts up from the Cauldron road don't reach the ridge with all their wheels. Wolves trail "
                   "them, vultures circle them, the grass catches fire under them and the worg riders off the ridge road "
                   "pick at whatever's left. I want the road taught a lesson. Signed, Commander Gorrash Bloodfang."),
             objectives=[K("Steppe Wolf", 4, ES, "Steppe Wolves on the Cauldron Road"),
                         K("Steppe Ash Vulture", 3, ES, "Steppe Ash Vultures over the Grass Sea"),
                         K("Grassfire Elemental", 3, ES, "Grassfire Elementals in the Grass Sea"),
                         K("Ridge Worg Rider", 3, ES, "Ridge Worg Riders on the Ridge Road")],
             accept=("Walk the Cauldron road north and the ridge road east. The carters will cheer you, and then they'll "
                     "ask you to push."),
             done=("Two carts in, all wheels, nothing on fire. The Commander says that's adequate, which from him is a "
                   "parade. Marks are under the board.")),
        dict(id="cb_es_altar", title="The Altar Is Loud Again",
             desc=("A scrap of hide with charcoal writing, signed by the Seer: the ogres at the Altar of Storms are "
                   "calling the sky down again, and every bolt they bring starts a fire somewhere on the grass. The "
                   "stormcallers chant, the bound spirits answer and the maulers stand guard so nobody interrupts. I'd "
                   "like them interrupted. Signed by Seer Utakh, Flame Crest."),
             objectives=[K("Altar Stormcaller", 4, ES, "Altar Stormcallers at the Altar of Storms"),
                         K("Bound Storm Spirit", 3, ES, "Bound Storm Spirits at the Altar of Storms"),
                         K("Dreadmaul Mauler", 3, ES, "Dreadmaul Maulers guarding the altar"),
                         K("Ridge Outrunner", 3, ES, "Ridge Outrunners watching the altar road")],
             accept=("Break the stormcallers first, because the spirits only stay while somebody's calling them. Mind "
                     "your head when the sky goes green."),
             done=("The sky over the altar is plain grey again, and plain grey is a lovely colour. Marks are under the "
                   "board, with a blessing from Utakh.")),
        dict(id="cb_es_mica", title="Mica for the Polishers",
             desc=("Pinned by the miner, with a thumbprint of grey dust in the corner: the basilisks on the kopjes grow "
                   "mica in their scales, and the granite that walks round there's half mica already. Ground fine, it's "
                   "the best polish for mithril I've ever used, and the smiths on the ridge have run out. The orcs laugh "
                   "at me for polishing anything, so I don't ask them. Signed by Miner Grolt Deepvein, Flame Crest."),
             objectives=[F("cb_es_mica", 6, "Kopje mica from the basilisks and walking granite")],
             items={"cb_es_mica": ("Kopje Mica", "A flake of glittering mica the size of a palm, peeled off a basilisk's "
                                   "back or knocked out of a granite elemental. It shines like a mirror nobody's cleaned.",
                                   ["Kopje Basilisk", "Granite Elemental"])},
             accept=("The basilisks on the kopjes carry the cleanest flakes. Don't look one in the eye while you're "
                     "peeling it, because that's how you end up as more granite."),
             done=("Six flakes, and two of them clean enough to shave in. The ridge's smiths will stop sulking now. "
                   "Marks are under the board, from Grolt.")),
        dict(id="cb_es_first_camp", title="Has Anybody Been to the First Camp?",
             desc=("Written in a neat hand by the Banners' envoy, with a little drawing of a teapot at the bottom: the "
                   "First Camp is where we pitched our gers when we came through, and nobody's been back since the "
                   "whelps took it. I left a kettle there. It was a good kettle. Would somebody walk past the camp, the "
                   "kopjes and the smoke line, and tell me whether the steppe out there's still ours or the fire's. "
                   "Signed by Baatar of the Nine Banners, Flame Crest."),
             objectives=[X(ES, "The First Camp", "Look over the First Camp"),
                         X(ES, "The Kopjes", "Look over the Kopjes"),
                         X(ES, "The Smoke Line", "Look over the Smoke Line")],
             accept=("Just look, and come back. If you see a kettle, don't bring it, because you'll only get my hopes "
                     "up."),
             done=("Still ours, you say, and the kettle's still there, upside down on a post where somebody's left it "
                   "for me. That's the best news I've had all season. Marks are under the board, from Baatar.")),
    ],
    [
        dict(id="cb_es_volchan", title="Wanted: Volchan", group=True,
             desc=("Pinned by the Scout-Master, with a burn mark through one corner that she's left on purpose: the "
                   "thing in the Smoke Line that the herders call Volchan is a grass fire that learned to think. It "
                   "walks the line every dusk and lights whatever's left standing, and it lit two of my scouts last "
                   "week. They lived, which they keep reminding me. Take a group and put it out for good. Signed by "
                   "Scout-Master Vashka, Flame Crest."),
             objectives=[BOSS("Volchan", ES, "Kill Volchan on the Smoke Line")],
             accept=("Volchan walks the Smoke Line at the edge of the grass. Bring water, bring frost if you've got it, "
                     "and don't stand downwind."),
             done=("The Smoke Line's only smoke now. My scouts would like you to know they're very grateful and that "
                   "they were nearly fine. Pay's under the board, from Vashka.")),
        dict(id="cb_es_dreadmaul", title="The Rock Is Full Again",
             desc=("Pinned by the Commander, and underlined twice: the Dreadmaul at the rock have bred back faster than "
                   "the Warlord's head stayed on its spike. Brutes on the slopes, maulers at the top, warhounds running "
                   "the herds at night. If they're allowed to get comfortable, they'll come back up the ridge. Make them "
                   "uncomfortable. Signed, Commander Gorrash Bloodfang."),
             objectives=[K("Dreadmaul Brute", 4, ES, "Dreadmaul Brutes on Dreadmaul Rock"),
                         K("Dreadmaul Mauler", 3, ES, "Dreadmaul Maulers at the top of the rock"),
                         K("Dreadmaul Warhound", 4, ES, "Dreadmaul Warhounds round the rock"),
                         K("Ridge Worg Rider", 3, ES, "Ridge Worg Riders running with the Dreadmaul")],
             accept=("Up the rock, the usual way. The hounds smell you long before the ogres see you, so kill the hounds "
                     "first."),
             done=("The rock's quiet, and the herders have stopped sleeping with their boots on. Marks are under the "
                   "board.")),
        dict(id="cb_es_kopje_walk", title="Rocks That Get Up",
             desc=("A careful note in charcoal, signed by the Wind Rider: from the air the kopjes look like piles of "
                   "granite, and some of the piles move. The granite walks, the basilisks bask on top of it and the "
                   "grass catches fire round both of them. My wyvern won't land there any more, and she's braver than me. "
                   "Signed by Wind Rider Oshka, Flame Crest."),
             objectives=[K("Granite Elemental", 4, ES, "Granite Elementals on the Kopjes"),
                         K("Kopje Basilisk", 4, ES, "Kopje Basilisks on the Kopjes"),
                         K("Grassfire Elemental", 3, ES, "Grassfire Elementals round the Kopjes"),
                         K("Steppe Wolf", 3, ES, "Steppe Wolves hunting round the Kopjes")],
             accept=("They're all on the kopjes in the middle of the grass. If a rock looks at you, it's not a rock."),
             done=("My wyvern landed on a kopje this morning and nothing got up underneath her. She's very proud of "
                   "herself. Marks are under the board, from Oshka.")),
        dict(id="cb_es_fetishes", title="Feathers, Teeth and Copper Wire",
             desc=("Pinned by the Seer, in the careful hand of somebody who doesn't write often: the ogres who call the "
                   "storm carry fetishes of feathers, teeth and copper wire, and every one hums with the storm it's "
                   "caught. Bring me the fetishes and I'll let the storms out slowly, over the water barrels, where "
                   "they'll do some good. The spirits and the maulers carry them too. Signed by Seer Utakh, Flame Crest."),
             objectives=[F("cb_es_fetish", 6, "Storm fetishes from the altar's ogres and spirits")],
             items={"cb_es_fetish": ("Humming Storm Fetish", "Feathers, teeth and copper wire bound into a knot, and "
                                     "it hums. Your hair stands up while you hold it.",
                                     ["Altar Stormcaller", "Bound Storm Spirit", "Dreadmaul Mauler"])},
             accept=("Keep them apart from each other in your pack. Two fetishes touching will have an argument, and "
                     "you'll be standing between them."),
             done=("Six fetishes, all humming, and the barrels are going to be full by morning. Marks are under the "
                   "board, from Utakh.")),
        dict(id="cb_es_ridge_watch", title="The Ridge Road Watch",
             desc=("A note in big round letters, with a drawing of a very small grunt next to a very big gate: the "
                   "ridge road's posts haven't been walked since the last watch went sick on Saule's fish. Walk the ridge "
                   "road, the Cauldron road and the edge of the Grass Sea, and come back and tell me nothing happened. "
                   "I'd like to hear that once. Signed by Grunt Morga, the South Gate."),
             objectives=[X(ES, "The Ridge Road", "Walk the Ridge Road"),
                         X(ES, "The Cauldron Road", "Walk the Cauldron Road"),
                         X(ES, "The Grass Sea", "Walk the edge of the Grass Sea")],
             accept=("Don't eat anything Saule gives you before you go. I'm not saying it was the fish. I'm saying it "
                     "was the fish."),
             done=("Nothing happened, you say, and you said it the way I like. Marks are under the board, from "
                   "Morga.")),
    ],
    [
        dict(id="cb_es_gorgonoch", title="Wanted: Gorgon'och", group=True,
             desc=("Pinned by the Commander with a dagger, which seems unnecessary: Gorgon'och is the biggest ogre at "
                   "the Altar of Storms, and he's started calling the lightning down himself instead of making his "
                   "shamans do it. He's set fire to half the east grass. He wears the Warlord's old helmet now, and it "
                   "doesn't suit him. Take a group, and take the helmet off him. Signed, Commander Gorrash Bloodfang."),
             objectives=[BOSS("Gorgon'och", ES, "Kill Gorgon'och at the Altar of Storms")],
             accept=("He stands at the altar with his arms up, shouting at the sky. Hit him while he's busy shouting."),
             done=("The helmet's on my desk, dented, and the grass east of the altar is only smouldering. Pay's under "
                   "the board.")),
        dict(id="cb_es_smoke", title="Things in the Smoke",
             desc=("Written by the herbalist on a page torn out of his plant book, with a pressed leaf still stuck to "
                   "it: something walks in the smoke along the Smoke Line, wraiths with the faces of people who choked "
                   "there, and the grass elementals walk with them. The vultures follow both for whatever falls. My "
                   "grandfather would've told you not to look at the wraiths' faces, so I'm telling you. Signed by "
                   "Herbalist Altan, Flame Crest."),
             objectives=[K("Smoke-Choked Wraith", 4, ES, "Smoke-Choked Wraiths on the Smoke Line"),
                         K("Grassfire Elemental", 4, ES, "Grassfire Elementals on the Smoke Line"),
                         K("Steppe Ash Vulture", 3, ES, "Steppe Ash Vultures over the Smoke Line"),
                         K("Camp-Raiding Whelp", 3, ES, "Camp-Raiding Whelps diving through the smoke")],
             accept=("Go at noon, when the smoke's thinnest. At dusk you can't tell the wraiths from the smoke, and "
                     "neither can they."),
             done=("The smoke's thinner, and the sungrass along the line is coming up green under it. Marks are "
                   "under the board, from Altan.")),
        dict(id="cb_es_camp_whelps", title="Whelps in Baatar's Kettle",
             desc=("Pinned by the Banners' envoy, with a second little teapot drawn crying: the whelps have moved into "
                   "the First Camp, and one of them is sleeping in my kettle. I've seen it through the glass. The wolves "
                   "and vultures round the camp eat whatever the whelps leave. Please clear the camp, and please don't "
                   "dent the kettle. Signed by Baatar of the Nine Banners, Flame Crest."),
             objectives=[K("Camp-Raiding Whelp", 5, ES, "Camp-Raiding Whelps at the First Camp"),
                         K("Steppe Wolf", 3, ES, "Steppe Wolves round the First Camp"),
                         K("Steppe Ash Vulture", 3, ES, "Steppe Ash Vultures over the First Camp"),
                         K("Grassfire Elemental", 3, ES, "Grassfire Elementals the whelps set walking")],
             accept=("The kettle is copper, with a dent already on the left side. That dent is mine, and I'd like it to "
                     "stay the only one."),
             done=("You got the whelp out of my kettle without a new dent. I'm going to make tea in it tonight and "
                   "think about you. Marks are under the board, from Baatar.")),
        dict(id="cb_es_pelts", title="Coats Before the Cold",
             desc=("Pinned by the tanner, with a tuft of grey fur tied to the pin: on the steppe a winter coat is a wolf "
                   "pelt lined with felt, and the cold's coming down off the mountain early. The wolves on the grass, the "
                   "worgs under the ridge riders and the warhounds at the rock all have good fur. The children need coats "
                   "first. Signed by Tanner Dulma, Flame Crest."),
             objectives=[F("cb_es_pelt", 6, "Thick pelts from the wolves, worgs and warhounds")],
             items={"cb_es_pelt": ("Thick Steppe Pelt", "A grey pelt with a winter undercoat coming in, dense enough to "
                                   "sleep on. It smells of grass smoke.",
                                   ["Steppe Wolf", "Ridge Worg Rider", "Dreadmaul Warhound"])},
             accept=("Skin them clean and don't cut through the middle, because a pelt with a hole in the middle's only "
                     "a draught you're wearing."),
             done=("Six pelts, and the first two coats are already being cut. Marks are under the board, from Dulma.")),
        dict(id="cb_es_altar_look", title="What Does the Altar Look Like Now?",
             desc=("A careful note from the Wind Rider, who has drawn the altar from above, rather well: I need somebody "
                   "on the ground to tell me what I can't see from my wyvern. Walk the altar, the rock and the kopjes, "
                   "and tell me whether the ogres are building anything new. My wyvern says no, but she says no to "
                   "everything. Signed by Wind Rider Oshka, Flame Crest."),
             objectives=[X(ES, "The Altar of Storms", "Look over the Altar of Storms"),
                         X(ES, "Dreadmaul Rock", "Look over Dreadmaul Rock"),
                         X(ES, "The Kopjes", "Look over the Kopjes")],
             accept=("Look and go. You'll be tempted to start a fight at the altar, so take a deep breath before you get "
                     "there."),
             done=("Nothing new at the altar, nothing new on the rock. My wyvern was right, and she'll be unbearable "
                   "about it. Marks are under the board, from Oshka.")),
    ],
])

# =====================================================================================================================
# THE WEST STEPPES (54-57). Rares: Khan of Wolves (the Burn Line), Unegen the Grave-Shaman (the Kurgan Field),
# Smokeveil (the Black Grass).
# =====================================================================================================================
ZONES["west_steppes"] = dict(name="The West Steppes", sets=[
    [
        dict(id="cb_ws_khan", title="Wanted: The Khan of Wolves", group=True,
             desc=("Written by Aigerim herself, in a hand that doesn't waste ink: there's a wolf on the burn line the "
                   "children call the Khan, because he walks in front of the fire and the fire follows him. My eagle has "
                   "seen him three times and wouldn't stoop on him once. A wolf an eagle won't touch is a wolf I want "
                   "dead. You'll want friends with you. Signed by Aigerim of the Nine Banners."),
             objectives=[BOSS("Khan of Wolves", WS, "Kill the Khan of Wolves on the Burn Line")],
             accept=("He's on the burn line, always in front of it, never behind. When you see the grass catch, look "
                     "for him in the smoke."),
             done=("The burn line moved back a hand's width last night, my riders say. The Khan's pelt is going to "
                   "the youngest herder in the camp. Your pay's under the board, from Aigerim.")),
        dict(id="cb_ws_burn_line", title="The Line Is Closer",
             desc=("Pinned by the burn line's rider, who has measured, with knots on a string: the burn line is closer "
                   "to the camp today than yesterday, by two knots. The burners carry the fire, the grass elementals "
                   "spread it and the wraiths walk in what's left. The whelps fly over all of it, laughing, I swear. "
                   "Push them all back. Signed by Rider Daulet, the Burn Line."),
             objectives=[K("Black Dragonspawn Burner", 4, WS, "Black Dragonspawn Burners on the Burn Line"),
                         K("Burning Grass Elemental", 4, WS, "Burning Grass Elementals on the Burn Line"),
                         K("Burn Line Wraith", 3, WS, "Burn Line Wraiths on the Burn Line"),
                         K("Burn Line Whelp", 3, WS, "Burn Line Whelps over the Burn Line")],
             accept=("Start with the burners, because they carry the fire. The rest follow the fire, and a fire with "
                     "nobody carrying it starves."),
             done=("One knot back, today. I'll measure again in the morning, and I'll measure with a smile. Marks are "
                   "under the board, from Daulet.")),
        dict(id="cb_ws_kurgan_field", title="The Old Ones Are Walking",
             desc=("Pinned by Grandmother Zhanar, and copied out in Common by one of the children, who has drawn a "
                   "horse in the margin: the kurgans came through with the grass, and the riders under them came too. "
                   "Now the wights walk the field, the archers stand on the mounds and the shades drift between them. "
                   "At home we never dug into them, because you don't. Something here has dug into them anyway. Signed by Grandmother Zhanar."),
             objectives=[K("Kurgan Wight", 4, WS, "Kurgan Wights on the Kurgan Field"),
                         K("Kurgan Archer", 4, WS, "Kurgan Archers on the mounds"),
                         K("Kurgan Barrow-Shade", 3, WS, "Kurgan Barrow-Shades on the Kurgan Field"),
                         K("Black Grass Hound", 3, WS, "Black Grass Hounds digging at the mounds")],
             accept=("Be respectful with them. They were somebody's grandfathers once, and they didn't ask to get up."),
             done=("The field is quiet again, and I've tied a blue scarf to every mound you passed. Marks are under "
                   "the board, from Zhanar.")),
        dict(id="cb_ws_plaques", title="Gold That Walks",
             desc=("Pinned by the Banners' shaman, in a hand that slants hard to the right: the old riders were buried "
                   "with their gold, little plaques of stags and horses sewn onto their coats. Now they're walking, and "
                   "the gold walks with them, and the Blackrock warcamp would love to melt it down. Bring me the plaques "
                   "and I'll put them back where they belong. Signed by Shaman Enkhjin."),
             objectives=[F("cb_ws_plaque", 6, "Gold plaques from the walking kurgan dead")],
             items={"cb_ws_plaque": ("Kurgan Gold Plaque", "A little gold plaque of a stag with its legs folded under it, "
                                     "with a thread hole at each corner. It's very old and very cold.",
                                     ["Kurgan Wight", "Kurgan Archer", "Kurgan Barrow-Shade"])},
             accept=("Carry them face down, so they can't see where they're going. That's what my grandmother said, and "
                     "I've never argued with her."),
             done=("Six plaques, face down, and I'll take them back tonight with milk and a song. Marks are under the "
                   "board, from Enkhjin.")),
        dict(id="cb_ws_golden_edge", title="Is the Golden Edge Still Gold?",
             desc=("Pinned by Herd-Master Ganbold, with the Banners' nine tassels drawn along the bottom: the Golden Edge "
                   "is where the grass is still good, and the horses need to graze somewhere that isn't on fire. Ride "
                   "the Golden Edge, the ridge road and the banners' camp, and tell me where the grass is longest. The horses "
                   "can't tell me themselves, though they try. Signed by Herd-Master Ganbold, Flame Crest."),
             objectives=[X(WS, "The Golden Edge", "Ride the Golden Edge"),
                         X(WS, "The Ridge Road", "Ride the Ridge Road"),
                         X(WS, "The Banners' Camp", "Ride past the Banners' Camp")],
             accept=("You don't need a horse. You need eyes, and the patience to look at grass for longer than you'd "
                     "like."),
             done=("Longest by the camp, you say, and greenest on the ridge. The herds go up tomorrow. Marks are under "
                   "the board, from Ganbold.")),
    ],
    [
        dict(id="cb_ws_unegen", title="Wanted: Unegen the Grave-Shaman", group=True,
             desc=("Pinned by Grandmother Zhanar, and this time she's written it herself, slowly, in Kazakh and then in "
                   "Common: Unegen was a shaman when the riders were buried, and he's the one who woke them. He stands in "
                   "the Kurgan Field and calls the old ones out of the ground one by one. He was a liar when he was "
                   "alive, and he's a liar now. Put him back under. Signed by Grandmother Zhanar."),
             objectives=[BOSS("Unegen the Grave-Shaman", WS, "Kill Unegen the Grave-Shaman on the Kurgan Field")],
             accept=("He'll tell you he's protecting them. He's lying to you, so don't let him talk for long."),
             done=("He's quiet, and the mounds are quiet, and I'm going to sleep for a day. Your pay's under the "
                   "board, from Zhanar.")),
        dict(id="cb_ws_warcamp", title="The Warcamp Sends Riders",
             desc=("Pinned by the Commander, who has drawn the warcamp from memory and labelled every tent: the "
                   "Blackrock warcamp under the mountain sends its grunts out every morning and its warcallers stand on "
                   "the walls telling them how brave they are. The warlocks call worse things out of the smoke. Go and "
                   "make the walls less crowded. Signed, Commander Gorrash Bloodfang."),
             objectives=[K("Warcamp Grunt", 4, WS, "Warcamp Grunts at the Blackrock Warcamp"),
                         K("Warcamp Warcaller", 3, WS, "Warcamp Warcallers on the warcamp walls"),
                         K("Warcamp Warlock", 3, WS, "Warcamp Warlocks in the warcamp"),
                         K("Burn Line Whelp", 3, WS, "Burn Line Whelps roosting on the warcamp walls")],
             accept=("Kill the warcallers and the grunts lose their nerve. Kill the warlocks and they lose their "
                     "friends."),
             done=("No riders out of the warcamp this morning. The Banners noticed, and they sent tea up the ridge to "
                   "me, which I didn't ask for and drank. Marks are under the board.")),
        dict(id="cb_ws_black_grass", title="Hounds in the Black Grass",
             desc=("Pinned by the South Gate's grunt, in big round letters: something's breeding hounds in the black "
                   "grass, black as the ash, and they smoulder when they run. The barrow-shades drift through it at night "
                   "and the wraiths come in off the burn line. My gate is the closest gate, and I'd like it to stay a "
                   "gate. Signed by Grunt Morga, the South Gate."),
             objectives=[K("Black Grass Hound", 5, WS, "Black Grass Hounds in the Black Grass"),
                         K("Kurgan Barrow-Shade", 3, WS, "Kurgan Barrow-Shades drifting in the Black Grass"),
                         K("Burn Line Wraith", 3, WS, "Burn Line Wraiths on the edge of the Black Grass"),
                         K("Black Dragonspawn Burner", 3, WS, "Black Dragonspawn Burners at the edge of the Black Grass")],
             accept=("The hounds smoulder, so you'll see them coming at night. In the day you'll only smell them, and "
                     "you'll wish you hadn't."),
             done=("My gate's still a gate. I checked twice. Marks are under the board, from Morga.")),
        dict(id="cb_ws_embers", title="Torches That Never Go Out",
             desc=("Pinned by Aigerim, with her eagle's feather tucked under the pin: the torches the burners carry never "
                   "quite go out, and Seer Utakh wants to know why. If something's feeding them from the mountain, the "
                   "fire will never stop. Bring me the embers from their torches, and from the grass that walks, and "
                   "we'll find out what's in them. Signed by Aigerim of the Nine Banners."),
             objectives=[F("cb_ws_ember", 6, "Undying embers from the burners and the walking grass")],
             items={"cb_ws_ember": ("Undying Ember", "A coal the size of a walnut that won't go out, even in snow. It's "
                                    "warm through any glove and it ticks, very quietly, like it's counting.",
                                    ["Black Dragonspawn Burner", "Burning Grass Elemental"])},
             accept=("Carry them in a tin, and carry the tin away from anything you love. My eagle won't fly near them, "
                     "and she's never wrong."),
             done=("Six embers, ticking, and Utakh's face when he heard them was something I'll keep. Marks are under "
                   "the board, from Aigerim.")),
        dict(id="cb_ws_kurgans_count", title="Counting the Mounds",
             desc=("Pinned by the Banners' shaman, with nine little mounds drawn in a row: I count the kurgans every "
                   "month, to see whether any more have been dug into. Walk the Kurgan Field, the Black Grass and the "
                   "Burn Line's edge, and count what's open. Don't step on any of them, please. Signed by Shaman "
                   "Enkhjin."),
             objectives=[X(WS, "The Kurgan Field", "Count the open mounds on the Kurgan Field"),
                         X(WS, "The Black Grass", "Count the open mounds in the Black Grass"),
                         X(WS, "The Burn Line", "Count the open mounds along the Burn Line")],
             accept=("If you step on one by accident, say sorry out loud. It costs nothing and it might matter."),
             done=("No new ones open this month. I'll tie a blue scarf to the cairn and say thank you to the sky. "
                   "Marks are under the board, from Enkhjin.")),
    ],
    [
        dict(id="cb_ws_smokeveil", title="Wanted: Smokeveil", group=True,
             desc=("Pinned by the Scout-Master with a note scrawled underneath in another hand that just says, it's "
                   "real: Smokeveil walks the Black Grass at night and wears the smoke like a cloak, and my scouts keep "
                   "walking into it by accident. When they come out they can't remember their own names for an hour. One "
                   "of them still thinks he's a horse. Take a group and burn the cloak off it. Signed by Scout-Master "
                   "Vashka, Flame Crest."),
             objectives=[BOSS("Smokeveil", WS, "Kill Smokeveil in the Black Grass")],
             accept=("Smokeveil's in the Black Grass after dark. If you start forgetting things, shout your name until "
                     "you stop."),
             done=("Smokeveil's gone, and my scout's stopped eating grass, mostly. Pay's under the board, from "
                   "Vashka.")),
        dict(id="cb_ws_golden_wolves", title="The Golden Edge Is Hungry",
             desc=("Pinned by the Banners' cook, who signs with a ladle: the wolves on the Golden Edge have learned to "
                   "follow the herds and the kites have learned to follow the wolves, and between them they eat the "
                   "lambs. The whelps from the burn line have started coming up for the leftovers. I'd like to feed the "
                   "camp before they feed themselves. Signed by Cook Saule, Flame Crest."),
             objectives=[K("Golden Edge Wolf", 4, WS, "Golden Edge Wolves on the Golden Edge"),
                         K("Grassland Kite", 4, WS, "Grassland Kites over the Golden Edge"),
                         K("Burn Line Whelp", 3, WS, "Burn Line Whelps raiding the Golden Edge"),
                         K("Black Dragonspawn Burner", 3, WS, "Black Dragonspawn Burners creeping up from the burn line")],
             accept=("They work together, so break them apart. Kill the kites first and the wolves lose their eyes."),
             done=("Lambs all counted and all present, and there's mutton broth tonight for whoever wants it. Marks "
                   "are under the board, from Saule.")),
        dict(id="cb_ws_ridge_west", title="Riders on the West Ridge",
             desc=("Pinned by the Wind Rider, who has drawn arrows on a little map: the Blackrock riders come up the "
                   "west ridge road from the warcamp to test how far they can get. The warlocks ride with them now, and "
                   "the whelps fly over the lot. Break the next ones up before they reach the camp. Signed by Wind Rider "
                   "Oshka, Flame Crest."),
             objectives=[K("Warcamp Grunt", 4, WS, "Warcamp Grunts on the west ridge"),
                         K("Warcamp Warlock", 3, WS, "Warcamp Warlocks riding with them"),
                         K("Burn Line Whelp", 4, WS, "Burn Line Whelps over the ridge road"),
                         K("Warcamp Warcaller", 3, WS, "Warcamp Warcallers leading the riders")],
             accept=("From the air I can see them coming a long way off, so they'll be where I said. I'm never wrong "
                     "from the air."),
             done=("Nobody came up the ridge road this morning, and my wyvern got a nap in. Marks are under the board, "
                   "from Oshka.")),
        dict(id="cb_ws_ash", title="Black Grass Ash",
             desc=("Pinned by the herbalist, with a smear of grey on it that he's labelled, helpfully, as ash: the ash "
                   "in the Black Grass isn't from any fire I know, and the hounds that breed in it carry it in their fur. "
                   "The wraiths shed it as they walk. I want enough to find out what it is, before it reaches the good "
                   "grass. Signed by Herbalist Altan, Flame Crest."),
             objectives=[F("cb_ws_ash", 6, "Black grass ash from the hounds and wraiths")],
             items={"cb_ws_ash": ("Pouch of Black Ash", "A leather pouch of ash so fine it pours like water. It doesn't "
                                  "smell of smoke. It smells of nothing, which is worse.",
                                  ["Black Grass Hound", "Burn Line Wraith"])},
             accept=("Tie the pouches tight and don't breathe it in. I did, once, and I dreamed about the colour grey "
                     "for a week."),
             done=("Six pouches, and Old Saran says it's what's left when grass forgets it was alive. I'll be thinking "
                   "about that all night. Marks are under the board, from Altan.")),
        dict(id="cb_ws_warcamp_look", title="What's the Warcamp Doing?",
             desc=("Pinned by the Lookout, with a spyglass drawn in the corner that's longer than the note: from the "
                   "lookout I can see the warcamp's fires, but not what's under them. Walk past the warcamp, the black "
                   "grass and the ridge road, and tell me whether they're building something. If they are, I'd like to know "
                   "before it's finished. Signed by Lookout Grenth, "
                   "Flame Crest."),
             objectives=[X(WS, "The Blackrock Warcamp", "Look over the Blackrock Warcamp"),
                         X(WS, "The Black Grass", "Look over the Black Grass"),
                         X(WS, "The Ridge Road", "Look over the west Ridge Road")],
             accept=("Don't stop to fight. If they see you looking, they'll start building faster just to annoy me."),
             done=("Nothing new, you say, only more tents. More tents I can live with. Marks are under the board, "
                   "from Grenth.")),
    ],
])

# =====================================================================================================================
# THE SCORCH (58-60). Rares: Cinderhide (the Hunting Ground), the Glass Colossus (the Ember Clutch), Overlord Gorrok
# (Blackrock Stronghold).
# =====================================================================================================================
ZONES["scorch"] = dict(name="The Scorch", sets=[
    [
        dict(id="cb_sc_cinderhide", title="Wanted: Cinderhide", group=True,
             desc=("Pinned by the Wind Rider, who has crossed out three earlier drafts on the same page: Cinderhide is "
                   "the biggest drake on the hunting ground, and he's the one who marks a herd and calls the others down "
                   "on it. He took a wyvern out of the air last week, rider and all. The rider walked home. The wyvern "
                   "didn't. Take a group and bring him down. Signed by Wind Rider Oshka, Flame Crest."),
             objectives=[BOSS("Cinderhide", SC, "Kill Cinderhide on the Hunting Ground")],
             accept=("He circles the hunting ground and lands to feed. Catch him on the ground, because nobody catches "
                     "him in the air."),
             done=("The hunting ground's quiet and my riders are flying low again. That wyvern was called Pebble, and "
                   "I'll tell her you did it. Pay's under the board, from Oshka.")),
        dict(id="cb_sc_glass_plain", title="The Glass Walks",
             desc=("Pinned by the North Gate's grunt, who has underlined the word walks: the riders coming back off the "
                   "Scorch say the glass walks, and they aren't joking. Golems made of it march the plain, flamewalkers "
                   "stride across it and the hounds run between them. I'd like the plain a bit less busy before the next "
                   "riders go out. Signed by Grunt Thrag, the North Gate."),
             objectives=[K("Glass Golem", 4, SC, "Glass Golems on the Glass Plain"),
                         K("Scorch Flamewalker", 4, SC, "Scorch Flamewalkers on the Glass Plain"),
                         K("Scorch Hound", 3, SC, "Scorch Hounds on the Glass Plain"),
                         K("Glasshide Crawler", 3, SC, "Glasshide Crawlers at the edge of the plain")],
             accept=("The golems are slow and the flamewalkers aren't. Kill the quick ones first."),
             done=("The riders came back with all their boots on, which for the Scorch is a holiday. Marks are under "
                   "the board, from Thrag.")),
        dict(id="cb_sc_bone_field", title="Pickers on the Bone Field",
             desc=("Pinned by the Lookout, who's drawn the ribs from far away, very small: the dragons bring down whatever "
                   "they hunt and leave the bones on the field, and the scavengers have moved in. Vultures pick the "
                   "ribs, crawlers live under them and the golems wander in to stand there for no reason I can see. Clear "
                   "them out so my scouts can count the bones. Signed by Lookout Grenth, Flame Crest."),
             objectives=[K("Bone Field Vulture", 4, SC, "Bone Field Vultures on the Bone Field"),
                         K("Glasshide Crawler", 4, SC, "Glasshide Crawlers under the ribs"),
                         K("Glass Golem", 3, SC, "Glass Golems standing on the Bone Field"),
                         K("Scorch Hound", 3, SC, "Scorch Hounds nosing round the ribs")],
             accept=("The crawlers hide under the biggest ribs. Knock on the bone before you walk past it."),
             done=("My scouts counted the bones, and there are more than there were. That's not good news, but it's "
                   "news. Marks are under the board, from Grenth.")),
        dict(id="cb_sc_glass", title="Glass With the Fire Still In",
             desc=("Pinned by the weaver, in a hand that loops: da golems on da Scorch be made of glass dat still has "
                   "da fire in it, mon, and ground fine it holds an enchantment like nothing else I ever worked. Da "
                   "crawlers carry shards of it on dere backs. Bring me some and I'll make you somet'ing pretty, maybe. "
                   "Signed by Weaver Zazji, Flame Crest."),
             objectives=[F("cb_sc_glass", 6, "Scorch glass from the golems and crawlers")],
             items={"cb_sc_glass": ("Shard of Scorch Glass", "A black shard of glass with a thread of fire still moving "
                                    "inside it, very slowly, like a worm in amber.",
                                    ["Glass Golem", "Glasshide Crawler"])},
             accept=("Wrap dem in wool, mon. If two of dem touch in your pack, you gonna hear about it all da way home."),
             done=("Six shards, and one of dem got a whole little sunset inside. I'm keepin' dat one. Marks are under "
                   "da board, from Zazji.")),
        dict(id="cb_sc_road", title="The Scorched Road Run",
             desc=("Pinned by the Commander, who has drawn the road as a single straight line and then a lot of angry "
                   "circles: the Scorched Road is the only way to the stronghold, and I want it watched. Walk the road, "
                   "the glass plain and the bone field, and come back and tell me where the dragons are landing. A road "
                   "nobody lands on is a road we can use. Signed, Commander Gorrash Bloodfang."),
             objectives=[X(SC, "The Scorched Road", "Walk the Scorched Road"),
                         X(SC, "The Glass Plain", "Walk the Glass Plain"),
                         X(SC, "The Bone Field", "Walk the Bone Field")],
             accept=("Wear boots you don't mind ruining. Everything on the Scorch ruins boots."),
             done=("Landing on the bone field, you say, and never on the road. Then the road's ours. Marks are under "
                   "the board.")),
    ],
    [
        dict(id="cb_sc_colossus", title="Wanted: The Glass Colossus", group=True,
             desc=("Pinned by the miner, who's stopped polishing anything for long enough to write it: at the back of the "
                   "Ember Clutch there's a golem the size of a house, made of the finest glass on the Scorch, and it "
                   "guards the eggs like a nursemaid. It's walked through two of the Commander's raids without noticing "
                   "them. Take a big group, and take a hammer. Signed by Miner Grolt Deepvein, Flame Crest."),
             objectives=[BOSS("The Glass Colossus", SC, "Kill the Glass Colossus in the Ember Clutch")],
             accept=("Hit it where the glass is cloudiest. Clear glass is strong, and cloudy glass is tired."),
             done=("It came down like a chandelier, from what I'm told, and I'd have paid to hear it. The best shards "
                   "are mine and your pay's under the board, from Grolt.")),
        dict(id="cb_sc_hunting_ground", title="The Hunting Ground",
             desc=("Pinned by the Scout-Master, with a list of her scouts' names, some crossed out and some not: the "
                   "black dragonflight's hunters walk the hunting ground and mark whatever they want, and the flamecallers "
                   "call the drakes down on it. Every herd that strays onto that ground is gone by dusk. I want the "
                   "callers gone first. Signed by Scout-Master Vashka, Flame Crest."),
             objectives=[K("Dragonflight Flamecaller", 4, SC, "Dragonflight Flamecallers on the Hunting Ground"),
                         K("Dragonspawn Hunter", 4, SC, "Dragonspawn Hunters on the Hunting Ground"),
                         K("Scorch Drake", 3, SC, "Scorch Drakes on the Hunting Ground"),
                         K("Bone Field Vulture", 3, SC, "Bone Field Vultures following the hunters")],
             accept=("Kill the flamecallers first, every time. A drake nobody's calling is just a big lizard with "
                     "opinions."),
             done=("No herds lost this week, and none of my scouts' names got a line through them. Marks are under "
                   "the board, from Vashka.")),
        dict(id="cb_sc_stronghold_gate", title="The Stronghold's Gate",
             desc=("Pinned by the Lookout, with a very long arrow drawn from the lookout to the gate: the stronghold at "
                   "the mountain's foot sends its grunts out to the gate every morning, and the shadowcasters stand behind "
                   "them, and the warcallers shout at both. Thin out the gate so the Commander's raid has a door to walk "
                   "through. He's been sharpening things for a week. Signed by Lookout Grenth, Flame Crest."),
             objectives=[K("Stronghold Grunt", 4, SC, "Stronghold Grunts at Blackrock Stronghold"),
                         K("Stronghold Shadowcaster", 3, SC, "Stronghold Shadowcasters at Blackrock Stronghold"),
                         K("Stronghold Warcaller", 3, SC, "Stronghold Warcallers at Blackrock Stronghold"),
                         K("Scorch Hound", 3, SC, "Scorch Hounds chained at the stronghold gate")],
             accept=("The shadowcasters stand at the back. Go round, not through, and they'll never see you coming."),
             done=("The gate's thin and the Commander's sharpening things. Marks are under the board, from Grenth.")),
        dict(id="cb_sc_scales", title="Drake Scale for the Coats",
             desc=("Pinned by the tanner, with a scrap of red-black scale stitched to the paper: a coat lined with drake "
                   "scale turns dragonfire, or so the old stories say, and the herders have been telling the old stories "
                   "a lot lately. The drakes and the hunters on the Scorch both carry scale. Bring me some and I'll line "
                   "the riders' coats. Signed by Tanner Dulma, Flame Crest."),
             objectives=[F("cb_sc_scale", 6, "Drake scale from the drakes and dragonspawn hunters")],
             items={"cb_sc_scale": ("Scorch Drake Scale", "A red-black scale the size of a plate, hot on one side and "
                                    "cool on the other. It rings like a bell when you tap it.",
                                    ["Scorch Drake", "Dragonspawn Hunter"])},
             accept=("Cut them from the belly, where they're thinnest. The back scales will break your knife, and then "
                     "your temper."),
             done=("Six scales, and the first coat's already lined. The rider who tried it on stood in the forge and "
                   "laughed. Marks are under the board, from Dulma.")),
        dict(id="cb_sc_clutch_look", title="Eyes on the Clutch",
             desc=("Pinned by the Wind Rider, who has drawn the clutch from above and then circled it until the pencil "
                   "broke: I can't fly over the Ember Clutch without getting shot at, so I need somebody to walk round it. "
                   "Look at the clutch, the hunting ground and the stronghold, and tell me whether the eggs are moving. "
                   "Eggs that move are eggs about to hatch. Signed by Wind Rider Oshka, Flame Crest."),
             objectives=[X(SC, "The Ember Clutch", "Look over the Ember Clutch"),
                         X(SC, "The Hunting Ground", "Look over the Hunting Ground"),
                         X(SC, "Blackrock Stronghold", "Look over Blackrock Stronghold")],
             accept=("Keep low and keep moving. Everything on the Scorch looks up first and down second."),
             done=("The eggs are staying where they are, you say. That's good, because I'd hate to chase them. Marks are under the "
                   "board, from Oshka.")),
    ],
    [
        dict(id="cb_sc_gorrok", title="Wanted: Overlord Gorrok", group=True,
             desc=("Pinned by the Commander, in red ink this time, and very neatly, which is somehow worse: Overlord "
                   "Gorrok holds the stronghold's yard and gives the orders to every warband on the steppe. I knew him "
                   "once, before the Integration, when we were both younger and stupider. He's still both. Take a group "
                   "and end him, and tell him Gorrash sent you. Signed, Commander Gorrash Bloodfang."),
             objectives=[BOSS("Overlord Gorrok", SC, "Kill Overlord Gorrok at Blackrock Stronghold")],
             accept=("He'll be in the yard, shouting. He always shouts. Shout back, he hates that."),
             done=("He's done, and I'm not going to say anything about it. Your pay's under the board.")),
        dict(id="cb_sc_road_hounds", title="Hounds on the Scorched Road",
             desc=("Pinned by the South Gate's grunt, with a paw print stamped in ash next to her name: the hounds run "
                   "the Scorched Road in packs now, and the crawlers come out of the glass at the edges to finish what "
                   "they leave. The vultures follow both. The supply runners would like to keep their legs. Signed by "
                   "Grunt Morga, the South Gate."),
             objectives=[K("Scorch Hound", 5, SC, "Scorch Hounds on the Scorched Road"),
                         K("Glasshide Crawler", 3, SC, "Glasshide Crawlers on the Scorched Road"),
                         K("Bone Field Vulture", 3, SC, "Bone Field Vultures over the road"),
                         K("Scorch Flamewalker", 3, SC, "Scorch Flamewalkers crossing the road")],
             accept=("They come at you from the side, not the front. Watch the glass at the edge of the road."),
             done=("The runners came back with both legs each, and I counted them myself. Marks are under the board, from Morga.")),
        dict(id="cb_sc_clutch", title="Whelps Out of the Clutch",
             desc=("Pinned by the tanner, who has written underneath in smaller letters that she's sure about this: "
                   "every whelp she's skinned this season came out of the Ember Clutch. The whelps hatch, the hunters "
                   "guard them and the drakes guard the hunters. Fewer whelps today means fewer raids next month. "
                   "Signed by Tanner Dulma, Flame Crest."),
             objectives=[K("Brood Whelp", 5, SC, "Brood Whelps in the Ember Clutch"),
                         K("Dragonspawn Hunter", 3, SC, "Dragonspawn Hunters in the Ember Clutch"),
                         K("Scorch Drake", 3, SC, "Scorch Drakes guarding the Ember Clutch"),
                         K("Dragonflight Flamecaller", 3, SC, "Dragonflight Flamecallers tending the clutch")],
             accept=("The whelps are small and loud and they bite. The drakes are big and quiet and they bite worse."),
             done=("Fewer whelps, and I didn't have to skin any of them myself this time. Marks are under the board, "
                   "from Dulma.")),
        dict(id="cb_sc_orders", title="Orders Out of the Stronghold",
             desc=("Pinned by the Commander, and stamped with Flame Crest's seal: every warband on the steppe gets its "
                   "orders from the stronghold, and the stronghold writes them down, because Gorrok likes paperwork. "
                   "His grunts, shadowcasters and warcallers all carry them. Bring me the orders and I'll know where "
                   "they're going before they do. Signed, Commander Gorrash Bloodfang."),
             objectives=[F("cb_sc_orders", 6, "Written orders off the stronghold's grunts, shadowcasters and warcallers")],
             items={"cb_sc_orders": ("Stronghold Orders", "A folded sheet of orders in an orc's cramped hand, with a "
                                     "great deal of underlining and one drawing of a very angry dragon.",
                                     ["Stronghold Grunt", "Stronghold Shadowcaster", "Stronghold Warcaller"])},
             accept=("Bring them all, even the ones that look like nothing. Gorrok's worst orders always look like "
                     "nothing."),
             done=("Six sets of orders, and one of them's a shopping list. I'm going to read that one first. Marks are "
                   "under the board.")),
        dict(id="cb_sc_bones_look", title="Counting the Ribs",
             desc=("Pinned by the herbalist, who's drawn one great rib very carefully: my grandfather told me the Gilded "
                   "Rider was buried under the biggest bones on the steppe, and I want to know whether the Bone Field's "
                   "bones are growing. Walk the bone field, the glass plain and the road, and tell me what's new. I'll "
                   "write it down next to his story. Signed by Herbalist Altan, Flame Crest."),
             objectives=[X(SC, "The Bone Field", "Look over the Bone Field"),
                         X(SC, "The Glass Plain", "Look over the Glass Plain"),
                         X(SC, "The Scorched Road", "Look over the Scorched Road")],
             accept=("Just look round and come back. Don't pick anything up, and don't let anything pick you up either."),
             done=("Three new ribs, you say, and all from the same beast. I'll write it in my book next to my "
                   "grandfather's story. Marks are under the board, from Altan.")),
    ],
])
