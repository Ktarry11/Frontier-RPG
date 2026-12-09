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
                                    sprite="cs_stormcrest_gull", zones=["Booty Bay"], subs=None, chance=0.05,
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
