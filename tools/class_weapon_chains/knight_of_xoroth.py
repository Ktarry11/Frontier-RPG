"""The Knight of Xoroth's: Xorgrath. A dreadsteed that came back without its rider, and won't let anybody take the saddle off."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, who

ID, CLASS, TITLE = "knight_of_xoroth", "Knight of Xoroth", "The Riderless Horse"
TS, ES, WS, DM = "The Scorch", "The East Steppes", "The West Steppes", "Desolace Middle"
START = {"item_id": "clwq_burned_bridle", "name": "Burned Bridle", "icon": "cb_hide_russet",
         "description": "It's black iron and scorched leather, and it still smells of brimstone. It's been cut, from the saddle side."}
PEOPLE = [
    who("harnmaster", "Hestra Coalhand", TS, 96, 44, "orc", "female", "orc/orc_w7", "Don't stand behind him. Don't stand in front of him either. If I were you, I'd stand over there."),
    who("yorick", "Yorick Ashdown", ES, 152, 88, "human", "male", "human/male/earth_m15", "I used to ride. I've got a chair now, and it's never tried to bite me."),
]
FORMS = [
    form("kings_charge", "War", "Xorgrath, the King's Charge", "two_hand", "sword_2h", "melee_dps", ("gear_epic_sword_2h_2", .02, 1.2, 1.0), {"strength": 154, "stamina": 66}, {"crit_chance_physical": 70, "hit_rating": 46},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to ride through: up to 3 other enemies take 55% as much damage, and you gain {round(90 * g)} Strength for 3 turns.",
                        buff("kings_charge", "The King's Charge", 3, strength=round(90 * g)), splash_damage={"pct": .55, "school": "physical", "max_targets": 3}),
         "It works better from the saddle. It works well enough on foot."),
    form("deathfire", "Hellfire", "Xorgrath, the Deathfire Brand", "two_hand", "sword_2h", "melee_dps", ("gear_epic_sword_2h_2", .32, 1.3, 1.05), {"strength": 150, "stamina": 62}, {"crit_chance_physical": 78, "hit_rating": 42},
         lambda g: proc("weapon_swing", 13, 4, f"Your weapon strikes have a chance to light the Deathfire: {round(330 * g)} Fire damage, and Fire damage over 4 turns equal to 60% of your attack power.",
                        dot("deathfire", "Deathfire", 4, "fire", .6, attack=True), damage_flat=round(330 * g), school="fire"),
         "You can't put it out. You can only ask it to look at something else."),
    form("black_gate", "Defiance", "Xorgrath, the Black Gate", "main_hand", "sword_1h", "tank", ("gear_epic_sword_1h_1", .0, 1.0, .85), {"strength": 34, "intellect": 14, "stamina": 58}, {"defense_rating": 42, "block_value": 50},
         lambda g: proc("block", 34, 5, f"When you block, the Gate has a chance to swing shut: the attacker takes {round(230 * g)} Fire damage and deals 8% less for 3 turns, and you gain {round(66 * g)} Stamina.",
                        curse("shut_out", "Shut Out", 3, damage_dealt_pct=-8), buff("black_gate", "The Black Gate", 3, stamina=round(66 * g)), damage_flat=round(230 * g), school="fire"),
         "Xoroth had one gate, and there was one knight on it. Guess how that went."),
]
QUESTS = [
    step(ID, 1, "Came Back Alone", TS, None, "harnmaster",
         "It's a dreadsteed's bridle. You had one like it put into your hand on the day that you swore. They're made so that they can't be cut, unless it's the rider who does it.\n\nSomebody let their horse go. No Knight of Xoroth has ever done that. You'd sooner cut off your arm. There's a harness-maker in the Scorch who works for the order.",
         [talk("clwq_burned_bridle", "Take the bridle to Hestra Coalhand near Blackrock Stronghold, in the Scorch")], "A long way off, something with hooves screams.",
         "So that's where it got to. You'd better come and see what it belongs to.\n\nHis name's Cinder. He walked in here a month ago, on his own, with his saddle on. He's got eleven arrows in him, and he won't let me near them. He won't let me take the saddle off either. He just stands and looks at the road.\n\nHe was Aldreda Voss's. She was the best of you, by a long way. And she'd never have cut that strap unless there was something behind them that she could hold up and he couldn't outrun."),
    step(ID, 2, "The Old Lancer", ES, "harnmaster", "yorick",
         "There's a man in the Steppes who trained her. Yorick, they call him. He's done with it. He got off his own horse twenty years back and he let it go wild, and the order struck his name off for it. But he's the only one alive that she ever listened to.\n\nTake the road through the kopjes and see if you can pick up her trail on the way. Cinder came in from the west. I'd say that she went down somewhere out there.",
         [look(ES, "Follow Cinder's trail back past the Kopjes and the First Camp, in the East Steppes", [
             (34, 132, 6, "The grass is burned here in two long lines. One set of hooves goes east at a dead run. The other's much bigger, and it comes from the west, and it isn't in a hurry."),
             (150, 90, 6, "This is where she got down. There's one pair of boots, and they're planted. She's turned around. The big hooves go up to her, and then they go on, and there's a groove in the ground beside them, as if something was being dragged.")])],
         "Tell him that Cinder's here. He'll pretend that he doesn't care.",
         "She cut the strap. She'd have done that, she was soft on him.\n\nI'll tell you what those hooves are. When the order was young, there was a First Rider. He swore that he'd never get down from the saddle, and he meant it. He rode through his own wedding. He rode through his own children. He's still at it, he's called the Unhorsed King, because the horse died a hundred years ago and it didn't make the slightest difference.\n\nHe takes the good ones. He puts them behind him, on a chain, so that he'll have somebody to ride with."),
    step(ID, 3, "The Long Drag", WS, "yorick", "yorick",
         "I saw him once. That's why I got down. I looked at him going by, with forty of us on that chain, all of them still trying to keep up, and I thought, that's what we're for, is it? And I took off the bridle.\n\nIf he took her a month ago, then she's still walking. She'd be the last one on the chain. He goes around by the Kurgan Field at the dark of the moon. Go and see how many there are now. Don't get in front of him.",
         [look(WS, "Watch for the Unhorsed King on the Kurgan Field, in the West Steppes", [
             (32, 114, 7, "He comes over the hill like weather. Behind him there's a chain as long as a street, and there are sixty riders on it, on foot. The last of them's got a red braid. She's the only one who looks at you. She shakes her head.")]), look(DM, "Find the end of an old chain on the Bone Fields, in Desolace Middle", [
             (157, 50, 7, "There's an iron collar in the sand, broken open from the inside. Somebody got out of it, once. There's a line scratched around the inside of it, very small. \"He can't turn.\"")])],
         "If he looks at you, get off the road. Get right off it.",
         "He can't turn. Well, I'll be damned.\n\nHe's never had to. Who'd make him? He goes in a straight line, and whatever's there gets out of the way. So he's slow to stop, and he's slow to come around again. And if you could get a bit of ground on him, and keep it.\n\nI've been sitting in this chair for twenty years, and it's never crossed my mind to ask the ones who got away."),
    step(ID, 4, "The Sword She Dropped", "The Black Ordu", "yorick", "harnmaster",
         "She had a sword. It was the first one that the order ever made, and it's called Xorgrath. It's the one thing that he's afraid of, because it was his. They took it off him when he wouldn't get down.\n\nShe'll have dropped it on the drag. And there's nobody better at picking things up behind a cavalry charge than the Black Ordu. Arslan the Black Bow's got it, I'd put money on it. He'll have it on when they all ride out.",
         [boss_down("Arslan the Black Bow", "The Black Ordu", "black_ordu", heroic=True), fetch("clwq_xorgrath")],
         "Take it to Hestra. I'm going to see if I can still get my boots on.",
         "That's the one. The old man was right.\n\nCinder saw it. He put his nose on the blade, and then he let me have the arrows out, all eleven. He never made a sound.\n\nIt wants fire, though. It's gone out."),
    step(ID, 5, "A Fire That Serves Nobody", "The Underforge of the First House", "harnmaster", "harnmaster",
         "It can't be hellfire. He's got all of that he wants. It's got to be a fire that's never served anybody.\n\nThere's a lancer in the Underforge, Kaedris, Lancer Prime of the Ascendancy. She's got a lance with a white flame on the end of it that they found down there, burning by itself. They put it on a stick. It's never forgiven them. Take it off the stick.",
         [boss_down("Lancer Prime Kaedris", "The Underforge of the First House"), fetch("clwq_unserving_flame")],
         "She'll be mounted, in a manner of speaking. You know what to do about that.",
         "I'd hardly held it out, and it jumped straight into the steel. It likes you.\n\nYorick came on foot, the whole way. He's in with Cinder, and I heard him say, \"I know, lad, I know. She did it because she loved you, you daft animal.\" I came away and left them to it.\n\nIt's the dark of the moon tomorrow. He'll be on the Scorched Road. And that horse has got his ears up."),
    step(ID, 6, "The Unhorsed King", TS, "harnmaster", "yorick",
         "He'll charge you. That's the only thing that he knows. He starts a long way off, and he gets nearer every time that you blink, and when he gets to you he'll go straight through the lot of you.\n\nSo don't let him. Slow him, stun him, trip him, anything that costs him ground. Everybody can help with that, and every length that you get is another one that he's got to make up. When he does get through, he'll take a while to come around, because he can't turn.\n\nThe chain's weak. When you hurt him, some of it will come loose, and what's on the end won't know you. Do your best by them.\n\nCinder's got his saddle on. He wouldn't be left. I'd keep out of his way.",
         [fight("clw_unhorsed_king", "Stop the Unhorsed King with your party on the Scorched Road, in the Scorch")],
         "Bring her home. He's been looking at that road for a month.",
         "She fell over. That was the first thing that she did. The chain went, and she'd been walking for a month, and she just fell over, and he was underneath her before she hit the ground. I've never seen a horse move like that.\n\nThere were fifty-nine more. Some of them had been on it since before I was born. They didn't know what to do, so I told them all to sit down. I said, that's allowed. It's in the new rules. I've just made them.\n\nThey've gone and put me in charge, you see. I've still got the chair.\n\nAldreda says that you should have the sword. She's done with it, and she's going to raise foals. It'll charge for you, or it'll burn, or it'll stand in a gate. But you get down off your horse at the end of the day, do you hear me? You get down, and you have your supper."),
]
DROPS = {
    "Arslan the Black Bow": ("clwq_xorgrath", "Cold Xorgrath", "There's no fire in it. There are teeth marks on the hilt, from something that wanted to carry it home.", 1.0, "cb_plank"),
    "Lancer Prime Kaedris": ("clwq_unserving_flame", "Flame That Won't Kneel", "It's white, and it's in a filthy mood.", 1.0, "cb_ember_tin"),
}
CREATURES = {
    "The Unhorsed King": ("humanoid_warrior", 61, 2.4, "dc_boss_shrouded_khan", "boss", "shadow", ["Longer Than a Lance", "Trailing Chain", "Never Gets Down"], "Straight Through the Lot of You"),
    "Rider on the Chain": ("humanoid_warrior", 60, 1.2, "pl_death_knight", "warrior", "physical", ["Swings From Habit", "Still Trying to Keep Up", "Upright by the Collar"], None),
    "Lancer on the Chain": ("humanoid_warrior", 60, 1.2, "um_sand_held_knight", "warrior", "physical", ["Half a Lance", "Steps on Your Shadow", "Leans Into the Drag"], None),
}
TUNE = {"The Unhorsed King": (2.1, 3.0)}
FIGHTS = [
    dict(id="clw_unhorsed_king", zone=TS, at=(30, 140), radius=6, level=60, trial="hunt", waves=[["The Unhorsed King"]], where="the Scorched Road", tune={"health": 3, "damage": 6}, torn=["Rider on the Chain", "Lancer on the Chain"],
         intro="He's at the other end of the road, and he fills it. Behind him there's the sound of sixty people walking in step. The King lowers his lance. He isn't in any hurry.",
         won="He goes over sideways, very slowly, like a tower. For the first time in four hundred years his boots touch the ground. He looks at them. \"Oh,\" says the King, and he sits down, and then there's only the armor.",
         trial_words={"title": "The King's this many lengths off", "here": "On you", "bite": "He goes straight through all of you without slowing down! It'll take him a while to come around!",
                      "held": "He stumbles, and he loses {n}!", "torn": ["A link of the chain snaps, and somebody on the end of it comes at you with her eyes shut!", "Another one's pulled loose! He doesn't know where he is!"],
                      "lines": ["Something black and burning goes past you at a gallop. It's Cinder, and he's got hold of the chain in his teeth.", "Sixty people have stopped walking. For the first time ever, he's got to pull."]}),
]
