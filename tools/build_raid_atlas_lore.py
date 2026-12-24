#!/usr/bin/env python3
"""The Atlas's stories for the three raids and the seven leviathans. Idempotent.

    PYTHONPATH=. python3 tools/build_raid_atlas_lore.py

What's in here comes from the raids' own quests and fights and adds nothing to them. The Fallen Bluff isn't in it.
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
