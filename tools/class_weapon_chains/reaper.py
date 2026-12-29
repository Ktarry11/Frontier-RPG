"""The Reaper's: Vael'thur. The scythe that was lent out once, to somebody who couldn't bear to use it, and then to somebody who could."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "reaper", "Reaper", "The Woman Who Wouldn't Die"
WPS, SPN, DWW, DKN, EPW = "Western Plaguelands South", "Silverpine North", "Deadwind West", "Deathknell", "Eastern Plaguelands West"
START = {"item_id": "clwq_black_whetstone", "name": "Black Whetstone", "icon": "cb_gray_stone",
         "description": "There's a groove worn right down the middle. Something's been sharpened on it a very great many times, and then not for years."}
PEOPLE = [
    who("maudlin", "Sexton Perpetua Gill", WPS, 92, 122, "human", "female", "human/female/earth_w13", "Tell me who you've come to see, and I'll show you the row."),
    who("late_husband", "Edwin Farrow", DKN, 44, 58, "undead", "male", "forsaken/forsaken_m9", "I'm waiting for my wife. She's a bit late."),
]
FORMS = [
    form("closed_door", "Domination", "Vael'thur, the Closed Door", "two_hand", "mace_2h", "tank", ("gear_epic_mace_2h_3", .75, .7, .9), {"agility": 104, "stamina": 150}, {"defense_rating": 84, "dodge_rating": 74},
         lambda g: proc("damage_taken", 15, 5, f"When you're hit, the Door has a chance to close: a ward absorbs 10% of your maximum health for 3 turns, and whatever hit you deals 8% less damage.",
                        ward("closed_door", "The Closed Door", 3, .10), curse("not_today", "Not Today", 3, damage_dealt_pct=-8)),
         "It's shut in a good many faces. It hasn't ever been slammed."),
    form("harvest_moon", "Harvest", "Vael'thur, the Harvest Moon", "main_hand", "mace_1h", "melee_dps", ("gear_epic_mace_1h_3", .1, .8, 1.0), {"agility": 74, "stamina": 28}, {"crit_chance_physical": 38, "hit_rating": 20},
         lambda g: proc("weapon_swing", 13, 4, "Your weapon strikes have a chance to bring in the harvest: up to 3 other enemies take 55% as much damage, and 25% of the blow comes back to you as health.",
                        splash_damage={"pct": .55, "school": "shadow", "max_targets": 3}, leech_pct=.25),
         "Everything's ripe sooner or later. It's in no hurry at all."),
    form("last_breath", "Soul", "Vael'thur, the Quiet Hour", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_3", .5, .8, 1.1), {"agility": 152, "stamina": 66}, {"crit_chance_physical": 72, "attack_power": 90},
         lambda g: proc("crit", 21, 4, f"Your critical strikes have a chance to loosen the soul: Shadow damage over 4 turns equal to 85% of your attack power, and you gain {round(80 * g)} Agility for 3 turns.",
                        dot("quiet_hour", "Coming Loose", 4, "shadow", .85, attack=True), buff("quiet_hour", "The Quiet Hour", 3, agility=round(80 * g))),
         "There's always one, just before it gets light. You'll know it when you hear it."),
]
QUESTS = [
    step(ID, 1, "Something Blunt", WPS, None, "maudlin",
         "It's a whetstone for a scythe. You've got one yourself, they all have. It's the first thing you're given.\n\nBut this one's black, and there's only ever been one black one. It belongs to Vael'thur, the first scythe. Reapers carry it in turn, and it's never blunt. So who stopped sharpening it?\n\nThe burial rows at Sorrow Hill are kept by a sexton who's buried a good few reapers.",
         [talk("clwq_black_whetstone", "Take the whetstone to the sexton at Sorrow Hill, in Western Plaguelands South")], "It's cold right through your glove.",
         "I know that stone. Ansel Rook used to sit on that wall there and use it, every evening. It was a nice sound.\n\nHe was a good reaper, was Ansel. He'd always wait until they'd finished their tea. And then about thirty years ago he came to me, as white as a sheet, and he said, \"I've got one on my list that I can't do, Perpetua.\" I said, \"Who is it?\" He wouldn't tell me.\n\nI never heard the stone again. But I'll tell you what I did see. There's a grave in row nine that's been dug for thirty years, and there isn't anybody in it."),
    step(ID, 2, "Row Nine", DKN, "maudlin", "late_husband",
         "The stone's already carved. It says \"Lettice Farrow,\" and there's a date on it. It's the right spelling. It's next to a space for her husband, only they never got him either, because he's one of the Forsaken. He got up again.\n\nHe's in Deathknell. He sits by the road there. Go gently with him, will you? Look in at their old farm on the way, in the north of Silverpine.",
         [look(SPN, "Look over the Farrows' old place at Malden's Orchard, in Silverpine North", [
             (28, 122, 6, "There's a chair by the bed, and it's worn to the shape of one man. There's a scythe mark on the doorpost, a very light one, as if somebody had leaned it there and gone in without it."),
             (22, 116, 6, "There's a tally on the kitchen wall, in chalk. It starts on the day that's on the gravestone, and it goes on for eleven years. Beside the last mark somebody's written, \"He's given it to me. He says that I'll know what to do.\"")])],
         "He takes his tea black. It goes straight through, but he likes to hold it.",
         "Have you seen her? She's about so high.\n\nI died first, you know. That was the plague. Lettice nursed me. And she caught it, of course, and there was a young man sat with her, very civil, with a scythe. He'd come for her. And he'd listened to her talk all night, and he fell in love with her. Well, you would. I'd done it.\n\nSo he didn't do it. He went away. And then I got up again, and I went home, and she wouldn't have me in the house. She said, \"You're not Edwin, because Edwin died.\" And she's right, I did. But I'd only like to know that she's all right."),
    step(ID, 3, "All the People She's Kept", EPW, "late_husband", "maudlin",
         "She couldn't die, do you see? He'd let her off. She got older and older, and it hurt, and he came every day and he said he was sorry. In the end he gave it to her, the scythe. He said that she could do it herself, whenever she liked.\n\nAnd she took it, and she looked at it, and she said, \"If this is what does it, then nobody needs to, ever again.\"\n\nThere's a village in the Plaguelands, the Marris Stead. I heard that nobody's died there. You'd think that'd be good news.",
         [look(EPW, "See what's become of the Marris Stead, in Eastern Plaguelands West", [
             (60, 122, 6, "They're all in bed. There are thirty of them, and some are very old, and some have been hurt so badly that you've got to look away. None of them's dead. One old man looks up at you. He wants to know if she's put it down yet."),
             (54, 128, 6, "There's a bird on the path that a cat's had. It's still trying to fly. It's been here for years.")])],
         "Tell her that I'm not cross.",
         "Thirty of them. Oh, may the Light forgive her.\n\nShe thinks that she's being kind. I expect Ansel did, too. That's the trouble with that job, you can't do it if you're not kind, and then one day you're kind at the wrong time.\n\nIt's not a weapon, that scythe. It's a door. She's leaning on it with all her weight, and everybody that ever ought to have gone through it, they're all stuck here on this side.\n\nYou'll need to open it."),
    step(ID, 4, "What Became of Ansel", "Stratholme: Service Entrance", "maudlin", "late_husband",
         "First you'd better find Ansel. He'll have the handle. They come apart, and he'd never have given her all of it, he wasn't that far gone.\n\nHe went into Stratholme to look for a way to put it right. He never came out. There's a gaoler of sorts in there called Maleki the Pallid, who keeps reapers. He's got a whole wall of them, frozen, holding their arms out. When the cold's at its worst, that's when he takes them down to dust them.",
         [boss_down("Maleki the Pallid", "Stratholme: Service Entrance", heroic=True), fetch("clwq_ansels_handle")],
         "If you find him, say that it's time, and he'll understand.",
         "That's his, isn't it? That's where he leaned it on my door.\n\nDid he say anything? I'd have liked to thank him. I know, it's a funny thing to say. But he sat up with her. I couldn't, I was dead.\n\nI've been thinking about it, while you were gone. I'm the one who's got to come. She won't put it down for you. She might for me, if I asked her properly. I never did ask her for much."),
    step(ID, 5, "An Edge", "The Sunless Call", "late_husband", "maudlin",
         "The lady at Sorrow Hill sent me a letter. It says you've got the stone, and the handle, but a stone's no good dry. You've got to wet it, and it can't be with water.\n\nIt's got to be tears, but good ones, that somebody's finished with. There's a thing called the Drowning Hand in the Sunless Call, down under the sea. It's pulled down ships for as long as there have been any, and it's kept every tear, in its palm. She says to make it let go.",
         [boss_down("The Drowning Hand", "The Sunless Call"), fetch("clwq_kept_tears")],
         "I'd give you mine, but I don't seem to make any.",
         "Give it here. I've not done this since my father's day.\n\nListen to that. Oh, isn't that a nice sound?\n\nThat's as sharp as I can make it without the blade. As soon as you're near her, it'll know. It'll want to come home. She's in Deadwind, out at Morgan's Plot. She goes there because it's full of people who got away from her, and she sits and tells them that she's sorry that she was late.\n\nMr. Farrow's here. He's put on a tie."),
    step(ID, 6, "It's Getting Late, Lettice", DWW, "maudlin", "late_husband",
         "She's got them with her, three at a time. They're the ones that she's kept. While they're standing, she can't be touched, not by anybody. They're holding her up, do you see? She's holding on to them, and they're holding on to her.\n\nLet them go. When there's nobody left for her to hold, then you'll have your chance, and it won't be long. She'll reach for some more.\n\nAnd don't you hate her. I won't have that in my churchyard.",
         [fight("clw_lettice", "Let Lettice Farrow go, with your party, at Morgan's Plot, in Deadwind West")],
         "I'll just straighten my tie.",
         "She looked at me for ever such a long time. And she said, \"Edwin, what on earth have you got on?\" And I said it's a tie. And she said, \"Well, it's crooked,\" and she put down the scythe so that she'd have both hands.\n\nThat was all there was to it. She'd just got it straight.\n\nThe sexton says that they all went, at the Marris Stead, the whole thirty, inside about a minute. She said it sounded like people getting up from a table. And the bird went. It flew, a bit, first.\n\nI'm in no rush. But there's a space beside her, in row nine, and I've been waiting a good while. Would you mind? You needn't do it today. You could sit with me and have some tea.\n\nYou'll want to keep that sharp."),
]
DROPS = {
    "Maleki the Pallid": ("clwq_ansels_handle", "Ansel Rook's Handle", "It's ash wood. There's a small heart carved into the end, and it's been scratched out, and carved again.", 1.0, "cb_plank"),
    "The Drowning Hand": ("clwq_kept_tears", "Tears, Finished With", "There's a thimbleful of them, and they don't weigh anything at all.", 1.0, "cb_vial_dust"),
}
CREATURES = {
    "Lettice Farrow, Who Kept Them": ("demon_caster", 61, 2.3, "dh_grieving_lady", "boss", "shadow", ["Not Yet, Dear", "Smooths Your Hair Back", "The Black Scythe"], "Holds On to Everybody"),
    "One She Couldn't Lose": ("humanoid_warrior", 60, 1.2, "pl_darrowshire_ghost", "warrior", "shadow", ["Tired Hands", "Asks You to Stop It", "Leans on Your Arm"], None),
}
TUNE = {"Lettice Farrow, Who Kept Them": (2.4, 2.4)}
FIGHTS = [
    dict(id="clw_lettice", zone=DWW, at=(142, 128), radius=6, level=60, trial="wards", where="Morgan's Plot", tune={"health": 2.2, "damage": 4.6}, waves=[["Lettice Farrow, Who Kept Them"]], keepers=["One She Couldn't Lose"] * 3,
         intro="She's a small old woman with her hair in a bun, and the thing in her arms is as black as a well. \"Oh, no,\" says Lettice Farrow. \"You're all so young. Come here to me, and nothing's ever going to happen to you.\"",
         won="She's got nobody left to hold. She looks down at the scythe, and she looks up, and there's a dead man coming between the graves in a crooked tie.",
         trial_words={"title": "Those she's holding on to", "ward_name": "Won't Let Go", "open_name": "Empty Arms", "open_title": "Lettice", "back": "She puts her hand on {who}, and {who} opens tired eyes and gets up again.", "open": "She's let go of all three of them, and there's nobody left to hold her up!",
                      "again": "\"Don't leave me,\" says Lettice, and three more of them come to her out of the dark."}),
]
