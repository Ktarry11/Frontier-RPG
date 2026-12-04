"""
Winterspring North's quests (58-60): Frostsaber Rock, the High Glacier, the Braided Flats, the Trapline, the Slumps,
the Deeps' two doors and the Winterfall Deeps, with Everlook's jobs up north. Part of tools/winterspring_quests.py.
"""
from tools.winterspring_quests_common import (  # noqa: F401
    Q, k, boss, explore, fetch, deliver, gather, carry,
    WN, DEEPS,
    HRUK, RUSK, ILANA, GRIZZLE, PIP, WICKET, VIZZLE, QUILL, DAZZLE, SILAS, KRANK, MIZZY, BUD, KARIN,
    MATTIE, ORRIN, ESKE,
    ROCK_S, TRAPLINE, FLATS, FLATS_E, SNOUT, GLACIER_TOP, TARN, SLUMPS, EAST_DOOR)


def build(A):
    # ============================================================================== THE TRAPLINE
    A(Q("wq_the_trapline_wolves", "The Trapline Wolves", SILAS, 58, 58, "Riverwolf",
        "I ran a trapline out of Aklavik, up in the Mackenzie Delta, for forty winters. Mattie Kaye runs one up north "
        "now, on the edge of the Braided Flats, and she's having the same trouble I always had. Every Glacial River Wolf up there "
        "follows her line and eat whatever's in the sets before she gets there. A wolf that learns to rob a trapline never "
        "unlearns it, and it teaches its pups. Go north to Mattie's line and thin out the river wolves, then tell her "
        "Silas sent you.",
        [k("Glacial River Wolf", 10, WN)],
        "She's got a temper, and she'll want to see you're useful before she decides she likes you.",
        "Silas sent you? That old goat. He knows I can look after myself.\n\nStill, the sets were full this morning "
        "for the first time in a week, so I won't complain to his face. I'm Mattie, and this is my line.",
        zone=WN, turn_in_npc_id=MATTIE))
    A(Q("wq_stalkers_on_the_line", "Stalkers on the Line", MATTIE, 58, 59, "Setline",
        "Trapline's mine, from Carmacks, where I ran one for twenty-six winters. The wolves were bad, but the Frostsaber "
        "Stalkers are worse, because they're clever. They come down off Frostsaber Rock at dusk, they follow me along the "
        "line and they wait until I'm bent over a set. I've got the scars on my back to prove it. Go up toward the rock "
        "and teach the stalkers that my line isn't theirs.",
        [k("Frostsaber Stalker", 8, WN)],
        "They'll never come at you from the front. Keep a tree or a rock at your back and make them work for it.",
        "Nothing followed me home last night. I walked the whole line without looking over my shoulder.\n\nThat's "
        "worth more to me than every fur on it. Don't tell Vizzle I said that.",
        zone=WN, requires_quests=["wq_the_trapline_wolves"]))
    A(Q("wq_scarback", "Scarback", MATTIE, 59, 59, "Trapper's",
        "There's a grizzly on the Braided Flats that the other trappers call Scarback, and he's the reason I'm the only "
        "one still running a line up here. He's been shot, trapped and stabbed, and every time he walks away from it "
        "with a new scar. Last month he dragged a man into the river and held him under. I've hunted bears my whole "
        "life, and I've never wanted one dead before. Find Scarback out on the flats and finish him.",
        [boss("Scarback", WN)],
        "Stay out of the water. He's better in the river than you are, and he knows it.",
        "Scarback's really dead? I'm going to sit down for a minute.\n\nThe others will come back to the flats now. I'll "
        "miss having it to myself, a little, but I won't miss him.",
        zone=WN, requires_quests=["wq_stalkers_on_the_line"]))
    A(Q("wq_a_letter_for_mattie", "A Letter for Mattie", QUILL, 58, 58, "Mailbag",
        "This one's addressed to Mattie Kaye, care of the Carmacks post office, which I'm quite sure doesn't exist here. "
        "But there's a Mattie Kaye running a trapline up north, and Silas says she's from a place called Carmacks. I like "
        "it when the post office and the world agree with each other. The envelope's been handled so much it's gone "
        "soft. Take it north to her trapline, on the edge of the Braided Flats.",
        [deliver("wsq_letter_mattie", "Bring the letter to Mattie Kaye on her trapline")],
        "She's prickly, Silas says. Hand it over and don't ask her what's in it.",
        "It's from my son. He wrote this the week he went off to Edmonton for school.\n\nHe'd be nineteen now. I'll put this "
        "inside my coat and read it again tonight.",
        zone=WN, turn_in_npc_id=MATTIE,
        grant_items=carry("wsq_letter_mattie", "A Letter for Mattie Kaye", "A soft, much-handled envelope addressed "
                          "care of the Carmacks post office. The handwriting is young.")))

    # ============================================================================== THE DEEPS' DOORS
    A(Q("wq_the_door_and_its_guards", "The Door and Its Guards", ORRIN, 58, 59, "Doorwarden",
        "There's a door into the deep dens just there, and another on the far side of the snow. The Elders say that's "
        "where the rot started, and that whatever came up out of the ground came up there first. The Winterfall "
        "Doorguards stand at it day and night, and the Winterfall Rot-Tenders carry something in and out in clay pots. "
        "My father watched this door before me, and he never saw anything carried out of it. Break the guards and the "
        "tenders at the west door so I can see what's inside.",
        [k("Winterfall Doorguard", 8, WN), k("Winterfall Rot-Tender", 6, WN)],
        "The tenders' pots crack when they fall. Don't breathe in whatever comes out of them.",
        "The door's clear, and I've looked inside as far as I dare. It goes down, much further than any den should.\n\n"
        "The pots were full of black sap, the same sap Ghala found on the fetishes. Whatever this is, it's coming up "
        "through the roots.",
        zone=WN))
    A(Q("wq_the_other_door", "The Other Door", ORRIN, 59, 59, "Doorwatch",
        "The Elders say the deep dens have two doors, and I've only ever watched one. The other is on the east side, "
        "far across the snow, and I've never been able to leave my post long enough to look at it. If the rot is "
        "coming out of both doors, the Timbermaw need to know before they plan anything. Hruk will want to hear it, "
        "and the Elders after him. Go across to the east door of the Winterfall Deeps and tell me what's standing "
        "there.",
        [explore(EAST_DOOR, "Look at the east door of the Winterfall Deeps", WN)],
        "Don't go in. Look, and come back. I've lost enough cousins to that hole already.",
        "Guards on the east door too, and the same black sap on the snow outside it.\n\nSo it runs right under the "
        "glacier, from one door to the other. That's a long way for anything to grow. Captain Rusk in Everlook "
        "should know this as well as Hruk.",
        zone=WN, requires_quests=["wq_the_door_and_its_guards"]))
    A(Q("wq_a_letter_in_bark", "A Letter in Bark", "item:wsq_bark_letter", 58, 59, "Barkscript",
        "You took a strip of birch bark off a Winterfall Rot-Tender. It's covered in Furbolg signs, scratched in a "
        "hurry, and the last sign is the Timbermaw's own mark with a line through it. Whoever wrote it knew who they "
        "were writing about. The tenders were carrying it from one camp to the next. Envoy Hruk Snowmane in "
        "Everlook reads Furbolg signs, and he'll want to see this.",
        [deliver("wsq_bark_letter", "Bring the bark letter to Envoy Hruk Snowmane in Everlook")],
        "The sap on the bark's still wet, so wrap it in something before you carry it into town.",
        "This is Grumbar's hand. I'd know it anywhere, because he taught me my signs.\n\nIt's an order to the "
        "tenders: carry the sap to every camp, and when the Timbermaw come, let them drink it too. My old teacher "
        "means to give the rot to all of us.",
        zone=WN, turn_in_npc_id=HRUK))

    # ============================================================================== THE WINTERFALL DEEPS (Everlook)
    A(Q("wq_grumbar_the_rot_speaker", "Grumbar the Rot-Speaker", HRUK, 59, 59, "Rot-Speaker's",
        "Grumbar the Rot-Speaker was the wisest of the Winterfall shamans, and he taught half the furbolgs in "
        "Winterspring their signs, including me. When the rot came up through the roots under the deep dens, he "
        "didn't run from it. He went down to meet it, he drank it, and then he fed it to his tribe one cup at a "
        "time. My Elders want him brought home to answer for it, but there's nothing left of him to bring. Go into "
        "the Winterfall Deeps and end Grumbar.",
        [boss("Grumbar the Rot-Speaker", DEEPS)],
        "He'll talk while you fight him, and he talks beautifully. Don't stop to listen.",
        "Grumbar's gone, then. I thought I'd feel something, and I don't, yet.\n\nThe rot doesn't stop with him. He was "
        "the first to drink it, but he wasn't the last, and there are two more down there who drank deeper.",
        zone=DEEPS, requires_quests=["wq_the_hollow_first"]))
    A(Q("wq_rimecaller_vosh", "Rimecaller Vosh", HRUK, 59, 60, "Rimecaller's",
        "Rimecaller Vosh was Grumbar's apprentice, and he's taken the rot further than his master ever did. The "
        "Winterfall who escaped the Deeps say he's using it to call the glacier down on the tunnels, sealing in "
        "anything that tries to leave. Some of those things are my cousins who still remember their own names. "
        "Envoys don't usually ask for this, and I'm asking anyway. Go back down into the Winterfall Deeps and put "
        "Vosh in the ground.",
        [boss("Rimecaller Vosh", DEEPS)],
        "When the ice starts to crawl up the walls, get away from them. He'll bury you in his glacier if you let him.",
        "Vosh is dead, and the Winterfall who were walled in are walking out. Three of them came to the west door "
        "this morning and asked for Orrin by name.\n\nThey knew his name, and that's the first time in two years.",
        zone=DEEPS, nxt="wq_high_chieftain_snowmaw", requires_quests=["wq_grumbar_the_rot_speaker"]))
    A(Q("wq_high_chieftain_snowmaw", "High Chieftain Snowmaw", HRUK, 60, 60, "Snowmaw",
        "High Chieftain Snowmaw leads every Winterfall camp, and it was his word that let Grumbar's rot into all of "
        "them. He's in the deepest cavern of the Deeps, sitting on the ice where the rot came up, and the tribe still "
        "does what he says. While he lives, my cousins who walked out this morning will walk back in the moment he "
        "calls. I've talked with the Elders long into the night about this, and there's only one answer. Go down to "
        "the bottom of the Winterfall Deeps and end High Chieftain Snowmaw.",
        [boss("High Chieftain Snowmaw", DEEPS)],
        "He's the biggest furbolg you'll ever see, and he's the angriest. Bring everyone you trust.",
        "Snowmaw is dead, and the Winterfall have no chieftain to call them back.\n\nThe ones who still know their "
        "names are coming home to the Timbermaw, one at a time. The Elders asked me to tell you that Timbermaw Hold "
        "won't forget who opened the way.",
        zone=DEEPS))
    A(Q("wq_den_warden_ursok", "Den-Warden Ursok", RUSK, 58, 59, "Denwarden",
        "Orrin Mossmane says the Winterfall Deeps run right under the glacier, from one door to the other. That makes "
        "them the shortest way across the north, and that makes them my business. A furbolg called Den-Warden Ursok "
        "holds the passages inside, and he's turned back every patrol I've sent to look at them. My best sergeant came "
        "back from the last one on a stretcher. Go into the Winterfall Deeps and get Ursok out of the way.",
        [boss("Den-Warden Ursok", DEEPS)],
        "He's slow and he hits like a falling tree. Keep moving, and keep him turning.",
        "Ursok's down, and my patrol came through the Deeps from the west door to the east in half a morning.\n\n"
        "That's a road under the glacier, and the Mayor's going to want to charge a toll on it. I'll let him tell "
        "the furbolgs.",
        zone=DEEPS))
    A(Q("wq_the_thaw_mother", "The Thaw-Mother", SILAS, 59, 59, "Thawborn",
        "There's a bear down in the Winterfall Deeps that the furbolgs call the Thaw-Mother. She came out of the "
        "ground when the permafrost let go, the same way the mammoths did, and she's been asleep under there for "
        "longer than anyone's been counting. At home we'd find old bones in the river cutbanks every spring, but "
        "never anything that got up and walked. She's eating the Winterfall who come down to the deep dens, and the "
        "rot's in her too. Go into the Deeps and put the Thaw-Mother back to sleep for good.",
        [boss("The Thaw-Mother", DEEPS)],
        "She'll be slow to wake and quick to anger. Hit her hard while she's still waking up.",
        "Back to sleep, then, and that's best for her.\n\nThe ground up here's been holding things for a very long time, and "
        "it's letting go of them one at a time. I'd like to know what else it's got down there, and I'd also like "
        "not to find out.",
        zone=DEEPS))

    # ============================================================================== THE SLUMPS AND THE FLATS
    A(Q("wq_the_wrong_colour", "The Wrong Colour", SILAS, 58, 59, "Thawground",
        "The morning the delta was gone, the snow was the wrong colour. It's the right colour here, but the ground "
        "isn't right. Up in the north-east, under the glacier, there's a place they call the Slumps, where the frozen "
        "ground has thawed and slid away. Back home we called those thaw slumps, and they ate whole hillsides above "
        "Aklavik in my last ten years there. Go and look at the Slumps for me, and tell me whether it's the same.",
        [explore(SLUMPS, "Look at the Slumps in the north-east", WN)],
        "Stand back from the edge. Thawing ground gives way all at once, and you won't hear it go.",
        "The same, then, only faster. Mud and ice and the old bones coming out of it.\n\nAt home it was the warming "
        "that did it. Here, I don't know what's doing it, and I don't think the goblins do either.",
        zone=WN))
    A(Q("wq_the_huntresses", "The Huntresses", SILAS, 59, 59, "Huntress-Hide",
        "The Frostsaber Huntresses are the females of the frostsaber packs on Frostsaber Rock, and they've started "
        "hunting the Braided Flats in pairs. A pair of them took a mammoth calf in front of me last week, and then they "
        "came for me. I'm too old to run from a cat, and I'm too stubborn to stay home. The night-elves at Starfall "
        "used to ride the frostsabers, and I'm told they'd be upset. Go up to Frostsaber Rock and thin the huntresses "
        "before they learn to hunt people.",
        [k("Frostsaber Huntress", 6, WN)],
        "They hunt in pairs. When you see one, look for the other before you've done anything.",
        "That'll hold them for a while. The packs will choose new hunters, but it'll take them a season.\n\nI walked "
        "out on the flats this morning and nothing followed me. It's a good feeling at my age.",
        zone=WN))
    A(Q("wq_mammoth_ivory", "Mammoth Ivory", GRIZZLE, 58, 59, "Ivory",
        "A whole herd of woolly mammoths walked out of the frozen ground up north when the permafrost thawed. Bud "
        "Halvorsen tells me the miners in his town used to dig mammoth tusks out of the creeks and sell them for a "
        "fortune. A fortune is exactly what this town needs. The Steamwheedle board wants a shipment by spring, and I "
        "promised them one before I'd seen a single mammoth. Go up to the Slumps and bring me tusks from the Thawed "
        "Woolly Mammoths.",
        [fetch("wsq_mammoth_tusk", 5, "Thawed Mammoth Tusks from Thawed Woolly Mammoths in Winterspring North")],
        "Bring the long ones. The board pays by the pound, and they've got scales in every office.",
        "Look at the length of that. The board's going to think I'm a genius.\n\nRosalie Kassi has been in my office "
        "twice this week telling me I'm a monster. I've told her I'm a businessman, which is the same thing with "
        "better shoes.",
        zone=WN))
    A(Q("wq_mammoth_wool", "Mammoth Wool", KARIN, 59, 59, "Musher's",
        "I ran a dog team out of Fairbanks, and I ran the Yukon Quest four times. My dogs still pull, but their feet "
        "aren't made for this snow, which is sharper than anything back home. Dog booties wear through in a day out "
        "here, and I've run out of cloth to make new ones. Mammoth wool is the warmest, toughest stuff I've ever "
        "touched. Bring me wool from the Thawed Woolly Mammoths up north and I'll keep my team's feet whole.",
        [fetch("wsq_mammoth_wool", 6, "Hanks of Mammoth Wool from Thawed Woolly Mammoths")],
        "Take the long outer coat, not the fluff underneath. The fluff's for the mammoth, and the coat's for my dogs.",
        "That'll make booties for the whole team, with enough left over for a pair of mittens for me.\n\nMy lead dog "
        "is called Juneau, and she's already sniffing it. I think that's approval.",
        zone=WN))
    A(Q("wq_colour_in_the_creek", "Colour in the Creek", BUD, 58, 58, "Sourdough",
        "Fifty-one winters in Dawson City makes me a sourdough where I come from. I've panned every creek out there, "
        "and there's gold in two of them, but the best colour I've seen is in the braided river up north. Rivers like "
        "that move their gravel every spring, and the gold settles in the slow water behind the bars. My knees won't "
        "carry me through the channels any more. Go and look at the middle of the Braided Flats and tell me where "
        "the gravel's sitting.",
        [explore(FLATS, "Look at the gravel bars in the middle of the Braided Flats", WN)],
        "Look on the inside of the bends, where the water slows down. That's where the heavy stuff drops.",
        "Inside of the bends, sitting high and dry. That's a bench, and benches are where the old-timers got rich "
        "on Bonanza Creek.\n\nNobody's going to get rich today, but I know where I'm staking my claim.",
        zone=WN))
    A(Q("wq_claim_jumpers", "Claim Jumpers", BUD, 59, 59, "Claimstaker's",
        "I staked a claim on the Braided Flats, fair and square, and every Flats Grizzly on the river has jumped it. They don't "
        "want the gold. They want the salmon in the channels, and they don't care that I was there first. Back in the "
        "Klondike you'd settle a claim jumper with a lawyer, and up here I'll settle it with you. My grandfather "
        "came over the Chilkoot Pass with a ton of goods on his back, and I'm not giving up a claim to a bear. Go and "
        "clear the grizzlies off the flats.",
        [k("Flats Grizzly", 8, WN)],
        "They'll stand up when they see you. That means they're curious, not angry, but it ends the same way.",
        "My claim's clear and I've got a pan in the water already. There's colour in the first pan, too.\n\nI'll name "
        "the creek after you, if you like. That's how it worked in the Klondike.",
        zone=WN, requires_quests=["wq_colour_in_the_creek"]))
    A(Q("wq_the_north_course", "The North Course", DAZZLE, 58, 58, "Speedrunner's",
        "The Everlook Thousand went so well that I'm planning a bigger one. It's going to run up north, across the "
        "frozen tarn under the High Glacier and down onto the Braided Flats. Nobody's ever raced a sled up there, which "
        "is exactly why I want to. I need somebody to walk the course before the racers do, because I've already had "
        "enough sleds go through the ice for one lifetime. Go and check the tarn below the glacier and the middle of "
        "the flats.",
        [explore(TARN, "Check the ice on the tarn below the High Glacier", WN),
         explore(FLATS, "Check the snow in the middle of the Braided Flats", WN)],
        "Bring a long pole and poke the ice in front of you. If the pole goes through, a sled would've gone through too.",
        "The tarn's frozen solid, and the flats are fast. This is going to be the greatest race Winterspring's ever "
        "seen.\n\nI'm calling it the Everlook Ten Thousand. It's still not ten thousand of anything.",
        zone=WN, requires_quests=["wq_elk_on_the_course"]))

    # ============================================================================== THE HIGH GLACIER
    A(Q("wq_the_glacier_that_grows", "The Glacier That Grows", ESKE, 58, 58, "Glaciologist's",
        "I studied glaciers in Fairbanks for thirty years, and I've never seen one move like this. It's advancing, not "
        "retreating, and it's moving south faster than a glacier has any right to. Something's feeding it from "
        "underneath, from the south, and it's pouring cold into the ice faster than the sun can take it out. I need "
        "readings from the snout, the top of the ice and the tarn below it. Take them, then carry them to Magister "
        "Coldspark in Everlook, because I think this is her problem.",
        [explore(SNOUT, "Take a reading at the snout of the High Glacier", WN),
         explore(GLACIER_TOP, "Take a reading on top of the High Glacier", WN),
         explore(TARN, "Take a reading at the tarn below the glacier", WN)],
        "Put your hand flat on the ice and count to thirty. If it's humming, write that down too.",
        "Humming at all three, and colder at the snout than on top? That's the same cold I've been measuring at "
        "Mazthoril, on the far side of town.\n\nIt isn't weather. Something under those mountains is keeping itself "
        "very cold on purpose, and the cold is spreading. I've been afraid of this, and now I've got numbers.",
        zone=WN, turn_in_npc_id=ILANA))
    A(Q("wq_the_glacier_spits", "What the Glacier Spits Out", KRANK, 58, 59, "Glacier-Pressed",
        "The High Glacier's moving, and glaciers that move grind up whatever's underneath them and spit it out the "
        "front. The Glacier Revenants walking out of the ice up north are full of old things: buckles, blades, carved "
        "stones, even a crown once. I've got a buyer in Gadgetzan who'll take anything old and frozen without asking "
        "where it came from. Every one of those revenants is a walking treasure chest. Break them open up on the "
        "High Glacier and bring me what's inside.",
        [fetch("wsq_glacier_relic", 6, "Glacier-Pressed Relics from Glacier Revenants on the High Glacier")],
        "Hit the ice, not the relic. A cracked relic's worth half, and I'll know if you broke it.",
        "Look at this one. Carving on it nobody's seen in a thousand years.\n\nMy buyer's going to pay me enough to "
        "retire, and then I'm going to keep working anyway, because I like it.",
        zone=WN))
    A(Q("wq_icecap", "Icecap", MIZZY, 58, 58, "Icecap",
        "Icecap only grows up where the snow never melts, and it's the reason every alchemist in Kalimdor wants to come "
        "to Winterspring. I've been brewing frost resistance potions for the guards and they're running through them "
        "faster than I can make them. The guards keep falling in the river and I keep running out of icecap. The good "
        "patches are up north and out east. Gather icecap for me before the guards freeze solid.",
        [gather("herb_icecap", 8, "Icecap gathered in Winterspring")],
        "It's the white flower with the blue middle. Don't pick the blue one with the white middle, which is poison.",
        "Lovely and cold. These'll keep the guards on their feet for a month.\n\nI tried one raw on the way back from "
        "the market. My tongue's still numb, so they're good ones.",
        zone=WN))
    A(Q("wq_river_wolf_pelts", "River Wolf Pelts", VIZZLE, 58, 58, "Rivercoat",
        "The Glacial River Wolves up north have pelts made for swimming ice water, dense and oily and warm as an oven. "
        "The fishermen in Booty Bay want coats of them, and they're willing to pay for the privilege. Mattie Kaye says "
        "she's been having trouble with them on her line, so you'll be doing her a favour. I'm doing everyone a favour, "
        "really. Bring me pelts from the river wolves up north.",
        [fetch("wsq_river_wolf_pelt", 6, "River Wolf Pelts from Glacial River Wolves in Winterspring North")],
        "Don't let them get wet, or wetter, anyway. They're wolves that swim, so it's not easy.",
        "Feel how slick that is. Water runs right off it.\n\nThe Booty Bay fishermen are going to look very fine this "
        "season, and very warm.",
        zone=WN))
    A(Q("wq_frostsaber_pelts", "Frostsaber Pelts", VIZZLE, 59, 59, "Silverstripe",
        "The night-elves at Starfall get upset when anybody mentions frostsaber pelts, so I'm not mentioning it to them. "
        "I'm mentioning it to you. A frostsaber pelt is silver on white, the finest fur in the world, and there's a lord "
        "in Silvermoon who wants a cloak of it for his wedding. He's paying in gold, and he's paying in advance. Bring "
        "me pelts from the Frostsaber Stalkers on the slopes of Frostsaber Rock.",
        [fetch("wsq_frostsaber_pelt", 6, "Frostsaber Pelts from Frostsaber Stalkers in Winterspring North")],
        "Keep these out of sight when you walk past Starfall. I'd like to keep doing business in this town.",
        "Silver on white, and not a mark on them. The lord in Silvermoon is going to cry.\n\nIf anybody at Starfall "
        "asks, these came from the south. Everything does, if you ask a goblin.",
        zone=WN))
    A(Q("wq_the_north_survey", "The North Survey", WICKET, 58, 58, "Mapmaker's",
        "North is the part of Winterspring I've never managed to map properly. The glacier keeps moving, the river keeps "
        "braiding, and every time I send someone up there they come back with a different shape. My father mapped the "
        "north once, sixty years ago, and his map is more wrong than mine. I've stopped trusting anything I drew up there before the worlds came together. Go and survey the ground below Frostsaber "
        "Rock, Mattie Kaye's trapline and the eastern end of the Braided Flats.",
        [explore(ROCK_S, "Survey the ground below Frostsaber Rock", WN),
         explore(TRAPLINE, "Survey Mattie Kaye's trapline", WN),
         explore(FLATS_E, "Survey the eastern end of the Braided Flats", WN)],
        "If the river's moved since my last map, mark where. I'm keeping a list of what's moved, and it's getting long.",
        "The river's moved again, a whole channel east since the spring.\n\nI'll draw it the way it looks today. By the "
        "time the sheet's printed, it'll be wrong, but that's mapmaking up here.",
        zone=WN, requires_quests=["wq_the_east_survey"]))
    A(Q("wq_the_thawed_matriarch", "The Thawed Matriarch", PIP, 59, 59, "Bounty-Book",
        "The mammoths that came out of the ground up north are led by a cow the trappers call the Thawed Matriarch. "
        "She's twice the size of the others, and she charges anything that comes within sight of the herd. She's "
        "flattened two of the Mayor's ivory hunters and a sled. The Mayor put the bounty up himself, which is how I "
        "know he's angry. Find the Thawed Matriarch in the Slumps and close her line.",
        [boss("The Thawed Matriarch", WN)],
        "Don't stand in front of her. She's slow to turn, but she's very fast in a straight line.",
        "The Thawed Matriarch, closed. The Mayor's going to throw a party, and I'm going to be asked to pay for "
        "it.\n\nYour bounty first, though. The book always pays the hunter first.",
        zone=WN))
    A(Q("wq_pale_queen_ishaara", "Pale Queen Ishaara", PIP, 60, 60, "Pale Queen's",
        "The biggest frostsaber on Frostsaber Rock is a white queen the trappers call Pale Queen Ishaara. She's killed "
        "more hunters than every other cat on the rock put together, and the night-elves at Starfall won't say a word "
        "against her. The trappers put up this bounty together, every one of them, and it's the first time they've "
        "agreed on anything. That's how frightened they are, and I've never seen them frightened before. Find Pale Queen Ishaara on Frostsaber Rock and close "
        "her line.",
        [boss("Pale Queen Ishaara", WN)],
        "She'll freeze you where you stand if she gets the chance. Keep moving and keep her in front of you.",
        "Pale Queen Ishaara, closed. The trappers asked me to say they're grateful, and then they argued about "
        "who'd say it.\n\nThe night-elves won't be grateful, so I wouldn't mention it at Starfall.",
        zone=WN, requires_quests=["wq_the_thawed_matriarch"]))
