"""The Pyromancer's: Cindraleth. A lighthouse went out, and the fire that had been in it for nine hundred years wants to know why."""
from tools.class_weapon_chains import boss_down, buff, dot, fetch, fight, form, hot, look, proc, step, talk, who

ID, CLASS, TITLE = "pyromancer", "Pyromancer", "The Lighthouse Fire"
FC, WX, SF, TE, AR = "The Forgotten Coast", "The White Expanse", "South Felwood", "Tempest Shallows", "The Ashen Reach"
START = {"item_id": "clwq_cold_flame", "name": "Flame in a Jam Jar", "icon": "cb_fire_salt",
         "description": "It's the size of your thumb, and it's sulking. There's a label on the jar that says FEED."}
PEOPLE = [
    who("odalys", "Odalys Finnerty", FC, 62, 116, "human", "female", "human/female/earth_w22", "There's tea in the pot, but it's cold. Everything's cold, that's rather the trouble."),
    who("bran_tallow", "Corporal Bran Ivers", TE, 92, 56, "human", "male", "human/male/earth_m13", "I'm the fire brigade. It's just me and a bucket."),
]
FORMS = [
    form("dragons_breath", "Draconic", "Cindraleth, the Dragon's Breath", "main_hand", "staff", "caster", ("gear_epic_staff_3", .99, 1.3, 1.05), {"intellect": 104, "stamina": 44}, {"spell_power": 248, "crit_chance_spell": 40, "haste": 22},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to breathe out: {round(260 * g)} Fire damage to your target, and up to 3 other enemies take 50% of the spell's damage.",
                        damage_flat=round(260 * g), school="fire", splash_damage={"pct": .5, "school": "fire", "max_targets": 3}),
         "Somebody taught it to roar. It's been insufferable ever since."),
    form("great_burning", "Incineration", "Cindraleth, the Great Burning", "main_hand", "staff", "caster", ("gear_epic_staff_3", .03, 1.4, 1.0), {"intellect": 98, "stamina": 38}, {"spell_power": 250, "crit_chance_spell": 64},
         lambda g: proc("damage_cast", 22, 4, f"Your spell crits have a chance to start a Great Burning: Fire damage over 4 turns equal to 130% of your spell power, and you gain {round(30 * g)} Haste Rating for 3 turns.",
                        dot("great_burning", "The Great Burning", 4, "fire", 1.3), buff("fanned", "Fanned", 3, haste=round(30 * g)), crit_only=True),
         "You can see it from forty miles off. Ships have been known to turn around."),
    form("kitchen_fire", "Flameweaving", "Cindraleth, the Kitchen Fire", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_1", .07, 1.1, 1.1), {"intellect": 42, "spirit": 24, "stamina": 18}, {"healing_power": 134, "crit_chance_spell": 12},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to put the kettle on: the ally's healed over 4 turns for 115% of your healing power, and 3% of your mana comes back.",
                        hot("kitchen_fire", "Warm Right Through", 4, 1.15), grant_resource={"resource": "mana", "pct_max": .03}),
         "Come in and shut the door. You're letting the warm out."),
]
QUESTS = [
    step(ID, 1, "Feed", FC, None, "odalys",
         "It's a flame, and it's in a jam jar, and somebody's been looking after it. You put a bit of straw in. It turned its back on you.\n\nYou know fires. This isn't a new one that's little. It's an enormous old one that's been made very small, and it's furious, and it's a bit frightened. The jar's from a shop on the Forgotten Coast.",
         [talk("clwq_cold_flame", "Take the flame to Odalys Finnerty at Feathermoon Landing, on the Forgotten Coast")], "It leans toward the west side of the jar.",
         "You found him! Oh, you little beast, I've been out of my mind.\n\nHe's the lighthouse. He's been up there at the top for nine hundred years, and there've been Finnertys feeding him the whole time. His name's Cindraleth. He likes driftwood, and he can't stand coal.\n\nAnd a fortnight ago I went up at dusk, and there wasn't any light. He was in the grate, that big. He'd shrunk right down. All that he'd say was, \"It isn't mine.\" I put him in the jar to keep him out of the wind, and he got out through the window."),
    step(ID, 2, "It Isn't Mine", TE, "odalys", "bran_tallow",
         "Here's what I think. He goes down when there's been another fire, a big one. He went down in the spring as well. It's as if somebody's telling people that it was him.\n\nThere's been a burning in the Tempest Shallows. The whole of the Green Belt went. Would you take him there and show him? He won't believe me that it's not his fault. He's nine hundred, and he's like a dog that's heard you shout at the other dog.",
         [look(TE, "Walk the burned ground at the Green Belt and the Scoured Slope, in the Tempest Shallows", [
             (112, 52, 6, "It didn't burn like a wood does. Every tree's still standing, and they're black right through, and when you touch one it falls down as powder. The flame climbs out of the jar onto your finger to look, and it's shaking."),
             (64, 18, 6, "Somebody's written on this rock with a hot finger, in letters taller than you are. It says CINDRALETH WAS HERE. It's spelled wrong. The flame makes a noise like a kettle.")])],
         "Keep the lid on if it rains.",
         "That's evidence, that writing. You'd be surprised how few arsonists sign it.\n\nI've been to nine of these. It's always the same name. And I've got witnesses, and they all say it's a great big fellow made of fire with a crown on, and he introduces himself. He says, \"I'm Cindraleth, and I'm sick of you.\"\n\nAnd you've got the real one in a jar? He's about as big as a carrot. What's he doing?\n\nIs he hugging my bucket?"),
    step(ID, 3, "The One Who Was Fired", SF, "bran_tallow", "odalys",
         "There was one fire that was different. There's a hut in South Felwood, by Iris Lake, that got burned a good while before the others. I never worked out why he'd bother. It's only one hut. It's where he started.\n\nGo and have a poke through the ashes. You people can read them. I've only got the bucket.",
         [look(SF, "Read the ashes of the hut at Iris Lake, in South Felwood", [
             (100, 152, 6, "It was a pyromancer's house. He'd got one fire, in the middle of the floor, and he'd kept it in a cage. There's a ledger. \"Would not cook. Would not dance. Told it that the Finnertys' fire does both. Told it again.\""),
             (92, 158, 6, "The last page is brown at the edges. \"Told it that nobody will ever sail home by you. It has gone very quiet. It asked me how it's spelled.\"")])],
         "I'd take the bucket, if you want it.",
         "Oh, the poor thing. Oh, that's dreadful.\n\nHe told it, over and over, that it wasn't Cindraleth. So it's gone and been Cindraleth. It's been him as loudly as it can.\n\nWell, I'm not having it. I'm sorry for it, but there were people in that wood. And look at him, he's down to a spark. If one more person says his name and spits, he'll go right out, and there are forty ships due this month."),
    step(ID, 4, "Driftwood", "The Rotroot Deeps", "odalys", "bran_tallow",
         "He needs a proper meal, and he needs a new staff to sit on. The old one was the ship that brought the first Finnerty. It's gone to charcoal.\n\nIt can't be any old wood. He wants the sort that's been through something and hasn't got any spite in it. There's an old thing in the Rotroot Deeps called Thornblight, that was a tree once. It's rotten all through except for one branch. When everything down there's at its worst, that branch flowers. Bring me it.",
         [boss_down("Thornblight", "The Rotroot Deeps", heroic=True), fetch("clwq_good_branch")],
         "Tell him that you're going, because he frets.",
         "Miss Finnerty said to bring it here, because here's where he'll turn up next. I've worked it out. He goes for wherever there's a brigade. He wants somebody to come.\n\nLook at the little fellow go! He's right up in the leaves. He's not burning it, is he? He's just sort of living in it."),
    step(ID, 5, "Hot Enough", "The Underforge of the First House", "bran_tallow", "odalys",
         "He's as big as a cat now. It won't do, though. I've seen the other one. He's as big as a church.\n\nThere's a thing called Calyx, down in the Underforge. It's a pot, and it's alive, and there's a fire in it that's never been let out. The Ascendancy just keep putting things in it. I don't like that. I don't like it when they're kept in. If you break the pot, then maybe that fire'd like to come and lend him a hand.",
         [boss_down("Calyx, the Living Crucible", "The Underforge of the First House"), fetch("clwq_pot_fire")],
         "I'll fill the bucket, just in case.",
         "They're talking to each other. I put them on the hearth together, and they've been at it all night, crackling away. She's four thousand years old. She's never seen the sea.\n\nHe took her up to the lamp room. And I've got a light! I've got a light, and it's twice as bright, and the Gwendolen's just come in around the point with everybody on her.\n\nHe came down again by himself. He's in the staff. He's as tall as you are, and he's looking at the door. He says it's time he went and said something."),
    step(ID, 6, "The Other Cindraleth", AR, "odalys", "odalys",
         "He's at the Cinder Flats, in the Ashen Reach. He's told them he's going to burn the sea.\n\nHe'll build up. Every minute he gets hotter, and so does everything, and he throws off little ones that run back and feed him. Put the little ones out, and it'll take him down a peg. If you let him get right up to the top, there won't be a flat place left there.\n\nBran's going with you. He's bringing the bucket. And don't let Cindraleth do all of the talking, will you? He's shy with strangers.",
         [fight("clw_false_flame", "Face the Other Cindraleth with your party on the Cinder Flats, in the Ashen Reach")],
         "I'll have the kettle on. I can, now.",
         "He's in the kitchen. No, the other one. He's about the size of a match.\n\nCindraleth brought him home. He'd got him in the jam jar. He said he'd had a word. He'd asked him, could he cook? And he said that he didn't know, nobody'd ever let him have a go.\n\nHe's burned the toast four times. We've told him that it's lovely. I'm calling him Ember, and he wrote it on the wall, and he spelled it right.\n\nSo I've got one for the lamp and one for the stove, and Cindraleth says that he's done nine hundred years up a tower, and he'd like to see some things. He'll roar for you, or he'll burn the place down, or he'll keep your friends warm. Bring him back for his birthday."),
]
DROPS = {
    "Thornblight": ("clwq_good_branch", "The One Good Branch", "It's got four white flowers on it, and it smells of rain.", 1.0, "cb_plank"),
    "Calyx, the Living Crucible": ("clwq_pot_fire", "The Fire From the Pot", "She's blue, and extremely old, and she'd like to know what that is. It's a bird.", 1.0, "cb_ember_tin"),
}
CREATURES = {
    "The Other Cindraleth": ("elemental_caster", 61, 2.4, "di_flamekeeper", "boss", "fire", ["Signs His Name", "Sick of You", "Big as a Church"], "Burns the Sea"),
    "Borrowed Spark": ("elemental_caster", 60, 1.0, "cs_spark_imp", "caster", "fire", ["Runs Back to Him", "Spits a Cinder", "Catches on Your Sleeve"], None),
}
TUNE = {"The Other Cindraleth": (2.6, 2.4)}
FIGHTS = [
    dict(id="clw_false_flame", zone=AR, at=(108, 72), radius=6, level=60, trial="rising", school="fire", where="the Cinder Flats", tune={"health": 2.5, "damage": 4.6}, waves=[["The Other Cindraleth"]], spring="Borrowed Spark",
         intro="He's got a crown on, and it's too big for him. \"I'm Cindraleth,\" he roars, \"and I'm sick of you!\" The staff in your hand clears its throat.",
         won="He goes down, and down, and the crown falls over his ears. At the end there's a flame no bigger than a match, standing in the middle of all that ash with its back to you. Bran Ivers takes off his helmet, and he puts down the bucket.",
         trial_words={"title": "How hot it is", "top": "The rocks are running! It can't get any hotter than this, and he's still shouting!", "spring": "A spark drops off his crown, and it starts to run back to him!", "falls": "That one's out! He shrinks, and the air's a little cooler."}),
]
