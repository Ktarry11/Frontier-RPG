"""
The Shattered Reaches' quests (6-11): the open map, Anchorhold, the Severed Vein and the Hanging Deep. Read by
tools/build_shattered_reaches_quests.py, which holds them to every rule before anything is written. The brief is
docs/shattered_reaches_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first person,
five or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 28 Nov 2026: the thread is "The Breaking", the cause "Something below the cloud", the hub "Refugee camp" run by
"Rescue crews", and the dungeon "Under a fallen island", "10-12... 5 bosses".

THE STORY
  ARRIVAL (6-7). You come down the White Expanse's Southspan onto the Spanfall, where the rescue post is short of
    everything, and up the ramp into Anchorhold. Warden Odile Vance takes every pair of hands she can get. Sergeant
    Fenwick, the one soldier who stayed when the garrison was recalled, has deserters picking over the fort. Medic
    Corra Moss has no bandages.
  LOWMERE (7-8). The settlement that went half over the edge. Its people want their keepsakes back from the looters,
    the salvage crews want the looters gone, and Elder Mabryn wants someone to read the names on its memorial.
  THE ANCHORS (8-10). The Quiet Lens's surveyor, Lysander Crane, reads the anchors. The storms are coming from below,
    the pylons are lying to him, and the crystal coming off the broken islands is bitten. He follows the bites down
    into the Severed Vein, and Odile sends you in after the thing doing the biting: the Root-Gnawer, the first one
    anyone has seen. The camp calls them Gnawers. The scholars still don't have a name for them.
  VEYL (9-11). On the Boneshelf, an Earthborn is living among the bones of the fall. On the Chainwalk and the Tether,
    the Gnawers are on the chains, and Veyl, the island that tore loose, is hanging below by its anchor. Everyone on
    it is lost. The finale is the Hanging Deep, down the chains into Veyl: the salvagers stripping it, the roc in its
    bell tower, the anchor's keeper, the Gnawers' brood, and the thing from below with hold of the anchor.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.moonglade_quests import CYCLE

SR = "shattered_reaches"
AH = "anchorhold"
VEIN = "severed_vein"
DEEP = "hanging_deep"

# ---- out on the Reaches
BRANN, PETRA, EAMON, INEZ, RHOSWEN = "sr_rescue_post", "sr_quarter_crew", "sr_pylon_wright", "sr_stormwatch", \
    "sr_tether_keeper"
# ---- Anchorhold
ODILE, LYSANDER, MABRYN, FENWICK, CORRA, DEX = "ah_odile", "ah_lysander", "ah_mabryn", "ah_fenwick", "ah_corra", "ah_dex"

#: Anchorhold's townsfolk give a few plain jobs too (29 Nov 2026)
ELSIN, HESK, DANNEL, BRANNAGH, ABEL = "ah_tf_breach_rampwatch", "ah_tf_rows_old_farmer", "ah_tf_yard_recruit", \
    "ah_innkeeper", "ah_tf_shelf_tinker"
#: the Horde envoy, who pays his own people's rep (29 Nov 2026)
ENVOY = "ah_envoy"
ENVOY_FACTIONS = {ENVOY: "darkspear_tribe"}
HUB_GIVERS = {ENVOY, ODILE, LYSANDER, MABRYN, FENWICK, CORRA, DEX, ELSIN, HESK, DANNEL, BRANNAGH, ABEL}
#: every Aetherian giver pays the Aetherians; Corra and Dex are Earthborn and pay nobody
AETHERIAN_GIVERS = {BRANN, PETRA, EAMON, INEZ, RHOSWEN, ODILE, LYSANDER, MABRYN, FENWICK, ELSIN, HESK, DANNEL, BRANNAGH,
                    ABEL}


def k(target, n, zone=SR):
    return kill(target, n, zone=zone)


def boss(target, zone):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone}


def explore(x, y, label, zone=SR, radius=4):
    return dict(type="explore", target=zone, target_x=x, target_y=y, radius=radius, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


def gather(item, n):
    return dict(type="gather", target=item, count=n)


def carry(item_id, name, desc):
    return {"on_accept": [dict(item_id=item_id, name=name, description=desc, count=1)]}


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Lowmere Looter": [("srq_lowmere_keepsake", "Lowmere Keepsake", "Something a family carried for generations and a "
                        "looter carried off in an afternoon: a carved comb, a silver spoon, a child's first shoe.")],
    "Lowmere Rubblekin": [("srq_rubblekin_core", "Rubblekin Core", "A fist of marble and crystal that kept a heap of "
                           "rubble walking. It's still warm, and it's cracked straight through.")],
    "Stormreach Harpy": [("srq_storm_feather", "Storm-Charged Feather", "A long grey flight feather that crackles when "
                          "you run a thumb down it. The fletchers say it flies straighter than goose.")],
    "Cracked Rune Golem": [("srq_cracked_core", "Cracked Golem Core", "A golem's rune core with a split down its face. "
                            "The runes on either side of the split don't agree any more.")],
    "Shard Drone": [("srq_bitten_shard", "Bitten Anchor-Shard", "A sliver of anchor crystal with a curved edge that no "
                     "chisel made. If you hold it up to the light, you can see the marks of teeth.", 0.6)],
}
STARTER_DROPS = {
    "Ruin Shade": [("srq_family_portrait", "A Faded Family Portrait", "A small painted portrait of a family on a Lowmere doorstep, the paint gone soft with damp. A name is written on the back.", 0.15)],
}
STARTER_IDS = {"srq_family_portrait": "srx_a_faded_portrait"}

_cyc = [3]


def R(prefix=None, lo=None, hi=None):
    """The next reward triple off the shared cycle (tools/moonglade_quests.CYCLE). From level 10 a light slot's hybrid
    template can roll a +1 secondary (the item audit's "dribble"), so the cycle steps past any triple that would."""
    for _ in range(len(CYCLE)):
        r = list(CYCLE[_cyc[0] % len(CYCLE)])
        _cyc[0] += 1
        if prefix is None or hi is None or hi < 10 or _fits(r, prefix, lo, hi):
            return r
    return r


def _fits(r, prefix, lo, hi):
    import build_shattered_reaches_quests as B
    q = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=lo, level_max=hi, _prefix=prefix, _rewards=r)
    return not B.author_rewards(q, set())[3]


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=SR, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
LOWMERE_MEMORIAL = (124, 60)      # the names cut on Lowmere's memorial
STORM_CIRCLE = (178, 108)         # the storm-ring on the Stormreach, where the rods throw their strikes
WATCHTOWER = (32, 100)            # the old watchtower on the Boneshelf


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (the Spanfall, Anchorhold)
    A(Q("srx_over_the_snapped_span", "Over the Snapped Span", BRANN, 6, 7, "Spanfall",
        "You came down the Southspan, so you've seen what the Breaking did to the second span. Half of it went into "
        "the cloud last month, and every Spanfall Harpy for a mile moved onto the landing the same week. They take whatever the "
        "crews set down, and yesterday that was a stretcher with a man still on it. I've got four rescuers and one "
        "crossbow between us, and the crossbow's broken. Clear the harpies off the landing so my people can work.",
        [k("Spanfall Harpy", 6)],
        "They dive at whoever's carrying something. Walk out with a sack over your shoulder and they'll come to you.",
        "The landing's quiet for the first time in a fortnight.\n\nI'll get the stretchers moving again tonight. "
        "There's a list I need taken up to the warden, and you're the first person I've trusted not to drop it off "
        "the edge.",
        nxt="srx_the_casualty_list"))
    A(Q("srx_the_casualty_list", "The Casualty List", BRANN, 6, 7, "Listed",
        "Every name we bring up off the broken islands goes on this list, and every name we don't goes on the back of "
        "it. Warden Vance reads it every evening at the fort, because she says somebody should. Take it up the ramp "
        "into Anchorhold and put it in her hand, nobody else's. The camp's through the breach in the old fort's wall, "
        "on the Holdfast, south-west of here. Tell her the landing's clear and the post needs linen.",
        [deliver("srq_casualty_list", "Take Brann's list to Warden Odile in Anchorhold")],
        "Don't read the back of it. I did, the first week, and I still wish I hadn't.",
        "Brann's list, and longer than last week's.\n\nI'm Odile Vance, and I'm the warden of this camp because "
        "somebody had to be. Every week another island comes loose and another few hundred people come up that ramp. "
        "I need every pair of hands I can get, and you've just volunteered yours.",
        grant_items=carry("srq_casualty_list", "Brann's Casualty List", "Two columns of names in a rescuer's cramped "
                          "hand. The front is everyone brought up alive. The back is longer."),
        turn_in_npc_id=ODILE, requires_quests=["srx_over_the_snapped_span"]))
    A(Q("srx_every_pair_of_hands", "Every Pair of Hands", ODILE, 6, 7, "Holdfast",
        "The camp draws its water from the rain pools out on the Holdfast, and the Rift Jackals have learned that "
        "water carriers are slow. They took a girl's bucket yesterday, and nearly her arm with it. I can't spare a "
        "crew to guard the pools, because my crews are out pulling people off falling islands. What I can spare is "
        "you. Thin out the Rift Jackals round the Holdfast, and the water gets through tonight.",
        [k("Rift Jackal", 8)],
        "They run in threes, and if you see one, there's another two behind you already.",
        "The water's coming in, and nobody's bleeding.\n\nThat's the first quiet evening this camp's had since the "
        "spring. Go and see Fenwick in the yard. He's been asking for somebody who can swing a blade and keep their "
        "head, and I've just watched you do both.",
        zone=AH, nxt="srx_what_the_garrison_left"))
    A(Q("srx_what_the_garrison_left", "What the Garrison Left", FENWICK, 6, 7, "Garrison",
        "The garrison was called back to the capital in one night, and I'm the only man who didn't march. Some of the "
        "ones who did march didn't go far. They came back as Looting Deserters, and they're picking over what's left "
        "of Fort Tamsin's outworks out on the Holdfast, armour and all. I trained half of them myself, which makes it "
        "worse. I won't have them stripping the fort while these people sleep under its walls. Go out there and put a "
        "stop to it.",
        [k("Looting Deserter", 6)],
        "They still fight the way I taught them, shield up and too slow on the left, so don't waste that.",
        "That's done, and I'll not pretend I'm glad of it.\n\nThey were good lads once. The Ascendancy took the "
        "soldiers and left the frontier to fend for itself, and some men can't stand being left. I can stand it, so "
        "I'm still here.",
        zone=AH, requires_quests=["srx_every_pair_of_hands"]))
    A(Q("srx_bandages_from_nothing", "Bandages from Nothing", CORRA, 6, 7, "Field-Medic",
        "I was a paramedic in Leeds, and I've never been this short of anything in my life. There's no linen left in "
        "the camp, so I've been making poultices out of what grows in the cracks out there. Mageroyal stops bleeding "
        "if you crush it right, and it grows all over the broken ground on the Holdfast and the Spanfall. The rescue "
        "post brought up eleven people yesterday and I had enough for six. Pick me some mageroyal, as much as you can "
        "carry.",
        [gather("herb_mageroyal", 6)],
        "It's the little purple flower that grows where the stone's cracked. If it smells like pepper, it's the one.",
        "That'll do for a week, if nobody falls off anything.\n\nThank you. I keep telling myself the camp's "
        "temporary and the crews will run out of islands to rescue people from. Then I look at Brann's list, and I "
        "go and pick some more.",
        zone=AH))

    # ============================================================================== LOWMERE (the Fallen Quarter)
    A(Q("srx_what_lowmere_kept", "What Lowmere Kept", MABRYN, 7, 8, "Lowmere",
        "I speak for what's left of Lowmere, which is about a third of the people who lived there. When the quarter "
        "went over the edge we ran with what we could carry, and most of us carried nothing. Now the Lowmere Looters "
        "are stripping the houses that are still standing, and every one of them is wearing somebody's grandmother's "
        "ring. Our keepsakes are all we have left of the place. Go to the Fallen Quarter, east of the Spanfall, and "
        "take them back.",
        [fetch("srq_lowmere_keepsake", 6)],
        "Bring back anything that looks loved. I'll know whose it is, I've known these families all my life.",
        "A comb, a spoon, a little shoe with the toe worn through.\n\nI'll lay them out on the green and let people "
        "find their own. There are some here whose owners didn't come up the ramp. I'll keep those, and I'll put "
        "their names on the memorial.",
        zone=AH, nxt="srx_names_on_the_memorial"))
    A(Q("srx_names_on_the_memorial", "Names on the Memorial", MABRYN, 7, 8, "Remembered",
        "Lowmere has a memorial on its square, a stone with the names of every family that ever founded a house "
        "there. It's still standing, though the square behind it has gone into the cloud. I can't walk that far any "
        "more, and I want to know whose names are still on it and whose fell with the edge. Go and stand at the "
        "memorial in the Fallen Quarter and read me what it says. Take your time with it, I'd rather you got them "
        "right.",
        [explore(*LOWMERE_MEMORIAL, "Read the names on Lowmere's memorial")],
        "My mother's name is near the bottom, on the left. Tell me if it's still there.",
        "Hollis is still on it, and so is Varn, and so are most of them.\n\nThank you. The bottom corner's gone, "
        "you said, with three names on it. I'll write those three on the memorial here myself, and I'll write them "
        "deep.",
        zone=AH, requires_quests=["srx_what_lowmere_kept"]))
    A(Q("srx_looters_in_lowmere", "Looters in Lowmere", PETRA, 7, 8, "Salvage-Crew",
        "Lowmere was my home before it was a ruin, and my crew's job is taking out what the families want kept. The "
        "looters got here first. The Lowmere Looters strip anything that shines, and the Salvage Thugs they hired "
        "break the arms of anybody who argues, which so far has been two of my crew. The camp needs what's in these "
        "houses more than any looter does. Drive them out of the quarter, and my crew can finish the work.",
        [k("Lowmere Looter", 6), k("Salvage Thug", 4)],
        "The thugs hang back and let the looters run, so go for the thugs first and the rest'll scatter.",
        "That's the quarter quiet, and my crew's already moving in.\n\nI'll send what we find up to Dex at the "
        "camp, and the families get first pick. Funny thing, though. Half the crystal in these houses is cracked "
        "clean through, like something's bitten it."))
    A(Q("srx_the_rubble_that_walks", "The Rubble That Walks", DEX, 7, 8, "Scrapyard",
        "I ran a scrapyard in Dublin for twenty years, so somebody decided I should run this one. Out in the Fallen "
        "Quarter the rubble's started getting up and walking about, and my crews won't go near it. The Lowmere "
        "Rubblekin have a crystal core in the middle that keeps them together, and the cores are worth more than "
        "anything else on that island. Knock a few of them down and bring me what kept them walking. It'll pay for a "
        "week of bread.",
        [fetch("srq_rubblekin_core", 6)],
        "Hit them where the crystal shows through. They come apart quicker than you'd think.",
        "Look at the state of these. Every one of them's cracked straight down the middle.\n\nThat's not wear, and "
        "it's not a fall. I've cut a lot of metal and stone in my time, and I'd swear something's had its teeth in "
        "these. Take one over to the Quiet Lens's man at the fort and see what he says.",
        zone=AH))

    # ============================================================================== THE ANCHORS (the Stormreach, the Pylons)
    A(Q("srx_readings_from_the_storm", "Readings from the Storm", LYSANDER, 8, 9, "Surveyor's",
        "The House of the Quiet Lens sent me here to read the anchors, and the storms have been in my way since the "
        "day I arrived. They used to come from the east once a season. Now they come every week, and my instruments "
        "say they're coming up from below the cloud, which storms don't do. The storm current off the Fallen Quarter's "
        "east edge will carry you over to the Stormreach. Stand in the storm-ring where the rods throw their strikes, "
        "and let my glass take a reading off you.",
        [explore(*STORM_CIRCLE, "Stand in the storm-ring on the Stormreach")],
        "Step onto the updraft at the edge of the quarter and hold your breath. It's quicker than a bridge.",
        "The glass is still humming, and it isn't supposed to do that.\n\nSomething down there's pulling the "
        "weather up after it, the way a stone pulls water when you drop it. I've written it down three times and I "
        "still don't believe it. The anchors next, I think, and the pylons that feed them.",
        zone=AH, nxt="srx_the_pylons_are_lying"))
    A(Q("srx_rocs_on_the_rods", "Rocs on the Rods", INEZ, 8, 9, "Stormwatch",
        "I keep the storm rods on the Stormreach, and the rods keep the strikes off the camp. Storm Rocs have started "
        "nesting on them, because the strikes don't hurt them and nothing else will come near. The Spark Imps that "
        "ride the storms in have been chewing the copper off the rods for the fun of it. Every rod I lose is another "
        "strike that lands on the Holdfast instead of here. Clear the rods for me before the next storm comes up.",
        [k("Storm Roc", 5), k("Spark Imp", 5)],
        "Stand back from the rods when the sky goes green. That's a strike coming, and they don't miss.",
        "The rods are clear and singing, which is how they should sound.\n\nThe next storm's due tonight. I've been "
        "doing this twenty years, and the storms have never once come from below until this year. Tell the surveyor "
        "at the fort, he'll want to know."))
    A(Q("srx_feathers_for_the_fletchers", "Feathers for the Fletchers", FENWICK, 8, 9, "Fletcher",
        "I'm teaching these people to defend themselves, and I've got bows and no arrows to put in them. The harpies "
        "out on the Stormreach carry the best flight feathers in the Reaches, long and grey and charged so they fly "
        "straight. The Stormreach Harpies won't give them up nicely, but that's never stopped me. Get over the storm "
        "current and bring me back a fistful. I'll have every recruit in the yard fletching by morning.",
        [fetch("srq_storm_feather", 6)],
        "Don't hold the feathers by the shaft. They bite, a little, until the charge runs off.",
        "Good feathers, and plenty of them.\n\nI'll have the recruits fletching tonight, and the one who sends an "
        "arrow over the wall gets latrine duty. You'd be surprised how quickly people learn to aim when there's a "
        "reason to.",
        zone=AH))
    A(Q("srx_the_pylons_are_lying", "The Pylons Are Lying", LYSANDER, 8, 9, "Lensman's",
        "The pylons in the middle of the Reaches feed the anchors, and the anchors hold the islands up. My readings "
        "from the pylons say everything's fine, and the islands falling into the cloud say otherwise. The Pylon "
        "Sentinels and the Arc Orbs that tend them have started guarding the pylons against anyone who comes to read "
        "them, me included. I want an honest reading, and I can't get one while they're in the way. Clear them off the "
        "Pylon Fields so I can look for myself.",
        [k("Pylon Sentinel", 6), k("Arc Orb", 4)],
        "The orbs repair the sentinels as you fight them. Put the orbs down first, or you'll be there all day.",
        "There, and now the pylons can't hide anything from me.\n\nThe feed's fine. It's the anchors that are "
        "failing, from underneath, and not from age. Eamon, out at the fields, says the crystal's been coming off "
        "the broken islands in pieces. I'd like to see one of those pieces up close.",
        zone=AH, requires_quests=["srx_readings_from_the_storm"], nxt="srx_bitten_through"))
    A(Q("srx_cracked_cores", "Cracked Cores", EAMON, 8, 10, "Pylon-Wright",
        "These pylons have fed the anchors for longer than the Reaches have had a name, and I've tended them for "
        "thirty years. The golems that keep them have gone wrong. The Cracked Rune Golems walk the fields smashing "
        "the very pylons they were made to mend. I think it's their cores. If I can see one up close, I might work out "
        "what's turned them. Bring me the cores out of the ones you put down, and I'll read them like a ledger.",
        [fetch("srq_cracked_core", 5)],
        "They're slow, but they hit like a falling wall. Don't stand still in front of one.",
        "Look at the split in that. It's not from a fall, it's from the inside.\n\nSomething's been feeding on the "
        "crystal under the fields, and the golems are drawing on what's left. They're starving, the poor things. "
        "Tell the surveyor, and tell him from me that it's under us."))
    A(Q("srx_bitten_through", "Bitten Through", LYSANDER, 9, 10, "Bitten",
        "Everyone keeps bringing me cracked crystal, and everyone says the same thing, that it looks bitten. I'm a "
        "surveyor of the Quiet Lens, and I don't write down what things look like. I need a piece I can measure. The "
        "Shard Drones on the Pylon Fields are made of anchor crystal, and some of them have been bitten on the way. "
        "Bring me the pieces, and I'll measure the marks myself.",
        [fetch("srq_bitten_shard", 5)],
        "Look for the drones that fly crooked. The bitten ones can't keep a straight line.",
        "It's teeth, and there's no other word I can put in the ledger.\n\nThe bite's curved and wider than my hand, and it "
        "went through the anchor crystal as if it were bread. The marks lead down into the crack under the fields. "
        "I'm going to tell the warden, and she's going to send someone down there.",
        zone=AH, requires_quests=["srx_the_pylons_are_lying"], nxt="srx_into_the_severed_vein"))
    A(Q("srx_into_the_severed_vein", "Into the Severed Vein", ODILE, 9, 10, "Vein-Walker",
        "Lysander says something is chewing through the anchors, and I'd sooner believe him than wait to find out. "
        "There's a crack under the Pylon Fields where the anchor's root runs down through the rock. Something is down "
        "there eating it, and the camp's already started calling them Gnawers. The Root-Gnawer, the crews call this "
        "one, and the scholars don't have a name for it at all. Go down into the Severed Vein, find it chewing the "
        "root, and kill it before another island goes.",
        [boss("The Root-Gnawer", VEIN)],
        "Go down the crack, not the round tunnels. Whatever made those tunnels hasn't stopped using them.",
        "You've seen one, then. I can see it in your face.\n\nOne down, and the root holds for now. Lysander's "
        "already writing to the Lens about it, and they'll ask where it came from and what it wants. I'm only asking "
        "how many more there are, and how close they are to Veyl.",
        zone=AH, requires_quests=["srx_bitten_through"]))

    # ============================================================================== VEYL (the Boneshelf, the Chainwalk, the Tether)
    A(Q("srx_the_man_with_the_bones", "The Man with the Bones", CORRA, 9, 10, "Bone-Kept",
        "There's an Earthborn living alone out on the Boneshelf, in the old watchtower, with the bones of everything "
        "that died in the fall laid out round him. The crews say he talks to them, and crews will say anything to get out "
        "of a long walk. I say a man living on his own out there needs somebody to check he's eating. The failing skip-stone on "
        "the Pylon Fields' west edge will get you across. Go to the watchtower and see how he is, and come back and "
        "tell me.",
        [explore(*WATCHTOWER, "Check on the man in the Boneshelf's watchtower")],
        "Knock before you go in, because if he's anything like the museum people I've met, he'll want warning.",
        "Matthias, his name is, and he was polite and he hadn't eaten since Tuesday.\n\nI'll send something out with "
        "the crews. Bones, though, and he names every one of them. Well, I've known odder people in A and E, and most "
        "of them were the staff.",
        zone=AH))
    A(Q("srx_let_them_rest", "Let Them Rest", MABRYN, 9, 10, "Laid to Rest",
        "When an island goes, it takes its dead with it, and some of them don't go quietly. The Mourning Spectres on "
        "the Boneshelf were the people of the little islands that went first, and the Vapour Haunts are what's left "
        "of anyone who fell into the cloud and came back up. They wander the Boneshelf crying for houses that aren't "
        "there any more. I'm too old to give them peace myself. Go and do it for me, gently if you can.",
        [k("Mourning Spectre", 6), k("Vapour Haunt", 4)],
        "Don't answer them if they call your name. They don't mean you, and it only makes it harder.",
        "It's quiet out there now, they tell me.\n\nI knew some of them. The little islands east of Lowmere had "
        "farms on them, and I used to buy honey there. I hope wherever they've gone, there's honey.",
        zone=AH, requires_quests=["srx_names_on_the_memorial"]))
    A(Q("srx_chains_and_crawlers", "Chains and Crawlers", DEX, 10, 11, "Chain-Crossed",
        "My crews salvage the Chainwalk, where the great chains hold the last of the islands together. They haven't "
        "been out there in a week, because the chains are crawling. Chain Crawlers come up the links from below, and "
        "the Gnawer Scouts come with them and chew the iron. A chain doesn't care what chewed it when it snaps. Clear "
        "the Chainwalk so my crews can get out there and see what's left to save.",
        [k("Chain Crawler", 6), k("Gnawer Scout", 6)],
        "Watch the chains themselves. If one's moving and there's no wind, there's something climbing it.",
        "The crews are already out there with their crowbars.\n\nThey'll find whatever's worth finding. I keep "
        "thinking about those scouts, though. They weren't eating the iron for food. They were testing it, like "
        "someone tapping a wall to find the weak spot.",
        zone=AH))
    A(Q("srx_veyl_on_the_chains", "Veyl on the Chains", RHOSWEN, 10, 11, "Anchor-Kept",
        "That's Veyl, hanging down there on the chains below the Tether. Four hundred people lived on it a month ago, "
        "and the anchor's still holding it up, just about. The Tether Gnawers have been chewing the chains at the "
        "anchor-head, one link at a time, and I can't keep them off on my own. If those chains go, Veyl goes into the "
        "cloud and takes the anchor with it. Help me hold them off the anchor-head.",
        [k("Tether Gnawer", 8)],
        "They come up the chains from Veyl's side. Stand by the anchor and let them come to you.",
        "The chains are holding, and so am I.\n\nThe warden's going to send people down onto Veyl. I've heard her "
        "say it. My father sits up on the skiff perch waiting for me to come back, and I won't, not while there's an "
        "anchor down there with something on the other end of it."))
    A(Q("srx_the_hanging_deep", "The Hanging Deep", ODILE, 10, 12, "Veyl-Walker",
        "Veyl is still on its chains, and what Lysander's found says something from below the cloud has hold of its "
        "anchor and is pulling it down. If it lets go of Veyl, it'll take hold of the next island, and the next, and "
        "one day it'll be ours. I want a proper party down those chains, through the island and into its heart, where "
        "the anchor is. Find whatever is down there and kill it. The Underjaw is what the anchor-keepers call it, and "
        "it's a better name than I could think of.",
        [boss("The Underjaw", DEEP)],
        "Take four good people with you, and don't go on your own. I've lost enough names this month.",
        "It's let go. The anchor-keepers felt the chains go slack and then hold again.\n\nVeyl will stay up there now, "
        "and nobody's going to fall with it. What sent that thing up out of the cloud is somebody else's question, "
        "and I'll put it to the Lens, and they'll say they're looking into it.",
        zone=AH, requires_quests=["srx_into_the_severed_vein"], elite=True))
    A(Q("srx_corvin_ashs_crew", "Corvin Ash's Crew", FENWICK, 10, 12, "Salvage-Breaker",
        "There's a crew of salvagers down on Veyl right now, stripping it while it hangs, and they're led by Foreman "
        "Corvin Ash. He's the worst kind of man, the kind who sees four hundred dead and thinks about what they left. "
        "He's camped in Veyl's square, where the town still stands, tilted half over. He's been selling Veyl's crystal "
        "to the very things that are eating it, for all I know. Go down there and end his business.",
        [boss("Foreman Corvin Ash", DEEP)],
        "He keeps a crew round him and he'll whistle for more. Deal with the crew before the man.",
        "Ash is done, and his crew with him.\n\nWhat they'd stripped is coming back up on the crews' ropes, and the "
        "families of Veyl can have it, those that are left. I'll sleep better tonight, which is a sentence I haven't "
        "said since the garrison marched.",
        zone=AH, requires_quests=["srx_into_the_severed_vein"], elite=True))
    A(Q("srx_the_keeper_of_the_anchor", "The Keeper of the Anchor", DEX, 10, 12, "Anchor-Breaker",
        "Every anchor in the Reaches has a keeper, an old Aetherian construct built to tend it, and Veyl's is still down "
        "there doing its job. The Anchor-Warden can't tell us from the things eating its anchor, and "
        "it's killed two of my crew who went down to help. It's on the old machinery out on Veyl's roots, past the "
        "split. It's a good bit of engineering, and I hate to break it. Put it down so we can get to the anchor.",
        [boss("The Anchor-Warden", DEEP)],
        "It shields itself when it's hurt. Hit it hard while the shield's down, and don't stop.",
        "That was a beautiful machine, and it was doing its best.\n\nI'll have the crews bring its core up. If "
        "anyone in the Lens knows how, maybe we can teach the next one who its friends are. If not, it can sit in "
        "the yard and remind me what we lost.",
        zone=AH, requires_quests=["srx_into_the_severed_vein"], elite=True))
    A(Q("srx_the_brood_below", "The Brood Below", LYSANDER, 11, 12, "Brood-Breaker",
        "The Root-Gnawer was one, and the crews keep seeing more, so they're breeding somewhere. My readings put the "
        "brood in Veyl's own anchor root, the channel the crystal runs down, bored hollow by them. Something is mothering "
        "them down there, and the crews call it Brood-Mother Skarn, after a song they sing in Lowmere about a thing that "
        "ate the moon. The Lens will want to know everything about her. I'd settle for knowing she's dead. Find the "
        "brood in the Hanging Deep and end it.",
        [boss("Brood-Mother Skarn", DEEP)],
        "She'll call her brood when she's hurt. Kill the young before they reach her and she can't heal on them.",
        "Dead, and the brood with her.\n\nI'll write it all up for the Lens, every measurement. They'll ask what "
        "the Gnawers are, and where they came from, and I'll have to write that I don't know. It's the first time in "
        "my life I've been glad to write that word.",
        zone=AH, requires_quests=["srx_bitten_through"], elite=True))

    # ---- the two roads on (Kyle, 29 Nov 2026: "We would certainly need quests that send players to both the canopy
    #      and to the town in shardcut"): one breadcrumb down the Long Bough to Loftwood, one west over the Cutters'
    #      Span to Low Hoist
    A(Q("srx_a_satchel_for_loftwood", "A Satchel for Loftwood", CORRA, 10, 11, "Couriered",
        "There's a nurse from Cork running a ward in a treehouse in the Gilded Canopy, Rosalind Lark, and she's out of "
        "nearly everything. She sent a skiff for help, and I've packed what I can spare in this satchel. Burn salve, "
        "mostly, because the sap up there takes the skin off people's hands. Take the Longspan south off the Tether, "
        "and when you're in the Canopy, ask for the lift up into the Sunmother. Loftwood's at the top, and she'll be "
        "on the ward.",
        [deliver("srq_loftwood_satchel", "Take Corra's satchel to Mender Rosalind Lark in Loftwood")],
        "Keep it out of the rain if you can. Half of it's bandages, and they're no use to her wet.",
        "Corra sent this? Bless her, that's burn salve, and I've got Pruners with no skin left on their palms.\n\n"
        "You'll find plenty of work in Loftwood, and plenty of people who'll tell you the forest's either healing or "
        "choking itself. Listen to both of them, and then come and see me when one of them gets you cut.",
        grant_items=carry("srq_loftwood_satchel", "Corra's Satchel", "A canvas satchel stuffed with burn salve and "
                          "rolled bandages, with a note for Rosalind pinned inside the flap."),
        turn_in_npc_id="lw_mender"))
    A(Q("srx_crystal_for_the_anchors", "Crystal for the Anchors", ODILE, 9, 10, "Quota-Bearer's",
        "Every anchor holding these islands up was cut in the Shardcut, at a quarry camp called Low Hoist. Anchorhold "
        "sent a warden there a month ago to bring back crystal for the Holdfast's anchor, and I haven't had a word "
        "from him since. This is the camp's order with my seal on it, and I'd like it in the quarrymaster's hand "
        "before another island comes loose. Go west off the Chainwalk over the Cutters' Span, and follow the haul road "
        "down the gorge. Low Hoist's where the gorge turns.",
        [deliver("srq_quota_order", "Take Odile's order to Quarrymaster Imogen Stirrat in Low Hoist")],
        "If you find Osric Bellamy, tell him I'd like him to stop waiting politely.",
        "Odile's seal, and another order I can't fill.\n\nYour warden's here, don't worry, and he's been about as "
        "polite as a falling rock. I'd give him every block I've got if they were any good, but half of them ring dull "
        "when the assayer strikes them. Stay a while and help me find out why.",
        grant_items=carry("srq_quota_order", "Anchorhold's Quota Order", "A folded order for crystal, the Holdfast's "
                          "anchor measured out in a careful hand and sealed with the warden's wax."),
        turn_in_npc_id="sc_quarrymaster"))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("srx_looters_on_the_ramp_road", "Looters on the Ramp Road", ELSIN, 7, 8, "Rampwatch",
        "Every family that comes up this ramp gets a number and a blanket, and lately half of them come up robbed. "
        "The Lowmere Looter waits in the ruins on the way in and takes whatever they managed to carry. Clear them out "
        "of Lowmere, and give these people one less thing to lose.",
        [k("Lowmere Looter", 6)],
        "They're cowards, mostly. Hit the first one hard and the rest won't stay.",
        "Three families came up this morning with everything they set out with.\n\nI gave them their numbers and "
        "no blankets, because we're still out. But they had their own, and that's something.",
        zone=AH))
    A(Q("srx_imps_in_the_hives", "Imps in the Hives", HESK, 8, 9, "Beekeeper's",
        "I kept bees for sixty years, and I've started again with a hive the camp found me. The Spark Imp has found "
        "it too. They come off the Pylon Fields and set the comb smoking for the fun of it. Put a stop to them, would "
        "you, before my bees pack up and leave like everything else.",
        [k("Spark Imp", 6)],
        "They burn out if they're hit hard enough. Don't let them get close to anything that'll catch.",
        "The hive's quiet and the bees are working.\n\nThey're not my old bees. Those went with the island. But "
        "they hum the same, and I sleep better hearing it.",
        zone=AH))
    A(Q("srx_the_packleader", "The Packleader", DANNEL, 8, 9, "Recruit's",
        "The sergeant says I'm not ready for a real fight, so I'm asking you instead of him. The Rift Jackal "
        "Packleader runs the jackals on the Holdfast, and it's the reason they won't leave the water pools alone. "
        "Bring a few of them down. If you see the sergeant, it was your idea.",
        [k("Rift Jackal Packleader", 4)],
        "They're bigger than the rest and they lead from the front. Kill the leader, and the pack falls apart.",
        "The pack's broken up, and the sergeant's furious nobody told him.\n\nHe also said whoever did it holds a "
        "spear better than I do. I'm going to take that as encouragement.",
        zone=AH))
    A(Q("srx_mist_on_the_chainwalk", "Mist on the Chainwalk", BRANNAGH, 9, 10, "Hallkeeper's",
        "The supply crews cross the Chainwalk to bring timber into the camp, and the Mist Prowler takes one of them "
        "every week or so. They come out of the cloud at the chains' far end. Clear them off the Chainwalk, and I'll "
        "stand you a meal in the Lamplit Hall.",
        [k("Mist Prowler", 6)],
        "You'll hear them before you see them. Turn toward the sound, not away.",
        "The crews brought the timber in today, every one of them.\n\nThe hall's arguing about whether to build "
        "a second floor. That's the best sign of hope I've heard in a month.",
        zone=AH))
    A(Q("srx_cracked_crystal_drones", "Cracked Crystal", ABEL, 9, 10, "Tinker's",
        "Half the crystal that comes off the fallen islands is cracked straight through, and the Shard Drone is "
        "picking up the good half before we can get to it. They float round the Pylon Fields gathering shards. Knock "
        "them down, and I'll get first pick of what they were carrying.",
        [k("Shard Drone", 6)],
        "They're brittle, so don't waste your strength. Just hit the cracks.",
        "Good crystal, and plenty of it.\n\nSome of this is bitten too, like the rest. Dex says not to talk about "
        "it, so I'm talking about it to you instead.",
        zone=AH))
    A(Q("srx_a_faded_portrait", "A Faded Portrait", "item:srq_family_portrait", 8, 9, "Keepsake",
        "A family on a doorstep in Lowmere, a mother, a father and three small children, painted years ago. On the "
        "back someone's written the family name and \"come home\". Elder Mabryn Hollis speaks for what's left of "
        "Lowmere in Anchorhold, and she'll know if any of them made it.",
        [deliver("srq_family_portrait", "Take the portrait to Elder Mabryn Hollis in Anchorhold")],
        "Keep it dry. The paint's already lifting at the corners.",
        "That's the Pellows, the house by the old well. The eldest girl came up the ramp last month.\n\nShe's "
        "working in the camp kitchen. I'll give it to her myself, if you don't mind. Some things should come from "
        "someone who knew them.",
        zone=SR, turn_in_npc_id=MABRYN))
    A(Q("srx_harpies_on_the_spanfall", "Harpies on the Spanfall", ENVOY, 6, 7, "Envoy's",
        "I came up to see what kind of people live on islands that fall out of the sky, mon. It turns out they're the kind that get robbed by harpies. The Spanfall Harpy nests out on the Spanfall and dives on anybody crossing it. Clear them off, and I'll write home that the sky folk have friends.",
        [k("Spanfall Harpy", 6)],
        "They dive from above. Keep your back to a rock, and they'll have to come at you head on.",
        "The crossing's clear, and nobody lost their bags today.\n\nI've written to Elder Kang'ari that the sky folk are stubborn and they're good with tools. Those are the two best things you can say about anybody.",
        zone=AH))
    A(Q("srx_spirits_on_the_boneshelf", "Spirits on the Boneshelf", ENVOY, 9, 10, "Envoy's",
        "The dead don't rest easy on the Boneshelf, and I can feel them from here. The Vapour Haunt drifts over the old bones out there and won't let go of this world. My people know a thing or two about spirits, and those ones are hurting. Put them to rest for me.",
        [k("Vapour Haunt", 6)],
        "Hit them hard and quick. A spirit that's been lost this long won't fight you for long.",
        "They're quiet now, and the Boneshelf feels lighter.\n\nThe elder asked me what I did. I told her a friend of the Horde did the work, and I just said the words afterwards.",
        zone=AH))
    return out
