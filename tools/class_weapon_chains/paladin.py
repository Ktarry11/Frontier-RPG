"""The Paladin's: Valdorien. A hammer that broke itself when it was used on a man who'd given up, and the woman who swung it."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, kill, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "paladin", "Paladin", "The Broken Vow"
LH, WP, AW, EE, WN = "Light's Hope Chapel", "Western Plaguelands South", "Arathi West", "Eastern Plaguelands East", "Western Plaguelands North"
START = {"item_id": "clwq_hammer_shard", "name": "Shard of a White Hammer", "icon": "cb_songstone",
         "description": "It's a corner of a hammer head, and it's broken outward from the inside. It gets warm when you tell the truth."}
PEOPLE = [
    who("aldous", "Lay Brother Tiber Aldwyn", LH, 50, 44, "human", "male", "human/male/earth_m17", "I look after the hammers. Somebody's got to, and I was never any good at swinging them."),
    who("ferren", "Old Ferren", AW, 68, 108, "human", "male", "human/male/earth_m9", "I don't mind visitors. I don't get up for them, but I don't mind them."),
]
FORMS = [
    form("mercys_light", "Holy", "Valdorien, Mercy's Light", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_2", .13, .8, 1.2), {"intellect": 44, "spirit": 20, "stamina": 16}, {"healing_power": 136, "crit_chance_spell": 16},
         lambda g: proc("heal_cast", 14, 5, f"Your heals have a chance to show Mercy: a ward absorbs 7% of the ally's maximum health for 3 turns, and you gain {round(34 * g)} Spell Crit Rating.",
                        ward("mercy", "Mercy", 3, .07, healed=True), buff("mercys_eye", "Mercy's Eye", 3, crit_chance_spell=round(34 * g))),
         "It's been lowered more often than it's been swung, and it's prouder of that."),
    form("sunlit_bastion", "Protection", "Valdorien, the Sunlit Bastion", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_2", .11, 1.2, 1.05), {"stamina": 60, "strength": 30, "intellect": 20}, {"defense_rating": 34, "block_value": 40},
         lambda g: proc("block", 38, 4, f"When you block, the sun has a chance to rise behind you: the attacker takes {round(260 * g)} Holy damage and deals 8% less for 3 turns, and you heal for {round(300 * g)}.",
                        curse("sunblind", "Sunblind", 3, damage_dealt_pct=-8), damage_flat=round(260 * g), school="holy", heal_flat=round(300 * g)),
         "Stand behind it. That's what it's for."),
    form("final_judgment", "Retribution", "Valdorien, the Final Judgment", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_2", .12, 1.2, 1.1), {"strength": 150, "stamina": 66}, {"crit_chance_physical": 78, "hit_rating": 40},
         lambda g: proc("crit", 21, 4, f"Your critical strikes have a chance to pass Judgment: {round(420 * g)} Holy damage, and the target takes 5% more damage from everybody for 3 turns.",
                        curse("judged", "Judged", 3, damage_taken_pct=.05), damage_flat=round(420 * g), school="holy", power="attack"),
         "It'll hear both sides first. It's very quick about it."),
]
QUESTS = [
    step(ID, 1, "The Warm Shard", LH, None, "aldous",
         "It's part of a war hammer, as white as salt. You've seen weapons that were broken by a blow, and this isn't one of them. It burst from the inside.\n\nWhen you tell yourself that you'll look into it tomorrow, the shard goes cold. When you admit that you're going today, it's warm again. There's somebody at Light's Hope Chapel who keeps the old hammers.",
         [talk("clwq_hammer_shard", "Take the shard to the keeper of the hammers at Light's Hope Chapel")], "You say good morning to the innkeeper, and it checks to see if you mean it.",
         "I know this one. I've got the empty bracket for it on the wall, and I dust it every week.\n\nIt's called Valdorien. It belonged to Ser Isaude Varrane, who was the finest paladin that I ever saw. She took a single vow, and she took it in front of all of us. \"I won't strike a man who's put down his sword.\"\n\nSomething happened up in Arathi. She came home with the handle, and she wouldn't speak about it, and in the morning she was gone. That's twelve years ago."),
    step(ID, 2, "The Man Who Put Down His Sword", AW, "aldous", "ferren",
         "I never asked her. I was afraid to, and I've been ashamed of that ever since. All that I know is that it was on the High Moor, above Refuge Pointe, and that there was a Syndicate man called Ferren in it.\n\nHe'd be old by now, if he lived. Go to the moor and see what's there, and then see if anybody at the Pointe has heard of him.",
         [look(AW, "Search the High Moor above Refuge Pointe, in Arathi West", [
             (80, 48, 6, "There's a ring where nothing's grown for twelve years, and in the middle of it the ground's turned to white glass. Slivers of hammer are sticking out of the turf all around, pointing away."),
             (86, 52, 6, "A sword's lying in the heather, thick with rust. It's been laid down. The hilt's turned outward, the way that you'd hand it to somebody.")])],
         "I think that I'd sooner know.",
         "That's right, that's me. I'm the one she hit.\n\nI'd burned a barn. There were people in it. I didn't know, and that's what I said to her, and I put my sword down, and I got on my knees. And I saw her decide.\n\nIt broke before it touched me. That hammer blew itself to bits sooner than do it. I got a scar and she got the rest. I've been trying to be worth it for twelve years, and I'll tell you, I don't know what she's been doing."),
    step(ID, 3, "What She's Been Doing", WP, "ferren", "ferren",
         "I did hear one thing. There's talk of a white knight on the roads in the Plaguelands, with no name and no order. She stops people. She asks them what they've done, and if she doesn't like it then there's a duel, and nobody's won one yet.\n\nThey say that she lets you pick up your sword first. She always insists on that.\n\nGo and see who she's been judging. I've got a bad feeling that she's still on that moor.",
         [look(WP, "Follow the white knight's road through the Western Plaguelands: Sorrow Hill, and then Uther's Tomb", [
             (102, 130, 6, "There are eleven graves, all dug by the same hand and dug properly. Each has a sword at the head, and a list pinned to it. \"He left forty men behind him.\" \"She sold poison.\" The last one says, \"He took bread.\""),
             (115, 141, 6, "A candle's burning at the feet of the statue. Somebody's scratched a line into the step, so hard that the knife must have broken. \"I would have done it. I would have done it. I would have done it.\"")])],
         "Don't let her ask you anything while you're tired.",
         "He took bread. Oh, that poor girl.\n\nShe isn't judging them. Don't you see it? She's looking for somebody who'd make it all right that she swung."),
    step(ID, 4, "The Crusade's New Saint", "Hearthglen", "ferren", "aldous",
         "The Scarlets have heard about her too, and they think she's wonderful. They've got the haft. She must have thrown it away, and some pilgrim picked it up. Now Grand Crusader Hale's carrying it about on feast days, and he's telling them all that the Light's done with mercy.\n\nIt'll be on his back when the whole of Hearthglen's turned out in arms. I don't suppose you'd get that hammer mended without it.",
         [boss_down("Grand Crusader Victor Hale", "Hearthglen", "hearthglen", heroic=True), fetch("clwq_valdorien_haft")],
         "I'd come with you, but I promised that I'd never pick up another sword. I've been quite strict about it.",
         "Twelve years of dusting an empty bracket, and here's the haft, and here's the shard, and Ferren's sent me a whole bag of the bits. He'd been out on his hands and knees on that moor every summer. He'd found every single one.\n\nIt won't join. I've tried it. It's still ashamed, I think."),
    step(ID, 5, "Something That Can Forgive", "The Fallen Bluff", "aldous", "aldous",
         "A hammer like that isn't mended with heat. It wants a tear from somebody who had every right to be angry and wasn't. That's what the first one was quenched in.\n\nThere's a spirit on the Fallen Bluff that they call the Mourning Mother. All of her children were taken from her, and she's been twisted into something dreadful, and still she won't curse the ones who did it. She just goes on asking where they are. Set her free, and if she leaves anything behind her then carry it carefully.",
         [boss_down("The Mourning Mother", "The Fallen Bluff"), fetch("clwq_mothers_tear")],
         "Don't be in a hurry to look brave in there. It's all right if it upsets you.",
         "Hold it over the crack. Just let it fall by itself.\n\nWould you look at that. There isn't even a line.\n\nAnd there's a letter come for you, on very good paper. She's heard that somebody's carrying Valdorien. She's at Darrowshire, and she wants to know what you've done."),
    step(ID, 6, "Judgment", EE, "aldous", "ferren",
         "She'll fight you. She won't know how to stop. She'll point that sword at one of you, and she'll tell them to defend themselves, and she means it kindly. It's the last bit of the vow that she's got left.\n\nSo do it. Whoever she points at has got to defend, or have a shield up, and meet her head on. Every time that somebody stands there and takes it, she'll remember a bit more of who she was, and you'll have an opening. If you don't meet her, then God help you.\n\nTake your friends. And when she's down, when she's put her sword on the ground, you'll have that hammer in your hand. You know what it's going to ask you.",
         [fight("clw_white_knight", "Face Ser Isaude Varrane with your party at Darrowshire, in the Eastern Plaguelands")],
         "I'll be here, with a light in the window. Bring her home, if she'll come.",
         "She walked up that path about an hour ago with no armor on. She stood there. She couldn't get a word out.\n\nI said, \"I burned a barn, and you didn't hit me. I'd call that even.\" And I put the kettle on. She's in the garden. She's crying into my beans.\n\nTiber says that the hammer's yours, and Isaude does as well. She told me that it didn't shake when you put it down. It'll mend, and it'll guard, and when there's nothing else for it, it'll strike. But it'll always give you a second to think first. You make sure that you use it."),
]
DROPS = {
    "Grand Crusader Victor Hale": ("clwq_valdorien_haft", "Haft of Valdorien", "It's got a red ribbon tied around it, and somebody's written HOLY on that in ink.", 1.0, "cb_plank"),
    "The Mourning Mother": ("clwq_mothers_tear", "Tear That Holds No Grudge", "It's perfectly clear, and it weighs more than you'd think.", 1.0, "cb_pearl"),
}
CREATURES = {
    "Ser Isaude Varrane": ("humanoid_warrior", 61, 2.4, "sb_yard_enforcer", "boss", "holy", ["Asks What You Did", "Sentence Is Passed", "Twelve Years on the Road"], "The Stroke She Didn't Land"),
}
TUNE = {"Ser Isaude Varrane": (3.0, 2.0)}
FIGHTS = [
    dict(id="clw_white_knight", zone=EE, at=(40, 120), radius=6, level=60, trial="challenge", school="holy", where="Darrowshire", tune={"health": 2.5, "damage": 5.0}, waves=[["Ser Isaude Varrane"]],
         intro="She's waiting in the road in white armor that she's polished down to the bare steel. There's nothing in her face at all. \"I've read your letter,\" says Ser Isaude. \"Pick up your sword.\"",
         won="Her sword's on the ground, with the hilt turned toward you. She's on her knees, and she's shut her eyes. Valdorien's very heavy, and then you lower it, and it isn't. After a long while she looks up.",
         trial_words={"title": "She's pointing at", "nobody": "Nobody yet", "mark_name": "Called Out", "mark": "Ser Isaude levels her sword at {who}. \"You'd better defend yourself,\" she says.", "met": "{who} stands and meets it! Her sword skids off, and for a moment she looks lost.",
                      "missed": "{who} isn't ready, and the blow lands like a falling wall!", "stagger_name": "Remembering"}),
]
