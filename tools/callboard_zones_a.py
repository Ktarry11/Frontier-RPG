"""
Callboard dailies, batch A: the Celestial Expanse and the Black Strand (tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other".
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

# =====================================================================================================================
# THE CELESTIAL EXPANSE (49-51). The posters: Halcyon Rest (Keeper Ithren Lorrow, Skiffmaster Davin Sorell, Gatewarden
# Orrin Tal), the islands' own wardens (Bridgewarden Caldus Rhee, Aqueduct-Warden Lorne Ishay, Elder Merek Vale at the
# Last Falls) and the crash survivors on Crashfall (Skiff-Pilot Varo Senn, Herald Cassian Orel).
# =====================================================================================================================
CE = "The Celestial Expanse"

ZONES["celestial_expanse"] = dict(name="The Celestial Expanse", sets=[
    [
        dict(id="cb_ce_vesk", title="Wanted: Spire-Captain Alun Vesk", group=True,
             desc=("A notice in a clean Aetherian hand, pinned with a silver tack: Spire-Captain Alun Vesk still holds "
                   "the Lancer's Perch, and his lancers still fly patrols over the river road. He's given a great many "
                   "orders up there, and he's never answered for one of them. Halcyon Rest would like him to answer "
                   "now. He keeps his best lancers close, so nobody should try this alone. Signed by Keeper "
                   "Ithren Lorrow, Halcyon Rest."),
             objectives=[BOSS("Spire-Captain Alun Vesk", CE, "Kill Spire-Captain Alun Vesk at the Lancer's Perch")],
             accept=("He's on the Lancer's Perch, at the top of the landing. His gravity-binders pin you to the stone, "
                     "so kill them before you go for him."),
             done=("The Perch flew no patrols this evening, and the skiffs came home on time for once. The Rest owes "
                   "you, and the big pouch is yours, from Ithren.")),
        dict(id="cb_ce_river_road", title="The River Road",
             desc=("Pinned by the bridgewarden, who's crossed out three earlier notices to write this one: the river road "
                   "from the Spillway down to Crashfall is the only way most folk travel, and it's never been worse. Eels "
                   "come up out of the Spillway pools, the lions on the Broad Isle take the slow walkers, the hawks dive "
                   "at the carts and the scuttlers swarm the wreck at Crashfall. Clear a few of each and the road's fit "
                   "to walk again. Signed by Bridgewarden Caldus Rhee."),
             objectives=[K("Spillway Eel", 4, CE, "Spillway Eels in the Spillway pools"),
                         K("Skymane Lion", 3, CE, "Skymane Lions on the Broad Isle"),
                         K("Gale Hawk", 3, CE, "Gale Hawks over the Broad Isle"),
                         K("Crashfall Scuttler", 4, CE, "Crashfall Scuttlers round the wreck")],
             accept=("Start at the Spillway and walk downriver. The lions hunt in the long grass, so stay on the "
                     "stones where you can."),
             done=("Two carts came up from Crashfall without a scratch on them, and the drivers bought a round. The marks "
                   "are in the box, from Caldus.")),
        dict(id="cb_ce_golem_fields", title="The Golems Are Getting Up",
             desc=("Pinned by a scholar of the House of Long Memory, who wants everyone to know this is urgent: more of "
                   "the old war-golems stand up on the Golem Fields every week. The sentinels walk the field's edge, the "
                   "rubble pulls itself together into something that swings, and the molten crystal things have come "
                   "out of the Silent Forge to join them. Knock them down before they march anywhere. Signed by Scholar "
                   "Idris Marrowell, the House of Long Memory."),
             objectives=[K("Waking War-Golem", 4, CE, "Waking War-Golems on the Golem Fields"),
                         K("Kharad Sentinel", 3, CE, "Kharad Sentinels walking the field's edge"),
                         K("Golem-Field Rubble", 4, CE, "Golem-Field Rubble pulling itself together"),
                         K("Molten Crystal Elemental", 3, CE, "Molten Crystal Elementals at the Silent Forge")],
             accept=("The fields are in the middle of the river, and the forge is off to the side. Hit the golems at "
                     "the joints, because the stone's too thick anywhere else."),
             done=("They've stopped getting up for now, and I've three pages of notes on how they fall. That's worth "
                   "more to me than marks, but the marks are yours, from Idris.")),
        dict(id="cb_ce_whale_song", title="Songstones from the Shallows",
             desc=("Pinned by the whale-watchers' camp, with a sketch of a whale that's mostly teeth: the cloud serpents "
                   "and the skimming rays in the Whale Shallows swallow little blue stones that hum, and the whales "
                   "follow the hum. With enough songstones the camp can lead the whales away from the Ascendancy's "
                   "skiffs. Bring the stones from the serpents and the rays, never from the whales themselves. Signed by "
                   "the whale-watchers of the Shallows."),
             objectives=[F("cb_ce_songstone", 8, "Songstones from Cloud Serpents and Skimming Rays")],
             items={"cb_ce_songstone": ("Songstone", "A smooth blue pebble that hums very softly when it's held, a "
                                        "note too low to hear and just about low enough to feel.",
                                        ["Cloud Serpent", "Skimming Ray"])},
             accept=("The Shallows are the walkable cloud to the side of the river. The rays skim low, so watch your "
                     "feet as much as the sky."),
             done=("Eight stones, and every one of them still singing. The whales went east tonight, well away from "
                   "the skiffs. Marks in the box.")),
        dict(id="cb_ce_falls_survey", title="Along the River's Edge",
             desc=("Pinned by the old aqueduct-warden: the Great Sky River has been running higher every week, and "
                   "nobody's walked its whole length since the summer. Somebody needs to stand at the Spillway, at the "
                   "Last Falls and at the Aurelion Approach and see how much water's going over. It's a long walk, but "
                   "it's an easy one. The aqueduct can't be fixed until somebody knows how bad it is. Signed by "
                   "Aqueduct-Warden Lorne Ishay."),
             objectives=[X(CE, "The Spillway", "Look over the Spillway"),
                         X(CE, "The Last Falls", "Watch the water go over the Last Falls"),
                         X(CE, "The Aurelion Approach", "Check the aqueduct on the Aurelion Approach")],
             accept=("Go to all three and look properly. If the water's brown at the Spillway, that's worth knowing "
                     "too."),
             done=("Higher at the falls than at the top, which makes no sense at all, and that's exactly what I was "
                   "afraid of. Marks in the box, from Lorne.")),
    ],
    [
        dict(id="cb_ce_goldmane", title="Wanted: Old Goldmane", group=True,
             desc=("A notice with a claw mark through the corner, which the Skiffmaster swears he didn't do himself: Old "
                   "Goldmane, the great lion of the Broad Isle, has taken four ram-herders' flocks this season and two "
                   "of the herders with them. He's bigger than any lion has a right to be. The Rest wants him gone "
                   "before the lambs come. Take friends, and take a lot of them. Signed by Skiffmaster Davin Sorell, "
                   "Halcyon Rest."),
             objectives=[BOSS("Old Goldmane", CE, "Kill Old Goldmane on the Broad Isle")],
             accept=("He sleeps in the long grass in the middle of the Broad Isle. Don't wake him one at a time."),
             done=("The herders are already arguing over who gets the mane, and I'm letting them. The big pouch is "
                   "yours, from Davin.")),
        dict(id="cb_ce_isle_beasts", title="Too Many Beasts on the Broad Isle",
             desc=("Pinned by the ram-herders, who've signed it with a hoofprint: the Broad Isle's always had its "
                   "beasts, but this year there are far too many of them. The boars dig up the pasture, the lions and "
                   "hawks take the young rams, and the wild rams fight the herd's own. Thin the lot of them and the "
                   "herds might make it through the winter. The herders will pay in marks, through the board. Signed by "
                   "the ram-herders of the Broad Isle."),
             objectives=[K("Crystalback Boar", 4, CE, "Crystalback Boars rooting up the pasture"),
                         K("Skymane Lion", 3, CE, "Skymane Lions stalking the herd"),
                         K("Gale Hawk", 3, CE, "Gale Hawks taking the young rams"),
                         K("Cloudfleece Ram", 3, CE, "wild Cloudfleece Rams fighting the herd")],
             accept=("They're all on the Broad Isle. The wild rams have notched ears, so leave the ones without."),
             done=("The herd's grazing on the far side again, and nobody's lost a lamb since noon. The marks are in "
                   "the box.")),
        dict(id="cb_ce_ring", title="The Orbiting Ruins",
             desc=("Pinned by the Bell-Keeper at the Rest, who hasn't slept in a week: the ring round the Orbiting Ruins "
                   "has filled with things that ring the old bells all night. The wyrms coil round the spokes, the "
                   "sprites ring every bell they find, and the war-golems have walked out from the Golem Fields onto "
                   "the ring itself. The guardians in the Silent Forge have started coming over too. Clear them and "
                   "the Rest can sleep. Signed by Bell-Keeper Anwen Sorrel, Halcyon Rest."),
             objectives=[K("Ringwind Wyrm", 4, CE, "Ringwind Wyrms coiled round the spokes"),
                         K("Bellringer Sprite", 4, CE, "Bellringer Sprites in the Orbiting Ruins"),
                         K("Waking War-Golem", 3, CE, "Waking War-Golems out on the Golem Fields"),
                         K("Forge Guardian", 3, CE, "Forge Guardians at the Silent Forge")],
             accept=("The ruins are the islets in a ring off the river. The sprites are fast, but they can't take a "
                     "hit."),
             done=("Not a single bell last night. I slept nine hours and woke up suspicious. Marks in the box, from "
                   "Anwen.")),
        dict(id="cb_ce_forge_slag", title="Forge Slag for the Smiths",
             desc=("Pinned by a Halcyon Rest smith with soot on every finger: the Silent Forge's guardians and its "
                   "ancestral smiths carry bright slag in their joints, and it's the best flux anyone's found up here. "
                   "The molten crystal elementals drop it too, if you can catch it before it cools. A pouch of it would "
                   "keep the Rest's forge going all winter. Bring it to any board. Signed for the Halcyon Rest forge."),
             objectives=[F("cb_ce_slag", 8, "Bright slag from the Silent Forge's guardians, smiths and elementals")],
             items={"cb_ce_slag": ("Bright Forge Slag", "A knuckle of glassy slag that never quite stops glowing at "
                                   "the centre, warm in the hand an hour after it's picked up.",
                                   ["Forge Guardian", "Ancestral Smith", "Molten Crystal Elemental"])},
             accept=("The Silent Forge is on its own island off the river. Don't touch the slag while it's still red, "
                     "because nobody listens to that advice and everybody regrets it."),
             done=("Eight good lumps, and the forge is singing again. That'll see us to spring. Your marks are in the "
                   "box.")),
        dict(id="cb_ce_tethers", title="Checking the Tethers",
             desc=("Pinned by the Earthborn at Tethertown, in careful letters: the ropes that hold the town's rocks to "
                   "the river's islands are fraying faster than anyone can splice them. Somebody should walk out to "
                   "where they're tied off, on Crashfall, on the Broad Isle and above the Last Falls. "
                   "If one goes, the others go with it. Nobody in town has the time to walk the whole length. Signed by "
                   "the folk of Tethertown."),
             objectives=[X(CE, "Crashfall", "Look over the moorings on Crashfall"),
                         X(CE, "The Last Falls", "Check the tie-offs above the Last Falls"),
                         X(CE, "The Broad Isle", "Check the tie-offs on the Broad Isle")],
             accept=("Go to all three. If a rope's frayed past half, tie a strip of red cloth on it so the splicers "
                     "can find it."),
             done=("Four red cloths, and the splicers are already out. That's four ropes that won't snap tonight. "
                   "Marks in the box.")),
    ],
    [
        dict(id="cb_ce_pale_serpent", title="Wanted: The Pale Serpent", group=True,
             desc=("A notice from the whale-watchers' camp, pinned with a whale's tooth: the Pale Serpent has come up "
                   "into the Whale Shallows, and every whale in the cloud has fled from it. It's longer than a skiff "
                   "and it doesn't tire. The camp wants it gone, because the whales won't come back while it's there. "
                   "Go in a group, and go when the cloud's thin. Signed by the whale-watchers of the Shallows."),
             objectives=[BOSS("The Pale Serpent", CE, "Kill the Pale Serpent in the Whale Shallows")],
             accept=("It coils in the deepest part of the Shallows. When it rears back, get out of the way, because "
                     "what comes next hurts."),
             done=("The first whale came back an hour after the serpent died. The camp cried, and so did I, a bit. "
                   "The big pouch is yours.")),
        dict(id="cb_ce_spillway", title="The Spillway Is Crawling",
             desc=("Pinned by the aqueduct-warden, in a hurry: the Spillway's pools are full of things that came over "
                   "the broken aqueduct with the water. Eels in the pools, crabs on every stone, and rift crawlers out "
                   "of the cracks in the floor. The rays have come up from the Shallows to feed on the lot of them. "
                   "Clear it out so the aqueduct crews can work. Signed by Aqueduct-Warden Lorne Ishay."),
             objectives=[K("Spillway Eel", 4, CE, "Spillway Eels in the pools"),
                         K("Crystal Crab", 4, CE, "Crystal Crabs on the Spillway's stones"),
                         K("Rift Crawler", 3, CE, "Rift Crawlers out of the Spillway's cracks"),
                         K("Skimming Ray", 3, CE, "Skimming Rays in the Whale Shallows")],
             accept=("The Spillway's at the top of the river, under the aqueduct. The crawlers come up out of the "
                     "floor, so keep moving."),
             done=("The crews went down at noon and came back with all their fingers, which counts as progress up "
                   "here. Marks are in the box, from Lorne.")),
        dict(id="cb_ce_lancers", title="The Lancers on the Perch",
             desc=("Pinned by Dace Morrow, who put his own lance down a season ago and won't say why: the Ascendancy "
                   "lancers on the Perch fly over the Rest every evening, and they're counting the skiffs. The "
                   "gravity-binders and the inquisitors stand behind them, and the scout constructs go wherever the "
                   "lancers can't. Hurt them enough and they'll keep their eyes on their own island. Signed by Dace "
                   "Morrow, Halcyon Rest."),
             objectives=[K("Perch Lancer", 4, CE, "Perch Lancers at the Lancer's Perch"),
                         K("Ascendancy Gravity-Binder", 3, CE, "Ascendancy Gravity-Binders on the Perch"),
                         K("Ascendancy Inquisitor", 3, CE, "Ascendancy Inquisitors on the Perch"),
                         K("Ascendancy Scout Construct", 3, CE, "Ascendancy Scout Constructs round the Perch")],
             accept=("The Perch is the island to the side of the river with the landing on it. The binders first, "
                     "always, or you'll fight the rest flat on your back."),
             done=("No lancers over the Rest tonight. I watched for an hour to be sure. The marks are in the box, from "
                   "Dace.")),
        dict(id="cb_ce_ward_sparks", title="Spent Wards from Crashfall",
             desc=("Pinned by the skiff's pilot, who still limps from the crash: the ward-sparks that shot the council's "
                   "skiff down still drift round Crashfall, and every one of them carries a little spent ward-crystal. "
                   "The scuttlers swallow the crystals too, which is why they glow. The survivors want the crystals, to "
                   "learn how the wards worked and how to fly past them. Bring a good handful. Signed by Skiff-Pilot "
                   "Varo Senn, Crashfall."),
             objectives=[F("cb_ce_ward_crystal", 6, "Spent ward-crystals from Ward-Sparks and Crashfall Scuttlers")],
             items={"cb_ce_ward_crystal": ("Spent Ward-Crystal", "A splinter of cloudy crystal, dead and cold, with "
                                           "a pattern scratched into it too fine to follow by eye.",
                                           ["Ward-Spark", "Crashfall Scuttler"])},
             accept=("They're all round the wreck on Crashfall. The sparks still bite, even dead, so don't grab them "
                     "bare-handed."),
             done=("Six crystals, and the herald's already got two of them under a lens. Next time we fly, we'll fly "
                   "past them. Marks are in the box.")),
        dict(id="cb_ce_herald_rounds", title="The Herald's Rounds",
             desc=("Pinned by the herald from the downed skiff, in a formal hand that's clearly been practised: the "
                   "council's survivors are spread over half the river, and the herald can't walk to all of them with "
                   "his knee as it is. Somebody should carry word to the Rest, to the Golem Fields' edge and to the "
                   "Silent Forge, where the last of the crew went to shelter. The word is simple. The council hasn't "
                   "forgotten them. Signed by Herald Cassian Orel."),
             objectives=[X(CE, "Halcyon Rest", "Carry the herald's word to Halcyon Rest"),
                         X(CE, "The Golem Fields", "Carry the herald's word to the Golem Fields"),
                         X(CE, "The Silent Forge", "Carry the herald's word to the Silent Forge")],
             accept=("Go to each and say it plainly. They'll want to hear it from a living person, not read it off a "
                     "page."),
             done=("Every one of them heard it, and one of them sent back a joke, which means he's doing better than "
                   "I am. Marks in the box, from Cassian.")),
    ],
])

# =====================================================================================================================
# THE BLACK STRAND (50-53), under Onyxhollow's gate. The posters: Onyxhollow (Gate-Captain Yrsa Stonebar, Geomancer
# Vigdis Stonesong, Vault-Keeper Aldis Greylock, Forgemaster Garrun Slagborn) and the Strand's own lookout, Hervi
# Longstair.
# =====================================================================================================================
BS = "The Black Strand"

ZONES["black_strand"] = dict(name="The Black Strand", sets=[
    [
        dict(id="cb_bs_durn", title="Wanted: Foreman Durn the Castout", group=True,
             desc=("A notice stamped with Onyxhollow's seal, which the gate doesn't use for small things: Durn was a "
                   "foreman of the hold until he was cast out, and he's dug himself a little kingdom in the Castout "
                   "Diggings since. His cutthroats rob every cart that comes down off the gate. The Thane wants him "
                   "brought down, and the gate will pay well for it. Go as a group, because his diggers fight for him. "
                   "Signed by Gate-Captain Yrsa Stonebar, Onyxhollow."),
             objectives=[BOSS("Foreman Durn the Castout", BS, "Kill Foreman Durn in the Castout Diggings")],
             accept=("He keeps to the deepest pit in the Diggings. His slagcallers set the ground on fire, so don't "
                     "stand still."),
             done=("The Diggings are quiet, and the carts came down with all their loads. The Thane sent his thanks "
                   "and the big pouch with it, from Yrsa.")),
        dict(id="cb_bs_carts", title="Keep the Carts Moving",
             desc=("Pinned by the Strand's lookout, who can see a lot from the top of the stair: the cart road down from "
                   "the gate runs past every danger on the Strand. Basilisks sun themselves on the ash dunes, the black "
                   "scorpions burrow under the road, the bats come out of the Lantern Wood at dusk and the castout "
                   "cutthroats wait for anything slow. Thin them all and the carts can run on time. Signed by Lookout "
                   "Hervi Longstair."),
             objectives=[K("Ashdune Basilisk", 4, BS, "Ashdune Basilisks on the Ash Dunes"),
                         K("Blacksand Scorpion", 4, BS, "Blacksand Scorpions under the cart road"),
                         K("Strand Bat", 3, BS, "Strand Bats out of the Lantern Wood"),
                         K("Castout Cutthroat", 3, BS, "Castout Cutthroats waiting by the road")],
             accept=("Start at the foot of the stair and work along the road. The basilisks stare, so look at their "
                     "feet and not their eyes."),
             done=("Three carts in a row came down without a fight, which hasn't happened since I took this post. "
                   "The marks are in the box, from Hervi.")),
        dict(id="cb_bs_hive_edge", title="The Hive's Edge",
             desc=("Pinned by the Geomancer, with a map of the Chitin Reach drawn very carefully: the hive's been pushing "
                   "its edge west a few yards every day. Its reavers lead, the swarmers fill the gaps and the "
                   "sandburrowers come up under anyone who thinks they're safe. The resinspitters glue the rest in "
                   "place. Push them back toward the Reach before they're at the stair. Signed by Geomancer Vigdis "
                   "Stonesong, Onyxhollow."),
             objectives=[K("Hive Reaver", 4, BS, "Hive Reavers at the edge of the Chitin Reach"),
                         K("Hive Swarmer", 4, BS, "Hive Swarmers filling the gaps"),
                         K("Hive Sandburrower", 3, BS, "Hive Sandburrowers under the Reach"),
                         K("Hive Resinspitter", 3, BS, "Hive Resinspitters in the Chitin Reach")],
             accept=("The Reach is the far side of the Strand. When the sand moves under you, step off it, because "
                     "something's coming up."),
             done=("The edge moved back a full dozen yards on my map. That's the first time it's moved the right way. "
                   "Marks in the box, from Vigdis.")),
        dict(id="cb_bs_lantern_caps", title="Lantern Caps for the Hold",
             desc=("Pinned by the Vault-Keeper, who's run out of lamp oil and patience together: the sporelings in the "
                   "Lantern Wood grow little glowing caps on their backs, and the gloomcap tramplers grow great big ones. "
                   "A lantern cap burns for a week in a jar with no oil at all. The hold's lower vaults would be very "
                   "glad of a basket of them. Bring them to any board. Signed by Vault-Keeper Aldis Greylock, "
                   "Onyxhollow."),
             objectives=[F("cb_bs_lantern_cap", 8, "Lantern caps from Lantern Sporelings and Gloomcap Tramplers")],
             items={"cb_bs_lantern_cap": ("Lantern Cap", "A soft round cap of fungus that glows a pale gold, "
                                          "brightest when it's been shaken.",
                                          ["Lantern Sporeling", "Gloomcap Trampler"])},
             accept=("The Lantern Wood glows, so you can't miss it. Don't breathe in when you cut the caps loose."),
             done=("Eight caps, and the lower vault's lit for the first time this month. My clerks can read again, "
                   "which they're less happy about than I am. Marks in the box.")),
        dict(id="cb_bs_stair_count", title="Counting the Strand",
             desc=("Pinned by the gate's clerks, who want numbers for the Thane: nobody's looked at the far end of the "
                   "Strand since the hive moved. Somebody should go and look at the Last Water, the Castout Diggings "
                   "and the edge of the Chitin Reach, and come back alive to say what's there. The clerks will write it "
                   "down. The Thane will make a decision, eventually. Signed for the gate clerks of Onyxhollow."),
             objectives=[X(BS, "The Last Water", "Look over the Last Water"),
                         X(BS, "The Castout Diggings", "Look over the Castout Diggings"),
                         X(BS, "The Chitin Reach", "Look over the edge of the Chitin Reach")],
             accept=("Just look, and don't start anything you don't have to. The clerks want a report, not a "
                     "battle."),
             done=("The clerks have filled two ledgers with what you saw. The Thane will read one of them. Marks are "
                   "in the box.")),
    ],
    [
        dict(id="cb_bs_khixar", title="Wanted: Hive Champion Khix'ar", group=True,
             desc=("A notice from the Gate-Captain, written with a heavy hand: Hive Champion Khix'ar leads every push "
                   "the hive makes toward the stair. Kill him, and the next push comes leaderless. He's taken three of "
                   "the gate's best already, so this isn't for anyone on their own. The gate wants him dead within the "
                   "week. Signed by Gate-Captain Yrsa Stonebar, Onyxhollow."),
             objectives=[BOSS("Hive Champion Khix'ar", BS, "Kill Hive Champion Khix'ar in the Chitin Reach")],
             accept=("He stands in the middle of the Chitin Reach with his reavers round him. When he screams, the "
                     "swarm comes, so be ready for it."),
             done=("The next push came an hour after he fell, and it fell apart halfway. The gate's had a good day. "
                   "The big pouch is yours.")),
        dict(id="cb_bs_last_water", title="Trouble at the Last Water",
             desc=("Pinned by the Strand's lookout again: the Last Water is the only clean water at the bottom, and "
                   "right now nobody can get near it. The lurkers sit under the surface, the sporelings and tramplers "
                   "crowd its shore, and the resinspitters have come down from the hive to drink. Clear the shore and "
                   "the water carriers can get through. Signed by Lookout Hervi Longstair."),
             objectives=[K("Blindwater Lurker", 4, BS, "Blindwater Lurkers under the Last Water"),
                         K("Lantern Sporeling", 3, BS, "Lantern Sporelings on the shore"),
                         K("Gloomcap Trampler", 3, BS, "Gloomcap Tramplers crowding the water"),
                         K("Hive Resinspitter", 3, BS, "Hive Resinspitters come down to drink")],
             accept=("The Last Water's past the Lantern Wood. Stay back from the edge, because the lurkers can reach "
                     "further than you'd think."),
             done=("The carriers filled every barrel and came back singing, which they shouldn't do on the stair, but "
                   "fine. Marks in the box, from Hervi.")),
        dict(id="cb_bs_castouts", title="The Castouts Are Digging Again",
             desc=("Pinned by the Forgemaster, who'd like his ore back: the castouts in the Diggings have broken into "
                   "the hold's old seams and they're selling what they find. The diggers dig, the slagcallers smelt it "
                   "on the spot and the cutthroats guard the lot. The bats in the Diggings have grown fat on whatever "
                   "the castouts throw away. Break up the work before the seams are empty. Signed by Forgemaster Garrun "
                   "Slagborn, Onyxhollow."),
             objectives=[K("Castout Digger", 4, BS, "Castout Diggers in the Castout Diggings"),
                         K("Castout Slagcaller", 3, BS, "Castout Slagcallers smelting stolen ore"),
                         K("Castout Cutthroat", 3, BS, "Castout Cutthroats guarding the dig"),
                         K("Strand Bat", 3, BS, "Strand Bats feeding round the Diggings")],
             accept=("The Diggings are the pits in the middle of the Strand. Kick their crucibles over while you're "
                     "there, because they're mine."),
             done=("They've stopped digging, and two of my seams are still half full, which is more than I hoped. The "
                   "marks are in the box, from Garrun.")),
        dict(id="cb_bs_basilisk_scales", title="Basilisk Scales",
             desc=("Pinned by Onyxhollow's armourers: an ash dune basilisk's back scale turns a blade better than most "
                   "steel, and the black scorpions' plates are nearly as good. The armourers want enough to face a "
                   "dozen shields for the gate. Bring scales from the basilisks and plates from the scorpions. Any "
                   "board will take them and pay you. Signed for the armourers of Onyxhollow."),
             objectives=[F("cb_bs_scale", 8, "Scales from Ashdune Basilisks and plates from Blacksand Scorpions")],
             items={"cb_bs_scale": ("Ash-Dark Scale", "A thick plate of dark grey scale, rough as pumice on the "
                                    "outside and glassy on the inside.",
                                    ["Ashdune Basilisk", "Blacksand Scorpion"])},
             accept=("They're both on the Ash Dunes. Pry the scales off the shoulders, where they're thickest."),
             done=("That's a dozen shields' worth and a few to spare. The gate's going to look very smart. Your marks "
                   "are in the box.")),
        dict(id="cb_bs_wood_marks", title="Marking the Lantern Wood",
             desc=("Pinned by the Geomancer, who wants a path through the wood that doesn't get anyone lost: the Lantern "
                   "Wood moves, or the caps do, and every map of it's wrong within a week. Somebody should walk through "
                   "it, from the Lantern Wood to the Last Water and back up to the Ash Dunes, and chalk a mark at each. "
                   "Then the carriers can follow the chalk. It's a simple job, if nothing eats you. Signed by Geomancer "
                   "Vigdis Stonesong, Onyxhollow."),
             objectives=[X(BS, "The Lantern Wood", "Chalk a mark in the Lantern Wood"),
                         X(BS, "The Last Water", "Chalk a mark at the Last Water"),
                         X(BS, "The Ash Dunes", "Chalk a mark on the Ash Dunes")],
             accept=("Chalk them high up, where the caps won't grow over them. The wood's sneaky like that."),
             done=("The carriers followed the chalk all the way through and back without getting lost once. Marks in "
                   "the box, from Vigdis.")),
    ],
    [
        dict(id="cb_bs_ashback", title="Wanted: Old Ashback the Basilisk", group=True,
             desc=("A notice from the gate, pinned under a cracked shield: Old Ashback is the biggest basilisk on the "
                   "Strand, and its stare has turned two carters to stone this month. They're standing in the dunes "
                   "still, and their families want them back. The gate wants the beast dead first. Go as a group, "
                   "and keep your eyes down. Signed by Gate-Captain Yrsa Stonebar, Onyxhollow."),
             objectives=[BOSS("Old Ashback the Basilisk", BS, "Kill Old Ashback on the Ash Dunes")],
             accept=("It suns itself in the middle of the Ash Dunes. When it lifts its head, turn your back, because "
                     "that stare's no joke."),
             done=("The two carters woke up an hour after it died, very stiff and very confused. Their families are "
                   "with them now. The big pouch is yours.")),
        dict(id="cb_bs_wood_clear", title="The Wood Is Too Thick",
             desc=("Pinned by the water carriers, who all signed it: the Lantern Wood's grown so thick that the carriers "
                   "can't get through without a fight. The sporelings puff spores in their faces, the tramplers knock "
                   "them flat, the bats bite and the hive's swarmers have started hunting in there too. Clear a path "
                   "and the carriers will go back to carrying. Signed by the water carriers of the Strand."),
             objectives=[K("Lantern Sporeling", 4, BS, "Lantern Sporelings in the Lantern Wood"),
                         K("Gloomcap Trampler", 3, BS, "Gloomcap Tramplers in the Lantern Wood"),
                         K("Strand Bat", 4, BS, "Strand Bats in the Lantern Wood"),
                         K("Hive Swarmer", 3, BS, "Hive Swarmers hunting in the wood")],
             accept=("The wood glows, so it's easy to find. Cover your mouth when the sporelings puff."),
             done=("We went through twice today and only coughed a little. That's as good as the wood gets. Marks in "
                   "the box.")),
        dict(id="cb_bs_royal_cell", title="Near the Royal Cell",
             desc=("Pinned by the Gate-Captain, more worried than usual: the hive's grown thick round the Royal Cell, "
                   "and its biggest reavers stand guard there now. The sandburrowers dig the ground out from under the "
                   "approach and the resinspitters glue whatever's left. The basilisks have moved in to feed on the "
                   "dead. Thin them out so the gate's scouts can watch the Cell. Signed by Gate-Captain Yrsa Stonebar, "
                   "Onyxhollow."),
             objectives=[K("Hive Reaver", 4, BS, "Hive Reavers guarding the Royal Cell"),
                         K("Hive Sandburrower", 3, BS, "Hive Sandburrowers round the Royal Cell"),
                         K("Hive Resinspitter", 3, BS, "Hive Resinspitters at the Royal Cell"),
                         K("Ashdune Basilisk", 3, BS, "Ashdune Basilisks feeding on the Ash Dunes")],
             accept=("The Royal Cell's at the very back of the Reach. Don't go inside, because that's another job "
                     "entirely."),
             done=("My scouts have a ridge to watch from now, and they've already seen something worth seeing. The "
                   "marks are in the box, from Yrsa.")),
        dict(id="cb_bs_resin", title="Hive Resin for the Gate",
             desc=("Pinned by the Forgemaster, who doesn't like asking for anything: the hive's resin sets harder than "
                   "mortar, and the gate's walls need patching before the next push. The resinspitters carry it in a "
                   "sac under the jaw, and the reavers are coated in it. A good few sacks would seal every crack in the "
                   "gate. Bring them to any board. Signed by Forgemaster Garrun Slagborn, Onyxhollow."),
             objectives=[F("cb_bs_resin_sac", 6, "Resin sacs from Hive Resinspitters and Hive Reavers")],
             items={"cb_bs_resin_sac": ("Hive Resin Sac", "A tough little sac of amber resin, warm and sticky, that "
                                        "sets like stone if it's left in the air.",
                                        ["Hive Resinspitter", "Hive Reaver"])},
             accept=("They're all in the Chitin Reach. Keep the sacs closed, or they'll glue your bag shut."),
             done=("The cracks are sealed, and the masons are calling it hive-mortar now, which I'll allow. Marks are "
                   "in the box, from Garrun.")),
        dict(id="cb_bs_dunes_walk", title="The Lookout's Long Walk",
             desc=("Pinned by the lookout, who can see the whole Strand but can't leave her post: something's been "
                   "moving at the far end, and she'd like someone to go and look. Walk to the Ash Dunes, the Chitin "
                   "Reach and the Royal Cell, and come back up the stair to tell her what's moving. She'll know what it "
                   "means. It's probably nothing, but it might not be. Signed by Lookout Hervi Longstair."),
             objectives=[X(BS, "The Ash Dunes", "Look out over the Ash Dunes"),
                         X(BS, "The Chitin Reach", "Look out over the Chitin Reach"),
                         X(BS, "The Royal Cell", "Look out over the Royal Cell")],
             accept=("Go quietly and come back the same way. If you see a lot of dust, that's the hive moving, and "
                     "that's what I need to know."),
             done=("There's dust at the Cell and none at the dunes, so they're gathering, not marching. That's worth "
                   "knowing. Marks are in the box, from Hervi.")),
    ],
])
