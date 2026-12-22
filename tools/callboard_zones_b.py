"""
Callboard dailies, batch B: South Felwood and the Anchorfields (tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other".
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

# =====================================================================================================================
# SOUTH FELWOOD (51-53). The posters: Morlos'Aren's sentinels (Sentinel Ilthara Swiftleaf, Sentinel Aeris Moonvale), the
# druids of the Emerald Sanctuary (unnamed: they sign as the Sanctuary) and the Timbermaw who forage down from the Hold.
# =====================================================================================================================
SF = "South Felwood"

ZONES["south_felwood"] = dict(name="South Felwood", sets=[
    [
        dict(id="cb_sf_haskzar", title="Wanted: Hask'zar the Scarred", group=True,
             desc=("A notice in elvish and in Orcish both, so nobody can claim they didn't read it: Hask'zar the Scarred "
                   "commands the demons on the Fel Line, and he's pushed the line a mile south since the spring. Every "
                   "grove he takes goes black within the week. Morlos'Aren wants him dead before he reaches Iris Lake. "
                   "Go as a group, because his felguards don't break. Signed by Sentinel Ilthara Swiftleaf, "
                   "Morlos'Aren."),
             objectives=[BOSS("Hask'zar the Scarred", SF, "Kill Hask'zar the Scarred on the Fel Line")],
             accept=("He walks the middle of the Fel Line with his sentries round him. Kill the felhounds first, "
                     "because they eat your spells."),
             done=("The line stopped moving the hour he fell, and one of the black groves has a green shoot in it. "
                   "The big pouch is yours, from Ilthara.")),
        dict(id="cb_sf_fel_line", title="Hold the Fel Line",
             desc=("Pinned by the sentinels of Morlos'Aren, with an arrow through the paper for emphasis: the Fel Line "
                   "has to hold, and it's only holding because people keep thinning what comes across it. Blighted "
                   "wolves run ahead of the demons, the imps set the trees alight, and the felhounds and sentries come "
                   "behind them. Cut down a few of each and the line holds another day. Signed by Sentinel Aeris "
                   "Moonvale, Morlos'Aren."),
             objectives=[K("Blighted Wolf", 4, SF, "Blighted Wolves running ahead of the demons"),
                         K("Felwood Imp", 4, SF, "Felwood Imps setting the trees alight"),
                         K("Border Felhound", 3, SF, "Border Felhounds on the Fel Line"),
                         K("Felguard Sentry", 3, SF, "Felguard Sentries on the Fel Line")],
             accept=("The Fel Line's at the north edge of South Felwood. Where the trees turn black, you're there."),
             done=("It held, and it'll hold tomorrow because of you. That's what the line is, one day at a time. The "
                   "marks are in the box, from Aeris.")),
        dict(id="cb_sf_glade", title="The Restless Glade",
             desc=("A notice written on a leaf the size of a shield, pinned by a druid of the Emerald Sanctuary: the "
                   "Hollowbark Glade has gone restless, and the Sanctuary can't calm it alone. The treants walk where "
                   "they shouldn't, the wisps drift into the trees and set them shaking, and the thornpaw sabers have "
                   "grown bold with the woods in uproar. The stags have taken fright and trample anyone in the way. "
                   "Thin them gently and the glade will settle. Signed by the Emerald Sanctuary."),
             objectives=[K("Hollowbark Treant", 4, SF, "Hollowbark Treants in Hollowbark Glade"),
                         K("Restless Wisp", 4, SF, "Restless Wisps drifting through the glade"),
                         K("Thornpaw Saber", 3, SF, "Thornpaw Sabers prowling the glade"),
                         K("Silverhorn Stag", 3, SF, "Silverhorn Stags trampling through South Felwood")],
             accept=("The glade's in the west of South Felwood. Strike cleanly, and don't burn anything there, "
                     "whatever you do."),
             done=("The glade's quiet tonight, and the druids say it's sleeping again. They want you to know they're "
                   "grateful, even if they won't say it. Marks in the box.")),
        dict(id="cb_sf_lake_hides", title="Hides from Iris Lake",
             desc=("Pinned by a Timbermaw forager who's come down from the Hold for the season: the snapjaws and "
                   "crocolisks round Iris Lake have hides that don't rot in the wet, and the Hold needs new roof "
                   "skins before the snow. The crocolisks' are thickest, and the snapjaws' shells make good bowls. "
                   "Bring some of both. The Hold pays through the board. Signed by a forager of Timbermaw Hold."),
             objectives=[F("cb_sf_lake_hide", 8, "Hides from Iris Snapjaws and Lakeshore Crocolisks")],
             items={"cb_sf_lake_hide": ("Lakeshore Hide", "A heavy green hide, cold and slick on one side, that "
                                        "sheds water like a duck's back.",
                                        ["Iris Snapjaw", "Lakeshore Crocolisk"])},
             accept=("Iris Lake's east of Morlos'Aren. The crocolisks lie still in the reeds until you're right on "
                     "top of them."),
             done=("Eight good hides, and the elders are already arguing about whose roof goes first. Your marks are "
                   "in the box.")),
        dict(id="cb_sf_patrol", title="The Sentinels' Patrol",
             desc=("Pinned by the sentinels, who are three short this season: Morlos'Aren's patrol runs from Iris Lake "
                   "up through Shatter Scar Vale to the Ruins of Constellas, and nobody's walked it in four days. "
                   "Somebody should walk it and see what's changed. They don't need a fight, they need eyes. The post "
                   "will pay in marks for it. Signed by Sentinel Ilthara Swiftleaf, Morlos'Aren."),
             objectives=[X(SF, "Iris Lake", "Walk the patrol past Iris Lake"),
                         X(SF, "Shatter Scar Vale", "Walk the patrol through Shatter Scar Vale"),
                         X(SF, "Ruins of Constellas", "Walk the patrol to the Ruins of Constellas")],
             accept=("Walk it the way we do, lake to vale to ruins. If anything's burning, come back faster."),
             done=("Nothing burning, two dead trees that weren't dead last week. That's what I needed to hear. Marks "
                   "in the box, from Ilthara.")),
    ],
    [
        dict(id="cb_sf_saberfang", title="Wanted: Saberfang the Elder", group=True,
             desc=("A notice from the sentinels, with a paw print in dried blood at the bottom: Saberfang the Elder "
                   "has made the Ruins of Constellas his own, and he's killed two of Morlos'Aren's sentinels this "
                   "month. He's old and clever and he doesn't come out for one hunter alone. The post wants him gone. "
                   "Bring friends who can keep up. Signed by Sentinel Aeris Moonvale, Morlos'Aren."),
             objectives=[BOSS("Saberfang the Elder", SF, "Kill Saberfang the Elder in the Ruins of Constellas")],
             accept=("He sleeps on the highest broken wall in the ruins. He'll vanish and come at the weakest of you, "
                     "so stand together."),
             done=("We buried our two properly today, now that the ruins are safe to walk. Thank you for that. The "
                   "big pouch is yours, from Aeris.")),
        dict(id="cb_sf_ruins", title="The Ruins of Constellas",
             desc=("Pinned by an archivist who's come all the way from Moonglade to study the ruins and can't get in: "
                   "the prowlers lie on every wall, the moonlit wisps drift between the stones, and the treants have "
                   "grown ivy over the doorways and won't let anyone through. The nightsabers come down from the "
                   "forest to hunt the lot of them. Clear the ruins so the archivist can work. Signed for the archive "
                   "at Moonglade."),
             objectives=[K("Ruin Prowler", 4, SF, "Ruin Prowlers on the walls of Constellas"),
                         K("Moonlit Wisp", 3, SF, "Moonlit Wisps between the stones"),
                         K("Ivybound Treant", 3, SF, "Ivybound Treants in the doorways"),
                         K("Greywood Nightsaber", 3, SF, "Greywood Nightsabers hunting in the forest")],
             accept=("The ruins are in the west of South Felwood, above the glade. The prowlers like the high walls, "
                     "so look up."),
             done=("The archivist's inside at last, and hasn't come out since. That's the happiest anyone's seen her. "
                   "Marks in the box.")),
        dict(id="cb_sf_vale", title="Trouble in Shatter Scar Vale",
             desc=("Pinned by a Timbermaw forager, in careful Common: the Vale's beasts have gone strange since the Fel "
                   "Line moved. The boars charge on sight, the old grizzlies won't give way on the path, the "
                   "timberline wolves run in big packs and the stags fight anything that moves. The Hold's foragers "
                   "can't get through to the berries. Clear a path for them. Signed by a forager of Timbermaw Hold."),
             objectives=[K("Moss-Tusk Boar", 4, SF, "Moss-Tusk Boars in Shatter Scar Vale"),
                         K("Old-Growth Grizzly", 3, SF, "Old-Growth Grizzlies on the Vale's paths"),
                         K("Timberline Wolf", 4, SF, "Timberline Wolves running in packs"),
                         K("Silverhorn Stag", 3, SF, "Silverhorn Stags in Shatter Scar Vale")],
             accept=("The Vale's in the middle of South Felwood, up the slope from the lake. The grizzlies are slow to "
                     "anger, so leave them till last."),
             done=("The foragers came home with baskets full and nobody bitten. The Hold will eat well this week. "
                   "Marks are in the box.")),
        dict(id="cb_sf_wisp_light", title="Wisp-Light for the Sanctuary",
             desc=("Pinned by a druid of the Emerald Sanctuary: when a restless wisp is put to rest, it leaves a little "
                   "light behind, and so does a moonlit wisp from the ruins. The Sanctuary gathers the light to heal "
                   "the groves the fel has touched. It takes a lot of light to heal one tree. Bring what you can, and "
                   "bring it gently. Signed by the Emerald Sanctuary."),
             objectives=[F("cb_sf_wisp_light", 6, "Wisp-light from Restless Wisps and Moonlit Wisps")],
             items={"cb_sf_wisp_light": ("Mote of Wisp-Light", "A soft pale light that sits in the palm like a "
                                         "warm pebble and doesn't cast a shadow.",
                                         ["Restless Wisp", "Moonlit Wisp"])},
             accept=("The restless ones are in Hollowbark Glade, the moonlit ones in the ruins. Hold the light "
                     "cupped, or it drifts off home."),
             done=("Six motes, and one grove on the Fel Line has a green leaf on it this morning. The druids are "
                   "smiling, which is rare. Marks in the box.")),
        dict(id="cb_sf_line_markers", title="Marking the Line",
             desc=("Pinned by the sentinels, with a pot of white paint tied to the board: Morlos'Aren marks how far "
                   "south the fel has come with white stones, and the stones need painting again. Somebody should "
                   "paint the marker on the Fel Line, the one at Hollowbark Glade and the one by Iris Lake. If the fel's "
                   "past any of them, that's very bad news. Bring it back quickly either way. Signed by Sentinel Aeris "
                   "Moonvale, Morlos'Aren."),
             objectives=[X(SF, "The Fel Line", "Paint the marker on the Fel Line"),
                         X(SF, "Hollowbark Glade", "Paint the marker at Hollowbark Glade"),
                         X(SF, "Iris Lake", "Paint the marker by Iris Lake")],
             accept=("Paint them where the fel can't reach yet. If it's already past the stone, put a cross on it."),
             done=("No crosses this time, which is the first time in a month. The line's holding. The marks are in "
                   "the box, from Aeris.")),
    ],
    [
        dict(id="cb_sf_mossjaw", title="Wanted: Ursa Mossjaw", group=True,
             desc=("A notice from the Timbermaw, with a lot of claw marks drawn round it for effect: Ursa Mossjaw is "
                   "the oldest bear in Shatter Scar Vale, and the fel's driven her mad. She's broken three Timbermaw "
                   "camps and the Hold's elders want her put down, kindly and quickly. She's huge, and she doesn't "
                   "stop. Go as a group, or don't go. Signed by a forager of Timbermaw Hold."),
             objectives=[BOSS("Ursa Mossjaw", SF, "Kill Ursa Mossjaw in Shatter Scar Vale")],
             accept=("She's in the deepest part of the Vale. When she rears up, scatter, because she lands hard."),
             done=("The elders sang for her tonight, as they would for any old one of the forest. The big pouch is "
                   "yours, and so is their thanks.")),
        dict(id="cb_sf_lake", title="The Lake's Gone Wild",
             desc=("Pinned by the sentinels again: Iris Lake is where Morlos'Aren draws its water, and right now it's "
                   "not safe to go near it. The snapjaws sit on every rock, the crocolisks lie in the reeds, the stags "
                   "crowd down to drink and the old grizzlies come for the fish. Clear the shore so the water carriers "
                   "can get through. Signed by Sentinel Ilthara Swiftleaf, Morlos'Aren."),
             objectives=[K("Iris Snapjaw", 4, SF, "Iris Snapjaws on the rocks of Iris Lake"),
                         K("Lakeshore Crocolisk", 4, SF, "Lakeshore Crocolisks in the reeds"),
                         K("Silverhorn Stag", 3, SF, "Silverhorn Stags crowding the shore"),
                         K("Old-Growth Grizzly", 3, SF, "Old-Growth Grizzlies fishing the lake")],
             accept=("The lake's east of the post. The crocolisks are quicker than they look, so give the reeds a "
                     "wide berth."),
             done=("The carriers filled every skin and came back dry, which is the right way round. Marks in the "
                   "box, from Ilthara.")),
        dict(id="cb_sf_forest_edge", title="The Forest's Edge",
             desc=("A notice from the Emerald Sanctuary, written very small to fit everything in: the edge of the "
                   "forest between the glade and the ruins has filled with hunters that don't belong there. The "
                   "nightsabers and the timberline wolves fight over the same deer, the thornpaws pick off the "
                   "losers and the ruin prowlers have come down off their walls to join in. Thin them so the deer can "
                   "come back. Signed by the Emerald Sanctuary."),
             objectives=[K("Greywood Nightsaber", 4, SF, "Greywood Nightsabers at the forest's edge"),
                         K("Timberline Wolf", 3, SF, "Timberline Wolves at the forest's edge"),
                         K("Thornpaw Saber", 3, SF, "Thornpaw Sabers in Hollowbark Glade"),
                         K("Ruin Prowler", 3, SF, "Ruin Prowlers down off the walls")],
             accept=("They're all between the glade and the ruins in the west. The nightsabers hunt in pairs, so "
                     "when you see one, look for the other."),
             done=("The deer came back to the meadow this morning, a whole herd of them. The druids are very pleased. "
                   "Marks in the box.")),
        dict(id="cb_sf_fel_ichor", title="Fel Ichor for the Sanctuary",
             desc=("Pinned by a druid of the Emerald Sanctuary, who isn't happy about asking: to undo the fel, the "
                   "Sanctuary has to study it, and that means fel ichor. The felhounds and the imps on the Fel Line "
                   "both carry it, and the blighted wolves carry it too, thinner. Bring it sealed, and don't let it "
                   "touch your skin. Any board will take it. Signed by the Emerald Sanctuary."),
             objectives=[F("cb_sf_ichor", 6, "Fel ichor from Border Felhounds, Felwood Imps and Blighted Wolves")],
             items={"cb_sf_ichor": ("Sealed Fel Ichor", "A stoppered vial of green ichor that slowly climbs the "
                                    "glass when nobody's watching it.",
                                    ["Border Felhound", "Felwood Imp", "Blighted Wolf"])},
             accept=("They're all on the Fel Line. Seal every vial before you put it away, and keep them away from "
                     "food."),
             done=("Six vials, sealed properly, which is more than the last person managed. The druids have work to "
                   "do now. Marks in the box.")),
        dict(id="cb_sf_old_groves", title="The Old Groves",
             desc=("Pinned by the Timbermaw, who keep count of the old groves the way others keep count of their "
                   "children: three of the oldest groves stand at Hollowbark Glade, in Shatter Scar Vale and at the "
                   "Ruins of Constellas. The Hold wants to know whether they're still green. Somebody should visit each "
                   "and come back with word. The elders worry about them every night. Signed by a forager of Timbermaw "
                   "Hold."),
             objectives=[X(SF, "Hollowbark Glade", "Visit the old grove at Hollowbark Glade"),
                         X(SF, "Shatter Scar Vale", "Visit the old grove in Shatter Scar Vale"),
                         X(SF, "Ruins of Constellas", "Visit the old grove at the Ruins of Constellas")],
             accept=("Go to each grove and look at the oldest tree. The elders want to know about the leaves, so look "
                     "closely."),
             done=("All three still green, though the one at the ruins is thinning. The elders will sleep tonight. "
                   "Marks in the box.")),
    ],
])

# =====================================================================================================================
# THE ANCHORFIELDS (51-54). The posters: Keelstone's Anchor-Wardens (Warden-Prime Aldric Sorne, Chainwright Hollis
# Venn, Engineer Pell Oravane, Scout Varen Ashby, Old Warden Ebbe Tharn), House Vaelith's steward Olin Varrow, the
# armwarden Teska Rell, the engine-tender Halvard Cree and the Earthborn of Tiltside.
# =====================================================================================================================
AF = "The Anchorfields"

ZONES["anchorfields"] = dict(name="The Anchorfields", sets=[
    [
        dict(id="cb_af_corvan_sael", title="Wanted: Anchor-Marshal Corvan Sael", group=True,
             desc=("A notice from the Warden-Prime, sealed with the wardens' chain-and-anchor: Anchor-Marshal Corvan "
                   "Sael holds the Seized Anchor for the Ascendancy, and his engineers are pulling it off true. If it "
                   "slips, the shelf slips with it. Keelstone wants him off the anchor by whatever means it takes. "
                   "His wardens fight in pairs, so go as a group. Signed by Warden-Prime Aldric Sorne, Keelstone."),
             objectives=[BOSS("Anchor-Marshal Corvan Sael", AF, "Kill Anchor-Marshal Corvan Sael at the Seized Anchor")],
             accept=("He keeps to the foot of the Seized Anchor. His crystal-weavers shield him, so break the weavers "
                     "first."),
             done=("The engineers fled the moment he fell, and the anchor's settling back already. The wardens will "
                   "sleep in shifts tonight, not all awake. The big pouch is yours.")),
        dict(id="cb_af_seized", title="The Seized Anchor",
             desc=("Pinned by the wardens' scout, who's spent a week lying flat on a ridge watching the camp: the "
                   "Ascendancy has more people at the Seized Anchor than the wardens have in all of Keelstone. Wardens "
                   "walk the chain-field, crystal-weavers sing the anchor off true, bomber constructs fly over the camp "
                   "and the engineers do whatever engineers do. Hurt them where it counts. Signed by Scout Varen Ashby, "
                   "Keelstone."),
             objectives=[K("Ascendancy Warden", 4, AF, "Ascendancy Wardens at the Seized Anchor"),
                         K("Ascendancy Crystal-Weaver", 3, AF, "Ascendancy Crystal-Weavers singing at the anchor"),
                         K("Ascendancy Bomber Construct", 3, AF, "Ascendancy Bomber Constructs over the camp"),
                         K("Ascendancy Engineer", 3, AF, "Ascendancy Engineers at the Seized Anchor")],
             accept=("The Seized Anchor's on the east shard. The bombers drop where you stand, so don't stand still "
                     "under them."),
             done=("They've pulled two crews back into the camp to guard it, which means two fewer pulling the anchor. "
                   "Marks are in the box, from Varen.")),
        dict(id="cb_af_gearwork", title="The Gearwork Runs Wrong",
             desc=("Pinned by the engine-tender, who has oil to his elbows: the Gearwork's engines have been running "
                   "wrong for a month, and they're throwing off things that shouldn't exist. Constructs overload and "
                   "walk off their posts, scrap-walkers pull themselves together out of the spares and overflow "
                   "elementals spill out of the vents. The puffballs drift in from the shelf and catch fire on the "
                   "engines. Clear the floor so he can get at the valves. Signed by Engine-Tender Halvard Cree."),
             objectives=[K("Overloaded Construct", 4, AF, "Overloaded Constructs in the Gearwork"),
                         K("Scrap-Walker", 4, AF, "Scrap-Walkers in the Gearwork"),
                         K("Overflow Elemental", 3, AF, "Overflow Elementals spilling from the vents"),
                         K("Lantern Puffball", 3, AF, "Lantern Puffballs drifting over the shelf")],
             accept=("The Gearwork's on the south shard, where the noise is. Stay off the walkways when the engines "
                     "turn over."),
             done=("I got three valves shut before the next lot came out of the vents. That's three more than "
                   "yesterday. The marks are in the box, from Halvard.")),
        dict(id="cb_af_anchorlight", title="Anchorlight for the Chains",
             desc=("Pinned by the chainwright, who's run out of anchorlight and can't splice a link without it: the "
                   "anchorlight wisps on the First Anchor carry the stuff in their cores, and the chain-wind "
                   "elementals carry it in the gusts. It's what holds a link together when it's forged. A pouch of it "
                   "would let him mend the worst of the chain. Bring it to any board. Signed by Chainwright Hollis "
                   "Venn, Keelstone."),
             objectives=[F("cb_af_anchorlight", 8, "Anchorlight from Anchorlight Wisps and Chain-Wind Elementals")],
             items={"cb_af_anchorlight": ("Anchorlight Mote", "A bright gold mote that pulls gently toward the "
                                          "nearest chain, wherever you put it down.",
                                          ["Anchorlight Wisp", "Chain-Wind Elemental"])},
             accept=("They're all round the First Anchor, by Keelstone. Keep the motes away from your belt buckle, "
                     "because they'll stick to it."),
             done=("Eight motes, and the worst link on the First is whole again. It'll hold another hundred years, "
                   "if the rest of it does. Marks in the box, from Hollis.")),
        dict(id="cb_af_three_anchors", title="Walk the Three Anchors",
             desc=("Pinned by the old warden, who's walked the anchors every week for sixty years and can't do it any "
                   "more: the wardens' oldest duty is to stand at each anchor and listen to it. The First, the Seized "
                   "and the Slipping, in that order. An anchor that sounds wrong is an anchor that's going. Go and "
                   "listen, then come back to Keelstone and say what you heard. Signed by Old Warden Ebbe Tharn, Keelstone."),
             objectives=[X(AF, "The First Anchor", "Listen at the First Anchor"),
                         X(AF, "The Seized Anchor", "Listen at the Seized Anchor"),
                         X(AF, "The Slipping Anchor", "Listen at the Slipping Anchor")],
             accept=("Put your hand on the chain and keep it there. You'll hear it in your bones before your ears."),
             done=("The First hums, the Seized groans and the Slipping's quiet, which is the worst of the three. "
                   "Thank you for going. Marks in the box, from Ebbe.")),
    ],
    [
        dict(id="cb_af_engine_seven", title="Wanted: Engine Seven", group=True,
             desc=("A notice from the engine-tender, in big angry letters: Engine Seven walked off its mounting last "
                   "week and it's been wrecking the Gearwork ever since. It's the size of a house and it thinks it's "
                   "still working. Every engine it smashes tilts the south shard a little more. Shut it down, and take "
                   "plenty of friends to do it. Signed by Engine-Tender Halvard Cree."),
             objectives=[BOSS("Engine Seven", AF, "Shut down Engine Seven in the Gearwork")],
             accept=("It's in the middle of the Gearwork, where the floor's buckled. When it vents, stand back, "
                     "because that steam isn't steam."),
             done=("It's quiet, and I've bolted it to the floor in case it gets ideas. The shard's stopped tilting. "
                   "The big pouch is yours, from Halvard.")),
        dict(id="cb_af_slipping", title="What Comes Up from the Cracks",
             desc=("Pinned by the warden at the Slipping Anchor, who hasn't left the post in three days: things are "
                   "coming up out of the cracks round the Slipping Anchor. Slipstone elementals drift where the "
                   "ground's shifting, keelcrack crawlers climb out of the gaps and void-touched wisps float up from "
                   "underneath. The hawks circle the lot of them, waiting. Clear the anchor so the wardens can work on "
                   "it. Signed by Warden Siran Holt, the Slipping Anchor."),
             objectives=[K("Slipstone Elemental", 4, AF, "Slipstone Elementals at the Slipping Anchor"),
                         K("Keelcrack Crawler", 4, AF, "Keelcrack Crawlers out of the cracks"),
                         K("Void-Touched Wisp", 3, AF, "Void-Touched Wisps at the Slipping Anchor"),
                         K("Carrion Gale Hawk", 3, AF, "Carrion Gale Hawks over the Dropfield")],
             accept=("The Slipping Anchor's at the south-east edge of the shelf. Don't step on the cracks, because "
                     "some of them aren't cracks."),
             done=("The crawlers have stopped coming for now, and the wardens got a full day's work done. Marks are in "
                   "the box, from Siran.")),
        dict(id="cb_af_estates", title="The Estate's Gardens",
             desc=("Pinned by House Vaelith's steward, on paper that cost more than the garden: the estate's old garden machines "
                   "have stopped tending and started guarding, and nobody can get in. The sentinels stand at every "
                   "gate, the repair-drones prune anything that moves and the orchard fowl have gone feral in the "
                   "trees. The hares have dug up the whole south lawn. Clear the gardens so the house can be lived in "
                   "again. Signed by Steward Olin Varrow, House Vaelith."),
             objectives=[K("Estate Sentinel", 4, AF, "Estate Sentinels at the estate's gates"),
                         K("Garden Repair-Drone", 4, AF, "Garden Repair-Drones in the Estates"),
                         K("Orchard Fowl", 3, AF, "feral Orchard Fowl in the estate's trees"),
                         K("Shelfrunner Hare", 3, AF, "Shelfrunner Hares digging up the lawns")],
             accept=("The Estates are on the west shard. The drones prune at head height, so duck."),
             done=("The heir walked the gardens this morning for the first time in a year, and there were tears. "
                   "Thank you for that. Marks in the box, from Olin.")),
        dict(id="cb_af_wreck_salvage", title="Salvage from the Dropfield",
             desc=("Pinned by the wardens' engineer, who'd much rather have new parts than old ones but takes what "
                   "comes: the wreck-rubble elementals in the Dropfield are made of the old Fourth Anchor's "
                   "machinery, and the dropfield stalkers nest in it. Good brass, old crystal, gears nobody can make "
                   "any more. Bring back the best pieces. Signed by Engineer Pell Oravane, Keelstone."),
             objectives=[F("cb_af_salvage", 8, "Old machinery from Wreck-Rubble Elementals and Dropfield Stalkers")],
             items={"cb_af_salvage": ("Fourth Anchor Gearing", "A heavy brass gear as wide as a hand, every tooth "
                                      "still sharp after a thousand years in the cloud.",
                                      ["Wreck-Rubble Elemental", "Dropfield Stalker"])},
             accept=("The Dropfield's the walkable cloud off the south-west of the shelf. The stalkers nest in the "
                     "big wrecks, so check behind them."),
             done=("Eight good pieces, and two of them fit the Keelstone pump as if they'd been made for it. They "
                   "probably were. Marks are in the box, from Pell.")),
        dict(id="cb_af_tilt", title="Measuring the Tilt",
             desc=("Pinned by the Earthborn at Tiltside, in a neat schoolroom hand: they measure how far the shelf "
                   "leans because nobody else will, and they're short of people to read the stakes. Somebody should "
                   "read the stakes at the Listing Isle, at the Estates and at the Gearwork, and bring the numbers "
                   "back. It's dull work, but it's important. Signed by the Earthborn of Tiltside."),
             objectives=[X(AF, "The Listing Isle", "Read the stake on the Listing Isle"),
                         X(AF, "The Estates", "Read the stake at the Estates"),
                         X(AF, "The Gearwork", "Read the stake at the Gearwork")],
             accept=("Read the stake from level, not from above, or the number's wrong. We'll know if it's wrong."),
             done=("Two numbers the same as last week, and one a little worse. We've written them down, and we'll "
                   "keep writing them down. Marks in the box.")),
    ],
    [
        dict(id="cb_af_unmoored", title="Wanted: The Unmoored", group=True,
             desc=("A notice from the Warden-Prime, written fast: the Unmoored has come up out of the deepest crack at "
                   "the Slipping Anchor, and nothing the wardens throw at it does more than slow it down. It's a "
                   "storm of loose stone with something angry in the middle. Keelstone needs it put down before it "
                   "pulls the anchor loose. Go as a group, and go soon. Signed by Warden-Prime Aldric Sorne, "
                   "Keelstone."),
             objectives=[BOSS("The Unmoored", AF, "Put down the Unmoored at the Slipping Anchor")],
             accept=("It drifts round the Slipping Anchor. When the stones start orbiting faster, get away from it, "
                     "because they're about to come loose."),
             done=("It came apart like a dropped bag of gravel, and the anchor's held. The wardens are calling it a "
                   "good day, which they never do. The big pouch is yours.")),
        dict(id="cb_af_first_anchor", title="The First Anchor's Field",
             desc=("Pinned by the chainwright again: the chain-field round the First Anchor's gone wild, and his "
                   "crews can't reach the links that need splicing. The chain-wind elementals howl through the links, "
                   "the anchorlight wisps drift into anyone working, the hares dig under the footings and the "
                   "puffballs catch alight when the wind's up. Clear the field for the splicers. Signed by "
                   "Chainwright Hollis Venn, Keelstone."),
             objectives=[K("Chain-Wind Elemental", 4, AF, "Chain-Wind Elementals in the chain-field"),
                         K("Anchorlight Wisp", 4, AF, "Anchorlight Wisps round the First Anchor"),
                         K("Shelfrunner Hare", 3, AF, "Shelfrunner Hares under the footings"),
                         K("Lantern Puffball", 3, AF, "Lantern Puffballs over the shelf")],
             accept=("The First Anchor's beside Keelstone. Keep low when the wind howls, because it's trying to "
                     "carry you off."),
             done=("My crews spliced four links today without anyone getting blown over the edge. That's a record. "
                   "The marks are in the box, from Hollis.")),
        dict(id="cb_af_listing_isle", title="The Listing Isle",
             desc=("Pinned by the Earthborn at Tiltside: their goats and their gardens are on the Listing Isle, and "
                   "the isle's been overrun. The wild goats butt anyone off the edge, the moths eat everything green "
                   "and the dropfield stalkers have climbed up from the cloud to hunt. The carrion hawks wait for "
                   "whatever falls. Clear the isle so Tiltside can eat. Signed by the Earthborn of Tiltside."),
             objectives=[K("Tiltside Goat", 4, AF, "wild Tiltside Goats on the Listing Isle"),
                         K("Cliffside Moth", 4, AF, "Cliffside Moths in Tiltside's gardens"),
                         K("Dropfield Stalker", 3, AF, "Dropfield Stalkers climbing up from the cloud"),
                         K("Carrion Gale Hawk", 3, AF, "Carrion Gale Hawks over the Dropfield")],
             accept=("The Listing Isle's off the east of the shelf, and it leans, so watch your footing near the "
                     "low side."),
             done=("The gardens are ours again, and we've already planted the beans. Thank you, truly. Marks are in "
                   "the box.")),
        dict(id="cb_af_crystal_shards", title="Crystal for the Wardens",
             desc=("Pinned by the Warden-Prime: the Ascendancy's crystal-weavers carry cut crystal to sing the anchor "
                   "off true, and the bomber constructs run on the same crystal. The wardens want it, to learn how the "
                   "Ascendancy's doing it and how to undo it. Bring as much as you can carry. Any board will take it. "
                   "Signed by Warden-Prime Aldric Sorne, Keelstone."),
             objectives=[F("cb_af_crystal", 6, "Cut crystal from Crystal-Weavers and Bomber Constructs")],
             items={"cb_af_crystal": ("Ascendancy Cut Crystal", "A long thin crystal cut to a perfect point, which "
                                      "hums a single note when it's tapped.",
                                      ["Ascendancy Crystal-Weaver", "Ascendancy Bomber Construct"])},
             accept=("They're all at the Seized Anchor. Don't tap them together, whatever you do."),
             done=("Six crystals, and the engineer's already worked out what note they're singing. Next we work out "
                   "how to sing it back. Marks in the box.")),
        dict(id="cb_af_bridges", title="The Shelf's Bridges",
             desc=("Pinned by the armwarden, who keeps the shelf's bridges standing: the bridges over the cracks shift "
                   "a little every night, and somebody has to check the footings. The ones by the First Anchor, by the "
                   "Seized Anchor and at the head of the aqueduct arm are the worst. Go and look at each, and report "
                   "any that have moved. Signed by Armwarden Teska Rell."),
             objectives=[X(AF, "The First Anchor", "Check the bridge footings by the First Anchor"),
                         X(AF, "The Seized Anchor", "Check the bridge footings by the Seized Anchor"),
                         X(AF, "The Aqueduct Arm", "Check the bridge at the head of the aqueduct arm")],
             accept=("Look at where the stone meets the shelf. If there's a fresh gap, it's moved."),
             done=("One's moved a hand's width, the others haven't budged. I'll have a crew on the first one by "
                   "dawn. Marks are in the box, from Teska.")),
    ],
])
