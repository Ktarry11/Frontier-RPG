"""
Callboard dailies, batch J: Un'Goro Crater's Fire Plume Ridge and Understory (tools/callboard_content.py has the rules).

Kyle, 9 Dec 2026: the boards "can send to zones 52+", so the Basin and the Terror Run stay off them. The posters are
Marshal's Refuge's people and the ones out on the two maps (tools/build_marshals_refuge.py), saying only what they
already say in their own quests. Nothing here points at a hidden place, and King Mosh isn't on the board, because he
might be on the Basin's side of the hill that day.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

RIDGE, UNDER = "Fire Plume Ridge", "The Understory"

# =====================================================================================================================
# FIRE PLUME RIDGE (52-54). The posters: Ash Scout Merrin Vale, Quintis Jonespyre, Dunna Copperlode, Smith Garrik
# Holloway, Big Hanno, Lookout Jonty, Dr. Sverre Lien, Torwa Pathfinder, Fizzy Quillbucket, Runekeeper Brunna Flintlock.
# =====================================================================================================================
ZONES["fire_plume_ridge"] = dict(name="Fire Plume Ridge", sets=[
    [
        dict(id="cb_fp_gutterflame", title="Wanted: Gutterflame", group=True,
             desc=("A notice in an ash scout's small, smudged hand, with one corner burned away: there's a fire elemental "
                   "in the Fire Runs that's stopped wandering and started digging. He's called Gutterflame, and he "
                   "scrapes at the banks until the lava spills over and finds itself a new way down. He's moved one "
                   "stream forty paces toward the west road already. Take a group, because he gets bigger whenever he "
                   "stands in the flow. Signed, Merrin Vale, Fire Plume Ridge."),
             objectives=[BOSS("Gutterflame", RIDGE, "Kill Gutterflame in the Fire Runs")],
             accept=("Keep him out on the cold rock and don't let him back into the stream. He's half the size when he's "
                     "dry."),
             done=("The stream's running where it used to, and the road's still a road. There's a big pouch under the "
                   "board, and it only smells a little bit of smoke.")),
        dict(id="cb_fp_west_road", title="The West Road Is Warm",
             desc=("Printed in a lookout's enormous capitals, so that nobody can say they didn't see it: I can watch the "
                   "west road from my tower, and I don't like what I'm watching. The scorchers climb out of the Fire "
                   "Runs and stand about on it. The slag comes after them, the cinders blow down off the Plume, and the "
                   "pterrordax sit up on the rocks and wait for somebody to fall over. I can't leave the tower, or I'd "
                   "do it myself. Signed, Lookout Jonty, Marshal's Refuge."),
             objectives=[K("Fire Run Scorcher", 4, RIDGE, "Fire Run Scorchers in the Fire Runs"),
                         K("Living Slag", 3, RIDGE, "Living Slag in the Fire Runs"),
                         K("Plume Cinder", 4, RIDGE, "Plume Cinders blowing off the Plume"),
                         K("Ridge Pterrordax", 3, RIDGE, "Ridge Pterrordax over the ridge")],
             accept=("The bridges of black crust are safe to walk on. If one of them's glowing, it isn't finished yet."),
             done=("I watched you the whole way through the spyglass, and I cheered twice. You won't have heard it. Marks "
                   "are under the board.")),
        dict(id="cb_fp_cinder_fields", title="Tails in the Cinders",
             desc=("Pinned up by a Norwegian professor, with a careful drawing of a tail club and an arrow showing which "
                   "end to avoid: the ankylosaurs in the Cinder Fields have found out that hot ash is good for their "
                   "skin, and now they won't share it. They've broken two of my tripods and one of my students. The tar "
                   "beasts are out there as well, with the slag behind them and the big gorillas wandering through. "
                   "Please thin them out a little, and stand at the front end of everything. Signed, Sverre Lien, "
                   "Marshal's Refuge."),
             objectives=[K("Ashfoot Ankylosaur", 4, RIDGE, "Ashfoot Ankylosaurs in the Cinder Fields"),
                         K("Cinder Tar Beast", 4, RIDGE, "Cinder Tar Beasts in the Cinder Fields"),
                         K("Living Slag", 3, RIDGE, "Living Slag among the cinders"),
                         K("Ridge Gorilla", 3, RIDGE, "Ridge Gorillas near the Third Pylon")],
             accept=("The club swings low. If the tail goes up and to the left, then you should already be going to the "
                     "right."),
             done=("The tripods are back up, and so is the student. He wants to know if you'll sign his cast. Marks are "
                   "in the tin under the board.")),
        dict(id="cb_fp_slag", title="Garrik Wants the Good Slag",
             desc=("A smith's short, square writing: there's slag that's rubbish, and there's slag that's been through the "
                   "volcano so many times that nothing's left in it but the good part. The Living Slag up in the Fire "
                   "Runs is the second kind, and the scorchers carry bits of it about stuck to their feet. I melt it "
                   "into hinges, and they never squeak. Bring me enough of it for the Refuge's new gate. Signed, Garrik "
                   "Holloway, Marshal's Refuge."),
             objectives=[F("cb_fp_clean_slag", 8, "Clean Slag from Living Slag and Fire Run Scorchers")],
             items={"cb_fp_clean_slag": ("Clean Slag", "A black lump, very smooth and much too heavy. It's been melted so "
                                         "often that it's given up being anything but metal.",
                                         ["Living Slag", "Fire Run Scorcher"])},
             accept=("If it rings when you knock it, that's the good stuff. If it swears at you, it isn't dead yet."),
             done=("That'll hang a gate that even King Mosh would have to think about. Marks are under the board, and "
                   "the hinges are going to be beautiful.")),
        dict(id="cb_fp_plume_round", title="Once Round the Mountain",
             desc=("Pinned on a scrap of brown wrapping paper, in an ash scout's hand: somebody has to go once round the "
                   "mountain every day and look at it, and today I've twisted my ankle. You start in the Fire Runs and "
                   "see how high the lava's come. You go across to the Cinder Fields and see how much of it's new. Then "
                   "you go right up to the foot of the Plume and listen. Signed, Merrin Vale, Fire Plume Ridge."),
             objectives=[X(RIDGE, "The Fire Runs", "See how high the lava's come in the Fire Runs"),
                         X(RIDGE, "The Cinder Fields", "Look over the Cinder Fields"),
                         X(RIDGE, "The Plume", "Listen at the foot of the Plume")],
             accept=("A mountain that grumbles is all right. It's when it stops that I want to hear about it straight "
                     "away."),
             done=("Grumbling, you say, and about the same as yesterday. Then we can all sleep in our beds. Marks are "
                   "under the board, and thank you for being my ankle.")),
    ],
    [
        dict(id="cb_fp_clinkerback", title="Wanted: Clinkerback", group=True,
             desc=("Written by a very excited professor who's run out of room and carried on up the side of the page: "
                   "there's an ankylosaur in the Cinder Fields that's lain in the embers for so long that his armour's "
                   "gone red hot, and it hasn't cooled since. We've named him Clinkerback. He'd be the finest animal on "
                   "this whole ridge if he hadn't started setting fire to the east road. I've been told that somebody "
                   "has to stop him, and I've been told that it can't be me. Signed, Sverre Lien, Marshal's Refuge."),
             objectives=[BOSS("Clinkerback", RIDGE, "Kill Clinkerback in the Cinder Fields")],
             accept=("Don't let him turn round on you. When he bowls somebody into the ash, pull them out quickly, because "
                     "it's still burning underneath."),
             done=("I've written his measurements in my good book, and I've cried on the page a bit. The east road's open. "
                   "Your pouch is under the board.")),
        dict(id="cb_fp_scar_edge", title="Along the Edge of the Scar",
             desc=("A night elf's thin, beautiful writing, pressed so hard that it's torn the paper: the hive at the "
                   "Slithering Scar doesn't sleep any more. The workers haul dirt out all night, the tunnelers go down "
                   "after them, and the wasps and the reavers stand guard round the whole edge of it. They're coming up "
                   "a little farther east every morning. Please push them back to where they were last week, and don't "
                   "follow them down. Signed, Quintis Jonespyre, above the Scar."),
             objectives=[K("Gorishi Worker", 4, RIDGE, "Gorishi Workers at the Slithering Scar"),
                         K("Gorishi Wasp", 3, RIDGE, "Gorishi Wasps over the Scar"),
                         K("Gorishi Reaver", 3, RIDGE, "Gorishi Reavers round the edge"),
                         K("Gorishi Tunneler", 3, RIDGE, "Gorishi Tunnelers at the Scar")],
             accept=("Kill the ones that are facing away from the hole first. Those are the ones that know where they're "
                     "going."),
             done=("They've gone back to last week's line. I moved my stakes this morning and it felt like winning "
                   "something. Marks are under the board.")),
        dict(id="cb_fp_under_the_third", title="Noise Round the Third Pylon",
             desc=("A dwarf runekeeper's tidy print, with a rune in the margin that's been crossed out and done again: I "
                   "take a reading at the Third Pylon every day, and I need ten minutes of quiet to do it in. I don't "
                   "get ten minutes. The gorillas come through and pick up my instruments. The devilsaurs come through "
                   "after the gorillas, the pterrordax come down on whatever's been dropped, and the cinders blow about "
                   "and singe the paper. Give me one quiet morning, please. Signed, Brunna Flintlock, Marshal's Refuge."),
             objectives=[K("Ridge Gorilla", 4, RIDGE, "Ridge Gorillas round the Third Pylon"),
                         K("Ridge Devilsaur", 2, RIDGE, "Ridge Devilsaurs near the Third Pylon"),
                         K("Ridge Pterrordax", 4, RIDGE, "Ridge Pterrordax over the ridge"),
                         K("Plume Cinder", 3, RIDGE, "Plume Cinders drifting down")],
             accept=("If you see a gorilla holding a brass thing with a needle in it, I'd like that back."),
             done=("Eleven whole minutes, and I got my reading. It says the same as yesterday, but it says it very "
                   "clearly. Marks are in the box.")),
        dict(id="cb_fp_ribs", title="Hot Off the Ridge",
             desc=("Painted in gravy, or something very like gravy, in big friendly letters: the ankylosaurs in the "
                   "Cinder Fields lie in hot ash all day long, so the meat's half cooked before I ever get to it. The "
                   "big gorillas roll about in the same ash, and they come up spicy. I've got forty people to feed, and "
                   "eleven of those are scholars, and scholars eat like calves. Bring me a good load of it and don't "
                   "let it go cold. Signed, Big Hanno, Marshal's Refuge."),
             objectives=[F("cb_fp_ash_ribs", 8, "Ash-Baked Meat from Ashfoot Ankylosaurs and Ridge Gorillas")],
             items={"cb_fp_ash_ribs": ("Ash-Baked Meat", "A parcel of meat that's come off the animal already cooked. It's "
                                       "still too hot to hold for long, and it smells wonderful.",
                                       ["Ashfoot Ankylosaur", "Ridge Gorilla"])},
             accept=("Wrap it in big leaves and walk fast. If you eat any on the way, then I'll know, because you'll look "
                     "happy."),
             done=("There's one plate left, and it's got your name on it in gravy. Marks are under the board, and under "
                   "the marks there's a napkin.")),
        dict(id="cb_fp_three_views", title="What the Pass Looks Like Today",
             desc=("In a tauren hunter's careful hand, with a paw print at the bottom that isn't his: I like to know "
                   "who's come in by the back gate. Go down and look at the Silithus Pass, and see who's "
                   "been through since they dug it out. Look over the edge of the Slithering Scar on your way back and see "
                   "whether they've dug it any wider. Then climb up to the Third Pylon, where you can see the lot of it "
                   "at once. Signed, Torwa Pathfinder, Marshal's Refuge."),
             objectives=[X(RIDGE, "The Silithus Pass", "Look at the Silithus Pass"),
                         X(RIDGE, "The Slithering Scar", "Look over the edge of the Slithering Scar"),
                         X(RIDGE, "The Third Pylon", "Look back over it all from the Third Pylon")],
             accept=("Count the feet, and don't bother with the bodies. They've got six each, so it goes quicker than "
                     "you'd think."),
             done=("Nobody new in the pass, then, and the hole's no wider. That's a good day out there. Marks are under "
                   "the board, and my raptor says hello.")),
    ],
    [
        dict(id="cb_fp_ssirk", title="Wanted: Clutch-Lord Ssirk", group=True,
             desc=("Pinned with four different pins by somebody who really wanted it to stay up: the hive's made itself a "
                   "general. The reavers used to fight as if they'd never met each other, and since last week they've "
                   "fought in lines. There's a big one behind them called Clutch-Lord Ssirk, and wherever he looks, they "
                   "go. If he learns much more, then I don't think the ridge will hold. Take friends who listen to each "
                   "other. Signed, Quintis Jonespyre, above the Scar."),
             objectives=[BOSS("Clutch-Lord Ssirk", RIDGE, "Kill Clutch-Lord Ssirk at the Slithering Scar")],
             accept=("Watch the ground as much as you watch him. When he goes quiet, he's already underneath somebody."),
             done=("They were tripping over each other again by the evening, and I've never been so pleased to see bad "
                   "soldiering. Your pouch is under the board.")),
        dict(id="cb_fp_east_road", title="Ten Yards of Road",
             desc=("A stonemason's pencil on the back of an invoice: I've been asked to mend the east road, and I can mend "
                   "it at ten yards a day if nothing's on fire. Something's always on fire. The slag crawls up and lies "
                   "down in the holes I've dug, the tar beasts put out my lamps and the cinders light them again, and the "
                   "scorchers stand there and watch. I'm a patient woman, and I've run out. Signed, Dunna Copperlode, "
                   "Marshal's Refuge."),
             objectives=[K("Living Slag", 4, RIDGE, "Living Slag on the east road"),
                         K("Cinder Tar Beast", 3, RIDGE, "Cinder Tar Beasts in the Cinder Fields"),
                         K("Plume Cinder", 3, RIDGE, "Plume Cinders off the Plume"),
                         K("Fire Run Scorcher", 3, RIDGE, "Fire Run Scorchers")],
             accept=("If one of them's lying in a hole that I've dug, then get it out before you kill it. I'm not digging "
                     "it twice."),
             done=("I did twelve yards today, and it's the best twelve yards in Kalimdor. Marks are under the board, and "
                   "do mind the wet bit.")),
        dict(id="cb_fp_big_things", title="Too Many Big Things",
             desc=("From the lookout again, and underlined so hard that the pencil's gone through: I keep a list of what "
                   "I can see from the tower, and it's meant to fit on one page. Today it's gone over. There's "
                   "ankylosaurs on the road, gorillas on the rocks, pterrordax on everything, and I've counted more "
                   "devilsaurs than I've got fingers to hold up. Please get my list back onto one page. Signed, Lookout "
                   "Jonty, Marshal's Refuge."),
             objectives=[K("Ashfoot Ankylosaur", 3, RIDGE, "Ashfoot Ankylosaurs in the Cinder Fields"),
                         K("Ridge Gorilla", 4, RIDGE, "Ridge Gorillas on the ridge"),
                         K("Ridge Pterrordax", 4, RIDGE, "Ridge Pterrordax on the ridge"),
                         K("Ridge Devilsaur", 2, RIDGE, "Ridge Devilsaurs near the Third Pylon")],
             accept=("If the ground starts shaking, that isn't on my list, that's the king. You want to be in the trees "
                     "for that one."),
             done=("One page, with room for a drawing at the bottom, so I've drawn you. Marks are under the board. The "
                   "drawing's not very good.")),
        dict(id="cb_fp_wasp_wings", title="Wings for Fizzy",
             desc=("A goblin's writing, in three colours of ink and with a very hopeful diagram: a wasp the size of a dog "
                   "can hover in a hot wind and carry another wasp, and I can't get one lousy barrel off the ground. It's "
                   "got to be the wings. The Gorishi Wasps out at the Slithering Scar have the big clear ones, and the "
                   "reavers grow a small stiff pair that they never use. I need both kinds, and I need them with no "
                   "holes in. Signed, Fizzy Quillbucket, Marshal's Refuge."),
             objectives=[F("cb_fp_wasp_wing", 8, "Silithid Wings from Gorishi Wasps and Gorishi Reavers")],
             items={"cb_fp_wasp_wing": ("Silithid Wing", "A clear, stiff wing as long as your arm. It hums very quietly "
                                        "if you hold it up to the wind.", ["Gorishi Wasp", "Gorishi Reaver"])},
             accept=("Hit them anywhere that isn't a wing. I know it's mostly wing, and I didn't say it'd be easy."),
             done=("It got off the ground! It went straight in through the inn window, and Dossie isn't speaking to me, but it flew. Marks are under the "
                   "board, if they're not on the roof.")),
        dict(id="cb_fp_dinner_rounds", title="Lunch for the Lonely Ones",
             desc=("More of the gravy handwriting, and this time there's a list: some of our people sit out on that ridge "
                   "all day by themselves, and they forget that they've got stomachs. So I leave a basket for them, and "
                   "today my knees say that I'm not going. Take one to the druid's rocks by the Slithering Scar. Leave "
                   "one at the Third Pylon where Brunna does her sums, and one in the Cinder Fields for whichever "
                   "professor's stuck out there. Signed, Big Hanno, Marshal's Refuge."),
             objectives=[X(RIDGE, "The Slithering Scar", "Leave a basket by the Slithering Scar"),
                         X(RIDGE, "The Third Pylon", "Leave a basket at the Third Pylon"),
                         X(RIDGE, "The Cinder Fields", "Leave a basket in the Cinder Fields")],
             accept=("Put a stone on the lid. The gorillas can undo a knot, but they haven't worked out stones."),
             done=("All three baskets came back empty, and one's got a note in it that says 'more pie'. Marks are under "
                   "the board, and so is a bit of the pie.")),
    ],
])

# =====================================================================================================================
# THE UNDERSTORY (53-55). The posters: Lampwright Odda Kettlestone, Dr. Pilar Almagro, Runekeeper Brunna Flintlock, Karna
# Marshal, Torwa Pathfinder, Dr. Renata Falk, Clem Priddy, Herbalist Suri Wexley, Spraggle Frock.
# =====================================================================================================================
ZONES["understory"] = dict(name="The Understory", sets=[
    [
        dict(id="cb_us_moss_and_lantern", title="Wanted: Moss-and-Lantern", group=True,
             desc=("A lampwright's notice, on good paper, with a smear of glowing green across the top: the biggest of the "
                   "mossbacks has walked in under the lamps and she won't walk out again. We call her Moss-and-Lantern. "
                   "She sat down on the main cable, and half the Lamp Garden's been dark for two days. I've asked her "
                   "nicely, and I've pushed, and I've tried a carrot. Take a group, because she's older than the lamps "
                   "are and she isn't afraid of anybody. Signed, Odda Kettlestone, Lampside Camp."),
             objectives=[BOSS("Moss-and-Lantern", UNDER, "Kill Moss-and-Lantern in the Moss Fields")],
             accept=("She's slow, but when she decides to sit on somebody, she means it. Get them out from under her "
                     "quickly."),
             done=("The lamps came back on one after the other, all down the garden, and I'm not ashamed to say that I "
                   "clapped. Your pouch is under the board.")),
        dict(id="cb_us_lamp_garden", title="Moths Round the Lamps",
             desc=("The same hand, a little crosser: there's a wonderful thing about a lamp that's burned for ten thousand "
                   "years, and it's that every moth in the world knows about it. They put the glass out with their dust. "
                   "The bloodpetals have grown up the posts, the drones are trying to sort the bloodpetals, and the "
                   "mossbacks come and eat the mess. I can only clean one lamp at a time. Please thin them all out for "
                   "me. Signed, Odda Kettlestone, Lampside Camp."),
             objectives=[K("Garden Moth", 4, UNDER, "Garden Moths in the Lamp Garden"),
                         K("Lamplit Bloodpetal", 4, UNDER, "Lamplit Bloodpetals in the Lamp Garden"),
                         K("Garden Sorting Drone", 3, UNDER, "Garden Sorting Drones"),
                         K("Understory Mossback", 3, UNDER, "Understory Mossbacks in the Moss Fields")],
             accept=("Don't breathe in when one of the moths goes off. It's only dust, but you'll be glowing for a week."),
             done=("Nine clean lamps, and I could read my own writing by them. It isn't very good, is it? Marks are under "
                   "the board.")),
        dict(id="cb_us_quiet_water", title="What's Under the Blind Water",
             desc=("Pinned by a professor from Spain who writes very fast and underlines the frightening parts: nothing in "
                   "the Blind Water has ever needed eyes, so everything that lives in it listens instead. The crocolisks lie on the "
                   "bottom and wait for a footstep. The crabs feel you through the stones. The drones walk through the "
                   "shallows as if none of that mattered, and the keepers from the Long Gallery come down to see what "
                   "the noise is. I've got samples to take on that shore. Signed, Pilar Almagro, the Nursery."),
             objectives=[K("Blind Water Crocolisk", 4, UNDER, "Blind Water Crocolisks"),
                         K("Blind Water Crab", 4, UNDER, "Blind Water Crabs"),
                         K("Garden Sorting Drone", 3, UNDER, "Garden Sorting Drones along the shore"),
                         K("Gallery Keeper", 2, UNDER, "Gallery Keepers from the Long Gallery")],
             accept=("Throw a stone in first and then stand somewhere else. It's a cheap trick, and it's worked on them "
                     "every single time."),
             done=("I got all my samples, and I still have both my boots. That's never happened on the same day before. "
                   "Marks are under the board.")),
        dict(id="cb_us_moss", title="A Bag of Bright Moss",
             desc=("A herbalist's round, unhurried writing: the moss that grows on the mossbacks isn't like any other moss "
                   "in the crater. It keeps its light for a month after it's picked, and if you mash it up it takes the "
                   "sting out of a burn. We get a lot of burns here. The moths carry bits of it off for their nests, so "
                   "you'll find it on them as well. Fill a bag for me, please. Signed, Suri Wexley, Marshal's Refuge."),
             objectives=[F("cb_us_bright_moss", 8, "Bright Moss from Understory Mossbacks and Garden Moths")],
             items={"cb_us_bright_moss": ("Bright Moss", "A damp handful of moss that glows a soft green, bright enough to "
                                          "read by if you hold it close.", ["Understory Mossback", "Garden Moth"])},
             accept=("Pull it off gently and keep it damp. If it's gone dim, then it's no use to me, but the children like "
                     "it."),
             done=("That's three pots of salve, and a lamp for Spraggle, who doesn't like the dark. Marks are under the "
                   "board, and mind the green fingerprints.")),
        dict(id="cb_us_lamp_walk", title="Walk the Lamps",
             desc=("From the lampwright, in pencil, and in a hurry: I've got a list of every lamp down here, and somebody's "
                   "got to go and see which ones are lit. Start at the Old Stair and work along through the Lamp Garden. "
                   "Then go out by the Moss Fields, where the posts lean, and see whether they've leaned any more. You "
                   "don't have to fix anything, you've just got to look up. Signed, Odda Kettlestone, Lampside Camp."),
             objectives=[X(UNDER, "The Old Stair", "Check the lamps at the Old Stair"),
                         X(UNDER, "The Lamp Garden", "Check the lamps in the Lamp Garden"),
                         X(UNDER, "The Moss Fields", "Check the leaning posts in the Moss Fields")],
             accept=("Count the dark ones out loud as you go. It passes the time, and most of what's down there will take "
                     "you for a machine."),
             done=("There's four out and one flickering, and that's two better than last week. I'll get my ladder. Marks "
                   "are under the board.")),
    ],
    [
        dict(id="cb_us_the_listener", title="Wanted: The One That Listens", group=True,
             desc=("This one's written very small, and there's a line at the top asking you not to read it out loud: there's "
                   "an old stalker in the Pale Wood that doesn't hunt with the others. They call her The One That "
                   "Listens. She stood outside the Lampside tents on Tuesday, for the whole night, and she learned who "
                   "snores. I don't want to find out what she's going to do with that. Take a group and go quietly. "
                   "Signed, Torwa Pathfinder, Marshal's Refuge."),
             objectives=[BOSS("The One That Listens", UNDER, "Kill The One That Listens in the Pale Wood")],
             accept=("She'll go for whoever's making the most noise. Decide who that's going to be before you get there."),
             done=("Everyone at Lampside slept last night, and they all snored, and nothing came. Your pouch is under the "
                   "board. I've written this at a normal size.")),
        dict(id="cb_us_pale_wood", title="Nobody Goes to the Pale Wood",
             desc=("In a young woman's clear, firm writing, with the date and the hour beside it: my father's rule was that "
                   "nobody goes into a place until somebody's counted what comes out of it. So I've sat at the edge of "
                   "the Pale Wood and counted. There were stalkers and spinners, and moths with pieces missing. A crab "
                   "had walked up out of the water, and I think it was running away. That's too many. Signed, Karna "
                   "Marshal, Marshal's Refuge."),
             objectives=[K("Lampless Stalker", 5, UNDER, "Lampless Stalkers in the Pale Wood"),
                         K("Pale Wood Spinner", 4, UNDER, "Pale Wood Spinners"),
                         K("Garden Moth", 3, UNDER, "Garden Moths"),
                         K("Blind Water Crab", 2, UNDER, "Blind Water Crabs out of the water")],
             accept=("They don't mind a light at all, so don't trust yours. If it goes quiet all round you, put your back "
                     "against something."),
             done=("I sat there again this morning, and in one hour I counted two moths and a leaf. Marks are under the "
                   "board, and I've put you down in the book.")),
        dict(id="cb_us_nursery", title="They Won't Leave the Beds Alone",
             desc=("A professor's quick writing, and it slopes more and more as it goes on: every bed in the Nursery is "
                   "empty, and every bed gets made again each morning. The attendants do it. I'd leave them to it, but "
                   "yesterday one of them tried to put me in. The keepers hold the door for them, the drones write down "
                   "that I'm here, and a mossback's fallen asleep in the doorway. I'd like to do my work without being "
                   "tucked in. Signed, Pilar Almagro, the Nursery."),
             objectives=[K("Nursery Attendant", 5, UNDER, "Nursery Attendants in the Nursery"),
                         K("Gallery Keeper", 2, UNDER, "Gallery Keepers"),
                         K("Garden Sorting Drone", 3, UNDER, "Garden Sorting Drones"),
                         K("Understory Mossback", 2, UNDER, "Understory Mossbacks")],
             accept=("They'll sing to you, and it's lovely, and you mustn't sit down. I sat down, and I lost two hours."),
             done=("I worked all day, and nobody told me that it was bedtime. I did miss the singing a little, at the end. "
                   "Marks are under the board.")),
        dict(id="cb_us_hush_plates", title="The Little Brass Plates",
             desc=("A palaeontologist's writing, very neat, with a stain on it that's probably coffee: every attendant and "
                   "every keeper down there has a small brass plate on it with a mark. I had two of them in my hand last "
                   "week, and Brunna says that they're names. I don't mean numbers, I mean names. Somebody sat down and "
                   "thought of one for each of them. I'd like to have the whole list before they're all worn smooth. "
                   "Signed, Renata Falk, Marshal's Refuge."),
             objectives=[F("cb_us_name_plate", 8, "Name Plates from Nursery Attendants and Gallery Keepers")],
             items={"cb_us_name_plate": ("Keeper's Name Plate", "A brass plate no longer than your thumb. The mark on it's "
                                         "been polished by somebody, over and over, for a very long time.",
                                         ["Nursery Attendant", "Gallery Keeper"])},
             accept=("They're on the inside of the left wrist. You'd only ever see one if you were holding its hand."),
             done=("Brunna's read me all eight. One of them's called something like 'Goes Gently', and I had to go for a "
                   "walk. Marks are under the board.")),
        dict(id="cb_us_doors", title="Try Every Handle",
             desc=("The runekeeper's print, with a rubbing of a door handle taking up half the page: there are doors down "
                   "there that were shut last week and aren't now, and there are some that went the other way. I want to "
                   "know which are which. Go to the Hall Door and see how it's standing. Walk down the Long Gallery and "
                   "try what's there. Then look in at the Nursery, and shut whatever's been left open. Signed, Brunna "
                   "Flintlock, Marshal's Refuge."),
             objectives=[X(UNDER, "The Hall Door", "See how the Hall Door's standing"),
                         X(UNDER, "The Long Gallery", "Try the doors in the Long Gallery"),
                         X(UNDER, "The Nursery", "Look in at the Nursery")],
             accept=("You'll want to knock first. I can't tell you why, but the ones who knock have all come back."),
             done=("There's two open and one shut, and one that wasn't there before, is that right? Then I'll need a "
                   "bigger page. Marks are under the board.")),
    ],
    [
        dict(id="cb_us_zeshk", title="Wanted: Wall-Mother Zeshk", group=True,
             desc=("Written on the back of a map, and you can see the map through it: the hole in the Broken Wall doesn't "
                   "stay the size that we leave it. There's a big silithid that lives in the gap, and we've called her "
                   "Wall-Mother Zeshk, because she lays her eggs in the wall itself and the wall falls down when they "
                   "hatch. She's brought down thirty feet of it since the new moon. Take a group, and bring somebody who "
                   "can clear a crowd. Signed, Karna Marshal, Marshal's Refuge."),
             objectives=[BOSS("Wall-Mother Zeshk", UNDER, "Kill Wall-Mother Zeshk at the Broken Wall")],
             accept=("When the wall behind her starts to crack, that's the eggs. You've got about a breath before they're "
                     "all awake."),
             done=("I measured the gap this morning, and it's the same as it was last night. I measured it twice. Your "
                   "pouch is under the board.")),
        dict(id="cb_us_broken_wall", title="Hold the Broken Wall",
             desc=("A list, really, from somebody who's been writing lists since she was six: Gorishi Wallbreakers, digging. "
                   "Gorishi Vanguards, standing behind them. Gorishi Swarmers, all over the ceiling. Two keepers have "
                   "walked down from the Long Gallery, and they're only standing there and watching it happen. I don't "
                   "know whose side they're on, and I'd like fewer of everybody. Signed, Karna Marshal, Marshal's "
                   "Refuge."),
             objectives=[K("Gorishi Wallbreaker", 4, UNDER, "Gorishi Wallbreakers at the Broken Wall"),
                         K("Gorishi Vanguard", 4, UNDER, "Gorishi Vanguards at the Broken Wall"),
                         K("Gorishi Swarmer", 4, UNDER, "Gorishi Swarmers at the Broken Wall"),
                         K("Gallery Keeper", 2, UNDER, "Gallery Keepers from the Long Gallery")],
             accept=("Keep the wall on your left hand, and then nothing can get round behind you. My father taught me that "
                     "one."),
             done=("We've got the near side back, and I've put a chair there. It's a silly thing to be proud of, but it's "
                   "our chair. Marks are under the board.")),
        dict(id="cb_us_spraggle", title="Spraggle's Shortcut",
             desc=("In crayon, and every letter's a slightly different size: I went for a walk, and I went down some stairs, "
                   "and I found the best shortcut there is! It's got big mushrooms, and it goes past the water. There's "
                   "only four bad things on it. There's bitey turtles, and there's spiders, and there's a pinchy one, "
                   "and there's one with no eyes that came right up and smelled my hat. If you did something about them, "
                   "then I could use it every day! Signed, Spraggle Frock, Marshal's Refuge."),
             objectives=[K("Understory Mossback", 4, UNDER, "The bitey turtles in the Moss Fields"),
                         K("Pale Wood Spinner", 4, UNDER, "The spiders in the Pale Wood"),
                         K("Blind Water Crab", 3, UNDER, "The pinchy ones by the Blind Water"),
                         K("Lampless Stalker", 3, UNDER, "The ones with no eyes")],
             accept=("Don't tell Torwa! He goes a funny colour when I talk about the stairs."),
             done=("Torwa found out, and I'm not allowed to use the shortcut, but you can! Your marks are under the board, "
                   "and I've put a mushroom with them. Don't eat it.")),
        dict(id="cb_us_resin", title="Priddy's Drawer",
             desc=("A fossil hunter's scrawl, with the prices worked out down the side: everybody back home would've sold "
                   "their mother for one good piece of amber with a bug in it. Down at the Broken Wall the bugs make the "
                   "stuff fresh. The wallbreakers sweat it, and the swarmers have it all over their feet. I'm not "
                   "selling it. I've got a drawer, that's all, and I'd like to see it full once in my life. Signed, Clem "
                   "Priddy, Marshal's Refuge."),
             objectives=[F("cb_us_fresh_resin", 8, "Fresh Resin from Gorishi Wallbreakers and Gorishi Swarmers")],
             items={"cb_us_fresh_resin": ("Fresh Resin", "A soft orange lump that's still warm. There's something small in "
                                          "the middle of it, and it looks surprised.",
                                          ["Gorishi Wallbreaker", "Gorishi Swarmer"])},
             accept=("Let it set in the open air for a bit before you put it in your pocket. I've only got the one pair of "
                     "trousers now."),
             done=("It's full, right to the front. I've opened it and shut it about thirty times this morning. Marks are "
                   "under the board, friend.")),
        dict(id="cb_us_water_line", title="How High's the Water?",
             desc=("The professor from the Nursery, in green ink: the Blind Water goes up and down, and there isn't any rain "
                   "in here and there isn't any moon. I want to know what it's listening to. Go and stand on the shore of "
                   "the Blind Water and see where the wet line is. Do the same down at the Pale Wood, where it seeps in "
                   "among the roots, and once more at the Broken Wall. Signed, Pilar Almagro, the Nursery."),
             objectives=[X(UNDER, "The Blind Water", "Find the wet line at the Blind Water"),
                         X(UNDER, "The Pale Wood", "Find the wet line in the Pale Wood"),
                         X(UNDER, "The Broken Wall", "Find the wet line at the Broken Wall")],
             accept=("Mark it with chalk and don't stand there admiring it. The shore's a good place to be heard from."),
             done=("It's gone up by a hand since yesterday, in all three places, at the same hour. I don't have an answer, "
                   "and I haven't been this happy in months. Marks are under the board.")),
    ],
])
