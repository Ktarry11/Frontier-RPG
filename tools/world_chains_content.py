"""
World chains: the writing. Built and checked by tools/build_world_chains.py (read its docstring for the bar).

CHAINS[chain_id] = dict(
    people  = [(npc_id, name, zone, x or subzone, y or None, race, gender, variant, greeting), ...],
    items   = {item_id: (name, description)},             # things a giver hands over for a deliver step
    fights  = {fight_id: dict(zone, sub= or near=(x, y), level, scales, waves, intro, between, won, where)},
    quests  = [dict(id, title, giver, turn_in, zone, level, desc, objectives, accept, done,
                    topics={tid: T(label, response)}, requires=[quest ids], grant=[item ids],
                    rewards=[(slot, kind, type, identity), ...], prefix="Reward Name Prefix")],
)
Objectives: dialogue {"type", "topics", "label"}; kill {"type", "target", "alt_targets"?, "count", "zone", "label"};
explore {"type", "target": zone, "sub": subzone or "near_npc" or "target_x"/"target_y", "radius", "count", "label"};
fight {"type", "target": fight id, "count", "label"}; deliver {"type", "target": item id, "count", "label"}.

Standing rules held here: no escorts; nothing in the world moves when a quest ends; no hidden places, sellers or doors
are named or hinted; the lore embargoes (the Gnawers, the chasm, the Lumen, the Undercroft, the sky's one mystery, the
player's wish) are never touched; Earth comes up more the higher the zone, and almost never in the starting lands.
"""


def T(label, response):
    return (label, response)


CHAINS = {}

# =====================================================================================================================
# WHO PAID THE KOLKAR (10-15): Razor Hill -> Ratchet -> the Northern Barrens -> the Echo Isles -> Razor Hill.
# Opens once Warlord Krellian is dead. His war chest was paid in Ratchet silver under a Southsea quartermaster's chop;
# the Southsea have been selling muskets to the Kolkar on both sides of the river, and they were paid for the guns with
# Darkspear spirit masks that Zalazane's carvers stole off the isles and sold through Ratchet's back market. The chain
# ends with one of those masks going home to Tal'rashi in Razor Hill, whose family carved it.
# =====================================================================================================================
CHAINS["who_paid_the_kolkar"] = dict(
    people=[
        ("wc_tobble_grubwhistle", "Tally-Boss Tobble Grubwhistle", "Razor Hill", 46, 39, "goblin", "male", 4,
         "Kravel makes the deals and I count what they cost. Lately the counting has been very depressing."),
        ("wc_pindle_saltcask", "Harbour Clerk Pindle Saltcask", "Ratchet", 10, 32, "goblin", "male", 3,
         "Every crate through this harbour gets a line in my book, and the crates that don't are the interesting ones."),
        ("wc_ozji_maskkeeper", "Mask-Keeper Ozji", "Echo Isles", 118, 58, "troll", "female", 2,
         "Every mask on dis island has a family and a name, mon. I keep dem both, because somebody has to remember."),
    ],
    items={
        "wc_krellian_purse": ("Krellian's War Purse", "A heavy leather purse from Warlord Krellian's tent, full of Ratchet "
                              "silver. A Southsea quartermaster's chop is pressed into the wax on its strings."),
        "wc_tal_mask": ("Spirit Mask of the Shadowtusk Line", "A Darkspear spirit mask carved from driftwood and painted "
                        "with lime and ochre. Four tusks are cut into the brow, and the paint is worn smooth where "
                        "hands have held it."),
    },
    fights={
        "wc_kolkar_landing": dict(
            zone="Northern Barrens", sub="Merchant Coast", level=15, scales=False,
            waves=[["Southsea Brigand", "Southsea Brigand"],
                   ["Southsea Cannoneer", "Southsea Brigand"],
                   ["Kolkar Raider", "Southsea Cannoneer", "Southsea Brigand"]],
            intro=("A longboat grinds onto the sand of the Merchant Coast after dark, and Southsea hands start rolling crates "
                   "up the beach by lantern light. Musket stocks stick out of the straw in the open ones. They see you a "
                   "moment after you see them."),
            between=["The brigands fall back behind the crates and a cannoneer drags a swivel gun round to face the dunes. "
                     "Somebody on the boat is shouting at them to hurry.",
                     "Hooves on the dunes: the Kolkar have come down to collect their guns, right on time, and they don't "
                     "like what they find on the beach."],
            won=("The beach is quiet again, the longboat drifting off empty on the tide. Among the musket crates is a smaller "
                 "one, packed in oilcloth, and inside it are Darkspear spirit masks, a dozen of them, wrapped one by one "
                 "like something precious."),
            where="the Southsea landing on the Merchant Coast"),
    },
    quests=[
        dict(id="wc_kolkar_purse", title="Paid in Ratchet Silver", giver="wc_tobble_grubwhistle",
             turn_in="ratchet_customs_officer", zone="Razor Hill", level=11, requires=["razorhill_warlord_krellian"],
             grant=["wc_krellian_purse"],
             desc=("Kravel Coinsnatch had Warlord Krellian's tent turned out the morning after the centaur broke, looking for "
                   "anything worth selling. What he found has spoiled his good mood. Krellian's war chest was paid in Ratchet "
                   "silver, minted on the coast, and the purse is sealed with a Southsea quartermaster's chop. Somebody has been "
                   "paying the Kolkar to bleed the western road, and Kravel wants to know who. His tally-boss Tobble wants you to take the purse to Customs Officer "
                   "Prynn in Ratchet, who knows every chop on that coast."),
             objectives=[{"type": "deliver", "target": "wc_krellian_purse", "count": 1,
                          "label": "Take Krellian's war purse to Customs Officer Prynn in Ratchet"}],
             accept=("You spent a season killing Kravel's problem, and it turns out somebody was paying the problem to exist. "
                     "Kravel says that's not a war, that's a competitor. Take this to Prynn in Ratchet. The road east through the Barrens "
                     "runs straight to the coast, and Prynn can read a Southsea chop the way I read a ledger. Kravel would go himself, but he gets seasick on a road."),
             done=("Krellian's purse, is it? Well, look at that chop. That's not some deckhand's mark, that's a quartermaster's, "
                   "the kind that signs for whole cargoes. I know exactly whose, and I've been trying to hang something on him for "
                   "a year.")),
        dict(id="wc_kolkar_hessle", title="A Quartermaster Called Hessle", giver="ratchet_customs_officer",
             turn_in="ratchet_customs_officer", zone="Ratchet", level=12,
             desc=("The chop on Krellian's purse belongs to Hessle, quartermaster of a Southsea crew that anchors off the "
                   "Merchant Coast. Customs Officer Prynn has suspected him of running guns for a year and never caught a crate. "
                   "Now there's a purse of Ratchet silver tying him to a centaur warlord. Prynn has worked out more than he's "
                   "written down, and he'd rather say it out loud to somebody who'll do something. Hear what he knows."),
             objectives=[{"type": "dialogue", "topics": ["hessle", "the_guns", "the_payment"],
                          "label": "Hear what Customs Officer Prynn knows about Hessle"}],
             topics={
                 "hessle": T(
                     "Who is Hessle?",
                     "Quartermaster on the Gull's Debt, a Southsea brig that's been anchoring off the Merchant Coast for two "
                     "seasons. He never comes into Ratchet himself, and his crew pay their harbour fees in good coin, so I can't "
                     "touch him. He signs for every cargo that ship carries with that chop. Now his chop is on a dead warlord's "
                     "money."),
                 "the_guns": T(
                     "What's he selling?",
                     "Muskets, old Kul Tiran stock, and powder to feed them. The Kolkar raiding Durotar's western road had "
                     "guns this year, and so do the Kolkar round Mor'shan, and centaur don't make guns. One seller, two sides of "
                     "the river, and every caravan that burns is a caravan that isn't buying from Ratchet. Gazlowe isn't happy."),
                 "the_payment": T(
                     "How do centaur pay for guns?",
                     "That's the part that's kept me up, and I think I've finally got it. Centaur don't have coin worth taking. "
                     "What they had this year, according to the fences in the back market, was Darkspear spirit masks, crates "
                     "of them, sold on in Ratchet to collectors with more money than sense. The trolls didn't sell those masks. "
                     "Somebody stole them."),
             },
             accept=("Sit down and keep your voice low, there are ears on this dock that drink with Southsea crews. I'll tell "
                     "you what I know. Then you can tell me what you're going to do about it."),
             done=("I've a harbour clerk, Pindle, who keeps a book on the crates that land on the coast without passing my "
                   "office. He's been watching the Merchant Coast for me. Go and see him. He'll know when the next landing is.")),
        dict(id="wc_kolkar_muskets", title="Muskets on the Plains", giver="wc_pindle_saltcask", turn_in="wc_pindle_saltcask",
             zone="Northern Barrens", level=14,
             desc=("Harbour Clerk Pindle keeps a book of every crate that lands on the Merchant Coast without passing Customs, "
                   "and Hessle's name is all over it. He needs proof the guns are reaching the Kolkar round Mor'shan before "
                   "Prynn can move. The centaur at the Mor'shan base camp have been carrying muskets since spring. Thin them out, "
                   "and look over the cove on the Merchant Coast where the Southsea longboats come in. Then come back and tell "
                   "Pindle what you saw."),
             objectives=[{"type": "kill", "target": "Kolkar Raider", "alt_targets": ["Kolkar Scoutrider", "Kolkar Warbrand"],
                          "count": 8, "zone": "Northern Barrens",
                          "label": "Kill musket-armed Kolkar at the Mor'shan base camp"},
                         {"type": "explore", "target": "Northern Barrens", "sub": "Merchant Coast", "radius": 8,
                          "count": 1, "label": "Look over the Southsea landing cove on the Merchant Coast"}],
             accept=("Mor'shan's north and west of the coast road, and the centaur there have muskets they never paid Ratchet "
                     "for. Thin them out. Then go and have a look at the cove on the Merchant Coast, quietly, and count the "
                     "boat marks on the sand."),
             done=("Kul Tiran musket balls, out of Kolkar pouches, and fresh keel marks on the sand at the cove. That's enough "
                   "for my book. My book says the Gull's Debt is due to land again tonight, and I'd very much like somebody to be "
                   "on that beach when it does.")),
        dict(id="wc_kolkar_landing", title="The Night Landing", giver="wc_pindle_saltcask", turn_in="wc_ozji_maskkeeper",
             zone="Northern Barrens", level=15,
             desc=("The Gull's Debt lands on the Merchant Coast tonight, and the Kolkar are coming down off the plains to collect "
                   "their guns. Harbour Clerk Pindle wants the cargo, the crew run off and the buyers turned back, all in one "
                   "night. Whatever the Kolkar paid with should be on that beach too. If it's what Prynn thinks it is, it belongs "
                   "on the Echo Isles, with whoever keeps the Darkspear masks. Pindle will send word ahead to the isles."),
             objectives=[{"type": "fight", "target": "wc_kolkar_landing", "count": 1,
                          "label": "Break up the Southsea landing on the Merchant Coast"}],
             accept=("Get there before the moon's up. If there's a crate on that beach that isn't guns, don't sell it, don't "
                     "open it twice, just take it to the isles. Prynn's right about the masks, I'd bet my book on it."),
             done=("Dese are ours. Oh, dese are ours, every one, and I thought half of dem burned. Zalazane's carvers took dem "
                   "out of da shrines when da hex came, and we never knew where dey went. Sold, for guns. Sit down, mon, please. "
                   "I need to look at each one.")),
        dict(id="wc_kolkar_masks", title="What the Guns Were Bought With", giver="wc_ozji_maskkeeper",
             turn_in="wc_ozji_maskkeeper", zone="Echo Isles", level=15,
             desc=("The crate from the Merchant Coast held a dozen Darkspear spirit masks, taken out of the island shrines by "
                   "Zalazane's carvers when the hex came and sold to the Kolkar's gun-runner through Ratchet. Mask-Keeper Ozji "
                   "keeps every family's mask on the isles, and the names that go with them. She's been turning them over one by "
                   "one, and she's stopped at one in particular. She hasn't eaten since the crate came. Ask her what these masks are."),
             objectives=[{"type": "dialogue", "topics": ["the_masks", "the_carvers", "the_shadowtusk_mask"],
                          "label": "Ask Mask-Keeper Ozji about the recovered masks"}],
             topics={
                 "the_masks": T(
                     "What are these masks?",
                     "Spirit masks, mon, one for every family on da isles, carved by da first of dat line and handed down. Dey "
                     "hang in da shrines and come out for births and burials. A family without its mask can't call its dead "
                     "home proper. Dese twelve families been doin' without for years."),
                 "the_carvers": T(
                     "How did they end up with the Kolkar?",
                     "Zalazane's fetish-carvers stripped da shrines when he turned, and we thought dey burned da masks to "
                     "feed his hex, but dey didn't do dat. Dey sold dem to a goblin in Ratchet for whatever dey wanted, and da goblin sold "
                     "dem on to da Southsea, and da Southsea took dem from da centaur for guns. Dat's a long way for a mask to "
                     "go, and none of it by its own choice. Every hand it passed through got paid but ours."),
                 "the_shadowtusk_mask": T(
                     "Why did you stop at that one?",
                     "Four tusks on da brow, see? Dat's da Shadowtusk line, and dere's only one of dem left dat I know of. He "
                     "crossed to da mainland before da camp was built and never came back, because his leg went bad on da "
                     "crossing. Tal'rashi, in Razor Hill. Dis is his grandmother's mask."),
             },
             accept=("Sit wit' me, mon. I'll tell you what you carried, and who it belongs to."),
             done=("Da other eleven go back to dere shrines tonight, and dere families will come to see dem. Dis one goes "
                   "farther. Tal'rashi hasn't seen his grandmother's face since he was a boy, and he can't make da crossing "
                   "himself.")),
        dict(id="wc_kolkar_home", title="The Shadowtusk Line", giver="wc_ozji_maskkeeper", turn_in="razorhill_troll_refugee",
             zone="Echo Isles", level=15, grant=["wc_tal_mask"],
             desc=("Of the twelve masks recovered from the Southsea landing, one belongs to the Shadowtusk line, and the last of "
                   "that line is Tal'rashi, in Razor Hill. He crossed to the mainland before the Darkspear camp was built, and an "
                   "old injury from the crossing means he can't come back. He's carried the guilt of that for years. Mask-Keeper "
                   "Ozji has wrapped his grandmother's mask in clean cloth for the journey. Take it home to him."),
             objectives=[{"type": "deliver", "target": "wc_tal_mask", "count": 1,
                          "label": "Take the Shadowtusk mask to Tal'rashi in Razor Hill"}],
             accept=("Carry it face up, mon, and don't let nobody wear it. Tell him da Shadowtusk shrine still stands on da "
                     "south shore, and his place in it waits for whenever his leg allows."),
             done=("Dat's my grandmother's face, mon, dat's her. I watched her paint dat brow when I was small enough to sit in her lap. "
                   "I been tellin' myself for years I left dem all behind, and now she's come across da water to me instead. "
                   "Sit wit' me a while, mon. I ain't got words yet, and I don't want to be alone wit' her the first time."),
             rewards=[("hands", "armor", "leather", "agility"), ("waist", "armor", "mail", "healer"),
                      ("wrist", "armor", "cloth", "caster")],
             prefix="Shadowtusk"),
    ],
)
