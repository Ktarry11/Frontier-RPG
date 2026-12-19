"""
World chains, the epic set (Kyle, 9 Dec 2026): "Can we aim for about 20-30 unique long story chains?", "dont restrict on
one side of the world bro...be creative...EK, kalimdor, Caelora", "this is a MASSIVE RPG....dont restrict it bro", and
"make the quest chains egaging, fun, weird, heartwarming....sad....scary. I want a wide range."

Each one runs a dozen steps or more and crosses continents. They use quest-only creatures where the story wants a
monster nobody else ever meets (CHAINS[cid]["creatures"], walked by world/creature_manager.quest_hunt), so a level 57
thing can stalk a level 40 zone while you hunt it and never before or after. Added to CHAINS by world_chains_content.py.
"""


def add_epic(CHAINS, T):
    # =================================================================================================================
    # LOCAL SEVEN (55-58), heartwarming and sad: the Plaguelands, the Pale Watch, Steamwheedle Port, Aurelion, the
    # Ascendant Bastions, Kargath and the Badlands, and home to the Bulwark. Rory Callahan laid steel in Boston with
    # Ironworkers Local 7, and his raising gang came through the Integration with him and scattered. Declan stayed in the
    # red, and chalks the gang's raising mark on Scarlet orders; he runs for the Thondroril on the new moon and nobody
    # knows if he made it. Big Tony is building the goblins a quay at Steamwheedle Port and loving it. Marcus woke in the
    # sky and welds the Ascendancy's hulls in the Yard Pens, weak on purpose, and won't leave Graciela's crew. Sully went to
    # the Badlands for the money and the keepers catalogued him into stone. The chain ends with a topping-out: every
    # name in chalk on a beam over the Order's door, and a little tree tied to the top.
    # =================================================================================================================
    CHAINS["local_seven"] = dict(
        title=("{name} of Local Seven", "Earned topping out a beam at the Bulwark for a raising gang from Boston."),
        people=[
            ("wc_tony_medeiros", "Tony Medeiros", "Steamwheedle Port", "The Quay", None, "human", "male", 7,
             "Fall River, Massachusetts, and before you ask, yes, the goblins pay better than the union did. They "
             "also try to pay me in fireworks, so it evens out."),
            ("wc_marcus_greer", "Marcus Greer", "The Ascendant Bastions", 262, 196, "human", "male", 3,
             "I'm from Dorchester, and I spent twenty-two years connecting steel, and now I weld warships for people who think I'm a "
             "clever monkey. Every seam I put in has a story, and most of them end badly for the ship."),
        ],
        creatures={
            "The Cataloguer": dict(template="elemental_caster", level=(57, 57), kit="catalogue_keeper",
                                   sprite="titan_stone_keeper", zones=["Badlands North"], subs=["The First Statues"],
                                   chance=0.4, boss=True, mult=1.8),
        },
        items={
            "wc_l7_orders": (
                "Chalked Patrol Orders",
                "Scarlet patrol orders for the Andorhal road, folded small. On the back somebody has chalked a circle "
                "with a seven inside it and two lines crossed under it, pressed hard, like a signature."),
            "wc_l7_letter": (
                "Rory's Letter to Tony",
                "Two pages in a big, slanting hand that presses through the paper, addressed to Anthony Medeiros, "
                "Local 7, care of anywhere with steel in it."),
            "wc_l7_packet": (
                "Tony's Packet",
                "A canvas bundle tied with rigging cord: a faded red ballcap with a B on the front, a tin of goblin "
                "coffee and a letter that starts with the word Brother."),
            "wc_l7_pass": (
                "Embassy Letter",
                "A letter on heavy Aetherian paper under the Ground Embassy's seal, asking the bearer be allowed to "
                "speak with a ward of the Yard Pens named Marcus Greer."),
            "wc_l7_tag": (
                "Marcus's Weld Tag",
                "A steel tag the size of a coin with a weld bead run round its edge as neat as stitching, and a seven "
                "scratched in the middle with a rod tip."),
            "wc_l7_hardhat": (
                "Sully's Hard Hat",
                "A battered yellow hard hat with a LOCAL 7 sticker on the back and a shamrock drawn on the front in "
                "marker, mostly worn away. It's full of red Badlands dust."),
        },
        fights={
            "wc_l7_ford": dict(
                zone="Western Plaguelands North", sub="The Thondroril", level=57, scales=False,
                waves=[["Scarlet War Hound", "Scarlet Sentry", "Scarlet War Hound"],
                       ["Hearthglen Inquisitor", "Scarlet Crossbowman", "Scarlet Sentry"],
                       ["Hearthglen Inquisitor", "Hearthglen Inquisitor", "Scarlet War Hound"]],
                intro=("The ford is black water and moonless sky, exactly as the chalk said. You're early, and so, it "
                       "turns out, are they: hounds on the far bank with their noses down, and lanterns hooded in the "
                       "reeds. Somebody told the Crusade about the new moon."),
                between=["The hounds go down in the shallows and the lanterns open all at once. Inquisitors, and "
                         "crossbows behind them, waiting for a big man who isn't you.",
                         "The last of them come splashing out of the reeds, and one of them is shouting a name over "
                         "and over, and the name is Murphy."],
                won=("The ford is quiet. On the far bank, hung on a willow branch like a coat on a peg, is an "
                     "ironworker's tool belt: a spud wrench, a bull pin, a stub of blue chalk. Big bootprints go down "
                     "into the river and don't come out on this side. They don't come out anywhere you can see."),
                where="the Thondroril ford"),
            "wc_l7_pier": dict(
                zone="Steamwheedle Port", sub="The Lighthouse Pier", level=56, scales=False,
                waves=[["Southsea Swabbie", "Southsea Powdermonkey", "Southsea Swabbie"],
                       ["Southsea Rigger", "Southsea Netcaster", "Southsea Swabbie"],
                       ["Southsea Cannoneer", "Southsea Rigger", "Southsea Brigand"]],
                intro=("The Southsea come in under the lighthouse pier at slack tide, in two rowboats, to steal Tony's "
                       "rivets. They have clearly done this before. One of them is carrying a sack with RIVETS painted "
                       "on it, which is either very honest or very stupid."),
                between=["The swabbies go in the water and the riggers come up the pilings like cats, with nets.",
                         "A cannoneer drags a swivel gun to the end of the pier and starts loading it with Tony's "
                         "own rivets."],
                won=("The pier's clear, the rowboats are drifting off empty and the rivet sack is back on the quay. "
                     "Up on the scaffold Tony Medeiros is applauding, slowly, with both hands over his head."),
                where="the lighthouse pier at Steamwheedle Port"),
            "wc_l7_slipway": dict(
                zone="The Ascendant Bastions", sub="The Slipways", level=58, scales=False,
                waves=[["Yard Overseer", "Slipway Repair-Drone", "Slipway Repair-Drone"],
                       ["Keel Construct", "Yard Overseer"],
                       ["Yard Overseer", "Keel Construct", "Slipway Repair-Drone"]],
                intro=("Marcus's hull is on the third slipway, under the lamps, and the repair-drones are already "
                       "crawling over it looking for his work. An overseer walks behind them with a slate, ticking "
                       "seams off. Every tick is a weak seam made good, and every good seam is a ship that flies."),
                between=["The drones fall off the hull in pieces and the overseer starts shouting for the keel "
                         "constructs.",
                         "More drones come up the slipway, and a second overseer with a fresh slate."],
                won=("The slipway's quiet and the slates are in the water. On the third hull, along the keel, every "
                     "one of Marcus's seams is still there, neat as stitching, and every one of them is wrong."),
                where="the third slipway"),
        },
        quests=[
            dict(id="wc_l7_orders", title="A Seven in Chalk", giver="item:wc_l7_orders",
                 turn_in="wpl_pf_flamekeeper", zone="Western Plaguelands South", level=55,
                 requires=["pln_high_inquisitor_faulk", "pls_the_magistrate"],
                 starter=dict(item="wc_l7_orders", drops={"Scarlet Outrider": 0.07, "Scarlet Field Chaplain": 0.05}),
                 desc=("Scarlet patrol orders for the Andorhal road, which is useful enough on its own. The back is "
                       "more interesting. Somebody has chalked a circle with a seven inside it and two crossed lines "
                       "underneath, pressed hard, the way you'd sign something you meant. It isn't Scarlet, and it "
                       "isn't any Scourge mark you know. Flamekeeper Rory Callahan wore the red for a year before he "
                       "walked out, and if anyone in the Bulwark can read it, he can."),
                 objectives=[{"type": "deliver", "target": "wc_l7_orders", "count": 1,
                              "label": "Show the chalked orders to Flamekeeper Rory Callahan at the Bulwark"}],
                 accept=("The chalk's blue, and it's the good kind, the kind that doesn't wash off in rain. Rory "
                         "Callahan keeps the Order's quarter in the Bulwark."),
                 done=("Where'd you get this? No, I know where, it's Scarlet. That's a raising mark, that's Local 7, "
                       "that's the mark my gang chalked on every beam we ever set in Boston. There's only one man in the "
                       "red who knows it, and his name is Declan Murphy. Pieter Vos at the Pale Watch was in their cells "
                       "for a month, and he talks about a big man who brought the water at night.")),
            dict(id="wc_l7_cells", title="The Man With the Water", giver="wpln_pf_escapee",
                 turn_in="wpln_pf_escapee", zone="The Pale Watch", level=55,
                 desc=("Rory Callahan's raising gang came through the Integration together, six ironworkers from "
                       "Boston, and when Rory walked out of the Crusade, Declan Murphy stayed in. Rory hasn't seen him "
                       "since. Pieter Vos drove a tram in Rotterdam until Faulk's inquisitors kept him in Hearthglen's "
                       "cells for a month, and he talks about a big man who brought the prisoners water at night. Rory "
                       "wants to know if it was Declan. Ask Pieter about the cells."),
                 objectives=[{"type": "dialogue", "topics": ["the_cells", "the_big_man", "the_mark"],
                              "label": "Ask Pieter Vos about the man who brought the water"}],
                 topics={
                     "the_cells": T(
                         "What were the cells like?",
                         "Cold, and quiet in the wrong way, because nobody in them wanted to be the one who was heard. "
                         "They asked me every day which Scourge lord I served, and every day I told them I drove the "
                         "number seven tram from Centraal to Erasmus. They wrote it down as a code. I think somewhere in "
                         "Hearthglen there's a very serious file about the number seven tram."),
                     "the_big_man": T(
                         "Tell me about the man with the water.",
                         "He came at the change of the guard, when the inquisitors were at prayers, with a bucket and a "
                         "ladle and the biggest hands I've ever seen on a person. He talked like an American in a film, "
                         "all the words joined up. He never said his name. He said, drink, pal, the Crusade don't pay me "
                         "enough to watch you die thirsty."),
                     "the_mark": T(
                         "Did he leave any mark?",
                         "On my cell door, in blue chalk, low down where the guards wouldn't look: a circle with a seven "
                         "in it and two lines crossed underneath. I asked him what it meant and he laughed. He said it "
                         "meant the job was done and the beam was set, and I should hold on because somebody would come. "
                         "Nobody came, but I got out anyway, so maybe he was right."),
                 },
                 accept=("Sit, please, I don't talk about Hearthglen standing up. I'll tell you about the man with the "
                         "water, because he's the one good thing I brought out of there."),
                 done=("If he's still leaving that mark, he's still in there and he's still trying. The Crusade puts "
                       "its marks on the mileposts too, and he'd know which ones they don't check. Somebody should go "
                       "and read the road.")),
            dict(id="wc_l7_marks", title="Reading the Road", giver="wpln_pf_escapee", turn_in="wpl_pf_flamekeeper",
                 zone="The Pale Watch", level=56,
                 desc=("If Declan Murphy is still chalking his gang's raising mark in Hearthglen, he'll have put it "
                       "where the Crusade won't look: on the mileposts in the fields under the walls, and on the timber "
                       "at Northridge where he'd have been sent to work. Pieter Vos thinks the marks will say more than "
                       "one thing, if you can find enough of them. The sentries on the road will want to know what "
                       "you're reading. Read the road anyway. Then take what you find to Rory Callahan."),
                 objectives=[{"type": "kill", "target": "Scarlet Sentry", "count": 8,
                              "zone": "Western Plaguelands North", "label": "Kill Scarlet Sentries on the road"},
                             {"type": "explore", "target": "Western Plaguelands North", "sub": "Hearthglen Fields",
                              "radius": 8, "count": 1, "label": "Read the chalk on the mileposts in Hearthglen Fields"},
                             {"type": "explore", "target": "Western Plaguelands North",
                              "sub": "Northridge Lumber Camp", "radius": 8, "count": 1,
                              "label": "Read the chalk on the timber at Northridge"}],
                 accept=("Low down, on the side away from the road, in blue. If it's there, it's him. If it isn't, "
                         "then I'm sorry, and at least you'll have killed some sentries."),
                 done=("A circle and a seven on the third milepost, a moon with no light in it on the Northridge "
                       "stack, and two wavy lines on the last beam. That's ironworker signs, that's what we chalked "
                       "for the crane when the radio was down. He's saying new moon, and the river, and he's saying "
                       "he's coming out.")),
            dict(id="wc_l7_crew", title="The Raising Gang", giver="wpl_pf_innkeeper", turn_in="wpl_pf_flamekeeper",
                 zone="The Bulwark", level=56,
                 desc=("Rory Callahan hasn't eaten since you brought him the chalk, and Priya Raman, who runs the "
                       "Order's kitchen and doesn't put up with that sort of thing, has decided he's going to eat and "
                       "talk at the same time. She's put a plate in front of him and sent you to sit across from him. "
                       "There were six men in Local 7's raising gang when the world changed. Rory knows where some of "
                       "them went. Ask him about the gang while he eats."),
                 objectives=[{"type": "dialogue", "topics": ["tony", "marcus", "sully"],
                              "label": "Ask Rory Callahan about his raising gang"}],
                 topics={
                     "tony": T(
                         "Tell me about Tony.",
                         "Big Tony Medeiros, from Fall River, Portuguese on both sides and loud on all of them. He could "
                         "walk a four-inch beam at forty storeys carrying a coffee in each hand and never spill. Last I "
                         "heard he'd talked his way onto a goblin ship going south, to Tanaris, where somebody was "
                         "building a port. If there's steel going up anywhere in that desert, Tony's on top of it."),
                     "marcus": T(
                         "Tell me about Marcus.",
                         "Marcus Greer, Dorchester, the best welder I ever had and the only man in the gang who read "
                         "books on his lunch. He didn't come down with us. He was up on the crane when the world "
                         "changed, and the crane went somewhere else, and so did he. An Earthborn from the sky stopped "
                         "here a month ago and said there was a Boston welder up there in the Ascendancy's pens. I've "
                         "been trying not to think about it."),
                     "sully": T(
                         "Tell me about Sully.",
                         "Kevin Sullivan, Southie, the youngest, the one who drew shamrocks on everything including the "
                         "foreman. He went to the Badlands the first winter, because the orcs were paying gold for men who "
                         "could build towers, and he wrote me once from Kargath. Then he stopped writing. Sully always "
                         "wrote, even when there was nothing to say, so I've known for a while."),
                 },
                 accept=("Eat, he says, and he won't, so you sit there and make him. I've fed this whole quarter for a "
                         "year and he's the worst of them."),
                 done=("Declan's coming out on the new moon, if I've read the chalk right, by the Thondroril ford. "
                       "Somebody has to clear that river before he gets to it. I can't go, the Order won't let its "
                       "Flamekeeper wander off to the Hearthglen side for a friend. Liam at the Pale Watch knows that "
                       "river better than anybody.")),
            dict(id="wc_l7_river", title="Clearing the Ford", giver="wpln_pf_roostkeeper",
                 turn_in="wpln_pf_roostkeeper", zone="The Pale Watch", level=56,
                 desc=("Declan Murphy's chalk says he's coming out on the new moon by the Thondroril, and the only place "
                       "on that river a man can wade is the ford below the hill. Roostkeeper Liam Doherty flies his hawks "
                       "over the Thondroril every morning, and he says the banks are thick with snapjaws and the reeds "
                       "are full of the drowned dead. A big man wading in the dark won't get far through that. Clear the "
                       "banks first. Then walk the ford, so you'll know it in the dark."),
                 objectives=[{"type": "kill", "target": "Thondroril Snapjaw", "alt_targets": ["Riverbank Ghoul"],
                              "count": 10, "zone": "Western Plaguelands North",
                              "label": "Clear the snapjaws and ghouls off the Thondroril's banks"},
                             {"type": "explore", "target": "Western Plaguelands North", "sub": "The Thondroril",
                              "radius": 8, "count": 1, "label": "Walk the Thondroril ford"}],
                 accept=("The ford's below the hill, where the water goes brown and wide. The snapjaws lie in the "
                         "shallows looking like rocks, so if a rock has a face, hit it."),
                 done=("Banks are clear, and my hawks went down to the water this morning and came back with all "
                       "their feathers. The new moon's in three nights. Beatriz at the inn has been keeping a lamp in "
                       "the window for a man she's never met, so you'd better go and tell her.")),
            dict(id="wc_l7_newmoon", title="The New Moon", giver="wpln_pf_innkeeper", turn_in="wpl_pf_flamekeeper",
                 zone="The Pale Watch", level=57,
                 desc=("The new moon is tonight, and Declan Murphy means to wade the Thondroril ford in the dark and "
                       "walk out of the Crusade for good. Innkeeper Beatriz Couto has kept a lamp lit in the Pale Watch's "
                       "window for three nights, for a man she's never met, because somebody ought to. She'd like you at "
                       "the ford when he comes over. Be there before the moon would rise. Whatever happens, Rory "
                       "should hear it from you."),
                 objectives=[{"type": "fight", "target": "wc_l7_ford", "count": 1,
                              "label": "Wait for Declan at the Thondroril ford"}],
                 accept=("In Porto we leave a light in the window for the boats, and my grandmother left one every night "
                         "for my grandfather until she died, and he'd been home for forty years. Go to the river. I'll "
                         "keep the lamp going."),
                 done=("They were waiting for him. Somebody sold him out, and he went into the river anyway, and his "
                       "belt's on a willow on the far bank like he hung it there for me to find. Give it here. That's "
                       "his wrench, he carved his initials in the handle at the topping-out on the Millennium Tower. I "
                       "don't know if he's dead, and I'm going to keep not knowing, because it's better than the "
                       "alternative.")),
            dict(id="wc_l7_letter", title="Letters South", giver="wpl_pf_bat_keeper", turn_in="wc_tony_medeiros",
                 zone="The Bulwark", level=56, grant=["wc_l7_letter"],
                 desc=("Rory Callahan has written to Big Tony Medeiros, care of anywhere with steel in it, which Anders "
                       "Holm says isn't an address his hawks understand. The last word of Tony was a goblin ship bound "
                       "for Tanaris, where a new port is going up on the coast. Anders's birds can't cross the sea, and "
                       "Rory can't leave the Bulwark. So the letter is going south in your pack. Find Tony at Steamwheedle "
                       "Port."),
                 objectives=[{"type": "deliver", "target": "wc_l7_letter", "count": 1,
                              "label": "Take Rory's letter to Tony Medeiros at Steamwheedle Port"}],
                 accept=("I read it, I'm sorry, Rory asked me to check the spelling. It's mostly swearing and it's "
                         "mostly spelled right. Steamwheedle Port's on the Tanaris coast, past the Gadgetzan ruins."),
                 done=("Rory Callahan wrote me a letter? Rory Callahan can barely write a cheque. Give it here, give it "
                       "here. Oh, he's crying in it, look, the ink's run in the middle. That big soft Corkman.")),
            dict(id="wc_l7_tony", title="Big Tony", giver="wc_tony_medeiros", turn_in="wc_tony_medeiros",
                 zone="Steamwheedle Port", level=56,
                 desc=("Tony Medeiros of Fall River has spent the last two years building the goblins of Steamwheedle "
                       "Port a stone quay, and he's having the time of his life. He's read Rory Callahan's letter three "
                       "times, out loud, to anybody on the scaffold who'd listen. He knows about Declan now, and he went "
                       "quiet for a minute and then got loud again. He's got things to tell you about the gang. Sit on a "
                       "bollard and let him talk."),
                 objectives=[{"type": "dialogue", "topics": ["the_quay", "the_goblins", "marcus"],
                              "label": "Let Big Tony talk"}],
                 topics={
                     "the_quay": T(
                         "How's the quay coming along?",
                         "Best job I ever had, and I've had good ones. Stone and steel and a crew of goblins who'll work "
                         "a sixteen-hour shift if you tell them it's a competition. I've got a crane I built out of a "
                         "wrecked zeppelin, and it lifts better than the ones in Boston. When this quay's done, ships "
                         "from three continents are going to tie up on Tony Medeiros's stone, and I want that carved "
                         "somewhere."),
                     "the_goblins": T(
                         "What are the goblins like to work for?",
                         "Crazy, honest, and cheap, in that order, except the cheap part's a lie, because they pay me in "
                         "gold. They tried to pay me in fireworks once. They tried to pay me in a share of a mine that "
                         "turned out to be a hole. But they show up, and they don't complain about the heat, and the "
                         "yard boss calls me the Big Human like it's a title. I've been called worse by the union."),
                     "marcus": T(
                         "Have you heard anything of Marcus?",
                         "One thing, and I've been sitting on it because I didn't know what to do with it. A ship from "
                         "the sky put in here last spring with a crate of letters for the Ground Embassy, and a goblin "
                         "read me the list of names on the front. Marcus Greer, Yard Pens, Ascendant Bastions. I "
                         "can't fly and I can't swim, and I've been waiting two years for somebody to come by who could "
                         "get up there."),
                 },
                 accept=("Pull up a bollard, they're very comfortable if you don't mind rust. I'm going to talk about "
                         "Rory for a bit and then I'm going to talk about Marcus, and you're going to let me."),
                 done=("Before I hand you anything for Marcus, there's a thing on my pier that needs doing. The Southsea "
                       "come in under the lighthouse every slack tide and steal my rivets. I need those rivets, and I'm "
                       "too old to fight pirates in the dark, and frankly too valuable.")),
            dict(id="wc_l7_pier", title="Somebody's Stealing the Rivets", giver="wc_tony_medeiros",
                 turn_in="wc_tony_medeiros", zone="Steamwheedle Port", level=56,
                 desc=("The Southsea row in under Steamwheedle Port's lighthouse pier every slack tide and steal Tony "
                       "Medeiros's rivets, by the sackful. The goblins say it's a compliment, because the Southsea only "
                       "steal the good stuff. Tony says compliments don't hold a quay together. The next slack tide is "
                       "tonight. Be on the lighthouse pier when the rowboats come in, and teach them to steal somebody "
                       "else's rivets."),
                 objectives=[{"type": "fight", "target": "wc_l7_pier", "count": 1,
                              "label": "Stop the Southsea stealing rivets off the lighthouse pier"}],
                 accept=("They come in quiet and leave loud, so you'll hear them going. I'd rather you heard them "
                         "coming. The pier's at the far end of the quay, under the light."),
                 done=("That was beautiful, I watched the whole thing from the scaffold. The cannoneer that tried to "
                       "fire my own rivets at you was pure poetry. Here, take something out of the yard stores, and then I'll "
                       "give you what I've got for Marcus."),
                 rewards=[("hands", "armor", "plate", "strength"), ("feet", "armor", "leather", "agility"),
                          ("waist", "armor", "cloth", "caster")],
                 prefix="Riveter's"),
            dict(id="wc_l7_packet", title="A Packet for the Sky", giver="wc_tony_medeiros", turn_in="au_embassy_aide",
                 zone="Steamwheedle Port", level=57, grant=["wc_l7_packet"],
                 desc=("Tony Medeiros has put together a packet for Marcus Greer: the red ballcap Marcus left in his "
                       "truck the morning the world changed, a tin of goblin coffee that Tony swears is better than "
                       "Dunkin', and a letter that starts with the word Brother. The Ascendant Bastions are a long way "
                       "from Tanaris. The Ground Embassy in Aurelion is the only door Tony knows of that might open on "
                       "the Yard Pens. Hamid Sadeghi works there, and he reads every name that comes through. Take the packet up "
                       "to him."),
                 objectives=[{"type": "deliver", "target": "wc_l7_packet", "count": 1,
                              "label": "Take Tony's packet to Hamid Sadeghi at the Ground Embassy in Aurelion"}],
                 accept=("Don't let the coffee get wet and don't let the hat get bent. He'll pretend he doesn't care "
                         "about the hat, and then he'll wear it in the shower."),
                 done=("A packet for a ward in the Yard Pens, from a man in a desert port. You must have come a very "
                       "long way. Sit down, please. I'll tell you what the Embassy can do, and I'm afraid I'll also "
                       "have to tell you what it can't.")),
            dict(id="wc_l7_embassy", title="What the Embassy Can Do", giver="au_embassy_aide",
                 turn_in="au_embassy_aide", zone="Aurelion", level=57,
                 desc=("Hamid Sadeghi was an interpreter in Tehran for twenty years, and now he speaks for the ground in "
                       "a city that's only just begun to listen. He knows the name Marcus Greer from the list of wards "
                       "the houses gave the Embassy, with a note beside it in a clerk's hand. He's been trying to get the "
                       "Yard Pens' people out for months, and he hasn't managed one. He'd like to explain why before you "
                       "go. Hear him out."),
                 objectives=[{"type": "dialogue", "topics": ["the_list", "the_pens", "the_letter"],
                              "label": "Hear Hamid Sadeghi out about the Yard Pens"}],
                 topics={
                     "the_list": T(
                         "What does the list say about Marcus?",
                         "Marcus Greer, Earthborn, welder, taken off the Bastion of Ascent's crane by the Ascendancy "
                         "in the first week, assigned to the Yard Pens for the slipways. And beside it, in the clerk's "
                         "hand, a note that says skilled, don't release. I've asked the council about that note four "
                         "times. Every time they tell me it isn't theirs, and every time they're telling the truth."),
                     "the_pens": T(
                         "Why can't the Embassy get him out?",
                         "Because the Ascendancy doesn't answer to the council any more, whatever the council says, and "
                         "the Yard Pens are behind the Ascendancy's walls. The free skiffs can reach the wreck at "
                         "Dawnspear, and the wreck can reach the pens, at night, carefully. That's how letters go in and "
                         "out. People mostly don't."),
                     "the_letter": T(
                         "What can you give me?",
                         "A letter, under the Embassy's seal, that says you're allowed to speak with him. The Ascendancy "
                         "will ignore it, but the overseers in the pens are clerks at heart, and clerks hesitate in front "
                         "of a seal. A hesitation is all you need to get a packet into a man's hands. It's not much, I "
                         "know, but it's what I have."),
                 },
                 accept=("In Tehran I interpreted for people who'd lost things, and I learned to say the bad part first "
                         "so the good part has somewhere to land. Sit, and I'll do that now."),
                 done=("The free skiffs fly from the Skydocks to Dawnspear Wreck, and from the wreck you'll find the way "
                       "into the pens. Here's the letter. Give him the cap first, before you say anything, because "
                       "people in the pens need a minute.")),
            dict(id="wc_l7_marcus", title="Into the Yard Pens", giver="au_embassy_aide", turn_in="wc_marcus_greer",
                 zone="Aurelion", level=57, grant=["wc_l7_pass", "wc_l7_packet"],
                 desc=("Marcus Greer of Dorchester welds hulls in the Ascendancy's Yard Pens on the Ascendant "
                       "Bastions, and has done since the first week of the Integration. He doesn't know anybody from home is looking for him. Hamid Sadeghi has given you an "
                       "Embassy letter that might make an overseer hesitate, and Tony Medeiros's packet is still in your "
                       "pack. The free skiffs fly from Aurelion's Skydocks to Dawnspear Wreck, and the wreck's people "
                       "know the way into the pens. When you find Marcus, give him the cap before you say a word."),
                 objectives=[{"type": "deliver", "target": "wc_l7_packet", "count": 1,
                              "label": "Give Tony's packet to Marcus Greer in the Yard Pens"},
                             {"type": "deliver", "target": "wc_l7_pass", "count": 1,
                              "label": "Show the Embassy letter in the Yard Pens"}],
                 accept=("I hope he's well, though I've never met a man in the pens who was. Go carefully, and come back "
                         "and tell me how he is, if you can."),
                 done=("That's my hat, that's my Sox cap, where did you get my hat? It's Tony, of course it's Tony. Give me a "
                       "minute, I'm not crying, it's the flux, the flux gets in your eyes.")),
            dict(id="wc_l7_stay", title="Why Marcus Stays", giver="wc_marcus_greer",
                 turn_in="wc_marcus_greer", zone="The Ascendant Bastions", level=57,
                 desc=("Marcus Greer has his Red Sox cap on, his letter from Tony open on his knee and a mug of "
                       "goblin coffee he's making last. He's read the Embassy letter as well, and he's folded it up "
                       "small and put it in his boot, which isn't where you'd keep something you meant to use. He has "
                       "something to say about leaving. He's been rehearsing it, by the look of him. Sit on the welding "
                       "bench and hear him out."),
                 objectives=[{"type": "dialogue", "topics": ["leaving", "the_seams", "rosa"],
                              "label": "Hear Marcus Greer out about the pens"}],
                 topics={
                     "leaving": T(
                         "The Embassy letter could get you out.",
                         "Maybe, and maybe I'd get as far as the causeway with it before a hound found me. But say it "
                         "worked, say I walked out of here tonight. Two hundred people would still be in these pens in the "
                         "morning, and the warships would still be on the slipways. I've thought about it every night "
                         "since I got here, and I'm not going."),
                     "the_seams": T(
                         "What do you mean about the seams?",
                         "Every hull on those slipways has my seams in it, and every one of them looks perfect and every "
                         "one of them is wrong. Cold lap, porosity, a bit of slag left in where it'll crack under strain. "
                         "The first warship that tries a hard turn in a storm is going to come apart like wet cardboard. "
                         "That's my job now, and I'm the only one up here who can do it."),
                     "rosa": T(
                         "Who else is in on it?",
                         "Graciela Montoya, from Monterrey, the best pipeline welder I've ever seen, and she started doing it "
                         "before I did. Between us we've put more weak seams in the Ascendancy's fleet than they've got "
                         "rivets. Hamza feeds us, Siobhan patches us up, and Tomasz rigs the sails so they rip in the "
                         "right places. We're a crew, and you don't walk off a crew halfway through the job."),
                 },
                 accept=("Sit on the bench, it's cold but it's clean. Tony always said I talked too much at lunch. "
                         "I'm going to prove him right."),
                 done=("The repair-drones are on my third hull tonight, the big one, looking for my work. If they find "
                       "it, three months of seams get fixed and that ship flies. I could use somebody on the slipway "
                       "who doesn't mind breaking drones.")),
            dict(id="wc_l7_slipway", title="The Third Hull", giver="wc_marcus_greer", turn_in="wc_marcus_greer",
                 zone="The Ascendant Bastions", level=58,
                 desc=("The repair-drones are crawling over the third hull on the Ascendancy's slipways tonight, ticking "
                       "off seams on an overseer's slate, and every seam they fix is one of Marcus Greer's weak ones "
                       "made good. Three months of careful bad welding is on that keel. If the drones finish, the biggest "
                       "warship on the slipways will fly sound. Get onto the third slipway. Break the inspection before it's "
                       "done."),
                 objectives=[{"type": "fight", "target": "wc_l7_slipway", "count": 1,
                              "label": "Break the inspection on the third slipway"}],
                 accept=("Kill the drones first and throw the slates in the water. The overseers can't remember a seam "
                         "without the slate, they're Ascendancy, they don't remember anything they haven't written down."),
                 done=("Every seam still there and every seam still wrong. That ship's going to fly beautifully, right "
                       "up until it doesn't. Here, take something, Graciela found it in the officers' stores and nobody's "
                       "going to miss it, because nobody's going to admit it was there."),
                 rewards=[("chest", "armor", "mail", "healer"), ("legs", "armor", "plate", "tank"),
                          ("hands", "armor", "leather", "hunter")],
                 prefix="Slipway"),
            dict(id="wc_l7_tag", title="A Tag for the Beam", giver="wc_marcus_greer", turn_in="wpl_pf_flamekeeper",
                 zone="The Ascendant Bastions", level=58, grant=["wc_l7_tag"],
                 desc=("Marcus Greer isn't leaving the Yard Pens, and he wants Rory Callahan to understand why "
                       "without having to write it down. He's made a weld tag, a steel coin with a bead run round its "
                       "edge as neat as stitching and a seven scratched in the middle. In Local 7, when a man couldn't be "
                       "there for a topping-out, the gang hung something of his on the beam instead. Rory's cutting a beam right "
                       "now. Take the tag down to the Bulwark and give it to him."),
                 objectives=[{"type": "deliver", "target": "wc_l7_tag", "count": 1,
                              "label": "Take Marcus's weld tag to Rory Callahan at the Bulwark"}],
                 accept=("Tell him I'm sorry I'm missing the topping-out. And tell him if he cries on the beam the way "
                         "he cried on Tony's letter, I'm going to hear about it from three continents away."),
                 done=("So he's staying, of course he's staying, he's Marcus, he'd stay on a burning building if there was "
                       "a weld left to do. Look at that bead, that's his, nobody else runs a bead like that. I'll hang it "
                       "on the beam myself.")),
            dict(id="wc_l7_kargath", title="A Letter From Kargath", giver="wpl_pf_innkeeper", turn_in="kg_hollis",
                 zone="The Bulwark", level=57,
                 desc=("One of Anders Holm's hawks came back from the Badlands this morning with a letter it was never "
                       "sent for, which happens when a hawk takes a liking to somebody. The letter is from Nora "
                       "Begay-Tate, who runs a trading post at Kargath, to whoever keeps the Order's birds. She has an "
                       "ironworker's hard hat with LOCAL 7 on the back, and she's been keeping it for somebody to come "
                       "for. Priya Raman read it before Rory did, and decided Rory shouldn't be the one to go. Go to "
                       "Kargath and see Nora."),
                 objectives=[{"type": "dialogue", "topics": ["the_hat", "sully", "the_statues"],
                              "label": "Ask Nora Begay-Tate about the hard hat"}],
                 topics={
                     "the_hat": T(
                         "You have a hard hat from Local Seven?",
                         "On the shelf behind me, between the turquoise and the jerky, where I can see it. It came in on "
                         "a kodo cart two winters ago, with the rest of a young man's things, and nobody came for any of "
                         "it. My family ran a trading post off Highway 89 for three generations, and we always kept the "
                         "things nobody came for. Somebody always comes, eventually."),
                     "sully": T(
                         "What happened to Sully?",
                         "Kevin, he told me to call him Sully, everybody did. He was helping the orcs raise the new wyvern "
                         "tower and he drew shamrocks on all the beams, and the grunts thought it was a battle sign and "
                         "started painting them on their shields. Then he went out to the Uldaman dig for the bonus, "
                         "because the dwarves pay double for scaffold men. He didn't come back, and the cart brought his "
                         "things."),
                     "the_statues": T(
                         "Do you know where he is?",
                         "Out on the flats past the dig there's a field of statues, and the Wind Rider swears some of them "
                         "were people the week before. Something walked up out of Uldaman when the doors opened, and it "
                         "turns whatever it can't account for into stone. I've been out there once. There's a statue of a "
                         "young man in a harness with a shamrock on his chest, and I couldn't go back."),
                 },
                 accept=("Priya says Rory would've gone himself and the Order would have had to come and get him. She's "
                         "right, I've met men like Rory. Kargath's in the Badlands, and Nora keeps the trading post by the "
                         "canyon market."),
                 done=("The keepers out there have a name for the one that does it, Dr. Ayer read it off a tablet: the "
                       "Cataloguer. It walks the statue field, but only when it's looking for something. If you go out "
                       "there looking for it, I think it'll find you.")),
            dict(id="wc_l7_cataloguer", title="The Cataloguer", giver="kg_hollis", turn_in="kg_hollis",
                 zone="Kargath", level=58,
                 desc=("Something walked up out of Uldaman when its doors opened, and it turns whatever it can't account "
                       "for into stone. Nora Begay-Tate calls it the Cataloguer, from a tablet Dr. Lena Ayer read, and it "
                       "walks the field of statues past the dig only when it's looking for something. Kevin Sullivan is "
                       "one of the statues, a young man in a harness with a shamrock on his chest. He can't be put back. "
                       "But the thing that did it can be stopped. Go out to the First Statues and let it find you."),
                 objectives=[{"type": "kill", "target": "The Cataloguer", "count": 1, "zone": "Badlands North",
                              "label": "Kill the Cataloguer at the First Statues"},
                             {"type": "explore", "target": "Badlands North", "sub": "The First Statues", "radius": 8,
                              "count": 1, "label": "Find Sully's statue at the First Statues"}],
                 accept=("Don't stand still out there, and don't let it read you. Dr. Ayer says it looks at you like "
                         "you're a line in a ledger, and then you are one."),
                 done=("It's done, then, and he's still standing out there with his shamrock, looking at the dig. I "
                       "think that's where he'd want to be, honestly, looking at a job. Take his hat to his foreman. I've "
                       "kept it long enough, and I'm glad it was you who came for it."),
                 rewards=[("head", "armor", "mail", "hunter"), ("shoulder", "armor", "cloth", "healer"),
                          ("wrist", "armor", "plate", "strength")],
                 prefix="Catalogued"),
            dict(id="wc_l7_topping_out", title="Topping Out", giver="kg_hollis", turn_in="wpl_pf_flamekeeper",
                 zone="Kargath", level=58, grant=["wc_l7_hardhat"],
                 desc=("In Local 7, when the last beam of a building went up, the raising gang signed it in chalk, tied a "
                       "little tree and a flag to the top, and swung it into place with the whole crew watching. They "
                       "called it topping out. Rory Callahan has the Order's carpenters cutting a beam for the Bulwark's "
                       "chapel door. He has Declan's belt, Marcus's tag, and a letter from Tony, and now he'll have "
                       "Sully's hat. Take it home to him at the Bulwark."),
                 objectives=[{"type": "deliver", "target": "wc_l7_hardhat", "count": 1,
                              "label": "Take Sully's hard hat to Rory Callahan at the Bulwark"}],
                 accept=("Carry it the right way up, it still has his dust in it, and the dust is all that's left of "
                         "where he was. Tell the foreman Sully was well liked here. The grunts still paint his shamrocks "
                         "on their shields."),
                 done=("Come up on the scaffold with me, mind the ladder. Medeiros goes on in chalk, and Greer next to "
                       "him. Sullivan in chalk, and his hat on the hook. Murphy in chalk, and the belt beside it, and don't "
                       "anybody tell me he's dead. Callahan goes on last. Now the tree on top, and swing her up, and that's Local 7 topped out on "
                       "the wrong side of the world. Thank you, from all of us."),
                 rewards=[
                     dict(slot="head", kind="armor", type="plate", ident="tank", name="Raising Gang Hard Hat",
                          icon="gear_inv_helmet_18",
                          flavour="A steel-plated hard hat with a seven scratched into the brim, made to the pattern of "
                                  "one that came home from the Badlands full of red dust."),
                     dict(slot="waist", kind="armor", type="leather", ident="agility",
                          name="Connector's Harness Belt", icon="gear_inv_belt_16",
                          flavour="A heavy leather belt hung with rings for a spud wrench and a bull pin, the way an "
                                  "ironworker wears it forty storeys up with nothing underneath."),
                     dict(slot="mace_1h", kind="weapon", type="mace_1h", ident="strength", name="Rory's Spud Wrench",
                          icon="gear_inv_hammer_14",
                          flavour="A spud wrench with a pointed handle for lining up bolt holes, carved with six sets of "
                                  "initials. It has topped out buildings on two worlds."),
                 ]),
        ],
    )

    # =================================================================================================================
    # RETURN TO SENDER (56-58), horror: the Plaguelands, the Undercity, Brill, Deadwind, Winterspring, the Fading
    # Firmament, and back to Brill. Letters keep coming to Widow Rowena Ash in Brill from her husband Elias, nine years
    # in the ground. They know things only he knew, they're postmarked from places he never went, and each one is
    # closer. Something collects the words of the dead off pyres and out of graves and posts them to the living. Its
    # couriers walk wherever the letters came from, only while you carry them (quest hunts), and the Postman himself
    # walks the Tirisfal fields at level 58 for the last hunt. In his satchel is the one letter Elias really wrote.
    # =================================================================================================================
    CHAINS["return_to_sender"] = dict(
        title=("{name} of the Dead Letter Office", "Earned returning Elias Ash's last letter to the one it was for."),
        people=[],
        creatures={
            "Grey Courier": dict(template="undead_caster", level=(57, 58), kit="spectral_servant",
                                 sprite="dw_spectral_servant",
                                 zones=["Deadwind East", "Winterspring North", "The Fading Firmament"],
                                 subs=None, chance=0.3),
            "The Postman": dict(template="undead_caster", level=(58, 58), kit="archivist_nine",
                                sprite="fz_boss_archivist", zones=["Eastern Tirisfal", "Western Tirisfal"],
                                subs=None, chance=0.35, boss=True, mult=2.0),
        },
        items={
            "wc_rts_letter": (
                "A Letter Gone Grey",
                "A letter folded in four, the paper grey and soft as old linen, addressed in a careful hand to Rowena "
                "Ash, Brill. It's sealed with wax the colour of a bruise, and it's cold, colder than the hand that "
                "carried it."),
            "wc_rts_bundle": (
                "Thirty-One Grey Letters",
                "Every letter the Undercity's dead-letter desk has had for Rowena Ash, tied with black ribbon. They're "
                "all cold, and they're all a little colder at the bottom of the pile."),
            "wc_rts_warning": (
                "Ivette's Copy of the Last Postmark",
                "A page copied out of Lastlight's rolls in a neat Aetherian hand. At the bottom, copied exactly, is a "
                "postmark: Brill, and a date that hasn't happened yet."),
        },
        fights={},
        quests=[
            dict(id="wc_rts_letter", title="A Letter Gone Grey", giver="item:wc_rts_letter",
                 turn_in="ucf_tf_royal_clerk", zone="Western Plaguelands North", level=56,
                 requires=["pln_the_weeper", "pls_the_mother_of_the_haunt"],
                 starter=dict(item="wc_rts_letter", drops={"Skeletal Wanderer": 0.07, "Riverbank Ghoul": 0.04}),
                 desc=("The skeleton was carrying it in its ribs, where a heart would go, and it was the only thing on "
                       "the body that wasn't rotten. It's a letter, addressed to Rowena Ash in Brill, sealed with wax the "
                       "colour of a bruise. The paper is grey and soft and very cold. Somebody has written a postmark in "
                       "the corner by hand, which isn't how postmarks work, and it says the Stopped Places, Deadwind. "
                       "The Undercity keeps a desk for letters to the dead, and the clerk there will know what to do."),
                 objectives=[{"type": "deliver", "target": "wc_rts_letter", "count": 1,
                              "label": "Take the grey letter to Clerk Barnaby Shroud in the Undercity"}],
                 accept=("It's cold enough to ache, and you'd swear it got colder when you picked it up. The dead-letter "
                         "desk is in the Royal Quarter, with the Dark Lady's clerks."),
                 done=("Rowena Ash, Brill, and the bruise-coloured wax. Oh, not again. Sit down, please, and don't "
                       "open it. I've got thirty of these in a box under my desk, and I've stopped opening them, because "
                       "every one of them is from her husband, and her husband has been in the ground for nine years.")),
            dict(id="wc_rts_desk", title="The Dead-Letter Desk", giver="ucf_tf_royal_clerk",
                 turn_in="ucf_tf_royal_clerk", zone="Undercity", level=56,
                 desc=("Clerk Barnaby Shroud handles the Undercity's complaints and its letters to the dead, which he "
                       "says are much the same thing. For a year now, grey letters have been arriving at his desk "
                       "addressed to Widow Rowena Ash of Brill, every one signed by her husband, Elias, who died in the "
                       "plague and stayed dead. Barnaby has thirty of them in a box under his desk. He's stopped opening "
                       "them, and he hasn't stopped thinking about them. Ask him about the letters."),
                 objectives=[{"type": "dialogue", "topics": ["the_letters", "the_hand", "the_postmarks"],
                              "label": "Ask Clerk Barnaby Shroud about the grey letters"}],
                 topics={
                     "the_letters": T(
                         "What are the letters?",
                         "Love letters, mostly, the kind a man writes when he's been away a long time. He tells her about "
                         "where he's been and what he's eaten and how he misses her cooking, and he says he's coming "
                         "home. They arrive with the ordinary post, in the ordinary sack, and nobody ever remembers "
                         "putting them in. I've asked the couriers. They go a bit quiet when I ask."),
                     "the_hand": T(
                         "Is it really his handwriting?",
                         "I took the first one to the records hall and laid it beside the will Elias Ash signed the week "
                         "before he died. It's his hand, every loop of it, even the way he crossed his sevens like a "
                         "foreigner. A dead man can't write, not even down here. Whatever's writing these has seen his "
                         "hand, and studied it, and got it right."),
                     "the_postmarks": T(
                         "Where are they posted from?",
                         "Everywhere, and they're getting closer. The first was the Firmament, up in the sky, which Elias "
                         "never saw in his life. Then Winterspring, then the Stopped Places in Deadwind, and now the "
                         "Plaguelands, a day's walk from here. I keep a map. I'd rather not look at it any more."),
                 },
                 accept=("Shut the door, would you, and keep your voice down. The Dark Lady's clerks think I'm "
                         "overworked. I'd like them to go on thinking it."),
                 done=("There's a man in the Undercity who'll tell you what the paper's made of, if you ask her. Darius "
                       "Okafor, the undertaker from Earth, a living man down here by choice. Take him the box. I'd like it "
                       "off my floor, and I'd like somebody who isn't me to touch it.")),
            dict(id="wc_rts_paper", title="What the Paper Is", giver="ucf_tf_royal_clerk", turn_in="ucf_tf_earth_mortician",
                 zone="Undercity", level=56,
                 desc=("Clerk Barnaby Shroud wants the box of grey letters off his floor and into the hands of somebody "
                       "who knows about the dead's materials. Darius Okafor was an undertaker in Atlanta for twenty-five "
                       "years, and now he lives in the Undercity by choice, which the Forsaken find very funny. He knows "
                       "linen and wax and grave dirt better than anybody down here. Barnaby would like to know what the "
                       "letters are made of. Carry the box across to Darius and ask him."),
                 objectives=[{"type": "dialogue", "topics": ["the_paper", "the_ink", "the_seal"],
                              "label": "Ask Darius Okafor what the letters are made of"}],
                 topics={
                     "the_paper": T(
                         "What's the paper made of?",
                         "Linen, old linen, pulped and pressed thin. Burial linen, I'd bet my licence on it, the shrouds "
                         "they wrap the plague dead in up top. I've handled ten thousand shrouds and I know the weave. "
                         "Somebody's been taking the cloth off the dead and making paper out of it."),
                     "the_ink": T(
                         "And the ink?",
                         "Grave dirt and water, mostly, and something that binds it that I can't name and won't taste. "
                         "It's darker where the pen pressed hard, which means the hand was steady and the pen was real. "
                         "And here's the thing that's going to keep me up tonight. On the last few letters, the dirt's "
                         "from Brill."),
                     "the_seal": T(
                         "What about the wax?",
                         "Not wax at all, once you look at it close. It's tallow, rendered down, the kind they burn on "
                         "pyres in Deadwind. In Atlanta we'd call that a chain of custody. Something has been going from "
                         "the dead to the dead, picking up what it needs at every stop, and it's been coming this way."),
                 },
                 accept=("Barnaby's sent his box over, has he? Put it on the slab, mind the drain. I'll tell you what "
                         "I see, and then I'm going to wash my hands for a very long time."),
                 done=("I've read one of them, I'm sorry, I couldn't not. It calls her Ro. My wife was the only person "
                       "who ever called me D, and I'd know in a second if a stranger tried it. Take them to the widow in "
                       "Brill. She ought to have them, whatever they are, and she ought to hear all of this from "
                       "somebody who's alive.")),
            dict(id="wc_rts_widow", title="Thirty-One Letters", giver="ucf_tf_earth_mortician",
                 turn_in="br_tf_grave_visitor", zone="Undercity", level=56, grant=["wc_rts_bundle"],
                 desc=("Darius Okafor has tied the grey letters in black ribbon, thirty-one of them, burial linen and "
                       "grave dirt and pyre tallow, every one signed by Elias Ash. They're addressed to his widow, "
                       "Rowena, who sits by his grave in Brill every evening and tells him about her day. She's Forsaken "
                       "now, and he isn't. Nobody has told her the letters exist. Take them to Brill and give them to "
                       "her, gently."),
                 objectives=[{"type": "deliver", "target": "wc_rts_bundle", "count": 1,
                              "label": "Give the letters to Widow Rowena Ash at Brill's graveyard"}],
                 accept=("Don't let her read them all at once, if you can help it. And watch her face at the word Ro. "
                         "I'd like to know I'm right about that."),
                 done=("Elias wrote to me. Elias wrote to me, thirty-one times, and some fool of a clerk kept them in a "
                       "box. Give them here. Give them here. Oh, that's his hand, those are his sevens, he always crossed "
                       "them like a Gilnean.")),
            dict(id="wc_rts_ro", title="He Never Called Me Ro", giver="br_tf_grave_visitor",
                 turn_in="br_tf_grave_visitor", zone="Brill", level=57,
                 desc=("Widow Rowena Ash has read every one of her husband's letters, sitting on the grass by his stone "
                       "in Brill's graveyard, and she's read some of them twice. She laughed at the first few. She went "
                       "very still at the tenth. Elias Ash has been in the ground for nine years, and she was the one who "
                       "put him there, and she knows something about these letters that Darius only guessed. Sit with "
                       "her by the grave and hear it."),
                 objectives=[{"type": "dialogue", "topics": ["elias", "the_letters", "ro"],
                              "label": "Sit with Rowena Ash by her husband's grave"}],
                 topics={
                     "elias": T(
                         "Tell me about Elias.",
                         "He mended carts on the Brill road and he was a terrible listener, and he snored like a cart "
                         "with a bad axle. He caught the plague from a sack of grain the same week I did. I rose and he "
                         "didn't, and I buried him myself, the proper way, with a stone. I've sat with him every evening "
                         "since, and he's a much better listener now."),
                     "the_letters": T(
                         "Are they really from him?",
                         "They know things only Elias knew, the name of our first horse, the song he sang badly at our "
                         "wedding, where he hid the good knife. They have his hand and his sevens and his spelling, which "
                         "was terrible. I wanted them to be from him so much that I read twenty of them before I noticed. "
                         "Then I noticed."),
                     "ro": T(
                         "What did you notice?",
                         "He calls me Ro, in every one of them. Elias never once called me Ro in thirty years of marriage. "
                         "He called me Wena, because my mother called me Ro and he couldn't stand my mother. Whatever's "
                         "writing these knows everything about him except the one thing nobody wrote down."),
                 },
                 accept=("Sit on the grass, not the stone, he wouldn't like that. I'll tell you about my husband, and "
                         "then I'll tell you what's wrong with his letters."),
                 done=("Something's walking from place to place, from the dead to the dead, taking what it needs, and "
                       "it's coming here, to him. I won't have it. Go where the first postmarks came from and find out "
                       "what's carrying them. Start with Deadwind, because the old Forsaken there talks to the dead while "
                       "he burns them, and the dead talk back.")),
            dict(id="wc_rts_deadwind", title="The Stopped Places", giver="br_tf_grave_visitor", turn_in="dw_tobiah",
                 zone="Brill", level=57,
                 desc=("One of Elias Ash's grey letters is postmarked the Stopped Places, in Deadwind, where time has "
                       "pooled and gone still. Rowena Ash wants to know what's carrying the letters, and she thinks the "
                       "trail starts where the dead are thickest. Old Tobiah at Ariden's Watch burns everything that "
                       "dies near the wheel, and he talks to it while it goes. If something has been taking words off "
                       "his pyres, he'll have seen it. Walk the Stopped Places, and if anything grey with a satchel walks "
                       "with you, put it down. Then tell Tobiah what you saw."),
                 objectives=[{"type": "explore", "target": "Deadwind East", "sub": "The Stopped Places", "radius": 8,
                              "count": 1, "label": "Walk the Stopped Places"},
                             {"type": "kill", "target": "Grey Courier", "count": 1, "zone": "Deadwind East",
                              "label": "Put down the grey thing that walks Deadwind with a satchel"}],
                 accept=("Take the letters with you, all of them. Whatever it is, it wants them back, and I'd rather it "
                         "came for you than for him."),
                 done=("A grey thing with a satchel, yes, I know it. It stands at the edge of the pyre smoke with its "
                       "head on one side, and when I talk to the dead as they burn, it writes. I thought it was one of "
                       "ours, a Forsaken with a habit. I'm very sorry, I'd have burned it with the others if I'd known.")),
            dict(id="wc_rts_everlook", title="A Letter Up the Mountain", giver="dw_tobiah", turn_in="ev_postmaster",
                 zone="Ariden's Watch", level=57,
                 desc=("The thing Old Tobiah saw at his pyres was writing down what the dead said as they burned, and the "
                       "letters to Rowena Ash say Winterspring before they say Deadwind. Postmaster Quill Sparkfeather in "
                       "Everlook carries the mail up and down the mountain, half of it addressed to places that aren't "
                       "there any more. If a grey courier has been through her sacks, she'll have noticed. The glacier in "
                       "the north spits up the old dead, and that's where it would go. Put down whatever's walking up "
                       "there, and ask Quill."),
                 objectives=[{"type": "kill", "target": "Grey Courier", "count": 1, "zone": "Winterspring North",
                              "label": "Put down the grey courier walking Winterspring North"},
                             {"type": "dialogue", "topics": ["the_sack", "the_grey_man", "the_names"],
                              "label": "Ask Postmaster Quill about the grey courier"}],
                 topics={
                     "the_sack": T(
                         "Have you had grey letters in your sack?",
                         "Seven of them, all for a Rowena Ash in a place called Brill, which I'd never heard of. I sent "
                         "them south with the regular post and forgot about them, because I forget about most things that "
                         "aren't mine. Then they kept coming, always cold, always in the bottom of the sack where nobody "
                         "put them. I started taking the sack to bed with me, and they still came."),
                     "the_grey_man": T(
                         "Did you ever see who brought them?",
                         "Once, from the post office window, late, out by the glacier road. Tall and thin and grey all "
                         "over, like a man drawn in pencil, with a satchel on its hip. It was standing by the revenants "
                         "that walk out of the ice, the old dead the glacier spits up, and it had its head on one side "
                         "like it was listening. I drew the curtain and I didn't sleep."),
                     "the_names": T(
                         "What did the glacier's dead say to it?",
                         "Names, I think. The trappers say the revenants mutter names when they walk, the names of people "
                         "they knew, over and over. I'd say it was collecting them. Goblins collect things too, but we pay "
                         "for them, and we put them on shelves, and we don't post them to widows."),
                 },
                 accept=("Quill's in the post office by the zeppelin tower. Tell her I sent you, and tell her the dead "
                         "here have stopped talking to me since that thing left. I miss them."),
                 done=("You killed one. There's more than one? Of course there's more than one, there's always more "
                       "than one, that's how post works. My dog musher friend runs a trail to every camp in the north, "
                       "and she says the first letter in the trail's sack came down from the sky. Talk to Karin.")),
            dict(id="wc_rts_firmament", title="Posted From the Sky", giver="ev_karin", turn_in="ll_tf_clerk",
                 zone="Everlook", level=58,
                 desc=("Karin Sorli runs a dog-sled mail trail from Everlook to every camp in the north, and the first "
                       "grey letter she ever carried came down out of the sky on a skiff from the Fading Firmament. The "
                       "Firmament is the dying edge of the sky, where the last of its people keep their names in the "
                       "magistrate's rolls at Lastlight. If something is collecting names, that's where it would have "
                       "started. Go up to the Firmament, walk the Emptied Quarter where the dead are thickest, and put "
                       "down whatever grey thing walks there. Clerk Ivette Rane keeps the rolls, and she'll have noticed "
                       "someone reading them."),
                 objectives=[{"type": "explore", "target": "The Fading Firmament", "sub": "The Emptied Quarter",
                              "radius": 8, "count": 1, "label": "Walk the Emptied Quarter"},
                             {"type": "kill", "target": "Grey Courier", "count": 1, "zone": "The Fading Firmament",
                              "label": "Put down the grey courier on the Firmament"},
                             {"type": "dialogue", "topics": ["the_rolls", "the_reader", "the_last_postmark"],
                              "label": "Ask Clerk Ivette Rane about the rolls"}],
                 topics={
                     "the_rolls": T(
                         "What are the rolls?",
                         "The names of everyone still living on the Firmament, copied fresh each month so nothing ever "
                         "looks crossed out. When I was a girl it took three books, and now it takes two pages. The dead "
                         "go into the back of the book, in a separate column. That column is very long now."),
                     "the_reader": T(
                         "Has anyone been reading them?",
                         "Something grey, at night, when the lamp's low. I thought it was one of the Emptied Quarter's "
                         "ghosts at first, because we have a great many of those. But ghosts don't turn pages, and this "
                         "one turned the back pages, the dead column, slowly, one name at a time, and its lips moved. "
                         "When I stood up it was gone, and there was grey dust on the book."),
                     "the_last_postmark": T(
                         "Did it leave anything behind?",
                         "This morning there was a postmark inked on the inside of the cover, in a hand that wasn't "
                         "mine, and I've copied it out for you exactly. It says Brill, and a date. The date is three "
                         "days from now. I don't know what Brill is, but if somebody you love is there, you should go."),
                 },
                 accept=("The skiffs out of Everlook's tower fly up to the sky when the weather's kind. Take a coat, "
                         "the Firmament's colder than here, and it's a sadder sort of cold."),
                 done=("Take my copy of the postmark and go, please, go now. Whatever it is, it's finished collecting. "
                       "It's going to deliver.")),
            dict(id="wc_rts_warning", title="Three Days From Now", giver="ll_tf_clerk", turn_in="br_tf_grave_visitor",
                 zone="Lastlight", level=58, grant=["wc_rts_warning"],
                 desc=("Something grey with a satchel has been reading the dead column of Lastlight's rolls by night, "
                       "and this morning it left a postmark inked inside the book's cover: Brill, and a date three days "
                       "away. Clerk Ivette Rane has copied it out for you exactly. Every letter to Rowena Ash came closer "
                       "than the last, and now the postmark is her own town. Whatever has been collecting Elias Ash's "
                       "words is coming to deliver them in person. Get back to Brill before it does."),
                 objectives=[{"type": "deliver", "target": "wc_rts_warning", "count": 1,
                              "label": "Take Ivette's copy of the postmark to Rowena Ash in Brill"}],
                 accept=("I'll keep the lamp up all night, every night, until I hear from you. Whatever you find, write "
                         "and tell me. I'd like to put something in the rolls that isn't sad."),
                 done=("Three days, and today's the third. I've been sitting here since noon, and I'll be sitting here "
                       "when it comes. I'm not afraid of it, I'm dead already. But it isn't going to stand on his grave "
                       "and read his words to me in the wrong voice.")),
            dict(id="wc_rts_postman", title="The Postman", giver="br_tf_grave_visitor",
                 turn_in="br_tf_grave_visitor", zone="Brill", level=58,
                 desc=("Tonight's the night on the postmark, and the thing that has been collecting Elias Ash's words is "
                       "coming to Brill to deliver them. It isn't a courier any more. Clerk Barnaby says the Dark Lady's "
                       "deathguards have seen a tall grey figure on the Tirisfal roads at dusk, walking toward Brill, "
                       "with a satchel so full it drags. It's far too strong for anything that should be walking those "
                       "fields. Find it in the Tirisfal Glades before it reaches the graveyard, and stop it. Rowena isn't "
                       "leaving the grave."),
                 objectives=[{"type": "kill", "target": "The Postman", "count": 1, "zone": "Eastern Tirisfal",
                              "label": "Stop the Postman in the Tirisfal Glades before he reaches Brill"}],
                 accept=("Go out into the fields, and keep the letters on you, because they're what it follows. I'll be "
                         "here with Elias. If it gets past you, I'll be the last thing it delivers to."),
                 done=("You're back, and the letters are back, and there's grey dust all over your coat. Did it say "
                       "anything? No, don't tell me, I don't want its voice in my head. What's that in your hand? That's "
                       "not grey paper. That's his paper, that's our paper, from the drawer by the bed.")),
            dict(id="wc_rts_last_letter", title="The Last Letter", giver="br_tf_grave_visitor",
                 turn_in="br_tf_grave_visitor", zone="Brill", level=58,
                 desc=("At the bottom of the Postman's satchel, under thirty-one grey letters' worth of shroud linen and "
                       "grave dirt, there was one letter on ordinary paper. It's from the drawer by Rowena Ash's bed, "
                       "and it's in Elias's hand, and it's nine years old. He wrote it the night he knew he wasn't going "
                       "to rise, and he never got to give it to her. The Postman found it, and learned his hand from it, "
                       "and kept it. Rowena has read it once. Sit with her while she decides what to do."),
                 objectives=[{"type": "dialogue", "topics": ["the_letter", "wena", "the_rest"],
                              "label": "Sit with Rowena while she reads Elias's real letter"}],
                 topics={
                     "the_letter": T(
                         "What does it say?",
                         "It says the grain sack was his fault and he's sorry, and that the good knife is under the third "
                         "floorboard, and that I should marry the cooper if the cooper asks, because the cooper's a decent "
                         "man and doesn't snore. It's the most sensible thing he ever wrote. It's also the only thing he "
                         "ever wrote, apart from his will. He hated writing."),
                     "wena": T(
                         "Does he call you Ro?",
                         "He calls me Wena, every time, all the way down the page. I read it out loud to the stone, the "
                         "whole thing, and I swear the grass moved. That's the wind, I know. I'm choosing to think it "
                         "wasn't."),
                     "the_rest": T(
                         "What will you do with the grey letters?",
                         "Burn them, here, on the path, with a bit of pyre tallow from Deadwind so they go back where they "
                         "came from. Then I'll put this one in the ground with him, where it belongs, under the stone. And "
                         "then I'm going to go and find out whether that cooper's still in Brill, because Elias said so, "
                         "and I've never once done what he told me. I think he'd find that very funny."),
                 },
                 accept=("Sit on the grass, not the stone. I want to read it again with somebody next to me, and then I "
                         "want to tell you what I'm going to do."),
                 done=("There, they're burning, and they're burning grey, and the smoke's going straight up for once. "
                       "Take these, they were Elias's, or they're things I bought him that he never wore. He'd want them "
                       "used. And if you see a grey man with a satchel ever again, don't read what he gives you."),
                 rewards=[
                     dict(slot="back", kind="armor", type=None, ident="shadow", name="Shroud-Linen Cloak",
                          icon="gear_inv_misc_cape_06",
                          flavour="A long grey cloak woven from linen that was never made into letters. It's cold to "
                                  "the touch, and it stays cold."),
                     dict(slot="hands", kind="armor", type="leather", ident="rogue_crit", name="Grave-Dirt Gloves",
                          icon="gear_inv_gauntlets_20",
                          flavour="Soft gloves stained to the wrist with Brill's grave dirt. Rowena Ash wore them to "
                                  "bury her husband, and she says she won't need them again."),
                     dict(slot="ring", kind="armor", type=None, ident="healer", name="Wena's Ring",
                          icon="gear_inv_jewelry_ring_16",
                          flavour="A plain ring a cart-mender bought for his wife and lost the week of the wedding. It "
                                  "was under the third floorboard, with the good knife."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE RELEASE (55-58), uplifting: the West Steppes, Kargath and the Badlands buttes, the Celestial Expanse, the
    # Aspen Wilderness, and back. Aigerim's golden eagle has hunted with her for twelve years. By the eagle hunters' old
    # custom, a spring comes when you take her up a mountain, leave her a fat sheep and let her go to find a mate. Every
    # mountain near the Banners is on fire. The Badlands buttes are too near the black drakes, the sky isn't her
    # country, and the Rocky Mountains that came through as the Aspen Wilderness are golden eagle country, with a widowed
    # male calling alone on Blackneedle Rise. You carry a hooded eagle across the world in a basket.
    # =================================================================================================================
    CHAINS["the_release"] = dict(
        title=("{name}, Who Carried the Eagle", "Earned carrying Aigerim's eagle to the mountains and letting her go."),
        people=[],
        creatures={
            "Scar Brood-Drake": dict(template="beast_large", level=(55, 56), kit="scorch_drake", sprite="black_drake",
                                     zones=["Badlands North"], subs=["The Buttes"], chance=0.35),
            "Old Clawback": dict(template="beast_fast", level=(56, 56), kit="ridge_cougar", sprite="st_cougar",
                                 zones=["The Aspen Wilderness"], subs=["Blackneedle Rise"], chance=0.4, boss=True,
                                 mult=1.8),
        },
        items={
            "wc_rel_map": (
                "Sani's Map of the Eyrie",
                "A tauren hunter's map on a scrap of elk hide, with Blackneedle Rise drawn as a row of sharp marks and "
                "a single feather drawn above the highest of them."),
            "wc_rel_basket": (
                "A Hooded Eagle in a Basket",
                "A wicker travelling basket lined with felt, and in it a golden eagle in a tooled leather hood, sitting "
                "very still and very heavy. She shifts her feet when you walk and grips the perch when you stop."),
        },
        fights={
            "wc_rel_last_hunt": dict(
                zone="The West Steppes", sub="The Golden Edge", level=57, scales=False,
                waves=[["Golden Edge Wolf", "Golden Edge Wolf"],
                       ["Grassland Kite", "Golden Edge Wolf", "Grassland Kite"],
                       ["Golden Edge Wolf", "Golden Edge Wolf", "Golden Edge Wolf"]],
                intro=("Aigerim rides out onto the Golden Edge at first light with the eagle on her fist, and you ride "
                       "beside her. She pulls the hood and the eagle goes up in three beats, higher than you'd believe, "
                       "a speck, and then she stoops. A wolf breaks from the grass, and then the whole pack does."),
                between=["The eagle is on the first wolf before it's taken four strides, and the pack turns on you "
                         "instead. Kites come in low over the grass for whatever's left.",
                         "The pack's old leader comes out of the long grass, grey to the muzzle, and he's brought every "
                         "wolf he has."],
                won=("The Golden Edge is quiet, and the eagle comes down to Aigerim's fist out of an empty sky and "
                     "sits there, breathing hard and very pleased with herself. Aigerim doesn't say anything for a long "
                     "time. Then she says it was a good last hunt, and that her grandfather would have been jealous."),
                where="the Golden Edge"),
        },
        quests=[
            dict(id="wc_rel_spring", title="The Twelfth Spring", giver="ws_kurgan_keeper", turn_in="ws_aigerim",
                 zone="The West Steppes", level=55, requires=["bsq_the_burners", "bdq_ashvex"],
                 desc=("Aigerim's golden eagle has hunted with her for twelve years, which is a long life for a hunting "
                       "eagle and a longer partnership. Grandmother Zhanar says it's time, by the old custom, and Aigerim "
                       "knows it and hasn't said so. When an eagle hunter's bird has given her years, you take her up a "
                       "mountain in spring, leave her a fat sheep and let her go to find a mate. Every mountain near the "
                       "Banners is burning. Go and sit with Aigerim, and let her tell you."),
                 objectives=[{"type": "dialogue", "topics": ["the_eagle", "the_custom", "the_mountains"],
                              "label": "Sit with Aigerim and her eagle"}],
                 topics={
                     "the_eagle": T(
                         "Tell me about your eagle.",
                         "I took her from the nest as an eyas when I was nineteen, from a cliff in the Altai my "
                         "grandfather showed me. Twelve winters she's flown from my fist, foxes and hares and once a wolf "
                         "that should have been too big for her. She came through the Integration on my arm, hooded, and "
                         "never moved. She's the bravest thing I own, and I don't own her at all."),
                     "the_custom": T(
                         "What's the custom?",
                         "When she's given you her best years, you give her the rest. In spring you ride her up into the "
                         "mountains, you leave a sheep on a high rock so she won't go hungry the first days, you take off "
                         "the hood and you say the words. Then you ride home without looking back. My grandfather let "
                         "four go, and he cried every time, and he said a hunter who doesn't cry has kept a slave."),
                     "the_mountains": T(
                         "Why haven't you done it yet?",
                         "Because every mountain I can see is on fire. The black dragonflight hunts the high rocks here, "
                         "and their whelps would tear her out of the sky before she found a mate. She needs eagle country, "
                         "cold and high and full of marmots, with no dragons. I don't know where to find that any more. The "
                         "world got bigger and I stayed on my horse."),
                 },
                 accept=("She's on the perch by Aigerim's ger, with her hood on. Aigerim's sitting next to her doing "
                         "nothing, which she never does. Go and sit with them both."),
                 done=("Daulet rides further than any of us. He says the wyvern riders at Kargath fly over every rock in "
                       "the Badlands, and that there are buttes there taller than any kurgan. Go and ask them, please. I "
                       "can't leave the Banners, and I'm not ready to look.")),
            dict(id="wc_rel_buttes", title="The Badlands Buttes", giver="ws_burn_rider", turn_in="kg_wind_rider",
                 zone="The West Steppes", level=55,
                 desc=("Rider Daulet rides the burn line every day, and he's ridden further than that, east into the "
                       "Badlands where the rock stands up in towers. He thinks the buttes past Kargath might be high "
                       "enough and empty enough for Aigerim's eagle. The wyvern riders at Kargath fly over every one of "
                       "them. Wind Rider Kesh will know whether anything else is nesting up there. Ride to Kargath and ask "
                       "her about the buttes."),
                 objectives=[{"type": "dialogue", "topics": ["the_buttes", "the_eagles", "the_drakes"],
                              "label": "Ask Wind Rider Kesh about the Badlands buttes"}],
                 topics={
                     "the_buttes": T(
                         "What are the buttes like?",
                         "Tall, flat on top and red all the way down, and nothing climbs them but lizards and goblins "
                         "with something to prove. From the air they look like the stumps of trees a giant cut down. "
                         "There's good hunting at the foot of them, hares and rock rats and the odd young basilisk. An "
                         "eagle could do worse."),
                     "the_eagles": T(
                         "Are there eagles there already?",
                         "There were, the first winter, a big brown pair on the tallest butte. My wyvern used to race "
                         "them. They've gone now, and so have their eggs, and I know what took them because I've seen it "
                         "circling. The Scar's dragons aren't done with us just because Ashvex is."),
                     "the_drakes": T(
                         "What took them?",
                         "Brood-drakes out of the Scar, young black ones, coming up to the buttes to learn to hunt. "
                         "They're not on the cliffs every day, only when something's worth hunting. A new eagle would be "
                         "worth hunting, believe me. If you want to see for yourself, go up and stand on the buttes, and "
                         "they'll come to you."),
                 },
                 accept=("Kargath's south-east across the Badlands from the Steppes. Kesh is on the Wyvern Ledge, and "
                         "she'll be in a bad mood, because she always is."),
                 done=("I don't like saying no to the Banners, they've been good neighbours. But I'd like you to look "
                       "before I say it. Go up on the buttes and stand where an eagle would nest, and see what comes.")),
            dict(id="wc_rel_drakes", title="What Comes to the Buttes", giver="kg_wind_rider", turn_in="kg_dr_ayer",
                 zone="Kargath", level=56,
                 desc=("Wind Rider Kesh thinks the Badlands buttes are no place for Aigerim's eagle, because the Scar's "
                       "young brood-drakes come up to hunt them whenever there's something worth hunting. She'd rather "
                       "you saw it for yourself than took her word for it. Go up onto the buttes north of Kargath and stand "
                       "where an eagle would nest. If brood-drakes come, put them down. Dr. Lena Ayer has been mapping "
                       "the buttes' rock, and she'll want to hear what you saw."),
                 objectives=[{"type": "explore", "target": "Badlands North", "sub": "The Buttes", "radius": 8,
                              "count": 1, "label": "Stand on the buttes where an eagle would nest"},
                             {"type": "kill", "target": "Scar Brood-Drake", "count": 3, "zone": "Badlands North",
                              "label": "Put down the brood-drakes that come to the buttes"}],
                 accept=("Watch the south. They come up out of the Scar low, along the washes, and they only climb when "
                         "they're close. By the time you see them, they've seen you."),
                 done=("Three of them, in one afternoon, coming to see what you were. Kesh is right, I'm sorry to say. An "
                       "eagle on those buttes would last a week. But I'll tell you something, as a geologist, that "
                       "nobody else in Kargath would think of.")),
            dict(id="wc_rel_sky", title="Eagles in the Sky", giver="kg_dr_ayer", turn_in="ce_whale_watcher",
                 zone="Kargath", level=56,
                 desc=("Dr. Lena Ayer mapped rock in Moab for twenty years, and she has a geologist's way of thinking "
                       "about places that came through the Integration. If the Altai didn't come through, she says, maybe "
                       "somewhere higher did. The sky islands above Caelora are higher than any mountain, and an Earthborn "
                       "biologist named Ana Kealoha counts the animals there for a living. Lena thinks it's worth asking. "
                       "Go up to the Celestial Expanse and find Dr. Kealoha at the Whale Shallows."),
                 objectives=[{"type": "dialogue", "topics": ["the_birds", "the_hawks", "not_her_country"],
                              "label": "Ask Dr. Ana Kealoha about eagles in the sky"}],
                 topics={
                     "the_birds": T(
                         "What birds live up here?",
                         "Gale hawks, mostly, and they're magnificent, and they're vicious, and they hunt in gangs. There "
                         "are things up here bigger than eagles that I don't have names for yet, and a few that are "
                         "probably mine to name, which is the most exciting thing that's happened to me since Maui. But "
                         "nothing I'd call an eagle. Nothing that hunts alone."),
                     "the_hawks": T(
                         "Would the gale hawks leave her alone?",
                         "No, and that's being kind. A gale hawk gang will take on anything that flies through their sky, "
                         "and they work together. An eagle is stronger than any one of them and weaker than six. She'd "
                         "spend every day fighting, and a bird that fights every day doesn't lay eggs."),
                     "not_her_country": T(
                         "So the sky is no good for her?",
                         "It's not her country, and that's the real answer. A golden eagle wants cold rock and long "
                         "winters and marmots, and up here there's no ground to hunt on, only cloud. If you want eagle "
                         "country, you want the Rockies, I'd have said, back home. And the Earthborn up here keep telling "
                         "me the Rockies are on the ground now, south of the Barrens, aspen and all."),
                 },
                 accept=("Lena wrote to me, which was kind, she says you've got an eagle problem. The whales are "
                         "calving this week, so talk to me while I count."),
                 done=("Go and ask in the Aspen Wilderness, that's what they call it now. I've had two Earthborn from "
                       "Colorado up here this year, and both of them cried when I said it. If anybody knows where the "
                       "eagles are, it's whoever hunts that mountain.")),
            dict(id="wc_rel_aspen", title="Eagle Country", giver="ce_whale_watcher", turn_in="asp_camp_hunter",
                 zone="The Celestial Expanse", level=56,
                 desc=("Dr. Ana Kealoha says what Aigerim's eagle needs is the Rockies: cold rock, long winters and "
                       "marmots. The Rockies came through the Integration and lie over Thousand Needles now, and the tauren "
                       "call them the Aspen Wilderness. Hunter Sani Quietstep hunts elk on that mountain and knows every "
                       "cliff on it. If there are golden eagles nesting anywhere on the new mountain, she'll have seen "
                       "them. Go down to the Aspen Wilderness and ask her."),
                 objectives=[{"type": "dialogue", "topics": ["the_eagles", "the_male", "the_cliff"],
                              "label": "Ask Hunter Sani Quietstep about eagles on the mountain"}],
                 topics={
                     "the_eagles": T(
                         "Are there eagles on this mountain?",
                         "Golden ones, big as a kodo calf with their wings out, nesting on the high cliffs above the "
                         "timber. They came through with the mountain, I think, because nobody on the plain ever saw one "
                         "before. They hunt the marmots on the rock fields and the hares in the meadow. I watch them the "
                         "way I watch the elk, for the pleasure of it."),
                     "the_male": T(
                         "Is there room for one more?",
                         "There's a male on Blackneedle Rise who lost his mate two springs ago. He calls every morning, "
                         "one long whistle and then nothing, and nobody answers. Last spring he built the nest up again "
                         "anyway, alone, stick by stick. I've stopped watching him, because it's too sad to watch."),
                     "the_cliff": T(
                         "What took his mate?",
                         "A cougar the trappers call Old Clawback, an old tom with one ear gone, who's learned to climb "
                         "where no cat should climb. He takes eggs and he takes nestlings, and two springs ago he took the "
                         "female off her eggs in the night. If you bring a new bird to that rise, he'll come for her too. "
                         "He only comes when there's something on the cliff worth taking."),
                 },
                 accept=("The skiffs go down the World Tree and the zeppelins cross to Kalimdor. The Aspen Wilderness is "
                         "the mountain north of Freewind Post, and Sani hunts the meadows below the rise."),
                 done=("An eagle from the other side of the world, for an eagle who lost his mate. If my grandmother "
                       "heard this story she'd say the mountain was waiting for it. But nothing's going on that rise until "
                       "Old Clawback is dead.")),
            dict(id="wc_rel_clawback", title="Old Clawback", giver="asp_camp_hunter", turn_in="asp_camp_hunter",
                 zone="The Aspen Wilderness", level=57,
                 desc=("Old Clawback is a one-eared tom cougar who climbs where no cat should climb, and two springs ago "
                       "he took a golden eagle off her eggs on Blackneedle Rise. Her mate still calls every morning. "
                       "Hunter Sani Quietstep won't let Aigerim's eagle anywhere near that rise while the cat's alive, and "
                       "she's right. He only comes onto the cliff when there's something there worth taking. Go up on "
                       "Blackneedle Rise and give him a reason."),
                 objectives=[{"type": "explore", "target": "The Aspen Wilderness", "sub": "Blackneedle Rise",
                              "radius": 8, "count": 1, "label": "Climb onto Blackneedle Rise below the eyrie"},
                             {"type": "kill", "target": "Old Clawback", "count": 1, "zone": "The Aspen Wilderness",
                              "label": "Kill Old Clawback on Blackneedle Rise"}],
                 accept=("Go up at dusk and make a lot of noise near the nest, like something that's hurt. He'll come, he always does. "
                         "He comes from above, never below, so keep your back to the rock."),
                 done=("Old Clawback, with the one ear. I'll take his hide and lay it at the foot of the rise, so the "
                       "other cats know. The male was calling while you climbed down, did you hear him? He's called every "
                       "morning for two years, and he's never called at dusk before.")),
            dict(id="wc_rel_map", title="A Map on Elk Hide", giver="asp_camp_hunter", turn_in="ws_aigerim",
                 zone="The Aspen Wilderness", level=57, grant=["wc_rel_map"],
                 desc=("Old Clawback is dead, Blackneedle Rise is safe, and a widowed golden eagle is calling from an "
                       "empty nest at the top of it. Hunter Sani Quietstep has drawn the rise on a scrap of elk hide, with "
                       "the eyrie marked by a single feather, so Aigerim will know where she's taking her bird. Sani would "
                       "like to meet Aigerim one day and talk about hunting. Today, the map is enough. Carry it back to the "
                       "Burning Steppes."),
                 objectives=[{"type": "deliver", "target": "wc_rel_map", "count": 1,
                              "label": "Take Sani's map to Aigerim in the West Steppes"}],
                 accept=("Tell her the marmots are fat this year, and the snow stays on the rise until midsummer. Tell "
                         "her the male builds a good nest, for a widower. She'll want to know that, I think."),
                 done=("A widower with a good nest. Grandmother says that's how I'll know the place, because the mountain "
                       "will already have somebody waiting. Before she goes, I want to give her one more hunt, a proper "
                       "one, out on the Golden Edge, with you riding beside us.")),
            dict(id="wc_rel_hunt", title="The Last Hunt", giver="ws_banners_shaman", turn_in="ws_aigerim",
                 zone="The West Steppes", level=57,
                 desc=("Before Aigerim's eagle goes to her mountain, Aigerim wants her to have one more hunt on the Golden "
                       "Edge, a proper one, with the Banners watching from the ridge. Shaman Enkhjin has tied a blue scarf "
                       "to the cairn and asked the sky for wolves, and the sky, she says, was listening. The pack on the "
                       "Golden Edge is the biggest on the steppe. Ride out beside Aigerim at first light. The eagle will "
                       "take the first one, and the rest are yours."),
                 objectives=[{"type": "fight", "target": "wc_rel_last_hunt", "count": 1,
                              "label": "Ride out beside Aigerim for the last hunt on the Golden Edge"}],
                 accept=("Don't watch the eagle when she stoops, watch the wolves. Everybody watches the eagle the first "
                         "time, and the wolves know it."),
                 done=("That was a hunt they'll talk about in the Banners for twenty years, and she knows it. Look at "
                       "her, she's preening. Grandmother is packing the basket. I can't take her, I can't leave the "
                       "Banners, not with the fire where it is. You'll have to carry her.")),
            dict(id="wc_rel_basket", title="A Hooded Eagle in a Basket", giver="ws_kurgan_keeper",
                 turn_in="asp_camp_hunter", zone="The West Steppes", level=58, grant=["wc_rel_basket"],
                 desc=("Grandmother Zhanar has lined a wicker basket with felt, and in it sits Aigerim's golden eagle in "
                       "her tooled leather hood, still and heavy and quite calm. Aigerim can't leave the Banners with the "
                       "burn line where it is, and so, by a custom that has never quite had to deal with three continents, "
                       "a friend carries the bird. The eagle goes to the Aspen Wilderness, to Blackneedle Rise, where a "
                       "widower is waiting. Carry her there. Don't take the hood off until the top."),
                 objectives=[{"type": "deliver", "target": "wc_rel_basket", "count": 1,
                              "label": "Carry Aigerim's eagle to Hunter Sani Quietstep in the Aspen Wilderness"}],
                 accept=("Talk to her on the road, she likes a voice. Aigerim sings to her, but Aigerim sings very badly, "
                         "so anything you do will be an improvement. And she'll want the sheep at the top, so don't eat "
                         "it."),
                 done=("She's beautiful, oh, look at her, she's bigger than the male. I've had a sheep on the high rock "
                       "since yesterday, the fattest in the herders' pens at Freewind. Come up with me. It's your hood "
                       "to take off.")),
            dict(id="wc_rel_release", title="The Release", giver="asp_camp_hunter", turn_in="asp_camp_hunter",
                 zone="The Aspen Wilderness", level=58,
                 desc=("At the top of Blackneedle Rise, in a wind that smells of snow and aspen, there's a fat sheep on a "
                       "flat rock and a widowed golden eagle watching it from his nest. Aigerim's eagle sits on your fist "
                       "in her hood, feeling the wind through the leather. Aigerim told you the words before you left the "
                       "steppe, and made you say them back to her three times. Hunter Sani Quietstep is standing well back, "
                       "with her hands over her mouth. Take off the hood."),
                 objectives=[{"type": "dialogue", "topics": ["the_hood", "the_words", "the_answer"],
                              "label": "Take off the hood and let her go"}],
                 topics={
                     "the_hood": T(
                         "Take off the hood.",
                         "The eagle blinks in the light and looks at you, once, the way she looked at Aigerim every morning "
                         "for twelve years. Then she looks past you, at the mountain. She grips your glove so hard that "
                         "you feel it through the leather. And then she sees the male on the nest, and her grip changes."),
                     "the_words": T(
                         "Say Aigerim's words.",
                         "You say them the way Aigerim taught you, in Kazakh, badly, with the wind taking half of them: go, "
                         "my sister, the sky is yours, find your mate and raise your young and never come back to my fist. "
                         "Sani is crying. The eagle doesn't move. Then she goes, three beats and gone, and your arm is "
                         "light and empty."),
                     "the_answer": T(
                         "Watch the sky.",
                         "She circles once over the rise, very high, a speck. The male on the nest calls his one long "
                         "whistle that nobody has answered in two years, and this time she answers him. Then there are two "
                         "specks, circling together over Blackneedle Rise, getting smaller, until you can't tell which one "
                         "you carried. You stand there until your arm stops remembering her weight."),
                 },
                 accept=("Go on, take it off. Don't look back at me, I'm a mess. Look at her, and then look at the sky."),
                 done=("Two years he called, and she answered the first time. I'm going to write to Aigerim tonight and "
                       "tell her every word, and I'm going to tell her you said hers properly, which isn't true, and she'll "
                       "know it isn't, and she'll love you for it. Take these with you, they're from the Banners, and from me, and "
                       "I think from the mountain as well."),
                 rewards=[
                     dict(slot="bow", kind="weapon", type="bow", ident="hunter", name="Berkutchi's Longbow",
                          icon="gear_inv_weapon_bow_06",
                          flavour="A horn and birch bow strung with eagle-hunters' sinew, made by the Nine Banners for a "
                                  "friend who carried a bird across the world and didn't look back."),
                     dict(slot="hands", kind="armor", type="leather", ident="feral", name="The Eagle-Hunter's Glove",
                          icon="gear_inv_gauntlets_21",
                          flavour="A thick leather gauntlet scarred by twelve years of talons. The marks of her grip are "
                                  "still in it, and they'll never come out."),
                     dict(slot="back", kind="armor", type=None, ident="spirit_healer", name="Blue Scarf of the Cairn",
                          icon="gear_inv_misc_cape_16",
                          flavour="A long blue scarf of the kind the Banners tie to the cairn each morning to ask the sky "
                                  "for something. This one was tied there the morning she flew."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE WORST TREASURE MAP IN THE WORLD (55-57), comedy: Tanaris, Steamwheedle Port, Tempest Isle, the Anchorfields,
    # and Booty Bay. Captain Three-Fingers Moll buried her hoard before the Integration, and the only one who knew where
    # was her first mate, Admiral Squawks, a seagull who believes with his whole heart that he is a parrot. He drew the map
    # himself, with his feet. Every dig turns up junk and a worse clue, a gull follows you across three continents
    # heckling, and the treasure turns out to belong, by law, to the bird.
    # =================================================================================================================
    CHAINS["the_worst_map"] = dict(
        title=("{name} the Gullible", "Earned following a map drawn by a seagull across three continents."),
        people=[],
        creatures={
            "Admiral Squawks": dict(template="beast_fast", level=(57, 57), kit="stormcrest_gull",
                                    sprite="wc_admiral_squawks", zones=["Booty Bay"], subs=None, chance=0.05,
                                    boss=True, mult=1.6),
        },
        items={
            "wc_tm_map": (
                "A Map Drawn by a Bird",
                "A treasure map on a stained square of sailcloth, drawn in squid ink by something with webbed feet. "
                "There are eleven X's on it, a drawing of the sun looking angry, and what is either a palm tree or a "
                "very frightened goblin."),
            "wc_tm_note": (
                "The Third Chest's Note",
                "A note from the chest on the balloon, in a bird's careful footprints, that says BAK WER U STARTID. "
                "Underneath is a drawing of Booty Bay, and a gull, smiling."),
        },
        fights={
            "wc_tm_squawks": dict(
                zone="Booty Bay", sub="The Harbour Ring", level=57, scales=False,
                waves=[["Stormcrest Gull", "Stormcrest Gull"],
                       ["Admiral Squawks", "Stormcrest Gull"],
                       ["Admiral Squawks", "Stormcrest Gull", "Stormcrest Gull"]],
                intro=("Admiral Squawks is standing on the harbour ring's highest piling with his chest out and a "
                       "goblin's thimble on his head like a hat. When he sees you he screams the only word he knows, "
                       "which is a very rude one, and the gulls of Booty Bay come down on you like a squall."),
                between=["The gulls scatter, and the Admiral drops off his piling and comes at you himself, beak "
                         "first, still screaming the word.",
                         "He retreats to the piling, calls his whole crew down again and comes back in for one last "
                         "pass, with his thimble crooked and his dignity intact."],
                won=("The Admiral gives up all at once, the way gulls do, and stands on a barrel looking at you as if "
                     "none of this ever happened. Then he hops along the harbour rail to the Baron's balcony, taps the "
                     "rail three times with his beak and looks back at you, waiting."),
                where="the harbour ring at Booty Bay"),
        },
        quests=[
            dict(id="wc_tm_map", title="A Map Drawn by a Bird", giver="item:wc_tm_map",
                 turn_in="bootybay_quay_bookie", zone="Northern Tanaris", level=55,
                 requires=["tan_cove_vaile", "tmp_the_wreck_captain"],
                 starter=dict(item="wc_tm_map", drops={"Drownbell Deckhand": 0.07, "Drownbell Powdermonkey": 0.05}),
                 desc=("The deckhand was carrying it folded in his hat, which is where pirates keep the things they "
                       "can't read. It's a treasure map, without a doubt, with eleven X's on it, a sun with an angry face and "
                       "something that's either a palm tree or a goblin having a very bad day. It's drawn in squid ink, "
                       "and every line of it's made of tiny webbed footprints. In the corner it's signed with a feather "
                       "and the words ADMIRL SKWAWKS. Booty Bay has a bookmaker called Lucky Fen who'll take a bet on "
                       "anything, and he'll know who that is."),
                 objectives=[{"type": "deliver", "target": "wc_tm_map", "count": 1,
                              "label": "Show the map to Lucky Fen at Booty Bay"}],
                 accept=("You count the X's again and there are still eleven. One of them has a smaller X inside it, "
                         "which seems important. Lucky Fen takes bets on the Booty Bay quay."),
                 done=("Oh, no, oh, that's Squawks's work, I'd know those feet anywhere. You've got the map to Three-Fingers "
                       "Moll's hoard, and you've got it the way everybody gets it, which is too late and in the wrong "
                       "hat. Sit down on that crate, because I'm going to open a book on you.")),
            dict(id="wc_tm_odds", title="Lucky Fen Opens a Book", giver="bootybay_quay_bookie",
                 turn_in="bootybay_quay_bookie", zone="Booty Bay", level=55,
                 desc=("Lucky Fen will bet on anything on the Booty Bay quay, from the tide to the Baron's temper, and "
                       "he's just opened a book on whether you'll find Three-Fingers Moll's treasure. The odds are very long "
                       "and not in your favour. Moll was the most feared goblin captain on the coast before the "
                       "Integration, and nobody has ever found her hoard, because the only one who knew where it was is "
                       "the one who drew the map. Fen would love to explain. Ask him about the map."),
                 objectives=[{"type": "dialogue", "topics": ["the_captain", "the_admiral", "the_odds"],
                              "label": "Ask Lucky Fen about the map"}],
                 topics={
                     "the_captain": T(
                         "Who was Three-Fingers Moll?",
                         "The meanest goblin who ever sailed this coast, and she lost two fingers in a bet with a shark, "
                         "and she won the bet. She took more ships than the Bloodsail and never once paid a fee to the "
                         "Baron, and he still goes red when you mention her. She buried her hoard the week before the "
                         "world changed, and then she choked on a fishbone at her own victory dinner. Nobody in Booty Bay "
                         "has ever told that story without laughing, and nobody's ever found the hoard."),
                     "the_admiral": T(
                         "Who is Admiral Squawks?",
                         "Moll's first mate, her only friend and her most trusted officer, and he's a seagull. He thinks he's "
                         "a parrot, and Moll never had the heart to tell him, so she gave him a rank and a thimble to wear as "
                         "a hat. He's the only one who saw where she buried it, and he drew that map himself, with his feet. "
                         "He's still around, you know. He'll be watching you now."),
                     "the_odds": T(
                         "What are my odds?",
                         "Forty to one against, and that's me being generous, because I like your face. Every treasure "
                         "hunter on this coast has had a copy of that map at some point, and every one of them dug where it "
                         "said and found a boot. The book's open, and I'll take bets from anybody, including you. I'll take "
                         "bets from the gull, if he's got coin."),
                 },
                 accept=("Sit on the crate, mind the fish. I love this part, the part where somebody still thinks they "
                         "can win."),
                 done=("The angry sun is the Tanaris coast, everybody knows that, and the first X is on the Drownbell "
                       "shore. Old Mazzic at Steamwheedle Port sailed with Moll before he got sensible. Dig on the shore, "
                       "and then go and ask him, and give him my regards, and tell him he still owes me six silver.")),
            dict(id="wc_tm_boot", title="The First X", giver="bootybay_quay_bookie", turn_in="stw_old_gadgetzan",
                 zone="Booty Bay", level=55,
                 desc=("The angry sun on Admiral Squawks's map is the Tanaris coast, and the first X is on the Drownbell "
                       "Shore, where Captain Vaile Drownbell's deckhands now dig for it themselves whenever they're bored. "
                       "Lucky Fen says the first X has been dug up a hundred times, and every time it's had something in "
                       "it. Clear the deckhands off the shore first. Then dig at the X. Then take whatever you find to Old Mazzic at "
                       "Steamwheedle Port, who sailed with Moll before he got sensible."),
                 objectives=[{"type": "kill", "target": "Drownbell Deckhand", "alt_targets": ["Drownbell Powdermonkey"],
                              "count": 6, "zone": "Northern Tanaris", "label": "Clear the deckhands off the Drownbell Shore"},
                             {"type": "explore", "target": "Northern Tanaris", "sub": "The Drownbell Shore", "radius": 8,
                              "count": 1, "label": "Dig at the first X on the Drownbell Shore"},
                             {"type": "dialogue", "topics": ["the_boot", "moll", "the_clue"],
                              "label": "Ask Old Mazzic what you dug up"}],
                 topics={
                     "the_boot": T(
                         "I dug up a boot.",
                         "Of course you did, it's Moll's left boot, and everybody digs up Moll's left boot. The deckhands "
                         "put it back every time so the next idiot can find it, because it's the funniest thing on the coast. "
                         "I've dug it up myself, twice, in my younger days. Turn it over and look inside the heel."),
                     "moll": T(
                         "You sailed with Moll?",
                         "I was her cook for six years, and I didn't leave her service, I was carried out of it on a door "
                         "after she found out what was in the stew. She was a terrible person and a wonderful captain, and "
                         "she loved that gull more than any living thing. She used to read him the shipping news at night. "
                         "He'd fall asleep on her shoulder during the cargo prices."),
                     "the_clue": T(
                         "There's something written in the heel.",
                         "Squawks's feet again, you see the little webs. It says WER THE WATER IZ ON FIER, which nobody's "
                         "ever been able to read, because when Moll buried this there wasn't anywhere the water was on fire. "
                         "There is now, mind. They say the sea round Tempest Isle boils where the mountain runs into it. I'd "
                         "go there, if I were you, which thank the tides I'm not."),
                 },
                 accept=("The shore's west of the port along the coast, and the deckhands will be there, digging, "
                         "because they're always digging. They've dug that X so many times there's a pond in it now."),
                 done=("You'll want the second X, then, the one where the water's on fire, and you'll want to know that "
                       "the murlocs on Tempest Isle collect boots. Moll had two feet, as far as I know. Go on, before the "
                       "gull gets there first.")),
            dict(id="wc_tm_fire", title="Where the Water Is on Fire", giver="stw_old_gadgetzan",
                 turn_in="ts_landing_bosun", zone="Steamwheedle Port", level=56,
                 desc=("The heel of Three-Fingers Moll's left boot says WER THE WATER IZ ON FIER, in a seagull's "
                       "footprints. When Moll buried her hoard there was nowhere on the coast like that, and now there is: "
                       "the sea round Tempest Isle boils where the mountain runs into it. Old Mazzic says the murlocs on "
                       "the Tempest Shallows collect boots, and Moll had two feet. Go to the Shallows, take the second boot "
                       "back off the murlocs and dig where the steam comes up. Bosun Grekka at Ashclaim Landing will tell "
                       "you whether the gull's been seen."),
                 objectives=[{"type": "kill", "target": "Wreckpicker Murloc", "count": 6, "zone": "Tempest Shallows",
                              "label": "Take Moll's right boot back off the Wreckpicker murlocs"},
                             {"type": "explore", "target": "Tempest Shallows", "sub": "The Scoured Slope", "radius": 8,
                              "count": 1, "label": "Dig where the water steams on the Scoured Slope"}],
                 accept=("Watch your own boots on the slope, the ground's hot. And if you see a gull with a thimble on "
                         "his head, don't feed him, it only encourages him."),
                 done=("Moll's right boot? I've had a murloc in my jetty for a month trying to sell me a boot. And a gull "
                       "with a thimble on his head has been sitting on my mooring post all week, laughing at me. I didn't "
                       "know gulls could laugh. What was in the hole?")),
            dict(id="wc_tm_balloon", title="Higher Than a Gull Should Go", giver="ts_landing_bosun",
                 turn_in="af_skiffmaster", zone="Tempest Shallows", level=56,
                 desc=("Under the steam on the Scoured Slope there was a hole, and in the hole there was a rope, and the "
                       "rope went straight up. Bosun Grekka has worked it out, and she can't stop laughing. Moll tied her "
                       "third chest to a goblin weather balloon so nobody could dig it up, and the balloon got loose in the "
                       "Integration and went somewhere very high. The skiffmen say there's a chest snagged on the Listing "
                       "Isle in the Anchorfields, up in the sky, with a balloon on it and hawks nesting in it. Go up and "
                       "get it."),
                 objectives=[{"type": "kill", "target": "Carrion Gale Hawk", "count": 5, "zone": "The Anchorfields",
                              "label": "Clear the gale hawks nesting in Moll's chest"},
                             {"type": "explore", "target": "The Anchorfields", "sub": "The Listing Isle", "radius": 8,
                              "count": 1, "label": "Find the chest snagged on the Listing Isle"}],
                 accept=("A balloon, she tied it to a balloon, that's the most goblin thing I've ever heard and I've met "
                         "the Baron. Skiffmaster Jorun Kell at Keelstone will know the Listing Isle. Bring me back a hawk "
                         "feather, I've got a bet on with Fen."),
                 done=("That's the chest off the Listing Isle, it's been hanging there for three years with a goblin "
                       "balloon on it and nobody would touch it, because the hawks. What's in it, then, buttons? It's a "
                       "chest full of brass buttons, and a note.")),
            dict(id="wc_tm_note", title="Back Where You Started", giver="af_skiffmaster",
                 turn_in="bootybay_quay_bookie", zone="The Anchorfields", level=56, grant=["wc_tm_note"],
                 desc=("Three-Fingers Moll's third chest, three years on a balloon at the top of the sky, held a great "
                       "many brass buttons and one note in a seagull's footprints. It says BAK WER U STARTID, with a "
                       "drawing of Booty Bay and a gull, smiling. Skiffmaster Jorun Kell says a gull with a thimble on its "
                       "head rode his skiff all the way up and all the way back, sitting on the prow, and wouldn't get off. "
                       "Take the note back to Lucky Fen. The buttons, he says, you can keep."),
                 objectives=[{"type": "deliver", "target": "wc_tm_note", "count": 1,
                              "label": "Take the note back to Lucky Fen at Booty Bay"}],
                 accept=("The gull got off my skiff at the bottom of the tree and flew south, towards the sea, very fast, "
                         "like somebody who'd remembered an appointment. I'd hurry, if I were you."),
                 done=("Back where you started. Back where you started! Do you know how many treasure hunters have read "
                       "that note? None, because none of them got this far, and the gull knew the whole time. The odds "
                       "just moved, and I don't like the way they moved.")),
            dict(id="wc_tm_book", title="The Odds Have Moved", giver="bootybay_quay_bookie",
                 turn_in="bootybay_quay_bookie", zone="Booty Bay", level=57,
                 desc=("Admiral Squawks's map has taken you from Tanaris to Tempest Isle to the top of the sky and back to "
                       "Booty Bay, where you started, exactly as the note said. Lucky Fen has been watching the betting book "
                       "all week, and somebody has been placing very large bets on you finding the hoard, through an agent, "
                       "anonymously. Fen thinks he knows who. He also thinks the Admiral is sitting on the harbour ring right "
                       "now, wearing a thimble. Ask Fen what he's worked out."),
                 objectives=[{"type": "dialogue", "topics": ["the_book", "the_agent", "the_admiral_now"],
                              "label": "Ask Lucky Fen what he's worked out"}],
                 topics={
                     "the_book": T(
                         "Who's betting on me?",
                         "Half of Booty Bay, against you, and one punter for you, a very large sum, all of it in old Southsea "
                         "gold that nobody's spent since before the Integration. Old gold with a three-fingered handprint "
                         "stamped on every coin. I've only ever seen those coins once, in Moll's own purse. I nearly fainted "
                         "into my own ledger."),
                     "the_agent": T(
                         "Who's placing the bets?",
                         "Velvet Pike, the smuggler, who says she isn't here and that I didn't see her. She brings the bets "
                         "in a sack and she won't say who they're from. But the sack's always got a white feather in it, and "
                         "it smells very strongly of fish. I can do sums, I'm a bookmaker."),
                     "the_admiral_now": T(
                         "Where's Squawks now?",
                         "On the highest piling of the harbour ring, with his thimble on, looking at the Baron's balcony like "
                         "it owes him money. If anybody in Booty Bay knows where the hoard is, he does, and he's decided "
                         "you're the one he'll show. But he's a gull, and gulls don't give anything away for free. Pike will "
                         "know how to talk to him."),
                 },
                 accept=("Sit down, I've had a terrible week. Forty to one against, and somebody's betting on you with a "
                         "dead woman's money."),
                 done=("Go and see Pike. She's on the quay, pretending to be somebody taller, and she'll tell you how to "
                       "get the Admiral to talk. I've got a feeling I'm about to lose a great deal of money, and a worse "
                       "feeling I'm going to enjoy it.")),
            dict(id="wc_tm_squawks", title="Admiral Squawks", giver="bootybay_smuggler", turn_in="bootybay_smuggler",
                 zone="Booty Bay", level=57,
                 desc=("Velvet Pike isn't here and you didn't see her, but if you did, she'd tell you this: Admiral Squawks "
                       "only respects a captain who's beaten him in a fair fight. Moll beat him once, on the day they met, and "
                       "he followed her for twenty years. He's on the highest piling of the harbour ring right now with his "
                       "whole crew of gulls. Go up and challenge him. Pike would very much like to watch, from somewhere he "
                       "can't see her."),
                 objectives=[{"type": "fight", "target": "wc_tm_squawks", "count": 1,
                              "label": "Beat Admiral Squawks in a fair fight on the harbour ring"}],
                 accept=("Don't hurt him, much. He's the only one who knows, and he's also the client. Yes, the client, "
                         "don't look at me like that, his money spends the same as anybody's."),
                 done=("He tapped the Baron's rail three times and looked back at you? Then you've won, and that's where it "
                       "is. Under the Baron's chair. Moll's been sitting under the Baron's chair the whole time, and he's "
                       "never known, and I'm going to be there when he finds out.")),
            dict(id="wc_tm_chair", title="Under the Baron's Chair", giver="bootybay_smuggler",
                 turn_in="bootybay_baron", zone="Booty Bay", level=57,
                 desc=("Admiral Squawks has shown you where Three-Fingers Moll's hoard is, by tapping on Baron Revilgaz's "
                       "balcony rail three times and looking very pleased with himself. It's under the Baron's chair, the "
                       "big one, the one he's sat in every day for twenty years. Velvet Pike has decided to come with you, "
                       "which she says she isn't doing. The Baron is going to take this badly. Go up and tell him."),
                 objectives=[{"type": "dialogue", "topics": ["moll", "the_floor", "the_will"],
                              "label": "Tell Baron Revilgaz what's under his chair"}],
                 topics={
                     "moll": T(
                         "Did you know Three-Fingers Moll?",
                         "Did I know her? She never paid a fee to this port in eleven years, she called me Revvy in front of the "
                         "Cartel, and she proposed marriage to me twice, both times as a way of avoiding a fine. I said no "
                         "both times. I may have been wrong the second time. She was the most infuriating goblin who ever "
                         "lived."),
                     "the_floor": T(
                         "Her hoard is under your chair.",
                         "Under my chair? Under my CHAIR? Lift it, then, lift it, all of you, and if there's nothing under "
                         "there I'm having the lot of you thrown in the bay. There's a hatch. There's a hatch in my own "
                         "floor that I've never seen, and that woman put it there."),
                     "the_will": T(
                         "There's a strongbox, and a will.",
                         "Read it out, I can't, my hands are shaking. It says, I leave everything I own, every coin and every "
                         "jewel, to my first mate and dearest friend, Admiral Squawks, and to Revvy I leave the chair, "
                         "because he never once got up out of it to come and find me. And there's a rubber duck in the box, "
                         "her lucky duck, and it's got my name on the bottom. I'm going to need a minute."),
                 },
                 accept=("I'm not coming in, I'm just standing very near the door. The Baron doesn't like me. The Baron "
                         "doesn't know I exist. Go on, I'll be right behind you, invisibly."),
                 done=("The gull is the richest creature in Booty Bay, and the law says so, because I wrote the law. He's "
                       "standing on my desk. He's wearing her thimble. He's looking at my chair. Get out, all of you, I need "
                       "to sit down, and I'm not sitting in that.")),
            dict(id="wc_tm_payout", title="Settling the Book", giver="bootybay_quay_bookie",
                 turn_in="bootybay_quay_bookie", zone="Booty Bay", level=57,
                 desc=("Three-Fingers Moll's hoard has been found, under the Baron's own chair, and left by law to a seagull "
                       "who thinks he's a parrot. Half of Booty Bay bet against you finding it, and one anonymous punter bet "
                       "a fortune on you, and Lucky Fen has spent all night with his ledger working out who owes what. He's "
                       "ruined, he says, gloriously. He'd like you there while he pays out. Ask him how the book settled."),
                 objectives=[{"type": "dialogue", "topics": ["the_payout", "the_admiral", "your_share"],
                              "label": "Ask Lucky Fen how the book settled"}],
                 topics={
                     "the_payout": T(
                         "How did the book settle?",
                         "Everybody who bet against you lost, which is everybody in Booty Bay except one. That one bet a "
                         "fortune on you at forty to one, and now owns most of my business, my boat and, I think, my hat. "
                         "He collected this morning, through Pike, in a sack. He took the hat."),
                     "the_admiral": T(
                         "The gull bet on me?",
                         "With Moll's own gold, through Pike, from the first day you picked up that map. He picked you out of "
                         "every fool on the coast, followed you over three continents to make sure you didn't give up, and "
                         "bet on you the whole way. He's now the richest bird alive and the second-largest landholder in "
                         "Booty Bay. The Baron has started calling him Admiral to his face."),
                     "your_share": T(
                         "Do I get anything?",
                         "The Admiral left something for you with Pike, which I'm told is customary between captains. And "
                         "I've got a few things from Moll's strongbox that the will didn't mention, which I'm told the "
                         "Admiral wants you to have, because he likes your face too. He tapped on them, three times, with "
                         "his beak. Take them before he changes his mind."),
                 },
                 accept=("Sit down, I'll pour, it's the Baron's wine, he sent a case over to say he's not angry, which "
                         "means he's furious. I've never been happier to be ruined."),
                 done=("Forty to one, against, on a map drawn by a bird. I'm going to tell this story for the rest of my "
                       "life, and nobody is ever going to believe me. Take your things, and if you ever see a gull wearing a "
                       "thimble, salute him. He'll notice if you don't."),
                 rewards=[
                     dict(slot="sword_1h", kind="weapon", type="sword_1h", ident="rogue_crit",
                          name="Three-Fingers Moll's Cutlass", icon="gear_inv_sword_25",
                          flavour="A goblin cutlass with a grip worn to fit a hand missing two fingers. Its owner won "
                                  "every fight she ever had, except the one with the fishbone."),
                     dict(slot="head", kind="armor", type="cloth", ident="caster",
                          name="The Admiral's Feathered Tricorne", icon="gear_inv_helmet_33",
                          flavour="A captain's hat with one long white gull feather in the band. The Admiral gave you the "
                                  "feather himself, which is the highest honour a gull can give."),
                     dict(slot="neck", kind="armor", type=None, ident="tank",
                          name="Moll's Lucky Duck", icon="gear_inv_jewelry_necklace_05",
                          flavour="A small rubber duck on a chain, with REVVY written on the bottom in a goblin's hand. "
                                  "It squeaks, very quietly, when you squeeze it, and Moll squeezed it before every boarding."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE THIRTY-FIRST (56-58), eerie: Halcyon Rest and the Broad Isle, Keelstone, Moonglade, Ariden's Watch and the
    # steps of Karazhan. Thirty-one Earthborn woke on the sky islands, and Kaisa Lehtonen has found all but two: Paz and
    # Ignacio Valdivia, astronomers from the observatory in the Atacama. They saw a star that kept time wrong, its light
    # arriving before it left, and they followed it down the World Tree and across the world to the tallest tower on the
    # ground. Paz walked into the Stopped Places on Karazhan's steps and stopped. She's moving, a second a day. Ignacio
    # has worked out when she'll take her next step, and he's staying until she does.
    # =================================================================================================================
    CHAINS["the_thirty_first"] = dict(
        title=("{name}, Who Counted to Thirty-One", "Earned finding the last two Earthborn of the sky islands."),
        people=[
            ("wc_ignacio_valdivia", "Ignacio Valdivia", "Deadwind East", "Karazhan", None, "human", "male", 4,
             "Thirty years I watched the sky from the Atacama, where there's no cloud and no light and no excuse. "
             "Now I watch one woman on one stair, and I take the same care."),
        ],
        creatures={
            "Late Light": dict(template="elemental_caster", level=(58, 58), kit="shard_wraith",
                               sprite="dw_shard_wraith", zones=["Deadwind East"], subs=["Karazhan"], chance=0.4),
        },
        items={
            "wc_31_chart": (
                "A Chart of the Wrong Star",
                "A star chart drawn on the back of an Aetherian survey map, in two hands, one neat and one hurried. "
                "One star is circled again and again, with times written beside it that go backwards."),
            "wc_31_chillies": (
                "A Twist of Moonglade Chillies",
                "A paper twist of small red chillies, grown on a balcony of a kind by Mei-Lin Zhou, wrapped up with a "
                "note that says, for the Chilean, who asked."),
            "wc_31_letter": (
                "Ignacio's Letter to Kaisa",
                "A letter on observatory log paper in a careful hand, folded once, with two names on the outside and a "
                "tally of thirty-one strokes, the last one drawn very lightly."),
        },
        fights={},
        quests=[
            dict(id="wc_31_two", title="The Last Two", giver="ce_tether_lead", turn_in="ce_tether_lead",
                 zone="Halcyon Rest", level=56, requires=["ceq_old_goldmane", "mg_the_first_morning"],
                 desc=("Thirty-one Earthborn woke on the sky islands, and Kaisa Lehtonen, who ran search and rescue out "
                       "of Rovaniemi, has found twenty-nine of them, the last a woman from Toronto who'd been living "
                       "alone in the old observatory on the Broad Isle. Two are still missing. The Toronto woman told "
                       "Kaisa something about them before she'd even eaten, and Kaisa hasn't been able to stop thinking "
                       "about it. She keeps a tally on the inside of her door. Ask her about the last two."),
                 objectives=[{"type": "dialogue", "topics": ["the_two", "the_observatory", "the_star"],
                              "label": "Ask Kaisa Lehtonen about the last two"}],
                 topics={
                     "the_two": T(
                         "Who are the last two?",
                         "Paz and Ignacio Valdivia, a married couple, astronomers, from the big observatory in the Atacama "
                         "in Chile. They woke on the Broad Isle the same morning as everybody else. The Toronto woman found "
                         "the observatory empty when she got there, except for their things. She thought they'd died. I "
                         "don't think they did."),
                     "the_observatory": T(
                         "What did they leave behind?",
                         "Two coats, a kettle, a pair of reading glasses, and every wall covered in sums. They'd been "
                         "watching the sky through the old Aetherian lens every night for months. The sums are all about one "
                         "star. The Toronto woman said they'd circled it so many times that the chalk had gone through to the "
                         "stone."),
                     "the_star": T(
                         "What's wrong with the star?",
                         "She didn't know, she's a dental hygienist, she said, not a physicist. But she said there was one "
                         "line on the wall in English, in big letters, underlined three times, and it said: the light "
                         "arrives before it leaves. Then the observatory's skiff tether was cut, and they were gone. I've "
                         "searched for lost people for twenty years, and I've never had one go missing after a star."),
                 },
                 accept=("Shut the door, my tally's on the back of it, twenty-nine strokes. I want to draw thirty-one "
                         "before I sleep properly again."),
                 done=("Go and look at the observatory for me, would you, with fresh eyes. And then take whatever you find "
                       "to the star-reader at Keelstone, because he watches the sky for a living and he'll know what "
                       "they were watching.")),
            dict(id="wc_31_walls", title="Sums on the Walls", giver="ce_tether_lead", turn_in="af_star_reader",
                 zone="Halcyon Rest", level=56,
                 desc=("Paz and Ignacio Valdivia lived in the old observatory on the Broad Isle for months, watching one "
                       "star through the Aetherian lens and covering every wall with sums about it. Then they cut the "
                       "skiff tether and left. Kaisa Lehtonen wants the observatory searched with fresh eyes, and the lions "
                       "on the Broad Isle still don't like visitors. Star-Reader Caelan Duir at Keelstone watches the sky "
                       "for a living. Search the observatory, then take what you find to him."),
                 objectives=[{"type": "explore", "target": "The Celestial Expanse", "sub": "The Broad Isle",
                              "radius": 8, "count": 1, "label": "Search the old observatory on the Broad Isle"},
                             {"type": "kill", "target": "Skymane Lion", "count": 4, "zone": "The Celestial Expanse",
                              "label": "Drive off the lions round the observatory"},
                             {"type": "dialogue", "topics": ["the_sums", "the_wrong_star", "the_skiff"],
                              "label": "Ask Star-Reader Caelan Duir about the sums"}],
                 topics={
                     "the_sums": T(
                         "What do the sums mean?",
                         "They're timings, every night for months, of one star crossing one line in the lens. On a sane sky "
                         "the times would drift a few heartbeats a season. These go the wrong way. Each night the star "
                         "arrives a little earlier than it did the night before, as if its light were setting out before "
                         "the star had made it."),
                     "the_wrong_star": T(
                         "Which star is it?",
                         "That's the frightening part, it isn't a star. I took the bearing from their chart, and it points "
                         "down, not up, at the ground, at the far edge of the eastern continent. Whatever they were watching "
                         "was on the ground and shining up into our sky, and keeping time wrong. I've seen nothing like it "
                         "in forty years."),
                     "the_skiff": T(
                         "Where would they have gone?",
                         "Down, after it, the only way they could. A skiff came to Keelstone that spring and two Earthborn "
                         "asked to ride it down the World Tree, and nobody here thought twice about it. They asked the "
                         "skiffman where on the ground the sky was clearest. He told them Moonglade, because everybody "
                         "says Moonglade."),
                 },
                 accept=("The lions on the Broad Isle are old and they're bored, which is worse than hungry. Kaisa says "
                         "take a light, the observatory's dark inside."),
                 done=("I've copied their chart, both hands of it, his neat and hers hurried. Take it to Moonglade and ask "
                       "for whoever keeps the dreams there, because if those two sat by that lake watching a wrong star, "
                       "someone there will have dreamed about it.")),
            dict(id="wc_31_moonglade", title="A Chart for Moonglade", giver="af_star_reader", turn_in="mg_sandvik",
                 zone="Keelstone", level=57, grant=["wc_31_chart"],
                 desc=("Star-Reader Caelan Duir has copied Paz and Ignacio Valdivia's chart of the wrong star, both hands "
                       "of it, and worked out that their star points down, at the ground, at the far edge of the eastern "
                       "continent. The couple rode a skiff down the World Tree asking where the sky was clearest, and they "
                       "were told Moonglade. Dr. Ingrid Sandvik studied sleep in Trondheim before she woke by Lake "
                       "Elune'ara, and she writes down the dreams of everyone in the glade. If anyone saw the couple, she did. Take "
                       "the chart to her."),
                 objectives=[{"type": "deliver", "target": "wc_31_chart", "count": 1,
                              "label": "Take the star chart to Dr. Ingrid Sandvik in Moonglade"}],
                 accept=("Don't look at the circled star for too long, if you can help it. I did, last night, and I dreamed "
                         "about a stair."),
                 done=("You dreamed about a stair last night, didn't you? Everyone does who looks at this, I can see it on you. "
                       "Sit down with me, because I've been writing down that stair since last spring.")),
            dict(id="wc_31_dream", title="Everybody Dreams the Stair", giver="mg_sandvik", turn_in="mg_sandvik",
                 zone="Moonglade", level=57,
                 desc=("Dr. Ingrid Sandvik writes down the dreams of everyone who sleeps in Moonglade, and since last spring "
                       "one dream has turned up again and again: a long stone stair, a tower above it, and a woman standing "
                       "on the third step, not moving. It started the week two Earthborn astronomers sat by the lake for "
                       "three nights watching the sky. Ingrid didn't think anything of it then. She does now. Ask her "
                       "about the couple and the dream."),
                 objectives=[{"type": "dialogue", "topics": ["the_couple", "the_stair", "the_tower"],
                              "label": "Ask Dr. Ingrid Sandvik about the couple and the dream"}],
                 topics={
                     "the_couple": T(
                         "Do you remember the couple?",
                         "Very well, because they never slept, and I notice that. They sat on the pier for three nights with "
                         "a brass lens and a lamp, whispering in Spanish and writing on each other's hands when the paper ran "
                         "out. On the third morning they packed up and walked south, toward the tunnel. She was laughing, and he "
                         "wasn't."),
                     "the_stair": T(
                         "What's the dream?",
                         "A stair of old grey stone going up to a tower, with weeds in the cracks and the light coming from the "
                         "wrong side. A woman on the third step, mid-stride, one foot lifted, her hair blown back by a wind "
                         "that isn't blowing. Two hundred people have dreamed it this year, druids, tauren and Earthborn. "
                         "Everyone says the same thing about her face, that she looks delighted."),
                     "the_tower": T(
                         "Do you know the tower?",
                         "The druids do, and they didn't want to say it. A wizard's tower on the eastern continent, in a pass "
                         "where time pools and goes bad, Karazhan, in Deadwind. The liquidators keep a camp there, and the "
                         "people in it have learned to live beside things that are stopped. If they went anywhere, they went "
                         "there."),
                 },
                 accept=("Pull up a cushion. I'm going to read you the dream as forty different people told it to me, and "
                         "you'll see why I stopped sleeping in the spring."),
                 done=("Before you go, Mei-Lin wants a word. A letter came for her from Deadwind in the summer, from a man "
                       "asking for chillies, of all things, and she's been wondering who'd ask that from a place like that.")),
            dict(id="wc_31_chillies", title="Chillies for the Chilean", giver="mg_gardener", turn_in="dw_innkeeper",
                 zone="Moonglade", level=57, grant=["wc_31_chillies"],
                 desc=("In the summer Mei-Lin Zhou had a letter from Ariden's Watch in Deadwind, from a man who'd heard "
                       "she grew chillies in Moonglade and asked, very politely, if she could spare a few. He said his wife "
                       "loved them and he'd promised her some, and he signed it I.V. Mei-Lin has grown a twist of small red "
                       "chillies for him, the best she's managed. She never found anyone going that way. Take them to the "
                       "innkeeper at Ariden's Watch, who'll know who sent for them."),
                 objectives=[{"type": "deliver", "target": "wc_31_chillies", "count": 1,
                              "label": "Take the chillies to Innkeeper Sela Crowe at Ariden's Watch"}],
                 accept=("My grandmother said you should never send chillies without a note, so there's a note. Tell him "
                         "they're hotter than they look, like everything worth growing."),
                 done=("Chillies, for the Chilean? Oh, you've come for Ignacio. Sit down by the fire. I'm going to tell you "
                       "about him and about his wife, and then you're going to decide whether you still want to go up there.")),
            dict(id="wc_31_sela", title="The Couple on the Stair", giver="dw_innkeeper", turn_in="dw_innkeeper",
                 zone="Ariden's Watch", level=58,
                 desc=("Innkeeper Sela Crowe keeps the fire at Ariden's Watch, where the living sleep badly and the dead "
                       "don't sleep at all. She knows Ignacio Valdivia, an Earthborn astronomer who came through Deadwind "
                       "last spring with his wife, Paz, and their brass lens, following something only they could see. She "
                       "knows what happened to them on the road up to Karazhan. She's told nobody, because nobody's asked. Sit by "
                       "her fire and ask."),
                 objectives=[{"type": "dialogue", "topics": ["ignacio", "paz", "the_stopped"],
                              "label": "Ask Innkeeper Sela Crowe about the couple"}],
                 topics={
                     "ignacio": T(
                         "Tell me about Ignacio.",
                         "A quiet man with a beard going white, who measures everything, the soup, the fire, the time between "
                         "the bells. He stayed here two nights and came down once a month after that for bread and paper and "
                         "news. He asked me once whether I thought the dead could hear the living. I said yes, and he wrote "
                         "it down."),
                     "paz": T(
                         "And his wife?",
                         "Paz never came down. She went up the Karazhan stair the first morning, laughing, ahead of him, "
                         "because she'd seen the light she'd followed across two worlds, and it was coming out of the "
                         "tower's top window. On the third step she walked into the Stopped Places. She's still there. She's "
                         "still laughing."),
                     "the_stopped": T(
                         "Is she alive?",
                         "Kenji says she is, and his readings are never wrong. She's moving, a hair's breadth a day, the "
                         "way the stopped things here move when they move at all. Ignacio sits beside her on the stair and "
                         "measures her, every hour. The things that come out of the tower at night don't like him being "
                         "there, and he doesn't care."),
                 },
                 accept=("Take the chair by the fire, it's the warm one. The living ought to get the warm chair. I'll tell "
                         "you about the couple on the stair."),
                 done=("If you go up, the tower's lights will come at you on the road, the wrong-time things, because they "
                       "come at anyone walking toward the stopped. Take him the chillies. He'll pretend he doesn't care, and "
                       "then he'll put one in her hand.")),
            dict(id="wc_31_stair", title="Late Light", giver="dw_innkeeper", turn_in="wc_ignacio_valdivia",
                 zone="Ariden's Watch", level=58,
                 desc=("Paz Valdivia is standing on the third step of Karazhan's stair, stopped in time mid-stride and "
                       "laughing, and her husband Ignacio sits beside her measuring how fast she isn't moving. The road up "
                       "to the tower is walked by things the liquidators call Late Light, shapes made of light that arrived "
                       "before it left, and they come at anyone walking toward the stopped. Innkeeper Sela Crowe says they "
                       "only come when somebody's going up. Go up to Karazhan anyway. He'll be on the stair, beside her, where he always is."),
                 objectives=[{"type": "kill", "target": "Late Light", "count": 4, "zone": "Deadwind East",
                              "label": "Break the Late Light on the road to Karazhan"},
                             {"type": "explore", "target": "Deadwind East", "sub": "Karazhan", "radius": 8, "count": 1,
                              "label": "Climb to the foot of Karazhan's stair"}],
                 accept=("They look like lamplight at a distance and like nothing at all up close. Don't stare into them, "
                         "and don't let them get between you and the stair."),
                 done=("You came up through the Late Light, for me? Nobody comes up through that. Mind the third step, "
                       "please, don't touch her, and don't stand in her light. Are those chillies?")),
            dict(id="wc_31_paz", title="One Second a Day", giver="wc_ignacio_valdivia",
                 turn_in="wc_ignacio_valdivia", zone="Deadwind East", level=58,
                 desc=("Ignacio Valdivia has sat on the third step of Karazhan's stair for most of a year, beside his wife, "
                       "Paz, who walked into the Stopped Places mid-stride and laughing. He's put one of Mei-Lin's chillies "
                       "in her lifted hand. He measures her every hour with the brass lens they brought down from the sky, "
                       "and he's worked out exactly how long she'll take to finish her step. He'd like to tell you. Sit on "
                       "the step below and listen."),
                 objectives=[{"type": "dialogue", "topics": ["the_light", "the_measurement", "staying"],
                              "label": "Sit on the stair with Ignacio Valdivia"}],
                 topics={
                     "the_light": T(
                         "What was the star?",
                         "The tower's top window, which shines into the sky over Caelora with light that left tomorrow. We "
                         "saw it from the Broad Isle and couldn't leave it alone, because astronomers can't. Paz said, Nacho, "
                         "it's a star that arrives before it leaves, we have to go and see. She ran up the stair. She was "
                         "right, it's the most beautiful thing either of us ever saw."),
                     "the_measurement": T(
                         "How fast is she moving?",
                         "One second of her time for every day of mine, I've measured it four thousand times. Her foot is "
                         "coming down to the fourth step, and it'll land in forty-one years, three months and nine days. "
                         "I'll be a hundred and six. I've decided to be a hundred and six, and that's the end of it."),
                     "staying": T(
                         "Will you stay here?",
                         "Where else would I go? Kaisa will want to count us, and she should, we're the thirty and the "
                         "thirty-one. Tell her both of us are found, and neither of us is lost. Paz would want her to know we "
                         "weren't taken by anything, we went after something, which is different."),
                 },
                 accept=("Sit there, on the second step, that's safe, and talk quietly. I don't know if she can hear us, but "
                         "I've decided she can, the same way I've decided about the hundred and six."),
                 done=("Take a letter to Kaisa for me, she'll want it for her tally. And thank Mei-Lin, from both of us. "
                       "Paz will taste one of these in forty-one years, and I'm going to be there to see her face.")),
            dict(id="wc_31_tally", title="Thirty and Thirty-One", giver="wc_ignacio_valdivia",
                 turn_in="ce_tether_lead", zone="Deadwind East", level=58, grant=["wc_31_letter"],
                 desc=("Ignacio Valdivia isn't leaving Karazhan's stair, and Paz can't, for another forty-one years. He's "
                       "written to Kaisa Lehtonen so that her tally can be finished, and he's drawn the thirty-one strokes "
                       "himself on the outside of the letter, the last one very lightly. Kaisa searched for lost people for "
                       "twenty years before the sky. She'll know what to do with a person who's found and not coming back. "
                       "Carry the letter back up to Halcyon Rest."),
                 objectives=[{"type": "deliver", "target": "wc_31_letter", "count": 1,
                              "label": "Take Ignacio's letter to Kaisa Lehtonen at Halcyon Rest"}],
                 accept=("Tell her the last stroke's light because she's still standing, not because she's gone. Kaisa "
                         "will understand that. Search and rescue people understand that better than anyone."),
                 done=("Thirty, and thirty-one. Found, both of them, and not coming home, and not lost either, because "
                       "he's right, there's a difference, and I've spent my life on that difference. I'm going to draw the "
                       "last stroke very lightly, the way he did. Take these, from all thirty-one of us."),
                 rewards=[
                     dict(slot="staff", kind="weapon", type="staff", ident="caster_crit", name="Atacama Sighting Staff",
                          icon="gear_inv_staff_07",
                          flavour="A staff tipped with the brass lens two astronomers carried down from the sky. Look "
                                  "through it at night and one star is always a little early."),
                     dict(slot="hands", kind="armor", type="cloth", ident="precise_caster",
                          name="Paz's Observing Gloves", icon="gear_inv_gauntlets_09",
                          flavour="Fingerless woollen gloves with sums written on the backs in faded ink. The last sum "
                                  "is underlined three times, and it's correct."),
                     dict(slot="neck", kind="armor", type=None, ident="hunter_crit", name="Kaisa's Tally Cord",
                          icon="gear_inv_jewelry_necklace_09",
                          flavour="A search-and-rescue lanyard from Rovaniemi with thirty-one knots in it, the last tied "
                                  "loosely, because she's still standing."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE WEDDING (58-60), heartwarming chaos: Everlook, Winterspring North and South, Thorium Point, the Cauldron,
    # Booty Bay and Aurelion. Bud Halvorsen panned Dawson City's creeks for fifty-one winters and Silas Okpik ran a
    # trapline out of Aklavik for forty, and they've argued in Everlook about everything for three years. This morning
    # Bud proposed, by accident, in the middle of an argument about gold, and Silas said yes to win it. Everlook would
    # like a proper wedding: rings of creek gold and mammoth ivory forged in the Gorge, a sad song from a fado singer
    # in Booty Bay, a cake the yetis steal, and a bouquet of gold apple blossom from a garden that would rather you didn't.
    # =================================================================================================================
    CHAINS["the_wedding"] = dict(
        title=("{name}, Best Man of Everlook", "Earned standing up for Bud and Silas at the only wedding in Everlook."),
        people=[],
        creatures={},
        items={
            "wc_wed_gold_ivory": (
                "Creek Gold and Mammoth Ivory",
                "A pinch of coarse gold dust in a twist of paper from the Braided Flats, and a curl of old ivory off a "
                "thawed mammoth, both tied up in a handkerchief with a knot that's clearly been argued over."),
            "wc_wed_rings": (
                "Two Wedding Rings",
                "Two rings in a felt pouch, one of rough creek gold and one of pale mammoth ivory, each set with a thin "
                "band of the other. Smith-Master Orvald has stamped a tiny anvil inside both."),
            "wc_wed_song": (
                "A Fado for Two Old Men",
                "A song written out on the back of a Booty Bay bar tab, in Portuguese and then in English, with the "
                "chords pencilled above. It's very sad, and it's meant to be sung at a very happy wedding."),
            "wc_wed_blossom": (
                "A Sprig of Gold Blossom",
                "A sprig from a gold apple tree in Aurelion's Gardens, with three flowers on it that aren't quite gold "
                "and aren't quite white, and one tiny apple that Gardener Tamsin has counted."),
        },
        fights={
            "wc_wed_cake": dict(
                zone="Winterspring South", sub="The Glacier Foot", level=59, scales=False,
                waves=[["Icefall Yeti", "Icefall Yeti"],
                       ["Meltwater Elemental", "Icefall Yeti", "Icefall Yeti"],
                       ["Old Meltmaw", "Icefall Yeti"]],
                intro=("The yetis have the wedding cake, all four tiers of it, on a flat rock at the foot of the glacier, "
                       "and they're sitting round it in a ring looking at it with enormous respect. One of them is wearing "
                       "the little sugar groom on his head. They see you, and they all stand up at once."),
                between=["The first yetis go down in a spray of icing, and the meltwater rises off the glacier in a "
                         "shape that's very protective of the cake.",
                         "Old Meltmaw comes out from under the icefall with the sugar bride in his fist and the top tier "
                         "under his arm."],
                won=("The yetis are gone and so is the top tier, which Old Meltmaw ate on his way down, sugar bride and "
                     "all. The other three tiers are intact, cold, and only slightly furry. Cookie is going to say it was "
                     "always meant to be a three-tier cake."),
                where="the foot of the glacier"),
        },
        quests=[
            dict(id="wc_wed_hear_ye", title="Hear Ye, a Wedding", giver="ev_crier", turn_in="ev_bud",
                 zone="Everlook", level=58, requires=["wq_the_trapline_wolves", "wq_claim_jumpers"],
                 desc=("Gabby Sprocketmouth has news, and she's been shouting it from the crier's box since breakfast: Bud "
                       "Halvorsen and Silas Okpik are getting married. Bud panned Dawson City's creeks for fifty-one winters "
                       "and Silas ran a trapline out of Aklavik for forty, and they've argued about everything in Everlook "
                       "for three years. This morning, in the middle of an argument about gold, Bud proposed by accident. "
                       "Silas said yes to win the argument, and now neither of them will back down. Go and ask Bud what "
                       "happened."),
                 objectives=[{"type": "dialogue", "topics": ["the_proposal", "silas", "the_list"],
                              "label": "Ask Bud Halvorsen about the proposal"}],
                 topics={
                     "the_proposal": T(
                         "How did you propose?",
                         "I didn't, not on purpose. Silas said there was no gold in the Braided Flats worth a damn, and I said "
                         "there was enough to make him a ring, and he said I wouldn't dare, and I said I'd marry him tomorrow to "
                         "prove it. And he said fine. And I said fine. And now the crier's told the whole town, so we're "
                         "doing it."),
                     "silas": T(
                         "Do you love him?",
                         "Course I do, you daft article, I've loved him since the first week when he told me my sourdough "
                         "starter smelled like a dead fox. Nobody's argued with me like that since my Margaret, and she's been "
                         "gone twenty years. At our age you don't get a lot of chances to be annoyed by somebody you like. I'm "
                         "not wasting this one."),
                     "the_list": T(
                         "What do you need?",
                         "A ring, gold from the flats, because I said so and I'm not backing down. Silas'll want ivory, he "
                         "always wants the opposite of whatever I want. Silas'll want a sad song, and I want flowers, gold ones, "
                         "if there's such a thing in this world, and Cookie's doing a cake. And I need a best man, and you'll do."),
                 },
                 accept=("Bud's at the prospectors' bench, pretending to sort gold and grinning at nothing. You can't miss "
                         "him. He's never grinned before, and it's frightening the goblins."),
                 done=("Go and see Silas, he'll have his own list, and it'll be longer than mine out of spite. Fizzwick's "
                       "got him at the inn, being fitted for a suit he says he won't wear.")),
            dict(id="wc_wed_silas", title="Silas Says Yes", giver="ev_innkeeper", turn_in="ev_silas",
                 zone="Everlook", level=58,
                 desc=("Innkeeper Fizzwick has Silas Okpik at the inn, standing on a chair while a goblin tailor measures "
                       "him for a suit he insists he won't wear. Silas ran a trapline in the Mackenzie Delta for forty "
                       "winters and hasn't worn a tie since his niece's christening, which he says nearly killed him. He "
                       "said yes to Bud this morning to win an argument. Fizzwick thinks there's more to it than that. Go "
                       "and ask Silas."),
                 objectives=[{"type": "dialogue", "topics": ["why_yes", "the_ring", "the_song"],
                              "label": "Ask Silas Okpik why he said yes"}],
                 topics={
                     "why_yes": T(
                         "Why did you say yes?",
                         "To win the argument, obviously, and to see his face, which was worth it. And because when the delta "
                         "went and the snow came down the wrong colour, I thought I'd die alone up here with nobody to talk to "
                         "but wolves. Then Bud turned up and wouldn't stop talking. That old goat has made the end of the world "
                         "very noisy, and I've got used to it."),
                     "the_ring": T(
                         "What kind of ring do you want?",
                         "Ivory, from one of the mammoths that walked out of the ice up north, because I'm not wearing his "
                         "creek gold and admitting he was right. In Aklavik we carved ivory for things that matter. Get both, "
                         "the gold and the ivory, and have somebody make two rings, one of each, with a bit of the other in "
                         "it. That way we both win."),
                     "the_song": T(
                         "Do you want music?",
                         "A sad song, a proper one, the kind that makes old men cry, because it's a wedding and nobody should "
                         "be too happy at a wedding, it's bad luck. Bud wants a fiddle, and Bud's wrong. There's a woman in "
                         "Booty Bay sings fado, the trappers coming through say, and she can make a stone weep. Get her to "
                         "write us something."),
                 },
                 accept=("Mind the pins, Silas is on the chair and he bites. Fizzwick's laughing too hard to help."),
                 done=("Gold from the flats and ivory from the mammoths, then, and a smith to put them together. Seamstress "
                       "Vix knows every smith in three continents, because she owes them all money. Go and see her.")),
            dict(id="wc_wed_ivory", title="Gold From the Flats, Ivory From the Ice", giver="pt_ev_cloth",
                 turn_in="pt_ev_cloth", zone="Everlook", level=58,
                 desc=("Bud Halvorsen wants a ring of creek gold from the Braided Flats, and Silas Okpik wants one of "
                       "mammoth ivory, and Seamstress Vix Silkspindle has decided they're getting both in each ring, because "
                       "it's the only way either of them will turn up. The gold has to be panned on the flats, where the "
                       "grizzlies jump everybody's claims. The ivory has to come off the thawed mammoths, which are large and "
                       "don't like being asked. Vix doesn't mind which you get first. Bring her both."),
                 objectives=[{"type": "kill", "target": "Thawed Woolly Mammoth", "count": 4, "zone": "Winterspring North",
                              "label": "Take ivory from the thawed mammoths"},
                             {"type": "explore", "target": "Winterspring North", "sub": "The Braided Flats",
                              "radius": 8, "count": 1, "label": "Pan creek gold on the Braided Flats"}],
                 accept=("A pinch of gold and a curl of ivory, that's all a ring needs, and the rest is arguing. Don't let "
                         "Bud come with you to pan, he'll want to show you how and you'll be there till spring."),
                 done=("Gold and ivory, in my hanky, tied with a knot Bud and Silas have both retied twice. Now somebody has "
                       "to forge them, and Everlook's smiths do horseshoes. You want the dwarves at Thorium Point, in the "
                       "Gorge, where they forge with the mountain's own fire.")),
            dict(id="wc_wed_forge", title="Rings for Two Old Men", giver="pt_ev_cloth", turn_in="pt_tp_works",
                 zone="Everlook", level=58, grant=["wc_wed_gold_ivory"],
                 desc=("Seamstress Vix Silkspindle has the creek gold and mammoth ivory tied in her handkerchief, and she's "
                       "decided Everlook's smiths aren't good enough for this, because they do horseshoes. The Thorium "
                       "Brotherhood forges with the Searing Gorge's own fire, and Smith-Master Orvald Thoriumhand is the best "
                       "of them at fine work. It's a long way to go for two rings. Vix says that's the point. Take the "
                       "handkerchief to Thorium Point."),
                 objectives=[{"type": "deliver", "target": "wc_wed_gold_ivory", "count": 1,
                              "label": "Take the gold and ivory to Smith-Master Orvald at Thorium Point"}],
                 accept=("Don't untie the knot. They retied it twice, and if you untie it, they'll both say it's bad luck, "
                         "and they'll both mean the other one did it."),
                 done=("Gold and ivory, for a wedding, for two old Earthborn? I've never set ivory in gold in my life. Of "
                       "course I'll do it. But I'll need the forge hotter than it's ever been, and for that I'll need a bit "
                       "of the Seam.")),
            dict(id="wc_wed_seam", title="Hot Enough for Ivory", giver="pt_tp_works", turn_in="pt_tp_works",
                 zone="Thorium Point", level=58,
                 desc=("Smith-Master Orvald Thoriumhand has agreed to forge two wedding rings, creek gold and mammoth ivory, "
                       "each with a band of the other, and it's going to need a forge hotter than anything the Brotherhood "
                       "has ever lit. Ivory scorches if you're slow, gold won't take it if you're cold, and the only fire hot "
                       "and quick enough is the Seam's. The Seam elementals carry it in their cores. Break a few of them. Then "
                       "bring Orvald their fire."),
                 objectives=[{"type": "kill", "target": "Seam Elemental", "count": 5, "zone": "The Cauldron",
                              "label": "Take the fire from the Seam's elementals"}],
                 accept=("The Seam's down in the Cauldron, past the Firelord's camp. Bring the cores back quick, because "
                         "they cool in a day, and then they're just rocks, and I've got enough rocks."),
                 done=("That's fire, that's proper fire, so stand back. There, two rings, gold with ivory and ivory with gold, "
                       "and my anvil stamped inside both, small, where only they'll see it. Best work I've done all year, "
                       "and nobody will ever look at it but two old men. That's the best kind.")),
            dict(id="wc_wed_rings", title="Two Rings", giver="pt_tp_works", turn_in="ev_bud",
                 zone="Thorium Point", level=59, grant=["wc_wed_rings"],
                 desc=("Smith-Master Orvald Thoriumhand has forged two wedding rings in the Seam's own fire, one of creek "
                       "gold with a band of mammoth ivory and one of ivory with a band of gold. He's stamped a tiny anvil "
                       "inside both. He refused payment, and then asked to be told how the wedding went. Bud Halvorsen is "
                       "waiting in Everlook, and he says he isn't nervous. Take him the rings."),
                 objectives=[{"type": "deliver", "target": "wc_wed_rings", "count": 1,
                              "label": "Take the rings to Bud Halvorsen in Everlook"}],
                 accept=("Tell them a dwarf made them and a dwarf's ring doesn't come off. That's not a threat, that's a "
                         "guarantee. It might also be a threat."),
                 done=("Ivory and gold, look at that. He's put a bit of mine in his and a bit of his in mine, so we'll both "
                       "be right and both be wrong for the rest of our lives. I'm not crying, it's the cold. Silas has gone "
                       "off to find his sad song, so you'd better go and help him, before he picks something cheerful by "
                       "mistake.")),
            dict(id="wc_wed_fado", title="A Song for a Happy Wedding", giver="ev_fireworks", turn_in="rq_tereza_lisboa",
                 zone="Everlook", level=59,
                 desc=("Silas Okpik wants a sad song at his wedding, a proper one, because nobody should be too happy at a "
                       "wedding. The trappers coming through Everlook say there's a woman in Booty Bay who sings fado on "
                       "Thursdays and can make a stone weep. Sparkle Fusebright has offered to set off fireworks during "
                       "the song, which Silas has forbidden, which means she'll do it anyway. Go to Booty Bay and ask Tereza "
                       "Lisboa to write them something. Silas says it had better make him cry."),
                 objectives=[{"type": "dialogue", "topics": ["fado", "saudade", "the_song"],
                              "label": "Ask Tereza Lisboa for a song for the wedding"}],
                 topics={
                     "fado": T(
                         "What's fado, exactly?",
                         "The songs of Lisbon, of the sailors' wives and the dockside bars, sung with your eyes shut and a "
                         "guitar that weeps more than you do. My grandmother sang it in Alfama, and her mother before her. It's "
                         "not sad, exactly. It's what you sing when you're happy and you know it won't last, which is most of "
                         "the time."),
                     "saudade": T(
                         "Why would anyone want a sad song at a wedding?",
                         "Because two old men who've lost their whole world and found each other at the end of it know exactly "
                         "what saudade is. It's the longing for a thing you love that isn't here any more, and maybe never was. "
                         "Your trapper knows the delta's gone. Your prospector knows his creeks are gone. A happy song would "
                         "insult them."),
                     "the_song": T(
                         "Will you write them one?",
                         "I've written it already, while you were talking, on the back of a bar tab. It's about two rivers "
                         "that ran to two different seas and meet, at the very end, in a third sea neither of them knew. "
                         "It's very sad and it ends with them laughing. Tell the trapper to learn the chorus, because "
                         "everyone sings the chorus."),
                 },
                 accept=("The goblins in Booty Bay talk during the fado and Tereza hates them for it, so Sparkle says don't "
                         "talk while she sings. Sparkle has never once in her life taken her own advice."),
                 done=("Take the song. Tell them I'll sing it myself next Thursday, here, for nobody, at the same time as "
                       "their wedding, so the song's being sung in two places at once. That's very fado, being in two places "
                       "at once.")),
            dict(id="wc_wed_song", title="The Chorus", giver="rq_tereza_lisboa", turn_in="ev_silas",
                 zone="Booty Bay", level=59, grant=["wc_wed_song"],
                 desc=("Tereza Lisboa has written a fado for Bud and Silas on the back of a Booty Bay bar tab: two rivers "
                       "that ran to different seas and meet, at the very end, in a third sea neither of them knew. It's very "
                       "sad, and it ends with them laughing. She'll sing it herself in Booty Bay on the night of the wedding, "
                       "so it's sung in two places at once. Silas has to learn the chorus. Take the song to him in "
                       "Everlook."),
                 objectives=[{"type": "deliver", "target": "wc_wed_song", "count": 1,
                              "label": "Take Tereza's song to Silas Okpik in Everlook"}],
                 accept=("Sing it to him once, so he hears it before he reads it. You don't have to be good. Fado was never "
                         "about being good."),
                 done=("Two rivers and a third sea. Read me the chorus again. No, stop, don't, I'm not going to make it "
                       "through the wedding if I hear it twice. That woman's a witch, and she's exactly right.")),
            dict(id="wc_wed_cake", title="The Cake Incident", giver="ev_cook", turn_in="ev_cook",
                 zone="Everlook", level=59,
                 desc=("Cookie Grubsnout made a four-tier wedding cake, which took him three days and every egg in Everlook, "
                       "and he left it to cool on the back step for one hour. The yetis from the foot of the glacier came up "
                       "the south road and carried it off, all four tiers, sugar groom and sugar bride included. The trappers "
                       "saw them going south with it held over their heads like a holy relic. Cookie says he's not making "
                       "another. Get it back."),
                 objectives=[{"type": "fight", "target": "wc_wed_cake", "count": 1,
                              "label": "Take the wedding cake back from the yetis at the Glacier Foot"}],
                 accept=("Four tiers, white icing, sugar men on top. If it's dented, I'll fix it. If it's eaten, I'll cry, "
                         "and then I'll kill a yeti personally, and I've never killed anything bigger than a chicken."),
                 done=("Only three tiers? Three tiers is fine. Three tiers is classic, very elegant, I always meant it to be three "
                       "tiers. Is that fur? That's not fur, that's decoration. Nobody tell Bud.")),
            dict(id="wc_wed_gold_apples", title="Flowers That Are Gold", giver="ev_emporium", turn_in="au_gardener",
                 zone="Everlook", level=59,
                 desc=("Bud Halvorsen wants gold flowers at his wedding, and Proprietor Gazlo Nickelnose, who can get anything "
                       "by Tuesday, says there's only one place in the world where gold grows on trees: the gold apple "
                       "orchard in Aurelion's Gardens, up in the sky. Gazlo has tried to buy a branch twice, and the gardener "
                       "sent his agent back down the tree both times. She counts every apple. Go up to Aurelion. Ask her nicely, "
                       "because Gazlo didn't."),
                 objectives=[{"type": "dialogue", "topics": ["the_orchard", "the_wedding", "one_sprig"],
                              "label": "Ask Gardener Tamsin Ashgrove for gold blossom"}],
                 topics={
                     "the_orchard": T(
                         "Tell me about the gold apples.",
                         "They were planted when the Inner Ring was laid, a thousand years ago, and there have never been more "
                         "than nine hundred apples on all of them in a year. Every one is counted, every one is promised to a "
                         "house or a feast or a funeral. A goblin's agent tried to buy a branch last spring, and the spring "
                         "before. I sent him back down the tree with a seed in his ear."),
                     "the_wedding": T(
                         "It's for a wedding.",
                         "Two old men from the ground, from a cold place that's gone, who've argued for three years and decided "
                         "to marry to settle it? Nobody's asked me for gold blossom for a wedding in two hundred years. The "
                         "houses marry for treaties. Nobody marries to win an argument. I like them already."),
                     "one_sprig": T(
                         "Could you spare one sprig?",
                         "One sprig, from the oldest tree, the one that drops its blossom early, three flowers and one very small "
                         "apple that I'll count as eaten at a wedding, which is a perfectly good use for an apple. Don't tell "
                         "the House of the Patient Lens. They'll want one for the next treaty. And tell the goblin he still "
                         "can't have one, not even by Tuesday."),
                 },
                 accept=("Gazlo says take your boots off before you walk on her lawn. Gazlo didn't, the first time, which "
                         "may be why it went badly."),
                 done=("There, cut clean, and wrapped in a leaf so it keeps. I've written in my book: one apple, eaten at a "
                       "wedding, by two old men from a cold place. It's the nicest thing I've written in that book.")),
            dict(id="wc_wed_wedding", title="The Wedding", giver="au_gardener", turn_in="ev_bud",
                 zone="Aurelion", level=60, grant=["wc_wed_blossom"],
                 desc=("You have the gold blossom from Aurelion's oldest tree, wrapped in a leaf. The rings are made, the song "
                       "is learned, the cake is three tiers and only slightly furry. Seamstress Vix has got Silas into the suit "
                       "and out of the tie, and Sparkle Fusebright has been told for the ninth time not to set anything off "
                       "during the song. All of Everlook is crowded into the inn. Bud's best man is late. Get back to "
                       "Everlook."),
                 objectives=[{"type": "deliver", "target": "wc_wed_blossom", "count": 1,
                              "label": "Bring the gold blossom to Bud Halvorsen and stand up with him"}],
                 accept=("Tell the old men a gardener in the sky wishes them every happiness, and that she counted the "
                         "apple. They'll understand that. People who've lost a world always understand being counted."),
                 done=("You made it, you made it, stand there, no, there, by me. Gold flowers, Silas, look, I told you they "
                       "existed, I win. And he's crying at the chorus, and I'm crying at him crying, and the cake's three "
                       "tiers and nobody's said a word about the fur. Then Sparkle sets off every rocket she owns in the "
                       "middle of the song, and the whole of Everlook sings the chorus with the windows lit up green and "
                       "gold. That's me married. Take these with you, because you were a terrible best man, and I wouldn't have had any "
                       "other."),
                 rewards=[
                     dict(slot="shield", kind="weapon", type="shield", ident="shield_tank", name="Bud's Gold Pan Buckler",
                          icon="gear_inv_shield_14",
                          flavour="A prospector's gold pan riveted onto a dwarven shield frame by a smith in the Gorge. "
                                  "There's still a speck of creek gold caught in the rim."),
                     dict(slot="chest", kind="armor", type="leather", ident="hunter", name="Silas's Wedding Parka",
                          icon="gear_inv_chest_leather_04",
                          flavour="A caribou-hide parka trimmed in wolf, worn once to a wedding over a suit its owner "
                                  "swore he'd never put on. He didn't wear the tie."),
                     dict(slot="neck", kind="armor", type=None, ident="spirit_healer",
                          name="Best Man's Boutonniere", icon="gear_inv_jewelry_amulet_05",
                          flavour="A sprig of gold blossom from the sky, pinned to a ribbon. One apple, eaten at a "
                                  "wedding, by two old men from a cold place."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE DROWNED CHOIR (57-59), scary: Tempest Isle and Cinderwharf, Menethil Harbor, Talrendis Landing and the drowned
    # court of Zin-Azshari. Sailors on every coast hear the same hymn at night from under the water, in a language
    # nobody speaks, and some of them walk off the side smiling. Then the drowned walk back up the beach, singing. The
    # hymn is a Highborne court song from the risen city, sung by a choir of the drowned, and it's a list of names: every
    # sailor the sea has taken since the world changed. It sings the names a night or two before they drown. Ambrose
    # Landry in Menethil heard his own name, and he'd like to have a word with the choirmaster about that.
    # =================================================================================================================
    CHAINS["the_drowned_choir"] = dict(
        title=("{name}, Who Silenced the Choir", "Earned silencing the drowned choir under Zin-Azshari."),
        people=[],
        creatures={
            "Choir-Drowned": dict(template="undead_basic", level=(57, 58), kit="blackwood_drowned",
                                  sprite="zombie_3", zones=["Tempest Shallows", "East Azshara"],
                                  subs=["The Tempest Shallows", "The Drowned Promenade"], chance=0.4),
            "The Choirmaster": dict(template="undead_caster", level=(59, 59), kit="promenade_noble",
                                    sprite="az_ghost_noble", zones=["East Azshara"], subs=["The Drowned Court"],
                                    chance=0.05, boss=True, mult=2.2),
        },
        items={
            "wc_dc_logbook": (
                "A Waterlogged Logbook",
                "The log of the barge Lucky Rivet out of Cinderwharf, swollen with seawater. The last three entries are "
                "in three different hands, and all three of them say the singing was back."),
            "wc_dc_words": (
                "Ambrose's Transcription",
                "The words of the hymn written down by ear in a careful old hand, spelled the way a Louisiana man hears "
                "a language he doesn't know. In the margin, underlined, are two words that aren't in the hymn's language "
                "at all: Ambrose Landry."),
        },
        fights={
            "wc_dc_shore": dict(
                zone="Talrendis Landing", sub="The Landing Shore", level=58, scales=False,
                waves=[["Choir-Drowned", "Choir-Drowned"],
                       ["Drowned Hound", "Choir-Drowned", "Choir-Drowned"],
                       ["Choir-Drowned", "Choir-Drowned", "Drowned Hound"]],
                intro=("The tide goes out further than it should, all at once, and the singing starts under the water, "
                       "very sweet and very far off. Then the sea comes back, and it brings people with it. They walk up "
                       "the Landing Shore in their sailors' clothes with their eyes open and their mouths moving, and "
                       "they're singing the same hymn."),
                between=["The first of them fall in the shallows and keep singing with their faces in the water. More are "
                         "walking up out of the surf, and one of them is wearing a goblin's harbour cap.",
                         "Something four-legged comes up out of the sea behind them, drowned and grinning, and the hymn "
                         "gets louder."],
                won=("The shore is quiet and the tide is where it should be. The drowned lie on the sand with their "
                     "mouths still open, and every one of them is facing out to sea, toward the drowned city."),
                where="the Landing Shore at Talrendis"),
            "wc_dc_court": dict(
                zone="East Azshara", sub="The Drowned Court", level=59, scales=False,
                waves=[["Court Tormented", "Choir-Drowned", "Choir-Drowned"],
                       ["Choir-Drowned", "Choir-Drowned", "Court Tormented"],
                       ["The Choirmaster", "Choir-Drowned"]],
                intro=("The drowned court of Zin-Azshari is full of the choir, rank on rank of the sea's dead standing in "
                       "their rotted finery and their sailors' oilskins side by side, singing. At the front, on the steps "
                       "of the court, a Highborne choirmaster in a drowned silk robe beats time with a hand that has no skin "
                       "left on it. As you walk in, the hymn changes, and you hear a name in it you know."),
                between=["The front ranks fall and the ones behind step forward into their places without missing a "
                         "note. The choirmaster hasn't turned round.",
                         "The choirmaster lowers his hand, and the whole choir stops, at once, and turns to look at you. "
                         "Then he does turn round."],
                won=("The choirmaster comes apart in a cloud of silt and silk, and the choir stops singing all at once, "
                     "for the first time in three years. In the silence you can hear the sea, very ordinary, slapping on "
                     "the court's steps. The drowned sit down where they stand, one by one, like tired people at the end "
                     "of a long night."),
                where="the drowned court of Zin-Azshari"),
        },
        quests=[
            dict(id="wc_dc_logbook", title="The Lucky Rivet's Log", giver="item:wc_dc_logbook",
                 turn_in="cw_harbourmaster", zone="Tempest Shallows", level=57,
                 requires=["tmp_the_wreck_captain", "pln_the_weeper"],
                 starter=dict(item="wc_dc_logbook", drops={"Wreckpicker Murloc": 0.05, "Shallows Snapper": 0.04}),
                 desc=("It was in the creature's gut, wrapped in oilcloth, which is how it survived. It's the log of the "
                       "barge Lucky Rivet out of Cinderwharf, swollen with seawater, and the last three entries are in three "
                       "different hands. The first says the singing was back. The second says the bosun walked off the side "
                       "at the change of the watch, smiling, and nobody stopped him because nobody could move. The third is "
                       "just the words of a song, written out by somebody who didn't speak the language. Cinderwharf's "
                       "harbourmaster has lost four barges, and the Lucky Rivet was one of them."),
                 objectives=[{"type": "deliver", "target": "wc_dc_logbook", "count": 1,
                              "label": "Take the log to Harbourmaster Skezz Mooringline in Cinderwharf"}],
                 accept=("The oilcloth smells of the deep sea, cold and clean and wrong. Harbourmaster Skezz runs the berths "
                         "at Cinderwharf, on the far side of the volcano."),
                 done=("That's the Lucky Rivet's log, that's Gorrik's hand, he couldn't spell anchor. Four barges I've "
                       "lost, and I told the Underwriter it was naga, because what else was I going to tell her? Sit down, "
                       "because I'm going to tell you what I didn't put in the report.")),
            dict(id="wc_dc_report", title="What Wasn't in the Report", giver="cw_harbourmaster",
                 turn_in="cw_harbourmaster", zone="Cinderwharf", level=57,
                 desc=("Harbourmaster Skezz Mooringline has lost four barges between Cinderwharf and the landing this "
                       "season, and she told the Underwriter it was naga. It wasn't naga. The crews who came back talked "
                       "about singing at night under the water, very sweet and very far off, and about men who walked off "
                       "the side smiling. Skezz has heard it herself, from the end of the jetty, and she's stopped standing "
                       "on the jetty after dark. Ask her what she left out of the report."),
                 objectives=[{"type": "dialogue", "topics": ["the_barges", "the_singing", "the_others"],
                              "label": "Ask Harbourmaster Skezz what she left out of the report"}],
                 topics={
                     "the_barges": T(
                         "What happened to the barges?",
                         "Four barges, nineteen crew, and nine of them came home. The ones who came home all tell it the same "
                         "way. The singing starts after midnight, the sea goes flat as glass, and you can't move, not a finger, "
                         "you just stand there and listen. Then somebody puts down whatever they're holding and walks off the "
                         "side, smiling, like they've heard their mother call them in for supper."),
                     "the_singing": T(
                         "What does it sound like?",
                         "Like a choir, a big one, a hundred voices, in a church under the water. It's in a language nobody "
                         "speaks, old and slow and very beautiful. I heard it once from the end of the jetty, and I stood "
                         "there till dawn with the tears running down my face, and I don't cry. I'd have walked in, if the "
                         "jetty had been longer."),
                     "the_others": T(
                         "Is it only here?",
                         "No, and that's the bit that frightens me. I wrote to every harbourmaster I know, and Menethil wrote "
                         "back, and Booty Bay, and some goblins on the Azshara coast. Same singing, same smiling, same flat sea. "
                         "The old harbourmaster at Menethil said his town's lost a whole street of sailors to it, and he's "
                         "named the street after them."),
                 },
                 accept=("Shut the door, and don't open the window, I don't care how hot it gets in here. I'll tell you, "
                         "and then you'll go and look, and then you'll believe me."),
                 done=("The drowned come back, you know. The ones that walk off the side. The crews on the night run say "
                       "they've seen them standing in the shallows on the Tempest Shallows after dark, in their oilskins, "
                       "singing along. Go down there at night. If you see Gorrik, he still owes me a fee.")),
            dict(id="wc_dc_shallows", title="They Walk Back Up the Beach", giver="cw_harbourmaster",
                 turn_in="mh_harbourmaster", zone="Cinderwharf", level=58,
                 desc=("The sailors who walk off the side don't stay drowned. The night crews say they've seen them standing "
                       "in the shallows off Tempest Isle after midnight, in their oilskins and their harbour caps, singing "
                       "along with the choir under the water. They only come up when somebody's out looking for the song. "
                       "Go down to the Tempest Shallows after dark and put them back down. Then take what you've seen to "
                       "Harbourmaster Brannoc Stonepier in Menethil, whose town has lost a whole street to this."),
                 objectives=[{"type": "kill", "target": "Choir-Drowned", "count": 4, "zone": "Tempest Shallows",
                              "label": "Put down the drowned singing in the Tempest Shallows"},
                             {"type": "explore", "target": "Tempest Shallows", "sub": "The Tempest Shallows",
                              "radius": 8, "count": 1, "label": "Wade the shallows after midnight"},
                             {"type": "dialogue", "topics": ["the_drowned_row", "the_flooding", "the_old_man"],
                              "label": "Ask Harbourmaster Brannoc about Menethil's drowned"}],
                 topics={
                     "the_drowned_row": T(
                         "Why is it called the Drowned Row?",
                         "Because every house on it lost somebody to the singing, the first winter after the world changed. "
                         "Fourteen fishermen, in eleven nights, from one street. We named the row for them so nobody would "
                         "forget, and so nobody would buy a house on it without knowing. Nobody has, in three years."),
                     "the_flooding": T(
                         "Is the flooding part of it?",
                         "I don't know, and I've stopped pretending I do. The piers sat six feet over the water for a hundred "
                         "years, and now I bail out my office every morning. The sea's coming up, and the singing's coming up "
                         "with it, and on the bad nights the water in the harbour goes flat as a plate. I've lived by the sea "
                         "all my life, and I've never been afraid of it until now."),
                     "the_old_man": T(
                         "Has anyone here written the song down?",
                         "Ambrose Landry, the old man from the bayou, Earthborn, from somewhere called Terrebonne Parish. He's "
                         "sat on the end of the pier every bad night for three years writing down the words as he hears them, "
                         "because he says his grandmother taught him you name the thing that's calling you or it names you "
                         "first. He came to me this morning white as a sheet. Ask him why."),
                 },
                 accept=("They come up when somebody's out looking for the song, the crews say, so go and look for it. "
                         "Stand in the water, and listen, and don't walk any further than your knees."),
                 done=("You put them down on the Tempest Shallows, and they were singing as they went? Then it's the same "
                       "song, on two continents, and it's coming from the same place. Go and see Ambrose on the end of the "
                       "pier. He hasn't left it since dawn.")),
            dict(id="wc_dc_name", title="Ambrose Hears His Name", giver="mh_old_ambrose", turn_in="mh_old_ambrose",
                 zone="Menethil Harbor", level=58,
                 desc=("Ambrose Landry has sat on the end of Menethil's pier every bad night for three years, writing down "
                       "the drowned choir's hymn word by word as he hears it, in a language he doesn't speak. His grandmother "
                       "in Terrebonne Parish taught him that you name the thing that's calling you, or it names you first. "
                       "Last night, in the middle of the hymn, the choir sang his name. He's written it down in the margin "
                       "and underlined it. Sit with him on the pier."),
                 objectives=[{"type": "dialogue", "topics": ["the_words", "the_names", "his_name"],
                              "label": "Sit with Ambrose Landry on the pier"}],
                 topics={
                     "the_words": T(
                         "What have you written down?",
                         "Three years of it, every bad night, spelled the way I hear it, which is the way a Cajun boy hears "
                         "anything that isn't French. It's a hymn, slow, with a lot of verses, and the verses are different "
                         "every night but the chorus is the same. Out on the bayou we'd call a thing like that a feu follet, "
                         "a light that calls you off the path into the water. This isn't a light. This is a choir."),
                     "the_names": T(
                         "What's in the verses?",
                         "It's names, sha, and that's the part nobody else noticed, because nobody else wrote it down. Every verse is a "
                         "list of names, sailors' names, and I've matched forty of them to men who drowned since the world "
                         "changed. Then I found nine names in the verses from last spring that hadn't drowned yet. They "
                         "drowned in the summer, every one."),
                     "his_name": T(
                         "And last night?",
                         "Last night, in the third verse, slow and sweet as anything, Ambrose Landry, twice. I'm seventy-six, "
                         "and I've buried a wife and two brothers and a whole parish, and I'm not scared of dying. But I'll be "
                         "damned if I'm going to walk into the sea smiling because some dead fool in a silk robe sang my name "
                         "at me. Somebody needs to read these words."),
                 },
                 accept=("Sit on the crate, sha, and keep your feet back from the edge. It's daytime, but I don't trust the "
                         "edge any more."),
                 done=("The words aren't any language from home, and they aren't the orcs' or the trolls'. The goblins say "
                       "the elves on the Azshara coast read the old languages, the drowned ones. Take my book to them. If "
                       "they can read it, maybe they can tell me how to unsing a name.")),
            dict(id="wc_dc_words", title="A Hymn Spelled by Ear", giver="mh_old_ambrose",
                 turn_in="tl_conclave_warder", zone="Menethil Harbor", level=58, grant=["wc_dc_words"],
                 desc=("Ambrose Landry has three years of the drowned choir's hymn written down by ear, spelled the way a "
                       "Louisiana man hears a language he doesn't know, and his own name is underlined in the margin. The "
                       "goblins say the blood elves of the Sunreach Conclave at Talrendis Landing, on the Azshara coast, read "
                       "the drowned city's old tongue. Spellwarder Aelis Dawnmere keeps the Conclave's wards there. Take "
                       "Ambrose's book to her. He'd like to know how to unsing a name."),
                 objectives=[{"type": "deliver", "target": "wc_dc_words", "count": 1,
                              "label": "Take Ambrose's transcription to Spellwarder Aelis at Talrendis Landing"}],
                 accept=("Don't read it out loud, sha. I don't know what it does when it's said, and I'd rather nobody "
                         "found out on my account."),
                 done=("Give it here, quickly, and don't say any of it. I know this, I've heard this. My wards have been "
                       "turning out to sea for a month, and I thought it was the dig. It isn't the dig.")),
            dict(id="wc_dc_aelis", title="The Queen's Court Hymn", giver="tl_conclave_warder",
                 turn_in="tl_conclave_warder", zone="Talrendis Landing", level=58,
                 desc=("Spellwarder Aelis Dawnmere keeps the Sunreach Conclave's wards over the dig at Talrendis Landing, "
                       "and for a month they've been turning to point out to sea, toward the risen city of Zin-Azshari. "
                       "She's read Ambrose Landry's transcription, spelled by ear, and she's gone very pale. She knows the "
                       "hymn. Every Highborne child once learned it, and none of them has sung it in ten thousand years. Ask "
                       "her what it is."),
                 objectives=[{"type": "dialogue", "topics": ["the_hymn", "the_choir", "the_names"],
                              "label": "Ask Spellwarder Aelis about the hymn"}],
                 topics={
                     "the_hymn": T(
                         "What is the hymn?",
                         "A court hymn from Zin-Azshari, the one they sang in the drowned court every night when the city was "
                         "alive, to call the lords home from the sea. Every Highborne child learned it once. My grandmother "
                         "could sing the first verse, and she told me never to. Ambrose has written down three years of it, "
                         "spelled like a man from a swamp, and he's got every word right."),
                     "the_choir": T(
                         "Who's singing it?",
                         "The court's own choir, drowned with their city ten thousand years ago, and risen with it when it "
                         "rose. They've been singing the hymn every night since, to call the lords home, and the lords aren't "
                         "coming. So the choir calls whoever's on the water instead. And whoever comes, joins the choir. That's "
                         "the drowned you put down on the beach."),
                     "the_names": T(
                         "Why does it sing names?",
                         "The hymn has a verse where the choirmaster names everyone he's calling home. In the old court it "
                         "was the lords, one by one. Now he names whoever's on the water, a night or two before he calls them, "
                         "because a name sung in the hymn belongs to the hymn. Ambrose's name belongs to it now. The only way "
                         "to give it back is to stop the choirmaster before he sings the verse again."),
                 },
                 accept=("Shut the pavilion flap, and keep your voice down. My wards are listening to the sea, and I don't "
                         "want the sea listening back."),
                 done=("The drowned walk up our own Landing Shore at low tide now, singing, and Magistrix Emberwind has been "
                       "pretending it's sea mist. Before anybody goes into that court, the shore has to be held. The night "
                       "provisioner, Dana, knows when the tide turns wrong.")),
            dict(id="wc_dc_promenade", title="The Drowned Promenade", giver="tl_conclave_dig_magister",
                 turn_in="tl_conclave_dig_magister", zone="Talrendis Landing", level=58,
                 desc=("Magistrix Ysolde Emberwind has stopped pretending the drowned on the Landing Shore are sea mist. The "
                       "choir's dead walk up out of the sea along the old Drowned Promenade in Zin-Azshari, where the "
                       "Highborne nobles used to stroll above the water, and they come ashore from there. She wants the "
                       "promenade thinned before anyone goes into the court beyond it. The nobles who still walk it in their "
                       "rotted silks will try to stop you. Clear the promenade."),
                 objectives=[{"type": "kill", "target": "Choir-Drowned", "count": 4, "zone": "East Azshara",
                              "label": "Put down the choir's drowned on the Drowned Promenade"},
                             {"type": "kill", "target": "Promenade Noble", "count": 6, "zone": "East Azshara",
                              "label": "Put down the nobles who still walk the promenade"}],
                 accept=("The nobles are the city's own dead, and they think it's still a summer evening. The drowned "
                         "sailors are the choir's, and they're the ones singing. Kill the singers first."),
                 done=("The promenade's quieter than it's been since the city rose, and the hymn's thinner tonight, I can "
                       "hear the gaps in it. That's the choir short of voices. Dana says the tide's going to turn wrong "
                       "tonight, so you'd better go and see her.")),
            dict(id="wc_dc_shore", title="The Tide Turns Wrong", giver="tl_provisioner", turn_in="tl_provisioner",
                 zone="Talrendis Landing", level=58,
                 desc=("Provisioner Dana Whitfield ran a canteen on an oil rig in the North Sea for nine years, and she knows "
                       "tides the way other people know clocks. Tonight the tide off Talrendis Landing is going to run out "
                       "much too far, much too fast, and she knows what comes back with it now. The Conclave's guards won't "
                       "stand on the Landing Shore at night any more. Dana will keep the canteen open and the lamps lit. "
                       "Hold the shore."),
                 objectives=[{"type": "fight", "target": "wc_dc_shore", "count": 1,
                              "label": "Hold the Landing Shore when the tide turns wrong"}],
                 accept=("On the rig, when the sea went flat, you went inside and you didn't come out till it was rough "
                         "again. There's no inside here. Stand on the sand, and I'll keep the kettle on."),
                 done=("I watched from the canteen with the lamp turned down, and I've never seen anything like it, and I "
                       "worked nine winters in the North Sea. They all fell facing the same way. Aelis says that's where the "
                       "choirmaster is.")),
            dict(id="wc_dc_court", title="The Choirmaster", giver="tl_provisioner", turn_in="tl_conclave_warder",
                 zone="Talrendis Landing", level=59,
                 desc=("The choir's drowned all fell facing the same way, out over the water toward the drowned court of "
                       "Zin-Azshari, where the Highborne choirmaster still beats time on the steps after ten thousand years. "
                       "He's the one who sings the names. Ambrose Landry's is in his next verse. Spellwarder Aelis says the "
                       "hymn stops when he does, and every name in it goes back to the one it belongs to. Go into the "
                       "drowned court and stop the choirmaster."),
                 objectives=[{"type": "fight", "target": "wc_dc_court", "count": 1,
                              "label": "Stop the choirmaster in the drowned court"}],
                 accept=("When you walk in, he'll change the hymn and sing a name at you, to see if it holds. Don't listen "
                         "to whose name it is. Whatever you do, don't stop walking."),
                 done=("It stopped, it stopped, my wards have turned back round and they're pointing at the dig, where they "
                       "should be. I heard it stop from here, all the way across the water. Every harbour on three "
                       "continents heard it stop tonight. Dana's packing a basket for Menethil. Go with it, and tell Ambrose his name is his own again.")),
            dict(id="wc_dc_unsung", title="Unsung", giver="tl_provisioner", turn_in="mh_old_ambrose",
                 zone="Talrendis Landing", level=59,
                 desc=("The drowned choir under Zin-Azshari has stopped singing for the first time in three years, and every "
                       "harbour on three continents heard the silence. Ambrose Landry's name, sung in the choirmaster's "
                       "last verse, belongs to him again. He's on the end of Menethil's pier, where he's been every bad night "
                       "for three years, waiting to hear it stop. Go back to Menethil and sit with him. He has the whole hymn "
                       "in his book, and he's decided what to do with it."),
                 objectives=[{"type": "dialogue", "topics": ["the_silence", "the_book", "the_row"],
                              "label": "Sit with Ambrose on the pier"}],
                 topics={
                     "the_silence": T(
                         "Did you hear it stop?",
                         "At a quarter past two, by my watch, which stopped in Terrebonne three years ago and which I wind "
                         "anyway. The sea went rough again, all at once, ordinary rough, slapping on the pilings like it "
                         "always did. I sat here and laughed till I cried. A fisherman came out to see if I was dying."),
                     "the_book": T(
                         "What will you do with the book?",
                         "Burn it, every page except one. Three years of a dead man's hymn I don't need, and I don't want "
                         "anybody reading it out loud by mistake. The one page I'm keeping is the one with all the names on "
                         "it, the sailors the choir took, every one I could match. They're going on a board at the end of the "
                         "Drowned Row."),
                     "the_row": T(
                         "What about the Drowned Row?",
                         "Fourteen names from Menethil, nineteen from Cinderwharf, a hundred from all over. My grandmother said "
                         "you name the dead out loud on All Saints' so they know where home is. I'm going to read them out on "
                         "the pier every year, all of them, in my terrible French and my worse English. Mine isn't on the "
                         "list, and that's the first time in my life I've been glad to be left off something."),
                 },
                 accept=("Ambrose is on the end of the pier, where he always is. Take him the basket, and sit with him, and "
                         "keep both feet on the boards."),
                 done=("Here, take these, they came out of the drowned court, and Aelis sent them on with a note that says "
                       "nobody in the Conclave will touch them. I'll touch them. I'm seventy-six and I've had my name sung by "
                       "a dead elf. Nothing frightens me now except the price of crawfish."),
                 rewards=[
                     dict(slot="polearm", kind="weapon", type="polearm", ident="agility",
                          name="Choirmaster's Conducting Spear", icon="gear_inv_spear_05",
                          flavour="A long Highborne staff-spear of drowned coral and silver that once beat time for a choir "
                                  "of the dead. It's quiet now, and it hums only when the tide turns."),
                     dict(slot="legs", kind="armor", type="mail", ident="healer", name="Oilskins of the Drowned Row",
                          icon="gear_inv_pants_02",
                          flavour="Sailor's oilskin leggings sewn with fourteen knots, one for each fisherman of "
                                  "Menethil's Drowned Row. They never get wet."),
                     dict(slot="ring", kind="armor", type=None, ident="shadow", name="Ambrose's Unsung Ring",
                          icon="gear_inv_jewelry_ring_13",
                          flavour="A plain iron ring from a Louisiana bait shop, engraved on the inside with a name that "
                                  "belongs to the man who wore it, and to nobody else."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE GOAT (30-36), weird and funny: Tarren Mill, the Aspen Wilderness, Freewind Post, Booty Bay, Low Hoist and the
    # North Shardcut in the sky, then Freewind again. Dafydd Prys came through from Snowdonia with one thing, his Welsh
    # mountain goat Myfanwy, and she's gone. She turns up on the highest thing in every place she goes: a wyvern, the
    # Broken Lift, Freewind's rope bridges, Booty Bay's crane, a quarry lift in the sky. Nobody knows how she travels.
    # Every time something has her cornered, she climbs out of reach and looks down at it. Nobody kills the goat. She
    # ends up an honorary citizen of Freewind, checking the bridge ropes every morning with Bridge-Keeper Oda.
    # =================================================================================================================
    CHAINS["the_goat"] = dict(
        title=("{name}, Friend of Myfanwy", "Earned chasing a Welsh mountain goat across three continents."),
        people=[
            ("wc_dafydd_prys", "Dafydd Prys", "Tarren Mill", "The Mill Yard", None, "human", "male", 3,
             "Llanberis, under Snowdon, sheep and goats and a bit of slate when there was slate. If you've seen a "
             "white goat with one bent horn standing somewhere she shouldn't be, that's mine, and I'd like her back."),
        ],
        creatures={
            "Ledge Crag-Crow": dict(template="beast_fast", level=(34, 35), kit="ashcrown_raven", sprite="vulture_3",
                                    zones=["The North Shardcut"], subs=["The Cutting Ledges"], chance=0.45),
        },
        items={
            "wc_gt_writ": (
                "Myfanwy's Writ of Freewind",
                "A strip of painted hide from the elders of Freewind Post, declaring one white goat with a bent horn an "
                "honorary citizen of the Needles, with all the rights of the bridges. One corner has been chewed off, "
                "and the elders say that's how she signed it."),
        },
        fights={
            "wc_gt_lift": dict(
                zone="The Aspen Wilderness", sub="The Broken Lift", level=31, scales=False,
                waves=[["Redscrub Scavenger", "Redscrub Scavenger"],
                       ["Ashcrown Raven", "Redscrub Scavenger", "Ashcrown Raven"],
                       ["Seam-Struck Kodo", "Redscrub Scavenger"]],
                intro=("A white goat with one bent horn is standing on the very top of the Broken Lift's tower, on a beam "
                       "about as wide as a hand, chewing. The scavengers of the lift yard have her cornered, or think they "
                       "do. They're circling the tower's foot and yapping up at her, and she's looking down at them the "
                       "way a duchess looks at a puddle."),
                between=["The first of the scavengers go down. The goat hasn't stopped chewing, and she's moved one foot "
                         "to get a better view.",
                         "Something big comes stamping out of the seam toward the tower, and the goat finally looks "
                         "interested."],
                won=("The lift yard is quiet. You look up for the goat, and the beam is empty, and a moment later a stone "
                     "rattles down the cliff from somewhere much higher up. She's on the rim, against the sky, and then "
                     "she isn't."),
                where="the Broken Lift in the Aspen Wilderness"),
            "wc_gt_span": dict(
                zone="Freewind Post", sub="The Long Mesa", level=32, scales=False,
                waves=[["Sheerwing Harpy", "Sheerwing Harpy"],
                       ["Thermal Vulture", "Sheerwing Harpy", "Thermal Vulture"],
                       ["Sheerwing Rooktender", "Sheerwing Harpy"]],
                intro=("The goat is in the very middle of the third span, where the bridge sags lowest over nothing at "
                       "all, eating the handrope. The Sheerwing harpies have spotted her from the Needle's Eye, and they "
                       "think she's dinner. They come down out of the sun shrieking, and the goat doesn't even look up."),
                between=["The first harpies fall away down the Needles. The goat has eaten another foot of handrope.",
                         "The vultures are circling lower, and the harpies have sent for their rooktender. The goat "
                         "bleats once, at you, as if you're late."],
                won=("The sky's clear. The goat walks off the far end of the span as if nothing happened, and climbs "
                     "straight up the side of the goblin cargo balloon tethered at the Landing, and the balloon casts off "
                     "for the coast. Bridge-Keeper Oda is staring at the chewed handrope as if it's personally insulted "
                     "her."),
                where="the rope bridges over Freewind"),
            "wc_gt_quay": dict(
                zone="Booty Bay", sub="The East Quay", level=35, scales=False,
                waves=[["Spit Scavenger Crab", "Spit Scavenger Crab"],
                       ["Bloodsail Swab", "Bloodsail Swab"],
                       ["Bloodsail Swab", "Spit Scavenger Crab", "Bloodsail Swab"]],
                intro=("The goat has come down off the crane at last, for a cabbage, and the whole East Quay wants her. "
                       "The crabs off the spit want the cabbage, and a crew of Bloodsail swabs has rowed in under the "
                       "pilings, because a ship's goat brings luck and a goat that climbs rigging is worth a fortune. They "
                       "come up the ladders with a net."),
                between=["The crabs scuttle back off the quay. The goat finishes the cabbage and starts on the net.",
                         "More swabs come over the edge with a bigger net. The goat backs up onto a stack of crates, and "
                         "then onto a higher stack, with great dignity."],
                won=("The Bloodsail are back in their boat, rowing hard, and their net's in the harbour. The goat is on "
                     "top of the tallest crate on the quay, the one with the Steamwheedle crystal seal on it, the one the "
                     "crane is about to lift. Durgo shouts something in orcish, and the crane lifts anyway."),
                where="the East Quay of Booty Bay"),
        },
        quests=[
            dict(id="wc_gt_gone", title="Myfanwy", giver="wc_dafydd_prys", turn_in="wc_dafydd_prys",
                 zone="Tarren Mill", level=30,
                 desc=("Dafydd Prys kept sheep and goats on the slopes under Snowdon, and when the world changed he came "
                       "through with one thing, his Welsh mountain goat Myfanwy. She's eleven, white, with one bent horn, "
                       "and she's been the only thing in this world he knew from the last one. Three nights ago she was "
                       "standing on the ridge of Tarren Mill's roof, which nobody has ever managed to get onto. In the "
                       "morning she was gone. Ask Dafydd about her."),
                 objectives=[{"type": "dialogue", "topics": ["myfanwy", "the_roof", "up"],
                              "label": "Ask Dafydd Prys about his goat"}],
                 topics={
                     "myfanwy": T(
                         "Tell me about Myfanwy.",
                         "Welsh mountain goat, eleven years old, white as a bridal sheet, with one horn bent where she "
                         "tried to argue with a slate wagon. She's clever and she's rude and she's eaten two of my coats. "
                         "My mam had her mother, and my nain had hers. When I woke up in this place she was standing on my "
                         "chest, looking down at me, as if it was my fault."),
                     "the_roof": T(
                         "How did she get on the mill roof?",
                         "Nobody knows, and I've had the miller and his whole family out looking at it. There's no ladder, "
                         "there's no tree, the wall's sheer and the roof's slick with moss. She was standing on the very "
                         "ridge at sunset, chewing a bit of thatch, looking at the mountains to the south. I've seen that "
                         "look before, and I've never liked what comes after it."),
                     "up": T(
                         "Where would she go?",
                         "Up, bach, always up. A mountain goat doesn't go anywhere, she goes higher, and when she's at the "
                         "top of one thing she looks round for a taller thing. On Snowdon she used to stand on the summit "
                         "cairn and stare at the tourists till they gave her their sandwiches. In a world this size she "
                         "could be on top of anything."),
                 },
                 accept=("Sit on the trough, it's the only thing here she hasn't stood on. I'll tell you about her, and "
                         "you'll think I'm daft, and you'll be right."),
                 done=("The wind-rider at the roost, Ghulrak, was shouting about his wyvern the morning she went, and I "
                       "didn't listen, because I was shouting about my goat. Now I'm thinking we were shouting about the "
                       "same thing.")),
            dict(id="wc_gt_wyvern", title="Something on the Wyvern", giver="wc_dafydd_prys",
                 turn_in="tarren_mill_flight_master", zone="Tarren Mill", level=30,
                 desc=("The morning Myfanwy vanished from Tarren Mill, Wind-Rider Ghulrak at the roost was shouting about "
                       "his wyvern, and Dafydd Prys was too busy shouting about his goat to hear. Dafydd has a terrible "
                       "feeling the two of them were shouting about the same thing. The wyvern roost stands on the hill "
                       "above the mill yard, and it's the tallest thing in the town. Look at the mill roof she stood on, "
                       "then climb up to the roost. Ask Ghulrak what he was shouting about."),
                 objectives=[{"type": "explore", "target": "Tarren Mill", "sub": "The Mill Yard", "radius": 8,
                              "count": 1, "label": "Look at the mill roof Myfanwy stood on"},
                             {"type": "dialogue", "topics": ["the_landing", "the_passenger", "the_zeppelin"],
                              "label": "Ask Wind-Rider Ghulrak what he was shouting about"}],
                 topics={
                     "the_landing": T(
                         "What happened to your wyvern?",
                         "She came in from the night run to the coast with her ears flat and her eyes rolling, and she "
                         "wouldn't land. Twenty years I've flown wyverns, and I've never seen one frightened of a roost. "
                         "She circled the hill three times screaming. When she finally came down she lay on her belly and "
                         "wouldn't get up till noon."),
                     "the_passenger": T(
                         "Was something on her?",
                         "A goat, standing up, on the saddle, all four feet together, like a statue on a plinth. It must "
                         "have climbed onto her from the mill roof when she flew low over the town at dusk. It rode her all "
                         "the way to the coast and back, standing up, in a crosswind. When the wyvern landed, it stepped "
                         "off onto the roost, looked at me, and ate my flight log."),
                     "the_zeppelin": T(
                         "Where did it go?",
                         "The goblins' zeppelin was moored at the tower that morning, bound for Kalimdor, and the goat "
                         "walked up the mooring line. Not the gangplank, the line, at an angle a spider would think twice "
                         "about. The crew sent word from the far side that it got off on the cliffs over the Aspen chutes "
                         "and went straight up the rock. I sent the wyvern to the healer."),
                 },
                 accept=("Ghulrak's at the roost on the hill, and he's in a temper. Ask him nicely about his wyvern, and don't "
                         "mention goats until he does."),
                 done=("The chute runners in the Aspen Wilderness will know where she is, they run every ledge on that "
                       "rim. Tell the farmer his goat's flown further than most orcs I know. Then go, because I don't want "
                       "her coming back here.")),
            dict(id="wc_gt_lift", title="The Top of the Broken Lift", giver="tarren_mill_flight_master",
                 turn_in="asp_rim_runner", zone="Tarren Mill", level=31,
                 desc=("Myfanwy rode a wyvern standing up, ate the flight log, walked up a zeppelin's mooring line, and got "
                       "off on the cliffs over the Aspen Wilderness. Runner Ash Winterfall runs the chutes along the rim "
                       "there, and he's sent word down the line about a white goat standing on top of the Broken Lift. The "
                       "lift yard's scavengers have her cornered, or they think they do. Go to the Aspen Wilderness and get "
                       "them away from her. Nobody's to hurt the goat."),
                 objectives=[{"type": "fight", "target": "wc_gt_lift", "count": 1,
                              "label": "Drive the scavengers away from the goat on the Broken Lift"}],
                 accept=("Take the zeppelin, and walk up the gangplank like a normal person. If you see that goat, don't "
                         "let her near my birds."),
                 done=("You went up to save the goat, and the goat left you standing there? That's about right. I've been "
                       "chasing her along the rim for two days, and she's the only thing up here faster than me.")),
            dict(id="wc_gt_rim", title="Faster Than the Runner", giver="asp_rim_runner", turn_in="fw_bridge_keeper",
                 zone="The Aspen Wilderness", level=32,
                 desc=("Runner Ash Winterfall takes the chutes along the Aspen rim faster than anyone alive, and Myfanwy "
                       "has beaten him to the top of every one of them for two days. The Rimcliff harpies have noticed her "
                       "too, and they've been trying to knock her off the ledges to see if she'll break. Ash wants the "
                       "harpies thinned, because she won't stop climbing and he can't keep up. He thinks she's heading "
                       "south along the rim toward the tallest thing she can see, which is the Needles. Then go on to "
                       "Freewind Post and warn Bridge-Keeper Oda."),
                 objectives=[{"type": "kill", "target": "Rimcliff Harpy", "alt_targets": ["Rimcliff Harpy Windcaller"],
                              "count": 6, "zone": "The Aspen Wilderness",
                              "label": "Drive the Rimcliff harpies off the goat's ledges"},
                             {"type": "dialogue", "topics": ["the_spans", "the_rope", "the_goat"],
                              "label": "Warn Bridge-Keeper Oda at Freewind Post"}],
                 topics={
                     "the_spans": T(
                         "What do you keep here?",
                         "Three spans, rope and plank, slung between the mesas of Freewind over a drop you could lose a "
                         "kodo in without hearing it land. I check every rope on all three every morning before anyone "
                         "crosses, and it takes two hours. Nobody's ever asked me to, and nobody's ever thanked me. Nobody's "
                         "ever fallen, either."),
                     "the_rope": T(
                         "Has anything strange happened?",
                         "Yesterday morning a handrope on the third span had been chewed half through, right in the middle "
                         "where it sags lowest. I thought it was the harpies, and I spent the afternoon splicing it. This "
                         "morning it was chewed again, in a different place, and there were hoofprints on the planks. Small "
                         "ones, cloven, going out to the middle and not coming back."),
                     "the_goat": T(
                         "There's a goat coming.",
                         "Then there's a goat on my bridge already, and I've been splicing rope after her for two days like "
                         "a fool. She'll be out in the middle of the third span, where the wind's worst and the harpies can "
                         "see her. The Sheerwing flock will have her off that bridge by noon. If she goes over, she'll take "
                         "my handrope with her."),
                 },
                 accept=("Kill the harpies first, or she'll climb somewhere even they can't follow, and I'll lose her for "
                         "good. Then run south, because she won't wait for either of us."),
                 done=("The middle of the third span, and the Sheerwing flock already circling. I'll hold the near end. "
                       "You get out there and keep them off her, and if you can, stop her eating my bridge.")),
            dict(id="wc_gt_span", title="The Third Span", giver="fw_bridge_keeper", turn_in="fw_bridge_keeper",
                 zone="Freewind Post", level=32,
                 desc=("Myfanwy is standing in the middle of the third rope bridge over Freewind Post, where it sags "
                       "lowest over the drop, eating the handrope. Bridge-Keeper Oda has spent two days splicing rope "
                       "after her. The Sheerwing harpies from the Needle's Eye have seen her and think she's dinner. Oda "
                       "will hold the near end of the span. Go out onto the bridge and keep the harpies off the goat."),
                 objectives=[{"type": "fight", "target": "wc_gt_span", "count": 1,
                              "label": "Keep the harpies off Myfanwy on the third span"}],
                 accept=("Walk in the middle of the planks, and don't touch the handropes, half of them are chewed. If you "
                         "fall, I'll be very upset, because it'll mean I missed one."),
                 done=("She went up the side of the goblin balloon like it was a ladder, and the balloon's bound for Booty "
                       "Bay with a cargo of hides. I've never seen anything climb like that, not even the harpies. I think "
                       "I'm in love with that goat.")),
            dict(id="wc_gt_crane", title="On Top of the Crane", giver="fw_bridge_keeper",
                 turn_in="bootybay_crane_hand", zone="Freewind Post", level=34,
                 desc=("Myfanwy climbed the side of a goblin cargo balloon at Freewind's landing and sailed away to Booty "
                       "Bay on top of a load of hides. Bridge-Keeper Oda has written to the bay's harbour office, and the "
                       "harbour office has written back in capital letters. There's a goat on top of the big crane on the "
                       "quay, and she won't come down. Crane-Hand Durgo works that crane. Go to Booty Bay and ask him what "
                       "she's doing up there."),
                 objectives=[{"type": "dialogue", "topics": ["the_crane", "the_goat_above", "the_cabbage"],
                              "label": "Ask Crane-Hand Durgo about the goat on his crane"}],
                 topics={
                     "the_crane": T(
                         "What's she doing up there?",
                         "Standing on the very tip of the jib, ninety feet over the harbour, chewing. She's been there two "
                         "days, and I can't swing the arm, because if I swing the arm she moves, and if she moves the whole "
                         "bay screams. Every cargo on the quay is waiting. The Baron's man has been down here twice to ask "
                         "me if I've tried asking her nicely."),
                     "the_goat_above": T(
                         "Has anyone tried to get her down?",
                         "Three goblins on a rope, a troll with a fishing net, and a gnome who thought he could talk to her. "
                         "The goblins are in the infirmary and the troll is in the harbour. The gnome she ate a bit of. "
                         "Nobody's tried again since."),
                     "the_cabbage": T(
                         "What would bring her down?",
                         "A cabbage, I reckon, a big one. She came down halfway this morning when the market girl went past "
                         "with a barrow of them, and then went back up when the girl screamed. I've got one in my cabin, "
                         "saved, because I'm not stupid. Trouble is, the minute she's on the quay, every crab and pirate in "
                         "the bay is going to want her."),
                 },
                 accept=("Tell Durgo to try a cabbage, because I've heard what the harbour office tried. Then bring me "
                         "word she's safe, or don't, and I'll go on worrying."),
                 done=("Stand under it once and you won't do it twice, I always say. With her up there, nobody'll stand "
                       "under it at all. Get your cabbage ready.")),
            dict(id="wc_gt_quay", title="A Cabbage on the East Quay", giver="bootybay_crane_hand",
                 turn_in="bootybay_crane_hand", zone="Booty Bay", level=35,
                 desc=("Myfanwy has stood on the tip of Booty Bay's big crane for two days, and every cargo on the quay is "
                       "waiting for her. Crane-Hand Durgo thinks a cabbage will bring her down. The trouble is that the "
                       "crabs off the spit want the cabbage, and the Bloodsail want the goat, because a goat that climbs "
                       "rigging is worth a fortune as a ship's goat. Durgo's going to put the cabbage on the East Quay. Keep "
                       "everybody else away from her while she eats it."),
                 objectives=[{"type": "fight", "target": "wc_gt_quay", "count": 1,
                              "label": "Keep the crabs and the Bloodsail off Myfanwy on the East Quay"}],
                 accept=("Here's the cabbage, and it's the best one I could find, so don't you eat it either. When she's "
                         "on the quay, I'll lower the arm. Don't let them get a net on her."),
                 done=("She was on the crystal crate when I lifted it, and the crate was going on the sky barge, and now "
                       "she's on the sky barge. I've worked this crane for six years. I've never lifted anything that waved "
                       "at me.")),
            dict(id="wc_gt_hoist", title="Up and Down the Hoist", giver="bootybay_crane_hand", turn_in="sc_liftmaster",
                 zone="Booty Bay", level=35,
                 desc=("Myfanwy rode a crate of crystal off Booty Bay's East Quay and onto a sky barge, and the sky barge "
                       "was bound for the quarry at Low Hoist in Caelora. Crane-Hand Durgo has never lifted anything that "
                       "waved at him before. Liftmaster Cobb Ainsley runs the quarry lifts at Low Hoist, and a crate that "
                       "came up the lift last week had a goat on it. Nobody's been able to get her off the lift since. Go "
                       "to Low Hoist and ask the liftmaster."),
                 objectives=[{"type": "explore", "target": "Low Hoist", "sub": "The Pit", "radius": 8, "count": 1,
                              "label": "Look down the pit at Low Hoist"},
                             {"type": "dialogue", "topics": ["the_lift", "the_ledges", "the_crows"],
                              "label": "Ask Liftmaster Cobb Ainsley about the goat on his lift"}],
                 topics={
                     "the_lift": T(
                         "Is she still on the lift?",
                         "She rode it up and down for six days, on top of the cage, every trip, all day. The crews started "
                         "timing their shifts by her, and the quarrymaster wanted to put her on the payroll. Then yesterday "
                         "she got off at the top and walked up the cliff above the cutting ledges. That's where the crag-crows "
                         "nest."),
                     "the_ledges": T(
                         "How high are the ledges?",
                         "High enough that the quarry stopped cutting there, because the wind takes the cutters off. Above "
                         "them there's nothing but the cliff and the sky, and she's standing on the top ledge looking at the "
                         "islands. I don't know how she got up there, and I've stopped asking how she does anything. She's "
                         "a goat in the sky, and the sky seems to suit her."),
                     "the_crows": T(
                         "Are the crows dangerous?",
                         "To a cutter, very, they're big and mean and they go for the eyes, and these ones aren't the "
                         "ordinary sort. They came in on the wind a few nights ago, bigger than anything we've had on the "
                         "ledges. They've been diving at her all morning, and she's been butting them out of the air. She's "
                         "winning, but she's eleven, and she's tired."),
                 },
                 accept=("Cobb runs the lifts at Low Hoist, and he talks about that goat to anyone who'll listen. Mind the "
                         "edge of the pit when you find him."),
                 done=("Go up to the ledges and get those crows off her. When she's done with the ledges, Jory's skiffs "
                       "are the only thing higher, and I think she knows it.")),
            dict(id="wc_gt_crows", title="Crag-Crows on the Ledges", giver="sc_liftmaster", turn_in="sc_skiffmaster",
                 zone="Low Hoist", level=36,
                 desc=("Myfanwy left the quarry lift at Low Hoist and climbed the cliff above the cutting ledges of the "
                       "North Shardcut, where the wind takes the cutters off. A flock of crag-crows came in on the wind a "
                       "few nights ago, bigger and meaner than anything the quarry's seen. They've been diving at her all "
                       "morning, and she's been butting them out of the air, but she's eleven and she's tired. Go up to the "
                       "cutting ledges and drive the crows off. Then find Skiffmaster Jory Penrose, because his skiffs are "
                       "the only thing higher than the cliff."),
                 objectives=[{"type": "kill", "target": "Ledge Crag-Crow", "count": 6, "zone": "The North Shardcut",
                              "label": "Drive the crag-crows off the cutting ledges"},
                             {"type": "dialogue", "topics": ["the_skiff", "the_island", "the_way_home"],
                              "label": "Ask Skiffmaster Jory Penrose where she went"}],
                 topics={
                     "the_skiff": T(
                         "Did the goat come here?",
                         "She walked off the top of the cliff onto my skiff as it went past the ledges, about a yard of fresh "
                         "air between them, as calm as a vicar getting on a bus. Then she stood on the prow all the way out "
                         "to the anchor islands. My crew wanted to throw her off. I said anybody who could make that jump "
                         "had paid her fare."),
                     "the_island": T(
                         "Where did she go?",
                         "To the highest island on the run, the one with the anchor stone on top, and she climbed the anchor "
                         "stone. She stood on the very top of it for an hour, looking at everything, and you could see the "
                         "whole of Caelora from there. Then she bleated once, quite loud, and climbed down. I think she'd "
                         "finally run out of up."),
                     "the_way_home": T(
                         "Where is she now?",
                         "She got back on my skiff for the return, and at the quarry she walked straight onto the sky barge "
                         "going down to the trading balloons. I asked the barge where it was bound, because I'd got fond of "
                         "her, and it was Freewind. She'd been looking at the Needles the whole time she stood on that stone. "
                         "I think she's picked her mountain."),
                 },
                 accept=("Go up to the ledges and get those crows off her, before she falls off with one of them. They're "
                         "not from round here, and nobody's sorry to see them go."),
                 done=("She's bound for Freewind, I'd put money on it. Go after her, and give the old girl my regards, "
                       "because she's the best passenger I've ever had.")),
            dict(id="wc_gt_citizen", title="Citizen of the Needles", giver="sc_skiffmaster",
                 turn_in="fw_bridge_keeper", zone="Low Hoist", level=36,
                 desc=("Myfanwy stood on the highest anchor stone in Caelora for an hour, looked at everything, and decided. "
                       "She rode the sky barge down to the trading balloons and the balloon home to Freewind Post, and she "
                       "walked straight out onto the third span. Bridge-Keeper Oda has sent word that the goat's back, and "
                       "that the elders have had a meeting about her. Go back to Freewind. Oda wants to tell you what the "
                       "elders decided."),
                 objectives=[{"type": "dialogue", "topics": ["the_elders", "the_mornings", "the_farmer"],
                              "label": "Ask Bridge-Keeper Oda what the elders decided"}],
                 topics={
                     "the_elders": T(
                         "What did the elders decide?",
                         "They made her a citizen of Freewind, with all the rights of the bridges. The vote was eleven to "
                         "one, and the one was the elder she ate the hat of. They painted the writ on hide and held it out "
                         "for her to see, and she chewed the corner off. The elders say that counts as signing."),
                     "the_mornings": T(
                         "What does she do here?",
                         "She checks the ropes with me every morning, all three spans, before anyone crosses. She walks ahead "
                         "of me along the planks and stops at every frayed strand and chews it off. I've found more weak rope "
                         "in three days with her than I did in a year without her. For the first time in my life somebody "
                         "does the job with me."),
                     "the_farmer": T(
                         "What about Dafydd?",
                         "He's her family, and I won't keep what isn't mine. But she's stood on top of everything in three "
                         "continents, and this is where she came back to, so I think she's chosen. The elders have made him "
                         "a copy of the writ. Take it to him, and tell him she's well, and that he's welcome on my bridges "
                         "any morning he likes."),
                 },
                 accept=("Oda sent word down on the last barge, and she says the elders have met. Go back to Freewind, because "
                         "I think she wants to tell you herself."),
                 done=("Take him the writ, and tell him she checks my ropes, and that I'll feed her cabbage. Tell him the "
                       "middle of the third span is the best view in Kalimdor, and that she found it herself.")),
            dict(id="wc_gt_writ", title="The Best View in Kalimdor", giver="fw_bridge_keeper",
                 turn_in="wc_dafydd_prys", zone="Freewind Post", level=36, grant=["wc_gt_writ"],
                 desc=("Myfanwy is an honorary citizen of Freewind Post, with all the rights of the bridges, and she signed "
                       "the writ herself by eating the corner off it. She checks the rope bridges with Bridge-Keeper Oda "
                       "every morning, and she's never looked happier. The elders have made a copy of the writ for her "
                       "family. Dafydd Prys is still standing in the mill yard at Tarren Mill, looking at the roof. Take him "
                       "the writ, and tell him where his goat chose to live."),
                 objectives=[{"type": "deliver", "target": "wc_gt_writ", "count": 1,
                              "label": "Take Myfanwy's writ to Dafydd Prys in Tarren Mill"},
                             {"type": "dialogue", "topics": ["the_writ", "the_view", "visiting"],
                              "label": "Tell Dafydd where Myfanwy chose to live"}],
                 topics={
                     "the_writ": T(
                         "She's a citizen of Freewind.",
                         "A citizen, is she, with the rights of the bridges. That's more than they ever gave me in "
                         "Llanberis, and I paid the council tax. Look at that corner, though, that's her teeth, I'd know them "
                         "anywhere. She ate my mam's wedding hat in exactly that shape."),
                     "the_view": T(
                         "She's happy there.",
                         "Of course she's happy, she's a mountain goat on a bridge over nothing in a wind that would take "
                         "your teeth out. That's heaven to her, mun. On Snowdon she'd stand on the summit cairn for hours "
                         "watching the weather come in off the sea. She's found herself a bigger summit, and somebody to "
                         "walk the ridge with, and I'm glad."),
                     "visiting": T(
                         "Will you go and see her?",
                         "I will, in the spring, on a wyvern, if Ghulrak's beast will have me, which I doubt. I'll stand at "
                         "the end of that bridge and she'll look at me the way she always did. Then she'll eat my coat, and "
                         "I'll know she remembers me. That's all I wanted, really, to know where she was."),
                 },
                 accept=("Don't let her eat it on the way, she can smell her own writing. And mind the wyvern, it still "
                         "won't land with its ears up."),
                 done=("Here, these came out of the trunk I woke up next to, and I've no use for half of them, because "
                       "I'm a shepherd, not a hero. Have whichever suits you best. And if you're ever in Freewind, give her a cabbage from "
                       "me."),
                 rewards=[
                     dict(slot="staff", kind="weapon", type="staff", ident="spirit_healer",
                          name="Dafydd's Shepherd's Crook", icon="gear_inv_staff_13",
                          flavour="A hazel crook from the slopes under Snowdon, its handle worn smooth by three "
                                  "generations of Prys hands. One end has been chewed."),
                     dict(slot="feet", kind="armor", type="leather", ident="agility",
                          name="Bridge-Walker's Soft Boots", icon="gear_inv_boots_03",
                          flavour="Freewind bridge boots, soft-soled for the planks. Whoever wears them never once "
                                  "looks down."),
                     dict(slot="neck", kind="armor", type=None, ident="tank", name="Myfanwy's Bell",
                          icon="gear_inv_jewelry_necklace_08",
                          flavour="A little brass goat bell on a leather strap, with a dent where it met a slate wagon. "
                                  "It rings on its own whenever there's somewhere higher to go."),
                 ]),
        ],
    )

    # =================================================================================================================
    # GORZA'S GUIDE (44-50), comedy: Kargath, Thorium Point, Steamwheedle Port, Booty Bay, Halcyon Rest, Low Hoist and
    # Freewind. Gorza the Trader sells water at Kargath and has buried enough customers to have opinions. She's writing
    # Gorza's Guide to Not Dying Out There, which rates every inn in the world out of five water skins, and you're her
    # inspector. Every innkeeper she's reviewed takes it personally. By the end they've all written back, and every
    # review is of Gorza's water stall.
    # =================================================================================================================
    CHAINS["gorzas_guide"] = dict(
        title=("{name} the Inspector", "Earned inspecting every inn in the world for Gorza's Guide."),
        people=[],
        creatures={},
        items={
            "wc_gr_bottle": (
                "A Bottle of Holga's Black Spirit",
                "Brewer Holga Kettlecrown's latest try at the Icelanders' caraway liquor, corked with wax and labelled "
                "Attempt Thirty-One. The cork is warm, and the bottle hums very faintly."),
            "wc_gr_reviews": (
                "A Bundle of Reviews",
                "Seven letters tied with string, one from every innkeeper Gorza reviewed, and every one of them is a "
                "review of Gorza's water stall at Kargath. Most of them are written in a very firm hand."),
        },
        fights={
            "wc_gr_brawl": dict(
                zone="Booty Bay", sub="The Inn Deck", level=48, scales=False,
                waves=[["Bloodsail Swab", "Bloodsail Swab"],
                       ["Bloodsail Cannoneer", "Bloodsail Swab", "Bloodsail Swab"],
                       ["Bloodsail Bosun", "Bloodsail Cannoneer"]],
                intro=("Gorza's review of the Booty Bay inn deck says, in full, stabbed twice, would stay again. You've "
                       "barely sat down with your notebook when a Bloodsail swab reads it over your shoulder, decides "
                       "he's one of the stabbings, and takes offence. The whole deck stands up. Somebody throws a chair, "
                       "and the quay bookie starts taking bets."),
                between=["The first of them go over the rail into the harbour. The bookie shortens your odds.",
                         "The Bloodsail send for their bosun, who's been drinking since noon and is very angry about it. "
                         "Somebody has started a song."],
                won=("The deck is quiet, apart from the dripping. The swabs are in the harbour, the bosun is under a "
                     "table, and the barmaid has already started sweeping up the glass as if this happens every night, "
                     "which it does. You write one word in the notebook, and the word is accurate."),
                where="the inn deck at Booty Bay"),
        },
        quests=[
            dict(id="wc_gr_guide", title="Gorza's Guide to Not Dying Out There", giver="kg_general",
                 turn_in="kg_general", zone="Kargath", level=44,
                 desc=("Gorza the Trader sells water to travellers at Kargath, and she's buried enough customers to have "
                       "opinions about how people die out there. Most of them, she says, die tired, hungry and badly "
                       "rested, and an inn is the difference. So she's writing a book. It rates every inn in the world out "
                       "of five water skins, and she needs an inspector who travels. Ask her about the Guide."),
                 objectives=[{"type": "dialogue", "topics": ["the_guide", "the_scale", "the_inspector"],
                              "label": "Ask Gorza about her Guide"}],
                 topics={
                     "the_guide": T(
                         "What's the Guide?",
                         "Gorza's Guide to Not Dying Out There, in one volume, with pictures, if I can find somebody who "
                         "draws. Every inn from here to the sky, what the beds are like, whether the soup's honest, whether "
                         "anybody will stab you. People read it, they sleep somewhere decent, they live long enough to buy "
                         "more water from me. It's not kindness, it's business, and it's also kindness."),
                     "the_scale": T(
                         "How do you rate them?",
                         "Out of five water skins, because water's the only thing that matters out here. My sister Shagra's "
                         "inn across the yard got four, which is a very good score from me, and she's not speaking to me. "
                         "I took one off for the soup. It's our mother's recipe, and she makes it wrong."),
                     "the_inspector": T(
                         "Why did you pick me?",
                         "Because you travel, and you've got a face that innkeepers tell things to, and you're not my "
                         "sister. I'll give you my notes and you'll check every review is still true. Some of them I wrote "
                         "from memory, and some of them I wrote from very bad memory. Start with Shagra, and duck."),
                 },
                 accept=("Buy some water first, I'm not having my own inspector die of thirst. Then sit on that barrel and "
                         "I'll tell you what I'm doing."),
                 done=("Here are my notes, and here's a pencil, and here's a second pencil for when you break the first one "
                       "on Shagra. She's across the yard at the Last Water. Tell her the review stands.")),
            dict(id="wc_gr_shagra", title="Four Water Skins", giver="kg_general", turn_in="kg_innkeeper",
                 zone="Kargath", level=44,
                 desc=("Innkeeper Shagra runs the Last Water across the yard from her sister Gorza's stall, and Gorza's "
                       "Guide gave it four water skins out of five. Gorza took one off for the soup, which is their mother's "
                       "recipe, and which Gorza says Shagra makes wrong. Shagra says the soup is right and the recipe's "
                       "wrong, because their mother never had crag lizard to work with. She wants a proper pot of it made "
                       "for the inspector. Bring her lizard from the Badlands road, then taste the soup and decide."),
                 objectives=[{"type": "kill", "target": "Crag Lizard", "count": 8, "zone": "Badlands North",
                              "label": "Bring Shagra crag lizard from the Badlands road"},
                             {"type": "dialogue", "topics": ["the_soup", "the_sister", "the_verdict"],
                              "label": "Taste Shagra's soup and hear her side"}],
                 topics={
                     "the_soup": T(
                         "What's wrong with the soup?",
                         "Nothing's wrong with the soup, that's the point. Our mother made it with goat, because we had "
                         "goats, and out here we've got lizard, so I make it with lizard. Gorza wants it made with goat, in a "
                         "desert, by a woman with no goats. Taste it and tell me it isn't good."),
                     "the_sister": T(
                         "Do you two always argue?",
                         "Since the day she was born, and she was born second, which she's never forgiven. She sells water "
                         "on one side of the yard and I sell beds on the other, and neither of us will move. When she was "
                         "sick last winter I took her soup every day. She said it needed goat, every day."),
                     "the_verdict": T(
                         "The soup's very good.",
                         "Of course it's good, I've made it every night for nine years. Write that down, inspector, in your "
                         "neat hand, and give it to her with my compliments. Put five water skins, and underline the five. "
                         "Then go and inspect somebody else, before she comes over here to argue about it."),
                 },
                 accept=("Shagra will make you inspect it properly, so bring her lizards before you sit down. They're on the "
                         "road out of town, and they're the only thing round here that doesn't need water."),
                 done=("Five skins, underlined. She'll say you were bribed with soup, and you were, and it was worth it. "
                       "Next on her list is the dwarves at Thorium Point, who've got baths. Gorza's never had a bath in her "
                       "life, so her review should be interesting.")),
            dict(id="wc_gr_quench", title="The Quench Pool", giver="kg_innkeeper", turn_in="tp_tf_dwarf_brewer",
                 zone="Kargath", level=46,
                 desc=("Gorza's Guide reviews the Quench Pool at Thorium Point in one line, which reads, hot water, no "
                       "thank you, three skins. Innkeeper Durga Soothbrew has heard about it, and she's furious, because "
                       "the baths are the best thing between the Badlands and the Steppes. The trouble is the magma hounds. "
                       "They've been coming up the hot-spring channels from the Cauldron, and a guest got bitten in the "
                       "deep pool. Clear the hounds so the inspector can take the waters, then ask Brewer Holga about a "
                       "house drink for the Guide."),
                 objectives=[{"type": "kill", "target": "Magma Hound", "count": 6, "zone": "The Cauldron",
                              "label": "Drive the magma hounds back from the Quench Pool's channels"},
                             {"type": "dialogue", "topics": ["the_baths", "the_black_spirit", "attempt_thirty"],
                              "label": "Ask Brewer Holga about a house drink"}],
                 topics={
                     "the_baths": T(
                         "Have you been in the baths?",
                         "Every night, up to my beard, with a cold ale on the edge. Durga's baths are the only place on this "
                         "ledge where nothing's on fire on purpose. Your orc lady gave them three skins without getting in, "
                         "which is like reviewing an ale by smelling the barrel. I hope you went in."),
                     "the_black_spirit": T(
                         "What's this black liquor?",
                         "The Icelanders brought a bottle of it through, a clear spirit made with caraway that they call "
                         "black death, and they say it with love. It tastes of caraway and regret, and they drink it at "
                         "midwinter with rotten shark. I've been trying to brew it for a month, because if dwarves can make "
                         "anything, we can make this. The Icelanders say I'm getting closer, and then they cough."),
                     "attempt_thirty": T(
                         "How close are you?",
                         "Attempt thirty took the varnish off a table, so the Icelanders said it was nearly right. Attempt "
                         "thirty-one is in this bottle, and it hums, which I don't think it's supposed to. I'm not the "
                         "judge of it, and neither are the Icelanders, because they're homesick. I want somebody who knows "
                         "food to taste it, somebody honest."),
                 },
                 accept=("Durga's at the Quench Pool counting towels, and she says the review can stand if the inspector gets "
                         "in the water. Clear the channels first, and then get in. My sister never did."),
                 done=("There's a woman in Steamwheedle Port with a kitchen on the quay, a ground-walker, who rates "
                       "everything out of ten and has never given a ten. I want her opinion. Take her the bottle, and tell "
                       "her it's for the Guide, so she has to be honest.")),
            dict(id="wc_gr_ornella", title="A Second Opinion", giver="tp_tf_dwarf_brewer", turn_in="rq_ornella_ferri",
                 zone="Thorium Point", level=47, grant=["wc_gr_bottle"],
                 desc=("Brewer Holga Kettlecrown has made thirty-one attempts at the Icelanders' caraway spirit, and "
                       "attempt thirty-one hums. She wants an honest opinion from somebody who knows food, and the most "
                       "honest palate she's heard of belongs to Ornella Ferri, who runs a kitchen on the quay at Steamwheedle "
                       "Port. Ornella rates everything out of ten and has never given a ten in her life. Gorza's Guide has "
                       "a review of her kitchen too. Take her the bottle, and ask her about both."),
                 objectives=[{"type": "deliver", "target": "wc_gr_bottle", "count": 1,
                              "label": "Take Holga's bottle to Ornella Ferri at Steamwheedle Port"},
                             {"type": "dialogue", "topics": ["the_bottle", "the_scale", "the_coffee"],
                              "label": "Ask Ornella for her opinion"}],
                 topics={
                     "the_bottle": T(
                         "What do you think of Holga's spirit?",
                         "It's a three, and that's generous, and I'm only being generous because she tried thirty-one times. "
                         "In Bologna my uncle made grappa in the shed, and it was a three as well, and he went blind in one "
                         "eye. Tell her less caraway and more patience. Tell her to stop when it hums."),
                     "the_scale": T(
                         "What do you think of Gorza's scale?",
                         "Water skins, who reviews a kitchen in water skins? She gave me two, and said the coffee was the "
                         "only wet thing in the building. I've been cooking for thirty years and I've never had a review "
                         "like it. I've framed it, and it's on the wall by the door."),
                     "the_coffee": T(
                         "How is the coffee?",
                         "A six, the same as yesterday and the same as tomorrow, because the beans come off a goblin boat "
                         "that's been at sea too long. My husband says it's an eight, and my husband is wrong, as usual. "
                         "Gorza was right about the coffee, and I'll never tell her. You'll never tell her either."),
                 },
                 accept=("Wrap it in something, it's warm, and I don't trust warm. If she says it's good, she's lying, "
                         "and if she says it's bad, believe every word."),
                 done=("I'm going to write my own review of this Gorza, and you're going to take it to her. First, though, "
                       "she's sent you to Booty Bay. I've read what she said about the inn deck, and I'd like to hear if "
                       "it's still true.")),
            dict(id="wc_gr_brawl", title="Stabbed Twice, Would Stay Again", giver="rq_ornella_ferri",
                 turn_in="bootybay_quay_bookie", zone="Steamwheedle Port", level=48,
                 desc=("Gorza's Guide reviews the inn deck at Booty Bay in six words, which are stabbed twice, would stay "
                       "again. Ornella Ferri wants to know if it's still true, and so does everybody who's read it, because "
                       "the Guide's notes have been passed round the docks. Go to Booty Bay, sit on the inn deck with your "
                       "notebook, and see what happens. Somebody will almost certainly read it over your shoulder. The quay "
                       "bookie is already taking bets."),
                 objectives=[{"type": "fight", "target": "wc_gr_brawl", "count": 1,
                              "label": "Survive an evening on the inn deck at Booty Bay"}],
                 accept=("Eat before you go, because you won't get to eat there. If you're stabbed, don't let them do it "
                         "twice, or she'll say she was right."),
                 done=("Three to one against you lasting the night, and you lasted, and I'm ruined. Well, I'm not ruined, "
                       "because I bet on you as well, quietly. Write it down that the review's accurate. I'll have it "
                       "framed beside Ornella's.")),
            dict(id="wc_gr_halcyon", title="Never Been Reviewed", giver="bootybay_baron",
                 turn_in="hr_innkeeper", zone="Booty Bay", level=49,
                 desc=("The next name in Gorza's notes is the Guest Hall at Halcyon Rest, far up the river in the sky, "
                       "and the review is blank. Gorza's never been, and she's heard the beds are soft and the bells are "
                       "loud. Innkeeper Sela Marrin has had twelve beds and a roof the wind can't lift for twenty years, "
                       "and she's never once been reviewed. The pavilions where the refugees sleep have been overrun with "
                       "crashfall scuttlers off the cliffs. Clear them, then sit down with Sela."),
                 objectives=[{"type": "kill", "target": "Crashfall Scuttler", "count": 8, "zone": "The Celestial Expanse",
                              "label": "Clear the crashfall scuttlers from below the Rest"},
                             {"type": "dialogue", "topics": ["the_hall", "the_pavilions", "the_review"],
                              "label": "Sit down with Innkeeper Sela Marrin"}],
                 topics={
                     "the_hall": T(
                         "Tell me about the Guest Hall.",
                         "Twelve beds, a stove that's never gone out, and a roof my grandmother pegged down against the wind "
                         "with her own hands. I change the sheets every morning whether anybody's slept in them or not, "
                         "because you never know who's coming off the gangway. For twenty years it was nobody. Now it's "
                         "everybody, and I'm happier than I've ever been."),
                     "the_pavilions": T(
                         "Why do the refugees sleep outside?",
                         "Because the gate bell rings all night when travellers come in, and they'd rather hear it than "
                         "sleep. Most of them are from the Eighth Ring, and they had bells on every street before it fell. "
                         "I offered them the hall for nothing, and they said thank you, and they stayed in the pavilions. "
                         "I take them breakfast instead."),
                     "the_review": T(
                         "What should I write?",
                         "Write that the beds are soft, and the stove's warm, and the bell's loud, and that's the truth. "
                         "Don't write that I cried when you said you were an inspector, because I didn't. I've never had a "
                         "review before. I've never had anybody come all this way to see if I'm good."),
                 },
                 accept=("Halcyon Rest is a long way up for a review, but my bookie wants a line on it before the season. Go "
                         "and see if the beds are as soft as they say."),
                 done=("Five skins, from the Guide? I'll write to her myself, and I'll tell her about the bell. Low Hoist "
                       "is next on her list, isn't it, the quarry mess. Be kind to Arno, he knows his cooking is a "
                       "disgrace.")),
            dict(id="wc_gr_arno", title="The Worst Mess in the Sky", giver="hr_innkeeper", turn_in="sc_innkeeper",
                 zone="Halcyon Rest", level=49,
                 desc=("Gorza's Guide reviews the quarry mess at Low Hoist in two words that the builder of the Guide "
                       "wouldn't let her print, so the page just says one water skin, see me. Messkeeper Arno Tilby has "
                       "heard about the Guide all the way up in the sky, and he's been dreading the inspector for a week. "
                       "He knows his cooking's a disgrace. He feeds sixty quarrymen at dawn and dusk on dust and sky-goat, "
                       "and nobody's ever complained to his face. Go to Low Hoist and let him explain himself."),
                 objectives=[{"type": "explore", "target": "Low Hoist", "sub": "Low Hoist", "radius": 8, "count": 1,
                              "label": "Eat a meal at the Low Hoist mess"},
                             {"type": "dialogue", "topics": ["the_food", "the_crews", "the_secret"],
                              "label": "Let Messkeeper Arno Tilby explain himself"}],
                 topics={
                     "the_food": T(
                         "Why is the food so bad?",
                         "Because everything up here tastes of quarry dust, and so does everything I cook, and so do I. The "
                         "sky-goat's tough and the bread comes up the lift dry and the water tastes of crystal. I've tried "
                         "everything, and I've stopped trying. Now I just make it hot and make a lot of it."),
                     "the_crews": T(
                         "Do the crews complain?",
                         "Never once, not in eleven years, and I've waited. They come in white with dust, they eat whatever "
                         "I put in front of them, and they say thanks, Arno, every one of them. Two of them proposed to "
                         "their wives at that table, over my stew. One of them named his daughter after my bread, and I "
                         "still don't know if it was a joke."),
                     "the_secret": T(
                         "What's the secret of this place?",
                         "There isn't a secret, it's just the only warm room in the pit. Men come off the ledges half dead "
                         "with cold and fear, and there's a fire and a bowl and somebody who knows their name. That's all a "
                         "mess is. Tell your orc lady she can have the food for one skin, and the room for five."),
                 },
                 accept=("Arno will make you eat all of it before he'll say a word, and you should let him. Everybody eats it, "
                         "and they're all still alive."),
                 done=("I'm going to write her a review of her water, and so's everyone, you know, we've been writing to "
                       "each other. Tamu at Freewind's collecting them. Go and see him, and take a bun for the road, "
                       "they're terrible.")),
            dict(id="wc_gr_tamu", title="The Innkeepers Write Back", giver="sc_innkeeper", turn_in="fw_innkeeper",
                 zone="Low Hoist", level=50,
                 desc=("Every innkeeper in Gorza's Guide has heard about it, and they've been writing to each other, from "
                       "Kargath to the sky. Innkeeper Tamu at Freewind Post has been collecting the letters. They've "
                       "decided that if Gorza can review their inns, they can review her water stall. Arno Tilby says Tamu "
                       "has the whole bundle, tied with string, ready for the inspector. Go to Freewind and ask Tamu what "
                       "they wrote."),
                 objectives=[{"type": "dialogue", "topics": ["the_letters", "the_wind", "the_verdict"],
                              "label": "Ask Innkeeper Tamu what the innkeepers wrote"}],
                 topics={
                     "the_letters": T(
                         "What have they written?",
                         "Reviews of her water stall, every one of them, and they've used her scale. Shagra gave her four "
                         "skins and took one off for the attitude. Durga gave her three, for never having had a bath. "
                         "Ornella gave her a six out of ten, and then crossed it out and wrote two skins, to be fair."),
                     "the_wind": T(
                         "What did you give her?",
                         "I've never met her, so I reviewed her review of my inn, which says first night nobody sleeps. "
                         "That's true, and I've said it myself, so I gave her five skins for honesty. The wind comes under "
                         "the floor and you lie there doing arithmetic about rope. Second night you sleep fine, and so will "
                         "she, if she ever comes."),
                     "the_verdict": T(
                         "What do they add up to?",
                         "I added them, because somebody had to, and it comes to five skins exactly, on average, if you "
                         "count Arno's as a five. Arno's says the room's warm and the water's honest. He wrote it with his "
                         "thumb, because his pencil broke. Take them to her, inspector, and read them out loud."),
                 },
                 accept=("Tamu has the letters in a drawer with the spare rope. Mind the floor when you get there, because it "
                         "moves, and he says that's normal."),
                 done=("There, all seven, tied with string. Read Shagra's last, I think it's the nicest, and I don't think "
                       "she wants anyone to know.")),
            dict(id="wc_gr_reviews", title="Five Water Skins", giver="fw_innkeeper", turn_in="kg_general",
                 zone="Freewind Post", level=50, grant=["wc_gr_reviews"],
                 desc=("Every innkeeper Gorza reviewed has written her a review back, of her water stall at Kargath, using "
                       "her own scale. Innkeeper Tamu at Freewind has tied them together with string. They add up to five "
                       "water skins exactly, if you're generous with Arno's thumbprint. Shagra's is at the bottom, and Tamu "
                       "thinks it's the nicest. Take the bundle back to Gorza at Kargath and read them to her."),
                 objectives=[{"type": "deliver", "target": "wc_gr_reviews", "count": 1,
                              "label": "Take the innkeepers' reviews to Gorza at Kargath"},
                             {"type": "dialogue", "topics": ["the_reviews", "shagras", "the_book"],
                              "label": "Read the reviews to Gorza"}],
                 topics={
                     "the_reviews": T(
                         "They've reviewed your stall.",
                         "They've what, all of them, with my skins? Three from the dwarf, for never having a bath, I'll give "
                         "her that one. Two from the cook who's never had a ten, which means she likes me. One from the "
                         "bookie at Booty Bay, who says I owe him money, and I do."),
                     "shagras": T(
                         "Read me Shagra's review.",
                         "Read it out, then, I can't, my eyes are full of sand. Four skins, takes one off for the attitude, "
                         "and then underneath, in small letters, she'd be a five if she came over for soup. She's written "
                         "it with goat, see, she's spelled out the word goat. That's the first joke she's made since our "
                         "mother died."),
                     "the_book": T(
                         "Will you finish the Guide?",
                         "I'll finish it, and I'll put their reviews at the back, every one, so travellers know what the "
                         "innkeepers think of me. That's honest, and honest is the only thing that keeps people alive out "
                         "here. Then I'm going across the yard for some soup. It still needs goat."),
                 },
                 accept=("Don't open them on the way, she'll know if you have. I'd guess they're the first letters anyone's "
                         "sent her in this world."),
                 done=("You've done good work, inspector, the best I've had, and the only. Take something from the back "
                       "of the stall. I've been keeping it for somebody who came back alive, and so far that's you."),
                 rewards=[
                     dict(slot="waist", kind="armor", type="leather", ident="agility",
                          name="Gorza's Water-Skin Bandolier", icon="gear_inv_belt_01",
                          flavour="Five water skins on a belt of Kargath leather. Never let any of them run dry, because "
                                  "she'll know."),
                     dict(slot="head", kind="armor", type="cloth", ident="caster",
                          name="The Inspector's Spectacles", icon="gear_inv_helmet_36",
                          flavour="Brass spectacles and a felt cap with a pencil behind the ear. Innkeepers tell the wearer "
                                  "the truth, and then regret it."),
                     dict(slot="ring", kind="armor", type=None, ident="tank", name="Shagra's Soup Ring",
                          icon="gear_inv_jewelry_ring_15",
                          flavour="A plain copper ring that once held a ladle to its hook at the Last Water. It smells "
                                  "faintly of lizard, and faintly of goat."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE EIGHTH RING'S BELLS (55-58), uplifting: Aurelion, Steamwheedle Port, Northern Tanaris, Everlook, Booty Bay and
    # Southern Stranglethorn, Halcyon Rest, the Celestial Expanse. Every street on Aurelion's Eighth Ring had a bell, and
    # the songs the Eighth still sings were tuned to them. Forty years ago, while the ring cracked, the council sold all
    # eight to the Steamwheedle Cartel to pay the surveyors who measured the cracks. Four still hang somewhere in the
    # world, and four were melted. You find them, Halcyon's gate bell stays where it is because it's already home, and
    # Aurelion's forgemaster casts four new ones with a filing of the old metal in each. The children ring them.
    # =================================================================================================================
    CHAINS["the_eighths_bells"] = dict(
        title=("{name}, Bellbringer of the Eighth", "Earned bringing the Eighth Ring's bells home."),
        people=[],
        creatures={
            "Drownbell Wrecker": dict(template="humanoid_warrior", level=(56, 57), kit="drownbell_deckhand",
                                      sprite="human_marine", zones=["Northern Tanaris"], subs=["The Drownbell Shore"],
                                      chance=0.45),
            "Captain Brisa Thornquist": dict(template="humanoid_warrior", level=(57, 57), kit="captain_orlee_vantch",
                                        sprite="pirate_captain", zones=["Southern Stranglethorn"],
                                        subs=["Bloodsail Shallows"], chance=0.05, boss=True, mult=2.0),
        },
        items={
            "wc_eb_receipt": (
                "The Council's Bill of Sale",
                "A copy of a forty-year-old bill of sale from the council of Aurelion to the Steamwheedle Cartel, for "
                "eight bronze bells, one from each street of the Eighth Ring. The price is written very small, and so "
                "is the reason, which is to pay the surveyors measuring the cracks."),
            "wc_eb_filing": (
                "A Filing of the Gate Bell",
                "A curl of old bronze filed from the lip of Halcyon Rest's gate bell by Bell-Keeper Anwen Sorrel, wrapped "
                "in a scrap of blue cloth. It rings very faintly when it's moved."),
            "wc_eb_bells": (
                "The Eighth Ring's Bells",
                "Three old bronze bells and four new ones, crated together in straw, each with its street's name cast or "
                "cut into the lip. The new ones are brighter than the old, and all seven hum the same note when the "
                "crate is knocked."),
        },
        fights={
            "wc_eb_ship": dict(
                zone="Southern Stranglethorn", sub="Bloodsail Shallows", level=57, scales=False,
                waves=[["Bloodsail Swab", "Bloodsail Swab", "Bloodsail Cannoneer"],
                       ["Bloodsail Bosun", "Bloodsail Swab", "Bloodsail Cannoneer"],
                       ["Captain Brisa Thornquist", "Bloodsail Swab"]],
                intro=("The Bloodsail launch is beached in the shallows for careening, and hanging from a gallows-post on "
                       "its stern is a bronze bell with a street's name cut into the lip, Lantern Row. The Bloodsail ring "
                       "it before every raid on the Booty Bay road, so the merchants hear it coming and run. Captain Hesper "
                       "Thornquist stole it off a cartel barge twenty years ago, and she's very fond of it. Her crew sees you "
                       "coming before you're out of the trees."),
                between=["The first of the crew go down in the shallows. Somebody on the launch rings the bell, and more of "
                         "them come running down the beach.",
                         "Captain Thornquist drops off the stern into the water with a cutlass in each hand. She doesn't look "
                         "angry, she looks curious."],
                won=("Captain Thornquist is down, and her crew are swimming for the reef. The bell is still swinging on its "
                     "post, ringing softly in the wind off the sea. Up close, under twenty years of tar, you can read the "
                     "name of a street that isn't there any more."),
                where="the Bloodsail Shallows"),
        },
        quests=[
            dict(id="wc_eb_songs", title="Songs Without Bells", giver="au_tf_rest_musician",
                 turn_in="au_tf_rest_musician", zone="Aurelion", level=55,
                 desc=("Fiddler Ansel Moor plays the old Eighth Ring songs every evening by the soup pot at the Eighth's "
                       "Rest, so somebody remembers how they go. The young ones sing them off key, and it isn't their fault. "
                       "Every song was tuned to the bells on the Eighth's streets, eight of them, one to a street, and the "
                       "children have never heard a single one. Ansel has been thinking about the bells for forty years. "
                       "Ask him about them."),
                 objectives=[{"type": "dialogue", "topics": ["the_songs", "the_bells", "where_they_went"],
                              "label": "Ask Fiddler Ansel Moor about the bells"}],
                 topics={
                     "the_songs": T(
                         "Why do the children sing off key?",
                         "Because there's nothing to sing to. On the Eighth, every song started on your street's bell, and "
                         "you learned the note before you learned your name. Lantern Row sang low and Blue Door Lane sang "
                         "high, and a choir from both ends of the ring made a chord. The children sing to my fiddle, and "
                         "my fiddle's a liar."),
                     "the_bells": T(
                         "What were the bells like?",
                         "Bronze, old, about the size of a barrel, one on a post at the end of every street. They rang for "
                         "births and deaths and dinner and for no reason on summer evenings. My mother said the ring was "
                         "built round them, and not the other way round. I was nineteen when I last heard them all at "
                         "once."),
                     "where_they_went": T(
                         "Did they fall with the ring?",
                         "No, and that's what nobody up here says out loud. The bells came down twenty years before the "
                         "ring did, and the council took them, and nobody told us why. We were told they'd be cleaned and "
                         "hung again. Clerk Varrow has every word the council ever wrote, if you can stand to ask him."),
                 },
                 accept=("Sit by the pot, they'll feed you, they feed everybody. I'll play while I talk, so you hear what "
                         "the songs should sound like and don't."),
                 done=("If they're still somewhere, I'd like to know where, before I go. That's all I want, just to know. "
                       "I've had forty years of not knowing.")),
            dict(id="wc_eb_ledger", title="Every Word the Council Wrote", giver="au_tf_rest_musician",
                 turn_in="au_tf_council_clerk", zone="Aurelion", level=55,
                 desc=("The Eighth Ring's eight street bells came down twenty years before the ring fell, and the council "
                       "took them, and told the Eighth they'd be cleaned and hung again. They never came back. Fiddler "
                       "Ansel Moor has waited forty years to find out why. Clerk Ennis Varrow has every word the council has "
                       "ever written, in his notes, and he'll show anyone who asks. Ask him what happened to the bells."),
                 objectives=[{"type": "dialogue", "topics": ["the_minutes", "the_sale", "the_shame"],
                              "label": "Ask Clerk Ennis Varrow what happened to the bells"}],
                 topics={
                     "the_minutes": T(
                         "Do you have the minutes?",
                         "Forty years back, the session of the long winter, nine days on one question. The Eighth was "
                         "cracking, and the council wanted surveyors to measure the cracks, and surveyors cost money. The "
                         "houses wouldn't pay. On the ninth day someone said the Eighth had bells."),
                     "the_sale": T(
                         "They sold them?",
                         "To the Steamwheedle Cartel, all eight, for a sum written so small I needed a lens. The surveyors "
                         "were paid, and they measured the cracks for twenty years, and the ring fell anyway. The bill of "
                         "sale is in the Cartel's ledger at Steamwheedle Port, and I've got the council's copy. Take it, it's "
                         "been in this drawer long enough."),
                     "the_shame": T(
                         "Did nobody object?",
                         "One councillor, the House of Long Memory's member, and the minutes say she was out of order. Then "
                         "the clerk before me wrote a line in the margin, very small, which says I'm sorry. I didn't know "
                         "what he meant until today. I've read every word in these books, and that's the only one anybody "
                         "ever meant."),
                 },
                 accept=("Ennis has been reading those books since he was a boy, and nobody ever asks him anything. He'll be "
                         "glad of you."),
                 done=("The Cartel keeps every ledger it's ever written, because it never forgets a debt. Their "
                       "strongbox-keeper at Steamwheedle Port will know who bought the bells after them. Tell her the "
                       "council sent you, because for once it has.")),
            dict(id="wc_eb_receipt", title="The Cartel Never Forgets", giver="au_tf_council_clerk",
                 turn_in="stw_banker", zone="Aurelion", level=56, grant=["wc_eb_receipt"],
                 desc=("Forty years ago the council of Aurelion sold the Eighth Ring's eight bells to the Steamwheedle "
                       "Cartel to pay the surveyors measuring the ring's cracks. Clerk Ennis Varrow has given you the "
                       "council's copy of the bill of sale. The Cartel keeps every ledger it's ever written, because it never "
                       "forgets a debt, and Strongbox-Keeper Pell at Steamwheedle Port holds them. She'll know where the "
                       "bells went after that. Take her the bill and ask."),
                 objectives=[{"type": "deliver", "target": "wc_eb_receipt", "count": 1,
                              "label": "Take the bill of sale to Strongbox-Keeper Pell at Steamwheedle Port"},
                             {"type": "dialogue", "topics": ["the_ledger", "the_four", "the_melted"],
                              "label": "Ask Pell where the bells went"}],
                 topics={
                     "the_ledger": T(
                         "Does the Cartel have a record?",
                         "Ledger nine hundred and twelve, the long winter, eight bells, bronze, from the sky. I can tell you "
                         "who bought every one of them and what they paid, because that's what I'm for. It's all in here, in "
                         "the hand of a goblin who's been dead thirty years. He wrote nice clear numbers."),
                     "the_four": T(
                         "Where are they?",
                         "Four sold on whole. One to a family at Halcyon Rest for their gate, one to a goblin cook going up "
                         "to Everlook, and one to our own lighthouse here, for a fog bell. The fourth went on a barge to "
                         "Booty Bay and never arrived, and the margin says Bloodsail, underlined. Four bells whole, out of eight, and that's better than the Cartel usually does by anything."),
                     "the_melted": T(
                         "And the other four?",
                         "Melted for cannon shot in the Cartel foundry, the same winter. I'm sorry, I can see from your face "
                         "that's not what you wanted. The ledger says they rang lovely when they went into the pot. Some "
                         "clerk wrote that down, and I don't know why, and I'm glad he did."),
                 },
                 accept=("Keep that bill flat and dry, it's the only copy the council has. The Cartel keeps its own, and I'd "
                         "like to know if the two agree."),
                 done=("Start with the lighthouse, it's just at the end of the pier. Lamp-Tender Wick will say no, because "
                       "he says no to everything, but he'll mean maybe.")),
            dict(id="wc_eb_fog", title="The Fog Bell", giver="stw_banker", turn_in="swp_tf_lighthouse_keeper",
                 zone="Steamwheedle Port", level=56,
                 desc=("One of the Eighth Ring's bells hangs as the fog bell on Steamwheedle Port's lighthouse, and "
                       "Lamp-Tender Wick rings it when the sea fog comes in off the Drownbell Shore. Strongbox-Keeper Pell "
                       "says he'll say no, and mean maybe. Lately a crew of wreckers has been out on the Drownbell Shore, "
                       "ringing false bells in the fog to bring ships onto the rocks. Wick can't leave his lamp to deal "
                       "with them. Put the wreckers down, then ask Wick about his bell."),
                 objectives=[{"type": "kill", "target": "Drownbell Wrecker", "count": 6, "zone": "Northern Tanaris",
                              "label": "Put down the wreckers ringing false bells on the Drownbell Shore"},
                             {"type": "dialogue", "topics": ["the_fog_bell", "the_wreckers", "the_trade"],
                              "label": "Ask Lamp-Tender Wick about his fog bell"}],
                 topics={
                     "the_fog_bell": T(
                         "Is that one of the Eighth's bells?",
                         "Says Blue Door Lane round the lip, in a script I can't read, and it's the best bell on this coast. "
                         "It's got a note that goes through fog like a knife through cake. Ships hear it two miles out and "
                         "steer by it. I've been ringing it for thirty years, and I've never lost a ship."),
                     "the_wreckers": T(
                         "What were the wreckers doing?",
                         "Ringing tin bells on the rocks in the fog, so captains would think they were hearing mine and "
                         "steer straight onto the reef. Three ships this year. My bell's the only one on the coast with that "
                         "note, so the captains who knew it turned away, and the new ones didn't. You've saved some lives "
                         "out there."),
                     "the_trade": T(
                         "Would you give it up?",
                         "No, and then yes, because the wreckers are done and my lamp's bright enough on its own now. I "
                         "made the gas mix stronger last spring, and it's only exploded once. There's a family up in the sky "
                         "that's been singing to nothing for forty years. Blue Door Lane can go home."),
                 },
                 accept=("Wick's at the end of the pier, under the lamp, and the cartel won't pay for a guard on his shore. "
                         "Deal with the wreckers first, and he'll listen to anything."),
                 done=("Take it down carefully, it's heavier than it looks, and so am I. Everlook's goblin cook has another "
                       "of them, Cookie, and he's more stubborn than me. Tell him Wick sent you, and he'll laugh.")),
            dict(id="wc_eb_kitchen", title="The Dinner Bell", giver="swp_tf_lighthouse_keeper", turn_in="ev_cook",
                 zone="Steamwheedle Port", level=57,
                 desc=("Lamp-Tender Wick has given up Blue Door Lane's bell from the lighthouse at Steamwheedle Port, now "
                       "the wreckers on the Drownbell Shore are finished. Another of the Eighth Ring's bells went north to "
                       "Everlook forty years ago with a goblin cook. Cookie Grubsnout has used it as his dinner bell ever "
                       "since, and everything on his stove has been boiling since the Integration. Wick says Cookie's more "
                       "stubborn than he is. Go to Everlook and ask about the bell."),
                 objectives=[{"type": "dialogue", "topics": ["the_dinner_bell", "the_town", "the_song"],
                              "label": "Ask Cookie Grubsnout about his dinner bell"}],
                 topics={
                     "the_dinner_bell": T(
                         "Is your dinner bell from the sky?",
                         "Lantern Row, it says, I had it read by an elf, and it's the deepest bell in Winterspring. My "
                         "grandfather bought it from the Cartel for a sack of copper, because he wanted a bell you could hear "
                         "through a blizzard. You can hear it through two blizzards and a wall. When it rings, all of "
                         "Everlook comes running with a bowl."),
                     "the_town": T(
                         "What would Everlook do without it?",
                         "Starve, probably, or wander about in the snow sniffing. No, I'm joking, they'd come anyway, they "
                         "come when they smell it, they always have. The bell's just how they know I mean it. I could bang a "
                         "pot, and they'd come."),
                     "the_song": T(
                         "There's a song that starts on it.",
                         "Is there, now, a song that starts on my bell? Hum it, then, go on, I'm listening. That's sad, that "
                         "is, and that's lovely, and I've never heard it, and I've rung the note it starts on ten thousand "
                         "times. Take the bell, and I'll bang a pot."),
                 },
                 accept=("Cookie will make you eat before he talks, that's his rule. Take a spoon of your own, his are all "
                         "bent."),
                 done=("Wick sent you, did he, the old fog-horn, I owe him a crate of chillies. Lantern Row goes home. The "
                       "next one's a tougher job, because the Bloodsail have it, and they ring it before they kill "
                       "people. The Baron at Booty Bay knows the one I mean.")),
            dict(id="wc_eb_ship", title="Ringing Before the Raid", giver="ev_cook", turn_in="bootybay_baron",
                 zone="Everlook", level=57,
                 desc=("The fourth of the Eighth Ring's bells went on a cartel barge to Booty Bay forty years ago and never "
                       "arrived, and the Cartel's ledger says Bloodsail in the margin, underlined. The Bloodsail have it "
                       "hanging on the stern of a launch, and they ring it before every raid on the Booty Bay road, so the "
                       "merchants hear it coming and run. The launch is beached in the Bloodsail Shallows for careening. "
                       "Take the bell back from Captain Brisa Thornquist's crew. Then tell the Baron at Booty Bay, who's always "
                       "known exactly where it was."),
                 objectives=[{"type": "fight", "target": "wc_eb_ship", "count": 1,
                              "label": "Take the bell from Captain Thornquist's launch in the Bloodsail Shallows"},
                             {"type": "dialogue", "topics": ["the_barge", "the_bell_ringing", "the_baron"],
                              "label": "Tell Baron Revilgaz you have the bell"}],
                 topics={
                     "the_barge": T(
                         "You knew the Bloodsail had it?",
                         "Of course I knew, I know where every crate that was ever meant for this cove ended up. The barge "
                         "was mine, and the bell was mine, and Thornquist took both the year she got her first ship. I never went "
                         "after it, because it was only a bell. Then she started ringing it before raids, and I found I "
                         "minded."),
                     "the_bell_ringing": T(
                         "Why did it bother you?",
                         "Because it rang before every raid on my road for twenty years, and every merchant in the cove "
                         "learned to run when they heard it. Children here are frightened of that note. Somebody's going to "
                         "teach them a song that starts on it, and I'd like to hear that. I'd like that very much."),
                     "the_baron": T(
                         "Will you let it go?",
                         "Nothing leaves this cove without my name on it, so give it to me, and I'll sign it there on the lip. "
                         "I've never once signed anything away for nothing, and it feels very strange. It's left the cove, with my "
                         "blessing, which nobody's ever had. Don't tell anyone."),
                 },
                 accept=("Eat that, it's hot, and then go south. If you see the Bloodsail careening, they're upside down "
                         "and they're angry about it."),
                 done=("Three bells from the four that were sold on, and the Baron's name on one of them. The last one's "
                       "up the river in the sky at Halcyon Rest, on the gate. I've heard about that family. I think you'll "
                       "find it's the hardest one.")),
            dict(id="wc_eb_gate", title="The Gate Bell", giver="bootybay_baron", turn_in="hr_tf_bell_keeper",
                 zone="Booty Bay", level=57,
                 desc=("The last of the Eighth Ring's bells that was sold whole hangs on the gate at Halcyon Rest, where "
                       "Bell-Keeper Anwen Sorrel rings it every time a traveller comes off the gangway. Her mother rang it, "
                       "and her grandmother bought it from the Cartel forty years ago. The refugees from the Eighth sleep in "
                       "the pavilions at the Rest because they'd rather hear it than sleep indoors. Go up the river and ask "
                       "Anwen about her bell. The Baron thinks it will be the hardest of them all."),
                 objectives=[{"type": "dialogue", "topics": ["the_gate", "the_refugees", "the_answer"],
                              "label": "Ask Bell-Keeper Anwen Sorrel about the gate bell"}],
                 topics={
                     "the_gate": T(
                         "Is your bell from the Eighth?",
                         "Market Steps, it says round the lip, and I've always known. My grandmother bought it from the "
                         "goblins because she said a bell that good shouldn't be melted. She hung it on the gate and rang it "
                         "for every traveller, and so did my mother, and so do I. Four times this morning, more than all "
                         "last season."),
                     "the_refugees": T(
                         "Why do the refugees listen to it?",
                         "Because it's the Market Steps bell, and half of them lived on the Market Steps. The first night "
                         "they came down the river, I rang it for them coming off the gangway, and an old woman sat down on "
                         "the planks and wept. They sleep in the pavilions to hear it. I ring it at night now even when "
                         "there's nobody coming."),
                     "the_answer": T(
                         "Will you give it back?",
                         "No, and I don't think they'd let me, if I tried. It's home, you see, it's already home, it's where "
                         "they are, and it's ringing for them. But you can have a piece of it. I'll file a curl off the lip, "
                         "and every new bell they cast can carry a bit of the Market Steps inside it."),
                 },
                 accept=("Go up the river and stand by her gate a while before you ask. You'll see what that bell does to "
                         "people before she tells you."),
                 done=("There, wrapped in blue, because the Eighth's doors were blue. Four bells were melted, the goblin "
                       "said, and four could be cast new, if somebody in Aurelion has the skill. Take it to the "
                       "forgemaster.")),
            dict(id="wc_eb_filing", title="A Piece of the Market Steps", giver="hr_tf_bell_keeper",
                 turn_in="au_smith", zone="Halcyon Rest", level=58, grant=["wc_eb_filing"],
                 desc=("Four of the Eighth Ring's bells were melted for cannon shot forty years ago, and Halcyon Rest's gate "
                       "bell is staying where it is, ringing for the Eighth's people where they sleep. Bell-Keeper Anwen "
                       "Sorrel has filed a curl of bronze off its lip so that new bells can carry a piece of the old. "
                       "Forgemaster Aurek Dannor has worked the same anvils in Aurelion for six hundred years, and his "
                       "house cast the first bells. Take him the filing, and ask if he'll cast four more. The patterns are still in his loft."),
                 objectives=[{"type": "deliver", "target": "wc_eb_filing", "count": 1,
                              "label": "Take the filing to Forgemaster Aurek Dannor in Aurelion"},
                             {"type": "dialogue", "topics": ["the_casting", "the_old_bells", "the_crystal"],
                              "label": "Ask Forgemaster Aurek to cast the bells"}],
                 topics={
                     "the_casting": T(
                         "Can you cast four bells?",
                         "My house cast the first eight, nine hundred years ago, and the patterns are still in our loft, "
                         "wrapped in oilcloth. Nobody's asked for them in forty years. I can cast four, with this filing in "
                         "each, if I've the bronze and the crystal for the tuning. I'll be honest, I've been hoping somebody "
                         "would ask."),
                     "the_old_bells": T(
                         "Why did nobody ask before?",
                         "Because the council sold them, and everybody knew, and nobody said. The Eighth thought the council "
                         "would put it right, and the council thought the Eighth had forgotten. My father wanted to cast "
                         "them again and wasn't allowed. I'm not asking anybody's permission."),
                     "the_crystal": T(
                         "What do you need?",
                         "Tuning crystal from the Silent Forge, out in the Expanse, where the crystal grows in the old "
                         "smithy's fires. The guardians there won't hand it over, and the elementals won't either. Bring me "
                         "enough of it and I'll have four bells in the cooling pit by tomorrow's dusk. Bring the others "
                         "here, and I'll crate them together."),
                 },
                 accept=("Wrap it again, in the blue, the Eighth's colour. It'll ring in his ear before you're through his "
                         "door."),
                 done=("Go to the Silent Forge, and I'll fire the furnace tonight. I haven't looked forward to a casting "
                       "like this since I was a boy.")),
            dict(id="wc_eb_cast", title="Tuning Crystal", giver="au_smith", turn_in="au_eighth_elder",
                 zone="Aurelion", level=58, grant=["wc_eb_bells"],
                 desc=("Forgemaster Aurek Dannor's house cast the Eighth Ring's first bells nine hundred years ago, and "
                       "he'll cast four new ones, each with a curl of the Market Steps bell inside it. He needs tuning "
                       "crystal from the Silent Forge out in the Celestial Expanse, where the old smithy's fires still grow "
                       "it and its guardians still keep it. Bring him the crystal, and he'll crate the new bells with "
                       "Lantern Row, Blue Door Lane and the Bloodsail's bell. Then take all seven to Elder Corrin Ashlane at "
                       "the Eighth's Rest. The Eighth hasn't heard them for forty years."),
                 objectives=[{"type": "kill", "target": "Molten Crystal Elemental", "alt_targets": ["Forge Guardian"],
                              "count": 8, "zone": "The Celestial Expanse",
                              "label": "Take tuning crystal from the Silent Forge's keepers"},
                             {"type": "deliver", "target": "wc_eb_bells", "count": 1,
                              "label": "Take the crate of bells to Elder Corrin Ashlane"}],
                 accept=("Crystal from the deep fires, the clear kind, not the cloudy, the cloudy rings flat. Bring me that, "
                         "and I'll do the rest."),
                 done=("Seven bells, here, at the Rest, after forty years. I'm an old man, and I don't cry, and I'm not "
                       "crying. Give me a moment before you open the crate.")),
            dict(id="wc_eb_rung", title="The Children Ring Them", giver="au_eighth_elder",
                 turn_in="au_tf_rest_children", zone="Aurelion", level=58,
                 desc=("Seven bells have come home to the Eighth's Rest after forty years, three old and four new, each "
                       "with a piece of the Market Steps bell inside it. The eighth is ringing on the gate at Halcyon Rest, "
                       "where the Eighth's people sleep to hear it. Elder Corrin Ashlane has decided that the children "
                       "should ring them, because the children have never heard them. Fiddler Ansel has tuned his fiddle. "
                       "Go and stand with Lio Ashlane while they ring."),
                 objectives=[{"type": "dialogue", "topics": ["the_first_note", "the_song", "the_door"],
                              "label": "Stand with Lio Ashlane while the children ring the bells"}],
                 topics={
                     "the_first_note": T(
                         "What did it sound like?",
                         "Like grandmother said, exactly like she said, and I never believed her. Mira rang Lantern Row and "
                         "it went right down through my feet. Then everybody rang at once, all seven, and old Marta sat down "
                         "on the ground. Fiddler Ansel stopped playing, because he said his fiddle was finally telling the "
                         "truth."),
                     "the_song": T(
                         "Did they sing?",
                         "We sang the Blue Door song, the one grandmother sings at bedtime, and it started on the right note "
                         "for the first time ever. The grown-ups were crying, all of them, and Elder Corrin pretended he had "
                         "smoke in his eye. There isn't any smoke. I sang it right, and I could tell I was singing it right."),
                     "the_door": T(
                         "What will you do now?",
                         "Ring Blue Door Lane every evening, because that's our street, and I'm the oldest Ashlane child, so "
                         "it's my job. Grandmother says one day there'll be a street to hang it on again. Mason Thorne's "
                         "drawn the plans, and the council keeps saying next year. I'm going to ring it every evening till "
                         "they mean it."),
                 },
                 accept=("Go and stand with the children, at the front, where you can hear. Lio's been waiting all afternoon, "
                         "and he's saved you a place."),
                 done=("Elder Corrin says you're to have something from the Rest, and he says you're to take it, and not "
                       "argue, because the Eighth always paid its debts. I think he means you're one of us now."),
                 rewards=[
                     dict(slot="mace_1h", kind="weapon", type="mace_1h", ident="healer",
                          name="Bellcaster's Hammer", icon="gear_inv_hammer_02",
                          flavour="A light bronze tuning hammer from the Dannor loft, used to true the Eighth Ring's bells "
                                  "for nine hundred years. It strikes a clean note on anything it hits."),
                     dict(slot="back", kind="armor", type=None, ident="strength",
                          name="Bell-Rope of Lantern Row", icon="gear_inv_misc_cape_17",
                          flavour="A heavy cloak of braided bell-rope, worn smooth by forty years of Everlook dinner "
                                  "calls. It hangs straight in any wind."),
                     dict(slot="hands", kind="armor", type="plate", ident="shield_tank",
                          name="Gauntlets of the Market Steps", icon="gear_inv_gauntlets_17",
                          flavour="Bronze-backed plate gauntlets set with a curl of the Market Steps bell. They ring very "
                                  "faintly whenever the wearer stands between someone and harm."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE SCARECROW HARVEST (54-57), scary: Brill and Western Tirisfal, Camp Taurajo and the Southern Barrens, the
    # Anchorfields, the Bulwark and Andorhal. Every morning there's a scarecrow in a field that wasn't there the night
    # before. It's dressed in the clothes of someone who went missing, it's always facing the farmhouse, and every night
    # it's a little closer. Nobody's ever seen one move. They aren't made, they grow, from seed sown out of sacks
    # stamped with Andorhal's granary mark, and that seed went everywhere the old grain trade went. In Andorhal, the
    # granary's last master is still bringing in the harvest.
    # =================================================================================================================
    CHAINS["the_scarecrow_harvest"] = dict(
        title=("{name}, Who Burned the Harvest", "Earned burning the last granary of Andorhal."),
        people=[],
        creatures={
            "Hollow Scarecrow": dict(template="elemental_bruiser", level=(55, 56), kit="blighted_scarecrow",
                                     sprite="scarecrow_golem",
                                     zones=["Western Tirisfal", "Southern Barrens", "The Anchorfields"],
                                     subs=["Solliden Farmstead", "Agamand Mills", "Field of Giants", "The Estates"],
                                     chance=0.4),
            "The Harvestman": dict(template="undead_basic", level=(57, 57), kit="gaunt_scarecrow_king",
                                   sprite="scarecrow_golem", zones=["Western Plaguelands South"], subs=["Andorhal"],
                                   chance=0.05, boss=True, mult=2.3),
        },
        items={},
        fights={
            "wc_sh_granary": dict(
                zone="Western Plaguelands South", sub="Andorhal", level=57, scales=False,
                waves=[["Hollow Scarecrow", "Hollow Scarecrow", "Andorhal Skeleton"],
                       ["Hollow Scarecrow", "Hollow Scarecrow", "Hollow Scarecrow"],
                       ["The Harvestman", "Hollow Scarecrow"]],
                intro=("Behind Andorhal's broken granary there's a field that shouldn't be there, green and tall in the "
                       "middle of the ash, and it's full of scarecrows. There are hundreds, in rows, all facing the granary "
                       "door, all dressed in somebody's clothes. As you step into the first row, every head in the field "
                       "turns toward you at once, with a sound like wind in dry corn."),
                between=["The nearest of them fall apart into straw and old coats. Further back in the rows, more of them "
                         "have started walking.",
                         "The granary door opens. Something very tall comes out with a scythe over its shoulder, and a "
                         "sack of seed at its hip, and it's whistling."],
                won=("The Harvestman falls in a heap of straw and grain, and the whistling stops. All across the field, "
                     "row by row, the scarecrows fall over, softly, like people sitting down. Somewhere very far away, in "
                     "fields on three continents, you know that the same thing has just happened."),
                where="the field behind Andorhal's granary"),
        },
        quests=[
            dict(id="wc_sh_field", title="Not One of Mine", giver="brill_scarecrow_tender",
                 turn_in="brill_scarecrow_tender", zone="Brill", level=54,
                 desc=("Old Pruit has made every scarecrow in Brill's fields for forty years, alive and dead, and she knows "
                       "every one of them by the stitches. This morning there was one in the Solliden field that isn't "
                       "hers. It's wearing the coat of Tobin Ashe, a farmhand who walked out to check the fences three "
                       "weeks ago and never came back. It's facing Widow Marren's house, and Pruit says it's closer than "
                       "it was at dawn. Ask her what she's seen."),
                 objectives=[{"type": "dialogue", "topics": ["the_stitches", "the_coat", "closer"],
                              "label": "Ask Old Pruit about the scarecrow that isn't hers"}],
                 topics={
                     "the_stitches": T(
                         "How do you know it isn't yours?",
                         "Because I stitch the faces with a cross at each eye, always have, my mother did the same. This "
                         "one's got no stitches at all, it's a sack with a face that's just there, like a face in a "
                         "knot of wood. There's no pole holding it up, either. It's standing on its own."),
                     "the_coat": T(
                         "Whose coat is it wearing?",
                         "Tobin Ashe's, the farmhand, I'd know it anywhere because I mended the elbow myself. He walked out "
                         "to check the Solliden fences three weeks ago and never came back, and the Deathguard said wolves. "
                         "Wolves don't take a man's coat and dress a scarecrow in it. Wolves don't do the buttons up."),
                     "closer": T(
                         "Is it really moving?",
                         "At dawn it was in the middle of the field, by the old well. At noon it was ten yards nearer the "
                         "widow's house, and nobody saw it go. I sat and watched it all afternoon, and it never moved once "
                         "while I looked. Then I blinked, and the shadow was in a different place."),
                 },
                 accept=("Come and stand where I can see you, and keep your back to the fields. I'll tell you, and I don't "
                         "care if you believe me."),
                 done=("Marren says there were more last night, out past Agamand, all facing houses. Go out to the "
                       "fields after dark. Don't turn your back on any of them, and count the coats.")),
            dict(id="wc_sh_night", title="Count the Coats", giver="brill_scarecrow_tender", turn_in="wt_solliden_farmer",
                 zone="Brill", level=54,
                 desc=("The scarecrows in the fields of Western Tirisfal weren't made by anyone in Brill. They stand without "
                       "poles, they wear the clothes of farmhands who went missing, and every night they're a little "
                       "closer to the farmhouses they face. Old Pruit says they only walk when nobody's looking. Go out to "
                       "Solliden and Agamand after dark and pull them down. Then go to Widow Marren, who's had one outside "
                       "her window every morning for a week."),
                 objectives=[{"type": "kill", "target": "Hollow Scarecrow", "count": 5, "zone": "Western Tirisfal",
                              "label": "Pull down the scarecrows in the Tirisfal fields"},
                             {"type": "dialogue", "topics": ["the_window", "the_hat", "the_roots"],
                              "label": "Ask Widow Marren about the scarecrow at her window"}],
                 topics={
                     "the_window": T(
                         "What's at your window?",
                         "Every morning for seven days, a scarecrow, a new one, standing in the bean rows facing my bedroom. "
                         "Every night it's nearer, and last night it was close enough that I could have opened the window and "
                         "touched it. I didn't sleep. I'm dead, and I didn't sleep."),
                     "the_hat": T(
                         "Whose clothes was it wearing?",
                         "My husband's hat, the felt one, the one I buried him in, before he got up again and walked off "
                         "toward Undercity. I don't know where he is now. I don't know how his hat got on that thing. I put "
                         "it on the windowsill, and it's still there, and I can't touch it."),
                     "the_roots": T(
                         "What happens when they fall?",
                         "They don't fall, that's the thing, they come up. I pulled one over this morning with a rope, and "
                         "it came up out of the ground like a turnip, with roots. White roots, a yard long, and they were "
                         "still moving. Go and look at the hole if you don't believe me."),
                 },
                 accept=("Take a lantern, and take a second one for when the first goes out. Count the coats, and remember "
                         "the ones you know."),
                 done=("Roots, I said, roots like a turnip. Old Nettles will know what kind, he's farmed here longer than "
                       "anyone, and he's dead too. Show him the hole.")),
            dict(id="wc_sh_roots", title="They Grow", giver="wt_solliden_farmer", turn_in="brill_farmer",
                 zone="Brill", level=55,
                 desc=("Widow Marren pulled a scarecrow over with a rope this morning, and it came up out of her bean rows "
                       "like a turnip, trailing white roots a yard long that were still moving. The scarecrows in "
                       "Tirisfal's fields aren't made by anybody, they grow. Old Farmer Nettles has farmed Brill's fields longer than "
                       "anyone, living and dead. Go and look at the hole in the Solliden field, then ask Nettles what kind "
                       "of seed grows a man's coat. Marren has left the hole open, and she won't go near it."),
                 objectives=[{"type": "explore", "target": "Western Tirisfal", "sub": "Solliden Farmstead", "radius": 8,
                              "count": 1, "label": "Look at the hole the scarecrow came out of"},
                             {"type": "dialogue", "topics": ["the_seed", "the_sacks", "the_peddler"],
                              "label": "Ask Old Farmer Nettles what kind of seed it is"}],
                 topics={
                     "the_seed": T(
                         "What grows like that?",
                         "Nothing that was ever meant to, and I've grown everything in this ground. Those roots are grain "
                         "roots, wheat, but white all through, like they've never seen light. The ground they come out of is "
                         "cold. I put my hand in the hole, and it was colder than I am."),
                     "the_sacks": T(
                         "Where did the seed come from?",
                         "Last spring a peddler came through with seed wheat, cheap, good grain, in old sacks with a "
                         "granary's mark stamped on them. We sowed it in the spring fields, Solliden and Agamand and the "
                         "Balnir strip. It never came up. Then three weeks ago, all at once, it did."),
                     "the_peddler": T(
                         "Where did the peddler go?",
                         "South and west, he said, to the ships, with a cart full of sacks. He said the grain trade wanted "
                         "it across the sea, the orcs' camps and the tauren's, and the sky folk were buying too. The mark on "
                         "the sacks was a sheaf and a tower. I didn't know it then, and I know it now, it's Andorhal's."),
                 },
                 accept=("The hole's still there, in the bean rows, and it's cold. Put your hand in it, if you want to "
                         "know what I mean."),
                 done=("Andorhal's mark, the old granary, where the plague grain was stored before the war. If he sold it "
                       "to the orcs' camps, the orcs' grain liaison at Camp Taurajo will have the sacks. You'd better hope "
                       "they never sowed it.")),
            dict(id="wc_sh_taurajo", title="The Grain Trade", giver="brill_farmer", turn_in="taurajo_orc_liaison",
                 zone="Brill", level=55,
                 desc=("The seed that grew Tirisfal's scarecrows came in sacks stamped with the mark of Andorhal's old "
                       "granary, where the plague grain was stored before the war. The peddler who sold it took his cart "
                       "south to the ships, and he said the orcs' camps and the tauren's were buying. Liaison Grukdar runs "
                       "the grain between Orgrimmar and Camp Taurajo. Search the camp's granary for the sacks, and put down "
                       "anything that's grown in the Field of Giants. Then ask Grukdar where his seed came from."),
                 objectives=[{"type": "explore", "target": "Camp Taurajo", "sub": "The Granary", "radius": 8,
                              "count": 1, "label": "Search Camp Taurajo's granary for Andorhal's sacks"},
                             {"type": "kill", "target": "Hollow Scarecrow", "count": 5, "zone": "Southern Barrens",
                              "label": "Pull down the scarecrows in the Field of Giants"},
                             {"type": "dialogue", "topics": ["the_sacks", "the_field", "the_sky"],
                              "label": "Ask Liaison Grukdar where his seed came from"}],
                 topics={
                     "the_sacks": T(
                         "Where did your seed come from?",
                         "A human peddler off a ship at Ratchet, cheap, good-looking grain, a sheaf and a tower on every sack. "
                         "I bought forty sacks for the tauren's south fields, because the plains needed seed after the fires. "
                         "Twenty went into the ground in the Field of Giants. The other twenty are still in my granary, and I "
                         "haven't slept since I saw them."),
                     "the_field": T(
                         "What happened in the Field of Giants?",
                         "Nothing came up all summer, and then, three weeks ago, a whole field of scarecrows came up instead. "
                         "The tauren went to see, and the scarecrows were wearing their dead's clothes, the braves we buried "
                         "on the plains after the fires. The elders won't go near it. The children have started dreaming "
                         "about it."),
                     "the_sky": T(
                         "Did he sell to anyone else?",
                         "He said the sky folk had bought the most, the wardens of the floating islands, for their orchards. "
                         "The Aetherians have never had a scarecrow in their lives, he said, because they've got no crows up "
                         "there. He laughed when he said it. I didn't think it was funny, and I don't now."),
                 },
                 accept=("Go through the granary with a torch, and if a sack moves, burn it. Then go out to the Field of "
                         "Giants, because I won't."),
                 done=("Twenty sacks, and I'm burning every one of them tonight, and I don't care what the grain cost. If "
                       "he sold to the sky folk, the wardens' orchards are full of them by now. Somebody should tell "
                       "them what a scarecrow is.")),
            dict(id="wc_sh_sky", title="No Crows in the Sky", giver="taurajo_orc_liaison", turn_in="af_old_warden",
                 zone="Camp Taurajo", level=56,
                 desc=("The peddler who sold Andorhal's seed sold the most of it to the sky, to the wardens of the floating "
                       "islands for their orchards, and the Aetherians have never seen a scarecrow in their lives. There are "
                       "no crows up there. Something has come up all the same in the old Estates on the Anchorfields, "
                       "standing in the orchard rows, facing the houses. Old Warden Ebbe Tharn at Keelstone keeps the "
                       "wardens' stories. Pull the scarecrows out of the Estates, and tell him what they are."),
                 objectives=[{"type": "kill", "target": "Hollow Scarecrow", "count": 5, "zone": "The Anchorfields",
                              "label": "Pull down the scarecrows in the orchards of the Estates"},
                             {"type": "dialogue", "topics": ["the_orchard", "the_servants", "the_story"],
                              "label": "Tell Old Warden Ebbe Tharn what the scarecrows are"}],
                 topics={
                     "the_orchard": T(
                         "What did the wardens think they were?",
                         "Statues, at first, a gift from the ground, ugly ones, put up in the night by somebody's idea of a "
                         "joke. Then the gardener's boy said one had turned its head. Then they started wearing the clothes of "
                         "the Estates' servants, the ones who've gone missing this month. We don't have a word for what they "
                         "are, and we've been calling them the guests."),
                     "the_servants": T(
                         "Who's gone missing?",
                         "Six of the Estates' household, a cook and a groom and four of the orchard hands, one a week since the "
                         "grain was sown. Their families keep the doors locked now, and the guests stand outside the doors. "
                         "One of them was wearing the cook's apron with her keys still in the pocket. Her husband asked me to "
                         "get the keys back."),
                     "the_story": T(
                         "What will you tell them?",
                         "My grandfather's grandfather saw an island fall, and the story's come down to me word for word, "
                         "and I said I'd rather not add a new ending. This is a new ending, and it's a bad one. I'll tell it "
                         "the way you told it to me, a scarecrow is a man made of straw to frighten birds. I'll tell them "
                         "that these ones were made to frighten us."),
                 },
                 accept=("Take the skiff to the Estates, and pull up every one you find, roots and all. Don't let any of "
                         "them get behind you, and don't let any of them get near a door."),
                 done=("Andorhal, you say, an old granary in the dead lands below. If the seed came from there, something "
                       "there's still sowing it. The Forsaken keep a garrison at the edge of those lands, the Bulwark. "
                       "Their captain walks the fields to Andorhal.")),
            dict(id="wc_sh_andorhal", title="The Last Granary", giver="af_old_warden", turn_in="wpl_bulwark_captain",
                 zone="The Anchorfields", level=56,
                 desc=("The scarecrows growing in fields on three continents came from seed sown out of Andorhal's old "
                       "granary sacks, and somebody's still filling them. Deathguard Captain Ludo Vance keeps the Bulwark, at "
                       "the edge of the Plaguelands, and his patrols walk the fields between the Bulwark and Andorhal. Fewer "
                       "of them come back every week. Go and look at Andorhal's granary from the edge of the town, and don't "
                       "go in. Then ask the captain what his patrols have seen."),
                 objectives=[{"type": "explore", "target": "Western Plaguelands South", "sub": "Andorhal", "radius": 8,
                              "count": 1, "label": "Look at Andorhal's granary from the edge of town"},
                             {"type": "dialogue", "topics": ["the_patrols", "the_whistling", "the_field"],
                              "label": "Ask Captain Ludo Vance what his patrols have seen"}],
                 topics={
                     "the_patrols": T(
                         "What have your patrols seen?",
                         "Scarecrows, in the wheat behind the granary, where there's been no wheat since the plague. Rows of "
                         "them, hundreds, wearing Deathguard tabards, some of them. I've lost eleven men this season, and "
                         "I've found four of their tabards on scarecrows. The other seven I haven't looked for."),
                     "the_whistling": T(
                         "Is there anything else?",
                         "Whistling, at night, from the granary, a harvest tune, the kind the Andorhal reapers sang when the "
                         "town was alive. My men hear it on the night watch from a mile off. Something tall goes up and down "
                         "the rows with a sack, sowing, and the next morning there are more of them. It never stops "
                         "whistling."),
                     "the_field": T(
                         "Who is it?",
                         "The granary-master, the old records say, a man called Hollin Reave, who stored the plague grain "
                         "before the war and didn't know what it was. He died in his own granary when the plague came, and he "
                         "never stopped working. He's still bringing in the harvest. He's harvesting us."),
                 },
                 accept=("Look from the edge, and don't go in, and if you hear whistling, walk away backwards. I'll be at "
                         "the Bulwark, waiting to hear."),
                 done=("Then it's him, and it's time somebody burned that field and everything in it. I can't spare the "
                       "men, because I haven't got the men. I can spare a torch.")),
            dict(id="wc_sh_harvest", title="Bringing In the Harvest", giver="wpl_bulwark_captain",
                 turn_in="brill_scarecrow_tender", zone="The Bulwark", level=57,
                 desc=("Behind Andorhal's granary there's a green field in the middle of the ash, full of scarecrows in rows, "
                       "and Hollin Reave, the granary-master, still goes up and down them every night, whistling, with a "
                       "sack of seed. Every scarecrow on three continents grew from his seed. Captain Ludo Vance can't spare "
                       "the men to burn the field. He's given you a torch instead. Go into the field behind the granary, and "
                       "stop the Harvestman, then go home to Brill and tell Old Pruit."),
                 objectives=[{"type": "fight", "target": "wc_sh_granary", "count": 1,
                              "label": "Stop the Harvestman in the field behind Andorhal's granary"},
                             {"type": "dialogue", "topics": ["the_fields", "the_coats", "a_real_one"],
                              "label": "Tell Old Pruit the harvest is over"}],
                 topics={
                     "the_fields": T(
                         "Did they fall here too?",
                         "Last night at midnight, every one of them, all at once, I heard it from my bed. It sounded like the "
                         "whole of Tirisfal sighing. In the morning they were straw and sacking in the rows, and the roots had "
                         "gone grey and dry. Marren opened her window for the first time in a week."),
                     "the_coats": T(
                         "What happens to the clothes?",
                         "We're taking them back, every coat and hat and apron, to whoever's left to have them. Marren's got her "
                         "husband's hat on the peg by her door now, and she says it's company. Tobin Ashe's coat is going to his "
                         "sister. The tauren and the sky folk will do their own, the way they do it."),
                     "a_real_one": T(
                         "What will you do now?",
                         "Make a scarecrow, a proper one, with a pole and a cross at each eye, the way my mother taught me. I'm "
                         "going to stand it in the Solliden field facing away from the houses, out at the crows. Then I'm "
                         "going to sleep for a week. If it's moved when I wake up, I'm moving to Undercity."),
                 },
                 accept=("Burn the field, all of it, and don't stop to look at their faces. If you know one of the coats, "
                         "keep walking, and remember it after."),
                 done=("Here, these came off the Deathguard's own rack, the captain sent them over, with a note in his "
                       "terrible writing that says thank you. I've added a scarecrow's button to each, a proper one, from "
                       "my mother's tin, for luck."),
                 rewards=[
                     dict(slot="polearm", kind="weapon", type="polearm", ident="strength",
                          name="Reave's Scythe", icon="gear_inv_spear_07",
                          flavour="The granary-master's harvest scythe, its blade gone black and cold. It never stops "
                                  "humming a harvest tune, very quietly."),
                     dict(slot="hands", kind="armor", type="leather", ident="rogue_crit",
                          name="Pruit's Stitching Gloves", icon="gear_inv_gauntlets_23",
                          flavour="Old leather gloves with a needle and a cross-stitch at each knuckle. Anything stitched "
                                  "with them faces the right way."),
                     dict(slot="wand", kind="weapon", type="wand", ident="caster_crit",
                          name="The Burning Torch", icon="gear_inv_staff_05",
                          flavour="Captain Vance's torch from the field behind Andorhal's granary. It's still lit, and it "
                                  "never goes out, and nothing made of straw will stand near it."),
                 ]),
        ],
    )

    # =================================================================================================================
    # A DOG CALLED BOSUN (38-44), heartwarming: Ratchet, Booty Bay and the Stranglethorn coast, Menethil Harbor,
    # Steamwheedle Port and Tanaris, and the Saltgrave off Saltspur Landing. Bosun is a scruffy one-eared ship's terrier
    # who belongs to nobody and has a bowl in every port. He's old now, and he didn't come off the Booty Bay boat.
    # Barnacle Bill, who's missed every ship he ever meant to catch, asks you to find him. Every port has a story of
    # what Bosun did for it. He's found at last on the bar off Saltspur Landing, where a lonely orc bosun who runs a
    # camp nobody asked for has been feeding him, and he's decided that's where he's needed.
    # =================================================================================================================
    CHAINS["a_dog_called_bosun"] = dict(
        title=("{name}, Friend of Bosun", "Earned finding a ship's dog who belongs to every port."),
        people=[],
        creatures={},
        items={},
        fights={
            "wc_bo_bar": dict(
                zone="The Saltgrave", sub="The Landing Bar", level=43, scales=False,
                waves=[["Saltgrave Crab", "Saltgrave Crab"],
                       ["Gravegull", "Gravegull", "Saltgrave Crab"],
                       ["Saltgrave Crab", "Gravegull", "Saltgrave Crab"]],
                intro=("Out on the landing bar, with the tide coming in round him, a scruffy grey terrier with one ear is "
                       "standing on a rock, barking his head off. The crabs of the Saltgrave have come up out of the "
                       "shallows round his rock, and the gulls are circling. He's old, and he's tired, and he's clearly "
                       "decided that if he's going to go, he's going to go loud. Then he sees you, and his tail goes."),
                between=["The first crabs go back into the surf. Bosun barks at them all the way down, very pleased with "
                         "himself.",
                         "The gulls come in low, screaming, and Bosun ducks behind your boots, and keeps barking from "
                         "there."],
                won=("The bar's clear, and the tide's up to your knees. Bosun picks his way down off his rock with great "
                     "care, sniffs your boots, sneezes, and trots off toward the camp on the shore without looking back, as "
                     "if he'd known you were coming all along."),
                where="the landing bar off Saltspur"),
        },
        quests=[
            dict(id="wc_bo_missing", title="He Didn't Come Off the Boat", giver="ratchet_drunk_sailor",
                 turn_in="ratchet_drunk_sailor", zone="Ratchet", level=38,
                 desc=("Barnacle Bill has missed every ship he ever meant to catch, and he's been left on Ratchet's dock so "
                       "often that he's stopped minding. The one thing he's never missed is Bosun, the scruffy one-eared "
                       "ship's terrier who belongs to nobody and has a bowl in every port. Bosun went out on the Booty Bay "
                       "run a month ago, the way he always does, and he didn't come off the boat when it came back. Bill "
                       "is worried sick. Ask him about Bosun."),
                 objectives=[{"type": "dialogue", "topics": ["the_dog", "the_bowls", "the_boat"],
                              "label": "Ask Barnacle Bill about Bosun"}],
                 topics={
                     "the_dog": T(
                         "Who is Bosun?",
                         "Grey terrier, one ear, a face like a doormat that's had bad news. He came off a wreck nine years "
                         "ago and he's never stayed on land more than a week since. Every ship on this coast has had him "
                         "aboard, and every crew swears he's lucky. He's not lucky, he's just clever, and he gets off before "
                         "the bad ones sail."),
                     "the_bowls": T(
                         "Who does he belong to?",
                         "Nobody, and everybody, there's a bowl with his name on it in every port from here to Menethil. "
                         "Molka keeps one under the bar, the goblins at the Bay keep one by the crane, and I'm told there's "
                         "one in the sky, which I don't believe. Everybody thinks he's theirs. He lets them think it."),
                     "the_boat": T(
                         "What happened on the boat?",
                         "He went out on the Booty Bay run a month ago, standing on the prow like a figurehead, the way he "
                         "always does. The boat came back, and he wasn't on it, and the crew said he got off at the Bay. "
                         "He's never missed the return in nine years. He's old now, and I'm frightened he's gone off "
                         "somewhere to do what old dogs do."),
                 },
                 accept=("Sit down, if you can find a crate that isn't mine. I'll tell you about him, and you'll go and "
                         "find him, because I'll only miss the boat."),
                 done=("The Beckford lad was in a Bloodsail hold for two years, and he says Bosun was in there with him. "
                       "I've never got the whole story out of him, because he won't sit still long enough. You should try him.")),
            dict(id="wc_bo_hold", title="In the Bloodsail Hold", giver="ratchet_drunk_sailor", turn_in="rq_andre_beckford",
                 zone="Ratchet", level=38,
                 desc=("Andre Beckford spent two years in a Bloodsail hold before he was freed, and now his feet won't stop "
                       "moving. Barnacle Bill says Bosun was in that hold too, somehow, and that Andre's never told the whole "
                       "story because he can't sit still long enough. Bosun's been missing a month, since the Booty Bay run. "
                       "Andre walks the Ratchet docks all day. Walk with him, and ask him about the dog."),
                 objectives=[{"type": "dialogue", "topics": ["the_hold", "the_biscuits", "the_night"],
                              "label": "Walk with Andre Beckford and ask about Bosun"}],
                 topics={
                     "the_hold": T(
                         "Was Bosun in the hold?",
                         "Not in it, on it, on the ship, the Bloodsail's own ship's dog, as far as they were concerned. He'd "
                         "come aboard at some port and they'd kept him for luck. They fed him better than they fed us. Then "
                         "one night he squeezed through the grating into the hold, and lay down on my feet, and stayed."),
                     "the_biscuits": T(
                         "What did he do?",
                         "He stole for us, every night, for two years. He'd go up to the galley and come back down through the "
                         "grating with a biscuit in his mouth, and drop it in somebody's lap, a different man every night. "
                         "He kept a rota, I swear to you, he never missed anybody. Haidar says that dog's the only reason he "
                         "can still look at the sea."),
                     "the_night": T(
                         "How did you get out?",
                         "The night the Cartel's ships came for us, he was the one barking at the hatch, so they knew where we "
                         "were. Then he jumped off the side and swam to the goblin boat as if he'd been waiting for it. He "
                         "stayed with us in Ratchet for a week, and then he went back to sea. The Bloodsail have had a price "
                         "on him ever since."),
                 },
                 accept=("Walk with me, I can't do this sitting down. Every time I tell it, I end up at the end of the pier, "
                         "so we might as well start there."),
                 done=("If he got off at Booty Bay, the Bloodsail will be looking for him, because there's a price on his "
                       "head, ten gold, I've seen the notice. There's a goblin kid at the Bay, Scrip, who carries crates "
                       "by the crane and knows everything. Bosun pulled him out of the harbour once.")),
            dict(id="wc_bo_bounty", title="Ten Gold for a Terrier", giver="rq_andre_beckford",
                 turn_in="bootybay_street_kid", zone="Ratchet", level=40,
                 desc=("The Bloodsail have had a price of ten gold on Bosun's head since the night he barked the Cartel's "
                       "ships down to their hold, and if he got off at Booty Bay, their swabs on the Cape will be hunting "
                       "him. Andre Beckford wants them stopped before they find him. There's a goblin kid called Scrip at "
                       "Booty Bay who carries crates by the crane and knows everything that happens on the quay. Bosun "
                       "pulled him out of the harbour once. Deal with the swabs, then ask Scrip where the dog went."),
                 objectives=[{"type": "kill", "target": "Bloodsail Swab", "count": 8, "zone": "Southern Stranglethorn",
                              "label": "Stop the Bloodsail swabs hunting Bosun on the coast"},
                             {"type": "dialogue", "topics": ["the_harbour", "the_bowl", "where_he_went"],
                              "label": "Ask Scrip at Booty Bay where Bosun went"}],
                 topics={
                     "the_harbour": T(
                         "Did Bosun save you?",
                         "I fell off the East Quay when I was six, carrying a crate that was bigger than me, and goblins don't "
                         "float, everybody knows that. Bosun went in after me off the top of the ladder, and he got me by the "
                         "collar, and he swam me to the pilings. I held on till the crane hand came. I've given him half my "
                         "lunch every day since, and I'm eleven now."),
                     "the_bowl": T(
                         "Has he been at his bowl?",
                         "His bowl's by the crane, I fill it every morning, and it's been empty every morning this month. "
                         "That's the thing, it's been empty, so he's been eating, but nobody's seen him do it. He came in on "
                         "the Ratchet boat and he went straight to it. Then he lay by it for a whole day, like he was saying "
                         "goodbye to it."),
                     "where_he_went": T(
                         "Where did he go?",
                         "He got on a fishing boat for Menethil, the next morning, standing on the prow. I asked the crew to "
                         "bring him back and they said he'd go where he liked, and he always had. There's an old man in "
                         "Menethil he visits, everybody knows, the one who sits on the end of the pier. He told me once that "
                         "Bosun's the only one who'll sit with him on the bad nights."),
                 },
                 accept=("Ten gold for an old dog that never hurt anybody, and they'd do it, too. Put a stop to it, and then "
                         "find Scrip, he's always by the crane."),
                 done=("Swabs, for a dog, honest, and you stopped them, and nobody's paying you. I'd carry your crates for "
                       "nothing, if you had any crates. Go to Menethil, and find the old man on the pier.")),
            dict(id="wc_bo_pier", title="The Bad Nights", giver="bootybay_street_kid", turn_in="mh_old_ambrose",
                 zone="Booty Bay", level=41,
                 desc=("Bosun got on a fishing boat for Menethil Harbor after a day lying by his bowl at Booty Bay, and Scrip "
                       "says there's an old man there the dog always visits. Ambrose Landry sits on the end of Menethil's "
                       "pier at night, and he told Scrip once that Bosun's the only one who'll sit with him on the bad "
                       "nights. Ambrose is a Cajun man from Terrebonne Parish, and he doesn't sit with just anybody. Go to "
                       "Menethil and ask him about the dog. Bosun has been missing for a month now."),
                 objectives=[{"type": "dialogue", "topics": ["the_pier", "the_visits", "the_last_time"],
                              "label": "Ask Ambrose Landry about Bosun"}],
                 topics={
                     "the_pier": T(
                         "Does Bosun sit with you?",
                         "Every time his boat's in, he comes and finds me on the end of the pier, and he lies down on my feet, "
                         "and he doesn't move till morning. When the sea goes strange at night, he growls at it, low, the "
                         "whole time. My grandmother had a dog like that on the bayou, that growled at the feu follet. I "
                         "think dogs know things we've forgotten, sha."),
                     "the_visits": T(
                         "How long has he been coming?",
                         "Three years, since the first bad winter, the very first night I sat out here. He came up the pier in "
                         "the dark, and sat down beside me, and I told him everything, about my wife and my brothers and my "
                         "parish. He listened better than any priest I ever had. I've never told anybody that."),
                     "the_last_time": T(
                         "When did you last see him?",
                         "A fortnight ago, and he stayed three nights, which he never does, and he was slower on the steps "
                         "than I am. On the third morning he licked my hand, which he never does either, and he walked down to "
                         "the cargo boats. Remy says he got on the barge for Steamwheedle. I'll tell you true, I thought he "
                         "was saying goodbye."),
                 },
                 accept=("Pier's long, mind the loose board halfway. He's the old man at the very end, and he'll be glad of "
                         "the company."),
                 done=("Go on to Steamwheedle, sha, and find him for me, and for Bill and the boy. If he's gone off to "
                       "die somewhere, I'd like somebody he knows to be there. Celeste knows the barge crews, she'll tell "
                       "you which one.")),
            dict(id="wc_bo_caravan", title="Slower on the Steps", giver="pt_mh_fish", turn_in="rq_ornella_ferri",
                 zone="Menethil Harbor", level=42,
                 desc=("Bosun stayed three nights with Ambrose Landry on Menethil's pier, licked his hand on the third "
                       "morning, and got on the cargo barge for Steamwheedle Port. Angler Celeste Boudreaux knows the barge "
                       "crews, and she says the crew put him off at the port and he walked straight up the quay to Ornella "
                       "Ferri's kitchen. Then he went out on the caravan road, where the raptors run, and he hasn't come "
                       "back. Drive the raptors off the road, then ask Ornella what she saw. The road is no place for an old dog."),
                 objectives=[{"type": "kill", "target": "Dunecrest Raptor", "count": 6, "zone": "Northern Tanaris",
                              "label": "Drive the raptors off the caravan road"},
                             {"type": "dialogue", "topics": ["the_kitchen", "the_road", "the_boat_west"],
                              "label": "Ask Ornella Ferri what she saw"}],
                 topics={
                     "the_kitchen": T(
                         "Did Bosun come to you?",
                         "He comes every time he's in port, and he sits by the stove and looks at me, and I give him a plate. "
                         "I give him what I'd give my husband, and he eats it more politely. He's the only customer I've ever "
                         "given a ten. Don't tell anybody, especially not that Gorza."),
                     "the_road": T(
                         "Why did he go out on the road?",
                         "Because a caravan had come in with a lame boy riding in the back, and the boy cried for his dog, "
                         "which the raptors had taken. Bosun listened to the boy all evening. In the morning he went out on "
                         "the caravan road by himself, and he came back two days later with the other dog, alive, limping, "
                         "with Bosun walking beside it like a nurse. I gave him a ten for that, too."),
                     "the_boat_west": T(
                         "Where is he now?",
                         "He went down to the quay after that and got on an orc supply boat for Saltspur Landing, the "
                         "Horde's camp out on the islands. He was very tired, I could see it, he had to be lifted aboard. "
                         "The orc who runs the camp is a bosun with no ship, they say, and a very lonely man. I think Bosun "
                         "heard about him."),
                 },
                 accept=("Ornella feeds him every time he's in, she says he's the best customer she's ever had. Clear the "
                         "road first, because if he's out there, he'll need it clear."),
                 done=("Go to Saltspur, and quickly, because he's old and that camp's on the edge of the Saltgrave. If you "
                       "find him, give him this, it's a meatball, he likes them cold.")),
            dict(id="wc_bo_bar", title="An Old Dog on a Rock", giver="rq_ornella_ferri", turn_in="saltspur_bosun",
                 zone="Steamwheedle Port", level=43,
                 desc=("Bosun got on an orc supply boat for Saltspur Landing, so tired he had to be lifted aboard, and Ornella "
                       "Ferri thinks he went to find the camp's bosun, an orc with no ship and a very lonely life. The camp "
                       "sits on the edge of the Saltgrave, where the crabs come up out of the surf and the gulls hunt the "
                       "bars. Bosun Kaz Tidewright has sent word that the dog's been out on the landing bar since dawn, "
                       "barking at something. Go out to the bar and bring the old dog in. Then ask Kaz about him."),
                 objectives=[{"type": "fight", "target": "wc_bo_bar", "count": 1,
                              "label": "Get Bosun off the landing bar"},
                             {"type": "dialogue", "topics": ["the_camp", "the_dog", "staying"],
                              "label": "Ask Bosun Kaz Tidewright about the dog"}],
                 topics={
                     "the_camp": T(
                         "How's the camp?",
                         "I'm a bosun running a shore camp, which isn't a job that exists, with four boats and no officer and "
                         "nobody to talk to but the cook. I've been out here a year, and I've had no letters, because nobody "
                         "knows I'm here. I've been eating on my own on the end of the jetty. A month ago, a dog started "
                         "eating with me."),
                     "the_dog": T(
                         "Did Bosun come here before?",
                         "Off the first supply boat of the season, a month ago, and he walked up the jetty and sat down next "
                         "to me and looked at my supper. I gave him half, and he stayed a week, and he slept on my bunk. Then "
                         "he left on the boat, and I thought, well, that's that. Now he's come back, and he's brought you."),
                     "staying": T(
                         "Will you keep him?",
                         "If he'll have me, and it looks like he's decided, because he's on my bunk and he won't get off it. "
                         "He's old, and I'm a sailor without a ship, and between us we make one useful bosun. Every port will "
                         "want him back, I know that. Tell them he's at Saltspur, keeping the camp, and that he's eating well."),
                 },
                 accept=("Take him this meatball, it's cold, he likes them cold. Then bring him off that rock before the tide "
                         "does."),
                 done=("Look at him, asleep on my bunk with his feet in the air, the old fraud. I'm going to build him a "
                       "proper bed, out of a ship's chest. Bill in Ratchet will want to know, so take him the news.")),
            dict(id="wc_bo_home", title="Bosun of Saltspur", giver="saltspur_bosun", turn_in="ratchet_drunk_sailor",
                 zone="Saltspur Landing", level=44,
                 desc=("Bosun has come ashore at Saltspur Landing for good, as far as anyone can tell, asleep on the bunk of "
                       "an orc bosun with no ship who's been eating alone on the end of a jetty for a year. Kaz Tidewright is "
                       "building him a bed out of a ship's chest. Every port from Ratchet to Menethil has a bowl with his "
                       "name on it, and every one of them will want to know. Barnacle Bill is waiting on Ratchet's dock. Go "
                       "and tell him where Bosun is."),
                 objectives=[{"type": "dialogue", "topics": ["the_news", "the_bowls", "the_boat"],
                              "label": "Tell Barnacle Bill where Bosun is"}],
                 topics={
                     "the_news": T(
                         "He's at Saltspur, with the camp's bosun.",
                         "With a bosun, a real one, with no ship, on his bunk, and he's eating well. Of course he is. He always "
                         "did know where he was wanted before anybody else did. He's gone to keep a lonely man company, and "
                         "he'll do it till the end, and he'll do it properly."),
                     "the_bowls": T(
                         "What about all his bowls?",
                         "Molka says she's keeping his under the bar, full, in case he ever comes in on a supply boat. Scrip's "
                         "keeping his by the crane, and Ornella's keeping a plate warm. Ambrose sent word he'll keep his feet "
                         "warm on the pier for him. That's the thing about Bosun, he's never stopped belonging to any of us."),
                     "the_boat": T(
                         "Will you go and see him?",
                         "The Saltspur supply boat goes out of here on the first of every month, and I've decided I'm going "
                         "to be on it, the next one. I've never caught a boat on time in my life. For him, I'll be on the "
                         "dock the night before, sober, with a cold meatball in my pocket. He'll look at me as if I'm late, and I probably still will be."),
                 },
                 accept=("Kaz will want you to tell them all, and so will he, I reckon, if he could talk. Start with Bill, "
                         "he's waited longest."),
                 done=("Here, these are the things nine years of crews have left in his bowls, as presents, and the dock "
                       "kept them for him. He'd want you to have them, I'm sure of it. He always shared."),
                 rewards=[
                     dict(slot="neck", kind="armor", type=None, ident="healer", name="Bosun's Collar",
                          icon="gear_inv_jewelry_necklace_07",
                          flavour="A worn leather collar with nine years of brass tags from every port on two coasts. It "
                                  "smells of salt and dog."),
                     dict(slot="feet", kind="armor", type="mail", ident="hunter",
                          name="Barnacle Bill's Sea Boots", icon="gear_inv_boots_plate_03",
                          flavour="Salt-stained mail boots that have never once made it onto a boat on time. Bosun slept "
                                  "on them for a winter."),
                     dict(slot="dagger", kind="weapon", type="dagger", ident="rogue_crit",
                          name="The Dog-Watch Knife", icon="gear_inv_weapon_shortblade_15",
                          flavour="A sailor's knife for the dog watch, the quiet hours between evening and night. Somebody "
                                  "has carved a little one-eared terrier on the handle."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE EMPTY CHAIR (24-30), bittersweet: Brill, Ratchet, Astranaar and Ashenvale, Undercity and Silverpine, Lumen
    # Reach. The Cluj String Quartet was on a coach to Vienna when the world changed. Andrei the cellist woke in Tirisfal,
    # Toni the violist in Ratchet, and Hana the second violin in Ashenvale, holding Elena's violin case instead of her own.
    # Nobody knows where Elena is. Every Sunday Andrei sets out four chairs. They can't be in one room, so they agree to
    # play the same slow movement at the same hour on every Sunday at dusk, wherever they are, and a Galway pub fiddler in
    # the sky learns Elena's part by ear so the fourth chair isn't empty.
    # =================================================================================================================
    CHAINS["the_empty_chair"] = dict(
        title=("{name} of the Fourth Chair", "Earned bringing the Cluj Quartet back together across the world."),
        people=[
            ("wc_hana_kovarova", "Hana Kovarova", "Astranaar", "The Lakeside Houses", None, "human", "female", 4,
             "Second violin, Cluj String Quartet, though I'm from Brno, and I'll tell you about that if you ask. I play "
             "by the water at night, because the lake listens better than most audiences did."),
        ],
        creatures={
            "Old Grey Worg": dict(template="beast_fast", level=(27, 28), kit="wolf", sprite="worg",
                                  zones=["Silverpine North"], subs=["Olsen's Farthing"], chance=0.45),
        },
        items={
            "wc_ec_letter": (
                "Andrei's Letter to Toni",
                "A letter in Romanian and bad Catalan, folded round a sheet of music. On the front it says Toni Ferrer, "
                "Ratchet, the viola player, he will be late, and underneath, underlined, please don't let him be late."),
            "wc_ec_violin": (
                "Elena's Violin",
                "A violin in a battered black case with a Cluj conservatory sticker on the lid. The top is cracked from "
                "the shoulder to the f-hole, and two of the strings are gone. Inside the case, in pencil, someone has "
                "written E. Vasile, first violin, don't touch."),
            "wc_ec_mended": (
                "Elena's Violin, Mended",
                "The same violin, the crack closed with a line of hide glue so fine you have to tilt it to the light. It "
                "has four new strings of worg gut, and it smells of varnish and of the Undercity, faintly."),
        },
        fights={
            "wc_ec_moonwell": dict(
                zone="Ashenvale West", sub="The Moonwell", level=27, scales=False,
                waves=[["Satyr Trickster", "Satyr Trickster"],
                       ["Satyr Soulstealer", "Satyr Trickster", "Satyr Ravager"],
                       ["Satyr Ravager", "Satyr Soulstealer"]],
                intro=("Hana Kovarova sits on a stone by the moonwell with her violin under her chin, playing something slow "
                       "and very sad, and she doesn't stop when she sees you. Out of the dark under the trees come the "
                       "satyrs, drawn by the music the way moths come to a lamp. They're dancing, horribly, and they're "
                       "getting closer to her with every bar."),
                between=["The first of them fall, and Hana keeps playing, because she says if she stops they'll all come at "
                         "once. Her bow hand is shaking.",
                         "More of them come out of the trees, bigger ones, with their eyes on the violin. Hana moves on to "
                         "the next movement, faster."],
                won=("The last satyr runs back into the dark, and Hana plays the final chord and lets it ring over the "
                     "water. Then she puts the violin down and sits with her head in her hands for a while. When she looks "
                     "up, she asks who sent you, and when you tell her, she laughs and cries at once."),
                where="the moonwell in Ashenvale"),
        },
        quests=[
            dict(id="wc_ec_chairs", title="Four Chairs", giver="rq_andrei_dragomir", turn_in="rq_andrei_dragomir",
                 zone="Brill", level=24,
                 desc=("Andrei Dragomir teaches music to the Forsaken children of Brill who can't sleep, and every Sunday at "
                       "dusk he sets out four chairs in the empty barn behind the inn, and plays the cello alone. He was "
                       "the cellist of the Cluj String Quartet, on a coach to Vienna for a concert, when the world changed. "
                       "He hasn't seen the other three since. Ask him about the chairs. The children of Brill already know not to sit on the fourth."),
                 objectives=[{"type": "dialogue", "topics": ["the_quartet", "the_coach", "the_chairs"],
                              "label": "Ask Andrei Dragomir about the four chairs"}],
                 topics={
                     "the_quartet": T(
                         "Who were the quartet?",
                         "Elena Vasile on first violin, who was the best of us and knew it, Hana Kovarova on second, from "
                         "Brno, who was better than she knew. Toni Ferrer on viola, a Catalan, who was late for everything "
                         "including his own wedding. Me on the cello, the old man, the one who carried the music stands. "
                         "Twelve years together, and we never once had a fight that lasted past supper."),
                     "the_coach": T(
                         "What happened on the coach?",
                         "We were on the motorway outside Budapest, at night, and Elena was asleep against the window with her "
                         "violin case on her knees, and Hana was reading. Toni wasn't there, because he'd missed the coach, of "
                         "course. Then there was a light, and I woke up in a field in Tirisfal with my cello, and nobody else. "
                         "I've had three years to wonder where they woke up."),
                     "the_chairs": T(
                         "Why four chairs?",
                         "Because we always set out four, every rehearsal, every Sunday, for twelve years, and I can't stop. I "
                         "play my part of the Dvorak, the slow movement, and I hear the other three in my head, and the "
                         "children come and sit on the floor. Last week a sailor came through from the docks. He said there's "
                         "a man in Ratchet who plays the viola on the pier on Sundays, very late."),
                 },
                 accept=("Sit on one of the chairs, if you like, but not that one, that one's Elena's. I'll tell you about "
                         "them while I tune."),
                 done=("A man in Ratchet who plays the viola, very late, on a Sunday. It can only be Toni. I've written to "
                       "him, if you'll carry it, because the post from here goes through Undercity and it takes a month.")),
            dict(id="wc_ec_letter", title="Very Late, on a Sunday", giver="rq_andrei_dragomir", turn_in="rq_toni_ferrer",
                 zone="Brill", level=25, grant=["wc_ec_letter"],
                 desc=("A sailor told Andrei Dragomir there's a man in Ratchet who plays the viola on the pier on Sundays, "
                       "very late, and Andrei is certain it's Toni Ferrer, the quartet's violist, who was late for "
                       "everything. Toni missed the coach the night the world changed. Andrei has written him a letter and "
                       "folded it round a sheet of music. Take it to Ratchet. Find Toni, and give it to him before he can be "
                       "late for it."),
                 objectives=[{"type": "deliver", "target": "wc_ec_letter", "count": 1,
                              "label": "Take Andrei's letter to Toni Ferrer in Ratchet"},
                             {"type": "dialogue", "topics": ["the_letter", "the_coach_missed", "hana"],
                              "label": "Ask Toni Ferrer about the quartet"}],
                 topics={
                     "the_letter": T(
                         "Andrei's alive, in Brill.",
                         "Andrei, the old man, with his music stands, alive, teaching children, of course he is. Look, he's "
                         "sent the second movement, with all his old pencil marks, slower here, Toni, watch Elena here. I'm "
                         "sorry, I'm crying on it, give me a minute. He spelled my name wrong, the way he always did."),
                     "the_coach_missed": T(
                         "Why weren't you on the coach?",
                         "Because I was late, because I'm always late, because I stopped for a coffee at the station and the "
                         "coach went without me. I was standing on the pavement in Cluj shouting at a coach, and then there "
                         "was the light, and I was standing on the pier here, still shouting. If I'd been on time, I'd have "
                         "been with them. I've thought about that every day for three years."),
                     "hana": T(
                         "Do you know where the others are?",
                         "Hana, I think, Hana's alive. A night elf sentinel came through on a ship last month, and I was "
                         "playing on the pier, and she said there's a human woman at Astranaar who plays that same music by "
                         "the lake. Nobody else in this world plays the Dvorak. I've been too frightened to go and look, in "
                         "case it isn't her."),
                 },
                 accept=("Don't let him make you late, he'll try, he can't help it. Give it to him and wait while he reads it, "
                         "because he'll want to talk."),
                 done=("Go to Astranaar for me, please, I'll only be late and miss her. Tell her it's Toni, and that I'm "
                       "sorry I missed the coach. She'll know what that means.")),
            dict(id="wc_ec_moonwell", title="The Lake Listens", giver="rq_toni_ferrer", turn_in="wc_hana_kovarova",
                 zone="Ratchet", level=27,
                 desc=("A night elf sentinel told Toni Ferrer there's a human woman at Astranaar who plays the quartet's Dvorak "
                       "by the lake at night, and Toni has been too frightened to go and look in case it isn't her. It's "
                       "almost certainly Hana Kovarova, the quartet's second violin. The trouble is that she's taken to "
                       "playing at the moonwell, and the satyrs come out of the trees to listen. Go to Ashenvale and keep "
                       "them off her while she plays. Then tell her Toni's sorry he missed the coach."),
                 objectives=[{"type": "fight", "target": "wc_ec_moonwell", "count": 1,
                              "label": "Keep the satyrs off Hana at the moonwell"},
                             {"type": "dialogue", "topics": ["the_moonwell", "the_case", "elena"],
                              "label": "Tell Hana Kovarova who sent you"}],
                 topics={
                     "the_moonwell": T(
                         "Why play at the moonwell?",
                         "Because it's the only place in Ashenvale where the sound comes back right, off the water and the old "
                         "stones, like the hall in Cluj. The night elves are very kind, and they come and listen, and they "
                         "don't clap, which I like. The satyrs started coming a month ago. I couldn't stop playing, because "
                         "it's the only thing I've got."),
                     "the_case": T(
                         "Is that your violin?",
                         "No, and that's the thing, it's not mine, it's Elena's. When I woke in Ashenvale, I was holding her "
                         "case, not mine, the one she was holding on the coach. I've been playing my own part on her violin "
                         "for three years, and it's cracked, and it sounds like her. I've never once played her part on it."),
                     "elena": T(
                         "Do you know what happened to Elena?",
                         "No, and I've asked everybody, the sentinels and the druids and every ship's crew that comes through. "
                         "She was asleep against the window, and then I was in a forest holding her violin. I don't know if "
                         "she's alive somewhere, with my violin, or if she isn't anywhere at all. So I keep it, and I keep it "
                         "tuned, in case."),
                 },
                 accept=("Go now, she plays every night, and the satyrs come every night. I'll be at Pastor Lindo's service "
                         "on Sunday, on time, I swear it, waiting for news."),
                 done=("Toni, sorry he missed the coach, and Andrei with his four chairs. I knew they'd be alive, they're "
                       "the kind who are. Elena's violin needs mending before it can play anything properly, and I know who "
                       "should mend it.")),
            dict(id="wc_ec_violin", title="Worg-Gut Strings", giver="wc_hana_kovarova", turn_in="rq_luthier_marrow",
                 zone="Astranaar", level=28, grant=["wc_ec_violin"],
                 desc=("Hana Kovarova woke in Ashenvale holding Elena Vasile's violin instead of her own, and it's been cracked "
                       "from the shoulder to the f-hole for three years. Nobody knows where Elena is. Luthier Gideon Marlowe "
                       "in Undercity made forty violins when he was alive, and the night elves say he's the only one on "
                       "either continent who'd know what to do with it. He'll want proper gut for the strings, and the best "
                       "comes from the old grey worgs in Silverpine. Take him the violin."),
                 objectives=[{"type": "kill", "target": "Old Grey Worg", "count": 4, "zone": "Silverpine North",
                              "label": "Hunt the old grey worgs in Silverpine for gut strings"},
                             {"type": "deliver", "target": "wc_ec_violin", "count": 1,
                              "label": "Take Elena's violin to Luthier Gideon Marlowe in Undercity"},
                             {"type": "dialogue", "topics": ["the_crack", "the_strings", "the_part"],
                              "label": "Ask Luthier Gideon what he can do"}],
                 topics={
                     "the_crack": T(
                         "Can you mend it?",
                         "A clean crack, along the grain, from a fall or a blow, three years old, and nobody's tried to glue it, "
                         "thank the dark. Anybody who'd tried would have ruined it. It's a good Romanian instrument, eighty "
                         "years old, and somebody loved it very much. Yes, I can mend it, and it'll sound better than it did."),
                     "the_strings": T(
                         "Why worg gut?",
                         "Because it's the nearest thing this world has to the sheep gut of the old violins, and the old grey "
                         "worgs are lean and long-lived, and their gut is fine and strong. Steel strings would be louder, and "
                         "they'd be wrong for this one. I've spun them myself, while you watched. It's the first time I've "
                         "done it since I died."),
                     "the_part": T(
                         "Who should play it?",
                         "Not the second violin, she's right, she should keep her own part, and her own place. A violin like "
                         "this wants its own part played on it again, the first violin's, the hard one. I've heard there's an "
                         "Earthborn fiddler in the sky, in Lumen Reach, who plays in an inn. Pub fiddlers can't read a note, "
                         "and they play better than anyone, when it matters."),
                 },
                 accept=("Wrap it in my shawl, it gets cold at night by the lake. Don't let anybody glue it, whatever they "
                         "say, he'll know what to do."),
                 done=("I'll write to the old man in Brill, the cellist, and tell him it's mended, because I want him to "
                       "know who did it. I made forty violins, and I remember every one. I'll remember this one too.")),
            dict(id="wc_ec_fiddler", title="By Ear", giver="rq_andrei_dragomir", turn_in="lr_tf_inn_musician_earth",
                 zone="Brill", level=29, grant=["wc_ec_mended"],
                 desc=("Luthier Gideon Marlowe has mended Elena Vasile's violin and strung it with worg gut, and he's written "
                       "to Andrei Dragomir to say who should play it. Hana wants to keep her own part, so the first violin's "
                       "chair needs somebody else. Gideon has heard of an Earthborn fiddler at the inn in Lumen Reach, Liam "
                       "Doherty, who played twenty years of Thursdays in a pub in Galway and can't read a note. Andrei thinks "
                       "that's exactly right. Take Liam the violin, and ask him."),
                 objectives=[{"type": "deliver", "target": "wc_ec_mended", "count": 1,
                              "label": "Take Elena's violin to Liam Doherty in Lumen Reach"},
                             {"type": "dialogue", "topics": ["the_violin", "reading_music", "the_part"],
                              "label": "Ask Liam Doherty to play Elena's part"}],
                 topics={
                     "the_violin": T(
                         "This is Elena's violin.",
                         "That's a lovely thing, that is, that's a proper instrument, not a fiddle at all. Feel the weight of "
                         "it, and the neck's like silk. My fiddle's made of sky-wood, and it's out of tune in ways I can't "
                         "describe. This one's in tune with something I didn't know I could hear."),
                     "reading_music": T(
                         "Can you read music?",
                         "Not a note, never have, my father couldn't either and he was the best fiddler in Connemara. I learn "
                         "by ear, I've got four hundred tunes in my head and not one on paper. If somebody plays me this slow "
                         "movement once, I'll have it. Twice, and I'll have it right."),
                     "the_part": T(
                         "Will you play it on Sundays?",
                         "At dusk, every Sunday, in the inn, at the same hour as the others play theirs a world away. I'll put "
                         "a chair for Elena next to me, wherever she is, and I'll play her part on her fiddle. Tell the old "
                         "man I'll do it properly. I've never once played anything properly in my life, and I'll do this."),
                 },
                 accept=("Carry it in both arms, like a baby, that's how Elena carried it. Ask him for me, and tell him "
                         "there's a chair."),
                 done=("Sunday at dusk, then, every Sunday, and Toni had better be on time. I'll have it by heart by next "
                       "week, I promise you. Go and tell them.")),
            dict(id="wc_ec_sunday", title="Sunday at Dusk", giver="rq_toni_ferrer", turn_in="rq_andrei_dragomir",
                 zone="Ratchet", level=30,
                 desc=("The Cluj String Quartet can't be in one room. Andrei is in Brill, Toni in Ratchet, Hana in Astranaar, "
                       "and Elena is nowhere anyone knows. So they've agreed to play the slow movement of the Dvorak every "
                       "Sunday at dusk, each of them where they are, and Liam Doherty in Lumen Reach will play Elena's part on "
                       "her mended violin. Toni has sworn to be on time. Go back to Brill and sit with Andrei for the first "
                       "Sunday."),
                 objectives=[{"type": "dialogue", "topics": ["the_first_sunday", "the_fourth_chair", "elena"],
                              "label": "Sit with Andrei for the first Sunday"}],
                 topics={
                     "the_first_sunday": T(
                         "How was it?",
                         "I set out the four chairs, and I tuned, and I waited for dusk, and I played. The children sat on the "
                         "floor. Somewhere in the middle of it, I stopped hearing the others in my head and started hearing "
                         "them for real, or I believed I did. That's the same thing, at my age."),
                     "the_fourth_chair": T(
                         "Is the fourth chair still empty?",
                         "It's empty in Brill, and in Lumen Reach a pub fiddler from Galway is sitting next to one just like "
                         "it, playing Elena's part on Elena's violin, by ear. Hana wrote to say he plays it wrong in two places "
                         "and better in three. Elena would hate it, and then she'd laugh, and then she'd steal his tune. I've "
                         "kept the chair, and I'll always keep it."),
                     "elena": T(
                         "Do you think she's out there?",
                         "I think she's somewhere with Hana's violin, if she's anywhere, playing the second part, and wondering "
                         "who's playing hers. I think if she is, she plays it on Sundays at dusk, because that's what we did. "
                         "So every Sunday at dusk there are five of us, maybe. That's more than most quartets have."),
                 },
                 accept=("Sunday at dusk, I'll be on time, I swear on my viola, I've set three alarms and asked the pastor to "
                         "shout. Go and sit with Andrei, and tell him I was on time."),
                 done=("Toni was on time, I'm told, the pastor wrote to say so, and he'd never have believed it. Here, I "
                       "want you to have these. They came through with us, and we've no use for them now, and the quartet "
                       "owes you a great deal."),
                 rewards=[
                     dict(slot="staff", kind="weapon", type="staff", ident="caster",
                          name="Andrei's Endpin Staff", icon="gear_inv_staff_15",
                          flavour="A cellist's old steel endpin, lengthened into a staff by a Brill smith. It still leaves a "
                                  "small round mark wherever it rests, the way it marked every stage in Europe."),
                     dict(slot="back", kind="armor", type=None, ident="agility", name="Concert Black",
                          icon="gear_inv_misc_cape_13",
                          flavour="A long black concert coat from the Cluj Quartet's tour wardrobe, worn every Sunday at "
                                  "dusk. Its pockets hold rosin and a folded set list."),
                     dict(slot="ring", kind="armor", type=None, ident="healer", name="Elena's Tuning Ring",
                          icon="gear_inv_jewelry_ring_27",
                          flavour="A thin silver ring found in the lining of Elena's violin case. Held near a string, it hums "
                                  "an A that's exactly in tune."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE WATCH THAT RUNS BACKWARDS (46-50), weird and kind: Tanaris and Steamwheedle Port, Menethil Harbor, Fourth Peg,
    # Highrest, Lenswatch. A Swiss pocket watch, its hands going the wrong way round, turns up in a scrapjaw's nest. Every
    # one of its holders says the same strange thing: it counts down to the next time you see somebody you love, and it's
    # never been wrong. Each of them passed it on when it reached zero. You follow it back to where it started, an
    # Earthborn woman in the sky's survey annex, whose grandfather made it for her when she left home, so she'd know how
    # long until Christmas. When it reaches her, it reads zero, and then for the first time it starts going forwards.
    # =================================================================================================================
    CHAINS["the_backwards_watch"] = dict(
        title=("{name}, Keeper of the Backwards Watch", "Earned carrying a watch home the long way round."),
        people=[
            ("wc_lotte_brandli", "Lotte Brandli", "Lenswatch", "The Annex", None, "human", "female", 2,
             "I'm from La Chaux-de-Fonds, where everybody's grandfather made watches, and mine made the best. I keep the "
             "survey's instruments in time, which is a strange job in a place where the sun's so close."),
        ],
        creatures={},
        items={
            "wc_wb_watch": (
                "A Watch That Runs Backwards",
                "A silver pocket watch, Swiss, beautifully made, with its hands going round the wrong way at exactly the "
                "right speed. Inside the case, in small engraved German, it says for Lotte, so you know how much longer. "
                "The time it shows isn't any time of day."),
        },
        fights={},
        quests=[
            dict(id="wc_wb_found", title="The Wrong Way Round", giver="item:wc_wb_watch", turn_in="stw_smith",
                 zone="Northern Tanaris", level=46,
                 starter=dict(item="wc_wb_watch", drops={"Gadgetzan Scrapjaw": 0.05, "Thornback Scorpid": 0.03}),
                 desc=("It was in the creature's nest of bright scrap, ticking, and when you pick it up the ticking doesn't "
                       "change. It's a silver pocket watch, Swiss and beautifully made, and its hands are going round the "
                       "wrong way, at exactly the right speed. Inside the case it says, in engraved German, for Lotte, so "
                       "you know how much longer. The time it shows isn't any time of day. Smith Dorga Ironside at "
                       "Steamwheedle Port mends anything with a spring in it."),
                 objectives=[{"type": "deliver", "target": "wc_wb_watch", "count": 1,
                              "label": "Take the watch to Smith Dorga Ironside at Steamwheedle Port"}],
                 accept=("It ticks against your palm like a small heart. Dorga at the Port will know whether it's broken, "
                         "or whether it's doing this on purpose."),
                 done=("That's not broken, and I'll tell you how I know, because I've had it before. Sit down, out of the "
                       "sun. This watch has been through my forge once already, and it's come back.")),
            dict(id="wc_wb_dorga", title="Nine Hours", giver="stw_smith", turn_in="stw_smith",
                 zone="Steamwheedle Port", level=46,
                 desc=("Smith Dorga Ironside at Steamwheedle Port says the watch that runs backwards isn't broken. She's had "
                       "it before, a year ago, and she knows exactly what it does. It was in her apron for one night, and in "
                       "the morning it read nine hours. Nine hours later, something happened that she doesn't talk about to "
                       "customers. Ask her what it counts down to."),
                 objectives=[{"type": "dialogue", "topics": ["the_first_time", "nine_hours", "where_it_came_from"],
                              "label": "Ask Smith Dorga what the watch counts down to"}],
                 topics={
                     "the_first_time": T(
                         "Where did you get it before?",
                         "A troll sailor sold it to me for a scrap price a year ago, because it ran backwards, and he said it "
                         "was bad luck. I took it apart on that bench, every wheel, and put it back, and it ran backwards just "
                         "the same. There's nothing wrong with it, not one tooth on one wheel. It just goes the wrong way "
                         "round, very precisely."),
                     "nine_hours": T(
                         "What happened after nine hours?",
                         "My son's ship came in, early, three weeks early, and I hadn't seen him in two years, since he went "
                         "to sea. I looked at the watch while he was hugging me, and it said nothing, all the hands at the "
                         "top. Then it started going backwards again from twelve hours. That's when I gave it away, because I "
                         "didn't want to know what it was counting to next."),
                     "where_it_came_from": T(
                         "Who had it before the troll?",
                         "He got it off a fiddler in Menethil Harbor, a human, a Cajun, who plays at the tavern for his supper. "
                         "The troll said the fiddler cried when he sold it, and told him to give it away when it got to zero. "
                         "I didn't, I gave it to a tinker, and the tinker must have lost it in the sand. I think it's been "
                         "trying to get somewhere."),
                 },
                 accept=("Sit down, out of the sun, and put it on the bench where I can see it. Don't wind it, it doesn't "
                         "need winding, it never has."),
                 done=("Take it, I'm not keeping it, I've had my nine hours. Go and ask the fiddler in Menethil where he got "
                       "it. I'd like to know where it's going, as long as it isn't here.")),
            dict(id="wc_wb_dewey", title="The Fiddler Cried", giver="stw_smith", turn_in="mh_tf_earth_fiddler",
                 zone="Steamwheedle Port", level=47,
                 desc=("The watch that runs backwards came to Steamwheedle Port from a troll sailor, who got it from a Cajun "
                       "fiddler in Menethil Harbor. The fiddler cried when he sold it, and told the troll to give it away "
                       "when it got to zero. Smith Dorga had nine hours on it, and she won't say more. Dewey Arceneaux plays "
                       "at the Deepwater Tavern for his supper. Ask him what the watch counted down to for him."),
                 objectives=[{"type": "dialogue", "topics": ["his_count", "zero", "before_me"],
                              "label": "Ask Dewey Arceneaux what the watch counted down to"}],
                 topics={
                     "his_count": T(
                         "What did it count down to for you?",
                         "Forty-one days, when I first got it, and I wound it and shook it and cussed at it, and it kept going "
                         "backwards. I'd come through on my own, no wife, no band, three years in this damp, playing for "
                         "supper. On the forty-first day, a Lafourche boy walked into the tavern with a washboard. He'd been my "
                         "drummer for twenty years."),
                     "zero": T(
                         "What happened at zero?",
                         "Remy's cousin, the boy with the washboard, came in the door just as I was tuning, and the watch in my "
                         "pocket stopped ticking, all hands at the top. I didn't need to look. We played till the tavern threw "
                         "us out, and then we played on the pier. Next morning, the watch was going backwards again, and I "
                         "knew it wasn't mine to keep."),
                     "before_me": T(
                         "Who had it before you?",
                         "An old Thai lady with a sweet cart, at Fourth Peg in the desert, who calls everybody child. She "
                         "gave it to me on a supply boat when I was going north and crying about it. She said it would count "
                         "to somebody, and she was right. She said it wasn't hers either, that it was going home the long way."),
                 },
                 accept=("Ask the fiddler about it, and listen to him play while you do. He'll tell you more if you let him "
                         "finish the tune first."),
                 done=("Going home the long way, that's what Yai said, and I believed her. Celeste down at the docks can get "
                       "you on a boat to the desert. Tell Yai Dewey's still playing.")),
            dict(id="wc_wb_malee", title="Going Home the Long Way", giver="pt_mh_fish", turn_in="rq_malee_srisuk",
                 zone="Menethil Harbor", level=47,
                 desc=("Dewey Arceneaux had the watch that runs backwards for forty-one days, until his drummer walked into "
                       "the tavern, and he got it from an old Thai woman with a sweet cart at Fourth Peg, in the desert. She "
                       "told him it wasn't hers either, and that it was going home the long way. Angler Celeste Boudreaux "
                       "knows the boats south. Go to Fourth Peg and find Yai Malee Srisuk. Ask her where she got it, and buy "
                       "a sweet, because she'll insist."),
                 objectives=[{"type": "explore", "target": "Fourth Peg", "sub": "The Square", "radius": 8, "count": 1,
                              "label": "Find Yai Malee's sweet cart in Fourth Peg"},
                             {"type": "dialogue", "topics": ["her_count", "the_grandson", "before_her"],
                              "label": "Ask Yai Malee Srisuk where she got the watch"}],
                 topics={
                     "her_count": T(
                         "What did it count down to for you?",
                         "Two hundred and six days, child, and I was so angry with it. Two hundred and six days is a long time "
                         "to be an old woman alone in a desert with a cart. I sold sweets, and I looked at it every night, and "
                         "every night it was one day less. I kept it under my pillow so I could hear it."),
                     "the_grandson": T(
                         "What happened at zero?",
                         "My grandson Krit came up the road with a goblin caravan, thin as a stick, with sand in his hair. He'd "
                         "walked from the coast, asking every camp for an old lady with a sweet cart. I gave him a sweet, and "
                         "then I sat down in the dust and couldn't get up. The watch was quiet, all hands at the top, and I "
                         "thought, ah, so that's what you were for."),
                     "before_her": T(
                         "Who had it before you?",
                         "A Norwegian woman, very tall, very cross, who climbs trees for the weather, at the top of the great "
                         "tree where the wyverns fly. She came down to buy sweets and saw me crying over my cart and gave it to "
                         "me. She said she'd had her turn. She said, it's for a girl called Lotte, it's going home, pass it on."),
                 },
                 accept=("Fourth Peg's a long way, and Yai will feed you till you can't move. Tell her Dewey sent you, and "
                         "that he's still playing."),
                 done=("Take a sweet, child, take two, you'll need them for the climb. The tall woman is at the very top of "
                       "the tree. Tell her the watch counted to my Krit, and she'll be glad.")),
            dict(id="wc_wb_ingrid", title="Her Turn", giver="rq_malee_srisuk", turn_in="ub_transplant",
                 zone="Fourth Peg", level=48,
                 desc=("Yai Malee Srisuk had the watch that runs backwards for two hundred and six days, until her grandson "
                       "walked up the road to her cart. She got it from a very tall, very cross Norwegian woman who climbs "
                       "the great tree for the weather. The woman said the watch is for a girl called Lotte, and that it's "
                       "going home. Ingrid Haugen keeps the weather post at Highrest, the last bed on the tree. Climb up and "
                       "ask her about her turn."),
                 objectives=[{"type": "explore", "target": "Highrest", "sub": "The Weather Post", "radius": 8, "count": 1,
                              "label": "Climb to the weather post at Highrest"},
                             {"type": "dialogue", "topics": ["her_turn", "lotte", "the_survey"],
                              "label": "Ask Ingrid Haugen about her turn with the watch"}],
                 topics={
                     "her_turn": T(
                         "What did it count down to for you?",
                         "Eleven days, and I'm a scientist, so I wrote down every reading. It kept perfect time backwards, to "
                         "the second, against my chronometer. On the eleventh day the storm that had pinned me on this tree for "
                         "a month broke, and the wind dropped, and a wyvern came up out of the cloud with my brother on it. I "
                         "hadn't known he was alive."),
                     "lotte": T(
                         "How do you know it's for Lotte?",
                         "Because it says so, inside, in German, for Lotte, so you know how much longer, and because I asked. "
                         "The surveyors of the Patient Lens found it before me, on an empty island, and they'd read the "
                         "inscription. They said there's an Earthborn woman called Lotte in their annex. They thought it might "
                         "be hers, and they're too polite to ask."),
                     "the_survey": T(
                         "Why didn't they give it to her?",
                         "Because the surveyor-captain measured it for a month first, he couldn't help himself, and then he "
                         "gave it to me to take down the tree, and I had my eleven days. Then I gave it to an old lady who was "
                         "crying over a sweet cart, because she needed it more than Lotte did, that day. It's been going round "
                         "like that ever since. Take it up to Lenswatch, it's time."),
                 },
                 accept=("It's a long climb, and the wind will try to take you off the bark. Tell her Krit came home."),
                 done=("Go up to Lenswatch and see the surveyor-captain, and don't let him measure it again. He'll want to. "
                       "Tell him I said it's time it went home.")),
            dict(id="wc_wb_lens", title="Measured for a Month", giver="ub_transplant", turn_in="lw_surveyor",
                 zone="Highrest", level=49,
                 desc=("Ingrid Haugen had the watch that runs backwards for eleven days, until the storm broke and a wyvern "
                       "brought her brother up through the cloud. She got it from the surveyors of the House of the Patient "
                       "Lens, who found it on an empty island and measured it for a month. Surveyor-Captain Ilvaro Destren "
                       "has spent his whole life measuring things. He knows there's an Earthborn woman named Lotte in his "
                       "own annex. Go to Lenswatch and ask him why he never took it to her."),
                 objectives=[{"type": "dialogue", "topics": ["the_measurements", "the_island", "lotte"],
                              "label": "Ask Surveyor-Captain Ilvaro Destren about the watch"}],
                 topics={
                     "the_measurements": T(
                         "What did you measure?",
                         "Everything I could, for a month, against our best crystal clocks. It keeps perfect time, backwards, "
                         "to a hair, and nothing in it should make it do that. Then it reached zero on the morning a skiff "
                         "came in from the Reaches with my sister's boy, who we'd thought was lost. I stopped measuring "
                         "after that."),
                     "the_island": T(
                         "Where did you find it?",
                         "On an empty island in the low country, lying on a flat stone as if somebody had set it down to rest. "
                         "There was nobody on the island, and no sign that anybody had ever been there. It was ticking. It "
                         "was going backwards, and it had a girl's name inside."),
                     "lotte": T(
                         "Why didn't you take it to her?",
                         "Because I'm a coward, and because I didn't know what it would say. If it said years, I couldn't "
                         "bear to give her that. So I gave it to the Norwegian to take down the tree, and I told myself it "
                         "would find its way. It seems it went the long way round, and it seems it's found it."),
                 },
                 accept=("He'll want to measure it again, I promise you, so hold onto it. Tell him the weather's broken, and "
                         "it's time."),
                 done=("Lotte Brandli keeps our instruments in time in the Annex, which is either very funny or very sad. "
                       "Take it to her now, before I lose my nerve again. I'll stand at the door, if you don't mind.")),
            dict(id="wc_wb_lotte", title="So You Know How Much Longer", giver="lw_surveyor", turn_in="wc_lotte_brandli",
                 zone="Lenswatch", level=50, grant=["wc_wb_watch"],
                 desc=("The watch that runs backwards has gone round the world the long way, counting down to a son's ship, a "
                       "drummer with a washboard, a grandson on a desert road, a brother on a wyvern and a boy come home from "
                       "the Reaches. Every holder passed it on at zero. Inside, it says for Lotte, so you know how much "
                       "longer. Lotte Brandli keeps the survey's instruments in time in the Annex at Lenswatch. Take it to "
                       "her."),
                 objectives=[{"type": "deliver", "target": "wc_wb_watch", "count": 1,
                              "label": "Take the watch to Lotte Brandli in the Annex"},
                             {"type": "dialogue", "topics": ["the_watch", "grandfather", "forwards"],
                              "label": "Give Lotte Brandli her watch"}],
                 topics={
                     "the_watch": T(
                         "Is this yours?",
                         "Oh, oh, that's Opa's, that's the watch Opa made me when I went to university in Zurich. He made it "
                         "run backwards so I'd know how long until Christmas, until I came home to La Chaux-de-Fonds. It was "
                         "in my coat pocket when the world changed, and when I woke up it was gone. I thought I'd lost it "
                         "forever."),
                     "grandfather": T(
                         "Where's your grandfather?",
                         "At home, I suppose, in his workshop, in the other world, with the cuckoo clocks he pretended to hate. "
                         "He was ninety, and he didn't come through, and I'll never see him again. He always said a good watch "
                         "finds its way home, and he said it about people too. I never thought he meant it so exactly."),
                     "forwards": T(
                         "The hands have stopped at the top.",
                         "It's at zero, look, all the hands at the top, and now it's going forwards, listen to it. It's never "
                         "gone forwards in its life, Opa built it not to. I think it's finished, I think it's done what he made "
                         "it for. I'm home, as much as I'll ever be, and it knows."),
                 },
                 accept=("I'll stand at the door, I've earned that much and no more. Give it to her, and then come and tell "
                         "me what it says."),
                 done=("Take these, please, they're from the survey's stores and the captain says you're to have your "
                       "pick. I'll keep the watch running forwards on my bench, next to the instruments, where I can hear "
                       "it. It keeps perfect time, he'd be so cross."),
                 rewards=[
                     dict(slot="head", kind="armor", type="leather", ident="rogue_crit",
                          name="Werner's Loupe Cap", icon="gear_inv_helmet_45",
                          flavour="A watchmaker's leather cap with a brass loupe hinged over one eye. Through it, every "
                                  "moving part of anything is perfectly clear."),
                     dict(slot="feet", kind="armor", type="plate", ident="tank", name="Hands-Back Sabatons",
                          icon="gear_inv_boots_plate_06",
                          flavour="Heavy plate boots from the survey's stores, each with a little clock face set in the "
                                  "heel. The hands go backwards until the wearer's needed."),
                     dict(slot="ring", kind="armor", type=None, ident="caster", name="Lotte's Ring of Hours",
                          icon="gear_inv_jewelry_ring_29",
                          flavour="A silver ring with twelve tiny notches round the band, made by a watchmaker in La "
                                  "Chaux-de-Fonds for a granddaughter going away to Zurich."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE KITE (18-24), uplifting: the Southern Barrens and Camp Taurajo, Southshore and the Hillsbrad orchards,
    # Splintertree Post, Ardenhall in the Crownlands. Tilly Marchbank is nine, a refugee from the fallen islands of
    # Lowmere living in Ardenhall's meadow, and nobody up there has ever been down. She flew a kite off the terrace's edge
    # with a letter on its tail: is there anybody down there, what's it like, write your answer and pass it on to
    # somebody far away, and send it home when it's full. It comes down in the Barrens. A tauren boy, a Southshore boy
    # who thinks orcs eat people, and an orc boy who's never met a human each write a line, and you carry it home.
    # =================================================================================================================
    CHAINS["the_kite"] = dict(
        title=("{name}, Who Carried the Kite", "Earned carrying a child's kite round the world and home again."),
        people=[
            ("wc_tilly_marchbank", "Tilly Marchbank", "Ardenhall", "The Refugees' Meadow", None, "aetherian", "female",
             1, "I'm nine and three quarters, and I'm from Lowmere, which isn't there any more. I sent a kite down to the "
                "ground, and I'm waiting for it to come back, and Elder Tomas says kites don't do that."),
        ],
        creatures={},
        items={
            "wc_kt_kite": (
                "A Kite With a Letter",
                "A diamond kite of blue silk and sky-reed, torn at one corner, with a long tail of knotted ribbons. On the "
                "widest ribbon, in a child's careful hand, it says, is there anybody down there, what is it like, write "
                "your answer and pass it on to somebody far away, and send it home when it's full, love from Tilly, "
                "Ardenhall, in the sky."),
        },
        fights={
            "wc_kt_orchard": dict(
                zone="Western Hillsbrad", sub="Hillsbrad Orchard", level=21, scales=False,
                waves=[["Orchard Wasp", "Orchard Wasp"],
                       ["Giant Spider", "Orchard Wasp", "Orchard Wasp"],
                       ["Orchard Wasp", "Giant Spider", "Orchard Wasp"]],
                intro=("Pip flew the kite off the hill above the orchard to show it really flies, and the wind took it and "
                       "dropped it into the top of the oldest apple tree, right beside the wasps' nest. The wasps aren't "
                       "pleased. Pip is standing at the bottom of the tree in tears, saying he's sorry, over and over, to "
                       "the kite."),
                between=["The first of the wasps fall in the grass. The nest is humming like a kettle, and more are coming "
                         "out.",
                         "Something with too many legs comes down the trunk toward the kite, interested in the ribbons."],
                won=("The orchard is quiet, apart from Pip, who has stopped crying and started cheering. You climb up and "
                     "unhook the kite, and it's barely torn, just one more ribbon frayed. Pip says that one can be his, "
                     "because he flew it highest."),
                where="the Hillsbrad orchard"),
            "wc_kt_gardens": dict(
                zone="The Crownlands", sub="The Hanging Gardens", level=23, scales=False,
                waves=[["Runaway Topiary", "Gilded Peafowl"],
                       ["Menagerie Ape", "Runaway Topiary"],
                       ["Runaway Topiary", "Menagerie Ape", "Gilded Peafowl"]],
                intro=("The skiff comes in over the Crownlands, and the wind off the drop snatches the kite out of your hands "
                       "and carries it into the Hanging Gardens. It comes down on a hedge clipped into the shape of a swan, "
                       "which turns its head to look at it. All over the garden, the topiary is waking up, and the menagerie "
                       "ape has seen the ribbons."),
                between=["The first hedge-beast goes down in a shower of clippings. The ape has the kite's tail in one fist.",
                         "The peafowl are screaming, the topiary swan is advancing, and the ape is trying to eat a ribbon."],
                won=("The gardens are still. The ape has dropped the kite and gone up a tree to sulk, and the swan hedge has "
                     "gone back to being a hedge. The kite is muddy and every ribbon on its tail is full of writing, and "
                     "Ardenhall's meadow is just across the bridge."),
                where="the Hanging Gardens of the Crownlands"),
        },
        quests=[
            dict(id="wc_kt_kite", title="Is There Anybody Down There", giver="item:wc_kt_kite",
                 turn_in="taurajo_young_calf", zone="Southern Barrens", level=18,
                 starter=dict(item="wc_kt_kite", drops={"Windspire Harpy": 0.05, "Rift Cliffhawk": 0.04}),
                 desc=("The creature had it tangled in its claws, a diamond kite of blue silk and sky-reed with a long tail "
                       "of knotted ribbons. On the widest ribbon, in a child's careful hand, there's a letter. It asks if "
                       "there's anybody down there and what it's like, and it asks whoever finds it to write an answer, pass "
                       "it on to somebody far away, and send it home when it's full. It's signed Tilly, Ardenhall, in the "
                       "sky. The nearest child is at Camp Taurajo."),
                 objectives=[{"type": "deliver", "target": "wc_kt_kite", "count": 1,
                              "label": "Take the kite to Little Rundu at Camp Taurajo"}],
                 accept=("The silk is soft and smells of somewhere colder. A letter like this wants a child to answer it, "
                         "and Camp Taurajo has a small one who wants to be tall."),
                 done=("From the sky, from a girl in the sky, she's asking if anybody's down here! Grandmother, there's a "
                       "girl in the sky! I'm going to write that we're here, and that I'm going to be as tall as the totem "
                       "pole.")),
            dict(id="wc_kt_rundu", title="As Tall as the Totem", giver="taurajo_drum_keeper",
                 turn_in="hbw_ss_child_pip", zone="Camp Taurajo", level=20, grant=["wc_kt_kite"],
                 desc=("Little Rundu has written his line on Tilly's kite, in charcoal, very large, and it says that there are "
                       "tauren down here and he's going to be as tall as the totem pole. Drum-Keeper Rohan says the letter "
                       "asks for it to go to somebody far away, and the farthest place he can think of is across the sea, "
                       "where the humans are. There's a boy in Southshore the sailors talk about, who asks every orc off "
                       "the boats if they really eat people. Take the kite to Pip Corwin in Southshore. Rundu wants to know what he writes."),
                 objectives=[{"type": "deliver", "target": "wc_kt_kite", "count": 1,
                              "label": "Take the kite to Pip Corwin in Southshore"},
                             {"type": "fight", "target": "wc_kt_orchard", "count": 1,
                              "label": "Get the kite back out of the orchard tree"},
                             {"type": "dialogue", "topics": ["the_letter", "pips_line", "far_away"],
                              "label": "Ask Pip Corwin what he'll write"}],
                 topics={
                     "the_letter": T(
                         "This kite came from the sky.",
                         "From the sky, really, from a girl who lives in the sky? And a tauren wrote on it too, look, it's "
                         "huge writing. My mum says tauren are as big as houses and eat grass. Is that true, do they really "
                         "eat grass?"),
                     "pips_line": T(
                         "What will you write?",
                         "That down here there are sheep, and fish, and orcs, and the orcs don't eat people, because I asked "
                         "one and he laughed. I'm going to write that I flew her kite higher than the chapel. I'm going to "
                         "write that I'm sorry about the wasps. I'm not going to write about crying."),
                     "far_away": T(
                         "Where should it go next?",
                         "To an orc, a real one, a boy, so he can write that he doesn't eat people either and then she'll "
                         "believe it. My mum says the orcs are in the forest over the sea, cutting trees. Send it to one of "
                         "them. Tell him Pip said hello and isn't scared."),
                 },
                 accept=("Fly it over the sea, if the wind's right. If it's not, take a boat like a sensible person, the "
                         "wind can't be trusted with a letter like that."),
                 done=("I wrote it, look, I wrote it really neat. Can you tell her I'm eight, and that I'm going to be a "
                       "sailor? Write it on the end bit, I've run out of room.")),
            dict(id="wc_kt_varg", title="Pip Isn't Scared", giver="hbw_ss_farmer_holloway",
                 turn_in="sp_tf_barracks_youth", zone="Southshore", level=22, grant=["wc_kt_kite"],
                 desc=("Pip Corwin has written his line on Tilly's kite, that there are sheep and fish and orcs down here, and "
                       "the orcs don't eat people, because he asked one. Farmer Tom Holloway says the boy won't rest until it "
                       "goes to an orc his own age. The Warsong have a logging post in Ashenvale, Splintertree, and there's "
                       "a young orc in the barracks who's never met a human. Take the kite across the sea to Young Varg at "
                       "Splintertree Post. Tell him Pip said hello, and isn't scared."),
                 objectives=[{"type": "deliver", "target": "wc_kt_kite", "count": 1,
                              "label": "Take the kite to Young Varg at Splintertree Post"},
                             {"type": "dialogue", "topics": ["pip", "vargs_line", "up"],
                              "label": "Ask Young Varg what he'll write"}],
                 topics={
                     "pip": T(
                         "A human boy says hello, and he isn't scared.",
                         "A human boy, Pip, eight, he wants to be a sailor, and he thought orcs eat people? I've never met a "
                         "human, not one, I've only seen them on the far side of the river. They look like skinny pink elves. "
                         "Tell him orcs don't eat people, we eat boar, three a day in the mess."),
                     "vargs_line": T(
                         "What will you write?",
                         "That I'm old enough to swing an axe, and the trees here watch you back, and the night elves walk "
                         "like cats. That I've never seen the sea, and Pip's lucky. I'm going to write it in orcish and then "
                         "in the trade tongue underneath, in case the girl in the sky can't read orcish. I don't think "
                         "anybody up there can."),
                     "up": T(
                         "Where should it go next?",
                         "Home, it says, send it home when it's full, and it's full now, look, there's no ribbon left. The "
                         "goblins at the Crossroads say there's a skiff that goes up to the sky from the big tree. Take it up "
                         "there, back to her. Tell her an orc wrote it, and that he's sorry his writing's bad."),
                 },
                 accept=("Pip asked me to say he'll be watching for a boat coming back, and I told him it might be a while. "
                         "Mind the kite on the crossing, the sea wind's rough."),
                 done=("There, done, orcish and trade tongue both, and I've drawn a boar at the bottom so she knows what we "
                       "eat. It's full, all of it. It has to go up now.")),
            dict(id="wc_kt_gardens", title="The Wind Off the Drop", giver="pt_splintertree_hide",
                 turn_in="ad_skiffmaster", zone="Splintertree Post", level=23, grant=["wc_kt_kite"],
                 desc=("Tilly's kite has a line from a tauren boy in the Barrens, a human boy in Southshore and an orc boy in "
                       "Ashenvale, and every ribbon on its tail is full. Her letter says to send it home when it's full. "
                       "Tanner Skarn at Splintertree says the skiffs that go up the great tree to the sky will carry it on, "
                       "as far as the Crownlands. Ardenhall sits on the far side of the Hanging Gardens, and the wind off the "
                       "drop is strong. Take it up, and hold on to it."),
                 objectives=[{"type": "fight", "target": "wc_kt_gardens", "count": 1,
                              "label": "Get the kite back from the Hanging Gardens"},
                             {"type": "deliver", "target": "wc_kt_kite", "count": 1,
                              "label": "Bring the kite to Skiffmaster Wren Castellane at Ardenhall"}],
                 accept=("Varg's been impossible since he wrote his line, he thinks he's a scholar now. Take the thing up "
                         "to the sky before he asks to add a postscript."),
                 done=("That's Tilly's kite, I'd know it anywhere, she flew it off my terrace edge with half the meadow "
                       "watching. Elder Tomas said it'd never come back. She's in the meadow, she's always in the meadow, "
                       "looking down.")),
            dict(id="wc_kt_home", title="Full", giver="ad_skiffmaster", turn_in="wc_tilly_marchbank",
                 zone="Ardenhall", level=24, grant=["wc_kt_kite"],
                 desc=("Tilly Marchbank's kite has come home to Ardenhall, muddy and full, with a line on every ribbon from "
                       "three children on the ground who had never heard of the sky. Tilly is nine and three quarters, and "
                       "she's from Lowmere, an island that isn't there any more. Nobody she knows has ever been down to the "
                       "ground. She's in the refugees' meadow, looking down over the edge, where she's waited every day since "
                       "she flew it. Give her the kite."),
                 objectives=[{"type": "deliver", "target": "wc_kt_kite", "count": 1,
                              "label": "Give Tilly Marchbank her kite"},
                             {"type": "dialogue", "topics": ["the_lines", "down_there", "the_next_kite"],
                              "label": "Read the kite with Tilly"}],
                 topics={
                     "the_lines": T(
                         "Read the lines.",
                         "There's a tauren who's going to be as tall as a totem pole, and I don't know what a totem pole is, "
                         "but it sounds very tall. There's a boy called Pip who's eight and wants to be a sailor, and he says "
                         "orcs don't eat people. Then there's an orc who says they eat boar, and he's drawn one, and it's got "
                         "a very sad face. I love it."),
                     "down_there": T(
                         "What do you think of the ground?",
                         "Elder Tomas always said the ground was empty, or full of monsters, and nobody knew which. It isn't "
                         "either, it's full of children. They've got sheep and fish and forests that watch you and a whole sea, "
                         "and they don't know about the sky either. They're just like us, except they've got more floor."),
                     "the_next_kite": T(
                         "Will you send another?",
                         "Tomorrow, with three ribbons, one for each of them, and I'll write back what it's like up here. I'll "
                         "tell Pip about the skiffs and Rundu about the tallest tower in the Crownlands. I'll tell Varg that "
                         "we've never had a boar. Mender Leila says she'll sew me a bigger one, so it can carry more."),
                 },
                 accept=("She'll cry, I warn you, and so will half the meadow, and so might I. Give it to her yourself, "
                         "you've carried it the whole way."),
                 done=("Elder Tomas says you're to have something from the house, because I haven't got anything, and he "
                       "says the Matriarch agreed. I've tied a ribbon on each one. They're blue, because that's the colour "
                       "of my kite."),
                 rewards=[
                     dict(slot="back", kind="armor", type=None, ident="caster", name="Tilly's Kite Tail",
                          icon="gear_inv_misc_cape_18",
                          flavour="A cloak of blue silk ribbons, every one written on in a different child's hand. It "
                                  "lifts a little in any wind, as if it would like to fly."),
                     dict(slot="mace_1h", kind="weapon", type="mace_1h", ident="healer", name="Rundu's Drumstick",
                          icon="gear_inv_mace_05",
                          flavour="A tauren drumstick of kodo bone, borrowed from Drum-Keeper Rohan and never given back. "
                                  "It keeps time with the wearer's heartbeat."),
                     dict(slot="waist", kind="armor", type="leather", ident="strength", name="Varg's Barracks Belt",
                          icon="gear_inv_belt_32",
                          flavour="A young orc's first belt, cut too long and punched with extra holes for growing into. "
                                  "Somebody has scratched a small boar on the buckle."),
                 ]),
        ],
    )

    # =================================================================================================================
    # SNAP (32-36), heartwarming and funny: Stranglethorn and Grom'gol, Booty Bay, Ratchet, Camp Taurajo and the raptor
    # grounds of the Southern Barrens. A warm speckled egg turns up in a Gurubashi beast-drover's sack, and it isn't a
    # jungle egg. Somebody's been stealing Sunscale eggs from the Barrens and shipping them across the sea for the arena
    # pits. On the way to finding out who, it hatches in your bag, the hatchling decides you're her mother, and she eats
    # everything. You take her home to the Barrens, hold the nest against the raptor that robs nests, and her own flock
    # takes her in.
    # =================================================================================================================
    CHAINS["snap"] = dict(
        title=("{name}, Mother of Raptors", "Earned taking a stolen raptor hatchling home across the sea."),
        people=[],
        creatures={},
        items={
            "wc_re_egg": (
                "A Warm Speckled Egg",
                "A raptor egg the size of a melon, gold with rust-red speckles, and warm. Something inside it shifts when "
                "you hold it to your ear, and then knocks, twice, quite firmly."),
            "wc_re_snap": (
                "Snap",
                "A raptor hatchling the length of your forearm, gold and rust-red, with very large feet and a great many "
                "small teeth. She rides in your bag with her head out, and she's eaten a strap, a map and most of a boot."),
        },
        fights={
            "wc_re_pits": dict(
                zone="Central Stranglethorn", sub="Gurbashi Flats", level=34, scales=False,
                waves=[["Gurbashi Beast-Drover", "Gurbashi Beast-Drover"],
                       ["Gurbashi Gatekeeper", "Bloodvine Raptor", "Gurbashi Beast-Drover"],
                       ["Gurbashi Gatekeeper", "Gurbashi Gatekeeper"]],
                intro=("The egg cracks in your bag on the road past the Gurubashi flats, and a hatchling the length of your "
                       "forearm climbs out, looks at you, and screams. The beast-drovers on the flats hear it. They know a "
                       "Sunscale scream when they hear one, and that one's worth a purse in the arena pits, and they come "
                       "running with nets and poles."),
                between=["The first drovers go down in the grass. The hatchling has climbed onto your shoulder and is "
                         "screaming at them in a very small voice.",
                         "The arena's gatekeepers come out to see what the noise is about. The hatchling bites one on the "
                         "ankle, very hard, and looks enormously pleased with herself."],
                won=("The flats are quiet. The hatchling climbs down off your shoulder, eats a drover's glove, and climbs back "
                     "into your bag with her head sticking out. She's decided where she lives, and it's with you."),
                where="the Gurubashi flats"),
            "wc_re_nest": dict(
                zone="Southern Barrens", sub="Raptor Grounds", level=36, scales=False,
                waves=[["Sunscale Stalker", "Sunscale Lashtail"],
                       ["Sunscale Lashtail", "Sunscale Stalker", "Sunscale Lashtail"],
                       ["Razorbeak the Nestbreaker"]],
                intro=("At the edge of the raptor grounds, Snap goes quiet in your bag for the first time since she hatched, "
                       "and puts her head up, and sniffs. The Sunscale flock smell her, and they smell you, and they come out "
                       "of the long grass to see which of you is the thief. Beastcaller Nira said this would happen. Hold "
                       "your ground and don't run, and don't hurt the Nest-Mother."),
                between=["The flock's young males back off into the grass, hissing. Snap is answering them, very loudly, from "
                         "your shoulder.",
                         "The flock scatters all at once, and the Nest-Mother crouches over her clutch. Something big is "
                         "coming through the grass, the one that robs nests, and it's come for the eggs."],
                won=("Razorbeak the Nestbreaker is down. The Nest-Mother stands up from her clutch, walks over very slowly, "
                     "and puts her nose against Snap's. Snap climbs down off your shoulder and goes and stands under her, "
                     "between her feet. Then she turns round and screams at you once, and you think that's goodbye."),
                where="the raptor grounds of the Southern Barrens"),
        },
        quests=[
            dict(id="wc_re_egg", title="A Warm Speckled Egg", giver="item:wc_re_egg", turn_in="gromgol_beast_handler",
                 zone="Central Stranglethorn", level=32,
                 starter=dict(item="wc_re_egg", drops={"Gurbashi Beast-Drover": 0.06, "Gurbashi Gatekeeper": 0.03}),
                 desc=("It was in the drover's sack, wrapped in straw, a raptor egg the size of a melon, gold with rust-red "
                       "speckles and still warm. It isn't like the jungle raptors' eggs, which are green. Something inside it "
                       "shifts when you hold it to your ear, and then it knocks, twice, quite firmly. Beast-Handler Kozza "
                       "keeps the tamed raptors at Grom'gol. She'll know what it is."),
                 objectives=[{"type": "deliver", "target": "wc_re_egg", "count": 1,
                              "label": "Take the egg to Beast-Handler Kozza at Grom'gol"}],
                 accept=("Keep it warm, against your chest, inside your shirt. Kozza at Grom'gol knows raptors better than "
                         "anybody south of the Vine Road."),
                 done=("That's no jungle egg, that's Sunscale, from the Barrens, across the sea, and it's due to hatch any "
                       "day. Somebody's been stealing eggs, and I know where they're going, so sit down.")),
            dict(id="wc_re_smugglers", title="Eggs for the Pits", giver="gromgol_beast_handler",
                 turn_in="bootybay_smuggler", zone="Grom'gol", level=33, grant=["wc_re_egg"],
                 desc=("Beast-Handler Kozza says the egg is Sunscale, from the raptor grounds of the Southern Barrens across "
                       "the sea, and it's due to hatch any day. Somebody's been stealing Barrens eggs and shipping them over "
                       "to raise for the Gurubashi arena pits, where a raptor that's never seen its own flock fights to the "
                       "death. The beast-drovers on the flats carry them in. Kozza wants the drovers stopped, and she wants "
                       "to know who ships them. Velvet Pike, at Booty Bay, smuggles everything else, so she'll know."),
                 objectives=[{"type": "fight", "target": "wc_re_pits", "count": 1,
                              "label": "Get the hatchling away from the Gurubashi drovers"},
                             {"type": "dialogue", "topics": ["the_trade", "the_ships", "the_hatchling"],
                              "label": "Ask Velvet Pike who ships the eggs"}],
                 topics={
                     "the_trade": T(
                         "Who ships raptor eggs?",
                         "I didn't see you, and I'm not telling you, and this is a very good question. The arena pays forty "
                         "gold a clutch for Barrens eggs, because a Sunscale raised in the pits fights like nothing else alive. "
                         "I don't touch it, and that's not because I'm nice. It's because the eggs hatch in the hold, and then "
                         "you've got a boat full of very small, very angry raptors."),
                     "the_ships": T(
                         "Where do they come from?",
                         "Ratchet, on a goblin boat, in crates marked salt fish. The goblin who loads them is Fintan, who's "
                         "built a whole career on never asking what's in the crates. I'd wager he's never asked about these, "
                         "either. You might want to ask him for him."),
                     "the_hatchling": T(
                         "What do I do with her?",
                         "You've got a raptor in your bag, and she's eating the strap, and she thinks you're her mother. That's "
                         "your problem, and it's a bigger one every day, because they grow fast. Take her home, across the sea, "
                         "to her own flock, if they'll have her. Do it before she's big enough to eat you."),
                 },
                 accept=("Take the egg with you, it won't hatch any kinder here. If it hatches on the road, don't let the "
                         "drovers have it, whatever they offer."),
                 done=("It hatched on you, did it, and now it won't get out of your bag? I'm sorry, I'm laughing, it's just "
                       "your face. She's chewing your map. Go and see Fintan.")),
            dict(id="wc_re_fintan", title="Salt Fish", giver="bootybay_smuggler", turn_in="ratchet_smuggler",
                 zone="Booty Bay", level=34, grant=["wc_re_snap"],
                 desc=("The Sunscale egg hatched on the Gurubashi flats, and the hatchling has decided you're her mother. She "
                       "rides in your bag with her head out, screaming at anything that comes near, and she's eaten a strap "
                       "and most of a map. Velvet Pike says the eggs come over from Ratchet in crates marked salt fish, "
                       "loaded by a goblin called Fintan, who never asks what's in the crates. Take the hatchling across the "
                       "sea to Ratchet. Show Fintan what was in his salt fish."),
                 objectives=[{"type": "deliver", "target": "wc_re_snap", "count": 1,
                              "label": "Show the hatchling to Smuggler Fintan in Ratchet"},
                             {"type": "dialogue", "topics": ["the_crates", "the_buyer", "her_name"],
                              "label": "Ask Smuggler Fintan about the salt fish"}],
                 topics={
                     "the_crates": T(
                         "This came out of your salt fish.",
                         "That came out of, no, no, that's not salt fish, that's a raptor, and it's looking at me. I've been "
                         "loading those crates for a year, and I thought they were very warm for fish, and I didn't ask, "
                         "because I never ask. She's biting my boot. I think I deserve that."),
                     "the_buyer": T(
                         "Who brings you the crates?",
                         "A pair of Razormane from Blackthorn Ridge, who bring them to the edge of town at night and take their "
                         "money from a goblin from the arena. The quilboar raid the raptor grounds when the Nest-Mother's off "
                         "hunting. I'll tell the Cartel, and the boat won't run again. I'm going to start asking what's in "
                         "crates, and I'm not happy about it."),
                     "her_name": T(
                         "Does she have a name?",
                         "She should have, she's going to need one, she's going to be eight feet long and terrify people. Call "
                         "her Snap, because that's what she's doing to my boot. Snap, stop it. She won't stop it, will she?"),
                 },
                 accept=("Don't let her near the boat's rigging, she'll eat it. Take her over to Ratchet and show the goblin "
                         "what his fish looked like."),
                 done=("Snap, she's called Snap now, and she's never going to let go of my boot. Take her home. Beastcaller "
                       "Nira at Camp Taurajo knows the raptor grounds, and she'll know whether they'll have her back.")),
            dict(id="wc_re_nira", title="Whether They'll Have Her", giver="ratchet_smuggler",
                 turn_in="taurajo_beast_trainer", zone="Ratchet", level=35, grant=["wc_re_snap"],
                 desc=("Snap is a Sunscale hatchling stolen as an egg from the raptor grounds of the Southern Barrens, shipped "
                       "across the sea in crates marked salt fish, hatched on the Gurubashi flats, and named by a goblin she "
                       "was biting at the time. She thinks you're her mother. She needs to go home before she's too big to "
                       "carry, and before she forgets what a raptor is. Beastcaller Nira at Camp Taurajo knows the Sunscale "
                       "flock. Take Snap to her and ask whether they'll have her back."),
                 objectives=[{"type": "deliver", "target": "wc_re_snap", "count": 1,
                              "label": "Take Snap to Beastcaller Nira at Camp Taurajo"},
                             {"type": "dialogue", "topics": ["the_flock", "the_nest_mother", "the_thief"],
                              "label": "Ask Beastcaller Nira whether the flock will take Snap back"}],
                 topics={
                     "the_flock": T(
                         "Will her flock take her back?",
                         "Maybe, and maybe not, because she smells of you and of a boat and of goblins. The young males will "
                         "come out of the grass to see who stole her, and they'll think it was you. Don't run, and don't hurt "
                         "them, because they're only doing what they should. Let them look at you until they're done."),
                     "the_nest_mother": T(
                         "Who decides whether she stays?",
                         "The Nest-Mother, always, she's the oldest of them and she knows every egg she's ever laid. If she "
                         "knows Snap, she'll take her, and nothing on the plains will argue. She's lost a whole clutch this "
                         "year, to quilboar and to worse. She's angry, and she's grieving, and she'll be fierce."),
                     "the_thief": T(
                         "What's worse than quilboar?",
                         "Razorbeak, the old male that robs nests, that's driven out of every flock on the plain and lives "
                         "by stealing eggs. He's been taking what the quilboar leave behind. When you bring a hatchling to "
                         "that nest, he'll smell it. He'll come, and you'll have to stand between him and the clutch."),
                 },
                 accept=("Keep the boat rail between her and the water, raptors can't swim and she doesn't know that yet. "
                         "Nira will know what to do, she always does."),
                 done=("Let me see her, little one, oh, look at those feet, she's going to be enormous. She's a Sunscale, all "
                       "right, from the clutch that was taken in the spring. We'll take her out to the grounds at dawn.")),
            dict(id="wc_re_home", title="Snap Goes Home", giver="taurajo_beast_trainer",
                 turn_in="taurajo_beast_trainer", zone="Camp Taurajo", level=36,
                 desc=("Beastcaller Nira says Snap is a Sunscale from the clutch stolen in the spring, and the Nest-Mother of "
                       "the raptor grounds has lost a whole clutch this year. The young males will think you stole her. Then "
                       "Razorbeak the Nestbreaker, the old male that robs nests, will smell the hatchling and come for the "
                       "clutch. Take Snap out to the raptor grounds at dawn, stand your ground, and keep Razorbeak off the "
                       "nest. Then come back to Nira and tell her what the Nest-Mother did."),
                 objectives=[{"type": "fight", "target": "wc_re_nest", "count": 1,
                              "label": "Take Snap to the raptor grounds and hold the nest"},
                             {"type": "dialogue", "topics": ["the_nest_mother", "goodbye", "dawn"],
                              "label": "Tell Beastcaller Nira what happened"}],
                 topics={
                     "the_nest_mother": T(
                         "The Nest-Mother took her.",
                         "She did, she knew her, I saw it from the rise, she put her nose to Snap's and that was all it took. "
                         "In all my years keeping beasts, I've never seen a Nest-Mother take one back once it had smelled of "
                         "people. You stood between her clutch and Razorbeak. I think she knew that too."),
                     "goodbye": T(
                         "She screamed at me when she went.",
                         "That was goodbye, the way a raptor says it, and it was a good loud one. She'll grow up with her flock "
                         "now and run the plains and frighten quilboar for forty years. She won't forget you. Raptors never "
                         "forget the first face they see."),
                     "dawn": T(
                         "Will I see her again?",
                         "Go out to the edge of the grounds at dawn, any dawn, and stand still by the long grass. A young "
                         "Sunscale with very large feet will come to the edge and look at you, and then go back. That's her, "
                         "checking on you. She'll do it all her life."),
                 },
                 accept=("Walk slowly, keep your hands open, and let her ride on your shoulder where they can see her. "
                         "Whatever happens, don't hurt the Nest-Mother."),
                 done=("Fintan sent these over from Ratchet, with a note that says sorry, and Kozza sent a raptor tooth on a "
                       "string. I've added something from my own pack. Snap would want you to have them, if Snap wanted "
                       "anything that wasn't food."),
                 rewards=[
                     dict(slot="head", kind="armor", type="mail", ident="hunter", name="Nest-Mother's Crest",
                          icon="gear_inv_helmet_14",
                          flavour="A mail helm crested with gold and rust-red Sunscale quills, shed by the Nest-Mother of "
                                  "the Barrens. Young raptors come to the edge of the grass to look at whoever wears it."),
                     dict(slot="hands", kind="armor", type="leather", ident="feral", name="Snap-Bitten Gloves",
                          icon="gear_inv_gauntlets_03",
                          flavour="Good leather gloves with a neat ring of tiny tooth marks round every finger. They're "
                                  "very nearly chewed through, and they'll last forever."),
                     dict(slot="ring", kind="armor", type=None, ident="caster", name="Eggshell Band",
                          icon="gear_inv_jewelry_ring_31",
                          flavour="A ring of gold and rust-red eggshell set in silver by a Taurajo jeweller, from the egg "
                                  "that hatched on the Gurubashi flats."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE TOOTH (40-44), comedy: the Badlands dig and the Catalogue Ground, Freewind Post, Lowstair in the Lenswold.
    # Dig-Foreman Hurley Copperseam of the Explorers' League has found a titan relic, a carved fang the length of his arm,
    # covered in runes. Dr. Adaeze Okafor, an Earthborn palaeontologist with a nearly whole allosaur in the new rock to
    # the south, says it's a tooth, and it's her tooth, and he's had it on his mantel for a month. They bet a barrel of
    # Shagra's ale on it. Troggs, a geologist, the Catalogue Ground's constructs, a tauren runecarver and a forty-page
    # report from the Lenswold later, it turns out they're both right, and arguing about author order.
    # =================================================================================================================
    CHAINS["the_tooth"] = dict(
        title=("{name}, Third Author", "Earned settling the most important argument in Badlands palaeontology."),
        people=[],
        creatures={},
        items={
            "wc_dg_tooth": (
                "The Relic, or the Tooth",
                "A curved, serrated fang the length of a dwarf's forearm, brown and stone-heavy, wrapped in an Explorers' "
                "League flag. Neat rows of angular runes are cut into its root, and a label in a palaeontologist's hand "
                "is tied to its tip, and the label says MINE."),
        },
        fights={
            "wc_dg_catalogue": dict(
                zone="Badlands South", sub="The Catalogue Ground", level=43, scales=False,
                waves=[["Cataloguing Construct", "Petrified Husk"],
                       ["Keeper's Stoneward", "Cataloguing Construct"],
                       ["Catalogue Keeper", "Cataloguing Construct"]],
                intro=("Priya wanted to know if the runes on the tooth matched the marks on the Catalogue Ground's stones, so "
                       "you've brought it to the edge of the ground to compare. The constructs notice. A cataloguing "
                       "construct turns its great stone head toward the tooth, and its runes light up the same colour as the "
                       "tooth's, and it says something in a voice like a quarry. It seems to think the tooth is overdue."),
                between=["The first construct falls apart into neat, labelled pieces. Another one is already walking over "
                         "with a stone tablet, and it looks like a form.",
                         "The Catalogue Keeper itself rises from its plinth, holding out one enormous hand for the tooth. It "
                         "has the patience of something that's been waiting since before the dwarves."],
                won=("The constructs are still, and the tooth's runes have gone dark again. Priya has written down every mark "
                     "on every stone, very fast, and she's laughing. She says the runes on the tooth aren't a curse or a "
                     "prayer. She thinks they're a shelf number."),
                where="the Catalogue Ground of the Badlands"),
        },
        quests=[
            dict(id="wc_dg_relic", title="The Relic", giver="bn_dig_foreman", turn_in="bn_dig_foreman",
                 zone="Badlands North", level=40,
                 desc=("Dig-Foreman Hurley Copperseam has been with the Explorers' League at the Uldaman dig for twenty years, "
                       "and a month ago he found the relic of his career. It's a carved fang the length of his arm, covered in "
                       "titan runes, and it's on his mantel in the foreman's hut. Dr. Adaeze Okafor, the Earthborn bone "
                       "doctor in the new rock to the south, says it's a tooth. She says it's her tooth, specifically, and "
                       "she wants it back. Ask Hurley about the relic."),
                 objectives=[{"type": "dialogue", "topics": ["the_relic", "the_doctor", "the_bet"],
                              "label": "Ask Dig-Foreman Hurley about his relic"}],
                 topics={
                     "the_relic": T(
                         "What is the relic?",
                         "A ceremonial fang of the titans, carved in their own image of some great beast, the runes cut by "
                         "their own hands, found by mine in the dig's lowest gallery. I've spent twenty years looking for one "
                         "thing that proves the titans had a sense of beauty. This is it. It's the finest piece of carving "
                         "I've ever seen."),
                     "the_doctor": T(
                         "What does Dr. Okafor say?",
                         "That it isn't carved, it's grown, it's a tooth, out of a beast she calls an allosaur that lived "
                         "before her world had grass. She says it's the missing tooth out of the skull she's digging, and the "
                         "troggs must have carried it into my gallery. She came up here and tied a label on it. The label "
                         "says MINE, in capital letters."),
                     "the_bet": T(
                         "How will you settle it?",
                         "We've bet a barrel of Shagra's best ale on it, and we've agreed on a judge, which is you, because "
                         "you've no opinion and you can carry things. Take it down to her and let her make her case. Then "
                         "let her see what a dwarf can prove. I've never lost a bet about rock, and I've made a lot of them."),
                 },
                 accept=("Come into the hut, mind the relic, it's on the mantel. Don't touch the label, she'll know, she "
                         "always knows."),
                 done=("Wrap it in the League's flag, it's earned it. Take it to her, and listen to her, and then come back "
                       "and tell me she's wrong.")),
            dict(id="wc_dg_okafor", title="Mine", giver="bn_dig_foreman", turn_in="bs_bone_reader",
                 zone="Badlands North", level=40, grant=["wc_dg_tooth"],
                 desc=("Dig-Foreman Hurley Copperseam says the carved fang from the Uldaman dig is a titan relic, the finest "
                       "carving he's ever seen. Dr. Adaeze Okafor says it's the missing tooth of the allosaur she's digging "
                       "out of the new rock in the southern Badlands, and she's tied a label to it that says MINE. They've bet "
                       "a barrel of Shagra's ale on it, and you're the judge. Take the fang to Dr. Okafor. Let her make her "
                       "case."),
                 objectives=[{"type": "deliver", "target": "wc_dg_tooth", "count": 1,
                              "label": "Take the fang to Dr. Adaeze Okafor"},
                             {"type": "dialogue", "topics": ["the_tooth", "the_allosaur", "the_runes"],
                              "label": "Let Dr. Okafor make her case"}],
                 topics={
                     "the_tooth": T(
                         "Is it a tooth?",
                         "Look at the serrations along the edge, like a steak knife, and the wear at the tip, and the root, "
                         "which is a root, because teeth have roots and carvings don't. It's a maxillary tooth from an "
                         "allosaur, a big one, eleven metres. I've held a hundred of them in Colorado. I could pick this one "
                         "out of a bucket blindfolded."),
                     "the_allosaur": T(
                         "Tell me about the allosaur.",
                         "She's lying in the new rock out there, nearly whole, the finest specimen I've ever seen, and she came "
                         "through with the rock when the world changed. She's missing one tooth, upper jaw, left side, third "
                         "from the front. I measured the socket. This tooth fits it like a key."),
                     "the_runes": T(
                         "What about the runes?",
                         "Ah, well, the runes, yes, that's where Hurley's got me, and I'll admit it to you and not to him. "
                         "Somebody cut those runes into the root, very neatly, a long time ago, which makes no sense for a "
                         "tooth from my world. Unless the rock came through, and something here found the tooth, and wrote on "
                         "it. That's a better question than whose it is."),
                 },
                 accept=("Carry it carefully, it's the most important carving in Azeroth, and I'll be here when you come "
                         "back with my ale."),
                 done=("The rest of the jaw's gone from my dig, you know, three more teeth and a piece of the maxilla, "
                       "stolen in the night. Troggs, Priya says, and she's been tracking them. She'll tell you where they "
                       "went.")),
            dict(id="wc_dg_troggs", title="The Rest of the Jaw", giver="bs_bone_reader", turn_in="bn_geologist",
                 zone="Badlands South", level=41,
                 desc=("Dr. Adaeze Okafor's allosaur is missing a tooth, and Hurley's relic fits the socket like a key. Then "
                       "there are the runes, cut neatly into the root a long time ago, which no tooth from her world should "
                       "have. The rest of the jaw has been stolen from her dig by troggs, and the troggs live at the Uldaman "
                       "dig, which means Hurley's gallery. Priya Natarajan, the geologist mapping where the two rocks meet, has "
                       "been tracking them. Get the jaw back from the troggs, then ask Priya what she's found."),
                 objectives=[{"type": "kill", "target": "Dig Trogg", "alt_targets": ["Shadowforge Digger"], "count": 8,
                              "zone": "Badlands North", "label": "Take the allosaur's jaw back from the dig's troggs"},
                             {"type": "dialogue", "topics": ["the_contact", "the_jaw", "the_marks"],
                              "label": "Ask Priya Natarajan what she's found"}],
                 topics={
                     "the_contact": T(
                         "What have you been mapping?",
                         "The contact between the two formations, the old Badlands rock and the new rock from home, the "
                         "Morrison. There isn't a contact, there's no join, no fault, no weathering. The new rock just sits on "
                         "the old like a book on a table. My advisor won't believe me, and I can't stop staring at it."),
                     "the_jaw": T(
                         "Did the troggs have the jaw?",
                         "Three teeth and the maxilla, in a trogg nest in Hurley's lowest gallery, laid out in a row on a flat "
                         "stone. The troggs didn't steal it to eat, they stole it to put it back. That's where Hurley's relic "
                         "came from too, the same flat stone. The troggs have been carrying her allosaur into the dig a piece at "
                         "a time."),
                     "the_marks": T(
                         "Why would they do that?",
                         "Because the flat stone's got runes on it, the same runes as the tooth's root, and the same runes as the "
                         "stones on the Catalogue Ground to the south. I think the troggs are doing what something told them "
                         "to do a very long time ago. I think it's filing. I want to take the tooth to the Catalogue Ground and "
                         "compare the marks, and I'd like you to come, because the constructs move."),
                 },
                 accept=("Hurley's going to hate this part, so don't tell him till it's done. The troggs are in his lowest "
                         "gallery, and they bite."),
                 done=("Three teeth and the maxilla, and they all go back to Adaeze, every piece. The tooth comes with us to "
                       "the Catalogue Ground. If I'm right, the constructs will know it.")),
            dict(id="wc_dg_catalogue", title="Overdue", giver="bn_geologist", turn_in="pt_freewind_runes",
                 zone="Badlands North", level=43,
                 desc=("Priya Natarajan found the allosaur's stolen jaw laid out on a flat stone in the troggs' nest in "
                       "Hurley's lowest gallery, and the stone is cut with the same runes as the tooth's root and the "
                       "Catalogue Ground's stones. She thinks the troggs have been filing the bones where something told "
                       "them to, a long time ago. She wants to take the tooth to the Catalogue Ground and compare the marks, "
                       "and the constructs there move. Then the runes need reading. Runecarver Sakima Stonehollow at Freewind "
                       "Post reads runes older than writing."),
                 objectives=[{"type": "fight", "target": "wc_dg_catalogue", "count": 1,
                              "label": "Compare the tooth's runes at the Catalogue Ground"},
                             {"type": "dialogue", "topics": ["the_runes", "the_shelf", "the_titans"],
                              "label": "Ask Runecarver Sakima to read the runes"}],
                 topics={
                     "the_runes": T(
                         "Can you read these runes?",
                         "Some of them, the way you can read a word in a language you half know. They're the old earth-runes, "
                         "older than my people's, the ones carved on the oldest stones in the world. Our elders say they were "
                         "the first marks anything ever made. I've never seen them on a tooth."),
                     "the_shelf": T(
                         "What do they say?",
                         "Tooth, large, one, and then a number, a long one, and then a word that means kept, or placed. I've "
                         "seen that word on the boundary stones at Thunder Bluff, the ones nobody carved. Your geologist is "
                         "right, it isn't a prayer and it isn't a curse. It's a label, it's somebody's catalogue, and the tooth "
                         "is item four thousand and something."),
                     "the_titans": T(
                         "So it's a titan relic after all?",
                         "It's a tooth, and it's a titan relic, and it's both, the way a book in a library is both a book and "
                         "a library's. The bone grew in the doctor's world, and something old in this one found it and wrote "
                         "its number on it. Your dwarf and your doctor are both right, and they're going to hate that. I'd "
                         "send it to the sky folk's scholars, who argue for a living, and let them write it down."),
                 },
                 accept=("Bring the tooth, and your notebook, and keep your head down. If the constructs want it back, they're "
                         "going to have to fill in a form."),
                 done=("Both right, the dwarf and the doctor, that's the funniest thing I've heard since the plains split. "
                       "Take it up to the Lenswold, where the scholars will write forty pages on it. They'll enjoy that very "
                       "much.")),
            dict(id="wc_dg_review", title="Forty Pages", giver="pt_freewind_runes", turn_in="ls_envoy",
                 zone="Freewind Post", level=44, grant=["wc_dg_tooth"],
                 desc=("Runecarver Sakima Stonehollow has read the runes on Hurley's relic, and they aren't a curse or a "
                       "prayer. They're a label, a number in some ancient catalogue, cut into the root of a tooth that grew "
                       "in Dr. Okafor's world. The dwarf and the doctor are both right, and they're going to hate it. "
                       "Apothecary Halloran Pike at Lowstair trades notes with the scholars of the Lenswold, who argue for a "
                       "living. Take the tooth up to him and ask for a proper review."),
                 objectives=[{"type": "deliver", "target": "wc_dg_tooth", "count": 1,
                              "label": "Take the tooth to Apothecary Halloran Pike at Lowstair"},
                             {"type": "dialogue", "topics": ["the_review", "the_verdict", "the_authors"],
                              "label": "Ask Halloran Pike what the scholars concluded"}],
                 topics={
                     "the_review": T(
                         "What did the scholars do?",
                         "They argued for nine days, in four courts, in two languages and one dead one, and the refectory ran "
                         "out of tea. A third-year student fainted. The senior fellow measured the tooth with callipers so "
                         "old they're a relic themselves. Then they wrote it all down, forty pages, double-sided."),
                     "the_verdict": T(
                         "What's the verdict?",
                         "Page forty, last paragraph, I'll read it to you, it's the only part anybody will read. It says the "
                         "object is a tooth, of a beast from the Earthborn's world, bearing a label in an ancient hand of this "
                         "one. It says that both parties are correct, and that both should be ashamed of their tone. I've "
                         "never enjoyed a document more."),
                     "the_authors": T(
                         "What about the bet?",
                         "The scholars recommend the parties publish together, and they've already drafted the title page. "
                         "There's a dispute over whose name goes first, and the senior fellow has ruled on it. He says the "
                         "name that goes first belongs to whoever carried the tooth. That's you, I'm afraid."),
                 },
                 accept=("The Lenswold will be thrilled, they don't get many teeth. Hold it by the flag, the runes are "
                         "delicate."),
                 done=("Take the report down to the foreman, and the tooth with it, and be there when he reads page forty. "
                       "I'd give a great deal to see his face, and I haven't had a face of my own in years.")),
            dict(id="wc_dg_ale", title="Shagra's Best Ale", giver="ls_envoy", turn_in="bn_dig_foreman",
                 zone="Lowstair", level=44,
                 desc=("The Lenswold's scholars argued for nine days and wrote forty pages, and page forty says Hurley's relic "
                       "is a tooth from Dr. Okafor's world with a label from an ancient hand of this one. Both parties are "
                       "correct, and both should be ashamed of their tone. The scholars recommend they publish together, "
                       "with your name first. There's still a barrel of Shagra's ale riding on it. Take the report to Hurley "
                       "at the dig, where Dr. Okafor is waiting."),
                 objectives=[{"type": "dialogue", "topics": ["page_forty", "the_barrel", "the_paper"],
                              "label": "Read page forty to Hurley and Dr. Okafor"}],
                 topics={
                     "page_forty": T(
                         "Both of you are right.",
                         "Both of us, a tooth and a relic, that's, well, that's, I don't know what that is. She's laughing, "
                         "look at her, she's laughing so hard she's sat down in the spoil heap. A label, the titans put a label "
                         "on her lizard. Twenty years I've waited to find out what they were like, and it turns out they were "
                         "librarians."),
                     "the_barrel": T(
                         "Who gets the ale?",
                         "Nobody won, so we're drinking it together, the doctor and me, tonight, in the hut, under the place on "
                         "the mantel where the tooth was. She says the tooth goes back in her skull, and I've said yes, and the "
                         "label stays on it, and she's said yes. That's how science works, apparently. It's a lot like "
                         "drinking."),
                     "the_paper": T(
                         "Will you publish together?",
                         "Copperseam and Okafor, or Okafor and Copperseam, we argued about that all afternoon, and then we "
                         "read the bit where your name goes first. So it's you, then her, then me, and she's agreed I can be "
                         "last as long as I'm not least. A dwarf, a palaeontologist and whoever you are. It'll be the "
                         "finest paper in the history of two worlds."),
                 },
                 accept=("Take the report to the dig, and stand well back when he reads it. Don't let him tear page forty, "
                         "it's the only copy that's been signed."),
                 done=("These came out of the gallery with the bones, things the troggs had filed with them, and Adaeze says "
                       "you're to have your pick. A first author deserves something. Come back for the ale, it's a big "
                       "barrel."),
                 rewards=[
                     dict(slot="mace_2h", kind="weapon", type="mace_2h", ident="strength",
                          name="Copperseam's Excavation Maul", icon="gear_inv_hammer_03",
                          flavour="Twenty years of Explorers' League digging in one heavy maul. It's never broken a "
                                  "specimen, and it's broken a great many troggs."),
                     dict(slot="chest", kind="armor", type="leather", ident="agility",
                          name="Field Jacket of the Morrison", icon="gear_inv_chest_leather_09",
                          flavour="A palaeontologist's canvas-and-leather field jacket with nineteen pockets, every one "
                                  "holding a brush, a label or a bone."),
                     dict(slot="ring", kind="armor", type=None, ident="healer", name="Shelf Number Ring",
                          icon="gear_inv_jewelry_ring_33",
                          flavour="A stone ring from the troggs' filing stone, cut with a long number in the oldest runes in "
                                  "the world. Somebody, somewhere, knows exactly where it belongs."),
                 ]),
        ],
    )

    # =================================================================================================================
    # THE LAST CROSSING (19-23), horror: the Decrepit Ferry in Silverpine, Brill, Fenris Isle's drowned docks, Ratchet.
    # The Fenris ferry sank with everyone aboard the night the worgen came over the water, before the war. It still
    # crosses at midnight. Tickets for it have started turning up in people's coats in Brill, punched for tonight, and
    # three of the people who found one walked down to the landing and never came back. The ticket you find has your own
    # name on it. The ferryman's crew list has one name never found among the drowned: a deckhand who was drunk and
    # missed the last crossing, and who has missed every boat he's tried to catch since. The ferryman wants his fare.
    # =================================================================================================================
    CHAINS["the_last_crossing"] = dict(
        title=("{name}, Who Paid the Ferryman", "Earned paying the last fare on the Fenris ferry."),
        people=[],
        creatures={},
        items={
            "wc_fy_ticket": (
                "A Punched Ferry Ticket",
                "A ferry ticket of the old Fenris crossing, single fare, foot passenger, damp and soft as cloth. It's "
                "punched for tonight's midnight crossing. The name written on it in a neat clerk's hand is yours."),
            "wc_fy_bills": (
                "Bill's Unpunched Ticket",
                "A Fenris ferry ticket, crew pass, made out to William Harrow, deckhand, for the last crossing. It has "
                "never been punched. Twenty years in a sailor's coat have worn it nearly through."),
        },
        fights={
            "wc_fy_landing": dict(
                zone="Silverpine South", sub="The Decrepit Ferry", level=22, scales=False,
                waves=[["Drowned Deckhand", "Drowned Deckhand"],
                       ["Carrion Bird", "Drowned Deckhand", "Carrion Bird"],
                       ["Drowned Ferryman", "Drowned Deckhand"]],
                intro=("At midnight a bell rings out on the lake where no bell is, and a ferry comes out of the mist, low in "
                       "the water, with its lamps lit green. The drowned crew stand at the rail with their ropes ready, and "
                       "on the deck behind them the passengers are waiting in rows, facing the shore. As the ferry bumps the "
                       "landing, the crew step down onto the boards. They're looking at the ticket in your hand."),
                between=["The first of the crew fall back into the water without a splash. On the deck, the passengers "
                         "haven't moved.",
                         "The ferryman steps down onto the landing, tall and dripping, with his hand out, palm up, for the "
                         "fare. It's the same hand he's held out for twenty years."],
                won=("You put Bill's ticket into the ferryman's hand, and he punches it, very carefully, with a little brass "
                     "punch from his coat. Then he nods, and steps back aboard. The ferry pulls away into the mist with its "
                     "green lamps going out one by one, and settles, and goes down, the way it should have twenty years "
                     "ago. On the landing there are three pairs of shoes, side by side, and they're dry."),
                where="the Decrepit Ferry landing"),
        },
        quests=[
            dict(id="wc_fy_ticket", title="Your Name on It", giver="item:wc_fy_ticket", turn_in="brill_gravedigger",
                 zone="Silverpine South", level=19,
                 starter=dict(item="wc_fy_ticket", drops={"Drowned Deckhand": 0.05, "Drowned Ferryman": 0.15}),
                 desc=("It was in the drowned thing's coat, and it's dry, which nothing else on it is. It's a ferry ticket for "
                       "the old Fenris crossing, single fare, foot passenger, punched for tonight's midnight boat. The name "
                       "written on it, in a neat clerk's hand, is yours. The Fenris ferry sank before the war, and everyone "
                       "aboard drowned. Gravedigger Hollis in Brill has buried most of the people who drowned in these lakes, "
                       "and some of them twice."),
                 objectives=[{"type": "deliver", "target": "wc_fy_ticket", "count": 1,
                              "label": "Take the ticket to Gravedigger Hollis in Brill"}],
                 accept=("The ticket is cold and the ink is fresh. Whatever you do tonight, don't go down to the landing at "
                         "midnight."),
                 done=("Your name, in the clerk's hand, punched for tonight. You're the fourth this month, and the other "
                       "three walked down to the landing. Sit down, quick, before the bell goes.")),
            dict(id="wc_fy_crew", title="The Crew List", giver="brill_gravedigger", turn_in="brill_gravedigger",
                 zone="Brill", level=20,
                 desc=("Gravedigger Hollis says you're the fourth person in Brill this month to find a ticket for the Fenris "
                       "ferry in your coat, punched for midnight with your name on it. The other three walked down to the "
                       "Decrepit Ferry landing that night, and they never came back. The ferry sank twenty years ago, the "
                       "night the worgen came over the water, and Hollis buried what the lake gave back. He still has the "
                       "ferry office's crew list. Ask him about the crossing."),
                 objectives=[{"type": "dialogue", "topics": ["the_three", "the_sinking", "the_crew_list"],
                              "label": "Ask Gravedigger Hollis about the Fenris ferry"}],
                 topics={
                     "the_three": T(
                         "Who were the other three?",
                         "A cooper's lad, a woman from the Brill Square bakery, and old Rennick's nephew, all in one month. "
                         "Each found a ticket in a coat that had hung by the door all night, and each laughed about it at the "
                         "inn. Each one got up at a quarter to midnight and walked out to the ferry road without a word. Their "
                         "families followed them, and couldn't catch up, however they ran."),
                     "the_sinking": T(
                         "How did the ferry sink?",
                         "The night the worgen came across from Gilneas, the ferry was halfway over to Fenris with a full deck, "
                         "and the worgen came swimming. The ferryman tried to turn her, and she went over. I've buried "
                         "forty-one of them, and the lake keeps the rest. He never did finish the crossing."),
                     "the_crew_list": T(
                         "What's on the crew list?",
                         "Seven crew, and I've found six of them, in the reeds, over the years. The seventh was a deckhand, "
                         "William Harrow, a boy, nineteen, who was drunk that night at the inn and missed the boat. He took "
                         "ship out of Southshore the next week and never came back. The sailors say there's a William, Bill, "
                         "on the docks at Ratchet, who's missed every boat he's ever tried to catch."),
                 },
                 accept=("Sit here, by the fire, where I can see you, and if you start to get up at a quarter to midnight, I'm "
                         "going to sit on you. I'll tell you about the ferry, and you'll tell me what to do."),
                 done=("The ferryman never finished his crossing, and his crew's one short, and he wants his fare. I think he's "
                       "been sending tickets out looking for it. Meryl Ashdown lost her neighbour's boy to the landing. She "
                       "wants to do something, so let her send you.")),
            dict(id="wc_fy_docks", title="One Short", giver="brill_human_sympathizer", turn_in="ratchet_drunk_sailor",
                 zone="Brill", level=21,
                 desc=("The Fenris ferry's crew was seven, and six of them drowned with it. The seventh, a nineteen-year-old "
                       "deckhand called William Harrow, missed the last crossing because he was drunk, and the sailors say "
                       "he's Barnacle Bill of Ratchet, who's missed every boat since. Meryl Ashdown lost her neighbour's boy "
                       "to the landing. She thinks the three who walked down there are on Fenris now, with the rest of the "
                       "drowned, on the old docks. Go and look among the drowned at Fenris, then cross the sea to Ratchet and "
                       "ask Bill."),
                 objectives=[{"type": "kill", "target": "Drowned Sailor", "alt_targets": ["Waterlogged Wretch"],
                              "count": 6, "zone": "Fenris Isle",
                              "label": "Search the drowned on Fenris Isle's old docks"},
                             {"type": "dialogue", "topics": ["the_ferry", "the_night", "the_ticket"],
                              "label": "Ask Barnacle Bill about the Fenris ferry"}],
                 topics={
                     "the_ferry": T(
                         "Were you a deckhand on the Fenris ferry?",
                         "Twenty years ago, and I was nineteen, and I was the worst deckhand on the lake, and I loved it. I "
                         "coiled the ropes and swept the deck and rang the bell coming in. I haven't heard anybody say the "
                         "word Fenris in twenty years. I've been trying very hard not to."),
                     "the_night": T(
                         "What happened the night it sank?",
                         "I was at the inn in Brill, drinking on my wages, and I meant to go, I had my coat on. I heard the "
                         "bell for the midnight boat, and I couldn't make my feet go out of the door. In the morning they "
                         "were all gone, and I went to sea, and I've never once made a boat on time since. My feet won't let "
                         "me."),
                     "the_ticket": T(
                         "Do you still have your ticket?",
                         "My crew pass for that crossing, never punched, in the lining of my coat, for twenty years. I've "
                         "tried to throw it in the sea a hundred times. It's always back in the lining in the morning, dry. "
                         "I've always known it was waiting for me."),
                 },
                 accept=("Go and find them, if they're there, and if they're not, so much the better. Then find Bill, and be "
                         "kind, because he's been running from this a long time."),
                 done=("Take it, take my ticket, please, I can't hand it over myself, I've tried, my hand won't open. You "
                       "give it to him, the ferryman, Old Corrigan. Tell him Bill's sorry he was late.")),
            dict(id="wc_fy_fare", title="The Fare", giver="ratchet_drunk_sailor", turn_in="brill_gravedigger",
                 zone="Ratchet", level=22, grant=["wc_fy_bills"],
                 desc=("Barnacle Bill was William Harrow, deckhand on the Fenris ferry, and he missed the last crossing twenty "
                       "years ago because his feet wouldn't carry him out of the inn. His crew pass has never been punched, "
                       "and it comes back to the lining of his coat whenever he throws it away. The ferryman has been sending "
                       "tickets out looking for his last fare. Bill's hand won't open to give it over, so he's given you his "
                       "coat. Go down to the Decrepit Ferry landing at midnight, and pay the ferryman."),
                 objectives=[{"type": "fight", "target": "wc_fy_landing", "count": 1,
                              "label": "Pay the ferryman at the Decrepit Ferry landing at midnight"},
                             {"type": "dialogue", "topics": ["the_shoes", "the_lake", "the_tickets"],
                              "label": "Tell Gravedigger Hollis the ferry's gone down"}],
                 topics={
                     "the_shoes": T(
                         "There were three pairs of shoes on the landing.",
                         "The cooper's lad, the baker, and Rennick's nephew, their shoes, dry, on the boards, side by side. "
                         "That's how the drowned leave things, when they're done with them. I'll take the shoes to the "
                         "families, and I'll dig three more graves, and they'll stay in them. I know they will."),
                     "the_lake": T(
                         "Is it over?",
                         "The bell didn't ring last night, for the first time in twenty years, and the whole of Brill slept "
                         "through. The lake's flat and grey and ordinary. Old Corrigan finished his crossing. He went down "
                         "the way he should have, with his crew complete."),
                     "the_tickets": T(
                         "What about the tickets?",
                         "Gone, all of them, out of every coat in Brill, and yours too, look in your pocket. There's nothing "
                         "there but lint. Bill's ticket was the only one that mattered. The others were just the ferryman "
                         "asking for it."),
                 },
                 accept=("Midnight, the Decrepit Ferry landing, and wear my coat so he knows it's my fare. Don't get on the "
                         "boat, whatever they say to you, don't put a foot on the deck."),
                 done=("Bill will want to know, though he won't ask, so somebody had better tell him. Here, sit, have a cup, "
                       "you were out there at midnight. Nobody goes down to that landing and comes back on their own feet.")),
            dict(id="wc_fy_late", title="Bill Catches a Boat", giver="brill_human_sympathizer",
                 turn_in="ratchet_drunk_sailor", zone="Brill", level=23,
                 desc=("The Fenris ferry has gone down properly, at last, with its crew complete and its last fare punched, "
                       "and the three who walked down to the landing have left their shoes on the boards. Every ticket in "
                       "Brill has vanished from every coat. Meryl Ashdown wants Bill to know, and so does Gravedigger Hollis, "
                       "because Bill has been running from that ferry for twenty years. He's on the docks at Ratchet. Cross "
                       "the sea and tell him."),
                 objectives=[{"type": "dialogue", "topics": ["the_news", "his_feet", "the_boat"],
                              "label": "Tell Barnacle Bill his fare's been paid"}],
                 topics={
                     "the_news": T(
                         "Your fare's paid, and the ferry's gone down.",
                         "Corrigan punched it, did he, with the little brass punch, he always did it so careful. Then he's "
                         "home, and the lads are home, and I'm the only one left. I woke up this morning and my coat was "
                         "light, and I knew. I sat on the dock and cried like I was nineteen."),
                     "his_feet": T(
                         "What will you do now?",
                         "This morning, the first time in twenty years, I walked up the gangplank of the Booty Bay boat. I "
                         "wasn't going anywhere, I just wanted to see if I could, and my feet went up it like it was nothing. "
                         "Then I walked down again, because I'm not daft. I've got a dog to visit at Saltspur."),
                     "the_boat": T(
                         "Will you catch the Saltspur boat?",
                         "The first of the month, on the dock the night before, sober, with a cold meatball in my pocket, I've "
                         "said it before and now I mean it. My feet are mine again. They've been the ferry's for twenty "
                         "years, and now they're mine. Bosun won't believe it either."),
                 },
                 accept=("Tell him, and then tell him again, he won't believe it the first time. Tell him Hollis has three "
                         "pairs of dry shoes, and that's the end of it."),
                 done=("Here, they came off the lake this morning, at the landing, things the ferry carried and never "
                       "delivered. Hollis sent them over. I think Corrigan would want the crew's last deckhand to hand them "
                       "out."),
                 rewards=[
                     dict(slot="back", kind="armor", type=None, ident="tank", name="Bill's Coat",
                          icon="gear_inv_misc_cape_19",
                          flavour="A sailor's heavy wool coat with a torn lining where a ticket was kept for twenty years. It "
                                  "feels lighter than it should."),
                     dict(slot="wand", kind="weapon", type="wand", ident="shadow", name="The Ferryman's Punch",
                          icon="gear_inv_wand_12",
                          flavour="A little brass ticket punch on a chain, from the coat of the Fenris ferryman. Whatever it "
                                  "marks is paid for, and settled."),
                     dict(slot="feet", kind="armor", type="leather", ident="rogue_crit", name="Dry Shoes",
                          icon="gear_inv_boots_02",
                          flavour="Plain leather shoes, left side by side on the Decrepit Ferry landing. They're always dry, "
                                  "and they always know the way home."),
                 ]),
        ],
    )

    # =================================================================================================================
    # RELIEF OF THE WATCH (36-40), sad and uplifting: Hammerfall, the Far Cairn and the Drowned Barrow in eastern Arathi,
    # Kael's Bastion in the Underdark, Camp Taurajo. The barrow-dead of the Arathi coast rise every night and walk the
    # cliffs, and they kill anyone they meet. Morag MacInnes, a piper from Skye, found that when she plays they stop and
    # listen. They're Arathor's coast watch, sworn in the troll wars to hold until relieved, and nobody ever came. The
    # elves' Codex keeps the words of the oath and the relief. The watch-horn needs mending by a carver of promises. Then
    # Morag plays, you sound the horn and say the words, and the watch stands down.
    # =================================================================================================================
    CHAINS["relief_of_the_watch"] = dict(
        title=("{name}, Who Relieved the Watch", "Earned relieving Arathor's coast watch after three thousand years."),
        people=[
            ("wc_morag_macinnes", "Morag MacInnes", "Arathi East", "The Far Cairn", None, "human", "female", 5,
             "Portree, on Skye, and I piped at every wedding and funeral on the island for thirty years. The dead out here "
             "like the pipes better than the living ever did, and I've stopped asking why."),
        ],
        creatures={},
        items={
            "wc_rw_words": (
                "Morag's Notebook",
                "A piper's notebook, half tunes and half words, in pencil. The last six pages are the same few lines, "
                "written over and over as Morag heard them, in a language she doesn't speak, from the mouths of the "
                "barrow-dead."),
            "wc_rw_horn": (
                "The Watch-Horn of Arathor",
                "A long horn of yellowed bone bound in green bronze, cracked along its length, from the Drowned Barrow. "
                "Old letters run round its mouth, and when the wind blows across it, it makes a very low sound, like a "
                "sigh."),
        },
        fights={
            "wc_rw_barrow": dict(
                zone="Arathi East", sub="The Drowned Barrow", level=38, scales=False,
                waves=[["Barrow Shade", "Barrow Shade"],
                       ["Arathor Revenant", "Tidecrawler", "Barrow Shade"],
                       ["Arathor Revenant", "Arathor Revenant"]],
                intro=("The Drowned Barrow floods to the waist at high tide, and the horn hangs on a bronze hook over the "
                       "captain's bier, where it's hung for three thousand years. As you reach for it, the barrow wakes. The "
                       "dead of the watch come up out of the water in their green-bronze mail, and they don't speak, and "
                       "they won't let the horn leave the barrow without a fight."),
                between=["The first shades sink back into the flood. Outside, very faintly, you can hear Morag piping on the "
                         "cliff above, to keep the rest of them listening.",
                         "Two revenants in captain's mail come out from behind the bier, with their swords drawn. They stand "
                         "between you and the horn the way they've stood on the cliffs, as if nothing could move them."],
                won=("The barrow is quiet, and the water's going out. You lift the horn down off its hook, and it's cracked "
                     "along its whole length, and it sighs in your hands as the wind comes in through the barrow door. The "
                     "dead you fought are lying in the water, and they're already getting up again. They'll be on the "
                     "cliffs tonight, as they've been every night."),
                where="the Drowned Barrow"),
            "wc_rw_relief": dict(
                zone="Arathi East", sub="The Far Cairn", level=40, scales=False,
                waves=[["Barrow Shade", "Barrow Shade", "Arathor Revenant"],
                       ["Arathor Revenant", "Barrow Shade", "Arathor Revenant"],
                       ["Arathor Revenant", "Arathor Revenant", "Barrow Shade"]],
                intro=("At dusk the watch comes up out of the barrows along the whole coast and forms ranks at the Far Cairn, "
                       "hundreds of them, in green-bronze mail, facing the sea. Morag tunes her pipes, and plays the lament, "
                       "and the ranks go still. You lift the mended horn, and sound it, and say the words of the relief. Most "
                       "of the ranks bow their heads. Some of them, the oldest, don't believe it, and draw their swords."),
                between=["The first who wouldn't believe it fall, and the ranks behind them haven't moved. Morag is still "
                         "playing, with tears running into her collar.",
                         "You sound the horn again, and say the words again, louder. More of them lay their swords down on the "
                         "grass, but the last few come on, slowly, as if they're tired of fighting too."],
                won=("The last of them lower their swords. Then, rank by rank, from the cliff edge back, the watch of Arathor "
                     "kneels, and lays its weapons on the grass, and lies down, and is gone. Morag plays the last notes of "
                     "the lament over an empty headland. For the first time in three thousand years, nobody is watching the "
                     "coast, and it's all right."),
                where="the Far Cairn"),
        },
        quests=[
            dict(id="wc_rw_pipes", title="Pipes on the Moor", giver="wc_davie_rennie", turn_in="wc_davie_rennie",
                 zone="Hammerfall", level=36,
                 desc=("Davie Rennie, the Glasgow postman who carried the Codex's crystal, is still at Hammerfall waiting for "
                       "his ankle to mend. He sits on the east wall at night because he can't sleep. For a month he's heard "
                       "bagpipes out on the eastern moor, a lament, and he'd know a Highland piper anywhere. The barrow-dead "
                       "on that coast kill anyone they meet, and the piper is still alive. Ask Davie about the pipes."),
                 objectives=[{"type": "dialogue", "topics": ["the_pipes", "the_dead", "the_piper"],
                              "label": "Ask Davie Rennie about the pipes on the moor"}],
                 topics={
                     "the_pipes": T(
                         "What have you heard?",
                         "Pipes, out east, every night after dark, a lament, the Flowers of the Forest. My granny had that "
                         "played at her funeral in Govan, and I'd know it anywhere. That's a Highland piper, and a good one, "
                         "out on a moor full of dead things. I've been sitting on this wall crying into my tea like a big "
                         "wean."),
                     "the_dead": T(
                         "What about the barrow-dead?",
                         "The orcs call them the watch, the dead in old green bronze who come up out of the barrows along the "
                         "coast and walk the cliffs all night. They kill whatever they meet, the orcs say, and they don't "
                         "talk. The sergeant lost a patrol out there last spring. Nobody goes east after dark."),
                     "the_piper": T(
                         "Who's the piper?",
                         "That's the thing, I asked the wind-riders, and they've seen her from the air, a wee woman in a kilt "
                         "standing on the Far Cairn with the dead all round her. They're standing still, the riders say, all of "
                         "them, listening. I can't walk out there on this ankle. Would you go and say hello from Glasgow?"),
                 },
                 accept=("Pull up a bit of wall, it's dark soon, and you'll hear her yourself. Then you'll want to go, I "
                         "promise you."),
                 done=("Tell her there's a postman from Glasgow at Hammerfall who'd stand her a dram. Tell her Davie said the "
                       "Flowers of the Forest was his granny's. Mind the dead on the way.")),
            dict(id="wc_rw_cairn", title="The Far Cairn", giver="wc_davie_rennie", turn_in="wc_morag_macinnes",
                 zone="Hammerfall", level=37,
                 desc=("Somebody pipes a lament on the Far Cairn every night, on the eastern Arathi coast, and the wind-riders "
                       "say the barrow-dead stand round her and listen. Everywhere else on that coast they kill whatever they "
                       "meet. Davie Rennie can't walk out there on his ankle, and he'd like you to say hello from Glasgow. "
                       "The shades on the southern moor are between Hammerfall and the cairn. Get through them, and find "
                       "the piper."),
                 objectives=[{"type": "kill", "target": "Barrow Shade", "count": 6, "zone": "Arathi East",
                              "label": "Get through the barrow shades on the way to the Far Cairn"},
                             {"type": "dialogue", "topics": ["the_pipes", "the_watch", "the_words"],
                              "label": "Ask the piper on the Far Cairn about the dead"}],
                 topics={
                     "the_pipes": T(
                         "Why do they listen to you?",
                         "I don't know, and I've thought about it a great deal, standing up here with a hundred dead men round "
                         "me. The first night I came through I was on this cairn with my pipes, and they came up out of the "
                         "ground, and I was so frightened I played, and they stopped. I've played every night since, because when "
                         "I stop, they walk. I've worn out two sets of reeds."),
                     "the_watch": T(
                         "What are they?",
                         "Soldiers, an old army, from the look of the mail, and they stand in ranks facing the sea, every "
                         "night, like a watch. When I play the lament, some of them weep, if the dead can weep. I've seen the "
                         "same faces for three years. I've given them names, God forgive me."),
                     "the_words": T(
                         "Do they ever speak?",
                         "Every night, at the end, when the pipes stop, the captain says the same few words, to me or to the "
                         "sea. I've written them down as best I can, pages of them, in my notebook. I don't know the language. "
                         "I think he's asking me something, and I think it's always the same question."),
                 },
                 accept=("Tell her Davie says the Flowers of the Forest was his granny's. She'll want to know there's another "
                         "Scot this side of the world."),
                 done=("Davie from Glasgow, with a broken ankle, crying into his tea, of course he is. Here's my notebook, "
                       "and the words in it. Somebody on this side of the world must know what they mean.")),
            dict(id="wc_rw_codex", title="Held Until Relieved", giver="wc_morag_macinnes", turn_in="kb_codex_master",
                 zone="Arathi East", level=38, grant=["wc_rw_words"],
                 desc=("Morag MacInnes has piped on the Far Cairn every night for three years, and the barrow-dead of the "
                       "Arathi coast stand still and listen while she plays. At the end, every night, their captain says the "
                       "same few words, and she's written them down by ear in her notebook. The blood elves fought beside "
                       "Arathor in the troll wars, three thousand years ago, and their Codex keeps the oldest records in the "
                       "world. Codex-Master Ilarien Duskwaking at Kael's Bastion reads anything. Take her Morag's notebook."),
                 objectives=[{"type": "deliver", "target": "wc_rw_words", "count": 1,
                              "label": "Take Morag's notebook to Codex-Master Ilarien at Kael's Bastion"},
                             {"type": "dialogue", "topics": ["the_words", "the_oath", "the_relief"],
                              "label": "Ask the Codex-Master what the words mean"}],
                 topics={
                     "the_words": T(
                         "What is the captain saying?",
                         "Old Arathorian, spelled by a Highland piper, which I didn't think I'd ever see in my life. It says, "
                         "the watch is kept, is the watch relieved. It's a challenge, the oldest in the human kingdoms, the one "
                         "a sentry gives at the end of a watch. He's been asking it every night for three thousand years."),
                     "the_oath": T(
                         "Who are they?",
                         "Arathor's coast watch, sworn by the king in the troll wars to hold the eastern cliffs against the "
                         "Amani, until relieved. My people's records say they held, and the war ended, and the kingdom moved "
                         "its capital. Nobody came to relieve them, because nobody remembered they were there. They're still "
                         "holding."),
                     "the_relief": T(
                         "How do you relieve them?",
                         "The relief is in the same record, a few lines, and the sounding of the watch-horn, the one they were "
                         "given when they swore. It's in the Drowned Barrow, my records say, over the captain's bier. Whoever "
                         "sounds it and gives the answer stands for the king. I'll write the answer out for you, and for her."),
                 },
                 accept=("Take the notebook down to the elves, under the Bastion, and keep it dry. I'll keep playing. Come "
                         "back before I run out of tunes."),
                 done=("Three thousand years at their posts because nobody wrote down that they were there, and now a "
                       "piper's written them down. I'll put them in the Codex. That's the first entry I've made in three years "
                       "that I was glad of.")),
            dict(id="wc_rw_horn", title="The Watch-Horn", giver="wc_morag_macinnes", turn_in="taurajo_totem_carver",
                 zone="Arathi East", level=39, grant=["wc_rw_horn"],
                 desc=("The barrow-dead of Arathi are Arathor's coast watch, sworn in the troll wars to hold until relieved, "
                       "and nobody ever came. The Codex-Master has written out the answer to their captain's challenge. The "
                       "relief also needs their watch-horn, which hangs in the Drowned Barrow over the captain's bier, and "
                       "the watch won't let it go easily. Morag has heard that horns and promises are the same work to the "
                       "tauren. Carver Ahonen at Camp Taurajo carves promises into totems, and he'll know how to mend a horn "
                       "sworn on one."),
                 objectives=[{"type": "fight", "target": "wc_rw_barrow", "count": 1,
                              "label": "Take the watch-horn from the Drowned Barrow"},
                             {"type": "deliver", "target": "wc_rw_horn", "count": 1,
                              "label": "Take the cracked horn to Carver Ahonen at Camp Taurajo"},
                             {"type": "dialogue", "topics": ["the_crack", "the_promise", "the_carving"],
                              "label": "Ask Carver Ahonen to mend the horn"}],
                 topics={
                     "the_crack": T(
                         "Can you mend it?",
                         "A horn is a promise you can hear, my grandfather said, and this one's cracked because the promise was "
                         "never kept back to them. They kept theirs, and nobody kept the other half. I can bind it with "
                         "sinew and a carving. It'll sound, once more, true."),
                     "the_promise": T(
                         "What do you mean, the other half?",
                         "A watch is two promises, the one the watchers make to hold, and the one their people make to come "
                         "back for them. The first was kept for three thousand years. The second was forgotten in a season. "
                         "When you sound this, you're keeping it for them, very late."),
                     "the_carving": T(
                         "What will you carve on it?",
                         "A ring of hands, all the way round the bronze, each holding the next, the way we carve it on the "
                         "totems for promises kept. It isn't my people's watch, and it isn't my people's king. It's still a "
                         "promise, and every promise is mine to carve. It'll take me the night, and I'll be glad of it."),
                 },
                 accept=("I'll keep the watch listening while you're in the barrow. Get the horn, and don't break it any more "
                         "than it's broken, and take it across the sea."),
                 done=("There, bound with sinew and carved round with hands, and it'll sound once more, truly, and then "
                       "it'll rest with them. Take it back to your piper. Tell her the tauren kept the other half for her.")),
            dict(id="wc_rw_relief", title="The Watch Is Relieved", giver="taurajo_totem_carver",
                 turn_in="wc_morag_macinnes", zone="Camp Taurajo", level=40, grant=["wc_rw_horn"],
                 desc=("Arathor's coast watch has held the Arathi cliffs for three thousand years, sworn to hold until "
                       "relieved, and every night their captain asks Morag MacInnes whether the watch is relieved. Carver "
                       "Ahonen has bound the cracked watch-horn with sinew and carved it round with hands, and it'll sound "
                       "true once more. The Codex-Master has written out the answer. At dusk the whole watch forms ranks at "
                       "the Far Cairn. Take the horn to Morag, and when she plays, sound it and give the answer."),
                 objectives=[{"type": "deliver", "target": "wc_rw_horn", "count": 1,
                              "label": "Bring the mended horn to Morag on the Far Cairn"},
                             {"type": "fight", "target": "wc_rw_relief", "count": 1,
                              "label": "Sound the horn and relieve the watch at dusk"},
                             {"type": "dialogue", "topics": ["the_headland", "the_lament", "the_dram"],
                              "label": "Stand with Morag on the empty headland"}],
                 topics={
                     "the_headland": T(
                         "Where have they gone?",
                         "Gone, all of them, rank by rank, from the cliff edge back, and the captain last, and he bowed to me "
                         "before he lay down. I'd named him Hamish, God help me, for my father. The headland's never been so "
                         "empty, and I've never been so glad of it. Listen, you can hear the sea for the first time."),
                     "the_lament": T(
                         "Will you keep playing here?",
                         "Every year, on this night, the Flowers of the Forest, on this cairn, for the watch that was relieved. "
                         "That's what we do at home for the ones who held the line. Then I'm going to play reels at the orcs' "
                         "camp until they throw me out, because I've played nothing but laments for three years. I'm sick of "
                         "laments."),
                     "the_dram": T(
                         "Davie wants to stand you a dram.",
                         "The postman from Glasgow with the ankle, tell him he's on, and he's buying, and I'll be at Hammerfall "
                         "by the weekend. We'll sit on his wall and argue about football. The dead didn't care for football, "
                         "it's the one thing I couldn't teach them. I tried for a whole winter."),
                 },
                 accept=("Carry it carefully, it'll sound once, and only once, truly. Sound it at dusk, when the watch forms, "
                         "and give them the answer loud."),
                 done=("The elves sent these up from the Bastion, and the tauren sent one too, and I've added a bit of my own "
                       "tartan, because I'm sentimental. You stood for a king tonight, three thousand years late. They "
                       "waited for you."),
                 rewards=[
                     dict(slot="sword_1h", kind="weapon", type="sword_1h", ident="strength",
                          name="Blade of the Coast Watch", icon="gear_inv_weapon_shortblade_23",
                          flavour="A short Arathorian blade in green bronze, laid on the grass at the Far Cairn by a captain "
                                  "Morag called Hamish. It's never once been sheathed."),
                     dict(slot="shoulder", kind="armor", type="mail", ident="healer", name="Mantle of the Relieved",
                          icon="gear_inv_shoulder_20",
                          flavour="Green-bronze watch mail from the Drowned Barrow, with a strip of Skye tartan tied at the "
                                  "clasp. It's lighter now than it was."),
                     dict(slot="neck", kind="armor", type=None, ident="caster", name="The Ring of Hands",
                          icon="gear_inv_jewelry_amulet_04",
                          flavour="A tauren carving of linked hands in pale horn on a cord, cut from the binding of the "
                                  "watch-horn. Every promise made near it gets kept."),
                 ]),
        ],
    )
