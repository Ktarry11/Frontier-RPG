"""
Callboard dailies, batch I: the sea's Deep Coral and Darklight Abyss (tools/callboard_content.py has the rules).

Kyle, 11 Dec 2026: "Callboard quests" for the sea. A set is one elite (one of the map's three rares), two kill
notices, one gather and one other. The posters are the Wall-Bell's people (Bellkeeper Noz Tallowbrass, Malia Fonoti,
Witch Doctor Jahmu, Light-Reader Halia Kealoha, Rigger Totes Sprocketsea), Tidelight's Oaren (the Captain of the
Wardens, the Light-Mage of the Well, the War-Leader, the Elder of the Pearl Light, the Warden of the Day's Watch),
written out by Halia or Professor Ama Owusu, the Last Bell's (Mother Gizzel Tallowbrass, Hana Kaito, Doctor Ines Varga,
Bone-Seer Tikka) and Lastglow's (the Warden of the Vigil, the Deep-Hunter, the Ward-Keeper, the Chief Mourner, the
Trench Scout), written out by Listener Vex. Nothing here goes near the sea's hidden places.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

WALL, GARD, MARCH = "The Reef Wall", "The Coral Gardens", "The Brine Marches"
PLAINS, TRENCH = "The Glow Plains", "The Lantern Trench"

# =====================================================================================================================
# THE REEF WALL. Rares: Old Hammerhead (the Shark's Run), the Duchess of Spines (the Fan Ledges), Kingband (the Lip).
# The Pale Shark is the leviathans' weekly, not the board's.
# =====================================================================================================================
ZONES["reef_wall"] = dict(name="The Reef Wall", sets=[
    [
        dict(id="cb_rw_hammerhead", title="Wanted: Old Hammerhead", group=True,
             desc=("A notice in Malia Fonoti's quick, looping hand: Old Hammerhead runs the Shark's Run like he "
                   "owns it, and the reef sharks follow him like a gang. He's knocked two divers off the ledges "
                   "with that head of his. Back home we'd have sung to a shark like him and left him alone, but "
                   "this isn't home. Signed, Malia Fonoti, the Wall-Bell."),
             objectives=[BOSS("Old Hammerhead", WALL, "Kill Old Hammerhead on the Shark's Run")],
             accept=("He rams before he bites. When he backs off, get out of the way, because he's coming straight "
                     "through."),
             done=("The Run's quieter, and the sharks are scattered without him. I sang to him anyway, after. "
                   "Marks are under the board.")),
        dict(id="cb_rw_ledges", title="Clear the Ledges",
             desc=("Malia's hand again: the wall-divers rest on the ledges between drops, and every ledge has "
                   "something on it this week. Kraits on the Lip, lionfish on the Fan Ledges, groupers at the Foot "
                   "and sharks on the Run in between. A diver who can't rest on a ledge doesn't make it to the "
                   "bottom. Signed, Malia Fonoti."),
             objectives=[K("Banded Sea Krait", 4, WALL, "Banded Sea Kraits on the Lip"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Fan Ledges"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers at the Foot of the Wall"),
                         K("Reef Shark", 3, WALL, "Reef Sharks on the Shark's Run")],
             accept=("Work down the wall, ledge by ledge. Don't skip one, or it'll be full again when you come back "
                     "up."),
             done=("Every ledge clear from the Lip to the Foot. Two divers made it to the bottom today and touched "
                   "it. Marks are under the board.")),
        dict(id="cb_rw_chain_kraits", title="Kraits in the Chains",
             desc=("Pinned by Rigger Totes Sprocketsea with a shackle-pin: the bell hangs off the Lip on four "
                   "chains, and the sea kraits nest in the links by the dozen. The lionfish come up to eat the "
                   "kraits' young, the groupers come up to eat the lionfish, and the scouts from the Swim-Through "
                   "come up to watch the whole thing. One chain goes and we swing, two go and we fall. Signed, "
                   "Rigger Totes Sprocketsea."),
             objectives=[K("Banded Sea Krait", 4, WALL, "Banded Sea Kraits in the chains on the Lip"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Lip"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers on the Fan Ledges"),
                         K("Brine Court Scout", 3, WALL, "Brine Court Scouts in the Swim-Through")],
             accept=("Don't hit the chains. Hit the things in them. I've had to explain the difference before."),
             done=("Four chains, no kraits, and the bell's hanging straight. My aunt Grindla would be proud, and "
                   "she's never proud. Marks are under the board.")),
        dict(id="cb_rw_supply_tins", title="Supply Tins the Groupers Ate",
             desc=("A notice in Noz Tallowbrass's careful goblin print: the wall groupers swallow anything that "
                   "drifts down the wall, and that includes the bell's supply tins. Every tin they swallow is still "
                   "in one piece inside them, which is good news for me and bad news for the groupers. The sharks "
                   "eat the groupers sometimes, so check them too. Signed, Bellkeeper Noz Tallowbrass, the "
                   "Wall-Bell."),
             objectives=[F("cb_rw_supply_tin", 8, "Supply tins from Wall Groupers and Reef Sharks")],
             items={"cb_rw_supply_tin": ("Swallowed Supply Tin", "A dented tin of biscuits, still sealed, that has "
                                         "had a very strange week.", ["Wall Grouper", "Reef Shark"])},
             accept=("The groupers swim slow when they're full. That's how you know which ones have a tin inside."),
             done=("Eight tins, all sealed, and the biscuits are fine. A bit fishy, but fine. Marks are under the "
                   "board.")),
        dict(id="cb_rw_wall_survey", title="Down the Wall",
             desc=("Light-Reader Halia Kealoha's hand: the Oaren in the gardens asked me, in the long gold glow "
                   "they use for a favour, whether the wall's light-posts are still standing. They put them along "
                   "the ledges long before the Deepcallers came. Swim down from the Lip to the Fan Ledges and the "
                   "Foot of the Wall and look for them. Signed, Halia Kealoha, Light-Reader, the Wall-Bell."),
             objectives=[X(WALL, "The Lip", "Look for the light-posts on the Lip"),
                         X(WALL, "The Fan Ledges", "Look for the light-posts on the Fan Ledges"),
                         X(WALL, "The Foot of the Wall", "Look for the light-posts at the Foot of the Wall")],
             accept=("They're small and pale, and they glow very faintly. You'll only see them if you stop."),
             done=("Two still glowing and one dark, you say. The Oaren will want to relight the dark one, and "
                   "they'll make a ceremony of it. Marks are under the board.")),
    ],
    [
        dict(id="cb_rw_duchess", title="Wanted: The Duchess of Spines", group=True,
             desc=("A notice in Malia's hand with a lionfish spine taped to it as a warning: there's a lionfish on "
                   "the Fan Ledges as big as a sail, and the divers call her the Duchess of Spines. She doesn't eat "
                   "divers, she just won't let anyone touch her ledge. Her spines put Ika in bed for a week, and "
                   "Ika never stays in bed. Signed, Malia Fonoti."),
             objectives=[BOSS("The Duchess of Spines", WALL, "Kill the Duchess of Spines on the Fan Ledges")],
             accept=("Her venom stacks. Clean it off quick, and don't let anyone carry more than a little of it."),
             done=("The Fan Ledges are open, and Ika's back on her feet and furious she missed it. Marks are under "
                   "the board.")),
        dict(id="cb_rw_run_sharks", title="Sharks on the Run",
             desc=("Witch Doctor Jahmu's notice, in a troll's broad hand: da reef sharks came up da wall because "
                   "somet'ing bigger be swimmin' below dem. Dey be on da Run and da ledges, wit' da groupers and da "
                   "lionfish scatterin' ahead of dem. I don't want dem gettin' used to da bell. Signed, Witch Doctor "
                   "Jahmu, da Wall-Bell."),
             objectives=[K("Reef Shark", 4, WALL, "Reef Sharks on the Shark's Run"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers at the Foot of the Wall"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Fan Ledges"),
                         K("Banded Sea Krait", 3, WALL, "Banded Sea Kraits on the Lip")],
             accept=("Sharks don't like bein' hit on da nose. Hit dem dere first and see how dey feel about it."),
             done=("Da sharks be back down where dey belong. Da big t'ing below dem is still dere, but dat's a "
                   "different notice. Marks be under da board.")),
        dict(id="cb_rw_swim_through", title="The Swim-Through Watchers",
             desc=("Noz Tallowbrass's print: the Brine Court's scouts have taken to hiding in the Swim-Through and "
                   "counting who goes up and down the wall. The kraits nest round them, the groupers lurk at the "
                   "far end and the lionfish come in when it's quiet. I'd like my divers counted by me and nobody "
                   "else. Signed, Bellkeeper Noz Tallowbrass."),
             objectives=[K("Brine Court Scout", 4, WALL, "Brine Court Scouts in the Swim-Through"),
                         K("Banded Sea Krait", 3, WALL, "Banded Sea Kraits in the Swim-Through"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers in the Swim-Through"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Fan Ledges")],
             accept=("The scouts hide in the dark at the bends. Come round every bend ready."),
             done=("Nobody counting from the Swim-Through tonight, except me, and I count very well. Marks are "
                   "under the board.")),
        dict(id="cb_rw_krait_venom", title="Krait Venom for the Doctor",
             desc=("Jahmu's broad hand again: da krait venom stops a heart cold, mon, but a drop of it in da right "
                   "brew stops a fever. Doctor Varga down at da Last Bell wants it for her medicine chest, and I "
                   "want some for mine. Da lionfish have venom too, weaker, and it'll do for da young ones. Signed, "
                   "Witch Doctor Jahmu."),
             objectives=[F("cb_rw_venom_sac", 8, "Venom sacs from Banded Sea Kraits and Ledge Lionfish")],
             items={"cb_rw_venom_sac": ("Krait Venom Sac", "A tiny sac of clear venom. Keep it well away from your "
                                        "mouth.", ["Banded Sea Krait", "Ledge Lionfish"])},
             accept=("Cut da sac out whole. If it bursts, wash your hands in da open water and don't touch your "
                     "eyes."),
             done=("Enough venom for a year of fevers, split two ways. Da doctor sends her t'anks up da wall. Marks "
                   "be under da board.")),
        dict(id="cb_rw_chain_check", title="Check the Chains",
             desc=("Totes again, with a shackle-pin: I check the bell's four chains every day, but I can't check "
                   "where they're anchored, because they're anchored down the wall. Swim down to the Lip, the Fan "
                   "Ledges and the Swim-Through where they're pinned and look for rust or cracking. A cracked pin "
                   "is the end of the bell. Signed, Rigger Totes Sprocketsea."),
             objectives=[X(WALL, "The Lip", "Check the chain anchors on the Lip"),
                         X(WALL, "The Fan Ledges", "Check the chain anchors on the Fan Ledges"),
                         X(WALL, "The Swim-Through", "Check the chain anchors by the Swim-Through")],
             accept=("Look at the pins, not the chains. The chains are mine, and I already know they're fine."),
             done=("One rusty pin by the Swim-Through, and I'm off down there with a new one. That's a bell saved, "
                   "probably. Marks are under the board.")),
    ],
    [
        dict(id="cb_rw_kingband", title="Wanted: Kingband", group=True,
             desc=("Totes's shackle-pin on a hasty note: there's a sea krait on the Lip as thick as my leg, banded "
                   "gold where the others are black, and he's made the top chain his. The divers call him Kingband. "
                   "He bit my uncle's boot clean through and my uncle's still angry about the boot. Signed, Rigger "
                   "Totes Sprocketsea."),
             objectives=[BOSS("Kingband", WALL, "Kill Kingband on the Lip")],
             accept=("His bite stops you moving. Bring someone who can clean a poison, and bring them close."),
             done=("Kingband's off the chain, and my uncle's got a new boot. Everyone's happy, especially the "
                   "chain. Marks are under the board.")),
        dict(id="cb_rw_full_wall", title="The Whole Wall Today",
             desc=("Malia's looping hand: we're sending every wall-diver down at once tomorrow, to map the bottom. "
                   "I want the wall clear first, top to bottom. Kraits, lionfish, sharks, groupers, and the scouts "
                   "if they're about. Signed, Malia Fonoti."),
             objectives=[K("Banded Sea Krait", 4, WALL, "Banded Sea Kraits on the Lip"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Fan Ledges"),
                         K("Reef Shark", 3, WALL, "Reef Sharks on the Shark's Run"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers at the Foot of the Wall")],
             accept=("Leave a light on every ledge you clear, so the divers know which ones are safe."),
             done=("Lights on every ledge, and a map of the bottom by sunset. We'll name a ledge after you. Marks "
                   "are under the board.")),
        dict(id="cb_rw_run_and_foot", title="The Run and the Foot",
             desc=("Halia's hand: the Oaren won't come up past the Foot of the Wall while the sharks own the Run, "
                   "and I can't learn their light if they won't come up. Sharks on the Run, groupers at the Foot, "
                   "kraits and lionfish on the ledges between. The Oaren say please, in a glow I'm still learning. "
                   "Signed, Halia Kealoha, Light-Reader."),
             objectives=[K("Reef Shark", 4, WALL, "Reef Sharks on the Shark's Run"),
                         K("Wall Grouper", 3, WALL, "Wall Groupers at the Foot of the Wall"),
                         K("Banded Sea Krait", 3, WALL, "Banded Sea Kraits in the Swim-Through"),
                         K("Ledge Lionfish", 3, WALL, "Ledge Lionfish on the Fan Ledges")],
             accept=("The Oaren will be watching from below. Don't be surprised if they glow when you win."),
             done=("Three Oaren came up to the Foot this evening and glowed at me for an hour. I understood almost "
                   "half of it. Marks are under the board.")),
        dict(id="cb_rw_shark_teeth", title="Teeth for the Bell",
             desc=("Noz Tallowbrass's print: my brother Fizzik hangs a shark's tooth over the Air-Bell's door for "
                   "luck, and he says it's why his bell's never sunk. Mine doesn't have one, and I'd like a dozen so "
                   "I can be luckier than him. The hammerheads' kin and the groupers both have good teeth. Signed, "
                   "Bellkeeper Noz Tallowbrass."),
             objectives=[F("cb_rw_shark_tooth", 8, "Teeth from Reef Sharks and Wall Groupers")],
             items={"cb_rw_shark_tooth": ("Reef Shark Tooth", "A triangular tooth with a saw edge. Noz will hang it "
                                          "over a door.", ["Reef Shark", "Wall Grouper"])},
             accept=("Big ones, please. Fizzik's is big, and I need mine to be bigger."),
             done=("Eight teeth, and the biggest is bigger than Fizzik's. I'll be writing to tell him tonight. "
                   "Marks are under the board.")),
        dict(id="cb_rw_bell_rounds", title="The Bell's Rounds",
             desc=("Noz's print, the formal version: the Wall-Bell's keeper walks the wall's ledges once a week to "
                   "see that every diver's left a mark of their passing. I'm a goblin, so I don't walk anywhere "
                   "I can pay someone else to. Swim the Lip, the Shark's Run and the Foot of the Wall and look for "
                   "the divers' chalk. Signed, Bellkeeper Noz Tallowbrass."),
             objectives=[X(WALL, "The Lip", "Look for the divers' chalk on the Lip"),
                         X(WALL, "The Shark's Run", "Look for the divers' chalk on the Shark's Run"),
                         X(WALL, "The Foot of the Wall", "Look for the divers' chalk at the Foot of the Wall")],
             accept=("The chalk's on the rock at eye height. If it's missing, a diver didn't pass, and I'll worry."),
             done=("Chalk on every ledge, so every diver passed. That's a good week for the bell. Marks are under "
                   "the board.")),
    ],
])

# =====================================================================================================================
# THE CORAL GARDENS. Rares: Mother Thornback (the Tended Beds), Eight-Hands Ola (the Spawning Terraces), Barnaby the
# Bumphead (the Garden Gate).
# =====================================================================================================================
ZONES["coral_gardens"] = dict(name="The Coral Gardens", sets=[
    [
        dict(id="cb_cg_thornback", title="Wanted: Mother Thornback", group=True,
             desc=("A notice in Halia's hand, translating for the Elder of the Pearl Light: the crown-of-thorns in "
                   "the Tended Beds have a mother, as big as a table and covered in thorns as long as a hand. She "
                   "eats a whole bed of coral in a night, and her young follow her and eat the rest. The elder glows "
                   "a deep red when she speaks of it, which I'm told means grief. Signed, Halia Kealoha, for the "
                   "Elder of the Pearl Light."),
             objectives=[BOSS("Mother Thornback", GARD, "Kill Mother Thornback in the Tended Beds")],
             accept=("Don't touch her thorns. They break off in you, and they keep stinging."),
             done=("The beds are growing again, and the elder glowed a gold I've never seen her glow. Marks are "
                   "under the board.")),
        dict(id="cb_cg_beds", title="The Beds Are Being Eaten",
             desc=("The Captain of the Wardens, written out by Halia: the crown-of-thorns eat the coral, the "
                   "bumpheads crunch it, the octopuses steal the lamp-pearls from among it, and the Court's "
                   "coral-cutters take whole branches away. The wardens can't be everywhere. The captain asks for "
                   "help in the short, sharp light the wardens use for orders. Signed for the Captain of the "
                   "Wardens."),
             objectives=[K("Crown-of-Thorns Devourer", 4, GARD, "Crown-of-Thorns Devourers in the Tended Beds"),
                         K("Bumphead Brute", 3, GARD, "Bumphead Brutes at the Garden Gate"),
                         K("Garden Octopus", 3, GARD, "Garden Octopuses on the Spawning Terraces"),
                         K("Brine Court Coral-Cutter", 3, GARD, "Brine Court Coral-Cutters in the Tended Beds")],
             accept=("The wardens say to kill the cutters before they get away with a branch. A cut branch never "
                     "grows back."),
             done=("Not one branch lost today, and the wardens are standing a little straighter. Marks are under "
                   "the board.")),
        dict(id="cb_cg_terraces", title="Trouble on the Terraces",
             desc=("Halia's hand, for the Light-Mage of the Well: the Spawning Terraces are where the coral spawns, "
                   "and the octopuses have moved in to eat the spawn. The cutters follow to steal the young coral, "
                   "and the bumpheads crunch whatever's left. Something bleached is growing down near the Shelf, "
                   "and the light-mage won't say what it is. Signed, Halia Kealoha, for the Light-Mage of the Well."),
             objectives=[K("Garden Octopus", 4, GARD, "Garden Octopuses on the Spawning Terraces"),
                         K("Brine Court Coral-Cutter", 3, GARD, "Brine Court Coral-Cutters on the Spawning Terraces"),
                         K("Bumphead Brute", 3, GARD, "Bumphead Brutes at the Garden Gate"),
                         K("Pallid Polyp", 3, GARD, "Pallid Polyps on the Lightless Shelf")],
             accept=("The octopuses change colour to match the coral. Look for coral that's looking back at you."),
             done=("The spawn's safe for this cycle, and the light-mage glowed something long and complicated. I "
                   "think it was a thank you. Marks are under the board.")),
        dict(id="cb_cg_lamp_pearls", title="Lamp-Pearls the Octopuses Took",
             desc=("The Warden of the Day's Watch, through Halia: the octopuses in the gardens steal lamp-pearls "
                   "out of the light-posts and hide them in their dens. Every pearl that goes missing is a post that "
                   "goes dark. The bumpheads swallow them by accident, too. Signed for the Warden of the Day's "
                   "Watch."),
             objectives=[F("cb_cg_lamp_pearl", 8, "Lamp-pearls from Garden Octopuses and Bumphead Brutes")],
             items={"cb_cg_lamp_pearl": ("Stolen Lamp-Pearl", "A small pearl that glows a steady, gentle white. It "
                                         "belongs in a light-post.", ["Garden Octopus", "Bumphead Brute"])},
             accept=("The wardens say to hold the pearls to the light. A real lamp-pearl glows back."),
             done=("Eight posts lit again tonight, and the whole terrace glows. The Watch is grateful. Marks are "
                   "under the board.")),
        dict(id="cb_cg_grove_walk", title="Walk the Grove Path",
             desc=("Halia's hand, for the Elder of the Pearl Light: the Oaren walk from the Lantern Grove to the "
                   "Garden Gate and the Tended Beds every evening, and the elder asks that someone walk it ahead of "
                   "them tonight. I asked why, and she glowed something I couldn't follow. I think she just likes "
                   "to know the way is walked. Signed, Halia Kealoha."),
             objectives=[X(GARD, "The Lantern Grove", "Start at the Lantern Grove"),
                         X(GARD, "The Garden Gate", "Walk on to the Garden Gate"),
                         X(GARD, "The Tended Beds", "Walk on to the Tended Beds")],
             accept=("Walk slowly, please. The Oaren never hurry on the path, and they'll notice if you do."),
             done=("The elder walked it behind you and glowed the whole way. It was lovely to watch. Marks are "
                   "under the board.")),
    ],
    [
        dict(id="cb_cg_ola", title="Wanted: Eight-Hands Ola", group=True,
             desc=("A notice in Malia's looping hand: there's an octopus on the Spawning Terraces the divers call "
                   "Eight-Hands Ola, after a cousin of mine who could do three things at once. This one does eight. "
                   "She's stolen half the lamp-pearls on the terraces and a diver's knife, and she keeps the knife "
                   "where you can see it, which is just rude. Signed, Malia Fonoti."),
             objectives=[BOSS("Eight-Hands Ola", GARD, "Kill Eight-Hands Ola on the Spawning Terraces")],
             accept=("She'll ink the water so you can't see. Keep swinging, because she'll still be there."),
             done=("The knife's back with its diver and the pearls are back in their posts. My cousin would be "
                   "proud of the name. Marks are under the board.")),
        dict(id="cb_cg_cutters", title="Stop the Coral-Cutters",
             desc=("The War-Leader of the Wardens, through Halia, in a light the wardens call hard: the Brine "
                   "Court's coral-cutters come into the gardens every night and leave with branches. The octopuses "
                   "and bumpheads make cover for them, and the crown-of-thorns eat what they drop. The war-leader "
                   "wants them stopped. Signed for the War-Leader of the Wardens."),
             objectives=[K("Brine Court Coral-Cutter", 4, GARD, "Brine Court Coral-Cutters in the Tended Beds"),
                         K("Garden Octopus", 3, GARD, "Garden Octopuses on the Spawning Terraces"),
                         K("Bumphead Brute", 3, GARD, "Bumphead Brutes at the Garden Gate"),
                         K("Crown-of-Thorns Devourer", 3, GARD, "Crown-of-Thorns Devourers in the Tended Beds")],
             accept=("The war-leader says the cutters come in at the Gate. Meet them there."),
             done=("No branches left the gardens last night. The war-leader glowed once, short and bright, and "
                   "Halia says that's a salute. Marks are under the board.")),
        dict(id="cb_cg_shelf", title="Pallid Growth on the Shelf",
             desc=("Jahmu's broad hand, up from the wall for this one: da pallid polyps be spreadin' up off da "
                   "Lightless Shelf, mon, and da garden beasts be runnin' from dem. Octopuses, bumpheads and "
                   "crown-of-thorns all pushed up into da beds. I can hear da polyps whisperin' from here. Signed, "
                   "Witch Doctor Jahmu."),
             objectives=[K("Pallid Polyp", 4, GARD, "Pallid Polyps on the Lightless Shelf"),
                         K("Garden Octopus", 3, GARD, "Garden Octopuses pushed up from the Shelf"),
                         K("Crown-of-Thorns Devourer", 3, GARD, "Crown-of-Thorns Devourers in the Tended Beds"),
                         K("Bumphead Brute", 3, GARD, "Bumphead Brutes at the Garden Gate")],
             accept=("Don't listen to da polyps. Whatever dey say, it ain't meant for you."),
             done=("Da polyps be pushed back to da Shelf's edge, and da whisperin's quieter. It ain't gone, mon. "
                   "It never is. Marks be under da board.")),
        dict(id="cb_cg_thorns", title="Thorns for the Wardens",
             desc=("The Captain of the Wardens, through Halia: crown-of-thorns spines make the best spear-points "
                   "the wardens have ever used, and the old ones are worn down to nothing. The captain asks for "
                   "spines, and Halia asks you to wear gloves. The cutters carry spare points too, taken from the "
                   "wardens' own dead. Signed for the Captain of the Wardens."),
             objectives=[F("cb_cg_thorn_spine", 8, "Spines from Crown-of-Thorns Devourers and Coral-Cutters")],
             items={"cb_cg_thorn_spine": ("Crown-of-Thorns Spine", "A spine as long as your hand and sharp enough to "
                                          "go through a shell.", ["Crown-of-Thorns Devourer",
                                                                  "Brine Court Coral-Cutter"])},
             accept=("Halia here: please, gloves. I've pulled enough spines out of people this month."),
             done=("Eight new spear-points, and the wardens are drilling with them already. Marks are under the "
                   "board.")),
        dict(id="cb_cg_blue_holes", title="The Gardens' Edges",
             desc=("Professor Ama Owusu's neat hand, a linguist who came down to learn the Oaren's light: the "
                   "Oaren have words for every edge of the gardens, and I'm trying to match the words to the places. "
                   "Swim to the Garden Gate, the Spawning Terraces and the edge of the Lightless Shelf and tell me "
                   "what you see. I'll do the rest with a notebook. Signed, Professor Ama Owusu, Tidelight."),
             objectives=[X(GARD, "The Garden Gate", "Look over the Garden Gate"),
                         X(GARD, "The Spawning Terraces", "Look over the Spawning Terraces"),
                         X(GARD, "The Lightless Shelf", "Look over the edge of the Lightless Shelf")],
             accept=("Describe the light at each, not the coral. The Oaren name places by their light."),
             done=("Bright at the Gate, busy on the Terraces and nothing at all at the Shelf. That matches three "
                   "words I've been stuck on for a month. Marks are under the board.")),
    ],
    [
        dict(id="cb_cg_barnaby", title="Wanted: Barnaby the Bumphead", group=True,
             desc=("A notice in a goblin hand, signed by Pearl-Broker Zinny of Tidelight: there's a bumphead at the "
                   "Garden Gate the size of a skiff, and the goblins call him Barnaby because he looks like a "
                   "Barnaby. He headbutts anything that comes through the Gate, including my customers. Barnaby has "
                   "to go, and I say that with real affection. Signed, Pearl-Broker Zinny, Tidelight."),
             objectives=[BOSS("Barnaby the Bumphead", GARD, "Kill Barnaby the Bumphead at the Garden Gate")],
             accept=("He rams you senseless if you stand still. Keep moving, and don't stand in front of the Gate."),
             done=("My customers came through the Gate this morning without a single bruise. I'll miss Barnaby, a "
                   "little. Marks are under the board.")),
        dict(id="cb_cg_gate", title="Hold the Garden Gate",
             desc=("The Captain of the Wardens, through Halia: the Garden Gate is where the gardens begin, and the "
                   "wardens hold it. This week the bumpheads are crunching the gateposts, the octopuses are stealing "
                   "the gate-pearls, and the cutters are slipping through behind them. The crown-of-thorns have "
                   "started on the beds just inside. Signed for the Captain of the Wardens."),
             objectives=[K("Bumphead Brute", 4, GARD, "Bumphead Brutes at the Garden Gate"),
                         K("Garden Octopus", 3, GARD, "Garden Octopuses at the Garden Gate"),
                         K("Brine Court Coral-Cutter", 3, GARD, "Brine Court Coral-Cutters in the Tended Beds"),
                         K("Crown-of-Thorns Devourer", 3, GARD, "Crown-of-Thorns Devourers in the Tended Beds")],
             accept=("Stand with the wardens at the Gate. They'll glow when something's coming."),
             done=("The Gate's held, and the wardens put a new pearl in the post with your name in light. Marks are "
                   "under the board.")),
        dict(id="cb_cg_beds_and_shelf", title="From the Beds to the Shelf",
             desc=("Halia's hand, tired: the light-mage wants the gardens cleared from the Tended Beds all the way "
                   "down to the Shelf, so the Oaren can tend the coral that grows closest to the dark. The "
                   "crown-of-thorns are in the beds, the octopuses on the terraces, the polyps on the Shelf and the "
                   "cutters everywhere. I'll be there to translate if anything glows at you. Signed, Halia Kealoha."),
             objectives=[K("Crown-of-Thorns Devourer", 4, GARD, "Crown-of-Thorns Devourers in the Tended Beds"),
                         K("Garden Octopus", 3, GARD, "Garden Octopuses on the Spawning Terraces"),
                         K("Pallid Polyp", 3, GARD, "Pallid Polyps on the Lightless Shelf"),
                         K("Brine Court Coral-Cutter", 3, GARD, "Brine Court Coral-Cutters on the Spawning Terraces")],
             accept=("Start in the beds. The light-mage says the Shelf's last because it's the worst."),
             done=("The Oaren tended the deep coral this evening for the first time in a season. The light-mage "
                   "wept light, which I'd never seen. Marks are under the board.")),
        dict(id="cb_cg_bleached", title="Bleached Coral for the Light-Mage",
             desc=("The Light-Mage of the Well, through Halia: the pallid polyps glow in a pattern that isn't the "
                   "Oaren's, and the light-mage wants to study the bleached coral they grow on. The octopuses have "
                   "been carrying bits of it into their dens, which the light-mage finds very worrying. Bring "
                   "pieces from both. Signed, Halia Kealoha, for the Light-Mage of the Well."),
             objectives=[F("cb_cg_bleached_coral", 6, "Bleached coral from Pallid Polyps and Garden Octopuses")],
             items={"cb_cg_bleached_coral": ("Bleached Coral", "A twist of coral gone white as bone. It glows, very "
                                             "faintly, in a pattern you don't recognise.",
                                             ["Pallid Polyp", "Garden Octopus"])},
             accept=("Carry it wrapped. The light-mage says it shouldn't be in the light too long."),
             done=("The light-mage has it under a dark cloth, and she won't let anyone near it. Whatever she saw, "
                   "she didn't like. Marks are under the board.")),
        dict(id="cb_cg_post_check", title="Count the Light-Posts",
             desc=("The Warden of the Day's Watch, through Halia: the light-posts in the gardens go out one by one "
                   "when the pearls are stolen, and the Watch counts them every morning. Today the Watch is short "
                   "of wardens. Swim the Tended Beds, the Spawning Terraces and the Garden Gate and count the posts "
                   "that are dark. Signed for the Warden of the Day's Watch."),
             objectives=[X(GARD, "The Tended Beds", "Count dark posts in the Tended Beds"),
                         X(GARD, "The Spawning Terraces", "Count dark posts on the Spawning Terraces"),
                         X(GARD, "The Garden Gate", "Count dark posts at the Garden Gate")],
             accept=("A dark post is easy to spot in the gardens. It's the only thing down there that isn't "
                     "glowing."),
             done=("Four dark posts, which is fewer than yesterday. The Watch glowed its thanks, short and "
                   "practical. Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE BRINE MARCHES. Rares: Captain Nerezza (the Barracks of the Crowned Eel), Eelmaster Szoth (the Spawning Pens), the
# Unbowed Sentinel (the Crowned Way).
# =====================================================================================================================
ZONES["brine_marches"] = dict(name="The Brine Marches", sets=[
    [
        dict(id="cb_bm_nerezza", title="Wanted: Captain Nerezza", group=True,
             desc=("The War-Leader of the Wardens, through Halia, in the hard light: Captain Nerezza commands the "
                   "Barracks of the Crowned Eel, and her guards are the ones who raid the gardens. The war-leader "
                   "says the Barracks were the Oaren's once, and she won't say more than that. She wants Nerezza "
                   "gone from them. Signed for the War-Leader of the Wardens."),
             objectives=[BOSS("Captain Nerezza", MARCH, "Kill Captain Nerezza in the Barracks of the Crowned Eel")],
             accept=("Nerezza fights in front of the queen's statue. The war-leader says not to damage the statue's "
                     "base, and won't say why."),
             done=("The Barracks are leaderless for a while, and the war-leader stood very still at the news. Marks "
                   "are under the board.")),
        dict(id="cb_bm_pickets", title="Break the Pickets",
             desc=("Malia's looping hand, down from the wall: the Pickets are the Court's front line, royal guard "
                   "with crowned eels on leashes. Behind them the eelmasters drive more eels out of the pens, and "
                   "the tidecallers sing the guards on. The Oaren can't go near the Marches while the Pickets stand. "
                   "Signed, Malia Fonoti."),
             objectives=[K("Brine Court Royal Guard", 4, MARCH, "Brine Court Royal Guard at the Pickets"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels at the Pickets"),
                         K("Brine Court Eelmaster", 3, MARCH, "Brine Court Eelmasters in the Spawning Pens"),
                         K("Brine Court Tidecaller", 3, MARCH, "Brine Court Tidecallers on the Crowned Way")],
             accept=("Kill the eels before the guards. A guard without his eel is just a naga with a spear."),
             done=("The Pickets are broken, for today anyway. The Oaren came as far as the trench edge to watch. "
                   "Marks are under the board.")),
        dict(id="cb_bm_pens", title="Empty the Spawning Pens",
             desc=("The Captain of the Wardens, through Halia: the eelmasters breed crowned eels in the Spawning "
                   "Pens and send them out against the gardens. The royal guard watch the pens and the tidecallers "
                   "sing over the young. Every eel that leaves the pens comes to the gardens eventually. Signed for "
                   "the Captain of the Wardens."),
             objectives=[K("Brine Court Eelmaster", 4, MARCH, "Brine Court Eelmasters in the Spawning Pens"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels in the Spawning Pens"),
                         K("Brine Court Royal Guard", 3, MARCH, "Brine Court Royal Guard at the Pickets"),
                         K("Brine Court Tidecaller", 3, MARCH, "Brine Court Tidecallers in the Barracks")],
             accept=("The wardens say the eelmasters carry goads. Take the goads away and the eels forget who "
                     "they belong to."),
             done=("The pens are quiet, and the eels have scattered into the trenches. The gardens will be calmer "
                   "for a week. Marks are under the board.")),
        dict(id="cb_bm_court_orders", title="Orders Off the Guard",
             desc=("Noz Tallowbrass's careful print: the royal guard carry written orders, scratched on thin shell, "
                   "and Halia can read a bit of the Court's script now. The tidecallers carry the ones that matter. "
                   "I'd like to know what the queen's telling her people about the Wall-Bell. Signed, Bellkeeper "
                   "Noz Tallowbrass."),
             objectives=[F("cb_bm_shell_order", 6, "Shell orders from Royal Guard and Tidecallers")],
             items={"cb_bm_shell_order": ("Court Shell-Order", "A thin plate of shell scratched with the Brine "
                                          "Court's script and stamped with the crowned eel.",
                                          ["Brine Court Royal Guard", "Brine Court Tidecaller"])},
             accept=("Don't let them break. A cracked order is half an order, and Halia hates guessing."),
             done=("Halia read three of them already. The queen thinks the bell's a temple, which is the funniest "
                   "thing I've heard all year. Marks are under the board.")),
        dict(id="cb_bm_survey", title="Look Down the Crowned Way",
             desc=("Halia's hand, for the War-Leader: the war-leader asks that someone swim the Marches from the "
                   "Pickets down the Crowned Way and look at the old columns along it. She glowed a long time when "
                   "she asked, and Professor Owusu says the glow had the word home in it. Look and come back, "
                   "nothing more. Signed, Halia Kealoha."),
             objectives=[X(MARCH, "The Pickets", "Look over the Pickets"),
                         X(MARCH, "The Crowned Way", "Look at the columns of the Crowned Way"),
                         X(MARCH, "The Throne Door", "Look at the Throne Door from a distance")],
             accept=("Keep your distance from the Door. The war-leader was very firm about that."),
             done=("The columns are carved with Oaren light-patterns under the Court's eels, you say. The "
                   "war-leader didn't glow at all when I told her. Marks are under the board.")),
    ],
    [
        dict(id="cb_bm_szoth", title="Wanted: Eelmaster Szoth", group=True,
             desc=("The Captain of the Wardens, through Halia, in short sharp light: the eelmasters answer to one "
                   "naga in the Spawning Pens, Szoth, and every eel in the Marches answers to him. When he raises "
                   "his goad, every eel in the pens comes out at once. The captain wants him gone before he does "
                   "it at the gardens. Signed for the Captain of the Wardens."),
             objectives=[BOSS("Eelmaster Szoth", MARCH, "Kill Eelmaster Szoth in the Spawning Pens")],
             accept=("When he looses the eels, kill the eels first. Szoth on his own is a lot less frightening."),
             done=("The eels are wild again, and wild eels don't take orders. The wardens are delighted. Marks are "
                   "under the board.")),
        dict(id="cb_bm_barracks", title="Raid the Barracks",
             desc=("The War-Leader, through Halia: the Barracks of the Crowned Eel are full again, royal guard and "
                   "tidecallers both. The eels are kept there for the raids, and the sentinels from the Crowned Way "
                   "stand guard at the back. The war-leader wants the Barracks emptied before the next raid on the "
                   "gardens. Signed for the War-Leader of the Wardens."),
             objectives=[K("Brine Court Royal Guard", 4, MARCH, "Brine Court Royal Guard in the Barracks"),
                         K("Brine Court Tidecaller", 3, MARCH, "Brine Court Tidecallers in the Barracks"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels at the Pickets"),
                         K("Throne Sentinel", 3, MARCH, "Throne Sentinels on the Crowned Way")],
             accept=("The tidecallers' song makes the guards fight harder. Silence them early."),
             done=("No raid on the gardens this week, and the war-leader came to the Guest Mat to glow at you "
                   "herself. Marks are under the board.")),
        dict(id="cb_bm_song", title="Quiet the Tidecallers",
             desc=("Jahmu's broad hand: da tidecallers sing da queen's song over da Marches, mon, and under it dere "
                   "be anudder song I don't like. Da guards fight harder when dey hear it, da eels go mad, and even "
                   "da sentinels stir. I want da singin' stopped for a day so I can listen to what's under it. "
                   "Signed, Witch Doctor Jahmu."),
             objectives=[K("Brine Court Tidecaller", 4, MARCH, "Brine Court Tidecallers on the Crowned Way"),
                         K("Brine Court Royal Guard", 3, MARCH, "Brine Court Royal Guard at the Pickets"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels in the Spawning Pens"),
                         K("Throne Sentinel", 3, MARCH, "Throne Sentinels at the Throne Door")],
             accept=("Stop up your ears, and don't hum. Nobody hums down dere and comes back right."),
             done=("Da queen's song stopped for a day, and I listened. What was under it didn't stop, mon. Marks be "
                   "under da board.")),
        dict(id="cb_bm_eel_crowns", title="Crowns off the Eels",
             desc=("Pearl-Broker Zinny's goblin hand: the crowned eels grow a ridge of bone on their heads like a "
                   "little crown, and polished up it sells for a fortune to surface folk. I'll buy every one you "
                   "bring at the board's rate, and the eelmasters wear them on their goads too. Don't tell the "
                   "Oaren I'm selling them, because they'll glow at me. Signed, Pearl-Broker Zinny."),
             objectives=[F("cb_bm_eel_crown", 8, "Bone crowns from Crowned Eels and Eelmasters")],
             items={"cb_bm_eel_crown": ("Eel's Bone Crown", "A little ridge of bone shaped like a crown. It shines "
                                        "up beautifully, which is the problem.",
                                        ["Crowned Eel", "Brine Court Eelmaster"])},
             accept=("Bring them unpolished. If you polish them, I can't charge for polishing."),
             done=("Eight crowns, and I've sold two to a castaway who thinks she's a queen now. Marks are under "
                   "the board, and so's my silence.")),
        dict(id="cb_bm_trench_crossing", title="The Causeways",
             desc=("Totes Sprocketsea's shackle-pin: the Marches are cut by two trenches, and the causeways across "
                   "them are the only way through. I want to know if they'd hold a chain line, for a bell further "
                   "down one day. Swim the Pickets, the Spawning Pens and the Barracks and look at the causeways' "
                   "stone. Signed, Rigger Totes Sprocketsea."),
             objectives=[X(MARCH, "The Pickets", "Look at the causeway by the Pickets"),
                         X(MARCH, "The Spawning Pens", "Look at the causeway by the Spawning Pens"),
                         X(MARCH, "The Barracks of the Crowned Eel", "Look at the causeway by the Barracks")],
             accept=("Tap the stone. If it rings, it's good. If it thuds, I don't want it."),
             done=("Every one of them rings like a bell. That's old stone, older than the naga, and better than "
                   "anything I'd build. Marks are under the board.")),
    ],
    [
        dict(id="cb_bm_sentinel", title="Wanted: The Unbowed Sentinel", group=True,
             desc=("Professor Ama Owusu's neat hand: one of the throne sentinels on the Crowned Way doesn't move "
                   "like the others. The Oaren call it something I translate as the one that won't kneel, and they "
                   "won't go near it. It's carved with Oaren light-patterns under the Court's eels, and it attacks "
                   "anyone who comes close, naga included. Signed, Professor Ama Owusu, Tidelight."),
             objectives=[BOSS("The Unbowed Sentinel", MARCH, "Kill the Unbowed Sentinel on the Crowned Way")],
             accept=("Its grip holds you in place. Somebody in your party needs to be free to break it."),
             done=("It's down, and the carvings on it are the oldest I've ever seen. The Oaren glowed something "
                   "sad. Marks are under the board.")),
        dict(id="cb_bm_crowned_way", title="Clear the Crowned Way",
             desc=("The War-Leader, through Halia: the Crowned Way runs from the Barracks to the Throne Door, and "
                   "the sentinels and tidecallers guard every column. The guards patrol it, and the eels hunt along "
                   "its edges. The war-leader wants to see the Way with her own light, and for that it needs to be "
                   "clear. Signed for the War-Leader of the Wardens."),
             objectives=[K("Throne Sentinel", 4, MARCH, "Throne Sentinels on the Crowned Way"),
                         K("Brine Court Tidecaller", 3, MARCH, "Brine Court Tidecallers on the Crowned Way"),
                         K("Brine Court Royal Guard", 3, MARCH, "Brine Court Royal Guard at the Throne Door"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels in the Spawning Pens")],
             accept=("The sentinels are slow. Don't let them corner you against a column, though."),
             done=("The war-leader swam the Way and glowed at every column. Halia didn't translate it, and I "
                   "didn't ask. Marks are under the board.")),
        dict(id="cb_bm_whole_march", title="The Whole of the Marches",
             desc=("Malia's looping hand: the wall-divers want to dive the Marches' trenches, which nobody's done. "
                   "That means the Court has to be pushed off the whole plain for a day. Guards at the Pickets, "
                   "eelmasters at the pens, tidecallers on the Way and their eels everywhere. Signed, Malia Fonoti."),
             objectives=[K("Brine Court Royal Guard", 4, MARCH, "Brine Court Royal Guard at the Pickets"),
                         K("Brine Court Eelmaster", 3, MARCH, "Brine Court Eelmasters in the Spawning Pens"),
                         K("Brine Court Tidecaller", 3, MARCH, "Brine Court Tidecallers on the Crowned Way"),
                         K("Crowned Eel", 3, MARCH, "Crowned Eels in the Spawning Pens")],
             accept=("Push them south, toward the Door. The divers will come in behind you from the north."),
             done=("Two divers went down the trenches and came back with stories nobody believes. Marks are under "
                   "the board.")),
        dict(id="cb_bm_sentinel_stone", title="Sentinel Stone for the Professor",
             desc=("Professor Owusu again: the throne sentinels are carved stone, and chips of them carry the "
                   "patterns I'm trying to read. The royal guard carry little carved tokens of the same stone. Bring "
                   "me chips and tokens, and I'll be able to read the Crowned Way's columns by the end of the month. "
                   "Signed, Professor Ama Owusu."),
             objectives=[F("cb_bm_carved_chip", 8, "Carved chips from Throne Sentinels and Royal Guard tokens")],
             items={"cb_bm_carved_chip": ("Carved Stone Chip", "A chip of pale stone carved with part of a pattern. "
                                          "It's older than the Court.",
                                          ["Throne Sentinel", "Brine Court Royal Guard"])},
             accept=("Keep the carved face up and don't scrape it. The patterns are very shallow."),
             done=("Eight pieces, and three of them fit together. They say a word I've been waiting a month to "
                   "read. I won't tell you what it says yet. Marks are under the board.")),
        dict(id="cb_bm_door_watch", title="Watch the Throne Door",
             desc=("The Captain of the Wardens, through Halia: the wardens keep a watch on the Throne Door from "
                   "the edge of the Marches, and today they're short. Swim to the Barracks, along the Crowned Way "
                   "and to the Throne Door, and see who's going in and out. The captain only wants to know, not to "
                   "be a hero about it. Signed for the Captain of the Wardens."),
             objectives=[X(MARCH, "The Barracks of the Crowned Eel", "Watch the Barracks"),
                         X(MARCH, "The Crowned Way", "Watch the Crowned Way"),
                         X(MARCH, "The Throne Door", "Watch the Throne Door")],
             accept=("Stay back from the Door. The captain will glow at you very sternly if you don't."),
             done=("More guards going in than coming out, you say. The captain's taking that to the council. "
                   "Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE GLOW PLAINS. Rares: the Vent King (the Vent Fields), the Long Lantern (the Rift), Captain Abernathy Cole (the
# Sinkholes). The Lure is the leviathans' weekly, not the board's.
# =====================================================================================================================
ZONES["glow_plains"] = dict(name="The Glow Plains", sets=[
    [
        dict(id="cb_gp_vent_king", title="Wanted: The Vent King", group=True,
             desc=("A notice in Doctor Ines Varga's tidy clinical hand: the largest of the vent crawlers sits on "
                   "the tallest chimney in the Vent Fields, and its shell is half metal from the smoke. The others "
                   "follow it like courtiers, so the Deepcallers call it the Vent King. I'd like it for study, and "
                   "the vents would like it gone. Signed, Doctor Ines Varga, the Last Bell."),
             objectives=[BOSS("The Vent King", PLAINS, "Kill the Vent King in the Vent Fields")],
             accept=("The water round its chimney is hot enough to cook you. Pull it off the chimney before you "
                     "fight it."),
             done=("A splendid specimen, and the courtiers have scattered. I've already started drawing it. Marks "
                   "are under the board.")),
        dict(id="cb_gp_bell_round", title="A Round of the Plains",
             desc=("Mother Gizzel Tallowbrass's notice, in the motherly goblin hand of a woman who runs the deepest "
                   "inn in the world: I want the plains round the Last Bell quiet enough for my guests to sleep. "
                   "Lanternfish in the Glowfields, gulpers in the Rift, crawlers at the vents and the drowned things "
                   "climbing up from the Sinkholes. A guest who can't sleep doesn't come back, and I like my guests "
                   "to come back. Signed, Mother Gizzel Tallowbrass, the Last Bell."),
             objectives=[K("Abyssal Lanternfish", 4, PLAINS, "Abyssal Lanternfish in the Glowfields"),
                         K("Gulper Eel", 3, PLAINS, "Gulper Eels in the Rift"),
                         K("Vent Crawler", 3, PLAINS, "Vent Crawlers in the Vent Fields"),
                         K("Drowned Deepcaller", 3, PLAINS, "Drowned Deepcallers in the Sinkholes")],
             accept=("Come back to the bell for soup between rounds. Nobody fights well on an empty stomach."),
             done=("My guests slept the whole night, and two of them snored, which I take as a compliment. Marks "
                   "are under the board, with soup.")),
        dict(id="cb_gp_rift", title="Something in the Rift",
             desc=("Hana Kaito's hand, neat and quick: the Rift has two crossings, and the gulpers have taken both. "
                   "The siphonophores drift across them in chains and sting whoever's crossing, and the lanternfish "
                   "lead people off the edge. My grandmother dived in the cold with one breath and a knife, and she "
                   "never had to deal with this. Signed, Hana Kaito, the Last Bell."),
             objectives=[K("Gulper Eel", 4, PLAINS, "Gulper Eels in the Rift"),
                         K("Darklight Siphonophore", 3, PLAINS, "Darklight Siphonophores in the Rift"),
                         K("Abyssal Lanternfish", 3, PLAINS, "Abyssal Lanternfish in the Glowfields"),
                         K("Smoker Elemental", 3, PLAINS, "Smoker Elementals in the Vent Fields")],
             accept=("The gulpers come up from under the crossings. Look down as you cross, not ahead."),
             done=("Both crossings are open, and the divers are using them. My grandmother would have shrugged and "
                   "said it was about time. Marks are under the board.")),
        dict(id="cb_gp_vent_samples", title="Samples from the Vents",
             desc=("Doctor Varga's clinical hand: the vent crawlers grow metal in their shells, and the smoker "
                   "elementals shed flakes of the same metal when they're struck. I've a theory about why, and I "
                   "need more samples to prove it. They're warm, so carry them in something that doesn't melt. "
                   "Signed, Doctor Ines Varga."),
             objectives=[F("cb_gp_vent_metal", 8, "Metal flakes from Vent Crawlers and Smoker Elementals")],
             items={"cb_gp_vent_metal": ("Vent-Grown Metal Flake", "A flake of dark metal that grew inside a living "
                                         "shell. It's still warm.", ["Vent Crawler", "Smoker Elemental"])},
             accept=("Label each one with where you found it, please. Science is mostly labels."),
             done=("Eight samples, all labelled, and my theory looks better than it did. I may even be right. Marks "
                   "are under the board.")),
        dict(id="cb_gp_glowfields", title="Walk the Glowfields",
             desc=("Bone-Seer Tikka's broad hand: da Glowfields be brightest where da whisper be quietest, and "
                   "I want to know if dat's still true. Swim to da Glowfields, da Rift and da Trench Mouth and "
                   "listen at each, mon. Tell me where da light's brightest and where da whisper's loudest. Signed, "
                   "Bone-Seer Tikka, da Last Bell."),
             objectives=[X(PLAINS, "The Glowfields", "Listen in the Glowfields"),
                         X(PLAINS, "The Rift", "Listen at the Rift"),
                         X(PLAINS, "The Trench Mouth", "Listen at the Trench Mouth")],
             accept=("Don't swim toward any light dat's on its own. Dat's da Lure's trick, mon."),
             done=("Loudest at da Mouth, brightest in da fields. Still true, den, and dat's somet'ing. Marks be "
                   "under da board.")),
    ],
    [
        dict(id="cb_gp_long_lantern", title="Wanted: The Long Lantern", group=True,
             desc=("Hana Kaito's hand: there's a siphonophore in the Rift that stretches from one side to the "
                   "other, a chain of lights as long as a ship. The divers call it the Long Lantern. Anything that "
                   "tries to cross the Rift under it gets stung, and it's starting to drift toward the bell. Signed, "
                   "Hana Kaito."),
             objectives=[BOSS("The Long Lantern", PLAINS, "Kill the Long Lantern in the Rift")],
             accept=("It's made of lots of little lights. Break the chain in the middle, and the ends drift apart."),
             done=("The Rift's dark again, the right sort of dark, and the crossings are clear. Marks are under the "
                   "board.")),
        dict(id="cb_gp_drowned", title="The Drowned Come Up",
             desc=("Mother Gizzel's hand, sterner than usual: the drowned Deepcallers climb up out of the Sinkholes "
                   "and wander toward my bell, and the thralls come up behind them from the trench. They were people "
                   "once, some of them my own guests. I want them put to rest, and the gulpers that follow them "
                   "cleared too. Signed, Mother Gizzel Tallowbrass."),
             objectives=[K("Drowned Deepcaller", 4, PLAINS, "Drowned Deepcallers in the Sinkholes"),
                         K("Drowned Thrall", 3, PLAINS, "Drowned Thralls at the Trench Mouth"),
                         K("Gulper Eel", 3, PLAINS, "Gulper Eels in the Sinkholes"),
                         K("Abyssal Lanternfish", 3, PLAINS, "Abyssal Lanternfish at the Trench Mouth")],
             accept=("Be kind to them, if you can be kind with a weapon. They didn't choose this."),
             done=("Put to rest, all of them, and I lit a candle at the bell for each one. Marks are under the "
                   "board.")),
        dict(id="cb_gp_vents", title="The Vents Are Restless",
             desc=("Doctor Varga's hand: the Vent Fields have been unusually active this week, and the smoker "
                   "elementals are wandering further from the chimneys. The crawlers follow them, the siphonophores "
                   "drift in for the warmth and the gulpers come for the crawlers. It's a whole ecosystem, and it's "
                   "heading toward the bell. Signed, Doctor Ines Varga."),
             objectives=[K("Smoker Elemental", 4, PLAINS, "Smoker Elementals in the Vent Fields"),
                         K("Vent Crawler", 3, PLAINS, "Vent Crawlers in the Vent Fields"),
                         K("Darklight Siphonophore", 3, PLAINS, "Darklight Siphonophores in the Glowfields"),
                         K("Gulper Eel", 3, PLAINS, "Gulper Eels in the Rift")],
             accept=("The elementals are mostly hot water and grudges. Cold spells work beautifully on them."),
             done=("The ecosystem's gone home, and the bell's quiet. I'm almost disappointed, scientifically. Marks "
                   "are under the board.")),
        dict(id="cb_gp_lantern_lights", title="Lights for the Bell",
             desc=("Mother Gizzel's notice, with a little drawing of a lamp: the lanternfish carry a light in their "
                   "heads that burns for a month in a jar, and the siphonophores' lights burn even longer. The Last "
                   "Bell runs on goblin lamps, and goblin lamps run out. Bring me lights and I'll hang them over "
                   "every bed in the inn. Signed, Mother Gizzel Tallowbrass."),
             objectives=[F("cb_gp_lantern_light", 8, "Lights from Abyssal Lanternfish and Darklight Siphonophores")],
             items={"cb_gp_lantern_light": ("Abyssal Light", "A soft glowing bead that keeps its light for a month "
                                            "in a jar.", ["Abyssal Lanternfish", "Darklight Siphonophore"])},
             accept=("Put them in a jar straight away. They dim if they're out in the open water too long."),
             done=("A light over every bed, and the guests say it's the prettiest inn they've ever slept in. Marks "
                   "are under the board.")),
        dict(id="cb_gp_sinkholes", title="Down to the Sinkholes",
             desc=("Hana's hand: the Deepcallers lost an expedition in the Sinkholes long ago, and Doctor Varga "
                   "wants to know whether anything's left of it. Swim to the Sinkholes, the Vent Fields and the Trench "
                   "Mouth and look for old diving gear. A lot of good people never came back from these plains. "
                   "Signed, Hana Kaito."),
             objectives=[X(PLAINS, "The Sinkholes", "Look for old gear at the Sinkholes"),
                         X(PLAINS, "The Vent Fields", "Look for old gear in the Vent Fields"),
                         X(PLAINS, "The Trench Mouth", "Look for old gear at the Trench Mouth")],
             accept=("If you find a helmet, look inside it first. The drowned sometimes keep wearing them."),
             done=("A helmet at the Sinkholes and a lamp at the Mouth. The doctor's cleaning them now, very "
                   "gently. Marks are under the board.")),
    ],
    [
        dict(id="cb_gp_cole", title="Wanted: Captain Abernathy Cole", group=True,
             desc=("Mother Gizzel's hand, sad this time: one of the drowned in the Sinkholes still wears a captain's "
                   "coat, and the drowned follow his orders. The old Deepcallers' records name a Captain Abernathy "
                   "Cole who led an expedition down here and never came back. He's still giving orders, and his "
                   "crew are still obeying them. Signed, Mother Gizzel Tallowbrass."),
             objectives=[BOSS("Captain Abernathy Cole", PLAINS, "Put Captain Abernathy Cole to rest in the "
                                                               "Sinkholes")],
             accept=("He'll drag you toward the holes. Don't let him get you to the edge."),
             done=("The captain's at rest, and his crew lie down round him. I've written his name on the bell's "
                   "wall. Marks are under the board.")),
        dict(id="cb_gp_last_bell", title="Keep the Last Bell Clear",
             desc=("Tikka's broad hand: da Last Bell sits at da foot of da shelf, and everyt'ing on da plains "
                   "comes to look at its light. Lanternfish, siphonophores, gulpers, and da drowned climbin' up out "
                   "of da holes. I can't hear da whisper over all dis noise, mon. Signed, Bone-Seer Tikka."),
             objectives=[K("Abyssal Lanternfish", 4, PLAINS, "Abyssal Lanternfish in the Glowfields"),
                         K("Darklight Siphonophore", 3, PLAINS, "Darklight Siphonophores in the Glowfields"),
                         K("Gulper Eel", 3, PLAINS, "Gulper Eels in the Rift"),
                         K("Drowned Deepcaller", 3, PLAINS, "Drowned Deepcallers in the Sinkholes")],
             accept=("Start close to da bell and work out. Everyt'ing's comin' toward it anyway."),
             done=("Quiet enough to hear da whisper again. I almost wish I couldn't, mon. Marks be under da "
                   "board.")),
        dict(id="cb_gp_mouth", title="Hold the Trench Mouth",
             desc=("Hana's hand: the Trench Mouth is the way down to Lastglow, and the drowned thralls climb up "
                   "it every night. The lanternfish gather there, the gulpers hunt the lanternfish, and the "
                   "Deepcallers who drowned in the Sinkholes wander over to join them. I'd like it held for the "
                   "divers going down. Signed, Hana Kaito."),
             objectives=[K("Drowned Thrall", 4, PLAINS, "Drowned Thralls at the Trench Mouth"),
                         K("Abyssal Lanternfish", 3, PLAINS, "Abyssal Lanternfish at the Trench Mouth"),
                         K("Drowned Deepcaller", 3, PLAINS, "Drowned Deepcallers in the Sinkholes"),
                         K("Gulper Eel", 3, PLAINS, "Gulper Eels in the Rift")],
             accept=("The thralls come up in groups of three. Fight them at the lip, where they have to climb."),
             done=("Held all night, and three divers went down to Lastglow without a scratch. Marks are under the "
                   "board.")),
        dict(id="cb_gp_drowned_tags", title="Name-Tags of the Drowned",
             desc=("Mother Gizzel's hand, very careful: the drowned Deepcallers still wear their old divers' tags, "
                   "with their names stamped on them. I'd like every one brought back so I can write the names on "
                   "the bell's wall. The thralls wear them too, sometimes, the ones who were divers once. Signed, "
                   "Mother Gizzel Tallowbrass."),
             objectives=[F("cb_gp_diver_tag", 8, "Divers' tags from Drowned Deepcallers and Drowned Thralls")],
             items={"cb_gp_diver_tag": ("Drowned Diver's Tag", "A brass tag stamped with a name and a number. "
                                        "Somebody missed this person once.",
                                        ["Drowned Deepcaller", "Drowned Thrall"])},
             accept=("Don't rub the names off. Some of them are very faint already."),
             done=("Eight names on the wall tonight. I read every one of them out loud, and the guests stood up. "
                   "Marks are under the board.")),
        dict(id="cb_gp_shelf_stair", title="The Shelf's Foot",
             desc=("Doctor Varga's hand: I'm mapping how the plains slope down from the Lightless Shelf to the "
                   "trench, for the bell's records. Swim to the Glowfields, the Sinkholes and the Vent Fields and "
                   "tell me how deep the floor is at each. I'd do it myself, but somebody has to run the infirmary. "
                   "Signed, Doctor Ines Varga."),
             objectives=[X(PLAINS, "The Glowfields", "Take the depth in the Glowfields"),
                         X(PLAINS, "The Sinkholes", "Take the depth at the Sinkholes"),
                         X(PLAINS, "The Vent Fields", "Take the depth in the Vent Fields")],
             accept=("Count your breath on the way down. That's the oldest depth gauge there is."),
             done=("Deepest at the Sinkholes, shallowest at the vents, which the vents built themselves. Science "
                   "marches on. Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE LANTERN TRENCH. Rares: the Hollow Diver (the Whispering Ledges), Hagmother (the Trench Lip), the Dimmed Lamp (the
# Descent). The Trench Ghost is the leviathans' weekly, not the board's.
# =====================================================================================================================
ZONES["lantern_trench"] = dict(name="The Lantern Trench", sets=[
    [
        dict(id="cb_lt_hollow_diver", title="Wanted: The Hollow Diver", group=True,
             desc=("The Trench Scout, written out by Listener Vex of Lastglow: there's a drowned diver on the "
                   "Whispering Ledges in an old brass suit, and the scouts call him the Hollow Diver. The scout says "
                   "he went down the trench before anyone else did, long ago, and something he heard down there "
                   "kept him. He walks the ledges as if he's listening, and he kills whatever interrupts. Signed for "
                   "the Trench Scout, by Listener Vex."),
             objectives=[BOSS("The Hollow Diver", TRENCH, "Stop the Hollow Diver on the Whispering Ledges")],
             accept=("Vex here: the scout says not to look through his faceplate. I asked why, and the scout went "
                     "very dim."),
             done=("He's stopped walking. The scout swam past the ledges this morning and came back brighter than "
                   "I've seen her. Marks are under the board.")),
        dict(id="cb_lt_descent", title="Clear the Descent",
             desc=("The Warden of the Vigil, through Vex: the Descent is the way down from the Lip to the floor, "
                   "and it's full of thralls this week. The whisper wisps drift among them, the hagfish follow the "
                   "thralls for scraps, and something horrible has started climbing up from below. The vigil "
                   "can't watch the trench if it can't get down it. Signed for the Warden of the Vigil."),
             objectives=[K("Drowned Thrall", 4, TRENCH, "Drowned Thralls on the Descent"),
                         K("Whisper Wisp", 3, TRENCH, "Whisper Wisps on the Descent"),
                         K("Trench Hagfish", 3, TRENCH, "Trench Hagfish at the Trench Lip"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors on the Whispering Ledges")],
             accept=("The vigil says to keep your own light bright. The wisps don't like a bright light."),
             done=("The vigil went down the Descent this morning and kept watch all day. Marks are under the "
                   "board.")),
        dict(id="cb_lt_ledges", title="The Whispering Ledges",
             desc=("Tikka's broad hand, sent down from the Last Bell: da whisper be loudest on da ledges, mon, and "
                   "da t'ings dat come from it be gatherin' dere. Whisperspawn, horrors, and da wisps dat go dark "
                   "near dem. Even da thralls stand still dere, listenin'. Signed, Bone-Seer Tikka."),
             objectives=[K("Whisperspawn", 4, TRENCH, "Whisperspawn on the Whispering Ledges"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors on the Whispering Ledges"),
                         K("Whisper Wisp", 3, TRENCH, "Whisper Wisps in the Ghost's Hollow"),
                         K("Drowned Thrall", 3, TRENCH, "Drowned Thralls at the Trench Lip")],
             accept=("Don't stand still on da ledges. Dat's when da whisper finds you."),
             done=("Quieter on da ledges, and da thralls be movin' again. I don't know if dat's better, mon. Marks "
                   "be under da board.")),
        dict(id="cb_lt_wisp_light", title="Wisp-Light for the Ward",
             desc=("The Ward-Keeper of the Watchfire, through Vex: the ward round Lastglow is held by pearls of "
                   "light, and the whisper wisps carry a little of the same light, gone cold. The ward-keeper can "
                   "warm it again and feed it to the ward. The Whisperspawn carry some too, colder still. Signed for "
                   "the Ward-Keeper of the Watchfire."),
             objectives=[F("cb_lt_cold_light", 8, "Cold light from Whisper Wisps and Whisperspawn")],
             items={"cb_lt_cold_light": ("Cold Light", "A mote of light that's gone cold and blue. The ward-keeper "
                                         "says it can be warmed.", ["Whisper Wisp", "Whisperspawn"])},
             accept=("Keep them in the dark of your bag. Vex says they dim faster in the light, which seems "
                     "backwards to me."),
             done=("The ward glowed brighter tonight than it has all year. The ward-keeper says the pushing from "
                   "below eased a little. Marks are under the board.")),
        dict(id="cb_lt_trench_marks", title="The Oaren Warnings",
             desc=("The Trench Scout, through Vex: the Oaren carved warnings into the trench long ago, and the "
                   "scouts check them every season to see that they're still readable. Swim to the Trench Lip, the "
                   "Descent and the Ghost's Hollow and look at the carvings. If any are worn, the scouts will "
                   "recarve them. Signed for the Trench Scout, by Listener Vex."),
             objectives=[X(TRENCH, "The Trench Lip", "Look at the carvings on the Trench Lip"),
                         X(TRENCH, "The Descent", "Look at the carvings on the Descent"),
                         X(TRENCH, "The Ghost's Hollow", "Look at the carvings in the Ghost's Hollow")],
             accept=("You won't be able to read them. Just tell the scout if they look worn or sharp."),
             done=("Sharp on the Lip, worn in the Hollow. The scouts are going down with chisels tomorrow. Marks "
                   "are under the board.")),
    ],
    [
        dict(id="cb_lt_hagmother", title="Wanted: Hagmother", group=True,
             desc=("The Deep-Hunter, through Vex: the trench hagfish have a mother on the Trench Lip, a knot of "
                   "slime and teeth as big as a boat. She smothers whatever she catches and her young feed on it "
                   "for a week. The Deep-Hunter has lost two of her hunters to her. Signed for the Deep-Hunter, by "
                   "Listener Vex."),
             objectives=[BOSS("Hagmother", TRENCH, "Kill Hagmother on the Trench Lip")],
             accept=("When she smothers someone, hit her hard to make her let go. The slime won't come off any other "
                     "way."),
             done=("The Lip is clear of her, and the Deep-Hunter dimmed her light for a long time in thanks. Marks "
                   "are under the board.")),
        dict(id="cb_lt_lip", title="Hold the Lip",
             desc=("The Warden of the Vigil, through Vex: the Trench Lip is where Lastglow's wardens stand watch, "
                   "and the hagfish have made it their feeding ground. The thralls climb up past them, the wisps "
                   "drift down onto them and the horrors come up from below to see what the noise is. The wardens "
                   "can't watch the trench from a feeding ground. Signed for the Warden of the Vigil."),
             objectives=[K("Trench Hagfish", 4, TRENCH, "Trench Hagfish at the Trench Lip"),
                         K("Drowned Thrall", 3, TRENCH, "Drowned Thralls at the Trench Lip"),
                         K("Whisper Wisp", 3, TRENCH, "Whisper Wisps on the Descent"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors on the Whispering Ledges")],
             accept=("The hagfish tie themselves in knots to tear food. Cut the knot and they let go."),
             done=("The wardens stood on the Lip all night, and nothing came up it. Marks are under the board.")),
        dict(id="cb_lt_floor", title="The Lantern Floor",
             desc=("The Keeper of the Sealed Door, through Vex, in the slowest glow I've ever seen: the Lantern "
                   "Floor is the trench's bottom, and the Whisperspawn gather there in numbers. The thralls walk "
                   "among them, and the horrors climb up the ledges toward the Floor at night. The keeper asks that "
                   "the Floor be kept clear, and doesn't say why. Signed for the Keeper of the Sealed Door, by "
                   "Listener Vex."),
             objectives=[K("Whisperspawn", 4, TRENCH, "Whisperspawn on the Lantern Floor"),
                         K("Drowned Thrall", 3, TRENCH, "Drowned Thralls on the Lantern Floor"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors on the Whispering Ledges"),
                         K("Trench Hagfish", 3, TRENCH, "Trench Hagfish at the Trench Lip")],
             accept=("Vex here: the keeper says not to knock on the door. I think the keeper says that to "
                     "everyone."),
             done=("The Floor's clear, and the keeper glowed one long, slow note. The door's still shut and still "
                   "quiet. Marks are under the board.")),
        dict(id="cb_lt_hagfish_slime", title="Hagfish Slime for the Doctor",
             desc=("Doctor Varga's clinical hand, sent down from the Last Bell: hagfish slime sets into a clear "
                   "seal that stops bleeding faster than anything I've got. I want a jar of it for the infirmary. "
                   "The horrors have something similar in their glands, thicker and stranger. Signed, Doctor Ines "
                   "Varga."),
             objectives=[F("cb_lt_slime_jar", 8, "Slime from Trench Hagfish and Trench Horrors")],
             items={"cb_lt_slime_jar": ("Jar of Trench Slime", "A sealed jar of clear, very thick slime. The doctor "
                                        "says it's medicine.", ["Trench Hagfish", "Trench Horror"])},
             accept=("Seal the jar before you swim back up. The slime expands when the water gets warmer."),
             done=("Eight jars, and I've sealed three wounds with it already. The patients complained about the "
                   "smell, but they stopped bleeding. Marks are under the board.")),
        dict(id="cb_lt_mourners", title="For the Mourners",
             desc=("The Chief Mourner, through Vex: the Mourners' Steps are where Lastglow grieves, and the "
                   "mourners would like the trench walked for the ones it took. Swim the Trench Lip, the Descent and "
                   "the Whispering Ledges and stop for a moment at each. The mourner says silence is their word for "
                   "a prayer. Signed for the Chief Mourner, by Listener Vex."),
             objectives=[X(TRENCH, "The Trench Lip", "Stop a moment on the Trench Lip"),
                         X(TRENCH, "The Descent", "Stop a moment on the Descent"),
                         X(TRENCH, "The Whispering Ledges", "Stop a moment on the Whispering Ledges")],
             accept=("Vex here: you don't have to say anything. That's the whole point, apparently."),
             done=("The mourners sat on the Steps in silence while you walked. The chief mourner glowed once at the "
                   "end. Marks are under the board.")),
    ],
    [
        dict(id="cb_lt_dimmed_lamp", title="Wanted: The Dimmed Lamp", group=True,
             desc=("The Chief Mourner, through Vex, very dim: there's a light on the Descent that used to be "
                   "one of Lastglow's people. It drifts up and down the ledges and goes out whenever anyone gets "
                   "close, then comes back on behind them. The mourners call it the Dimmed Lamp. They'd like it put "
                   "to rest. Signed for the Chief Mourner, by Listener Vex."),
             objectives=[BOSS("The Dimmed Lamp", TRENCH, "Put the Dimmed Lamp to rest on the Descent")],
             accept=("Vex here: the mourner says to be gentle, and then said to be quick. I think both apply."),
             done=("The Descent is dark the right way now, and the mourners lit a light for it on the Steps. Marks "
                   "are under the board.")),
        dict(id="cb_lt_hollow", title="The Ghost's Hollow",
             desc=("The Trench Scout, through Vex: the Ghost's Hollow is where the trench widens, and the wisps "
                   "gather there when the Ghost is away. The thralls come down to it and the horrors come up. The "
                   "scouts need to pass through it to reach the ledges below. Signed for the Trench Scout, by "
                   "Listener Vex."),
             objectives=[K("Whisper Wisp", 4, TRENCH, "Whisper Wisps in the Ghost's Hollow"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors in the Ghost's Hollow"),
                         K("Drowned Thrall", 3, TRENCH, "Drowned Thralls on the Descent"),
                         K("Whisperspawn", 3, TRENCH, "Whisperspawn on the Whispering Ledges")],
             accept=("If the motes go dark all at once, leave. That's the Ghost coming home, and the scouts know "
                     "better than to stay."),
             done=("The scouts passed through the Hollow and down to the ledges. Every one of them came back. "
                   "Marks are under the board.")),
        dict(id="cb_lt_whole_trench", title="The Whole Trench",
             desc=("The Warden of the Vigil, through Vex: once a season the vigil walks the trench from the Lip "
                   "to the Floor, and the vigil asks for help clearing the way. Hagfish on the Lip, thralls on the "
                   "Descent, horrors on the ledges and Whisperspawn on the Floor. It's a long way down, and it gets "
                   "darker. Signed for the Warden of the Vigil, by Listener Vex."),
             objectives=[K("Trench Hagfish", 4, TRENCH, "Trench Hagfish at the Trench Lip"),
                         K("Drowned Thrall", 3, TRENCH, "Drowned Thralls on the Descent"),
                         K("Trench Horror", 3, TRENCH, "Trench Horrors on the Whispering Ledges"),
                         K("Whisperspawn", 3, TRENCH, "Whisperspawn on the Lantern Floor")],
             accept=("Go down with the vigil, not ahead of it. They know where to stop and where not to."),
             done=("The vigil walked the whole trench and came back up together. That hasn't happened in three "
                   "seasons. Marks are under the board.")),
        dict(id="cb_lt_thrall_gear", title="What the Thralls Wore",
             desc=("Kenji Morimoto's note, a photographer from the surface who came down to Lastglow with a "
                   "camera nobody can make work underwater: the drowned thralls wear diving gear from every age of "
                   "the Deepcallers, and I want to record it before it rots. Bring me buckles, badges, anything with "
                   "a mark on it. The Whisperspawn carry bits of it too, for reasons I'd rather not think about. "
                   "Signed, Kenji Morimoto, Lastglow."),
             objectives=[F("cb_lt_old_buckle", 8, "Old diving buckles from Drowned Thralls and Whisperspawn")],
             items={"cb_lt_old_buckle": ("Corroded Diving Buckle", "A buckle off a diving harness, green with age, "
                                         "with a maker's mark you can almost read.",
                                         ["Drowned Thrall", "Whisperspawn"])},
             accept=("Don't clean them. The corrosion tells me how long they've been down here."),
             done=("Eight buckles, and two of them have the Leeward Star's mark. I'll tell Ottilie gently. Marks are "
                   "under the board.")),
        dict(id="cb_lt_window", title="From the Trench Window",
             desc=("The Keeper of the Guest Stones, through Vex: guests who come to Lastglow like to see the trench "
                   "from the Trench Window, and the keeper asks that someone check what they'll be seeing. Swim the "
                   "Trench Lip, the Ghost's Hollow and the Lantern Floor and see that nothing ugly is in view. The "
                   "keeper is a very good host. Signed for the Keeper of the Guest Stones, by Listener Vex."),
             objectives=[X(TRENCH, "The Trench Lip", "Look at the view from the Trench Lip"),
                         X(TRENCH, "The Ghost's Hollow", "Look at the view of the Ghost's Hollow"),
                         X(TRENCH, "The Lantern Floor", "Look at the view of the Lantern Floor")],
             accept=("Vex here: the keeper thinks horrors spoil the view. I think the keeper is right."),
             done=("A good view tonight, and the guests sat at the Window for hours. Marks are under the board.")),
    ],
])
