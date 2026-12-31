"""
The Coffer Ring's quests (18-22): the open ring, Farbeacon, the Underhang and the Bonded Vaults. Read by
tools/build_coffer_ring_quests.py, which holds them to every rule before anything is written. The brief is
docs/coffer_ring_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first person, five
or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 28 Nov 2026: "Ascendancy depot", "Lighthouse post", all four enemy kinds, "Ring / atoll", and the island as a
second road to the capital.

THE STORY
  ARRIVAL (18). You cross the light bridge from the Lenswold, where a reader counts the carts that only ever go one way,
    to Farbeacon. Lampkeeper Ivett Quayle has guided every one of the depot's skiffs in for a year, and she's kept her
    own count of what came off them.
  THE WRACK SHORE (18-20). The storms drive the rocs and harpies down to nest, and a keepers' skiff missed the light.
  THE GNAWED RIM (19-20). The west rim's being eaten from underneath, and the Gnawers come up toward the stores as if
    they can smell what's in them. The Underhang is where they come up.
  THE TITHE YARDS (19-21). The Ascendancy's depot under Depot-Marshal Hadria Vence: legionaries, lifters, the
    manifests, and the depot's skiffs signalling numbers at night.
  THE BONDED STORES (20-22). What was taken is waking up in storage. The finale is the Bonded Vaults: Vence has locked
    herself in the Strongroom with the most important thing they took, and the order she's keeping it under shows the
    capital asked for the Athenaeum's instruments before the Athenaeum's lamps ever came on. It answers nothing about the
    Gnawers, and it sends the player up the Sunward Causeway.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

CR = "coffer_ring"
UNDERHANG = "underhang"
VAULTS = "bonded_vaults"

# ---- Farbeacon
LAMPKEEPER, SIGNALLER, MENDER, SKIFFMASTER, HOSTESS = "cr_lampkeeper", "cr_signaller", "cr_mender", \
    "cr_skiffmaster", "cr_innkeeper"
# ---- out round the ring
BRIDGE, HUNTER, WATCHER, DOCKER = "cr_bridge_warden", "cr_wrack_hunter", "cr_rim_watcher", "cr_docker"

#: Farbeacon's keeper-at-arms gives a few plain jobs too (29 Nov 2026)
PIET = "cr_trainer"
HUB_GIVERS = {LAMPKEEPER, SIGNALLER, MENDER, SKIFFMASTER, HOSTESS, PIET}
#: every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody
AETHERIAN_GIVERS = {LAMPKEEPER, SIGNALLER, SKIFFMASTER, HOSTESS, BRIDGE, HUNTER, WATCHER, DOCKER, PIET}


def k(target, n, zone=CR):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=CR, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Cloudskate": [("crq_skate_membrane", "Cloudskate Wing-Membrane", "A sheet of thin, tough skin off a cloudskate's "
                    "wing. Light comes through it the colour of weak tea.")],
    "Nesting Thunderbeak": [("crq_thunder_feather", "Thunderbeak Feather", "A long grey flight feather that crackles "
                             "when it's stroked. It makes your hair stand up if you hold it too long.")],
    "Tithe Yard Inquisitor": [("crq_depot_manifest", "Depot Manifest", "A bound manifest under the Ascendancy's "
                               "sunburst, every crate off every skiff entered by number, with a column for where each "
                               "one's going next.", 0.6)],
    "Animated Ledger": [("crq_ledger_page", "Bonded Ledger Page", "A page torn out of a walking ledger. The entries "
                         "on it keep rewriting themselves in a hand that isn't anyone's.")],
}
STARTER_DROPS = {
    "Crated Specimen": [("crq_shipping_tag", "A Torn Shipping Tag", "A paper tag on a wire, torn off a crate. It gives a number, a weight, and a destination that's been scratched out.", 0.15)],
}
STARTER_IDS = {"crq_shipping_tag": "crx_a_torn_tag"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=CR, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
WRECK = (168, 113)             # the keepers' skiff that missed the light, on the Wrack Shore
PIER_END = (105, 126)          # the end of the Tithe Yards' pier, out over the Cloudwell
MILESTONE = (152, 166)         # the capital's milestone at the foot of the Sunward Causeway


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (18)
    A(Q("crx_every_cart_one_way", "Every Cart One Way", BRIDGE, 18, 19, "Bridge-Reader's",
        "The Lenswold sent me to keep the light bridge and count who crosses it. Every cart I've counted this year "
        "came over full and went back empty. The Bridge-Wind Sprite lives in the gusts off the Cloudwell, and it's "
        "started shoving people off the bridge, keepers and carters alike. The carters can look after themselves. "
        "Clear the sprites off the Lightbridge Landing so the keepers can cross.",
        [k("Bridge-Wind Sprite", 7)],
        "Keep low when they come at you. They're only wind, and wind goes over what's low.",
        "That's the first afternoon I haven't watched somebody grab the rail.\n\nGo on along the north road to "
        "Farbeacon, the lighthouse on the point. Ask for the lampkeeper. If anyone's counted more carts than me, "
        "it's her.",
        zone=CR))
    A(Q("crx_gulls_on_the_gallery", "Gulls on the Gallery", LAMPKEEPER, 18, 19, "Lampkeeper's",
        "Thirty years I've kept this light, and the gulls have never been this bold. The Stormcrest Gull nests on the "
        "beacon's gallery now, and when the lamp turns, they dive at it and crack the glass. A cracked glass throws "
        "the light wrong, and a skiff that follows a wrong light ends up on the Wrack Shore. Drive the gulls off the "
        "Lightbridge Landing and the rocks round the post.",
        [k("Stormcrest Gull", 8)],
        "They dive at anything bright. Don't wear anything that shines, or you'll get the whole flock.",
        "The gallery's quiet, and the glass might last the month.\n\nYou crossed the bridge with the carts, so you've "
        "seen them. Every one goes to the Tithe Yards, and every skiff out of the Yards goes on to the capital. I "
        "guide them in, and I count what comes off. Stay a while, and I'll show you my count.",
        zone=CR, nxt="crx_light_through_skin"))
    A(Q("crx_light_through_skin", "Light Through Skin", SIGNALLER, 18, 19, "Signaller's",
        "The beacon talks to the skiffs in flashes, and the flashes need shutters. The old shutters were cloudskate "
        "wing, because nothing else lets the light through soft enough to read in fog. The Cloudskate glides in off "
        "the Cloudwell along the north shore, and the wind's torn the last of my shutters to rags. Bring me fresh "
        "wing-membrane so I can stretch new ones.",
        [fetch("crq_skate_membrane", 5)],
        "They glide close to the ground on the landing. Catch them before they're off the edge.",
        "That's good skin, and enough for every shutter on the gallery.\n\nOnce they're up, I'll be able to read the "
        "depot's skiffs again. They flash back numbers at night, and I write them down. I don't know what the numbers "
        "mean. The lampkeeper says it's better if I don't, yet.",
        zone=CR, requires_quests=["crx_gulls_on_the_gallery"]))
    A(Q("crx_soup_for_the_wind", "Soup for the Wind", HOSTESS, 18, 19, "Hostess's",
        "The wind off the Cloudwell gets into your bones, and the only thing that gets it out again is liferoot "
        "soup. I've run out, and the keepers are getting short with each other, which on a post this size is "
        "dangerous. It grows in the lee of the rocks all round the ring, wherever the wind can't reach. Bring me "
        "liferoot, as much as you can find, and I'll have a pot on by dark.",
        [gather("herb_liferoot", 6)],
        "Look on the inner side of the boulders. It's always growing where the wind isn't.",
        "That's a pot and a half, and the keepers will be civil by morning.\n\nSit down and have a bowl. You've "
        "earned it, and the lampkeeper will want you warm before she starts talking about the depot. She's been "
        "saving it up for somebody.",
        zone=CR))
    A(Q("crx_liniment_for_the_bridge", "Liniment for the Bridge", MENDER, 18, 19, "Mender's",
        "The reader on the light bridge has been grabbing the rail so hard she's torn the skin off her palms. She "
        "won't come in to have it seen to, because then nobody's counting the carts. I was a nurse in Ibadan, and I "
        "know a patient who won't leave her post. Take her this liniment and tell her to put it on before she sleeps. "
        "She's at the Lightbridge Landing, on the north-west.",
        [deliver("crq_liniment", "Take Folake's liniment to Reader Ysa Ottery on the light bridge")],
        "Tell her it stings for a minute and then it doesn't. If she argues, tell her I said so.",
        "The mender sent this? She's never even met me.\n\nThank her for me. Tell her I'll come in when the carts "
        "stop, which means I'll be waiting a while. My hands will be grateful anyway.",
        grant_items=carry("crq_liniment", "Folake's Liniment", "A small tin of green salve that smells of camphor "
                          "and the sea. It's labelled in a hand that writes the way doctors do."),
        turn_in_npc_id=BRIDGE, zone=CR))

    # ============================================================================== THE WRACK SHORE (18-20)
    A(Q("crx_down_from_the_storm", "Down from the Storm", HUNTER, 18, 19, "Wrack-Hunter's",
        "The storms on the east of the ring bring the big birds down out of the sky to nest. The Wrack Roc takes the "
        "nest stacks, and the Wrack Harpy takes whatever the rocs leave. Between them they've driven every goat off "
        "the shore and started on the keepers' stores. I hunt what I can and leave what I can't, and I can't leave "
        "this. Thin them out on the Wrack Shore.",
        [k("Wrack Roc", 6), k("Wrack Harpy", 4)],
        "The rocs come in off the wind. Stand where the wind's in your face and you'll see them coming.",
        "The stacks are quieter, and I've counted fewer wings over the shore this evening.\n\nThey'll come back with "
        "the next storm, they always do. But the harpies won't be bold enough to come near the post again for a "
        "while, and that's what I wanted.",
        rewards=[("main_hand", "weapon", "staff", "agility"), ("legs", "armor", "leather", "agility"),
                 ("chest", "armor", "mail", "agility")],
        zone=CR))
    A(Q("crx_the_skiff_that_missed", "The Skiff That Missed", SKIFFMASTER, 18, 19, "Skiffmaster's",
        "One of our skiffs didn't come in three nights ago. The pilot was following the beacon, and the gulls had "
        "cracked the glass, so the light threw wrong and she followed it onto the Wrack Shore. I've had word she's "
        "alive and walked back. The skiff isn't, and its log's still aboard. Go down the east shore and find the "
        "wreck for me, and see what's left of it.",
        [explore(*WRECK, "Find the keepers' wrecked skiff on the Wrack Shore")],
        "It went down past the nest stacks, south of the big gap. There'll be rocs on the way.",
        "Broken in half on the rocks, and the log's soaked through.\n\nThere's one thing she wrote before the end: "
        "that the depot's skiffs were showing no lights at all that night. They fly dark when they've got something "
        "they don't want the beacon to see. The lampkeeper will want to hear that.",
        zone=CR))
    A(Q("crx_storm_in_the_glass", "Storm in the Glass", LAMPKEEPER, 19, 20, "Squall-Ward",
        "The storms over the Wrack Shore have started leaving something behind. The Squall Wraith is a squall that's "
        "forgotten to blow itself out, freezing rain with a shape to it. They drift up the shore toward the beacon, "
        "and when one passes the lamp, the glass frosts over and the light goes dim. A dim light on a stormy night "
        "is worse than none. Put the wraiths down on the Wrack Shore.",
        [k("Squall Wraith", 7)],
        "They're cold enough to stick your hands to your weapon. Keep moving and you'll stay warm.",
        "The glass is clear, and the beam's reaching the far side of the Cloudwell again.\n\nThe skiffmaster told me "
        "about the dark skiffs. I've seen them too, and I've counted them, and none of them are on the depot's "
        "manifests. When you're ready, I'll ask you to help me prove it.",
        zone=CR))
    A(Q("crx_thunderbeak_feathers", "Thunderbeak Feathers", SIGNALLER, 19, 20, "Thunderbeak",
        "The beacon's signal lamp runs on a spark, and the spark runs on a coil, and the coil's wound with thunderbeak "
        "feather, because nothing else carries a storm's charge so well. The Nesting Thunderbeak breeds on the "
        "Wrack Shore after every storm. My coil's burned through, and without it I can only signal in daylight. "
        "Bring me feathers from the thunderbeaks on the Wrack Shore.",
        [fetch("crq_thunder_feather", 5)],
        "Hold them by the quill, not the vane. They'll give you a jolt otherwise.",
        "That'll wind a coil for the year, and some left over.\n\nI read the depot's skiffs last night by the new "
        "spark. They flashed the same number three times, and then a word I've only seen on Lenswold letters: "
        "Meridian. I wrote it down and I've told nobody but you and the lampkeeper.",
        zone=CR))
    A(Q("crx_the_squallmother", "The Squallmother", SKIFFMASTER, 19, 20, "Squallmother's",
        "There's one roc on the Wrack Shore bigger than the rest, and she comes down with every storm and goes back up "
        "with it. The Squallmother takes skiffs, not goats. She's had two of ours in ten years, and she was circling "
        "the wreck the night it went down. If she's left, she'll have the next one too. Find the Squallmother on the "
        "Wrack Shore and bring her down.",
        [k("The Squallmother", 1)],
        "She comes in on the storm's front edge. Fight her with the wind behind you, not in your face.",
        "She's down, and the shore's lost its worst bird.\n\nI'll fly the next skiff out myself, to show the pilots "
        "it's safe. And I'll fly it past the Yards with every light we've got burning, to show the depot we've seen "
        "them flying dark.",
        zone=CR))

    # ============================================================================== THE GNAWED RIM (19-20)
    A(Q("crx_thinner_than_it_looks", "The Rim Is Giving Way", WATCHER, 19, 20, "Rim-Watcher's",
        "The west rim's being eaten from underneath, and you can feel it go soft under your boots. The Gnawer "
        "Rimclimber comes up over the edge, and the Rim Gnawer Drone follows it, grinding the rock to dust. The crews "
        "in the Reaches said these things eat anchors, and the Ring hasn't got any, so I'd like to know what they're "
        "after. Stop them coming up over the Gnawed Rim.",
        [k("Gnawer Rimclimber", 8), k("Rim Gnawer Drone", 4)],
        "Keep your weight off the edge. If the rock sounds hollow, it's already gone.",
        "The rim's quiet for now, and nothing new's come over since you started.\n\nThey weren't eating the rim, "
        "not really. They chewed straight through it and kept going, along the inside toward the Bonded Stores. "
        "Whatever the Ascendancy's keeping in there, the Gnawers can smell it.",
        zone=CR))
    A(Q("crx_rock_that_walks", "Rock That Walks", MENDER, 19, 20, "Rock-Breaker's",
        "Three keepers this week with crushed feet, and every one of them says the rock fell on them. The Gnawers "
        "hollow the rim out, and what's left over doesn't always stay rock. The Chewed Rock Elemental is the hollowed "
        "stone that got up and started walking. I can set bones, but I'd rather not set any more. Break the walking "
        "rock on the Gnawed Rim.",
        [k("Chewed Rock Elemental", 6)],
        "Mind its fists. Whatever's holding it together is mostly holes, so hit it where the holes are.",
        "No crushed feet since yesterday, and I'll take that.\n\nOne of the keepers brought me a lump of the rock you "
        "broke. It's full of tunnels no wider than a finger, all running the same way, toward the south. I've seen "
        "worm-eaten wood that looked like that, but never stone.",
        zone=CR))
    A(Q("crx_the_rims_mouth", "The Rim's Mouth", MENDER, 20, 21, "Rim's Mouth",
        "There's something big at the end of the Gnawed Rim, and the watcher calls it the Rim's Mouth. It hangs "
        "half over the edge and grinds the rock away a cartload at a time, and the keepers who've got near it come to "
        "me with burns on their skin from the crystal dust. Ferris won't go near it any more, and he's the bravest "
        "man on the Ring. Find the Rim's Mouth on the Gnawed Rim and finish it before it eats the path.",
        [k("The Rim's Mouth", 1)],
        "Wrap your face before you go. The dust it throws up's worse than the bite.",
        "Ferris came in to tell me himself, and he hasn't been through that door since spring.\n\nI cleaned out three "
        "of your cuts while he talked. The dust in them glows faintly, even now. Whatever these things are, they "
        "carry the crystal they eat around with them, and they're getting more of it every year.",
        zone=CR))
    A(Q("crx_where_they_come_up", "Where They Come Up", SIGNALLER, 19, 20, "Underhang",
        "The watcher's found where the Gnawers come up. There's a hole under the west rim, the Underhang, where the "
        "rock's a shell over open sky, and they've chewed right through the island from below. The Rim-Eater chewed "
        "the hole in the first place, and it's still down there, bigger than a skiff. If it's left, there won't be a "
        "west rim in a year. Go down into the Underhang and kill it.",
        [boss("The Rim-Eater", UNDERHANG)],
        "It eats the ledge you're standing on. Keep moving, and don't fight it with the drop behind you.",
        "It's dead, and the watcher says the rim's stopped humming under his feet.\n\nThe hole it chewed runs right "
        "through, and you can see the cloud underneath. The Gnawers came up and went south along the inside, every "
        "one of them, toward the Yards. They're going where the Ascendancy's keeping what it took.",
        zone=CR, elite=True))

    # ============================================================================== THE TITHE YARDS (19-21)
    A(Q("crx_the_crates_ask_back", "The Crates Ask Back", DOCKER, 19, 20, "Dockhand's",
        "I load the depot's skiffs, and I've loaded some strange things, but the crates never used to move. The Cargo "
        "Lifter Construct carries the crates from the stores to the docks, and since the stores woke up, the lifters "
        "have started carrying them back again, and anyone in the way. I've been under two of them this week. Break "
        "the lifters in the Tithe Yards before they flatten somebody who isn't me.",
        [k("Cargo Lifter Construct", 6)],
        "They don't look at what they're carrying. Stand where the load would be and they'll walk into you.",
        "The yard's still, and the crates are where we stacked them, for now.\n\nI'll tell you something I shouldn't. "
        "The crates the lifters kept carrying back were all from the same skiffs, the ones off the Lenswold. Whatever's "
        "in them wanted to stay here. I've stopped asking what's in them, but I've started wondering.",
        zone=CR))
    A(Q("crx_their_count_and_mine", "The Crates Don't Add Up", LAMPKEEPER, 20, 21, "Lightkeeper's",
        "For a year I've counted every crate off every skiff, and the depot keeps its own count in the manifests. The "
        "Tithe Yard Inquisitor carries the manifests, sealed under the sunburst. If their count matches mine, I'm a "
        "suspicious old woman and I'll say so. If it doesn't, then the dark skiffs are carrying something the "
        "Ascendancy won't write down. Bring me one of their manifests.",
        [fetch("crq_depot_manifest", 1)],
        "They keep the manifests on their belts and they won't hand them over. You'll have to take one.",
        "Every crate's on it, numbered, and the numbers stop where mine keep going.\n\nForty-one crates came off the "
        "dark skiffs, and not one of them's on the manifest. They all went into the Bonded Vaults, under the Yards, "
        "and the Depot-Marshal went in after them and hasn't come out. I want to know what's in those crates.",
        zone=CR, nxt="crx_what_they_took"))
    A(Q("crx_no_passengers", "No Passengers", SKIFFMASTER, 20, 21, "Skiff-Freer's",
        "The depot's taken to grounding our skiffs whenever theirs come in, so nobody sees what comes off. The Tithe "
        "Yard Legionary marches our pilots off the docks, and the Yard Gravity Binder holds our skiffs down so they "
        "can't lift until the depot's done. I've two skiffs pinned to the Yards' dock right now with keepers aboard. "
        "Break the hold the Tithe Yards have on them.",
        [k("Tithe Yard Legionary", 8), k("Yard Gravity Binder", 3)],
        "Go for the binders first. The moment they drop, our skiffs lift, and the legionaries won't know what to do.",
        "Both skiffs lifted, and the pilots are in the hostess's kitchen telling everyone.\n\nThey saw the depot's "
        "dark skiff unloading while they were pinned. Long crates, they said, the kind you'd pack a telescope in. "
        "Every one went down the loading stair into the Bonded Vaults.",
        zone=CR))
    A(Q("crx_the_pier_at_night", "The Pier at Night", SIGNALLER, 20, 21, "Night-Signal",
        "The depot's skiffs signal back from the end of the Yards' pier, out over the Cloudwell, and they only do it "
        "at night. From Farbeacon I can only read half the flashes, because the pier lamp's in the way. Somebody who "
        "stood at the end of the pier could see the whole signal and the skiff answering it. Go and stand at the end "
        "of the Tithe Yards' pier and tell me what you see.",
        [explore(*PIER_END, "Stand at the end of the Tithe Yards' pier, over the Cloudwell")],
        "Go after dark if you can. They don't signal while the beacon's sweeping the Yards.",
        "Three flashes, the number again, and then a long one pointed south-east, toward the Causeway.\n\nThat's a "
        "skiff being told where to go next, and the only place south-east of the Ring is the capital. Whatever's in "
        "the Bonded Vaults isn't staying. They're waiting for the order to ship it.",
        zone=CR))
    A(Q("crx_the_tallymaster", "The Tallymaster", HOSTESS, 21, 22, "Tallymaster's",
        "The depot's Tallymaster eats in my kitchen when the Yards' cook is drunk, and he talks with his mouth full. "
        "Tallymaster Benedek Penhallow keeps the depot's books, and he's the one who decides what goes on a manifest "
        "and what doesn't. Last night he boasted that half the Yards don't exist on paper. He's in the Tithe Yards "
        "with his ledger and his guards. Find him, and stop him keeping two sets of books.",
        [k("Tallymaster Benedek Penhallow", 1)],
        "He never goes anywhere without his guards. Take them first, he's soft without them.",
        "He won't be eating my soup again, and I can't say I'm sorry.\n\nThe pilots found his second ledger in his "
        "coat afterwards. Every unlisted crate's in it, with one line beside each: Strongroom, by order of Aurelion. "
        "The lampkeeper has it now, and she's gone very quiet.",
        zone=CR))

    # ============================================================================== THE BONDED STORES (20-22)
    A(Q("crx_woken_in_the_crates", "Woken in the Crates", DOCKER, 20, 21, "Store-Breaker's",
        "Everything we brought over from the Lenswold has woken up in the stores. The Woken Instrument floats out of "
        "its crate and starts taking readings of anyone who comes near, and the Crated Specimen breaks its crate "
        "open from the inside the way it must have broken its case at the Athenaeum. The depot won't send anyone in, "
        "so it's dock hands like me. Clear the Bonded Stores so we can get the doors shut again.",
        [k("Woken Instrument", 6), k("Crated Specimen", 4)],
        "The instruments only fire when they've finished a reading. Get close before they've measured you.",
        "The stores are quiet, and I've got the big doors barred.\n\nEvery instrument you broke was pointing the "
        "same way when it went down, toward the Bonded Vaults' door. They're still measuring the thing they were "
        "built to measure, and it's in there now.",
        zone=CR))
    A(Q("crx_walking_ledgers", "Walking Ledgers", HOSTESS, 20, 21, "Ledger-Burner's",
        "The depot's ledgers have got up off their shelves in the Bonded Stores and started walking about. The "
        "Animated Ledger stamps anyone it finds as stores, and the dock hands who've been stamped won't stop shaking. "
        "The lampkeeper thinks the pages will tell us what's been hidden in the Vaults, because a ledger can't help "
        "writing things down. Bring me pages from the ledgers in the Bonded Stores.",
        [fetch("crq_ledger_page", 5)],
        "Tear the pages from the back. That's where the newest entries are.",
        "The entries keep moving, but they keep coming back to the same word.\n\nMeridian, again, and a date four "
        "hundred years old, the winter the Athenaeum shut its doors. The capital's been waiting for that building to "
        "open since before anyone alive was born.",
        zone=CR))
    A(Q("crx_keep_it_sealed", "Keep It Sealed", MENDER, 21, 22, "Unlisted",
        "One crate in the Bonded Stores has no number on it, only a label that says keep sealed, and somebody opened "
        "it. The dock hands call what came out Item Four Hundred and Six, because that's the space it left on the "
        "shelf. Two of them came to me with burns shaped like a lens. I've treated a lot of strange things since the "
        "sky broke, but never a sunburn from indoors. Find Item Four Hundred and Six in the Bonded Stores and stop it.",
        [k("Item Four Hundred and Six", 1)],
        "It holds people still while it looks at them. Don't stand alone in front of it.",
        "Stopped, and the burns on my patients have stopped spreading.\n\nThe dock hands brought me the label off its "
        "crate. Under the keep sealed, somebody had written in tiny letters: property of the Meridian Athenaeum, "
        "taken for safekeeping. They didn't say whose safekeeping.",
        zone=CR))
    A(Q("crx_what_they_took", "What They Took", LAMPKEEPER, 21, 22, "Bond-Breaker's",
        "Every crate off the dark skiffs went into the Bonded Vaults, and the Tallymaster's ledger says every one was "
        "for the Strongroom, by order of the capital. Depot-Marshal Hadria Vence went down the loading stair after "
        "them and locked herself in the Strongroom. She won't come out, and she won't let anything else out either. "
        "I've guided those skiffs in for a year without asking what they carried. Go down into the Bonded Vaults and "
        "find out what Depot-Marshal Hadria Vence is guarding.",
        [boss("Depot-Marshal Hadria Vence", VAULTS)],
        "She'll bind you with the Ascendancy's seal, and at the end she'll break the Strongroom's seal rather than "
        "lose what's behind it. Be ready for both.",
        "She's dead, and you've seen what was behind her.\n\nThe Athenaeum's great needle, crated and labelled, still "
        "pointing down. And the order she kept it under, sealed in Aurelion and dated the year the Athenaeum shut. The "
        "capital asked for those instruments four hundred years ago and waited for the doors to open. I don't know "
        "what they wanted it for. I know the Causeway goes to them, and I'll guide you up it myself.",
        zone=CR, requires_quests=["crx_their_count_and_mine"], elite=True))
    A(Q("crx_the_sunward_causeway", "The Sunward Causeway", SKIFFMASTER, 21, 22, "Causeway",
        "The depot's skiffs follow the Sunward Causeway off the south-east of the Ring, and so does the old road to "
        "the capital. There's a milestone at the foot of it older than the depot, older than Farbeacon, that marks "
        "the distance to Aurelion. The lampkeeper wants you to stand at it and see the road for yourself before you "
        "decide whether to take it. Go to the foot of the Sunward Causeway and find the milestone.",
        [explore(*MILESTONE, "Find the capital's milestone at the foot of the Sunward Causeway")],
        "It's past the Yards on the south-east, where the ring runs out into the spit. Watch for the sentinels.",
        "You've seen it, then, the road running out into the cloud toward the capital.\n\nThe depot's skiffs go up it "
        "every week. Most travellers take the Crownlands to Aurelion, but this road's quicker and quieter, if you "
        "don't mind the company. Whichever way you go, go carefully, and come back and tell us what you find.",
        zone=CR))
    # ---- on to the Crownlands (29 Nov 2026): the Sunward Causeway runs on to the Sun Road, and the one open house there
    A(Q("crx_soup_for_ardenhall", "Soup for Ardenhall", HOSTESS, 21, 22, "Courier's",
        "My sister Mirelle keeps the guesthouse at Ardenhall, the estate of House Ardenne, at the end of the Sunward "
        "Causeway. The house has opened its gates to the people coming down from the broken north, and she writes "
        "that she's feeding a meadow full of them on what the levy leaves. I've packed her my spice box, so at least "
        "the soup tastes of something. Follow the Causeway west onto the Sun Road, and go north to the Middle Plaza, "
        "then east over the bridge to the house's island.",
        [deliver("crq_spice_box", "Take Bette's spice box to Housekeeper Mirelle Aske in Ardenhall")],
        "Tell her it's the good pepper, and not to give it all away in the first week.",
        "Bette's spice box! She's sent the good pepper, the old miser, and I'll give half of it away by Friday.\n\n"
        "You came up the Causeway, then. You'll have seen the soldiers on the road. Stay, and help us. The Matriarch "
        "will tell you everything that's wrong round here, and it's a long list.",
        grant_items=carry("crq_spice_box", "Bette's Spice Box", "A small lacquered box of spices, pepper and dried "
                          "herbs in twists of paper, a note on top that says don't give it all away."),
        turn_in_npc_id="ad_innkeeper", requires_quests=["crx_the_sunward_causeway"]))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("crx_harpies_on_the_shore", "Harpies on the Shore", PIET, 18, 19, "Keeper-at-Arms'",
        "A post at the edge of the sky gets visitors with teeth, and this week it's the Wrack Harpy. They come in off "
        "the Wrack Shore and shriek at the keepers on the wall until nobody can hear the signals. Thin them out on "
        "the Wrack Shore for me.",
        [k("Wrack Harpy", 6)],
        "Cover your ears when they open their mouths. It's the shriek that does the damage.",
        "The wall's quiet, and the signaller can hear himself think.\n\nHe says that's a mixed blessing. I've "
        "told him to keep it to himself.",
        zone=CR))
    A(Q("crx_rock_on_the_rim", "Rock on the Rim", PIET, 19, 20, "Keeper-at-Arms'",
        "The Chewed Rock Elemental climbs up out of the Gnawed Rim and walks toward the post like it's got somewhere "
        "to be. I'd rather it didn't get there. Break them up on the Gnawed Rim, and I'll keep the wall for the "
        "things with teeth.",
        [k("Chewed Rock Elemental", 5)],
        "They're full of holes. Hit them where they're thinnest, and they'll fold.",
        "Broken, every one, and the rim's a little quieter.\n\nThe watcher says the holes in them match the holes "
        "in the rock. I don't want to know what that means.",
        zone=CR))
    A(Q("crx_sentinels_on_the_causeway", "Sentinels on the Causeway", PIET, 21, 22, "Keeper-at-Arms'",
        "The Causeway Sentinel holds the road off the ring for the Ascendancy, and they've started turning back our "
        "own skiffs' crews when they walk out to fish. A keeper should be able to walk to the end of her own island. "
        "Clear the sentinels off the Sunward Causeway.",
        [k("Causeway Sentinel", 5)],
        "They hold the road in pairs. Break one, and the other's got to choose.",
        "The crews walked out to the end of the Causeway this morning and caught their supper.\n\nThe depot will "
        "send more sentinels, and it can. We'll be out fishing.",
        zone=CR))
    A(Q("crx_a_torn_tag", "A Torn Tag", "item:crq_shipping_tag", 20, 21, "Shipping-Tag",
        "Item four hundred and twelve weighs two stone, and the contents are marked living. The destination's been "
        "scratched out, and under it someone's pencilled the capital, don't open. Dockhand Tobin Ashgrove loads the depot's skiffs, and he'd know where "
        "this one went.",
        [deliver("crq_shipping_tag", "Take the shipping tag to Dockhand Tobin Ashgrove in the Tithe Yards")],
        "It says living. Somebody's packed something alive in a crate.",
        "Four hundred and twelve. I loaded that one, and it was breathing through the slats.\n\nIt went on the "
        "capital skiff with the instruments. I didn't ask what it was. I'm starting to wish I had.",
        zone=CR, turn_in_npc_id=DOCKER))
    return out
