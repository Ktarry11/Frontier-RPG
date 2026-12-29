"""The Stormbringer's: Voltharion. A storm that was let in out of the rain when it was small, by a woman who thought it was a cat."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, who

ID, CLASS, TITLE = "stormbringer", "Stormbringer", "The Storm at the Back Door"
ST, TH, UB, DWE, EH = "The Stormbelt", "The Thunderhead", "The Upper Boughs", "Deadwind East", "Eastern Hillsbrad"
START = {"item_id": "clwq_storm_collar", "name": "Collar, Slightly Singed", "icon": "cb_hide_russet",
         "description": "There's a bell on it, and a brass tag that says PUDDLE. It gives you a shock when you read it."}
PEOPLE = [
    who("mrs_abernathy", "Winifred Abernathy", EH, 104, 108, "human", "female", "human/female/earth_w14", "Wipe your feet, dear. Have you seen a cat? He's gray, and about four miles across."),
    who("corrin_vale", "Stormwarden Corrin Hale", ST, 74, 88, "aetherian", "male", "aetherian/aetherian_m4", "Hold on to the rail. No, the other rail. That one's gone."),
]
FORMS = [
    form("eye_of_it", "Wind", "Voltharion, the Eye of It", "main_hand", "staff", "caster", ("gear_epic_staff_2", .5, 1.0, 1.15), {"intellect": 100, "stamina": 44}, {"spell_power": 246, "crit_chance_spell": 36, "haste": 34},
         lambda g: proc("damage_cast", 15, 5, f"Your damaging spells have a chance to pull you into the eye: you gain {round(44 * g)} Haste Rating for 4 turns, and the target loses 24 Haste Rating.",
                        buff("eye_of_it", "The Eye of It", 4, haste=round(44 * g)), curse("headwind", "Headwind", 4, haste=-24)),
         "It's very quiet in there. You could hear a pin drop, if it wasn't going past at ninety miles an hour."),
    form("white_fork", "Lightning", "Voltharion, the White Fork", "main_hand", "staff", "caster", ("gear_epic_staff_2", .58, 1.3, 1.15), {"intellect": 96, "stamina": 40}, {"spell_power": 250, "crit_chance_spell": 60},
         lambda g: proc("damage_cast", 24, 4, f"Your spell crits have a chance to fork: {round(340 * g)} Nature damage to your target, and up to 3 other enemies take 45% of the spell's damage.",
                        crit_only=True, damage_flat=round(340 * g), school="nature", splash_damage={"pct": .45, "school": "nature", "max_targets": 3}),
         "It hardly ever strikes twice in the same place. It's never been told that it can't."),
    form("bad_weather", "Maelstrom", "Voltharion, a Week of Bad Weather", "main_hand", "staff", "caster", ("gear_epic_staff_2", .66, .8, .95), {"intellect": 102, "stamina": 44}, {"spell_power": 252, "crit_chance_spell": 34, "hit_rating": 22},
         lambda g: proc("damage_cast", 15, 5, "Your damaging spells have a chance to set in for the week: Frost damage over 6 turns equal to 145% of your spell power, and the target takes 4% more damage from everybody while it lasts.",
                        dot("bad_weather", "Set In for the Week", 6, "frost", 1.45), curse("soaked", "Soaked Through", 6, damage_taken_pct=.04)),
         "The washing's been out since Monday. There isn't any washing now."),
]
QUESTS = [
    step(ID, 1, "Puddle", EH, None, "mrs_abernathy",
         "It's a cat's collar. It's also got more lightning in it than you've ever held in one hand, and you've held some.\n\nThe tag's got an address on the back. It's a cottage in Eastern Hillsbrad. It's been let out, this collar, a good many times. The first hole's the size of your thumb, and the last one's had to have a rope tied onto it.",
         [talk("clwq_storm_collar", "Take the collar back to Winifred Abernathy at the Nethander Stead, in Eastern Hillsbrad")], "The bell rings, all by itself, just before it thunders.",
         "Oh, you've found his collar! Is he with you? He's not, is he?\n\nHe came to the back door six years ago. It was a filthy night. He was only little, about so big, all gray and soaking, and he was crying. So I let him in and I put down a saucer. I haven't got very good eyes, dear. I said, \"Well, you're a funny sort of cat.\" He slept on the range.\n\nHe did get big. He took the roof off, last spring, but he was ever so sorry. He'd curl up around the whole house at night and purr. I've not slept since he went. It's too quiet."),
    step(ID, 2, "How Far a Purr Carries", ST, "mrs_abernathy", "corrin_vale",
         "There were some men. They'd got a big brass thing on a cart, and they said they were from the weather. They wanted to know if I'd got a license.\n\nWould you look for him? He doesn't like shouting. He likes fish. My nephew says there's a place in the sky, called the Stormbelt, where they keep them.",
         [look(ST, "Ask around the Rod Forest and the Glass Fields, in the Stormbelt", [
             (118, 50, 6, "There are four hundred iron rods here, and every one of them's a leash. Most of them have got a bit of a storm on the end, a small, sad, gray one going round and round. One rod's been pulled right out of the ground."),
             (42, 52, 6, "There's a mark in the glass like a paw, and it's two hundred feet wide. Beside it there's a dead fish, which somebody's left there. It's been arranged nicely.")])],
         "Take a sardine, dear. Just in case.",
         "Oh, yes, we had him! We had him for about a day.\n\nThe Ascendancy catch wild storms and put them on the rods, to run the mills. It's wrong, and I've written to people. And they brought in this great gray brute, and he wouldn't fight. He just lay down on the rail and cried. All the others stopped working to listen. Then the Inspector turned up.\n\nInspector-General Morvath, that is. He said, \"This one's been made a pet of, and it's soft. I'll soon have that out of it.\" And he took him up to the top."),
    step(ID, 3, "How You Spoil a Storm", UB, "corrin_vale", "mrs_abernathy",
         "You know what a storm is, better than I do. If you're good to one, it'll rain on your beans. If you beat one, well, that's how you get hurricanes.\n\nHe's been moving it from place to place so that I couldn't find it. They were seen in the Upper Boughs, at the Gale. Go and see what he's been doing. And I'd wear a hat, though it won't do you any good.",
         [look(UB, "See what the Inspector-General's been doing at the Gale and the Storm Bough, in the Upper Boughs", [
             (12, 32, 6, "There's a ring burned into the bark, and there are iron pegs in it. Something's been held down here and shouted at. It's bitten the pegs. It hasn't bitten anybody, though it could've."),
             (106, 110, 6, "Here it's bitten somebody. There are nine helmets, and they've all been struck in just the same spot. There's a page out of a notebook. \"Subject no longer answers to the name, which is excellent progress.\"")])],
         "If you call him, and he looks at you, then it's not too late.",
         "He doesn't answer to his name?\n\nHe always came when I called him. I'd stand on the step with the saucer, and he'd come over the hill with all his thunder going, so pleased with himself.\n\nWell, I'm not having that. I don't care how big he's got. I've buried a husband and I've been through two wars, and there's a man up there being unkind to my cat. What do you need, dear? I've got four hundred silver and a rolling pin."),
    step(ID, 4, "A Saucer", "The Ascendant Spire", "mrs_abernathy", "corrin_vale",
         "He'd never come in for anybody but me, and he'd only come to his own dish. It was the blue one. The weather men took it. They said it was evidence.\n\nMy nephew says it'll be with that Exarch Lucan Thessaly, at the top of the Ascendant Spire, because he's the one that signs for things. He'll have all his soldiers out if he hears that you're coming. It's got a chip in it, on the left. Mind you don't cut yourself.",
         [boss_down("Exarch Lucan Thessaly", "The Ascendant Spire", heroic=True), fetch("clwq_blue_saucer")],
         "He's got no business with a lady's crockery.",
         "It's a saucer. You went to the top of the Spire, and you fought your way through all of that lot, for a saucer.\n\nNo, I'm not laughing. Put it down here, by the rail. Do you feel that? The wind's just gone around to the west.\n\nHe can smell it."),
    step(ID, 5, "Something to Hold Him With", "Gallery Zero", "corrin_vale", "mrs_abernathy",
         "It won't be enough by itself. The Inspector's got a leash on him, one of the new ones, and it's hurting him, and he can't hear anything else. You'll need a staff that he'd sooner be in.\n\nI've got some of the wood. It's off a mast that he hit once, in play. But it needs a core that's still, right in the middle, like the eye of a storm. There's a thing called the Hinge, in Gallery Zero. Everything in that place turns, and it doesn't. Get the pin out of it.",
         [boss_down("The Hinge", "Gallery Zero"), fetch("clwq_still_pin")],
         "Hold it upright. It gets annoyed otherwise.",
         "Is that it? It's a lovely bit of wood. I've put some blanket on the end.\n\nWhat's it called? Voltharion, is it? Well, that's what it might say on the staff. His name's Puddle.\n\nI've got my good coat on. The gentleman with the rail's taking us up in his boat. I've never been in the sky, and I'm seventy-nine, and I've packed some sandwiches. You'll all have one, won't you?"),
    step(ID, 6, "Come In Out of the Rain", TH, "mrs_abernathy", "mrs_abernathy",
         "I can see him, you know. I can't see your face very well, but I can see him. He's all along the top of the sky, and he's black, and there's that horrible little man on his neck.\n\nIt'll build up and up. The gentleman says that there are little ones that run in to it and make it worse, and if you put those out, he'll come down a bit. It's the man you've got to stop, dear, him and that leash. Don't be cross with Puddle, he doesn't know that it's you.\n\nI'm going to stand here with the saucer, and I'm going to call.",
         [fight("clw_inspector_general", "Stop Inspector-General Morvath with your party at the Forecourt, in the Thunderhead")],
         "Come on, then, Puddle! Come and see what I've got!",
         "Shh, you'll wake him.\n\nHe's on the range. No, he's not big at all, he's about the same as he was that first night. He came down the sky with his tail between his legs, and he got smaller and smaller, and he put his head right into my hand, and he was shaking. He hasn't stopped purring since. All my plates have come off the shelf.\n\nThe gentleman let the rest of them go, off those rods. There are four hundred of them. I said that they couldn't all come here. But there's a barn.\n\nPuddle wants to go out with you, sometimes, in the staff. He likes you. He'll fetch the wind, or the lightning, or he'll just rain on somebody for a week. But you bring him home before it gets dark, and there'll be a saucer for him, and a cup of tea for you."),
]
DROPS = {
    "Exarch Lucan Thessaly": ("clwq_blue_saucer", "Blue Saucer, With a Chip", "There's a label tied to it that says EXHIBIT NINE.", 1.0, "cb_highborne_silver"),
    "The Hinge": ("clwq_still_pin", "The Pin That Doesn't Turn", "Everything else does, a little, when you're holding it.", 1.0, "cb_brass_fitting"),
}
CREATURES = {
    "Inspector-General Morvath": ("humanoid_caster", 61, 2.3, "ae_storm_caller", "boss", "nature", ["Soon Have That Out of You", "The New Leash", "Excellent Progress"], "Makes Him Do It"),
    "Frightened Little Squall": ("elemental_caster", 60, 1.0, "cs_storm_imp", "caster", "nature", ["Runs to the Big One", "Spits Hail", "Rattles the Windows"], None),
}
TUNE = {"Inspector-General Morvath": (2.6, 2.4)}
FIGHTS = [
    dict(id="clw_inspector_general", zone=TH, at=(92, 24), radius=6, level=60, trial="rising", school="nature", where="the Forecourt", tune={"health": 2.5, "damage": 4.6}, waves=[["Inspector-General Morvath"]], spring="Frightened Little Squall",
         intro="The whole sky's got its ears back. There's a man standing on it in a very clean uniform, with a leash wrapped around his fist. Behind you, somebody's tapping a saucer with a spoon.",
         won="The leash parts, and the sky stands up. It turns its great black head and looks at Inspector-General Morvath for quite some time. Then it hears a spoon on a saucer, and it doesn't care about him anymore.",
         trial_words={"title": "How bad the storm is", "top": "He's got the storm wound up as far as it'll go, and it's screaming!", "spring": "Another little squall runs in to hide under the big one, and the wind gets up!", "falls": "That one's blown itself out, and the wind drops a little. Mrs. Abernathy's still calling."}),
]
