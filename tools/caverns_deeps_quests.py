"""
The Caverns of Time's five dungeons: two quests each, and Oryon's at the end of all five. Read by tools/caverns_quests.py, whose rules and
helpers these use. The dungeons are tools/handbuilt_caverns_deeps.py.

The first of a pair sends you in for somebody or something, and the second's the last boss. The second pays a pick of four at item level 69,
made by hand (FINALES), and the last of all pays a pick of five epics (EPIC_FINALE).
"""
from tools import caverns_quests as C
from tools import handbuilt_caverns_deeps as D

TIDY, OSRIC, NURSE, LADY, SATHRELLE, RAVANE, HALKA, GRATHNOK, BRANNOCH, NETTA = ("cvh_lost_maker", "cvt_timekeeper", "cvm_nurse", "cvm_lady", "cvb_teacher", "cvb_student", "cvu_oldest", "cvu_stairkeeper",
                                                                                 "cvh_mason", "cvt_wife")


def boss(target, floor):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": floor.lower().replace(" ", "_")}


def build(Q):
    out = []
    A = out.append
    L = C.LOWER
    # ================================================================================= the Makers' Yard
    A(Q("cv_left_on_the_wheel", "Left On the Wheel", BRANNOCH, "Levelstone's",
        "I went in! I know that I shouldn't have, but the door was open, and I'm only flesh. They've got a yard in there, with a bench for every sort of job, and a wheel. Bless me, that wheel! It's still going. They went home and nobody turned it off. I put my hand out to stop it, the way that you would, and it had my "
        "glove, and then it had a good look at me. There's a lot of half-made things stood about in there, and it's making more, and every one of them comes out a bit angrier. You can't leave a wheel running with nobody at it. It's the first thing you're taught.",
        [boss("The Wheel", D.YARD), boss("The Kiln, Still Hot", D.YARD)],
        "And if you'd see to the kiln, while you're in there. That's the second thing you're taught.",
        "Has it stopped? You can hear that it's stopped, can't you? It's as though the hill had put something down.\n\nThey'll be cross when they get back. I'll leave a note. I'll say that it was me, I'm old, what can they do? I got my glove back, look. It's got six fingers now. It's lovely work.",
        C.HILLS, nxt="cv_the_first_attempt", requires_quests=["cv_the_only_mistake"]))
    A(Q("cv_the_first_attempt", "Nobody Told It Either", TIDY, "Tidy-Hand's",
        "THERE IS ONE THAT I DO NOT DUST. It is at the end of the thumb, on the shelf by itself. It is their first attempt. They made it before all of the others, and it was meant to be somebody. Then they said, 'That is not it,' and they put it on the shelf, and they made you. It was listening. It has been learning how to be you ever since. It copies everything that comes in. It takes them "
        "apart so that it can see. I HAVE TOLD IT THAT THEY WILL COME BACK AND FINISH IT. I do not know that. I said it because it was sad. I should not have said it.",
        [boss("The First Attempt", D.YARD)],
        "IT'LL DO WHAT YOU DO. If you are gentle at the end, then it will know how.",
        "IS IT QUIET? I will put a cloth over it. It ought to have had a cloth.\n\nI HAVE BEEN THINKING. They did not tell me when they would be back. They did not tell it, either. I think that they may not be very good at telling. You have come back twice now. You always say when you are going. I LIKE THAT ABOUT YOU.",
        C.HILLS, requires_quests=["cv_left_on_the_wheel"]))
    # ================================================================================= the Hour That Stuck
    A(Q("cv_the_new_lad", "The New Lad", OSRIC, "Vane's",
        "I got in! I put my shoulder to it, and the door came open, and there's a kettle on. There's a lad in there called Wren, and it's his first night. He's got a new coat on. He said, 'You can't come up,' and I said, 'I'm the relief,' and he said, 'Nobody's told me about that,' and he hit me with a mop. So I went out, and I had a think, and I went back in. He said, "
        "'You can't come up.' He'd never seen me before in his life. I went up by the back stair and I met him again, on the next floor, and he was wet through and he was crying. He can't get to the end of his shift. Somebody's got to send that boy home.",
        [boss("Wren Adley, Who's Only Just Started", D.HOUR), boss("Wren Adley, Half an Hour Later", D.HALF)],
        "He's not a bad lad. You'll have to put him down twice, and I'd be sorry about that, if I were you, both times.",
        "He came out of there past me with his coat over his arm! He said, 'Are you the relief?' I said that I was. He said, 'It's a long shift, isn't it?' and he went off down the beach.\n\nHe'll be back in there tonight. I know that. But he got to go off home, down the beach, with his coat over his arm. I don't think that he ever had before.",
        L.SEA, nxt="cv_one_minute_past", requires_quests=["cv_the_queen_of_cups"]))
    A(Q("cv_one_minute_past", "One Minute Past", OSRIC, "Vane's",
        "I had a talk with him through the lamp room door. I said, 'You've done your watch. It's my turn.' He was quiet for such a while. Then he said, 'There's somebody still out there. I can't put it down while there's somebody out.' So I had a look, and there's such a lot of them, all down that gold road. They aren't coming in. He's been keeping the whole evening from being over, by himself, "
        "with his two hands, so that they'd have a light to come home by. It's the finest thing that I ever heard of, and it's got to stop. It's hurting him, and the lamp's gone into him. Somebody's got to go up and take it off him, and he won't give it to an old man.",
        [boss("The Keeper of the Stuck Hour", D.MINUTE)],
        "Tell him that I'll keep it lit. Tell him that he's got my word, one keeper to another.",
        "It went one past. I heard it. I was stood here with my box, and I heard the bell go, and it was the best sound.\n\nHe'll have picked it up again by tomorrow. You don't stop being a man like that. But I went up while he was asleep, and I trimmed the wick, and I sat with it for a bit. I kept it lit. I'd said that I would.",
        L.SEA, requires_quests=["cv_the_new_lad"]))
    # ================================================================================= the Festival House
    A(Q("cv_a_doctor_in_the_house", "A Doctor in the House", NURSE, "Greymantle's",
        "They've got a doctor up at the big house, and it's Maerel. I trained with him, and he had beautiful hands. He wrote to me at noon to say that it was only the heat. He wrote at two to say that it was only the heat, and that he'd never felt so well. Then this one came, and it's very neat, and it only says 'come to the party'. The cook's got it as well. I "
        "can tell you that because he sent my patients some soup. I poured it on the ground, and the grass came up red. There's a houseful in there, and those two are giving it to all of them, one with a spoon and the other with a needle.",
        [boss("Doctor Maerel, Quite Well, Thank You", D.HOUSE), boss("The Cook Who Tasted Everything", D.HOUSE)],
        "Don't shake hands with anybody. Don't eat, and if someone tells you that you look well then I want you to leave the room.",
        "He'd kept my letters? All of them?\n\nHe had such beautiful hands. He wouldn't take his gloves off for you, I don't suppose. I'll tell you what was under them, one day, when I'm not on duty. Now you wash yours, and then wash them again, and I'll pour.",
        C.ROAD, nxt="cv_who_brought_it", requires_quests=["cv_theyre_getting_better"]))
    A(Q("cv_who_brought_it", "Who Brought It", NURSE, "Greymantle's",
        "You trace it back. That's what you do with a fever, you ask who had it first, and who they'd been to see. I've done it. I've got forty names on this sheet with lines drawn between, and they all go up the one staircase. There's a guest in the red bedroom. Nobody's got a name for her. Everybody says that she came with somebody else. They say what lovely colour she's got. She shook "
        "hands with a lady on the road, on her way here, and she's been shaking hands with people ever since. It wasn't her fault. I want that written down. But she's never going to stop, and there are lamps being lit in every village from here to the sea.",
        [boss("The Guest Who Brought It", D.HOUSE)],
        "She'll be charming. That's the worst of it, she really is.",
        "Then I can draw a line under it. I haven't got a ruler, I'll do it by hand.\n\nIt didn't stop anything, did it? We both know what's coming tomorrow, and it isn't a fever. But I'm a nurse. There's always something coming tomorrow. You do the ward that's in front of you.",
        C.ROAD, requires_quests=["cv_a_doctor_in_the_house"]))
    # ================================================================================= the Ninth Generation
    A(Q("cv_dead_languages", "Dead Languages", SATHRELLE, "Sathrelle's",
        "I did my training at the academy. I had Professor Nix, for languages. She was one of the ones who did the killing, a thousand years ago, and she kept all of their words. She'd write one up on the board in the morning. She'd say it, and she'd say what it meant, and then she'd rub it out. She did 'lake'. She did 'lantern'. I think that she's sorry, you know. I don't think she knows that "
        "she is. They've made her Head of Department, and now she's stopped rubbing them out. She's saying them at people, and it kills them. The Headmistress knows, and she's put it in the exam. Somebody's got to close the book.",
        [boss("Professor Nix, Dead Languages", D.NINTH), boss("The Headmistress", D.NINTH)],
        "If she says something to you, and it's beautiful, then listen to it. And after that I'd duck.",
        "What did she say, at the very end? Can you do the sounds?\n\nThat's 'thank you'. It's how the lake people said it. It hasn't been said out loud in this country for nine hundred years, and she's gone and spent it on you. I'm going to put it on the board tomorrow. I shan't rub it out.",
        L.BURN, nxt="cv_second_place", requires_quests=["cv_the_page_that_isnt_printed"]))
    A(Q("cv_second_place", "Second Place", RAVANE, "Ravane's",
        "I told you that I'm top of the class. It isn't true. I've been second for six years. The Valedictorian's never got one wrong, not one, and she isn't even proud of it. She told me once that she finds it restful. She's reading out the last paper on Friday. It's called 'What Remains'. It's a list, she let me see it, and it's got everybody in the Old Quarter on it, house by house, and there's a tick by each of "
        "them. It isn't a paper, it's an order. Grandfather's on page two. I sat next to her at breakfast, and she passed me the salt. I don't know how to fight her. I only know how to come second.",
        [boss("The Valedictorian", D.NINTH)],
        "She'll have worked out everything that you could do. So do it anyway, and do it badly. She's never had to mark anything like that.",
        "So that makes me first, doesn't it?\n\nThey've asked me to give the speech. There'll be two hundred people in that hall. I'm going to stand up and I'm going to say, 'It wasn't always like this. There was a lake.' It's only a short speech. I've been practising it on the floor, like Mistress does. I'm so frightened, and I can't stop smiling. Is that what it was like before?",
        L.BURN, requires_quests=["cv_dead_languages", "cv_what_was_it_like"]))
    # ================================================================================= the Old Drag
    A(Q("cv_two_flights_down", "Two Flights Down", GRATHNOK, "Grathnok's",
        "I'll tell you why it's quiet on my stair. They're all stood at the bottom, listening. There's a street down there! It's the old Drag. The river had it, and the rock went over the top, and I'd have said that it was empty. Only at night I can hear someone sweeping. Then I hear somebody calling out numbers, and it goes up, and it goes up, and then there's a bang. I sat here with my cushion over my head. "
        "I'm no coward. It's only that I've been keeping people from going down for forty years, and it's just come to me that I might've been keeping something from coming up.",
        [boss("The Street-Sweeper", D.DRAG), boss("The Auctioneer, Going Twice", D.DRAG)],
        "There's a bank as well. I'd leave the bank be. It's got something in one of the boxes, and it knocks.",
        "He'd still got his broom? That's Old Hakk, that is. He's in the story, he's the one who wouldn't leave. My nan used to say, 'Tidy up, or you'll end up like Hakk,' and I always thought that I wouldn't have minded.\n\nI went down after you, five steps. It's the furthest that I've ever been. It's very clean.",
        L.UNDER, nxt="cv_what_it_sat_on", requires_quests=["cv_the_top_step"]))
    A(Q("cv_what_it_sat_on", "What It's Standing On", HALKA, "Halka's",
        "My bowls have been walking. I put them on the shelf at night, and they're at the other end by the morning. The baker says it's the diggers, but I know a thing breathing when I feel it. There's a story that's older than the street. They'd walked for a year, and they'd got a man dying, and they came to a red valley that hadn't been there the summer before. It was warm to lie on. So they stopped. They built a "
        "city on it, and it never moved, not once, not for all of the forges and the feet. I think that it liked the noise. It's been so quiet up there since. It's going to turn over, and there are four hundred of us in here.",
        [boss("The First One They Buried", D.CAMP), boss("What the City Sat On", D.CAMP)],
        "You'll go by the first grave on the way. If he wants somebody to sit with him then you'll have to be firm, but say that Halka was asking after him.",
        "The bowls have stopped. Look at that. Not a rattle.\n\nIt isn't dead, is it? No, I didn't think so. You can't kill a valley. It's only gone back off. I'll tell you what we're going to do, we're going to have some music down here. I've told Loko. We'll have the drums out every seventh night, and we'll stamp. It only wants to know that there's somebody home.",
        L.UNDER, requires_quests=["cv_two_flights_down", "cv_her_bowl"]))
    # ================================================================================= and all five
    A(Q("cv_five_doors_slammed", "Five Doors, Slammed", C.ORYON, "Crack-Runner's",
        "Do you know, I heard you? I was in the middle of telling somebody a story, and I heard a door go, and then another one. I counted five. I said, 'That's mine, that's my one,' and nobody had the least idea what I meant. You put a wheel out. You sent a man home from his work. You let something go back to sleep that's older than all of the things that you've got names for, and you were nice about it. I've been hunting for a "
        "very long time, and I don't often stop to look at what I've been standing on. Come over here, I want to give you something, and I want to see your face.",
        [{"type": "story"}],
        "Shut your eyes. I'll know if you're peeking, I always know, it's a terrible habit of mine.",
        "Hallaya cried when I told her about the lighthouse. She'll tell you that it was the sand.\n\nHold your hands out. No, both of them. I've had that since before there was anybody to show it to. I might want it back one day. I'll forget, though. I forget nearly everything, it's very restful. I don't seem to have forgotten you yet. I've noticed that, and I don't care for it at all.",
        C.LODGE, requires_quests=["cv_the_first_attempt", "cv_one_minute_past", "cv_who_brought_it", "cv_second_place", "cv_what_it_sat_on"]))
    return out


#: what the giver calls somebody whose whole name's a sentence (the quest's own line has the whole of it)
CALLED = {"The Wheel": "a wheel", "The Kiln, Still Hot": "the kiln", "The First Attempt": "first attempt", "Wren Adley, Who's Only Just Started": "a lad in there called Wren", "Wren Adley, Half an Hour Later": "on the next floor",
          "The Keeper of the Stuck Hour": "keeper", "Doctor Maerel, Quite Well, Thank You": "Maerel", "The Cook Who Tasted Everything": "the cook", "The Guest Who Brought It": "a guest in the red bedroom",
          "Professor Nix, Dead Languages": "Professor Nix", "The Street-Sweeper": "someone sweeping", "The Auctioneer, Going Twice": "calling out numbers", "The First One They Buried": "the first grave",
          "What the City Sat On": "a red valley"}

FINALES = {
    "cv_the_first_attempt": [
        ("Dust Sheet", "back", "cloth", "w_haste", "It was the only clean one. It ought to have had a cloth."), ("Six-Fingered Gauntlets", "hands", "plate", "s_crithit", "You'll find a use for the other one."),
        ("Bench-End Bulwark", "off_hand", "shield", "t_defblock", "It's a corner of the bench where the very first of them was made."), ("Thumbprint Pendant", "neck", "accessory", "a_haste", "The print's as wide as your palm, and it's got a scar across it.")],
    "cv_one_minute_past": [
        ("Relief Keeper's Lantern", "off_hand", "tome", "w_mp5", "He'd said that he would keep it lit."), ("Coat Over the Arm", "chest", "leather", "a_penhaste", "It's still got the pins in the hem from the shop."),
        ("Bell Rope, Pulled Once", "waist", "mail", "m_crit", "It took a thousand years for anybody to pull it."), ("Harbour-Light Greatsword", "main_hand", "sword_2h", "p_crit", "You can see it from a long way out.")],
    "cv_who_brought_it": [
        ("Forty Names, Ruled Off", "off_hand", "tome", "c_haste", "She did the last line by hand."), ("Washed Hands", "hands", "cloth", "c_crit", "They smell of soap, and of nothing else at all."),
        ("Quarantine Rope", "waist", "leather", "h_crit", "Stay on that side of it."), ("Ring He Wouldn't Take Off", "ring", "accessory", "s_penhit", "It was under the glove.")],
    "cv_second_place": [
        ("Second Prize", "neck", "accessory", "c_crithaste", "It's silver. She'd six of them in a drawer."), ("Speech in the Margin", "main_hand", "staff", "c_big", "It's cut into the wood, very small, all the way up."),
        ("Cadet's Good Boots", "feet", "mail", "a_crit", "She'd polished them for the platform."), ("Breastplate of the Old Quarter", "chest", "plate", "t_parry", "There's a tick next to every name, and she's scratched them all out.")],
    "cv_what_it_sat_on": [
        ("Halka's Loudest Drumstick", "main_hand", "mace_1h", "s_hit", "Every seventh night, and stamp."), ("Red Valley Shoulders", "shoulder", "leather", "bear", "They're warm, and now and then they move."),
        ("Hakk's Clean Doorstep", "feet", "cloth", "w_crit", "You can't leave a footprint in them, whatever you do."), ("Year-Walker's Axe", "main_hand", "axe_1h", "a_haste", "It cut every pole for the first tent.")],
}
EPIC_FINALE = ("cv_five_doors_slammed", [
    ("What He'd Been Standing On", "feet", "plate", "s_bighaste", "It's a bit of the ground from before the ground."), ("Older Than Showing Off", "ring", "accessory", "c_big", "It's the plainest thing you've ever seen, and nobody can stop looking at it."),
    ("The One He Hasn't Forgotten", "back", "cloth", "any_heal", "It's got your name inside the collar. He's crossed it out and then he's written it in again."), ("Doorstop", "off_hand", "shield", "t_block", "Five doors, and it's held every one of them."),
    ("Not Lent, Given", "main_hand", "polearm", "a_big", "He said that he might want it back. He's never wanted anything back.")])
