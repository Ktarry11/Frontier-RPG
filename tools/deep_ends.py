"""Deep ends: eight dungeons gone back into, and what the people at the door have to say about it. The fourteenth batch of the quests that only open with a prestige. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. You put an end to something, and it was sad, and it was over, and here it is again. Each of these people had said goodbye to whatever's in there. None of them's pleased to be doing it twice, and most of them do it better.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "de_", "climb_deep_ends", "DEEP ENDS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def bosses(zone, *names):
    return [{"type": "kill_boss", "target": n, "count": 1, "zone": zone} for n in names]


LETTERS, NPCS, ITEMS = [], [], {}

QUESTS = [
    q("understudies", "The Matinee", "qk_king", "quiet_kingdom", 15, 2,
      "I'd got as far as the baker. I'm going down the whole line, you know, I say good morning and I ask them who they are. I'd just got to the baker, and I heard the bells, and I thought, that's odd, that sounds like mine.\n\n"
      "They've put it on again. It's the same funeral. It was very popular, they tell me. The poor man's back in my chair, and he didn't want to be, because he told me so himself, he'd got a job painting fences. There's a herald announcing nobody, and the committee's sold *tickets*. I can't have it. I've got four hundred people still to meet, and I can't be hearing my own bells all day.",
      bosses("kings_second_funeral", "The Herald of Nobody in Particular", "The Stand-In"),
      "Go easy on the actor. Tell him that it closed, and that he was very good.",
      "He's come out with his coat on. He walked right down the line until he got to me, and I said good morning, and I asked him who he was.\n\nHe had to think about it! He's going to come back tomorrow and tell me.", None, POOL="matinee"),
    q("return_to_sender", "It Went to Work Without Him", "un_doorman", "long_address", 28, 3,
      "You told me that there was nobody in that uniform. I've thought about it every day since. I watch every old man who goes past with no hat on, and I say good evening, in case.\n\n"
      "Well, the lamp's on up there again. It's sat back down at the desk. The coat did forty years with him in it, and I suppose that it doesn't know how to do anything else. It's stamping things. It's stamping things that haven't been *sent* yet, and there's a letter in the Chain that says that I'll be sorry if I don't pass it on to seven people. I don't know seven people. Would you go up? I'd like that coat brought down here, where I can look after it.",
      bosses("dead_letter_office", "The Chain Letter", "The Postmaster General"),
      "Mind the hat. I'd like to have the hat, if it's all the same.",
      "I've put it on the hook behind my door, with a bit of cedar in the pocket. It kept twitching for the first hour. I read it the post, and it settled down.\n\nThere was an old fellow stopped outside tonight. He'd no hat on. He looked in at the coat for a good long time, and he said, 'You've got that hanging nicely,' and he went off up the road, whistling.", None, POOL="coat"),
    q("lie_down", "Teaching It to Lie Down", "lsh_noon", "long_shadow", 31, 2,
      "I told it about the calf. It sat down, and it was very good about it, and we've had some nice evenings, the two of us. I bring my sewing.\n\n"
      "It's getting up again. I don't think that it means any harm. I think that it's like my husband was, at the end. He'd *know*, and then he'd wake up in the night and he wouldn't know, and he'd be looking for his boots, because he'd left somebody out in the snow. I'd have to tell him all over again. They say that the first time's the worst. I'd say that it's the tenth, because you're the only one who's tired. I can't do it by myself tonight. That stone's come out of the boot again too, and it's rolling about in there.",
      bosses("drovers_rest", "The Stone From His Boot", "The Long Shadow, Getting Up"),
      "Once it's sat down, hold still for a bit. It likes to know that somebody's there.",
      "It's lying down. I told it about the calf, and it put its hand over its face, just as it did before, and I said, I know, I know.\n\nI've moved my chair in there. It isn't so dark, once you've got your eye in. If it's going to keep on getting up, then it ought to be able to see me from where it's lying.", None, POOL="calf"),
    q("eighty_percent", "Eighty Percent Chance of Finch", "slk_porter", "thunderhead", 46, 3,
      "He'd had such a nice time being wrong. He came down here every night for a month and told me what it was going to do tomorrow, and it never did, and we laughed until we had to hold on to the table.\n\n"
      "Then she sent for him. Director Fayre, who only does Fine. She said that the public had complained. They want to know where they are, she said, and he's soft, he can't bear to let people down. So he's gone back up to that Chart Room and he's picked up the pointer, and it's been bright and dry with a light breeze for *nineteen days*. The barley's dying. He's up there knowing it, and he can't put the thing down.",
      bosses("weather_house", "Director Fayre, Who Only Does Fine", "The Forecaster, Who's Never Wrong"),
      "Leave the window open behind you. That's what did it, the last time.",
      "Do you hear that? That's on the *roof*, that is. That's coming down in rods.\n\nHe's given me the pointer to keep. I've got it holding up my beans. He said that there'd be a fine spell by Thursday, and then he licked his finger and he put it up in the air, and he said, 'Or there won't.'", None, POOL="rods"),
    q("one_more_count", "Thirty Thousand and One", "lsk_count", "low_sky", 49, 5,
      "I wrote it in the book, what you said that you'd have told him. It's on the last line, where the number goes. I look at it when I can't get off to sleep.\n\n"
      "He's started again. I knew before anybody told me. I was lying there with the window open, and I found that I was counting along. He's back at the glass, and he's gone right back to one, because somebody left the lid off a jar, and it's put his figures out. I resigned from that place. I've got a letter that says so. But I keep on thinking of him up there, and nobody to hold the lamp. I'll come as far as the door with you. I don't think I can do the stairs.",
      bosses("cabinet_of_stars", "The Jar That Was Left Open", "The Astronomer Royal, Still Counting"),
      "If he gets to a round number, he'll look pleased. Wait until after that.",
      "I did do the stairs, in the end. You were ahead of me, so you'll not have seen.\n\nI held the lamp for him. He didn't know me, but he said, 'Thank you, Slate,' like you'd say it to a chair that's always been there. Then he let me do one. I pointed at it, and I said, 'That one,' and he wrote it down.", None, POOL="lamp"),
    q("read_the_names", "The Names That Weren't on the List", "au_tf_council_clerk", "aurelion", 56, 5,
      "The Councillor stood up and she read them out. It took her four hours, and I took down every word. I'd thought that there'd be shouting. There wasn't a sound. When she sat down, an old man at the back got to his feet, and he said one more name, and he asked her why it hadn't been on the list.\n\n"
      "She didn't have it. She's got nine hundred years of records, and she had to tell him that. Since then there've been forty more. They come to my desk in the evening, and they give me a name, and they go away. The Oubliette's turnkeys have shut themselves back in down there, and the Head Turnkey keeps a book of his own. He writes down everybody that he's ever locked a door on. We want that book. She'll read it out if it takes her a week.",
      bosses("oubliette", "Head Turnkey Jory Crask", "Proctor Aldine Sere"),
      "Don't read it yourself, on the way back up. You'd want to stop and sit down.",
      "They're all here. He'd got lovely handwriting. He wrote down what each one of them was wearing.\n\nI've sent for the old man. His wife's on the ninth page. She'd a green scarf, it says. He told me that he'd forgotten the scarf. The Councillor's going to begin with her.", None, POOL="scarf"),
    q("the_glow_again", "Page Fourteen", "rq_ellen_thwaite", "aridens_watch", 59, 3,
      "Page fourteen's still in the drawer. That's the page for if you don't come back. He wrote it for the first trip, and I wouldn't let him throw it out, because it's got such a nice thing in it about me.\n\n"
      "He needs one more jar. He's gone over all of the readings, and there's a number that doesn't sit right, and he won't sleep until it does. It's a long way down, and something's got in there and it's drinking the light out of the samples, so whatever he puts down turns out to be nothing by the morning. He was going to go himself. He'd got as far as his hat. I've hidden the hat. Would you do it, and not tell him that I asked?",
      bosses("exclusion_zone", "Archivist Nine") + bosses("exclusion_zone:_the_reactor_hall", "The Glow-Eater"),
      "There's a sandwich in with the jars. It's for you, it's not a sample.",
      "It sits right. He's written it in, and he's ruled a line under it, and he's asleep with his face on the bench.\n\nI took page fourteen out of the drawer and I read it over again. I think that I'll tell him I kept it. I'd like him to say it with his mouth.", None, POOL="jar14"),
    q("good_evening", "Somebody Said Good Evening", "chd_elder", "cenarion_hold", 60, 10,
      "I sat here on this wall and I listened to nothing, and I told you that I'd thought I'd be pleased. That was a good while ago. I've got used to it since. I've even got to like it.\n\n"
      "Last night somebody wished me a good evening. It was in my own voice. It sounded a bit older than I remembered, and it was tired, and it had got the tune of it just right. I'd said it back before I could stop myself. So the Throat's filling up again, and I'm sending you down there again, and I'm the one who's been feeding it. There's a clerk down there who writes down all the words that come in. I'd like to know how many of them were mine.",
      bosses("hives_throat", "Clerk Ossik", "The Low Note"),
      "Don't talk to one another down there. Nod, if you've got to.",
      "He'd kept them all on the one shelf. There are three hundred and six, and every single one of them is 'good evening'.\n\nI've thought about what to do. I'm going to go in and have my supper with the others. There's a girl in the kitchen who always says it to me, and I've only ever grunted.", None, POOL="wallseat"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


POOLS = {
    "matinee": (19, [("Ticket to a Funeral", "neck", "of the Sorcerer", None, I), ("Fence-Painter's Gloves", "hands", "of the Tiger", _a("leather"), A), ("Herald's Dented Bell", "off_hand", "of the Champion", _w("shield"), S)]),
    "coat": (32, [("Hat With Nobody Under It", "head", "of the Prophet", _a("cloth"), H), ("Stamp That Came Down Hard", "main_hand", "of the Champion", _w("mace_1h"), S), ("Seventh Copy", "off_hand", "of the Sorcerer", None, I)]),
    "calf": (35, [("Ayasha's Second-Best Needle", "main_hand", "of the Tiger", _w("dagger"), A), ("Chair Moved In Closer", "off_hand", "of the Prophet", None, H), ("One Stitch, Holding", "waist", "of the Champion", _a("mail"), S)]),
    "rods": (50, [("Bean Pole With Gradations", "two_hand", "of the Sorcerer", _w("staff"), I), ("Oilskin for Thursday", "back", "of the Tiger", _a("cloth"), A), ("Or There Won't", "ring", "of the Prophet", None, H)]),
    "lamp": (53, [("Slate's Letter of Resignation", "off_hand", "of the Sorcerer", None, I), ("Boots That Did the Stairs", "feet", "of the Prophet", _a("cloth"), H), ("Jar Lid, Screwed Down", "neck", "of the Champion", None, S)]),
    "scarf": (60, [("Green Scarf, Ninth Page", "neck", "of the Prophet", None, H), ("Crask's Ring of Keys", "waist", "of the Tiger", _a("leather"), A), ("Four Hours Standing", "feet", "of the Champion", _a("plate"), S)]),
    "jar14": (62, [("Hidden Hat", "head", "of the Sorcerer", _a("cloth"), I), ("Ruled Line", "main_hand", "of the Champion", _w("sword_1h"), S), ("Not-a-Sample Pouch", "waist", "of the Tiger", _a("leather"), A)]),
    "wallseat": (65, [("Three Hundred and Seventh", "ring", "of the Prophet", None, H), ("Nod If You've Got To", "head", "of the Champion", _a("plate"), S), ("Ossik's Shelf Label", "neck", "of the Tiger", None, A)]),
}
