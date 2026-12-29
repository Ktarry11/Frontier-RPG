"""The Templar's: Auremond. A statue's got a real sword, and the man that it's a statue of would like to have a word about that."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "templar", "Templar", "The Oath on the Plinth"
AW, WH, NC, EPW, WPS = "Arathi West", "Western Hillsbrad", "The Crownlands", "Eastern Plaguelands West", "Western Plaguelands South"
START = {"item_id": "clwq_stone_finger", "name": "Stone Finger", "icon": "cb_cured_bone",
         "description": "It's off a statue. It's broken clean at the second joint, and there's dried blood inside."}
PEOPLE = [
    who("dame_ysolt", "Dame Ysolt Verrane", AW, 78, 102, "human", "female", "human/female/earth_w5", "I look after the statues. They're no trouble. It's the pigeons."),
    who("old_auremond", "Ned Millward", WH, 78, 26, "undead", "male", "forsaken/forsaken_m14", "I keep sheep. I've always kept sheep. I don't know anything about any oath."),
]
FORMS = [
    form("kept_word", "Crusader", "Auremond, the Kept Word", "two_hand", "sword_2h", "melee_dps", ("gear_epic_sword_2h_1", .12, 1.1, 1.2), {"agility": 152, "stamina": 66}, {"crit_chance_physical": 72, "hit_rating": 42},
         lambda g: proc("weapon_swing", 13, 4, f"Your weapon strikes have a chance to keep a promise: {round(320 * g)} Holy damage, and the target takes 5% more damage from everybody for 3 turns.",
                        curse("sworn_against", "Sworn Against", 3, damage_taken_pct=.05), damage_flat=round(320 * g), school="holy"),
         "He only ever made three. He's still working on the second."),
    form("bare_blade", "Zealot", "Auremond, the Bare Blade", "two_hand", "sword_2h", "melee_dps", ("gear_epic_sword_2h_1", .02, 1.3, 1.1), {"agility": 156, "stamina": 58}, {"crit_chance_physical": 82, "haste": 26},
         lambda g: proc("crit", 21, 4, f"Your critical strikes have a chance to throw away the scabbard: you attack again at once, and gain {round(36 * g)} Haste Rating for 3 turns.",
                        buff("bare_blade", "No Scabbard", 3, haste=round(36 * g)), extra_attack=True),
         "The scabbard's in a river somewhere. He was making a point."),
    form("stood_ground", "Oathkeeper", "Auremond, the Ground He Stood On", "main_hand", "sword_1h", "tank", ("gear_epic_sword_1h_1", .12, .8, 1.15), {"agility": 34, "stamina": 62}, {"defense_rating": 38, "block_value": 50},
         lambda g: proc("block", 34, 5, f"When you block, your oath has a chance to hold: a ward absorbs 8% of your maximum health for 3 turns, and the attacker takes {round(220 * g)} Holy damage.",
                        ward("oath_holds", "The Oath Holds", 3, .08), damage_flat=round(220 * g), school="holy"),
         "It's about four feet square. Nobody's had it off him yet."),
]
QUESTS = [
    step(ID, 1, "It Bled", AW, None, "dame_ysolt",
         "It's a finger off a statue, and it's good marble, and somebody's carved a ring on it. It's a Templar's ring. It's yours, near enough. You put your own hand next to it.\n\nStatues don't bleed. But every Templar's knelt in front of the big one at Refuge Pointe, Saint Auremond, who held the bridge alone and never took a step back. They tell you about him on the day that you swear. And he's got nine fingers now. You heard about it at an inn.",
         [talk("clwq_stone_finger", "Take the finger to Dame Ysolt Verrane at Refuge Pointe, in Arathi West")], "It's a very well-made finger. It's got a hangnail.",
         "I'll have that back, thank you. He's not been himself.\n\nHe got down on Tuesday. I came up with the bucket, and there was a plinth. There were footprints. He's nine feet tall, and he weighs four tons, and nobody'd heard a thing.\n\nHe's been going about calling people out. He finds an old soldier, and he points at them, and he says, \"Have you kept your oath?\" And if they stammer, he strikes them down. There've been six. They were good people, all of them. I knew two. And do you know, I polished that face for thirty years, and I never liked the look on it."),
    step(ID, 2, "Six Who Stammered", EPW, "dame_ysolt", "old_auremond",
         "He went north first. He'd go to where there've been Templars. There was a post at Corin's Crossing, with four old boys who'd held it all through the plague.\n\nAnd then there's this. The first one that he called out wasn't a Templar. It was a shepherd, over in Western Hillsbrad. And the shepherd didn't stammer. He laughed, and he hit the thing with a crook, and it's the only time that it's backed off. I'd like to know what's so special about him.",
         [look(EPW, "See what the statue left behind at Corin's Crossing, in Eastern Plaguelands West", [
             (94, 80, 6, "There are four chairs around a stove, and four mugs. One of the mugs has got \"World's Worst Shot\" painted on it. There's a groove in the doorframe from a pair of stone shoulders."),
             (100, 86, 6, "The last of them had time to scratch something on the hearth. \"Asked me had I ever run. Said yes, once, at Andorhal, to carry Pell out. It didn't want to hear the end of the sentence.\"")])],
         "I'd bring something for the pigeons.",
         "I told the other one, and I'll tell you. I'm a shepherd. My name's Ned.\n\nWhat's that you've got in your hand? Oh, that's me finger.\n\nAll right, sit down, and mind the lamb. I had it broke when I was twelve, see? It's got a bend in it. They carved the bend. They got everything right on that statue except for the one thing.\n\nI was Auremond. I held a bridge. And I'd a brother on the other side of it, and I heard him calling, and I left the bridge and I went and I got him. That's how I died. I'd got him on my back."),
    step(ID, 3, "How They Told It", NC, "old_auremond", "dame_ysolt",
         "They weren't going to put that on a plinth, were they? \"He took nineteen steps back, and he was carrying somebody.\" So they said that I'd never moved.\n\nAnd there's been folk kneeling to it for two hundred years, and swearing to it. \"I'll never take a step back.\" It's a daft thing to swear. It's gone right into the stone. That's all it is, that thing. It's everything that I never said, and it thinks it's a better man than me.\n\nThey cut it from a founder's block, up in the Crownlands. There's another one there from the same bit of rock. I'd go and see what's holding that one up.",
         [look(NC, "Look at the founders' statues by the Valcrest Bastide, in the Crownlands", [
             (44, 196, 6, "It's the same marble, and it's got the same face, near enough. There are knee marks in the step, hundreds of years of them. The statue's looking over the top of everybody's head. You find that you've straightened your back."),
             (50, 190, 6, "There's a crack at its foot, and somebody's written in the dust with a finger. \"I forgave my dad today, and I'm sorry.\" The crack runs up from there as far as the knee.")])],
         "If it winks at you, hit it.",
         "It was forgiveness that did that? Well, I never.\n\nSo Ned's Auremond. I've been cleaning the wrong one. He's coming to supper, I've told him.\n\nHe says that you can't just knock it over, not that. It'll call you out, one at a time, and it'll ask you. And whoever gets picked has to answer it, themselves, and not take their eyes off it. The rest of you can't do it for them."),
    step(ID, 4, "The Sword It Took", "Stratholme", "dame_ysolt", "old_auremond",
         "It's got his sword. It was real, that sword, it was the only thing on the statue that was. But it's not got all of it. The guard came off when he fell. The Crusade had it.\n\nBarracks talk says that Grand Crusader Dathrohan wears it on his chest, in Stratholme, and he makes his men swear on it. He's not what he looks like, that one. When the whole city's howling, you'll see what's under the tabard. I'd take it off him either way.",
         [boss_down("Grand Crusader Dathrohan", "Stratholme", heroic=True), fetch("clwq_auremonds_guard")],
         "And don't you swear to anything while you're there.",
         "There's the notch, where I hung it on a nail.\n\nI didn't have a grand one, you know. I bought it off a widow. She'd sooner have had a cow. I said I'd bring it back when I was done with it, and that's one of the three. I made three promises in my life. There was hers, and there was one to my mother, that I'd look after our Tom.\n\nThe last one was to be home for supper. I've not managed that one yet."),
    step(ID, 5, "Something That Bends", "The Underforge of the First House", "old_auremond", "dame_ysolt",
         "You'll need a blade to put on it. And don't bring me one of them shining stiff things. A sword that won't bend, it breaks.\n\nThere's a smith in the Underforge, Forgemaster Ilvane Ostra. She's as hard as nails, and she's working for the wrong lot, but she's the only one who's ever made a steel that gives a bit and comes back. She makes a bar of it for herself every year, and she doesn't tell anybody. You'll have to go through her, I'm afraid. I'm sorry about that. I'd have liked to talk shop.",
         [boss_down("Forgemaster Ilvane Ostra", "The Underforge of the First House"), fetch("clwq_giving_steel")],
         "Bring your own supper. She's not the type to offer.",
         "He did it on my kitchen table, with a hammer and a lot of bad language.\n\nLook at it, though. You can put the tip against the floor and lean, and it'll go right over, and then it stands up again and it hums.\n\nHe's gone very quiet. He said, \"It's going to Sorrow Hill next. That's where our Tom's buried.\" He's getting his coat."),
    step(ID, 6, "Have You Kept Your Oath?", WPS, "dame_ysolt", "old_auremond",
         "It'll be standing right on top of the hill. It'll point at one of you, and it'll say it.\n\nIf it's you, then you brace yourself. Put your shield up, or your arms, or whatever you've got, and you look it in the eye. You don't have to have been perfect. You've only got to stand there. If you do, it won't know what to do with itself, and it'll stagger, and then you all let it have it.\n\nNed's going up there with you. He says that it's his face.",
         [fight("clw_saint_auremond", "Answer the Saint with your party on Sorrow Hill, in Western Plaguelands South")],
         "You're allowed to take a step back, if you need to.",
         "Did you see its face go? I walked right up to it. I said, \"I took nineteen steps back, and I'd do it again, and you can put that on your bloody plinth.\" And it looked at me, and there was a crack went from the top to the bottom.\n\nIt said, \"Did he live?\" It's all that it wanted to know. Two hundred years, and nobody'd told it. I said, \"He did. He had six kids. He was sick on my boots.\" And it smiled. I didn't know they could.\n\nYsolt's had a new one made. It's only little. It's a man with another man on his back, and he's going the wrong way. The pigeons love it.\n\nThis is for you. It's a word that you keep, or it's a sword with no scabbard, or it's the ground that you're standing on. And that's three promises. I took that widow a cow.\n\nI'll have to go, I'm afraid. It's gone six. Somebody's got supper on."),
]
DROPS = {
    "Grand Crusader Dathrohan": ("clwq_auremonds_guard", "A Plain Sword Guard", "There's a notch in it, where it's been hung on a nail.", 1.0, "cb_brass_fitting"),
    "Forgemaster Ilvane Ostra": ("clwq_giving_steel", "The Bar She Kept for Herself", "You can bend it right around your knee. It's back before you've let go.", 1.0, "cb_forge_slag"),
}
CREATURES = {
    "The Saint of the Bridge": ("humanoid_warrior", 61, 2.6, "cw_rare_first_founder", "boss", "holy", ["Never Took a Step Back", "Two Hundred Years of Kneeling", "Looks Over Your Head"], "Strikes Down Everybody Who Stammered"),
    "Marble Squire": ("humanoid_warrior", 60, 1.3, "cw_founder_statue", "warrior", "physical", ["Holds the Lance", "Polished Boot", "Stands on Ceremony"], None),
}
TUNE = {"The Saint of the Bridge": (2.4, 2.4)}
FIGHTS = [
    dict(id="clw_saint_auremond", zone=WPS, at=(98, 122), radius=6, level=60, trial="challenge", school="holy", waves=[["The Saint of the Bridge", "Marble Squire", "Marble Squire"]], where="Sorrow Hill", tune={"health": 2.6, "damage": 5.6},
         intro="It's nine feet tall and as white as milk, and it's standing with one foot on a grave. It hasn't got any eyes, only the place where a sculptor left them smooth. \"Have you kept your oath?\" says the Saint.",
         won="An old dead shepherd walks up to it with his hands in his pockets, and he tells it something, quietly. The stone cracks from the crown to the heel. The last thing to go is the smile.",
         trial_words={"title": "Called to answer", "nobody": "It's looking from one of you to the next", "mark_name": "Asked by the Saint", "mark": "It points a broken finger at {who}. \"Have you kept your oath?\" Only {who} can answer that.",
                      "met": "{who} looks it in the eye, and doesn't move! The Saint hasn't got another question!", "missed": "{who} stammers, and the Saint brings the sword down!", "stagger_name": "Lost for Words"}),
]
