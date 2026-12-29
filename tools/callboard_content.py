"""
Callboards: the writing (world/callboard.py has Kyle's rules; tools/build_callboard.py builds and checks it).

ZONES[key] = dict(name, sets=[[daily x5] x3]). Each set is one group quest (a named boss of the zone's open ground,
the board's "elite") and four others: a kill notice over four or five kinds of enemy across the zone's subzones, a
gathering notice from several kinds, and "go here" runs. A daily:
    dict(id, title, desc, accept, done, objectives, items={item_id: (name, description, [creature, ...])})
A notice is written by whoever pinned it, in their own voice, and signed; the done text is the note they leave on the
board for whoever did it. Every daily is level 60 (the boards are for level 60s).

CRAFT_NOTICES and DUNGEON_NOTICES are the patterns the builder fills for the crafting and dungeon tabs, with the
recipe or dungeon in them; there are several of each so the board doesn't read as one template.
"""

ZONES = {}


def K(target, count, zone, label, alt=None):
    o = {"type": "kill", "target": target, "count": count, "zone": zone, "label": label}
    if alt:
        o["alt_targets"] = list(alt)
    return o


def X(zone, sub, label):
    return {"type": "explore", "target": zone, "sub": sub, "radius": 8, "count": 1, "label": label}


def F(item, count, label):
    return {"type": "fetch", "target": item, "count": count, "label": label}


def BOSS(target, zone, label):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone, "label": label}


def FIGHT(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}

# =====================================================================================================================
# AZSHARA, three maps, fifteen each. The posters: Talrendis Landing (orc and blood elf salvagers, Commander Rokhar,
# Cartmaster Grubba, Surveyor Pell Quickwire, Harbour-Hand Zelka, Engineer Tazzik Brightfuse, Pilot Nizzle Cogwater),
# Timbermaw Hold (Gorn Two-Fires, Warden Ursok Deepfur, Forager Hollow-Paw) and the Sunreach Conclave (Magister
# Elathir, Archivist Lyrenne Dawnmantle, Scout Valeen Sunstrider).
# =====================================================================================================================
WA, CA, EA = "West Azshara", "Central Azshara", "East Azshara"

ZONES["west_azshara"] = dict(name="West Azshara", sets=[
    [
        dict(id="cb_wa_western_woods", title="The Western Woods Are Too Busy",
             desc=("Pinned at the top of the board in a big square orc hand: the salvage carts out of Talrendis Landing "
                   "can't get from Ursolan to the shrine without something jumping on the mules. Wolves come down off the "
                   "ridges, the hippogryphs dive at anything shiny, and the treants round the Shadowsong Shrine have started "
                   "walking into the road. Past the monument the Ravencrest shades follow the carts, and the Haldarr satyrs "
                   "pick off whatever's left. Signed, Cartmaster Grubba, Talrendis Landing."),
             objectives=[K("Autumn Timber Wolf", 4, WA, "Autumn Timber Wolves on the Ursolan road"),
                         K("Cliff Hippogryph", 3, WA, "Cliff Hippogryphs at Ursolan"),
                         K("Autumn Treant", 3, WA, "Autumn Treants round the Shadowsong Shrine"),
                         K("Ravencrest Shade", 3, WA, "Ravencrest Shades at the monument"),
                         K("Haldarr Rogue", 3, WA, "Haldarr satyrs at their encampment", alt=["Haldarr Trickster"])],
             accept=("Start at Ursolan and work east along the cart road, then the shrine, the monument and the Haldarr "
                     "camp. You don't have to clear the woods, only teach them the road isn't theirs."),
             done=("Three carts got through this morning without losing a mule, and one of the drivers sang the whole "
                   "way, which nobody asked for. Marks are in the box under the board, from Grubba.")),
        dict(id="cb_wa_shrine_lights", title="Are the Old Lights Still Lit?",
             desc=("Scratched on bark by a furbolg's claws, with a careful Common translation underneath: the Timbermaw "
                   "keep three old lights burning in the west, at the Shadowsong Shrine, at the Ravencrest Monument and on "
                   "the ridge above Ursolan. They were night-elf lights once, and the Timbermaw have tended them since the "
                   "elves stopped coming. Nobody from the Hold has been out to them this week. Signed by Gorn Two-Fires, "
                   "Timbermaw Hold."),
             objectives=[X(WA, "Shadowsong Shrine", "Check the light at the Shadowsong Shrine"),
                         X(WA, "Ravencrest Monument", "Check the light at the Ravencrest Monument"),
                         X(WA, "Ursolan", "Check the light on the ridge above Ursolan")],
             accept=("Just look, nothing else. Don't fix, don't move, don't take. If a light is out, say so, and the Hold will send "
                     "somebody with oil and a blessing."),
             done=("All three are burning, you say, even the one at the monument, which nobody expected. The Hold will "
                   "sleep easier tonight. Take the marks, and a honeycomb if the box has one, says Gorn.")),
        dict(id="cb_wa_felsworn_brands", title="Brands Off the Felsworn",
             desc=("A neat note in red ink, with a Sunreach seal: every Haldarr satyr who's sworn to the fel carries an "
                   "iron brand they heat in the camp fires, and the Conclave wants to know whose mark is on them. The "
                   "felsworn carry the big ones, the rogues and tricksters smaller ones on cords round their necks. Bring "
                   "a handful, from all three if you can. Signed by Magister Elathir, the Sunreach Conclave."),
             objectives=[F("cb_wa_brand", 6, "Fel Brands from Haldarr Felsworn, Rogues and Tricksters")],
             items={"cb_wa_brand": ("Haldarr Fel Brand", "A short iron brand with a sigil on its end that still glows "
                                    "faintly green when you breathe on it.",
                                    ["Haldarr Felsworn", "Haldarr Rogue", "Haldarr Trickster"])},
             accept=("The Haldarr camp's in the middle of West Azshara. Wrap the brands before you put them in a pack, "
                     "because they burn through leather given a day."),
             done=("Six brands, and the same sigil on every one, which means one master, not six. That's worth knowing. "
                   "Your marks are under the board, with Elathir's thanks.")),
        dict(id="cb_wa_mere_beasts", title="Beasts at the Sundering Mere",
             desc=("Scratched on bark by the Timbermaw, with a Common translation: the beasts round the Sundering Mere have "
                   "gone hungry and bold this season, and the Hold's foragers can't get to the reeds. Thunderhides and "
                   "mudclaws in the mere, boars in the brush, hippogryphs over the cliffs and wolves on every path between. "
                   "A few of each will let the foragers work. Signed by Forager Hollow-Paw, Timbermaw Hold."),
             objectives=[K("Mere Thunderhide", 3, WA, "Mere Thunderhides in the Sundering Mere"),
                         K("Mere Mudclaw", 4, WA, "Mere Mudclaws in the Sundering Mere"),
                         K("Russet Boar", 3, WA, "Russet Boars in the western brush"),
                         K("Cliff Hippogryph", 3, WA, "Cliff Hippogryphs over the cliffs"),
                         K("Autumn Timber Wolf", 3, WA, "Autumn Timber Wolves on the paths")],
             accept=("The Sundering Mere's in the south of West Azshara. The thunderhides stamp before they charge, so "
                     "listen for it."),
             done=("Three baskets of reeds came home yesterday, and nobody got bitten. The cubs will have new mats before "
                   "the cold. Marks are in the box, from Hollow-Paw.")),
        dict(id="cb_wa_vrexx", title="Wanted: Vrexx the Hornbreaker", group=True,
             desc=("A war notice with a broken horn drawn on it: Vrexx the Hornbreaker leads the Haldarr satyrs, and he's "
                   "been sending raiders at Talrendis Point every night this week. He broke the horns off two of his own "
                   "lieutenants to keep them in line, which tells you what he'll do to you. The Landing wants him dead, and "
                   "nobody should go alone. Signed, Commander Rokhar, Talrendis Landing."),
             objectives=[BOSS("Vrexx the Hornbreaker", WA, "Kill Vrexx the Hornbreaker at the Haldarr Encampment")],
             accept=("He's in the heart of the Haldarr camp, with his felsworn round him. Clear them first, and bring a "
                     "group, because he hits hardest when he's losing."),
             done=("Vrexx is dead, and the Haldarr are fighting each other over his horns. That'll keep them busy. The big "
                   "pouch under the board is yours, from Rokhar.")),
    ],
    [
        dict(id="cb_wa_haldarr_camp", title="The Haldarr Camp Is Growing",
             desc=("Pinned by a Talrendis scout who's been lying in the grass for three days: the Haldarr camp has doubled "
                   "since the thaw, rogues and tricksters and felsworn, and the dead from the Ravencrest Monument have "
                   "started drifting over to watch them. Even the Shadowsong sentinels have walked down from the shrine. "
                   "The Landing wants all of it thinned before it turns into an army. Signed by Scout Durga, Talrendis "
                   "Landing."),
             objectives=[K("Haldarr Rogue", 3, WA, "Haldarr Rogues at the camp"),
                         K("Haldarr Trickster", 3, WA, "Haldarr Tricksters at the camp"),
                         K("Haldarr Felsworn", 3, WA, "Haldarr Felsworn at the camp"),
                         K("Shadowsong Sentinel", 3, WA, "Shadowsong Sentinels round the shrine"),
                         K("Ravencrest Shade", 3, WA, "Ravencrest Shades at the monument")],
             accept=("Satyrs first, then the dead. The tricksters vanish and come back behind you, so keep your back to a "
                     "tree."),
             done=("I watched the camp from the grass this morning and counted half of what I counted last week. That's good "
                   "work. The marks are in the box, from Durga.")),
        dict(id="cb_wa_clean_pelts", title="Clean Pelts for the Winter",
             desc=("Pinned by a Timbermaw tanner, in Common so careful it must have taken an hour: the Hold needs good "
                   "pelts for the cold months, and the best are on the western ground. Timber wolves for the warmth, russet "
                   "boars for the toughness and thunderhides from the mere for the size. Bring clean ones, not torn ones. "
                   "Signed by Tanner Bramblefoot, Timbermaw Hold."),
             objectives=[F("cb_wa_pelt", 8, "Clean Pelts from Timber Wolves, Russet Boars and Mere Thunderhides")],
             items={"cb_wa_pelt": ("Clean Western Pelt", "A thick autumn pelt, scraped clean and rolled, smelling "
                                   "strongly of whatever it used to be.",
                                   ["Autumn Timber Wolf", "Russet Boar", "Mere Thunderhide"])},
             accept=("Wolves on the paths, boars in the brush, thunderhides in the Sundering Mere. Skin quick and roll "
                     "them tight, or the flies get in."),
             done=("Eight good pelts, and only one with a hole in it. The cubs will sleep warm. Your marks are in the box, "
                   "from Bramblefoot.")),
        dict(id="cb_wa_supply_caches", title="Check the Supply Caches",
             desc=("A goblin notice, heavy on numbers: Talrendis Landing keeps three supply caches out in the west, at "
                   "Talrendis Point, near Valormok and on the shore of the Sundering Mere. Somebody has to walk out and make "
                   "sure they're still where we left them, still dry and still ours. That's the whole job, which is why the "
                   "pay is what it is. Signed by Quartermaster Zibble, Talrendis Landing."),
             objectives=[X(WA, "Talrendis Point", "Check the cache at Talrendis Point"),
                         X(WA, "Valormok", "Check the cache near Valormok"),
                         X(WA, "The Sundering Mere", "Check the cache on the shore of the Sundering Mere")],
             accept=("Count the crates, look under the tarps, and if anything's been chewed, say which. You don't have to "
                     "carry anything back."),
             done=("All three dry, one short a crate of nails, which I'm choosing to blame on a satyr. The marks are in the "
                   "box, from Zibble.")),
        dict(id="cb_wa_night_road", title="The Night Road",
             desc=("Pinned by a blood elf courier who runs messages between the Landing and the Hold after dark: the "
                   "western road is worse at night than anyone admits. Ravencrest shades come up off the monument, the "
                   "Shadowsong sentinels walk the old patrol routes, treants step out of the trees and the hippogryphs "
                   "hunt by moonlight. Make it quieter, please. Signed by Courier Selendra, the Sunreach Conclave."),
             objectives=[K("Ravencrest Shade", 4, WA, "Ravencrest Shades along the night road"),
                         K("Shadowsong Sentinel", 3, WA, "Shadowsong Sentinels on their old patrols"),
                         K("Autumn Treant", 3, WA, "Autumn Treants stepping into the road"),
                         K("Cliff Hippogryph", 3, WA, "Cliff Hippogryphs hunting by moonlight")],
             accept=("The shades are at the monument and the sentinels round the shrine. Do it at dusk if you can, when "
                     "they're all out."),
             done=("I ran the whole road last night and only had to hide once, which is a record. Your marks are in the "
                   "box, with Selendra's thanks.")),
        dict(id="cb_wa_stormhide", title="Wanted: Old Stormhide", group=True,
             desc=("A Timbermaw notice with a huge hoofprint drawn on it: Old Stormhide is the oldest thunderhide in the "
                   "Sundering Mere, and this season he's started charging the foragers on sight. He's broken two furbolgs' "
                   "legs and a cart. The Hold won't send its own after him, because he's sacred to some of them, but it "
                   "won't stop a group either. Signed by Warden Ursok Deepfur, Timbermaw Hold."),
             objectives=[BOSS("Old Stormhide", WA, "Kill Old Stormhide in the Sundering Mere")],
             accept=("He's in the deep middle of the mere. He calls the lightning when he's hurt, so spread out, and bring "
                     "a group."),
             done=("Old Stormhide is gone. The elders burned sweetgrass for him, and the foragers are back in the reeds. "
                   "The big pouch is yours, from Ursok.")),
    ],
    [
        dict(id="cb_wa_shade_essence", title="What the Shades Leave Behind",
             desc=("A Conclave notice in a very small hand: when a Ravencrest shade or a Shadowsong sentinel comes apart, "
                   "it leaves a wisp of grey light behind that fades in a minute, unless you catch it in a glass. The "
                   "archivists think it's memory, of a kind. They'd like some, from both kinds of dead, caught quickly. "
                   "Signed by Archivist Lyrenne Dawnmantle, the Sunreach Conclave."),
             objectives=[F("cb_wa_essence", 6, "Grey Wisps from Ravencrest Shades and Shadowsong Sentinels")],
             items={"cb_wa_essence": ("Grey Wisp in a Glass", "A stoppered glass with a thread of grey light turning "
                                      "slowly inside it, like smoke that can't decide where to go.",
                                      ["Ravencrest Shade", "Shadowsong Sentinel"])},
             accept=("The shades are at the Ravencrest Monument, the sentinels round the Shadowsong Shrine. Stopper the "
                     "glass the moment the wisp is in, or it's gone."),
             done=("Six wisps, and one of them flickers whenever somebody says Ravencrest out loud. I'll be writing about "
                   "this for a year. Marks are under the board, from Lyrenne.")),
        dict(id="cb_wa_waymarkers", title="The Old Waymarkers",
             desc=("Pinned by a Timbermaw elder with a map drawn in charcoal: the night elves set waymarker stones across "
                   "the west long ago, and the Timbermaw still use them to find their way when the fog comes in off the "
                   "mere. Three of them haven't been seen since the satyrs came, at the Haldarr camp's edge, on the shore of "
                   "the mere and at the foot of the Ravencrest Monument. The fog's been bad this month. Signed by Elder Mossbrow, Timbermaw Hold."),
             objectives=[X(WA, "Haldarr Encampment", "Find the waymarker at the edge of the Haldarr camp"),
                         X(WA, "The Sundering Mere", "Find the waymarker on the shore of the mere"),
                         X(WA, "Ravencrest Monument", "Find the waymarker at the foot of the monument")],
             accept=("Find each stone and see if it still stands. The one at the satyr camp may be broken, and if it is, "
                     "the Hold wants to know."),
             done=("Two standing, one knocked flat by the satyrs. We'll raise it again when the camp's quieter. The marks "
                   "are in the box, from Mossbrow.")),
        dict(id="cb_wa_mere_trouble", title="Trouble at the Sundering Mere",
             desc=("Pinned by a goblin roofer at the Landing, with a drawing of a leaky hut and an angry face: nobody "
                   "can get near the Sundering Mere for shell any more. The mudclaws have grown bold, the thunderhides "
                   "charge anything on two legs, and the Shadowsong sentinels and Haldarr tricksters both use the reeds "
                   "for cover. Thin them all out and the Landing's roofers can go back to work. Signed by Roofer "
                   "Pizzle, Talrendis Landing."),
             objectives=[K("Mere Mudclaw", 4, WA, "Mere Mudclaws in the Sundering Mere"),
                         K("Mere Thunderhide", 3, WA, "Mere Thunderhides on the mere's banks"),
                         K("Shadowsong Sentinel", 3, WA, "Shadowsong Sentinels watching from the reeds"),
                         K("Haldarr Trickster", 3, WA, "Haldarr Tricksters hiding by the water")],
             accept=("The mere's in the south of West Azshara. The thunderhides charge in a straight line, so step "
                     "aside and let them run past."),
             done=("The roofers went down this morning and came back with a cart of shell, and nobody's been bitten. "
                   "That's a first. Marks in the box, from Pizzle.")),
        dict(id="cb_wa_ursolan_ridges", title="The Ursolan Ridges",
             desc=("Pinned by the Landing's hunters: the Ursolan ridges are the best hunting in Azshara and the worst "
                   "place to be caught alone. Wolves run in packs there, hippogryphs nest on the cliffs above, boars root "
                   "in the hollows and the treants walk down from the shrine woods in the evening. A few of each keeps the "
                   "ridges fit for the Landing's hunters. Signed by Huntress Ragga, Talrendis Landing."),
             objectives=[K("Autumn Timber Wolf", 4, WA, "Autumn Timber Wolves on the Ursolan ridges"),
                         K("Cliff Hippogryph", 4, WA, "Cliff Hippogryphs nesting above Ursolan"),
                         K("Russet Boar", 3, WA, "Russet Boars in the hollows"),
                         K("Autumn Treant", 3, WA, "Autumn Treants walking down from the shrine woods")],
             accept=("Ursolan's in the north of West Azshara. The hippogryphs dive from the sun, so keep it behind you."),
             done=("My hunters brought home two stags yesterday without a single bite out of them. That's a good day on "
                   "the ridges. Marks in the box, from Ragga.")),
        dict(id="cb_wa_night_raid", title="Hold Talrendis Point Tonight", group=True,
             desc=("An urgent notice, nailed rather than pinned: the Haldarr are massing for a raid on Talrendis Point "
                   "tonight, rogues and felsworn together, and they've bought help from the demons on the Forlorn Ridge. "
                   "The Point holds the Landing's lumber, and the Landing can't spare the grunts to hold it. A group of "
                   "strong arms could. Signed, Commander Rokhar, Talrendis Landing."),
             objectives=[FIGHT("cb_wa_point_raid", "Hold Talrendis Point against the Haldarr raid")],
             fight=dict(id="cb_wa_point_raid", zone=WA, sub="Talrendis Point", level=58,
                        waves=[["Haldarr Rogue", "Haldarr Trickster", "Haldarr Rogue"],
                               ["Haldarr Felsworn", "Haldarr Felsworn", "Haldarr Trickster"],
                               ["Forlorn Doomguard", "Haldarr Felsworn", "Haldarr Rogue"]],
                        intro=("The lumber stacks at Talrendis Point loom in the dark, and the first satyrs come over "
                               "them laughing. More are coming up the beach behind them."),
                        between=["The rogues fall back and the felsworn come forward, brands glowing, chanting to "
                                 "something on the Forlorn Ridge.",
                                 "A doomguard steps out of a burst of green fire, bought and paid for, and the last of "
                                 "the felsworn rally to it."],
                        won=("The beach is quiet, the lumber is still stacked and the satyrs that ran are running a long "
                             "way. Talrendis Point holds."),
                        where="the lumber stacks at Talrendis Point"),
             accept=("The Point's on the west coast, below the Landing. Hold the lumber stacks. They'll come in three "
                     "pushes, and the last one brings the demon."),
             done=("The lumber's all there, and the grunts didn't have to leave their posts. That was a group's night's "
                   "work. The big pouch is yours, from Rokhar.")),
    ],
])

ZONES["central_azshara"] = dict(name="Central Azshara", sets=[
    [
        dict(id="cb_ca_leylines", title="Something Is Eating the Leylines",
             desc=("Posted by a surveyor of the Talrendis salvage crews, very worried: the leylines round Lake Mennar are "
                   "running thin, and the things that feed on them are getting fat. Mana wyrms in the lake, azure whelps on "
                   "the shore, leyline prowlers on the banks, and the constructs in the Eldarath ruins have started waking "
                   "to drink too. Cut every kind back before the lines run dry. Signed by Surveyor Pell Quickwire, "
                   "Talrendis Landing."),
             objectives=[K("Mennar Mana Wyrm", 4, CA, "Mennar Mana Wyrms in Lake Mennar"),
                         K("Azure Whelp", 3, CA, "Azure Whelps on the lake shore"),
                         K("Leyline Prowler", 3, CA, "Leyline Prowlers on the banks"),
                         K("Eldarath Construct", 3, CA, "Eldarath Constructs in the ruins")],
             accept=("Lake Mennar's in the middle of Central Azshara, with the Eldarath ruins on its shore. The whelps "
                     "travel in pairs, so mind your back."),
             done=("My needle came off the stop this morning for the first time in a week, so the lines are breathing "
                   "again. Marks are in the box, from Pell.")),
        dict(id="cb_ca_fel_ash", title="Fel Ash for the Conclave",
             desc=("A neat note in red ink, with a Sunreach seal: the Conclave's arcanists are trying to learn how the "
                   "satyrs and demons of Azshara draw their fel, and to do that they need the ash it leaves. The Legash "
                   "shadowcasters carry it in their robes, the imps on the Forlorn Ridge are practically made of it, and "
                   "the eredar there wear it like perfume. Bring a pouch of it, from all three. Signed by Magister Elathir, "
                   "the Sunreach Conclave."),
             objectives=[F("cb_ca_fel_ash", 8, "Fel-Scorched Ash from Legash Shadowcasters, Forlorn Imps and Eredar")],
             items={"cb_ca_fel_ash": ("Fel-Scorched Ash", "A pinch of green-black ash that's still warm, and a little "
                                      "too eager to stick to your fingers.",
                                      ["Legash Shadowcaster", "Forlorn Imp", "Forlorn Eredar"])},
             accept=("The shadowcasters are at the Legash encampment, the imps and eredar on the Forlorn Ridge above it. "
                     "Don't carry the pouch next to anything you're fond of."),
             done=("Eight samples, three sources, and every one of them burns a slightly different green. That's a "
                   "finding. Your marks are in the box, from Elathir.")),
        dict(id="cb_ca_lake_road", title="The Lake Road",
             desc=("Pinned by a Talrendis carter, with the lake drawn as a lumpy circle: the salvage crews want to run carts "
                   "round Lake Mennar, from the Eldarath ruins to Southridge Beach, and nobody's walked the whole way since "
                   "the dragonspawn moved in. Walk it, see if it's passable, and come back. Don't stop to fight anything you "
                   "don't have to. Signed by Cartmaster Grubba, Talrendis Landing."),
             objectives=[X(CA, "Ruins of Eldarath", "Walk the lake road from the Ruins of Eldarath"),
                         X(CA, "Lake Mennar", "Follow it round the shore of Lake Mennar"),
                         X(CA, "Southridge Beach", "Reach the end of the road at Southridge Beach")],
             accept=("Ruins, lake shore, beach, in that order. Look for ruts and broken ground, the things that crack "
                     "axles."),
             done=("Passable, you say, with a bad patch on the east shore. I can put planks over a bad patch. The marks "
                   "are in the box, from Grubba.")),
        dict(id="cb_ca_bay_and_beach", title="The Bay and the Beach",
             desc=("Pinned by Talrendis Landing's harbour hand, with a sketch of a skiff full of holes: the naga in the "
                   "Bay of Storms have started boarding salvage skiffs, and the crabs on Southridge Beach strip whatever "
                   "washes up before the crews can reach it. Tidehunters and sirens in the bay, myrmidons coming up out of "
                   "Hetaera's Clutch, shorecrabs and their hatchlings on the beach. Two skiffs came home holed last week. Signed by Harbour-Hand Zelka, "
                   "Talrendis Landing."),
             objectives=[K("Stormbay Tidehunter", 3, CA, "Stormbay Tidehunters in the Bay of Storms"),
                         K("Stormbay Siren", 3, CA, "Stormbay Sirens in the Bay of Storms"),
                         K("Stormbay Myrmidon", 3, CA, "Stormbay Myrmidons at Hetaera's Clutch"),
                         K("Southridge Shorecrab", 4, CA, "Southridge Shorecrabs on the beach"),
                         K("Southridge Hatchling", 3, CA, "Southridge Hatchlings on the beach")],
             accept=("Bay first, then the Clutch, then down to Southridge Beach. The sirens sing you towards the water, "
                     "so don't listen and don't wade."),
             done=("Not a hole in a hull since yesterday, and we pulled a crate of Highborne glassware off Southridge "
                   "before the crabs could. Marks in the box, from Zelka.")),
        dict(id="cb_ca_azgaroth", title="Wanted: Gatekeeper Azgaroth", group=True,
             desc=("A war notice with a skull drawn on it in charcoal: Gatekeeper Azgaroth holds the Forlorn Ridge for the "
                   "demons camped there, and he's started sending raiders down onto the lake road at night. Two carts and a "
                   "scout this month. The Landing wants him dead, and nobody should try it alone. Signed, Commander "
                   "Rokhar, Talrendis Landing."),
             objectives=[BOSS("Gatekeeper Azgaroth", CA, "Kill Gatekeeper Azgaroth on the Forlorn Ridge")],
             accept=("He keeps the ridge above the Legash camp. Clear the eredar round him before you pull him, or you'll "
                     "have the whole ridge on you. Go as a group."),
             done=("Azgaroth's dead, and the ridge is arguing about who's in charge, which is how I like a demon camp. "
                   "Your marks are in the big pouch, from Rokhar.")),
    ],
    [
        dict(id="cb_ca_legash_raiders", title="Legash Raiding Parties",
             desc=("A blunt notice from the Timbermaw, translated into Common: Legash satyrs have started coming up the "
                   "valley towards the Hold at night, felhounds ahead of them and shadowcasters behind, and the eredar on "
                   "the Forlorn Ridge are sending them. The Timbermaw would like the satyrs to learn that the valley is a bad "
                   "idea. Hit all of them, and hit the ridge too. Signed by Warden Ursok Deepfur, Timbermaw Hold."),
             objectives=[K("Legash Satyr", 4, CA, "Legash Satyrs at their encampment"),
                         K("Legash Shadowcaster", 3, CA, "Legash Shadowcasters at their encampment"),
                         K("Legash Felhound", 3, CA, "Legash Felhounds at their encampment"),
                         K("Forlorn Eredar", 3, CA, "Forlorn eredar and doomguard on the ridge",
                           alt=["Forlorn Doomguard"])],
             accept=("The Legash camp is below the Forlorn Ridge. Kill the felhounds first, because they can smell you "
                     "long before the satyrs can see you."),
             done=("The valley was quiet last night, and the cubs slept outside for the first time this month. The Hold "
                   "thanks you. Marks under the board, from Ursok.")),
        dict(id="cb_ca_azure_scales", title="Azure Scales for the Smiths",
             desc=("Pinned by the Landing's armourer, who has burn scars up both arms: blue dragon scale shrugs off "
                   "spells better than anything we can forge. The dragonspawn on Lake Mennar shed it in plates, the whelps "
                   "in flakes, and the mana wyrms carry a softer kind that's good for linings. Bring some of each. Signed "
                   "by Armourer Grenda, Talrendis Landing."),
             objectives=[F("cb_ca_scale", 8, "Azure Scales from Dragonspawn, Whelps and Mana Wyrms at Lake Mennar")],
             items={"cb_ca_scale": ("Azure Scale", "A thin blue scale that stings your palm a little, like holding a "
                                    "coin that's been out in a storm.",
                                    ["Azure Dragonspawn", "Azure Whelp", "Mennar Mana Wyrm"])},
             accept=("They're all round Lake Mennar. The dragonspawn hit like a cart, so pull them one at a time."),
             done=("Eight scales, and two of them big enough for a pauldron. The grunts on the wall will thank you without "
                   "knowing why. Marks in the box, from Grenda.")),
        dict(id="cb_ca_ridge_watch", title="Watchposts on the Ridge",
             desc=("Pinned by a Sunreach scout, with three crosses on a sketch of the hills: the Conclave wants eyes on "
                   "the demons, and that means three watchposts, one above the Forlorn Ridge, one over the Legash camp and "
                   "one on the cliff at Hetaera's Clutch. Somebody has to walk out to each spot and see if a scout could "
                   "lie there unseen. The demons have been moving at night. Signed by Scout Valeen Sunstrider, the Sunreach Conclave."),
             objectives=[X(CA, "Forlorn Ridge", "Find a watch spot above the Forlorn Ridge"),
                         X(CA, "Legash Encampment", "Find a watch spot over the Legash camp"),
                         X(CA, "Hetaera's Clutch", "Find a watch spot on the cliff at Hetaera's Clutch")],
             accept=("Go to each, look, and come back. If something sees you, that spot's no good, and that's worth "
                     "knowing too."),
             done=("Two good spots and one terrible one, which is about the usual rate. My scouts go out tonight. Marks "
                   "are in the box, from Valeen.")),
        dict(id="cb_ca_eldarath_shades", title="The Shades of Eldarath",
             desc=("Pinned by a Conclave archivist who's very tired of being interrupted: the Eldarath ruins are where the "
                   "Conclave wants to dig, and they're full of things that won't let it. Shades walk the old halls, the "
                   "constructs wake whenever anyone touches a stone, the mana wyrms drift in from the lake and the leyline "
                   "prowlers hunt the edges. The dig's lost a week already. Signed by Archivist Lyrenne Dawnmantle, the Sunreach Conclave."),
             objectives=[K("Eldarath Shade", 4, CA, "Eldarath Shades in the old halls"),
                         K("Eldarath Construct", 3, CA, "Eldarath Constructs in the ruins"),
                         K("Mennar Mana Wyrm", 3, CA, "Mennar Mana Wyrms drifting into the ruins"),
                         K("Leyline Prowler", 3, CA, "Leyline Prowlers on the edges of the ruins")],
             accept=("The ruins are on the shore of Lake Mennar. Please don't break anything that looks old. That's "
                     "everything, I know."),
             done=("We dug for four hours this morning without a single shade, and found a stair, a whole stair. Marks are "
                   "under the board, from Lyrenne.")),
        dict(id="cb_ca_azurewing", title="Wanted: Azurewing", group=True,
             desc=("A notice in two hands, orc and blood elf, both underlined: Azurewing, the blue drake that nests on Lake "
                   "Mennar, has started hunting the salvage crews on the shore, and the Conclave's arcanists say she's "
                   "drinking the leylines dry as well. The Landing and the Conclave are paying together. Nobody goes alone. "
                   "Signed, Commander Rokhar and Magister Elathir."),
             objectives=[BOSS("Azurewing", CA, "Kill Azurewing on Lake Mennar")],
             accept=("She nests on Lake Mennar. Her breath strips wards, so the healer should stand back. Take a group, "
                     "and take it seriously."),
             done=("Azurewing's down, and the leylines over the lake are brighter already, Elathir says. Rokhar says the "
                   "crews are back on the shore. The big pouch is yours.")),
    ],
    [
        dict(id="cb_ca_clutch_and_ridge", title="The Clutch and the Ridge",
             desc=("Pinned by the Landing's harbour hand and the Hold's warden together, which is a first: the naga at "
                   "Hetaera's Clutch and the demons on the Forlorn Ridge have started trading, eggs for fel, and both sides "
                   "are getting stronger for it. Myrmidons and sirens at the Clutch, doomguard and imps on the ridge, "
                   "felhounds running messages between. Nobody likes what that trade is building. Signed, Harbour-Hand Zelka and Warden Ursok Deepfur."),
             objectives=[K("Stormbay Myrmidon", 3, CA, "Stormbay Myrmidons at Hetaera's Clutch"),
                         K("Stormbay Siren", 3, CA, "Stormbay Sirens at Hetaera's Clutch"),
                         K("Forlorn Doomguard", 3, CA, "Forlorn Doomguard on the ridge"),
                         K("Forlorn Imp", 3, CA, "Forlorn Imps on the ridge"),
                         K("Legash Felhound", 3, CA, "Legash Felhounds running between them")],
             accept=("The Clutch is on the coast and the ridge is inland. The felhounds run the road between, so you'll "
                     "meet them on the way."),
             done=("No trade went down the road last night, my scouts say. Two very different people thank you, and "
                   "they've both put marks in the box.")),
        dict(id="cb_ca_siren_pearls", title="Pearls From the Bay",
             desc=("A gold-edged notice from a Steamwheedle buyer, of course: the naga of the Bay of Storms wear storm "
                   "pearls, and the Cartel pays well for them in Booty Bay. Sirens carry the small ones, tidehunters the "
                   "middling and the myrmidons wear the big ones in their armour. Bring as many as you can find and "
                   "the board pays in marks. Signed by Buyer Fizzwhistle, the Steamwheedle Cartel."),
             objectives=[F("cb_ca_pearl", 8, "Storm Pearls from Stormbay Sirens, Tidehunters and Myrmidons")],
             items={"cb_ca_pearl": ("Storm Pearl", "A grey pearl with a white line through it like frozen lightning. "
                                    "It's cold, and it stays cold in your hand.",
                                    ["Stormbay Siren", "Stormbay Tidehunter", "Stormbay Myrmidon"])},
             accept=("The bay's on the east coast of Central Azshara, with Hetaera's Clutch beside it. Don't get pulled "
                     "into the water. Pearls sink, and so do you."),
             done=("Eight storm pearls, and a ninth one I'll pretend I didn't notice you keeping. The marks are in the "
                   "box, from Fizzwhistle.")),
        dict(id="cb_ca_southridge_wrecks", title="The Southridge Wrecks",
             desc=("Pinned by a goblin pilot who's lost two boats this year: the drowned district coming up moved the sea "
                   "floor, and three old wrecks have washed up near Southridge Beach and the Bay of Storms. The Landing "
                   "wants them looked at before the crabs strip them. Stand by each one and see what's there. Signed by "
                   "Pilot Nizzle Cogwater, Talrendis Landing."),
             objectives=[X(CA, "Southridge Beach", "Look over the wreck on Southridge Beach"),
                         X(CA, "Bay of Storms", "Look over the wreck in the Bay of Storms"),
                         X(CA, "Hetaera's Clutch", "Look over the wreck below Hetaera's Clutch")],
             accept=("Look only, and count what's worth salvaging. My crews will do the lifting once they know which wreck "
                     "is worth it."),
             done=("The one in the bay's an old Highborne pleasure barge, and it's still got its brass. That's my "
                   "winter paid for. Your marks are in the box, from Nizzle.")),
        dict(id="cb_ca_leylines_wild", title="Leylines Gone Wild",
             desc=("Pinned by the Landing's engineer, with a lot of exclamation marks: something's stirred the leylines "
                   "round Lake Mennar, and everything that feeds on them has gone wild. The prowlers hunt in packs now, "
                   "the Eldarath constructs walk out of the ruins, and the mana wyrms and azure whelps swarm the shore. "
                   "Cull the lot before they swarm the salvage pumps. Signed by Engineer Tazzik Brightfuse, Talrendis "
                   "Landing."),
             objectives=[K("Leyline Prowler", 4, CA, "Leyline Prowlers on the edges of the ruins"),
                         K("Eldarath Construct", 3, CA, "Eldarath Constructs walking out of the ruins"),
                         K("Mennar Mana Wyrm", 4, CA, "Mennar Mana Wyrms over Lake Mennar"),
                         K("Azure Whelp", 3, CA, "Azure Whelps swarming the shore")],
             accept=("All four are round Lake Mennar and the Eldarath ruins. The constructs are slow, so fight the "
                     "quick ones first."),
             done=("The needles on my gauges have stopped spinning, and pump four's running again. That's your doing. "
                   "Marks in the box, from Tazzik.")),
        dict(id="cb_ca_sethrak", title="Wanted: Warlord Seth'rak", group=True,
             desc=("A Timbermaw war-cord, knotted for blood, with a Common note tied to it: Warlord Seth'rak leads the "
                   "Legash, and every raid on the valley starts with his horn. The Hold wants his horn silenced, and it "
                   "would like it done by a group strong enough to survive the camp. Bring the horn back if you can. Signed "
                   "by Warden Ursok Deepfur, Timbermaw Hold."),
             objectives=[BOSS("Warlord Seth'rak", CA, "Kill Warlord Seth'rak at the Legash encampment")],
             accept=("He's at the heart of the Legash camp. His shadowcasters shield him, so break their shields first, "
                     "and go as a group."),
             done=("Seth'rak's horn is silent and the Legash are running for the ridge. The elders are singing. The big "
                   "pouch is yours, from Ursok.")),
    ],
])

ZONES["east_azshara"] = dict(name="East Azshara", sets=[
    [
        dict(id="cb_ea_temple_guard", title="The Temple Guard",
             desc=("Pinned by a Sunreach scout with an arrow drawn through a naga's head: the Temple of Zin-Malor has a "
                   "garrison again, priestesses and wardens and myrmidons, and the Drowned Court next to it has naga guards "
                   "and sentinels walking the old walls. The Conclave wants inside that temple one day, and that means fewer "
                   "of all of them. The temple's been shut for ten thousand years. Signed by Scout Valeen Sunstrider, the Sunreach Conclave."),
             objectives=[K("Zin-Malor Priestess", 3, EA, "Zin-Malor Priestesses in the temple"),
                         K("Zin-Malor Warden", 3, EA, "Zin-Malor Wardens in the temple"),
                         K("Zin-Malor Myrmidon", 3, EA, "Zin-Malor Myrmidons in the temple"),
                         K("Court Naga Guard", 3, EA, "Court Naga Guards in the Drowned Court"),
                         K("Court Sentinel", 3, EA, "Court Sentinels in the Drowned Court")],
             accept=("Both are in the old city that came up out of the sea. The priestesses heal anything near them, so "
                     "kill them first."),
             done=("I counted the temple's guard from the cliff this morning, and there are gaps in it now. Gaps are "
                   "doors, eventually. Marks are in the box, from Valeen.")),
        dict(id="cb_ea_drowned_silver", title="Silver From the Drowned District",
             desc=("A long note from a blood elf at the Landing, written very carefully: Zin-Azshari's drowned district came "
                   "up out of the sea, and its dead came with it, still wearing the silver they drowned in. The nobles on "
                   "the Promenade, their handmaidens and the tormented things in the Drowned Court all carry it. The "
                   "Conclave wants it catalogued before the goblins melt it down. Signed by Archivist Lyrenne Dawnmantle."),
             objectives=[F("cb_ea_silver", 8, "Drowned Highborne Silver from Promenade Nobles, Handmaidens and the "
                                              "Court Tormented")],
             items={"cb_ea_silver": ("Drowned Highborne Silver", "A tarnished silver brooch, cup or comb, worked in the "
                                     "old Highborne style and crusted with ten thousand years of salt.",
                                     ["Promenade Noble", "Promenade Handmaiden", "Court Tormented"])},
             accept=("The Promenade and the Drowned Court are where the old city stands up out of the water. The dead "
                     "there don't know they're dead, so don't expect them to stay down when you knock them over."),
             done=("A comb with a name engraved on the back, from before the Sundering. I'll be up all night with this. "
                   "Thank you, truly, and the marks are under the board, from Lyrenne.")),
        dict(id="cb_ea_highborne_roads", title="The Old Roads of the Highborne",
             desc=("A Conclave map with three places circled: the Tower of Eldara, the Drowned Promenade and the Temple of "
                   "Zin-Malor. The old Highborne roads ran between them before the Sundering, and the Conclave wants to know "
                   "whether they can still be walked now that the city's come up. Walk to each and see. Signed by Magister "
                   "Elathir, the Sunreach Conclave."),
             objectives=[X(EA, "Tower of Eldara", "Reach the Tower of Eldara"),
                         X(EA, "The Drowned Promenade", "Reach the Drowned Promenade"),
                         X(EA, "Temple of Zin-Malor", "Reach the Temple of Zin-Malor")],
             accept=("Tower, Promenade, Temple, in that order, because that's the order the old road ran. Note which way "
                     "the paving stones lie, if you can see them."),
             done=("The road still runs, broken in places but there. Ten thousand years under the sea and the stones are "
                   "still in their order. Marks are under the board, from Elathir.")),
        dict(id="cb_ea_bitter_raiders", title="Raiders of the Bitter Reaches",
             desc=("Pinned by the Landing's harbour hand, in a hurry: the naga raiders of the Bitter Reaches have taken "
                   "to the reef in boats made of shell, and they're picking off salvage skiffs on the coast road. Raiders, "
                   "wavecallers and brutes in the Reaches, hydra hatchlings and crabs on the reef that follow them for the "
                   "scraps. Two skiffs went missing this week. Signed by Harbour-Hand Zelka, Talrendis Landing."),
             objectives=[K("Bitter Reaches Raider", 4, EA, "Bitter Reaches Raiders"),
                         K("Bitter Reaches Wavecaller", 3, EA, "Bitter Reaches Wavecallers"),
                         K("Bitter Reaches Brute", 3, EA, "Bitter Reaches Brutes"),
                         K("Reef Hydra Hatchling", 3, EA, "Reef Hydra Hatchlings on the Jagged Reef"),
                         K("Reef Shorecrab", 3, EA, "Reef Shorecrabs on the Jagged Reef")],
             accept=("The Reaches are on the far east coast, with the Jagged Reef below them. The wavecallers pull you "
                     "towards the water, so stay on the rocks."),
             done=("A whole convoy came down the coast last night without a single raider in sight. Marks are in the "
                   "box, from Zelka.")),
        dict(id="cb_ea_ssarith", title="Wanted: Captain Ssarith", group=True,
             desc=("A wanted notice with a naga's crest drawn on it and a reward circled twice: Captain Ssarith leads the "
                   "raiders of the Bitter Reaches, and her boats have taken three salvage skiffs and the crews aboard them. "
                   "The Landing wants her dead. Don't go alone, and don't go without a healer. Signed, Commander Rokhar, "
                   "Talrendis Landing."),
             objectives=[BOSS("Captain Ssarith", EA, "Kill Captain Ssarith in the Bitter Reaches")],
             accept=("She keeps her raiders in the Bitter Reaches, on the far east coast. Her wavecallers will try to drag "
                     "you into the water, so stay on the rocks. Take a group."),
             done=("Ssarith's dead, and her raiders have scattered down the coast. Three crews are avenged. The big pouch "
                   "is yours, from Rokhar.")),
    ],
    [
        dict(id="cb_ea_promenade_night", title="The Promenade at Night",
             desc=("Pinned by a blood elf archivist with shaking handwriting: at night the drowned Promenade fills with "
                   "nobles walking the old walks, their handmaidens behind them, their hounds at heel, and the tormented "
                   "things from the Court come out to watch them. The archivists can't work there after dusk. Thin them, a "
                   "few of each, so we can. Signed by Archivist Lyrenne Dawnmantle, the Sunreach Conclave."),
             objectives=[K("Promenade Noble", 3, EA, "Promenade Nobles on the old walks"),
                         K("Promenade Handmaiden", 3, EA, "Promenade Handmaidens behind them"),
                         K("Drowned Hound", 4, EA, "Drowned Hounds at heel"),
                         K("Court Tormented", 3, EA, "Court Tormented come out from the Court")],
             accept=("The Promenade's in the old city on the east coast. The hounds come first, before you see their "
                     "owners."),
             done=("We worked by lamplight on the Promenade last night and nobody walked out of the dark at us. Marks are "
                   "under the board, from Lyrenne.")),
        dict(id="cb_ea_arcane_cores", title="Cores That Still Hum",
             desc=("Pinned by a goblin engineer, with a drawing of a glowing lump and the word MONEY underneath it: the "
                   "arcane guardians and mana wyrms round the Tower of Eldara carry a core that still hums, and so do the "
                   "court sentinels, oddly. The Landing's engineers can run a salvage pump for a week on one. Bring some, "
                   "from all three kinds if you can. Signed by Engineer Tazzik Brightfuse, Talrendis Landing."),
             objectives=[F("cb_ea_core", 6, "Humming Arcane Cores from Eldara Guardians, Mana Wyrms and Court Sentinels")],
             items={"cb_ea_core": ("Humming Arcane Core", "A fist-sized lump of violet crystal that hums when you hold "
                                   "it, and hums louder when you put it down.",
                                   ["Eldara Arcane Guardian", "Eldara Mana Wyrm", "Court Sentinel"])},
             accept=("The tower's on the north of the old city, the Drowned Court in its middle. Don't put two cores in "
                     "the same pocket, because they argue."),
             done=("Six cores, and the pumps are running smoother already. One of them's humming a tune I almost "
                   "recognise. Marks in the box, from Tazzik.")),
        dict(id="cb_ea_coast_soundings", title="Soundings Along the Coast",
             desc=("Pinned by a goblin with very small handwriting and a lot of numbers: the salvage crews want bigger "
                   "boats down the east coast, and nobody knows how deep it runs since the drowned district came up and "
                   "moved the sea floor. Somebody has to stand on the Jagged Reef, out in the Bitter Reaches and at "
                   "Stormwatch and look at the water. That's the whole job, standing and looking. Signed by Pilot Nizzle Cogwater, Talrendis Landing."),
             objectives=[X(EA, "The Jagged Reef", "Look at the water over the Jagged Reef"),
                         X(EA, "The Bitter Reaches", "Look at the water in the Bitter Reaches"),
                         X(EA, "Stormwatch", "Look at the water off Stormwatch")],
             accept=("Dark is deep, pale is a hull with a new hole in it. The naga in the Reaches won't care that you're "
                     "only looking."),
             done=("Pale over the reef, dark past the Reaches, dark again off Stormwatch. So we go round the reef. I'd "
                   "have lost two boats finding that out. Marks are in the box, from Nizzle.")),
        dict(id="cb_ea_storm_callers", title="The Storm-Callers",
             desc=("Pinned by a Talrendis shaman who doesn't trust the sea: the naga are calling the storms down on the "
                   "coast, and they're doing it on purpose. The wavecallers chant in the Bitter Reaches, the Zin-Malor "
                   "priestesses lead the rites at the temple, and the wardens and the Court's naga guards keep everyone "
                   "else away. Break the circle and the sky should clear. Signed by Farseer Uthga, Talrendis Landing."),
             objectives=[K("Bitter Reaches Wavecaller", 4, EA, "Bitter Reaches Wavecallers chanting in the Reaches"),
                         K("Zin-Malor Priestess", 3, EA, "Zin-Malor Priestesses at the temple"),
                         K("Zin-Malor Warden", 3, EA, "Zin-Malor Wardens guarding the rites"),
                         K("Court Naga Guard", 3, EA, "Court Naga Guards in the Drowned Court")],
             accept=("Wavecallers in the Bitter Reaches, priestesses and wardens at the temple, guards in the Drowned "
                     "Court. Interrupt the casters, or the storm comes down on you instead."),
             done=("The sky over the coast has been clear since noon, and the boats went out again. That's no "
                   "coincidence. Marks in the box, from Uthga.")),
        dict(id="cb_ea_valethion", title="Wanted: Magus Valethion", group=True,
             desc=("A Conclave notice sealed in black wax, which they don't use lightly: Magus Valethion was a Highborne "
                   "mage when Zin-Azshari drowned, and he's been awake in the Tower of Eldara since the city came up, "
                   "binding the guardians to himself and burning anyone who climbs the stair. The Conclave wants him put to "
                   "rest. Go as a group. Signed by Magister Elathir, the Sunreach Conclave."),
             objectives=[BOSS("Magus Valethion", EA, "Kill Magus Valethion in the Tower of Eldara")],
             accept=("He's at the top of the Tower of Eldara. Break his guardians before you go up, and don't stand in "
                     "anything that glows."),
             done=("Valethion's at rest, and the tower's guardians stopped moving the moment he fell. Elathir lit a candle "
                   "for him, which surprised everybody. The big pouch is yours.")),
    ],
    [
        dict(id="cb_ea_tower_guard", title="The Tower Guard",
             desc=("Pinned by a Talrendis grunt who's been up the tower road twice and doesn't want to go a third time: "
                   "the arcane guardians round the Tower of Eldara have woken, the mana wyrms swarm the steps, the drowned "
                   "hounds have come up from the Promenade to hunt there and the Bitter Reaches brutes are using the road to "
                   "raid inland. The road's the only way to the tower. The Landing needs it open. Signed by Grunt Morka, Talrendis Landing."),
             objectives=[K("Eldara Arcane Guardian", 3, EA, "Eldara Arcane Guardians round the tower"),
                         K("Eldara Mana Wyrm", 4, EA, "Eldara Mana Wyrms on the tower steps"),
                         K("Drowned Hound", 3, EA, "Drowned Hounds hunting the tower road"),
                         K("Bitter Reaches Brute", 3, EA, "Bitter Reaches Brutes raiding inland")],
             accept=("The tower's on the north edge of the old city. The guardians hit hard and slow, so don't stand in "
                     "front of one."),
             done=("I walked up the tower road this morning and back down again with all my fingers. That's a good day. "
                   "Marks are in the box, from Morka.")),
        dict(id="cb_ea_reef_salvage", title="Reef Salvage",
             desc=("Pinned by a goblin salvager with a very good eye for brass: the Jagged Reef is covered in old wrecks, "
                   "and the crabs and hydra hatchlings have dragged the brass fittings into their nests. The raiders from "
                   "the Bitter Reaches pick them up too, to trade. Bring the brass back, from whoever's got it. Signed by "
                   "Salvager Grizzleby, Talrendis Landing."),
             objectives=[F("cb_ea_brass", 8, "Brass Fittings from Reef Shorecrabs, Hydra Hatchlings and Reaches Raiders")],
             items={"cb_ea_brass": ("Barnacled Brass Fitting", "A heavy brass hinge or cleat crusted with barnacles. "
                                    "Under the crust it's still bright, because brass doesn't care how long it's "
                                    "been under the sea.",
                                    ["Reef Shorecrab", "Reef Hydra Hatchling", "Bitter Reaches Raider"])},
             accept=("The reef's below the Bitter Reaches on the east coast. The hatchlings are small, but there are "
                     "always more of them than you think."),
             done=("Eight fittings, and three of them are Kul Tiran, which means a ship nobody's reported, and that's interesting. "
                   "Marks in the box, from Grizzleby.")),
        dict(id="cb_ea_stormwatch_lights", title="The Stormwatch Lights",
             desc=("Pinned by the Landing's pilots, all three of them: the old Stormwatch lighthouse still has a light in "
                   "it some nights, and nobody knows who lights it. The pilots also want to know whether the Tower of Eldara "
                   "shows a light from the sea, and whether the Jagged Reef has a beacon on it. Go and stand at each and "
                   "look. Signed by the pilots of Talrendis Landing."),
             objectives=[X(EA, "Stormwatch", "Stand at the old Stormwatch lighthouse"),
                         X(EA, "Tower of Eldara", "Look out to sea from the Tower of Eldara"),
                         X(EA, "The Jagged Reef", "Look for a beacon on the Jagged Reef")],
             accept=("Go at dusk if you can, so you can see what's lit. Don't climb the lighthouse, the stairs went into "
                     "the sea years ago."),
             done=("A light at Stormwatch and nobody there, a light in the tower window and somebody there, and nothing on "
                   "the reef. That's three answers and a new question. Marks in the box.")),
        dict(id="cb_ea_court_guard", title="The Drowned Court's Guard",
             desc=("Pinned by a Sunreach scout who has stopped going near the Court: the Drowned Court is guarded by the "
                   "dead and the living together, sentinels who drowned at their posts, tormented things that drowned in "
                   "their beds, naga guards who moved in after, and the Promenade's handmaidens who still bring them water. "
                   "Thin all of it. Nothing in there sleeps. Signed by Scout Valeen Sunstrider, the Sunreach Conclave."),
             objectives=[K("Court Sentinel", 3, EA, "Court Sentinels at their posts"),
                         K("Court Tormented", 4, EA, "Court Tormented in the halls"),
                         K("Court Naga Guard", 3, EA, "Court Naga Guards who moved in"),
                         K("Promenade Handmaiden", 3, EA, "Promenade Handmaidens bringing water")],
             accept=("The Court's in the middle of the old city. The tormented wail before they come, so you'll hear "
                     "them."),
             done=("I went to the Court's edge this morning and stood there for an hour, and nothing came out. Marks are "
                   "in the box, from Valeen.")),
        dict(id="cb_ea_weeping_duchess", title="Wanted: The Weeping Duchess", group=True,
             desc=("A notice that isn't a war notice, from the Conclave, in a gentle hand: the Weeping Duchess has wept in "
                   "the Drowned Court for ten thousand years, and since the city came up her weeping draws every dead thing "
                   "in East Azshara to her. The Conclave wants her laid to rest, kindly if it can be done, and by a group "
                   "because it can't be done easily. Her weeping can be heard from the Landing on still nights. Signed by Archivist Lyrenne Dawnmantle."),
             objectives=[BOSS("The Weeping Duchess", EA, "Lay the Weeping Duchess to rest in the Drowned Court")],
             accept=("She's at the heart of the Drowned Court. Her tears call the drowned to her, so stop them before you "
                     "stop her. Take a group."),
             done=("The Court is silent for the first time since it came up out of the sea. Lyrenne wrote the Duchess's "
                   "name in the Conclave's book of the dead. The big pouch is yours.")),
    ],
])

# =====================================================================================================================
# CRAFTING NOTICES: {profession: [(low or high, title pattern, notice pattern, done pattern)]}. {n} is the count, {item}
# the recipe's name, {who} a poster. The builder picks recipes in the low band (skill 125 and under) and the high band
# (225 and up) for each profession.
# =====================================================================================================================
CRAFT_POSTERS = {
    "blacksmithing": ["Forgemaster Garrun of Onyxhollow", "the Bulwark's armourer", "Cinderwharf's harbour smith"],
    "leatherworking": ["a Timbermaw hidewright", "the Pale Watch's quartermaster", "a Mojache tanner"],
    "tailoring": ["the Nighthaven infirmary", "an Undercity seamstress", "Lastlight's lamp-cutters"],
    "alchemy": ["Light's Hope's field apothecary", "the Royal Apothecary Society", "a Deadwind liquidator"],
    "engineering": ["the Talrendis salvage crews", "a Steamwheedle foreman", "the Ashclaim Works"],
    "woodworking": ["Timbermaw Hold's carvers", "a Freewind timberwright", "the Lastlight skiff yard"],
    "jewelcrafting": ["an Aurelion gem-cutter", "a Booty Bay fence with good taste", "the Sunreach Conclave"],
    "enchanting": ["the Sunreach Conclave's arcanists", "an Undercity enchanter", "an Aurelion scholar house"],
    "runecrafting": ["a Kael's Bastion runesmith", "the Wakened in Moonglade", "an Aurelion engraver"],
    "cooking": ["Ariden's Watch's cook tent", "the Bulwark's mess", "Innkeeper Lo'mai at Highrest"],
}
CRAFT_NOTICES = [
    ("A Standing Order: {item}",
     "Posted by {who}: they need {n} {item}, made fresh, and they'd rather have them from a crafter who signs their work "
     "than from a trader who doesn't. It isn't glamorous work. It's the kind of order that keeps a town running, and "
     "whoever fills it today gets paid in marks. Bring them to any board."),
    ("Wanted, by Nightfall: {item}",
     "A hurried notice from {who}: {n} {item}, today, because the last order went missing on the road. They'll take "
     "them from anyone with the trade and the hands for it. The board pays the marks the moment the order's in. Make "
     "them, then come back to any board."),
    ("For the Front: {item}",
     "Pinned by {who}, in a firm hand: {n} {item} for the people holding the line out east and south. Everything "
     "made at home is something the front doesn't have to carry. Fill the order and the board pays in marks. Any board "
     "will take it."),
]
CRAFT_DONE = [
    "Every one of them counted and checked. Good, honest work. The marks are in the box under the board.",
    "They'll be on the road before dark. Thank you for being quick about it. Marks under the board.",
    "Already crated and labelled for the front. Somebody out there will be glad of them. Your marks are in the box.",
]

# =====================================================================================================================
# DUNGEON NOTICES: {dungeon} and {boss}. A heroic run, the last boss down.
# =====================================================================================================================
DUNGEON_NOTICES = [
    ("Heroic: {dungeon}",
     "A war-council notice with a capital's seal: {boss} has been seen at the heart of {dungeon} again, as strong as "
     "ever, and every capital's council wants it put down on a heroic run, by a group ready for the worst it can do. "
     "Choose Heroic at the door. Bring it down and come back to any board, and the councils will pay in marks.",
     "The councils' scouts confirm it: {boss} is down, on a heroic run. Well fought. The big pouch is yours."),
    ("The Heart of {dungeon}",
     "Pinned by the Frontier Quartermasters: the dungeons of the world don't stay cleared for long, and {dungeon} has "
     "filled up again. They want {boss} brought down on a heroic run, because nothing less keeps it quiet for a day. "
     "Pick Heroic at the door, take a full group, and report to any board when it's done.",
     "{boss} is dead again, and {dungeon} is quiet for another day. Your marks are under the board."),
]

#: TIMEWALKING (world/timewalking.py, Kyle 4 Dec 2026): {dungeon}, {boss} and {level}. Two or three a day.
TIMEWALK_NOTICES = [
    ("Timewalking: {dungeon}",
     "Pinned by the Frontier Quartermasters, on paper gone yellow at the edges: {dungeon} wants walking the way it was, "
     "at level {level}, by people who remember it. Choose Timewalking at the door and you'll go in at that level, gear "
     "and all. Bring {boss} down and come back to any board. Every boss on the way pays Waymarks too.",
     "{boss} is down, the old way, and {dungeon} remembers you for it. Your marks are under the board."),
    ("Back Through {dungeon}",
     "A notice in a careful hand, signed by the old hands at the board: the young ones running {dungeon} could use a "
     "veteran beside them, at their level, not yours. Pick Timewalking at the door and you'll be level {level} for the "
     "run. Clear it to {boss} and report to any board.",
     "Cleared to {boss} at level {level}, and nobody had to carry anybody. The pouch under the board is yours."),
    ("The Old Road to {boss}",
     "Pinned under a sketch of the dungeon's door: {dungeon} is on today's timewalking, and the board wants it run at "
     "level {level}, the way it was built to be. Choose Timewalking at the door. Bringing down {boss} at the end is "
     "the proof the board wants, and the Waymarks are waiting.",
     "{boss} again, after all this time, and at level {level}. The board pays for that. Your marks are in the box."),
]

# =====================================================================================================================
# GATHERING NOTICES: {n}, {item} and {who}. Raw goods off the land, handed in at any board.
# Kyle, 3 Dec 2026: "a gathering tab".
# =====================================================================================================================
GATHER_POSTERS = {
    "mining": ["the Bulwark's smelters", "Forgemaster Garrun of Onyxhollow", "the Ashclaim Works"],
    "herbalism": ["Light's Hope's field apothecary", "the Royal Apothecary Society", "a Moonglade druid"],
    "skinning": ["a Timbermaw hidewright", "a Mojache tanner", "the Pale Watch's quartermaster"],
    "fishing": ["the Lastlight mess hall", "Cinderwharf's harbour cooks", "the Talrendis galley"],
    "woodcutting": ["Timbermaw Hold's carvers", "the Lastlight skiff yard", "a Freewind timberwright"],
}
GATHER_NOTICES = [
    ("Wanted in Bulk: {item}",
     "Posted by {who}: {n} {item}, raw and unsorted, and they'll do the sorting themselves. Stores run low faster "
     "than anyone planned for. They don't care where it comes from, so long as it's honest. Bring it to any board "
     "and the marks are yours."),
    ("Short on {item}",
     "A notice from {who}, written twice over where the rain got at it: they're short {n} {item} and the next "
     "caravan's a week out. Whoever brings it in gets paid in marks today. It's plain work, but it's work that "
     "matters. Any board will take the load."),
    ("A Load of {item}",
     "Pinned by {who}: {n} {item}, gathered fresh and brought to a board. There's no rush on it, but there's no "
     "surplus either. The board pays in marks the moment it's handed over. You know where to find it, and so does "
     "everyone else, so be quick."),
]
GATHER_DONE = [
    "That's the whole load, weighed and tallied. It'll go out on the next cart. The marks are in the box under the "
    "board.",
    "Good, clean goods, and more than enough. Somebody's going to have an easier week because of you. Marks under "
    "the board.",
    "Counted twice and it comes out right both times. Thank you for the haul. Your marks are in the box.",
]

# Crafting orders that want two things made: {a} and {b} are "6 Linen Tunic" style counts with the name.
CRAFT_PAIR_NOTICES = [
    ("A Double Order from {short}",
     "Posted by {who}, who clearly ran out of patience with the last crafter: {a}, and {b} besides. They want both "
     "halves of the order in one delivery, not in dribs and drabs. It's twice the work, and the board pays for it. "
     "Bring the lot to any board."),
    ("Outfitting Order: {short}",
     "A long notice from {who}: they're kitting out a new post, and they need {a} and {b} before it opens. Nobody "
     "else on the board has the trade to fill it. Make the whole order and hand it in together. Any board will take "
     "it, and the marks are waiting."),
]

# =====================================================================================================================
# BUNDLES: one a day on the Crafting tab and one on the Gathering tab, worth a lot more marks (Kyle, 3 Dec 2026: "mixed
# bundles worth a lot more marks. Or crafting master ones where they request high level or gathering master or jack
# of trades style crafting. Don't skimp out."). {list} is the order written out, {trade} the trade where there's one.
# =====================================================================================================================
BUNDLE_NOTICES = {
    "master_craft": [
        ("Master {Trade}: A Commission",
         "A sealed commission, posted by {who}, and they've asked for the best {trade} the board can find: {list}. "
         "It's high work and they know it, so the pay's high to match. Whoever fills it can call themselves a master "
         "of the trade for a day. Bring the whole commission to any board."),
        ("Wanted: A Master's Hand at {Trade}",
         "Pinned by {who}, in ink that hasn't quite dried: {list}, every piece of it top work. They've turned away "
         "three crafters already this month. Nobody's asking how you came by it, only that it's right. The marks are "
         "generous, and any board will take the lot."),
    ],
    "jack": [
        ("Jack of All Trades",
         "A notice from {who}, and it's a strange one: {list}. No single crafter in the world has every one of those "
         "trades, and they know it. Make what you can, buy what you can't, and bring the whole bundle in together. "
         "It pays like three orders in one, because it is."),
        ("A Bit of Everything",
         "Posted by {who}, and they're clearly setting up somewhere new: {list}. It's a forge's worth of work, a loom's "
         "and a still's, all on one sheet of paper. Anyone who can put it together gets paid handsomely. Any board "
         "takes the bundle."),
    ],
    "mixed": [
        ("A Mixed Bundle for {who_short}",
         "Posted by {who}: {list}, raw and finished together in one delivery. They're stocking a whole outpost and "
         "they'd rather have one runner than six. The board pays well over the usual rate for it. Bring all of it "
         "to any board at once."),
        ("Stocking an Outpost",
         "A long notice from {who}, ticked down the side in red: {list}. Some of it's off the land and some of it's "
         "off a workbench, and they need the lot. Whoever brings it in gets paid like a quartermaster. Any board "
         "will take the bundle."),
    ],
    "master_gather": [
        ("Master {Trade}: The Big Haul",
         "Posted by {who}: {list}, all of it the high stuff, and all of it this week. Only someone who knows the "
         "trade properly will find that much in a day. The pay's better than any single order on the board. Bring "
         "the whole haul to any board."),
        ("A Master's Haul of {Trade}",
         "A notice from {who}, with a rough map pinned under it that doesn't help much: {list}. It's a hard day's "
         "{trade} for anyone, and they're paying for exactly that. Nobody minds where it came from. Any board will "
         "take the haul."),
    ],
    "provisioner": [
        ("Provisioner's Bundle",
         "Pinned by {who}: {list}, everything a camp needs off the land in one go. Those things don't usually "
         "travel together, but they do today. Whoever gathers the lot gets paid like it's three jobs. Any "
         "board will take the bundle."),
        ("Off the Land, All of It",
         "Posted by {who}, who's had a long season: {list}. It's a little of every gathering trade, and they'll "
         "take it from anyone who can bring it all at once. The marks are well over the usual. Bring the bundle to "
         "any board."),
    ],
}
BUNDLE_POSTERS = ["the Bulwark's quartermaster", "Lastlight's steward", "a Talrendis provisioner",
                  "the Light's Hope commissary", "an Aurelion house steward", "Timbermaw Hold's elders",
                  "Cinderwharf's harbourmaster", "the Pale Watch's quartermaster"]
BUNDLE_DONE = [
    "Every piece of it, counted and crated. That's a week's supply in one delivery. The marks are in the box under "
    "the board, and there are a lot of them.",
    "That's the whole bundle, and it's right down to the last one. Somebody's going to sleep easier tonight. Your "
    "marks are waiting under the board.",
]


# The other zones, in batches (each module adds to ZONES).
from tools import callboard_zones_a, callboard_zones_b, callboard_zones_c, callboard_zones_d, callboard_zones_e, callboard_zones_f  # noqa: E402,F401
from tools import callboard_zones_g  # noqa: E402,F401
from tools import callboard_zones_h  # noqa: E402,F401
from tools import callboard_zones_i  # noqa: E402,F401
from tools import callboard_zones_j  # noqa: E402,F401
from tools import callboard_zones_k  # noqa: E402,F401  (Silithus, 22 Dec 2026)
from tools import callboard_zones_l, callboard_zones_m  # noqa: E402,F401  (the Unwound Hours, 24 Dec 2026)
from tools import callboard_zones_n, callboard_zones_o, callboard_zones_p, callboard_zones_q, callboard_zones_r, callboard_zones_s  # noqa: E402,F401  (Thunvald, 28 Dec 2026: no board shows them until it's open)
