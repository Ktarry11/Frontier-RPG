"""
Callboard dailies, batch E: the Ashen Reach, Eastern Plaguelands East and the Fading Firmament
(tools/callboard_content.py has the rules).

Kyle, 3 Dec 2026: a set is "1 elite (rare), 2 kill quests, 1 gather (like...loot from body quests) and 1 other".
Kept off the board: Darrowshire (the Redpaths' story), the Firmament's Wound and Forgewatch, and anything that says
what the sky was or why it's dying.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

# =====================================================================================================================
# THE ASHEN REACH (55-58). The posters: Cinderwharf (Thane Durgan Ashhold, Harbourmaster Skezz Mooringline, Deedkeeper
# Thora Runebrand, Underwriter Nix Brackwhistle, Forgemaster Ulfa Hammerdeep).
# =====================================================================================================================
AR = "The Ashen Reach"

ZONES["ashen_reach"] = dict(name="The Ashen Reach", sets=[
    [
        dict(id="cb_ar_vessira", title="Wanted: Wreck-Captain Vess'ira", group=True,
             desc=("A notice from the Thane's hall, stamped in red wax: Wreck-Captain Vess'ira leads the naga raiders "
                   "on the Scoured Coast, and she's taken four of Cinderwharf's boats this season. The harbour can't "
                   "afford a fifth. The Thane wants her gone. Go as a group, because her raiders fight to the last. "
                   "Signed by Thane Durgan Ashhold, Cinderwharf."),
             objectives=[BOSS("Wreck-Captain Vess'ira", AR, "Kill Wreck-Captain Vess'ira on the Scoured Coast")],
             accept=("She holds the wrecks in the middle of the Scoured Coast. When the tide pulls back, get to high "
                     "ground, because it comes back hard."),
             done=("The raiders scattered without her, and two boats went out this morning without a single raid. "
                   "The big pouch is yours, from the Thane.")),
        dict(id="cb_ar_coast", title="The Scoured Coast",
             desc=("Pinned by the harbourmaster, who's had enough: the coast road from the harbour is crawling. The "
                   "crabs come up out of the surf, the naga raiders strip the wrecks, the steamvent oozes boil up "
                   "through the sand and the gorillas come down out of the tar to see what's going on. Clear the road "
                   "so the carts can run. Signed by Harbourmaster Skezz Mooringline, Cinderwharf."),
             objectives=[K("Scourcoast Crab", 4, AR, "Scourcoast Crabs on the Scoured Coast"),
                         K("Stormscale Naga Raider", 3, AR, "Stormscale Naga Raiders stripping the wrecks"),
                         K("Steamvent Ooze", 3, AR, "Steamvent Oozes boiling up through the sand"),
                         K("Tarfoot Gorilla", 3, AR, "Tarfoot Gorillas down out of the tar")],
             accept=("The coast's south of the harbour. Don't step on the vents, because the oozes come out of "
                     "them."),
             done=("The carts ran the coast road twice today without a scratch. The harbour's happy. Marks in the "
                   "box, from Skezz.")),
        dict(id="cb_ar_flats", title="The Cinder Flats",
             desc=("Pinned by the deedkeeper, who has claims to survey and can't get to them: the Cinder Flats are "
                   "full of things that bite and burn. Fire elementals drift over the scoria, the basilisks sun "
                   "themselves on the rocks, the sulphur raptors hunt in packs and the crag elementals lumber in from "
                   "the Emberdeep side. Thin them so the claims can be walked. Signed by Deedkeeper Thora Runebrand, "
                   "Cinderwharf."),
             objectives=[K("Scoria Fire Elemental", 4, AR, "Scoria Fire Elementals on the Cinder Flats"),
                         K("Ashplain Basilisk", 3, AR, "Ashplain Basilisks on the rocks"),
                         K("Sulphur Raptor", 3, AR, "Sulphur Raptors hunting the Flats"),
                         K("Crag Earth Elemental", 3, AR, "Crag Earth Elementals from the Emberdeep side")],
             accept=("The Flats are in the middle of the Reach. Don't look the basilisks in the eye, whatever you "
                     "do."),
             done=("Three claims walked and staked today. The ledgers are very happy with you. Marks in the box, "
                   "from Thora.")),
        dict(id="cb_ar_vent_glass", title="Vent Glass for the Forge",
             desc=("Pinned by Cinderwharf's forgemaster: the flame spirits at the Emberdeep Approach and the scoria "
                   "elementals on the Flats leave a black glass behind when they go out. It's the best quench the "
                   "forge has ever had. Bring a good few pieces to any board, and the forge will thank you. Signed by "
                   "Forgemaster Ulfa Hammerdeep, Cinderwharf."),
             objectives=[F("cb_ar_vent_glass", 8, "Vent glass from Ventborn Flame Spirits and Scoria Fire Elementals")],
             items={"cb_ar_vent_glass": ("Vent Glass", "A shard of black glass, still warm, with a faint red glow "
                                         "deep in the middle.",
                                         ["Ventborn Flame Spirit", "Scoria Fire Elemental"])},
             accept=("The flame spirits are at the Emberdeep Approach, the elementals on the Flats. Let the glass "
                     "cool before you bag it."),
             done=("Eight pieces, and the quench has never been better. Marks in the box, from Ulfa.")),
        dict(id="cb_ar_claims", title="Walking the Claims",
             desc=("Pinned by the underwriter, who insures every claim in the Reach and trusts none of them: somebody "
                   "should walk out to the Cinder Flats, the Emberdeep Approach and the Scoured Coast and see whether "
                   "the claim stakes are where the ledger says. Nobody trusts a stake they haven't seen. The "
                   "underwriter pays in marks through the board. Signed by Underwriter Nix Brackwhistle, Cinderwharf."),
             objectives=[X(AR, "The Cinder Flats", "Check the claim stakes on the Cinder Flats"),
                         X(AR, "The Emberdeep Approach", "Check the claim stakes at the Emberdeep Approach"),
                         X(AR, "The Scoured Coast", "Check the claim stakes on the Scoured Coast")],
             accept=("Look at the stakes and come back. If one's moved, I want to know who moved it."),
             done=("Two right, one moved ten yards east. Somebody's going to have a very uncomfortable meeting. Marks "
                   "in the box, from Nix.")),
    ],
    [
        dict(id="cb_ar_karrath", title="Wanted: Karrath the Ventlord", group=True,
             desc=("A notice from the forgemaster, scorched at the edges: Karrath the Ventlord rules the Emberdeep "
                   "Approach, and every vent in the Reach answers to him. He's been pushing the flame spirits toward "
                   "the Works. The forge wants him put out. Go as a group, and bring water. Signed by Forgemaster Ulfa "
                   "Hammerdeep, Cinderwharf."),
             objectives=[BOSS("Karrath the Ventlord", AR, "Put out Karrath the Ventlord at the Emberdeep Approach")],
             accept=("He burns at the head of the Approach. When the vents round him flare, step off them."),
             done=("The vents went quiet the moment he went out, and the Works stopped sweating. The big pouch is "
                   "yours, from Ulfa.")),
        dict(id="cb_ar_approach", title="The Emberdeep Approach",
             desc=("Pinned by the Thane's hall: the Approach is the road to the deep seams, and it's not safe to walk. "
                   "Flame spirits rise out of the vents, crag elementals block the road, the young drakes dive at "
                   "anything that shines and the raptors hunt the stragglers. Clear the road so the miners can get "
                   "through. Signed for Thane Durgan Ashhold, Cinderwharf."),
             objectives=[K("Ventborn Flame Spirit", 4, AR, "Ventborn Flame Spirits at the Emberdeep Approach"),
                         K("Crag Earth Elemental", 3, AR, "Crag Earth Elementals on the road"),
                         K("Calderaborn Drake", 3, AR, "Calderaborn Drakes diving at the miners"),
                         K("Sulphur Raptor", 3, AR, "Sulphur Raptors hunting the stragglers")],
             accept=("The Approach is in the north of the Reach. Stay out of the cave itself, because that's another "
                     "job."),
             done=("The miners got through to the deep seams today and came back with full carts. Marks in the "
                   "box.")),
        dict(id="cb_ar_tar", title="The Tar Pits",
             desc=("Pinned by the harbourmaster again: the tar between the coast and the Flats has gone busy. The "
                   "tarfoot gorillas wallow in it, the basilisks lie on the edges, the oozes boil up through it and "
                   "the crabs crawl in from the shore. The harbour needs the tar for its hulls. Clear it so the "
                   "tar-cutters can work. Signed by Harbourmaster Skezz Mooringline, Cinderwharf."),
             objectives=[K("Tarfoot Gorilla", 4, AR, "Tarfoot Gorillas wallowing in the tar"),
                         K("Ashplain Basilisk", 3, AR, "Ashplain Basilisks on the edges"),
                         K("Steamvent Ooze", 3, AR, "Steamvent Oozes boiling up"),
                         K("Scourcoast Crab", 3, AR, "Scourcoast Crabs in from the shore")],
             accept=("The tar's between the coast and the Flats. Don't step in it, because you won't step out."),
             done=("The tar-cutters filled two barrels and nobody got stuck. That's a good day. Marks in the box, from "
                   "Skezz.")),
        dict(id="cb_ar_drake_scales", title="Drake Scales",
             desc=("Pinned by Cinderwharf's armourers: the calderaborn drakes have scales that don't burn, and the crag "
                   "elementals carry slabs of stone that don't crack. The armourers want both for the new heat "
                   "shields. Bring them to any board. Signed for the armourers of Cinderwharf."),
             objectives=[F("cb_ar_scale", 8, "Scales from Calderaborn Drakes and slabs from Crag Earth Elementals")],
             items={"cb_ar_scale": ("Fireproof Scale", "A dark red scale, hot to the touch and hard as iron, that "
                                    "won't blacken in a forge fire.",
                                    ["Calderaborn Drake", "Crag Earth Elemental"])},
             accept=("They're both at the Emberdeep Approach. Wear gloves, because the scales stay hot for hours."),
             done=("Eight scales, and the first heat shield's already on the anvil. Marks in the box.")),
        dict(id="cb_ar_harbour_lights", title="The Harbour Lights",
             desc=("Pinned by the harbourmaster: the harbour keeps lights burning at the Gate, at the Works and out on "
                   "the coast, so the boats can find their way home through the ash. They've all gone out in the last "
                   "ashfall. Somebody should relight them. The boats come in at dusk. Signed by Harbourmaster Skezz "
                   "Mooringline, Cinderwharf."),
             objectives=[X(AR, "Cinderwharf Gate", "Relight the light at Cinderwharf Gate"),
                         X(AR, "The Ashclaim Works", "Relight the light at the Ashclaim Works"),
                         X(AR, "The Scoured Coast", "Relight the light on the Scoured Coast")],
             accept=("Light them from the windward side, or the ash puts them straight out."),
             done=("Every boat came home on the lights tonight. Marks in the box, from Skezz.")),
    ],
    [
        dict(id="cb_ar_scoria", title="Wanted: Old Scoria", group=True,
             desc=("A notice from the deedkeeper, with a burnt hole through the middle: Old Scoria is the biggest fire "
                   "elemental on the Cinder Flats, and it's burned three claims to slag this month. The ledgers can't "
                   "take a fourth. Put it out. Go as a group, and keep moving. Signed by Deedkeeper Thora Runebrand, "
                   "Cinderwharf."),
             objectives=[BOSS("Old Scoria", AR, "Put out Old Scoria on the Cinder Flats")],
             accept=("It drifts over the middle of the Flats. When it swells up, back away, because it's about to "
                     "burst."),
             done=("The Flats are cooler without it, and the claims are safe. The big pouch is yours, from Thora.")),
        dict(id="cb_ar_wilds", title="The Reach's Wild Things",
             desc=("Pinned by the Thane's hall: the beasts of the Reach have got bold since the ash started falling "
                   "heavier. The raptors run the roads, the basilisks lie across them, the gorillas throw rocks from "
                   "the ridges and the drakes dive at the carts. Thin them and the carts can run on time. Signed for "
                   "Thane Durgan Ashhold, Cinderwharf."),
             objectives=[K("Sulphur Raptor", 4, AR, "Sulphur Raptors on the roads"),
                         K("Ashplain Basilisk", 3, AR, "Ashplain Basilisks across the roads"),
                         K("Tarfoot Gorilla", 3, AR, "Tarfoot Gorillas on the ridges"),
                         K("Calderaborn Drake", 3, AR, "Calderaborn Drakes diving at the carts")],
             accept=("They're all over the Reach. The raptors hunt in threes, so when you see one, look for two "
                     "more."),
             done=("Every cart on time today, which has never happened. The Thane wants to know your name. Marks in "
                   "the box.")),
        dict(id="cb_ar_naga", title="The Naga Raiders",
             desc=("Pinned by the underwriter, who's paid out on four boats and won't pay out on a fifth: the naga "
                   "raiders are coming further up the coast every week. The raiders lead, the crabs follow them in, the "
                   "oozes boil up wherever they've churned the sand and the flame spirits drift down from the vents to "
                   "join the fight. Push them back. Signed by Underwriter Nix Brackwhistle, Cinderwharf."),
             objectives=[K("Stormscale Naga Raider", 4, AR, "Stormscale Naga Raiders on the coast"),
                         K("Scourcoast Crab", 3, AR, "Scourcoast Crabs following them in"),
                         K("Steamvent Ooze", 3, AR, "Steamvent Oozes in the churned sand"),
                         K("Ventborn Flame Spirit", 3, AR, "Ventborn Flame Spirits drifting down from the vents")],
             accept=("They're on the Scoured Coast, south of the harbour. Fight them on dry sand, never in the surf."),
             done=("They've pulled back past the second wreck. That's a lot of insurance I don't have to pay. Marks "
                   "in the box, from Nix.")),
        dict(id="cb_ar_naga_pearls", title="Naga Pearls",
             desc=("Pinned by the underwriter again: the naga raiders carry black pearls, and the crabs on the coast "
                   "swallow the ones they drop. The pearls pay for the boats the raiders sank. Bring them to any board, "
                   "and the harbour gets its boats back sooner. Signed by Underwriter Nix Brackwhistle, Cinderwharf."),
             objectives=[F("cb_ar_pearl", 6, "Black pearls from Stormscale Naga Raiders and Scourcoast Crabs")],
             items={"cb_ar_pearl": ("Black Pearl", "A pearl as black as wet ash, with a faint green sheen when it "
                                    "catches the light.",
                                    ["Stormscale Naga Raider", "Scourcoast Crab"])},
             accept=("They're on the Scoured Coast. Check the crabs, because they swallow more than you'd think."),
             done=("Six pearls, and that's half a boat paid for. Marks in the box, from Nix.")),
        dict(id="cb_ar_works_rounds", title="The Works' Rounds",
             desc=("Pinned by the forgemaster: the Ashclaim Works keeps watchmen on the roads out to the Flats and the "
                   "Approach, and they need their rounds walked while the watch is short. Go to the Works, then out to "
                   "the Flats and the Approach, and see that nothing's moved. The forgemaster's too busy to go "
                   "herself. Signed by Forgemaster Ulfa Hammerdeep, Cinderwharf."),
             objectives=[X(AR, "The Ashclaim Works", "Start the rounds at the Ashclaim Works"),
                         X(AR, "The Cinder Flats", "Walk the rounds out to the Cinder Flats"),
                         X(AR, "The Emberdeep Approach", "Walk the rounds out to the Emberdeep Approach")],
             accept=("Walk them the way the watch does, and wave at the Works when you're done."),
             done=("Nothing moved, which is how I like it. Marks in the box, from Ulfa.")),
    ],
])

# =====================================================================================================================
# EASTERN PLAGUELANDS EAST (56-59). The posters: Light's Hope Chapel (Commander Eligor Dawnbringer, Lightwarden Ysolde
# Carrow, Ser Roland Ashcombe, Ranger Faelis Dawnreach, Archmage Lysander Hale, Sergeant Marisol Reyes).
# =====================================================================================================================
EE = "Eastern Plaguelands East"

ZONES["eastern_plaguelands_east"] = dict(name="Eastern Plaguelands East", sets=[
    [
        dict(id="cb_ee_varenne", title="Wanted: Abbot Varenne", group=True,
             desc=("A notice from Light's Hope, sealed by the commander: Abbot Varenne leads the Scarlets at Tyr's Hand, "
                   "and he's sent his crusaders against the Chapel's patrols three times this month. The Chapel has "
                   "enough enemies without the Scarlets. The commander wants the abbot stopped. Go as a group, because "
                   "his whole abbey fights for him. Signed by Commander Eligor Dawnbringer, Light's Hope Chapel."),
             objectives=[BOSS("Abbot Varenne", EE, "Defeat Abbot Varenne at Tyr's Hand")],
             accept=("He holds the abbey square at Tyr's Hand. His marksmen cover him, so take them first."),
             done=("The crusaders pulled back inside the walls, and the patrols came home whole. The big pouch is "
                   "yours, from the commander.")),
        dict(id="cb_ee_tyrs_hand", title="Tyr's Hand",
             desc=("Pinned by the Chapel's knight: the Scarlets at Tyr's Hand patrol the road outside their walls, and "
                   "they don't care who they catch. Crusaders hold the gates, abbots bless them, marksmen shoot from "
                   "the walls and the houndmasters run their dogs along the road. Thin them so the Chapel's carts can "
                   "pass. Signed by Ser Roland Ashcombe, Light's Hope Chapel."),
             objectives=[K("Tyr's Hand Crusader", 4, EE, "Tyr's Hand Crusaders at the gates"),
                         K("Tyr's Hand Abbot", 3, EE, "Tyr's Hand Abbots blessing the crusaders"),
                         K("Tyr's Hand Marksman", 3, EE, "Tyr's Hand Marksmen on the walls"),
                         K("Tyr's Hand Houndmaster", 3, EE, "Tyr's Hand Houndmasters on the road")],
             accept=("Tyr's Hand is in the south-east. The abbots heal, so silence them first."),
             done=("The carts passed Tyr's Hand twice today, and nobody fired a shot. Marks in the box, from "
                   "Roland.")),
        dict(id="cb_ee_scar", title="The Pestilent Scar",
             desc=("Pinned by the Archmage at the Chapel: the Pestilent Scar is spreading, and the things that walk out "
                   "of it are getting bigger. Bone constructs stride across it, plague-rotted bears wander out of it, "
                   "the carrion bats swarm over it and the blighted warhorses run wild round its edges. Thin them so "
                   "the Archmage can measure the Scar. Signed by Archmage Lysander Hale, Light's Hope Chapel."),
             objectives=[K("Scar Bone Construct", 4, EE, "Scar Bone Constructs on the Pestilent Scar"),
                         K("Plague-Rotted Bear", 3, EE, "Plague-Rotted Bears wandering out of the Scar"),
                         K("Carrion Bat", 3, EE, "Carrion Bats swarming over the Scar"),
                         K("Blighted Warhorse", 3, EE, "Blighted Warhorses round the Scar's edges")],
             accept=("The Scar's in the middle of the map. Don't go down the mines, because that's another job."),
             done=("I measured the Scar's edge this afternoon, and it hasn't moved since last week, which is good news. "
                   "Marks in the box, from Lysander.")),
        dict(id="cb_ee_scourgestone", title="Bone Shards for the Archmage",
             desc=("Pinned by the Archmage again: the bone constructs from the Scar carry shards of the plague's own "
                   "bone, and the plague-rotted bears carry splinters of it in their hides. The Archmage turns them "
                   "into wards for the Chapel's walls. Bring a good few to any board. Signed by Archmage Lysander Hale, "
                   "Light's Hope Chapel."),
             objectives=[F("cb_ee_bone_shard", 8, "Bone shards from Scar Bone Constructs and Plague-Rotted Bears")],
             items={"cb_ee_bone_shard": ("Plague Bone Shard", "A shard of dark grey bone, cold as ice, which the "
                                         "Light turns white when it's blessed.",
                                         ["Scar Bone Construct", "Plague-Rotted Bear"])},
             accept=("They're all round the Pestilent Scar. Carry them wrapped, and don't let them touch your skin."),
             done=("Eight shards, and the Chapel's walls have four new wards tonight. Marks in the box, from "
                   "Lysander.")),
        dict(id="cb_ee_patrol", title="The Eastern Patrol",
             desc=("Pinned by the Chapel's sergeant, who's short of volunteers: the eastern patrol runs from Light's "
                   "Hope Gate to Crown Guard Tower and on to Blackwood Lake, and it's been two days since anyone walked "
                   "it. Somebody should walk it and see what's changed. The sergeant would go, but she's got a yard "
                   "full of recruits. Signed by Sergeant Marisol Reyes, Light's Hope Chapel."),
             objectives=[X(EE, "Light's Hope Gate", "Start the patrol at Light's Hope Gate"),
                         X(EE, "Crown Guard Tower", "Walk the patrol to Crown Guard Tower"),
                         X(EE, "Blackwood Lake", "Walk the patrol to Blackwood Lake")],
             accept=("Walk it the way the patrol does. If anything's on fire, come back quicker."),
             done=("Nothing on fire, and the tower's still standing, which is all I wanted. Marks in the box, from Marisol.")),
    ],
    [
        dict(id="cb_ee_zulmashar", title="Wanted: Zul'Mashar the Last", group=True,
             desc=("A notice from the Chapel's ranger: Zul'Mashar the Last leads what's left of the Mossflayer trolls, "
                   "and he's taken to raiding the Chapel's foragers. The ranger wants him stopped before he takes "
                   "anyone else. Go as a group, because the whole of Zul'Mashar fights for him. Signed by Ranger Faelis "
                   "Dawnreach, Light's Hope Chapel."),
             objectives=[BOSS("Zul'Mashar the Last", EE, "Defeat Zul'Mashar the Last at Zul'Mashar")],
             accept=("He holds the top of Zul'Mashar, in the north-east. His shadowhunters hex anyone in reach, so "
                     "stay spread."),
             done=("The raids stopped, and the foragers came home with full baskets. The big pouch is yours, from "
                   "Faelis.")),
        dict(id="cb_ee_mossflayers", title="The Mossflayers",
             desc=("Pinned by the Chapel's ranger again: the Mossflayer trolls at Zul'Mashar have started coming down "
                   "into the woods, and they don't come down friendly. Warriors lead the raids, shadowhunters hex from "
                   "the trees, scouts watch the paths and the carrion bats follow them for the leftovers. Push them back "
                   "up the hill. Signed by Ranger Faelis Dawnreach, Light's Hope Chapel."),
             objectives=[K("Mossflayer Warrior", 4, EE, "Mossflayer Warriors at Zul'Mashar"),
                         K("Mossflayer Shadowhunter", 3, EE, "Mossflayer Shadowhunters in the trees"),
                         K("Mossflayer Scout", 3, EE, "Mossflayer Scouts on the paths"),
                         K("Carrion Bat", 3, EE, "Carrion Bats following the raids")],
             accept=("Zul'Mashar's in the north-east. The scouts run for help, so don't let them run."),
             done=("They've gone back up the hill, and the woods are quiet. Marks in the box, from Faelis.")),
        dict(id="cb_ee_lake", title="Blackwood Lake",
             desc=("Pinned by the Lightwarden: Blackwood Lake has dead in it, and they walk out at night. The drowned "
                   "crawl up the banks, the snapjaws lie in the shallows, the carrion bats skim the water and the "
                   "blighted warhorses come down to drink. Clear the shore so the Lightwarden can bless the water. "
                   "Signed by Lightwarden Ysolde Carrow, Light's Hope Chapel."),
             objectives=[K("Blackwood Drowned", 4, EE, "Blackwood Drowned on the banks"),
                         K("Blackwood Snapjaw", 3, EE, "Blackwood Snapjaws in the shallows"),
                         K("Carrion Bat", 3, EE, "Carrion Bats over the water"),
                         K("Blighted Warhorse", 3, EE, "Blighted Warhorses come to drink")],
             accept=("The lake's in the middle of the map. Stay on the bank, because the drowned pull."),
             done=("I blessed the water at dusk, and nothing came out of it tonight. Marks in the box, from "
                   "Ysolde.")),
        dict(id="cb_ee_ranger_badges", title="The Lost Rangers",
             desc=("Pinned by the Chapel's ranger, in a slow careful hand: the restless rangers at Quel'Lithien Lodge "
                   "were the lodge's own once, and they still wear their badges. The ranger would like the badges "
                   "back, so their names go on the Chapel's wall. The carrion bats round the lodge carry a few they've stolen too. "
                   "Bring them to any board. Signed by Ranger Faelis Dawnreach, Light's Hope Chapel."),
             objectives=[F("cb_ee_badge", 6, "Ranger badges from Restless Lodge Rangers and Carrion Bats")],
             items={"cb_ee_badge": ("Tarnished Ranger Badge", "A small silver leaf on a pin, tarnished black, with "
                                    "a name scratched on the back.",
                                    ["Restless Lodge Ranger", "Carrion Bat"])},
             accept=("The lodge is in the north. Put the rangers to rest gently, because they were good people."),
             done=("Six badges, and six names on the wall. Thank you. Marks in the box, from Faelis.")),
        dict(id="cb_ee_lodge_watch", title="The Ranger's Rounds",
             desc=("Pinned by the Chapel's ranger again: the ranger keeps watch posts at Quel'Lithien Lodge, at "
                   "Zul'Mashar's foot and on the edge of the Pestilent Scar, and none of them has signalled in two "
                   "days. Somebody should go to each and check. The ranger's needed at the Chapel. Signed by Ranger "
                   "Faelis Dawnreach, Light's Hope Chapel."),
             objectives=[X(EE, "Quel'Lithien Lodge", "Check the watch post at Quel'Lithien Lodge"),
                         X(EE, "Zul'Mashar", "Check the watch post at Zul'Mashar's foot"),
                         X(EE, "The Pestilent Scar", "Check the watch post at the Pestilent Scar")],
             accept=("Go to each and look for the ranger's mark. If it's gone, the post's gone."),
             done=("All three marks still there. The rangers are just short of signal powder, which I can fix. Marks "
                   "in the box.")),
    ],
    [
        dict(id="cb_ee_drowner", title="Wanted: The Blackwood Drowner", group=True,
             desc=("A notice from the Lightwarden, written in the Chapel's blue ink: the Blackwood Drowner is the thing "
                   "at the bottom of the lake that pulls the drowned under and sends them back out. Two of the Chapel's "
                   "volunteers went into the water after it. The Lightwarden wants it destroyed. Go as a group, and "
                   "don't go in the water. Signed by Lightwarden Ysolde Carrow, Light's Hope Chapel."),
             objectives=[BOSS("The Blackwood Drowner", EE, "Destroy the Blackwood Drowner at Blackwood Lake")],
             accept=("It rises in the middle of the lake when someone's near the shore. Stay on the bank and make it "
                     "come to you."),
             done=("It's gone, and our two volunteers came up out of the water and lay still. We buried them today. "
                   "The big pouch is yours.")),
        dict(id="cb_ee_crown_guard", title="Round Crown Guard Tower",
             desc=("Pinned by the Chapel's captain: Crown Guard Tower is where the Chapel's carts rest on the long road, "
                   "and the ground round it has gone bad. Blighted warhorses run wild, carrion bats roost in the tower, "
                   "plague-rotted bears come in from the trees and the bone constructs from the Scar wander over. Clear "
                   "it so the carts can stop safely. Signed by Captain Joss Varden, Light's Hope Chapel."),
             objectives=[K("Blighted Warhorse", 4, EE, "Blighted Warhorses round Crown Guard Tower"),
                         K("Carrion Bat", 3, EE, "Carrion Bats roosting in the tower"),
                         K("Plague-Rotted Bear", 3, EE, "Plague-Rotted Bears in from the trees"),
                         K("Scar Bone Construct", 3, EE, "Scar Bone Constructs wandering over")],
             accept=("The tower's in the west of the map. The warhorses charge in a line, so step aside."),
             done=("The carts rested at the tower tonight, and nobody lost a horse. Marks in the box, from Joss.")),
        dict(id="cb_ee_scarlet_road", title="The Scarlet Road",
             desc=("Pinned by the Chapel's knight again: the Scarlets have started patrolling north of Tyr's Hand, and "
                   "they're stopping the Chapel's carts. Crusaders ride the road, marksmen watch from the hills, "
                   "houndmasters set their dogs on anyone who runs and the warhorses they've lost run wild alongside. "
                   "Push them back to their walls. Signed by Ser Roland Ashcombe, Light's Hope Chapel."),
             objectives=[K("Tyr's Hand Crusader", 4, EE, "Tyr's Hand Crusaders on the road"),
                         K("Tyr's Hand Marksman", 3, EE, "Tyr's Hand Marksmen on the hills"),
                         K("Tyr's Hand Houndmaster", 3, EE, "Tyr's Hand Houndmasters with their dogs"),
                         K("Blighted Warhorse", 3, EE, "Blighted Warhorses running wild")],
             accept=("They're on the road north of Tyr's Hand. The dogs come first, so be ready for them."),
             done=("They've gone back behind their walls, and the carts ran clear all day. Marks in the box, from "
                   "Roland.")),
        dict(id="cb_ee_scarlet_seals", title="Scarlet Seals",
             desc=("Pinned by the Chapel's commander: the Scarlet abbots carry sealed letters from somewhere further "
                   "east, and the crusaders carry the copies. The commander wants them. If the Scarlets are planning "
                   "something, the Chapel needs to know before they do it. Bring them to any board. Signed by Commander "
                   "Eligor Dawnbringer, Light's Hope Chapel."),
             objectives=[F("cb_ee_seal", 6, "Sealed letters from Tyr's Hand Abbots and Tyr's Hand Crusaders")],
             items={"cb_ee_seal": ("Scarlet Sealed Letter", "A letter folded tight and sealed in red wax with a "
                                   "flame, the paper thin and good.",
                                   ["Tyr's Hand Abbot", "Tyr's Hand Crusader"])},
             accept=("They're at Tyr's Hand. Don't break the seals, because the commander wants to."),
             done=("Six letters, every seal whole. The commander's been reading them since noon. Marks in the box.")),
        dict(id="cb_ee_wards", title="Setting the Wards",
             desc=("Pinned by the Archmage: the Chapel sets wards on the edges of the worst ground to slow the plague's "
                   "spread, and three of them need setting again, at the Pestilent Scar, at Blackwood Lake and at Tyr's "
                   "Hand's outer wall. Somebody should carry the ward-stones out and set them. The Archmage has made "
                   "the stones already. Signed by Archmage Lysander Hale, Light's Hope Chapel."),
             objectives=[X(EE, "The Pestilent Scar", "Set the ward at the Pestilent Scar"),
                         X(EE, "Blackwood Lake", "Set the ward at Blackwood Lake"),
                         X(EE, "Tyr's Hand", "Set the ward at Tyr's Hand's outer wall")],
             accept=("Set each stone flat on the ground, face up. The ward does the rest."),
             done=("All three wards are holding, and I can feel them from the Chapel. Marks in the box, from "
                   "Lysander.")),
    ],
])

# =====================================================================================================================
# THE FADING FIRMAMENT (57-60). The posters: Lastlight (Magistrate Ilse Varrow, Skiffmaster Dorran Vale, Scholar Rhun
# Adaire, Archivist Theodora Quell, Magister Orla Thessan), Warden Kael Ostry on the road and Gardener Yllen Moss.
# =====================================================================================================================
FF = "The Fading Firmament"

ZONES["fading_firmament"] = dict(name="The Fading Firmament", sets=[
    [
        dict(id="cb_ff_varek_toll", title="Wanted: Siegemaster Varek Toll", group=True,
             desc=("A notice from Lastlight's magistrate, pinned with a shell splinter: Siegemaster Varek Toll runs the "
                   "Ascendancy's Siege Line, and his guns have been walking closer to Lastlight every night. The "
                   "magistrate wants him gone before they reach the town. Go as a group, because the whole Siege Line "
                   "will turn on you. Signed by Magistrate Ilse Varrow, Lastlight."),
             objectives=[BOSS("Siegemaster Varek Toll", FF, "Kill Siegemaster Varek Toll on the Siege Line")],
             accept=("He stands behind the guns in the middle of the Siege Line. His lancers come at you first, so be "
                     "ready for them."),
             done=("The guns went quiet, and Lastlight slept through the night. The big pouch is yours, from Ilse.")),
        dict(id="cb_ff_siege_line", title="The Siege Line",
             desc=("Pinned by the road warden, who walks closer to the guns than anyone should: the Siege Line's "
                   "creeping forward. Legionaries dig in, artillerists work the guns, the vanguard lancers fly over and "
                   "the bombardier constructs drop charges on anyone in the open. Hurt them, and the line stops "
                   "creeping for a day. Signed by Warden Kael Ostry, the Firmament road."),
             objectives=[K("Siege Legionary", 4, FF, "Siege Legionaries digging in"),
                         K("Siege Artillerist", 3, FF, "Siege Artillerists at the guns"),
                         K("Vanguard Sky Lancer", 3, FF, "Vanguard Sky Lancers over the Siege Line"),
                         K("Bombardier Construct", 3, FF, "Bombardier Constructs dropping charges")],
             accept=("The Siege Line's east of Lastlight. Keep moving under the bombardiers."),
             done=("The line didn't move tonight. That's the first night in a week. Marks in the box, from Kael.")),
        dict(id="cb_ff_coldforges", title="The Coldforges",
             desc=("Pinned by the Lastlight scholar who studies the forges: the Ascendancy's stripping the Coldforges "
                   "for parts. Salvagers carry off anything that shines, cold slag golems stomp round the dead fires, "
                   "salvage drones fly the parts away and the dusk kestrels nest in the empty chimneys. Stop the "
                   "stripping so the scholar can study what's left. Signed by Scholar Rhun Adaire, Lastlight."),
             objectives=[K("Ascendancy Salvager", 4, FF, "Ascendancy Salvagers at the Coldforges"),
                         K("Cold Slag Golem", 3, FF, "Cold Slag Golems round the dead fires"),
                         K("Salvage Drone", 3, FF, "Salvage Drones flying the parts away"),
                         K("Dusk Kestrel", 3, FF, "Dusk Kestrels in the empty chimneys")],
             accept=("The Coldforges are in the north. The drones run when they're hit, so finish them quickly."),
             done=("They've stopped stripping for now, and I got a whole day in the forges. Marks in the box, from "
                   "Rhun.")),
        dict(id="cb_ff_garden_seeds", title="Seeds from the Greyfall Gardens",
             desc=("Pinned by the gardener, who keeps the last green growing: the moths in the Greyfall Gardens carry "
                   "seeds in their fur, and the pale stags carry them in their coats. The gardener wants every seed "
                   "that's still alive. They might grow, given the chance. Bring them to any board. Signed by Gardener "
                   "Yllen Moss."),
             objectives=[F("cb_ff_seed", 8, "Living seeds from Greyfall Moths and Pale Stags")],
             items={"cb_ff_seed": ("Living Seed", "A tiny grey seed with the faintest green at its tip, which is "
                                   "more than most seeds up here can say.",
                                   ["Greyfall Moth", "Pale Stag"])},
             accept=("They're all in the Greyfall Gardens. Shake the seeds loose gently, because they're tired."),
             done=("Eight seeds, and two of them sprouted the moment they touched soil. That's hope, of a sort. Marks "
                   "in the box, from Yllen.")),
        dict(id="cb_ff_lamps", title="The Lamps of Lastlight",
             desc=("Pinned by the town's lamplighter: Lastlight keeps lamps burning on the roads out of town, so anyone "
                   "coming home can find the way. The lamps at the Road's End, the Emptied Quarter and the Greyfall "
                   "Gardens have gone out. Somebody should relight them. It's what Lastlight does. Signed for the "
                   "lamplighters of Lastlight."),
             objectives=[X(FF, "The Road's End", "Relight the lamp at the Road's End"),
                         X(FF, "The Emptied Quarter", "Relight the lamp at the Emptied Quarter"),
                         X(FF, "The Greyfall Gardens", "Relight the lamp at the Greyfall Gardens")],
             accept=("Light them and leave them. They'll burn till morning."),
             done=("All three lamps burning, and two skiffs came home by them tonight. Marks in the box.")),
    ],
    [
        dict(id="cb_ff_dask_corrow", title="Wanted: Foreman Dask Corrow", group=True,
             desc=("A notice from the Lastlight scholar, written in a hurry: Foreman Dask Corrow runs the Ascendancy's "
                   "salvage at the Coldforges, and he's ordered the old forge-heart cut out and carried off. If it "
                   "goes, the forges are gone for good. The scholar wants him stopped. Go as a group, because his "
                   "salvagers fight for their pay. Signed by Scholar Rhun Adaire, Lastlight."),
             objectives=[BOSS("Foreman Dask Corrow", FF, "Stop Foreman Dask Corrow at the Coldforges")],
             accept=("He oversees the work in the middle of the Coldforges. His golems guard him, so break them "
                     "first."),
             done=("The forge-heart's still where it belongs, and his crews have gone home. The big pouch is yours, "
                   "from Rhun.")),
        dict(id="cb_ff_quarter", title="The Emptied Quarter",
             desc=("Pinned by the magistrate: the Emptied Quarter was a neighbourhood once, and the Ascendancy's "
                   "scavengers are picking it clean. The quarter's old sentinels still guard the empty streets, the "
                   "crawlers nest in the cellars, the scavengers loot whatever's left and the fading wisps drift "
                   "through the windows. Clear it so Lastlight's salvagers can take what's theirs first. Signed by "
                   "Magistrate Ilse Varrow, Lastlight."),
             objectives=[K("Ascendancy Scavenger", 4, FF, "Ascendancy Scavengers in the Emptied Quarter"),
                         K("Quarter Sentinel", 3, FF, "Quarter Sentinels on the empty streets"),
                         K("Quarter Crawler", 3, FF, "Quarter Crawlers in the cellars"),
                         K("Fading Wisp", 3, FF, "Fading Wisps drifting through the windows")],
             accept=("The Quarter's west of Lastlight. The sentinels don't know the city's gone, so don't blame "
                     "them."),
             done=("Our salvagers got there first today, and they came back with a cart of good things. Marks in the "
                   "box, from Ilse.")),
        dict(id="cb_ff_breaking", title="The Breaking",
             desc=("Pinned by the skiffmaster, who flies over the Breaking every day: the islands at the Breaking are "
                   "coming apart, and the things there are getting in the skiffs' way. Unmoored stones drift into the "
                   "flight paths, hollow storms blow the skiffs off course, drift eels coil round the hulls and the "
                   "dusk kestrels dive at the pilots. Thin them so the skiffs can fly. Signed by Skiffmaster Dorran "
                   "Vale, Lastlight."),
             objectives=[K("Unmoored Stone", 4, FF, "Unmoored Stones in the flight paths"),
                         K("Hollow Storm", 3, FF, "Hollow Storms at the Breaking"),
                         K("Drift Eel", 3, FF, "Drift Eels round the hulls"),
                         K("Dusk Kestrel", 3, FF, "Dusk Kestrels diving at the pilots")],
             accept=("The Breaking's in the south. Watch your footing, because some of the ground's moving."),
             done=("Every skiff flew the Breaking today and came home. Marks in the box, from Dorran.")),
        dict(id="cb_ff_forge_cinders", title="Forge Cinders",
             desc=("Pinned by the Lastlight scholar again: the waking forge-guardians at the Threefold Forge carry "
                   "cinders from fires that went out long ago, and the hearth-bound storms carry them too. The scholar "
                   "thinks the cinders could light a forge again. Bring them to any board. Signed by Scholar Rhun "
                   "Adaire, Lastlight."),
             objectives=[F("cb_ff_cinder", 6, "Old cinders from Waking Forge-Guardians and Hearth-Bound Storms")],
             items={"cb_ff_cinder": ("Old Forge Cinder", "A cinder the size of a thumb, cold on the outside and "
                                     "faintly warm at its heart.",
                                     ["Waking Forge-Guardian", "Hearth-Bound Storm"])},
             accept=("They're at the Threefold Forge. Carry the cinders in a tin, because they still remember being "
                     "fire."),
             done=("Six cinders, and one of them caught when I blew on it. Just for a moment, but it caught. Marks "
                   "in the box, from Rhun.")),
        dict(id="cb_ff_archive_errand", title="The Archivist's Errand",
             desc=("Pinned by the archivist from the House of Long Memory: the House wants the names of the places "
                   "that are left written down before they're gone. Somebody should walk to the Coldforges, the Dead "
                   "Engines and the Last Green, and come back and tell the archivist what's still standing. She'll "
                   "write it all down. Signed by Archivist Theodora Quell, the House of Long Memory."),
             objectives=[X(FF, "The Coldforges", "See what still stands at the Coldforges"),
                         X(FF, "The Dead Engines", "See what still stands at the Dead Engines"),
                         X(FF, "The Last Green", "See what still stands at the Last Green")],
             accept=("Look at everything, and remember it. I'll want details."),
             done=("Three more pages in the book, and none of them blank. Thank you. Marks in the box, from "
                   "Theodora.")),
    ],
    [
        dict(id="cb_ff_driftmother", title="Wanted: Old Driftmother", group=True,
             desc=("A notice from the skiffmaster, with a sketch of a very large eel: Old Driftmother is the eel that "
                   "lives in the Breaking, and she's started pulling skiffs down. Three pilots have had to jump this "
                   "month. The skiffmaster wants her gone. Go as a group, because she's bigger than any skiff. Signed "
                   "by Skiffmaster Dorran Vale, Lastlight."),
             objectives=[BOSS("Old Driftmother", FF, "Kill Old Driftmother at the Breaking")],
             accept=("She coils in the middle of the Breaking. When she wraps round a stone, get off it."),
             done=("The skiffs flew the Breaking without a scratch today. The pilots are buying. The big pouch is "
                   "yours, from Dorran.")),
        dict(id="cb_ff_engines", title="The Dead Engines",
             desc=("Pinned by the Lastlight scholar: the Dead Engines are waking up wrong. Dead-crystal golems walk off "
                   "their mounts, the broken constructs stagger about, the void-touched drifters float round the "
                   "engines and the fading wisps drift in to watch. Thin them so the scholar can look at the engines "
                   "without being knocked over. Signed by Scholar Rhun Adaire, Lastlight."),
             objectives=[K("Dead-Crystal Golem", 4, FF, "Dead-Crystal Golems at the Dead Engines"),
                         K("Broken Construct", 3, FF, "Broken Constructs staggering about"),
                         K("Void-Touched Drifter", 3, FF, "Void-Touched Drifters round the engines"),
                         K("Fading Wisp", 3, FF, "Fading Wisps drifting in")],
             accept=("The Dead Engines are in the middle of the Firmament. The golems are slow, so take the drifters "
                     "first."),
             done=("I spent the whole afternoon with the engines and nothing knocked me over. Marks in the box, from "
                   "Rhun.")),
        dict(id="cb_ff_gardens", title="The Greyfall Gardens",
             desc=("Pinned by the gardener: the Greyfall Gardens are dying, and what's left in them has gone strange. "
                   "The moths eat the last leaves, the ash puffballs smother anything green, the pale stags trample the "
                   "beds and the greenwatch sprites from the Last Green have started fighting everyone. Thin them so the "
                   "gardener can save what's left. Signed by Gardener Yllen Moss."),
             objectives=[K("Greyfall Moth", 4, FF, "Greyfall Moths eating the last leaves"),
                         K("Ash Puffball", 3, FF, "Ash Puffballs smothering the beds"),
                         K("Pale Stag", 3, FF, "Pale Stags trampling the Gardens"),
                         K("Greenwatch Sprite", 3, FF, "Greenwatch Sprites at the Last Green")],
             accept=("The Gardens are north of Lastlight. Mind where you step, because some of the beds are still "
                     "growing."),
             done=("I saved two beds today, and one of them has a flower on it. Marks in the box, from Yllen.")),
        dict(id="cb_ff_column_orders", title="Orders from the Column",
             desc=("Pinned by the magistrate: the Ascendancy's column at the Road's End carries orders from the "
                   "Moorage, and the storm callers carry the copies. The magistrate wants to know what's coming for "
                   "Lastlight before it comes. Bring the orders to any board. Signed by Magistrate Ilse Varrow, "
                   "Lastlight."),
             objectives=[F("cb_ff_orders", 6, "Sealed orders from Column Legionaries and Column Storm Callers")],
             items={"cb_ff_orders": ("Column Orders", "A slim sealed tube of brass, holding a single page of orders "
                                     "in a tidy Ascendancy hand.",
                                     ["Column Legionary", "Column Storm Caller"])},
             accept=("They're at the Road's End, east of town. Don't open the tubes, because some of them are "
                     "trapped."),
             done=("Six sets of orders, and we know where they're going next. Lastlight will be ready. Marks in the "
                   "box, from Ilse.")),
        dict(id="cb_ff_road_watch", title="The Road Warden's Rounds",
             desc=("Pinned by the road warden: the warden keeps markers on the Firmament road so the skiffs and the "
                   "walkers know which way is safe, and three of them need checking, at the Siege Line, the Road's End "
                   "and the Threefold Forge. Somebody should walk to each and see they're still pointing the right way. "
                   "The warden's needed at the gate. Signed by Warden Kael Ostry, the Firmament road."),
             objectives=[X(FF, "The Siege Line", "Check the road marker at the Siege Line"),
                         X(FF, "The Road's End", "Check the road marker at the Road's End"),
                         X(FF, "The Threefold Forge", "Check the road marker at the Threefold Forge")],
             accept=("If a marker's been turned, turn it back. If it's gone, tell me where it was."),
             done=("Two right, one turned the wrong way. Somebody did that on purpose. Marks in the box, from "
                   "Kael.")),
    ],
])
