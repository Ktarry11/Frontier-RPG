"""The Druid's: Verdanor. Gaia's a bear who stands in front and argues with everybody who hits too early, and Rarien's the healer who stands behind him and whispers. (Kyle, 29
Dec 2026: "Gaia would hate stamina stackers and fight constantly with dps. You can imagine me as a resto druid what I'd constantly whisper at him".) They went in at a door,
and somebody shut it, and the two young ones that they'd raised are tearing the woods apart looking for them."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, kill, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "druid", "Druid", "Rarien and Gaia's Garden"
NF, SW, HE, TC, EC, SF = "North Felwood", "Stonetalon West", "Hinterlands East", "The Twin Colossals", "Eastern Plaguelands West", "South Felwood"
START = {"item_id": "clwq_split_acorn", "name": "Split Acorn", "icon": "cb_living_seed",
         "description": "It's as big as your fist, and there are two shoots coming out of it. One of them's oak. You've never seen the other."}
PEOPLE = [
    who("ysmere", "Keeper Ysmere", NF, 98, 38, "night_elf", "female", "night_elf/night_elf_5", "Walk on the roots, if you would, and not on the moss. The moss has had a hard year."),
    who("maren", "Maren Oyelaran", SW, 112, 84, "human", "female", "human/female/earth_w9", "I'm so sorry, one moment, I'm just measuring a very big tree."),
    {k: v for k, v in who("rarien", "Rarien", HE, 95, 33, "night_elf", "male", "", "Don't mind the shouting. There's a warlock over there who started early.").items() if k != "art_dir"} | {
        "prop": "assets/forms/tree_of_life_down.png", "sprite_scale": 1.6, "appears_after": ["ready:clw_druid_7"]},
    {k: v for k, v in who("gaia", "Gaia", HE, 91, 32, "night_elf", "male", "", "They'd be home by now if they'd only let me hit it twice first.").items() if k != "art_dir"} | {
        "prop": "assets/forms/dire_bear_down.png", "sprite_scale": 1.5, "appears_after": ["ready:clw_druid_7"]},
]
FORMS = [
    form("elder_bear", "Feral (Bear)", "Verdanor, the Elder Bear", "two_hand", "staff", "tank", ("gear_epic_staff_of_the_kept_light", .1, .9, .95), {"agility": 84, "stamina": 36}, {"dodge_rating": 34, "defense_rating": 24},
         lambda g: proc("damage_taken", 13, 6, f"When you're hit, you have a chance to call on Gaia's Might: you gain {round(1100 * g)} armor and {round(70 * g)} Agility for 3 turns, and a ward that absorbs 7% of your maximum health.",
                        buff("gaias_might", "Gaia's Might", 3, armor=round(1100 * g), agility=round(70 * g)), ward("gaias_ward", "Gaia's Might", 3, .07)),
         "No one likes a stamina stacker."),
    form("moonlit_fang", "Feral (Cat)", "Verdanor, the Moonlit Fang", "two_hand", "staff", "melee_dps", ("gear_epic_staff_of_the_kept_light", .7, 1.0, .9), {"agility": 72, "stamina": 28}, {"attack_power": 70, "crit_chance_physical": 40},
         lambda g: proc("crit", 20, 4, f"Your critical strikes have a chance to open the Moonlit Fang: the target bleeds for Physical damage over 5 turns equal to 75% of your attack power, and you gain {round(48 * g)} Agility for 3 turns.",
                        dot("moonlit_fang", "The Moonlit Fang", 5, "physical", .75, attack=True), buff("fang_grace", "Moonlit Grace", 3, agility=round(48 * g))),
         "Nothing in the forest heard it coming, and the forest was listening."),
    form("falling_star", "Balance", "Verdanor, the Falling Star", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_kept_light", .6, 1.0, 1.15), {"intellect": 98, "stamina": 42}, {"spell_power": 250, "crit_chance_spell": 40, "haste": 30},
         lambda g: proc("damage_cast", 15, 5, f"Your damaging spells have a chance to bring down a Falling Star: {round(240 * g)} Arcane damage, and the target takes 4% more damage from everybody for 3 turns.",
                        curse("starstruck", "Starstruck", 3, damage_taken_pct=.04), damage_flat=round(240 * g), school="arcane"),
         "One of the leaves is always lit, and it's never the same one."),
    form("first_bloom", "Restoration", "Verdanor, the First Bloom", "main_hand", "staff", "healer", ("gear_epic_staff_of_the_kept_light", .32, 1.1, 1.05), {"intellect": 78, "spirit": 66, "stamina": 30}, {"healing_power": 286},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to grant Rarien's Reprieve: healing over 4 turns equal to 110% of your healing power, and a ward that absorbs 5% of the ally's maximum health.",
                        hot("rariens_reprieve", "Rarien's Reprieve", 4, 1.1), ward("rariens_shade", "Rarien's Shade", 3, .05, healed=True)),
         "Stop fighting and just pull already."),
]
QUESTS = [
    step(ID, 1, "Two Shoots", NF, None, "ysmere",
         "It's an acorn, more or less. It's split down the middle, and there are two different trees trying to come out of it. One's an Ashenvale oak. You've got no idea what the other one is, and you know every tree in Kalimdor.\n\nThey're growing around each other, and they aren't fighting over it. There's a keeper at Talonbranch Glade, in Felwood, who looks after the odd ones.",
         [talk("clwq_split_acorn", "Take the split acorn to Keeper Ysmere at Talonbranch Glade, in North Felwood")], "You put some wet moss around it, and both shoots lean toward your hand.",
         "They did it. Those two stubborn old fools, they really did it.\n\nThis is from Rarien and Gaia's garden. Gaia's a bear, most of the time. He stands in front. Rarien's a healer, and he stands behind him and keeps him alive, and he's got opinions about it. You could always hear the pair of them coming for a mile before you saw them.\n\nWhen the worlds came together, half of the forests on the seam died of the shock. Everybody else argued about whose trees they were. Those two took a seed from each side, and they went off to find out if they'd share a pot. I haven't had a letter since the spring."),
    step(ID, 2, "Very Tall Strangers", SW, "ysmere", "maren",
         "The other shoot's from Earth, and I don't know the name of it. There's an Earthborn woman on the Sequoia Slopes, in Stonetalon, who studies them, and Rarien wrote about her. He said that she talked to the trees and wouldn't admit it.\n\nGo and see her, and look at the big ones on the way up. Gaia told me once that they were the only things from that entire world with any idea of how to hold their ground.",
         [look(SW, "Look at the great trees on the Sequoia Slopes, in Stonetalon West", [
             (110, 78, 6, "You have to lean back so far that you nearly fall over. It was old when your people were planting their first gardens, and it had never heard of you. You put your hand on the bark. It's warm, and it seems to be thinking about it."),
             (95, 96, 6, "Somebody's hung a small wooden bear and a small wooden stag on a low branch, side by side. They've been carved with claws, and then somebody with a good deal more patience has gone over them with a knife.")])],
         "Be kind to them. They've come a long way.",
         "That's a sequoia! That's a giant sequoia, and that's an oak, and they're, hang on, they're sharing a root. I'm going to have to sit down.\n\nYou know Rarien and Gaia? They camped here for a month. There were three hunters staying as well, and they would keep on shooting things before Gaia had got to them, and he'd stand there and roar at them for an hour. And Rarien would lean over and whisper something in his ear, always the same thing, and off he'd go. I never did hear what it was.\n\nThey had two youngsters along, a stag and a bear cub. They'd raised them by hand."),
    step(ID, 3, "The Door at Seradane", HE, "maren", "maren",
         "They told me where the garden was going to be. They'd picked a place called Seradane, in the Hinterlands, because it's near a doorway into some sort of dream, and Rarien thought that the roots could use it. Gaia thought that it was a terrible idea. They were still discussing it when they went over the hill.\n\nI'm worried about them. The trees here have been dropping their cones all week, and they only do that for a fire. Would you go and look? I'd come myself, but I'm holding this one up. I know how that sounds.",
         [look(HE, "Find the garden at Seradane, in Hinterlands East", [
             (95, 40, 6, "It was beautiful. You can see that it was. There's a ring of young trees, oak and sequoia by turns, and something's gone through all of them at the height of a stag's antlers."),
             (102, 34, 6, "The ground's been torn up in long furrows, four at a time. A bear did that, and he's gone over the same place again and again, as if he'd lost something under there."),
             (97, 30, 6, "There are two sets of tracks here. The big ones are a bear's, and he was in front. The small ones are right behind him, close enough to tread on his heels. They go up to the doorway together, and they don't come out again. There's a hole in the ground beside it, where a staff was planted to hold the door.")])],
         "If you find them, tell Gaia that he still owes me for the tent.",
         "They went in, and somebody took the staff out from behind them. Then they're stuck. They're only stuck!\n\nBut that was months ago, and nobody's told the youngsters. They'll have come home one day, and there wasn't anybody there. They're only children, you know. They're just very, very large."),
    step(ID, 4, "The Stag in the North", SF, "maren", "ysmere",
         "I've been writing down what people tell me. The stag's been seen in Felwood, going from one dead glade to the next and calling. Wherever he goes, everything grows, and it doesn't stop growing. There's a village with a tree through every roof. And wherever the bear's been, there's a hole in the ground.\n\nThey never go to the same place. I think that each of them blames the other one. Go and tell Ysmere. She'll know what they're called.",
         [look(SF, "Follow the stag through South Felwood: Hollowbark Glade, and then the Ruins of Constellas", [
             (36, 146, 7, "It was a blighted glade a week ago, and now you can't get into it for roses. They've got thorns as long as your finger. Somewhere in the middle of it something's calling, two notes, very high, and then it waits for an answer."),
             (37, 100, 7, "He's standing on the broken arch, as tall as a house, with whole trees in his antlers. He looks right at you, and you can see that for a second he thinks you're somebody else. And then he can see that you aren't.")]),
          kill("Greywood Nightsaber", 6, SF)],
         "Take care of yourself. I don't think that he'd mean to hurt you.",
         "The stag's called Haelorn. And the bear's name is Bramble, because Gaia let him pick.\n\nThey've had them from the day that they were born, one from our side of the seam and one from theirs. They used to sleep in a heap. If they've gone wild, then it's because they think they've been left, and there's no root in the world that cures that. There are only two voices that they've ever listened to, and both of them are on the wrong side of a door."),
    step(ID, 5, "The Staff in the Door", "Dire Maul: The Warpwood Quarter", "ysmere", "ysmere",
         "The staff's called Verdanor. They grew it out of the garden's first branch, so it's got the pair of them in it, and nobody else could have held that door open. The young ones would know it anywhere.\n\nThere's a satyr in Dire Maul who collects living wood and breaks it, and he'd give a great deal for a piece of that. When the whole quarter's awake he brings his best pieces out to show them off. Take it back from him.",
         [boss_down("Alzzin the Wildshaper", "Dire Maul: The Warpwood Quarter", "dire_maul:_the_warpwood_quarter", heroic=True), fetch("clwq_verdanor_heartwood")],
         "If it flinches when you pick it up, then sing to it. It doesn't matter what.",
         "He's hurt it. Look, here, all the way along. He's tried to make it be only the one thing, or only the other.\n\nIt wouldn't do it. Of course it wouldn't. It's got Gaia in it, and he's never done a single thing that he was told."),
    step(ID, 6, "The Best Hands in Mulgore", "The Fallen Bluff", "ysmere", "ysmere",
         "It needs to be planted in something that remembers what growing is for. There's ground like that on Thunder Bluff. The tauren buried their mothers in it for a hundred generations. Something's got its roots in there now, and it's called the Unbloomed, and she used to be a druid.\n\nHer name's Neyani. Rarien told me that she had the best hands he'd ever seen, and he didn't say that lightly, because he thought that his own were pretty good. Let her put it down, whatever she's carrying, and bring me the earth from where she was standing.",
         [boss_down("Neyani Gloomwalker, the Unbloomed", "The Fallen Bluff"), fetch("clwq_mothers_earth")],
         "Tell her that somebody's going to look after the garden. She'd want to know that.",
         "It's still warm, and it smells of rain.\n\nStand back a little. There, do you see? It's putting out leaves, oak on the one side and that enormous stranger on the other. And listen, if you put your ear right up to it. That's somebody arguing!\n\nWe'll have to be quick. A runner's just come. Haelorn and Bramble are both at Seradane, on the same night, for the first time since the door shut."),
    step(ID, 7, "The Garden's Children", HE, "ysmere", "rarien",
         "They'll kill each other. They're standing on either side of that door, and each of them thinks that the other one drove the old men away.\n\nYou can't take sides. If you favor one, then the other will go mad with it. And if one of them falls and the other's left standing, then it'll drag the first one up again, because it can't bear to be left. Wear them down together, as evenly as you can. When they've got nothing left to fight with, and not before, put the staff back in the ground.\n\nTake everybody with you. They're only children, but they're the size of a church.",
         [fight("clw_gardens_children", "Calm Haelorn and Bramble at Seradane, in Hinterlands East")],
         "Don't be angry with them. I know that it'll be hard not to be.",
         "It's been nine months? We thought that it was Tuesday.\n\nI'm called Rarien. And that's Gaia, under those two. Don't worry, he's telling them that they should've held their ground and kept their heads down, and he's crying, so I'd give him a minute.\n\nWe'd have been back sooner, but there were things in the way in there, and he wouldn't go at them. He said that everybody was hitting too early. There wasn't anybody else there! It was only me! So I told him what I always tell him.\n\nYou'd better keep Verdanor. No, really, keep it. It's had enough of holding doors, and so have we. The bear in it belongs to Gaia, and he doesn't care for people who hide behind a big pile of Stamina, so learn to dodge. The rest of it's for whatever you feel like being. And there's my part. That one's for when you're standing behind somebody exactly like him."),
]
DROPS = {
    "Alzzin the Wildshaper": ("clwq_verdanor_heartwood", "Wounded Verdanor", "There are claw marks along it, and it's trying to grow over them.", 1.0, "cb_plank"),
    "Neyani Gloomwalker, the Unbloomed": ("clwq_mothers_earth", "Handful of the Mothers' Earth", "Something small and green's already coming up in it.", 1.0, "cb_ash_pouch"),
}
CREATURES = {
    "Haelorn, the Grieving Stag": ("beast_large", 61, 2.2, "ps_giant_elk", "boss", "nature", ["Antlers Full of Trees", "Creeping Rose", "Calls for Him Again"], "Lowers His Whole Head"),
    "Bramble, Who Can't Find Him": ("beast_large", 61, 2.2, "th_root_bear", "boss", "physical", ["Digs Through You", "Furrowed Hide", "Roars at Nobody"], "Both Paws Down"),
}
TUNE = {"Haelorn, the Grieving Stag": (1.6, 2.7), "Bramble, Who Can't Find Him": (1.6, 2.7)}
FIGHTS = [
    dict(id="clw_gardens_children", zone=HE, at=(97, 36), radius=6, level=60, trial="twins", where="the garden at Seradane", tune={"health": 2.5, "damage": 5.6}, waves=[["Haelorn, the Grieving Stag"]], twin="Bramble, Who Can't Find Him",
         intro="They're on either side of a doorway with nothing in it. The stag's got his head down, and the bear's up on his hind legs, and neither of them has noticed that they're both crying.",
         won="You put the staff back in the ground, and the door opens. There's a great deal of roaring coming out of it, about somebody hitting too early, and then a quiet, tired voice says, \"Stop fighting and just pull already.\" The bear's ears go up. The stag's already running.",
         trial_words={"title": "Which of them's worse hurt", "left": "Bramble", "even": "Even", "right": "Haelorn", "apart_name": "Seeing Red", "apart": "{who} can see that the other one's losing, and goes wild!",
                      "down": "{who} goes down. The other one won't leave it like that. Bring them both down, quickly!", "back": "{who} is dragged up onto shaking legs!"}),
]
