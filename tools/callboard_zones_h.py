"""
Callboard dailies, batch H: the sea's Shallows and Kelp Forest (tools/callboard_content.py has the rules).

Kyle, 11 Dec 2026: "ensure full playability of underwater zone... Callboard quests". A set is one elite (one of the
map's three rares), two kill notices, one gather and one other. The posters are Pearlwatch's people (Nenek Sari Laut,
Danilo Tan, Ika Salim, Boss Grindla Sprocketsea, Captain Rizzle Brinegear, Tide-Speaker Zabari, Kojo Sharkstalker,
Captain Ottilie Marsh, Cookie Brannigan, Lolo Bakar, Tide-Captain Mosese Tupou, Gemcutter Rafiq Noor, Fisher Hana
Ruatoki) and Bellmoor's (Bellwright Fizzik Tallowbrass, Bell-Cook Marta Oyelaran, Rangi Tawhiri, Shadow-Hunter
Ama'zuri, Bosun Pete Halloran, Trader Skeezle Brassbottom, the Weaver of the Mat, the Keeper of the Lightwell), saying
only what they already say in their own quests. Nothing here goes near the sea's hidden places.
"""
from tools.callboard_content import BOSS, F, K, X, ZONES

LAG, REEF = "The Pearl Lagoon", "The Outer Reef"
CAN, HALLS, HOLD = "The Sunlit Canopy", "The Kelp Halls", "The Holdfasts"

# =====================================================================================================================
# THE PEARL LAGOON. Rares: Old Shellgrin (the Bommie Field), Chief Gurgleglint (the Clam Beds), Old Mudsnout (the
# Blue Holes).
# =====================================================================================================================
ZONES["pearl_lagoon"] = dict(name="The Pearl Lagoon", sets=[
    [
        dict(id="cb_pl_shellgrin", title="Wanted: Old Shellgrin", group=True,
             desc=("A wet notice weighted down with a clam shell, in Danilo's neat tally-hand: Old Shellgrin has "
                   "moved back into the Bommie Field, and he cracks open any diver's basket he catches. He's taken "
                   "three days of pearls off the young divers this month and a finger off one of them. He's too big "
                   "for one diver and too greedy to leave alone. Signed, Danilo Tan, keeper of the tally, Pearlwatch."),
             objectives=[BOSS("Old Shellgrin", LAG, "Kill Old Shellgrin in the Bommie Field")],
             accept=("He sits between the bommies where the current can't move him. Come at him from two sides, "
                     "because he can only snap at one."),
             done=("The young divers went out to the bommies this morning and came back with full baskets and all "
                   "their fingers. Your pay's under the board, with a pearl from the tally.")),
        dict(id="cb_pl_clam_beds", title="The Beds Need Room",
             desc=("Pinned by Nenek with a fishbone through the corner: the clam beds are crowded with things that "
                   "want the clams more than we do. The murlocs pry them open, the brinecallers sing the current "
                   "wrong so the silt settles on them, and the crabs pick at whatever's left. The jellies drift in "
                   "over the top of it all and sting whoever's working. Signed, Nenek Sari Laut, eldest of the "
                   "divers."),
             objectives=[K("Pearlthief Murloc", 4, LAG, "Pearlthief Murlocs in the Clam Beds"),
                         K("Murloc Brinecaller", 3, LAG, "Murloc Brinecallers in the Clam Beds"),
                         K("Clambed Crab", 3, LAG, "Clambed Crabs in the Clam Beds"),
                         K("Lagoon Jelly", 3, LAG, "Lagoon Jellies over the lagoon")],
             accept=("Leave the clams alone, whatever they look like. A clam that's been opened by a stranger never "
                     "makes a good pearl again."),
             done=("The beds are quiet, and the clams are open to the light again. My knees thank you, because I "
                   "didn't have to go out and do it myself.")),
        dict(id="cb_pl_meadow_rays", title="Rays in the Meadows",
             desc=("A note on oilskin, signed by Lolo Bakar, who mends Pearlwatch's nets and has opinions about "
                   "rays: the seagrass rays have moved into the meadows in numbers I've never seen, and they tear "
                   "through my nets like they're paper. The jellies follow them and the morays come up out of the "
                   "blue holes behind both. I've sat in the meadows for sixty years without a mended net lasting "
                   "a week like this. Signed, Lolo Bakar, net-mender, Pearlwatch."),
             objectives=[K("Seagrass Ray", 4, LAG, "Seagrass Rays in the Seagrass Meadows"),
                         K("Lagoon Jelly", 3, LAG, "Lagoon Jellies in the Seagrass Meadows"),
                         K("Blue Hole Moray", 3, LAG, "Blue Hole Morays at the Blue Holes"),
                         K("Clambed Crab", 3, LAG, "Clambed Crabs among the Bommies")],
             accept=("The rays lie flat in the grass and wait. Swim slow over the meadow, and you'll see the grass "
                     "move before they do."),
             done=("My nets have lasted three whole days, which is a record this season. Your marks are under the "
                   "board, and you're welcome at my mending any time.")),
        dict(id="cb_pl_tally_pearls", title="Pearls the Murlocs Took",
             desc=("Danilo's hand again, small and very careful: the Pearlthief murlocs carry pearls in their "
                   "cheeks, the way a squirrel carries nuts. Every one of those pearls came out of our beds, and "
                   "every one of them should be in the tally. I'd like them back, whatever state they're in. "
                   "Signed, Danilo Tan, keeper of the tally, Pearlwatch."),
             objectives=[F("cb_pl_cheek_pearl", 8, "Pearls from Pearlthief Murlocs and Murloc Brinecallers")],
             items={"cb_pl_cheek_pearl": ("Cheek-Kept Pearl", "A lagoon pearl, a little scratched and very slimy. "
                                          "Danilo can still read it.",
                                          ["Pearlthief Murloc", "Murloc Brinecaller"])},
             accept=("Don't polish them, whatever you do. The scratches tell me which bed they came out of."),
             done=("Eight pearls, and I can name the bed for every one of them. The tally's right for the first time "
                   "in a month, which matters more to me than it should.")),
        dict(id="cb_pl_blue_holes", title="Listen at the Blue Holes",
             desc=("Pinned up with a twist of fishing line by Ika Salim: Nenek wants somebody to swim the blue holes "
                   "and listen at each one, because she says the humming's been changing. I'd go myself but she's "
                   "banned me from the holes for a week. It's only listening, so even a surface dweller can do it. "
                   "Signed, Ika Salim, diver, Pearlwatch, and not careless whatever Nenek says."),
             objectives=[X(LAG, "The Blue Holes", "Listen at the Blue Holes"),
                         X(LAG, "The Bommie Field", "Listen at the bommies beside them"),
                         X(LAG, "The Lagoon Mouth", "Listen at the Lagoon Mouth, where the holes drain")],
             accept=("Put your ear right down to the edge of each one. If it's louder than it was, Nenek will want "
                     "to know."),
             done=("Louder at the holes, you said, and quieter at the mouth. Nenek frowned at that for a long "
                   "while. The marks are under the board from me, and the frown's from her.")),
    ],
    [
        dict(id="cb_pl_gurgleglint", title="Wanted: Chief Gurgleglint", group=True,
             desc=("A bounty notice in Boss Grindla's spiky goblin capitals: the murlocs in the clam beds have a "
                   "chief now, and he wears more pearls than a Booty Bay duchess. He's got the whole tribe working "
                   "the beds by night, and my salvagers can't sell a pearl for what it's worth with that much loose "
                   "stock floating about. I want him gone, and I want his necklace. Signed, Boss Grindla Sprocketsea, "
                   "Salvage Pier."),
             objectives=[BOSS("Chief Gurgleglint", LAG, "Kill Chief Gurgleglint in the Clam Beds")],
             accept=("He's the one shouting. Murlocs always follow the one who's shouting, so shut him up first."),
             done=("The necklace is on my desk and the price of pearls is back where it belongs. Your cut's under "
                   "the board, and don't tell the divers I said cut.")),
        dict(id="cb_pl_lagoon_round", title="A Round of the Lagoon",
             desc=("Pinned up by Tide-Captain Mosese Tupou, in a big round hand: the lagoon wants a full round "
                   "today, from the clam beds to the meadows and out past the bommies. Murlocs at the beds, rays in "
                   "the grass, morays at the holes and jellies everywhere in between. The young divers are out all "
                   "day and I'd like the water kept clear round them. Signed, Mosese Tupou, Tide-Captain of the "
                   "Deepcallers."),
             objectives=[K("Pearlthief Murloc", 4, LAG, "Pearlthief Murlocs in the Clam Beds"),
                         K("Seagrass Ray", 3, LAG, "Seagrass Rays in the Seagrass Meadows"),
                         K("Blue Hole Moray", 3, LAG, "Blue Hole Morays at the Blue Holes"),
                         K("Lagoon Jelly", 3, LAG, "Lagoon Jellies at the Lagoon Mouth")],
             accept=("Start at the Anchor Line and swim the lagoon clockwise. The divers will wave, so wave back."),
             done=("Not one diver stung, bitten or robbed all day. I've put your name in the tally next to theirs. "
                   "Your marks are under the board.")),
        dict(id="cb_pl_brinecallers", title="The Current's Gone Wrong",
             desc=("A scrawl in a troll's broad hand, signed by Tide-Speaker Zabari: da brinecallers be singin' da "
                   "current backward, mon, and it piles silt on da beds and pulls da jellies in. Da crabs and da "
                   "Pearlthieves come right behind, eatin' what da silt kills. My people know dis current better "
                   "dan anybody, and it don't like bein' sung to. Signed, Tide-Speaker Zabari, of da reef folk."),
             objectives=[K("Murloc Brinecaller", 4, LAG, "Murloc Brinecallers in the Clam Beds"),
                         K("Pearlthief Murloc", 3, LAG, "Pearlthief Murlocs in the Clam Beds"),
                         K("Lagoon Jelly", 3, LAG, "Lagoon Jellies in the Seagrass Meadows"),
                         K("Clambed Crab", 3, LAG, "Clambed Crabs among the Bommies")],
             accept=("Stop da singers first. When dey stop, da current comes back round on its own."),
             done=("Da current be runnin' da right way round again, and da silt be leavin' da beds. Zabari's "
                   "blessin' is on dis, and da marks be under da board.")),
        dict(id="cb_pl_jelly_bells", title="Jelly Bells for the Cook",
             desc=("A greasy note in Cookie Brannigan's round hand, with a stain that might be soup: the lagoon "
                   "jellies have a clear bell on top that sets like gelatine when you boil it, and it makes the best "
                   "clear broth I've had since the Leeward Star. Sixty castaways like a clear broth, and so do the "
                   "goblins, though they won't admit it. The stingers go in the bin, so cut them off first. Signed, "
                   "Cookie Brannigan, cook, Pearlwatch."),
             objectives=[F("cb_pl_jelly_bell", 8, "Jelly bells from Lagoon Jellies and Seagrass Rays' stomachs")],
             items={"cb_pl_jelly_bell": ("Jelly Bell", "A clear, wobbling bell of jelly with the stingers trimmed "
                                         "off. Cookie swears it's a delicacy.",
                                         ["Lagoon Jelly", "Seagrass Ray"])},
             accept=("The rays swallow the jellies whole, and the bells come out of their bellies hardly touched. "
                     "Don't ask me how I know."),
             done=("Broth for sixty tonight, and a bowl kept back for you if you come to the Driftwood. The marks "
                   "are under the board, mate.")),
        dict(id="cb_pl_anchor_line", title="Walk the Anchor Line",
             desc=("Pinned up with a brass tack by the Current-Keeper's goblin interpreter, who signed it for her: "
                   "the great current starts under the Anchor Line and runs down past the clam beds and the meadows. "
                   "The keeper wants someone to swim its first stretch and see that nothing's lodged in it. She "
                   "says, as near as the goblins can tell, that a current is like a throat and doesn't like "
                   "anything stuck in it. Signed for the Current-Keeper of the Shallows."),
             objectives=[X(LAG, "The Anchor Line", "Swim the current's start at the Anchor Line"),
                         X(LAG, "The Clam Beds", "Follow it past the Clam Beds"),
                         X(LAG, "The Seagrass Meadows", "Follow it through the Seagrass Meadows")],
             accept=("Let the current carry you where it can. It knows the way better than you do."),
             done=("Nothing lodged, you say, and the keeper glowed a long gold at that, which the goblins say means "
                   "she's pleased. The marks are under the board.")),
    ],
    [
        dict(id="cb_pl_mudsnout", title="Wanted: Old Mudsnout", group=True,
             desc=("Pinned up by Kojo Sharkstalker, with a shark's tooth through it for a pin: dere be a moray in "
                   "da blue holes older dan da others, wit' a snout like a mud-bank and jaws like a door. He took my "
                   "shark by da tail last week, and she won't go near da holes now. A shark dat's scared is no use "
                   "to anybody. Signed, Kojo Sharkstalker, Pearlwatch."),
             objectives=[BOSS("Old Mudsnout", LAG, "Kill Old Mudsnout at the Blue Holes")],
             accept=("He comes up out of da hole when somet'ing warm swims over it. Be warm, mon, and be ready."),
             done=("My shark went back to da holes dis mornin' and came home proud. Da marks be under da board, "
                   "and she says t'anks in her own way, which is mostly showin' her teeth.")),
        dict(id="cb_pl_basket_guard", title="Guard for the Baskets",
             desc=("A careful notice signed by Danilo for all the divers: the baskets don't make it home full any "
                   "more. Murlocs snatch them in the beds, crabs cut the cords at the bommies, morays come up out of "
                   "the holes at whoever's resting, and the jellies sting the hands that carry them. A diver with an "
                   "empty basket is a family without dinner. Signed, Danilo Tan, for the divers of Pearlwatch."),
             objectives=[K("Pearlthief Murloc", 4, LAG, "Pearlthief Murlocs in the Clam Beds"),
                         K("Clambed Crab", 3, LAG, "Clambed Crabs among the Bommies"),
                         K("Blue Hole Moray", 3, LAG, "Blue Hole Morays at the Blue Holes"),
                         K("Lagoon Jelly", 3, LAG, "Lagoon Jellies in the Seagrass Meadows")],
             accept=("Swim where the baskets go, from the beds out to the bommies. The divers will show you their "
                     "routes if you ask nicely."),
             done=("Every basket came home full today. Somebody's family is eating well tonight because of you, "
                   "and the tally says so too.")),
        dict(id="cb_pl_mouth_watch", title="Something at the Mouth",
             desc=("Captain Ottilie Marsh's hand, the way she writes a ship's log: the lagoon mouth's busy, and the "
                   "Leeward Star's people who fish there want it quieter. Jellies drift in on the tide, rays come up "
                   "the channel behind them, the morays follow the rays, and the brinecallers sit on the edge "
                   "singing at the lot of it. I've lost two lines and a good hook this week. Signed, Captain Ottilie "
                   "Marsh, the Leeward Star."),
             objectives=[K("Lagoon Jelly", 4, LAG, "Lagoon Jellies at the Lagoon Mouth"),
                         K("Seagrass Ray", 3, LAG, "Seagrass Rays at the Lagoon Mouth"),
                         K("Blue Hole Moray", 3, LAG, "Blue Hole Morays at the Blue Holes"),
                         K("Murloc Brinecaller", 3, LAG, "Murloc Brinecallers in the Clam Beds")],
             accept=("The tide turns at noon. Be at the mouth before it does, and you'll meet everything coming in."),
             done=("Two fish and a lobster this evening, and both lines still on the reel. My crew raised a cup to "
                   "you. Marks are under the board.")),
        dict(id="cb_pl_crab_shell", title="Shell for the Gemcutter",
             desc=("A tidy card from Gemcutter Rafiq Noor: the Clambed Crabs grow a ring of mother-of-pearl round "
                   "their shell where it meets the clam they've lived beside. Cut thin, it's the best inlay in the "
                   "Shallows, and I've apprentices who need practice before they're let near a real pearl. Shell "
                   "off the rays will do too, at a pinch. Signed, Rafiq Noor, gemcutter, Pearlwatch."),
             objectives=[F("cb_pl_crab_nacre", 8, "Nacre rings from Clambed Crabs and Seagrass Rays")],
             items={"cb_pl_crab_nacre": ("Nacre Ring", "A ring of mother-of-pearl grown round the edge of a crab's "
                                         "shell. It shines like oil on water.",
                                         ["Clambed Crab", "Seagrass Ray"])},
             accept=("Bring them whole if you can. An apprentice will crack a broken one, and then I'll have to "
                     "listen to it."),
             done=("Eight good rings, and two apprentices practising already. One of them cut his thumb, but the "
                   "inlay's straight. Marks are under the board.")),
        dict(id="cb_pl_diving_marks", title="Re-Set the Diving Marks",
             desc=("Pinned up by Nenek, who doesn't trust paper and has tied a knot in the corner of this one: the "
                   "divers mark their routes with floats on weighted lines, and the current's moved half of them. "
                   "Swim out to the clam beds, the bommies and the meadows and check that each float is where it "
                   "should be. A diver who follows a float to the wrong place doesn't always come back. Signed, "
                   "Nenek Sari Laut."),
             objectives=[X(LAG, "The Clam Beds", "Check the floats over the Clam Beds"),
                         X(LAG, "The Bommie Field", "Check the floats over the Bommie Field"),
                         X(LAG, "The Seagrass Meadows", "Check the floats over the Seagrass Meadows")],
             accept=("The floats are painted red. If one's moved, you'll know, because it'll be somewhere nobody "
                     "would ever dive."),
             done=("All where they should be, you say, so the current's settled again. Good, and the knot in the "
                   "corner means I'm grateful. Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE OUTER REEF. Rares: Ironjaw (the Spurs), the Brass Widow (the Brass Graveyard), Sea-Witch Ilvenna (the Drop-off).
# =====================================================================================================================
ZONES["outer_reef"] = dict(name="The Outer Reef", sets=[
    [
        dict(id="cb_or_ironjaw", title="Wanted: Ironjaw", group=True,
             desc=("A bounty notice from Captain Rizzle Brinegear, written on the back of a cargo manifest: "
                   "Ironjaw's been hitting my salvage lines on the Spurs, and he bit through a winch cable last "
                   "Tuesday like it was string. That's three hundred gold of cable and a very angry crew. He's got "
                   "iron in his teeth from all the wrecks he's chewed, so bring something that can take a bite. "
                   "Signed, Captain Rizzle Brinegear, of the salvage boat."),
             objectives=[BOSS("Ironjaw", REEF, "Kill Ironjaw on the Spurs")],
             accept=("Don't let him get your arm in his mouth. Anything that goes in there comes out a different "
                     "shape."),
             done=("The cable's holding and so's my temper. Your pay's under the board, minus nothing, which you'll "
                   "notice is a first for me.")),
        dict(id="cb_or_graveyard", title="Clear the Graveyard",
             desc=("Boss Grindla's capitals again, angrier than usual: the Brass Graveyard's crawling. The lurkers "
                   "sit in the holds and grab whoever reaches in, the barnacled ones crust over the hatches I need "
                   "open, the morays live in the hulls and the spur crabs cut my divers' lines. There's ancient brass "
                   "in those wrecks and I want it up before it rots. Signed, Boss Grindla Sprocketsea."),
             objectives=[K("Wreck Lurker", 4, REEF, "Wreck Lurkers in the Brass Graveyard"),
                         K("Barnacled Lurker", 3, REEF, "Barnacled Lurkers in the Brass Graveyard"),
                         K("Reef Moray", 3, REEF, "Reef Morays on the Back Reef"),
                         K("Spur Crab", 3, REEF, "Spur Crabs on the Back Reef")],
             accept=("Don't reach into a hold you can't see the bottom of. My divers learned that the hard way."),
             done=("Two hatches open and the brass coming up by the crate. I'm almost cheerful. Marks are under the "
                   "board, and don't spread it about.")),
        dict(id="cb_or_spur_patrol", title="Patrol the Spurs",
             desc=("Tide-Captain Mosese Tupou, in the big round hand: the Spurs are where the divers rest between "
                   "drops, and they can't rest with what's on them now. Spur serpents in the cracks, morays in the "
                   "coral, crabs on the ledges and the Brine Court's scouts counting our divers from the far end. "
                   "Give the Spurs back to the people who work them. Signed, Mosese Tupou, Tide-Captain."),
             objectives=[K("Spur Serpent", 4, REEF, "Spur Serpents on the Spurs"),
                         K("Reef Moray", 3, REEF, "Reef Morays on the Spurs"),
                         K("Spur Crab", 3, REEF, "Spur Crabs on the Back Reef"),
                         K("Brine Court Scout", 3, REEF, "Brine Court Scouts at the Drop-off")],
             accept=("Swim the spurs from the shallow end out. The scouts are always at the far end, watching."),
             done=("The divers slept on the Spurs this afternoon like it was a beach. The tally's got your name in "
                   "it again. Marks are under the board.")),
        dict(id="cb_or_brass_fittings", title="Brass for the Pier",
             desc=("Pinned by Dockmaster Pazzik, in a hand so small it's hard to read: the lurkers in the "
                   "graveyard carry bits of the wrecks round with them, stuck in their shells and their claws. A "
                   "good deal of it's old brass fittings, and the pier's short of fittings. I'll pay for every one "
                   "that comes back in one piece. Signed, Dockmaster Pazzik, Pearlwatch."),
             objectives=[F("cb_or_wreck_fitting", 8, "Brass fittings from Wreck Lurkers and Barnacled Lurkers")],
             items={"cb_or_wreck_fitting": ("Wreck-Brass Fitting", "A brass fitting off a ship older than anything "
                                            "goblins have built, crusted green but sound.",
                                            ["Wreck Lurker", "Barnacled Lurker"])},
             accept=("If it's cracked, leave it. A cracked fitting on my pier is a sunk boat in a month."),
             done=("Eight sound fittings, and the north end of the pier's dry again. That's worth paying for, and "
                   "I don't say that often. Marks are under the board.")),
        dict(id="cb_or_reef_survey", title="A Survey of the Reef",
             desc=("Pinned up by Shipwright Nokko, with a rough map of the reef drawn underneath: I'm building a "
                   "bigger outrigger for the deep runs, and I need to know where she can tie up on the reef. Swim "
                   "the Back Reef, the Spurs and the Drop-off and tell me what the water's doing at each. I'd go "
                   "myself, but I can't swim, which is a strange thing to admit for a shipwright. Signed, Nokko, "
                   "shipwright, Pearlwatch."),
             objectives=[X(REEF, "The Back Reef", "Look over the moorings on the Back Reef"),
                         X(REEF, "The Spurs", "Look over the moorings on the Spurs"),
                         X(REEF, "The Drop-off", "Look over the moorings at the Drop-off")],
             accept=("Look for anywhere a rope could go round something solid. That's all a boat really needs."),
             done=("The Back Reef for calm days and the Spurs for rough ones, you say. The Drop-off for nobody, "
                   "which I'd guessed. Marks are under the board.")),
    ],
    [
        dict(id="cb_or_brass_widow", title="Wanted: The Brass Widow", group=True,
             desc=("A notice in Grindla's capitals, with a drawing of a lurker covered in brass: one of the lurkers "
                   "in the graveyard has grown huge, and she's covered herself in so much old brass that my divers "
                   "call her the Brass Widow. She's sitting in the best hold I've ever found, and she doesn't let "
                   "anyone out who goes in. I've lost one diver and a very good winch to her. Signed, Boss Grindla "
                   "Sprocketsea."),
             objectives=[BOSS("The Brass Widow", REEF, "Kill the Brass Widow in the Brass Graveyard")],
             accept=("She's sitting on the brass, so don't hit the brass. Hit her, and the brass is mine."),
             done=("The hold's open, and what's in it would make a Booty Bay baron weep. You did well. Your pay's "
                   "under the board, and it's a generous one.")),
        dict(id="cb_or_drop_off_watch", title="Watch at the Drop-off",
             desc=("Kojo Sharkstalker's hand, with a tooth for a pin: da naga be comin' up da Drop-off every "
                   "mornin' now, scouts and sea-witches both. Da serpents and da morays come wit' dem, like dey be "
                   "huntin' together. My shark won't go near da edge, and she be braver dan me. Signed, Kojo "
                   "Sharkstalker."),
             objectives=[K("Brine Court Scout", 4, REEF, "Brine Court Scouts at the Drop-off"),
                         K("Brine Court Sea-Witch", 3, REEF, "Brine Court Sea-Witches at the Drop-off"),
                         K("Spur Serpent", 3, REEF, "Spur Serpents on the Spurs"),
                         K("Reef Moray", 3, REEF, "Reef Morays on the Spurs")],
             accept=("Da sea-witches keep da current quiet so you don't hear dem. If da water goes still, look up."),
             done=("Nobody counted us dis mornin', and my shark went right up to da edge. Da marks be under da "
                   "board, mon.")),
        dict(id="cb_or_hulls", title="The Hulls Aren't Empty",
             desc=("Captain Rizzle on a manifest again: every wreck I tow off the Back Reef is full of something. "
                   "Morays in the bilges, crabs in the rigging, lurkers in the holds and the barnacled ones grown "
                   "right into the planks. My crew won't board till somebody's been through first. Signed, Captain "
                   "Rizzle Brinegear."),
             objectives=[K("Reef Moray", 4, REEF, "Reef Morays on the Back Reef"),
                         K("Spur Crab", 3, REEF, "Spur Crabs on the Back Reef"),
                         K("Wreck Lurker", 3, REEF, "Wreck Lurkers in the Brass Graveyard"),
                         K("Barnacled Lurker", 3, REEF, "Barnacled Lurkers in the Brass Graveyard")],
             accept=("Go through the holds first and the decks after. Things run up when you come in from below."),
             done=("My crew boarded the old galleon this morning without anybody screaming. That's a good day by "
                   "my measure. Marks are under the board.")),
        dict(id="cb_or_witch_charms", title="Sea-Witch Charms",
             desc=("Pinned by Tide-Speaker Zabari with a twist of red cord: da sea-witches wear little charms of "
                   "shell and hair to keep da current quiet round dem. I want to see how dey work, mon, so my "
                   "people can make da current quiet round ours. Da scouts carry dem too, sometimes. Signed, "
                   "Tide-Speaker Zabari."),
             objectives=[F("cb_or_witch_charm", 6, "Quiet-charms from Brine Court Sea-Witches and Scouts")],
             items={"cb_or_witch_charm": ("Quiet-Charm", "A knot of shell, hair and something like scales. The water "
                                          "round it goes oddly still.",
                                          ["Brine Court Sea-Witch", "Brine Court Scout"])},
             accept=("Don't wear dem, mon. Carry dem in your bag, and keep da bag shut."),
             done=("Six charms, and I t'ink I see how dey do it now. My people will be quiet as fish by da next "
                   "moon. Da marks be under da board.")),
        dict(id="cb_or_line_check", title="Check the Salvage Lines",
             desc=("Pinned by Dockmaster Pazzik in that very small hand: the salvage crew run lines from the pier "
                   "out to the graveyard, and the crabs cut them as fast as we tie them. Swim the lines out through "
                   "the Back Reef to the graveyard and tell me where they're cut. I'll send a rigger out with new "
                   "rope. Signed, Dockmaster Pazzik."),
             objectives=[X(REEF, "The Back Reef", "Follow the lines across the Back Reef"),
                         X(REEF, "The Spurs", "Follow the lines past the Spurs"),
                         X(REEF, "The Brass Graveyard", "Follow the lines to the Brass Graveyard")],
             accept=("The lines are yellow, and the crabs love the yellow ones best. Nobody knows why."),
             done=("Cut in two places, both near the graveyard, where the crabs are thickest. A rigger's on "
                   "his way. Marks are under the board.")),
    ],
    [
        dict(id="cb_or_ilvenna", title="Wanted: Sea-Witch Ilvenna", group=True,
             desc=("A notice in Ika Salim's quick hand, with Nenek's knot in the corner: there's a sea-witch at the "
                   "Drop-off who doesn't just keep the current quiet, she turns it. Two divers got pulled off the "
                   "edge last week and only one of them came back up. The scouts call her the queen's favourite, "
                   "and she wears a pearl the size of my fist. Signed, Ika Salim, with Nenek's knot."),
             objectives=[BOSS("Sea-Witch Ilvenna", REEF, "Kill Sea-Witch Ilvenna at the Drop-off")],
             accept=("When the water starts to pull, swim against it straight away. If you wait, it's too strong."),
             done=("The current at the edge goes straight down again, the way it's meant to. Nenek tied another "
                   "knot, and I don't know what two means. Marks are under the board.")),
        dict(id="cb_or_full_reef", title="The Whole Reef, Please",
             desc=("Pinned by Tide-Captain Mosese Tupou: a big day on the reef tomorrow, with every diver we've got "
                   "going out to the Drop-off. I want the reef clear of everything that bites before they go. The "
                   "serpents on the Spurs, the crabs and morays on the Back Reef and the scouts at the edge. Signed, "
                   "Mosese Tupou, Tide-Captain."),
             objectives=[K("Spur Serpent", 4, REEF, "Spur Serpents on the Spurs"),
                         K("Spur Crab", 3, REEF, "Spur Crabs on the Back Reef"),
                         K("Reef Moray", 3, REEF, "Reef Morays on the Back Reef"),
                         K("Brine Court Scout", 3, REEF, "Brine Court Scouts at the Drop-off")],
             accept=("Work your way out. The divers will come after you, so leave the path clear behind you."),
             done=("Every diver out and every diver back. I'll take that over a full tally any day. Your marks are "
                   "under the board.")),
        dict(id="cb_or_whisper_holds", title="The Holds That Whisper",
             desc=("Captain Ottilie Marsh's careful hand: the Leeward Star's people won't work the graveyard any "
                   "more, because they say something whispers in the deep holds. I'm not one for ghosts, but I'll "
                   "have the holds cleared of what we can see. Lurkers, barnacled things and whatever's got into the "
                   "wrecks with them. Signed, Captain Ottilie Marsh."),
             objectives=[K("Wreck Lurker", 4, REEF, "Wreck Lurkers in the Brass Graveyard"),
                         K("Barnacled Lurker", 4, REEF, "Barnacled Lurkers in the Brass Graveyard"),
                         K("Reef Moray", 3, REEF, "Reef Morays on the Back Reef"),
                         K("Spur Serpent", 3, REEF, "Spur Serpents on the Spurs")],
             accept=("If you hear the whispering, keep working. That's what I'd tell my crew, anyway."),
             done=("My people went back into the graveyard this afternoon, and nobody heard anything. Or nobody "
                   "said so, which I'll take. Marks are under the board.")),
        dict(id="cb_or_serpent_scales", title="Spur Serpent Scales",
             desc=("Pinned up by Fisher Hana Ruatoki with a fish hook: the spur serpents shed scales as hard as "
                   "horn, and they make the best fish-hooks I've ever tied. My students lose a hook a day to the "
                   "reef, so I need a lot of them. The morays' scales will do as well, if they're big ones. Signed, "
                   "Hana Ruatoki, fisher, Pearlwatch."),
             objectives=[F("cb_or_serpent_scale", 8, "Hard scales from Spur Serpents and Reef Morays")],
             items={"cb_or_serpent_scale": ("Spur-Serpent Scale", "A scale as hard as horn and as sharp as a hook "
                                            "already. Hana will finish it.",
                                            ["Spur Serpent", "Reef Moray"])},
             accept=("Wear gloves when you cut them out. The scales are sharp, and so are the serpents."),
             done=("Eight scales, which is a week of hooks for my students. They'll still lose them all to the "
                   "reef, but they'll lose them slower. Marks are under the board.")),
        dict(id="cb_or_edge_marks", title="Paint the Edge",
             desc=("Ika Salim again, in a hurry: Nenek wants white marks painted along the edge of the reef, so a "
                   "diver in the dark can see where the Drop-off starts. I've painted the Back Reef already, but the "
                   "Spurs and the Drop-off need doing, and Nenek won't let me go past the Spurs alone. Take the pot "
                   "from the board and paint a mark at each. Signed, Ika Salim."),
             objectives=[X(REEF, "The Back Reef", "Touch up the marks on the Back Reef"),
                         X(REEF, "The Spurs", "Paint a mark on the Spurs"),
                         X(REEF, "The Drop-off", "Paint a mark at the Drop-off")],
             accept=("The scouts at the Drop-off will watch you paint. Paint quickly, and don't give them long to look."),
             done=("Marks on the Spurs and at the edge, so now even I can't miss it. Don't tell Nenek I said that. "
                   "Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE SUNLIT CANOPY. Rares: the Drifting Queen (the Bladder Fields), Tangleking Mrrglash (the Tangle), Old Goldenwing
# (the Sunshafts).
# =====================================================================================================================
ZONES["sunlit_canopy"] = dict(name="The Sunlit Canopy", sets=[
    [
        dict(id="cb_sc_drifting_queen", title="Wanted: The Drifting Queen", group=True,
             desc=("A notice in Bellwright Fizzik's oily goblin print: there's a jelly in the Bladder Fields so big "
                   "she drifts over the bladders like a cloud, and her tendrils trail half the length of the field. "
                   "She drifts across my air-lines and stings through the hose. Every time she does, Bellmoor loses "
                   "half a day's air. Signed, Bellwright Fizzik Tallowbrass, Bellmoor."),
             objectives=[BOSS("The Drifting Queen", CAN, "Kill the Drifting Queen in the Bladder Fields")],
             accept=("Don't swim under her. The tendrils hang down further than you think they do."),
             done=("Not one hose stung all day, and the bell's pressure is perfect. Your pay's under the board, "
                   "and there's air in it, metaphorically.")),
        dict(id="cb_sc_landing", title="Clear the Landing",
             desc=("Pinned by Bell-Cook Marta Oyelaran, in a big, warm hand: everything that comes down to Bellmoor "
                   "comes through the Landing, and so does everything that wants to eat it. Kelp crabs on the mats, "
                   "frond rays in the strands, jellies drifting over and the murlocs from the Tangle stealing what "
                   "they can carry. My kitchen runs on what comes down. Signed, Marta Oyelaran, Bell-Cook, "
                   "Bellmoor."),
             objectives=[K("Kelp Crab", 4, CAN, "Kelp Crabs at the Landing"),
                         K("Frond Ray", 3, CAN, "Frond Rays at the Landing"),
                         K("Bladder Jelly", 3, CAN, "Bladder Jellies in the Bladder Fields"),
                         K("Kelpstrider Murloc", 3, CAN, "Kelpstrider Murlocs in the Tangle")],
             accept=("The crabs hide under the frond mats. Lift a mat and you'll find three of them."),
             done=("The supplies came down whole today, and there's jollof for everyone tonight. Come and eat, "
                   "because there's more than enough. Marks are under the board.")),
        dict(id="cb_sc_tangle_raid", title="The Tangle's Getting Bold",
             desc=("Pinned by Rangi Tawhiri with a carved bone toggle: the Tangle's murlocs have been coming up "
                   "the strands at night and cutting the frond mats loose. The bladdercallers sing them on, and the "
                   "crabs and rays come after them for the scraps. It's not war, but it's close to it. Signed, Rangi "
                   "Tawhiri, Bellmoor."),
             objectives=[K("Kelpstrider Murloc", 4, CAN, "Kelpstrider Murlocs in the Tangle"),
                         K("Murloc Bladdercaller", 3, CAN, "Murloc Bladdercallers in the Tangle"),
                         K("Kelp Crab", 3, CAN, "Kelp Crabs at the Landing"),
                         K("Frond Ray", 3, CAN, "Frond Rays in the Sunshafts")],
             accept=("Go into the Tangle from the top. The murlocs build their huts facing down, so they won't see "
                     "you coming."),
             done=("Not a mat cut loose last night. The murlocs are sulking, and I'll take sulking over cutting. "
                   "Marks are under the board.")),
        dict(id="cb_sc_bladder_gas", title="Gas for the Bell",
             desc=("Fizzik's oily print again: the bladder jellies hold a pocket of light gas in their bells, and "
                   "with a bit of goblin work it tops up the air-bell's lift tanks. I need a few dozen and I need "
                   "them before the next big swell. The frond rays carry the same gas in their wings, smaller. "
                   "Signed, Bellwright Fizzik Tallowbrass."),
             objectives=[F("cb_sc_gas_sac", 8, "Gas sacs from Bladder Jellies and Frond Rays")],
             items={"cb_sc_gas_sac": ("Lift-Gas Sac", "A soft, bobbing sac of gas that wants to float up out of your "
                                      "hand.", ["Bladder Jelly", "Frond Ray"])},
             accept=("Hold them tight. If one gets away, it'll float all the way to the surface, and so will "
                     "you if you chase it."),
             done=("The tanks are full, and the bell's riding the swell like a cork. That's good engineering, if I "
                   "say so myself. Marks are under the board.")),
        dict(id="cb_sc_sunshaft_count", title="Count the Sunshafts",
             desc=("Pinned up by the Keeper of the Lightwell, with a goblin's translation scratched beneath: the "
                   "Lightwell drinks the light that comes down the sunshafts, and the keeper wants to know how many "
                   "are open today. Swim the Sunshafts, the Bladder Fields and the Way Down and count the light "
                   "falling through. The keeper says the count tells her how much light Bellmoor will have tonight. "
                   "Signed for the Keeper of the Lightwell."),
             objectives=[X(CAN, "The Sunshafts", "Count the light in the Sunshafts"),
                         X(CAN, "The Bladder Fields", "Count the light over the Bladder Fields"),
                         X(CAN, "The Way Down", "Count the light at the Way Down")],
             accept=("Look up, not down. The light comes from above, which the keeper says surface folk always "
                     "forget."),
             done=("A good count, and the Lightwell will be bright tonight. The keeper glowed at your name, and the "
                   "goblins say that's a thank you. Marks are under the board.")),
    ],
    [
        dict(id="cb_sc_mrrglash", title="Wanted: Tangleking Mrrglash", group=True,
             desc=("Pinned by Shadow-Hunter Ama'zuri, with a spearhead through it: da Tangle has a king now, mon, "
                   "a big one wit' a crown of kelp, and he be leadin' raids on Bellmoor's mats. Murlocs wit' a king "
                   "be ten times worse dan murlocs wit'out one. Take him down and dey'll go back to fightin' each "
                   "other. Signed, Shadow-Hunter Ama'zuri, Bellmoor."),
             objectives=[BOSS("Tangleking Mrrglash", CAN, "Kill Tangleking Mrrglash in the Tangle")],
             accept=("He sits in da biggest hut in da middle. Burn it if you can, but underwater you can't, so "
                     "just hit him."),
             done=("No king, no raids, and da Tangle be squabblin' again like murlocs should. Da marks be under da "
                   "board, mon.")),
        dict(id="cb_sc_strand_watch", title="Watch the Strands",
             desc=("The Weaver of the Mat's notice, translated by a goblin in a hurry: the strands between the "
                   "frond mats are the weavers' work, and things keep breaking them. Crabs cut them, rays tangle in "
                   "them, jellies sting the weavers who mend them, and the murlocs steal the thread. The weaver asks "
                   "for help in a pattern of light the goblins call very polite. Signed for the Weaver of the Mat."),
             objectives=[K("Kelp Crab", 4, CAN, "Kelp Crabs on the strands"),
                         K("Frond Ray", 3, CAN, "Frond Rays tangled in the strands"),
                         K("Bladder Jelly", 3, CAN, "Bladder Jellies in the Bladder Fields"),
                         K("Kelpstrider Murloc", 3, CAN, "Kelpstrider Murlocs in the Tangle")],
             accept=("Don't cut a tangled ray loose from a strand, because you'll cut the strand too. Kill it and "
                     "the weavers will untangle it."),
             done=("The weavers mended four strands today and lost none. The Weaver glowed a soft blue that "
                   "nobody's translated yet. Marks are under the board.")),
        dict(id="cb_sc_way_down", title="Keep the Way Down Open",
             desc=("Bosun Pete Halloran's square sailor's hand: the Way Down is how Bellmoor gets to the halls, "
                   "and it's full of jellies and rays this week. The murlocs have started hanging round the top of "
                   "it, and the bladdercallers sing whatever's coming down off the strands. I ran from the wrecks "
                   "once, and I'm not having anyone else do the same. Signed, Bosun Pete Halloran."),
             objectives=[K("Bladder Jelly", 4, CAN, "Bladder Jellies at the Way Down"),
                         K("Frond Ray", 3, CAN, "Frond Rays at the Way Down"),
                         K("Murloc Bladdercaller", 3, CAN, "Murloc Bladdercallers in the Tangle"),
                         K("Kelpstrider Murloc", 3, CAN, "Kelpstrider Murlocs in the Tangle")],
             accept=("Swim the Way Down twice, once each way. Things come up behind you if you only go down."),
             done=("Clear all the way down to the halls and back. I sent two new divers down it this afternoon and "
                   "they came back grinning. Marks are under the board.")),
        dict(id="cb_sc_tangle_thread", title="Thread the Murlocs Stole",
             desc=("The Weaver of the Mat again, through the goblin: the murlocs of the Tangle steal the weavers' "
                   "glowing thread and weave it into their huts. The weavers would like it back, and they say the "
                   "murlocs carry spools of it on their belts. The bladdercallers wear it like a sash. Signed for "
                   "the Weaver of the Mat."),
             objectives=[F("cb_sc_glow_thread", 8, "Spools of glow-thread from Kelpstrider Murlocs and "
                                                     "Bladdercallers")],
             items={"cb_sc_glow_thread": ("Spool of Glow-Thread", "A spool of the Oaren weavers' thread, still "
                                          "glowing faintly. It's knotted in murloc fashion, which is badly.",
                                          ["Kelpstrider Murloc", "Murloc Bladdercaller"])},
             accept=("Don't unknot it. The weavers say murloc knots are a kind of crime, and they want to see the "
                     "evidence."),
             done=("The weavers have their thread back, and they've unknotted it with great ceremony. You've been "
                   "glowed at, warmly. Marks are under the board.")),
        dict(id="cb_sc_mat_check", title="Walk the Mats",
             desc=("Marta Oyelaran again, in her warm hand: the frond mats drift a little every day, and some of "
                   "them drift right off the canopy into the deep. Swim the Landing, the Bladder Fields and the "
                   "Tangle and see that the mats are still tied. A cook who loses a mat loses her herb garden. "
                   "Signed, Marta Oyelaran."),
             objectives=[X(CAN, "The Landing", "Check the mats at the Landing"),
                         X(CAN, "The Bladder Fields", "Check the mats in the Bladder Fields"),
                         X(CAN, "The Tangle", "Check the mats near the Tangle")],
             accept=("The ties are green rope. If a mat's loose, it'll be swaying more than the others."),
             done=("All tied, and my herbs are where I left them. There's stew tonight with your name on a bowl. "
                   "Marks are under the board.")),
    ],
    [
        dict(id="cb_sc_goldenwing", title="Wanted: Old Goldenwing", group=True,
             desc=("A notice from Rangi Tawhiri, with a carved fish-hook pinned through it: there's a frond ray in "
                   "the Sunshafts who's gone gold all over from swimming in the light, and he's grown as big as an "
                   "outrigger. He dives at anything in the shafts, divers included. My grandfather would have called "
                   "him a taniwha's cousin and left him alone, but we can't. Signed, Rangi Tawhiri."),
             objectives=[BOSS("Old Goldenwing", CAN, "Kill Old Goldenwing in the Sunshafts")],
             accept=("He comes down out of the light, so you won't see him till he's on you. Look for the shadow."),
             done=("The Sunshafts are safe to swim again. I'll carve something for the old one, because he was "
                   "beautiful. Marks are under the board.")),
        dict(id="cb_sc_canopy_round", title="A Round of the Canopy",
             desc=("Fizzik's print, pinned up beside his last one: it's inspection day, and I want the canopy "
                   "clear before the inspectors come. The inspectors are me, so I want it really clear. Crabs at the "
                   "Landing, rays in the shafts, jellies in the fields and murlocs in the Tangle. Signed, Bellwright "
                   "Fizzik Tallowbrass."),
             objectives=[K("Kelp Crab", 4, CAN, "Kelp Crabs at the Landing"),
                         K("Frond Ray", 3, CAN, "Frond Rays in the Sunshafts"),
                         K("Bladder Jelly", 3, CAN, "Bladder Jellies in the Bladder Fields"),
                         K("Murloc Bladdercaller", 3, CAN, "Murloc Bladdercallers in the Tangle")],
             accept=("Do it in that order. I've written the order down, so don't make me write it down twice."),
             done=("Inspection passed, and I gave myself a very good mark. You'll have a good one too, under the "
                   "board.")),
        dict(id="cb_sc_fields_clear", title="The Bladder Fields Are Full",
             desc=("Ama'zuri's hand, with a spearhead: da Bladder Fields be so full of jellies dat a diver can't "
                   "swim t'rough wit'out gettin' stung. Da rays come in to eat dem, da crabs come in to eat da "
                   "rays, and da murlocs come in to eat everyt'ing. Dat's a circle, mon, and I want it broken. "
                   "Signed, Shadow-Hunter Ama'zuri."),
             objectives=[K("Bladder Jelly", 4, CAN, "Bladder Jellies in the Bladder Fields"),
                         K("Frond Ray", 3, CAN, "Frond Rays in the Bladder Fields"),
                         K("Kelp Crab", 3, CAN, "Kelp Crabs at the Landing"),
                         K("Kelpstrider Murloc", 3, CAN, "Kelpstrider Murlocs in the Tangle")],
             accept=("Start wit' da jellies. Everyt'ing else is just comin' to eat dem."),
             done=("Da fields be open, and da circle be broken for a day or two. Dat's all you ever get wit' a "
                   "circle. Marks be under da board.")),
        dict(id="cb_sc_crab_meat", title="Crab for the Kitchen",
             desc=("Marta Oyelaran's warm hand, with a recipe card stuck to the back: the kelp crabs up on the "
                   "canopy are sweet as anything, and the castaways in Bellmoor haven't had crab since the Leeward "
                   "Star went down. Bring me claw meat, and I'll make enough pepper soup for the whole town. Ray "
                   "wing will do as well, if the crabs are hiding. Signed, Marta Oyelaran."),
             objectives=[F("cb_sc_crab_claw", 8, "Claw meat from Kelp Crabs and wing from Frond Rays")],
             items={"cb_sc_crab_claw": ("Sweet Crab Claw", "A big, sweet claw off a kelp crab, still in its shell. "
                                        "Marta will know what to do with it.",
                                        ["Kelp Crab", "Frond Ray"])},
             accept=("Crack them at the knuckle, not the claw. That's how my mother did it, and she was right."),
             done=("Pepper soup for the whole of Bellmoor tonight, and the Oaren came to watch the pot boil. Marks "
                   "are under the board, and so's a bowl.")),
        dict(id="cb_sc_bell_lines", title="Check the Bell's Air-Lines",
             desc=("Fizzik's oily print, very neat for once: the air-lines run from the bell up through the canopy "
                   "to the floats on the surface. Swim the Landing, the Sunshafts and the Way Down and check every "
                   "coupling for leaks. A leak shows as a line of bubbles, and a line of bubbles is a line of my "
                   "money going up. Signed, Bellwright Fizzik Tallowbrass."),
             objectives=[X(CAN, "The Landing", "Check the couplings at the Landing"),
                         X(CAN, "The Sunshafts", "Check the couplings in the Sunshafts"),
                         X(CAN, "The Way Down", "Check the couplings at the Way Down")],
             accept=("If you see bubbles, don't poke the coupling. Poking makes it worse. Tell me instead."),
             done=("Two small leaks at the Way Down, and Pete's off fixing them. The rest are tight as a goblin's "
                   "purse. Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE KELP HALLS. Rares: Seven-Fangs (the Long Hall), Hymnback (the Cathedral), Stalk-Mistress Vashra (the Bladder
# Grotto). Grandmother Coil is the leviathans' weekly, not the board's.
# =====================================================================================================================
ZONES["kelp_halls"] = dict(name="The Kelp Halls", sets=[
    [
        dict(id="cb_kh_seven_fangs", title="Wanted: Seven-Fangs", group=True,
             desc=("Ama'zuri's notice, with a spearhead through it: Seven-Fangs hunts da Long Hall, a serpent wit' "
                   "seven fangs in her jaw where any sensible serpent has two. She took one of Pete's divers and "
                   "two of mine, and she don't even eat dem, mon, she just bites and swims on. Somet'ing like dat "
                   "needs to stop. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[BOSS("Seven-Fangs", HALLS, "Kill Seven-Fangs in the Long Hall")],
             accept=("Her venom locks your muscles up. Bring somebody who can wash a poison out, or you'll be "
                     "standin' still when she comes back."),
             done=("Seven fangs, and I've counted dem twice. Da Long Hall be safer dan it's been since da bell came "
                   "down. Da marks be under da board.")),
        dict(id="cb_kh_halls_round", title="A Round of the Halls",
             desc=("Pinned by Bosun Pete Halloran: I want a full round of the halls before the next salvage run. "
                   "Morays at the Gate of Stalks, lurkers in the Cathedral, coilspawn in the Serpent's Coil and the "
                   "Brine Court's stalkers in the Long Hall. Anything left breathing will be waiting for my divers. "
                   "Signed, Bosun Pete Halloran."),
             objectives=[K("Hall Moray", 4, HALLS, "Hall Morays at the Gate of Stalks"),
                         K("Kelp Lurker", 3, HALLS, "Kelp Lurkers in the Cathedral"),
                         K("Coilspawn", 3, HALLS, "Coilspawn in the Serpent's Coil"),
                         K("Kelp Stalker", 3, HALLS, "Kelp Stalkers in the Long Hall")],
             accept=("Go through the halls in a circle. If you go straight through, they close up behind you."),
             done=("The salvage run went out this morning and came back with everyone. I'll buy you a drink at "
                   "Marta's. Marks are under the board.")),
        dict(id="cb_kh_cathedral", title="The Cathedral's Too Quiet",
             desc=("Pete's square hand again, a bit shakier: the lurkers in the Cathedral sit in the dark with "
                   "their heads cocked like they're hearing music. I don't like it, and the morays and coilspawn "
                   "round them don't help. The stalkers have started using the Cathedral to watch the halls. "
                   "Signed, Bosun Pete Halloran."),
             objectives=[K("Kelp Lurker", 4, HALLS, "Kelp Lurkers in the Cathedral"),
                         K("Hall Moray", 3, HALLS, "Hall Morays in the Cathedral"),
                         K("Kelp Stalker", 3, HALLS, "Kelp Stalkers watching from the Cathedral"),
                         K("Coilspawn", 3, HALLS, "Coilspawn in the Bladder Grotto")],
             accept=("Don't stop to listen. That's how they get you, I'm sure of it."),
             done=("The Cathedral's just a hall of kelp again. I went in there myself this afternoon, and I only "
                   "ran a little bit. Marks are under the board.")),
        dict(id="cb_kh_moray_teeth", title="Moray Teeth for Skeezle",
             desc=("Trader Skeezle Brassbottom's flashy notice, with a price list along the bottom: hall moray "
                   "teeth are curved like fish-hooks and as sharp as glass, and up top they sell as charms to every "
                   "sailor in Booty Bay. Coilspawn teeth sell even better, because they're venomous and people like "
                   "that in a charm. I'll pay the board's rate and be grateful about it. Signed, Trader Skeezle "
                   "Brassbottom, Bellmoor."),
             objectives=[F("cb_kh_hall_tooth", 8, "Teeth from Hall Morays and Coilspawn")],
             items={"cb_kh_hall_tooth": ("Hooked Hall-Tooth", "A curved tooth as sharp as glass. Skeezle has already "
                                         "priced it in his head.", ["Hall Moray", "Coilspawn"])},
             accept=("Don't prick yourself on the coilspawn ones. I'm not paying for the antidote."),
             done=("Eight teeth, and I've sold four already to a sailor who was down here for an hour. Business is "
                   "good. Marks are under the board.")),
        dict(id="cb_kh_hall_markers", title="Mark the Halls",
             desc=("Rangi Tawhiri's hand, with a carved toggle: every hall looks the same once you're inside, and "
                   "two of our divers got lost for a day last week. I've carved markers for the Gate of Stalks, the "
                   "Cathedral and the Hollow. Take them down and fix one in each, where a diver can see it. Signed, "
                   "Rangi Tawhiri."),
             objectives=[X(HALLS, "The Gate of Stalks", "Fix a marker at the Gate of Stalks"),
                         X(HALLS, "The Cathedral", "Fix a marker in the Cathedral"),
                         X(HALLS, "The Hollow", "Fix a marker in the Hollow")],
             accept=("Tie them to a stalk at head height. If you put them low, the crabs eat the twine."),
             done=("Three markers up, and nobody's been lost since. My carving's never been more useful. Marks are "
                   "under the board.")),
    ],
    [
        dict(id="cb_kh_hymnback", title="Wanted: Hymnback", group=True,
             desc=("A notice in Pete's hand, shaky and short of sleep: there's a lurker in the Cathedral bigger "
                   "than the rest, and it doesn't just listen to the music, it sings it back. The divers call it "
                   "Hymnback, and they won't go in when they hear it. Neither will I. Signed, Bosun Pete Halloran."),
             objectives=[BOSS("Hymnback", HALLS, "Kill Hymnback in the Cathedral")],
             accept=("When it starts to sing, keep hitting it. Whatever you do, don't start humming along."),
             done=("No singing in the Cathedral last night, and I slept like a sailor in harbour. I owe you that, "
                   "and the marks are under the board.")),
        dict(id="cb_kh_stalkers", title="The Court's Stalkers",
             desc=("Ama'zuri's hand: da Brine Court's stalkers be in da halls now, huntin' my game and watchin' "
                   "Bellmoor. Dey use da morays like hounds and da coilspawn like traps. Da lurkers be stayin' out "
                   "of deir way, which tells you somet'ing. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[K("Kelp Stalker", 4, HALLS, "Kelp Stalkers in the Long Hall"),
                         K("Hall Moray", 3, HALLS, "Hall Morays at the Gate of Stalks"),
                         K("Coilspawn", 3, HALLS, "Coilspawn in the Serpent's Coil"),
                         K("Kelp Lurker", 3, HALLS, "Kelp Lurkers in the Bladder Grotto")],
             accept=("Dey hide in da kelp so you can't see dem. Look for da kelp dat ain't movin' wit' da current."),
             done=("Da Court lost its eyes in da halls for a day or two. Dey'll send more, but dey'll send dem "
                   "slower. Marks be under da board.")),
        dict(id="cb_kh_grotto", title="The Grotto's Crawling",
             desc=("Fizzik's oily print: the Bladder Grotto's where the bell's spare tanks hang, and it's full of "
                   "lurkers and coilspawn this week. The morays have moved in behind them and the stalkers come to "
                   "watch. I can't send a goblin in there for the tanks, and goblins don't like being sent into "
                   "things anyway. Signed, Bellwright Fizzik Tallowbrass."),
             objectives=[K("Kelp Lurker", 4, HALLS, "Kelp Lurkers in the Bladder Grotto"),
                         K("Coilspawn", 3, HALLS, "Coilspawn in the Bladder Grotto"),
                         K("Hall Moray", 3, HALLS, "Hall Morays at the Gate of Stalks"),
                         K("Kelp Stalker", 3, HALLS, "Kelp Stalkers in the Hollow")],
             accept=("The tanks are the big round things. Please don't hit the big round things."),
             done=("The tanks are back at the bell, and none of them have dents in. You've got a gentle touch for "
                   "a fighter. Marks are under the board.")),
        dict(id="cb_kh_stalker_cloth", title="Court Silk off the Stalkers",
             desc=("The Weaver of the Mat, through a goblin: the Brine Court's stalkers wrap themselves in sea "
                   "silk dyed the colour of kelp, and the weavers want to know how they dye it. The cloth is the "
                   "only way to find out, so they'd like some of it. The weavers also say they're sorry for asking "
                   "you to take it off the naga, which the goblins found funny. Signed for the Weaver of the Mat."),
             objectives=[F("cb_kh_kelp_silk", 6, "Kelp-dyed silk from Kelp Stalkers")],
             items={"cb_kh_kelp_silk": ("Kelp-Dyed Sea Silk", "Sea silk dyed the exact green of the kelp halls. "
                                        "The weavers will want to know how.", ["Kelp Stalker"])},
             accept=("Bring it as whole as you can. The weavers can read a dye better from a big piece."),
             done=("The weavers have the dye worked out already, and they're very pleased with themselves. You've "
                   "been glowed at. Marks are under the board.")),
        dict(id="cb_kh_coil_watch", title="Where Has She Been?",
             desc=("Ama'zuri's hand again: Grandmother Coil moves t'rough da halls when she wakes, and she leaves "
                   "a trail of crushed kelp behind her. I want to know where she's been dis week, so swim da Gate of "
                   "Stalks, da Long Hall and da Hollow and look for da crushed stalks. Just look, mon, don't go "
                   "lookin' for her. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[X(HALLS, "The Gate of Stalks", "Look for crushed kelp at the Gate of Stalks"),
                         X(HALLS, "The Long Hall", "Look for crushed kelp in the Long Hall"),
                         X(HALLS, "The Hollow", "Look for crushed kelp in the Hollow")],
             accept=("If you see kelp still crushin', swim da other way. Dat's her, and she's still dere."),
             done=("Da Long Hall and da Hollow, not da Gate. She's goin' round da long way dis week. Dat's good to "
                   "know, mon. Marks be under da board.")),
    ],
    [
        dict(id="cb_kh_vashra", title="Wanted: Stalk-Mistress Vashra", group=True,
             desc=("Pinned up by Rangi Tawhiri with Ama'zuri's spearhead beside his toggle: the Court's stalkers "
                   "have a huntress in the Bladder Grotto who sets traps of kelp and waits. She's caught three of "
                   "ours in them and let them go, which is worse, because they come home and can't stop shaking. "
                   "The stalkers call her the Stalk-Mistress. Signed, Rangi Tawhiri and Ama'zuri, Bellmoor."),
             objectives=[BOSS("Stalk-Mistress Vashra", HALLS, "Kill Stalk-Mistress Vashra in the Bladder Grotto")],
             accept=("She snares you before she strikes. Somebody in your party needs to be ready to cut you free."),
             done=("The traps are still there, but nobody's setting them. Ama'zuri's taking them down one by one "
                   "and enjoying it. Marks are under the board.")),
        dict(id="cb_kh_young", title="Too Many Young",
             desc=("Ama'zuri's hand: Grandmother lays her young in da halls, and da young don't stay young. Dey "
                   "hunt wit' da morays, da lurkers follow dem, and da stalkers be usin' dem to keep us out. I can't "
                   "stop it, but I can slow it down. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[K("Coilspawn", 4, HALLS, "Coilspawn in the Serpent's Coil"),
                         K("Hall Moray", 3, HALLS, "Hall Morays in the Serpent's Coil"),
                         K("Kelp Lurker", 3, HALLS, "Kelp Lurkers in the Cathedral"),
                         K("Kelp Stalker", 3, HALLS, "Kelp Stalkers in the Long Hall")],
             accept=("Da coilspawn travel in pairs. If you see one, da other's behind you."),
             done=("Fewer young in da corridors, and da little fish be comin' back. Grandmother won't know who to "
                   "blame, which is how I like it. Marks be under da board.")),
        dict(id="cb_kh_salvage_way", title="The Salvage Way Through",
             desc=("Pete's hand, a bit steadier: the salvage divers take a way through the halls from the Gate to "
                   "the Hollow, and it's been blocked this week. Morays at the Gate, lurkers along the way, coilspawn "
                   "in the side halls and stalkers at the far end. Clear the way and they'll have a week's work in a "
                   "day. Signed, Bosun Pete Halloran."),
             objectives=[K("Hall Moray", 4, HALLS, "Hall Morays at the Gate of Stalks"),
                         K("Kelp Lurker", 3, HALLS, "Kelp Lurkers in the Cathedral"),
                         K("Coilspawn", 3, HALLS, "Coilspawn in the Bladder Grotto"),
                         K("Kelp Stalker", 3, HALLS, "Kelp Stalkers in the Hollow")],
             accept=("The divers mark the way with white stones. Follow the stones, and you'll find what's in the "
                     "way."),
             done=("A week's work in a day, like I said, and nobody hurt. The salvage is on the raft if you want "
                   "a look. Marks are under the board.")),
        dict(id="cb_kh_lurker_brass", title="What the Lurkers Carry",
             desc=("Bosun Pete Halloran's notice: the lurkers came down from the wrecks, and they brought bits of "
                   "the wrecks with them. They carry brass in their shells and old coins in their claws. Grindla "
                   "wants it all counted, and so do I, for my own reasons. Signed, Bosun Pete Halloran."),
             objectives=[F("cb_kh_wreck_coin", 8, "Wreck coins from Kelp Lurkers")],
             items={"cb_kh_wreck_coin": ("Wreck Coin", "An old coin with a stamp nobody at the bell can read, carried "
                                         "down from the wrecks.", ["Kelp Lurker"])},
             accept=("If any of them have marks scratched on them, keep those separate. I want to see them."),
             done=("Eight coins, and two of them have the same scratches as the salvage. A count going down, I'd "
                   "swear it. I'll show Ama'zuri. Marks are under the board.")),
        dict(id="cb_kh_hollow_look", title="A Look Into the Hollow",
             desc=("The Keeper of the Lightwell, through a goblin: the Hollow is the darkest of the halls, and the "
                   "keeper would like to know if light still reaches it. Swim to the Cathedral, the Long Hall and "
                   "the Hollow and look up at each. The keeper says the light tells the Oaren how deep the forest's "
                   "shadow has grown. Signed for the Keeper of the Lightwell."),
             objectives=[X(HALLS, "The Cathedral", "Look up for light in the Cathedral"),
                         X(HALLS, "The Long Hall", "Look up for light in the Long Hall"),
                         X(HALLS, "The Hollow", "Look up for light in the Hollow")],
             accept=("Wait a moment at each. The light comes and goes as the canopy moves overhead."),
             done=("A little in the Cathedral, less in the Long Hall and none in the Hollow, you say. The keeper "
                   "dimmed at that, and the goblins wouldn't say why. Marks are under the board.")),
    ],
])

# =====================================================================================================================
# THE HOLDFASTS. Rares: Commander Ithrissa (the Crowned Eel Camp), Tidehunter Zhaliss (the Tide-Spire Outpost),
# Rootgrinder (the Silt Fields).
# =====================================================================================================================
ZONES["holdfasts"] = dict(name="The Holdfasts", sets=[
    [
        dict(id="cb_hf_ithrissa", title="Wanted: Commander Ithrissa", group=True,
             desc=("A notice in Pete's square hand, pressed hard into the paper: Commander Ithrissa runs the "
                   "Crowned Eel Camp, and her myrmidons drill every morning where I can hear them from the bell. "
                   "She's the one who sends the stalkers up into the halls. Cut off the head and the camp goes "
                   "quiet for a while. Signed, Bosun Pete Halloran."),
             objectives=[BOSS("Commander Ithrissa", HOLD, "Kill Commander Ithrissa in the Crowned Eel Camp")],
             accept=("She'll pin you to the floor with her trident if she can. Stay moving, and stay together."),
             done=("No drilling this morning, and no singing last night. The camp's licking its wounds. Marks are "
                   "under the board.")),
        dict(id="cb_hf_floor_round", title="A Round of the Floor",
             desc=("Ama'zuri's notice, with the spearhead: da floor needs a full round today. Silt eels on da "
                   "Root-Stair, crawlers in da Silt Fields, da Court's myrmidons at da camp and dere sirens singin' "
                   "over da shrine. I want da floor quiet enough to hear myself t'ink. Signed, Shadow-Hunter "
                   "Ama'zuri."),
             objectives=[K("Silt Eel", 4, HOLD, "Silt Eels on the Root-Stair"),
                         K("Holdfast Crawler", 3, HOLD, "Holdfast Crawlers in the Silt Fields"),
                         K("Brine Court Myrmidon", 3, HOLD, "Brine Court Myrmidons at the Crowned Eel Camp"),
                         K("Brine Court Siren", 3, HOLD, "Brine Court Sirens at the Crowned Eel Camp")],
             accept=("Go down da Root-Stair first. Everyt'ing on da floor comes up it to see who's comin' down."),
             done=("Quiet enough to t'ink, and I t'ought a lot. Mostly about lunch. Marks be under da board.")),
        dict(id="cb_hf_spire_watch", title="Watch on the Tide-Spire",
             desc=("Rangi Tawhiri's hand: the Tide-Spire's old columns are older than the naga, and the Court "
                   "has a post round them now. Tidehunters watch from the top, sirens sing from the bottom and "
                   "myrmidons walk between. The eels and crawlers stay close because the naga feed them. Signed, "
                   "Rangi Tawhiri."),
             objectives=[K("Brine Court Tidehunter", 4, HOLD, "Brine Court Tidehunters at the Tide-Spire Outpost"),
                         K("Brine Court Siren", 3, HOLD, "Brine Court Sirens at the Tide-Spire Outpost"),
                         K("Brine Court Myrmidon", 3, HOLD, "Brine Court Myrmidons at the Crowned Eel Camp"),
                         K("Silt Eel", 3, HOLD, "Silt Eels on the Root-Stair")],
             accept=("Come at the columns from the silt side. The tidehunters watch the stair, not the fields."),
             done=("The Spire's still theirs, but it's quieter. One day it'll be nobody's but its own. Marks are "
                   "under the board.")),
        dict(id="cb_hf_crawler_shell", title="Crawler Shell for the Bell",
             desc=("Fizzik's oily print: holdfast crawler shell is as hard as plate and as light as cork, and it "
                   "patches the bell's hull better than anything I can buy. The silt eels have a sort of hide that "
                   "seals the patches. Bring me both and the bell will see out the year. Signed, Bellwright Fizzik "
                   "Tallowbrass."),
             objectives=[F("cb_hf_crawler_plate", 8, "Shell plates from Holdfast Crawlers and hide from Silt Eels")],
             items={"cb_hf_crawler_plate": ("Crawler Shell Plate", "A plate of shell as hard as iron and as light "
                                            "as cork.", ["Holdfast Crawler", "Silt Eel"])},
             accept=("Get the big flat plates off the back. The curved ones off the legs are no good to me."),
             done=("Patched, sealed and tight. The bell creaked last night, but it creaked happily. Marks are "
                   "under the board.")),
        dict(id="cb_hf_brink_check", title="Look Over the Brink",
             desc=("Pete's hand: the Brink's where the floor drops away down the reef wall, and the Court's been "
                   "sending patrols along it. Swim the Root-Stair, the Silt Fields and the Brink and see if the "
                   "patrols have left anything behind. Camps, markers, anything at all that wasn't there before. "
                   "Signed, Bosun Pete Halloran."),
             objectives=[X(HOLD, "The Root-Stair", "Look along the Root-Stair"),
                         X(HOLD, "The Silt Fields", "Look over the Silt Fields"),
                         X(HOLD, "The Brink", "Look over the Brink")],
             accept=("Don't go over the edge. There's a lot of down past the Brink, and most of it's dark."),
             done=("A marker on the Brink with the crowned eel on it, you say. They're claiming the edge. I'll "
                   "tell Ama'zuri. Marks are under the board.")),
    ],
    [
        dict(id="cb_hf_zhaliss", title="Wanted: Tidehunter Zhaliss", group=True,
             desc=("Ama'zuri's spearhead and a short note: da Tide-Spire has a guardian, a tidehunter named "
                   "Zhaliss, and she's put a spear t'rough two of our divers from da top of da columns. She guards "
                   "da Spire like it belongs to da queen. It don't, and I want her gone. Signed, Shadow-Hunter "
                   "Ama'zuri."),
             objectives=[BOSS("Tidehunter Zhaliss", HOLD, "Kill Tidehunter Zhaliss at the Tide-Spire Outpost")],
             accept=("She pulls you in wit' da undertow, den pins you. Fight her close, and don't let her get "
                     "distance."),
             done=("Da columns be quiet, and nobody's t'rowin' spears from dem. Da Spire's breathin' easier. Marks "
                   "be under da board.")),
        dict(id="cb_hf_camp_break", title="Break the Camp's Drill",
             desc=("Pinned by Pete Halloran, who signs this one in a hurry: the myrmidons drill at dawn and the "
                   "sirens sing at dusk, and between them nobody in Bellmoor gets any sleep. The tidehunters come "
                   "and go from the camp all day, and the eels nest under the tents. Break the camp's routine and "
                   "we'll all sleep. Signed, Bosun Pete Halloran."),
             objectives=[K("Brine Court Myrmidon", 4, HOLD, "Brine Court Myrmidons at the Crowned Eel Camp"),
                         K("Brine Court Siren", 3, HOLD, "Brine Court Sirens at the Crowned Eel Camp"),
                         K("Brine Court Tidehunter", 3, HOLD, "Brine Court Tidehunters at the Tide-Spire Outpost"),
                         K("Silt Eel", 3, HOLD, "Silt Eels under the camp")],
             accept=("Stop up your ears if the sirens start. I'm serious, because their song pulls."),
             done=("No drill and no song, and I slept the whole night through. Marta says I look ten years "
                   "younger. Marks are under the board.")),
        dict(id="cb_hf_silt_fields", title="The Silt Fields Stir",
             desc=("Rangi's hand: the Silt Fields are full of crawlers grinding at the holdfasts, and the eels "
                   "come out of the silt behind them. The Court's myrmidons have started herding the crawlers toward "
                   "the giant holdfasts on purpose. If the holdfasts go, the whole forest goes with them. Signed, "
                   "Rangi Tawhiri."),
             objectives=[K("Holdfast Crawler", 4, HOLD, "Holdfast Crawlers in the Silt Fields"),
                         K("Silt Eel", 3, HOLD, "Silt Eels in the Silt Fields"),
                         K("Brine Court Myrmidon", 3, HOLD, "Brine Court Myrmidons herding them"),
                         K("Brine Court Tidehunter", 3, HOLD, "Brine Court Tidehunters at the Tide-Spire Outpost")],
             accept=("Kill the herders as well as the herd. Otherwise they'll just bring more crawlers."),
             done=("The holdfasts are standing, and the crawlers are scattered. My grandfather would have liked "
                   "you. Marks are under the board.")),
        dict(id="cb_hf_siren_shells", title="Siren Song-Shells",
             desc=("Ama'zuri's notice: da sirens sing into little shells, and da shells keep da song. Zabari "
                   "heard somet'ing under da queen's song in one of dem, and he wants more to listen to. Dey carry "
                   "dem on cords round deir necks, mon. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[F("cb_hf_song_shell", 6, "Song-shells from Brine Court Sirens")],
             items={"cb_hf_song_shell": ("Siren's Song-Shell", "A small spiral shell on a cord. If you hold it to "
                                         "your ear, someone is singing.", ["Brine Court Siren"])},
             accept=("Don't hold dem to your ear, mon. Carry dem, and let Zabari do da listenin'."),
             done=("Six shells, and Zabari's already listenin' to da first one. He don't look happy. Marks be under "
                   "da board.")),
        dict(id="cb_hf_root_stair", title="Walk the Root-Stair",
             desc=("Fizzik's oily print: the Root-Stair's the way down from the halls to the floor, and my divers "
                   "need it safe. Swim it from the top, then out across the Silt Fields to the Tide-Spire and clear "
                   "whatever's in the way. Eels on the stair, mostly, and they bite. Signed, Bellwright Fizzik "
                   "Tallowbrass."),
             objectives=[X(HOLD, "The Root-Stair", "Swim down the Root-Stair"),
                         X(HOLD, "The Silt Fields", "Swim across the Silt Fields"),
                         X(HOLD, "The Tide-Spire Outpost", "Swim out to the Tide-Spire Outpost")],
             accept=("The eels hide in the roots. Poke the roots with something long before you put your hand "
                     "near them."),
             done=("The stair's clear and my divers are using it. Nobody's been bitten since breakfast. Marks are "
                   "under the board.")),
    ],
    [
        dict(id="cb_hf_rootgrinder", title="Wanted: Rootgrinder", group=True,
             desc=("Rangi's carved toggle on a short, worried note: there's a crawler in the Silt Fields that's "
                   "grown big enough to grind through a holdfast in a week. The divers call it Rootgrinder, and "
                   "it's already brought down two of the smaller stalks. If it gets to one of the giants, the halls "
                   "come down on top of us. Signed, Rangi Tawhiri."),
             objectives=[BOSS("Rootgrinder", HOLD, "Kill Rootgrinder in the Silt Fields")],
             accept=("Its shell's thick, but the joints aren't. Aim for where the legs meet the body."),
             done=("Rootgrinder's done grinding, and the holdfasts are all still standing. That's a forest saved, "
                   "if you ask me. Marks are under the board.")),
        dict(id="cb_hf_court_floor", title="The Court on the Floor",
             desc=("Ama'zuri's spearhead: da Court be spreadin' across da floor, from da camp to da Spire and out "
                   "to da Brink. Myrmidons, sirens and tidehunters, all of dem. Da eels go wit' dem like dogs. Push "
                   "dem back to deir camp, mon. Signed, Shadow-Hunter Ama'zuri."),
             objectives=[K("Brine Court Myrmidon", 4, HOLD, "Brine Court Myrmidons at the Brink"),
                         K("Brine Court Siren", 3, HOLD, "Brine Court Sirens at the Crowned Eel Camp"),
                         K("Brine Court Tidehunter", 3, HOLD, "Brine Court Tidehunters at the Tide-Spire Outpost"),
                         K("Silt Eel", 3, HOLD, "Silt Eels at the Brink")],
             accept=("Start at da Brink. Dey be newest dere, and dey dig in less."),
             done=("Back in deir camp, every one. Dey'll come out again, but dey'll come out careful. Marks be "
                   "under da board.")),
        dict(id="cb_hf_holdfast_guard", title="Guard the Holdfasts",
             desc=("The Keeper of the Lightwell, through a goblin: the giant holdfasts are older than Bellmoor and "
                   "older than the Oaren's memory of it. The crawlers grind at them, the eels nest in the cracks "
                   "and the naga cut them for their camps. The keeper asks, with great courtesy, for the holdfasts "
                   "to be left alone. Signed for the Keeper of the Lightwell."),
             objectives=[K("Holdfast Crawler", 4, HOLD, "Holdfast Crawlers in the Silt Fields"),
                         K("Silt Eel", 3, HOLD, "Silt Eels on the Root-Stair"),
                         K("Brine Court Myrmidon", 3, HOLD, "Brine Court Myrmidons at the Crowned Eel Camp"),
                         K("Brine Court Tidehunter", 3, HOLD, "Brine Court Tidehunters at the Tide-Spire Outpost")],
             accept=("The keeper says to touch the holdfasts gently if you have to touch them at all."),
             done=("The holdfasts are undisturbed, and the keeper glowed a deep slow green. The goblins say that's "
                   "an old word. Marks are under the board.")),
        dict(id="cb_hf_myrmidon_scale", title="Myrmidon Scale for Totes",
             desc=("A goblin's notice with Fizzik's seal, written by Rigger Totes Sprocketsea on a trip up from "
                   "the wall: the myrmidons wear scale armour that the reefiron chains love to grip. I want it for "
                   "the Wall-Bell's chains, so they don't slip off the Lip. The tidehunters wear the same, a bit "
                   "lighter. Signed, Rigger Totes Sprocketsea, the Wall-Bell."),
             objectives=[F("cb_hf_court_scale", 8, "Court scale from Brine Court Myrmidons and Tidehunters")],
             items={"cb_hf_court_scale": ("Court Scale-Plate", "A plate of naga scale armour stamped with the "
                                          "crowned eel.", ["Brine Court Myrmidon", "Brine Court Tidehunter"])},
             accept=("Only the big plates. The little ones are for show, and they don't grip anything."),
             done=("Eight plates, and the chains are holding like they're glued. One chain goes and we swing, so "
                   "this matters. Marks are under the board.")),
        dict(id="cb_hf_camp_count", title="Count the Camp",
             desc=("Pete's hand, short and to the point: I want to know how big the Crowned Eel Camp's grown. Swim "
                   "round it, then out to the Tide-Spire and the Brink, and count the tents and the banners as you "
                   "go. Keep your head down and come back with numbers. Signed, Bosun Pete Halloran."),
             objectives=[X(HOLD, "The Crowned Eel Camp", "Count the tents at the Crowned Eel Camp"),
                         X(HOLD, "The Tide-Spire Outpost", "Count the banners at the Tide-Spire"),
                         X(HOLD, "The Brink", "Count the markers along the Brink")],
             accept=("Count from a distance. If they see you counting, they'll want to know why."),
             done=("More tents than last month, more banners than tents. They're settling in. Ama'zuri's going to "
                   "love that. Marks are under the board.")),
    ],
])
