"""
Mulgore, Act 4: Bloodhoof (12 quests). Level 60. Read by tools/build_mulgore_act4_quests.py, which holds them to the
earlier acts' rules before anything is written. The plan Kyle signed off is docs/mulgore_act4_plan.md ("its good",
5 Dec 2026); the dialogue topics are in world/quest_dialogue_mulgore_act4.py.

Kyle, 5 Dec 2026: "Act 4 will be shorter...end of it opens portal to Eclipsed T". The shape of the rest: Act 4 takes
Bloodhoof, Acts 5 and 6 gather and save Mulgore's people, Act 7 opens the way up to the Fallen Bluff.

THE STORY
  ACROSS (1-3). The army digs in at the bridge's end, and Keiko finds where the gate is weakest. At Eclipsed Taurajo,
    if you took Joel out of the cave, Rizzik's gone and Joel has his stall (mq4_joels_stall).
  THE CAPTURE (4-9). The five deaths, each in its own beat and in Kyle's order:
    Ottavin overloads the engine and the gate blows; Hakan goes through first and holds the breach; Danny goes back
    into the market for the last of the wounded; Bertrand stays with the dying through the night; then the Hearth-Taker
    falls in the chieftain's hall; and Sasha goes down under the town and seals the rift, which is what lets the
    portal light.
  THE DOOR (10-12). Velanthe's door lights between Bloodhoof and Eclipsed Taurajo. Grenna reads out the dead. Torvah
    walks into Bloodhoof.

DEATHS ARE FIXED (docs/mulgore_brief.md): the same five, whichever way the choices went. Each one gets a real goodbye
and dies doing what they said they'd do; nothing is gory, and nobody's death is played for shock. Each leaves a
keepsake in the Collection (tools/build_collection.py, source quest:<id>).

THE HORN'S CEILING holds: Torvah's beat in Bloodhoof shows what it does to him, never why. Nobody names who sat in the
chieftain's seat before the Hearth-Taker. VOICE: the earlier acts' rules, and no narrator tics.
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  TOWN)

BH = "bloodhoof_approach"          # zone_key("The Bloodhoof Approach")

GRENNA, TORVAH, KEIKO, OTTAVIN, HAKAN, DANNY, BERTRAND, SASHA, CAELITH = (
    "bh_grenna", "bh_torvah", "bh_keiko", "bh_ottavin", "bh_hakan", "bh_danny", "bh_bertrand", "bh_sasha",
    "bh_caelith")
JOEL_AT_CAMP, MERRIT = "et_joel", "et_merrit"

HUB_GIVERS = {GRENNA, TORVAH, KEIKO, OTTAVIN, HAKAN, DANNY, BERTRAND, SASHA, CAELITH, JOEL_AT_CAMP}
FACTIONS = {
    GRENNA: "orgrimmar", TORVAH: "unbroken_horn", KEIKO: "the_wakened", OTTAVIN: "aetherians", HAKAN: "thunder_bluff",
    DANNY: "pale_flame", BERTRAND: "argent_dawn", SASHA: "the_liquidators", CAELITH: "sunreach_conclave",
    JOEL_AT_CAMP: "pale_flame",
}
CAPSTONES = {}

AFTER_ACT3 = ["mq3_across"]

# ------------------------------------------------------------------------------ places (walkable, checked)
BRIDGEHEAD = (80, 100)            # the barricade line across the approach road
WEST_WALL = (46, 44)              # outside the palisade, west, on the lake shore
EAST_WALL = (112, 46)             # outside the palisade, east, on the lake shore
GATE_FRONT = (80, 77)             # in front of the great gate, where the engine sets up
MARKET = [(58, 50), (68, 60), (63, 61)]     # where the wounded are
TOTEM = (86, 50)                  # in the middle of the town, by the split totem
DOOR = (72, 65)                   # Velanthe's door pad
STALL = (78, 48)                  # Rizzik's stall at Eclipsed Taurajo

#: creature -> [(item_id, name, description[, chance])]
FETCH_DROPS = {}
STARTER_DROPS = {}
STARTER_IDS = {}

#: scripted fights (world/quest_fights.py), sized with tools/sim_quest_fight.py like Acts 2 and 3
FIGHTS = {
    "mq4_ottavins_last_engine": {
        "zone": "The Bloodhoof Approach", "at": list(GATE_FRONT), "radius": 3, "level": 61,
        "waves": [["Stitched Brute", "Seam Hound"],
                  ["Hookwright", "Chainwarden"],
                  ["Patchwork Kodo", "Stitched Pair"]],
        "intro": "Ottavin swings the engine round to face the gate, and every demon on the wall turns to look at the "
                 "noise.",
        "between": ["The engine's core is glowing white now, and Ottavin's shouting numbers at it. Hookwrights come "
                    "down off the wall for him.",
                    "A Patchwork Kodo charges out of the gate with a Stitched Pair behind it, and Ottavin waves you "
                    "back from the engine."],
        "won": "The last of them falls, and Ottavin pulls every lever on the engine at once.",
        "objective": "mq4_ottavins_last_engine", "where": "in front of Bloodhoof's great gate",
    },
    "mq4_the_breach": {
        "zone": "The Bloodhoof Approach", "at": [80, 64], "radius": 3, "level": 61,
        "waves": [["Penitent Brave", "Penitent Brave"],
                  ["Kennel-Keeper", "Leashed Penitent"],
                  ["Chainwarden", "Iron Confessor"]],
        "intro": "Hakan goes through the blown gate first, roaring, and the town comes at the two of you.",
        "between": ["The Penitents go down, and the Kennel-Keepers slip every leash they're holding.",
                    "The army's pouring through the gate behind you now, and Hakan's still standing in the middle of "
                    "the breach."],
        "won": "The breach is held, and the army's through. Hakan sits down against the gatepost, very slowly.",
        "objective": "mq4_the_breach", "where": "just inside Bloodhoof's gate",
    },
    "mq4_the_hearth_taker": {
        "zone": "The Bloodhoof Approach", "at": [80, 38], "radius": 3, "level": 62,
        "waves": [["Choirmaster", "Hookwright"],
                  ["The Hearth-Taker"]],
        "intro": "The chieftain's hall is lit like a feast, and the Choir is singing for whatever sits in the seat.",
        "between": ["The Hearth-Taker gets up out of the chieftain's seat, with its poker in one hand and its chain "
                    "of carved totems in the other."],
        "won": "The Hearth-Taker falls across the chieftain's seat, and every fire in the hall goes out at once.",
        "objective": "mq4_the_hearth_taker", "where": "the chieftain's hall",
    },
    "mq4_under_bloodhoof": {
        "zone": "The Bloodhoof Approach", "at": [96, 54], "radius": 3, "level": 61,
        "waves": [["Pitborn Wretch", "Pitborn Crawler"],
                  ["Unfinished Hulk", "Pitborn Wretch"]],
        "intro": "Sasha's spikes go into the ground round the split, and the rift under the town answers.",
        "between": ["Sasha's on the fourth spike out of eight, and something big is coming up the split toward him."],
        "won": "The last of them falls back into the split, and Sasha picks up his hammer and climbs down the ladder.",
        "objective": "mq4_under_bloodhoof", "where": "the split beside Bloodhoof's totem",
    },
}


def build():
    out = []
    A = out.append

    # ============================================================================== ACROSS
    A(Q("mq4_the_bridgehead", "The Bridgehead", GRENNA,
        "We're across, every one of us, and the Warchief says it's the first time any army's stood on this side "
        "of the gorge with a road home behind it. I mean to keep it that way. The camp goes up at the bridge's end, "
        "barricades first and tents after, and nobody sleeps until the line's dug in. The Seam Hounds on the approach "
        "have been sniffing round our pickets since we landed. Walk the barricade line with me, and then go out and "
        "thin the hounds before they work out how few of us are on watch.",
        [explore(BRIDGEHEAD, "Walk the barricade line at the bridgehead", zone=BH), k("Seam Hound", 6, zone=BH)],
        "They hunt in pairs and they go for whoever's alone. Don't be alone.",
        "It's a lot quieter out there, and the pickets can hear themselves think now.\n\nKeiko's been staring at those walls since we "
        "landed, and she says she knows where they're weakest. Go and hear her out. Tomorrow we find out whether she's "
        "right.",
        nxt="mq4_walls_of_bloodhoof", requires_quests=AFTER_ACT3))
    A(Q("mq4_walls_of_bloodhoof", "Walls of Bloodhoof", KEIKO,
        "For a week before we crossed I dreamt about these walls, the same palisade, the same towers, and every night "
        "the dream walked me round them to the gate. My dreams have been right about everything else in Mulgore. "
        "Ingrid says I'm to treat them like any other scout report, so I'd like it checked by someone awake. Walk "
        "round the outside of the palisade, east and west, and then look at the gate from the front. If the dream's "
        "right, the gate's the one place they've grown in thin.",
        [explore(WEST_WALL, "Look at Bloodhoof's west wall", zone=BH),
         explore(EAST_WALL, "Look at Bloodhoof's east wall", zone=BH),
         explore(GATE_FRONT, "Look at the great gate from the front", zone=BH)],
        "Keep out of bowshot of the towers. The demons on them don't shoot, but they throw hooks.",
        "So the walls are grown through solid, and the gate's only timber with the growth painted on the outside.\n\n"
        "That's what I dreamt, and I hate that it's right. Ottavin's been listening from his bench this whole time, "
        "and he says he can do something with a gate.",
        requires_quests=["mq4_the_bridgehead"]))
    A(Q("mq4_joels_stall", "Fair Prices", JOEL_AT_CAMP,
        "Rizzik's gone, did you hear? Hela says he packed up for Ratchet in the night and never settled his tab, and "
        "she's furious about it. He left the whole stall, though, and all his stock, and even his coat. Somebody had "
        "to keep it open, so I've been keeping it open, at fair prices, the way my uncle taught me. Come and see it, "
        "would you? I've added something of my own to the shelf.",
        [explore(STALL, "Visit Joel's stall by the supply crates", zone=TOWN)],
        "The coat's too big, I know. It's warm, though, and it's got so many pockets.",
        "A pound of the jerky, bought for study, and wrapped in waxed paper.\n\nIt's excellent, and the boy won't "
        "tell me what's in it, and he hasn't eaten a strip himself all day. Brother Bertrand stood and looked at it for "
        "a long time this morning, and then he walked away without buying any. It'll be under the lens by tonight. You "
        "might not want to know what I find.",
        turn_in_npc_id=MERRIT, requires_quests=["mq3_take_joel", "mq4_the_bridgehead"]))

    # ============================================================================== THE CAPTURE
    A(Q("mq4_ottavins_last_engine", "Ottavin's Last Engine", OTTAVIN,
        "Keiko's right about the gate, and I can take it down, but not the way anyone's going to like. The engine's "
        "crystal core can be pushed past what it was built for, a long way past, and when it goes, it goes all at "
        "once and outward. Point it at the gate and the gate's gone, and the engine with it. Somebody has to stand at "
        "the levers until the last second, because she won't hold it on her own. Keep the demons off me while she "
        "charges, and then get well back, and don't argue with me about who stands at the levers.",
        [fight("mq4_ottavins_last_engine", "Guard Ottavin's engine while it charges at the gate")],
        "Give Hakan my tools afterwards, all of them. He won't know what any of them do, so make sure he keeps the "
        "good spanner.",
        "You saw it go, the whole gate, and the engine, and him with it.\n\nHe wouldn't let me take the levers. He "
        "said a tauren would only break them. The gate's open, and I'm going through it first, for him, and you're "
        "coming with me.",
        turn_in_npc_id=HAKAN, requires_quests=["mq4_walls_of_bloodhoof"]))
    A(Q("mq4_the_breach", "The Breach", HAKAN,
        "Ottavin bought us that gate, and I won't waste a minute of it. My grandmother was born in Bloodhoof, and she "
        "told me about this town until I could have walked it blind. Everything the demons have left in there will "
        "come for the breach as soon as we're through it. Somebody has to stand in the gap until the army's past, "
        "and it's going to be me, so don't bother asking. Come through with me, and hold it at my side as long as it "
        "takes.",
        [fight("mq4_the_breach", "Hold the breach in Bloodhoof's gate with Hakan")],
        "Stand on my left, the shield side. Ottavin always said I forget I've got one.",
        "The army's through, and the breach held, and Hakan held it.\n\nHe was still sitting against the gatepost "
        "when I got to him, with Ottavin's spanner in one hand and his carving knife in the other, and a little "
        "wooden kodo he never finished in his lap. Keep them, both of them. We'll bury the two of them together, under "
        "the wall, the old way, and the Horn will stand over them tonight.",
        turn_in_npc_id=TORVAH, requires_quests=["mq4_ottavins_last_engine"]))
    A(Q("mq4_the_market", "The Market", DANNY,
        "There are people in the market, ours, the first wave through the gate, and they're hurt and they can't "
        "walk out on their own. The Hookwrights have them pinned under the stalls on the west side of town. Brother "
        "Bertrand's set up a tent by the gate for them, if we can get them there. I've done this before, back home "
        "with a vanful of kids and a flooded road, and it's mostly carrying. Help me get them out, all of them.",
        [explore(MARKET[0], "Pull the wounded out from under the north stalls", zone=BH),
         explore(MARKET[1], "Pull the wounded out from under the south stalls", zone=BH),
         explore(MARKET[2], "Get the last of them out of the overturned cart", zone=BH)],
        "If I go back in for anyone, let me. That's the only rule. I'll be quick.",
        "Danny went back in for the last one, a grunt nobody else could reach. He got him out, too.\n\nHe didn't "
        "make it to the tent himself. His letter was in his pack, in the oilskin, the way he said, and I've put it "
        "in your hands because he'd want someone who was there to carry it. Rory's going to read every page. He "
        "asked me to say a prayer for him, a long time ago, and I'm going to go and say it now.",
        turn_in_npc_id=BERTRAND, requires_quests=["mq4_the_breach"]))
    A(Q("mq4_the_long_night", "The Long Night", BERTRAND,
        "The line's moving on into the town tonight, and the wounded in this tent can't move with it. Some of them "
        "won't see the morning, and I'm not going to let them see the night out alone. The Commander says I'm needed "
        "at the front, and I've told him the front can manage without a chaplain for one night. These people can't. "
        "Sit with me a while before you go after the others, and ask me whatever you like. It'll do me good to talk "
        "to somebody who's going to wake up tomorrow.",
        [dialogue("the_tent", "danny", "the_morning")],
        "There's a stool by the lamp. Mind the man by the door, he's asleep at last.",
        "He stayed with them all night, the way he said he would.\n\nIn the morning he was still on his stool by the "
        "lamp, with his book in his lap and his hand on the shoulder of the man by the door. The man by the door is "
        "going to live. Bertrand made sure of that much, and I'm going to make sure the Dawn hears it.",
        turn_in_npc_id=KEIKO, requires_quests=["mq4_the_market"]))
    A(Q("mq4_the_hearth_taker", "The Hearth-Taker", GRENNA,
        "Everything in that town answers to something in the chieftain's hall. The scouts call it the Hearth-Taker, "
        "and they say it sits in the chieftain's seat wearing the chief's own headdress and keeps every fire in the "
        "hall burning. It's paid for four of ours already, and I won't let it have a fifth. You and I go into that "
        "hall together, with Torvah's braves at the door, and we put it out. Then the town's ours.",
        [fight("mq4_the_hearth_taker", "Kill the Hearth-Taker in the chieftain's hall")],
        "It drags people into the fire with that poker. Stay off the hearthstones, and you'll stay out of its reach.",
        "It's dead, and the fires are out, and the hall's dark for the first time in three years.\n\nTorvah walked "
        "straight past me to the chieftain's seat and stood there looking at it, and he didn't say a word. Leave him "
        "be for now. Sasha's at the totem, and he's got his hammer out, and he wants you.",
        requires_quests=["mq4_the_long_night"]))
    A(Q("mq4_under_bloodhoof", "Under Bloodhoof", SASHA,
        "There's a split in the ground beside Bloodhoof's totem, and every needle I've got is pointing straight down "
        "it. Under this town there's a rift, the same as the pits only far bigger, and while it's open, Velanthe's "
        "door can't hold. Somebody has to go down and seal it from the inside, because that's the only side a seal "
        "holds from. I've sealed worse, though not many. Guard the split while I drive the spikes, and then I'll go "
        "down, and you'll stay up here.",
        [fight("mq4_under_bloodhoof", "Guard the split while Sasha drives his spikes")],
        "If my watch stops, it's just the watch. Tell Halyna it was half past three in Kharkiv, and she'll know.",
        "The needles are flat, every one of them, and the seal's holding.\n\nHe didn't come back up the ladder. "
        "Halyna's crew pulled up his watch on its strap, and it's stopped at half past three. I'll light the door now, "
        "because that's what he did it for, and I'll make sure the Grand Magister knows it.",
        turn_in_npc_id=CAELITH, requires_quests=["mq4_the_hearth_taker"]))

    # ============================================================================== THE DOOR
    A(Q("mq4_the_door_opens", "The Door Opens", CAELITH,
        "Moroz sealed the rift, and the door can hold now, so the Grand Magister's sent the last crystals over the "
        "bridge for the pad by the market. I've argued with that man every day since Taurajo, and he was right about "
        "the rift, and I'll tell the council so. Set the crystals on the pad, all of them, and step back. When it "
        "lights, Bloodhoof and Eclipsed Taurajo are a step apart. The army never has to walk that long road "
        "again.",
        [explore(DOOR, "Set the last crystals on Velanthe's door pad", zone=BH)],
        "If the pad hums, it's working. If it screams, step back faster.",
        "It's lit, and Eclipsed Taurajo is on the other side of it.\n\nThe Grand Magister came through it herself "
        "a moment ago, and the first thing she did was ask where Moroz was buried. Grenna's calling everyone to the "
        "totem. She's going to read the names.",
        requires_quests=["mq4_under_bloodhoof"]))
    A(Q("mq4_the_count", "The Count", GRENNA,
        "The whole army's at the totem, and the council's come through the door to hear it. I'm going to read out "
        "every name we lost taking this town, and I'm going to read the five you knew last, because they earned it. "
        "Most of the names are grunts and braves you never met. Every one of them walked over that bridge knowing what "
        "was on this side of it. Before I do, sit with me a minute. My voice holds better when I've said it once to "
        "someone first.",
        [dialogue("the_names", "the_town", "what_next")],
        "Take your time. The army's not going anywhere, and neither am I.",
        "That's the count, all of it, read out in front of everyone.\n\nBloodhoof's ours, and Eclipsed Taurajo's a "
        "step away through the door. There are people still alive out there in Mulgore, ours and the tauren's, and "
        "now we've got somewhere to bring them. That's the next job, and it starts tomorrow.",
        requires_quests=["mq4_the_door_opens"]))
    A(Q("mq4_home", "Home", TORVAH,
        "Walk with me through the town, if you'll stand it. I've been standing in that hall since the fires went out, "
        "and I can't seem to leave it on my own. Every attempt on the bluffs went past this town without stopping. "
        "This time it's ours, and there's somewhere to come back to. Walk with me to the totem, and don't ask me "
        "anything on the way.",
        [explore(TOTEM, "Walk through Bloodhoof with Torvah to the totem", zone=BH)],
        "Walk on my right. Don't talk until we get there.",
        "This is far enough.\n\nThe Horn stays in Bloodhoof from tonight. We'll build it up from here, and we'll "
        "bring in whoever's still out there alive, and when it's strong enough, we'll look up at the bluffs, and "
        "not before. You'll be at the front when we do, because the Horn walks first.",
        requires_quests=["mq4_the_hearth_taker"]))
    return out
