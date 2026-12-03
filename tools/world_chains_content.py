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

# =====================================================================================================================
# PORTER FORTY-ONE (34-37): Kael's Bastion -> Tarren Mill -> Hammerfall -> Boulderfist Hall -> Kael's Bastion.
# The Codex carries its crystal up the Frostward Descent to Tarren Mill on the backs of hired porters, and writes every
# porter down by number, never by name. Porter Forty-One hasn't come back, and neither have three crates. He's Davie
# Rennie, a Glasgow postman, and Tarren Mill's caravan master is the only one who ever asked his name; the Syndicate at
# Gavin's Naze robbed him on the road and sold the crates to the Boulderfist, and he got as far as Hammerfall's
# infirmary on a broken ankle. The chain ends with the Codex-Master writing a name in the index for the first time.
# (Nothing here explains the Underdark; the crystal is only cargo.)
# =====================================================================================================================
CHAINS["porter_forty_one"] = dict(
    people=[
        ("wc_aelira_sunwhisper", "Shipping-Clerk Aelira Sunwhisper", "Kael's Bastion", 66, 72, "blood_elf", "female", 3,
         "Every crate that leaves the Bastion has a number, a weight and a porter. I'm the one who has to make them agree."),
        ("wc_davie_rennie", "Davie Rennie", "Hammerfall", 27, 32, "human", "male", 6,
         "Aye, it's broken, the ankle. The orc with the bonesaw says I'll walk on it by spring. I'm choosing to believe him."),
    ],
    items={
        "wc_aelira_letter": ("Shipping-Clerk's Inquiry", "A letter in a narrow, careful Thalassian hand, translated "
                             "underneath into plain Common. It asks after porter forty-one and three missing crates."),
        "wc_davie_tally": ("Davie's Tally Book", "A postman's pocket book, the cover soft with wear. Every crate Davie "
                           "ever carried for the Codex is in it, by date and weight, and the last three are underlined."),
    },
    fights={
        "wc_porter_hall": dict(
            zone="Arathi Central", sub="Boulderfist Hall", level=36, scales=False,
            waves=[["Boulderfist Mauler", "Boulderfist Mauler"],
                   ["Boulderfist Shaman", "Boulderfist Mauler"],
                   ["Boulderfist Mauler", "Boulderfist Shaman", "Boulderfist Mauler"]],
            intro=("Davie's three crates are where he said they'd be, stacked in the lee of Boulderfist Hall, lids off. A "
                   "shaman is holding a shard of Underdark crystal up to the light and grinning at it. The ogres round the "
                   "crates turn as one when you come over the rise."),
            between=["The shaman barks something and the maulers spread out round the crates, as if they've learned exactly "
                     "what the crystal is worth.",
                     "More of them come out of the hall, dragging clubs. One of them has a Codex shipping tag tied round its "
                     "wrist like a bracelet."],
            won=("The ogres are down and the crates are still there, two of them full and the third half empty. Each one has "
                 "the Codex's stencil on the side and a number in chalk underneath, in a postman's tidy hand."),
            where="the crates in the lee of Boulderfist Hall"),
    },
    quests=[
        dict(id="wc_porter_number", title="Number Forty-One", giver="wc_aelira_sunwhisper", turn_in="wc_aelira_sunwhisper",
             zone="Kael's Bastion", level=34,
             desc=("The Crimson Codex sells crystal to the surface, and it goes up the Frostward Descent to Tarren Mill on the "
                   "backs of hired porters. Shipping-Clerk Aelira Sunwhisper keeps the manifests. One of her porters, number "
                   "forty-one, left with three crates a month ago and never signed in at the top. The Codex writes its porters "
                   "down by number, and Aelira has just realised she doesn't know his name. Ask her about him."),
             objectives=[{"type": "dialogue", "topics": ["the_porter", "the_route", "the_numbers"],
                          "label": "Ask Shipping-Clerk Aelira about porter forty-one"}],
             topics={
                 "the_porter": T(
                     "Who is porter forty-one?",
                     "An Earthborn, a broad man with a careful way of stacking crates, who's carried for us for nearly a year "
                     "without a single loss. He signed in at the bottom of the Descent with three crates on the ninth, and he "
                     "never signed in at the top. I've his number and his weights and every date he worked. I haven't got his "
                     "name, and I've been sitting here for an hour trying to remember if he ever told me."),
                 "the_route": T(
                     "What's the porters' route?",
                     "Up the Frostward Descent on foot, through the ice, and out at the cave mouth above Gavin's Naze. Then "
                     "down the Alterac road to Tarren Mill, where the caravan master takes the crates and pays the porter. The "
                     "road past the Naze is Syndicate country. Porters go in pairs as a rule, but forty-one always went alone "
                     "because he was quicker."),
                 "the_numbers": T(
                     "Why does the Codex use numbers?",
                     "Because a number never changes, and a name can be misspelled, the Codex-Master says, and because the "
                     "index was built for things, not people. We number the porters the way we number the crates. It made sense "
                     "on paper. It makes a good deal less sense when one of them goes missing and you can't tell anyone who "
                     "you're looking for."),
             },
             accept=("Sit down, please. I need to say this to somebody who isn't a ledger, and you'll do very well."),
             done=("Ovid Thane, the caravan master at Tarren Mill, pays the porters at the top of the road. He'll have spoken "
                   "to forty-one more than any of us ever did. I've written to him, and I'd like you to carry it. Forgive me, "
                   "I'm not used to asking for people.")),
        dict(id="wc_porter_letter", title="An Inquiry to Tarren Mill", giver="wc_aelira_sunwhisper",
             turn_in="hbe_mill_caravan_master", zone="Kael's Bastion", level=34, grant=["wc_aelira_letter"],
             desc=("Aelira has written to Ovid Thane, the caravan master at Tarren Mill, who takes the Codex's crates at the top "
                   "of the porters' road and pays the men who carry them. If anybody above ground knows porter forty-one's name, "
                   "it's Ovid. The way out is the long climb up the Frostward Descent and down past Gavin's Naze to the Mill. "
                   "Carry her letter up. Keep an eye on the Naze road on the way, since that's where forty-one would have gone "
                   "missing."),
             objectives=[{"type": "deliver", "target": "wc_aelira_letter", "count": 1,
                          "label": "Carry Aelira's letter to Caravan Master Ovid Thane in Tarren Mill"}],
             accept=("Up the Descent, out at the Naze, down the road to the Mill. Hand it to Ovid himself, please, not the "
                     "gate. I've asked him a question I should have asked a year ago."),
             done=("Forty-one, the letter calls him? You mean Davie, Davie Rennie, from Glasgow, a postman before all this, and the only porter who "
                   "ever asked after my wife. Is that really what they call him down there? Sit down, I've a few things to "
                   "say about that.")),
        dict(id="wc_porter_davie", title="Davie Rennie, From Glasgow", giver="hbe_mill_caravan_master",
             turn_in="wc_davie_rennie", zone="Tarren Mill", level=35,
             desc=("Porter forty-one has a name. Caravan Master Ovid Thane at Tarren Mill knows him as Davie Rennie, a postman "
                   "from Glasgow who carried for the Codex for a year and always stopped to talk. Ovid hasn't seen him since the "
                   "ninth either, but he's heard things on the road that the Codex never would. Carters talk, and Ovid listens. Ask him "
                   "what he knows, and where Davie might have got to."),
             objectives=[{"type": "dialogue", "topics": ["davie", "the_naze", "hammerfall"],
                          "label": "Ask Caravan Master Ovid Thane about Davie"}],
             topics={
                 "davie": T(
                     "What's Davie like?",
                     "Steady, cheerful and stubborn as a mule, newcomer. He told me he'd carried post up the tenement stairs of "
                     "Govan for twenty years, and a cave was just a longer close with worse lighting. He knew every carter on this "
                     "road by name, and their children's names. You don't forget a man like that, unless you write him down as a "
                     "number."),
                 "the_naze": T(
                     "What happened on the Naze road?",
                     "The Syndicate at Gavin's Naze have been taxing the road again, my carters say, and three weeks back they "
                     "were boasting about crates of glowing glass they'd sold east, over the wall. Glowing glass is Codex "
                     "crystal. They wouldn't have taken Davie's crates without a fight. He'd have given them one."),
                 "hammerfall": T(
                     "Where would Davie have gone?",
                     "East, after his crates, if I know him, over Thoradin's Wall and into the Highlands, because he'd never "
                     "come back to the Codex empty-handed. A Hammerfall rider through here last week said their infirmary had "
                     "taken in an Earthborn with a broken ankle, found on the Refuge Road, who wouldn't stop talking about "
                     "boxes. That's Davie, I'd put money on it. Go and see, and tell him Ovid says hello."),
             },
             accept=("Sit, newcomer, and have a cup. Forty-one, I ask you. The man's got a name, and I'll tell you all of it."),
             done=("Ovid sent you? Oh, thank God, somebody's finally come. Aye, I'm Davie, forty-one to the elves. Pull up that "
                   "stool, pal. I've been lying here a fortnight wondering if anybody down there had even noticed.")),
        dict(id="wc_porter_crates", title="Three Crates in the Highlands", giver="wc_davie_rennie", turn_in="wc_davie_rennie",
             zone="Arathi Central", level=36,
             desc=("Davie Rennie got as far as Hammerfall on a broken ankle, after the Syndicate at Gavin's Naze beat him and "
                   "took his three crates. He followed them east anyway, over Thoradin's Wall, and watched the Syndicate sell them "
                   "to the Boulderfist ogres for a sack of silver. Then the ogres saw him. The crates are stacked outside "
                   "Boulderfist Hall, and the ogres' shamans have started cracking them open. Davie can't walk. He'd like you to "
                   "finish his delivery."),
             objectives=[{"type": "fight", "target": "wc_porter_hall", "count": 1,
                          "label": "Take Davie's crates back from the Boulderfist outside their hall"}],
             accept=("North of here, the big ugly hall, you can't miss it, there's ogres. Three crates, stencilled, my chalk on "
                     "the side. Twenty years I never lost a parcel, pal, and I'm not starting now on account of a wee ankle."),
             done=("Two full and one half empty? Och, that's not bad at all. I'll write the shortfall in the book, honest, so "
                   "nobody down there thinks I helped myself. Here, take the book back down with you. I want them to see I "
                   "kept count the whole way.")),
        dict(id="wc_porter_name", title="A Name in the Index", giver="wc_davie_rennie", turn_in="kb_codex_master",
             zone="Hammerfall", level=37, grant=["wc_davie_tally"],
             desc=("Davie's crates are back, two full and one short, and the shortfall is written in his own hand. He can't make "
                   "the climb down the Frostward Descent until his ankle mends, so he's asked you to take his tally book to the "
                   "Codex in his place. Shipping-Clerk Aelira says it should go to the Codex-Master herself, because the index "
                   "is hers. The Codex has never written a porter's name in it. Davie would quite like to be the first."),
             objectives=[{"type": "deliver", "target": "wc_davie_tally", "count": 1,
                          "label": "Take Davie's tally book to Codex-Master Ilarien Duskwaking in Kael's Bastion"}],
             accept=("Tell the lady in charge every crate's accounted for, and tell her my name while you're at it. Davie "
                     "Rennie, one R in Rennie and two Ns. I've been forty-one long enough."),
             done=("A year of weights, to the ounce, and the three that went astray accounted for in the same hand. We built "
                   "the index for things, and I've never once regretted that until today. Look here, I've written Davie Rennie "
                   "beside forty-one, in ink, and I'll have the rest of the porters' names by the end of the week. Aelira "
                   "has already started the list."),
             rewards=[("feet", "armor", "mail", "hunter"), ("shoulder", "armor", "plate", "tank"),
                      ("head", "armor", "cloth", "healer")],
             prefix="Postman's"),
    ],
)
