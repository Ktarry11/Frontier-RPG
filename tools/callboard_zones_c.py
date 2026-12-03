"""
Callboard dailies, batch C: Western Plaguelands South and North, Tempest Shallows and North Felwood
(tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other".
Hearthglen and its fields are left alone: nothing on the board points there.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

# =====================================================================================================================
# WESTERN PLAGUELANDS SOUTH (51-54). The posters: the Bulwark (High Executor Marla Venn, Apothecary Dorian Vesk,
# Deathguard Captain Ludo Vance, Surgeon Halbert Grey, Scout Agata Wrobel, Flamekeeper Rory Callahan, Chaplain Odile
# Marchand).
# =====================================================================================================================
WS = "Western Plaguelands South"

ZONES["western_plaguelands_south"] = dict(name="Western Plaguelands South", sets=[
    [
        dict(id="cb_ws_andor", title="Wanted: Magistrate Andor", group=True,
             desc=("A notice from the Bulwark, stamped by the High Executor herself: Magistrate Andor ran Andorhal when "
                   "it was a town, and he runs it still, from the town hall, with an army of the dead. Every patrol "
                   "the Bulwark sends into Andorhal comes back short. The High Executor wants the magistrate destroyed. "
                   "Go as a group, because the whole town will come at you. Signed by High Executor Marla Venn, the "
                   "Bulwark."),
             objectives=[BOSS("Magistrate Andor", WS, "Destroy Magistrate Andor in Andorhal")],
             accept=("He keeps to the middle of Andorhal. His necromancers raise the fallen as fast as you drop them, "
                     "so kill them first."),
             done=("Andorhal's quieter than it's been in years, and the next patrol came back whole. The High "
                   "Executor's pleased, and the big pouch is yours.")),
        dict(id="cb_ws_andorhal", title="The Streets of Andorhal",
             desc=("Pinned by the Deathguard captain, in a soldier's blunt hand: Andorhal's streets are full, and the "
                   "Bulwark's patrols can't get past the first square. Skeletons walk every road, abominations block "
                   "the alleys, necromancers raise more from the cellars and the archers shoot from the rooftops. Thin "
                   "the lot of them and the patrols can push further in. Signed by Deathguard Captain Ludo Vance, the "
                   "Bulwark."),
             objectives=[K("Andorhal Skeleton", 4, WS, "Andorhal Skeletons in the streets"),
                         K("Andorhal Abomination", 3, WS, "Andorhal Abominations blocking the alleys"),
                         K("Andorhal Necromancer", 3, WS, "Andorhal Necromancers raising the dead"),
                         K("Andorhal Skeletal Archer", 3, WS, "Andorhal Skeletal Archers on the rooftops")],
             accept=("Andorhal's in the middle of the Plaguelands. Keep to the walls, out of sight of the rooftops."),
             done=("We pushed three streets in today, the furthest anyone's got since the spring. The marks are in "
                   "the box, from Ludo.")),
        dict(id="cb_ws_fields", title="The Farms Are Lost",
             desc=("Pinned by the Bulwark's scout, who's been out to the farms and doesn't want to go back: Felstone "
                   "Field and Dalson's Tears were farms once, and now they're the Scourge's. Cultists stir the "
                   "cauldrons at Felstone, ghouls walk both fields, and the skeletons at Dalson's guard the barns. "
                   "Thin them before the cauldrons poison any more of the ground. Signed by Scout Agata Wrobel, the "
                   "Bulwark."),
             objectives=[K("Felstone Cultist", 4, WS, "Felstone Cultists at Felstone Field"),
                         K("Felstone Ghoul", 3, WS, "Felstone Ghouls in Felstone Field"),
                         K("Dalson's Ghoul", 3, WS, "Dalson's Ghouls at Dalson's Tears"),
                         K("Dalson's Skeleton", 3, WS, "Dalson's Skeletons guarding the barns")],
             accept=("Felstone's west of the road, Dalson's a little further on. Don't breathe near the cauldrons, "
                     "and don't drink anything you find there."),
             done=("The cauldrons are cold for now, and Felstone's well isn't green any more. That's a start. Marks in "
                   "the box, from Agata.")),
        dict(id="cb_ws_bone_dust", title="Bone Dust for the Apothecaries",
             desc=("Pinned by the Bulwark's apothecary, who's very clear about what he wants: the skeletons on Sorrow "
                   "Hill and the wandering ones on the roads both carry plague-dust in their bones. The apothecaries "
                   "need it to make the next batch of the cure, which is the only thing keeping the Bulwark's "
                   "soldiers on their feet. Bring a good few vials of it. Signed by Apothecary Dorian Vesk, the "
                   "Bulwark."),
             objectives=[F("cb_ws_bone_dust", 8, "Plague-dust from Wandering Skeletons and Andorhal Skeletons")],
             items={"cb_ws_bone_dust": ("Vial of Plague-Dust", "A small corked vial of grey dust that clings to the "
                                        "glass and never quite settles.",
                                        ["Wandering Skeleton", "Andorhal Skeleton"])},
             accept=("Sorrow Hill's to the south, and the wanderers are everywhere. Cork every vial as you go, and "
                     "keep them away from your face."),
             done=("Eight vials, and that's a full batch of the cure. Two dozen soldiers will be back on the wall "
                   "tomorrow. Marks in the box.")),
        dict(id="cb_ws_watch_points", title="Watch Points of the South",
             desc=("Pinned by the High Executor's clerk: the Bulwark needs to know what's moving in the south, and "
                   "nobody's looked in a week. Somebody should stand on Sorrow Hill, at Uther's Tomb and on the shore "
                   "of Darrowmere Lake, and come back with what they saw. The Bulwark can't plan without it. The "
                   "pay's in marks, through the board. Signed for High Executor Marla Venn, the Bulwark."),
             objectives=[X(WS, "Sorrow Hill", "Look out from Sorrow Hill"),
                         X(WS, "Uther's Tomb", "Look out from Uther's Tomb"),
                         X(WS, "Darrowmere Lake", "Look out over Darrowmere Lake")],
             accept=("Look and come back. If the cult's moving, the High Executor will want to know tonight."),
             done=("Nothing at the tomb, a lot at the lake. That tells us where to send the next patrol. Marks are in "
                   "the box.")),
    ],
    [
        dict(id="cb_ws_mother", title="Wanted: Mother of the Haunt", group=True,
             desc=("A notice from the Bulwark's chaplain, in a careful, sad hand: the thing the cult calls Mother of the "
                   "Haunt lives at the bottom of the Writhing Haunt, and every banshee in the south answers to her. "
                   "The chaplain's lost two acolytes to her singing. Put her to rest, and the banshees will scatter. Go "
                   "in a group, and stop your ears. Signed by Chaplain Odile Marchand, the Bulwark."),
             objectives=[BOSS("Mother of the Haunt", WS, "Put Mother of the Haunt to rest at the Writhing Haunt")],
             accept=("She's at the heart of the Writhing Haunt. When she starts to sing, get out of earshot, because "
                     "it's worse than it sounds."),
             done=("The banshees scattered the moment she was gone, just as I hoped. I've lit a candle for my two. The "
                   "big pouch is yours, from Odile.")),
        dict(id="cb_ws_haunt", title="The Writhing Haunt",
             desc=("Pinned by the Bulwark's surgeon, who's treated too many people coming back from the Haunt: the cult's "
                   "tenders keep the Haunt's dead fed, the banshees wail at anyone who comes near and the crypt fiends "
                   "burrow under the ground round it. The vultures circle overhead, waiting. Thin the lot of them and "
                   "the surgeon's beds might empty for once. Signed by Surgeon Halbert Grey, the Bulwark."),
             objectives=[K("Haunt Banshee", 4, WS, "Haunt Banshees at the Writhing Haunt"),
                         K("Writhing Crypt Fiend", 3, WS, "Writhing Crypt Fiends round the Haunt"),
                         K("Haunt Cult Tender", 3, WS, "Haunt Cult Tenders at the Writhing Haunt"),
                         K("Plaguewing Vulture", 3, WS, "Plaguewing Vultures over the Plaguelands")],
             accept=("The Haunt's to the east of the road. The fiends come up out of the ground, so listen for "
                     "digging."),
             done=("Not a single patient from the Haunt today. I sat down for the first time in a week. The marks are "
                   "in the box, from Halbert.")),
        dict(id="cb_ws_caer_darrow", title="Shades of Caer Darrow",
             desc=("Pinned by the Flamekeeper, who keeps the Bulwark's fires and wants Caer Darrow burned clean: the "
                   "island's shades walk the old town, the ghouls dig in the gardens and the lakewalkers climb out of "
                   "Darrowmere to join them. The snapjaws on the shore bite anyone crossing over. Clear a path to the "
                   "island and the Flamekeeper will do the rest. Signed by Flamekeeper Rory Callahan, the Bulwark."),
             objectives=[K("Caer Darrow Shade", 4, WS, "Caer Darrow Shades in the old town"),
                         K("Caer Darrow Ghoul", 3, WS, "Caer Darrow Ghouls in the gardens"),
                         K("Drowned Lakewalker", 3, WS, "Drowned Lakewalkers out of Darrowmere"),
                         K("Darrowmere Snapjaw", 3, WS, "Darrowmere Snapjaws on the shore")],
             accept=("Caer Darrow's the island in Darrowmere Lake. Stay off the main gate, because that's another "
                     "matter entirely."),
             done=("My fires burned bright on the island tonight, and nothing came out of the water to put them out. "
                   "Marks are in the box, from Rory.")),
        dict(id="cb_ws_cauldron_reagent", title="Cauldron Reagents",
             desc=("Pinned by the Bulwark's apothecary again: the cult's cauldron lords and necrolytes carry the "
                   "reagents that brew the plague. If the apothecaries can study them, they can brew the cure faster. "
                   "The cauldron lords at Felstone carry the strongest of it, and the necrolytes at Dalson's carry the "
                   "rest. Bring it sealed, and bring it soon. Signed by Apothecary Dorian Vesk, the Bulwark."),
             objectives=[F("cb_ws_reagent", 6, "Cauldron reagents from Felstone Cauldron Lords and Cauldron Necrolytes")],
             items={"cb_ws_reagent": ("Sealed Cauldron Reagent", "A wax-sealed jar of thick green paste that "
                                      "bubbles very slowly, all on its own.",
                                      ["Felstone Cauldron Lord", "Cauldron Necrolyte"])},
             accept=("The cauldron lords are at Felstone Field, the necrolytes at Dalson's Tears. Seal the jars before "
                     "you carry them, or you'll regret it."),
             done=("Six jars, sealed properly. We'll have the next batch of the cure a day early. The marks are in "
                   "the box.")),
        dict(id="cb_ws_patrol", title="The Bulwark's Long Patrol",
             desc=("Pinned by the Deathguard captain: the long patrol runs from the Bulwark Gate to Felstone Field and "
                   "on to Dalson's Tears, and it hasn't run in three days. Somebody should walk it in the patrol's "
                   "place and see what's changed. The Bulwark can't hold what it doesn't watch. The marks come "
                   "through the board, as always. Signed by Deathguard Captain Ludo Vance, the Bulwark."),
             objectives=[X(WS, "Bulwark Gate", "Start the patrol at the Bulwark Gate"),
                         X(WS, "Felstone Field", "Walk the patrol to Felstone Field"),
                         X(WS, "Dalson's Tears", "Walk the patrol to Dalson's Tears")],
             accept=("Walk it the way the patrol does. If the farms are burning, come back faster."),
             done=("Nothing new at Felstone, two new cauldrons at Dalson's. That's what I'll send them for next. "
                   "Marks in the box, from Ludo.")),
    ],
    [
        dict(id="cb_ws_darrowjaw", title="Wanted: Old Darrowjaw", group=True,
             desc=("A notice from the Bulwark's scout, pinned with a tooth as long as a finger: Old Darrowjaw is the "
                   "biggest snapjaw in Darrowmere, and the plague's made it bigger. It's dragged three of the Bulwark's "
                   "scouts into the lake. The scout wants it dead, and she's not going near it on her own again. "
                   "Go as a group. Signed by Scout Agata Wrobel, the Bulwark."),
             objectives=[BOSS("Old Darrowjaw", WS, "Kill Old Darrowjaw in Darrowmere Lake")],
             accept=("It lies in the shallows on the north shore of the lake. When it snaps, step back, because it "
                     "doesn't let go."),
             done=("The scouts swam across the shallows this morning to prove a point, which was stupid, but they came "
                   "back. The big pouch is yours.")),
        dict(id="cb_ws_lake", title="Darrowmere's Shore",
             desc=("Pinned by the Flamekeeper: the shore of Darrowmere Lake is where the Bulwark draws its clean water, "
                   "and right now it's crawling. The lakewalkers climb out at dusk, the snapjaws lie in the reeds, the "
                   "vultures pick at whatever's left and the plague-ridden wolves come down to drink. Clear it so the "
                   "carriers can get through. Signed by Flamekeeper Rory Callahan, the Bulwark."),
             objectives=[K("Drowned Lakewalker", 4, WS, "Drowned Lakewalkers on Darrowmere's shore"),
                         K("Darrowmere Snapjaw", 4, WS, "Darrowmere Snapjaws in the reeds"),
                         K("Plaguewing Vulture", 3, WS, "Plaguewing Vultures over the lake"),
                         K("Plague-Ridden Wolf", 3, WS, "Plague-Ridden Wolves come to drink")],
             accept=("The lake's in the south-east. Fill nothing from it yourself, because it's not clean until the "
                     "apothecaries say so."),
             done=("The carriers came back with full barrels and no bites. The apothecaries will clean it tonight. "
                   "Marks are in the box.")),
        dict(id="cb_ws_roads", title="The Plaguelands Roads",
             desc=("Pinned by the High Executor's clerk, who'd like the roads open: every road out of the Bulwark is "
                   "watched by something. Wandering skeletons walk them, plague-ridden wolves hunt the edges, the "
                   "diseased bears come out of the trees and the Scarlet outriders ride them looking for anyone they "
                   "don't like. Clear the roads so the Bulwark's carts can run. Signed for High Executor Marla Venn, "
                   "the Bulwark."),
             objectives=[K("Wandering Skeleton", 4, WS, "Wandering Skeletons on the roads"),
                         K("Plague-Ridden Wolf", 3, WS, "Plague-Ridden Wolves at the roadside"),
                         K("Diseased Black Bear", 3, WS, "Diseased Black Bears out of the trees"),
                         K("Scarlet Outrider", 3, WS, "Scarlet Outriders riding through Andorhal")],
             accept=("They're all over the south. The outriders charge, so step aside and hit them when they turn."),
             done=("Two carts went through to Andorhal's edge and back without losing a wheel. That's the road open. "
                   "Marks in the box.")),
        dict(id="cb_ws_scarlet_orders", title="Scarlet Orders",
             desc=("Pinned by the Bulwark's spymaster, who never signs with a name: the Scarlet riders in Andorhal carry "
                   "orders sealed in red wax, and the field chaplains carry the copies. The Bulwark wants them all. "
                   "Whatever the Scarlets are planning in Andorhal, the High Executor wants to know before they do it. "
                   "Bring the orders to any board. Signed for the Bulwark's watchers."),
             objectives=[F("cb_ws_orders", 6, "Sealed orders from Scarlet Outriders and Scarlet Field Chaplains")],
             items={"cb_ws_orders": ("Sealed Scarlet Orders", "A folded letter sealed in red wax, with a flame "
                                     "pressed into the seal and nothing written on the outside.",
                                     ["Scarlet Outrider", "Scarlet Field Chaplain"])},
             accept=("They ride through Andorhal, mostly round the edges. Don't break the seals, because the watchers "
                     "want them whole."),
             done=("Six sets of orders, every seal whole. The watchers have been reading since noon and haven't "
                   "stopped swearing. Marks are in the box.")),
        dict(id="cb_ws_cure_posts", title="Carrying the Cure",
             desc=("Pinned by the Bulwark's surgeon: the cure has to reach the soldiers posted out in the field, and "
                   "the runners are all down with the plague themselves. Somebody should carry it to Sorrow Hill, to "
                   "the watchers at Uther's Tomb and to the patrol at Andorhal's edge. The vials are light. The road "
                   "isn't. Signed by Surgeon Halbert Grey, the Bulwark."),
             objectives=[X(WS, "Sorrow Hill", "Carry the cure to Sorrow Hill"),
                         X(WS, "Uther's Tomb", "Carry the cure to Uther's Tomb"),
                         X(WS, "Andorhal", "Carry the cure to Andorhal's edge")],
             accept=("Hand them over and come back. Don't stop to fight anything you don't have to."),
             done=("Every post got its cure, and nobody's dropping in the field tonight. That's your doing. Marks in "
                   "the box, from Halbert.")),
    ],
])

# =====================================================================================================================
# TEMPEST SHALLOWS (52-55). The posters: Ashclaim Landing (Bosun Grekka Sparfall, Surveyor Pim Brackwhistle, Shipwright
# Rozz Keelhaul, Gatewatch Bron Emberhold, Prospector Hesta Ironwick, Tidewalker Jex).
# =====================================================================================================================
TS = "Tempest Shallows"

ZONES["tempest_shallows"] = dict(name="Tempest Shallows", sets=[
    [
        dict(id="cb_ts_barge_eater", title="Wanted: The Barge-Eater", group=True,
             desc=("A notice from the Landing's bosun, in big letters with the word EATER underlined three times: the "
                   "Barge-Eater has sunk two barges this month, and the third crew only got off by swimming. It's a "
                   "crab the size of a hut, and it thinks the shallows are its own. The Landing wants it gone before "
                   "the next barge goes out. Go as a group, and bring something heavy. Signed by Bosun Grekka "
                   "Sparfall, Ashclaim Landing."),
             objectives=[BOSS("The Barge-Eater", TS, "Kill the Barge-Eater in the Tempest Shallows")],
             accept=("It sits in the deep water off the Shallows. When it burrows, move, because it comes up "
                     "underneath."),
             done=("The next barge went out and came back with its keel on. The whole Landing cheered. The big pouch "
                   "is yours, from Grekka.")),
        dict(id="cb_ts_shallows", title="Clear the Shallows",
             desc=("Pinned by the Landing's tidewalker, who knows every rock in the Shallows: the barges can't get in "
                   "or out without something trying to sink them. Snappers bite the hulls, bargebreaker crabs climb "
                   "aboard, and the wreckpicker murlocs strip anything that gets stuck. The basilisks have come down "
                   "off the gate to sun on the rocks. Clear the channel and the barges can run. Signed by Tidewalker "
                   "Jex, Ashclaim Landing."),
             objectives=[K("Shallows Snapper", 4, TS, "Shallows Snappers in the channel"),
                         K("Bargebreaker Crab", 4, TS, "Bargebreaker Crabs on the barges"),
                         K("Wreckpicker Murloc", 3, TS, "Wreckpicker Murlocs stripping the wrecks"),
                         K("Rubble Basilisk", 3, TS, "Rubble Basilisks sunning on the rocks")],
             accept=("The Shallows are off the Landing. Wade where it's shallow, and keep out of the dark water."),
             done=("Two barges in and out on one tide, which hasn't happened since the summer. Marks are in the box, "
                   "from Jex.")),
        dict(id="cb_ts_green_belt", title="The Green Belt",
             desc=("Pinned by the Landing's prospector, who'd like to dig in peace: the Green Belt is where the good ore "
                   "is, and it's guarded by everything that lives in it. Raptors hunt the clearings, the panthers drop "
                   "out of the canopy and the gorillas throw rocks at anyone who comes near. The scorpions have crawled "
                   "down off the slope to join them. Clear a path to the seams. Signed by Prospector Hesta Ironwick, "
                   "Ashclaim Landing."),
             objectives=[K("Greenbelt Raptor", 4, TS, "Greenbelt Raptors in the clearings"),
                         K("Canopy Panther", 3, TS, "Canopy Panthers in the Green Belt"),
                         K("Ashfur Gorilla", 3, TS, "Ashfur Gorillas throwing rocks"),
                         K("Ashscree Scorpion", 3, TS, "Ashscree Scorpions on the Scoured Slope")],
             accept=("The Belt's the jungle above the Landing. Look up as often as you look ahead, because the panthers "
                     "drop."),
             done=("I got two full sacks out of the seams today without a single raptor in sight. That'll pay for the "
                   "week. Marks in the box, from Hesta.")),
        dict(id="cb_ts_wreck_brass", title="Brass from the Wrecks",
             desc=("Pinned by the Landing's shipwright, who's out of fittings: the wreckpicker murlocs strip the old "
                   "wrecks of their brass, and the bargebreaker crabs carry bits of it in their shells. The shipwright "
                   "would like it back, because there's no other brass on this coast. Bring as much as you can. Any "
                   "board will take it. Signed by Shipwright Rozz Keelhaul, Ashclaim Landing."),
             objectives=[F("cb_ts_brass", 8, "Wreck brass from Wreckpicker Murlocs and Bargebreaker Crabs")],
             items={"cb_ts_brass": ("Wreck Brass Fitting", "A green-crusted brass fitting off an old hull, still "
                                    "solid under the crust.",
                                    ["Wreckpicker Murloc", "Bargebreaker Crab"])},
             accept=("They're all in the Shallows. The murlocs hoard it in little piles, so check round the rocks."),
             done=("Eight good fittings, and the barge that sank last week is half rebuilt already. Marks are in the "
                   "box, from Rozz.")),
        dict(id="cb_ts_survey", title="The Surveyor's Stakes",
             desc=("Pinned by the Landing's surveyor, who's very precise: the stakes on the Green Belt, on the Scoured "
                   "Slope and at Khaz Varun's Gate tell the Landing how far the ash is moving, and they need reading. "
                   "Read each stake and bring back the number. The surveyor will do the sums. It's a long walk "
                   "between them. Signed by Surveyor Pim Brackwhistle, Ashclaim Landing."),
             objectives=[X(TS, "The Green Belt", "Read the stake on the Green Belt"),
                         X(TS, "The Scoured Slope", "Read the stake on the Scoured Slope"),
                         X(TS, "Khaz Varun's Gate", "Read the stake at Khaz Varun's Gate")],
             accept=("Read them from the front, not from the side. You'd be amazed how many people get that wrong."),
             done=("The ash has moved two hands down the slope since last week. I'll tell the bosun. Marks are in "
                   "the box, from Pim.")),
    ],
    [
        dict(id="cb_ts_sootwing", title="Wanted: Sootwing", group=True,
             desc=("A notice from the gatewatch, with a scorch mark across it: Sootwing is a young dragon off the Scoured "
                   "Slope, and it's grown big enough to raid the Landing's stores. It burned the cookhouse roof last "
                   "week. The Landing wants it brought down before it gets any bigger. Go as a group, because it "
                   "doesn't land for long. Signed by Gatewatch Bron Emberhold, Ashclaim Landing."),
             objectives=[BOSS("Sootwing", TS, "Kill Sootwing on the Scoured Slope")],
             accept=("It nests at the top of the Scoured Slope. When it breathes in deep, get behind a rock."),
             done=("The cook's rebuilt the roof and swears it'll stay up this time. The big pouch is yours, from "
                   "Bron.")),
        dict(id="cb_ts_slope", title="The Scoured Slope",
             desc=("Pinned by the gatewatch, who watches the slope all day: the Scoured Slope is waking up. Flame "
                   "spirits rise out of the vents, the scorpions crawl over the scree and the ash-wing whelps chase "
                   "anything that moves. The basilisks have come up from the gate to feed on the heat. Thin them before "
                   "they come down to the Landing. Signed by Gatewatch Bron Emberhold, Ashclaim Landing."),
             objectives=[K("Cinderslope Flame Spirit", 4, TS, "Cinderslope Flame Spirits rising from the vents"),
                         K("Ashscree Scorpion", 4, TS, "Ashscree Scorpions on the scree"),
                         K("Ashwing Whelp", 3, TS, "Ashwing Whelps on the Scoured Slope"),
                         K("Rubble Basilisk", 3, TS, "Rubble Basilisks at Khaz Varun's Gate")],
             accept=("The slope's above the Landing, to the east. Don't stand on the vents, because they're "
                     "never as cold as they look."),
             done=("The slope's quieter tonight, and nothing came down to the Landing. That's what I wanted. Marks in "
                   "the box, from Bron.")),
        dict(id="cb_ts_gate", title="The Squatters at the Gate",
             desc=("Pinned by the Landing's prospector again: the squatters at Khaz Varun's Gate rob every digger who "
                   "goes up there. The brawlers break heads, the ashpreachers stir them up with sermons and the "
                   "basilisks they keep as guards turn anyone slow to stone. The whelps from the slope nest on the "
                   "gate's walls. Break them up so the diggers can get past. Signed by Prospector Hesta Ironwick, "
                   "Ashclaim Landing."),
             objectives=[K("Gate-Squatter Brawler", 4, TS, "Gate-Squatter Brawlers at Khaz Varun's Gate"),
                         K("Gate-Squatter Ashpreacher", 3, TS, "Gate-Squatter Ashpreachers at the gate"),
                         K("Rubble Basilisk", 3, TS, "Rubble Basilisks guarding the gate"),
                         K("Ashwing Whelp", 3, TS, "Ashwing Whelps on the gate's walls")],
             accept=("The gate's up the slope, at the mountain's foot. Shut the preachers up first, because the "
                     "brawlers fight harder while they're talking."),
             done=("Three diggers went past the gate today and none of them came back robbed. The marks are in the "
                   "box, from Hesta.")),
        dict(id="cb_ts_panther_pelts", title="Pelts from the Belt",
             desc=("Pinned by the Landing's cook, who also does the tanning, because nobody else will: the canopy "
                   "panthers and the ashfur gorillas both have pelts that keep the ash out. The Landing's crews need "
                   "new hoods before the next ashfall. Bring some of both. The board will pay you for them. Signed by "
                   "the Landing's cookhouse."),
             objectives=[F("cb_ts_pelt", 8, "Pelts from Canopy Panthers and Ashfur Gorillas")],
             items={"cb_ts_pelt": ("Ash-Proof Pelt", "A thick dark pelt with fur so close the ash just slides off "
                                   "it.",
                                   ["Canopy Panther", "Ashfur Gorilla"])},
             accept=("They're both in the Green Belt. Skin them quick, before the ash gets into the fur."),
             done=("Eight good pelts, and the crews will have hoods by the next ashfall. Marks are in the box.")),
        dict(id="cb_ts_beacons", title="Lighting the Beacons",
             desc=("Pinned by the bosun: the Landing keeps beacons lit for the barges, and the ash keeps putting them "
                   "out. Somebody should relight the beacon at the Landing, the one out in the Shallows and the one on "
                   "the Green Belt's point. Without them, the barges come in blind. The bosun would do it, but the dock "
                   "can't spare anyone. Signed by Bosun Grekka Sparfall, Ashclaim Landing."),
             objectives=[X(TS, "Ashclaim Landing", "Relight the beacon at Ashclaim Landing"),
                         X(TS, "The Tempest Shallows", "Relight the beacon out in the Shallows"),
                         X(TS, "The Green Belt", "Relight the beacon on the Green Belt")],
             accept=("Light them from the windward side, or the ash blows them straight out again."),
             done=("All three burning, and the evening barge came in straight as a line. Marks in the box, from "
                   "Grekka.")),
    ],
    [
        dict(id="cb_ts_borrik", title="Wanted: Borrik the Unhoused", group=True,
             desc=("A notice from the gatewatch, signed twice for emphasis: Borrik the Unhoused leads the squatters at "
                   "Khaz Varun's Gate, and he's sworn that no Landing digger will pass the gate while he lives. He's "
                   "made good on it so far. The Landing wants him gone. Go as a group, because his brawlers are loyal. "
                   "Signed by Gatewatch Bron Emberhold, Ashclaim Landing."),
             objectives=[BOSS("Borrik the Unhoused", TS, "Defeat Borrik the Unhoused at Khaz Varun's Gate")],
             accept=("He holds court in the middle of the gate. When he stamps, the rubble falls, so watch the walls "
                     "above you."),
             done=("The squatters broke up the moment he fell, and the diggers walked straight through. The big "
                   "pouch is yours, from Bron.")),
        dict(id="cb_ts_jungle", title="Deep in the Green Belt",
             desc=("Pinned by the Landing's botanist, who's come to study the jungle and can't get past its edge: the "
                   "Green Belt's beasts don't like visitors. The raptors hunt in packs, the gorillas guard their "
                   "groves, the panthers stalk the paths and the crabs have come up from the Shallows into the "
                   "streams. Thin them so the botanist can work. Signed for the Landing's botanist."),
             objectives=[K("Greenbelt Raptor", 4, TS, "Greenbelt Raptors in the Green Belt"),
                         K("Ashfur Gorilla", 4, TS, "Ashfur Gorillas guarding their groves"),
                         K("Canopy Panther", 3, TS, "Canopy Panthers stalking the paths"),
                         K("Bargebreaker Crab", 3, TS, "Bargebreaker Crabs up from the Shallows")],
             accept=("The Belt's above the Landing. Leave the flowers alone, because the botanist wants them "
                     "whole."),
             done=("The botanist's been sketching all day and hasn't once been chased. That's a first for this "
                   "jungle. Marks in the box.")),
        dict(id="cb_ts_shore", title="The Landing's Shore",
             desc=("Pinned by the shipwright: the shore by the Landing's become a hunting ground. Murlocs come up the "
                   "beach at night, the snappers lie in the shallows by the slipway, the crabs pull the timber off the "
                   "stacks and the raptors have come down out of the Belt to see what's for supper. Clear the shore "
                   "so the slipway can work. Signed by Shipwright Rozz Keelhaul, Ashclaim Landing."),
             objectives=[K("Wreckpicker Murloc", 4, TS, "Wreckpicker Murlocs up the beach"),
                         K("Shallows Snapper", 3, TS, "Shallows Snappers by the slipway"),
                         K("Bargebreaker Crab", 3, TS, "Bargebreaker Crabs on the timber stacks"),
                         K("Greenbelt Raptor", 3, TS, "Greenbelt Raptors down from the Belt")],
             accept=("Work the shore near the Landing and out into the Shallows. Keep the timber stacks between you "
                     "and the raptors."),
             done=("The slipway's working, and we laid a new keel this afternoon. Marks are in the box, from Rozz.")),
        dict(id="cb_ts_embers", title="Living Embers",
             desc=("Pinned by the Landing's medic, who has a use for everything: the flame spirits on the slope leave "
                   "living embers when they go out, and the ash-wing whelps carry them in their throats. An ember in a "
                   "jar keeps a sickroom warm for a week. The medic's out, and the nights are cold. Bring a few to any "
                   "board. Signed for the Landing's infirmary."),
             objectives=[F("cb_ts_ember", 6, "Living embers from Cinderslope Flame Spirits and Ashwing Whelps")],
             items={"cb_ts_ember": ("Living Ember", "A coal that never stops glowing, warm right through the jar "
                                    "it's kept in.",
                                    ["Cinderslope Flame Spirit", "Ashwing Whelp"])},
             accept=("They're all on the Scoured Slope. Carry them in something that won't burn, which rules out most "
                     "bags."),
             done=("Six embers, and the sickroom's warm for the first time this week. The patients are grateful. Marks "
                   "in the box.")),
        dict(id="cb_ts_ash_line", title="Where the Ash Falls",
             desc=("Pinned by the surveyor: the Landing wants to know where the last ashfall landed thickest, so it "
                   "knows where not to build. Walk out to the Scoured Slope, to Khaz Varun's Gate and down into the "
                   "Shallows, and see how deep it lies. The surveyor's guessing it's worst at the gate. It would be "
                   "nice to know for sure. Signed by Surveyor Pim Brackwhistle, Ashclaim Landing."),
             objectives=[X(TS, "The Scoured Slope", "Measure the ash on the Scoured Slope"),
                         X(TS, "Khaz Varun's Gate", "Measure the ash at Khaz Varun's Gate"),
                         X(TS, "The Tempest Shallows", "Measure the ash in the Shallows")],
             accept=("Push a stick in and see how far it goes. Then tell me, and I'll do the rest."),
             done=("Worst on the slope, not at the gate, so I was wrong, and that's useful too. Marks are in the box, "
                   "from Pim.")),
    ],
])

# =====================================================================================================================
# NORTH FELWOOD (53-55). The posters: Talonbranch Glade (Captain Elanya Swiftbrook, Druid Arathel Greenvale, Scout
# Barrowpaw) and the Timbermaw at the gate (Gatewarden Thornclaw).
# =====================================================================================================================
NF = "North Felwood"

ZONES["north_felwood"] = dict(name="North Felwood", sets=[
    [
        dict(id="cb_nf_pyrrhax", title="Wanted: Pyrrhax the Fallen Star", group=True,
             desc=("A notice from Talonbranch Glade, singed at one corner: Pyrrhax came down in the night like a falling "
                   "star and made the crater his own. The felguards and infernals in Felbrand Crater answer to him, "
                   "and the fel's spreading from it every day. Talonbranch wants him destroyed. Go as a group, and go "
                   "ready for fire. Signed by Captain Elanya Swiftbrook, Talonbranch Glade."),
             objectives=[BOSS("Pyrrhax the Fallen Star", NF, "Destroy Pyrrhax the Fallen Star in Felbrand Crater")],
             accept=("He burns at the bottom of Felbrand Crater. When the ground glows round you, move, because "
                     "something's about to fall on it."),
             done=("The crater's stopped glowing, and the fel's pulled back a little. The Glade owes you for this. "
                   "The big pouch is yours, from Elanya.")),
        dict(id="cb_nf_crater", title="The Crater's Demons",
             desc=("Pinned by the Glade's scout, who's been watching the crater from a tree for three days: Felbrand "
                   "Crater's full of demons, and more come out every night. Felguards hold the rim, hellhounds hunt "
                   "the slopes, infernals crash about in the bottom and the imps run messages between them all. Thin "
                   "them before they march on the Glade. Signed by Scout Barrowpaw, Talonbranch Glade."),
             objectives=[K("Felbrand Felguard", 4, NF, "Felbrand Felguards on the crater's rim"),
                         K("Felbrand Hellhound", 3, NF, "Felbrand Hellhounds on the slopes"),
                         K("Felbrand Infernal", 3, NF, "Felbrand Infernals in the crater"),
                         K("Crater Imp", 4, NF, "Crater Imps running messages")],
             accept=("The crater's in the middle of North Felwood. The hellhounds eat magic, so don't rely on it "
                     "near them."),
             done=("They didn't march tonight, and I'd put that down to you. The marks are in the box, from "
                   "Barrowpaw.")),
        dict(id="cb_nf_felpaw", title="The Deadwood at Felpaw",
             desc=("Pinned by the Timbermaw gatewarden, in careful Common: the Deadwood at Felpaw Village were "
                   "Timbermaw once, and the fel's made them something else. Their warriors raid the gate, the den "
                   "watchers guard the village, the pathfinders scout for weak spots and the shamans call the fel down "
                   "on anyone they catch. The Hold grieves for them, but they have to be stopped. Signed by Gatewarden "
                   "Thornclaw, Timbermaw Gate."),
             objectives=[K("Deadwood Warrior", 4, NF, "Deadwood Warriors at Felpaw Village"),
                         K("Deadwood Den Watcher", 3, NF, "Deadwood Den Watchers guarding the village"),
                         K("Deadwood Pathfinder", 3, NF, "Deadwood Pathfinders scouting the woods"),
                         K("Deadwood Shaman", 3, NF, "Deadwood Shamans calling the fel down")],
             accept=("Felpaw's in the north of North Felwood, near the gate. The shamans heal the others, so kill "
                     "them first."),
             done=("The raids stopped today. The Hold is sad and grateful, both at once. Marks in the box, from "
                   "Thornclaw.")),
        dict(id="cb_nf_ooze", title="Ooze from Bloodvenom Falls",
             desc=("Pinned by the Glade's druid, who's studying how the fel spreads through water: the seepage oozes at "
                   "Bloodvenom Falls carry the poison in its purest form, and the fel-rotted bears that drink there "
                   "carry it in their blood. The druid wants samples of both. Bring them sealed, and bring them to any "
                   "board. Signed by Druid Arathel Greenvale, Talonbranch Glade."),
             objectives=[F("cb_nf_ooze", 8, "Fel samples from Seepage Oozes and Fel-Rotted Bears")],
             items={"cb_nf_ooze": ("Sealed Fel Sample", "A stoppered flask of thick green fluid, faintly warm, "
                                   "which smells of rotting leaves.",
                                   ["Seepage Ooze", "Fel-Rotted Bear"])},
             accept=("The falls are in the south of North Felwood. Don't touch the water, whatever happens."),
             done=("Eight samples, and I've already found the thing in them I was looking for. This might help. Marks "
                   "in the box, from Arathel.")),
        dict(id="cb_nf_watchtrees", title="The Watch-Trees",
             desc=("Pinned by the Glade's captain: Talonbranch keeps scouts in three old trees, at Irontree Woods, "
                   "above Bloodvenom Falls and near the Timbermaw Gate, and none of them has sent word in two days. "
                   "Somebody should go and check on each. If a tree's empty, that's bad news. Bring it back either "
                   "way. Signed by Captain Elanya Swiftbrook, Talonbranch Glade."),
             objectives=[X(NF, "Irontree Woods", "Check the watch-tree in Irontree Woods"),
                         X(NF, "Bloodvenom Falls", "Check the watch-tree above Bloodvenom Falls"),
                         X(NF, "Timbermaw Gate", "Check the watch-tree by the Timbermaw Gate")],
             accept=("Call up to them before you climb. They're nervous, and they've got bows."),
             done=("All three trees still manned, and all three just hungry. I've sent food. Marks in the box, from "
                   "Elanya.")),
    ],
    [
        dict(id="cb_nf_grimpelt", title="Wanted: Chieftain Grimpelt", group=True,
             desc=("A notice from the Timbermaw, tied to the board with a knotted cord: Chieftain Grimpelt leads the "
                   "Deadwood at Felpaw, and it was his choice to drink the fel. The Hold's elders want him put down, so "
                   "his tribe has no one to follow. He's big, and his den watchers don't leave his side. Go as a "
                   "group. Signed by Gatewarden Thornclaw, Timbermaw Gate."),
             objectives=[BOSS("Chieftain Grimpelt", NF, "Kill Chieftain Grimpelt at Felpaw Village")],
             accept=("He sits at the heart of Felpaw Village. When he roars, the whole village comes, so be ready."),
             done=("The Deadwood scattered into the woods without him. Some of them might even come home one day. The "
                   "big pouch is yours.")),
        dict(id="cb_nf_jadefire", title="Jadefire Glen",
             desc=("Pinned by the Glade's scout: the satyrs in Jadefire Glen have been busy, and none of it's good. The "
                   "rogues and tricksters lay traps on every path, the shadowstalkers come at night and the "
                   "hellcallers are calling something big. Thin them before they finish whatever they're calling. "
                   "Signed by Scout Barrowpaw, Talonbranch Glade."),
             objectives=[K("Jadefire Rogue", 4, NF, "Jadefire Rogues in Jadefire Glen"),
                         K("Jadefire Trickster", 3, NF, "Jadefire Tricksters laying traps"),
                         K("Jadefire Shadowstalker", 3, NF, "Jadefire Shadowstalkers in the glen"),
                         K("Jadefire Hellcaller", 3, NF, "Jadefire Hellcallers at their circles")],
             accept=("The glen's in the west. Watch the paths for tripwires, because the tricksters love a tripwire."),
             done=("Two of their circles are broken, and whatever they were calling stayed where it was. The marks are "
                   "in the box, from Barrowpaw.")),
        dict(id="cb_nf_irontree", title="The Rot in Irontree",
             desc=("Pinned by the Glade's druid, who loves Irontree Woods more than anywhere: the woods are rotting from "
                   "the inside. The warpwood treants walk where they shouldn't, the fel-rotted bears break everything "
                   "they touch, the stags have gone mad and the plaguefang wolves hunt anything weak. Thin the worst of "
                   "them, and the druid can start the healing. Signed by Druid Arathel Greenvale, Talonbranch Glade."),
             objectives=[K("Warpwood Treant", 4, NF, "Warpwood Treants in Irontree Woods"),
                         K("Fel-Rotted Bear", 3, NF, "Fel-Rotted Bears in Irontree Woods"),
                         K("Jadefire Stag", 3, NF, "Jadefire Stags gone mad"),
                         K("Plaguefang Wolf", 3, NF, "Plaguefang Wolves hunting the woods")],
             accept=("Irontree's in the north-east. The treants are slow, but they hit like falling trees, because "
                     "that's what they are."),
             done=("I walked the woods this evening and heard birds for the first time in a month. Thank you for "
                   "that. Marks in the box, from Arathel.")),
        dict(id="cb_nf_council_letters", title="Shadow Council Letters",
             desc=("Pinned by the Glade's captain, who wants to know who's giving the orders: the Shadow Council's "
                   "acolytes and warlocks at Jaedenar carry letters, and the hound handlers carry the replies. "
                   "Talonbranch wants them all. Somebody in Jaedenar is answering to somebody else, and the captain "
                   "wants to know who. Bring the letters to any board. Signed by Captain Elanya Swiftbrook, Talonbranch "
                   "Glade."),
             objectives=[F("cb_nf_letters", 6, "Letters from Shadow Council Acolytes, Warlocks and Hound Handlers")],
             items={"cb_nf_letters": ("Shadow Council Letter", "A folded letter in a cramped hand, written in a "
                                      "cipher that changes every few lines.",
                                      ["Shadow Council Acolyte", "Shadow Council Warlock", "Jaedenar Hound Handler"])},
             accept=("They're all in Jaedenar, in the south-west. Stay out of the cave, because that's another job."),
             done=("Six letters, and the druid's already broken the first cipher. We'll know more by morning. Marks "
                   "in the box.")),
        dict(id="cb_nf_supply_run", title="Supplies to the Gate",
             desc=("Pinned by the Glade's supply keeper: the Timbermaw at the gate are short of everything, and the "
                   "Glade has supplies to spare. Somebody should carry a pack to Talonbranch's own store first, then to "
                   "the Timbermaw Gate and to the scouts at Felbrand Crater's edge. The packs are heavy. The thanks "
                   "will be heavier. Signed for the Glade's stores."),
             objectives=[X(NF, "Talonbranch Glade", "Pick up the supplies at Talonbranch Glade"),
                         X(NF, "Timbermaw Gate", "Carry supplies to the Timbermaw Gate"),
                         X(NF, "Felbrand Crater", "Carry supplies to the scouts at Felbrand Crater")],
             accept=("Pick them up at the Glade, drop them at the gate and the crater. Don't stop for anything."),
             done=("The Timbermaw sent back a basket of honey, which is their way of saying thank you. Marks in the "
                   "box.")),
    ],
    [
        dict(id="cb_nf_ironbark", title="Wanted: Ironbark the Blighted", group=True,
             desc=("A notice from the Glade's druid, written in green ink, which the druid says is important: Ironbark "
                   "was the oldest treant in Irontree Woods, and the blight has turned him. He's killing the woods he "
                   "used to guard. The druid wants him put to rest, because he can't be saved. Go as a group, and go "
                   "gently. Signed by Druid Arathel Greenvale, Talonbranch Glade."),
             objectives=[BOSS("Ironbark the Blighted", NF, "Put Ironbark the Blighted to rest in Irontree Woods")],
             accept=("He walks the heart of Irontree Woods. When his roots go into the ground, get off them, because "
                     "they'll hold you fast."),
             done=("He's at rest, and the druid planted a seed where he fell. That's how it's done. The big pouch is "
                   "yours, from Arathel.")),
        dict(id="cb_nf_falls", title="Bloodvenom Falls",
             desc=("Pinned by the Glade's medic, who's treated too many people coming back from the falls: Bloodvenom "
                   "Falls is poisoning everything downstream. The oozes crawl out of the water, the fel-rotted bears "
                   "drink from it and turn mean, the plaguefang wolves hunt the bank and the warpwood treants have "
                   "rooted along it. Clear the bank so the druid can work on the water. Signed for the Glade's "
                   "infirmary."),
             objectives=[K("Seepage Ooze", 4, NF, "Seepage Oozes out of the falls"),
                         K("Fel-Rotted Bear", 3, NF, "Fel-Rotted Bears at Bloodvenom Falls"),
                         K("Plaguefang Wolf", 3, NF, "Plaguefang Wolves on the bank"),
                         K("Warpwood Treant", 3, NF, "Warpwood Treants rooted along the water")],
             accept=("The falls are in the south. Wash your hands after, and wash them twice."),
             done=("The druid's down at the water now, working. I've no new patients from the falls today. Marks "
                   "in the box.")),
        dict(id="cb_nf_jaedenar", title="The Grounds of Jaedenar",
             desc=("Pinned by the Glade's captain again: the Shadow Council holds the grounds outside Jaedenar, and "
                   "they're arming. Acolytes train in the yard, warlocks summon in the ruins, the hound handlers walk "
                   "their beasts round the edges and the jadefire felsworn guard the lot. Thin them before they're "
                   "ready to march. Signed by Captain Elanya Swiftbrook, Talonbranch Glade."),
             objectives=[K("Shadow Council Acolyte", 4, NF, "Shadow Council Acolytes in the yard"),
                         K("Shadow Council Warlock", 3, NF, "Shadow Council Warlocks in the ruins"),
                         K("Jaedenar Hound Handler", 3, NF, "Jaedenar Hound Handlers round the edges"),
                         K("Jadefire Felsworn", 3, NF, "Jadefire Felsworn guarding Jaedenar")],
             accept=("Jaedenar's in the south-west. Stay on the grounds and out of the cave, because that's a "
                     "different fight."),
             done=("They've pulled back inside, which means they're not ready, and now they know we know. Marks in "
                   "the box, from Elanya.")),
        dict(id="cb_nf_satyr_horns", title="Satyr Horns",
             desc=("Pinned by the Timbermaw gatewarden: satyr horns carry the fel the way a cup carries water, and the "
                   "Hold's shamans burn them to cleanse the ground they're buried in. The jadefire rogues and the "
                   "hellcallers carry the biggest horns. Bring a good few to any board. The Hold will thank you for "
                   "them. Signed by Gatewarden Thornclaw, Timbermaw Gate."),
             objectives=[F("cb_nf_horn", 6, "Horns from Jadefire Rogues and Jadefire Hellcallers")],
             items={"cb_nf_horn": ("Jadefire Horn", "A curled black horn, warm to the touch, with green light "
                                   "deep in the grain.",
                                   ["Jadefire Rogue", "Jadefire Hellcaller"])},
             accept=("They're in Jadefire Glen, in the west. Wrap the horns in cloth, because they don't like being "
                     "held."),
             done=("Six horns, and the shamans burned them at dawn. The ground by the gate's already cleaner. Marks "
                   "in the box, from Thornclaw.")),
        dict(id="cb_nf_fel_reach", title="How Far the Fel Reaches",
             desc=("Pinned by the Glade's druid: the druid wants to know how far the fel's reached this week, and that "
                   "means walking to the places it's worst. Go to Felbrand Crater, to Jadefire Glen and to Jaedenar's "
                   "grounds, and see how green the ground is at each. The druid will know what the colour means. "
                   "Bring it back quickly. Signed by Druid Arathel Greenvale, Talonbranch Glade."),
             objectives=[X(NF, "Felbrand Crater", "See how far the fel reaches at Felbrand Crater"),
                         X(NF, "Jadefire Glen", "See how far the fel reaches in Jadefire Glen"),
                         X(NF, "Jaedenar", "See how far the fel reaches at Jaedenar")],
             accept=("Look at the grass, not the trees. The grass shows it first."),
             done=("Greener at the crater, a little better in the glen. So it's moving east, which is useful to know. "
                   "Marks in the box, from Arathel.")),
    ],
])

# =====================================================================================================================
# WESTERN PLAGUELANDS NORTH (53-56). The posters: the Pale Watch (Watch Captain Lena Fischer, Scout Mateo Brandt,
# Field Medic Noah Kowal, Sister Amalie Crane, Woodwright Jonah Lind, Clerk Wendel Ashby). Nothing on this map's board
# points at Hearthglen or its fields.
# =====================================================================================================================
WN = "Western Plaguelands North"

ZONES["western_plaguelands_north"] = dict(name="Western Plaguelands North", sets=[
    [
        dict(id="cb_wn_harrow", title="Wanted: Foreman Harrow", group=True,
             desc=("A notice from the Pale Watch, pinned with a nail through a Scarlet tabard: Foreman Harrow runs the "
                   "Scarlet lumber camp at Northridge, and the timber goes straight into Scarlet barricades. His "
                   "woodsmen have shot at the Watch's patrols for weeks. The captain wants him stopped. Go as a group, "
                   "because the whole camp fights for him. Signed by Watch Captain Lena Fischer, the Pale Watch."),
             objectives=[BOSS("Foreman Harrow", WN, "Kill Foreman Harrow at Northridge Lumber Camp")],
             accept=("He runs the camp from the sawpit in the middle. Watch for his archers in the treeline."),
             done=("The saws stopped this afternoon, and nobody shot at the patrol on the way home. The big pouch is "
                   "yours, from Lena.")),
        dict(id="cb_wn_northridge", title="The Northridge Camp",
             desc=("Pinned by the Watch's scout, who's spent a week in a ditch watching the camp: the Scarlets at "
                   "Northridge cut timber day and night. Lumberjacks fell the trees, sawyers cut them, woodsman archers "
                   "guard the lot from the treeline, and the rotting worgs prowl the camp's edge for scraps. Hurt the "
                   "camp, and the barricades stop going up. Signed by Scout Mateo Brandt, the Pale Watch."),
             objectives=[K("Scarlet Lumberjack", 4, WN, "Scarlet Lumberjacks at Northridge"),
                         K("Scarlet Sawyer", 3, WN, "Scarlet Sawyers in the sawpits"),
                         K("Scarlet Woodsman Archer", 3, WN, "Scarlet Woodsman Archers in the treeline"),
                         K("Rotting Worg", 3, WN, "Rotting Worgs prowling the camp's edge")],
             accept=("Northridge is in the north of the map. Go for the archers first, because they'll pin you "
                     "otherwise."),
             done=("Half the camp's packing up, and the other half is arguing about it. That's a good day's work. "
                   "Marks in the box, from Mateo.")),
        dict(id="cb_wn_withering", title="Gahrron's Withering",
             desc=("Pinned by the Watch's sister of the Light, in a steady hand: the farm at Gahrron's Withering is the "
                   "cult's now, and the ground's dying all round it. The ghouls tend the fields, the cultists stir the "
                   "sludge and the sludge crawls out of the cauldrons on its own. The plague bats carry it further "
                   "every night. Thin them so the ground can rest. Signed by Sister Amalie Crane, the Pale Watch."),
             objectives=[K("Withering Ghoul", 4, WN, "Withering Ghouls in the fields"),
                         K("Withering Cultist", 3, WN, "Withering Cultists at the cauldrons"),
                         K("Cauldron Sludge", 3, WN, "Cauldron Sludge crawling out of the cauldrons"),
                         K("Plague Bat", 3, WN, "Plague Bats carrying the plague")],
             accept=("The Withering's in the east. Don't step in the sludge, because it doesn't come off."),
             done=("The ground's still dying, but slower. I'll go and bless it tomorrow, now that I can get there. "
                   "Marks in the box, from Amalie.")),
        dict(id="cb_wn_worg_hides", title="Worg Hides for the Woodwright",
             desc=("Pinned by the Watch's woodwright, who also makes the Watch's shields: rotting worg hide stiffens "
                   "like boiled leather when it's dried, and the blighted stags' hides are nearly as tough. The "
                   "woodwright wants enough to face a new row of shields for the wall. Bring some of each. The board "
                   "will pay. Signed by Woodwright Jonah Lind, the Pale Watch."),
             objectives=[F("cb_wn_hide", 8, "Hides from Rotting Worgs and Blighted Stags")],
             items={"cb_wn_hide": ("Plagued Hide", "A grey hide, tough as a boot sole, that needs a week of salting "
                                   "before anyone will touch it.",
                                   ["Rotting Worg", "Blighted Stag"])},
             accept=("They're all over the north. Salt them before you bring them in, if you can."),
             done=("Eight hides, and that's a full row of shields. The wall looks a lot better already. Marks in the "
                   "box, from Jonah.")),
        dict(id="cb_wn_patrol", title="The Watch's Rounds",
             desc=("Pinned by the Watch's clerk, who keeps the rounds book: the rounds go from the Pale Watch Gate to "
                   "Northridge's edge and on to the Thondroril, and they haven't been walked since the medic needed "
                   "the patrol. Somebody should walk them and sign the book. It's dull work, but somebody has to do it. "
                   "Signed by Clerk Wendel Ashby, the Pale Watch."),
             objectives=[X(WN, "Pale Watch Gate", "Start the rounds at the Pale Watch Gate"),
                         X(WN, "Northridge Lumber Camp", "Walk the rounds to Northridge's edge"),
                         X(WN, "The Thondroril", "Walk the rounds to the Thondroril")],
             accept=("Walk them in that order, because that's how the book's laid out, and I won't rewrite it."),
             done=("Signed, dated and in the right order. You've no idea how rare that is. Marks in the box, from "
                   "Wendel.")),
    ],
    [
        dict(id="cb_wn_gahrron", title="Wanted: Gahrron the Withered", group=True,
             desc=("A notice from the Watch's sister of the Light, which she wrote with a candle burning beside it: "
                   "Gahrron farmed the Withering when it was green, and the cult raised him to tend it dead. He walks "
                   "his old fields still, and the plague follows him. The sister wants him put to rest. Go as a group, "
                   "and go with the Light. Signed by Sister Amalie Crane, the Pale Watch."),
             objectives=[BOSS("Gahrron the Withered", WN, "Put Gahrron the Withered to rest at Gahrron's Withering")],
             accept=("He walks his fields at the Withering. When he swings the scythe wide, step back, because it's "
                     "still sharp."),
             done=("He's at rest, and I said the words for him at his own gate. The big pouch is yours, from "
                   "Amalie.")),
        dict(id="cb_wn_thondroril", title="The Thondroril",
             desc=("Pinned by the Watch's angler, who'd like to fish in peace: the river's become a hunting ground. "
                   "Snapjaws lie in the shallows, riverbank ghouls dig along the banks, the plague bats skim the water "
                   "and the skeletal wanderers wade in from the road. Clear the river so the Watch can eat fish again. "
                   "Signed for the Pale Watch's mess."),
             objectives=[K("Thondroril Snapjaw", 4, WN, "Thondroril Snapjaws in the shallows"),
                         K("Riverbank Ghoul", 4, WN, "Riverbank Ghouls along the banks"),
                         K("Plague Bat", 3, WN, "Plague Bats skimming the water"),
                         K("Skeletal Wanderer", 3, WN, "Skeletal Wanderers wading in from the road")],
             accept=("The Thondroril runs along the east of the map. The snapjaws hide under the banks, so look "
                     "before you step."),
             done=("Fish for supper, and nobody got bitten catching it. The mess is delighted. Marks in the box.")),
        dict(id="cb_wn_wilds", title="The Plagued Wilds",
             desc=("Pinned by the Watch's field medic, who's treated too many bites: the wilds between the Watch and "
                   "the river are crawling. Rotting worgs hunt in packs, the blighted stags charge on sight, the "
                   "skeletal wanderers walk every path and the plague bats bite anyone sleeping out. Thin them, and "
                   "the medic's tent might empty. Signed by Field Medic Noah Kowal, the Pale Watch."),
             objectives=[K("Rotting Worg", 4, WN, "Rotting Worgs hunting the wilds"),
                         K("Blighted Stag", 3, WN, "Blighted Stags charging on sight"),
                         K("Skeletal Wanderer", 3, WN, "Skeletal Wanderers on the paths"),
                         K("Plague Bat", 3, WN, "Plague Bats in the wilds")],
             accept=("They're all over the north of the map. Clean any bite you get straight away, and come and see me "
                     "if it goes green."),
             done=("Two patients today, both minor. That's the best day I've had since I got here. Marks in the box, "
                   "from Noah.")),
        dict(id="cb_wn_sludge", title="Samples from the Withering",
             desc=("Pinned by the Watch's field medic again: to treat the plague, the medic needs to know what's in it, "
                   "and the cauldron sludge and the withering cultists carry it at its strongest. Bring samples sealed, "
                   "and keep them away from your skin. The medic will do the rest. Signed by Field Medic Noah Kowal, "
                   "the Pale Watch."),
             objectives=[F("cb_wn_sample", 6, "Plague samples from Cauldron Sludge and Withering Cultists")],
             items={"cb_wn_sample": ("Sealed Plague Sample", "A stoppered vial of grey-green fluid that clouds the "
                                     "glass from the inside.",
                                     ["Cauldron Sludge", "Withering Cultist"])},
             accept=("They're all at Gahrron's Withering. Seal every vial the moment you fill it."),
             done=("Six samples, sealed properly. I'll have something new to try on the next patient. Marks in the "
                   "box.")),
        dict(id="cb_wn_signals", title="The Signal Fires",
             desc=("Pinned by the Watch captain: the Watch keeps signal fires along its edge, so a patrol in trouble "
                   "can call for help. The ones at Northridge's edge, at Gahrron's Withering and by the Thondroril have "
                   "all gone out. Somebody should relight them. A patrol without a fire is a patrol on its own. Signed "
                   "by Watch Captain Lena Fischer, the Pale Watch."),
             objectives=[X(WN, "Northridge Lumber Camp", "Relight the signal fire at Northridge's edge"),
                         X(WN, "Gahrron's Withering", "Relight the signal fire at Gahrron's Withering"),
                         X(WN, "The Thondroril", "Relight the signal fire by the Thondroril")],
             accept=("Light them high and bright. If somebody's put them out on purpose, tell me who."),
             done=("All three burning, and we can see them from the wall. The patrols will sleep better. Marks in "
                   "the box, from Lena.")),
    ],
    [
        dict(id="cb_wn_old_thondroril", title="Wanted: Old Thondroril", group=True,
             desc=("A notice from the Watch's angler, with a drawing of a very large snapjaw that's mostly mouth: Old "
                   "Thondroril has lived in the river longer than the Watch has stood, and the plague's made it mean. "
                   "It's taken two of the Watch's fishing boats this season. Kill it, and the river's safe. Go as a "
                   "group. Signed for the Pale Watch's mess."),
             objectives=[BOSS("Old Thondroril", WN, "Kill Old Thondroril in the Thondroril")],
             accept=("It lies in the deepest pool of the river. When it pulls you under, swim hard, because it won't "
                     "let go on its own."),
             done=("The boats are back on the water, and we'll be eating fish all week. The big pouch is yours.")),
        dict(id="cb_wn_scarlets", title="Scarlets in the Woods",
             desc=("Pinned by the Watch's scout: the Scarlets have spread out from Northridge into the woods. Lumberjacks "
                   "cut new camps, sawyers follow them, woodsman archers watch the paths and the rotting worgs follow "
                   "all of them for the scraps. Push them back to the camp. Signed by Scout Mateo Brandt, the Pale "
                   "Watch."),
             objectives=[K("Scarlet Woodsman Archer", 4, WN, "Scarlet Woodsman Archers watching the paths"),
                         K("Scarlet Lumberjack", 3, WN, "Scarlet Lumberjacks cutting new camps"),
                         K("Scarlet Sawyer", 3, WN, "Scarlet Sawyers following them"),
                         K("Rotting Worg", 3, WN, "Rotting Worgs following for scraps")],
             accept=("They're in the woods round Northridge. The archers are in the trees, so look up."),
             done=("They've pulled back to the camp, and the woods are ours again. The marks are in the box, from "
                   "Mateo.")),
        dict(id="cb_wn_river_rot", title="The River Rot",
             desc=("Pinned by the Watch's sister of the Light: the rot along the Thondroril has spread to the fields "
                   "nearby. Riverbank ghouls crawl up out of the mud, withering ghouls come over from the farm, the "
                   "cauldron sludge seeps down to the water and the snapjaws feed on all of it. Clear it, and the sister "
                   "can bless the water. Signed by Sister Amalie Crane, the Pale Watch."),
             objectives=[K("Riverbank Ghoul", 4, WN, "Riverbank Ghouls in the mud"),
                         K("Withering Ghoul", 3, WN, "Withering Ghouls come over from the farm"),
                         K("Cauldron Sludge", 3, WN, "Cauldron Sludge seeping toward the water"),
                         K("Thondroril Snapjaw", 3, WN, "Thondroril Snapjaws feeding on the rot")],
             accept=("Start at the Withering and follow the rot down to the river. Wash your hands when you're done."),
             done=("I blessed the water this evening, and it's clearer already. Thank you. Marks in the box, from "
                   "Amalie.")),
        dict(id="cb_wn_timber", title="Scarlet Timber",
             desc=("Pinned by the Watch's woodwright, who's short of good wood: the Scarlet lumberjacks and sawyers at "
                   "Northridge carry cut planks, seasoned and ready. The woodwright would very much like them for the "
                   "Watch's wall instead of the Scarlets'. Bring as many as you can carry. Any board will take them. "
                   "Signed by Woodwright Jonah Lind, the Pale Watch."),
             objectives=[F("cb_wn_plank", 8, "Seasoned planks from Scarlet Lumberjacks and Scarlet Sawyers")],
             items={"cb_wn_plank": ("Seasoned Plank", "A straight plank of good oak, dried properly and stamped "
                                    "with a Scarlet mark that's easy to plane off.",
                                    ["Scarlet Lumberjack", "Scarlet Sawyer"])},
             accept=("They're at Northridge. Take the planks, leave the axes, because the axes are rubbish."),
             done=("Eight good planks, and the wall's got a new walkway. The Scarlets paid for it, which I enjoy. "
                   "Marks in the box, from Jonah.")),
        dict(id="cb_wn_counting", title="Counting the North",
             desc=("Pinned by the Watch's clerk, who needs numbers: the captain wants to know how the north looks this "
                   "week, and the clerk wants it written down properly. Go to the Thondroril, to Gahrron's Withering "
                   "and to the Pale Watch Gate, and count what you see. The clerk will write it up. The captain will "
                   "read it, eventually. Signed by Clerk Wendel Ashby, the Pale Watch."),
             objectives=[X(WN, "The Thondroril", "Count what's moving at the Thondroril"),
                         X(WN, "Gahrron's Withering", "Count what's moving at Gahrron's Withering"),
                         X(WN, "Pale Watch Gate", "Count what's moving at the Pale Watch Gate")],
             accept=("Count properly, and don't round up. The captain hates it when the numbers are round."),
             done=("Numbers that aren't round, written down in the right columns. You'd make a good clerk. Marks in "
                   "the box, from Wendel.")),
    ],
])
