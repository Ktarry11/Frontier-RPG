"""The World Below the World's quests, talks and scripted fights (docs/world_below_brief.md). Read by tools/under_data.py. About half of them have something to kill or gather in them.

HOW IT GOES. You learn to look down. The lights are people, and they're going out along the gold road, one after another. You find out what's doing it, and what it was, and that it's cold. You follow the stolen fires to the well where they're kept. Then
there's everybody else who was let go, and they never did anybody any harm, and they've got nowhere to sit.
"""
from tools import handbuilt_home_under as TW
from tools.build_durotar_quests import fetch, kill
from tools.dustwallow_quests import ask, stand, steps
from tools.levelling_zone import Q
from tools.shattered_reaches_quests import boss

R, M, D, H = "world_below_the_world", "well_of_embers", "deepest_well", "kodo_road"
(ZAINAB, GIDEON, HURGAN, ISHAAN, IMOGEN, KESJIN, DROGA, CORNELIUS, SAHKODA, TAMSIN, OYELARAN) = ("wbw_innkeeper", "wbw_shop", "wbw_smith", "wbw_mayor", "wbw_stars", "wbw_troll", "wbw_orc", "wbw_undead", "wbw_tauren", "wbw_runner", "wbw_widow")
ROSALIND, NOKOMA, WENDELL, UGHRA, ANNIKA = "wbw_windows", "wbw_herd", "wbw_broken", "wbw_thorn", "wbw_gulf"
AT = TW.SPOTS

STARTER_DROPS = {"Soldier, Let Go": [("wbwq_tag", "Soldier's Tag", "There's a name on it, and a street in the Crossroads. It's been worn on the inside of the shirt.", 0.12)]}
STARTER_IDS = {"wbwq_tag": "wbw_the_name_on_the_tag"}
FETCH_DROPS = {
    "One Who Puts Them Out": [("wbwq_ember", "Ember, Still Going", "It's no bigger than a pea, and it's warm right through your glove.")],
    "Thunder Lizard, Other Side": [("wbwq_spark", "Spark Gland", "It's cold to the touch, and it makes the hairs stand up on your arm.")],
    "Hyena, Other Side": [("wbwq_pelt", "Thick Blue Pelt", "It's a good deal warmer than it looks.")],
    "Thornweaver, Let Go": [("wbwq_thorn", "Speaking Thorn", "It's as long as your hand, and there are marks burned in it in rows.")],
}
CALLED = {"Hyena, Other Side": "hyena", "Raptor, Other Side": "raptor", "Vulture, Walking": "vulture", "Scorpion Under the Stone": "scorpion", "Kodo, Other Side": "kodo", "Thunder Lizard, Other Side": "thunder lizard", "Crocolisk at the Window": "crocolisk", "Bristleback, Let Go": "boar-men", "Thornweaver, Let Go": "thornweaver",
          "Soldier, Let Go": "soldier", "Kolkar, Let Go": "Kolkar", "One Who Puts Them Out": "puts them out", "The White Kodo": "white", "Second Shadow": "shadow", "The Roc That Flies Down": "roc", "The Hand Over the Fire": "Hand", "Sergeant Ruk, Still at His Post": "Ruk", "The Two Who Fell Together": "spiders", "What Eats the Lamps": "eats the lamps",
          "The Khan Underfoot": "khan", "Old Slow Water": "slow water", "The One at the Back": "at the back", "Blind Crocolisk": "crocolisk", "Follower of the Herd": "hyena"}

FIGHTS = {
    "wbw_the_gold_road": dict(zone=TW.NAME, at=AT["gold_a"], radius=6, level=39, waves=[["One Who Puts Them Out", "One Who Puts Them Out"], ["Kolkar, Let Go", "One Who Puts Them Out", "One Who Puts Them Out"], ["Kolkar, Let Go", "One Who Puts Them Out", "Kolkar, Let Go", "One Who Puts Them Out"]], where="the first bend of the gold road",
                              intro="Captain Droga's put a spear in the ground at each side of the road. \"This one's the Hendry camp,\" she says, and she points at the star between your boots. \"There are six of them, and a baby.\"\n\nIt's very quiet. Then the next star along goes out, and there's something standing on it, and it's looking at yours.",
                              between=["It isn't trying to hurt you. It keeps on looking past you, at the light. It holds out its hands to it, the way that you would.", "The ground's shaking. There are riders coming down the road, and there's no sound of hooves at all. \"Hold here,\" says the Captain. \"I don't care what else you do. You hold *here*.\""],
                              won="It's still burning. You get down on your knees to look. There's a kettle on it now, and somebody's stirring something.\n\nCaptain Droga sits down on the road. She takes off her helmet.\n\n\"They'll never know,\" she says. \"That's how you can tell that you've done it right.\""),
    "wbw_nobody_at_it": dict(zone=TW.NAME, at=AT["cluster"], radius=6, level=40, waves=[["Hyena, Other Side", "Raptor, Other Side", "Hyena, Other Side"], ["Vulture, Walking", "Hyena, Other Side", "Raptor, Other Side", "Vulture, Walking"], ["Kodo, Other Side", "Raptor, Other Side", "Kodo, Other Side"]], where="the brightest place at the Other Crossroads",
                             intro="They've lit it. You can feel it come up through the ground, all at once, like a door being opened. It's as wide as a house, and it's burning just outside the Crossroads' south wall, and there's nobody sitting at it.\n\nThey're coming in from the dark. There are hundreds of them, soldiers, and boar-men, and Kolkar, and they're walking next to each other. And everything that hunts out there has smelled them moving, and it's coming in behind.",
                             between=["An old man in a torn tabard gets to the edge of the light, and he stops. He doesn't seem to be sure that he's allowed. Mother Oyelaran gets up, and she takes him by the elbow, and she finds him a place.", "They sit down, a row at a time. They hold their hands out. Nobody's touching it. They only want to be near it."],
                             won="Nobody's making a sound. They're all sitting down.\n\nIt goes on for a long time. Then one of them, at the front, lies back and shuts his eyes, and he's gone. There's only the light where he was. Then there's another.\n\n\"There,\" says Cornelius Ashdown. He's looking at somebody in the third row. \"There he is. Look at that. He's kept his hat.\""),
}

TOPICS = {
    "wbw_the_other_one": {
        "who": ("\"Who are they?\"", "I'd call it a tenant. It moves in when you do. It learns to walk when you learn to walk, and it hasn't got any say in where you go.\n\nI've had a good many people ask me if it's them. It's not. It's the one who's been holding you up."),
        "after": ("\"What happens when somebody dies?\"", "The one up there stops, and the one down here takes another step. There's nothing at the end of its boots. I've seen it happen. It stands there, and it looks very surprised.\n\nThen it'll wander about for a day or so, and it lies down, and that's all. It's never been any trouble. I've closed a file on nine thousand of them.\n\nWe've had more than that since the fighting started. They came all in one week. They got up in heaps."),
        "cold": ("\"Why are they putting the stars out?\"", "They're cold! I don't believe that anybody had ever thought of it. They've stood with their feet against somebody warm, all of their lives, and now they haven't got one.\n\nI don't feel it myself, so I'm slow at that kind of thing. I'd got it down in my notes as malice. Then I saw one of them do it. It had its eyes shut. It looked like a man getting into a bath."),
    },
    "wbw_five_fires_along": {
        "son": ("\"What's he like?\"", "He's twenty-six. He's got big feet, he's always had them, I know his walk from a mile off. He hums. He's frightened of the dark, and he took the west watch so that nobody'd find out.\n\nHe thinks that I don't know."),
        "tell": ("\"Will you tell him that you're here?\"", "He'd want to come and get me. He'd be down that well by breakfast, and then there'd be nobody on the hill.\n\nHe puts his hand on the ground sometimes, when it's late. I don't think he knows why he does it. I put mine up."),
        "out": ("\"What will you do if it goes out?\"", "I've got a poker.\n\nDon't you laugh at me. I buried his father, and I buried two girls. I've sat on that star for a hundred and nine nights. If there's something coming along that road that wants it, then it's going to have to ask me to move."),
    },
}

QUESTS = [
    Q("wbw_look_down", "Look Down", ISHAAN, "Watcher's", 37, 38,
      "You've just climbed down a well, and you've come up out of one, and you're wondering which way's up. It's all right. I was sick in a bucket. Stand still for a minute, and don't look for the sky, there isn't one. Look at your feet. "
      "Those are fires. Every one's got somebody sitting at it, straight under your boots, with their feet toward yours. I keep the count. It's all I'm for. You'll have to learn to walk about down here before you're any use to me, and there's plenty that hunts by the light. The hyenas lie up round the small camps, and they wait for one of us to come and look at it. The raptors don't wait. I'd like there to be fewer of them on the road to the well, since it's the only road that we've got, and you look as if you can manage a hyena.",
      [kill("Hyena, Other Side", 7, zone=R), kill("Raptor, Other Side", 5, zone=R)],
      "They're the same as the ones that you know. They'll come at you from the side that you're not used to, that's all.",
      "You've got your feet now. It takes most people a week.\n\nI'll tell you what I didn't want to tell you when you'd only just got here. Four hundred of them have gone out since the first of the month. It's not weather, and it's not because they've moved camp.\n\nI'd like you to talk to Tamsin.",
      R, nxt="wbw_one_and_one_and_one"),
    Q("wbw_one_and_one_and_one", "One, and One, and One", TAMSIN, "Road-Runner's", 37, 38,
      "I was past the second bend. I've done that road four hundred times, I could do it asleep. I keep my eyes on it, it's so bright, and you can see the wagons going by underneath you. And it went out. It didn't all go at once. There was one a long way off, and then a nearer one. "
      "I stood there. I couldn't make my legs go. It stopped when it got to the bend, and I don't know why it did. I've told the Watcher, and he's written it down. I want somebody to go and *look*. There are three camps along there that I used to wave to. I'd like to be told that they've only gone to bed.",
      [steps([(*AT["gold_a"], "This one's still burning. You kneel down. It's small, and it's yellow, and there's a shape on either side of it. One of them's got its arm round the other one."), (*AT["gold_b"], "This one's out. The ground's as cold as iron. You can see where it was, there's a round mark, and there's another mark on top of it. It's a hand. It's got all five fingers."),
              (*AT["gold_c"], "There's nothing here. It's black for as far as you can see. You put your palm flat on the ground, and you wait, and nobody puts theirs up.")], "Look at the three camps along the gold road", R)],
      "Take my lantern with you. I'd sooner that you had it than me.",
      "It's a hand?\n\nI knew them. I never met them, but I did know them. There was a man on the second one who used to dance by himself when everybody else had turned in.\n\nI'm going to go back out. I'm not going to have it said that nobody was on that road. You'd better see Mr. Ashdown, he'll know what's got hands like that.",
      R, nxt="wbw_the_other_one"),
    Q("wbw_the_other_one", "Sole to Sole", CORNELIUS, "Coroner's", 37, 38,
      "Put your hand on the ground. It's quite safe. Give it a moment, now. There, did you feel that? Somebody's just put theirs up against it. It isn't the person who's walking about on top. That one belongs to you. "
      "There's one for everybody. It's the first thing that you learn down here, and it takes some people very badly. I was a coroner for thirty years, up there, and I was a very good one, and I never knew the half of what I was signing for. You'll have some questions. I'd ask them now, if I were you, while it's quiet. It's a subject on which I'm the leading authority, and I'm sorry to say that I've only been at it for two years.",
      [ask("who", "after", "cold")],
      "Do sit down. You'll find that people generally want to.",
      "So that's what it is. They're cold, and there are a great many of them, and one of them's found out what to do about it.\n\nThey'd have lain down in a day or two, and that would've been the end of it. Somebody's told them that they needn't.\n\nI don't like to say this of the dead. I think that they've got a leader.",
      R),
    Q("wbw_warm_enough", "It Never Gets Warm", ZAINAB, "Blanket-Maker's", 37, 38,
      "I'm short of blankets. I had thirty, and I've given out thirty, and there were nine more down the well last night, off a caravan. They'd seen the light at the bottom, and they thought that it was an inn. Well, I suppose that they were right. "
      "The hyenas have got a good thick pelt on them. You wouldn't think it, they're such mean-looking things. I scrape it, and I back it with whatever's come down the wells. There was a very nice curtain. And there are scorpions under all the flat stones out there, they come in after the warm, and I found one in a cradle. I don't want to talk about that. It was asleep, and so was she. I'd just like there not to be another one.",
      [fetch("wbwq_pelt", 7), kill("Scorpion Under the Stone", 5, zone=R)],
      "Shake your boots out in the morning. I shouldn't have to tell you that, but I've had to tell everybody.",
      "That's all seven, then. That'll do two people each, if they like one another.\n\nThe wedding went on until four. I had my feet on the floor the whole time. They've got a drummer who can't count, and nobody minded.\n\nI was married up there, in the rain. I wonder if anybody was listening.",
      R),
    Q("wbw_all_the_buckets", "It Went the Other Way", GIDEON, "Finder's", 37, 38,
      "Somebody's let down a rope with a hook on it. It's a boy, I think, by the way that he jiggles it. He's lost his bucket. I've got his bucket, it's that red one. So I went to put it on the hook for him, and there's a well out by Dreadmist that I'd never seen before, and I thought, 'I'll use that, it's nearer.' "
      "It doesn't go up. I'd got the bucket in my hand, and I leaned over, and it *pulled*. That's a well that's going the other way. There are steps in it, and I went down six of them. There's crocolisks on the shelves, and they've got no eyes. There's water at the bottom, and there's something in the water. It's been lying there with its mouth open under every drip since the last rains. Zainab's got children in the house. I'd like to know that whatever's in the slow water can't get up those steps.",
      [boss("Old Slow Water", D), kill("Blind Crocolisk", 4, zone=D)],
      "Don't lean over. It's got a long reach, and it's had nothing to do but wait.",
      "It's dead, then? I'll put a lid on it, all the same.\n\nDid you get a look at the bottom? There's a light down there. I saw it from the sixth step. It was very small, and it was a long way under the water.\n\nIt can't be one of ours. We're the ones who look at the lights.",
      R),
    Q("wbw_noon", "It's Noon Through There", ROSALIND, "Window-Keeper's", 38, 38,
      "You'll have to shade your eyes. That's the Forgotten Pools, that is, from the bottom. It's the middle of the day. I come here when I can't remember what color grass is. "
      "They're all windows, every bit of water. The thing about a window is that it works both ways. The crocolisks down here have found out. They lie along the edge with their noses against it, and they wait for something to come and drink on the other side, and then they go *through*. There was a zebra. There was a woman doing her washing. I got to her in time, I got hold of her ankle, and I pushed. She'll think that it was a crocolisk that had her. I'd like them cleared off the edges, and the thunder lizards too. They come for the light, and they've cracked it in two places.",
      [kill("Crocolisk at the Window", 6, zone=R), kill("Thunder Lizard, Other Side", 4, zone=R)],
      "Don't put your foot in it. You'd come up in the middle of somebody's picnic with a sword in your hand.",
      "That's clear now. Come and look, before it clouds over.\n\nThere she is! It's the girl with the fish. She's got her face in again. She's brought somebody to see.\n\nThey're all waving. Wave back, would you? She'll have been telling them for a week, and I don't suppose that anybody's believed her.",
      R),
    Q("wbw_sparks", "I Can Hear His Hammer", HURGAN, "Smith's", 38, 39,
      "Do you hear that? He's just stopped. He'll have gone for his dinner. I set my day by him. I've never met him, and I couldn't tell you his name, and I know that he's got a bad left knee and he's left-handed. "
      "I've got an idea. If the light comes through from their side, then it'll go through from ours. Imogen says that it's so faint that you'd never see it, unless it was all in the one place. The thunder lizards have got a gland in the neck. It's where they keep the spark. If I had half a dozen of those, then I could make a lamp that'd shine up through the floor of that forge. Then if one of those cold ones ever came for him, he'd have a warning. He'd see it between his feet. I've told nobody else, they'd say that it was a daft use of my time.",
      [fetch("wbwq_spark", 6), kill("Vulture, Walking", 4, zone=R)],
      "Keep them apart in the bag. They don't get on, and there's a vulture that follows me when I've got one on me.",
      "Hold it steady. It's going in now, and I've got the shutter shut.\n\nI've opened it, and closed it, and opened it. It's three short ones.\n\nHe's stopped hammering. I can hear him breathing. And there, did you hear that? That was the hammer, on the floor. He did it three times.",
      R),
    Q("wbw_the_names", "They Can't Hear Me", UGHRA, "Thorn-Speaker's", 38, 39,
      "I've sat with them for a year. They're not so bad, once they've nobody to be frightened of. They'd come in at night, and they'd sit by the thorns, and I'd say the old words with them, and after a while one of them would lie down. That was how it was supposed to go. "
      "They've stopped lying down. Something's told them that there's no need. The boar-men go straight by me now with their eyes shut. The thornweavers were the last who'd listen, and they've gone too. They've taken the speaking thorns, and those have got the names on. If you haven't said the name, then they can't rest. I don't want to fight them. I've been trying to talk to them for a month, and I've got a broken wrist. Get me the thorns. You'll have to put them down to do it, and I'll say the words for each one, I promise you that.",
      [fetch("wbwq_thorn", 6), kill("Bristleback, Let Go", 6, zone=R)],
      "They won't cry out. It's worse when they don't, and I'd have you know that beforehand.",
      "I've got them all. I've said them, and I've said them again to be sure.\n\nThere was one that I knew. He'd used to bring me water, the winter that I was tied up. He'd wait until the others were asleep.\n\nHe's lying down now. I stayed until it was finished.",
      R),
    Q("wbw_thirty_last_night", "Thirty Last Night", NOKOMA, "Herd-Walker's", 38, 39,
      "Come and walk with me. You can talk, they don't mind it. This one's from the Raider's Rest, she was forty. That one's only a calf. When a kodo dies, up there, the other one comes here, and it finds the road, and it goes down it. It's the only creature that's ever known where it was going. "
      "There were always hyenas. They'd take a slow one, now and then, and that's how it is. But there've been too many kodos, and the hyenas have grown fat, and they've started to follow the line right in under the hill. And the one that goes at the back has stopped. It's turned round. It's always been the gentlest thing in the world, it's there so that nobody gets left, and now it won't let any of them by. It's got its head down. It counts them, you see. I think that it's counted too many, and it's broken its heart.",
      [boss("The One at the Back", H), kill("Follower of the Herd", 5, zone=H)],
      "Don't shout at it. It'll charge you, but I don't believe that it'll know that it's doing it.",
      "They're moving again. Can you feel it? It comes up through your knees.\n\nI went down after you, and I took the calf. The one at the back had got up again. It isn't the sort of thing that you can kill, I think you only woke it. It looked at the calf, and it moved over.\n\nThere were thirty-one of them. I counted as well, so that it needn't.",
      R),
    Q("wbw_the_name_on_the_tag", "The Name on the Tag", WENDELL, "Corporal's", 39, 40,
      "Where did you get that? Give it here, I can't read it in this light. That's Joss Tomlin's. He was in my section. He owed me a silver. "
      "He'll be one of them, then. I'd hoped that he wasn't. He'd got a sister at the Crossroads, she used to write to him every week, and he'd read it out to us, whether we wanted it or not. There was never anything found. They put 'missing,' and you know what that does to people. She'll have left a lamp on. I can't go back up. I've tried it, and I get to the top of the well, and the sun hits me, and I'm on my knees. You've got legs. You take it to her. You don't have to say where you found it.",
      [steps([(40, 36, "She's standing by the south gate with a basket. You don't have to say anything. She sees what's in your hand, and she puts the basket down very carefully, as if it had eggs in it. She turns the tag over, and she reads it, and she holds it against her coat. \"He always wore it on the inside,\" she says. \"He said that it was cold on the outside.\" After a while she says, \"I'll go home and put that lamp out, then. It's been on for a year.\"")], "Take the soldier's tag to the Crossroads", "crossroads")],
      "Tell her that he talked about her. It's true, he never stopped.",
      "She's put the lamp out? I saw it. I was looking. It's that one, by the south gate, it's been there every night, and I'd always wondered whose it was.\n\nIt went out so gently. It wasn't like the others at all.\n\nThere's somebody sat down by the water over there. He's lying back. I think that's him.",
      R),
    Q("wbw_five_fires_along", "The Fifth Fire Along", OYELARAN, "Mother's", 38, 39,
      "Keep to that side, would you, dear? You're standing on somebody. This one's mine. It's a watch fire, you can tell because it's white, and it's up on a hill. That's my boy. "
      "Everybody's being very kind to me. They say, 'Come and sit in the inn, Mother, it's warmer.' They mean that he's on the west side, and that it's the west side that's going out. I can count. It was forty-one between him and the dark on Monday, and it was thirty this morning. I'm not going to sit in the inn. You can keep me company for a bit, if you like. Nobody asks me about him. They think that it'd upset me.",
      [ask("son", "tell", "out")],
      "He'll put a log on in a minute, you watch.",
      "There, do you see? It's two o'clock. He's as regular as a clock. There's a good boy.\n\nYou're going to go out to that road, aren't you? I can always tell. He had the same look on him. You go on, then. I'll be here.",
      R, nxt="wbw_thirty_between"),
    Q("wbw_thirty_between", "Thirty Between Him and the Dark", DROGA, "Spear-Captain's", 39, 40,
      "I've got twenty spears, and there's an old woman out there with a poker who's holding more ground than any of them. I'm going to push it back. "
      "Here's what I know. The ones that do it are gray, and they're slow, and they don't want a fight. It's what puts them out that I'm after, and that's the touch. Don't let one get past you with its hands free. The Kolkar are another matter. They ride with them, and they've got their weapons, and they were killers when they were alive. They carry off what's been put out. I watched them. They get their hands under it, and they *lift*, and there's a light in it still, a small one. So it isn't gone, it's only been taken. If you can get the embers back off them, then Imogen thinks that she can put them in the ground again.",
      [fetch("wbwq_ember", 7), kill("Kolkar, Let Go", 5, zone=R)],
      "If your hands go numb, then come away. Don't wait until you stop minding.",
      "That's seven of them. That's seven *camps*.\n\nImogen's out there now with a trowel. She's got the chart, and she's putting each one of them back where it goes. She did the first one as I was coming in. It took, and it flared up, and we all heard somebody say, 'I must've dropped off.'\n\nThey weren't dead. I don't know what they were. They'd just been put out.",
      R, nxt="wbw_the_gold_road"),
    Q("wbw_the_gold_road", "Hold Here", DROGA, "Road-Holder's", 39, 40,
      "They're coming back for them, and so would I. We've had seven off them, and they've never lost one before. It'll be tonight, and it'll be the whole road. "
      "I can't hold all of it. I've got twenty spears, and there are thirty fires, so I've put them where they'll do the most good, and there's one left over. It's a family called Hendry. They've got a wagon with a broken axle, and they ought to have been at the Crossroads on Tuesday. They're the furthest out. I went through it four times, and I kept on leaving them off, and I'm not going to do it. I'll stand on that one myself. I'm asking you to come and stand on it with me.",
      [stand("wbw_the_gold_road", "Hold the first bend of the gold road with Captain Droga")],
      "It's a small fire. You can cover it with your two boots, if it comes to it.",
      "Thirty fires, and we've still got thirty. I've had them counted by three different people.\n\nThe Hendrys have mended their axle. I watched them go by. The baby was awake.\n\nI had a good look at who was giving the orders. He's a khan. He never got off his horse, or whatever they've got. He looked right at me, and then he looked down, and he moved his foot, and it was exactly where mine was.",
      R, nxt="wbw_where_he_keeps_them"),
    Q("wbw_red_star", "The Red One in the West", IMOGEN, "Star-Reader's", 38, 39,
      "I've been keeping this chart for six years. I took it over from a man who'd kept it for thirty. There's a red one on the first page. It's never moved, and it's never gone out, and nobody's ever known whose it is. I've always meant to go and see. "
      "It's past the Kolkar tents, right out in the middle of the black. It ought to be gone. They've put out everything else for three miles. I looked this morning, and it was there. They've gone all the way round it. I don't understand that at all. I'd go myself, only I'm frightened, and I've got the seven to plant. Would you go and tell me what it is? It'd mean a great deal to me. I've said good night to it two thousand times.",
      [steps([(*AT["khan"], "It's not much bigger than your hand. It's an old fire, and it's nearly all ash, and it's been built up with great care inside of a ring of stones. There isn't anybody sitting at it. After a long time somebody comes, very slowly, with a stick. They put one small log on it, and they pat the ground next to it, twice, and they go away again. There's a grave there. That's what they've lit it for."),
              (*AT["west_camp"], "You go round by the west camp on your way back, to see where they'd gone. It's an old tauren, and she's walking home across the hills with no lantern. She does it every night. She must be ninety.")], "Find out whose the red star is", R)],
      "I've drawn you a map. It's the big blank bit.",
      "It's for somebody who's died.\n\nSo they *do* know. They've been all the way round it. They'll put out a camp with children in it, and they won't touch that one, since that one's for somebody like them.\n\nI want to write that down. I think that it might be the most important thing on the chart.",
      R),
    Q("wbw_white_kodo", "The One That Won't Go Down", SAHKODA, "Soft-Treader's", 38, 38,
      "There's a white one. It came down in my grandmother's time. It won't take the road with the rest of them. It walks round and round the outside of the herd, and it's been doing it for sixty years, and it's as gentle as snow. "
      "I've left it alone. I thought, 'It'll go when it's ready.' But it's been out in the dark, on the west side, and something's got at it. It's cold right through now, and it leans on things. It leaned on Nokoma, and she can't feel her arm. It leaned on a calf. I don't think that it means it. I think that it's trying to get warm. I'm the one who ought to do it, and I've stood in front of it three times with my spear, and it knows me. It always puts its head down so that I can scratch it. I'm asking you, since it doesn't know you.",
      [boss("The White Kodo", R)],
      "I'd scratch it behind the ear first. It won't make any difference, but I'd like it if you did.",
      "It's done, then. I heard it go.\n\nIt went down the road. I watched it from the hill. It stopped at the top, and it looked back, and I put up my hand.\n\nMy grandmother used to say that it was waiting for her. I expect it was only that nobody'd ever told it which way to go.",
      R),
    Q("wbw_second_shadow", "You've Got Two", ANNIKA, "Pilot's", 39, 39,
      "Stand in front of the lantern. Now, turn round. How many shadows have you got? You've got the one. That's what you want. "
      "There was a man here on Friday, a rope-maker, and he'd got two. I didn't like to say anything. I thought that it was the light. One of them was his, and it did what he did, and the other one had got a tail. It's a raptor. It's a gray one, with stripes, and it walks behind you so close that you'll never see it unless there's a lamp in front. He went off along the edge of the Gulf, and he was whistling. I've got his hat. And there are the soldiers, they've been walking up and down along the edge all night, and they've still got their swords. I keep on looking over my shoulder, and I've only got this one lantern, and I need it for the ships.",
      [boss("Second Shadow", R), kill("Soldier, Let Go", 5, zone=R)],
      "Walk toward the light, and look at the ground. When there's one too many, then don't turn round, just hit it.",
      "There's only the one of you now. I've had a good look.\n\nThere's a ship going over. She's a big one, with four lamps. I think that she's the *Constance*, she always comes in too close.\n\nThere, she's put her helm over. I know that she can't see me. I know that. But she did put her helm over.",
      R),
    Q("wbw_it_dives_up", "It Dives Up", ANNIKA, "Lamp-Holder's", 40, 40,
      "Watch the ships' lamps. Don't watch the ships, watch the dark in between. Do you see something go across? It's a bird. It's a very, very big one. "
      "It nests on Dreadmist, on the end that hangs down. It doesn't fly up, there isn't an up for it to fly to. It lets go of the rock, and it *falls*, a long way out into the Gulf, and then it opens its wings and it comes at the lights from underneath. It thinks that they're fish. It had the mast light off a grain boat on Sunday. I could hear them shouting, very faintly. They'll have run on to the rocks if I hadn't. Well, I don't know that I did anything. But there were eleven men on that boat, and I'd like the next one not to have to depend on me. You'll find vultures all over the path up, they're after what it drops.",
      [boss("The Roc That Flies Down", R), kill("Vulture, Walking", 4, zone=R)],
      "Hang on to something. If you go over that edge, then I couldn't tell you where you'd stop.",
      "That's the way in to Ratchet clear, then. It's as clear as I've ever seen it.\n\nI counted nine of them in tonight. There's nobody on the pier down there but me, and I said, 'Mind your heads,' to every one.\n\nIt's silly of me, and I can't stop doing it. You'd think that somebody else would've told them.",
      R),
    Q("wbw_where_he_keeps_them", "Where He Keeps Them", TAMSIN, "Ember-Follower's", 39, 40,
      "I followed them. Don't tell the Captain. I'd got my lantern shut, and I ran along behind that khan of theirs for eleven miles, in the dark, in my socks. "
      "It's a well. It's south of the big window, there's a mouth in the rock with a red light in it. He's got them all down there. I saw it. It isn't embers, it's the whole camp, with the kettle, and the blankets. He's *furnishing* it. There's a great cold Hand that sits over the first one, feeling round it. After that there's an old sergeant, his name's Ruk, he was one of ours, and he's still on guard. I called out to him. He said, 'Password.' I didn't know it. I don't believe that they've got one. You'll have to go through them both, and then you'll be in among the lights.",
      [boss("The Hand Over the Fire", M), boss("Sergeant Ruk, Still at His Post", M)],
      "Tell the sergeant that he's relieved. I should think that he'd like to hear it from somebody.",
      "You told him? What did he say?\n\nHe said, 'About time.'\n\nThat's the most like a sergeant that I ever heard. I'm all right. I'm only out of breath. I've been running about, that's all it is.",
      M, nxt="wbw_step_for_step"),
    Q("wbw_step_for_step", "Step for Step", ISHAAN, "Fire-Bringer's", 39, 40,
      "I've got the count. It's eleven thousand, less four hundred and six, and I can tell you where every one of the four hundred and six is. They're in that well. They're all still burning. If they were to go out down there, then I don't think that anybody would ever wake up. "
      "There's a pair of spiders hanging over the drop. They'd been one above and one below, and they fell together. Then there's something that eats the lamps. It isn't any of ours, it came up from under us, and I don't like to think about that. And then there's the khan. He's got them all round him in a ring. You'll find that he's hard to hit. He's spent his whole life putting his foot where somebody else had just put theirs. So don't do what you'd do. Do something that you've never done.",
      [boss("The Two Who Fell Together", M), boss("What Eats the Lamps", M), boss("The Khan Underfoot", M)],
      "I'll be at the chart. If they come on again, then I'll be the first to know it.",
      "I saw it! I was holding the pencil. It was all black, right across the west, and then it was as if somebody'd thrown a handful of sparks. They all came on at once. It's four hundred and five.\n\nI've counted it nine times. There's one short.\n\nIt's the khan's own. He'd had a fire of his own, once. I looked it up. Nobody's ever lit it again.",
      M, nxt="wbw_nowhere_to_sit"),
    Q("wbw_nowhere_to_sit", "Nowhere to Sit", CORNELIUS, "Fire-Asker's", 39, 40,
      "It's not finished, I'm sorry to say. Everybody's dancing, and I'm the one who's come outside. Look over there, past the towers. You'll have to let your eyes get used to it. "
      "That's all of them. There are thousands. He's gone, and they don't know what to do. They're standing at the edge, and they won't come any nearer. They never wanted to hurt anybody, he'd only told them that it was the one way to be warm. Imogen showed me her book. She's got a red star in it, with a line underneath. 'They go round it.' I've been thinking about that. There's a grave with a fire on it, and it's the only one in the Barrens that's theirs. So we'll want another one. We'll want it a good deal bigger. Somebody's got to go round and ask, and I'm not very good at asking.",
      [steps([(*AT["cluster"], "Hurgan opens the shutter on his lamp. It's three short, and then it's a long one, and then he does it all again. It takes him a quarter of an hour. \"He's writing it down,\" says Hurgan. \"He's gone to fetch the Watch.\""), (*AT["window"], "Rosalind puts her arm into the noon, right up to the shoulder, with a letter in her hand. The girl with the fish takes it. You can see her reading it. She looks at you through the water, and she nods, and she runs."),
              (*AT["pier"], "Annika's got her back to you. She's swinging the lantern, very slowly, from side to side. A long way over your head a ship's bell rings once, and then it rings again.")], "Ask the people on the other side to light a fire, any way that you can", R)],
      "Don't leave out the 'please.' I always used to forget it. It's surprising what a difference it makes.",
      "They've answered us. Listen, that's somebody chopping wood. That's a *lot* of people chopping wood.\n\nThe smith's told them, 'It's for whoever's got nowhere to sit.' He's put it in his own words. I couldn't have done it better.\n\nI've signed for a great many things in my life. I think that I'll go and stand by this one.",
      R, nxt="wbw_nobody_at_it"),
    Q("wbw_nobody_at_it", "With Nobody at It", OYELARAN, "Place-Finder's", 40, 40,
      "It's outside the south wall. You can feel where they've stacked it. My boy's come in off the hill to help, I'd know those feet anywhere. "
      "When it's lit, then they'll come. All of them will. They'll have to cross the open ground, and there's hyenas out there, and worse, that've done very well out of people wandering about in the dark by themselves. I've got my poker. The Captain's got her spears. I'd like you to stand here, right in the middle, on the brightest part. It isn't to keep them off it. It's so that they'll see somebody there, and they'll know that they're expected. You've no idea what that does for a person.",
      [stand("wbw_nobody_at_it", "Stand on the brightest place at the Other Crossroads while they come in")],
      "Smile, if you can. They've had a long walk.",
      "They light it every night now. There's a rota, up there. They don't know quite what it's for, most of them. They say, 'It's for the other ones,' and they put a log on, and they go in to their supper.\n\nThere are always a few who come. They sit, and then they lie down.\n\nHe did a very nice thing, my boy. He'd put it all together, and it was burning, and everybody'd gone in. And he stopped, and he put his hand down flat on the ground. I was there.",
      R),
]
