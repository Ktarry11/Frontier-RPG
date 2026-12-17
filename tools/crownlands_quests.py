"""
The Crownlands' quests (18-24): the Sun Road and its islands, Ardenhall, the Folly Grottoes and the Levy Vaults. Read by
tools/build_crownlands_quests.py, which holds them to every rule before anything is written. The brief is
docs/crownlands_brief.md; the writing bar is claude/quest_writing_standard.md (the giver talking, first person, five
or six sentences; a short accept beat that adds something; a turn-in that reacts and moves the story).

Kyle, 29 Nov 2026: "Houses vs Ascendancy", "A great estate", "Ascendancy forces, Garden beasts, Woken guardians",
"A great processional", and the north gate into Aurelion at the end.

THE STORY
  ARRIVAL (18-19). Down the Crown Stair from the Lenswold, or up the Sunward Causeway from the Coffer Ring. An Ardenne
    footman meets travellers at the stair's foot and sends them to Ardenhall, the one house on the Sun Road with its
    gates open.
  THE GARDENS AND THE ROAD (19-22). The houses that fled the levy left their gardens and their beasts behind; the
    meadow at Ardenhall is full of people from the broken north; the Ascendancy holds every plaza on the Sun Road and
    levies every estate, and the founders' statues have started waking under their plinths.
  THE BASTIDE (22-24). House Valcrest opened its gates and its seal to the Lord-Warden. The finale is the Levy Vaults
    under the Bastide, where Lord-Warden Ilvane Kestrane keeps the house seals that give the houses their voices in
    council. Taking them back doesn't end the Ascendancy, and it doesn't say what's killing the sky. It opens the north
    gate, because Matriarch Ardenne can walk into the council with her seal in her hand and vouch for whoever brought it.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

CL = "crownlands"
TOWN = "ardenhall"
GROTTOES = "folly_grottoes"
VAULTS = "levy_vaults"
DEEP = "founders_deep"        # the dungeon under the Founders' Isles (tools/handbuilt_founders_deep.py, 17 Dec 2026)

# ---- Ardenhall
MATRIARCH, STEWARD, ARCHIVIST, CAPTAIN, ELDER = "ad_matriarch", "ad_steward", "ad_archivist", "ad_gate_captain", \
    "ad_refugee_elder"
MENDER, GARDENER, HOUSEKEEPER, MASTER = "ad_mender", "ad_gardener", "ad_innkeeper", "ad_trainer"
# ---- out on the road and the islands
FOOTMAN, PRIEST, EDWIN, KEEPER, LINNET, CLERK = "cl_stair_footman", "cl_temple_priest", "cl_gardener", \
    "cl_monument_keeper", "cl_valcrest_maid", "cl_gate_clerk"

#: Ardenhall's skiffmaster and even the assessor give plain jobs too (29 Nov 2026)
WREN_S, PELL_W = "ad_skiffmaster", "ad_assessor"
#: the Horde envoy, who pays his own people's rep (29 Nov 2026)
ENVOY = "ad_envoy"
ENVOY_FACTIONS = {ENVOY: "sunreach_conclave"}
HUB_GIVERS = {ENVOY, MATRIARCH, STEWARD, ARCHIVIST, CAPTAIN, ELDER, MENDER, GARDENER, HOUSEKEEPER, MASTER, WREN_S, PELL_W}
#: every Aetherian giver pays the Aetherians; the mender is Earthborn and pays nobody
AETHERIAN_GIVERS = (HUB_GIVERS - {MENDER}) | {FOOTMAN, PRIEST, EDWIN, KEEPER, LINNET, CLERK}


def k(target, n, zone=CL):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=CL, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Gilded Hart": [("cwq_venison", "Gilded Venison", "A haunch off one of the estates' hunting harts, gone wild and "
                     "lean. The meadow will make it last a week.")],
    "Honeyguard Wasp": [("cwq_honeycomb", "Gilded Honeycomb", "A slab of comb from the wild hives in the Hanging "
                         "Gardens, dark gold and sticky. Honey like this cleans a wound better than most salves.")],
    "Levy Assessor": [("cwq_levy_writ", "Levy Writ", "A writ under the Ascendancy's sunburst, assessing an estate on "
                       "the Sun Road for this season's levy. The sum's been written over twice.", 0.6)],
    "Sun Road Legionary": [("cwq_altar_plate", "Temple Altar Plate", "A plate of beaten gold off the sun temple's "
                            "altar, folded double to fit in a soldier's pack.", 0.5)],
    "Bastide Inquisitor": [("cwq_seal_registry", "The Seal Registry", "A bound register of every house seal the "
                            "Lord-Warden holds, the date he took it, and which strongroom it sits in.", 0.4)],
}
STARTER_DROPS = {
    "Valcrest Household Guard": [("cwq_servants_note", "A Folded Servant's Note", "A note folded small and tucked into a guard's glove, in a careful maid's hand. It's addressed to Linnet.", 0.15)],
}
STARTER_IDS = {"cwq_servants_note": "cwx_a_note_for_linnet"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=CL, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
FOUNDER_PLINTH = (164, 158)    # the first founder's plinth, on the first of the Founders' Isles
FLED_MANOR = (30, 68)          # the manor of a house that fled, in the Hanging Gardens


def build():
    out = []
    A = out.append

    # ============================================================================== ARRIVAL (18-19)
    A(Q("cwx_loose_at_the_stair", "Loose at the Stair", FOOTMAN, 18, 19, "Footman's",
        "House Ardenne sends someone to the foot of the Crown Stair every morning, and this week it's me. The Estate "
        "Hunting Lynx belonged to the houses that fled the levy, and when the houses went, the cats got out of their "
        "kennels. They've learned that tired travellers come down that stair. I was a footman, not a huntsman, and I'd "
        "rather not learn to be one today. Clear the lynx off the Crown Stair Foot.",
        [k("Estate Hunting Lynx", 6)],
        "They're still wearing their collars, so if you hear a bell, look behind you.",
        "That's a quieter stair than I've seen in a month.\n\nYou'll want somewhere to sleep, and there's only one "
        "house on the Sun Road with its gates open. Take this to the Matriarch, and she'll see you're looked after.",
        nxt="cwx_one_open_gate"))
    A(Q("cwx_one_open_gate", "One Open Gate", FOOTMAN, 18, 19, "Footman's",
        "Every estate on the Sun Road has shut its gates since the Ascendancy took the road, every one but ours. "
        "Matriarch Corisande Ardenne opened Ardenhall to the people walking down from the broken north, and she'll open "
        "it to you. This is a note from me saying you can be trusted. Follow the Sun Road south to the Middle Plaza, "
        "then east over the bridge to the house's island, and through the gate at the far end.",
        [deliver("cwq_footmans_note", "Take Rowan's note to Matriarch Corisande Ardenne in Ardenhall")],
        "The soldiers at the plaza will stop you. Tell them you're for Ardenhall, and they'll let you pass, mostly.",
        "That's Rowan's hand, and he writes like he's still learning, because he is.\n\nWelcome to Ardenhall. My house has sat on "
        "Aurelion's council for nine hundred years, and these days it sits there without a voice, because the "
        "Lord-Warden holds our seal. I've a great deal of work and very few hands, and I'd be glad of yours.",
        grant_items=carry("cwq_footmans_note", "Rowan's Note", "A folded note in a careful, unpractised hand, vouching "
                          "for the bearer to the Matriarch of House Ardenne."),
        turn_in_npc_id=MATRIARCH, requires_quests=["cwx_loose_at_the_stair"]))

    # ============================================================================== ARDENHALL: THE GARDENS (19-21)
    A(Q("cwx_hungry_mouths", "Hungry Mouths", ELDER, 19, 20, "Elder's",
        "We walked down from Lowmere and the broken north, three hundred of us, and the Matriarch's feeding every one. "
        "Her orchard can't do it alone. The Gilded Hart ran loose from the estates when the houses fled, and there's "
        "a herd of them on the Crown Stair Foot, grown fat on the houses' lawns. Bring me venison from them, and the "
        "meadow eats meat tonight for the first time in a month.",
        [fetch("cwq_venison", 6)],
        "They charge with their heads down, so step aside and the antlers'll go past you.",
        "Gilded venison, and enough of it. The children will remember this supper.\n\nThe Matriarch says not to thank "
        "her, so we thank anyone who'll let us. You'll have a seat by our fire whenever you want one.",
        zone=TOWN))
    A(Q("cwx_blankets_for_the_plaza", "Blankets for the Plaza", ELDER, 20, 21, "Elder's",
        "Not everyone who walked down with us came in through the Matriarch's gate. Some went on to the capital to "
        "wait for the city to open, and they're still waiting at the Middle Plaza, sleeping on the stones. One of "
        "them is Mara Coyle, who walked all the way from the Shattered Reaches on her own. Take her these blankets, and "
        "tell her there's room in the meadow if she'll take it.",
        [deliver("cwq_blankets", "Take the meadow's blankets to Mara Coyle at the Middle Plaza")],
        "She's a proud woman, so give her the blankets first and the offer after.",
        "These are from Ardenhall, are they? I thought the house had forgotten us out here.\n\nI'll keep waiting a little longer. "
        "Eleven days I've sat by this fountain, and the gate has to open sometime. If it doesn't, I'll walk to the "
        "meadow. Tell the elder I said so.",
        grant_items=carry("cwq_blankets", "The Meadow's Blankets", "A bundle of grey wool blankets, mended at the "
                          "corners, tied with a strip of Ardenne green."),
        turn_in_npc_id="cl_road_pilgrim", zone=TOWN, requires_quests=["cwx_hungry_mouths"]))
    A(Q("cwx_liferoot_for_the_meadow", "Liferoot for the Meadow", MENDER, 19, 20, "Midwife's",
        "I was a midwife in Amman, and I woke up on an island with nobody to deliver. Now I've a meadow full of people "
        "who walked too far on too little, and three babies due before the season turns. Liferoot grows along the "
        "streams in the Crownlands, and steeped right it builds the blood back up. Bring me enough, and I'll keep the "
        "mothers strong.",
        [gather("herb_liferoot", 6)],
        "Take the root, and leave the leaves on the bank. They'll grow back by spring.",
        "That's enough for every mother in the meadow.\n\nAt home there'd be a hospital, and a doctor, and a bed with "
        "clean sheets. Here there's me and a tent. We'll manage, and the babies won't know any different.",
        zone=TOWN))
    A(Q("cwx_honey_for_wounds", "Honey for Wounds", MENDER, 19, 20, "Midwife's",
        "Half the people in the meadow have feet torn open from the walk, and the cuts keep going bad. My grandmother "
        "cleaned wounds with honey, and it works better than anything the still-room makes. The Honeyguard Wasp keeps "
        "wild hives all through the Hanging Gardens, west across the bridge off the Sun Road. Bring me their honeycomb, "
        "and I'll dress every foot in the meadow.",
        [fetch("cwq_honeycomb", 5)],
        "Smoke keeps them calm, if you've got any. If you haven't, run.",
        "Look at the colour of that. My grandmother would have traded a goat for it.\n\nThe feet will heal now. It's "
        "a small thing, but people who can walk can choose where to go, and that matters more than it sounds.",
        requires_quests=["cwx_liferoot_for_the_meadow"], zone=TOWN))
    A(Q("cwx_topiary_gone_wild", "Topiary Gone Wild", GARDENER, 19, 20, "Gardener's",
        "The houses that fled to the city left their gardens behind, and the gardens have stopped waiting for them. "
        "The Runaway Topiary pulled itself up out of the clipped beds and walks the Hanging Gardens like it owns them, "
        "and it attacks anyone carrying shears. I trained half the gardeners on the Sun Road, and I can't stand to see "
        "good topiary go to the bad. Cut them down in the Hanging Gardens.",
        [k("Runaway Topiary", 6)],
        "Go for the trunk. The shape's only for show, and it'll grow back if you leave the root.",
        "Cut down, and not a moment too soon.\n\nThe Matriarch's great-grandmother planted half those gardens herself, "
        "before the houses fell out with each other. It's strange to think they were all friends once, the houses, "
        "and gardened together on the same road.",
        zone=TOWN))
    A(Q("cwx_peafowl_in_the_pears", "Peafowl in the Pears", GARDENER, 19, 20, "Gardener's",
        "The Gilded Peafowl got out when the houses fled, and they've found the orchards. They strip the pear trees in "
        "an afternoon and blind anyone who chases them off with that great shining fan. Half of what this orchard "
        "bears already goes to the levy, and the other half feeds the meadow. Drive them out of the Hanging Gardens "
        "before they find their way over here.",
        [k("Gilded Peafowl", 6)],
        "Don't look at the fan when it opens. Look at its feet, and swing.",
        "That's the end of them, for this season anyway.\n\nThe pears will come ripe in a fortnight. I'll send a "
        "basket to the steward for the levy, and three to the meadow, and if anyone asks, I'll say the peafowl got "
        "two of the baskets.",
        requires_quests=["cwx_topiary_gone_wild"], zone=TOWN))
    A(Q("cwx_the_old_menagerie", "The Old Menagerie", GARDENER, 20, 21, "Gardener's",
        "Under the Hanging Gardens there are grottoes the old houses dug for their parties, follies and fountains and "
        "a room lined with shells. One of the houses kept a menagerie down there, and when they fled, they left the "
        "cages open. The Menagerie Escapee is the worst of what got out, great apes with chains still on their wrists. "
        "Go down into the Folly Grottoes and put them out of their misery.",
        [k("Menagerie Escapee", 5, zone=GROTTOES)],
        "The grotto loops round. If you're cornered, keep walking, and you'll come out where you started.",
        "It's done, then. I used to take my apprentices down there on feast days to see the fountains.\n\nThe "
        "housekeeper served the house that kept the menagerie, before she came to us. Ask her what else they left "
        "down there. She won't like being asked, but she'll tell you.",
        requires_quests=["cwx_peafowl_in_the_pears"], zone=TOWN))
    A(Q("cwx_sovereign", "Sovereign", HOUSEKEEPER, 20, 21, "Grotto",
        "Before I kept house for the Matriarch, I kept house for House Lisandre, two islands west. They kept a "
        "menagerie in the Folly Grottoes, and the jewel of it was a gilded lion they called Sovereign. When the levy "
        "came, they fled to the city in a night and left him in his den with the door open. He's still down there, "
        "in the Menagerie Grotto at the far end, and he's killed two gardeners who went looking for him. Put him "
        "down, please, for his sake as much as anyone's.",
        [boss("Sovereign", GROTTOES)],
        "He'll pin you under a paw. Don't let him get you against a wall.",
        "So Sovereign's gone, then. I fed him from my hand when he was a cub.\n\nThe Lisandres never came back for him, and "
        "they never came back for me either. The Matriarch took me in the same week. I don't say it often, but this "
        "house is a better one than the one I served.",
        requires_quests=["cwx_the_old_menagerie"], zone=TOWN, elite=True))
    A(Q("cwx_supper_for_the_temple", "Supper for the Temple", HOUSEKEEPER, 18, 19, "Housekeeper's",
        "The sun temple on its island north-east of the Crown Stair has had a priest in it for a thousand years, and "
        "she's still there, though the levy took the gold off her altar. Sun-Priest Isolde Varran won't leave the "
        "light, and she won't take charity, so I send her supper and call it an offering. Take this basket over the "
        "bridge off the Sun Road to the temple. Tell her it's for the altar.",
        [deliver("cwq_temple_basket", "Take Mirelle's basket to Sun-Priest Isolde Varran at the sun temple")],
        "If she asks, you've never heard of Ardenhall. She'll know, but she'll pretend she doesn't.",
        "An offering for the altar. Mirelle's bread, still warm.\n\nI'll set it on the altar, and I'll eat it after "
        "the evening light, which is what offerings are for, whatever the young priests think. Thank the house for "
        "me, quietly.",
        grant_items=carry("cwq_temple_basket", "Mirelle's Basket", "A covered basket of fresh bread, cheese and a jar of "
                          "orchard preserves, with an Ardenne green ribbon tucked out of sight."),
        turn_in_npc_id=PRIEST, zone=TOWN))
    A(Q("cwx_apes_in_the_gardens", "Apes in the Gardens", MASTER, 19, 20, "Master-at-Arms'",
        "I trained the house's sons with a blade for thirty years, and now I'm training refugees who've never held "
        "one. They need something real to practise against, and the Menagerie Ape will do. They got out of the "
        "grottoes with the rest of the beasts, and they've taken over the Hanging Gardens' west lawns. Clear them out, "
        "and show my students it can be done.",
        [k("Menagerie Ape", 5)],
        "They're strong, not clever. Make them swing, and step inside the swing.",
        "My students watched from the bridge, and half of them want to try it themselves now.\n\nI'll start them on "
        "the peafowl. You don't learn the sword by fighting apes, whatever you've just shown them.",
        zone=TOWN))

    # ============================================================================== ARDENHALL: THE ROAD (20-22)
    A(Q("cwx_bread_at_the_plaza", "Bread at the Plaza", MATRIARCH, 20, 21, "Matriarch's",
        "The Lord-Warden's soldiers turned back the meadow's bread cart at the Middle Plaza this morning, because the "
        "levy on bread came due and I hadn't paid it. I've paid every levy for three years, and he's started inventing "
        "new ones. The Sun Road Legionary holds every plaza from the Crown Stair to the gate. I won't have children "
        "go hungry over a tax on bread. Clear the legionaries off the Sun Road.",
        [k("Sun Road Legionary", 6)],
        "They fight in a line. Break the line, and they're just soldiers far from home.",
        "The cart came through at noon, and the bread with it.\n\nThe Lord-Warden will hear of it by tonight, and "
        "he'll send me a new levy by morning, for the soldiers you've cost him. He's welcome to. Every levy he invents is "
        "another one the council will hear about, the day we have our voice back.",
        requires_quests=["cwx_one_open_gate"], zone=TOWN))
    A(Q("cwx_halt_at_the_checkpoint", "Halt at the Checkpoint", STEWARD, 20, 21, "Steward's",
        "I keep the house's accounts, and these days that means the levy. The Checkpoint Construct stands at every "
        "bridge on the Sun Road and stops every cart until its toll's paid, and the toll goes up every week. I've "
        "counted every coin this house has paid at those bridges, and it's more than the house took in last year. "
        "Shut them down on the Sun Road, and let our carts through for once without paying twice.",
        [k("Checkpoint Construct", 5)],
        "They'll lower the barrier arm before they fight, so get under it, not round it.",
        "Our carts crossed three bridges this afternoon and paid nothing at any of them.\n\nI wrote it in the ledger "
        "as a saving, which made me smile for the first time this season. It won't last, but I'll take the smile.",
        zone=TOWN))
    A(Q("cwx_everyone_pays_twice", "Everyone Pays Twice", STEWARD, 21, 22, "Steward's",
        "Every estate on the Sun Road gets a levy writ each season, and the Levy Assessor carries them from house to "
        "house. I've started to think the writs aren't the same as the ones the council approved. If I can lay a "
        "season's writs side by side, I can show the sums have been written over. Bring me levy writs from the "
        "assessors on the Sun Road.",
        [fetch("cwq_levy_writ", 5)],
        "They'll try to burn the writs if they're losing. Don't give them the time.",
        "Look at this one, and this one. The same estate, the same season, and the sum's doubled in a different hand.\n\n"
        "That's not the council's levy. That's the Lord-Warden's, and he's been keeping the difference. The archivist "
        "will want to see these. So will the council, the day we've a voice to show them with.",
        requires_quests=["cwx_halt_at_the_checkpoint"], zone=TOWN))
    A(Q("cwx_lancers_on_the_road", "Lancers on the Road", CAPTAIN, 20, 21, "Guard-Captain's",
        "House Ardenne's guard keeps this gate, and the Ascendancy keeps everything outside it. The Road Sky Lancer "
        "rides the Sun Road from the Crown Stair to the gate, and they've started riding down anyone wearing our green, "
        "my guards included. I lost a good man on the plaza last week. Run the lancers off the Sun Road, and let my "
        "guards walk it again.",
        [k("Road Sky Lancer", 5)],
        "They'll dive from above, so wait for the dive and hit them when they land.",
        "My guards walked to the plaza and back this afternoon, in green, and nobody rode them down.\n\nThe man I lost "
        "was called Corwin. He'd have liked to see that. I'll tell his mother you did it for him, if you don't mind.",
        zone=TOWN))
    A(Q("cwx_falcons_over_the_meadow", "Falcons over the Meadow", CAPTAIN, 18, 19, "Guard-Captain's",
        "The Sunwing Falcon was the houses' hunting bird, trained to take hares off the lawns, and now it's loose it "
        "takes whatever it likes. Yesterday it took a meadow child's hen, and the day before it went for the child. "
        "The falcons roost along the Crown Stair Foot, where the houses kept their mews. Bring them down before they "
        "take anything worse than a hen.",
        [k("Sunwing Falcon", 6)],
        "They'll stoop from high up, so when the shadow goes over, look up.",
        "Not a falcon over the meadow all afternoon, and the children are out playing.\n\nThe child whose hen it was "
        "made you a drawing. It's mostly feathers. I've been told to give it to you, so here it is.",
        zone=TOWN))
    A(Q("cwx_founders_in_marble", "Founders in Marble", ARCHIVIST, 21, 22, "Archivist's",
        "Every house on the Sun Road had a founder, and every founder stands in marble on the Founders' Isles, east of "
        "the road. The keeper says they've started moving, and I want to know why. The oldest stands on the first "
        "islet, House Ardenne's own founder beside him. There's an inscription on his plinth I've only ever read in "
        "copies. Go and read it for me, and tell me exactly what it says.",
        [explore(*FOUNDER_PLINTH, "Read the inscription on the first founder's plinth")],
        "Copy it carefully. The copies I've got were made by people who wanted it to say something else.",
        "\"We built the road together, and we hold it together, or we don't hold it at all.\"\n\nThe copies leave "
        "off the last part. Nine hundred years, and nobody wanted to remember it. The founders swore to hold the road "
        "as one, and now the Ascendancy holds it for them. No wonder they're waking up.",
        zone=TOWN))
    A(Q("cwx_woken_founders", "Woken Founders", ARCHIVIST, 21, 22, "Archivist's",
        "The founders' statues are getting down off their plinths. The Woken Founder's Statue walks the Founders' Isles "
        "at night and attacks anyone who comes near, the keeper included, and he's polished them for forty years. I "
        "don't think they know who they're fighting. I think they only know the oath's been broken. Put them back to "
        "rest on the Founders' Isles before they hurt someone.",
        [k("Woken Founder's Statue", 6)],
        "They're slow and very heavy. Don't stand where they'll fall.",
        "They're still again, and the keeper's back polishing them.\n\nHe asked me if they'll wake again. I told him "
        "they will, as long as the road's held by the Ascendancy and not the houses. That's not the answer he wanted, "
        "but it's the only one I've got.",
        requires_quests=["cwx_founders_in_marble"], zone=TOWN))
    A(Q("cwx_marble_hounds", "Marble Hounds", MASTER, 21, 22, "Master-at-Arms'",
        "The founders kept marble hounds at the feet of their statues, and the hounds have woken with their masters. "
        "The Marble Hound guards the plinths on the Founders' Isles, and it doesn't care who you are. I took my best "
        "students out there yesterday, and we came back running. I'd like them to see it done properly. Clear the "
        "hounds off the Founders' Isles.",
        [k("Marble Hound", 6)],
        "They bite and hold. Hit them while they're holding on, they can't dodge then.",
        "Done properly, and my students saw every swing of it.\n\nOne of them asked me how long it takes to get that "
        "good. I told him thirty years. I don't think he liked the answer.",
        requires_quests=["cwx_apes_in_the_gardens"], zone=TOWN))

    # ============================================================================== ARDENHALL: THE BASTIDE (22-24)
    A(Q("cwx_into_the_bastide", "Into the Bastide", MATRIARCH, 22, 23, "Matriarch's",
        "House Valcrest opened its gates to the garrison and its seal to the Lord-Warden, and Lady Orsolya Valcrest "
        "thinks that buys her house safety. The Valcrest Household Guard keeps the Bastide for the Ascendancy now, in "
        "Valcrest colours, and they've started raiding the estates either side for the levy. Orsolya and I learned "
        "our letters together. Go west over the bridge off the Sun Road, and push the household guard back into the "
        "Bastide.",
        [k("Valcrest Household Guard", 7)],
        "They're house guard, not soldiers. They'll break if the fight goes badly for them.",
        "Pushed back, and the estates either side of the Bastide slept without a raid last night.\n\nThe Lord-Warden "
        "keeps the seals under the Bastide, in the strongrooms Valcrest built for its own silver. Orsolya gave him the "
        "keys. I don't know if she knew what he'd put down there.",
        requires_quests=["cwx_bread_at_the_plaza"], zone=TOWN))
    A(Q("cwx_what_valcrest_owes", "What Valcrest Owes", STEWARD, 22, 23, "Steward's",
        "The Bastide Gravity Binder holds the Bastide's gates with the weight of the Ascendancy's orders, and nothing "
        "gets in or out without their say. Every levied cart from the estates goes through those gates, and none of "
        "it comes back. I've a ledger of every coin and every basket this house has paid, and it all went into the "
        "Bastide. Break the binders' hold on the Valcrest Bastide.",
        [k("Bastide Gravity Binder", 5)],
        "They pull you in close. Let them, and hit them while they're holding on.",
        "The gates are open, for a while at least, and the steward at the Bastide's sent a message asking for terms.\n\n"
        "Not the Lady's steward, mind. Her steward's steward. Valcrest's household is frightened, and frightened "
        "households talk. The archivist will want to hear what they're saying.",
        requires_quests=["cwx_everyone_pays_twice"], zone=TOWN))
    A(Q("cwx_the_seal_registry", "The Seal Registry", ARCHIVIST, 22, 23, "Archivist's",
        "If the Lord-Warden holds the house seals, he keeps a record of them, because the Ascendancy keeps a record of "
        "everything. The Bastide Inquisitor carries the seal registry from strongroom to strongroom, checking every "
        "seal is where it should be. If I had that registry, I'd know which seals he holds and where. Find an "
        "inquisitor in the Valcrest Bastide with the registry, and bring it to me.",
        [fetch("cwq_seal_registry", 1)],
        "There's only ever one registry. If you find it, don't stop to read it there.",
        "There are eleven seals here, eleven houses with no voice in council, and the Lord-Warden speaking for every one.\n\nOurs is "
        "in the Seal Room, the north strongroom, with the rest. The Matriarch needs to see this tonight.",
        requires_quests=["cwx_woken_founders"], zone=TOWN))
    A(Q("cwx_siege_walkers", "Siege Walkers", CAPTAIN, 22, 23, "Guard-Captain's",
        "The Ascendancy's brought siege walkers into the Valcrest Bastide, great stamping constructs that throw stone. "
        "The Bastide Siege Walker could flatten Ardenhall's gate in an afternoon, and I don't think the Lord-Warden's "
        "brought them to guard his strongrooms. My guards can hold the gate against soldiers. They can't hold it "
        "against those. Bring them down inside the Bastide before they're pointed at us.",
        [k("Bastide Siege Walker", 4)],
        "Get under the legs. They can't bombard what's standing between their feet.",
        "Down, every one, and my gate's still standing.\n\nThe Matriarch asked me what I'd have done if they'd come. "
        "I told her I'd have opened the gate and let the meadow out the back. She said that's why she keeps me.",
        requires_quests=["cwx_lancers_on_the_road"], zone=TOWN))
    A(Q("cwx_the_levy_vaults", "The Levy Vaults", MATRIARCH, 23, 24, "Levy",
        "The registry says the Lord-Warden holds eleven seals in the strongrooms under the Valcrest Bastide, ours "
        "among them. Without its seal, a house can't vote in council, so the Ascendancy votes for it. Lord-Warden "
        "Ilvane Kestrane keeps them in the Seal Room himself, at the north end of the vaults. Go down the stair inside "
        "the Bastide's yard into the Levy Vaults, and take my house's seal back from him, and every other seal he's "
        "holding.",
        [boss("Lord-Warden Ilvane Kestrane", VAULTS)],
        "He'll burn the seals sooner than lose them. Don't let the fight run long.",
        "That's all eleven seals, and I never thought I'd hold ours again.\n\nThis doesn't end the Ascendancy, and it doesn't tell us "
        "what's killing the sky. But tomorrow eleven houses walk into the council with their voices back, and I'll "
        "be walking in first, and I'll be telling them who brought these out. The north gate will open for you. "
        "I'll see to it myself.",
        requires_quests=["cwx_into_the_bastide", "cwx_the_seal_registry"], zone=TOWN, elite=True))
    A(Q("cwx_turned_away_at_the_gate", "Turned Away at the Gate", ELDER, 23, 24, "Elder's",
        "The people waiting at the north gate try to get in every morning, and every morning they're driven back. The "
        "Gate Storm Caller calls lightning down on the crowd to break it up, and last week it struck a boy who was "
        "only standing there. These are people from my own island. Go down to the Gate Approach at the south end of "
        "the Sun Road, and stop the storm callers.",
        [k("Gate Storm Caller", 5)],
        "They need a clear sky to call it. Get close, and the storm's above you both.",
        "No lightning at the gate this morning, and the crowd stayed to sing instead.\n\nThe boy will live, the mender "
        "says. His mother wants to walk to the city the moment the gate opens, and I've told her she can, with our "
        "blessing. Most of us will stay. This meadow's starting to feel like home.",
        requires_quests=["cwx_blankets_for_the_plaza"], zone=TOWN))
    A(Q("cwx_the_last_checkpoint", "The Last Checkpoint", CAPTAIN, 23, 24, "Guard-Captain's",
        "The last checkpoint before Aurelion is at the north gate itself, at the south end of the Sun Road. The North "
        "Gate Sentinel and the North Gate Warden hold the plaza in front of it, and they turn back everyone the "
        "Lord-Warden hasn't approved. If the Matriarch's to walk through that gate with her seal, someone has to clear "
        "the way. Clear the Gate Approach.",
        [k("North Gate Sentinel", 6), k("North Gate Warden", 4)],
        "The wardens hold and the sentinels hit, so it's the wardens you break first.",
        "The plaza's clear, and the gate-clerk's opened his book for the first time in a year.\n\nI'll walk the "
        "Matriarch down there myself when she's ready. You'll want to be there, I'd think. You've earned the first "
        "look through.",
        requires_quests=["cwx_siege_walkers"], zone=TOWN))

    # ============================================================================== OUT ON THE ROAD AND THE ISLANDS
    A(Q("cwx_gold_off_the_altar", "Gold off the Altar", PRIEST, 20, 21, "Sun-Priest's",
        "The levy took the gold off the sun temple's altar last spring, plate by plate, a thousand years of offerings. "
        "The Sun Road Legionary who carried it off kept some for himself, I'm told, folded small in their packs. The "
        "light's still burning without it, but the altar looks naked, and the pilgrims notice. Take back what you can "
        "from the legionaries on the Sun Road.",
        [fetch("cwq_altar_plate", 4)],
        "If they've folded it, don't try to straighten it. I'll do that, gently.",
        "Folded double, every one, but it's ours. I'll beat them flat again by the evening light.\n\nThe Ascendancy "
        "levies the houses, and the houses pay. Nobody thought they'd levy the sun. I suppose nobody thought they'd "
        "need to.",
        requires_quests=["cwx_supper_for_the_temple"]))
    A(Q("cwx_hedges_and_hives", "Hedges and Hives", EDWIN, 19, 20, "Gardener's",
        "My house fled to the city when the levy came, and they left me behind with the gardens and a wage they "
        "haven't paid since. I've kept the paths open, but the Honeyguard Wasp has built hives in every hedge in the "
        "Hanging Gardens, and I can't clip a bush without being stung half to death. Knock down the wasps, and I'll "
        "have the hedges back in shape by the end of the week.",
        [k("Honeyguard Wasp", 7)],
        "They're slow when it's cold. If you can, go early, before the sun's on the hedges.",
        "I clipped the whole east walk this afternoon and got stung once, which I'll count as a victory.\n\nNobody's "
        "coming back to see it. I know that. I keep the gardens anyway, because somebody should.",
        zone=CL))
    A(Q("cwx_my_houses_hall", "My House's Hall", EDWIN, 19, 20, "Gardener's",
        "The manor house in the Hanging Gardens was my house's seat, and nobody's been inside since they fled. I can't "
        "bring myself to go in alone. There's a portrait of the old lord in the hall that I'd like to know is still "
        "hanging, and the beasts get into everything. Go up to the manor in the Hanging Gardens, north of the grotto "
        "mouth, and tell me what's left of it.",
        [explore(*FLED_MANOR, "Look at the fled house's manor in the Hanging Gardens")],
        "The door sticks. Lean on it, it isn't locked, they left in too much of a hurry.",
        "The portrait's still there, and the peafowl have been roosting on the frame.\n\nI'll go in tomorrow and clean "
        "it, now I know what I'll find. Thank you. Some things are easier to face when somebody's looked first.",
        requires_quests=["cwx_hedges_and_hives"], zone=CL))
    A(Q("cwx_plinth_wisps", "Plinth Wisps", KEEPER, 21, 22, "Keeper's",
        "I've polished the founders for forty years, and last month they started moving. The Plinth Wisp came first, "
        "little lights rising off the plinths at dusk, and now they flare at anyone who comes near the statues, me "
        "included. I've burns on both hands from my own cloth catching. Put out the wisps on the Founders' Isles, and "
        "let me finish my polishing.",
        [k("Plinth Wisp", 6)],
        "They'll burst bright before they flare, so look away when they swell.",
        "Out, every one, and I've polished three founders since you left without a burn.\n\nThe archivist up at "
        "Ardenhall says they're the founders' oaths, waking because they've been broken. I don't know about that. I "
        "only know they're quieter when the statues are clean.",
        zone=CL))
    A(Q("cwx_monument_sentinels", "Monument Sentinels", KEEPER, 21, 22, "Keeper's",
        "Each founder had sentinels at their plinth, gilded halberdiers carved to stand guard forever. The Monument "
        "Sentinel's taken that literally since it woke, and it won't let me near the founders it guards. I've let the "
        "second and third islets go dull for a month. Clear the sentinels off the Founders' Isles, and I'll get my "
        "cloths out again.",
        [k("Monument Sentinel", 6)],
        "They don't leave their post. Pull them off it, and they lose their footing.",
        "Cleared, and I've done the second islet already.\n\nForty years I've polished them, and I never once thought "
        "about what they were guarding. The archivist told me it's the oath. I'll think about that while I polish.",
        requires_quests=["cwx_plinth_wisps"], zone=CL))
    A(Q("cwx_what_the_household_fears", "What the Household Fears", LINNET, 22, 23, "Maid's",
        "I'm in service at the Bastide, and I'm not supposed to be out here. The Bastide Inquisitor moved into the "
        "Lady's own rooms last month, and they question the servants every night about who's loyal. Two of the girls "
        "have gone and haven't come back. The household's terrified, and the Lady's too frightened to stop it. Drive "
        "the inquisitors out of the Valcrest Bastide, please.",
        [k("Bastide Inquisitor", 5)],
        "They'll read you before they fight you. Don't give them anything to read.",
        "They're gone from the Lady's rooms, and the girls are sleeping in their own beds tonight.\n\nThe Lady sat with "
        "us in the kitchen last night, for the first time since I came into service. She didn't say much. I think "
        "she's starting to see what she let in.",
        zone=CL, nxt="cwx_a_letter_out"))
    A(Q("cwx_a_letter_out", "A Letter Out", LINNET, 22, 23, "Maid's",
        "The Lady gave me a letter last night, and told me to take it to Ardenhall, to the Matriarch, and to nobody "
        "else. She can't send it herself, because the garrison reads everything that leaves the Bastide. I can't take "
        "it either, because they'd miss me. Will you carry it? The Matriarch's on the manor steps at the end of the "
        "estate.",
        [deliver("cwq_valcrest_letter", "Take Lady Valcrest's letter to Matriarch Corisande Ardenne in Ardenhall")],
        "It's sealed with her own ring, not the house seal. She hasn't got the house seal any more.",
        "That's Orsolya's hand. I'd know it anywhere, we learned our letters at the same desk.\n\nShe's asking for terms. She "
        "says she'll open the Bastide's yard when the time comes, and she wants her seal back with the rest. She also "
        "says she's sorry. I believe the first part. I'll decide about the second when I see her face.",
        grant_items=carry("cwq_valcrest_letter", "Lady Valcrest's Letter", "A letter folded small and sealed with a "
                          "plain signet ring, not a house seal, addressed to Corisande in a hurried hand."),
        turn_in_npc_id=MATRIARCH, zone=CL, requires_quests=["cwx_what_the_household_fears"]))
    A(Q("cwx_the_turned_away_list", "The Turned-Away List", CLERK, 23, 24, "Gate-Clerk's",
        "I've written down everyone who came through the north gate for fifty years. Since the Ascendancy took the "
        "road, I mostly write down the people they turn away, and the list's long. There are house names on it, sons "
        "and daughters of the council, turned away at their own city's gate. Somebody at Ardenhall should see this. "
        "Take it to the house archivist, if you're going that way.",
        [deliver("cwq_turned_away_list", "Take Barnaby's list to Archivist Lucan Merriweather in Ardenhall")],
        "It's in the order they came. I never could write anything out of order, and I'm too old to start.",
        "Fifty years of a clerk's hand, and the last two of it nothing but refusals.\n\nThere are three Ardennes on "
        "this list, cousins of the Matriarch, turned away at their own city's gate. I'll put this beside the seal "
        "registry. Between them, they tell the whole story.",
        grant_items=carry("cwq_turned_away_list", "Barnaby's List", "A long ledger page of names in a neat, old clerk's "
                          "hand, each with the date and the words turned away."),
        turn_in_npc_id=ARCHIVIST, zone=CL))
    # ---- plain jobs and found items (Kyle, 29 Nov 2026: "Not everything is a story driven quest", "don't forget
    #      items that drop and start quests"): short asks from the townsfolk, and things you pick up that start
    #      something
    A(Q("cwx_lynx_on_the_landing", "Lynx on the Landing", WREN_S, 18, 19, "Skiffmaster's",
        "The house's skiffs fly from the terrace's edge, and the Estate Hunting Lynx has started stalking my "
        "passengers on the Crown Stair Foot before they ever reach the gate. Hunt a few of them down for me. I'd like "
        "my passengers to arrive with all their fingers.",
        [k("Estate Hunting Lynx", 6)],
        "Listen for the collar bells. They'll give themselves away every time.",
        "My passengers came through the gate this morning with every finger they set out with.\n\nI'll fly you "
        "anywhere the wind allows, whenever you like. Hold on to the straps.",
        zone=TOWN))
    A(Q("cwx_apes_on_the_levy_road", "Apes on the Levy Road", PELL_W, 20, 21, "Assessor's",
        "Don't look at me like that, I'm only doing my job. The Menagerie Ape keeps overturning the levy carts in the "
        "Hanging Gardens, and the Lord-Warden counts every spilled sack against this house. Thin the apes out, and "
        "I'll write down that the house paid in full. It'll be the first true thing in my book all week.",
        [k("Menagerie Ape", 5)],
        "I won't tell the Matriarch you helped me. You won't tell the Lord-Warden I asked.",
        "The carts came through upright, and I've written the house down as paid in full.\n\nI didn't ask for this "
        "post, you know. I write down what I'm told. Some days I write down what's true instead, and nobody's noticed "
        "yet.",
        zone=TOWN))
    A(Q("cwx_lancers_for_practice", "Lancers for Practice", MASTER, 21, 22, "Master-at-Arms'",
        "My students have learned the sword against apes and hounds, and now they want to learn it against soldiers. "
        "The Road Sky Lancer patrols the Sun Road, and you've seen how they fight. Bring a few down while my students "
        "watch from the plaza. They learn more from watching you than from listening to me.",
        [k("Road Sky Lancer", 5)],
        "Show them the dive, and show them what's coming after it.",
        "My students watched every pass, and one of them's started practising the sidestep in the meadow.\n\nShe's "
        "terrible at it. She'll be good in a year. That's how it goes.",
        zone=TOWN))
    A(Q("cwx_a_note_for_linnet", "A Note for Linnet", "item:cwq_servants_note", 22, 23, "Note",
        "Linnet, they took Bess and Ada for questioning and they haven't come back. If you're still slipping out at "
        "the bridge, tell somebody, anybody at all. Whoever wrote it didn't sign it. Linnet Marrick, the Valcrest maid, "
        "waits near the Bastide's bridge on the Sun Road.",
        [deliver("cwq_servants_note", "Take the note to Linnet Marrick at the Bastide's bridge")],
        "Somebody in that household trusted a guard's glove to carry this. That's how frightened they are.",
        "That's Maud's hand, from the kitchen. Bess and Ada are the girls I told you about.\n\nThey're home now, "
        "the inquisitors let them go when they left the Lady's rooms. But Maud didn't know. I'll tell her tonight, "
        "and I'll tell her who brought this out.",
        zone=CL, turn_in_npc_id=LINNET))
    A(Q("cwx_wisps_on_the_plinths", "Wisps on the Plinths", ENVOY, 21, 22, "Magister's",
        "The founders' plinths are leaking magic like cracked jars, and the Plinth Wisp gathers round the Founders' Isles to drink what spills out. Disperse them for me. I'll take my readings while the plinths are quiet.",
        [k("Plinth Wisp", 6)],
        "They're made of loose mana. Hit them, and they'll come apart in your hands.",
        "The plinths are quiet, and my readings are clean for once.\n\nThat stone was carved before my people ever crossed the sea. I'd rather the Ascendancy didn't drain it before we've learned what it knows.",
        zone=TOWN))
    A(Q("cwx_the_gravity_binders", "The Gravity Binders", ENVOY, 22, 23, "Magister's",
        "The Ascendancy's Bastide Gravity Binder holds the Valcrest Bastide's walls up by force, and it's cracking the stone it's holding. A magister knows misused power when he sees it. Bring a few of them down at the Valcrest Bastide, and I'll study the spells they leave behind.",
        [k("Bastide Gravity Binder", 5)],
        "They'll try to pull you off your feet. Keep low, and don't let go of your weapon.",
        "Their spells unwound the moment they fell, and I caught every thread.\n\nThe Aetherians are the Horde's allies now, but the Ascendancy isn't. I'd like the Conclave to understand the difference before somebody gets it wrong.",
        zone=TOWN))
    # ============================================================================== THE FOUNDERS' DEEP (21-25, 17 Dec 2026)
    A(Q("cwx_the_dig_under_the_isles", "The Dig Under the Isles", ARCHIVIST, 22, 23, "Archivist's",
        "I know why the founders woke. The Lord-Warden's people have dug a trench into the middle islet, right through "
        "the founders' crypt, and they're digging for the Founders' Charter in the apse. If he holds the Charter, he "
        "can say what the houses are owed and nobody in council can prove him wrong. The dig's run by an excavation "
        "master who keeps crypt hounds. Go down the trench and stop Excavation-Master Dorran Teague.",
        [boss("Excavation-Master Dorran Teague", DEEP)],
        "His hounds will go for whoever's keeping you on your feet. Someone has to pull them off.",
        "The dig's stopped, and the trench is full of the Lord-Warden's tools with nobody to swing them.\n\nThe "
        "Charter's still down there. I'd rather it stayed where the founders put it than came up in the wrong hands.",
        requires_quests=["cwx_woken_founders"], zone=TOWN, elite=True))
    A(Q("cwx_the_heralds_charge", "The Herald's Charge", STEWARD, 22, 23, "Steward's",
        "My grandmother used to say the founders were buried with a herald to read out their charges, and I always "
        "thought it was a story. The diggers who ran back up the trench say a herald's still reading them, in the west "
        "chapel, and that whatever he lays on you jumps from one of you to the next. I'd like it to be a story again. "
        "Go down into the Founders' Deep and silence The Bound Herald.",
        [boss("The Bound Herald", DEEP)],
        "His charge is a curse. Get it off whoever's carrying it before it moves on.",
        "Silent, after all this time. Grandmother would have wanted to hear it once, I think.\n\nI've written down "
        "what the diggers heard him say, all of it, for the house records. Some of it's about us.",
        requires_quests=["cwx_woken_founders"], zone=TOWN, elite=True))
    A(Q("cwx_lay_him_down", "Lay Him Down", MATRIARCH, 24, 25, "Matriarch's",
        "Casimir Ardenne founded this house, and he's lain under the middle islet for nine hundred years beside the "
        "Charter he signed. Now he's walking, because the Lord-Warden's diggers broke his rest. He'll take anyone "
        "who comes near the Charter for a thief, and I can't blame him for that. I won't send my own people to fight "
        "him. Go down to the apse and lay Founder Casimir Ardenne to rest.",
        [boss("Founder Casimir Ardenne", DEEP)],
        "When he calls the other founders up, they'll stand with him. Put them down first.",
        "He's at rest, and the Charter's where he left it.\n\nI went down myself afterwards and put the seal of our "
        "house on the bier. He'd have wanted it there, I think, and the Lord-Warden can dig for it if he dares.",
        requires_quests=["cwx_the_dig_under_the_isles"], zone=TOWN, elite=True))
    return out
