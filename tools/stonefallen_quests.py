"""
The Stonefallen's quests (31-38): the Hollow Stair, Kindlewatch and its fuel, the Giants' Steps and the Sleeping Tomb,
the Rimefields and the Rime Cellars, the Frozen Cloud, the Chainfall and the Snapped Chain, and Vorgrun's doors. Read
by tools/build_stonefallen_quests.py, which holds them to every rule before anything is written. The brief is the
project doc claude/caelora_24_48_brief.md; the writing bar is the giver talking, first person, five or six sentences, a
short accept beat that adds something, and a turn-in that reacts and moves the story.

Kyle, 15 Dec 2026: "A bound frost titan" under Vorgrun Hall, "A thaw camp", "make the camp like frostpunk style".

THE STORY
  INTO THE COLD (31). Up the hollow stair out of the Rootdark, where Lookout Daria Quell watches the tunnel mouth for
    whoever comes up it half frozen, and sends them toward the smoke.
  THE FUEL (31-32). Kindlewatch lives on the furnace, and the furnace lives on coal. Steward Ingrid Halvorsen rations it
    ring by ring, the coal thieves raid the yard at night, and Tentwarden Grace Mulroney speaks for the outer ring that
    always waits longest. Coalmother Grisk's letter says out loud what everyone in the tents believes: the steward lets
    the outer ring freeze to keep the inner one warm. Ingrid doesn't deny it. She explains it, and she'd do it again.
  THE KHARAD DEAD (32-33). Hearthwarden Durmok's ancestors are standing up out of the snow on the Giants' Steps. Elder
    Haskarn remembers when the chains under Vorgrun were sung over every winter, and nobody has sung in a long while.
    The Sleeping Tomb's warden has woken and is walking the dead out, and the tomb's carvings say what the chains hold
    and why they were sung.
  THE RIMEFIELDS AND THE CLOUD (33-35). The camp's food: the giants' frozen terraces, the crawlers boring up out of the
    Rime Cellars, the rams and the skimmers, and the skiffs that keep the camp in touch with anywhere else.
  THE CHAINFALL (35-36). Chain-Keeper Vohrd counts the links, and fewer every winter. The links have started to hum. In
    the Snapped Chain, Linkbreaker is breaking them on purpose, and the hum in the last link is the titan's name:
    Hrimthal, the Bound Winter.
  VORGRUN (36-38). The hall's doors are open a crack, and the cold coming out gets worse every night. The steward makes
    her choice: the camp holds as long as the chains do, and somebody will have to go into Vorgrun.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
Nobody here says who built the islands with whom: the Kharad know their chains and their dead, and the rest know cold.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

SF = "stonefallen"
TOWN = "kindlewatch"
TOMB = "sleeping_tomb"
CELLARS = "rime_cellars"
CHAIN = "snapped_chain"

# ---- Kindlewatch (the hub)
DURMOK, JOE, HASKARN, ISOLDE = "kw_furnace_warden", "kw_stoker", "kw_kharad_elder", "kw_healer"
ROSA, INGRID, CORWIN, HALDEN = "pt_kindlewatch_cook", "kw_steward", "kw_innkeeper", "kw_trainer"
PETRA, ORRIN, GRACE, DMITRI, PELL = ("pt_kindlewatch_herbs", "kw_skiffmaster", "kw_tentwarden", "kw_coal_boss",
                                     "kw_icewatch")
# ---- out in the cold
DARIA, MATT, TORGUN, OWEN = "sf_tunnel_warden", "sf_fuel_runner", "sf_step_mason", "sf_rime_farmer"
SENNA, VOHRD, ILSABET = "sf_cloud_walker", "sf_chain_keeper", "sf_hall_watcher"

HUB_GIVERS = {DURMOK, JOE, HASKARN, ISOLDE, ROSA, INGRID, CORWIN, HALDEN, PETRA, ORRIN, GRACE, DMITRI, PELL}
#: the Aetherians pay the Aetherians; the Kharad and the Earthborn pay nobody (the Kharad have no standing yet)
AETHERIAN_GIVERS = {ISOLDE, CORWIN, HALDEN, ORRIN, PELL, DARIA, SENNA, ILSABET}


def k(target, n, zone=SF):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=SF, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Coal Thief": [("sfq_coal_sack", "Stolen Coal Sack", "A sack of the camp's coal, stamped with the yard's mark in "
                    "soot. Somebody carried it a long way to get it this far from the fire.")],
    "Snowdrift Lynx": [("sfq_lynx_pelt", "Snowdrift Lynx Pelt", "A thick white pelt, frost still in the tips. Sewn "
                        "into a tent's lining, it keeps the wind off a sleeping child.")],
    "Rimeborn Shardling": [("sfq_shardling_core", "Shardling Core", "A fist of cold blue light that used to hold a "
                            "shardling together. Wrapped in cloth and warmed slowly, it draws the frost out of skin.")],
    "Terrace Ram": [("sfq_ram_shank", "Terrace Ram Shank", "A heavy shank of ram, frozen hard. It'll feed the cookhouse "
                     "pot for a day once it thaws.")],
    "Frozen-Cloud Skimmer": [("sfq_skimmer_fillet", "Skimmer Fillet", "A pale, flat fillet that tastes like cold "
                              "rain. Fried in ram fat, it's the closest thing Kindlewatch has to a treat.")],
    "Glacier Hulk": [("sfq_hulk_core", "Glacier Hulk Core", "A cold, heavy crystal from the middle of a hulk. Packed "
                      "into the furnace's bed, it burns slow and blue for hours.")],
}
STARTER_DROPS = {
    "Coal Thief Firestarter": [("sfq_grisks_note", "A Note in Soot", "A scrap of tent canvas written on in soot, in "
                                "a big, angry hand. It's signed with a pair of furnace tongs and addressed to the "
                                "steward.", 0.15)],
}
STARTER_IDS = {"sfq_grisks_note": "sfx_a_note_in_soot"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=SF, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
STATUE = (124, 27)             # the Giants' Steps: the kneeling colossus with the broken hand
CELLAR_DOOR = (176, 191)       # the Rimefields: the cellar stair
SKIFF_CRASH = (62, 178)        # the Frozen Cloud: where the skiff came down
ANCHOR = (65, 109)             # the Chainfall: the anchor the first chain came up out of
DOORS = (40, 32)               # Vorgrun: before the hall's doors
LOST_TENT = (34, 53)           # Kindlewatch: the last tent the ice took on the north-west
STAKE = (39, 38)               # Kindlewatch: the icewatch's stake at the foot of the wall


def build():
    out = []
    A = out.append

    # ============================================================================== INTO THE COLD (31)
    A(Q("sfx_shardlings_at_the_mouth", "Shardlings at the Mouth", DARIA, 31, 31, "Daria's",
        "Most people come up out of that tunnel half frozen and asking where the fire is, and I'm the one who points. "
        "The trouble is the Rimeborn Shardling. They gather round the tunnel mouth like they're waiting for warm things "
        "to come out of it, and lately they've got bolder. I watched one take a fuel runner's legs out from under him "
        "last week. I'd like the people coming up from below to reach the smoke alive. Clear the shardlings off the "
        "Hollow Stair.",
        [k("Rimeborn Shardling", 6)],
        "Break the light inside them and they fall apart, but they'll try to cut you on the way down.",
        "The mouth's clear, and the next lot up the stair walked straight past without a scratch.\n\nYou didn't come "
        "up half frozen, I'll give you that. Stay a while before you go west. I've got more for someone who can "
        "fight.",
        nxt="sfx_lynx_on_the_stair"))
    A(Q("sfx_lynx_on_the_stair", "Lynx on the Stair", DARIA, 31, 31, "Daria's",
        "The Snowdrift Lynx used to hunt the rams on the terraces, and they didn't bother people. Since the Breath came "
        "down the rams have gone thin, and the lynx have learned that something warm and slow comes up the stair every "
        "day. They lie in the drifts with only their ears showing, and they don't make a sound until they're on you. "
        "I've lost a runner to them already this winter. Thin them out before they learn any more.",
        [k("Snowdrift Lynx", 6)],
        "Watch the drifts, not the open snow, because the open snow's where they want you looking.",
        "That's fewer of them watching the stair tonight, and I'll sleep better for it.\n\nKeep the pelts if you "
        "like. The tentwarden in Kindlewatch will take every one you bring her, because the outer ring's tents are "
        "patched with whatever's warm.",
        nxt="sfx_stairwell_wraiths"))
    A(Q("sfx_stairwell_wraiths", "Stairwell Wraiths", DARIA, 31, 31, "Daria's",
        "There's a cold that comes up the stair from the west at night, and some nights it has a face. The Stairwell "
        "Wraith is what the old Kharad call a piece of the titan's breath that's wandered off on its own and forgotten "
        "it was ever breath. They don't hunt, exactly. They drift into you and the cold gets in, and you feel it in "
        "your chest for days. Put them down before they drift into the tunnel and down into the Rootdark.",
        [k("Stairwell Wraith", 5)],
        "Don't stand in the middle of one when it whirls, because that's when the cold gets inside you.",
        "The air on the stair's only freezing now, which up here counts as warm.\n\nIf you're going on, follow "
        "the smoke across the span. I'll give you something to carry, so the steward knows you're worth feeding.",
        nxt="sfx_follow_the_smoke"))
    A(Q("sfx_follow_the_smoke", "Follow the Smoke", DARIA, 31, 31, "Daria's",
        "Kindlewatch is west of here across the span, and you'll know it by the smoke over the furnace. Steward Ingrid "
        "Halvorsen decides who eats and who gets coal, and she doesn't take strangers on trust. Take her my lookout "
        "report. It says how many came up the stair this month and how many reached the fire, and it says you cleared "
        "the mouth. Give it to her yourself, and don't let anyone at the gate take it off you.",
        [deliver("sfq_lookout_report", "Take Daria's lookout report to Steward Ingrid Halvorsen in Kindlewatch")],
        "Go straight there, and don't stop to look at the statues, because they're bigger than they look.",
        "Daria's report, her writing, and her numbers are never good ones.\n\nShe says you cleared the stair. That "
        "buys you a bed by the furnace and a bowl from Rosa's pot, and nobody in this camp gets either for free. Sit "
        "down and get warm, and then we'll talk about what you can do for us.",
        grant_items=carry("sfq_lookout_report", "Daria's Lookout Report", "A folded page of lookout tallies in a neat, "
                          "cold hand, with a line at the bottom about you."),
        turn_in_npc_id=INGRID))

    # ============================================================================== THE FUEL (31-32)
    A(Q("sfx_the_ration", "The Ration", INGRID, 31, 32, "Ingrid's",
        "I grew up in Tromso, and I know what a real winter does to a town that runs out of fuel. Every lump of coal "
        "in Kindlewatch is counted, and every ring gets its share by the furnace's need, not by who shouts. The Coal "
        "Thief doesn't care about shares. They raid the yard at night, they take what's meant for the infirmary and "
        "the cookhouse, and they sell it back to the outer ring for whatever's left in people's pockets. Go out past "
        "the braziers on Kindlewatch Isle and stop them.",
        [k("Coal Thief", 6)],
        "Some of them were ours once. Don't let that slow your hands down, because it won't slow theirs.",
        "The yard's had a quiet night, and the scale came out right this morning for the first time in a week.\n\n"
        "Don't think I enjoy any of this. I'd rather be teaching school than counting coal. Somebody has to count it, "
        "and I'm the one they made do it."))
    A(Q("sfx_firestarters", "Firestarters", DMITRI, 31, 32, "Dmitri's",
        "I'm from Norilsk, so I thought I knew cold, and I was wrong about that and about people. The Coal Thief "
        "Firestarter carries a burning brazier on a pole, and when the yard guard catches them they swing it into "
        "the heaps and run while we put it out. Burning coal on the ground is coal nobody gets to burn in the furnace. "
        "They've done it twice this month. Out past the thaw ring on Kindlewatch Isle, find the firestarters and put "
        "their fires out for good.",
        [k("Coal Thief Firestarter", 5)],
        "Keep out of the brazier's swing, and kick the coals into the snow when it falls.",
        "No fires in the yard this week, and no burnt coal on my scale.\n\nThe thieves will run short of "
        "people willing to carry a brazier now. I'm not sorry, and I'll say so to anyone who asks.",
        zone=TOWN))
    A(Q("sfx_stolen_coal", "Stolen Coal", DMITRI, 31, 32, "Dmitri's",
        "Every sack that leaves my yard without being weighed is a sack I've got to explain to the steward. The Coal "
        "Thief carries them off on his shoulder and stashes them out on Kindlewatch Isle, and he hasn't burned them "
        "yet because he's waiting for a price. I want them back on my scale. Bring me every stolen sack you can take "
        "off them, and I'll weigh them in front of the whole yard so people see it come home.",
        [fetch("sfq_coal_sack", 6)],
        "The sacks have the yard's mark in soot. If it hasn't got the mark, it isn't ours, so leave it.",
        "Every sack's here, every one with the mark, and the whole yard watched them go on the scale.\n\nThat's "
        "a day of heat for the infirmary. The tinker will say it's two, because she's an optimist.",
        zone=TOWN, requires_quests=["sfx_the_ration"]))
    A(Q("sfx_the_outer_ring", "The Outer Ring", GRACE, 31, 32, "Grace's",
        "I speak for the outer ring, the tents and lean-tos out past the houses, because somebody has to. The braziers "
        "out here go cold first, and when the coal runs short it's always our ring that waits for it. We can't burn what "
        "we haven't got, so we keep warm the old way. The Snowdrift Lynx has the thickest pelt on these islands, and "
        "one sewn into a tent's lining keeps the wind off a sleeping child. Bring me pelts, as many as you can carry.",
        [fetch("sfq_lynx_pelt", 6)],
        "The ones out on the Hollow Stair are the fattest, because they've been eating well, and you know what on.",
        "Those'll line four tents tonight, and four families will sleep through till morning.\n\nThe "
        "steward calls this making do. I call it the outer ring keeping itself alive because nobody else will.",
        zone=TOWN))
    A(Q("sfx_the_lost_tent", "The Lost Tent", GRACE, 31, 32, "Grace's",
        "The ice took the north-west of the outer ring in a week, and it took the Brandts' tent with it. They got out, "
        "the five of them, with what they could carry, and they left the rest frozen into the wall. The youngest girl "
        "keeps asking for her mother's music box, which I promised her I'd look for. I'm too old to climb the ice. Go "
        "to the edge of the wall on the north-west side of the camp and see if anything's left of that tent.",
        [explore(*LOST_TENT, "Find the Brandts' tent at the foot of the ice wall", zone=TOWN, radius=3)],
        "It's the torn one, half in the ice. Mind your feet, because the ice there's still moving.",
        "You found the box, then. It's frozen shut, but it'll thaw by the furnace, and it'll play.\n\nThe girl's "
        "going to scream when she sees it. I'll let her. There's not much screaming for good reasons out here.",
        zone=TOWN, grant_items=None))
    A(Q("sfx_a_note_in_soot", "A Note in Soot", "item:sfq_grisks_note", 32, 32, "Grisk's",
        "Steward Halvorsen, you let the outer ring freeze to keep your houses warm, and everybody in the tents knows it. You "
        "count our coal on your scale and send it to the inner ring, and you call it need. I take it back, and you "
        "call it theft. When the tents are empty, you'll find out what need is, and I'll be watching from somewhere "
        "warm. Coalmother Grisk, who used to live in your outer ring.",
        [deliver("sfq_grisks_note", "Take Grisk's note to Steward Ingrid Halvorsen in Kindlewatch")],
        "This was written to the steward, and you're going to have to decide whether to give it to her.",
        "So Grisk finally wrote it down.\n\nShe's right, and I won't pretend she isn't. I give the inner ring more, because the infirmary and the "
        "cookhouse and the furnace crew keep everybody alive, and if they freeze we all do. I made that choice with my "
        "eyes open, and I'd make it again tomorrow. I'm not asking you to like it. I'm asking you to understand why "
        "somebody had to.",
        turn_in_npc_id=INGRID))
    A(Q("sfx_cold_fingers", "Cold Fingers", ISOLDE, 31, 32, "Isolde's",
        "Most of what comes through my door is frostbite, and I've run out of everything that treats it. The old Kharad "
        "showed me a trick their grandmothers used. The light inside a Rimeborn Shardling is the titan's cold, and if "
        "you wrap its core in cloth and warm it slowly, it draws the frost back out of skin the way a poultice draws a "
        "splinter. It sounds mad, and it works. Bring me shardling cores from the Hollow Stair.",
        [fetch("sfq_shardling_core", 5)],
        "Take the core as it breaks, and don't hold it in your bare hand, or you'll be my next patient.",
        "Those'll treat a ward full of fingers. Two runners kept their hands this week because of the last batch, "
        "and they've no idea who to thank.\n\nI'll tell them. They'll buy you a drink at the Last Coal, and you'll "
        "have to drink it, because it's rude not to.",
        zone=TOWN))
    A(Q("sfx_broth_for_the_runner", "Broth for the Runner", CORWIN, 31, 32, "Corwin's",
        "Matt Delgado runs crystal and coal into this camp six times a day, and he hasn't sat down at my table since "
        "the Breath came. He eats on his feet out on the islands, and he's got thinner every week. I've filled a jar "
        "of Rosa's broth and sealed it hot, and if it goes out in your pack it'll still be warm when you find him. He's "
        "usually between the Hollow Stair and the camp, hauling. Take it to him, and tell him the Last Coal misses him.",
        [deliver("sfq_broth_jar", "Take the jar of broth to Fuel Runner Matt Delgado")],
        "Don't let him tell you he's not hungry. He's from Texas, and they say that to be polite.",
        "Broth from the Last Coal, still hot? Corwin sent this?\n\nI haven't had anything hot since I don't "
        "remember when. Tell him I'll come in for supper when the runs are done. Tell him it might be a while, "
        "because they're never done.",
        grant_items=carry("sfq_broth_jar", "Jar of Hot Broth", "A sealed jar of Rosa's broth, wrapped in a scarf to "
                          "keep it warm. It's heavier than it looks."),
        zone=TOWN, turn_in_npc_id=MATT))

    # ============================================================================== THE KHARAD DEAD (32-33)
    A(Q("sfx_the_dead_walk", "The Dead Walk", DURMOK, 32, 33, "Durmok's",
        "My grandfathers are buried on the Giants' Steps, under the statues they carved of their own grandfathers. "
        "Since the Breath came down they've been standing up out of the snow. The Frostbound Kharad is one of my own "
        "dead with the titan's cold where his heart used to be, and he doesn't know me when I call his name. I can't "
        "leave the furnace to do what needs doing. Go to the Giants' Steps, north of the camp, and put my dead back "
        "down.",
        [k("Frostbound Kharad", 6)],
        "They're slow, but they hit like the stone they're carved from, so don't stand in front of the hammer.",
        "They're lying down again, and the snow's covering them.\n\nWhen this winter's done, if it ends, "
        "I'll go up and say their names over them properly, because somebody should. They weren't asked whether they "
        "wanted to get up.",
        zone=TOWN))
    A(Q("sfx_the_shieldbearers", "The Shieldbearers", DURMOK, 32, 33, "Durmok's",
        "The Rimebound Shieldbearer was a guard of the Steps when he was alive, and he's guarding them still. He stands "
        "between the statues with a slab shield frozen to his arm, and he won't let anyone warm through. A fuel runner "
        "tried to go round one yesterday and came back with a broken arm. My grandfather's brother stood guard on those "
        "steps for a hundred years. I'd like him to stop now. Go up to the Giants' Steps and relieve the guard.",
        [k("Rimebound Shieldbearer", 6)],
        "Go round the shield, because nothing you've got will go through it.",
        "The guard's relieved. That's what we called it, when a guard's long watch was over.\n\nI'll carve "
        "the word over the Steps' gate when the cold lets me. It's the right word for it.",
        zone=TOWN, requires_quests=["sfx_the_dead_walk"]))
    A(Q("sfx_torguns_statue", "Torgun's Statue", TORGUN, 32, 33, "Torgun's",
        "My grandfather's grandfather carved the kneeling statue with the broken hand, the big one on the west side "
        "of the Steps. The elders say all the statues are praying, and I used to believe them. Last night I watched "
        "it from here, and I'd swear it moved. Its head was down when I went to sleep, and this morning it's looking "
        "at the camp. I'm not brave enough to go close. Go and look at it, and tell me I'm wrong.",
        [explore(*STATUE, "Go up to the kneeling statue with the broken hand", radius=4)],
        "If it's moving, don't let it get its other hand on you.",
        "So it really did move, then? It's looking at the camp, and there are cracks in the ice round its knees.\n\nThe elders "
        "will say it's praying harder. I think it's waking up. I think the cold's getting into the stone the way it "
        "got into our dead, and I don't know what a statue does when it wakes."))
    A(Q("sfx_step_stalkers", "Step Stalkers", HALDEN, 32, 33, "Halden's",
        "I trained lancers for the Ascendancy before I decided I'd rather keep people alive than send them off cliffs. "
        "The Step Stalker hunts among the statues on the Giants' Steps, and it's clever. It leaps from the statues' "
        "shoulders onto whoever's walking below, and it's always on the one at the back. I've lost two runners to them. "
        "I'll teach you what I can, but you'll learn faster up there. Go to the Steps and hunt the stalkers.",
        [k("Step Stalker", 6)],
        "Walk with a statue at your back, and don't forget to look up.",
        "You came back, which puts you ahead of the last two I sent up there.\n\nYou've got a good habit of "
        "looking up, so hold on to that habit. Up here, most things that kill you come from above.",
        zone=TOWN))
    A(Q("sfx_breath_on_the_steps", "Breath on the Steps", HASKARN, 32, 33, "Haskarn's",
        "I was young when Vorgrun's fires were still lit, and the chains were sung over every winter. Nobody has sung "
        "in a long while, and the titan's breath has been coming out between the links. The Breath Wraith is a piece "
        "of that breath with a shape to it, drifting up the Giants' Steps toward the camp. They're not clever. They're "
        "cold, and they go where it's warm. Go to the Steps and break them before they reach the furnace.",
        [k("Breath Wraith", 6)],
        "Strike when they whirl, because that's when they're thinnest.",
        "That's fewer of them drifting toward us tonight. You've done the camp a kindness, and most of it will never "
        "know.\n\nThe breath keeps coming, though, and it'll keep coming till somebody sings the chains again. "
        "I'm too old, and I'm the last who knows the song.",
        zone=TOWN))
    A(Q("sfx_the_sleeping_tomb", "The Sleeping Tomb", HASKARN, 33, 33, "Haskarn's",
        "Under the Giants' Steps is the Sleeping Tomb, where we buried those who sang the chains. Tombwarden Askar kept "
        "it when I was young, and he was old even then. He's woken in the cold the way the rest of our dead have, and "
        "he's walking them up out of the niches and onto the Steps. Every dead Kharad you've put down came out of that "
        "tomb. The door's at the top of the Steps, on the north. Go down into the Sleeping Tomb and let him sleep.",
        [boss("Tombwarden Askar", TOMB)],
        "He'll pin you where you stand, so keep moving, and don't let him call the niches down on you at the end.",
        "Askar's at rest, and the niches are quiet.\n\nHe kept that tomb for longer than your people have "
        "had a word for giant. I'll say his name at the furnace tonight, where the Kharad still say names.",
        zone=TOWN, elite=True, requires_quests=["sfx_breath_on_the_steps"]))
    A(Q("sfx_what_the_tomb_held", "What the Tomb Held", HASKARN, 33, 33, "Haskarn's",
        "You came out of the tomb with frost on your coat and a rubbing of the carving over the singers' niches. I "
        "can't read it any more. My eyes went with my youth. Durmok can, because the hearthwardens learn the old "
        "letters to read the forge's marks. Take the rubbing to him at the furnace. Whatever it says, I'd like to hear "
        "it from somebody who isn't guessing.",
        [deliver("sfq_tomb_rubbing", "Take the tomb rubbing to Hearthwarden Durmok at the furnace")],
        "Keep it dry, because the charcoal runs, and I don't want to send you back down there.",
        "The singers' carving. I haven't seen this since I was a boy.\n\nIt says the chains under Vorgrun hold "
        "the winter only while they're sung, and that the song was given to the hearthwardens to keep. To my "
        "family. I've fed this furnace my whole life and nobody told me I was meant to be singing.",
        grant_items=carry("sfq_tomb_rubbing", "Tomb Rubbing", "A charcoal rubbing of the carving over the singers' "
                          "niches, in letters older than anyone in the camp."),
        zone=TOWN, turn_in_npc_id=DURMOK, requires_quests=["sfx_the_sleeping_tomb"]))

    # ============================================================================== THE RIMEFIELDS (33-34)
    A(Q("sfx_crawlers_in_the_rows", "Crawlers in the Rows", OWEN, 33, 34, "Gethin's",
        "I kept sheep in Wales before all this, and I've farmed these terraces since. The barley froze in the ground "
        "the night the Breath came, standing in its rows like it's waiting, and under the snow it's still good to eat. "
        "The Icevein Crawler has found that out too. They come up out of the ground at night and bore along the rows, "
        "and they eat what the camp should be eating. Clear the crawlers off the Rimefields.",
        [k("Icevein Crawler", 6)],
        "They rear up before they bite, so when you see the underside, you've got time to step back.",
        "The rows are clear, and I dug out a whole sack of barley this morning without anything coming up under me."
        "\n\nThey're coming from somewhere under the terraces, though. I've an idea where, and I don't like it.",
        nxt="sfx_the_cellar_stair"))
    A(Q("sfx_the_cellar_stair", "The Cellar Stair", OWEN, 33, 34, "Gethin's",
        "The Kharad dug their grain cellars under these terraces, long cellars side by side with halls between them, "
        "and the stair down is at the south end of the fields. I've been down once, with a lamp, to see if there was "
        "seed grain left. There was, and there was something else, scratching in the dark at the far end. The crawlers "
        "are coming up that stair. Go and look at it, and tell me how bad it is.",
        [explore(*CELLAR_DOOR, "Go to the cellar stair at the south end of the Rimefields", radius=4)],
        "Don't go down on your own. Look, and come back.",
        "Frost all down the stair, and bored ice where the crawlers have been coming up it.\n\nThere's a nest "
        "down there, then. The herbalist in the camp has been asking about those cellars. Go and talk to her, because "
        "she'll want them cleared more than I do."))
    A(Q("sfx_furrow_shardlings", "Furrow Shardlings", PETRA, 33, 34, "Petra's",
        "Nothing grows out there anymore, so I dry what's left over the pipes before it freezes. The last good herbs "
        "on the islands come up through the snow on the Rimefields, where the giants' soil is deep. The Furrow "
        "Shardling has started gathering in the rows, and wherever it stands the ground freezes so hard nothing will "
        "ever come up through it again. I can't afford to lose those rows. Break the shardlings out on the Rimefields.",
        [k("Furrow Shardling", 6)],
        "Get them off the rows before you break them, if you can, because they'll freeze whatever they fall on.",
        "The rows are clear. I went out myself and found goldthorn coming up through the snow where I'd given up "
        "on it.\n\nI'll make the infirmary a batch of salve tonight, and Isolde will pretend she isn't "
        "pleased.",
        zone=TOWN))
    A(Q("sfx_the_rime_cellars", "The Rime Cellars", PETRA, 34, 34, "Petra's",
        "The Kharad kept more than grain in those cellars. They kept their herb stores down there, dried and sealed, "
        "the best of a hundred harvests, and Haskarn says some of it might still be good. The crawlers have made a nest "
        "at the far end of the cellars, and Gethin saw the thing they come from. The Cellar Queen, he calls her, is a "
        "crawler the size of a cart, full of eggs. Go down into the Rime Cellars and kill her.",
        [boss("The Cellar Queen", CELLARS)],
        "She'll encase you in ice and feed on her clutch, so kill her before the whole nest hatches round you.",
        "She's dead, and the nest's gone quiet. Gethin went down behind you with a lamp and came back with a sack of "
        "Kharad herbs, sealed in wax, and older than his grandmother.\n\nThey're still good. I nearly cried, "
        "which isn't like me.",
        zone=TOWN, elite=True, requires_quests=["sfx_the_cellar_stair"]))
    A(Q("sfx_hoarfrost_stalkers", "Hoarfrost Stalkers", HALDEN, 33, 34, "Halden's",
        "The Hoarfrost Stalker is the bigger cousin of the ones on the Steps, and it hunts the Rimefields through the "
        "frozen barley. It's made of the titan's cold, so it doesn't need to eat. It hunts because it likes it, and the "
        "farmers can't work the rows while it's out there. You've got the habit of looking up now. Out on the Rimefields "
        "you'll need the habit of looking down, because they come through the stalks low.",
        [k("Hoarfrost Stalker", 6)],
        "Listen for the barley. They're quiet, but the stalks aren't.",
        "Gethin sent word the rows are safe to work, and he never sends word about anything.\n\nYou're getting good at "
        "this. I'd hate to see what you'd have been in a lancer's coat.",
        zone=TOWN, requires_quests=["sfx_step_stalkers"]))
    A(Q("sfx_the_cookpot", "The Cookpot", ROSA, 33, 34, "Rosa's",
        "The pot never leaves the fire, so the soup's never cold, and that's the only promise I make in this camp. "
        "Keeping it full is another thing. The Terrace Ram still grazes the Rimefields, digging under the snow for the "
        "frozen barley, and one ram feeds the whole inner ring for a day. They're mean, and they'll knock you off a "
        "terrace if you let them. Bring me shanks, and I'll make something that tastes like home for a hundred people.",
        [fetch("sfq_ram_shank", 6)],
        "They'll charge downhill, so stand uphill of them and let them come to you.",
        "Look at those. That's a week of pot for the inner ring and a good bone for the outer.\n\nYes, I said the "
        "outer ring. I put bones in Grace's pot every week and the steward doesn't ask. Don't tell her.",
        zone=TOWN))
    A(Q("sfx_skimmer_fillets", "Skimmer Fillets", ROSA, 34, 35, "Rosa's",
        "Everyone in this camp is sick of ram, and I don't blame them, because so am I. Senna the cloudwalker told me "
        "the Frozen-Cloud Skimmer has flesh like cold rain, pale and sweet, and that the Aetherians used to fry it in "
        "fat as a treat. I've never cooked one. I'd like to try, because a treat in a winter like this is worth more "
        "than a meal. Go out on the Frozen Cloud and bring me fillets from the skimmers.",
        [fetch("sfq_skimmer_fillet", 5)],
        "Senna says you'll want to watch the tail, because it whips round faster than the rest of it.",
        "They smell like the sea, which is strange this far up.\n\nI'm frying them tonight, and I'll say they "
        "were caught by somebody brave. That's not a lie, and the camp likes a story with its supper.",
        zone=TOWN, requires_quests=["sfx_the_cookpot"]))

    # ============================================================================== THE FROZEN CLOUD (34-35)
    A(Q("sfx_skimmers_on_the_cloud", "Skimmers on the Cloud", SENNA, 34, 35, "Senna's",
        "The cloud froze the same night the barley did, and I've walked it ever since, because it's the shortest way "
        "to anywhere. The Frozen-Cloud Skimmer used to swim in the cloud like fish in water. Now the cloud's hard and "
        "they skim over it, and they've learned that walkers are slower than fish. They come in low with that tail, "
        "and you're off your feet before you see them. Thin them out, so I can walk my own road again.",
        [k("Frozen-Cloud Skimmer", 6)],
        "Step where it's white, and never where it's grey, because the grey's thin.",
        "I walked across this morning and nothing came at me. I'd forgotten what that was like.\n\nThe big one's "
        "still out there, the pale one. Don't go looking for her unless you've got friends."))
    A(Q("sfx_cloudbreath", "Cloudbreath", ORRIN, 34, 35, "Orrin's",
        "The skiffs run on sled rails over the ice and lift off at the edge, and they're the only way anything gets "
        "into this camp from outside. The Cloudbreath Wraith drifts over the Frozen Cloud where the rails come off the "
        "island, and wherever it passes the runners freeze to the rails. I lost a skiff last week that way, frozen to "
        "the rail with its sail full. Go out on the Frozen Cloud and break the wraiths before they freeze another.",
        [k("Cloudbreath Wraith", 6)],
        "They follow the warm. If you've just eaten, they'll find you first.",
        "The rails ran clean this morning, and the first skiff out came back the same day.\n\nThat's the first "
        "time since the Breath came down. Thank you, and I mean it.",
        zone=TOWN))
    A(Q("sfx_heralds_on_the_cloud", "Heralds on the Cloud", ORRIN, 34, 35, "Orrin's",
        "The Winter Herald is a different thing to the wraiths. It wears a crown of icicles and carries a staff of "
        "frozen storm, and it stands out on the Frozen Cloud like it's waiting to make an announcement. The old Kharad "
        "say they're the titan's voice. Whatever they are, they freeze anything that flies near them, and the skiffs "
        "have to fly near them to land. Go out on the cloud and silence the heralds.",
        [k("Winter Herald", 5)],
        "Get in close quickly, because they'd rather throw ice at you from a distance.",
        "The cloud's quiet, and the skiffs are landing without a crust of ice on the sails.\n\nHaskarn says if the "
        "heralds are out, the titan's talking. I'd like to know what it's saying, and I'd like more to never find out.",
        zone=TOWN, requires_quests=["sfx_cloudbreath"]))
    A(Q("sfx_skiff_down", "Skiff Down", ORRIN, 34, 35, "Orrin's",
        "The skiff I lost last week came down on the Frozen Cloud, south of the Chainfall, and her pilot walked out. "
        "Her cargo didn't. She was carrying lamp oil and medicine from the World Tree, and if the crates are whole, "
        "they're worth more to this camp than the skiff. I can't send a crew out there with the heralds about. Go and "
        "find where she came down, and tell me what's left.",
        [explore(*SKIFF_CRASH, "Find the downed skiff on the Frozen Cloud", radius=4)],
        "She'll be frozen into the cloud by now. Look for the crates, not the hull.",
        "The crates are whole, frozen in, but whole. I'll send the sled out tonight while the heralds are "
        "quiet.\n\nThat's medicine for the infirmary for a month. Isolde's going to kiss you, and she isn't "
        "the kissing kind.",
        zone=TOWN, requires_quests=["sfx_heralds_on_the_cloud"]))

    # ============================================================================== THE CHAINFALL (35-36)
    A(Q("sfx_counting_links", "Counting Links", DURMOK, 35, 35, "Durmok's",
        "The rubbing says the chains hold only while they're sung, and the song was ours to keep. Chain-Keeper Vohrd's "
        "line has kept the chains on the Chainfall for longer than the Aetherians have kept books. If anybody alive "
        "knows how many links are left, it's him. I can't leave the furnace, and he won't leave the chains. Go west to "
        "the Chainfall, find him at the old anchor, and ask him how long we've got.",
        [explore(*ANCHOR, "Find Chain-Keeper Vohrd at the old anchor on the Chainfall")],
        "He's huge and he's grumpy, and he'll be counting. Wait till he's done before you speak.",
        "Durmok sent you? The furnace boy finally read the carving, then.\n\nI'll tell you what I'll tell him. "
        "Every link I count tonight is one fewer than I counted last winter, and the ones that are left have started "
        "to hum. Sit down, and I'll tell you what's breaking them.",
        zone=TOWN, turn_in_npc_id=VOHRD, requires_quests=["sfx_what_the_tomb_held"]))
    A(Q("sfx_hulks_at_the_anchors", "Hulks at the Anchors", VOHRD, 35, 36, "Vohrd's",
        "The Glacier Hulk comes up out of the cracks round the anchors, where the cold's leaking through. They're the "
        "titan's muscle, and they go straight for the chains. One of them pulled a link loose from the north anchor "
        "last night while I watched, and I couldn't stop it, because I'm old and it's a glacier. Every link they pull "
        "is a link I'll never get back. Go out on the Chainfall and break the hulks.",
        [k("Glacier Hulk", 6)],
        "Keep moving when they slam the ground, because the ice'll come up under you.",
        "No hulks at the anchors tonight, and no links pulled.\n\nThat's the first quiet night I've had in a "
        "month. I'll count them in the morning, and for once I think the number won't be smaller."))
    A(Q("sfx_hulk_cores", "Hulk Cores", JOE, 35, 36, "Joe's",
        "I ran a blast furnace in Gary, Indiana, for nineteen years, and I know when a furnace is starving. Coal alone "
        "won't keep this one hot enough much longer. The Kharad say the core of a Glacier Hulk is the titan's cold "
        "packed tight, and that if you bed it in the furnace's floor it burns slow and blue and twice as long. It's "
        "crazy, and Durmok swears by it. Bring me hulk cores from the Chainfall, and I'll bed them in tonight.",
        [fetch("sfq_hulk_core", 5)],
        "Pick them up with tongs or gloves, because I've lost a thumbnail finding out.",
        "Look at that blue. I bedded the first one in and the gauge didn't move for six hours.\n\nThat's "
        "more coal for the outer ring tonight. Don't tell the steward it was my idea. Let her think it was hers.",
        zone=TOWN))
    A(Q("sfx_the_chained_dead", "The Chained Dead", JOE, 35, 36, "Joe's",
        "Durmok won't talk about this, so I will. The Chainbound Kharad were the ones who sang the chains, and when the "
        "singing stopped, the cold wrapped them in the very chains they kept. They walk the Chainfall now, dragging "
        "the links behind them, and the hulks follow them like they're leading the way. Durmok can't do this, and he "
        "shouldn't have to. Go to the Chainfall and put them down, for him.",
        [k("Chainbound Kharad", 6)],
        "Don't let them get the chain round you. They don't let go.",
        "Durmok asked me where I'd sent you, and I told him.\n\nHe didn't say anything for a long time. Then he "
        "said thank you, and fed the furnace, and I left him alone. That's a big thing for him to say.",
        zone=TOWN, requires_quests=["sfx_hulk_cores"]))
    A(Q("sfx_crawlers_from_the_crack", "Crawlers from the Crack", PELL, 35, 36, "Pell's",
        "I drive a stake at the foot of the wall every morning and see how far the ice has moved by night. It's moving "
        "faster where the cracks are wide, and the widest cracks are on the Chainfall. The Chainfall Crawler comes up "
        "out of them, bigger than the ones on the Rimefields, and wherever they bore, the crack opens wider and the cold "
        "comes through. Go to the Chainfall and kill the crawlers before they open the ground any further.",
        [k("Chainfall Crawler", 6)],
        "They'll come up out of the crack, so stand back from the edge and let them come to you.",
        "The stake moved less last night than any night this month.\n\nIt's only a little, but I'll take "
        "a little. A little's the difference between the outer ring being there in spring or not.",
        zone=TOWN))
    A(Q("sfx_rime_heralds", "Rime Heralds", PELL, 35, 36, "Pell's",
        "The heralds on the cloud were bad, and the Rime Herald on the Chainfall is worse. They stand at the anchors "
        "with their staffs raised, and the old Kharad say they're calling the titan's cold up through the rock. I've "
        "watched one do it. The frost spreads out from where it stands like water spilling, and the stake I drove there "
        "was buried by morning. Go to the Chainfall and stop them calling.",
        [k("Rime Herald", 5)],
        "When the shards start circling its hands, hit it before it's thrown them.",
        "The frost's stopped spreading from the anchors. I went out and found my stake again.\n\nIt's buried "
        "to the top, but I found it. I'll drive a new one tomorrow, and I'll measure from that.",
        zone=TOWN, requires_quests=["sfx_crawlers_from_the_crack"]))
    A(Q("sfx_the_snapped_chain", "The Snapped Chain", DURMOK, 36, 36, "Durmok's",
        "Vohrd sent a runner in the night. One of the great chains tore out of its anchor on the Chainfall, and the "
        "titan's breath poured down the hole after it and froze into a river of ice under the rock. He says there's "
        "something down at the torn socket, breaking links one at a time on purpose. He calls it Linkbreaker, a servant "
        "of the titan with our shackles still on its wrists, which means my grandfathers chained it once too. Go down "
        "into the Snapped Chain and stop it, because I can't leave this fire.",
        [boss("Linkbreaker", CHAIN)],
        "It'll wrap you in the chains on its wrists, and when it's losing it'll break them over everyone.",
        "It's dead, and Vohrd's runner says the breaking's stopped.\n\nHe says something else, too. The last link "
        "it was holding is still humming, and Vohrd won't let anyone else carry it. Go and see him at the anchor. He "
        "wants you to hear it.",
        zone=TOWN, elite=True, requires_quests=["sfx_counting_links"]))
    A(Q("sfx_the_hum", "The Hum", VOHRD, 36, 36, "Vohrd's",
        "This is the last link Linkbreaker was holding, and it won't stop humming. I've kept chains my whole life, and "
        "I know the sound a chain makes under strain. This isn't that. It's a voice, and it's saying the same word over "
        "and over, and I don't know the word. Haskarn might, because he's the oldest of us and he remembers the song. "
        "Take it to him at the furnace, and ask him what it's saying.",
        [deliver("sfq_humming_link", "Take the humming link to Elder Haskarn in Kindlewatch")],
        "Carry it wrapped. It's cold enough to take your skin off if you hold it.",
        "Give it here, and let an old man listen.\n\nIt's saying Hrimthal, and that's the name "
        "the singers never said out loud. Hrimthal, the Bound Winter. It's under Vorgrun, it's awake, and it knows "
        "its own name again. That's how it'll get loose, if nobody stops it.",
        grant_items=carry("sfq_humming_link", "Humming Link", "A link of Kharad chain as long as your arm, rimed in "
                          "frost, humming a single low note that never stops."),
        turn_in_npc_id=HASKARN, requires_quests=["sfx_the_snapped_chain"]))

    # ============================================================================== VORGRUN (36-38)
    A(Q("sfx_the_doors", "The Doors", ILSABET, 36, 37, "Ilsabet's",
        "I watch Vorgrun's doors because the steward asked me to, and because somebody ought to see it when they open. "
        "They're open now, a crack, wide enough to put your arm through. The cold that comes out is worse every night, "
        "and some nights something knocks from the inside. I haven't been close since the knocking started. Go to the "
        "doors, and look through the crack, and tell me what's on the other side.",
        [explore(*DOORS, "Go up to Vorgrun's doors and look through the crack", radius=4)],
        "Don't put your arm through. I'm not joking, and I've seen what the cold does to an arm.",
        "Halls, you say, going down, with the dead standing in rows and frost on everything.\n\nAnd the knocking "
        "isn't coming from the doors. It's coming from under the floor, a long way down. That's worse, isn't it. "
        "That's much worse."))
    A(Q("sfx_breath_hardened", "Breath-Hardened", ILSABET, 36, 37, "Ilsabet's",
        "The Breath-Hardened Hulk is what a glacier hulk becomes when it's stood in the breath outside Vorgrun long "
        "enough. They're bigger, slower and harder than the ones on the Chainfall, and they stand in front of the doors "
        "like they're guarding them. I don't think they're guarding them, though. I think they're waiting for the doors "
        "to open all the way. Go out in front of Vorgrun and break them, before they get what they're waiting for.",
        [k("Breath-Hardened Hulk", 6)],
        "Hit them where the cracks are. The breath's made them hard, but it's made them brittle too.",
        "The doors are clear, and I could see them properly this morning for the first time.\n\nThe crack's "
        "wider, though. I'd swear it's wider."))
    A(Q("sfx_doorwatch", "Doorwatch", INGRID, 36, 38, "Ingrid's",
        "Ilsabet watches Vorgrun's doors for me, and she's the bravest person in this camp, and she's alone out there. "
        "The Doorwatch Stalker hunts the ground in front of the hall, and it's learned where she sits. She's had to "
        "move twice this week. I can't spare anyone from the camp to stand with her. I can spare you, if you're willing. "
        "Go out to Vorgrun and kill the stalkers that hunt her.",
        [k("Doorwatch Stalker", 6)],
        "They come out of the whiteout, so stay where you can see her, and she'll see them first.",
        "Ilsabet sent word she slept last night, sitting up, with her back to a stone.\n\nThat's the first "
        "she's slept since the knocking started. I owe you for that, and I don't owe many people anything.",
        zone=TOWN))
    A(Q("sfx_hall_dead", "Hall-Dead", HALDEN, 36, 38, "Halden's",
        "The Hall-Dead Shieldbearer came out of Vorgrun through the crack in the doors, one at a time, and they stand "
        "in the breath outside the hall in rows. They're the hall's own guard, Durmok says, older than the ones on the "
        "Steps. They're forming up, and I've stood in enough lines to know what forming up means. Something wants a "
        "guard at the door when it comes out. Go to Vorgrun and break the line.",
        [k("Hall-Dead Shieldbearer", 6)],
        "Break the end of the line first. They're slow to turn, and the end can't see the middle.",
        "The line's broken. They'll form another, but it'll take them longer.\n\nI've trained a lot of soldiers. "
        "You're the first I'd follow, and I'd rather you didn't tell the steward I said so.",
        zone=TOWN, requires_quests=["sfx_hoarfrost_stalkers"]))
    A(Q("sfx_heralds_of_the_breath", "Heralds of the Breath", PELL, 37, 38, "Pell's",
        "The Breath Herald stands at Vorgrun's doors, and when it raises its staff, the cold comes out of the crack in "
        "a wave that reaches as far as our wall. I measured it. Every time one of them speaks, my stake moves a "
        "hand's width overnight. The heralds on the cloud were the titan's voice. These are the titan's voice at the "
        "door, and they're saying the same word Haskarn heard in the link. Go to Vorgrun and stop them saying it.",
        [k("Breath Herald", 5)],
        "When it says the word, get out of the way of the wave, and hit it while it's breathing in.",
        "The stake didn't move last night.\n\nNot a hand, not a finger, not at all. I measured it three "
        "times, and then I sat down at the foot of the wall and laughed till the guard came to see if I'd gone mad.",
        zone=TOWN, requires_quests=["sfx_rime_heralds"]))
    A(Q("sfx_how_far", "How Far", PELL, 31, 32, "Pell's",
        "I'm the icewatch, which means I measure the ice. Every morning I drive a stake at the foot of the wall on the "
        "north-west side of the camp, where the ice took the outer ring, and every night I see how far it's moved. "
        "Nobody believes me when I say it's speeding up, because nobody else looks. I'd like somebody else to look. Go "
        "to my stake at the foot of the wall, and see where the ice has got to.",
        [explore(*STAKE, "Go to Pell's stake at the foot of the ice wall", zone=TOWN, radius=3)],
        "It's on the north-west side of the camp, past the last of the houses. You'll see the ice before you see the "
        "stake.",
        "You saw it, then. The ice was past my stake by the length of your foot, and I drove it this morning.\n\n"
        "That's faster than last week, and last week was faster than the week before. Now two of us know. I feel a "
        "little better and a lot worse.",
        zone=TOWN))
    A(Q("sfx_the_furnace_cant_hold", "The Furnace Can't Hold", INGRID, 38, 38, "Ingrid's",
        "Haskarn told me the name, and Pell told me the ice stopped for one night, and Ilsabet told me the knocking's "
        "coming from under the floor. I've done the sums. The furnace holds the ice back as long as the chains hold "
        "the titan, and the chains are failing, so the furnace can't hold forever. I won't move the camp. There's "
        "nowhere warmer to move it to. Take my word to Ilsabet at Vorgrun's doors: we hold, and when the doors open, "
        "somebody goes in.",
        [deliver("sfq_stewards_word", "Take the steward's word to Watcher Ilsabet Fenn at Vorgrun's doors")],
        "Tell her I'm sorry it's her who has to hear it first, and that I know she'll understand.",
        "We hold, and somebody goes in. She wrote that down herself, didn't she.\n\nThen I'll keep watching, and "
        "when the doors open all the way, I'll send for you, because I know who's going in, and it's you. You knew "
        "that already, I think.",
        grant_items=carry("sfq_stewards_word", "The Steward's Word", "A folded page in Ingrid Halvorsen's hand, "
                          "short and plain, with the camp's seal pressed into the wax."),
        zone=TOWN, turn_in_npc_id=ILSABET,
        requires_quests=["sfx_the_hum", "sfx_the_doors"]))
    A(Q("sfx_the_road_west", "The Road West", CORWIN, 36, 36, "Corwin's",
        "There's a road west from the Stonefallen down to the Veyrward March, where Aurelion's wall faces the Veyr. Their "
        "quartermaster, Halvard Grieg, buys our smoked ram for the garrison, and he's paid for a load I haven't been "
        "able to send. The runners won't go, because they say the road's full of things that came up out of the "
        "ground. You've been further than any runner. Take him the load, and tell him the Last Coal keeps its word.",
        [deliver("sfq_smoked_ram", "Take the smoked ram to Quartermaster Halvard Grieg in the March's Supply Yards")],
        "It's heavier than it looks, so carry it on your back and keep your hands free.",
        "Smoked ram from Kindlewatch, and paid for weeks ago. I'd given up on it.\n\nTell the innkeeper the wall "
        "eats tonight because of him. Then come back and talk to me, because I've got more trouble in these yards "
        "than I've got soldiers.",
        grant_items=carry("sfq_smoked_ram", "Load of Smoked Ram", "A heavy bundle of smoked ram wrapped in sacking and "
                          "tied with the Last Coal's knot."),
        zone=TOWN, turn_in_npc_id="vm_quartermaster", requires_quests=["sfx_the_doors"]))
    return out
