"""
Callboard dailies, batch D: the Ascendant Bastions, Deadwind West and East, and Eastern Plaguelands West
(tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other".
Deadwind has only two open-world rares a map, so its third elite is a group fight. The dailies keep to what the
liquidators already say out loud: nothing here answers the question the Deadwind quests are built round.
"""
from tools.callboard_content import BOSS, F, FIGHT, K, X, ZONES

# =====================================================================================================================
# THE ASCENDANT BASTIONS (54-57). The posters: the Dawnspear Wreck (Captain Isolde Marrane, Magister Orla Thessan,
# Lancer Tavin Roake, Surgeon Nell Avary, Lookout Fen Arden, Steward Corla Venn) and Storm-Keeper Edda Quill.
# =====================================================================================================================
AB = "The Ascendant Bastions"

ZONES["ascendant_bastions"] = dict(name="The Ascendant Bastions", sets=[
    [
        dict(id="cb_ab_krell", title="Wanted: Battery-Master Ormund Krell", group=True,
             desc=("A notice from the Dawnspear's captain, with a scorch mark where a shell landed near the board: "
                   "Battery-Master Ormund Krell runs the Gunline, and his storm artillery has been shelling the wreck "
                   "every evening for a week. He's hit the infirmary twice. The captain wants his guns silenced and "
                   "him with them. Go as a group, because the whole Gunline will turn on you. Signed by Captain Isolde "
                   "Marrane, the Dawnspear Wreck."),
             objectives=[BOSS("Battery-Master Ormund Krell", AB, "Kill Battery-Master Ormund Krell on the Gunline")],
             accept=("He stands behind his biggest gun at the Gunline. When the guns swing your way, get behind "
                     "something, because they won't miss twice."),
             done=("Not a single shell tonight. The infirmary's patients slept through the night for the first time "
                   "in a week. The big pouch is yours, from Isolde.")),
        dict(id="cb_ab_gunline", title="Silence the Gunline",
             desc=("Pinned by the wreck's lookout, who counts every shell: the Gunline fires on anything that moves "
                   "below it. Storm artillerists work the big guns, arcane bombardiers drop charges from above, the "
                   "gun constructs drag the shells to the batteries and the gunships circle the Firmament Road. Hurt "
                   "the crews, and the guns go quiet for a while. Signed by Lookout Fen Arden, the Dawnspear Wreck."),
             objectives=[K("Storm Artillerist", 4, AB, "Storm Artillerists on the Gunline"),
                         K("Arcane Bombardier", 3, AB, "Arcane Bombardiers over the Gunline"),
                         K("Gun Construct", 3, AB, "Gun Constructs hauling shells"),
                         K("Ascendancy Gunship", 3, AB, "Ascendancy Gunships over the Firmament Road")],
             accept=("The Gunline's along the eastern edge of the Bastions. Kill the bombardiers when they land, "
                     "because they don't land often."),
             done=("I counted eleven shells tonight instead of forty. That's a good night on the Dawnspear. Marks in "
                   "the box, from Fen.")),
        dict(id="cb_ab_slipways", title="Sabotage the Slipways",
             desc=("Pinned by the deserter lancer, who knows the Slipways better than he'd like to: the Ascendancy's "
                   "building ships there, and every ship they finish is one more over the tree. The overseers drive the "
                   "work, the shipwrights fit the hulls, keel constructs lift the timbers and the repair-drones patch "
                   "whatever anyone breaks. Break more than the drones can patch. Signed by Lancer Tavin Roake, the "
                   "Dawnspear Wreck."),
             objectives=[K("Yard Overseer", 4, AB, "Yard Overseers on the Slipways"),
                         K("Ascendancy Shipwright", 3, AB, "Ascendancy Shipwrights fitting hulls"),
                         K("Keel Construct", 3, AB, "Keel Constructs lifting timbers"),
                         K("Slipway Repair-Drone", 3, AB, "Slipway Repair-Drones patching the work")],
             accept=("The Slipways are in the north of the Bastions. The drones fix the constructs, so kill the "
                     "drones first."),
             done=("One hull's sitting crooked on its blocks, and they'll be a week setting it straight. That's a "
                   "ship that won't fly this month. Marks in the box, from Tavin.")),
        dict(id="cb_ab_storm_cells", title="Storm Cells from the Harvest",
             desc=("Pinned by the Storm-Keeper, who's trying to undo what the Ascendancy does with storms: the "
                   "harvested storms and lightning elementals carry the cells the Ascendancy harvests them for. Every "
                   "cell she takes is one less for their guns. She can also study them, which matters more. Bring a "
                   "pouch of them to any board. Signed by Storm-Keeper Edda Quill."),
             objectives=[F("cb_ab_storm_cell", 8, "Storm cells from Harvested Storms and Lightning Elementals")],
             items={"cb_ab_storm_cell": ("Storm Cell", "A glass sphere with a tiny storm trapped inside it, "
                                         "flickering whenever it's turned over.",
                                         ["Harvested Storm", "Lightning Elemental"])},
             accept=("The Storm Harvest's out on the western islands. Don't shake the cells, because they don't like "
                     "it."),
             done=("Eight cells, and I've let two of the storms go already. They went home, wherever home is. Marks "
                   "are in the box, from Edda.")),
        dict(id="cb_ab_scouting", title="The Lookout's Errands",
             desc=("Pinned by the wreck's lookout again: the Dawnspear needs eyes on the Ascendancy's ground, and the "
                   "lookout can't leave the mast. Somebody should go and look at the Proving Grounds, the Censor-"
                   "Archive and the Ascent Causeway, and come back with what they saw. Don't start anything, and only "
                   "look. Signed by Lookout Fen Arden, the Dawnspear Wreck."),
             objectives=[X(AB, "The Proving Grounds", "Look over the Proving Grounds"),
                         X(AB, "The Censor-Archive", "Look over the Censor-Archive"),
                         X(AB, "The Ascent Causeway", "Look over the Ascent Causeway")],
             accept=("Go quietly and come back the same way. Count lancers, because that's what the captain asks "
                     "about."),
             done=("More lancers at the Proving Grounds than last week. That's worth knowing, and the captain will "
                   "want to hear it tonight. Marks in the box.")),
    ],
    [
        dict(id="cb_ab_dain", title="Wanted: Lance-Master Varro Dain", group=True,
             desc=("A notice from the deserter lancer, who used to answer to the man he wants dead: Lance-Master Varro "
                   "Dain trains every lancer the Ascendancy sends against the tree. Kill him, and the next class goes "
                   "out half-taught. He's the best lancer in the sky, and he knows it. Go as a group, and don't let him "
                   "get a run up. Signed by Lancer Tavin Roake, the Dawnspear Wreck."),
             objectives=[BOSS("Lance-Master Varro Dain", AB, "Kill Lance-Master Varro Dain at the Proving Grounds")],
             accept=("He drills his recruits in the middle of the Proving Grounds. When he lowers his lance, get out "
                     "of the line, because the charge is the whole fight."),
             done=("The recruits scattered when he fell, and some of them threw their lances down. Tavin's very "
                   "quiet tonight. The big pouch is yours.")),
        dict(id="cb_ab_proving", title="The Proving Grounds",
             desc=("Pinned by the wreck's captain: the Proving Grounds turn out a class of lancers every week, and "
                   "every class flies straight at the tree. The recruits drill on the grounds, the mounted lancers "
                   "teach them, the proving constructs take the beating in practice and the sky lancers from the "
                   "Bastion watch over the lot. Break up the drill. Signed by Captain Isolde Marrane, the Dawnspear "
                   "Wreck."),
             objectives=[K("Lancer Recruit", 4, AB, "Lancer Recruits at the Proving Grounds"),
                         K("Mounted Sky Lancer", 3, AB, "Mounted Sky Lancers teaching the drill"),
                         K("Proving Construct", 3, AB, "Proving Constructs on the practice field"),
                         K("Bastion Sky Lancer", 3, AB, "Bastion Sky Lancers at the Bastion of Ascent")],
             accept=("The grounds are in the middle of the Bastions. The mounted ones charge in pairs, so watch both "
                     "sides."),
             done=("This week's class won't fly on time, and the next one's short of teachers. The marks are in the "
                   "box, from Isolde.")),
        dict(id="cb_ab_ashwake", title="The Ashwake",
             desc=("Pinned by the wreck's surgeon, who's treated too many burns from the Ashwake: the ash under the "
                   "Bastions has come alive, and it's drifting up into the yards. The ash stalkers hunt in the smoke, "
                   "the smoke jellies drift into anyone breathing, the cinder rays glide over the lot and the ash "
                   "wisps follow the wind. Thin them, and the surgeon's burn ward might empty. Signed by Surgeon Nell "
                   "Avary, the Dawnspear Wreck."),
             objectives=[K("Ash Stalker", 4, AB, "Ash Stalkers in the Ashwake"),
                         K("Smoke Jelly", 3, AB, "Smoke Jellies drifting through the Ashwake"),
                         K("Cinder Ray", 3, AB, "Cinder Rays gliding over the Ashwake"),
                         K("Forge-Ash Wisp", 3, AB, "Forge-Ash Wisps on the wind")],
             accept=("The Ashwake's to the south. Cover your mouth when the jellies burst."),
             done=("Only two burns today, and both of them small. That's a quiet day in my ward. Marks in the box, "
                   "from Nell.")),
        dict(id="cb_ab_censor_ink", title="Cinder-Script from the Archive",
             desc=("Pinned by the wreck's magister, who wants to read what the Ascendancy's writing: the censor-"
                   "inquisitors carry sealed orders in cinder-script, and the cinder-script wisps drift out of the "
                   "Archive with scraps of it caught in them. The magister can read the script, given enough of it. "
                   "Bring every scrap to any board. Signed by Magister Orla Thessan, the Dawnspear Wreck."),
             objectives=[F("cb_ab_cinder_script", 6, "Cinder-script from Censor-Inquisitors and Cinder-Script Wisps")],
             items={"cb_ab_cinder_script": ("Scrap of Cinder-Script", "A curl of thin grey ash with glowing letters "
                                            "on it, which fade a little every time it's read.",
                                            ["Censor-Inquisitor", "Cinder-Script Wisp"])},
             accept=("They're at the Censor-Archive, in the west. Don't read the scraps yourself, because they burn "
                     "out when they're read."),
             done=("Six scraps, and I've read four of them before they burned. The Archive's been busy. Marks are in "
                   "the box, from Orla.")),
        dict(id="cb_ab_yard_signals", title="Lanterns for the Skiffs",
             desc=("Pinned by the wreck's steward: the Dawnspear's skiffs come home after dark, and they steer by "
                   "lanterns raised on three high points, the Slipways' crane, the Storm Harvest's tower and the "
                   "Firmament Road's first post. Somebody should stand at each and raise a lantern for the evening "
                   "flight. It's dangerous ground. It matters all the same. Signed by Steward Corla Venn, the "
                   "Dawnspear Wreck."),
             objectives=[X(AB, "The Slipways", "Raise a lantern at the Slipways"),
                         X(AB, "The Storm Harvest", "Raise a lantern at the Storm Harvest"),
                         X(AB, "The Firmament Road", "Raise a lantern on the Firmament Road")],
             accept=("Raise it high, hold it for a breath, and go. Don't linger, because the guards see lanterns "
                     "too."),
             done=("Every skiff came home on the lanterns, and the last one landed with a cheer from the deck. Marks "
                   "in the box, from Corla.")),
    ],
    [
        dict(id="cb_ab_thunderhead", title="Wanted: Old Thunderhead", group=True,
             desc=("A notice from the Storm-Keeper, written very carefully: Old Thunderhead is the oldest storm the "
                   "Ascendancy ever caught, and they've driven it mad trying to harvest it. It tears the Storm Harvest "
                   "apart every night and it's killed three of the keeper's people. It can't be freed now. Put it "
                   "down, and go as a group to do it. Signed by Storm-Keeper Edda Quill."),
             objectives=[BOSS("Old Thunderhead", AB, "Put down Old Thunderhead at the Storm Harvest")],
             accept=("It churns over the middle of the Storm Harvest. When the air goes still, scatter, because the "
                     "lightning's coming down."),
             done=("It went out like a candle, and the harvest's towers are quiet. I'll miss it, a little. The big "
                   "pouch is yours, from Edda.")),
        dict(id="cb_ab_harvest", title="The Storm Harvest",
             desc=("Pinned by the Storm-Keeper again: the harvest's wild storms don't belong in chains, and they've "
                   "gone savage in them. The harvested storms lash anyone near the towers, the lightning elementals "
                   "crackle round the rods, the thunderbirds nest on the towers' tops and the storm callers keep the "
                   "lot of them angry. Thin them so the keeper can get to the chains. Signed by Storm-Keeper Edda "
                   "Quill."),
             objectives=[K("Harvested Storm", 4, AB, "Harvested Storms round the towers"),
                         K("Lightning Elemental", 3, AB, "Lightning Elementals round the rods"),
                         K("Harvest Thunderbird", 3, AB, "Harvest Thunderbirds on the towers"),
                         K("Ascendancy Storm Caller", 3, AB, "Ascendancy Storm Callers on the Firmament Road")],
             accept=("The Harvest's on the western islands. Don't touch the rods, whatever they look like."),
             done=("I got to two of the chains and loosened them. Two storms went home tonight. Marks in the box, "
                   "from Edda.")),
        dict(id="cb_ab_bastion", title="The Bastion's Walls",
             desc=("Pinned by the wreck's captain: the Bastion of Ascent sends patrols down the Causeway every morning, "
                   "and they're getting closer to the wreck. Legionaries hold the walls, sky lancers fly over them, "
                   "shield drones guard the gates and the construct hounds run the Causeway ahead of the patrols. "
                   "Push them back to their walls. Signed by Captain Isolde Marrane, the Dawnspear Wreck."),
             objectives=[K("Bastion Legionary", 4, AB, "Bastion Legionaries on the walls"),
                         K("Bastion Sky Lancer", 3, AB, "Bastion Sky Lancers over the Bastion"),
                         K("Bastion Shield Drone", 3, AB, "Bastion Shield Drones at the gates"),
                         K("Causeway Construct Hound", 3, AB, "Causeway Construct Hounds on the Causeway")],
             accept=("The Bastion's at the top of the Causeway. The drones shield the legionaries, so break the drones "
                     "first."),
             done=("This morning's patrol turned round halfway down the Causeway. That's a first. Marks are in the "
                   "box, from Isolde.")),
        dict(id="cb_ab_drone_cores", title="Drone Cores for the Wreck",
             desc=("Pinned by the wreck's skiffmaster, who keeps the Dawnspear's last skiffs flying on spit and "
                   "prayer: the shield drones and the repair-drones run on little cores that would keep a skiff in the "
                   "air for a month. The skiffmaster wants as many as anyone can bring. Bring them to any board, and "
                   "the wreck will keep flying. Signed for the Dawnspear's skiffs."),
             objectives=[F("cb_ab_drone_core", 8, "Drone cores from Bastion Shield Drones and Slipway Repair-Drones")],
             items={"cb_ab_drone_core": ("Drone Core", "A palm-sized crystal in a brass cage, humming faintly and "
                                         "warm to the touch.",
                                         ["Bastion Shield Drone", "Slipway Repair-Drone"])},
             accept=("The shield drones are at the Bastion, the repair-drones at the Slipways. Pry the cores out "
                     "whole, because a cracked one's just glass."),
             done=("Eight cores, and two skiffs that were grounded are flying again. Marks in the box.")),
        dict(id="cb_ab_wreck_rounds", title="The Wreck's Outer Posts",
             desc=("Pinned by the wreck's surgeon, who sends a medic round the outer posts every day and has run out of "
                   "medics: the posts at the Ashwake, at the Gunline's foot and on the Causeway all need their "
                   "bandages changed and their water checked. Somebody should do the round. It's a long walk. The "
                   "posts will be very glad to see anyone. Signed by Surgeon Nell Avary, the Dawnspear Wreck."),
             objectives=[X(AB, "The Ashwake", "Visit the outer post at the Ashwake"),
                         X(AB, "The Gunline", "Visit the outer post at the Gunline's foot"),
                         X(AB, "The Ascent Causeway", "Visit the outer post on the Causeway")],
             accept=("Check on each and come back. If anybody's hurt worse than a bandage can fix, send them in."),
             done=("Every post visited, and only one sent in, with a broken wrist. That's a good round. Marks in the "
                   "box, from Nell.")),
    ],
])

# =====================================================================================================================
# DEADWIND WEST (55-57). The posters: Ariden's Watch (Chief Liquidator Halyna Bondar, Deathguard Harrow, Master
# Apothecary Morwen Ashgrave, Apothecary Lisbeth Vane, Kenji Watanabe at the survey tent) and Corporal Ray Delgado at
# his fence.
# =====================================================================================================================
DW = "Deadwind West"

ZONES["deadwind_west"] = dict(name="Deadwind West", sets=[
    [
        dict(id="cb_dw_moggrak", title="Wanted: Mog'grak the Twice-Born", group=True,
             desc=("A notice from the Watch, written by the Deathguard in a careful hand: Mog'grak leads what's left of "
                   "the Grosh'gok, and he's twice the size he was last month. His brutes have started raiding the road "
                   "at Deadman's Crossing. The Watch wants him put down before the compound comes out in force. Go as "
                   "a group, and scrub down at the troughs after. Signed by Deathguard Harrow, Ariden's Watch."),
             objectives=[BOSS("Mog'grak the Twice-Born", DW, "Kill Mog'grak the Twice-Born at Grosh'gok Compound")],
             accept=("He holds the middle of Grosh'gok Compound. When he splits his attention, both halves hit, so "
                     "keep the healer back."),
             done=("The compound went quiet the moment he fell, and the road at the Crossing stayed clear all day. "
                   "The big pouch is yours, from Harrow.")),
        dict(id="cb_dw_dead_forest", title="The Dead Forest",
             desc=("Pinned by the Chief Liquidator, in plain block capitals: the dead forest round the Crossing is "
                   "crawling, and the liquidators' sample teams can't get to their stakes. Tumour wolves hunt the "
                   "paths, the pustule boars charge anything in a suit, the crows watch from every branch and the "
                   "dissolving stags wander into the teams by accident. Thin them so the teams can work. Signed by "
                   "Chief Liquidator Halyna Bondar, Ariden's Watch."),
             objectives=[K("Tumour Wolf", 4, DW, "Tumour Wolves in the Dead Forest"),
                         K("Pustule Boar", 3, DW, "Pustule Boars charging the teams"),
                         K("Many-Eyed Crow", 3, DW, "Many-Eyed Crows watching from the branches"),
                         K("Dissolving Stag", 3, DW, "Dissolving Stags wandering the forest")],
             accept=("The dead forest's all round the middle of the map. Don't let the boars burst on you, and "
                     "scrub down at the troughs when you're back."),
             done=("The teams reached every stake today, and every reading's in the book. Marks are in the box, from "
                   "Halyna.")),
        dict(id="cb_dw_widows", title="The Widows' Wood",
             desc=("Pinned by the Watch's apothecary: the widows in the wood have bred again, and the hatchlings are "
                   "spreading past the fences. The big widows spin over the paths, the hatchlings swarm whatever the "
                   "webs catch and the broodmothers carry the next lot on their backs. The bats that nest in the webs "
                   "carry the eggs further. Thin them before the wood's one big web. Signed by Apothecary Lisbeth Vane, "
                   "Ariden's Watch."),
             objectives=[K("Deadwind Widow", 4, DW, "Deadwind Widows in the Widows' Wood"),
                         K("Widow Hatchlings", 3, DW, "Widow Hatchlings swarming the webs"),
                         K("Glowsac Broodmother", 3, DW, "Glowsac Broodmothers carrying eggs"),
                         K("Fused Bat", 3, DW, "Fused Bats nesting in the webs")],
             accept=("The wood's in the south-west. Burn the egg sacs if you can, and don't stand in the webs."),
             done=("The fences held, and the hatchlings didn't get past them. That's the wood held for another week. "
                   "Marks in the box, from Lisbeth.")),
        dict(id="cb_dw_glowsacs", title="Glowsacs for the Laboratory",
             desc=("Pinned by the Master Apothecary, with a list of what she wants underlined twice: the broodmothers' "
                   "glowsacs hold the Seep at its strongest, and the widows carry it thinner in their venom. The "
                   "laboratory needs both to test the next batch of wash. Bring them sealed, and bring them to any "
                   "board. Signed by Master Apothecary Morwen Ashgrave, Ariden's Watch."),
             objectives=[F("cb_dw_glowsac", 8, "Glowsacs from Glowsac Broodmothers and Deadwind Widows")],
             items={"cb_dw_glowsac": ("Sealed Glowsac", "A pale sac sealed in a lead-lined jar, glowing a sick "
                                      "yellow-green through the little window in the lid.",
                                      ["Glowsac Broodmother", "Deadwind Widow"])},
             accept=("They're in the Widows' Wood. Seal every sac in a jar the moment you cut it, and wash after."),
             done=("Eight sacs, every one sealed properly. The next batch of wash will be stronger for them. Marks in "
                   "the box, from Morwen.")),
        dict(id="cb_dw_stakes", title="Reading the Stakes",
             desc=("Pinned at Kenji's survey tent, in neat columns: the liquidators' stakes in the Sickwater, at the "
                   "Black Tarn and at Coachman's Bend need reading every day, and the survey's short-handed. Somebody "
                   "should go to each, read the counter on the stake and bring the numbers back. Don't stay near any "
                   "stake longer than it takes to read it. Signed by Kenji Watanabe, Ariden's Watch."),
             objectives=[X(DW, "The Sickwater", "Read the stake in the Sickwater"),
                         X(DW, "The Black Tarn", "Read the stake at the Black Tarn"),
                         X(DW, "Coachman's Bend", "Read the stake at Coachman's Bend")],
             accept=("Read, write it down, leave. The counters click faster the longer you stand there, so don't."),
             done=("The numbers are in the book. Two are worse than yesterday and one's better. Marks are in the box, "
                   "from Kenji.")),
    ],
    [
        dict(id="cb_dw_wagon_driver", title="Wanted: The Wagon Driver", group=True,
             desc=("A notice from the Deathguard, who doesn't like this one: the thing at Coachman's Bend drives a wagon "
                   "that isn't there, down a road that isn't there, and anyone who stands in its way gets run down. "
                   "Two liquidators have been hurt this month. The Watch wants it stopped. Go as a group, and don't "
                   "stand in the road. Signed by Deathguard Harrow, Ariden's Watch."),
             objectives=[BOSS("The Wagon Driver", DW, "Stop the Wagon Driver at Coachman's Bend")],
             accept=("It drives the bend over and over. When you hear hooves, get off the road."),
             done=("The bend's quiet. No hooves, no wheels, nothing. The liquidators can walk it again. The big pouch "
                   "is yours, from Harrow.")),
        dict(id="cb_dw_plot", title="Morgan's Plot",
             desc=("Pinned by the Watch's apothecary: the dead at Morgan's Plot won't stay down, and the ooze from the "
                   "graves is seeping toward the road. The risen dig out of the plot every night, the grave oozes "
                   "follow them, the crows feed on whatever's left and the tumour wolves come for the crows. Clear the "
                   "plot so the apothecaries can seal it. Signed by Apothecary Lisbeth Vane, Ariden's Watch."),
             objectives=[K("Plot Risen", 4, DW, "Plot Risen at Morgan's Plot"),
                         K("Grave Ooze", 3, DW, "Grave Oozes seeping from the graves"),
                         K("Many-Eyed Crow", 3, DW, "Many-Eyed Crows feeding on the plot"),
                         K("Tumour Wolf", 3, DW, "Tumour Wolves come for the crows")],
             accept=("The plot's in the south-east. Step round the graves, not over them."),
             done=("The apothecaries sealed four graves today, and nothing came up through the seals. Marks in the "
                   "box, from Lisbeth.")),
        dict(id="cb_dw_waters", title="The Sickwater and the Tarn",
             desc=("Pinned by the Chief Liquidator: the Sickwater and the Black Tarn are where the Seep pools, and "
                   "what lives there's getting bigger. The leeches grow longer every week, the tarn horrors walk out "
                   "of the water at dusk, the fused bats skim it and the stags come down to drink and dissolve. Thin "
                   "them so the teams can take water samples. Signed by Chief Liquidator Halyna Bondar, Ariden's "
                   "Watch."),
             objectives=[K("Sickwater Leech", 4, DW, "Sickwater Leeches in the Sickwater"),
                         K("Tarn Horror", 3, DW, "Tarn Horrors at the Black Tarn"),
                         K("Fused Bat", 3, DW, "Fused Bats skimming the water"),
                         K("Dissolving Stag", 3, DW, "Dissolving Stags come down to drink")],
             accept=("The Sickwater's in the middle, the Tarn's south of it. Don't wade, whatever you do."),
             done=("The teams took every sample and came back dry. Dry is how we like them. Marks are in the box, "
                   "from Halyna.")),
        dict(id="cb_dw_ogre_charms", title="Grosh'gok Charms",
             desc=("Pinned by the Master Apothecary: the Grosh'gok shamans wear charms of bone and glowing stone, and "
                   "the brutes wear copies. The shamans think the charms keep the Seep off them, and the Master "
                   "Apothecary wants to know if they're right. Bring a few of each. The laboratory will take them apart. "
                   "Signed by Master Apothecary Morwen Ashgrave, Ariden's Watch."),
             objectives=[F("cb_dw_charm", 6, "Charms from Grosh'gok Sore-Shamans and Grosh'gok Brutes")],
             items={"cb_dw_charm": ("Grosh'gok Charm", "A string of knuckle bones round a lump of glowing stone, "
                                    "knotted together with something that used to be gut.",
                                    ["Grosh'gok Sore-Shaman", "Grosh'gok Brute"])},
             accept=("They're at the compound and in the ravine, in the north-west. Don't wear one, whatever they "
                     "say about it."),
             done=("Six charms, and the stone in them is doing something we didn't expect. That's worth a week of "
                   "work. Marks in the box, from Morwen.")),
        dict(id="cb_dw_fence_rounds", title="Delgado's Rounds",
             desc=("Pinned by Corporal Delgado, who walks his fence every day and wants a day off: the fence runs from "
                   "Delgado's post past Deadman's Crossing and down to the Cracked Tunnel, and somebody has to check "
                   "it for gaps. The corporal would like that somebody to be someone else, just once. Walk it and look "
                   "for anything that's got through. Signed by Corporal Ray Delgado."),
             objectives=[X(DW, "Delgado's Fence", "Check the fence at Delgado's post"),
                         X(DW, "Deadman's Crossing", "Check the fence at Deadman's Crossing"),
                         X(DW, "The Cracked Tunnel", "Check the fence by the Cracked Tunnel")],
             accept=("Walk the whole thing and look at the bottom wire, because that's where they get through."),
             done=("No gaps, and I had a whole afternoon sitting down. You're my favourite person this week. Marks "
                   "in the box, from Delgado.")),
    ],
    [
        dict(id="cb_dw_compound_raid", title="Hold the Ravine Mouth", group=True,
             desc=("A notice from the Deathguard, short and urgent: the Grosh'gok are massing at the mouth of Deadwind "
                   "Ravine for a raid on the Crossing. Brutes, shamans and the maulers they keep on chains, all coming "
                   "at once. The Watch can't spare the people to meet them. A group of strong arms could hold the "
                   "ravine mouth instead. Signed by Deathguard Harrow, Ariden's Watch."),
             objectives=[FIGHT("cb_dw_ravine_raid", "Hold the mouth of Deadwind Ravine against the Grosh'gok")],
             fight=dict(id="cb_dw_ravine_raid", zone=DW, sub="Deadwind Ravine", level=58,
                        waves=[["Grosh'gok Brute", "Grosh'gok Two-Face", "Grosh'gok Brute"],
                               ["Grosh'gok Sore-Shaman", "Chained Mauler", "Grosh'gok Two-Face"],
                               ["Chained Mauler", "Grosh'gok Brute", "Grosh'gok Sore-Shaman"]],
                        intro=("The ravine narrows to a gap you could hold with a handful of people, and the first "
                               "Grosh'gok come round the bend roaring."),
                        between=["The brutes fall back, and the shamans come up behind the chained maulers, "
                                 "dragging them on their chains.",
                                 "One last push comes round the bend, maulers off their chains and the shamans "
                                 "howling behind them."],
                        won=("The ravine's full of quiet, and what's left of the raid is running back to the "
                             "compound. The Crossing's safe for another night."),
                        where="the mouth of Deadwind Ravine"),
             accept=("The ravine's in the north-west. Hold the narrow part. They come in three pushes, and the maulers "
                     "come off their chains for the last one."),
             done=("Not one of them reached the Crossing. The Watch sent nobody, and nobody had to die. The big pouch "
                   "is yours, from Harrow.")),
        dict(id="cb_dw_ravine", title="Deadwind Ravine",
             desc=("Pinned by the Chief Liquidator: the ravine's become the Grosh'gok's back door, and the Watch's "
                   "scouts can't get past it to the compound. Brutes guard the path, two-faces watch both ways at "
                   "once, the chained maulers are let loose on anyone who gets close and the tunnel slagcrawlers have "
                   "crept up from the Cracked Tunnel. Clear it so the scouts can work. Signed by Chief Liquidator "
                   "Halyna Bondar, Ariden's Watch."),
             objectives=[K("Grosh'gok Brute", 4, DW, "Grosh'gok Brutes in Deadwind Ravine"),
                         K("Grosh'gok Two-Face", 3, DW, "Grosh'gok Two-Faces watching the ravine"),
                         K("Chained Mauler", 3, DW, "Chained Maulers loose in the ravine"),
                         K("Tunnel Slagcrawler", 3, DW, "Tunnel Slagcrawlers up from the Cracked Tunnel")],
             accept=("The ravine's in the north-west, the tunnel in the east. You can't sneak past the two-faces, so "
                     "don't try."),
             done=("The scouts got to the compound wall and back today. First time this month. Marks in the box, from "
                   "Halyna.")),
        dict(id="cb_dw_wildlife", title="The Pass's Wild Things",
             desc=("Pinned by Kenji at the survey tent, who's counting the mutations: the survey needs fewer of the "
                   "worst of them near the camp, and more of them counted. The fused bats, the pustule boars, the "
                   "leeches and the tumour wolves near the Watch are all getting worse. Thin them near the Watch, "
                   "and the survey can breathe. Signed by Kenji Watanabe, Ariden's Watch."),
             objectives=[K("Fused Bat", 4, DW, "Fused Bats round the Black Tarn"),
                         K("Pustule Boar", 3, DW, "Pustule Boars in the Dead Forest"),
                         K("Sickwater Leech", 3, DW, "Sickwater Leeches in the Sickwater"),
                         K("Tumour Wolf", 3, DW, "Tumour Wolves near the Watch")],
             accept=("They're all round the middle of the map. Count them as you go, if you can. Kenji would love "
                     "that."),
             done=("You counted them too, which I didn't ask for and very much wanted. Thank you. Marks in the box, "
                   "from Kenji.")),
        dict(id="cb_dw_ooze_samples", title="Ooze from the Graves",
             desc=("Pinned by the Watch's apothecary: the grave oozes at Morgan's Plot and the tarn horrors at the "
                   "Black Tarn are made of the same thing, and the apothecaries want to know why. Bring samples of "
                   "both, sealed, to any board. The laboratory will do the rest. Wash after, every time. Signed by "
                   "Apothecary Lisbeth Vane, Ariden's Watch."),
             objectives=[F("cb_dw_ooze", 6, "Ooze samples from Grave Oozes and Tarn Horrors")],
             items={"cb_dw_ooze": ("Sealed Ooze Sample", "A lead-lined jar of grey ooze that presses against the "
                                   "lid as if it wants out.",
                                   ["Grave Ooze", "Tarn Horror"])},
             accept=("The oozes are at Morgan's Plot, the horrors at the Black Tarn. Seal the jars tight, because the "
                     "ooze climbs."),
             done=("Six jars, and they really are the same thing. That's not good news, but it's news. Marks in the "
                   "box, from Lisbeth.")),
        dict(id="cb_dw_names", title="The Board of Names",
             desc=("Pinned for the Board of Names at the Watch: the Watch keeps a board of names for the liquidators "
                   "lost in the pass, and the families ask for a stone to be left where each one fell. Somebody should "
                   "carry stones to the Widows' Wood, to Grosh'gok Compound's edge and to Morgan's Plot. It's a quiet "
                   "job. It's an important one. Signed for the Board of Names, Ariden's Watch."),
             objectives=[X(DW, "The Widows' Wood", "Leave a stone at the Widows' Wood"),
                         X(DW, "Grosh'gok Compound", "Leave a stone at Grosh'gok Compound's edge"),
                         X(DW, "Morgan's Plot", "Leave a stone at Morgan's Plot")],
             accept=("Leave each stone where people will see it, and say a name if you know one."),
             done=("The families have heard, and they're grateful. The board's a little lighter tonight. Marks in the "
                   "box.")),
    ],
])

# =====================================================================================================================
# DEADWIND EAST (56-58). The posters: Ariden's Watch again, and Deathstalker Vessa Morrow, who works the east side.
# Karazhan stays sealed: only its grounds come into it.
# =====================================================================================================================
DE = "Deadwind East"

ZONES["deadwind_east"] = dict(name="Deadwind East", sets=[
    [
        dict(id="cb_de_crow_king", title="Wanted: The Crow King", group=True,
             desc=("A notice from the Deathstalker, pinned with a black feather: the Crow King sits in the Drowned "
                   "Hollow, and every many-eyed crow in the pass answers to it. The crows watch everything the "
                   "liquidators do, and they follow the sample teams home. The Deathstalker wants the King dead. Go "
                   "as a group, and keep your eyes covered. Signed by Deathstalker Vessa Morrow."),
             objectives=[BOSS("The Crow King", DE, "Kill the Crow King in the Drowned Hollow")],
             accept=("It perches over the Drowned Hollow's deepest pool. When the crows go silent, cover your eyes, "
                     "because it's about to look at you."),
             done=("The crows scattered all over the pass, and none of them are watching the camp tonight. The big "
                   "pouch is yours, from Vessa.")),
        dict(id="cb_de_gorge", title="The Sleeping Gorge",
             desc=("Pinned by the Chief Liquidator: the road south runs along the gorge floor, and the gorge is waking. "
                   "Slagcrawlers climb out of the walls, seep wyrms coil in the runoff, flicker hounds blink in and out "
                   "of the shadows and the three-age wolves hunt the road. Clear it so the supply carts can get "
                   "through. Signed by Chief Liquidator Halyna Bondar, Ariden's Watch."),
             objectives=[K("Gorge Slagcrawler", 4, DE, "Gorge Slagcrawlers on the gorge walls"),
                         K("Seep Wyrm", 3, DE, "Seep Wyrms in the runoff"),
                         K("Flicker Hound", 3, DE, "Flicker Hounds in the Sleeping Gorge"),
                         K("Three-Age Wolf", 3, DE, "Three-Age Wolves hunting the road")],
             accept=("The gorge runs south through the middle of the map. The hounds blink behind you, so keep your "
                     "back to a wall."),
             done=("Three carts came through the gorge and only one lost a wheel. That's a good day on that road. "
                   "Marks in the box, from Halyna.")),
        dict(id="cb_de_stopped", title="The Stopped Places",
             desc=("Pinned by Kenji at the survey tent, very carefully worded: the Stopped Places are getting bigger, "
                   "and the things in them are getting out. Shard wraiths flicker at the edges, the many moments step "
                   "out of themselves, the arcane anomalies wander off and the book flocks have drifted over from "
                   "Karazhan's grounds. Thin them, so the survey can measure the edges. Signed by Kenji Watanabe, "
                   "Ariden's Watch."),
             objectives=[K("Shard Wraith", 4, DE, "Shard Wraiths at the edges of the Stopped Places"),
                         K("Many Moments", 3, DE, "Many Moments stepping out of themselves"),
                         K("Arcane Anomaly", 3, DE, "Arcane Anomalies in the Stopped Places"),
                         K("Book Flock", 3, DE, "Book Flocks drifting from Karazhan's grounds")],
             accept=("The Stopped Places are east of the gorge. If time goes slow round you, step back out, because "
                     "you don't want to stop with it."),
             done=("The edges are where they were yesterday, which I'm going to call good news. Marks in the box, from "
                   "Kenji.")),
        dict(id="cb_de_shards", title="Time-Shards",
             desc=("Pinned by the Master Apothecary, who doesn't understand time and doesn't like it: the shard wraiths "
                   "and the many moments leave shards behind when they go, little splinters of a moment that won't "
                   "finish. Dr. Seitkali wants them for her work, and the Master Apothecary wants them locked away. "
                   "Either way, they're needed. Bring them to any board. Signed by Master Apothecary Morwen Ashgrave, "
                   "Ariden's Watch."),
             objectives=[F("cb_de_shard", 8, "Time-shards from Shard Wraiths and Many Moments")],
             items={"cb_de_shard": ("Time-Shard", "A splinter of something clear and sharp, inside which a single "
                                    "drop of rain falls and falls and never lands.",
                                    ["Shard Wraith", "Many Moments"])},
             accept=("They're all round the Stopped Places and the Vice. Don't look into the shards for long."),
             done=("Eight shards, half to the doctor and half to the lead box. Everybody's happy, which never happens. "
                   "Marks in the box.")),
        dict(id="cb_de_bridge", title="Across the Broken Bridge",
             desc=("Pinned by the Deathstalker: the Watch keeps markers on the far side of things, so a lost liquidator "
                   "can find the way back. The markers at the Broken Bridge, on the Ashen Rise and at the Hanging "
                   "Slide all need checking. Somebody should walk to each and see that they're still standing. The "
                   "Deathstalker's busy elsewhere. Signed by Deathstalker Vessa Morrow."),
             objectives=[X(DE, "The Broken Bridge", "Check the marker at the Broken Bridge"),
                         X(DE, "The Ashen Rise", "Check the marker on the Ashen Rise"),
                         X(DE, "The Hanging Slide", "Check the marker at the Hanging Slide")],
             accept=("If a marker's down, stand it back up. If it's gone, tell me where it was."),
             done=("All three standing. One had been moved, and I'd like to know who by. Marks in the box, from "
                   "Vessa.")),
    ],
    [
        dict(id="cb_de_three_heads", title="Wanted: Old Three-Heads", group=True,
             desc=("A notice from the Deathguard: Old Three-Heads hunts the Stopped Places, and each of its heads is a "
                   "different age. One's a cub, one's grown and one's bones. All three bite. It's killed a survey team "
                   "this month. Put it down, and go as a group. Signed by Deathguard Harrow, Ariden's Watch."),
             objectives=[BOSS("Old Three-Heads", DE, "Kill Old Three-Heads in the Stopped Places")],
             accept=("It walks the middle of the Stopped Places. Watch all three heads, because they don't take turns."),
             done=("It's down, and the survey team's buried proper. Kenji's going back out tomorrow. The big pouch is "
                   "yours, from Harrow.")),
        dict(id="cb_de_hollow", title="The Drowned Hollow",
             desc=("Pinned by the Watch's apothecary: the Drowned Hollow's flooded with the Seep, and things are "
                   "crawling out of it. The mudhorrors drag themselves out of the water, the seep wyrms coil in the "
                   "shallows, the crows pick at both and the slagcrawlers have come down from the gorge. Clear the "
                   "Hollow's edge so the apothecaries can take samples. Signed by Apothecary Lisbeth Vane, Ariden's "
                   "Watch."),
             objectives=[K("Hollow Mudhorror", 4, DE, "Hollow Mudhorrors out of the water"),
                         K("Seep Wyrm", 3, DE, "Seep Wyrms in the shallows"),
                         K("Many-Eyed Crow", 3, DE, "Many-Eyed Crows over the Drowned Hollow"),
                         K("Gorge Slagcrawler", 3, DE, "Gorge Slagcrawlers down from the gorge")],
             accept=("The Hollow's in the west of the map. Don't go in the water, whatever's in it."),
             done=("The apothecaries took every sample and came back clean. That's the job done properly. Marks in "
                   "the box, from Lisbeth.")),
        dict(id="cb_de_grounds", title="Karazhan's Grounds",
             desc=("Pinned by the Deathstalker, who keeps an eye on the tower: Karazhan stays shut, but its grounds "
                   "don't. Spectral servants still keep the paths, spectral stablehands lead horses that aren't there, "
                   "the ballroom phantoms dance out onto the lawn and the violet sentinels guard the lot. They've "
                   "started wandering toward the Vice. Push them back. Signed by Deathstalker Vessa Morrow."),
             objectives=[K("Spectral Servant", 4, DE, "Spectral Servants on Karazhan's grounds"),
                         K("Spectral Stablehand", 3, DE, "Spectral Stablehands on the grounds"),
                         K("Ballroom Phantom", 3, DE, "Ballroom Phantoms dancing on the lawn"),
                         K("Violet Sentinel", 3, DE, "Violet Sentinels guarding the grounds")],
             accept=("The grounds are in the south-east, round the tower's foot. Don't try the doors, because they "
                     "won't open."),
             done=("They've gone back up the paths to the tower, and the Vice is clear. Marks in the box, from "
                   "Vessa.")),
        dict(id="cb_de_phantom_lace", title="Phantom Lace",
             desc=("Pinned by the Watch's apothecary again: the ballroom phantoms and the spectral servants wear clothes "
                   "that aren't quite there, and scraps of it come away when they fall. The lace holds a moment the way "
                   "a net holds water. The laboratory wants to know how. Bring scraps to any board. Signed by "
                   "Apothecary Lisbeth Vane, Ariden's Watch."),
             objectives=[F("cb_de_lace", 6, "Phantom lace from Ballroom Phantoms and Spectral Servants")],
             items={"cb_de_lace": ("Scrap of Phantom Lace", "A scrap of grey lace you can see through, which weighs "
                                   "nothing and still somehow drags at the hand.",
                                   ["Ballroom Phantom", "Spectral Servant"])},
             accept=("They're on Karazhan's grounds. Fold the lace, don't crumple it, or it frays to nothing."),
             done=("Six scraps, folded properly. Dr. Seitkali's already got one under the glass. Marks in the box.")),
        dict(id="cb_de_rim", title="The Rim Watch",
             desc=("Pinned by the Chief Liquidator: the liquidators keep a watch on the rim, and the watch posts at the "
                   "Rimfire, at the Vice and at the Sleeping Gorge's head haven't checked in. Somebody should go to "
                   "each and make sure they're manned. If one's empty, the Chief needs to know right away. Signed by "
                   "Chief Liquidator Halyna Bondar, Ariden's Watch."),
             objectives=[X(DE, "The Rimfire", "Check the watch post at the Rimfire"),
                         X(DE, "The Vice", "Check the watch post at the Vice"),
                         X(DE, "The Sleeping Gorge", "Check the watch post at the gorge's head")],
             accept=("Go to each and say the Chief sent you. They'll know what that means."),
             done=("All three manned, all three tired. I've sent relief. Marks in the box, from Halyna.")),
    ],
    [
        dict(id="cb_de_rupture_hold", title="Hold the Fence at the Rupture", group=True,
             desc=("A notice from the Chief Liquidator, short and to the point: the sample team goes to the Rupture's "
                   "fence tomorrow, and every time a team goes, things come at it. Bloated walkers, fused masses, the "
                   "many-armed things. The team needs a group to hold the fence while they work. The Watch would "
                   "rather not lose another team. Signed by Chief Liquidator Halyna Bondar, Ariden's Watch."),
             objectives=[FIGHT("cb_de_rupture_fence", "Hold the Rupture's fence while the sample team works")],
             fight=dict(id="cb_de_rupture_fence", zone=DE, sub="The Rupture", level=59,
                        waves=[["Bloated Walker", "Bloated Walker", "Gorge Slagcrawler"],
                               ["Fused Mass", "Bloated Walker", "Gorge Slagcrawler"],
                               ["Many-Armed Thing", "Fused Mass", "Bloated Walker"]],
                        intro=("The sample team kneels at the fence with their jars, and the first bloated walkers "
                               "lurch out of the glow toward them."),
                        between=["The walkers go down, and the fused masses roll out of the glow after them, slow "
                                 "and heavy.",
                                 "The ground shakes, and a many-armed thing hauls itself up out of the glow, the last "
                                 "of them at its back."],
                        won=("The team seals its last jar and stands up. Nothing else comes out of the glow. They "
                             "walk back to the Watch with every sample and every hand."),
                        where="the fence at the Rupture"),
             accept=("The Rupture's in the middle of the map, under the wheel. Hold the fence. They come in three "
                     "pushes, and the last one's the worst."),
             done=("Every jar full and every liquidator home. That's all I wanted. The big pouch is yours, from "
                   "Halyna.")),
        dict(id="cb_de_rupture", title="The Rupture's Edge",
             desc=("Pinned by the Deathguard: the things round the Rupture keep coming further from the glow every "
                   "week. Bloated walkers lurch toward the fences, the fused masses roll after them, the many-armed "
                   "things drag themselves along and the flicker hounds run between them all. Push them back to the "
                   "glow. Signed by Deathguard Harrow, Ariden's Watch."),
             objectives=[K("Bloated Walker", 4, DE, "Bloated Walkers at the Rupture's edge"),
                         K("Fused Mass", 3, DE, "Fused Masses rolling toward the fences"),
                         K("Many-Armed Thing", 3, DE, "Many-Armed Things dragging themselves along"),
                         K("Flicker Hound", 3, DE, "Flicker Hounds round the Rupture")],
             accept=("The Rupture's in the middle, under the wheel. Scrub down twice at the troughs after."),
             done=("They're back by the glow, and the fences are clear. The troughs are busy tonight. Marks in the "
                   "box, from Harrow.")),
        dict(id="cb_de_rise", title="The Ashen Rise",
             desc=("Pinned by Kenji at the survey tent: the Ashen Rise is where the survey watches the whole pass from, "
                   "and the survey can't get up it. Three-age wolves hunt the slope, the flicker hounds come and go, "
                   "the crows watch from the top and the bridge onlookers stand at the Broken Bridge staring at "
                   "nothing. Clear the slope so the survey can climb. Signed by Kenji Watanabe, Ariden's Watch."),
             objectives=[K("Three-Age Wolf", 4, DE, "Three-Age Wolves on the Ashen Rise"),
                         K("Flicker Hound", 3, DE, "Flicker Hounds on the slope"),
                         K("Many-Eyed Crow", 3, DE, "Many-Eyed Crows on the Rise"),
                         K("Bridge Onlooker", 3, DE, "Bridge Onlookers at the Broken Bridge")],
             accept=("The Rise is in the north. Don't stand with the onlookers, because they'll stand with you."),
             done=("The survey got to the top and drew the whole pass in an afternoon. Marks in the box, from Kenji.")),
        dict(id="cb_de_wyrm_scales", title="Seep Wyrm Scales",
             desc=("Pinned by the Master Apothecary: the seep wyrms' scales keep the Seep out, and the mudhorrors grow "
                   "the same stuff in their hides. If the laboratory can work out how, the liquidators' suits will be "
                   "twice as good. Bring scales and hide to any board. Signed by Master Apothecary Morwen Ashgrave, "
                   "Ariden's Watch."),
             objectives=[F("cb_de_scale", 8, "Scales from Seep Wyrms and hide from Hollow Mudhorrors")],
             items={"cb_de_scale": ("Seep-Proof Scale", "A dull grey scale, thin as paper and stiff as tin, which "
                                    "the Seep slides off like rain.",
                                    ["Seep Wyrm", "Hollow Mudhorror"])},
             accept=("They're in the Drowned Hollow and the gorge. Gloves on, always."),
             done=("Eight scales, and the first new suit's already being stitched. Marks in the box, from Morwen.")),
        dict(id="cb_de_vice_run", title="Down the Vice",
             desc=("Pinned by the Deathstalker, who wants a message carried: the Watch's people at the far end of the "
                   "pass haven't had word in days. Somebody should go down the Vice, past the Hanging Slide and to the "
                   "edge of Karazhan's grounds, and tell them the Watch hasn't forgotten them. The Deathstalker would "
                   "go, but she's needed here. Signed by Deathstalker Vessa Morrow."),
             objectives=[X(DE, "The Vice", "Carry word down the Vice"),
                         X(DE, "The Hanging Slide", "Carry word past the Hanging Slide"),
                         X(DE, "Karazhan", "Carry word to the edge of Karazhan's grounds")],
             accept=("Say it plainly and come back. They'll want news, so tell them what you know."),
             done=("They heard it, and they sent back a list of what they need. That's the next job. Marks in the "
                   "box, from Vessa.")),
    ],
])

# =====================================================================================================================
# EASTERN PLAGUELANDS WEST (55-58). The posters: Light's Hope Chapel (Captain Joss Varden, Corporal Ines Duarte,
# Outrider Bram Tolliver, Gravewarden Osric Vey, Dr. Sun Li, Lightwarden Ysolde Carrow, Ranger Faelis Dawnreach).
# =====================================================================================================================
EW = "Eastern Plaguelands West"

ZONES["eastern_plaguelands_west"] = dict(name="Eastern Plaguelands West", sets=[
    [
        dict(id="cb_ew_terror", title="Wanted: The Terror of the Dale", group=True,
             desc=("A notice from Light's Hope, sealed with the Chapel's sun: the Terror of the Dale haunts Terrordale, "
                   "and every patrol the Chapel sends there comes back afraid of its own shadow. Two haven't come back "
                   "at all. The Chapel wants it destroyed. Go as a group, and go with the Light. Signed by Lightwarden "
                   "Ysolde Carrow, Light's Hope Chapel."),
             objectives=[BOSS("The Terror of the Dale", EW, "Destroy the Terror of the Dale in Terrordale")],
             accept=("It walks the middle of Terrordale. When it screams, hold your ground, because running is what it "
                     "wants."),
             done=("The patrol came home from Terrordale laughing, which hasn't happened in a year. The big pouch is "
                   "yours, from Ysolde.")),
        dict(id="cb_ew_terrordale", title="Terrordale",
             desc=("Pinned by the Chapel's captain: Terrordale's full of the dead, and they're spreading. Spirits drift "
                   "through the old town, skeletal mages cast from the windows, ghouls dig in the gardens and the "
                   "frenzied ghouls run the roads out of it. Thin them so the Chapel's patrols can hold the road. "
                   "Signed by Captain Joss Varden, Light's Hope Chapel."),
             objectives=[K("Terrordale Spirit", 4, EW, "Terrordale Spirits in the old town"),
                         K("Terrordale Skeletal Mage", 3, EW, "Terrordale Skeletal Mages at the windows"),
                         K("Terrordale Ghoul", 3, EW, "Terrordale Ghouls in the gardens"),
                         K("Frenzied Ghoul", 3, EW, "Frenzied Ghouls on the roads")],
             accept=("Terrordale's in the north-west. The mages cast from cover, so go round, not through."),
             done=("The patrol held the road all day, and nothing came out of the dale. Marks in the box, from "
                   "Joss.")),
        dict(id="cb_ew_crossing", title="Corin's Crossing",
             desc=("Pinned by the Chapel's outrider, who rides past the Crossing every day and hates it: the cult runs "
                   "Corin's Crossing like a market, and plague's what they're selling. Plaguebringers bless the carts, "
                   "the cart drivers drive them, the abominations guard the lot and the plague hounds run beside the "
                   "carts. Break up the market. Signed by Outrider Bram Tolliver, Light's Hope Chapel."),
             objectives=[K("Cult Plaguebringer", 4, EW, "Cult Plaguebringers at Corin's Crossing"),
                         K("Cult Cart Driver", 3, EW, "Cult Cart Drivers driving the carts"),
                         K("Crossing Abomination", 3, EW, "Crossing Abominations guarding the carts"),
                         K("Plague Hound", 3, EW, "Plague Hounds running beside the carts")],
             accept=("The Crossing's in the middle of the map. Turn the carts over if you can, because the cult hates "
                     "that."),
             done=("Three carts overturned and the cult's shouting at each other. That's a good day. Marks in the "
                   "box, from Bram.")),
        dict(id="cb_ew_fungus", title="Samples from the Fungal Vale",
             desc=("Pinned by Dr. Sun Li, who studies the fungus in the Vale with real enthusiasm: the plague slimes and "
                   "the spore-walkers carry the Vale's fungus at its strongest, and the doctor thinks it might eat the "
                   "plague, given the chance. She needs samples. Bring them sealed to any board. Signed by Dr. Sun Li, "
                   "Light's Hope Chapel."),
             objectives=[F("cb_ew_spore", 8, "Fungal samples from Vale Plague Slimes and Spore-Walkers")],
             items={"cb_ew_spore": ("Sealed Fungal Sample", "A jar of pale grey fungus that spreads very slowly "
                                    "across the inside of the glass.",
                                    ["Vale Plague Slime", "Spore-Walker"])},
             accept=("The Fungal Vale's in the south. Hold your breath when the spore-walkers burst."),
             done=("Eight samples, and one of them has eaten a speck of plague under the glass. I'm very excited. "
                   "Marks in the box, from Sun Li.")),
        dict(id="cb_ew_patrol", title="The Chapel's Western Patrol",
             desc=("Pinned by the Chapel's corporal: the western patrol runs past the Marris Stead, Plaguewood and "
                   "Corin's Crossing, and it's three days overdue. Somebody should walk it in the patrol's place and "
                   "see what's changed. The corporal's got nobody else to send. Signed by Corporal Ines Duarte, Light's "
                   "Hope Chapel."),
             objectives=[X(EW, "The Marris Stead", "Walk the patrol past the Marris Stead"),
                         X(EW, "Plaguewood", "Walk the patrol past Plaguewood"),
                         X(EW, "Corin's Crossing", "Walk the patrol past Corin's Crossing")],
             accept=("Walk it the way the patrol would. Don't stop to fight anything that isn't in the way."),
             done=("More cultists at the Crossing, fewer spiders at the wood. I'll send the next patrol to the "
                   "Crossing. Marks in the box, from Ines.")),
    ],
    [
        dict(id="cb_ew_matriarch", title="Wanted: The Plaguewood Matriarch", group=True,
             desc=("A notice from the Chapel's ranger, pinned with a spider's fang the length of a dagger: the "
                   "Plaguewood Matriarch is the mother of every spider in the wood, and she's laying faster than the "
                   "Chapel can burn the eggs. Kill her, and the wood starts to empty. Go as a group, and bring fire. "
                   "Signed by Ranger Faelis Dawnreach, Light's Hope Chapel."),
             objectives=[BOSS("The Plaguewood Matriarch", EW, "Kill the Plaguewood Matriarch in Plaguewood")],
             accept=("She's at the heart of Plaguewood. When she rears up, scatter, because her young come out from "
                     "under her."),
             done=("The wood's half as busy already, and the eggs we burned today were the last of them. The big "
                   "pouch is yours, from Faelis.")),
        dict(id="cb_ew_plaguewood", title="Plaguewood",
             desc=("Pinned by the Chapel's huntress: Plaguewood's choked with webs, and the Chapel's rangers can't get "
                   "through to watch the north. The spiders spin over every path, the crypt fiends burrow under the "
                   "webs, the gargoyles nest in the dead trees and the carrion grubs eat whatever the spiders leave. "
                   "Clear a path for the rangers. Signed by Huntress Kaia Lindgren, Light's Hope Chapel."),
             objectives=[K("Plaguewood Spider", 4, EW, "Plaguewood Spiders in the webs"),
                         K("Plaguewood Crypt Fiend", 3, EW, "Plaguewood Crypt Fiends under the webs"),
                         K("Stone-Winged Gargoyle", 3, EW, "Stone-Winged Gargoyles in the dead trees"),
                         K("Carrion Grub", 3, EW, "Carrion Grubs eating what's left")],
             accept=("Plaguewood's in the north. Burn the webs as you go, because they're easier to burn than cut."),
             done=("The rangers got through to the north edge today and back. First time this season. Marks in the "
                   "box, from Kaia.")),
        dict(id="cb_ew_vale", title="The Fungal Vale",
             desc=("Pinned by Dr. Sun Li, with a little drawing of a mushroom: the Vale's growing faster than it "
                   "should, and the things in it are getting out. The plague slimes ooze up the road, the spore-walkers "
                   "wander off, the grubs breed in the rot and the frenzied ghouls eat everything. Thin them so the "
                   "doctor can study the Vale in peace. Signed by Dr. Sun Li, Light's Hope Chapel."),
             objectives=[K("Vale Plague Slime", 4, EW, "Vale Plague Slimes oozing up the road"),
                         K("Spore-Walker", 3, EW, "Spore-Walkers in the Fungal Vale"),
                         K("Carrion Grub", 3, EW, "Carrion Grubs breeding in the rot"),
                         K("Frenzied Ghoul", 3, EW, "Frenzied Ghouls in the Vale")],
             accept=("The Vale's in the south. Don't eat anything there, no matter how hungry you get."),
             done=("I spent the whole afternoon in the Vale and nothing tried to eat me, which was wonderful. Marks "
                   "in the box, from Sun Li.")),
        dict(id="cb_ew_bones", title="Bones for the Gravewarden",
             desc=("Pinned by the Chapel's gravewarden: the skeletal mages in Terrordale and the ghouls in the dale were "
                   "people once, and the gravewarden wants to bury what's left of them properly. A finger bone is "
                   "enough for a grave. Bring them to any board, and the gravewarden will do the rest. Signed by "
                   "Gravewarden Osric Vey, Light's Hope Chapel."),
             objectives=[F("cb_ew_bone", 6, "Finger bones from Terrordale Skeletal Mages and Terrordale Ghouls")],
             items={"cb_ew_bone": ("Finger Bone", "A small yellowed bone, wrapped in a strip of clean linen for "
                                   "the gravewarden's sake.",
                                   ["Terrordale Skeletal Mage", "Terrordale Ghoul"])},
             accept=("They're in Terrordale, in the north-west. Wrap each one, because that's how it's done."),
             done=("Six graves dug and six names guessed at. They're at rest now. Marks in the box, from Osric.")),
        dict(id="cb_ew_light_posts", title="The Light's Posts",
             desc=("Pinned by the Lightwarden: the Chapel keeps blessed lanterns on posts along the edge of the dead "
                   "lands, and the ones at Terrordale's edge, at the Fungal Vale and near the Stratholme Gates have "
                   "gone dark. Somebody should relight them. The dead don't like the light, and the Chapel likes them "
                   "to stay away. Signed by Lightwarden Ysolde Carrow, Light's Hope Chapel."),
             objectives=[X(EW, "Terrordale", "Relight the lantern at Terrordale's edge"),
                         X(EW, "The Fungal Vale", "Relight the lantern at the Fungal Vale"),
                         X(EW, "Stratholme Gates", "Relight the lantern near the Stratholme Gates")],
             accept=("Light them with the Chapel's flame, which is in the little tin box. Don't go through the gates, "
                     "because that's another fight."),
             done=("All three burning, and the dead kept their distance all night. Marks in the box, from Ysolde.")),
    ],
    [
        dict(id="cb_ew_corin", title="Wanted: Cartmaster Corin", group=True,
             desc=("A notice from the Chapel's outrider, nailed up with a cart pin: Cartmaster Corin runs the cult's "
                   "carts out of the Crossing, and every cart carries plague to somewhere new. He's never more than a "
                   "few steps from his abominations. The Chapel wants him dead and his carts burned. Go as a group. "
                   "Signed by Outrider Bram Tolliver, Light's Hope Chapel."),
             objectives=[BOSS("Cartmaster Corin", EW, "Kill Cartmaster Corin at Corin's Crossing")],
             accept=("He stands on his biggest cart in the middle of the Crossing. Burn the cart under him if you "
                     "can, because it's full of the plague."),
             done=("The carts are burning, and the Crossing's emptying out. That's the cult's market closed. The big "
                   "pouch is yours, from Bram.")),
        dict(id="cb_ew_gates", title="Outside the Gates",
             desc=("Pinned by the Chapel's knight: the ground outside Stratholme's gates is crawling, and the Chapel "
                   "wants it kept clear. Gate death knights ride the walls, the gargoyles roost on the towers, the "
                   "plague hounds run the road and the frenzied ghouls come out to feed. Thin them, and keep out of "
                   "the city itself. Signed by Ser Roland Ashcombe, Light's Hope Chapel."),
             objectives=[K("Gate Death Knight", 4, EW, "Gate Death Knights on the walls"),
                         K("Gate Gargoyle", 3, EW, "Gate Gargoyles on the towers"),
                         K("Plague Hound", 3, EW, "Plague Hounds on the road"),
                         K("Frenzied Ghoul", 3, EW, "Frenzied Ghouls come out to feed")],
             accept=("The gates are in the east. Stay outside them, because inside is another matter entirely."),
             done=("The road to the gates is clear, and the Chapel's watch can see the walls again. Marks in the box, "
                   "from Roland.")),
        dict(id="cb_ew_stead", title="The Marris Stead",
             desc=("Pinned by the Chapel's captain: the Marris Stead was a farm, and now it's a nest of the dead. The "
                   "farmhands still work the fields, the stead crows peck at anyone passing, the plague hounds sleep in "
                   "the barns and the gargoyles watch from the roof. Clear the farm so the Chapel can burn it clean. "
                   "Signed by Captain Joss Varden, Light's Hope Chapel."),
             objectives=[K("Marris Farmhand", 4, EW, "Marris Farmhands in the fields"),
                         K("Stead Crow", 3, EW, "Stead Crows at the Marris Stead"),
                         K("Plague Hound", 3, EW, "Plague Hounds in the barns"),
                         K("Stone-Winged Gargoyle", 3, EW, "Stone-Winged Gargoyles on the roof")],
             accept=("The Stead's in the west. Don't go into the house, because that's somebody else's grief."),
             done=("The fields are clear and the barns are empty. The Chapel burns them tomorrow. Marks in the box, "
                   "from Joss.")),
        dict(id="cb_ew_crypt_silk", title="Crypt Silk",
             desc=("Pinned by the Chapel's sapper, who needs fuse cord and can't get any: the crypt fiends and the "
                   "Plaguewood spiders spin a silk that burns slow and steady, just right for a fuse. The sapper wants "
                   "a good few spools of it. Bring it to any board. Signed for the Chapel's sappers."),
             objectives=[F("cb_ew_silk", 8, "Crypt silk from Plaguewood Crypt Fiends and Plaguewood Spiders")],
             items={"cb_ew_silk": ("Spool of Crypt Silk", "A tight spool of grey silk that smoulders slowly and "
                                   "evenly when it's lit, like a good fuse should.",
                                   ["Plaguewood Crypt Fiend", "Plaguewood Spider"])},
             accept=("They're all in Plaguewood, in the north. Keep the spools dry and away from your torch."),
             done=("Eight spools, and that's a month of fuses. The sappers are already planning something loud. Marks "
                   "in the box.")),
        dict(id="cb_ew_count", title="Counting the Dead Lands",
             desc=("Pinned by the Chapel's commander, who needs to plan: the Chapel wants to know how thick the dead are "
                   "this week at Terrordale, at Corin's Crossing and in the Fungal Vale. Somebody should go to each and "
                   "count. The commander will do the planning. That's the commander's job, after all. Signed for "
                   "Commander Eligor Dawnbringer, Light's Hope Chapel."),
             objectives=[X(EW, "Terrordale", "Count the dead at Terrordale"),
                         X(EW, "Corin's Crossing", "Count the dead at Corin's Crossing"),
                         X(EW, "The Fungal Vale", "Count the dead in the Fungal Vale")],
             accept=("Count properly, and don't guess. The commander can tell when people guess."),
             done=("Fewer at the Crossing, more in the dale. That's where the next push goes. Marks in the box.")),
    ],
])
