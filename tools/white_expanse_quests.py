"""
The White Expanse's quests (1-6): the open map, Lumen Reach and the two caves. Read by tools/build_white_expanse_quests.py,
which holds them to every rule before anything is written. The brief is claude/white_expanse_brief.md; the writing bar
is claude/quest_writing_standard.md (the giver talking, first person, five or six sentences; a short accept beat that
adds something; a turn-in that reacts and moves the story).

Kyle, 28 Nov 2026: the zone's thread is "The wellstone is failing", the town is shared by "Both houses", the feud is "A
hidden agenda": the House of the Quiet Lens knows the wellstone is failing and is hiding it, and the player finds out.
About 20 quests, 70% from the town, a few chains, a wellstone finale, Aetherian reputation from level 1.

THE STORY
  FOUND (1-2). You wake on cold stone on the Finding Terraces with the sky underneath you. Scholar Anselm of the House
    of Open Hands and Cadet Joryn find you and bring you in to Lumen Reach, where Elder Teodora takes you in and sends
    you across the green to the other house, the Quiet Lens, to be entered in their register.
  SETTLING (2-5). The Reach's ordinary troubles, which are nothing of the sort. Bede's stream is lower every week. The
    fieldwork golems have started tilling people, the Stillworks' constructs have woken on orders nobody gave them, and
    the crystal under the Glasswater Terraces is waking and walking. Things are climbing up out of the cloud at the
    Mistrim. Everyone has a reason, and every reason is the same one. The Lens-Keeper's answer is crystal-mites.
  THE WELLSTONE (5-6). Ilsabet Coe, who measures the wellstone for the Lens, has been writing the numbers down for a
    year. She can't say it, but she can tell you where the ledger is: in the gauge room of the cistern under the town,
    with the Lens's instruments. You bring it up into the light, and Teodora takes it to the green. Down in the heart the
    construct that keeps the wellstone has gone wrong with the crystal, and someone has to put it down before the
    scholars can reach the heart at all. The wellstone's root is cracked, and nobody in the Reach can mend it. Severin,
    caught out, writes the word south himself, and the Southspan's bridgewarden carries it on.

  The three peoples' piece (docs/worldtree_brief.md, "The sky's one mystery"): the heart's stone isn't Aetherian work.
  The oldest valve marks are in three hands, and only one of them is theirs. Nobody up here knows what that means.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.moonglade_quests import CYCLE

WE = "white_expanse"
LR = "lumen_reach"
CISTERN = "wellstone_cistern"
GROTTO = "shardlight_grotto"

# ---- out on the Expanse
ANSELM, JORYN, BEDE, CORIN, BRIDGEWARDEN = "we_anselm", "we_joryn", "we_bede", "we_corin", "we_bridgewarden"
# ---- Lumen Reach
TEODORA, CALLA, SEVERIN, PELL, ILSABET = "lr_teodora", "lr_calla", "lr_severin", "lr_pell", "lr_ilsabet"
HESPER, WENNA = "lr_hesper", "lr_wenna"

#: Lumen Reach's townsfolk give a few plain jobs too (29 Nov 2026)
EDDA, WREN_C, BRYN_O, MIRABEL = "lr_tf_gate_lamplighter", "lr_tf_green_mother", "lr_tf_open_hands_gardener", \
    "lr_innkeeper"
#: the Horde envoy, who pays his own people's rep (29 Nov 2026)
ENVOY = "lr_envoy"
ENVOY_FACTIONS = {ENVOY: "orgrimmar"}
HUB_GIVERS = {ENVOY, TEODORA, CALLA, SEVERIN, PELL, ILSABET, HESPER, WENNA, EDDA, WREN_C, BRYN_O, MIRABEL}
#: every Aetherian giver pays the Aetherians (Kyle: "Aetherian rep from level 1")
AETHERIAN_GIVERS = {ANSELM, JORYN, BEDE, CORIN, TEODORA, CALLA, SEVERIN, PELL, ILSABET, HESPER, WENNA, EDDA, WREN_C,
                    BRYN_O, MIRABEL}


def k(target, n, zone=WE):
    return kill(target, n, zone=zone)


def boss(target, zone):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone}


def explore(x, y, label, zone=WE, radius=4):
    return dict(type="explore", target=zone, target_x=x, target_y=y, radius=radius, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


def carry(item_id, name, desc):
    return {"on_accept": [dict(item_id=item_id, name=name, description=desc, count=1)]}


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Downy Skyhare": [("wex_q_skyhare_haunch", "Skyhare Haunch", "A lean haunch off a downy skyhare, pale and sweet. "
                       "The lodge stews them with sky-wheat and whatever's in the pot.")],
    "Wild Goldcrest": [("wex_q_earthborn_keepsake", "Earthborn Keepsake", "Something small and shiny from another "
                        "world: a ring, a button, a key on a plastic tag. A goldcrest thought it was treasure.", 0.5)],
    "Gearhound": [("wex_q_gearhound_core", "Gearhound Core", "A crystal heart in a brass cage, still ticking faintly, "
                   "as if it's listening for something.")],
    "Waking Shard": [("wex_q_resonant_splinter", "Resonant Splinter", "A sliver of waking crystal that hums when you "
                      "hold it, a little flat, like a bell with a hairline crack.")],
    "Vapour Wraith": [("wex_q_vapour_phial", "Phial of Cloud-Vapour", "A stoppered phial of the cold white mist a "
                       "wraith is made of. It beads on the glass and won't settle.", 0.6)],
    "Pump-Guardian": [("wex_q_gauge_ledger", "The Lens's Gauge Ledger", "A long ledger in a neat, careful hand: a "
                       "year of mornings, one number a day, every number lower than the last.", 0.6)],
}
STARTER_DROPS = {
    "Gearhound": [("weq_maker_plate", "A Worn Maker's Plate", "A brass plate pried off a gearhound's flank, stamped with a maker's mark and a date four hundred years old.", 0.15)],
}
STARTER_IDS = {"weq_maker_plate": "wex_a_makers_plate"}

_cyc = [11]


def R():
    """The next reward triple off the shared cycle (tools/moonglade_quests.CYCLE)."""
    r = CYCLE[_cyc[0] % len(CYCLE)]
    _cyc[0] += 1
    return list(r)


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=WE, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R())
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
FINDING = (136, 38)           # the stone on the Finding Terraces where you woke
SPILLGATE = (110, 58)         # the Spillgate's arch, where the stream comes out from under the town
SUNFOLD_SHRINE = (36, 26)     # the old shrine on Sunfold Isle


def build():
    out = []
    A = out.append

    # ============================================================================== FOUND (the Finding Terraces)
    A(Q("wex_cold_stone", "Cold Stone", ANSELM, 1, 2, "Terrace-Found",
        "Easy now, you're all right, you're just waking up. You're on the Finding Terraces at the north edge of "
        "Caelora, and that cold under your back is stone older than anyone who's ever lived on it. I'm Anselm, of the "
        "House of Open Hands, and I walk these terraces every morning because people like you keep waking up on them. "
        "The Gust Sprites have found you first, and they'll pull the buttons off your coat and the breath out of your "
        "chest if you let them. Drive them off the terraces, and then we'll see about getting you warm.",
        [k("Gust Sprite", 6)],
        "Swing at the middle of the swirl. They've got eyes in there, and they don't like being looked at.",
        "That's the last of them, and you're steadier on your feet than you were.\n\nYou're my twelfth this season. "
        "Three years ago there weren't any, and now I bring a spare cloak. Joryn's waiting by the lantern with your "
        "things, such as they are. He'll walk you in.",
        nxt=None))
    A(Q("wex_the_way_in", "The Way In", JORYN, 1, 2, "Gangway",
        "Scholar Anselm says you're to go to Lumen Reach, and I'm to make sure you get there, so here's how it goes. "
        "The path runs down off the terraces to the Reach Gate, and it's the white wall with the lamps, you can't miss "
        "it. Elder Teodora Fallowe runs the House of Open Hands, and she'll want this note, because Anselm writes down "
        "everyone he finds. I've carried eleven of these before yours and I've never once read one. I'm going to read "
        "this one the moment you're out of sight, so you might as well take it.",
        [deliver("wex_q_anselm_note", "Take Anselm's note to Elder Teodora in Lumen Reach")],
        "Follow the path downhill. If you get to the stream, you've gone too far.",
        "One of Anselm's, then. Welcome to Lumen Reach.\n\nHe's written that you woke up angry and stayed polite, "
        "which is high praise from Anselm. This house takes in everyone the terraces give us, and we teach them, and "
        "one day we let them go. There's room for you here.",
        grant_items=carry("wex_q_anselm_note", "Anselm's Note", "A folded note in a scholar's tidy hand: found on the "
                          "Finding Terraces at first light, on their feet, asking sensible questions."),
        turn_in_npc_id=TEODORA, requires_quests=["wex_cold_stone"]))

    # ============================================================================== SETTLING (Lumen Reach)
    A(Q("wex_two_houses", "Two Houses", TEODORA, 1, 2, "Register",
        "There are two houses in Lumen Reach, and I'd rather you heard about the other one from me before anybody "
        "else. The House of the Quiet Lens studies the Earthborn, politely and thoroughly, and they keep a register "
        "of every one of you, down to the shape of your hands. I don't love it, but they keep the wellstone that "
        "waters this town, and they've kept it for eight hundred years. Take this page to Lens-Keeper Severin Hale, "
        "across the green in the cold blue hall. Let him write you down, and then come back to us, and we'll start "
        "teaching you how to live up here.",
        [deliver("wex_q_register_page", "Take Teodora's page to Lens-Keeper Severin")],
        "He'll be civil. Answer what he asks, and don't let him measure you for longer than you like.",
        "Teodora's page, and in her own hand, which she does to annoy me.\n\nYou'll find the Quiet Lens is a patient "
        "house. We write things down so that nothing up here is ever forgotten, and that includes you now. Observer "
        "Pell will want a word, and so may I, from time to time.",
        grant_items=carry("wex_q_register_page", "Register Page", "A page for the Quiet Lens's register, filled in by "
                          "the House of Open Hands: one name, one date, and a note that you're under their care."),
        turn_in_npc_id=SEVERIN, zone=LR, requires_quests=["wex_the_way_in"]))
    A(Q("wex_measured", "Where You Woke", PELL, 2, 3, "Observer's",
        "I'd like to note exactly where you woke, if you'll indulge me, and I can't do that from here. Every Earthborn "
        "in the register has a place beside their name, and yours is blank, which bothers me more than it ought to. "
        "The houses think the terraces are where you arrive because they're the oldest stone on the island. I think "
        "it's because they face the sun, and I'd like to be right before Severin is. Go back to the Finding Terraces "
        "and stand on the stone where Anselm found you, by the lantern pillar, for as long as it takes to look around. "
        "Then tell me what you saw.",
        [explore(*FINDING, "Stand where you woke on the Finding Terraces")],
        "Look at the sun when you get there, and remember which side of your face it's on.",
        "East, and the sun on your left cheek. That's the eleventh in a row.\n\nYou'll forgive me if I don't tell you "
        "what I think it means yet. I've been wrong before, and the Lens-Keeper never lets me forget it. Thank you for "
        "standing still. Most of you won't.",
        zone=LR, requires_quests=["wex_two_houses"]))
    A(Q("wex_lodge_supper", "Supper at the Lodge", CALLA, 1, 2, "Lodge-Fed",
        "Every Earthborn who comes up that gangway eats as though they haven't eaten in days, and most of them "
        "haven't. The lodge feeds about thirty now, and I promised Ruth Abernethy a proper stew tonight, which I'm "
        "starting to regret. I teach your people to read our script, and they teach me the words for things like "
        "stew, which you have far too many of. The Downy Skyhares on the terraces and round the Reach Gate are fat "
        "this time of year. Bring me some haunches, and the lodge eats well.",
        [fetch("wex_q_skyhare_haunch", 6)],
        "They bolt the moment they see you. Come at them from downhill and they won't hear you coming.",
        "That's a pot's worth, and then some.\n\nRuth will pretend it's not enough and then serve seconds to "
        "everyone. Stay for supper, if you like. The Earthborn tell stories at the fire, and I'm learning more from "
        "them than I ever learned in a lecture hall.",
        zone=LR, nxt="wex_shiny_things"))
    A(Q("wex_shiny_things", "Shiny Things", CALLA, 2, 3, "Keepsake",
        "The Wild Goldcrests in the Brightfurrow have been stealing from the Earthborn, and I mean that quite "
        "literally. Anything small and shiny goes straight back to their nests: rings, buttons, a key on a little "
        "plastic tag that Mateo has been looking for since last spring. You'd think it was nothing, and it is, until "
        "you remember those are the only things your people brought with them from wherever home is. I've had three "
        "of them in tears at my desk this week. Go down the stream to the farms and take back what the goldcrests have "
        "taken.",
        [fetch("wex_q_earthborn_keepsake", 6)],
        "Don't feel too sorry for the birds. They peck, and they know exactly what they're doing.",
        "A wedding ring, two watches, and a little silver fish on a chain.\n\nI'll lay them out on the lodge table "
        "and let everyone find their own. There'll be some nobody claims, and I'll keep those safe, because one day "
        "somebody will walk up that gangway and know them.",
        zone=LR, nxt="wex_shrine_lamps"))
    A(Q("wex_shrine_lamps", "Lamps at Sunfold", CALLA, 3, 4, "Lamplit",
        "On Sunfold Isle, over the bridge north-west of the farms, there's a shrine older than the Reach. The house "
        "takes the Earthborn there to light a lamp for the people they've lost or can't find, and I've lit a good many "
        "with them. It's quiet, and it helps, which is more than I can say for most of what we do. The Sunhorn Stags "
        "have taken the isle over this season and they've charged two of my students off the path. Thin the stags out, "
        "and then go and stand at the shrine and tell me it's safe to bring people again.",
        [k("Sunhorn Stag", 6), explore(*SUNFOLD_SHRINE, "Check the shrine on Sunfold Isle is safe")],
        "Light one yourself while you're there, if you like. Nobody will ask who it's for.",
        "Then I'll take the lodge out on the next fine morning.\n\nMateo wants to light one for his mother, and Ruth "
        "for a whole classroom. I didn't know, until I came here, that a lamp could be the most useful thing I own.",
        zone=LR))

    # ---- the farms (out on the Expanse)
    A(Q("wex_goldcrests", "Goldcrests in the Wheat", BEDE, 2, 3, "Furrow",
        "My family's worked these rows since before the Reach had a wall, and I've never seen the goldcrests this "
        "bold. They're in the wheat from first light, and they've taken half the seed I put down in the spring. My "
        "grandmother used to say a farm's only as good as its scarecrow, and she'd laugh to see mine with a goldcrest "
        "sitting on its head. The Wild Goldcrests nest along the stream and down by the pond. Clear them off my "
        "fields before there's nothing left to harvest.",
        [k("Wild Goldcrest", 8)],
        "Watch your fingers. A goldcrest goes for the shiniest thing it can see, and that's usually an eye.",
        "That'll give the rows a chance, at least.\n\nThey're bold because they're hungry, and they're hungry because "
        "the wheat's thin. It's not the birds that started it. It's the water, and I don't know what to do about the "
        "water.",
        nxt="wex_fieldwork"))
    A(Q("wex_fieldwork", "The Fieldwork Golems", BEDE, 3, 4, "Tiller's",
        "The fieldwork golems have tilled these rows for three hundred years without ever needing a word from anyone. "
        "Last week one of them ploughed straight through my farmhand's leg, and it didn't stop when he screamed. "
        "Artificer Wenna says they run on the same crystal as everything else, and when the crystal's wrong, they go "
        "wrong. I named every one of them when I was a boy, which doesn't make this any easier. Put the Fieldwork "
        "Golems down, all through the Brightfurrow, before one of them kills somebody.",
        [k("Fieldwork Golem", 6)],
        "Hit them from behind. They only know how to go forward, and they're slow to turn.",
        "There, they'll lie quiet now.\n\nTobias says the one that got him had a face like it was sorry about it. "
        "That's nonsense, they haven't got faces. I'll get Wenna to look at the pieces anyway.",
        nxt="wex_low_water"))
    A(Q("wex_low_water", "Low Water", BEDE, 3, 4, "Spillgate",
        "The stream that waters these rows comes out from under the town at the Spillgate, the old arch east of the "
        "Reach Gate, and it's lower every week. It's never been this low, not in my grandmother's time and not in hers "
        "either, and she kept a mark on the bank for it. The Lens says it's a dry season, and they say it the same way "
        "every time I ask. I'm a farmer, and I know a dry season, and this isn't one. Go up to the Spillgate and look "
        "at the water coming out from under the town, and tell me I'm wrong.",
        [explore(*SPILLGATE, "Look at the water at the Spillgate")],
        "Look at the stone either side of the channel, and the wet line'll tell you where the water used to be.",
        "It's down by half, you saw it yourself, and the wet line's a hand's width above it.\n\nThe wellstone's under the town, and the "
        "Lens keeps it, and they'll tell you it's fine. Ask Ilsabet Coe, the girl who measures it every morning. Ask "
        "her when the Lens-Keeper isn't standing behind her.",
        requires_quests=["wex_fieldwork"]))

    # ---- the Fallen Arches (out on the Expanse)
    A(Q("wex_moths_in_the_mortar", "Moths in the Mortar", CORIN, 3, 4, "Mortar",
        "Every stone that falls off these arches gets a number in the Lens's catalogue before I'm allowed to move it, "
        "and they're falling faster than I can number them. The Glasswing Moths have got into the cracks and they're "
        "eating the old mortar, which has crystal in it, the way everything up here does. The Earthborn who works with "
        "me, Marcelo, wants to knock the worst of the arches down before they fall on anyone, and I'm starting to "
        "think he's right. Clear the Glasswing Moths out of the Fallen Arches. If the mortar stops crumbling, I can "
        "save some of the stone.",
        [k("Glasswing Moth", 8)],
        "Their dust stings, so breathe through your sleeve and don't open your eyes too wide.",
        "Good, the cracks have stopped weeping dust for the first time in a month.\n\nMarcelo says the arches are "
        "coming down whether the moths are there or not, and he says it in a word I've asked him not to use in front "
        "of the scholars. He's not wrong. I'll save what I can.",
        zone=WE))

    # ---- the Stillworks (from the Reach)
    A(Q("wex_waking_wrong", "Waking Wrong", WENNA, 4, 5, "Stillworks",
        "The Stillworks, over the bridge on the east side of the main island, made half the constructs that ever "
        "worked this island, and I've kept them ticking for forty years. They went to sleep there long before I was "
        "born, and last month they woke up, all of them at once, on orders nobody gave them. I know every one of "
        "them by the sound it makes, and they're making sounds I've never heard. I can't get close enough to find "
        "out why. Put down every Stillworks Sentry and Tending Orb you find over there, and give me a way in.",
        [k("Stillworks Sentry", 6), k("Tending Orb", 4)],
        "The orbs mend the sentries. Break the orbs first, or you'll be fighting the same sentry twice.",
        "It's quiet again, and I could hear the difference from here.\n\nThey weren't attacking. That's what frightens me. "
        "They were guarding something, the way they were built to, only there's nothing out there left to guard.",
        zone=LR, nxt="wex_gearhound_cores"))
    A(Q("wex_gearhound_cores", "Gearhound Cores", WENNA, 4, 5, "Gearwright's",
        "I need to see inside one of them, and the Gearhounds that run round the Stillworks' yard are the simplest "
        "things there. Every construct on this island has a crystal heart, and every heart takes its pulse from the "
        "wellstone, the way a clock takes its time from a bell. If the hearts are wrong, I want to know whether it's "
        "the hearts or the bell. My father taught me to listen to a core with a cup against my ear, and I still do it "
        "that way. Bring me Gearhound Cores, whole if you can manage it, and I'll listen.",
        [fetch("wex_q_gearhound_core", 5)],
        "Go for the joints. The core's behind the chest plate, and the plate's the strongest thing on them.",
        "Put your ear to it and listen, closer than that.\n\nThe core's fine. It's ticking exactly as it should. It's "
        "listening for the wellstone's pulse and it isn't hearing it, so it's gone back to the oldest orders it "
        "knows. The hearts aren't wrong. The bell is.",
        zone=LR))

    # ---- the crystal (from the Reach): the Lens, both faces of it
    A(Q("wex_glasswater_readings", "Glasswater Readings", ILSABET, 4, 5, "Measurer's",
        "I measure the wellstone for the Lens every morning, and I'm not supposed to talk about the numbers, so I'm "
        "going to talk about the Glasswater Terraces instead. The crystal in the ground over there has started waking up, and "
        "some of it's got up and walked, and the Lens-Keeper says that's natural. I'd like to hear it for myself. The "
        "Waking Shards on the terraces, over the south-west bridge, carry splinters that ring like a bell when you "
        "hold them. I've got a tuning fork my teacher gave me when I was nine, and it's never lied to me. Bring me "
        "Resonant Splinters, and I'll see what note they're ringing.",
        [fetch("wex_q_resonant_splinter", 6)],
        "Hold one to your ear on the way back, and tell me if it's flat to you too.",
        "They're flat, all of them, by the same amount, as if they'd been tuned to something that's gone quiet.\n\nI'm not "
        "going to write that down yet. I'm going to ask you to do one more thing first, and then I'll know whether "
        "I'm frightened for a reason.",
        zone=LR, nxt="wex_shardlight"))
    A(Q("wex_mites_are_the_cause", "The Cause, Clearly", SEVERIN, 4, 5, "Lens-Keeper's",
        "There's been some talk in the Reach about the crystal waking and the stream running low, and I'd like to "
        "settle it before the talk becomes worry. The Crystal-Mites on the Glasswater Terraces have bred far beyond "
        "their usual number this season, and they feed on the crystal in the ground, which unsettles it. That is the "
        "whole of the matter, and the Quiet Lens has recorded it carefully. My house has kept the wellstone for eight "
        "hundred years, and I'm not about to let a few insects spoil that. Clear the Crystal-Mites off the terraces, "
        "and the talk will stop on its own.",
        [k("Crystal-Mite", 10)],
        "Be thorough about it, because a half-cleared nest is worse than none, I'm told.",
        "Excellent, that should settle things.\n\nIf anyone asks, you may tell them the Lens has the matter in hand, "
        "because it does. Thank you for your help. You've been very useful, and the register will say so.",
        zone=LR, requires_quests=["wex_two_houses"]))
    A(Q("wex_shardlight", "The Shardlight Grotto", ILSABET, 5, 5, "Shardlight",
        "Under the Glasswater Terraces there's a grotto where the crystal grew in bubbles, the Shardlight Grotto, "
        "and the mites have a queen down there now. If the crystal everywhere is ringing flat, the queen's been "
        "sitting on the biggest piece of it on the island, and she'll have grown with it. I went down once, with my "
        "teacher, when I was a student, and it was the most beautiful place I've ever stood. I don't want to think "
        "about what it looks like now. Go down into the Shardlight Grotto, through the crack on the terraces' west "
        "side, and kill the Crystal Queen.",
        [boss("The Crystal Queen", GROTTO)],
        "The Crystal Queen's brood fills the low bubbles. Keep to the paths, and don't let them get behind you.",
        "Then the grotto's quiet, and I've run out of reasons not to tell you.\n\nThe queen didn't make the crystal "
        "sick. The crystal was sick first, and she fed on it. Everything I've measured this year points the same "
        "way, and it isn't the mites.",
        zone=LR, nxt="wex_what_the_lens_writes"))
    A(Q("wex_what_the_lens_writes", "What the Lens Writes Down", ILSABET, 5, 6, "Ledger-Bearer's",
        "The wellstone's failing, and it's been failing for a year. I've measured it every single morning and written "
        "the number down, and the Lens-Keeper takes the ledger and puts it somewhere I'm not allowed to go, because "
        "he says a number can frighten people. I'm frightened, and I'm the only one allowed to be. The ledger's in "
        "the gauge room of the Wellstone Cistern, under the town, down the Spillgate, with the Lens's instruments "
        "under a tarp. The Pump-Guardians down there have gone wrong too, and they've been keeping it the way they "
        "keep everything. Bring the ledger up, and give it to Elder Teodora, not to me.",
        [fetch("wex_q_gauge_ledger", 1)],
        "If Severin sees you with it before Teodora does, it'll disappear, and so will I, from the Lens.",
        "You found it. I can't take it from you, I'm sorry.\n\nTake it across the green to the House of Open Hands. "
        "Teodora will know what to do with it, and she'll do it in front of everyone, which is the only way anything "
        "changes in this town.",
        zone=LR, requires_quests=["wex_shardlight", "wex_low_water", "wex_gearhound_cores"]))

    # ============================================================================== THE WELLSTONE
    A(Q("wex_the_wellstones_warden", "The Wellstone's Warden", TEODORA, 6, 6, "Warden's Bane",
        "I read Ilsabet's ledger on the green this morning, out loud, every number, with Severin standing beside me. "
        "He didn't say a word, and he didn't need to, because the whole town could count. The wellstone's root comes "
        "down into a deep pool at the heart of the cistern, and an old construct has kept it since before either of "
        "our houses had a name. The Wellstone's Warden has gone wrong with the crystal it was made to guard, and "
        "nobody from either house can get near the heart while it stands. Go down into the Wellstone Cistern, climb the "
        "channels to the heart, and put the Warden down.",
        [boss("The Wellstone's Warden", CISTERN)],
        "It isn't wicked. It's doing its job with a cracked heart, and that makes it dangerous, not cruel.",
        "Then the heart's open, and Ilsabet and I went down to it together.\n\nThe root's cracked, right through, and "
        "nobody in the Reach can mend it. The stone it sits in isn't ours, either. The oldest valve marks down there "
        "are in three hands, and only one of them is Aetherian. Go and see Severin. He's been waiting for you since "
        "this morning.",
        zone=LR, requires_quests=["wex_what_the_lens_writes"]))
    A(Q("wex_word_to_the_south", "Word to the South", SEVERIN, 6, 6, "Southspan",
        "I hid it because a failing wellstone is a failing town, and I thought if I could keep the numbers quiet long "
        "enough, I'd find the fault and nobody would ever have to be afraid. My house has kept the wellstone for eight "
        "hundred years, and I'd sooner it had been my own heart cracking. I've written to the houses in Aurelion myself, "
        "in my own hand, with Ilsabet's ledger copied out beside it. Teodora read it before I sealed it, which I "
        "deserve. Take it down the Southspan, the great bridge off the south of the island, and give it to Bridgewarden "
        "Aldous Penn at the gatehouse. He'll see it carried south.",
        [deliver("wex_q_severins_letter", "Take Severin's letter to Bridgewarden Aldous Penn on the Southspan")],
        "Tell Penn it's from the Lens and Open Hands both. He won't believe it, and you'll enjoy his face.",
        "From the Lens and Open Hands both? I've stood on this bridge forty years and never seen those two seals on "
        "one letter.\n\nIt'll go south with the next courier, over the Southspan and into the Shattered Reaches, and "
        "from there to Aurelion. The bridge is cracked, and so's the gatehouse, but they'll both hold a while yet. "
        "When the houses open the way south, it'll be people like you they send.",
        grant_items=carry("wex_q_severins_letter", "Severin's Letter", "A letter to the houses in Aurelion, sealed with "
                          "both the round silver lens and the open gold hand, and heavier than paper ought to be."),
        turn_in_npc_id=BRIDGEWARDEN, zone=LR, requires_quests=["wex_the_wellstones_warden"]))

    # ---- the edges (from the Reach): the cadets' drillmaster, and the observer's curiosity
    A(Q("wex_edge_watch", "The Edge Watch", HESPER, 5, 6, "Edge-Watch",
        "Things are climbing up out of the cloud on the Mistrim, the ragged island over the south-east bridge, and "
        "they never used to come this high. My cadets have stood the edge watch there for five hundred years and the "
        "worst they ever saw was weather. Last week the Cloud Crawlers came over the rim at dusk and one of my best "
        "lost two fingers. I'd send the cadets back out tomorrow, but they're children, and you're not. Go to the "
        "Mistrim and throw the Cloud Crawlers and the Mist Lurkers back over the edge they came from.",
        [k("Cloud Crawler", 8), k("Mist Lurker", 4)],
        "Fight with your back to the island and never to the drop, because they'll pull.",
        "Good work, that'll give the watch a few quiet nights.\n\nThe old edge-markers on the Mistrim are three feet lower "
        "than the drawings in my yard, and the drawings are only a hundred years old. Either the drawings are wrong, "
        "or the island's going down. I know which one I'd rather.",
        zone=LR, nxt="wex_southspan_watch"))
    A(Q("wex_southspan_watch", "The Southspan Watch", HESPER, 5, 6, "Spanwatch",
        "The Southspan's the only way off this island that doesn't involve falling, and it runs south over the cloud to "
        "the Shattered Reaches. The Chasm Skitters have started nesting under its arches, and the Storm Roc Chicks have "
        "taken to the gatehouse roof, which Bridgewarden Penn takes as a personal insult. Nobody's had to fight for that bridge in my lifetime, and I'd rather not start now. I trained Penn, forty years "
        "ago, and he still salutes me, which is the only reason he asked. Clear the Chasm Skitters and the Storm Roc "
        "Chicks off the Southspan, so the courier can cross when the word goes south.",
        [k("Chasm Skitter", 6), k("Storm Roc Chick", 4)],
        "The chicks look clumsy. They aren't, and their mother isn't far off.",
        "Penn will be unbearable about it, and he'll be right to be.\n\nThat bridge has carried the north's word to "
        "Aurelion for nine hundred years. If anything ever needs to go south in a hurry, I'd like it to have a clear "
        "road.",
        zone=LR))
    A(Q("wex_cloud_vapour", "Cloud-Vapour", PELL, 6, 6, "Cloudwatcher's",
        "I've a theory about the cloud, and I'd like a sample to test it on before I put it to the Lens-Keeper. The "
        "Vapour Wraiths on the Mistrim are made of the same cold mist that lies on the cloud sea below us, only "
        "they're climbing, and they never used to climb. If the cloud's rising, the wraiths will have more water in "
        "them than they ought to, and that I can measure. I grew up on the Mistrim, and I remember when the cloud was "
        "too far down to see from the edge. Bring me Phials of Cloud-Vapour from the Vapour Wraiths, and I'll weigh "
        "them.",
        [fetch("wex_q_vapour_phial", 3)],
        "Stopper the phials quickly. The vapour wants to go home, and it's faster than it looks.",
        "Heavier than the old records say, every one of them.\n\nThe cloud isn't rising. We're sinking, slowly, the "
        "way a stone settles into a pond. I'll put it to Severin, and he'll write it down, and this time I'll make "
        "sure somebody else reads it.",
        zone=LR, requires_quests=["wex_measured"]))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("wex_moths_at_the_lamps", "Moths at the Lamps", EDDA, 2, 3, "Lamplighter's",
        "I light the twelve lamps down the gangway every dusk, and the Glasswing Moth puts half of them out again by "
        "midnight. They come up off the meadows of the White Expanse in clouds. Clear a few of them out for me, and "
        "my lamps might last the night.",
        [k("Glasswing Moth", 6)],
        "They're drawn to anything bright. Stand by a lamp and they'll come to you.",
        "Every lamp burned till dawn last night.\n\nThe children who follow me down the line were very impressed. "
        "So was I, to be honest.",
        zone=LR))
    A(Q("wex_goldcrests_in_the_beans", "Goldcrests in the Beans", WREN_C, 2, 3, "Gardener's",
        "The Wild Goldcrest has found my bean rows, and there won't be a bean left by the end of the week. They nest "
        "out on the meadows of the White Expanse and fly in at dawn. Drive them off, and I'll send you a bowl of beans "
        "when they're up.",
        [k("Wild Goldcrest", 6)],
        "They're quick, but they're greedy. Wait till they've landed to feed.",
        "Not a goldcrest in the beans this morning.\n\nMy girl's decided she wants to be a beast-hunter now, "
        "instead of an Earthborn. I'm not sure that's better.",
        zone=LR))
    A(Q("wex_mites_in_the_seed_beds", "Mites in the Seed Beds", BRYN_O, 4, 5, "Gardener's",
        "The Earthborn plant whatever's in their pockets, and I keep the beds for them. The Crystal-Mite chews the "
        "seedlings off at the root, and it's coming in from the crystal fields out on the White Expanse. Thin them "
        "out for me, and I'll show you what came up this week. Nobody knows what it is.",
        [k("Crystal-Mite", 7)],
        "They're tiny and hard as glass. Hit them square, or you'll just chip them.",
        "The seedlings are safe, and one of them's flowering.\n\nA woman from somewhere called Lima says it's a "
        "potato. It doesn't look like anything I'd eat, but she cried when she saw it.",
        zone=LR))
    A(Q("wex_boar_for_the_kitchen", "Boar for the Kitchen", MIRABEL, 4, 5, "Innkeeper's",
        "The Lantern Inn feeds anyone the terraces send us, and this week that's more than the larder can stand. The "
        "Glassback Boar roots in the crystal scrub out on the White Expanse, and there's good meat under that glassy "
        "hide. Bring a few down, and supper's on the house.",
        [k("Glassback Boar", 6)],
        "Mind the back. The crystal on it's sharp enough to cut your hand open.",
        "That'll feed the inn for a week.\n\nThere's a bed made up for you whenever you want it, and the lamp in "
        "the window never goes out.",
        zone=LR))
    A(Q("wex_a_makers_plate", "A Maker's Plate", "item:weq_maker_plate", 5, 6, "Maker's",
        "Made at the Stillworks, by order of the Measurers, for the keeping of the fields. Return to the Artificers' "
        "Hall if found. The plate's stamped with a maker's mark four hundred years old, and Artificer Wenna Quill in "
        "Lumen Reach would know whose it is.",
        [deliver("weq_maker_plate", "Take the maker's plate to Artificer Wenna Quill in Lumen Reach")],
        "Somebody made these things to last, and they've lasted.",
        "That's a Stillworks mark, and I know the maker. She trained my teacher's teacher.\n\nShe built them to "
        "tend the fields, and they still think they're tending them. I'll hang this on the workshop wall, and I'll "
        "think about her every time I fix one.",
        zone=WE, turn_in_npc_id=WENNA))
    A(Q("wex_meat_for_the_envoy", "Meat for the Envoy's Fire", ENVOY, 3, 4, "Envoy's",
        "The houses have fed me boiled leaves for a month, and I've had enough of it. The Sunhorn Stag runs on Sunfold Isle out on the White Expanse, and an orc can live a week on one of them. Bring a few down, and we'll eat like the Horde tonight.",
        [k("Sunhorn Stag", 6)],
        "Go for the legs. They're quick, but they don't turn well.",
        "Now that's a proper supper.\n\nThe scholars came over to watch me cook it, and one of them asked for the recipe. I told her it's fire and meat, and she wrote that down.",
        zone=LR))
    A(Q("wex_testing_the_sentries", "Testing the Sentries", ENVOY, 4, 5, "Envoy's",
        "The Warchief wants to know what the sky folk can build, and the houses won't let me near their workshops. The Stillworks Sentry still guards the old Stillworks out on the White Expanse, and nobody'll miss a few of them. Break some for me, and tell me how they fight.",
        [k("Stillworks Sentry", 6)],
        "Watch how they move before you hit them. That's what I'll be writing home about.",
        "Slow to start and hard to stop, you say? That's useful to know.\n\nThe houses are on our side now, and I'm glad of it. I'd still like Orgrimmar to know how hard their old guards hit.",
        zone=LR))
    return out
