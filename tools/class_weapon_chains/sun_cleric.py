"""The Sun Cleric's: Solmirath. A village at the bottom of a valley that hasn't had a sunrise of its own for sixty years, and the bell-ringer who says it's coming."""
from tools.class_weapon_chains import boss_down, buff, curse, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "sun_cleric", "Sun Cleric", "The Morning That Got Lost"
ES, SI, HE, SCR, SM = "The Sunward Crown", "The White Expanse", "Hinterlands East", "Silverpine North", "Southern Stranglethorn"
START = {"item_id": "clwq_sundial_hand", "name": "Hand Off a Sundial", "icon": "cb_brass_fitting",
         "description": "It's got a shadow. You're holding it in the dark, and it's got a shadow, and it's pointing at a quarter to six."}
PEOPLE = [
    who("bellamy", "Bellamy Ott", SCR, 98, 46, "human", "male", "human/male/earth_m18", "Good morning to you! It isn't, but you've got to start as you mean to go on."),
    who("aurenne", "Dawnkeeper Aurenne", ES, 112, 32, "aetherian", "female", "aetherian/aetherian_w6", "We count them in, up here. I've got every sunrise that there ever was, except for one."),
]
FORMS = [
    form("warm_hands", "Blessings", "Solmirath, Warm Hands", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_2", .1, 1.2, 1.15), {"intellect": 42, "spirit": 26, "stamina": 16}, {"healing_power": 140},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to share the sun out: up to 3 other allies are healed for 32% as much, and the first is healed over 4 turns for 75% of your healing power.",
                        hot("warm_hands", "Warm Hands", 4, .75), splash_heal={"pct": .32, "max_targets": 3}),
         "Hold it in both of yours for a minute. There, that's better, isn't it?"),
    form("noonday", "Piety", "Solmirath, the Noonday Word", "main_hand", "mace_1h", "caster", ("gear_epic_mace_1h_2", .06, 1.5, 1.1), {"strength": 26, "intellect": 38, "stamina": 20}, {"spell_power": 90, "crit_chance_spell": 22},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to call noon: {round(310 * g)} Holy damage, and the target deals 6% less damage for 3 turns because it's squinting.",
                        curse("squinting", "Squinting", 3, damage_dealt_pct=-6), damage_flat=round(310 * g), school="holy"),
         "There aren't any shadows at noon. It's a hard time of day to tell lies in."),
    form("daybreak", "Seraphim", "Solmirath, Daybreak", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_2", .08, 1.0, 1.0), {"strength": 26, "intellect": 16, "stamina": 60}, {"defense_rating": 40, "block_value": 48},
         lambda g: proc("damage_taken", 14, 5, f"When you're hit, the day has a chance to break: a ward absorbs 9% of your maximum health for 3 turns, and you gain {round(700 * g)} armor.",
                        ward("daybreak", "Daybreak", 3, .09), buff("first_light", "Stood Up in the Light", 3, armor=round(700 * g))),
         "The night's always biggest just before it. That's worth knowing."),
    form("sunlance", "Valkyrie", "Solmirath, the Sunlance", "main_hand", "mace_1h", "melee_dps", ("gear_epic_mace_1h_2", .04, 1.4, 1.1), {"strength": 74, "stamina": 28}, {"crit_chance_physical": 38, "hit_rating": 20},
         lambda g: proc("crit", 22, 4, f"Your critical strikes have a chance to throw the sun: {round(330 * g)} Holy damage, and you gain {round(58 * g)} Strength for 3 turns.",
                        buff("sunlance", "Sun at Your Back", 3, strength=round(58 * g)), damage_flat=round(330 * g), school="holy"),
         "Always come at them out of the east, first thing. It's not cheating if it's the sun's idea."),
]
QUESTS = [
    step(ID, 1, "A Quarter to Six", SCR, None, "bellamy",
         "It's the hand off a sundial, and it's sunmetal, and it's telling the time in a dark room. It's been stopped at a quarter to six. You've checked it at noon, and it doesn't care about noon.\n\nThere's a maker's mark, \"For the parish of Little Ammer.\" It's in Silverpine. There's a man there who's written to every sun temple in the world, once a month, for as long as anybody can remember. He's always asked the same thing. \"Have you got our morning?\"",
         [talk("clwq_sundial_hand", "Take the sundial's hand to Bellamy Ott by the Dead Field, in Silverpine North")], "It's a little warm on one side.",
         "Oh, that's ours! Wherever did you get it?\n\nI'm the bell-ringer. It goes night, and then it's getting on for morning, and it's all gray, and the birds start, and I ring the bell. And then it doesn't come up. It goes back to being night. It's done it every day for sixty years. The rest of the woods get theirs, more or less. It's only us, down in the dip.\n\nI was nine. I'd rung it a bit early that day, because I wanted my breakfast. I've often wondered if it was that."),
    step(ID, 2, "The One That Never Arrived", ES, "bellamy", "aurenne",
         "I had an answer once. It was from a lady in the sky, a Dawnkeeper. She said that she'd look into it. That was before my hair went.\n\nWould you go and ask her? I don't like to be a nuisance. And you might look in at Sunfold, up in the White Expanse, on your way by. They say that's where they're sent out from. Somebody might have seen it go.",
         [look(SI, "Ask after a lost sunrise at Sunfold Isle, in the White Expanse", [
             (20, 20, 6, "There's a shelf here with a groove for every village there is, and a label on each. They're all worn bright, except the one for Little Ammer. There's dust in it. There's a claw mark, too, right across the label."),
             (26, 26, 6, "Somebody's kept a daybook. \"Little Ammer went off at the usual time, and it was a beauty, pink all down the one side. There was something waiting for it at the bend. It opened its mouth.\"")])],
         "Tell her that I'm still ringing. I've not missed one.",
         "Bellamy's still alive? He was a child. I've got his first letter in my desk. There's jam on it.\n\nI did look into it. I've been looking into it for sixty years. A morning can be late, and it can be cloudy, but it can't just not arrive. If it set out, then it's somewhere.\n\nSomething ate it. There's a thing that lives in the bend between night and day. The old name's Umbrith. It doesn't hate the light. It's cold, that's all, and it had never had one before. And it's been lying down on top of Little Ammer ever since, with a sunrise in its stomach, and it's not going to risk moving."),
    step(ID, 3, "What It Was Afraid Of", HE, "aurenne", "bellamy",
         "It's been met before. There was a sun cleric, long ago, called Solmirath. She found it lying on a town in the Hinterlands, and she got it to move. The trolls there still tell it. Go up to the Altar of Zul and read what they've got on the walls.\n\nI'd like to know how she did it. I'd like to know what became of her as well.",
         [look(HE, "Read the walls at the Altar of Zul, in Hinterlands East", [
             (38, 120, 6, "There's a woman with a mace, and there's a big dark thing lying on top of a lot of little houses. She isn't hitting it. She's sitting beside it with her hand on its side, and she's talking. The next picture's the same, and the next. There are nine of them."),
             (44, 126, 6, "In the last one the big dark thing's gone, and there's a sun, and the people are dancing. She isn't dancing. She's a very old woman now. The trolls have written it underneath. \"She sat up all night, so that it wouldn't have to be alone in the dark.\"")])],
         "I've never told Bellamy that part. It's rather a long night.",
         "So she kept it company. Well, I can do that! I'm good at that, I've had the practice.\n\nBut it'll be hungry, won't it? And there are things come along with it. We hear them out there. They come right up to the doors at about four o'clock, and they've started trying the handles.\n\nWe'd better have something in our hands, hadn't we? As well as good manners."),
    step(ID, 4, "Her Mace", "Hearthglen", "bellamy", "aurenne",
         "I know where that got to, hers! It was in the church, when I was small. It hung by the pulpit. Some gentlemen in red came for it, and they said it was wasted on us.\n\nThey'll have it at Hearthglen. I had a letter back from a Grand Crusader Hale. It wasn't very kind. He said he'd use it to bring a new dawn to the whole world, whether it liked it or not. When he's got them all marching, he carries it out at the front. I don't think he's ever sat with anybody.",
         [boss_down("Grand Crusader Victor Hale", "Hearthglen", heroic=True), fetch("clwq_solmiraths_mace")],
         "I'd be obliged if you didn't mention my name.",
         "There's a dent in the handle, on the side. That's from her thumb. She held it for nine nights.\n\nIt's gone out. He's been waving it at people, and it's a thing for sitting still with. I can polish it, but I can't light it. I've only got other people's mornings."),
    step(ID, 5, "A Light That's Been in the Dark", "The Fallen Bluff", "aurenne", "bellamy",
         "It wants a light that knows what the dark's like. If you use a bright new one, the poor thing will only be frightened.\n\nThere's a huntress up on the Fallen Bluff, called Nahari. They killed her, and she got up again, and they killed her, and she got up again. Every time she's come back there's been a spark, and it's been a bit stronger. When you've let her rest for good, she won't need the last of them. I think she'd like it to go to a village.",
         [boss_down("Nahari, the Huntress Who Rises", "The Fallen Bluff"), fetch("clwq_rising_spark")],
         "Say good morning to her, from me. She's earned one.",
         "Oh, it's warm! Look at that, I've got a shadow. I've not seen him for ages. He's put on weight.\n\nIt went straight in, didn't it? It's as if it knew. Solmirath, that's it, that's what it used to say on the plate.\n\nThere are eleven of us left in Little Ammer. I've told them to bolt the doors, and to put the kettles on. I'm going to sit down out there in the middle of the field, and I'm going to talk to it. I've got sixty years of things to tell it. I only need somebody to see that I'm not interrupted."),
    step(ID, 6, "Till Morning", SCR, "bellamy", "bellamy",
         "I'll be right here on this stool. They'll come for me, I expect, those things. They don't like it when it's not lonely, because then it doesn't need them.\n\nIt'll go on for a good few hours. There'll be more of them, and then more. Mend me if I need mending, I'm only a bell-ringer. And toward the end there'll be the one that looks after them all, and that's the one that tells it to stay put. He breathes on you, and you stop wanting to get up. Don't let him finish.\n\nWell, hello there, Umbrith. My name's Bellamy. When I was nine I had a dog.",
         [fight("clw_little_ammer", "Keep Bellamy Ott company with your party until morning on the Dead Field, in Silverpine North")],
         "He was a terrible dog. He ate a whole cheese once.",
         "Did you see it? Did you see it? It was pink, all down the one side!\n\nIt just let go. I'd got to the bit about my wife, and it gave this great big sigh, and it said, \"Is it always like that?\" I said, \"What, morning? It's every single day.\" It said, \"I only ever had the one.\" And I said, \"Well, you should've said. You don't have to keep it. There's another one tomorrow.\"\n\nIt had never thought of that. It'd been hanging on to that one for sixty years, in case.\n\nI rang the bell. My word, didn't I ring it. And eleven old people came out in their nightshirts and stood in the road with their eyes shut and their faces up.\n\nIt's still here. It lies in the ditch, on the shady side. It comes out every day at a quarter to six to watch. You keep that mace, and you keep it warm. It's good for hands, and it's good for the truth, and it'll stand between, and it throws beautifully. Good morning to you!"),
]
DROPS = {
    "Grand Crusader Victor Hale": ("clwq_solmiraths_mace", "Solmirath, Gone Cold", "It's been painted red. The paint won't stay on.", 1.0, "cb_plank"),
    "Nahari, the Huntress Who Rises": ("clwq_rising_spark", "The Last Time She Got Up", "It's a very stubborn little light.", 1.0, "cb_ember_tin"),
}
CREATURES = {
    "The Small Hours": ("demon_caster", 61, 1.9, "ar_boss_night", "boss", "shadow", ["Four in the Morning", "Everything You Ever Said", "Cold Side of the Bed"], "No Point Getting Up"),
    "Tries the Door Handle": ("humanoid_rogue", 60, 1.0, "cs_hollow_shade", "warrior", "shadow", ["Scratches at the Latch", "Knows Which House", "Cold Under the Door"], None),
    "Stands at the Window": ("humanoid_caster", 60, 1.0, "cs_mirror_shade", "caster", "shadow", ["Breathes on the Glass", "Wears Your Face a Moment", "Taps Three Times"], None),
}
TUNE = {"The Small Hours": (2.0, 2.0)}
FIGHTS = [
    dict(id="clw_little_ammer", zone=SCR, at=(104, 54), radius=5, level=60, trial="vigil", where="the Dead Field", tune={"health": 2.5, "damage": 3.0},
         guest={"name": "Bellamy Ott", "class": "Paladin", "health": 1.0, "starts": .8}, waves=[["Tries the Door Handle", "Stands at the Window"]],
         comes=[["Tries the Door Handle", "Stands at the Window"], ["Tries the Door Handle", "Stands at the Window", "Tries the Door Handle"]], boss="The Small Hours",
         intro="Bellamy Ott puts his stool down in the middle of the field, and he pats the dark as if it was a cow, and he asks it where he'd got to. All around the edge of the field, something's taken hold of the gate.",
         won="It lifts at last. It goes up like a blanket off a bed, and there's a line of pink along the bottom of it, and all the birds in Silverpine go off at once. Bellamy's still talking. He hasn't noticed yet.",
         trial_words={"title": "Till a quarter to six", "asleep": "Telling It About the Dog", "lost": "Bellamy Ott stops in the middle of a sentence, and he doesn't start again.",
                      "hours": ["It's two o'clock. He's on to his schooldays, and there are more of them at the gate.", "It's three o'clock. There's a gray light, and it goes out again, as if somebody'd shut a door on it.", "It's four in the morning, and all of them stand back. Something's come that looks just like the ceiling does when you can't sleep."],
                      "boss_says": "\"What's the use of going on about it?\" say the Small Hours. \"It isn't going to be morning.\"",
                      "breath": "A Long Tired Sigh", "drawn": "It sighs, and Bellamy forgets what he was going to say.", "stopped": "It can't get its breath! \"As I was saying,\" says Bellamy Ott."}),
]
