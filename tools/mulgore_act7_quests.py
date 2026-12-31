"""
Mulgore, Act 7: the Road North (12 quests; the choice is two of them). Level 60. Read by
tools/build_mulgore_act7_quests.py. The plan is docs/mulgore_act7_plan.md; the dialogue topics are in
world/quest_dialogue_mulgore_act7.py.

Kyle, 6 Dec 2026: the act ends at "A siege camp at the foot", "One death, at the foot" (War-Captain Grenna Splitjaw),
the choice is "Which way up to the foot" (the army's siege quartermaster or a Horn scout's stall), Thunderhorn is "Too
late", the rises loom but are the raid's, "We can get some new demons", "Ensure whatever is sold is a fit for the
game", and "save a spot for Asher at the foot of the bluffs" (tools/handbuilt_mulgore_north.ASHER_SPOT: kept empty).

THE STORY
  THE ROAD (1-5). The north bridge opens. Keiko's last fire is Thunderhorn's, and it went out: everyone there has
    risen. Narm sings them down. The road's dead, and the first look at the foot.
  WHICH WAY UP (6). The old road with the army, or Torvah's path past his own old camp. Both say what they bring.
  THE FOOT (7-8). The Hornbreaker, and Grenna holds the ground with her life. Thrall sits with her.
  THE CAMP (9-10). The siege camp goes up, and holds its first night.
  THE HORN (11). Torvah gives you the horn he carried on the fourth attempt. Nothing past the Honored cap is said.

VOICE: the earlier acts' rules, and no narrator tics.
"""
from tools.mulgore_quests import (Q, k, explore, story, dialogue, fight, kill, fetch, carry, boss,  # noqa: F401
                                  TOWN)

BH = "bloodhoof_approach"
NO = "the_fallen_bluff_approach"

GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, NARM = (
    "bt_grenna", "bt_torvah", "bt_keiko", "bt_caelith", "bt_merrit", "bt_sylvorin", "bt_thrall", "bt_narm")
F_TORVAH, F_THRALL, F_MERRIT, F_CAELITH = "ft_torvah", "ft_thrall", "ft_merrit", "ft_caelith"

HUB_GIVERS = {GRENNA, TORVAH, KEIKO, CAELITH, MERRIT, SYLVORIN, THRALL, NARM, F_TORVAH, F_THRALL, F_MERRIT, F_CAELITH}
FACTIONS = {
    GRENNA: "orgrimmar", THRALL: "orgrimmar", F_THRALL: "orgrimmar", TORVAH: "unbroken_horn",
    F_TORVAH: "unbroken_horn", KEIKO: "the_wakened", CAELITH: "sunreach_conclave", F_CAELITH: "sunreach_conclave",
    MERRIT: "the_forsaken", F_MERRIT: "the_forsaken", SYLVORIN: "emerald_reclamation", NARM: "thunder_bluff",
}
CAPSTONES = {}

#: Grenna dies in this act, so her one optional Act 5 job (Kyle the Frenzied) is done before the north bridge opens,
#: and nobody loses a quest or its loot to her death
AFTER_ACT6 = ["mq6_a_full_town", "mq5_kyle_the_frenzied"]

# ------------------------------------------------------------------------------ places (walkable, checked)
ROAD_SOUTH = (90, 164)
ROAD_MID = (90, 124)
WELL = (146, 104)
FOOT = (90, 54)
LIFTS = (90, 44)
ROAD_TOP = (90, 70)
PATH = [(34, 172), (28, 148), (30, 122)]
OLD_CAMP = (32, 96)
PATH_TOP = (38, 66)
CAMP_WEST, CAMP_EAST = (78, 58), (104, 58)

FETCH_DROPS = {}
STARTER_DROPS = {}
STARTER_IDS = {}

FIGHTS = {
    "mq7_the_old_road": {
        "zone": "The Fallen Bluff Approach", "at": list(ROAD_TOP), "radius": 3, "level": 61,
        "waves": [["Bluff-Fallen Brave", "Hunter-Rise Stalker"],
                  ["Spirit-Rise Wailer", "Bluff-Fallen Brave"]],
        "intro": "The army comes up the old road with its drums going, and everything at the foot hears it coming.",
        "between": ["The first rush breaks on the front rank, and the wailers come drifting down off the cliffs."],
        "won": "The road's open to the foot, and the army's dug in at the top of it, very loudly.",
        "objective": "mq7_the_old_road", "where": "the top of the old road",
    },
    "mq7_taking_the_foot": {
        "zone": "The Fallen Bluff Approach", "at": list(FOOT), "radius": 3, "level": 62,
        "waves": [["Bluff-Fallen Brave", "Bluff-Fallen Brave", "Rootflesh Creeper"],
                  ["The Hornbreaker"]],
        "intro": "Grenna plants her axe at the edge of the foot and says this ground is ours. Something at the lifts "
                 "stands up.",
        "between": ["The dead fall back, and the Hornbreaker walks out from under the lifts, dragging its "
                    "counterweight, straight at Grenna."],
        "won": "The Hornbreaker goes down at the foot of the lifts. Grenna's still standing over the ground she "
               "promised you, and then she isn't.",
        "objective": "mq7_taking_the_foot", "where": "the foot of the bluffs",
    },
    "mq7_the_camp_holds": {
        "zone": "The Fallen Bluff Approach", "at": list(FOOT), "radius": 3, "level": 61,
        "waves": [["Spirit-Rise Wailer", "Hunter-Rise Stalker"],
                  ["Rootflesh Creeper", "Bluff-Fallen Brave"],
                  ["Hunter-Rise Stalker", "Hunter-Rise Stalker", "Spirit-Rise Wailer"]],
        "intro": "The first night at the foot, the rises send everything they've got down the cliffs at the camp.",
        "between": ["They break on the barricade and pull back, and then they come again from the other side.",
                    "The last of them come down in a rush, the hunting things first."],
        "won": "Dawn comes up red over the rises, and the camp's still standing.",
        "objective": "mq7_the_camp_holds", "where": "the siege camp at the foot",
    },
}


def build():
    out = []
    A = out.append

    # ============================================================================== THE ROAD
    A(Q("mq7_the_north_bridge", "The North Bridge", TORVAH,
        "Every pocket we could reach is home, and the north bridge is the only road left in Mulgore. Four times "
        "I've crossed it, and once I came back down it. The old road runs from the bridge to the foot of the bluffs, "
        "and the dead of three attempts lie along it. Walk it with me as far as the middle and tell me what's "
        "changed. What hasn't changed, you can leave to me, because I remember all of it.",
        [explore(ROAD_SOUTH, "Cross the north bridge onto the Thunder Road", zone=NO),
         explore(ROAD_MID, "Walk the Thunder Road as far as the middle", zone=NO)],
        "Look up once, and after that try not to, because the rises get worse the longer you're looking.",
        "They've grown since the fourth attempt. The rises were stone when I came down, and now they're something "
        "else.\n\nKeiko's waiting for you. She saw a fire go out last night, and she won't say which one.",
        requires_quests=AFTER_ACT6))
    A(Q("mq7_the_last_fire", "The Last Fire", KEIKO,
        "There was one fire left that I hadn't counted, at Thunderhorn Water Well, north-east of the road, and last "
        "night I watched it go out. I dreamt about it before I saw it, the way I always do, and in the dream nobody "
        "was cooking at it. Go to the well, please, and see who's there. If it's what I think, the Unrested Braves at the well will need putting down gently. "
        "They waited three years for us, and we were a day late.",
        [explore(WELL, "Reach the camp at Thunderhorn Water Well", zone=NO), k("Unrested Brave", 6, zone=NO)],
        "Don't look at their faces if you can help it. I made that mistake at Red Rocks.",
        "It's all of them, then, every one of them who'd lit that fire.\n\nThey were holding on, and then they couldn't, "
        "and I'll never know which night it was. Narm wants to sing them down. Take him their names, because "
        "I couldn't bear to.",
        requires_quests=["mq7_the_north_bridge"]))
    A(Q("mq7_names_at_the_well", "Names at the Well", NARM,
        "Keiko gave me the names from the well, eleven of them, carved into the stones round the rim by people who "
        "knew they might not be there when we came. I'll sing them down the way I sang Red Rocks. This time I'd like "
        "someone to sit with me who was there at the end. Sit with me, and tell me about the well. In return you'll "
        "hear who they were, every one of them.",
        [dialogue("the_names", "the_well", "the_pocket_nobody_reached")],
        "I'll sing slowly. Some of the names are children's, and those take longest.",
        "That's all eleven, and they're resting.\n\nI've sung more of the dead to rest in Mulgore than I ever sang "
        "living tauren into the world. When the bluffs are ours, I'm going to sing something else for a while.",
        requires_quests=["mq7_the_last_fire"]))
    A(Q("mq7_the_roads_dead", "The Road's Dead", SYLVORIN,
        "The dead along the Thunder Road aren't the dead of this war. They're the braves of the first three attempts, "
        "grown half into the cliffs, and the rises send them back down every night. Bluff-Fallen Braves, the scouts "
        "call them, and the Penitent Braves walk with them. I'd like the road clear before the army walks it, and I'd like them to have some peace. Put them "
        "down, as many as you can find.",
        [k("Bluff-Fallen Brave", 6, zone=NO), k("Penitent Brave", 4, zone=NO)],
        "They still carry their horns. Leave the horns where they fall, because they're the road's now.",
        "The road's clear as far as the foot, for tonight.\n\nI found a horn with a name carved on it, from the "
        "second attempt. I've given it to Torvah, and he hasn't said a word about it.",
        requires_quests=["mq7_the_north_bridge"]))
    A(Q("mq7_eyes_on_the_foot", "Eyes on the Foot", KEIKO,
        "Before anyone goes to the foot, I'd like to see it, and I'd like you to see it with me. There's open ground "
        "under the cliffs where the lifts came down, and something stands guard there that I keep dreaming about. "
        "Get close to the lifts and look, and clear the Spirit-Rise Wailers off the ground so we can come back. "
        "Don't go near whatever's standing at the bottom of them. If it notices you, we lose the only advantage we've "
        "got.",
        [explore(FOOT, "Reach the open ground at the foot of the bluffs", zone=NO),
         explore(LIFTS, "Look at the broken lifts from close enough to count the chains", zone=NO),
         k("Spirit-Rise Wailer", 4, zone=NO)],
        "If it moves, come back. It hasn't moved in three years, and I'd like to keep it that way until we're ready.",
        "It's covered in horns. Every horn ever blown against the bluffs, broken, and grown into it.\n\nTorvah and "
        "Grenna are arguing about how to get the army up there. You'll want to hear both of them, because they "
        "don't agree.",
        requires_quests=["mq7_the_roads_dead", "mq7_the_last_fire"]))

    # ============================================================================== WHICH WAY UP (THE CHOICE)
    A(Q("mq7_the_old_road", "The Old Road", GRENNA,
        "The army goes up the old road, loud and fast, with every drum we've got, and the rises can watch us come. "
        "That's how the Horde takes ground, and it's how I'll take this. My quartermaster comes with the column, "
        "with elixirs and charges and potions enough for everyone at the camp. Torvah wants to creep up some goat "
        "track he won't explain. Walk at the front of the column with me, and we'll see who's right.",
        [fight("mq7_the_old_road", "March up the old road at the front of the column")],
        "Keep up and stay in the front rank, because anything that runs at the drums runs into us first. That's the point.",
        "We're at the top of the road, and nobody's going to say we crept.\n\nDrogga's setting up her stall as "
        "soon as there's ground to set it on. Tomorrow we take the foot.",
        requires_quests=["mq7_eyes_on_the_foot"], excludes_quests=["mq7_torvahs_path"]))
    A(Q("mq7_torvahs_path", "Torvah's Path", TORVAH,
        "There's a way to the foot along the western cliffs, behind the ridge, that the army doesn't know about. I "
        "came down it, the last time, and I swore I'd never walk it again. Come up it with me and keep quiet about "
        "what you see on the way. A Horn scout comes with us, a hunter, and she'll sell the camp arrows and trail "
        "food the road never could. The Hunter-Rise Stalkers hunt that path, so we'll go carefully. Walk it with "
        "me, please, and don't ask me about it.",
        [explore(PATH[0], "Follow Torvah behind the western ridge", zone=NO),
         explore(OLD_CAMP, "Pass the old camp under the cliffs", zone=NO),
         explore(PATH_TOP, "Reach the top of Torvah's path above the foot", zone=NO),
         k("Hunter-Rise Stalker", 5, zone=NO)],
        "I'll walk past that camp without looking at it, and you'd best do the same.",
        "We're above the foot, and the rises never saw us come.\n\nLessa's setting up her stall in the camp as "
        "soon as it's built. I'm going to sit here a while before we go down, and you don't need to sit with me.",
        turn_in_npc_id=TORVAH, requires_quests=["mq7_eyes_on_the_foot"], excludes_quests=["mq7_the_old_road"]))

    # ============================================================================== THE FOOT
    A(Q("mq7_taking_the_foot", "Taking the Foot", THRALL,
        "Grenna will plant her axe on the foot of the bluffs tomorrow, and the army will hold the ground she plants "
        "it in. The thing at the lifts will come for her, because it comes for whoever leads. She knows, and so do I, "
        "and she won't hear of anyone else going first. Stand beside her. Whatever happens at the foot, I'd like you "
        "to be the one standing next to her.",
        [fight("mq7_taking_the_foot", "Stand beside Grenna and take the foot of the bluffs")],
        "Its maul is a lift's counterweight on a chain. When it swings it, don't be where it lands.",
        "She held it. She held it with her last breath, and the ground's ours.\n\nShe told me before we went up "
        "that if she fell, I was to make sure it was worth it. I'm going to sit with her for a while, if you'll "
        "come and find me after.",
        turn_in_npc_id=F_THRALL, requires_any_quests=["mq7_the_old_road", "mq7_torvahs_path"]))
    A(Q("mq7_thralls_watch", "Thrall's Watch", F_THRALL,
        "Grenna Splitjaw was my War-Captain for eleven years, and she never told me what I wanted to hear. She "
        "was right more often than I was, and she made sure I knew it. I've kept watch over her since the fighting "
        "stopped, and I'd like company for the last of it. Sit with me a while, and let me talk about her. Then "
        "she's going home to Orgrimmar.",
        [dialogue("grenna", "the_foot", "what_she_asked")],
        "Sit wherever you like. She'd have told us both to stop moping and go build something.",
        "This is her badge, from her armour, and she'd want it to go to someone who was there.\n\nShe goes home tomorrow with "
        "an escort of every grunt in the camp. The rest of us have a camp to build, and she'd be furious if we "
        "didn't start.",
        requires_quests=["mq7_taking_the_foot"]))

    # ============================================================================== THE CAMP
    A(Q("mq7_raising_the_camp", "Raising the Camp", F_MERRIT,
        "We've got ground, and now we need a camp on it, and the Rootflesh Creepers keep crawling back over the "
        "rubble every time we clear it. They come down off the Elder Rise in the dark, slow and grabbing. I'd like "
        "them gone before we put up a single tent. Clear them, and help the crews stake out the camp's two ends. "
        "Grenna's grunts are doing the lifting, and they'd like to do it in peace.",
        [k("Rootflesh Creeper", 6, zone=NO),
         explore(CAMP_WEST, "Stake out the camp's west end", zone=NO),
         explore(CAMP_EAST, "Stake out the camp's east end", zone=NO)],
        "Their roots grab at ankles. Keep moving, and they'll grab at the grunts instead.",
        "There are tents, braziers and a barricade on ground that was rubble this morning.\n\nIt's not Bloodhoof, but it's "
        "ours, and it's the closest anyone's ever camped to the bluffs. Caelith thinks the rises will try us "
        "tonight.",
        requires_quests=["mq7_taking_the_foot"]))
    A(Q("mq7_the_camp_holds", "The Camp Holds", F_CAELITH,
        "The rises have been watching the camp go up all day, and I can feel them deciding something. Tonight they'll "
        "send everything down the cliffs at us, and my wards will only buy us so long. Every attempt before this one "
        "broke on its first night at the foot. I don't intend for ours to. Stand at the barricade with me, and we'll "
        "see the sun come up together.",
        [fight("mq7_the_camp_holds", "Hold the siege camp through its first night")],
        "When they come from both sides, the wards hold the east, and you're holding the west.",
        "It's dawn, and the camp's standing, and the rises have stopped trying for now.\n\nWe've got towers on both ends "
        "and Kauth's cousin's set up a cookpot and bedrolls. Torvah's been asking for you since first light.",
        requires_quests=["mq7_raising_the_camp"]))

    # ============================================================================== THE HORN
    A(Q("mq7_the_horn", "The Horn", F_TORVAH,
        "Walk out to the edge of the camp with me, where you can see the lifts. On the fourth attempt this horn went "
        "up those lifts with me, and it came back down, and it's been wrapped in my pack ever since. Not once has it "
        "been blown. Every horn on that thing at the foot was blown and broken, and this one's still whole. Sit "
        "with me a while, because there's something I'd like to give you.",
        [dialogue("the_lifts", "the_fourth_attempt", "the_horn")],
        "Sit on the counterweight, if you like. It's the only thing out here that's never moved.",
        "Take it, it's yours. Blow it when you're ready to go up, and the Horn will "
        "follow you. The lift's the trouble now. Come and see me about that.\n\nThat's all I'll say today. The rest of it's for when we're standing at the top.",
        requires_quests=["mq7_thralls_watch", "mq7_the_camp_holds", "mq7_names_at_the_well"]))

    # ============================================================================== THE LIFT
    # Kyle, 31 Dec 2026: "I want a lock on fallen bluffs. You get the items from the other 3 raids". The last boss of each of the others has one on it (data/raids/raids.json "part", world/raid.part_of), and this quest is what opens the raid.
    A(Q("mq7_parts_for_the_lift", "Parts for the Lift", F_TORVAH,
        "The lift won't move, and I know why. Everything we've bolted to that pad has gone soft and gray by morning: "
        "our iron, the army's iron, all of it. I've been asking about for something that won't rot, and there are three "
        "things I'd trust. The dig under Gallery Zero has a creature in it called the Hinge, and it hangs on a pin that "
        "nothing has ever worn down. The Shadow of Tethys, out at the Sunless Call, was held to the sea floor by a chain "
        "that never rusted. And under the First House there's an engine called Thrundvar with a gear in it that hasn't "
        "stopped turning since before there were people. Bring me the pin, the chain and the gear, and I'll get you up there.",
        [{"type": "fetch", "target": "lift_hinge_pin", "count": 1, "label": "The Hinge's Pin, from Gallery Zero"},
         {"type": "fetch", "target": "lift_tethys_chain", "count": 1, "label": "Tethys's Chain, from the Sunless Call"},
         {"type": "fetch", "target": "lift_thrundvar_gear", "count": 1, "label": "Thrundvar's Gear, from the Underforge"}],
        "Nobody goes after those alone. Take the best people you've got, and take your time. The bluffs aren't going anywhere.",
        "Put them down here, gently. Look at that. I left our own bolts beside them for a minute, and it's the bolts that "
        "are going gray.\n\nGive me an hour with the pad. When you're ready, step on, and it'll take you up.",
        requires_quests=["mq7_the_horn"]))
    return out
