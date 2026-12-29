"""The Felsworn's: Azkarath. Two brothers took a demon each, and one of them made a deal with his that nobody's ever tried before."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, kill, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "felsworn", "Felsworn", "Brothers Under the Skin"
NF, DS, AE, TS = "North Felwood", "Desolace South", "Ashenvale East", "The Scorch"
START = {"item_id": "clwq_burned_blindfold", "name": "Burned Blindfold", "icon": "cb_silk_spool",
         "description": "It's scorched right through at the eyes, from the inside. There's a name stitched into the hem, and it's been unpicked and stitched again, eleven times."}
PEOPLE = [
    who("ilvara", "Ilvara Duskbrand", AE, 160, 168, "night_elf", "female", "night_elf/night_elf_5", "If it starts to talk to you, don't answer. If you've already answered, then tell me what it wanted."),
    who("nhaz", "Nhazrul", DS, 134, 112, "night_elf", "male", "night_elf/night_elf_11", "You'll have to decide which one of us you're speaking to. He's asleep, so it's me."),
]
FORMS = [
    form("open_furnace", "Infernal", "Azkarath, the Open Furnace", "main_hand", "fist_weapon", "caster", ("gear_epic_fist_weapon_1", .3, 1.3, 1.1), {"agility": 34, "intellect": 30, "stamina": 18}, {"spell_power": 80, "crit_chance_spell": 16},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to open the Furnace: {round(220 * g)} Fire damage, and Fire damage over 4 turns equal to 70% of your spell power.",
                        dot("open_furnace", "The Open Furnace", 4, "fire", .7), damage_flat=round(220 * g), school="fire"),
         "He keeps the door shut most of the time. He says that it's for the neighbors."),
    form("second_heartbeat", "Slayer", "Azkarath, the Second Heartbeat", "main_hand", "fist_weapon", "melee_dps", ("gear_epic_fist_weapon_1", .0, 1.3, 1.0), {"agility": 58, "stamina": 28}, {"crit_chance_physical": 38, "attack_power": 30},
         lambda g: proc("crit", 22, 3, f"Your critical strikes have a chance to land on the Second Heartbeat: you attack again at once, and gain {round(32 * g)} Haste Rating for 3 turns.",
                        buff("second_heartbeat", "The Second Heartbeat", 3, haste=round(32 * g)), extra_attack=True),
         "There are two of you in there, and only the one of you gets tired."),
    form("crowned_brute", "Tyrant", "Azkarath, the Crowned Brute", "two_hand", "sword_2h", "tank", ("gear_epic_sword_2h_1", .32, 1.1, .95), {"agility": 84, "stamina": 86}, {"dodge_rating": 44, "defense_rating": 44},
         lambda g: proc("damage_taken", 14, 5, f"When you're hit, he has a chance to take it for you: you gain {round(950 * g)} armor and a ward that absorbs 7% of your maximum health for 3 turns, and the attacker deals 7% less damage.",
                        buff("crowned_hide", "Somebody Else's Hide", 3, armor=round(950 * g)), ward("crowned_ward", "He Takes It for You", 3, .07), curse("outstared", "Outstared", 3, damage_dealt_pct=-7)),
         "He was a king of something once. He doesn't like to be pushed."),
]
QUESTS = [
    step(ID, 1, "Eleven Times Over", AE, None, "ilvara",
         "You had one just like it. All of you did. It's what they tie on you on the night when they put the demon in, and you take it off again in the morning, if you're still you.\n\nThis one was burned off. The name's been unpicked and put back so many times that the cloth's worn through. It's Kaelen, and then it's Nhazrul, and then it's Kaelen again. There's a trainer by the Demon Wastes, in Ashenvale, who remembers all the names.",
         [talk("clwq_burned_blindfold", "Take the blindfold to Ilvara Duskbrand near the Demon Wastes, in Ashenvale East")], "The thing inside you takes one look at it, and goes quiet. It's never done that.",
         "That's Kaelen Ashvein's. There were two of them, Kaelen and Soreth, twins, and I tied the knots for the both of them.\n\nYou know how it's done. You put the demon in a cage behind your ribs, and you never let it out, and it hates you, and you use the hate. Soreth was a natural. But Kaelen came to me after a month, and he told me that he'd been talking to his. I said, never do that. And he said, \"But he was only frightened.\"\n\nI struck him out of the book. I told Soreth that his brother was lost. That was a hundred years ago."),
    step(ID, 2, "Something That Used to Be Kaelen", DS, "ilvara", "nhaz",
         "There've been stories lately, out of Desolace. There's somebody in the ruins by the Mannoroc Coven, with horns, who's been killing demons, and that's nothing new. But he buries them. And in the evening people hear two voices, and one of them's laughing.\n\nGo and look. If there's anything of him left, I'd like to know that I was wrong. I've got very used to being right.",
         [look(DS, "Search the ruins near Mannoroc Coven, in Desolace South", [
             (138, 122, 6, "There's a row of graves here with a stone on each. Somebody's carved them in demonic. You can read it, more or less. \"He was only told to.\" \"She missed her river.\" \"I didn't know him, but he had good boots.\"")]), kill("Coven Felhound", 6, DS)],
         "Keep a tight hold on yours. It'll want to say hello.",
         "He's asleep now. We take turns, and I've got the evenings.\n\nMy name's Nhazrul. I was a pit lord's footman, and I got shoved into a boy's ribs in the dark, and I bit everything that I could reach. And he said to me, \"It must be horrible in there. What's your name?\" Nobody had ever asked. I hadn't got anything ready.\n\nWe've been a hundred years at it now. I do the heavy lifting, and he does the talking. But I wouldn't have sent for you if it was only that. It's his brother. Soreth's losing to his."),
    step(ID, 3, "The Good Brother", NF, "nhaz", "ilvara",
         "Soreth did it all by the book. He never gave his an inch. He's kept it in there for a century with nothing to eat but its own temper, and it isn't a demon anymore, it's just the temper. I can hear it from here. I can hear it in my teeth.\n\nHe was up in Felwood last, near Jaedenar, doing what he does. Kaelen's too scared to go. He thinks that it's his fault. Would you go?",
         [look(NF, "Follow Soreth's trail past Jaedenar and the Felbrand Crater, in North Felwood", [
             (30, 110, 6, "He's been here. There's a whole warband of the Shadow Council, and it looks as if a landslide went through them. Then he's turned around, and he's gone through the trees, and the deer. There's a small hut. You don't look inside for long."),
             (50, 90, 6, "There's a blade broken off in a rock, up to the hilt. Next to it somebody's written in the ash with a finger, very shakily. \"Ilvara, it won't stop, tell my brother\"")])],
         "I'll make sure that there's something hot for when he wakes up, because he worries.",
         "He asked for his brother.\n\nI taught them that. A hundred years of them, every single one, I told them to make the cage smaller. I thought that I was making them strong.\n\nWhat's yours like? I've never asked anybody. Has it got a name?"),
    step(ID, 4, "The Footman's Blade", "Dire Maul: The Capital Gardens", "ilvara", "nhaz",
         "Kaelen had a weapon that he made himself. I took it off him when I struck him out. It's got two grips, one for him and one for the other, and I thought that it was the most dangerous thing I'd ever seen. It's called Azkarath.\n\nI gave it to the highborne, to lock up with the demon under Dire Maul. You'd have to go through Immol'thar for it. He's a bad-tempered thing, and they feed him in the evenings, when the whole court's out.",
         [boss_down("Immol'thar", "Dire Maul: The Capital Gardens", heroic=True), fetch("clwq_azkarath")],
         "Take it straight to them. And tell them that it's from me, and that I'm putting the name back in the book.",
         "That one's ours! Look, there's my side. It's got the big grip.\n\nShe's putting him back in? She said that? He's going to be unbearable.\n\nIt's gone cold, though. It wants the two of us and something to hold us together. It used to be easier when nobody was trying to eat the world."),
    step(ID, 5, "What Holds Two Things Together", "Gallery Zero", "nhaz", "nhaz",
         "I've been thinking about it. You can't use a chain, because that's what went wrong with Soreth. It's got to be something that lets go.\n\nThere's an overseer down in Gallery Zero, Sannoreth. She's got a clasp on her belt that they use for the things in the tanks, the ones who'd die if they were tied and fall apart if they weren't. It only holds on for as long as both sides want it to. I was in one of those tanks. I'd like you to be quite rough with her.",
         [boss_down("Overseer Sannoreth", "Gallery Zero"), fetch("clwq_willing_clasp")],
         "She'll have a clipboard. If it burns, I won't be sorry.",
         "There, it's shut. And now it's open, and now it's shut again. I could do this all day.\n\nHe's awake now, and he'd like a word.\n\nIt's Kaelen, hello. I'm sorry that I wasn't up. I know where my brother is. He's in the Scorch, and he's walking in a straight line, and there's a town at the end of it. I'm coming with you. We both are."),
    step(ID, 6, "Soreth", TS, "nhaz", "ilvara",
         "He'll still be in there. He was always so stubborn.\n\nHe's got a hide on him that's all rage. You won't get much through it. But if you all hit him hard enough then it'll split, and he'll be there underneath, and that's when it hurts him, and that's when he can hear you. It'll close up again. You've got to keep on opening it. When it's open it'll lash out at everybody, so don't stand there feeling sorry for him. Do that afterward.\n\nTake your friends. When he's down, I'll talk to the thing in his ribs. I'll ask it what its name is. I don't think that anybody ever has.",
         [fight("clw_soreth", "Reach Soreth Ashvein with your party on the Scorched Road, in the Scorch")],
         "If I don't come back out of it, Nhaz knows where everything is.",
         "They came in by the back way, all four of them. I say four, because I'm learning.\n\nIt took Kaelen the entire night. He just sat there with his hand on his brother's chest and talked. And about dawn this tiny little voice said, \"Izzy.\" It's called Izzy. It's about the size of a cat. Soreth laughed so much that he broke a rib.\n\nI've burned my book. I'm starting a new one, and it's got two columns.\n\nAzkarath's yours now. You've got a grip for you, and one for the other. It'll be a furnace, or it'll be a second pair of hands, or if you're polite to him then he'll come out and stand in front of you himself. So, go on and ask.".replace("if you're polite to him then he'll", "if you ask him kindly then he'll")),
]
DROPS = {
    "Immol'thar": ("clwq_azkarath", "Weapon With Two Grips", "One of them fits your hand. The other's much too big, and it's warm.", 1.0, "cb_fel_brand"),
    "Overseer Sannoreth": ("clwq_willing_clasp", "Willing Clasp", "It'll shut if you'd both like it to.", 1.0, "qi_shackle"),
}
CREATURES = {
    "Soreth, What's Left Outside": ("elemental_bruiser", 61, 2.4, "as_crater_lord", "boss", "fire", ["A Hundred Years of It", "Burning Through", "Does It by the Book"], "Straight Line Through a Town"),
}
TUNE = {"Soreth, What's Left Outside": (2.6, 2.0)}
FIGHTS = [
    dict(id="clw_soreth", zone=TS, at=(26, 142), radius=6, level=60, trial="shell", school="fire", where="the Scorched Road", tune={"health": 2.5, "damage": 5.0}, waves=[["Soreth, What's Left Outside"]],
         intro="It's twenty feet tall, and it's burning, and it's walking in a perfectly straight line. There's a scrap of blindfold still tied around one horn. Somebody behind you's shouting his name.",
         won="It folds up in the road, and it gets smaller, and it goes on getting smaller, until there's only a man lying there with smoke coming off him. His brother's already on his knees beside him.",
         trial_words={"title": "The hide", "shell_name": "A Century of Temper", "soft_name": "He Can Hear You", "cracks": "The hide splits, and there's a man's face in there, looking out! Now!".replace(" Now!", " Hit it now!"), "burst": "It lashes out at everything around it!",
                      "shut": "The rage closes over him again."}),
]
