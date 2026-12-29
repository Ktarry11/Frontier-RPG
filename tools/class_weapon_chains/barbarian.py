"""The Barbarian's: Hrothmaw. The last daughter of a clan has one thing left to do for her father, and the mountain that killed him is wearing him."""
from tools.class_weapon_chains import boss_down, buff, dot, fetch, fight, form, look, proc, step, talk, who

ID, CLASS, TITLE = "barbarian", "Barbarian", "The Last Pyre of the Hroth"
WS, WN, AE = "Winterspring South", "Winterspring North", "Arathi East"
START = {"item_id": "clwq_wolf_tooth_cord", "name": "Tooth on a Red Cord", "icon": "qi_trophy_cord",
         "description": "It's as long as your forearm, and there are nineteen knots in the cord. The last knot's been left loose."}
PEOPLE = [
    who("yrsa", "Yrsa of the Hroth", WS, 104, 88, "human", "female", "human/female/earth_w21", "Get in by the fire or get out of the wind. I'm not holding this flap open all day."),
    who("bergil", "Bergil One-Boot", AE, 48, 92, "dwarf", "male", "dwarf/dwarf_7", "The other one's in a troll. It's a long story, and I'm not proud of it."),
]
FORMS = [
    form("ancestors_howl", "Ancestry", "Hrothmaw, the Ancestors' Howl", "two_hand", "axe_2h", "melee_dps", ("gear_epic_axe_2h_1", .55, .9, 1.15), {"strength": 148, "stamina": 74}, {"crit_chance_physical": 70, "hit_rating": 44},
         lambda g: proc("crit", 20, 5, f"Your critical strikes have a chance to call the Hroth: the dead strike with you for {round(400 * g)} Frost damage, and you gain {round(80 * g)} Strength for 4 turns.",
                        buff("hroth", "The Hroth Are With You", 4, strength=round(80 * g)), damage_flat=round(400 * g), school="frost", power="attack"),
         "Nineteen voices, and every one of them thinks you should've swung harder."),
    form("bloodwake", "Brutality", "Hrothmaw, the Bloodwake", "main_hand", "axe_1h", "melee_dps", ("gear_epic_axe_1h_3", .0, 1.4, 1.0), {"strength": 64, "stamina": 30}, {"crit_chance_physical": 42, "attack_power": 20},
         lambda g: proc("crit", 24, 3, f"Your critical strikes have a chance to open the Bloodwake: the target bleeds for Physical damage over 4 turns equal to 65% of your attack power, and you heal for {round(260 * g)}.",
                        dot("bloodwake", "The Bloodwake", 4, "physical", .65, attack=True), heal_flat=round(260 * g)),
         "It was a boat-builder's axe, three owners and a great many arguments ago."),
    form("winter_hawk", "Headhunting", "Hrothmaw, the Winter Hawk", "ranged", "thrown", "ranged_dps", ("gear_epic_axe_1h_3", .57, 1.0, 1.15), {"agility": 50, "stamina": 20}, {"crit_chance_physical": 26, "hit_rating": 16},
         lambda g: proc("crit", 22, 4, "Your critical strikes have a chance to send the Hawk around again: you throw again at once, and up to 2 other enemies take 45% as much damage on the way back.",
                        extra_attack=True, splash_damage={"pct": .45, "school": "physical", "max_targets": 2}),
         "It always comes back to your hand. It takes the scenic route."),
]
QUESTS = [
    step(ID, 1, "Nineteen Knots", WS, None, "yrsa",
         "It's a mammoth's tooth, or a bit of one, and it's been carved with a wolf. There are nineteen knots in the cord that it's hanging from. The hill clans tie one for every chief, and they pull it tight on the day that he's burned.\n\nThe last one's still loose. Somebody hasn't had his pyre. You've seen that wolf on a tent in the south of Winterspring.",
         [talk("clwq_wolf_tooth_cord", "Take the tooth to the clan tent by the Glacier Foot, in Winterspring South")], "You put it around your neck. It's heavier on some days than on others.",
         "Where did you get that? That was around my father's neck.\n\nI'm Yrsa, and I'm the Hroth. I don't mean that I'm one of them. You're looking at the entire clan. There were two hundred of us in the autumn.\n\nIt came down off the ice in the night. We'd always called it Old Kragmaw, and we'd always thought that it was only a hill. My father told everybody to run, and he went the other way. I've got no body and I've got no pyre, and until he's burned he can't go in with the others. He's just out there in the cold."),
    step(ID, 2, "What the Ice Kept", WN, "yrsa", "yrsa",
         "I followed its tracks as far as the High Glacier, and then I ran out of food. I won't ask you to fight it, because nobody can. An axe goes about an inch into it and stops.\n\nBut I'd like to know what it did with them. We don't leave our people lying about. Go up and look, would you? And bring back whatever's small enough to carry.",
         [look(WN, "Search the High Glacier and the Slumps, in Winterspring North", [
             (141, 36, 6, "It's as wide as a village, that track, and there's not one body in it. There are shields and boots and a child's sled, all pressed down flat and frozen over like flowers in a book."),
             (165, 90, 7, "You find a place where it lay down. It's left some of its hide behind on the rocks, and it's made of people's furs, and spears, and tent poles, hundreds of years of them, all frozen together. It's been wearing everybody that it ever killed.")])],
         "Mind the snow bridges. If one looks solid, then it's lying.",
         "It's wearing them. It's wearing my father.\n\nThat's all right. I've stopped being sad now. I can feel it going. I'm going to be something else instead."),
    step(ID, 3, "The Man With the Handle", AE, "yrsa", "bergil",
         "There was an axe that could cut it. The first chief of the Hroth had it off the sea, from a dead man's boat. It's called Hrothmaw. It cut Kragmaw once before, nineteen chiefs ago, and that's why it slept so long.\n\nMy grandfather lost it at dice. I'm not making that up. He lost it to a dwarf called Bergil, on the coast of Arathi. We've never talked about it in front of guests.",
         [look(AE, "Look for Bergil around Saltspur Landing, in Arathi East", [
             (52, 100, 6, "There's a hut made out of an upside-down boat. Nailed over the door is a list of everything that its owner's ever won at dice, and next to each one is what he lost it for. By the big axe it says that he gave the head of it to an ogre for a pig, and that it was a good pig.")])],
         "If he offers you a game, then for the love of the ice say no.",
         "You're with the Hroth? I've been waiting for one of you lot to come through that door for fifty years, and I'd got a whole speech ready.\n\nI cheated him. That's all of the speech. The dice were loaded, and your chief knew it, and he let me have it anyway, because my boy was ill and he'd seen that I needed something to sell. I kept the haft. I couldn't look at it, and I couldn't burn it either.\n\nYou take it. And tell me what I can do. I've got the one boot, and I'll put it on right now."),
    step(ID, 4, "A Good Pig", "Dire Maul: The Gordok Commons", "bergil", "bergil",
         "I sold the head to an ogre, and he gave it to his king for a birthday. There's always a King Gordok. This one's got it on the end of a stick, and he picks his teeth with it.\n\nYou'll find him in the Commons at Dire Maul, when they're all in and they're all drunk. It ought to be a fair fight. There's only about sixty of them.",
         [boss_down("King Gordok", "Dire Maul: The Gordok Commons", heroic=True), fetch("clwq_hrothmaw_head")],
         "I'd come along with you, but I'd have to do it hopping.",
         "That's the one. I'd know it anywhere. I've dreamed about that axe every night, and it's never said anything nice.\n\nIt wants a proper edge. You can't put an edge on that with a stone. It was cut in the first place on something that was still angry."),
    step(ID, 5, "Something That's Still Angry", "The Fallen Bluff", "bergil", "yrsa",
         "There's a butcher up on Thunder Bluff. Vorghast, they call him. He's got a block that he does his work on, and it's had so much put through it that it's started to scream when it's touched. The old Hroth would've known what to do with a thing like that. They'd have sharpened an axe on it until it stopped.\n\nBreak the butcher and bring the stone to Yrsa. I'll go on ahead. I've got something to tell her, and I'd sooner do it before I lose my nerve.",
         [boss_down("Vorghast, the Butcher of the Bluff", "The Fallen Bluff"), fetch("clwq_screaming_stone")],
         "If you hear it talking to you, then talk back. They hate that.",
         "He told me. He stood there in the snow in one boot, and he told me the whole thing, and he cried into his beard. So now I've got a dwarf. He's chopping wood, and I haven't got the heart to stop him.\n\nHold the axe, and I'll work the stone. Listen to it! It's getting quieter. There now, it's stopped, and that's an edge.\n\nAnd that's the ground shaking. It's come back for me. It knows that there's one left."),
    step(ID, 6, "The Last Pyre", WS, "yrsa", "yrsa",
         "Here's how my grandfather's grandfather did it. It's got a shell on it as thick as a house, made of everybody that it's eaten. You can hit that all day. But it's only a heap, and if you hit a heap hard enough in the one place then it cracks, and for a little while you can see the ice inside. That's when you put in everything that you've got. Then it shuts, and you do it again.\n\nIt'll throw itself about when it's open, so stay on your feet.\n\nThere's you and me, and your friends, and a dwarf. The Hroth have gone out with less than that. And when it falls, we're not leaving any of them in there. We'll burn the whole mountain, and everybody goes home together.",
         [fight("clw_kragmaw", "Bring down Old Kragmaw with your party at the Moraine, in Winterspring South")],
         "Pull that last knot tight for me when it's done. My hands are going to be shaking.",
         "It burned for three days. You could see it from Everlook. They thought that the sun had come up in the wrong place.\n\nHe was right in the middle, with his arms out. He'd got four of the children behind him.\n\nHe's gone in now. I heard the horn, and I heard them all shouting at him for being late. So that's nineteen knots tied, and I've started on another one, because Bergil's gone down to fetch his grandchildren, and it turns out that he's got eleven. I suppose that I'm a chief.\n\nTake the axe with you. It'll howl for you, or it'll drink for you, or you can throw it, and it'll come back when it feels like it. If you ever lose it at dice, then I'll find you."),
]
DROPS = {
    "King Gordok": ("clwq_hrothmaw_head", "Head of Hrothmaw", "There's a bit of somebody's lunch stuck in the carving.", 1.0, "cb_forge_slag"),
    "Vorghast, the Butcher of the Bluff": ("clwq_screaming_stone", "Screaming Stone", "It's muttering at the moment. That's an improvement.", 1.0, "qi_tablet"),
}
CREATURES = {
    "Old Kragmaw": ("elemental_bruiser", 61, 2.4, "ps_boss_walking_glacier", "boss", "frost", ["Two Hundred Spears", "Cold Off the Heap", "Shrugs Off the Snow"], "Comes Down the Hill"),
}
TUNE = {"Old Kragmaw": (2.6, 2.0)}
FIGHTS = [
    dict(id="clw_kragmaw", zone=WS, at=(100, 40), radius=6, level=60, trial="shell", school="frost", where="the Moraine", tune={"health": 2.5, "damage": 5.0}, waves=[["Old Kragmaw"]],
         intro="What you'd taken for the end of the valley stands up. There are shields in it, and sleds, and hundreds of old furs with the frost on them, and it's looking at Yrsa. \"You missed one!\" she shouts up at it.",
         won="The ice goes out of it with a sound like a frozen lake in spring, and what's left is only people. Yrsa's already walking in among them with a torch.",
         trial_words={"title": "Its shell", "shell_name": "Everybody It Ever Killed", "soft_name": "The Ice Inside", "cracks": "The shell cracks from top to bottom, and there's bare blue ice inside! Hit it now, everybody!", "burst": "It throws itself about, and splinters go everywhere!",
                      "shut": "The heap slides back together, and the ice is gone from sight."}),
]
