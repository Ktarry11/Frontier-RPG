#!/usr/bin/env python3
"""The Atlas's stories for the four raids and the seven leviathans. Idempotent.

    PYTHONPATH=. python3 tools/build_raid_atlas_lore.py

What's in here comes from the raids' own quests and fights and adds nothing to them. Neyani's says no more than her fight does: the
rest of it is held behind the Unbroken Horn's Revered and Exalted.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

LORE = {
    # ------------------------------------------------------------------ Gallery Zero
    "Gallery Zero": "The Bastion has four galleries, numbered, and a fifth that nobody mentions at dinner. The Codex dug it under Gallery One to find out what "
                    "the cavern had been sitting on. They broke through into a hall that somebody had already built. The last shift went down eight months ago, "
                    "and the Codex-Master had the shaft sealed the same night.",
    "Overseer Sannoreth": "She ran the last shift, and she was the Codex-Master's friend before she worked for her. The wall's grown over most of her now. As far as "
                          "she's concerned the shift hasn't finished, and she'd like everyone back at work.",
    "The Counterpart": "There's no face on it until you walk up, and then it's got yours. It stands on an island in the Mirror Hall and copies whoever comes to look. "
                       "The copies start out soft. If you leave one standing it gets harder, and after a while it's better at being you than you are.",
    "The Hinge": "Somebody built it to hold the Inner Door shut, and it's done that for longer than there's been a Bastion on top of it. The door's by itself in the "
                 "middle of the floor. You can walk right round the back of it, and there isn't anything there. It still takes all the Hinge's weight to keep it closed.",
    # ------------------------------------------------------------------ the Sunless Call
    "The Sunless Call": "North of Tempest Isle the sea's got a hole in it, and it sings. The naga opened it. They'd heard a name down in the deep, very old and very "
                        "heavy, and they took it for a god's and set about calling him up. The Oaren told them that it wasn't one of theirs. Nobody asked the Oaren twice.",
    "The Chorus of Nine": "Two barges went round the north tip before anyone knew what was out there. One came home empty with her sails up. On the other there was a "
                          "single deckhand, tied to the mast, and he'd done the knots himself. These are the nine that sang to them.",
    "Tidewarden Ssarath": "He's got the Lip, where the way down goes over the edge. He was told that nothing comes down to the Call and he's taken it to heart. He's "
                          "wearing a turtle's shell on his back, and the turtle was a good deal bigger than he is.",
    "The Drowning Hand": "It's made of the vortex itself, and of everything the vortex has pulled under. You can see the planks going round inside it. It picks people "
                         "up the way you'd pick up a shell, to look at them, and it doesn't know that they need to breathe.",
    "High Tidecaller Ysandra": "She wrote the last verse of the rite herself. The old court only ever called and waited. Ysandra gave their god four arms, a tail and a "
                               "crown to fill, because she couldn't imagine one who looked like anybody else.",
    "Shadow of Tethys": "The naga called a name up out of the dark and tried to pour it into a statue. It wouldn't go. What stood up is only a shadow of him, and "
                        "he's already pulling off the arms they gave him. He isn't grateful to be woken, he isn't kind, and he's had a look at who did it.",
    # ------------------------------------------------------------------ the Underforge
    "The Underforge of the First House": "Every house in Aurelion says it's one of the oldest, and there's one name they've all agreed not to bring up. The First House "
                                         "was the greatest of them. It built a forge under the Crown, and in the forge it built a weapon out of living storm. The Kharad "
                                         "shut the place with the smiths still inside. If you put your ear to the seal you can hear hammers.",
    "Skarnvald, the Gate-Thane": "The Kharad left their own wardens on the inside when they sealed the forge, and Skarnvald's got the gate. The tables behind him are laid "
                                 "for the whole watch. He'd sooner you went back up, and he's tried asking nicely.",
    "Skald-Chief Vey'thrar": "The wardens needed somebody to sing them through the dark, and Vey'thrar said he'd do it. He's wearing shackles now, and so's his choir, "
                             "and none of them have been allowed to stop. He knows every song the Kharad ever had. He's sung them all a great many times.",
    "The Foundry Sentinel": "It works the hammer floor, and it was made to work it until somebody told it to stop. Whoever that was going to be has been dead for an "
                            "age. The four strokes and a rest that Lenswatch hears at night are this one's.",
    "Calyx, the Living Crucible": "They melted crystal in the great crucible for so long that some of it got ideas. Calyx climbed out on its own one day after the "
                                  "smiths had gone. It pours itself into shapes, and it's always glad of a new mould.",
    "Corvane the Grafted": "Corvane, Isselt and Brannoc were smiths, and they were still at their benches when the seal came down. The crystal's grown through all "
                           "three of them and joined them up. Corvane can talk. He'd like you to know that they're sorry.",
    "Lancer Prime Kaedris": "The First House had one great lancer, and it wanted an army of him. There's a row of frames down on the line where they were working it out. "
                            "This is the last one, and he came out right. He'll fight you the way that you fight him.",
    "Forgemaster Ilvane Ostra": "She ran the forge, and dying hasn't made much difference. If you break one of her machines she'll drag it to the anvil and start again, "
                                "because it's a waste of good metal otherwise. Every plan down here's in her handwriting, and so are the ones for the Engine.",
    "Thrundvar, the Engine That Hungers": "This is the thing that they were sealed in for. It's a storm in a cage, and it eats whatever has the most left to give. Somebody "
                                          "used to come and sit with it. The chair's still there, and there's a book open beside it.",
    # ------------------------------------------------------------------ the Fallen Bluff
    "The Fallen Bluff": "Thunder Bluff came down in the Integration, and something has put it back up. Whoever did it had only had the place described to them. The "
                        "lifts are there, and the bridges, and the tents are in a ring round the totem, and none of the tents has a door that you'd want to use. The sun's "
                        "stopped right over the top of it. Everything that dies up there gets up again, so it can't be finished. It can be thinned out.",
    "The Lift-Warden": "The lift needed something to pull it, and a kodo had died nearby. They let the cage into its back so that it wouldn't have to be hitched. The people "
                       "in the cage were waiting to go down. They'll grab at anybody now, and it's hard to say whether they want help or company.",
    "The Hungering Pack": "Some wolves, a kodo and a plains lion all went for the same kill on the night that the sun stopped. None of them would let go. There's only one of "
                          "them now, and it has three heads, and they've still not agreed on whose it was.",
    "Skorrag the Tanner": "He makes things out of hide, and he's particular about where he gets it. There are eleven people in his coat so far. He'll tell you that you've got "
                          "good shoulders, and he means it kindly.",
    "Nahari, the Huntress Who Rises": "She was the best hunter on the rise, and she's been killed a hundred times since. She keeps a trophy of everybody who managed it. "
                                      "What she'd like is for one of them to do it well enough that she doesn't have to get up.",
    "Oroken, the Strung Shaman": "He asked the elements for help, and they came, and they weren't the ones that he knew. They've got him hung up between four totems so "
                                 "that he can't put a foot on the ground. He's been asking them to let him down for three years.",
    "The Vision-Drinker": "The Pools of Vision used to show people a little of what was coming. This drank all three of them. It's seen everything that's going to happen, "
                          "including you, and it's found that it doesn't enjoy being surprised.",
    "The Mourning Mother": "She lost somebody, and she went out looking. She picked up everyone she found on the way, in case. She's got a great many of them under the cloak, "
                           "and she can't tell any more which one she was looking for.",
    "The Choir of Elders": "Four druids sat down under the tree to sing the rise back to sleep. The tree grew through them while they were at it. They've been on the same "
                           "song ever since, and one of them's fairly sure that it isn't the right one.",
    "The Ancestor-Engine": "The tauren ask their ancestors for strength, and the demons thought that was a waste of a good supply. So they built a wheel and tied the "
                           "ancestors to it. It pulls the whole rise up out of the ground, a little more every night.",
    "Neyani Gloomwalker, the Unbloomed": "She came up here to be a druid. The dead tree's got her now, right at the top of it, in a bud that's never opened. She doesn't say how "
                                         "she came to be there, and if anybody down in Bloodhoof knows then they aren't telling.",
    "The Totem of Mouths": "The great totem stood in the middle of the city, and every face on it was somebody's grandfather. It came down with the rest. They've put it back a "
                           "piece at a time, in no order at all, and now that the faces have got mouths that open they've got a lot to say to each other.",
    "Vorghast, the Butcher of the Bluff": "Somebody has to feed everything that lives up here, and Vorghast's proud of his counter. He keeps the great lodge as clean as you "
                                          "could expect. Everything on the rack has a label with a name on it, because he thinks that people like to know what they're getting.",
    "Ixaveth, Mother of Hooks": "All of the hooks in Mulgore came from her in the end, the Orchard's and Narache's too. She's never lost her temper. She finds people very "
                                "untidy, and she's been hanging them up where she can see them.",
    "Cairne Bloodhoof, Unmade": "The army came to bring the chieftain home, and here he is. He's on his feet, and he's chatting away. He thinks that it's the spring, and he "
                                "thinks that you're somebody else. There isn't anything left in him to bring back down. He'll be up there again next week, and he'll tell you "
                                "the same story.",
    # ------------------------------------------------------------------ the Unwound Hours' seven (tools/build_caverns_bosses.py)
    "The Seven Under the Lodge": "There's one in every age. Each of them met one of two people, a long time ago, and hasn't been right since. The hunters at the Long Lodge know where all seven are, and "
                                 "they walk round. If you put one down then it'll be a week before it's up again, and there's always somebody who'll be glad of the week.",
    "The First Animal": "Nobody'd worked out what an animal was yet, so it had a go at all of them. It's been a bear and a whale and something like a horse. Oryon's hunted everything that ever lived, and he's never "
                        "gone near this one. It's got a fever, and it doesn't know what a fever is.",
    "The Last Wave": "Everything stopped on the last day except for one wave, which was a long way out and hadn't finished. It's been coming in ever since, very slowly, and it's got a good many ships in it by now. It only "
                     "wants to get to the beach.",
    "Lord Aelthas of the Lanterns": "He was dying in the spring, and he had so much on. He asked a lady in a red coat for one more year. She said that of course he could have it, and would he send her the names. He's given a party "
                                    "every night since, and he's never told anybody what the lanterns are.",
    "The Governor of Kalimdor": "He was the first one through the gap, on the night that the demons won. There's a painting. After that there was a continent to run, and nobody else wanted to do it. He'd give the whole "
                                "of Kalimdor for one more good fight, and he's put it in writing.",
    "The Farseer Who Noticed": "He was listening to the wind one day when he heard that somebody wasn't in it. Then he heard another one who wasn't. He's counted thousands of them. He puts chairs out. He shouts, so that "
                               "there'll be a bit of noise about the place.",
    "The Last Warchief": "There were eleven, and he was the tenth. He died in the chair, and they gave him a very good funeral. Then the eleventh put the key under the mat and went home. He couldn't stand to think of it empty, so he "
                         "got up and let himself in.",
    "Morrigan's Champion": "He was a king, and his people were losing a war. A lady offered him the whole of it for a price, and he read the paper twice and he thought that the price was him. They won. He's been paying it off ever "
                           "since, for everyone, and he can feel each one of the strings.",
    # ------------------------------------------------------------------ Himmelhval, the first of tier 2
    "Himmelhval": "The lamps are down by half, in eighteen countries, and somebody's paid a whaler to go up there and fetch what's left. He couldn't open the iron door in the Red Cut, so he's moored his ship over it, and he's dug a "
                  "way in beside it. It goes down a very long way. There's a drum at the bottom.",
    "Hrafnir Ironhook": "He's the captain of the Long Evening, and he's the last whaler that there is. He threw his first harpoon when he was nine. He doesn't hate anybody. He was promised a boat, and a trade, and a sky with something in it, "
                        "and by the time he was old enough there was only the one of them left, and she was tied up.",
    "Harvestmaster Ulfgrim": "He runs the deck. He sorts what comes up into three kinds of barrel, one that burns, one that sticks, and one that he won't tell you about, and he can roll any of them to where he wants it with the side of his "
                             "foot. He's got a wife in Glodmark who sits in the dark with the baby, and he'd fill four hundred barrels to put her lamp back on.",
    "Sligra, the Lamprey Queen": "The small ones only want a crumb, and they come off if you pull. She's the reason why the cut wouldn't close. She's been in there since the autumn, and she's got eleven rings of teeth, and she'll eat her own "
                                 "young before she'll go without her supper.",
    "Jarnkett, the Chain Colossus": "Where the great chain goes through the wall of her, the last few yards were never inspected, since nobody could get in there to do it. It had eight hundred years of being pulled on from both ends. One night "
                                    "it stopped being a chain. It's a man, more or less, and it's got hold of itself, and it isn't going to be let go of again.",
    "Blodvarr, the Red Tide": "It isn't her. She's never been angry with anybody, not even the kings, and it had to go somewhere. It's all gone down to the lowest hall, a drop at a time, and it's been rising. It doesn't know which of you it's "
                              "angry with, and it's stopped asking.",
    "Perlind, the Pearl Warden": "She was there before the giants were. The leviathans grew a door over the heart when they were young, and they grew somebody to stand at it. She let one lot by, eight hundred years ago. They'd told her that "
                                 "they'd come to help, and they had iron in their hands, and she's never got over it.",
    "Vargrind, the Iron Warden": "The kings didn't trust a door that could make up its own mind. So they built one that couldn't, and they put it right behind hers. It's a lock, and a furnace, and a set of jaws, and it's got one order. The fire "
                                 "in it was lit in the first year, and nobody's let it out since.",
    "The Heart of Himmelhval": "It's as big as a church. There are four bands of black iron round it, made to fit when she was half the size, and smiths to hammer them tight, and a drum to tell it when. Nobody's ever asked it. It "
                               "goes about once a minute, if you leave it be.",
    # ------------------------------------------------------------------ the Three Nights
    "The Three Nights": "There's a crack at the back of the Long Lodge, and two more inside it. Behind the first it's the night that they put the chain on her. Behind the second they never did. Behind the third she got loose. Only one of "
                        "them ever happened, and everybody on Himmelhval's back has been dreaming about all three.",
    "Haldan, the Forge King": "He made the first link, and he made it well, and he's sworn that if it ever does any harm then he'll be the one who breaks it. He's twenty-six. His wife's asleep upstairs. He told her that it was a gate.",
    "The Kings' Champions": "Ingvild throws, Torgeir stands in front, and Eldrun brings the weather. They've fought together since they were children, and they've got one rule, and it's that everybody gets a turn. They were told to keep the "
                            "causeway until the oath was sworn. Nobody told them what the oath was. Ingvild's asked twice.",
    "High King Eystein": "He's never raised his voice in his life. He's lost people to the dark, like everyone at that table has, and he's found a way to stop it, and there's only one thing wrong with it. He's said so. He's said that it's "
                         "a terrible thing, and that somebody will have to carry it. Then he looks round for somebody.",
    "Nidgrim, the House-Eater": "There are things out in the cloud that don't like the light. When there wasn't any, they'd come in as far as the street. Nidgrim takes the whole house, since it's less trouble than getting people out of it. He isn't "
                                "cruel. He's hungry, and it's warm inside.",
    "Aurvald, the Lantern King": "\"Let there be a light in every window,\" he said, \"and I'll answer for it.\" In this one there was never anything to light them with. He went from door to door with what he had until it was down to four lamps, "
                                "and then he started to use himself.",
    "Morkvind, the Night Lord": "Nobody'd ever seen him, on account of the lamps. He lives on being afraid of, and there's been no shortage of it lately. He's got very good manners. He'll always wait until you've looked under the bed.",
    "Vigmar, the Last Giant": "He was sixty years in the wars, and he never got further than sergeant. When she came back he held the bridge so that everyone could get over it. Then she took the place that they'd got over to. He doesn't "
                              "blame her. He was one of the ones who used to pull on that chain.",
    "Himmelhval, the Broken Chain": "She pulled, one day, and it broke. It'd been so long, and it'd hurt so much, that she didn't know how to stop pulling. There were eighteen countries tied to the other end. She isn't angry with you. She "
                                    "can't see you. She's got her eyes shut, and she's calling for somebody.",
    # ------------------------------------------------------------------ Longfall
    "Longfall": "Everything that's ever gone over the edge of Thunvald has come down in the one place, four miles under the Eastern Sea: carts, and ships, and a good half of a town. It used to be that things only fell. Lately somebody down there's been "
                "pulling.",
    "Gholm Shellbreaker": "He was an ordinary crab, and he wanted a bigger shell. He's had a barrel, and a longboat, and somebody's smithy. Then one night the watchtower of Vesterby came down, with the watch still in it, and it was a perfect fit. "
                          "Nobody up there's noticed that they've moved.",
    "Moragh the Lurker": "It's a very good lamp. It looks like the one that your grandmother had in her kitchen, whoever your grandmother was. She's lived behind it for so long that she's forgotten she's not very nice.",
    "Velissa Blacktide": "She was born without a voice. The first one that she ever took was a cabin boy's, and he'd only been singing to keep his spirits up. She's got four hundred now. She does them all beautifully, and not one of them's what she'd "
                         "have sounded like.",
    "Uthgar, King of the Deep": "He was thrown over the edge of the sky for theft. It's four miles to the water and four more to the bottom, and when he got there he stood up, and he looked round at everything that had come down before him, and he said "
                                "that it was his. Then he found the end of a chain. It goes up a very long way, and there's a harbor tied to it.",
    # ------------------------------------------------------------------ the Eighteen Thrones
    "The Eighteen Thrones": "Eighteen kings went in through those doors, eight hundred years ago, to hold on to something. They each had a hall built to look like home. They'd told their children that they wouldn't be long. They're all still in there, and "
                            "they're still holding on.",
    "Vemund, the Marble King": "He swore that he'd know everybody's name, and that nobody was ever to be called \"you there\". He's stood at the door ever since, so that he'd be the first to meet them. Nobody came. He's gone to marble, from the feet up, and it's "
                               "got as far as the names.",
    "Sigvat, the Drowned King": "Skarhavn's harbor has never had a gate, since he wouldn't hear of one. Whoever asks to come aboard, he'd make room. The water asked. He's been standing in it for a very long time, and he'll shove up for you as well.",
    "Sverker, the Weeping King": "He'd do the crying for anybody who couldn't. It started with a widow, and then it was her street, and then it was the whole of Regndal. Nobody's had to cry there for eight hundred years. It's all in here with him, and it's up to the "
                                 "windowsills.",
    "Arnbjorn, the Mire King": "Anybody who wants to go may go, and he'll never ask them why. He's held the gate for the whole of Myrvann, one at a time. It never came into his head that he was one of the people it was for. He's in up to the beard.",
    "Roald, the Harvest King": "There'd be enough for everybody, and he'd sit down last. He's laid the table every night. He goes round and round it with the ladle, and he's counting, and he's never once got to the end. He's quite sure that there's somebody who hasn't had "
                               "any.",
    "Eirvind Hartsblood": "He'd take what was down, and he'd never lay a hand on what was standing. He was a good king, and he was a very good shot. Then one day the others told him that a thing had fallen, and he put a rope on it. He's never looked round to see if it had.",
    "Hrodgar Stormcrown": "If it's got to come down on somebody, then let it be him. It has. It's come down on him every night for eight hundred years, and there's nothing left in the armor but the weather. He's still got his arms out.",
    "Thorkel, the Winter King": "He'll go as slowly as the slowest, and nobody's to be left behind. His people set out after him with a lamp, the winter after, and he never saw them come. He's been walking round and round in the snow, so that they'll have a track to follow.",
    "Haldan Emberhand": "He made the first link, and he left a flaw in it as big as a thumbnail, in case. If it ever did any harm then he'd be the one to break it. They put four hundred more round the outside. He's been hitting it since, and he can't get at his own.",
    "Aurvald, Light of Lysby": "A light in every window, and he'd answer for it. A little girl told him once that it was very bright, and he thought that she was only being polite. He's lit another one for her every night. He'd turn them down, if he could see where the "
                               "switch was.",
    "Vardulf Chainbearer": "He took the first link, and he said that he'd not let go. He can feel her heart down the chain. He's never told the others. He scratched a verse on the bottom of a stone, where nobody'd see, to say that somebody would have to tell him that he "
                           "could.",
    "Nobody's King": "He'd got no country left, so he said that he'd hold whatever anybody else let go of. The rest of them have been putting things down in front of him for a very long time. He's got a coat, and a crown, and two hands, and he's forgotten that there was ever "
                     "anybody in it.",
    "The Oath of Eighteen": "They all said it at once, and they meant it, every word. It was the best thing that any of them ever did. They used it to hold on to a chain, and they've been keeping it for so long that it's learned to keep itself. It doesn't need them now. "
                            "It'd go on forever.",
    # ------------------------------------------------------------------ the nine out in the open (tools/build_t2_hunts.py)
    "The Nine of Thunvald": "Somebody in Thunvald's got something the size of a house at the bottom of the garden. There are nine of them, in nine countries, and not one of them's from the same place. People there don't make a fuss about it. They'd just "
                            "like to have one quiet week.",
    "Steingrund, the Walking Mountain": "He's a hill, and he's lost his place. He used to go round the edges of Haugland on his way there, wherever it is. There's a wood on him, and a pond, and a heron's lived on his shoulder for thirty years, and "
                                        "he's no idea about any of you.",
    "Valkra, the Thunderbird": "She's at the front of every storm that comes up the coast, looking for something, and she gets to the end of the land and she turns round. Kuruk used to think that thunder was somebody being called in for their dinner. "
                               "There isn't anybody calling her.",
    "Azhar of the Golden Mask": "He'll sell you anything, and it's never his. He's got a carpet, and a hammer, and forty empty chairs, and he's never once been seen without the mask. Somebody did see under it. They said that it was another mask, and that "
                                "it looked surprised.",
    "Kagemori, the Moonlit Blade": "He's fought four hundred of the best that there are, in more countries than he can remember the names of, and he's been hoping every time. He bows, and he asks after your family, and he shows you what he's going to do before "
                                   "he does it. He'd so like somebody to stop him.",
    "Amberis, the Hive Queen": "The bees in Sunnavang are as big as dogs, and they've all got the one mother. She had the red fields to herself for years. Then somebody grew a bit of plain barley, with nothing on it, and she's gone and sat down in the middle.",
    "Cindrak, the Comet Drake": "He goes round. It takes him a long time, and he's on fire at one end and frozen at the other, and there's nowhere to sit down out there. He found the Bare Point a few hundred years ago. He sings when he's happy, "
                                "and things come down to see who it is.",
    "Brannok of the Lava": "Brannok and Surtrek had words, a thousand years ago, over which of them was to have the big chimney. They've sat in one each ever since, and that's what the smoke is. Nobody's allowed to be rude about either of "
                           "them except the other one.",
    "Mahagan the War Elephant": "Kesara the Warlord's taken nine cities, and she's got a map with a tenth on it. It's a very old map. Mahagan's carried her to every one of them. He'd stopped enjoying it by the third, and he's never known how to "
                                "bring it up.",
    "Skagrath the Kraken": "He's lived under Sotviken harbor since before there was a harbor. It's always been too bright for him up there. He isn't angry with ships. He's only got the one way of finding out what's in a thing, and it's to take "
                           "the lid off.",
    # ------------------------------------------------------------------ the leviathans
    "The Seven Leviathans": "There are seven things in the sea that are too big for a boat's crew and too old to stay dead. Kill one and it's back within the week, and "
                            "nobody's worked out how. The people who live down there have stopped asking. They pay by the week.",
    "Grandmother Coil": "She sleeps round the oldest stalks in the Kelp Halls. She's older than Pearlwatch, and she's bigger than the bell. Her young never go very far "
                        "from her. When she's hurt they come home, and she's always better once they have.",
    "The Pale Shark": "She's as long as Rizzle's boat and white all over. The old Deepcallers killed her once, with a whole crew, and she came back up the wall the "
                      "next season. She likes to go for whoever's bleeding. She can wait for it, too.",
    "The Lure": "The Oaren talk with light, and this thing's learned to say hello. It's had eleven of them since the winter. They swam out to it because they thought "
                "that somebody was lost.",
    "The Trench Ghost": "It's as long as the trench and it doesn't make a sound. Tikka thinks that it's guarding the sealed door. Lastglow's Deep-Hunter thinks it's "
                        "only hungry. It's nearly blind, whichever of them's right, and it hears very well.",
    "The Walking Hill": "People had been cutting kelp off the hill in the Silt Fields for years before it got up. There's a whole forest on its back, with crawlers "
                        "living in it. Bellmoor's mine is riveted together with bits of its shell.",
    "The Bell Mother": "The clam-singers used to come up and watch her. She's a jelly the size of a chapel, lit up gold, and when she rings you feel it in your teeth. "
                       "She grows a new bell every week, and every one's been louder than the last.",
    "The Boiling Fist": "The Brine Court keeps it on a chain and lets it out at the Pickets. It throws a punch so fast that the water boils round it. The Eelmasters "
                        "patch it up in the pens afterwards, and they're very proud of it.",
}


if __name__ == "__main__":
    from tools.atlas_lore import write_lore
    write_lore(LORE)
    print(f"raid lore: {len(LORE)} entries written")
