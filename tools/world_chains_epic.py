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
    # sky and welds the Ascendancy's hulls in the Yard Pens, weak on purpose, and won't leave Rosa's crew. Sully went to
    # the Badlands for the money and the keepers catalogued him into stone. The chain ends with a topping-out: every
    # name in chalk on a beam over the Order's door, and a little tree tied to the top.
    # =================================================================================================================
    CHAINS["local_seven"] = dict(
        title=("{name} of Local Seven", "Earned topping out a beam at the Bulwark for a raising gang from Boston."),
        people=[
            ("wc_tony_medeiros", "Tony Medeiros", "Steamwheedle Port", "The Quay", None, "human", "male", 7,
             "Fall River, Massachusetts, and before you ask, yes, the goblins pay better than the union did. They "
             "also try to pay me in fireworks, so it evens out."),
            ("wc_marcus_whitfield", "Marcus Whitfield", "The Ascendant Bastions", 262, 196, "human", "male", 3,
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
                "speak with a ward of the Yard Pens named Marcus Whitfield."),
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
                         "Marcus Whitfield, Dorchester, the best welder I ever had and the only man in the gang who read "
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
                         "read me the list of names on the front. Marcus Whitfield, Yard Pens, Ascendant Bastions. I "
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
                 desc=("Tony Medeiros has put together a packet for Marcus Whitfield: the red ballcap Marcus left in his "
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
                       "a city that's only just begun to listen. He knows the name Marcus Whitfield from the list of wards "
                       "the houses gave the Embassy, with a note beside it in a clerk's hand. He's been trying to get the "
                       "Yard Pens' people out for months, and he hasn't managed one. He'd like to explain why before you "
                       "go. Hear him out."),
                 objectives=[{"type": "dialogue", "topics": ["the_list", "the_pens", "the_letter"],
                              "label": "Hear Hamid Sadeghi out about the Yard Pens"}],
                 topics={
                     "the_list": T(
                         "What does the list say about Marcus?",
                         "Marcus Whitfield, Earthborn, welder, taken off the Bastion of Ascent's crane by the Ascendancy "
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
            dict(id="wc_l7_marcus", title="Into the Yard Pens", giver="au_embassy_aide", turn_in="wc_marcus_whitfield",
                 zone="Aurelion", level=57, grant=["wc_l7_pass", "wc_l7_packet"],
                 desc=("Marcus Whitfield of Dorchester welds hulls in the Ascendancy's Yard Pens on the Ascendant "
                       "Bastions, and has done since the first week of the Integration. He doesn't know anybody from home is looking for him. Hamid Sadeghi has given you an "
                       "Embassy letter that might make an overseer hesitate, and Tony Medeiros's packet is still in your "
                       "pack. The free skiffs fly from Aurelion's Skydocks to Dawnspear Wreck, and the wreck's people "
                       "know the way into the pens. When you find Marcus, give him the cap before you say a word."),
                 objectives=[{"type": "deliver", "target": "wc_l7_packet", "count": 1,
                              "label": "Give Tony's packet to Marcus Whitfield in the Yard Pens"},
                             {"type": "deliver", "target": "wc_l7_pass", "count": 1,
                              "label": "Show the Embassy letter in the Yard Pens"}],
                 accept=("I hope he's well, though I've never met a man in the pens who was. Go carefully, and come back "
                         "and tell me how he is, if you can."),
                 done=("That's my hat, that's my Sox cap, where did you get my hat? It's Tony, of course it's Tony. Give me a "
                       "minute, I'm not crying, it's the flux, the flux gets in your eyes.")),
            dict(id="wc_l7_stay", title="Why Marcus Stays", giver="wc_marcus_whitfield",
                 turn_in="wc_marcus_whitfield", zone="The Ascendant Bastions", level=57,
                 desc=("Marcus Whitfield has his Red Sox cap on, his letter from Tony open on his knee and a mug of "
                       "goblin coffee he's making last. He's read the Embassy letter as well, and he's folded it up "
                       "small and put it in his boot, which isn't where you'd keep something you meant to use. He has "
                       "something to say about leaving. He's been rehearsing it, by the look of him. Sit on the welding "
                       "bench and hear him out."),
                 objectives=[{"type": "dialogue", "topics": ["leaving", "the_seams", "rosa"],
                              "label": "Hear Marcus Whitfield out about the pens"}],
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
                         "Rosa Delgado, from Monterrey, the best pipeline welder I've ever seen, and she started doing it "
                         "before I did. Between us we've put more weak seams in the Ascendancy's fleet than they've got "
                         "rivets. Hamza feeds us, Siobhan patches us up, and Tomasz rigs the sails so they rip in the "
                         "right places. We're a crew, and you don't walk off a crew halfway through the job."),
                 },
                 accept=("Sit on the bench, it's cold but it's clean. Tony always said I talked too much at lunch. "
                         "I'm going to prove him right."),
                 done=("The repair-drones are on my third hull tonight, the big one, looking for my work. If they find "
                       "it, three months of seams get fixed and that ship flies. I could use somebody on the slipway "
                       "who doesn't mind breaking drones.")),
            dict(id="wc_l7_slipway", title="The Third Hull", giver="wc_marcus_whitfield", turn_in="wc_marcus_whitfield",
                 zone="The Ascendant Bastions", level=58,
                 desc=("The repair-drones are crawling over the third hull on the Ascendancy's slipways tonight, ticking "
                       "off seams on an overseer's slate, and every seam they fix is one of Marcus Whitfield's weak ones "
                       "made good. Three months of careful bad welding is on that keel. If the drones finish, the biggest "
                       "warship on the slipways will fly sound. Get onto the third slipway. Break the inspection before it's "
                       "done."),
                 objectives=[{"type": "fight", "target": "wc_l7_slipway", "count": 1,
                              "label": "Break the inspection on the third slipway"}],
                 accept=("Kill the drones first and throw the slates in the water. The overseers can't remember a seam "
                         "without the slate, they're Ascendancy, they don't remember anything they haven't written down."),
                 done=("Every seam still there and every seam still wrong. That ship's going to fly beautifully, right "
                       "up until it doesn't. Here, take something, Rosa found it in the officers' stores and nobody's "
                       "going to miss it, because nobody's going to admit it was there."),
                 rewards=[("chest", "armor", "mail", "healer"), ("legs", "armor", "plate", "tank"),
                          ("hands", "armor", "leather", "hunter")],
                 prefix="Slipway"),
            dict(id="wc_l7_tag", title="A Tag for the Beam", giver="wc_marcus_whitfield", turn_in="wpl_pf_flamekeeper",
                 zone="The Ascendant Bastions", level=58, grant=["wc_l7_tag"],
                 desc=("Marcus Whitfield isn't leaving the Yard Pens, and he wants Rory Callahan to understand why "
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
                 done=("Come up on the scaffold with me, mind the ladder. Medeiros goes on in chalk, and Whitfield next to "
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
