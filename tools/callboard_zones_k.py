"""
Callboard dailies, batch K: Silithus's three maps (tools/callboard_content.py has the rules; docs/silithus_brief.md).

The posters are Cenarion Hold's people and the ones out on the sand (tools/build_cenarion_hold.py), saying only what they
already say in their own quests. Nothing here points at a hidden place. The Landlord isn't on the board, because by the time
you've read it he's somewhere else. The Unjoined pin notices up too, and somebody at the Hold has written those out neatly.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

EAST, SOUTH, WEST = "The Salt Road", "The Drowned Dunes", "The Hivelands"
SR, DD, HL = "Cenarion Hold", "the Caravan", "the Last Camp"


def _s(prefix, zone):
    """Short hands for one map's notices: a kill notice, a run, a gathering, a wanted."""
    def kills(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[K(t, n, zone, lab) for t, n, lab in rows],
                    accept=accept, done=done)

    def run(i, title, desc, rows, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[X(zone, s, lab) for s, lab in rows], accept=accept,
                    done=done)

    def gather(i, title, desc, item, n, label, name, what, who, accept, done):
        return dict(id=f"{prefix}{i}", title=title, desc=desc, objectives=[F(item, n, label)], items={item: (name, what, who)},
                    accept=accept, done=done)

    def wanted(i, title, desc, boss, label, accept, done):
        return dict(id=f"{prefix}{i}", title=title, group=True, desc=desc, objectives=[BOSS(boss, zone, label)], accept=accept,
                    done=done)
    return kills, run, gather, wanted


# =====================================================================================================================
# THE SALT ROAD (55-57)
# =====================================================================================================================
kills, run, gather, wanted = _s("cb_sr_", EAST)
ZONES["the_salt_road"] = dict(name=EAST, sets=[
    [
        wanted("knots", "Wanted: Mother of Knots",
               "In a healer's quick, slanting hand: I've got a man in here who was bitten through a boot, a sock and a shin. He says "
               "that the snake was as long as the road is wide. I'd have said it was the fever talking, but it's bitten two more since. "
               "She's called Mother of Knots, and she lies up at the foot of our own rock. Signed, Maren Holt, Cenarion Hold.",
               "Mother of Knots", "Kill Mother of Knots at the Foot of the Hold",
               "Bring a group, and don't stand anywhere she could get all the way round you.",
               "I went down myself to have a look at her, and I'll be apologising to that man. There's a big pouch under the board."),
        kills("road_open", "One Wagon a Day",
              "Printed in square letters by somebody who digs for a living: we said that one wagon a day would get through this road, "
              "and today none did. There were scorpids under the first wheel and vipers under the second. The hyenas had the mule's "
              "dinner, and the vultures have been sitting on the wagon since noon. I'd like it back. Signed, Joss Merrick, the Salt Road.",
              [("Saltback Scorpid", 4, "Saltback Scorpids on the road"), ("Road Viper", 4, "Road Vipers on the road"),
               ("Dry Wash Hyena", 3, "Dry Wash Hyenas"), ("Pan Vulture", 3, "Pan Vultures over the road")],
              "The wagon's the one with the vultures on it. You can't miss it.",
              "It rolled in at sunset with one bird still riding on the back. Marks are under the board."),
        kills("too_many_hellos", "Too Many Hellos",
              "Neat green ink, with the edges of the page chewed: I counted four hundred and eleven hellos last night. I don't mind the "
              "first hundred. The scuttlers say it, the spitters say it back, and the diggers thump on the ground to keep time. Then the "
              "wasps join in, and they haven't got any words, so they just do it louder. I'd like one night off. Signed, Myrrhin, the "
              "Listening Posts.",
              [("Post Scuttler", 4, "Post Scuttlers at the Listening Posts"), ("Post Spitter", 3, "Post Spitters at the Listening Posts"),
               ("Post Digger", 3, "Post Diggers at the Listening Posts"), ("Post Wasp", 4, "Post Wasps at the Listening Posts")],
              "If one of them says your name, come straight back and tell me, and we'll have some tea.",
              "It got to forty, and then it stopped, and I slept until the sun was on my face. Marks are under the board."),
        gather("clean_salt", "Salt That Hasn't Been Sat On",
               "A cook's round hand, with a thumbprint in gravy: the salt comes up to me in blocks, and every block's had a scorpid sitting "
               "on it. I've got sixty people to feed. What I want is the salt that they carry about on their own backs, because it's clean, "
               "and it's ground up already. The devils out on the pans leave a good heap behind them as well. Signed, Oshawi, Cenarion Hold.",
               "cb_sr_fine_salt", 8, "Fine White Salt from Saltback Scorpids and Salt Devils", "Fine White Salt",
               "A twist of paper with a spoonful of salt in it, ground as fine as flour.", ["Saltback Scorpid", "Salt Devil"],
               "Shake it before you bag it, dear, in case it's still got somebody in it.",
               "That's supper seasoned for a week. I've left a pie with your marks, and don't let Rurik see it."),
        run("three_waters", "Nobody Drinks Until It's Checked",
            "Written on the back of a water ledger: a well's only as good as the last person who looked in it. I can't leave mine. Would "
            "somebody walk down and look at First Well for me, and make sure it's still got the sky in it? After that, go by the pans and "
            "see if there's any standing water there, and then see if the old river's thought about it. Signed, Taklit, First Well.",
            [("First Well", "Look into First Well"), ("The White Pans", "Look for standing water on the White Pans"),
             ("The Dry Wash", "See whether the Dry Wash is still dry")],
            "If the water looks back at you, that's only you. If it waves, come and get me.",
            "One well's full, one pan's dry and there's no river. I'd have liked a river. Marks are under the board."),
    ],
    [
        wanted("second_word", "Wanted: Second Word",
               "On good paper, with a drawing of a spitter in the margin: most of them have only ever learned the one word. There's one at the "
               "Listening Posts that's learned two, and it's teaching the second one to the rest. I'd dearly love to sit and take notes. "
               "I've been told very firmly that I can't. It's called Second Word, and it spits when you correct it. Signed, Lorien "
               "Vael'tar, Cenarion Hold.",
               "Second Word", "Kill Second Word at the Listening Posts",
               "Take a group, and please try to remember what it says. It'd mean a great deal to me.",
               "The second word was 'please', and I had to go and stand outside. There's a big pouch under the board."),
        kills("wash_and_brush", "The Back Door",
              "Scratched on so hard that the nail went through: everybody guards the front. I've walked the river bed twice this week, and it's "
              "filling up. There are pincers in the gravel, and hyenas in the shade, and vipers under the arch. The big stone ones have "
              "started walking down from the column to stand and look at it. Clear me a way through. Signed, Grenda Scarhand, Cenarion Hold.",
              [("Dry Wash Pincer", 4, "Dry Wash Pincers in the river bed"), ("Dry Wash Hyena", 4, "Dry Wash Hyenas in the river bed"),
               ("Road Viper", 3, "Road Vipers under the arch"), ("Column Watcher", 2, "Column Watchers by the Broken Column")],
              "Go up it, not down it. You want them between you and home, so they've got somewhere they'd rather not be.",
              "I walked it this morning with my hands in my pockets. Marks are under the board."),
        kills("pan_shift", "Second Shift on the Pans",
              "A saw blade's been used to cut the paper: I've got a second crew who'll work nights, and they won't start until it's quiet. The "
              "devils blow all day. When they stop the vultures come down, and then the scorpids come up. Last night a viper went to sleep "
              "in a man's hat, and he'd only put it down for a minute. Give them one clear evening. Signed, Idriss, the White Pans.",
              [("Salt Devil", 4, "Salt Devils on the White Pans"), ("Pan Vulture", 4, "Pan Vultures on the White Pans"),
               ("Saltback Scorpid", 3, "Saltback Scorpids on the White Pans"), ("Road Viper", 2, "Road Vipers near the crew's things")],
              "If you see a hat out there, tip it over with a stick first.",
              "They cut nineteen slabs before the moon was up, and they sang the whole time. Marks are under the board."),
        gather("wing_glass", "Something for the Schoolroom Window",
               "Tidy round letters, the sort that you learn on a blackboard: the children in the Caravan do their lessons in a tent, and it's "
               "dark in there. A tent hasn't got a window. A wasp's wing lets the light through, though, and it's stronger than you'd think. "
               "I've asked the smith, and he says he can set them in a frame. Would you bring me some whole ones off the Post Wasps? "
               "Signed, Ngaio Tamihana, Cenarion Hold.",
               "cb_sr_whole_wing", 6, "Whole Wasp Wings from Post Wasps", "Whole Wasp Wing",
               "A long grey wing without a tear in it. Hold it up and the whole desert goes quiet and soft.", ["Post Wasp"],
               "Whole ones, please, and carry them flat, the way you would a good drawing.",
               "There's a square of light on the floor now, and they all want to sit in it. Marks are under the board."),
        run("read_the_road", "Three Things I Can't See From Here",
            "In a sentinel's small, straight hand: the gate's as far as I go, and that's a rule, and I made it. I'd still like to know. Is the "
            "lamp lit at Un'Goro's pass? Has anything new been piled up in front of the Listening Posts? And is that old column still "
            "leaning the same way that it was last week? Signed, Ilyra Dawnwatch, Cenarion Hold.",
            [("Un'Goro's Pass", "See whether the lamp's lit at Un'Goro's Pass"),
             ("The Listening Posts", "Look at what's piled up by the Listening Posts"),
             ("The Broken Column", "See which way the Broken Column's leaning")],
            "Tell me what you saw, and not what you think it means. I'll do that part.",
            "Lamp's lit, pile's bigger, and the column's moved. I'll be on the wall. Marks are under the board."),
    ],
    [
        wanted("taxman", "Wanted: Tax Collector",
               "A long list of names, each one crossed out: that's Fatima, that's Grey Ears, that's the one who bit my uncle. They were all good "
               "camels, or at any rate they were mine. The hyena who had them lives in the Dry Wash, and we call him the Tax Collector, "
               "and it's due again on Thursday. I'm not paying this month. Signed, Ghali ag Hamma, First Well.",
               "Tax Collector", "Kill the Tax Collector in the Dry Wash",
               "Bring some friends, and leave the camels at home. He can smell a camel in your clothes.",
               "Thursday's been and gone, and there are still eleven of them, and one of them's asleep on my foot. The big pouch is under the "
               "board."),
        kills("wake_the_neighbours", "The Column's Neighbours",
              "In thick charcoal, by somebody who doesn't often write: I go and bow to that column every new moon, and I've done it for thirty "
              "years. This time I couldn't get near. The stone ones are up and walking in a ring. The vipers have come in under them for the "
              "shade, and the hyenas have come in for the vipers. The scorpids just like company. Signed, Hanu Stillhorn, Cenarion Hold.",
              [("Column Watcher", 4, "Column Watchers in their ring"), ("Road Viper", 3, "Road Vipers in the shade"),
               ("Dry Wash Hyena", 3, "Dry Wash Hyenas near the column"), ("Saltback Scorpid", 3, "Saltback Scorpids near the column")],
              "Bow to it first. I can't tell you why, but I'd feel better about it.",
              "I went last night, and I got all the way up to it, and it was good to see it again. Marks are under the board."),
        kills("front_step", "Off Our Front Step",
              "Pinned up with a hatpin: I've got a customer who won't come up the hill. She says that something's at the bottom of it. I went to "
              "look, and she's right, and there's four kinds of it. There are scuttlers out here now, right on our road, and I saw one trying "
              "a hat on. That's my stock out there. Get them off the step, would you? Signed, Pesk Sunbonnet, Cenarion Hold.",
              [("Post Scuttler", 3, "Post Scuttlers"), ("Road Viper", 3, "Road Vipers"), ("Dry Wash Hyena", 3, "Dry Wash Hyenas"),
               ("Pan Vulture", 3, "Pan Vultures")],
              "If you find a straw hat with bite marks in the brim, that's still nine silver.",
              "She came up, and she bought two, and one of them was the chewed one. Marks are under the board."),
        gather("shell_grit", "Grit for the Grindstone",
               "Black fingermarks all round the edge: I've given up on whetstones. The only thing out here that'll take a clean edge off a hive "
               "shell is another hive shell, ground up small and stuck on a wheel. The diggers have the hardest claws, and the pincers' aren't "
               "bad. I need a bucket of tips. Mind your fingers, because they're still sharp when they're off. Signed, Dornan Ashby, "
               "Cenarion Hold.",
               "cb_sr_claw_tip", 8, "Hard Claw Tips from Post Diggers and Dry Wash Pincers", "Hard Claw Tip",
               "The last inch of a digging claw. It's scratched the inside of your bag already.", ["Post Digger", "Dry Wash Pincer"],
               "Snap them off at the joint. If you try to cut them, you'll owe me a knife.",
               "I put an edge on a shovel with it, just to see, and I've shaved with it since. Marks are under the board."),
        run("tea_run", "Hamadou Forgot the Sugar",
            "Written very large, with a drawing of a teapot: I've sent the boy ahead with the sugar, and I forgot to tell him where. He'll have "
            "gone to First Well, or else to the pans, or he's sitting at the bottom of the Hold because he's a sensible boy. Go to all three, "
            "please, and shout for Younes. He'll have eaten some of it. Signed, Hamadou, the Caravan.",
            [("First Well", "Shout for Younes at First Well"), ("The White Pans", "Shout for Younes on the White Pans"),
             ("The Foot of the Hold", "Shout for Younes at the Foot of the Hold")],
            "He answers faster if you say there's supper.",
            "He was at the Foot of the Hold, asleep on the sack, and the sack was half empty. Marks are under the board, and they're sticky."),
    ],
])

# =====================================================================================================================
# THE DROWNED DUNES (56-58)
# =====================================================================================================================
kills, run, gather, wanted = _s("cb_dd_", SOUTH)
ZONES["the_drowned_dunes"] = dict(name=SOUTH, sets=[
    [
        wanted("helpful", "Wanted: The Helpful One",
               "In a steady, old-fashioned hand: there's a man on the roofs who'll carry your bags for you. He's very kind. He'll fetch you water, "
               "and he'll tell you to sit, and he won't hear of you getting up again. We've found three people sitting very neatly in a row. "
               "It isn't a man, of course. We call it the Helpful One. Signed, Zeinabou walet Attaher, the Caravan.",
               "The Helpful One", "Kill the Helpful One on the Buried Town's Roofs",
               "Go in a group, and whatever it offers you, stay on your feet.",
               "We've brought the three of them home, and they're lying with their own people. There's a big pouch under the board."),
        kills("roofs", "Somebody Is Walking on My Ceiling",
              "Chalked onto a piece of slate: I taught in that town, so I know which roof is which. The scuttlers have got the bakery. The "
              "neighbours stand on the mayor's house and wave, and there's a watchman walking round the school as if I'd let him. The long ones "
              "step right over the lot. I'd like my town left alone, please. Signed, Moussa Diallo, the Caravan.",
              [("Roof Scuttler", 4, "Roof Scuttlers on the rooftops"), ("Borrowed Neighbour", 4, "Borrowed Neighbours on the rooftops"),
               ("Borrowed Watchman", 3, "Borrowed Watchmen on the rooftops"), ("Dune Longleg", 2, "Dune Longlegs from the Long Dunes")],
              "The bakery's roof is the weak one. Walk round the edge of it.",
              "I sat up there for an hour, over my own classroom, and nobody waved at me. Marks are under the board."),
        kills("wind_day", "It's Going to Be a Brown Day",
              "The writing slopes, as though the page was moving: I smelled it before the sun came up. The big winds have stood up all along the "
              "east side, and the glass ones are coming in behind them, and those cut. When the wind's like this the vipers come out on the "
              "road, and the addax run straight through the tents. If someone goes out now, we might keep the tents. Signed, Bilal ag Rissa, "
              "the Caravan.",
              [("Haboob", 4, "Haboobs on the dunes"), ("Glass Devil", 3, "Glass Devils from the Glass Field"),
               ("Dune Viper", 3, "Dune Vipers on the road"), ("Dune Addax", 3, "Dune Addax near the tents")],
              "Put your veil on. If you haven't got one, put somebody else's on.",
              "It turned at noon and went out over nothing at all. We lost one tent peg. Marks are under the board."),
        gather("lost_buttons", "Whose Is This?",
               "A list of small things, written very carefully: a button from a blue coat, a ring that was too big for her, a whistle, a key. The "
               "things on the roofs wear our people's clothes, and they don't go through the pockets. I want whatever's in there. I'll know "
               "who each one belongs to, and if I don't, then somebody here will. Signed, Mina, the Caravan.",
               "cb_dd_pocket_thing", 7, "Small Things From Pockets from Borrowed Neighbours and Borrowed Watchmen", "Small Thing From a Pocket",
               "A bone button with a thread still through it. Somebody sewed it on twice, because it kept coming off.",
               ["Borrowed Neighbour", "Borrowed Watchman"],
               "Don't sort them. Put them all in the one bag, and I'll do it at the fire tonight, with everybody.",
               "The whistle was my brother's. The key's for a door that we'll never open, and his wife wanted it anyway. Marks are under the board."),
        run("wells_and_song", "The Song's Got a Gap in It",
            "Set out in short lines, like verses: the song tells you where things are, so if one of them's moved, then the song's wrong. I've got "
            "three that I'm not sure of. Stand at Second Well, and see if you can still see the camp. Stand at the glass and see how wide it "
            "is. Then stand in the Long Dunes and just feel with your feet. Signed, Bilal ag Rissa, the Caravan.",
            [("Second Well", "See whether you can see the camp from Second Well"), ("The Glass Field", "See how wide the Glass Field is"),
             ("The Long Dunes", "Stand in the Long Dunes and feel with your feet")],
            "Take your boots off for the last one. You'll thank me, or you'll run.",
            "Camp's still there, and the glass is a stride wider. I'll have to change a word. Marks are under the board."),
    ],
    [
        wanted("glasswake", "Wanted: Glasswake",
               "Silver dust in the folds of the page: I went to the Glass Field for my crosses, and it was hot. It's been cold for a year. "
               "There's a wind that goes round and round in the middle of it, and it's got a shape, and wherever it's been the sand's gone "
               "clear again. If it gets to our wells, there won't be any wells. They call it Glasswake. Signed, Mina, the Caravan.",
               "Glasswake", "Kill Glasswake in the Glass Field",
               "Get some friends together, and don't wear any silver. It's a very good way to get burned.",
               "I put my hand flat on the glass this morning, and it was as cold as a coin. The big pouch is under the board."),
        kills("glass_and_sting", "Mind Your Feet",
              "Pinned up with a splinter of glass: I've had nine people through here with cut feet, and none of them would tell me what they were "
              "doing. They were picking up the pretty bits, that's what. The scorpids have grown it on their backs now, and the wind's full of "
              "it, and the vipers lie in the warm patches. The addax come to lick it. Signed, Maren Holt, Cenarion Hold.",
              [("Glass Scorpid", 5, "Glass Scorpids on the Glass Field"), ("Glass Devil", 3, "Glass Devils on the Glass Field"),
               ("Dune Viper", 3, "Dune Vipers in the warm patches"), ("Dune Addax", 3, "Dune Addax round the edges")],
              "If you cut yourself, don't pull it out. Walk back on your heels and swear a lot. That does help.",
              "Two through the door today, and they both had shoes on. Marks are under the board."),
        kills("our_houses", "They Step on Our Houses",
              "Somebody at the Hold has written this out for somebody else, and has left the words as they were: tall ones come. They put foot "
              "here, foot here, foot on my roof. The winds come also and take the door cloth. The vipers come and they're in the bed! One bed's "
              "for one. The small ones come on the roofs and shout for us to come home. This one's our home. Signed, each of us, the Quiet Mounds.",
              [("Dune Longleg", 5, "Dune Longlegs near the mounds"), ("Haboob", 3, "Haboobs near the mounds"),
               ("Dune Viper", 3, "Dune Vipers in the beds"), ("Roof Scuttler", 3, "Roof Scuttlers, shouting")],
              "You'll do it, and it's you that said so! Mind the third house, because the door's new, and it's blue.",
              "Nobody stepped on a house. We made a mark on the wall for you, and it's a good mark, and it's yours. Marks are under the board."),
        gather("horn_tips", "Pegs That Don't Bend",
               "Written by a man leaning on a camel: a wooden peg lasts a week in this sand, and an iron one gets stolen. My grandfather used addax horn. "
               "You sharpen the end and you knock it in, and you can hang a whole market off it. There are plenty of them on the dunes, and "
               "they drop the tips when they fight each other, or when they fight you. Signed, Ghali ag Hamma, First Well.",
               "cb_dd_horn_tip", 6, "Addax Horn Tips from Dune Addax", "Addax Horn Tip",
               "A hand's length of spiral horn, worn smooth on one side.", ["Dune Addax"],
               "Not the big white one with the crown on. Leave that one for somebody with more friends.",
               "I hung a camel saddle off one of them, and then I hung my cousin off it. Marks are under the board."),
        run("night_round", "Somebody Has to Say Good Night",
            "In a tea-stained scrawl: I used to walk round the whole camp of an evening and say good night to each fire. There's three places now "
            "that I can't get to on these knees. Say it at the white mounds, because they like it, and they say it back wrong. Say it at the "
            "well. And stand on the edge of the roofs, and say it there as well. You know why. Signed, Hamadou, the Caravan.",
            [("The Quiet Mounds", "Say good night at the Quiet Mounds"), ("Second Well", "Say good night at Second Well"),
             ("The Buried Town's Roofs", "Say good night at the Buried Town's Roofs")],
            "If something answers you at the last one, then you've said it, and you can go.",
            "I heard you from here. You've got a good voice for it. Marks are under the board, and the pot's still warm."),
    ],
    [
        wanted("lodger", "Wanted: The Lodger",
               "Very cross handwriting, with the lines ruled first: there's one tower in Tin Tamat that still sticks up out of the sand, and I used to "
               "keep the chalk in it. Something's moved in at the top. It's got six legs, and each of them's as long as the stairs, and when you "
               "knock it puts one down through the roof. We call it the Lodger. It hasn't paid. Signed, Moussa Diallo, the Caravan.",
               "The Lodger", "Kill the Lodger on the Buried Town's Roofs",
               "Bring people with you, and make it come down to you. You don't want to meet it on a staircase.",
               "The chalk was still there! There are eleven sticks, and one of them's red. There's a big pouch under the board."),
        kills("long_way_round", "The Long Way Round",
              "Written on the back of a price list: I've got salt to go west, and I'm not in a hurry, so I'll take the long way round. The long way's "
              "got longlegs on it. It's also got addax who won't move, a wind that won't stop and a scorpid under every stone. I'm eighty years old, and I'd "
              "like to be able to take my time in peace. Signed, Akli ag Moussa, the Caravan.",
              [("Dune Longleg", 3, "Dune Longlegs on the long way"), ("Dune Addax", 4, "Dune Addax on the long way"),
               ("Haboob", 3, "Haboobs on the long way"), ("Glass Scorpid", 3, "Glass Scorpids under the stones")],
              "There's no rush. Do it by sundown, though.",
              "It took me nine hours, and I enjoyed all of them. Marks are under the board, and I didn't haggle about it."),
        kills("same_song", "Four Verses",
              "Copied out by a child, with the spelling corrected in red: the first verse is the snake who sleeps on the road. The second verse is "
              "the horned one, who's proud. The third verse is the man on the roof, who isn't a man. The last verse is the wind, and you have to "
              "shout that one. Teacher says that we can't go out to play until all four of them have gone in. Signed, the whole class, the Caravan.",
              [("Dune Viper", 4, "The snake who sleeps on the road"), ("Dune Addax", 4, "The horned one, who's proud"),
               ("Borrowed Neighbour", 3, "The man on the roof, who isn't a man"), ("Haboob", 3, "The wind")],
              "You have to do them in order, or it doesn't count.",
              "We played until it was dark, and then we played some more. Your marks are under the board, and Fatima drew you a camel."),
        gather("thin_shell", "Drums",
               "There's a tune written out along the bottom: I play the one string, and it's lonely. I want drums. You can stretch a goatskin over nearly "
               "anything, but the best sound I've ever had was out of a shell, one of the little round ones off the rooftops. It has to be thin, "
               "and it can't be cracked. I need a set of them, all different sizes. Signed, Tahat, the Caravan.",
               "cb_dd_thin_shell", 7, "Thin Round Shells from Roof Scuttlers", "Thin Round Shell",
               "A black shell the size of a soup bowl. If you flick the edge of it, it goes on ringing for quite a while.", ["Roof Scuttler"],
               "Flick each one before you pack it. If it goes 'tock', leave it where it is.",
               "You'll hear them tonight, and so will everybody as far as the wells. Marks are under the board."),
        run("three_edges", "I've Run Out of Map",
            "A neat grid, with a coffee ring on it: I've been drawing a map of this desert, and it keeps on moving about. If I've got three fixed "
            "points, I can hang the rest off them. The mounds don't move, because their owners would be upset. The glass can't. And the town's not "
            "going anywhere. Take a sighting from each one, please. Signed, Priya Raman, Cenarion Hold.",
            [("The Quiet Mounds", "Take a sighting from the Quiet Mounds"), ("The Glass Field", "Take a sighting from the Glass Field"),
             ("The Buried Town's Roofs", "Take a sighting from the Buried Town's Roofs")],
            "Point at the sun, write down where your thumb is and don't look at the sun.",
            "They line up! I've got a triangle, and I've had it framed. Marks are under the board."),
    ],
])

# =====================================================================================================================
# THE HIVELANDS (58-60)
# =====================================================================================================================
kills, run, gather, wanted = _s("cb_hl_", WEST)
ZONES["the_hivelands"] = dict(name=WEST, sets=[
    [
        wanted("constable", "Wanted: Constable Same",
               "Stamped CAMP COPY, and then somebody's written underneath it: I've been arrested six times this week. The charge is walking about. He's "
               "called Constable Same, because he says 'same' when you tell him your name, and he's put two of my scouts in a house with no door. "
               "It took us an hour to get them out through the wall. I've had enough of the law. Signed, Sefa Leota, the Last Camp.",
               "Constable Same", "Kill Constable Same on the Copied Street",
               "Go down there together. If he arrests one of you, the rest of you can object.",
               "He's off duty for good. I've kept the badge, and it's got nothing written on it. There's a big pouch under the board."),
        kills("throat_door", "In Front of the Throat",
              "In a small, square, careful hand: I timed them. A shieldhead walks across the front of that hole every ninety breaths, and it "
              "never turns its head. The longlegs go up and over. The wasps go in and out like it's a market. Take enough of them off the door "
              "that somebody could get a look in, and take the scuttlers too, because they tell. Signed, Ilyra Dawnwatch, Cenarion Hold.",
              [("Hive Shieldhead", 4, "Hive Shieldheads at the Throat"), ("Hive Longleg", 3, "Hive Longlegs at the Throat"),
               ("Hive Wasp", 4, "Hive Wasps at the Throat"), ("Hive Scuttler", 3, "Hive Scuttlers near the Throat")],
              "It's ninety breaths. If you're puffed out, call it sixty.",
              "My scout got close enough to see the first bend, and she says that it's warm. Marks are under the board."),
        kills("good_morning", "Good Morning, Good Morning",
              "It starts off neatly and gets worse: good morning! That's what they say. They come out, they say it, they go back in. The constables "
              "walk past and say it. The scuttlers say it from the drains, and there aren't any drains, they've just dug the holes. Even the wasps "
              "slow down in front of the well. I said it back today without thinking. You'd better hurry up. Signed, a lookout, the Last Camp.",
              [("Street Neighbour", 5, "Street Neighbours on the Copied Street"), ("Street Constable", 3, "Street Constables on the Copied Street"),
               ("Hive Scuttler", 3, "Hive Scuttlers in the holes"), ("Hive Wasp", 3, "Hive Wasps over the street")],
              "Hum something while you're down there. It's hard to say good morning if you're humming.",
              "It's afternoon now, and nobody's told me so, and it's a wonderful feeling. Marks are under the board."),
        gather("humming_seed", "Three of Them Hum in Tune",
               "There's a smear of amber on the corner, and the page buzzes if you hold it to your teeth: I said I'd put mine back, and I did, but I've "
               "had a thought since. If they all listen, then I could make one that listens to them. I'll need the seed crystals, and I'll need them "
               "fresh, off the spitters that water the rows, or the diggers that plant them. Signed, Hild Emberlode, the Last Camp.",
               "cb_hl_fresh_seed", 8, "Fresh Crystal Seeds from Row Spitters and Hive Diggers", "Fresh Crystal Seed",
               "A splinter of amber wrapped in wet cloth. It's stopped humming, as if it knows that you're there.",
               ["Row Spitter", "Hive Digger"],
               "Wrap each one up on its own, or they'll get talking.",
               "It works, and it's very dull, because they mostly talk about digging. Marks are under the board, and they're the ones that aren't humming."),
        run("whats_new", "What Have They Built Today?",
            "Just a list, with a box next to each line: every morning I get somebody to walk round and tell me what's been added. Count the houses on "
            "that street. Count the rows of crystals. Then have a look at the black wall, and see how far down the writing's got. Don't stop at any "
            "of them for longer than it takes. Signed, Sefa Leota, the Last Camp.",
            [("The Copied Street", "Count the houses on the Copied Street"), ("The Crystal Rows", "Count the rows of crystals"),
             ("The Practice Wall", "See how far down the writing's got")],
            "If there's a house there with our tents painted on it, I want to know before breakfast.",
            "Eight houses, one new row and four more lines. That's a slow day, and I'll take it. Marks are under the board."),
    ],
    [
        wanted("loud_one", "Wanted: The Loud One",
               "The letters have been gone over three times: I CAN'T HEAR MYSELF WRITE. It's a wasp, over by the black wall, and it only knows how to "
               "shout. It found out that people turn round when you shout hello, and now it can't stop. Two of our lot have been deaf since Monday. "
               "They call it the Loud One. I don't need to tell you which one it is. Signed, a lookout, the Last Camp.",
               "The Loud One", "Kill the Loud One at the Practice Wall",
               "Take a group, and agree on some hand signals before you go.",
               "I can hear the fire crackling. I'd forgotten that it does that. There's a big pouch under the board."),
        kills("weeding", "Weeding",
              "Dirt on the page, and a pressed leaf that has no business being there: I know a garden when I see one, and that's a garden. It's straight, "
              "it's watered and it's looked after, and I'd be proud of it myself. It's got to go. See to the ones with the trowels and the ones with "
              "the water. The wasps come for the flowers, only there aren't any flowers. Signed, Fenwick Lowe, Cenarion Hold.",
              [("Hive Digger", 4, "Hive Diggers in the Crystal Rows"), ("Row Spitter", 4, "Row Spitters in the Crystal Rows"),
               ("Hive Wasp", 3, "Hive Wasps over the rows"), ("Hive Scuttler", 3, "Hive Scuttlers between the rows")],
              "Tread on the rows if you have to. It'll hurt you more than it hurts them, if you're a gardener.",
              "I felt bad about it all evening, and then I went and talked to my tomatoes. Marks are under the board."),
        kills("the_queue", "The Queue",
              "Elegant writing from a very long time ago: they stand in front of the gate in lines. I've been told that there are more of them this "
              "week. A line's a patient thing, and I don't care to find out what they're being patient about. The shieldheads stand at the "
              "front, the diggers stand behind them, and the long ones look over the top. Thin it out for me. Signed, Thaelis Oakshade, Cenarion "
              "Hold.",
              [("Hive Shieldhead", 5, "Hive Shieldheads in front of the Shut Gate"), ("Hive Digger", 3, "Hive Diggers in the line"),
               ("Hive Longleg", 3, "Hive Longlegs, looking over the top"), ("Hive Scuttler", 3, "Hive Scuttlers at the back")],
              "Start at the back. It's rude, but it's safer.",
              "There were gaps in the line this morning, and nobody had moved up to fill them. Marks are under the board."),
        gather("street_buttons", "For the Costume Box",
               "Violet ink, and it smells of lamp oil: our weaver can tell a real coat from a copied one by the thread. The copies are sewn with resin, and "
               "it's as strong as wire. I'd like as much of it as you can pull out. It comes away in one long piece, if you find the end. The "
               "street's full of coats, and none of them need theirs. Signed, Solenne, Cenarion Hold.",
               "cb_hl_resin_thread", 7, "Resin Thread from Street Neighbours and Street Constables", "Length of Resin Thread",
               "Yards of fine black thread that won't break and won't tangle. It's a bit sticky, and it smells of nothing.",
               ["Street Neighbour", "Street Constable"],
               "Wind it round your hand, and don't let go of the end, or it'll wind itself back.",
               "I've sewn a tent, a boot and a very surprised hippogryph with it. Marks are under the board."),
        run("hold_the_line", "Walk the Line for Me",
            "Written with the left hand, by somebody who used to use the other one: I'd do this myself, if they'd let me past the forge. There are three "
            "spots out there where you can see the whole of their ground. One's at the Throat, and one's up in the crystals, and the last one's the "
            "gate. Stand on each. If the ground's shaking, count how long between. Signed, Grenda Scarhand, Cenarion Hold.",
            [("The Throat", "Stand at the Throat and count"), ("The Crystal Rows", "Stand in the Crystal Rows and count"),
             ("The Shut Gate", "Stand at the Shut Gate and count")],
            "It's the short gaps that you've got to worry about.",
            "Long gaps at all three. I had a drink on the strength of that. Marks are under the board."),
    ],
    [
        wanted("shut_door", "Wanted: Shut-the-Door",
               "One of the Unjoined said this, and I've only written it down: there's one at the gate, and it's the oldest door. It has one thing it "
               "says. Shut the door! It says it when the door's shut. It says it to the sun. I think it was told once, and nobody told it to stop. "
               "It won't move, and it won't sleep. It should be allowed to sleep. Signed for Broken-Left, the Last Camp.",
               "Shut-the-Door", "Kill Shut-the-Door at the Shut Gate",
               "Many of you should go. It is a very good door.",
               "It's quiet now at the gate. I said to it, well done, you can stop now. I don't know if it heard. There's a big pouch under the board."),
        kills("wall_watch", "Keep It Off the Bottom Line",
              "Ink everywhere: I've nearly got the whole wall copied out. There's one corner that I can't get to. The scuttlers are up and down it all "
              "day with the chalk, the spitters keep wetting it, and the wasps hang there like they're reading. If you could keep them busy for "
              "an hour, I could finish. It's for science, and it's also for me. Signed, Lorien Vael'tar, Cenarion Hold.",
              [("Hive Scuttler", 5, "Hive Scuttlers at the Practice Wall"), ("Row Spitter", 3, "Row Spitters at the Practice Wall"),
               ("Hive Wasp", 3, "Hive Wasps at the Practice Wall"), ("Hive Digger", 2, "Hive Diggers nearby")],
              "An hour would be marvellous. I'd settle for ten minutes and a stool.",
              "I've got it all, and I was right about the bottom line, and I rather wish that I hadn't been. Marks are under the board."),
        kills("one_of_each", "One of Each, and Then Some",
              "A page of drawings, each with a number beside it: I'm painting the whole set for the wall at the Hold, so that people know what they're "
              "looking at. It'd help if they kept still. I've done the shieldhead from memory, and I've made him look like my father. Bring me "
              "word of how they fall and which way the legs go. Signed, one of the clerks, Cenarion Hold.",
              [("Hive Shieldhead", 3, "Hive Shieldheads"), ("Hive Longleg", 4, "Hive Longlegs"), ("Row Spitter", 3, "Row Spitters"),
               ("Hive Wasp", 3, "Hive Wasps"), ("Street Constable", 2, "Street Constables")],
              "Which way do the knees go? Nobody ever remembers the knees.",
              "They go backwards! I'd got them all wrong. The painting's up, and my father's still in it. Marks are under the board."),
        gather("bronze_edges", "The Bronze Bits",
               "The nail's been driven in with something heavier than a hammer: every one of those shields has got a rim on it, and it's metal. It isn't "
               "worked, it's grown. I've been at a forge for fifty years, and I've never seen a bug grow a bronze edge. I want to melt some down "
               "and see what's in it. Take it off the shieldheads. The diggers have a bit on the claw as well. Signed, Rurik Sunpeel, Cenarion "
               "Hold.",
               "cb_hl_bronze_rim", 6, "Grown Bronze Rims from Hive Shieldheads and Hive Diggers", "Grown Bronze Rim",
               "A curved strip of dull metal with a grain in it, like wood.", ["Hive Shieldhead", "Hive Digger"],
               "It'll come off with a chisel. If it won't come off with a chisel, use my bigger chisel.",
               "It's a third copper and a third tin, and the last third isn't on my chart. Marks are under the board, and my nose has come off again."),
        run("listen_twice", "Lesson Three",
            "Written in chalk, on a slate with a string through it: lesson one's hello, and lesson two's a question. I've been waiting to see what it does "
            "for lesson three. Go and stand somewhere that it's been practising. Try the street, then the wall, and then the hole itself. If it asks "
            "you why, come back at once. That's the big one. Signed, Ngaio Tamihana, Cenarion Hold.",
            [("The Copied Street", "Listen on the Copied Street"), ("The Practice Wall", "Listen at the Practice Wall"),
             ("The Throat", "Listen at the Throat")],
            "You don't have to answer it. A good teacher waits.",
            "It said 'when', and then it said 'when' again. That's not why, but it's close. Marks are under the board."),
    ],
])
