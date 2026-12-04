"""
Callboard dailies, batch F: Winterspring West, East, North and South (tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other". Each
Winterspring map has three open-world rares, so each set's elite is one of them. The posters are Everlook's people
and the ones out in the four zones (tools/winterspring_quests*.py), saying only what they already say in their own
quests: nothing here points at a hidden door, a hidden seller or a hidden map, and the Hyjal border stays shut.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

WW, WE, WN, WS = "Winterspring West", "Winterspring East", "Winterspring North", "Winterspring South"

# =====================================================================================================================
# WINTERSPRING WEST (55-57). The posters: Everlook (Pip Ledgerwhistle, Vizzle Furbottom, Krank Scrapmonger, Guard
# Sprokkit, Dazzle Quickspark, Wicket Gearspanner, Customs Officer Nixa Brassbuckle), Timbermaw Post (Ruuk Frostpaw,
# Ghala Mossmane), Starfall (Sentinel Ilyara Dawnsong, Thalonius Frostbrow) and Sabine Lachance at the springs.
# =====================================================================================================================
ZONES["winterspring_west"] = dict(name="Winterspring West", sets=[
    [
        dict(id="cb_wsw_spruceback", title="Wanted: Old Spruceback", group=True,
             desc=("A bounty notice in a neat goblin hand, with the sum written very large: Old Spruceback has killed "
                   "trappers in the Spruce Barrens for longer than anyone in Everlook can remember. He's grown again "
                   "since the last notice, and he's started pinning people in the drifts and leaving them there. The "
                   "bounty book wants his line closed for good. Take a group, because the last two who went alone are "
                   "still in it. Signed by Pip Ledgerwhistle, Everlook."),
             objectives=[BOSS("Old Spruceback", WW, "Kill Old Spruceback in the Spruce Barrens")],
             accept=("He roams the deep spruce west of the lake. Fight him on packed snow, because in the drifts he'll "
                     "pin you and you won't get up."),
             done=("Old Spruceback's line is closed and the trappers' families have been paid. The big pouch under the "
                   "board is yours, with Pip's compliments.")),
        dict(id="cb_wsw_tunnel_road", title="The Tunnel Road",
             desc=("Scratched on bark with a Timbermaw claw, and copied out underneath in Common by somebody patient: "
                   "everyone who comes up out of the tunnel is tired, and everything on the road to Everlook knows it. "
                   "The shardtooth bears wait by the mouth, the wolves run the road, the bull elk charge the carts and "
                   "the Winterfall runners circle the post at night. A few of each will let the travellers through. "
                   "Signed by Ruuk Frostpaw, Timbermaw Post."),
             objectives=[K("Shardtooth Bear", 4, WW, "Shardtooth Bears by the Tunnel Mouth"),
                         K("Winterspring Snow Wolf", 4, WW, "Winterspring Snow Wolves on the Everlook Road"),
                         K("Boreal Bull Elk", 3, WW, "Boreal Bull Elk on the snowfields"),
                         K("Winterfall Runner", 3, WW, "Winterfall Runners round Timbermaw Post")],
             accept=("Start at the tunnel and walk the road east to the gate. The bears are slowest in the morning, "
                     "before the sun's on them."),
             done=("Every traveller who came up the tunnel today reached Everlook with both ears. The post sleeps "
                   "easier for it. Marks are in the box, from Ruuk.")),
        dict(id="cb_wsw_lake_at_night", title="The Lake at Night",
             desc=("Pinned by Starfall's sentinel, in a tidy Darnassian script with a Common copy beneath it: the dead "
                   "of Kel'Theril have taken to walking again, and the sentinels can't hold the shore and the pass both. "
                   "Apparitions walk out on the ice, the lingering Highborne walk up toward the road and the "
                   "ward-constructs march the ruins. Up in the pass the screechers dive on anyone the dead drive that "
                   "way. Signed by Sentinel Ilyara Dawnsong, Starfall Village."),
             objectives=[K("Kel'Theril Apparition", 4, WW, "Kel'Theril Apparitions on Lake Kel'Theril"),
                         K("Lingering Highborne", 4, WW, "Lingering Highborne along the shore"),
                         K("Kel'Theril Ward-Construct", 3, WW, "Kel'Theril Ward-Constructs in the ruins"),
                         K("Winterspring Screecher", 3, WW, "Winterspring Screechers over the Moonglade Pass")],
             accept=("The dead are thickest after dark, but you'll find them on the lake at any hour. Keep off the "
                     "thin ice near the middle."),
             done=("The shore was quiet last night, and my sentinels stood their whole watch. Your marks are under the "
                   "board, from Ilyara.")),
        dict(id="cb_wsw_pelts", title="Pelts for the Counter",
             desc=("Pinned by Everlook's furrier, with a little drawing of a rug at the bottom: every noble south of "
                   "the mountains wants a Winterspring pelt this season, and the shelves are bare. Shardtooth bear is "
                   "the best, the snow wolves are next and the bull elk make a fine heavy hide for boots. Bring them "
                   "clean and bring them to any board. Signed by Vizzle Furbottom, Everlook."),
             objectives=[F("cb_wsw_pelt", 8, "Winterspring Pelts from Shardtooth Bears, Snow Wolves and Bull Elk")],
             items={"cb_wsw_pelt": ("Winterspring Pelt", "A thick white pelt with a coat your hand disappears into. "
                                    "Vizzle wants them without holes in the middle.",
                                    ["Shardtooth Bear", "Winterspring Snow Wolf", "Boreal Bull Elk"])},
             accept=("The bears are in the Spruce Barrens, the wolves along the road and the elk out on the snowfields. "
                     "Skin them carefully, or Vizzle will knock the price down."),
             done=("Clean pelts, every one, and a noble in Stormwind's already paid for them. Marks are in the box, "
                   "with Vizzle's thanks.")),
        dict(id="cb_wsw_toll_road", title="Walk the Toll Road",
             desc=("Pinned by the west gate's guard, on a page torn out of the toll book: the captain wants the whole "
                   "west road walked before the next caravan, and the captain won't do it himself. Somebody has to go "
                   "out along the Everlook Road, down past Timbermaw Post and all the way to the tunnel's mouth. Look "
                   "for anything new that's blocking the way. Signed by Everlook Guard Sprokkit, the west gate."),
             objectives=[X(WW, "The Everlook Road", "Walk the Everlook Road"),
                         X(WW, "Timbermaw Post", "Walk past Timbermaw Post"),
                         X(WW, "The Tunnel Mouth", "Walk to the Tunnel Mouth")],
             accept=("Don't argue with the furbolgs at the post about the toll. I've tried, and they always win."),
             done=("Nothing new on the road, and nothing blocking it. The captain thinks I walked it myself. Marks are "
                   "under the board, from Sprokkit.")),
    ],
    [
        dict(id="cb_wsw_vaelthas", title="Wanted: Archmage Vaelthas", group=True,
             desc=("A notice on pale paper from the druid at Starfall's moonwell: Archmage Vaelthas, last of the "
                   "Highborne at Kel'Theril, has risen again. While he walks, the dead on the lake walk with him, and "
                   "he's frozen the moonwell solid twice this week. Starfall asks for a group to lay him down for as "
                   "long as he'll stay down. Signed by Thalonius Frostbrow, Starfall Village."),
             objectives=[BOSS("Archmage Vaelthas", WW, "Kill Archmage Vaelthas in the Ruins of Kel'Theril")],
             accept=("He keeps to the broken hall in the middle of the ruins. He calls the cold down before you're "
                     "close, so come in fast and keep your feet moving."),
             done=("The lake went still the moment he fell, and the moonwell's running again. The big pouch is yours, "
                   "from Thalonius.")),
        dict(id="cb_wsw_steam_and_teeth", title="Steam and Teeth",
             desc=("Pinned by the woman who keeps Frostfire Hot Springs, in a hand that's clearly used to writing "
                   "bookings: the springs are open to anyone who's cold, and everything with teeth has worked that "
                   "out. The chimaeras sit in the pools, the elk wander in to drink, the wolves follow the elk and the "
                   "screechers sit in the steam waiting for scraps. A few less of each, please. Signed by Sabine "
                   "Lachance, Frostfire Hot Springs."),
             objectives=[K("Frostfire Chimaera", 4, WW, "Frostfire Chimaeras in the pools"),
                         K("Boreal Bull Elk", 3, WW, "Boreal Bull Elk at the springs"),
                         K("Winterspring Snow Wolf", 4, WW, "Winterspring Snow Wolves following the elk"),
                         K("Winterspring Screecher", 3, WW, "Winterspring Screechers in the steam")],
             accept=("The springs are south of the lake. Mind the chimaeras' breath, because one head spits frost and "
                     "the other spits venom."),
             done=("Three guests had a soak this morning, and nothing bit any of them. Marks are in the box, from "
                   "Sabine.")),
        dict(id="cb_wsw_hollow", title="The Hollow Again",
             desc=("Scratched on bark by the Timbermaw shaman, with a Common copy written underneath by a goblin who "
                   "charged for it: the Winterfall in the hollow have filled their camp up again, runners and mystics "
                   "and ravagers both. The shardtooth bears in the barrens have started feeding on what the rot "
                   "leaves behind. The post wants the hollow thinned before the runners come down to the tunnel. "
                   "Signed by Ghala Mossmane, Timbermaw Post."),
             objectives=[K("Winterfall Runner", 4, WW, "Winterfall Runners in Winterfall Hollow"),
                         K("Winterfall Mystic", 3, WW, "Winterfall Mystics in Winterfall Hollow"),
                         K("Winterfall Ravager", 4, WW, "Winterfall Ravagers in Winterfall Hollow"),
                         K("Shardtooth Bear", 3, WW, "Shardtooth Bears in the Spruce Barrens")],
             accept=("The hollow's north-east of the lake. If one of them stops and really looks at you, let it go, "
                     "and tell Ghala."),
             done=("The hollow's thinner, and none of them came down to the tunnel last night. Ghala's left marks in "
                   "the box, and a sprig of something that smells of pine.")),
        dict(id="cb_wsw_ward_metal", title="Highborne Metal",
             desc=("Pinned by Everlook's scrap dealer, with a price list stapled underneath: the engineers in the Works "
                   "will pay anything for the pale elven metal at Kel'Theril. The ward-constructs are made of it, and "
                   "the dead on the lake carry trinkets of it on their belts. The night-elves at Starfall don't need to "
                   "hear about any of this. Signed by Krank Scrapmonger, Everlook."),
             objectives=[F("cb_wsw_ward", 6, "Highborne Silver from Kel'Theril's constructs and its dead")],
             items={"cb_wsw_ward": ("Highborne Silver", "A curl of pale elven metal with a rune cut in it. Ten thousand "
                                    "years in the snow and not a spot of rust.",
                                    ["Kel'Theril Ward-Construct", "Kel'Theril Apparition", "Lingering Highborne"])},
             accept=("The constructs carry the most of it, in the ruins on the lake's north shore. Hit the joints, not "
                     "the plates, or you'll dent the good bits."),
             done=("Look at that shine. The engineers are already fighting over it. Your marks are under the board, "
                   "from Krank.")),
        dict(id="cb_wsw_lake_course", title="Check the Race Course",
             desc=("Pinned by Everlook's race organiser, with a poster for the next race underneath it: the ice "
                   "round Lake Kel'Theril has to be checked before every race, and nobody's checked it this week. The "
                   "course runs past the ruins, down to the lake itself and round past Starfall. A racer went through "
                   "last spring, and nobody wants that again. Signed by Dazzle Quickspark, Everlook."),
             objectives=[X(WW, "The Ruins of Kel'Theril", "Check the ice below the Ruins of Kel'Theril"),
                         X(WW, "Lake Kel'Theril", "Check the ice on Lake Kel'Theril"),
                         X(WW, "Starfall Village", "Check the course past Starfall Village")],
             accept=("If you hear a crack, run. If the night-elves wave at you, wave back, because they've started "
                     "selling tickets too."),
             done=("Thick ice all the way round. The race is on for tomorrow. Marks are under the board, from "
                   "Dazzle.")),
    ],
    [
        dict(id="cb_wsw_matriarch", title="Wanted: The Frostfire Matriarch", group=True,
             desc=("Pinned by Sabine Lachance, under a sketch of a two-headed lizard with a line through it: the "
                   "Frostfire Matriarch has nested in the deepest pool at the top of the springs again. While she's "
                   "there, every chimaera in the valley comes back to her, and the springs fill up with teeth. She's "
                   "big and she's mean, and Sabine wants a group to see her off. Signed by Sabine Lachance, Frostfire "
                   "Hot Springs."),
             objectives=[BOSS("The Frostfire Matriarch", WW, "Kill the Frostfire Matriarch at Frostfire Hot Springs")],
             accept=("She stays in the steam at the top of the springs. You'll have to go in after her, and both her "
                     "heads will be waiting."),
             done=("She's gone, and the pools are clear. Sabine's opened the springs again. The big pouch is yours, "
                   "with a free soak whenever you want one.")),
        dict(id="cb_wsw_the_pass", title="Nothing Gets Through the Pass",
             desc=("A customs notice with three stamps on it: the parcels coming over the Moonglade Pass keep arriving "
                   "torn open and half empty. The screechers dive on the mules, the snow wolves chase them down the "
                   "slope, the shardtooth bears wait at the bottom and the lingering dead wander across the trail at "
                   "night. Customs wants the pass clear so the ledgers balance. Signed by Customs Officer Nixa "
                   "Brassbuckle, Everlook."),
             objectives=[K("Winterspring Screecher", 4, WW, "Winterspring Screechers over the Moonglade Pass"),
                         K("Winterspring Snow Wolf", 4, WW, "Winterspring Snow Wolves on the pass"),
                         K("Shardtooth Bear", 3, WW, "Shardtooth Bears below the pass"),
                         K("Lingering Highborne", 3, WW, "Lingering Highborne crossing the trail")],
             accept=("The pass is in the far north-west, past Starfall. Keep your head down when the screechers start "
                     "calling to each other."),
             done=("Three mules came over the pass today with their parcels whole. The ledgers balance. Marks are "
                   "stamped and in the box, from Nixa.")),
        dict(id="cb_wsw_rot_near_the_post", title="The Rot Near the Post",
             desc=("Scratched on bark by Ruuk himself, and short: the Winterfall have pushed down out of the hollow "
                   "toward the post again. The ravagers lead, the runners scout ahead of them and the mystics walk "
                   "behind with their fetishes. The bull elk are running scared in front of all of them and trampling "
                   "the post's snares. The Timbermaw would be grateful for help. Signed by Ruuk Frostpaw, Timbermaw "
                   "Post."),
             objectives=[K("Winterfall Ravager", 4, WW, "Winterfall Ravagers coming down from the hollow"),
                         K("Winterfall Runner", 3, WW, "Winterfall Runners scouting ahead"),
                         K("Winterfall Mystic", 3, WW, "Winterfall Mystics walking behind"),
                         K("Boreal Bull Elk", 3, WW, "Boreal Bull Elk trampling the snares")],
             accept=("Meet them between the hollow and the lake, before they reach the post. The mystics are the ones "
                     "to watch."),
             done=("They turned back to the hollow, and the snares are set again. Marks are in the box, and Ruuk's "
                   "cord has one knot fewer on it this week.")),
        dict(id="cb_wsw_fetishes", title="Fetishes for the Shaman",
             desc=("Scratched on bark by the Timbermaw shaman, with the Common copy written very small: Ghala wants "
                   "more of the Winterfall fetishes, to learn how far the rot has spread from one camp to the next. "
                   "The mystics carry the most, but the runners and ravagers wear small ones on cords. Wear gloves to "
                   "carry them, and keep them away from your food. Signed by Ghala Mossmane, Timbermaw Post."),
             objectives=[F("cb_wsw_fetish", 6, "Winterfall Fetishes from the hollow's mystics, runners and ravagers")],
             items={"cb_wsw_fetish": ("Winterfall Fetish", "A fetish of bone and braided fur, dark with root sap. It "
                                      "smells of wet earth and something older.",
                                      ["Winterfall Mystic", "Winterfall Runner", "Winterfall Ravager"])},
             accept=("They're all in Winterfall Hollow. Seal the fetishes in something before you carry them back."),
             done=("The sap's on every one, the same as last week. Ghala says that's bad news, and good to know. Marks "
                   "are under the board.")),
        dict(id="cb_wsw_map_check", title="Has Anything Moved?",
             desc=("Pinned by Everlook's mapmaker, with a corner of an old map attached so you can see what changed: "
                   "the west moves less than the rest of Winterspring, but it still moves. The springs have spread, "
                   "the hollow's grown, and the barrens have more trees every time somebody looks. The mapmaker wants "
                   "someone to walk all three and say what's where. Signed by Wicket Gearspanner, Everlook."),
             objectives=[X(WW, "Frostfire Hot Springs", "Look at Frostfire Hot Springs"),
                         X(WW, "Winterfall Hollow", "Look at Winterfall Hollow"),
                         X(WW, "The Spruce Barrens", "Look at the Spruce Barrens")],
             accept=("Count your steps between them if you can. Wicket trusts a pair of feet more than any map he's "
                     "drawn lately."),
             done=("The barrens have grown again, and the springs have a new pool. The sheet's been redrawn. Marks are "
                   "in the box, from Wicket.")),
    ],
])

# =====================================================================================================================
# WINTERSPRING EAST (56-58). The posters: Everlook (Guard Nettle, Mayor Grizzle Frostcog, Pip, Vizzle, Rosalie Kassi,
# Dr. Anais Mercier, Mizzy Vialtwist, Gabby Sprocketmouth) and the people out east (Burr Ashpelt, Maelis Featherveil,
# June Tetlichi, Watcher Ryn Coldvigil).
# =====================================================================================================================
ZONES["winterspring_east"] = dict(name="Winterspring East", sets=[
    [
        dict(id="cb_wse_ursoltak", title="Wanted: Ursol'tak the Rotted", group=True,
             desc=("Scratched on bark by a Timbermaw scout, and translated underneath with care: Ursol'tak the Rotted "
                   "sits at the top of Winterfall Village again, and while he's there the village follows him. He was "
                   "the gentlest of the Winterfall once, and the rot made him the worst. The scout can't go down "
                   "himself, because they'd know him. Go as a group. Signed by Burr Ashpelt, above Winterfall Village."),
             objectives=[BOSS("Ursol'tak the Rotted", WE, "Kill Ursol'tak the Rotted in Winterfall Village")],
             accept=("He's at the top of the village, by the blackest totem. If he says somebody's name, keep "
                     "fighting."),
             done=("The village is quiet again. Burr sang for his uncle last night, the old way. The big pouch is "
                   "yours.")),
        dict(id="cb_wse_treeline", title="Back from the Treeline",
             desc=("Pinned by the east gate's guard, with a dent in the paper where somebody threw something at it: "
                   "the Winterfall are right up at the treeline again, and they're throwing logs. The ursa throw, the "
                   "shamans chant behind them, the den watchers stand in the creek and the rot-fed bears eat whatever "
                   "falls. Push all of them back toward the village. Signed by Everlook Guard Nettle, the east gate."),
             objectives=[K("Winterfall Ursa", 4, WE, "Winterfall Ursa at the treeline"),
                         K("Winterfall Shaman", 3, WE, "Winterfall Shamans in Winterfall Village"),
                         K("Winterfall Den Watcher", 3, WE, "Winterfall Den Watchers in the creek"),
                         K("Rot-Fed Bear", 3, WE, "Rot-Fed Bears along the Winterfall Creek")],
             accept=("Go out the east gate and up toward the village. The ursa are slow, but they land hard, so don't "
                     "be under one."),
             done=("Nothing came out of the trees this morning, and the sergeant's back on duty. Marks are in the box, "
                   "from Nettle.")),
        dict(id="cb_wse_muskeg", title="Teeth in the Muskeg",
             desc=("Pinned by the woman who reads the muskeg, written in pencil on the back of a map: the muskeg's "
                   "crossings aren't safe for anyone. The wolves wait in the reeds, the toads come up out of the deep "
                   "water, the yetis come down off the hills to drink and the owls dive at anything that moves. Thin "
                   "them so people and caribou can cross. Signed by June Tetlichi, the Muskeg."),
             objectives=[K("Muskeg Wolf", 4, WE, "Muskeg Wolves at the crossings"),
                         K("Muskeg Toad", 4, WE, "Muskeg Toads in the deep water"),
                         K("Ice Thistle Ravager", 3, WE, "Ice Thistle Ravagers come down to drink"),
                         K("Owl Wing Screecher", 3, WE, "Owl Wing Screechers diving over the muskeg")],
             accept=("Step on the hummocks, not between them. If the ground moves under you, step back and don't "
                     "argue with it."),
             done=("A whole line of caribou crossed this morning, nose to tail. June's left the marks in the box.")),
        dict(id="cb_wse_rot_samples", title="Scrapings for the Clinic",
             desc=("Pinned by Everlook's doctor, in a firm hand with every word underlined: the clinic needs more "
                   "samples of the Winterfall rot to keep testing what stops it. The ursa carry it on their hides, the "
                   "shamans in their fur and the rot-fed bears in their claws. Seal every sample the moment it's "
                   "taken. Signed by Dr. Anais Mercier, Everlook."),
             objectives=[F("cb_wse_rot", 6, "Rot Samples from Winterfall Ursa, Shamans and Rot-Fed Bears")],
             items={"cb_wse_rot": ("Sealed Rot Sample", "A sealed jar holding a scraping of the Winterfall rot. It's a "
                                   "little darker every time you look at it.",
                                   ["Winterfall Ursa", "Winterfall Shaman", "Rot-Fed Bear"])},
             accept=("Keep the jars away from any cut on your hands, and don't open them to check. Dr. Mercier means "
                     "every word of that."),
             done=("Good samples, and sealed properly, which is rarer than it should be. Marks are in the box, from "
                   "Dr. Mercier.")),
        dict(id="cb_wse_herd", title="Count the Herd",
             desc=("Pinned by Rosalie Kassi, in a small careful hand: the caribou move every week, and she likes to "
                   "know where they are. Somebody needs to walk the muskeg, the open ground below the Ice Thistle Hills "
                   "and the east road, and say where the herd's grazing. Look for the trails first, because a herd leaves "
                   "a path like a road. Signed by Rosalie Kassi, Everlook."),
             objectives=[X(WE, "The Muskeg", "Look for the herd in the Muskeg"),
                         X(WE, "The Ice Thistle Hills", "Look for the herd below the Ice Thistle Hills"),
                         X(WE, "The Everlook Road", "Look for the herd along the Everlook Road")],
             accept=("Don't go close and don't scare them. Rosalie only wants to know where they are."),
             done=("The herd's below the hills, with the calves in the middle. Rosalie's left the marks in the box, "
                   "and a strip of dried fish.")),
    ],
    [
        dict(id="cb_wse_moonfeather", title="Wanted: Old Moonfeather", group=True,
             desc=("Pinned by the druid who keeps the owls' roost, on a page that's been folded and unfolded many "
                   "times: Old Moonfeather has turned on the younger owls again. She dives at their nests and drives "
                   "them off their eggs, and the whole roost is coming apart round her. The druid asks for a group to "
                   "give the old owl peace. Signed by Maelis Featherveil, Owl Wing Thicket."),
             objectives=[BOSS("Old Moonfeather", WE, "Kill Old Moonfeather in Owl Wing Thicket")],
             accept=("Don't look into her eyes. She can hold a mind still, and she'll take her time with you while "
                     "you're standing there."),
             done=("The roost settled the moment she fell, and the young owls are back on their nests. The big pouch "
                   "is yours, from Maelis.")),
        dict(id="cb_wse_thicket", title="Trouble in the Thicket",
             desc=("Pinned by Maelis Featherveil, under a single grey owl feather: the thicket's full of things that "
                   "shouldn't be there. The wisps drift into the nests, the screechers mob the great owls, the muskeg "
                   "wolves have come up out of the wet to hunt and the rot-fed bears are wandering in from the creek. "
                   "The owls can't tell friend from thief any more. Signed by Maelis Featherveil, Owl Wing Thicket."),
             objectives=[K("Thicket Wisp", 4, WE, "Thicket Wisps drifting into the nests"),
                         K("Owl Wing Screecher", 4, WE, "Owl Wing Screechers mobbing the great owls"),
                         K("Muskeg Wolf", 3, WE, "Muskeg Wolves hunting the thicket"),
                         K("Rot-Fed Bear", 3, WE, "Rot-Fed Bears in from the creek")],
             accept=("Keep clear of the great owls while you work. They won't know you're helping."),
             done=("The eggs are warm and the nests are quiet. Maelis left the marks in the box, wrapped in moss.")),
        dict(id="cb_wse_hills", title="Clear the Hill Road",
             desc=("Pinned by the Mayor of Everlook, on paper with his own face printed in the corner: the carts to "
                   "the far end of the east have stopped running, and the Mayor wants to know why he's paying carters "
                   "to sit in the tavern. Yetis come down off the hills, the patriarchs carry off whatever they like, "
                   "the giants walk through the middle of it and the wolves pick off the stragglers. Clear the road. "
                   "Signed by Mayor Grizzle Frostcog, Everlook."),
             objectives=[K("Ice Thistle Ravager", 4, WE, "Ice Thistle Ravagers on the hill road"),
                         K("Ice Thistle Patriarch", 3, WE, "Ice Thistle Patriarchs in the Ice Thistle Hills"),
                         K("Frostmaul Giant", 3, WE, "Frostmaul Giants walking the hills"),
                         K("Muskeg Wolf", 3, WE, "Muskeg Wolves picking off stragglers")],
             accept=("The hills are in the south-east. When the giants start throwing rocks, get out from under them."),
             done=("The carts ran this morning, and the carters are out of the tavern, mostly. Marks are in the box, "
                   "with the Mayor's printed face on the pouch.")),
        dict(id="cb_wse_hides", title="Hides from the Hills",
             desc=("Pinned by Vizzle Furbottom, with a price list attached that has clearly been rubbed out and "
                   "rewritten higher: yeti hide is warm, heavy and very hard to come by. The ravagers have the young "
                   "hides, the patriarchs have the thick silver ones and the muskeg wolves have a good grey for "
                   "trimming. Bring all three to any board. Signed by Vizzle Furbottom, Everlook."),
             objectives=[F("cb_wse_hide", 8, "Hides from Ice Thistle yetis and Muskeg Wolves")],
             items={"cb_wse_hide": ("East Country Hide", "A heavy hide, white or grey, with fur thick enough to lose "
                                    "a glove in.",
                                    ["Ice Thistle Ravager", "Ice Thistle Patriarch", "Muskeg Wolf"])},
             accept=("The yetis are in the Ice Thistle Hills, and the wolves are all over the muskeg. Vizzle pays more "
                     "for the silver ones."),
             done=("Silver hides and grey, and not a hole between them. Vizzle's already sold them twice. Marks are "
                   "under the board.")),
        dict(id="cb_wse_village_watch", title="Look at the Village",
             desc=("Scratched on bark by the Timbermaw scout on the ridge, with the Common written large so nobody "
                   "misreads it: he can't go down to Winterfall Village, because his cousins would know him. Somebody "
                   "else has to look at the village, the creek below it and the owls' thicket beside it, and tell him "
                   "whether the smoke's getting darker. He watches it every day from the ridge. Signed by Burr Ashpelt, above Winterfall Village."),
             objectives=[X(WE, "Winterfall Village", "Look at Winterfall Village"),
                         X(WE, "The Winterfall Creek", "Look at the Winterfall Creek"),
                         X(WE, "Owl Wing Thicket", "Look at Owl Wing Thicket")],
             accept=("Look at the totems, and look for children. Those are the two things that tell Burr whether a "
                     "village is still alive."),
             done=("The smoke's lighter than last week, Burr says, and he believes you. The marks are in the box, with "
                   "a honeycomb.")),
    ],
    [
        dict(id="cb_wse_ragecrag", title="Wanted: Ragecrag the Frostmaul", group=True,
             desc=("A bounty notice with more zeros on it than Pip has ever written: Ragecrag the Frostmaul is "
                   "burying caravans in the Ice Thistle Hills again. He throws the mountain at anyone he sees, and "
                   "he's taken a survey team and two carts this month. The bounty book wants his line closed, and "
                   "nobody should go alone. Signed by Pip Ledgerwhistle, Everlook."),
             objectives=[BOSS("Ragecrag the Frostmaul", WE, "Kill Ragecrag the Frostmaul in the Ice Thistle Hills")],
             accept=("When you hear rocks moving above you, get out from under them. He aims better than a giant has "
                     "any right to."),
             done=("Ragecrag's line is closed, paid and balanced. The big pouch is yours, from Pip.")),
        dict(id="cb_wse_gorge", title="Keep the Gorge Still",
             desc=("Pinned by the Watcher at Frostwhisper Gorge, on grey paper with a Watcher's seal: the wraiths are "
                   "walking again, and the cold isn't holding them. Everything else in the south-east has noticed. "
                   "Yetis and giants come down to the gorge's edge, and the toads come up out of the warm water near "
                   "it. The Watchers need it still. Signed by Watcher Ryn Coldvigil, Frostwhisper Gorge."),
             objectives=[K("Frostwhisper Wraith", 5, WE, "Frostwhisper Wraiths walking in the gorge"),
                         K("Ice Thistle Ravager", 3, WE, "Ice Thistle Ravagers at the gorge's edge"),
                         K("Frostmaul Giant", 3, WE, "Frostmaul Giants near the gorge"),
                         K("Muskeg Toad", 3, WE, "Muskeg Toads in the warm water")],
             accept=("Don't listen to what the wraiths whisper. Some of it sounds like it's meant for you, and none of "
                     "it is."),
             done=("Still again, the way the gorge is meant to be. Ryn left the marks in the box, under a stone so "
                   "they wouldn't blow away.")),
        dict(id="cb_wse_east_gate", title="Everything at the East Gate",
             desc=("Pinned by Everlook Guard Nettle, with a list in two columns, written very fast: the den watchers "
                   "are back in the creek, the ursa are back at the treeline, the screechers are back over the road and "
                   "the muskeg wolves are back at the crossings. She'd like one day without any of them. Her coffee keeps going cold. Signed by "
                   "Everlook Guard Nettle, the east gate."),
             objectives=[K("Winterfall Den Watcher", 4, WE, "Winterfall Den Watchers in the creek"),
                         K("Winterfall Ursa", 3, WE, "Winterfall Ursa at the treeline"),
                         K("Owl Wing Screecher", 3, WE, "Owl Wing Screechers over the east road"),
                         K("Muskeg Wolf", 3, WE, "Muskeg Wolves at the crossings")],
             accept=("Start at the creek and work your way round to the muskeg. Nettle's coffee depends on it."),
             done=("Nettle drank a whole cup of coffee hot this morning, and she wants you to know. Marks are in the "
                   "box.")),
        dict(id="cb_wse_cold_light", title="Cold Light",
             desc=("Pinned by Everlook's alchemist, with a drawing of a lamp that may or may not have exploded: the "
                   "wisps in the thicket hold light, and the wraiths in the gorge hold something colder. Bottle both, "
                   "and stopper them fast before the light gets out the way it came in. Any board will take them. "
                   "Signed by Mizzy Vialtwist, Everlook."),
             objectives=[F("cb_wse_light", 6, "Bottled Light from Thicket Wisps and Frostwhisper Wraiths")],
             items={"cb_wse_light": ("Bottled Cold Light", "A stoppered jar with a drifting light in it, pale blue or "
                                     "white. It moves to whichever side of the glass you're on.",
                                     ["Thicket Wisp", "Frostwhisper Wraith"])},
             accept=("The wisps are in Owl Wing Thicket and the wraiths are down in Frostwhisper Gorge. Carry the jars "
                     "upright."),
             done=("Two lamps lit and neither one exploded, which Mizzy calls a triumph. Marks are in the box.")),
        dict(id="cb_wse_front_page", title="Something for the Front Page",
             desc=("Pinned by the town crier, in letters so big they nearly run off the page: the readers want fresh "
                   "news from the east, and the crier wants an eyewitness. Go and stand in Frostwhisper Gorge, up in "
                   "the Ice Thistle Hills and in the middle of the owls' thicket. Then tell the crier what you saw, "
                   "and make it exciting. Signed by Gabby Sprocketmouth, Everlook."),
             objectives=[X(WE, "Frostwhisper Gorge", "Look into Frostwhisper Gorge"),
                         X(WE, "The Ice Thistle Hills", "Stand in the Ice Thistle Hills"),
                         X(WE, "Owl Wing Thicket", "Stand in the middle of Owl Wing Thicket")],
             accept=("Remember the details, because Gabby always asks for the details. What it sounded like counts "
                     "too."),
             done=("Whispering wraiths, angry owls and yetis as big as houses. That's tomorrow's sheet sorted. Marks "
                   "are in the box, from Gabby.")),
    ],
])

# =====================================================================================================================
# WINTERSPRING NORTH (58-60). The posters: Mattie Kaye on the trapline, Orrin Mossmane at the Deeps' door, Eske Halvard
# at the glacier, and Everlook (Silas Okpik, Karin Sorli, Bud Halvorsen, Krank, Captain Rusk Boltjaw, the Mayor).
# =====================================================================================================================
ZONES["winterspring_north"] = dict(name="Winterspring North", sets=[
    [
        dict(id="cb_wsn_scarback", title="Wanted: Scarback", group=True,
             desc=("Pinned by the trapper on the Braided Flats, written with a pencil stub and pressed hard: Scarback "
                   "is back on the flats. He's been shot, trapped and stabbed, and he walks away from all of it with "
                   "a new scar every time. He dragged a man into the river last month. Go as a group, and stay out of "
                   "the water. Signed by Mattie Kaye, the Trapline."),
             objectives=[BOSS("Scarback", WN, "Kill Scarback on the Braided Flats")],
             accept=("He fights better in the river than you do, and he knows it. Make him come up onto the gravel."),
             done=("Scarback's down, and the other trappers are drifting back to the flats. The big pouch is yours, "
                   "from Mattie.")),
        dict(id="cb_wsn_trapline", title="The Line Needs Walking",
             desc=("Pinned by Mattie Kaye, on the back of a fur-trade receipt: the river wolves follow the line and eat "
                   "out of the sets, the stalkers come down off the rock at dusk, the grizzlies tear up anything the "
                   "wolves leave and the mammoths wander through the middle of it all. Mattie can't walk the line and "
                   "fight at the same time. She'd rather walk it. Signed by Mattie Kaye, the Trapline."),
             objectives=[K("Glacial River Wolf", 4, WN, "Glacial River Wolves along the trapline"),
                         K("Frostsaber Stalker", 3, WN, "Frostsaber Stalkers off Frostsaber Rock"),
                         K("Flats Grizzly", 3, WN, "Flats Grizzlies on the Braided Flats"),
                         K("Thawed Woolly Mammoth", 3, WN, "Thawed Woolly Mammoths wandering the line")],
             accept=("Don't touch the sets. Mattie will know, and she'll find you."),
             done=("Every set was full this morning and nothing followed Mattie home. Marks are in the box, and she "
                   "says not to make a habit of it.")),
        dict(id="cb_wsn_door", title="Watch the Door",
             desc=("Scratched on bark by the Timbermaw at the Deeps' west door, with the Common written in by somebody "
                   "from Everlook: the door's guards have come back, and the tenders are carrying their black pots "
                   "again. The river wolves sniff round the door for scraps, and the frostsaber huntresses hunt the "
                   "wolves. Orrin wants the door clear so he can see what comes out. Signed by Orrin Mossmane, the Deeps' "
                   "West Door."),
             objectives=[K("Winterfall Doorguard", 4, WN, "Winterfall Doorguards at the Deeps' doors"),
                         K("Winterfall Rot-Tender", 3, WN, "Winterfall Rot-Tenders carrying their pots"),
                         K("Glacial River Wolf", 3, WN, "Glacial River Wolves sniffing round the door"),
                         K("Frostsaber Huntress", 3, WN, "Frostsaber Huntresses hunting the wolves")],
             accept=("The tenders' pots crack when they fall. Don't breathe in what comes out of them."),
             done=("The door's clear, and nothing came out of it all night. Orrin left the marks in the box.")),
        dict(id="cb_wsn_booties", title="Fur for the Team",
             desc=("Pinned by Everlook's musher, with a paw print in the corner that's clearly her lead dog's: the "
                   "snow up north wears through dog booties in a day, and the team needs more. Mammoth wool is best, "
                   "grizzly fur is next and the river wolves' pelts work for the linings. Bring any of it to any "
                   "board. Signed by Karin Sorli, Everlook."),
             objectives=[F("cb_wsn_fur", 8, "Fur and Wool from Mammoths, Grizzlies and River Wolves")],
             items={"cb_wsn_fur": ("Northern Fur", "A hank of coarse fur, red-brown or grey, with a soft undercoat "
                                   "as fine as down.",
                                   ["Thawed Woolly Mammoth", "Flats Grizzly", "Glacial River Wolf"])},
             accept=("Take the long outer coat, not the fluff underneath. The fluff's for the animal, and the coat's "
                     "for the dogs."),
             done=("Booties for the whole team, and mittens for Karin. Juneau sniffed every pair. Marks are in the "
                   "box.")),
        dict(id="cb_wsn_readings", title="Readings on the Ice",
             desc=("Pinned by the glaciologist at the snout of the High Glacier, with a column of numbers underneath: "
                   "the readings have to be taken every week, or the numbers don't mean anything. Somebody needs to "
                   "stand on the High Glacier, at the edge of the Slumps and out on the Braided Flats, and note what "
                   "the ice is doing. Eske can't be in all three places at once. Signed by Eske Halvard, the High Glacier."),
             objectives=[X(WN, "The High Glacier", "Take a reading on the High Glacier"),
                         X(WN, "The Slumps", "Take a reading at the Slumps"),
                         X(WN, "The Braided Flats", "Take a reading on the Braided Flats")],
             accept=("Put your hand flat on the ice and count to thirty. If it's humming, Eske wants that written "
                     "down too."),
             done=("The numbers are in the book, and Eske says they're colder than last week. Marks are under the "
                   "board.")),
    ],
    [
        dict(id="cb_wsn_ishaara", title="Wanted: Pale Queen Ishaara", group=True,
             desc=("Pinned by the old trapper from Aklavik, under a sketch of a white cat with very long teeth: Pale "
                   "Queen Ishaara has come down off Frostsaber Rock again. She's killed more hunters than every other "
                   "cat on the rock together, and the trappers have pooled their money for her. Go as a group and "
                   "keep her in front of you. Signed by Silas Okpik, Everlook."),
             objectives=[BOSS("Pale Queen Ishaara", WN, "Kill Pale Queen Ishaara on Frostsaber Rock")],
             accept=("She'll freeze you where you stand if she gets the chance. Keep moving, and keep her where you "
                     "can see her."),
             done=("The trappers are back on the rock's slopes, arguing about who'll thank you first. The big pouch "
                   "is yours, from Silas.")),
        dict(id="cb_wsn_rock", title="Cats on the Flats",
             desc=("Pinned by Silas Okpik, in a careful old-fashioned hand: the cats on Frostsaber Rock are hunting "
                   "the flats in pairs, and the other animals are running ahead of them. Stalkers and huntresses come "
                   "down at dusk, the river wolves run in front, and the grizzlies turn and fight anything that "
                   "follows them. Thin the lot before somebody gets caught between. Signed by Silas Okpik, Everlook."),
             objectives=[K("Frostsaber Huntress", 3, WN, "Frostsaber Huntresses hunting in pairs"),
                         K("Frostsaber Stalker", 4, WN, "Frostsaber Stalkers on the slopes of the rock"),
                         K("Glacial River Wolf", 3, WN, "Glacial River Wolves running ahead"),
                         K("Flats Grizzly", 3, WN, "Flats Grizzlies on the flats")],
             accept=("They hunt in pairs. When you see one cat, look for the other before you've done anything."),
             done=("Silas walked out on the flats this morning and nothing followed him. Marks are in the box, from "
                   "Silas.")),
        dict(id="cb_wsn_glacier", title="Things off the Glacier",
             desc=("Pinned by Eske Halvard, with a note at the bottom asking people not to touch his instruments: the "
                   "glacier's moving faster than ever, and what it carries is walking out of the front. Revenants climb "
                   "out of the ice, the giants come down off the top, the stalkers hunt along the edge and the "
                   "mammoths wander too close to the snout. Somebody should thin them. Signed by Eske Halvard, the "
                   "High Glacier."),
             objectives=[K("Glacier Revenant", 4, WN, "Glacier Revenants climbing out of the ice"),
                         K("High Glacier Giant", 3, WN, "High Glacier Giants on the glacier"),
                         K("Frostsaber Stalker", 3, WN, "Frostsaber Stalkers along the ice"),
                         K("Thawed Woolly Mammoth", 3, WN, "Thawed Woolly Mammoths near the snout")],
             accept=("Watch the snout. When the ice cracks, something usually walks out of it, and it's usually angry."),
             done=("The snout's quiet and the instruments are where Eske left them. Marks are under the board.")),
        dict(id="cb_wsn_relics", title="Old Things from the Ice",
             desc=("Pinned by Krank Scrapmonger, with a buyer's name scratched out so nobody else can sell to him: the "
                   "glacier spits out buckles, blades and carved stones, and the things walking out of it carry them "
                   "inside. The revenants have the most, the giants have a few stuck in their hides and the doorguards "
                   "at the Deeps wear some as trophies. Bring them unbroken. Signed by Krank Scrapmonger, Everlook."),
             objectives=[F("cb_wsn_relic", 6, "Ice-Pressed Relics from revenants, giants and doorguards")],
             items={"cb_wsn_relic": ("Ice-Pressed Relic", "A carved stone or a worn buckle, pressed smooth by the "
                                     "glacier. Nobody alive can read the carving.",
                                     ["Glacier Revenant", "High Glacier Giant", "Winterfall Doorguard"])},
             accept=("Hit the ice, not the relic. A cracked relic's worth half, and Krank will know."),
             done=("Carving nobody's seen in a thousand years, and Krank's buyer is very happy. Marks are in the box.")),
        dict(id="cb_wsn_claims", title="Check the Claims",
             desc=("Pinned by Bud Halvorsen, in pencil with the spelling corrected twice: the river moved its channels "
                   "again in the night, and every claim on the flats might be under water. Somebody needs to walk the "
                   "Braided Flats, Mattie Kaye's trapline and the foot of Frostsaber Rock, and say where the gravel "
                   "bars are sitting now. His knees won't take the channels any more. Signed by Bud Halvorsen, Everlook."),
             objectives=[X(WN, "The Braided Flats", "Look at the gravel bars on the Braided Flats"),
                         X(WN, "The Trapline", "Look along the Trapline"),
                         X(WN, "Frostsaber Rock", "Look at the foot of Frostsaber Rock")],
             accept=("Look on the inside of the bends, where the water slows down. That's where the heavy stuff "
                     "drops."),
             done=("The bars are high and dry, and Bud's restaking at first light. Marks are in the box, with a "
                   "flake of gold for luck.")),
    ],
    [
        dict(id="cb_wsn_matriarch", title="Wanted: The Thawed Matriarch", group=True,
             desc=("A notice printed in Everlook with the Mayor's seal at the top: the Thawed Matriarch has flattened "
                   "two of the Mayor's ivory hunters and a sled, and the Mayor's put up a bounty himself. She's twice "
                   "the size of the herd and she charges anything in sight of it. Go as a group, and don't stand in "
                   "front of her. Signed by Mayor Grizzle Frostcog, Everlook."),
             objectives=[BOSS("The Thawed Matriarch", WN, "Kill the Thawed Matriarch at the Slumps")],
             accept=("She's slow to turn and very fast in a straight line. Make her turn as often as you can."),
             done=("The Mayor's throwing a party, and Pip's paying for it. The big pouch is yours, from the Mayor.")),
        dict(id="cb_wsn_deeps_road", title="The Road Under the Glacier",
             desc=("Pinned by Captain Rusk Boltjaw, with the Everlook Guard's mark stamped at the bottom: the Guard "
                   "uses the Deeps as a road under the glacier now, and the doors on either end have filled up again. "
                   "Doorguards and rot-tenders stand at both doors, and the revenants and giants come down off the ice "
                   "to see what's going on. Clear both ends for the patrols. Signed by Captain Rusk Boltjaw, Everlook."),
             objectives=[K("Winterfall Doorguard", 4, WN, "Winterfall Doorguards at both doors"),
                         K("Winterfall Rot-Tender", 4, WN, "Winterfall Rot-Tenders at both doors"),
                         K("Glacier Revenant", 3, WN, "Glacier Revenants come down off the ice"),
                         K("High Glacier Giant", 3, WN, "High Glacier Giants come down off the ice")],
             accept=("The west door's near the path in from the West, and the east door's near the path in from the "
                     "East. Do both, or the patrols won't go."),
             done=("The patrol went through the Deeps this morning and came out the far side in half a morning. "
                   "Marks are in the box, from Rusk.")),
        dict(id="cb_wsn_flats", title="Clear the Flats",
             desc=("Pinned by Mattie Kaye again, shorter than last time: the grizzlies have come back to the salmon, "
                   "the river wolves to the grizzlies' leftovers, the huntresses to the wolves and the mammoths to "
                   "everybody's grass. The flats are crowded, and Mattie would like them less crowded. She's said so twice now. Signed by Mattie "
                   "Kaye, the Trapline."),
             objectives=[K("Flats Grizzly", 4, WN, "Flats Grizzlies at the salmon channels"),
                         K("Glacial River Wolf", 4, WN, "Glacial River Wolves on the flats"),
                         K("Frostsaber Huntress", 3, WN, "Frostsaber Huntresses hunting the wolves"),
                         K("Thawed Woolly Mammoth", 3, WN, "Thawed Woolly Mammoths grazing the flats")],
             accept=("The grizzlies stand up when they see you. That means they're curious, but it ends the same way."),
             done=("The flats are back to a sensible number of animals. Marks are in the box, from Mattie.")),
        dict(id="cb_wsn_sap", title="Pots of Black Sap",
             desc=("Scratched on bark by Orrin Mossmane, with the Common copied out by Envoy Hruk in Everlook: the "
                   "Timbermaw want more of the black sap the tenders carry, to learn whether the rot's getting "
                   "stronger or weaker. The tenders carry it in pots, and the doorguards have it splashed down their "
                   "fur. Seal it before you carry it anywhere. Signed by Orrin Mossmane, the Deeps' West Door."),
             objectives=[F("cb_wsn_sap", 6, "Pots of Black Sap from Winterfall Rot-Tenders and Doorguards")],
             items={"cb_wsn_sap": ("Pot of Black Sap", "A small clay pot sealed with wax, heavy for its size. The stuff "
                                   "inside is thick and very cold.",
                                   ["Winterfall Rot-Tender", "Winterfall Doorguard"])},
             accept=("Both doors have tenders. Don't let a pot break near you, and don't let one break near your "
                     "food."),
             done=("Weaker than last month, the shamans say. That's the first good news about the rot all year. "
                   "Marks are under the board.")),
        dict(id="cb_wsn_doors", title="Both Doors and the Slumps",
             desc=("Scratched on bark by Orrin Mossmane, and written out again neatly by a goblin clerk: Orrin can watch "
                   "one door, but not both, and not the Slumps where the ground keeps sliding. Somebody needs to look "
                   "at the west door, the east door and the edge of the Slumps, and tell him whether anything's "
                   "changed. He'll be waiting at his post. Signed by Orrin Mossmane, the Deeps' West Door."),
             objectives=[X(WN, "The Deeps' West Door", "Look at the Deeps' west door"),
                         X(WN, "The Deeps' East Door", "Look at the Deeps' east door"),
                         X(WN, "The Slumps", "Look at the edge of the Slumps")],
             accept=("Look, and come back. Don't go in, because Orrin has lost enough cousins to that hole already."),
             done=("No new sap on the snow at either door, and the Slumps haven't moved. Orrin left the marks in the "
                   "box.")),
    ],
])

# =====================================================================================================================
# WINTERSPRING SOUTH (58-60). The posters: Tomas Quispe at the Glacier Foot, Apprentice Vael Frostquill on the slopes,
# Watcher Ise Nightfrost at the Approach, Aeris Greenwarden at the border, and Everlook (Karin Sorli, Krank, Dr.
# Mercier, Mizzy, Warden Shaela Frostbrand, Wicket).
# =====================================================================================================================
ZONES["winterspring_south"] = dict(name="Winterspring South", sets=[
    [
        dict(id="cb_wss_meltmaw", title="Wanted: Old Meltmaw", group=True,
             desc=("Pinned by the porter at the Glacier Foot, in careful Spanish with a Common copy below: Old Meltmaw "
                   "has come out from under the icefall again. He waits for the ice to fall and comes out under the "
                   "noise, and he's carried off two packs and nearly a porter this week. The camp asks for a group. "
                   "Signed by Tomas Quispe, the Glacier Foot."),
             objectives=[BOSS("Old Meltmaw", WS, "Kill Old Meltmaw at the Glacier Foot")],
             accept=("Listen for the crack of the ice, then look for him. He's never far behind the noise."),
             done=("The porters have their ropes back, and Old Meltmaw won't be coming for them again. The big pouch "
                   "is yours, from Tomas.")),
        dict(id="cb_wss_glacier_foot", title="The Glacier Foot",
             desc=("Pinned by Tomas Quispe, written on the back of a climbing permit nobody in Winterspring would "
                   "recognise: the camp at the Glacier Foot can't keep its tents up. Meltwater walks out of the ice and "
                   "washes them away, the yetis come down for whatever's left, the stone elementals roll through from "
                   "the moraine and the wolves follow everyone. The porters are tired of chasing their tents. Signed by Tomas Quispe, the Glacier Foot."),
             objectives=[K("Meltwater Elemental", 4, WS, "Meltwater Elementals at the Glacier Foot"),
                         K("Icefall Yeti", 4, WS, "Icefall Yetis under the icefall"),
                         K("Moraine Stone Elemental", 3, WS, "Moraine Stone Elementals rolling through"),
                         K("Moraine Wolf", 3, WS, "Moraine Wolves following the camp")],
             accept=("Don't fight the meltwater in the river. It's stronger in the water than out of it, and so is "
                     "the current."),
             done=("The tents stayed up all night, and so did Tomas, from habit. Marks are in the box.")),
        dict(id="cb_wss_north_of_the_gorge", title="What Comes North of the Gorge",
             desc=("Pinned by the Watcher at the Darkwhisper Approach, on grey paper with a Watcher's seal: the imps "
                   "and infernals that slip past the Watchers come north, and they drive everything in front of them. "
                   "The frostsaber prowlers and moraine wolves have been running ahead of the demons into the camps. "
                   "Clear all four, so the Watchers know what they're holding back. Signed by Watcher Ise Nightfrost, the "
                   "Darkwhisper Approach."),
             objectives=[K("Darkwhisper Imp", 4, WS, "Darkwhisper Imps slipping north"),
                         K("Gorge Infernal", 3, WS, "Gorge Infernals on the Approach"),
                         K("Frostsaber Prowler", 3, WS, "Frostsaber Prowlers running ahead of the demons"),
                         K("Moraine Wolf", 3, WS, "Moraine Wolves running ahead of the demons")],
             accept=("The imps are fast and greedy, and the infernals land wherever they like. Keep one eye on the "
                     "sky."),
             done=("Nothing came north last night that the Watchers didn't stop. Marks are in the box, from Ise.")),
        dict(id="cb_wss_ichor", title="Ichor for the Clinic",
             desc=("Pinned by Dr. Anais Mercier, with APPLY THINLY written at the bottom and underlined: the fel burns "
                   "coming back from the Approach need more salve, and the salve needs ichor. The felguard bleed the "
                   "most of it, the doomguard a darker kind and the imps a little each. Use glass, and stopper it tight. "
                   "Signed by Dr. Anais Mercier, Everlook."),
             objectives=[F("cb_wss_ichor", 6, "Fel Ichor from the Darkwhisper Felguard, Doomguard and Imps")],
             items={"cb_wss_ichor": ("Flask of Fel Ichor", "A stoppered glass flask of green ichor. It's eating at "
                                     "the cork already.",
                                     ["Darkwhisper Felguard", "Darkwhisper Doomguard", "Darkwhisper Imp"])},
             accept=("It eats through a cork in about an hour. Bring it back quickly, and don't put it in a pocket."),
             done=("Enough salve for a month of burns. Dr. Mercier says that's not enough, and she's right. Marks are "
                   "in the box.")),
        dict(id="cb_wss_trail", title="Walk the Southern Trail",
             desc=("Pinned by Karin Sorli, with a little map of the mail trail drawn in the corner: the trail south has "
                   "to be walked before the team goes out, every week, because the snow changes. Somebody needs to check "
                   "the Moraine, the Frostsaber Run and the Glacier Foot for overflow. The dogs trust Karin to know where the bad ice is. Signed by Karin Sorli, Everlook."),
             objectives=[X(WS, "The Moraine", "Check the trail across the Moraine"),
                         X(WS, "The Frostsaber Run", "Check the trail across the Frostsaber Run"),
                         X(WS, "The Glacier Foot", "Check the trail at the Glacier Foot")],
             accept=("Overflow is where the water comes up through the snow. It'll freeze a dog's feet in a minute."),
             done=("Hard-packed all the way, and the team went out this morning singing. Marks are in the box.")),
    ],
    [
        dict(id="cb_wss_azurescale", title="Wanted: Azurescale", group=True,
             desc=("Pinned by Magister Coldspark's apprentice on the slopes, in a very small and very tidy hand: "
                   "Azurescale leads the blue drakes on the Mazthoril Slopes, and she's driving everyone back from the "
                   "door again. She dives from very high up, and she doesn't miss often. The apprentice asks for a "
                   "group. Signed by Apprentice Vael Frostquill, the Mazthoril Slopes."),
             objectives=[BOSS("Azurescale", WS, "Kill Azurescale on the Mazthoril Slopes")],
             accept=("When her shadow gets small and fast, move. Then hit her while she's climbing again."),
             done=("Vael can see the door again, and he's writing it all down. The big pouch is yours.")),
        dict(id="cb_wss_slopes", title="Push Back from the Door",
             desc=("Pinned by Apprentice Vael Frostquill, under the Magister's seal: the blue flight's young are out "
                   "on the slopes again, as far as the river. Whelps, drakes and dragonspawn all guard the way to the "
                   "door, and the frostsaber prowlers have come up from the run to hunt the whelps. Push them all back "
                   "toward the door. Signed by Apprentice Vael Frostquill, the Mazthoril Slopes."),
             objectives=[K("Mazthoril Whelp", 4, WS, "Mazthoril Whelps on the slopes"),
                         K("Mazthoril Drake", 3, WS, "Mazthoril Drakes guarding the way"),
                         K("Mazthoril Dragonspawn", 3, WS, "Mazthoril Dragonspawn by the door"),
                         K("Frostsaber Prowler", 3, WS, "Frostsaber Prowlers hunting the whelps")],
             accept=("The whelps breathe frost like their parents. Don't let them surround you."),
             done=("They've pulled back to the door, and Vael's watching it instead of running from it. Marks are "
                   "in the box.")),
        dict(id="cb_wss_moraine", title="The Dog Trail Again",
             desc=("Pinned by Karin Sorli, with a paw print in the corner: the wolves are running alongside the team "
                   "again, the prowlers are stalking the dogs, the stone elementals are walking onto the trail and the "
                   "yetis at the foot are stealing supplies off the sled. Karin would like a clean run for once. "
                   "The dogs would too. Signed by Karin Sorli, Everlook."),
             objectives=[K("Moraine Wolf", 4, WS, "Moraine Wolves running beside the trail"),
                         K("Frostsaber Prowler", 4, WS, "Frostsaber Prowlers stalking the dogs"),
                         K("Moraine Stone Elemental", 3, WS, "Moraine Stone Elementals on the trail"),
                         K("Icefall Yeti", 3, WS, "Icefall Yetis at the Glacier Foot")],
             accept=("Keep the open snow at your back. The wolves lose interest when they can't split you off."),
             done=("A clean run, both ways, and the dogs sang at the end of it. Marks are in the box, from Karin.")),
        dict(id="cb_wss_scales", title="Blue Scales",
             desc=("Pinned by Krank Scrapmonger, with a buyer's note clipped to it that reads, in large letters, MORE: "
                   "the engineers want blue scales for their boilers and the armourers in Orgrimmar want them for "
                   "shields. The drakes have the biggest scales, the dragonspawn have good thick ones and the whelps "
                   "shed small bright ones. Wear thick gloves. Signed by Krank Scrapmonger, Everlook."),
             objectives=[F("cb_wss_scale", 6, "Blue Scales from Mazthoril Whelps, Drakes and Dragonspawn")],
             items={"cb_wss_scale": ("Blue Scale", "A blue scale from Mazthoril's young, so cold it frosts your "
                                     "gloves.",
                                     ["Mazthoril Whelp", "Mazthoril Drake", "Mazthoril Dragonspawn"])},
             accept=("Krank lost the skin off two fingers to one of these. He'd like you to keep yours."),
             done=("The engineers and the armourers are bidding each other up already. Marks are in the box, from "
                   "Krank.")),
        dict(id="cb_wss_border_watch", title="The Border Trees",
             desc=("Pinned by the druid who watches the Hyjal border, on a leaf pressed flat between two pages: the "
                   "trees on this side of the light keep growing, and their roots keep spreading. Somebody needs to look "
                   "at the Hyjal Border, the Glacier Foot and the Moraine, and say how far the roots have come this "
                   "week. Aeris won't leave the border long enough to look herself. Signed by Aeris Greenwarden, the Hyjal Border."),
             objectives=[X(WS, "The Hyjal Border", "Look at the trees on the Hyjal Border"),
                         X(WS, "The Glacier Foot", "Look for roots at the Glacier Foot"),
                         X(WS, "The Moraine", "Look for roots across the Moraine")],
             accept=("Don't touch the light, and don't step through it. Nobody who's tried has come back to say "
                     "what's there."),
             done=("The roots have reached the edge of the moraine. Aeris has written to Moonglade. Marks are in the "
                   "box.")),
    ],
    [
        dict(id="cb_wss_vathrax", title="Wanted: Vathrax the Gatebreaker", group=True,
             desc=("Pinned by Warden Shaela Frostbrand, on grey paper with the Watchers' seal pressed into it twice: "
                   "Vathrax the Gatebreaker leads the demons out of Darkwhisper Gorge again. He carries a stone from "
                   "the seal itself and he uses it to pry the cracks wider. The Warden asks for a group to bring him "
                   "down before the Approach falls. Signed by Warden Shaela Frostbrand, Everlook."),
             objectives=[BOSS("Vathrax the Gatebreaker", WS, "Kill Vathrax the Gatebreaker on the Darkwhisper Approach")],
             accept=("He's slow to swing and quick to hit. Get inside his reach and stay there."),
             done=("The cracks stopped growing the moment he fell. The big pouch is yours, from the Warden.")),
        dict(id="cb_wss_hold_the_mouth", title="Hold the Mouth",
             desc=("Pinned by Watcher Ise Nightfrost, and written fast: the Watchers are holding the mouth of the gorge "
                   "with whoever Everlook sends, and lately that's nobody. The felguard come first, the doomguard fly "
                   "in after them, the imps slip through underneath and the infernals fall wherever they like. Give the "
                   "Watchers one night's rest. Signed by Watcher Ise Nightfrost, the Darkwhisper Approach."),
             objectives=[K("Darkwhisper Felguard", 4, WS, "Darkwhisper Felguard at the gorge's mouth"),
                         K("Darkwhisper Doomguard", 3, WS, "Darkwhisper Doomguard flying in"),
                         K("Darkwhisper Imp", 4, WS, "Darkwhisper Imps slipping through"),
                         K("Gorge Infernal", 3, WS, "Gorge Infernals on the Approach")],
             accept=("The doomguard come down from above. Keep one eye on the sky and the other on the felguard."),
             done=("A full night's rest for the Watchers, and two of them slept through it. Marks are in the box, "
                   "from Ise.")),
        dict(id="cb_wss_border", title="The Walking Trees",
             desc=("Pinned by Aeris Greenwarden, written left-handed because her right arm's still in a sling: the "
                   "border's sentries are walking again, and the wisps are carrying seeds out of the light. The "
                   "prowlers and wolves won't go near the border now, so they crowd the snow beside it instead. Stop "
                   "the sentries, and the wisps with them. Signed by Aeris Greenwarden, the Hyjal Border."),
             objectives=[K("Hyjal Border Sentry", 3, WS, "Hyjal Border Sentries walking from the light"),
                         K("Hyjal Border Wisp", 4, WS, "Hyjal Border Wisps carrying seeds"),
                         K("Frostsaber Prowler", 3, WS, "Frostsaber Prowlers crowded beside the border"),
                         K("Moraine Wolf", 3, WS, "Moraine Wolves crowded beside the border")],
             accept=("Fire works on the sentries. Aeris will be very unhappy if you burn down her forest, though."),
             done=("The sentries are standing still again, and Aeris says that buys time. Marks are in the box.")),
        dict(id="cb_wss_seeds", title="Seeds for the Bench",
             desc=("Pinned by Mizzy Vialtwist, with a drawing of a jar that has a very large plant coming out of it: "
                   "the seeds from the Hyjal border grow before they touch the ground, and Mizzy wants more of them. "
                   "The wisps carry the most, and the sentries have seeds caught all through their bark. Keep them in "
                   "a tin, not a bag. Signed by Mizzy Vialtwist, Everlook."),
             objectives=[F("cb_wss_seed", 6, "Border Seeds from Hyjal Border Wisps and Sentries")],
             items={"cb_wss_seed": ("Border Seed", "A thumb-sized seed already split open and sending out a white "
                                    "root. It's growing in your hand.",
                                    ["Hyjal Border Wisp", "Hyjal Border Sentry"])},
             accept=("They'll root through a bag in an hour, so carry a tin. If one starts climbing your arm, drop "
                     "it."),
             done=("One of them's growing toward Mizzy's window already. She's delighted, and a little worried. "
                   "Marks are in the box.")),
        dict(id="cb_wss_survey", title="The South Since Last Week",
             desc=("Pinned by Wicket Gearspanner, with the newest map of the south pinned underneath it: the south "
                   "changes faster than any map can keep up with. Somebody needs to look at the Darkwhisper Approach, "
                   "the Mazthoril Slopes and the Frostsaber Run, and say what's moved. The last sheet's already wrong. Signed by Wicket Gearspanner, "
                   "Everlook."),
             objectives=[X(WS, "The Darkwhisper Approach", "Look at the Darkwhisper Approach"),
                         X(WS, "The Mazthoril Slopes", "Look at the Mazthoril Slopes"),
                         X(WS, "The Frostsaber Run", "Look at the Frostsaber Run")],
             accept=("Don't go into the gorge, and don't go into the caves. Wicket will map those from what other "
                     "people tell him."),
             done=("The Approach has spread east, and the slopes have more ice on them. The sheet's redrawn. Marks are "
                   "in the box, from Wicket.")),
    ],
])
