"""
The Gilded Canopy's quests (10-16): the open map, Loftwood, the Glimmerpools and Rootmother's Hollow. Read by
tools/build_gilded_canopy_quests.py, which holds them to every rule before anything is written. The brief is
docs/gilded_canopy_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first person, five
or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 28 Nov 2026: "The trees are actually growing faster since the world tree touched the continent. Rampant growth",
"A hanging village", "Tree-keepers", "split", "hint only", and all four enemy kinds.

THE STORY
  ARRIVAL (10-11). You come over the Longspan's bough, where a Pruner's cutting it back before it pulls the span down,
    and up the lift into Loftwood. The Keepers of the Bough are split: Elder-Keeper Sylvane Rook's Bloomwardens say the
    surge is the sky healing, Shearwarden Halden Moor's Pruners say it'll strangle everything. Archivist Oriel Fane
    keeps the numbers, and the numbers say they're both right.
  THE GOLD WILDS (11-13). The beasts have doubled in a year. The hunters can't keep up, and the archivist wants to know
    how big is too big.
  THE STRANGLED SANCTUARY (12-14). The growth walks. The old sanctuary's being swallowed, the keepers buried there
    don't rest, and something under it is drinking the sap from the glowing pools: Lanternjaw, in the Glimmerpools.
  THE FELLING CAMP (13-15). The Ascendancy has come to cut the gold-wood for the capital's engines whatever the keepers
    say. A feller who walked out tells you what the trees sound like when they fall.
  THE ROOTWARD (14-16). At the south edge the roots are breaking the surface, and the Gnawers are climbing up behind
    them, and the bite spreads into the wood. Sylvane and Halden finally agree on one thing. The finale is Rootmother's
    Hollow, under the fastest-growing tree, where the surge and whatever's below meet. It answers nothing about the
    Gnawers, and it makes the question bigger for the Lenswold's scholars.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss

GC = "gilded_canopy"
LW = "loftwood"
POOLS = "glimmerpools"
HOLLOW = "rootmothers_hollow"

# ---- out in the Canopy
WREN, KESTA, ASTER, JOREN, BRYN = "gc_branch_pruner", "gc_wilds_hunter", "gc_bloomwarden", "gc_defector", \
    "gc_root_watcher"
# ---- Loftwood
SYLVANE, HALDEN, ORIEL, PETREL, GARRICK, ROSALIND = "lw_sylvane", "lw_halden", "lw_oriel", "lw_petra", "lw_garrick", \
    "lw_mender"
#: the inn and the lift give a few too (29 Nov 2026: the Canopy was short of quests for 12-16)
AUREL, ODRAN = "lw_innkeeper", "lw_lift_keeper"
BEL, HOBB, NESSA, DUNN = "lw_tf_market_fruiterer", "lw_tf_garden_beekeeper", "lw_tf_landing_hauler", \
    "lw_tf_lodge_sharpener"

#: the Horde envoy, who pays his own people's rep (29 Nov 2026)
ENVOY = "lw_envoy"
ENVOY_FACTIONS = {ENVOY: "thunder_bluff"}
HUB_GIVERS = {ENVOY, SYLVANE, HALDEN, ORIEL, PETREL, GARRICK, ROSALIND, AUREL, ODRAN, BEL, HOBB, NESSA, DUNN}
#: every Aetherian giver pays the Aetherians; Rosalind is Earthborn and pays nobody
AETHERIAN_GIVERS = {WREN, KESTA, ASTER, JOREN, BRYN, SYLVANE, HALDEN, ORIEL, PETREL, GARRICK, AUREL, ODRAN, BEL, HOBB,
                    NESSA, DUNN}


def k(target, n, zone=GC):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=GC, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Canopy Python": [("gcq_python_scale", "Gold-Flecked Python Scale", "A python scale the size of a man's palm, flecked "
                       "with gold where the leaves it lay in rubbed off on it. The old ones were the size of a coin.")],
    "Mosshorn Elk": [("gcq_antler_tine", "Mosshorn Antler Tine", "The tip of an elk's antler with moss growing on it and "
                      "a tiny gold flower open in the moss. It's grown two rings in a year, where it should've grown one.")],
    "Felling Overseer": [("gcq_felling_writ", "Felling Writ", "A sealed order on heavy paper, stamped with the Ascendancy's "
                          "sunburst. It lists the Canopy's trees by girth, and the biggest are marked first.", 0.6)],
}
STARTER_DROPS = {
    "Sanctuary Shade": [("gcq_grave_token", "A Keeper's Grave-Token", "A small bronze token of the kind the keepers bury with their dead, a name and a tree stamped into it.", 0.15)],
}
STARTER_IDS = {"gcq_grave_token": "gcx_a_keepers_token"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=GC, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
TEMPLE_MARKS = (82, 72)        # the growth marks cut in the Sunmother's tree temple steps
SANCTUARY_POOL = (26, 88)      # the sacred pool in the Strangled Sanctuary
FASTEST_ROOTS = (66, 150)      # where the fastest tree's roots break the surface


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (the Branchfall, Loftwood)
    A(Q("gcx_the_bough_that_grew", "The Bough That Grew", WREN, 10, 11, "Longspan",
        "This bough wasn't here last spring. It grew straight across the gap and wrapped itself round the Longspan's "
        "anchor, and if I don't cut it back it'll pull the whole span down. I can't cut with a Giant Canopy Squirrel "
        "chewing on my rope every time I turn round, and there are dozens of them now. They're the size of wolves, and "
        "they've learned that rope tastes of tar. Clear them off the Branchfall so I can work.",
        [k("Giant Canopy Squirrel", 6)],
        "Don't let their size fool you, they're quick. Stand with your back to a trunk and let them come to you.",
        "That's the first quiet hour I've had up here in a week.\n\nI'll have the bough back off the anchor by dark. "
        "Halden needs to see what I cut out of it, though, because he won't believe me otherwise.",
        nxt="gcx_what_the_bough_was_hiding"))
    A(Q("gcx_what_the_bough_was_hiding", "What the Bough Was Hiding", WREN, 10, 11, "Bough-Runner",
        "When I cut into the bough, I found the old span cable grown right through the middle of it. The wood's closed "
        "round iron in a single year, and that's not supposed to be possible. Take this cross-section up the lift to "
        "Shearwarden Halden in Loftwood and put it in his hands. The lift's at the Sunmother's foot, on the big island "
        "south of here. He'll know what it means, and he'll be angry about it.",
        [deliver("gcq_bough_section", "Take Wren's bough section to Shearwarden Halden in Loftwood")],
        "Hold it by the bark, the cut face is still weeping sap and it burns. Ask the mender about it if it gets you, she's seen worse.",
        "Iron, grown through in a season.\n\nI'm Halden Moor, and I lead the Pruners. Sylvane will tell you this is "
        "the sky healing itself. I'll tell you it's a forest eating its own bridges, and you've just carried the proof "
        "up my lift.",
        grant_items=carry("gcq_bough_section", "Wren's Bough Section", "A slice of gold-wood the width of a cartwheel, "
                          "with a rusted span cable grown through the middle of it."),
        turn_in_npc_id=HALDEN, requires_quests=["gcx_the_bough_that_grew"]))
    A(Q("gcx_the_marks_on_the_steps", "The Marks on the Steps", ORIEL, 10, 11, "Hallward",
        "Every keeper who's served the Sunmother has cut a mark on the tree temple's steps to show where the bark came "
        "to in their year. There are nine hundred years of marks on those steps, and they climb a finger's width every "
        "decade. This year the bark's gone up a full hand. I need someone to go down and see the steps with their own "
        "eyes, because both sides of this hall think I've been fiddling the numbers. The temple's on the Sunmother, west "
        "of the lift.",
        [explore(*TEMPLE_MARKS, "See the growth marks on the tree temple's steps")],
        "Bring me a number, not an opinion. I've had enough opinions this year to fill the archive twice over.",
        "A hand's width, then, and you saw it yourself.\n\nThank you. Now when Sylvane says it's healing and Halden "
        "says it's choking, I can point at you and say the steps don't lie. They're both right, which is the worst "
        "thing I could tell either of them.",
        zone=LW))
    A(Q("gcx_boars_in_the_seedlings", "Boars in the Seedlings", SYLVANE, 10, 11, "Bloomkeeper",
        "Round the Sunmother's roots, seedlings are coming up that we haven't seen since before the sky broke. I've "
        "walked those roots every morning for sixty years and I've never been so glad of anything. Every Gold-Crest Boar "
        "on the island has found them too, and they root them up by the hundred. Halden would let the boars have them, "
        "and I won't. Drive the boars off the Sunmother before there's nothing left to save.",
        [k("Gold-Crest Boar", 6)],
        "They root at dawn and dusk. Go then and you'll find them with their snouts in the seedbeds.",
        "The seedbeds will come back now, they always do.\n\nYou think I'm a sentimental old woman. Maybe I am. But "
        "something's growing on this island that the songs say grew before the sky broke, and I won't let it be eaten "
        "the week it comes back.",
        zone=LW))
    A(Q("gcx_saplings_on_the_lift_path", "Saplings on the Lift Path", HALDEN, 10, 11, "Pruner's",
        "The Gold Sapling's the worst of it, because it doesn't stay where it's planted. They pull their roots up and "
        "walk, and they've walked onto the lift path and started putting roots down in the boards. Last week one tipped "
        "a basket over the side with a family in it. We caught them, just. Cut back the saplings round the Sunmother "
        "before they finish what they started.",
        [k("Gold Sapling", 8)],
        "They'll run at you, and they kick like mules. Watch the roots, that's where the kick comes from.",
        "Good work, and Sylvane won't thank you for it.\n\nThat's the job of a Pruner, cutting so there's still a "
        "forest next year, and having half of Loftwood call you a butcher for it. You've got the arms for it. Come and "
        "see Garrick at the lodge when you want more.",
        zone=LW))
    A(Q("gcx_grafting_wood", "Grafting Wood", PETREL, 10, 11, "Gardener's",
        "The gardens are growing as they like now, and some of what they like is worth keeping. I want to graft the new "
        "growth onto the old roses, so they've got something steady to grow from. For that I need briarthorn, and it's "
        "come up wild all over the Branchfall and the Sunmother since the surge. Cut me some and bring it up the lift. "
        "I'll show you how a graft takes if you've got the patience.",
        [gather("herb_briarthorn", 6)],
        "Cut it low and leave the root, it'll be back in a week. Everything is, these days.",
        "Lovely, fresh and green at the cut.\n\nWatch how it's done. You bind the new to the old and you wait, and if you're "
        "lucky the old root steadies the new wood. That's what I tell both sides of the hall, and neither of them "
        "listens.",
        zone=LW))

    # ============================================================================== THE GOLD WILDS (11-13)
    A(Q("gcx_apes_in_the_wilds", "Apes in the Wilds", KESTA, 11, 12, "Wilds-Hunter",
        "A year ago a Goldback Ape was a shy thing you'd see once a season, high up and gone. Now they come down in "
        "troops and they've got the size to take whatever they like. They took my partner's bow last week, and they took "
        "her arm with it. I'm one hunter in a forest that's doubled. Thin them out round the Gold Wilds, and I'll "
        "know there's one less troop between me and home.",
        [k("Goldback Ape", 6)],
        "They beat their chests before they charge, so you'll hear them first. Move when you hear it, don't wait.",
        "The troops will think twice about coming down now.\n\nShe's mending, my partner. The mender says she'll keep "
        "the arm. She won't hunt again, though, and I'll be doing it for two from now on.",
        rewards=[("main_hand", "weapon", "staff", "agility"), ("waist", "armor", "leather", "agility"),
                 ("feet", "armor", "mail", "agility")],
        nxt="gcx_scales_the_size_of_hands"))
    A(Q("gcx_scales_the_size_of_hands", "Scales the Size of Hands", KESTA, 11, 12, "Scaleback",
        "The archivist in Loftwood keeps asking me how big everything's getting, and I'm tired of telling him to come "
        "and look. The Canopy Python's the best measure I know, because the scales grow with the snake. The old ones "
        "were the size of a coin, and the ones I'm seeing now are bigger than my palm. Bring me their scales and I'll "
        "send them up to him. Then maybe he'll stop asking.",
        [fetch("gcq_python_scale", 6)],
        "They drop on you from the low boughs, so you'll want to look up as much as you look ahead.",
        "There, every one of them bigger than my hand.\n\nI'll send them up the lift for Oriel to measure. He'll write "
        "a number in his book, and I'll still be out here with the snakes, but at least he'll know.",
        requires_quests=["gcx_apes_in_the_wilds"]))
    A(Q("gcx_the_chewed_supports", "The Chewed Supports", GARRICK, 11, 12, "Bark-Breaker",
        "The walkways on the low boughs of the Gold Wilds stand on gold-wood supports, and the Bark-Chewer Beetle has "
        "found out they're delicious. They've chewed three supports half through already, and one walkway's come down "
        "with two of my cutters on it. Shears won't touch a shell that thick. A blade might, if you've got the arm. Go "
        "out and break the beetles before they bring the rest down.",
        [k("Bark-Chewer Beetle", 8)],
        "Their shells have grown bark on them, so hit the joints. The bark's armour and the joints aren't.",
        "Good, there's a lot fewer of them.\n\nI'll have the crews prop the supports tonight. Halden says a forest "
        "that grows like this eats itself. I say it eats our walkways first, and then us, and I've got the chewed "
        "wood to show him.",
        zone=LW))
    A(Q("gcx_two_rings_a_year", "Two Rings a Year", ORIEL, 12, 13, "Archivist's",
        "Kesta's scales came up the lift, and they're everything she said they'd be. Now I want the elk. A Mosshorn Elk "
        "grows one ring on its antler a year, and the herd's records go back further than mine do. If they're growing "
        "two rings a year now, the surge isn't just in the trees, it's in everything that lives in them. Bring me "
        "antler tines from the Mosshorn Elk in the Gold Wilds.",
        [fetch("gcq_antler_tine", 5)],
        "Take the tine, not the whole antler, it's the tip I need. They charge if you come at them from the front.",
        "Two rings, every one of them, just as I feared.\n\nIt's in the beasts, then, as well as the trees. I'll "
        "write it up for both sides of the hall, and Sylvane will say it's a blessing on the herd, and Halden will say "
        "the herd's sick. They'll both underline the same page.",
        zone=LW))
    A(Q("gcx_burn_salve", "Burn Salve", ROSALIND, 11, 12, "Mender's",
        "I was a nurse in Cork before all this, and I've never seen a burn like the sap makes. It goes deep and it "
        "won't stop weeping, and half the cutters in Loftwood have it on their hands. Bruiseweed takes the sting out if "
        "you pound it into a paste, and it's come up thick round the Gold Wilds since the trees went mad. Bring me as "
        "much as you can carry. I've got a ward full of hands that need it.",
        [gather("herb_bruiseweed", 6)],
        "It's the dark leaf with the purple vein, low down where it's damp. Don't touch your eyes after.",
        "That'll do the ward for a week or two.\n\nI'll get the paste on tonight. It doesn't heal the burn, it just "
        "lets them sleep while it heals itself. Some nights that's the most I can do for anyone, so I'm grateful.",
        zone=LW))

    # ============================================================================== THE STRANGLED SANCTUARY (12-14)
    A(Q("gcx_the_keepers_who_dont_rest", "The Keepers Who Don't Rest", ASTER, 12, 13, "Sanctuary",
        "The old keepers are buried under the sanctuary floor, and the roots have grown down through their graves. "
        "Since then every Sanctuary Shade in the place has been walking. They're not angry. They're lost, and they're "
        "tangled in the vines, and they cry all night. The Pruners want to burn the vines off to free them, and I won't "
        "let them burn this place. Let the shades go gently, and leave the vines where they are.",
        [k("Sanctuary Shade", 6)],
        "Don't cut the vines to get at them. They'll come to you if you stand still and wait.",
        "It's quiet in there tonight, for the first time in months.\n\nThe Pruners said it couldn't be done without "
        "fire. It could, and you did it. Something's growing here that hasn't grown since before the sky broke, and "
        "now it can grow in peace.",
        zone=GC))
    A(Q("gcx_the_growth_walks", "The Growth Walks", HALDEN, 12, 13, "Shearwarden",
        "You've seen the saplings walk. In the Strangled Sanctuary it's worse, because the Vine Strangler is the size of "
        "a man and it doesn't stop at boards. It's got one of my Pruners, and we found him two days later wrapped to a "
        "column like a fly in a web. He lived, just. Sylvane's Bloomwarden down there will tell you they're harmless. "
        "Go and cut them down, and see for yourself.",
        [k("Vine Strangler", 8)],
        "Cut the whip-vines first, then go for the body. If one gets round your neck, don't pull, cut.",
        "Now you've seen it.\n\nTell me that's the sky healing. Tell me that's harmless. A forest that walks onto your "
        "boards and strangles your people isn't healing anything, and I'll keep cutting until Sylvane sees it too.",
        zone=LW))
    A(Q("gcx_the_sacred_pool", "The Sacred Pool", SYLVANE, 12, 13, "Poolwarden",
        "The sanctuary's pool was the first thing to die when the sky broke. It's been dry for longer than I've been "
        "alive, and my teacher used to take me there to show me what we'd lost. Aster sent word up the lift that "
        "there's water in it again. I'm too old for the climb down, and I'm afraid to hope. Go and stand at the pool and "
        "tell me what's there.",
        [explore(*SANCTUARY_POOL, "Stand at the sacred pool in the Strangled Sanctuary")],
        "It's in the sanctuary's heart, past the broken shrine. If there's water, put your hand in it for me.",
        "Water, and clear, and cold enough to hurt your hand.\n\nNine hundred years of keepers would've given anything "
        "to hear that. Halden can say what he likes about the vines. The pool's full, and nothing he can show me will "
        "make that a sickness.",
        zone=LW))
    A(Q("gcx_not_flowers_any_more", "Not Flowers Any More", PETREL, 12, 13, "Thornward",
        "I'm a Bloomwarden. I believe the forest is healing, and I'll keep believing it until I'm told otherwise. But "
        "the Bloom Horror isn't a flower any more, whatever it was when it started. It opens its petals and there are "
        "teeth in there, and it's walking out of the sanctuary towards my gardens. I'll grow anything that wants to "
        "grow. I won't grow that. Stop them in the Strangled Sanctuary before they get here.",
        [k("Bloom Horror", 6)],
        "They puff a sweet rot at you when they're hurt. Hold your breath and keep cutting.",
        "Thank you, and don't tell Sylvane I asked.\n\nShe'd understand, I think, but she'd be sad about it. Nobody "
        "says it in this hall, but we're not on two sides. We're all on the same side, and it hurts in "
        "two different places.",
        zone=LW))
    A(Q("gcx_what_drinks_the_pools", "What Drinks the Pools", ORIEL, 13, 14, "Pool-Keeper",
        "The Glimmerpools under the sanctuary have glowed since before Loftwood was built, because the sap seeps down "
        "into them. My records say they've glowed brighter every year of the surge. Then last month they started going "
        "dark, one at a time, from the top. Something down there's drinking the sap faster than the trees can give it, "
        "and the cutters who went down call it Lanternjaw. Go down under the sanctuary and put a stop to it.",
        [boss("Lanternjaw", POOLS)],
        "Don't look at the light on its head. Everybody who's gone down says the same thing, and the ones who looked "
        "didn't come back up.",
        "The pools are coming back on, one at a time, from the bottom.\n\nIt had grown fat on the surge, the way "
        "everything has. I keep thinking that if a toad in a cave can grow that big on what leaks down, I don't want "
        "to see what's drinking from the source.",
        zone=LW))

    # ============================================================================== THE FELLING CAMP (13-15)
    A(Q("gcx_the_tree_that_screamed", "The Tree That Screamed", JOREN, 13, 14, "Defector's",
        "I swung an axe for the Felling Camp until the day the tree I was cutting screamed. You'll think I'm mad, and "
        "maybe I am, but the others heard it too, and the overseer told us to keep cutting. Now he's brought the Sawblade "
        "Construct in, because the men are slowing down and the machines don't hear anything. They cut a tree in an "
        "hour that took nine hundred years to grow. Wreck the sawblades, and give the men a reason to stop.",
        [k("Sawblade Construct", 6)],
        "The blade's the dangerous part, and it's on the front. Get round behind them and go for the crystal core.",
        "That's the sound I wanted to hear, the saws stopping.\n\nThe men will be put to the axes again tomorrow, I "
        "know. But a tree that's not cut tonight is a tree that's still standing in the morning, and that's something.",
        zone=GC))
    A(Q("gcx_cutting_to_take", "Cutting to Take", GARRICK, 13, 14, "Feller-Breaker",
        "Pruners cut so there's a forest next year. The Ascendancy Feller cuts so there isn't, and he cuts the biggest "
        "and the soundest first, because the capital's engines want the best wood. Halden says we're keepers and not "
        "soldiers. I say a keeper who watches the best trees fall isn't keeping anything. Go down to the Felling Camp and "
        "make the fellers think twice. I'll tell Halden it was your idea.",
        [k("Ascendancy Feller", 8)],
        "They're soldiers under the aprons, and they fight like it. Don't let them get you between two of them.",
        "There's a lot of axes lying in the moss down there tonight.\n\nHalden will shout at me. Then he'll go quiet, "
        "and then he'll ask how many, and I'll tell him, and he'll pour us both a drink. He's a keeper before he's "
        "anything else.",
        zone=LW))
    A(Q("gcx_whose_order", "Whose Order", SYLVANE, 13, 14, "Writ-Bearer",
        "The Felling Camp says it has the right to cut, and Halden and I've finally found something we agree on. "
        "Nobody gave them that right, not the keepers and not this hall. The Felling Overseer carries the order they "
        "work from, and I want to read who signed it. If it came from the capital, then the capital has forgotten "
        "whose forest this is. Take the writ from the overseers and bring it up the lift.",
        [fetch("gcq_felling_writ", 1)],
        "They keep it on them, sealed. They won't hand it over, so you'll have to take it.",
        "There it is, under the sunburst, and I know that seal.\n\nThe order came from the capital itself, for the "
        "engines. They've listed our trees by girth like timber in a yard. Halden read it over my shoulder and didn't "
        "say a word, and that's the first time in thirty years.",
        zone=LW))
    A(Q("gcx_salve_for_the_deserter", "Salve for the Deserter", ROSALIND, 13, 14, "Salve-Runner",
        "There's a feller hiding out past the Felling Camp, a man called Joren who walked off the job. One of my "
        "patients told me, and swore me to keep it quiet. He's been cutting gold-wood for months, and if his hands "
        "look like my patients' hands, he's in agony and too frightened to come up the lift. Take him a jar of the "
        "salve and tell him the mender doesn't ask questions. He's on the edge of the camp, to the north.",
        [deliver("gcq_burn_salve", "Take Rosalind's salve to Joren Reyne past the Felling Camp")],
        "Tell him to put it on thick and sleep with his hands up. And tell him he can come up when he's ready.",
        "The mender sent this up for me? I didn't think anyone up there knew I was alive.\n\nThank her for me. Tell her I'll "
        "come up when the overseer's stopped looking for me. Tell her my hands are the least of it, but they're a "
        "start.",
        grant_items=carry("gcq_burn_salve", "Rosalind's Burn Salve", "A clay jar of pounded bruiseweed paste, sealed "
                          "with wax. It smells like a wet field after rain."),
        turn_in_npc_id=JOREN, zone=LW))

    # ============================================================================== THE ROOTWARD (14-16)
    A(Q("gcx_the_chewing_underneath", "The Chewing Underneath", BRYN, 14, 15, "Rootwatch",
        "The roots started breaking the surface a month ago, all along the south edge. Then the chewing started "
        "underneath them, and now the Gnawer Root-Borer comes up through the roots like a worm through an apple. The "
        "crews in the Reaches have a name for these things, and they say the same ones are eating the anchors there. I "
        "don't care what they are. Stop them coming up the Rootward's roots.",
        [k("Gnawer Root-Borer", 8)],
        "Put your ear to the bark and you'll hear them before they come out. They always come out where it's loudest.",
        "It's gone quiet under the bark, for tonight at least.\n\nThey'll be back. They always come back. But I know "
        "one thing I didn't know this morning, and it's that they can be killed, and that's worth telling everyone.",
        zone=GC))
    A(Q("gcx_the_bite_spreads", "The Bite Spreads", HALDEN, 14, 15, "Rot-Cutter",
        "I've cut back sick wood my whole life, and I know what rot looks like. This isn't rot. Where the Gnawers bite "
        "the roots, the black spreads up into the tree, and the Gnawed Rotbark walks like the saplings do, only it's "
        "dying as it walks. Sylvane went down to see it herself yesterday, and she came back and asked me to send you. "
        "That's never happened before. Cut down the gnawed ones in the Rootward before the black spreads further.",
        [k("Gnawed Rotbark", 6)],
        "Don't let the black sap touch you. The mender's seen three cases already and she doesn't know what it is.",
        "That's the first job Sylvane and I've ever agreed on.\n\nThe surge isn't what's killing the forest, then, "
        "and it isn't saving it either. It's what's coming up from underneath. Sylvane wants to see the fastest tree's "
        "roots for herself, and so do I.",
        zone=LW, nxt="gcx_the_fastest_tree"))
    A(Q("gcx_where_the_roots_break", "Where the Roots Break", ORIEL, 14, 15, "Taproot",
        "The fastest tree on Caelora stands at the south edge, and my records say it's grown more this year than in "
        "the hundred before. Bryn says its roots are breaking the surface right beside it, and the chewing's loudest "
        "there. If the surge and whatever's below meet anywhere, they'll meet at that tree. I need someone to go and "
        "stand where the roots break and tell me what they see. It's in the Rootward, at the forest's southern edge.",
        [explore(*FASTEST_ROOTS, "Stand where the fastest tree's roots break the surface")],
        "Watch your feet, because the roots are moving and the ground's moving with them.",
        "A hollow under the tree, and the roots growing down into it, not up.\n\nThe surge comes down into the "
        "ground there, and something's coming up to meet it. I've written to the scholars in the Lenswold. They'll "
        "want to see everything we've got.",
        zone=LW))
    A(Q("gcx_the_fastest_tree", "The Fastest Tree", HALDEN, 15, 16, "Rootmother's Bane",
        "Sylvane and I went down to the fastest tree together, and I never thought I'd say that sentence. There's a "
        "hollow under it, and the roots have grown down round something living, and it's drinking the surge as fast as "
        "the tree can give it. The black's coming up from it into the roots. The Rootmother is what the cutters call her. "
        "Go down into Rootmother's Hollow and kill her, and Sylvane says she'll forgive you for every vine you've cut.",
        [boss("The Rootmother", HOLLOW)],
        "She drinks from her own roots when she's hurt. Keep at her, and don't give her the time to drink.",
        "She's dead, and the tree's still standing, and Sylvane cried.\n\nThe black's stopped spreading. The surge "
        "goes on, and the keepers will go on arguing about it, but we'll argue in the same room now. What she was, "
        "and what was feeding her from below, I can't tell you. The Lenswold's scholars will have to.",
        zone=LW, requires_quests=["gcx_the_bite_spreads"], elite=True))
    # ============================================================================== MORE OF THE CANOPY (12-16)
    # Kyle, 29 Nov 2026, after the XP audit ("Audit the number of quests from 1-24 and exp gain"): the Canopy road
    # left players a level short from 14 to 18. Eleven more, from Loftwood, spread across the middle of the zone.
    A(Q("gcx_toads_in_the_fishponds", "Toads in the Fishponds", PETREL, 12, 13, "Pond-Keeper's",
        "Loftwood's fishponds are on the lowest bough, and they've kept the village in carp for longer than anyone "
        "can remember. This spring the Surge-Bloated Toad came up out of the Gold Wilds and moved in, and they've "
        "eaten every fish smaller than my hand. They're swollen with sap the way everything out there is, and they "
        "spit it when they're cornered. Clear them out of the Gold Wilds before they find the rest of my ponds.",
        [k("Surge-Bloated Toad", 6)],
        "They'll puff up before they spit, so when one swells, step to the side.",
        "That's the end of the toads, and my carp can come out from under the lily pads.\n\nI've grown gardens on "
        "this tree all my life, and it's never grown anything like what it grows now. I tell the roses where not to "
        "go, and they listen. The toads didn't.",
        zone=LW))
    A(Q("gcx_the_charging_stags", "The Charging Stags", GARRICK, 12, 13, "Pruner's",
        "The Sap-Mad Stag eats the bark off the surge-wood in the Gold Wilds, and the sap gets into its blood and "
        "drives it out of its mind. I watched one charge a tree yesterday until it broke its own antlers, and then "
        "it came for me. My crews won't go out to cut while the stags are running. Bring them down in the Gold Wilds, "
        "and I'll get my saws back in the wood.",
        [k("Sap-Mad Stag", 6)],
        "They'll charge anything that moves. Stand still beside a trunk, and let them hit the tree.",
        "My crew went out this afternoon and came back with all their arms and legs.\n\nHalden says the sap's in "
        "everything now, the beasts and the wood and the water. Sylvane says that's what healing looks like. I say "
        "it looks like a stag running into a tree.",
        zone=LW))
    A(Q("gcx_lurkers_in_the_ivy", "Lurkers in the Ivy", SYLVANE, 12, 13, "Bloomwarden's",
        "The Bloomwardens tend the old sanctuary's gardens, because the forest is healing and someone should help it. "
        "Something's been taking them from the ivy walls. The Ivy Lurker hides in the vines of the Strangled Sanctuary "
        "and pulls down whoever comes close, and two of my wardens have come back with ivy marks round their throats. "
        "I'll defend the forest's growth to anyone, but not this. Drive the lurkers out of the sanctuary's walls.",
        [k("Ivy Lurker", 6)],
        "Watch the vines, not the ground. If the ivy moves and there's no wind, that's one.",
        "My wardens went back to the gardens today and nobody was taken.\n\nHalden came to tell me he was sorry about "
        "my wardens. He didn't say he was right. I think that's the kindest thing he's said to me in a year.",
        zone=LW))
    A(Q("gcx_owls_on_the_roof", "Owls on the Roof", AUREL, 13, 14, "Innkeeper's",
        "The Treehouse Inn sways when the wind's up, and now it sways when the owls land on it too. The Great Canopy "
        "Owl has grown to the size of a skiff out in the Gold Wilds, and three of them have started roosting on my "
        "roof at night, tearing up the shingles looking for squirrels. My guests haven't slept in a week. Drive the "
        "owls back out of the Gold Wilds, and I'll put a bed aside for you for as long as you like.",
        [k("Great Canopy Owl", 6)],
        "They hunt by sound. Keep still until they're close, then go for the wings.",
        "Not an owl on the roof last night, and the guests came down to breakfast smiling.\n\nI've patched the "
        "shingles, and I've put an owl feather over the bar for luck. It's longer than my arm, which I'm trying not "
        "to think about.",
        zone=LW))
    A(Q("gcx_lynx_at_the_larder", "Lynx at the Larder", AUREL, 13, 14, "Innkeeper's",
        "The inn's larder hangs on a rope under the lowest platform, because nothing could climb up to it. Something "
        "can now. The Canopy Lynx has learned to climb the Sunmother's bark, and it's been in my larder three nights "
        "running and left nothing but bones. They're coming up from the Gold Wilds. Hunt them down out there, please, "
        "before they work out that guests are easier than hams.",
        [k("Canopy Lynx", 6)],
        "They'll drop from above, so if the leaves go quiet over your head, look up.",
        "Three nights without a lynx in the larder, and I've finally got a ham to my name.\n\nThe lift-keeper "
        "says they've been seen on the Long Branch too, going south. Everything in this forest's going somewhere this "
        "year, and nobody knows where.",
        requires_quests=["gcx_owls_on_the_roof"], zone=LW))
    A(Q("gcx_leeches_in_the_pools", "Leeches in the Pools", ROSALIND, 13, 14, "Mender's",
        "I was a nurse in Cork, and I've seen what a leech does to a wound. The Sap Leech in the Glimmerpools does "
        "worse. It carries the sap's burn in its bite, and the keepers who bathe in those pools come up to my ward "
        "with welts the size of saucers. The grotto's under the Strangled Sanctuary, west of the Sunmother. Go down "
        "into the Glimmerpools and clear the leeches out of the water.",
        [k("Sap Leech", 6, zone=POOLS)],
        "Stay out of the deep water. They're thickest where you can't see your feet.",
        "No new welts on the ward today, and the keepers can bathe again.\n\nAt home I'd have reported a thing like "
        "that to the council, and they'd have put a sign up. Here I report it to you, and you go down and kill it. "
        "I'm still not sure which I prefer.",
        zone=LW))
    A(Q("gcx_moss_on_the_cuttings", "Moss on the Cuttings", PETREL, 14, 15, "Gardener's",
        "I take cuttings from the old sanctuary's gardens every year, because the oldest roses in Loftwood came from "
        "there. This year the Moss Golem rose up out of the sanctuary's lawns and buried my cuttings beds under a foot "
        "of moss. They're slow, and they're very heavy, and they don't like anyone disturbing their lawn. Break them "
        "up in the Strangled Sanctuary, and let me get my cuttings back.",
        [k("Moss Golem", 6)],
        "Pull the moss off as you go. There's stone underneath, and stone breaks.",
        "My cuttings beds are clear, and the oldest rose in the sanctuary has a bud on it.\n\nI'll graft it onto "
        "every rose in Loftwood by the autumn. If the forest wants to grow, it can grow roses, and I'll show it how.",
        requires_quests=["gcx_toads_in_the_fishponds"], zone=LW))
    A(Q("gcx_grubs_in_the_ward", "Grubs in the Ward", ROSALIND, 14, 15, "Mender's",
        "The Blight Grub comes up through the roots in the Rootward, and when it bites, it leaves its eggs in the "
        "wound. I've cut grubs out of three patients this week, and one of them nearly lost his hand. The crews at the "
        "south edge are working on the roots every day, and they keep coming to me. Clear the grubs out of the "
        "Rootward, and give me a quieter ward.",
        [k("Blight Grub", 7)],
        "Don't let them bite you. If one does, come straight to me, don't wait to see.",
        "No grub bites on the ward today, the first day in a fortnight.\n\nThe crews say the grubs come up behind "
        "the Gnawers, as if they follow them. I don't know what that means. I only know I'd rather cut wood than cut "
        "grubs out of people.",
        requires_quests=["gcx_leeches_in_the_pools"], zone=LW))
    A(Q("gcx_moths_on_the_rope", "Moths on the Rope", ODRAN, 15, 16, "Liftkeeper's",
        "Loftwood's lift has been lengthened every year for nine hundred years, because the Sunmother grows. This "
        "year I lengthened it twice. Now the Wither Moth has come up the Long Branch from the south, and it lays its "
        "eggs in the lift's rope, and the caterpillars eat through the strands. I can't splice rope as fast as they "
        "eat it. Clear the moths off the Long Branch before they get my rope.",
        [k("Wither Moth", 6)],
        "Their dust'll make you sleepy, so breathe through your sleeve and keep moving.",
        "The rope's whole, and I spliced the last bad strand this morning.\n\nThe moths came up from the south, "
        "the same way the Gnawers come. Whatever's down past the Rootward, everything's either running from it or "
        "running after it.",
        zone=LW))
    A(Q("gcx_climbers_on_the_long_branch", "Climbers on the Long Branch", ODRAN, 15, 16, "Liftkeeper's",
        "The Long Branch runs south from the Canopy down to the Lenswold, and it's the only way most people travel "
        "between them. The Gnawer Climber has started coming up its underside and over the top, and travellers come "
        "into Loftwood with stories that frighten my lift passengers half to death. A branch that size can't be "
        "allowed to go. Clear the climbers off the Long Branch.",
        [k("Gnawer Climber", 7)],
        "They'll come up over the edge, so keep away from the sides and let them come to the middle.",
        "The Long Branch is clear, and the travellers are coming up my lift with nothing worse to tell me than the "
        "weather.\n\nThe Lenswold's scholars will want to know about the climbers. Everyone in the Canopy has a "
        "story about the Gnawers now, and nobody has an answer.",
        requires_quests=["gcx_moths_on_the_rope"], zone=LW))
    A(Q("gcx_hulks_in_the_rootward", "Hulks in the Rootward", GARRICK, 15, 16, "Pruner's",
        "My crews cut back the roots breaking the surface along the Rootward, and they've hit something that cuts "
        "back. The Bark Hulk tears itself up out of the root-mass and the Rootward Spawn comes up after it, and between "
        "them my crews can't hold a single clearing. Halden wants the roots cut back before they reach the Sunmother. "
        "Go down to the Rootward and clear the way for my saws.",
        [k("Bark Hulk", 4), k("Rootward Spawn", 4)],
        "The hulks are slow and the spawn are quick, so kill the spawn first. You've got time for the hulks.",
        "My crews cleared two full lengths of root this afternoon without losing a saw.\n\nHalden came down to see "
        "it himself. He stood looking at the roots for a long time, and then he said they're growing toward something "
        "underneath. He didn't say what. I don't think he knows.",
        requires_quests=["gcx_the_charging_stags"], zone=LW))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("gcx_wasps_at_the_stall", "Wasps at the Stall", BEL, 10, 11, "Fruiterer's",
        "Golden pears the size of your head, and the Honeywing Wasp wants every one of them. They come up off the "
        "Branchfall and land on my stall by the dozen. Swat a few out there for me, and I'll give you the pick of "
        "the pears.",
        [k("Honeywing Wasp", 7)],
        "They're slow when they're full. Catch them after they've eaten.",
        "No wasps on the stall all morning.\n\nTake a pear. Take two, they're all coming ripe at once and I'll "
        "never sell them all.",
        zone=LW))
    A(Q("gcx_wisps_in_the_hives", "Wisps in the Hives", HOBB, 11, 12, "Beekeeper's",
        "My bees have never been happier, but the Pollen Wisp drifts into the hives off the Sunmother's blossoms and "
        "clogs the comb with gold dust. It's beautiful, and it ruins the honey. Clear a few wisps off the Sunmother, "
        "and I'll keep you in honey for a month.",
        [k("Pollen Wisp", 6)],
        "They burst into dust when they're hit. Hold your breath when they go.",
        "The comb's clean again, and the honey's coming in gold.\n\nThe ordinary gold, I mean. The kind you can "
        "eat.",
        zone=LW))
    A(Q("gcx_golems_on_the_lift_road", "Golems on the Lift Road", NESSA, 13, 14, "Hauler's",
        "Everything comes up on the lift, and I haul it the rest of the way. The Hauling Golem from the Felling Camp "
        "has started wandering off its road and onto mine, and it doesn't stop for anyone. Bring them down at the "
        "Felling Camp, and give my cart some room.",
        [k("Hauling Golem", 5)],
        "They don't turn quickly. Get round the side of them and keep moving.",
        "My cart came up the lift road without a golem in sight.\n\nThe rope's been lengthened again, mind. "
        "Everything here's growing except my wages.",
        zone=LW))
    A(Q("gcx_tappers_in_the_gold_wood", "Tappers in the Gold-Wood", DUNN, 14, 15, "Sharpener's",
        "The Sap Tapper drains the gold-wood for the Ascendancy, and the sap that's left in the trees goes hard as "
        "iron. I sharpen the Pruners' shears twice a week now because of it. Run the tappers out of the Felling "
        "Camp, and maybe a blade will last a fortnight again.",
        [k("Sap Tapper", 6)],
        "Watch for the sap buckets. Kick one over and it'll burn whoever's standing in it.",
        "A Pruner brought me her shears this morning, and they only needed a touch.\n\nThat's the first time in a "
        "year. I nearly didn't know what to do with my afternoon.",
        zone=LW))
    A(Q("gcx_a_keepers_token", "A Keeper's Token", "item:gcq_grave_token", 12, 13, "Grave-Token",
        "Ilsa Marrow, keeper of the third bough, laid down under the oak she tended. The keepers bury one of these "
        "with every keeper, and a shade wouldn't give it up easily. Archivist Oriel Fane in Loftwood keeps the "
        "record of every keeper and every grave.",
        [deliver("gcq_grave_token", "Take the grave-token to Archivist Oriel Fane in Loftwood")],
        "Shades don't let go of their tokens. Whoever this was, she's restless.",
        "That's Ilsa Marrow. She died two hundred years ago, and the oak she tended is the one the sanctuary's swallowed.\n\n"
        "I'll see the token goes back in the ground with a proper word said over it. If the shades are waking because "
        "their trees are being swallowed, that's one more thing in the numbers I don't like.",
        zone=GC, turn_in_npc_id=ORIEL))
    A(Q("gcx_the_maddened_stags", "The Maddened Stags", ENVOY, 12, 13, "Envoy's",
        "I came to learn about the great tree, and I've learned it's sick. The Sap-Mad Stag drinks the poisoned sap in the Gold Wilds and runs mad until its heart gives out. It's a cruel way to die. Give them a quick end, and the Earth Mother will know it was mercy.",
        [k("Sap-Mad Stag", 6)],
        "Don't hate them for charging you. They don't know what they're doing anymore.",
        "It's done, and it was kind of you.\n\nMy people lost Thunder Bluff when the world changed. I didn't think I'd find a forest up here to grieve for as well, but here I am.",
        zone=LW))
    A(Q("gcx_the_rotting_wood", "The Rotting Wood", ENVOY, 14, 15, "Envoy's",
        "Something's eating this tree's roots from below, and the Gnawed Rotbark is what's left of the wood it's eaten. They walk the Rootward like they've forgotten they're dead. Break them for me, and let what's left of them go back to the soil.",
        [k("Gnawed Rotbark", 5)],
        "They're hollow inside. Find the soft rot and strike there.",
        "The Rootward's quieter, and the wood's going back to the soil where it belongs.\n\nI'll tell the Elder the sky folk's tree is fighting for its life. He'll understand that better than anyone.",
        zone=LW))
    return out
