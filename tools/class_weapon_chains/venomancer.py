"""The Venomancer's: Vipraxis. A very old snake, the woman she's bitten every Tuesday for forty years, and a tonic that cures everything."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "venomancer", "Venomancer", "The Snake and the Cure-All"
UB, ET, SS, NC, LG = "Underbough", "Eastern Tirisfal", "Southern Stranglethorn", "Eastern Hillsbrad", "The Long Gutter"
START = {"item_id": "clwq_tonic_bottle", "name": "Bottle of Fairweather's Cure-All", "icon": "cb_blue_vial",
         "description": "It cures everything, it says. It's quite empty, but when you put your finger inside, it licks it."}
PEOPLE = [
    who("ottoline", "Ottoline Marsh", UB, 92, 146, "human", "female", "human/female/earth_w12", "Don't mind her, she only bites on Tuesdays. It's Tuesday, though."),
    who("fairweather", "Hubert Fairweather", NC, 64, 26, "human", "male", "human/male/earth_m22", "Step right up! No, on second thought, don't. Stay where you are, please."),
]
FORMS = [
    form("thick_skin", "Fortitude", "Vipraxis, the Old Thick Skin", "two_hand", "mace_2h", "tank", ("gear_epic_mace_2h_2", .3, 1.1, .95), {"agility": 104, "stamina": 150}, {"defense_rating": 82, "dodge_rating": 76},
         lambda g: proc("damage_taken", 15, 5, f"When you're hit, you've a chance to shed it: a ward absorbs 9% of your maximum health for 3 turns, and you gain {round(900 * g)} armor.",
                        ward("shed_skin", "Shed Skin", 3, .09), buff("thick_skin", "The Old Thick Skin", 3, armor=round(900 * g))),
         "She's had forty of them. This one's her favorite."),
    form("long_grass", "Stalking", "Vipraxis, in the Long Grass", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_2", .22, 1.1, 1.05), {"agility": 152, "stamina": 66}, {"crit_chance_physical": 74, "hit_rating": 42},
         lambda g: proc("crit", 21, 4, "Your critical strikes have a chance to have been a bite: Nature damage over 5 turns equal to 95% of your attack power, and the target loses 26 Haste Rating.",
                        dot("in_the_grass", "Bitten", 5, "nature", .95, attack=True), curse("going_numb", "Going Numb", 5, haste=-26)),
         "You heard a rustle, and you thought that it was the wind."),
    form("single_fang", "Venom", "Vipraxis, the Single Fang", "main_hand", "dagger", "ranged_dps", ("gear_epic_dagger_1", .3, 1.2, 1.1), {"agility": 44, "intellect": 30, "stamina": 18}, {"crit_chance_physical": 22, "spell_power": 46},
         lambda g: proc("damage_cast", 16, 5, "Your damaging spells have a chance to use the Fang: Nature damage over 6 turns equal to 140% of your spell power, and the target takes 4% more damage from everybody while it lasts.",
                        dot("single_fang", "The Single Fang", 6, "nature", 1.4), curse("venom_sick", "Venom-Sick", 6, damage_taken_pct=.04)),
         "She lost the other one on a tax collector."),
    form("tuesday_dose", "Vizier", "Vipraxis, the Tuesday Dose", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_3", .3, 1.0, 1.1), {"intellect": 40, "spirit": 28, "stamina": 18}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, f"Your heals have a chance to give the Tuesday Dose: the ally's healed over 5 turns for 125% of your healing power, and you gain {round(40 * g)} Spirit for 4 turns.",
                        hot("tuesday_dose", "The Tuesday Dose", 5, 1.25), buff("tuesday", "It's Tuesday", 4, spirit=round(40 * g))),
         "It's the dose that makes the poison. She's very careful about the dose."),
]
QUESTS = [
    step(ID, 1, "It Licks You", UB, None, "ottoline",
         "You've tasted most things that'll kill you, and quite a few that nearly did. You wipe a finger around the inside of the bottle and you put it on your tongue.\n\nIt isn't poison, that's the odd part. It's hungry, though. It goes looking for whatever's wrong with you, and it eats it, and it goes on looking.\n\nThere's only one person who'd know what that is. Every venomancer alive has got an antidote with her handwriting on the label.",
         [talk("clwq_tonic_bottle", "Take the bottle to Ottoline Marsh at Taproot, in Underbough")], "You check your tongue in a mirror. It's all still there.",
         "Put it on the table. No, not near her. Vipraxis, leave it.\n\nThis is Vipraxis. She's a hundred and six. I've been bitten by her every Tuesday since I was a girl. She bites me, I get a bit poorly, I get better, and then what's in my blood goes into little bottles. That's all that an antidote is. It's somebody who's been through it already.\n\nThat stuff there's the other way about. It's never been through anything. I know that label, too. He came here last year with a cart, and he asked me for the recipe. I told him the recipe was forty years."),
    step(ID, 2, "Satisfied Customers", ET, "ottoline", "fairweather",
         "Go and see how his customers are getting on. He sold a wagonload up in Tirisfal, by Brightwater Lake.\n\nThen find him. His name's Hubert Fairweather. He's not a bad man, he's only lazy. The last I heard, he was at Tarren Mill, and he'd stopped selling it. He was trying to buy it back.",
         [look(ET, "Look in on Fairweather's customers around Brightwater Lake and the Crusader's Outpost, in Eastern Tirisfal", [
             (18, 48, 6, "There's a farmer sitting on his step. He had a bad knee, and it cured it. Then it cured his cough. Then it cured him of being tired, and being sad, and liking things. He's in excellent health. He doesn't blink."),
             (48, 76, 6, "There's a cot here with the blankets folded. \"It cured the baby of crying,\" says a woman at the window. She says it perfectly calmly, and there's something green moving behind her teeth.")])],
         "Don't shake anybody's hand.",
         "I only wanted it to work! I'd sold colored water for twenty years, and I thought that it'd be nice, just for once.\n\nI went to a woman in the marsh, and she sent me off with a flea in my ear. And on the way home there was this pool. There'd been a sick deer lying by it, and it got up, and it was fine! So I filled a barrel.\n\nIt was asleep, I suppose. I've been going around with a spoon, waking it up. I've had nine hundred customers, and they've all started walking. They don't say where. They're all smiling."),
    step(ID, 3, "The Pool", SS, "fairweather", "ottoline",
         "It was in Stranglethorn, right down at the Cape. There were some old troll stones around it. I thought they looked cheerful.\n\nWill you go and read them? I can't read troll. I ought to have thought of that before I put my face on the label.",
         [look(SS, "Find the pool by Zul'Kundaraz, in Southern Stranglethorn", [
             (132, 64, 6, "The pool's empty. It got up and it left, and it took the frogs. There are nine stones around it, and each one's got a picture of somebody getting better, and better, and better. The last stone's only got a smile on it."),
             (138, 70, 6, "There's a tenth stone, face down, a good way off. It's got a snake on it, wound around a green thing with a hundred mouths, and it's got its tail in its own teeth, and it's pulling tight.")])],
         "I'd be ever so grateful if you didn't drink any.",
         "It's a snake? Well, look at you, you old madam. You never said.\n\nShe's older than I thought, then. I'd always counted from when I met her. It was she who put it to sleep, and I'll bet you that she stayed close by, to keep an eye on it, and then along came a girl with a jar.\n\nIt eats whatever's wrong with you, do you see? So she gave it something that's all wrong, from one end to the other, and it's never managed to finish it. She can do it again. She'll need a good stiff back. She's a hundred and six."),
    step(ID, 4, "Something to Lean On", "The Barrow Dens", "ottoline", "ottoline",
         "She'll hold herself out straight for you, if I ask her nicely. She's done it for a bet. But she'll need a splint down the middle, and it can't be wood, she'd only get bored and swallow it.\n\nThere's a nurse down in the Barrow Dens. She goes around the beds at night. She's got a rod that she takes temperatures with, and there's nothing it's ever touched that's got worse. When all of her patients are stirring, that's when she's got it out. You can tell her that I said it was a professional loan.",
         [boss_down("The Night Nurse", "The Barrow Dens", heroic=True), fetch("clwq_nurses_rod")],
         "Don't let her tuck you in.",
         "That's it, darling, up you go. There, doesn't she look smart?\n\nShe can do it four ways. She can be good and thick, or she can lie low, or she can be all tooth. And she'll do you a Tuesday, if you're poorly.\n\nShe's only got the one fang left, though, and it's gone blunt. It's my fault. I've got very hard skin these days."),
    step(ID, 5, "A Second Opinion", "The Underforge of the First House", "ottoline", "fairweather",
         "Corvane the Grafted's the name that you want, in the Underforge. He's sewn so many other people onto himself that he's never sure who's going to wake up. He ought to have died of it a hundred times. He hasn't, because he's got a gland in him, somewhere on the left, that makes a venom that keeps all of the rest of them from fighting.\n\nShe can fill up her fang from that. It'd be a kindness, really. I expect that some of them would like to go.\n\nAnd then get that Hubert. He's going to help us.",
         [boss_down("Corvane the Grafted", "The Underforge of the First House"), fetch("clwq_grafted_gland")],
         "It's on the left. It's the one that's whistling.",
         "She bit me! She came right off your arm, and she bit me!\n\nI feel dreadful. I feel awful. Oh, I feel sorry about nearly everything I've ever done. What was in that?\n\nMiss Marsh says it's Tuesday. She says that I'm to have one every week, and in forty years I'll be some use to somebody.\n\nThey've stopped walking, my customers. They're all in the Long Gutter, at the Dipping Yard, and they're standing in a ring, and they're sort of pouring."),
    step(ID, 6, "Fairweather's Cure-All", LG, "fairweather", "ottoline",
         "It's nearly all in one piece now. It's got a hundred mouths, and they're smiling, and I'm afraid some of them have got my mustache.\n\nIt'll have a couple of the poor souls by it. Whenever it's hurt it'll swallow one, and it'll be right as rain again, that's how it works. So don't leave it any! Get them away from it, knock them down if you've got to, they'll wake up with a headache. And when it reaches for one, and there's nobody there, well, it'll have to start on itself.\n\nI'm going to stand here and shout that I'd like to offer everybody a refund.",
         [fight("clw_cure_all", "Finish the Cure-All with your party at the Dipping Yard, in the Long Gutter")],
         "I'm keeping the hat. I've earned the hat.",
         "She's asleep, because she's had it for her tea. Look at the size of her! I'd give her a month.\n\nThey're all right, the most of them. That farmer's got his knee back, and he's never been so pleased to have a bad knee in his life. He was limping up and down the lane, showing people. And there's a baby in Tirisfal that's been yelling for two days solid, and nobody's let them put it down.\n\nHubert's washing bottles. He cries every Tuesday, but he's getting less of a fever with it.\n\nShe'll want to go with you, when she wakes up. She's got a taste for it. I've had her for forty years, and I'd thought that I was looking after her. You bring her back on Mondays, in good time. And you mind your fingers."),
]
DROPS = {
    "The Night Nurse": ("clwq_nurses_rod", "The Night Nurse's Rod", "It says that you're a little warm. It thinks you ought to have a lie-down.", 1.0, "cb_brass_tube"),
    "Corvane the Grafted": ("clwq_grafted_gland", "The Bit That Kept the Peace", "It's still whistling, and it's quite a cheerful tune.", 1.0, "cb_sealed_jar"),
}
CREATURES = {
    "Fairweather's Cure-All": ("elemental_bruiser", 61, 2.5, "mar_boss_noxxion", "boss", "nature", ["Feeling Better Already", "Hundred Smiles", "Licks It Better"], "Doctor's Not Needed"),
    "Satisfied Customer": ("humanoid_warrior", 60, 1.1, "human_militia", "warrior", "nature", ["In Excellent Health", "Shakes Your Hand Off", "Hasn't Blinked Since Spring"], None),
    "Repeat Customer": ("humanoid_caster", 60, 1.1, "bandit_human_3", "caster", "nature", ["Tells You About It", "Another Spoonful", "Green Behind the Teeth"], None),
}
TUNE = {"Fairweather's Cure-All": (2.4, 2.4)}
FIGHTS = [
    dict(id="clw_cure_all", zone=LG, at=(48, 44), radius=6, level=60, trial="feast", where="the Dipping Yard", tune={"health": 2.2, "damage": 4.8}, waves=[["Fairweather's Cure-All"]], plates=["Satisfied Customer", "Repeat Customer"],
         intro="It heaps itself up out of the drains, green and shining, and every mouth on it's got the same nice smile. \"You look tired,\" it says, very kindly, with all of them. On your arm, somebody who's a hundred and six opens one eye.",
         won="It's run out of things to make better. It starts on its own hand, and it finds that there's something wrong with that, and something wrong with the arm. And then there's a snake around it, twice, with her tail in her teeth, and she's pulling tight.",
         trial_words={"title": "Until it needs a dose", "eats": "It swallows {who} with a hundred smiles, and all its cuts close up!", "hungry": "It reaches for somebody, and there's nobody there. It takes a bite out of itself, and it doesn't agree with it at all!", "rage_name": "Never Felt Better"}),
]
