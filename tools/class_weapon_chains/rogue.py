"""The Rogue's: Nyxathil. Three thieves stole a king's last hour, and two of them have spent forty years not talking about the third."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, kill, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "rogue", "Rogue", "The Stolen Hour"
CL, NT, WA, ST, EH = "The Crownlands", "Northern Tanaris", "West Azshara", "Southern Stranglethorn", "Eastern Hillsbrad"
START = {"item_id": "clwq_empty_sheath", "name": "Sheath With No Knife In It", "icon": "cb_hide_dark",
         "description": "It's old black leather, and it's empty, and you've cut yourself on it twice. There's a tailor's label inside with an address."}
PEOPLE = [
    who("quill", "Marlowe Quill", NT, 104, 52, "goblin", "male", "goblin/goblin_9", "I've been retired for forty years. Who told you that I wasn't?"),
    who("senna", "Senna Vasht", CL, 30, 200, "human", "female", "human/female/earth_w13", "Keep walking, love. Now stop, and look at the flowers. There, now we're only two people who like flowers."),
]
FORMS = [
    form("silent_kiss", "Assassination", "Nyxathil, the Silent Kiss", "main_hand", "dagger", "melee_dps", ("gear_epic_dagger_1", .33, 1.2, 1.0), {"agility": 62, "stamina": 24}, {"crit_chance_physical": 40, "hit_rating": 18},
         lambda g: proc("crit", 24, 3, f"Your critical strikes have a chance to leave a Silent Kiss: Nature damage over 4 turns equal to 85% of your attack power, and the target loses {round(700 * g)} armor.",
                        dot("silent_kiss", "The Silent Kiss", 4, "nature", .85, attack=True), curse("numb", "Going Numb", 4, armor=-round(700 * g))),
         "They always lean in to hear what you said."),
    form("widows_edge", "Combat", "Nyxathil, the Widow's Edge", "main_hand", "sword_1h", "melee_dps", ("gear_epic_sword_1h_2", .97, 1.2, 1.0), {"agility": 56, "stamina": 30}, {"attack_power": 60, "hit_rating": 20, "haste": 10},
         lambda g: proc("weapon_swing", 11, 4, f"Your weapon strikes have a chance to turn the blade over: you strike again at once, gain 15 Energy, and gain {round(30 * g)} Haste Rating for 3 turns.",
                        buff("widows_edge", "The Widow's Edge", 3, haste=round(30 * g)), extra_attack=True, grant_resource={"resource": "energy", "amount": 15}),
         "She was married three times, and she kept the ring from each of them on the hilt."),
    form("vanishing_hour", "Subtlety", "Nyxathil, the Vanishing Hour", "main_hand", "dagger", "melee_dps", ("gear_epic_dagger_1", .72, 1.1, 1.0), {"agility": 66, "stamina": 22}, {"crit_chance_physical": 34, "dodge_rating": 14, "hit_rating": 12},
         lambda g: proc("crit", 20, 5, f"Your critical strikes have a chance to steal a moment: {round(260 * g)} Shadow damage, the target loses 30 Haste Rating, and you gain {round(60 * g)} Dodge Rating, for 3 turns.",
                        curse("lost_moment", "Lost a Moment", 3, haste=-30), buff("stolen_moment", "Stolen Moment", 3, dodge_rating=round(60 * g)), damage_flat=round(260 * g), school="shadow", power="attack"),
         "It's a quarter past, wherever you're standing. It's been a quarter past for forty years."),
]
QUESTS = [
    step(ID, 1, "An Empty Sheath", NT, None, "quill",
         "There isn't a knife in it. You've turned it upside down and shaken it, and there's definitely nothing in it, and it's drawn blood both times that you put your hand near the top.\n\nThe tailor's label says QUILL OF GADGETZAN. Under that, in pencil, somebody's written, \"If found, no you didn't.\"",
         [talk("clwq_empty_sheath", "Take the empty sheath to Marlowe Quill near the ruins of Gadgetzan, in Northern Tanaris")], "You carry it at arm's length.",
         "I've never seen that before in my life. Close the door. There isn't a door? Then stand in front of me.\n\nThere were three of us. There was me, I did the locks. There was Senna, she did the walls. And there was Nyx. She did the rest of it. We took a job forty years ago, and it was the best job that anybody ever pulled, and it's the only one that I've never told a soul about.\n\nWe stole an hour. I mean it. We stole the last hour of a king's life, and there he is, still lying there, waiting to finish dying. It was in the knife."),
    step(ID, 2, "The Woman Who Did the Walls", CL, "quill", "senna",
         "King Aldric of the Crownlands, up in the sky. He should've gone at a quarter past three. We were paid to take the hour away, so that he'd never get to it, and nobody told us who was paying. Nyx carried the knife. She went out through the window ahead of us, and that's the last that anybody saw of her.\n\nSenna's still up there. She sells flowers under the wall of the Valcrest Bastide. We don't speak. She thinks that I left the window open for the guard, and I think that she did.",
         [look(CL, "Case the Valcrest Bastide in the Crownlands, in Caelora", [
             (38, 206, 6, "There's a window on the fourth floor, and it's been bricked up from the inside. The bricks are forty years old. Somebody's left a black glove on the ledge beneath it, where only a climber would ever find it."),
             (26, 212, 6, "You can hear a clock through the wall. It ticks once, and then it ticks back.")])],
         "Don't tell her that I sent you. She'll know that I did.",
         "Marlowe sent you, then. How's his back?\n\nNo, I never left it open. And if he didn't either, then we've been a pair of idiots for forty years, and it was somebody else.\n\nWho paid us? You'd want to ask who it suited. When a king's dying and he won't die, then nobody can be crowned. Somebody's been regent up there for a very, very long time."),
    step(ID, 3, "Paid in Blank Coin", WA, "senna", "senna",
         "We were paid in silver with no face on it. I kept one. I've looked at that coin every night, and last week I finally saw another just like it. It came off a dead smuggler, out of Azshara.\n\nThere's a drop on the coast there, near Ravencrest. If it's the same purse that's still paying, then there'll be a ledger, because there's always some poor clerk who can't help himself. Go and be nosy.",
         [look(WA, "Search the smugglers' drops at Ravencrest Monument and Talrendis Point, in West Azshara", [
             (101, 106, 6, "There's a loose stone in the monument, and behind it there's a purse of blank silver and a page. It's payment, every year on the same date, for forty years. \"For the upkeep of the lady in the wall.\""),
             (32, 152, 6, "Two more are camped here, waiting for a boat. You're close enough to pick both of their pockets before they've finished the sentence. \"The Regent wants the sheath back,\" one of them's saying. \"She says that the girl's started to laugh.\"")])],
         "Take your boots off for the last fifty yards.",
         "The lady in the wall.\n\nThey bricked her up. She never got farther than the window. She's been in there the whole time with that knife, in the one quarter past three, and I've been selling flowers underneath her.\n\nI'm going to need a minute, love. Then I'm going to need my old shoes."),
    step(ID, 4, "Tools of the Trade", "The Oubliette", "senna", "quill",
         "I can get us up that wall. Marlowe can get us through any lock that was ever made, except for one, and that's what'll be on her. It's a Thrane lock. There's only the one key, and it's on the belt of the Lord-Keeper of the Oubliette, down in the dark under Caelora. He never takes it off, and he only walks his rounds when every cell's full.\n\nBring it to Marlowe, would you? And tell him I never left the window open. Tell him that I know he didn't.",
         [boss_down("Lord-Keeper Aubrec Thrane", "The Oubliette", None, heroic=True), fetch("clwq_thrane_key")],
         "In and out. If you can hear yourself, then so can he.",
         "She said that? She said she knows that I didn't?\n\nNo, I'm all right, I've got sand in my eye. It's a desert. Give me the key.\n\nI used to be able to do a Thrane in the dark with a hairpin, you know. Well, I used to say so."),
    step(ID, 5, "The Shadow of Tethys", "The Sunless Call", "quill", "quill",
         "There's a catch, and there always is. When we take her out of that wall, time's going to notice. She'll be forty years older, all in one go. She won't live through it.\n\nUnless she's got something to spend. I know where there's time lying about that nobody's using. There's a thing down in the Sunless Call that they call the Shadow of Tethys, and it's swallowed whole cities, and every minute that they'd still got coming to them. Steal a handful. It won't miss it. Well, it'll miss it, so be quick.",
         [boss_down("Shadow of Tethys", "The Sunless Call"), fetch("clwq_unspent_minutes")],
         "I can't believe that I'm saying this, but take the front door.",
         "They're like sand, aren't they? They're like warm sand.\n\nThat's forty years, near enough, and a bit over for a drink. Senna's done the ropes. We go tonight."),
    step(ID, 6, "The Best Job Anybody Ever Pulled", CL, "quill", "senna",
         "Here's how it goes. The Regent's in that room. She's sat there every night for forty years, keeping an eye on her investment, and she's got the house guard on the stairs. You take her. While you're doing that, Senna and I do the wall.\n\nThe only thing that can sink us is a bell. There's a lookout. If he gets a moment to himself then he'll ring it, and there'll be more of them, and if he rings it five times then the whole Bastide's awake and we're finished. So whenever he puts his head around the door, you stop him, before you do anything else. All of you. I don't care how.\n\nIt's just like old times, and I'm terrified.",
         [fight("clw_the_heist", "Pull the job at the Valcrest Bastide with your party, in the Crownlands")],
         "You go first. No, I mean it, you go first.",
         "We've had a very long night, and none of us has stopped talking.\n\nShe came out of that wall laughing. She'd only been in there for a quarter of an hour, as far as she knew. She looked at me, and she looked at Marlowe, and she said, \"What on earth have you two done to your faces?\"\n\nThe old king's gone. It was very peaceful. He got to the end of his sentence.\n\nNyx says that you can keep the knife. It's got a kiss in it, and an edge, and there's an hour that isn't anybody's now. She's got no use for it. She's found out about chocolate."),
]
DROPS = {
    "Lord-Keeper Aubrec Thrane": ("clwq_thrane_key", "The Thrane Key", "It's as long as your hand, and it doesn't make a sound when you drop it.", 1.0, "qi_key_iron"),
    "Shadow of Tethys": ("clwq_unspent_minutes", "Handful of Unspent Minutes", "It runs through your fingers, and there's always the same amount.", 1.0, "cb_vial_dust"),
}
CREATURES = {
    "Regent Ismere Valcrest": ("humanoid_rogue", 61, 2.4, "cs_boss_hadria_vence", "boss", "physical", ["Poisoned Ring", "A Word With the Guard", "Forty Years of Practice"], "Long Live the King"),
    "Bastide Lookout": ("humanoid_rogue", 60, .9, "bandit_human_3", "warrior", "physical", ["Boot Off the Stair", "Thrown Lantern", "Ducks Behind the Door"], None),
    "Bastide House Guard": ("humanoid_warrior", 60, 1.0, "sb_yard_enforcer", "warrior", "physical", ["Valcrest Halberd", "Shove Against the Wall", "Closes the Visor"], None),
}
TUNE = {"Regent Ismere Valcrest": (3.0, 2.0)}
FIGHTS = [
    dict(id="clw_the_heist", zone=CL, at=(34, 204), radius=6, level=60, trial="alarm", where="the Valcrest Bastide", tune={"health": 2.5, "damage": 5.0}, waves=[["Regent Ismere Valcrest"]], lookout="Bastide Lookout", guard="Bastide House Guard",
         intro="There's a very old woman in a very tall chair, with her back to a brick wall. The brick wall's giggling. \"I did wonder which of you would come back,\" says the Regent, and she puts down her knitting.",
         won="Behind you there's a crash, and a great deal of dust, and three people are all shouting at once. One of them's young. On the bed in the corner an old king lets out a long breath, and the clock strikes the quarter.",
         trial_words={"title": "The bell", "marks": ["Asleep", "Stirring", "Lamps lit", "Boots on", "Awake"], "lookout": "Somebody puts his head around the door, and his mouth falls open. Stop him, quickly!", "rung": "The lookout gets to the rope, and the bell goes! There's another guard on the stairs!",
                      "lost": "The bell goes for the fifth time, and the whole Bastide's awake. Senna's already pushing everybody back out of the window."}),
]
