"""Under roads: the dungeons, for somebody who's cleared them before. The ninth batch of the quests that only open with a prestige. Read by
tools/build_climb_story.py.

WHAT THEY'RE ABOUT. You've been down there, you did the job, and it needs doing again. Everybody who sends you back has a different reason why, and none of
them's "because it's there". These all ask for more than one of the people who live in a place, since you know the way round it now.
"""
from tools.first_steps_again import kill, look, say

A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "ur_", "climb_under_roads", "UNDER ROADS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def bosses(zone, *names):
    return [{"type": "kill_boss", "target": n, "count": 1, "zone": zone} for n in names]


LETTERS, NPCS, ITEMS = [], [], {}

QUESTS = [
    q("still_dripping", "Number Four's Been Started Up", "ub_captain", "underbed", 12, 1,
      "I told you that there was no thump. I listened every night for a month, and it was lovely, and I got to thinking of it as mine.\n\nThe thump's back. It's only the one pump, it's Number Four, and it's not the company, they've gone. It's their engineer. He walked back down here by himself with a spanner, and he's got it going again, and he isn't even bottling it. The water's going round in a ring. I went and had a look through the grille, and he's sat next to it with his hand on the pipe, like you'd sit with a sick horse. "
      "I'm sorry for him, I truly am. But that's my river that he's holding hands with.",
      bosses("pumphouse", "Number Four", "Chief Engineer Grix Fullbore"),
      "He'll not come quietly. He's never done anything quietly, he can't hear himself.",
      "That's stopped it. I give it a week before I sleep right.\n\nHe left his spanner. It's got a name on the handle, and it isn't his, it's the pump's. He'd called it Doris.", None, POOL="pump"),
    q("second_opinion_cub", "He Won't Eat", "oc_nurse", "open_cage", 15, 1,
      "I've hatched ducks, and I've hatched geese, and I've had a word with myself about what's in the Clutch. You went down there for me and you put a stop to it, and I said, 'That's that, Hesper.'\n\nWell, there's always another egg, isn't there? It's what a nest's for. There's something in there again that's got itself under her shells, and it's fat, and it's loud, and the *real* one's gone off its food. It sits up on the Feather and it listens to somebody else being fed. You can see it thinking that it must have done something wrong. "
      "I won't have that. I'll not have that in any nest of mine.",
      bosses("clutch", "The Cuckoo, Who's Been Fed", "Somebody Else's Egg"),
      "Don't you be sorry for it. It's got a perfectly good mother of its own somewhere, and she left it here on purpose.",
      "It's had four sacks of husk, and it's had half of the Mayor's hedge. It's making that horrible noise, and it's *wonderful*.\n\nThere was one tiny one at the back that you'd missed. It's no trouble. I've got it in my hat.", None, POOL="egg"),
    q("draught_again", "He Only Wanted to Come In", "wwd_nan", "winter_ground", 14, 2,
      "Nine thousand daffodils. I've counted them twice! I sat on that wall in my coat, and I counted them, and I wept like a tap.\n\nIt's gone cold again, and I went and shut the door, like you do. I'd not thought. There was something out there that had been living in my house all that time, before you turned it out, and it's been sat on the step ever since. It's a draft. It doesn't know how to be anywhere else. It got in under the door last night, and the ivy's let it in the rest of the way, and they're upstairs, and I can hear them going through my drawers. "
      "I'd let them stop, if they'd ask. But they blew out the fire, and nobody blows out my fire.",
      bosses("house_that_stayed", "The Draft Under the Door", "Ivy, Making Itself at Home"),
      "I'll be on the wall. If you see my other gloves up there then I'd like them.",
      "It's warm right to the corners. You've left a bit of the ivy, round the window. No, I like it, it can stay if it keeps its hands to itself.\n\nHe's come to look at the daffodils as well. He's stood behind me, ever so quiet, with his branches folded. He thinks that I can't tell."),
    q("the_yard_again", "Listening for the Chopping", "sp_sfk_nightwatch", "silverpine_south", 24, 1,
      "You stopped the chopping. I told you that I'd sleep, and that I'd probably wake up listening for it, and I was right on both counts.\n\nI've been posted at this gate for so long that I've started to know what the place does with itself. It fills up. You empty it, and it's quiet for a year, and then one night there's a light in the high window. I don't think that they're the same ones. I think that the keep *wants* a butcher, and it wants a wizard, and it goes and finds somebody who'll do. That's a worse thought than the other one. "
      "I've got a new lad up here, he's nineteen, and he's started to hum along with the chanting. I'd like it stopped before he learns the words.",
      bosses("shadowfang_keep", "Razorclaw the Butcher", "Fenrus the Devourer", "Archmage Arugal"),
      "If there's anybody up there who isn't sure yet, give them the chance to run. Some of them do.",
      "It's dark in all the windows. The lad's gone off to bed, and he's stopped humming, and he says that he hadn't known he was doing it.\n\nI took this off the wall in the guardroom. It's been there since before the wizard. I reckon that it belonged to the last person who got that place to stay empty.", "teachers"),
    q("teachers", "Her Best Student", "cb_waterkeeper", "central_barrens", 24, 1,
      "Have a drink first. You've been a long way round since I last said that to you.\n\nI taught Anacondra. I've told you so. I told you that she was clever, and that she could've been so much more, and you laid her down for me, and I thought that that was the end of what I owed. I was wrong. The caverns still dream, and a dream doesn't know that anybody's died. She was at the pool again last night. She's just as she was at seventeen, she'd got her sleeves rolled up. She asked me a question about eels, and I'd *answered* it before I remembered. "
      "It isn't her. It's only what the place has kept. But it's got the rest of them down there with it, and they've begun on the springs again. I can't go. I'd stop to talk.",
      bosses("wailing_caverns", "Lady Anacondra", "Lord Pythas", "Lord Serpentis"),
      "If she asks you about the eels, it's because they go down to the sea to breed. She never could believe it.",
      "It's quiet at the pool. There are a few eels.\n\nI've taken on two new ones, did they tell you? They're both terrible. One of them's afraid of water. I was sharp with her on Tuesday, and I went after her, and I said that I was sorry. I never did that, before. I'm eighty, and I'm still finding out what I did wrong.", None, POOL="keep"),
    q("round_table", "A Drink With Herod", "org_warrior_trainer", "orgrimmar", 38, 1,
      "I've a shadow for a name, and I've taught nine hundred warriors, and I'll tell you what I can't teach. You learn it by going back to something that nearly killed you, when you already know that it nearly killed you.\n\nThe Armory's got its champions up again. There's a big one in a helmet who shouts, and there's one who's never lost a duel, or he says that he hasn't, and I'd like to see how he explains you. The young ones think that courage means you don't know. They've watched you walk out of here tonight with your eyes open. "
      "I want them to watch you walk back in.",
      bosses("scarlet_monastery:_armory", "Herod", "Master-at-Arms Dorran Pike"),
      "Lose your temper once, and only once. It ought to be on purpose.",
      "They were all up on the wall, waiting. Nobody'd told them to.\n\nOne asked me if you weren't afraid. I said, 'Look at the hands.' You'd still got hold of your weapon, and we'd been talking for five minutes. That's a better lesson than any that I've got.", None, POOL="armory"),
    q("the_same_ledger", "Whoever Holds the Pen", "brill_pf_flamewarden", "brill", 34, 1,
      "You brought me a book of names. I've written three hundred and nine letters off the back of it. I've had answers to forty. One of them was from a man who'd been told that he was dead.\n\nThey've started another one. I'd have been surprised if they hadn't. There's always somebody with a neat hand who'll do that sort of work, and be told that it's only writing. It's got a new archivist's chair, and it's got the same dogs under it. I was a fireman, back in Brno. People ask me if I ever got tired of there being another fire. "
      "You don't get tired of it. You do get very fond of the hose.",
      bosses("scarlet_monastery:_library", "Houndmaster Loksey", "Archivist Dana Mercer", "Arcanist Doan"),
      "Get the book out first, if there's a choice. The building can look after itself.",
      "It's four pages. They'd only got as far as four pages, and I know every one of those camps, and they're all still *there*. I can send somebody tonight.\n\nI've never got one early before. Give me a minute, would you? I'd like to just sit here and hold it."),
    q("yvaines_window", "It's Smaller Every Time", "hbe_durnholde_scholar", "tarren_mill", 30, 2,
      "You could cross that yard in twenty paces. I said to you that everybody's surprised by how small it is. I've been again since, and I counted, and it's nineteen.\n\nI've written it up. It's four hundred pages, and it's got a good deal in it about walls. And then a boy came to see me, an orc, he was about twelve. He'd walked from Hammerfall to see the place where the Warchief was kept, and the Syndicate were in it, and they set the dog on him. He's all right. He said to me, 'I only wanted to stand in it.' "
      "I've put the book in a drawer. I think that I've been writing it for the wrong people. I'd like that yard empty for one afternoon, please, all of it, dogs and barons and turnkeys.",
      bosses("durnholde_keep", "Houndmaster Sable", "The Turnkey", "Baron Aliden Perenolde"),
      "I've told him to wait by the mill, and I've given him a bun.",
      "He stood in it. He went right to the middle and he stood there for a while, and then he paced it out. He got seventeen. He's got longer legs than I have.\n\nThen he said, 'It isn't very big, is it?' and he looked so *pleased*. I'm going to put that on the first page, and I'm going to take out the bit about the walls.", None, POOL="yard"),
    q("ninety_crowd", "The House Would Like a Word", "stvc_arena_tout", "central_stranglethorn", 37, 1,
      "You're on the board again. I'd like you to know that it wasn't me. I went to put you up, at a very fair price, and you were already on it. Somebody'd written you in, in chalk, at the bottom, and it says 'the same one'.\n\nThe crowd's worked it out. They've seen the shoulder drop. There's an old troll in the top row who's been coming for thirty years, and he stood up and he shouted your name, and it wasn't the name that you were using. The house doesn't like it. You can't set odds on somebody who's already won. So they've put up everybody that they've got, all on the one card. "
      "I've got nothing on it. I mean that. I only want to watch.",
      bosses("gurbashi_arena", "Vek'tar the Unbeaten", "Zul'gar Hammerfall", "Jen'shala, the House Favourite"),
      "Give them a wave when you go in. They've made a banner. It's spelled wrong.",
      "I've never heard a noise like it. They were throwing hats! Zul'tamo came down from the gatehouse, and he didn't say anything, he just shook your hand. He's never shaken anybody's hand. I don't think he knew which one to use.\n\nI did have a little something on it, all right. It was a silver. I've had it framed.", None, POOL="arena"),
    q("tablet_you", "Under R", "kg_scout_master", "kargath", 44, 3,
      "Every scout that I send out comes back with a new map, because the old one's wrong. It's the same all over. I've got used to it. The one thing in this whole canyon that didn't use to change was what's under Uldaman, because it's all written down.\n\nWell, somebody's rubbing it out. Ruuk's got a lad who can get in by the back stair, and he says that the big hall's lit up again, and that the Archivist's walking up and down the shelves, taking tablets out and putting them in different places. He's *looking* for something. It's in the section for travelers. It's under R, for 'Returned'. "
      "Dr. Okafor told me what she found on the Catalogue Ground. I'd say that he's been sent to find out where you go, and he can't, and he's getting upset about it.",
      bosses("uldaman:_the_hall_of_records", "The Obsidian Sentinel", "The Archivist", "Archaedas"),
      "Leave your name off everything. I know how that sounds, going into a library.",
      "It's gone dark again down there. The lad had a look at the shelf on his way out.\n\nThere's a gap in it, about as wide as your hand, between 'Rest' and 'River'. They've left it empty, and somebody's put a very small light over it. I don't know what you make of that. I've told him to stay out of there.", None, POOL="hall"),
    q("falls_grief", "What She'd Have Said", "sp_shadow_hunter", "shadowprey_village", 50, 1,
      "The loa went quiet after you laid the Princess down. I thought it was peace. I've been a shadow hunter for twenty years, and I ought to know the difference between somebody who's at peace and somebody who's holding their breath.\n\nShe's sat back up. Grief does that. You think that you've put it in the ground. I went and stood above the falls, and I listened, and she's not cursing anybody this time. She's just saying his name. She says it, and then she waits, as if this'll be the time that he answers. And every time that he doesn't, the ground gets a bit more sick. "
      "It's a hard thing that I'm asking. Go and be with her at the end of it. It might be that somebody has to do it more than once.",
      bosses("maraudon:_earth_song_falls", "Tinkerer Gizlock", "Glimmerback", "Princess Theradras"),
      "The loa say that you should take your hat off. If you've not got a hat then they'd like you to borrow one.",
      "I heard it from up here. She said his name, and then there was a gap, and she didn't say it again.\n\nVarekh walked down to the pool this morning. There's a flower there. It's an ordinary one, it's yellow. He's been a khan for forty years, and he got down on all four of his knees to smell it.", None, POOL="falls"),
    q("first_step", "The First Step", "hin_granny", "hinterlands_east", 50, 2,
      "I've got to the six thousandth. I go up in the mornings, when it's cool, and I say hello to each of them, and I look at their stone, and I tell them it's a good one. Then I come down and do the soup.\n\nThey've been putting them down. It's a lovely sound, is a stone being put down. They go off home. But there's a few up there who won't have it. There's that Mazj'in on the bottom landing, he's got his table out again, and he's taking a toll off people for coming *down*. And the Priestess says that if there's nobody carrying, then what was it all for? "
      "I know what she means. I'd a husband like that. You can't argue with them. I've only got three thousand left to do, and I'm eighty thousand years old, and I'd like to be done by Christmas.",
      bosses("jinthaalor", "Toll-Keeper Mazj'in", "Vile Priestess Hexx", "The Wind Under the Stair"),
      "There's soup when you get back. It's Thursday, so it's the good one.",
      "They've all gone past. I sat on the bottom step, and I moved my feet for them. One little lad gave me his stone to hold, and he said that he'd be back for it, and he ran.\n\nI've got it here. It's got a face scratched on it. I think that it's me. He's given me a very big nose.", None, POOL="stair"),
    q("captains_wake", "Orrin's Watch", "lh_grandmother", "lanternhang", 30, 1,
      "We buried his sash under the root, and the whole town came. I said to everybody that I'd done my waiting. I'm a dreadful old liar.\n\nI knew when you brought it back that there'd be more to it. You were very good, you didn't say anything. You just didn't look at me. It's still going about down there, isn't it? It's got his shoulders. Ferra saw it, and she came and told me, the brave girl, and she held my hand. The Gnawers have got a new brood on, and they put him in front, because they've noticed that we won't shoot. "
      "He was a good captain. He'd be so angry. Will you go and relieve him? That's what you call it, when somebody's been on for too long. You say, 'I relieve you, sir.'",
      bosses("marrow_shaft", "The Marrowmaw", "Warden-Captain Orrin Vale, Broodbound"),
      "Say it out loud. He was particular about it.",
      "And did he stand down? Yes, he would. He'd a lovely way of doing it, he'd let all of his breath out at once.\n\nI've been down to the root, and I told him that he's off duty. Merrit's got the next watch. She's fifty-three, and her knees hurt. He'd have liked her.", None, POOL="shaft"),
    q("founder_argues", "Clause Eleven", "ad_matriarch", "ardenhall", 24, 1,
      "Casimir Ardenne founded this house, and you laid him down for me, and I put our seal on his bier. That was the end of it, I believed, and it was a very proper end.\n\nHe's up again. He isn't raging about this time, he's quite calm, and he's *reading*. He's sat on the edge of his own tomb with the Charter across his knees, and he's found something in clause eleven. I had it from the archivist, who got close enough to hear, and then ran. It seems that he never meant for the houses to be hereditary. It was going to be nine years each, and then you gave somebody else a go. "
      "I've read the clause, and he's right. I intend to announce it on Sunday. I'd simply prefer to do it myself, and not have it done by my great-grandfather's great-grandfather, at dinner, with a sword.",
      bosses("founders_deep", "The Bound Herald", "Founder Casimir Ardenne"),
      "You might tell him that I've read it. I believe that that's all he's after.",
      "He lay down when you told him? He just lay down, and folded his hands? Well, I'll be blowed.\n\nI've announced it. There was a silence, and then a kitchen maid called Bess put her hand up, and said that she wouldn't mind having a go. I've got two years to go on mine. I'm going to teach her everything I know, and she's going to do it all quite differently.", None, POOL="charter"),
    q("keeper_of_rolls", "Seven Hundred and Twelve", "au_eighth_elder", "aurelion", 52, 1,
      "My grandmother kept the rolls of the Eighth, and she wouldn't leave them, and you went down there and saw to it that she could. I've got the book. I've been reading it a page a night.\n\nThere's a page missing. It's got a hundred and four names on it. It's Tanner's Row, all one side of it, and it was torn out before the ring fell. I remember that street. I remember that there *was* a street. The council told them to stay in their houses, you see. It's in the minutes. She'd have known, and she'd have kept hold of the page to show somebody. "
      "She was trying to give it to you, I believe. I don't suppose that anybody'd have noticed, she's rather alarming. She's up again. She'll not lie still until it's been handed over.",
      bosses("eighth_ring", "The Old Bellwether", "Magistrate Odile Ashlane"),
      "Let her finish what she's saying, if you can. She always did go on.",
      "It's her hand. A hundred and four, and she's written underneath it, 'They were told to stay in. I've got it in writing.'\n\nI'm going to read them out in the council chamber tomorrow, and they're going to sit there, and they're going to listen to all of it. I'm ninety, and what are they going to do to me?", None, POOL="rolls"),
    q("classroom", "Lower Set", "wpl_bulwark_sewer_agent", "bulwark", 58, 1,
      "I read Malicia's notes. It took me eleven nights to get through the cipher, and do you know what it was? It was marking. She'd got sixty students, and she'd written a line for each of them. One said, 'Tries hard, talks too much,' and another said, 'Needs to be firmer with the bones.'\n\nI was a student, once. I sat in a room just like that one, and I tried hard. Nobody ever told me that I could just get up and leave.\n\nThey've started a new term. I've watched them go in, they're children, half of them, they've all got new pencils. I can get them out by the old way under the city. I'll need the staff room empty first.",
      bosses("scholomance:_lower_halls", "Instructor Malicia", "Lord Alexei Barov", "Darkmaster Gandling"),
      "I'll be in the tunnel with a lamp. If you see any of them wandering about, tell them that class is dismissed.",
      "That's twenty-three of them, and they're all upstairs with the Chaplain, being given cocoa. One of them asked me if he'd get into trouble for missing the test.\n\nI said, 'What's your name?' and I wrote it down, and I put, 'Tries hard,' and he looked at it as if I'd given him a pony.", None, POOL="school"),
    q("azurmaw_question", "The Question That He Asked", "ev_ilana", "everlook", 60, 2,
      "You've put down the Eldest of Mazthoril, and I wrote the report for the Magister. I left something out. I've never done that before, I've been terribly guilty about it.\n\nWe found his last words. The whelps had them. They pass things on. He'd said, 'Has it stopped?' That was all, and nobody knew what he meant. I've been over every reading that we have, and I think I do now. There's something humming underneath that lair, and it's been humming since before there were dragons. They weren't hoarding down there. They were *sitting on it*. "
      "There's another Eldest already. They must have drawn lots. He's as frightened as the last one, and he'll kill anybody who comes in. I need to be in that chamber, with my instruments, for as long as it takes to hear one whole note.",
      bosses("mazthoril:_the_deep_lair", "Hoardkeeper Rimescale", "Azurmaw, Eldest of Mazthoril"),
      "I'll be right behind you with a tuning fork. I do know how that sounds.",
      "I've got it. It isn't a hum. It's very slow, that's all. It goes up, and then there's a long time, and it goes down. It's somebody breathing.\n\nI've not told the Magister. I've told the whelps that somebody's going to come and take a turn at sitting there. I've got a cushion, and I've got a very long book.", None, POOL="lair"),
    q("late_shift", "They've Started Without Him", "epl_lh_knight", "lights_hope_chapel", 58, 3,
      "I rode with half of the men in that city. I've asked you to put down every one of them, and you've done it, and I've prayed over the list. I go to light the candles, and there they are again on the road, at the gate, in the same order. I know the order. It's how we used to stand for inspection.\n\nI believe that I've had it wrong. I've been praying for them to rest. They don't want to rest. They want to be *dismissed*. Nobody ever dismissed them. The King was dead, and the Prince was what he was, and I was the senior officer who was left, and I ran. "
      "I'd like you to clear me a road as far as the square. I'm going to put my old tabard on, and I'm going to stand in front of what's left of the Third, and I'm going to do it properly.",
      bosses("stratholme:_slaughter_square", "Ramstein the Gorger", "Baron Rivendare"),
      "Tomas has polished my boots. He would insist on it. I've told him that he's a knight now, and he told me to lift my foot.",
      "I said, 'Third Company, you've done all that was asked of you.' I said, 'Dismissed.' My voice broke. And there was a sound that I haven't heard for all these years, it was four hundred pairs of heels coming together.\n\nThen it was only dust, and the sun was coming up. I walked home. I didn't need my stick.", None, POOL="third"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "pump": (15, [("Doris's Spanner", "main_hand", "of the Champion", _w("mace_1h"), S), ("Valve-Wheel Shield Charm", "neck", "of the Tiger", None, A), ("Quiet River Wraps", "wrist", "of the Prophet", _a("cloth"), H)]),
    "egg": (18, [("Hat With an Egg in It", "head", "of the Prophet", _a("cloth"), H), ("Fat Cuckoo's Feather Cape", "back", "of the Tiger", _a("cloth"), A), ("Nest-Warden's Girdle", "waist", "of the Champion", _a("mail"), S)]),
    "keep": (27, [("Off the Guardroom Wall", "main_hand", "of the Champion", _w("sword_1h"), S), ("Sleeves Rolled at Seventeen", "chest", "of the Prophet", _a("cloth"), H), ("Eel-Catcher's Leggings", "legs", "of the Tiger", _a("leather"), A)]),
    "armory": (41, [("Lost Your Temper Once", "ring", "of the Champion", None, S), ("Wall-Watcher's Spaulders", "shoulder", "of the Tiger", _a("leather"), A), ("Four Pages, Early", "off_hand", "of the Sorcerer", None, I)]),
    "yard": (33, [("Seventeen Paces", "feet", "of the Champion", _a("mail"), S), ("First Page of Emeline's Book", "off_hand", "of the Sorcerer", None, I), ("Bun-Crumbed Mantle", "shoulder", "of the Prophet", _a("cloth"), H)]),
    "arena": (40, [("Misspelled Banner", "back", "of the Champion", _a("cloth"), S), ("Top Row Troll's Tooth", "neck", "of the Tiger", None, A), ("Framed Silver", "ring", "of the Sorcerer", None, I)]),
    "hall": (47, [("Small Light Over an Empty Shelf", "off_hand", "of the Prophet", None, H), ("Gap Between Rest and River", "ring", "of the Tiger", None, A), ("Sentinel's Black Glass Edge", "two_hand", "of the Champion", _w("sword_2h"), S)]),
    "falls": (53, [("Borrowed Hat", "head", "of the Prophet", _a("leather"), H), ("Ordinary Yellow Flower", "neck", "of the Sorcerer", None, I), ("Kneeling Khan's Greaves", "legs", "of the Champion", _a("plate"), S)]),
    "stair": (53, [("Stone With a Big Nose On It", "ring", "of the Prophet", None, H), ("Toll-Table Leg", "main_hand", "of the Champion", _w("mace_1h"), S), ("Six-Thousandth-Step Sandals", "feet", "of the Tiger", _a("leather"), A)]),
    "shaft": (33, [("I Relieve You, Sir", "neck", "of the Champion", None, S), ("Broodbound Captain's Edge", "main_hand", "of the Tiger", _w("sword_1h"), A), ("Grandmother Aster's Shawl", "back", "of the Prophet", _a("cloth"), H)]),
    "charter": (27, [("Clause Eleven", "off_hand", "of the Sorcerer", None, I), ("Bess's Apron Strings", "waist", "of the Tiger", _a("leather"), A), ("Founder's Folded Gauntlets", "hands", "of the Champion", _a("mail"), S)]),
    "rolls": (55, [("Page of Tanner's Row", "off_hand", "of the Prophet", None, H), ("Alarming Grandmother's Collar", "neck", "of the Sorcerer", None, I), ("Bellwether's Hoofed Boots", "feet", "of the Champion", _a("plate"), S)]),
    "school": (61, [("New Pencil", "ranged", "of the Sorcerer", _w("wand"), I), ("Tries Hard", "ring", "of the Tiger", None, A), ("Staff Room Cardigan", "chest", "of the Prophet", _a("cloth"), H)]),
    "lair": (64, [("Tuning Fork That Heard It", "main_hand", "of the Prophet", _w("mace_1h"), H), ("Very Long Book", "off_hand", "of the Sorcerer", None, I), ("Drawn Lot of Mazthoril", "neck", "of the Tiger", None, A)]),
    "third": (62, [("Third Company's Last Order", "neck", "of the Champion", None, S), ("Stick He Didn't Need", "two_hand", "of the Prophet", _w("staff"), H), ("Boots Polished by a Knight", "feet", "of the Champion", _a("plate"), S)]),
}
