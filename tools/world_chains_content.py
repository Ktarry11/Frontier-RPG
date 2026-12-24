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
                   "the index for things, and I've never regretted that until today. Look here, I've written Davie Rennie "
                   "beside forty-one, in ink, and I'll have the rest of the porters' names by the end of the week. Aelira "
                   "has already started the list."),
             rewards=[("feet", "armor", "mail", "hunter"), ("shoulder", "armor", "plate", "tank"),
                      ("head", "armor", "cloth", "healer")],
             prefix="Postman's"),
    ],
)

# =====================================================================================================================
# THE CROWN-AND-LANCE TAGS (13-21): Low Hoist -> the North Shardcut -> the Lenswold -> the Coffer Ring -> the Crownlands.
# The Splitstone deserters strip the Brightvein at night and sell what they take. Their carts carry little brass tags
# stamped with a crown and a lance, which Warden Ivo Kessel, once of the Ascendancy, knows at a glance: a requisition
# chop for crystal bought off the books, so it never shows in any house's quota. The carts cross the light bridge, Reader
# Ysa Ottery has been counting them all year, and the Tithe Yards' tally book shows where they end up: the Levy Vaults
# in the Crownlands, a stockpile of anchor crystal while islands wait for anchors. Gate-Clerk Barnaby Stowe, fifty years
# at the north gate, copies it for every house on the council. (Nothing moves in the world; the proof goes on paper.)
# =====================================================================================================================
CHAINS["crown_and_lance"] = dict(
    people=[
        ("wc_briony_cattermole", "Weigh-Master Briony Cattermole", "Low Hoist", 34, 28, "aetherian", "female", 4,
         "Every block goes on my scales before it goes up the lift. The ones that never reach my scales worry me more."),
    ],
    items={
        "wc_brass_tag": ("Brass Cart Tag", "A small brass tag on a loop of wire, cut from a Splitstone cart's trace. It's "
                         "stamped with a crown over a crossed lance, and a number scratched underneath."),
        "wc_tithe_book": ("Tithe Yard Tally Book", "A thick book bound in grey leather, taken from the Tithe Yards. Every "
                          "line carries the crown-and-lance chop, a weight of crystal, and the same destination."),
    },
    fights={
        "wc_crown_tithe": dict(
            zone="The Coffer Ring", sub="The Tithe Yards", level=20, scales=False,
            waves=[["Tithe Yard Legionary", "Cargo Lifter Construct"],
                   ["Tithe Yard Legionary", "Yard Gravity Binder"],
                   ["Tithe Yard Inquisitor", "Tithe Yard Legionary", "Cargo Lifter Construct"]],
            intro=("A cart is being unloaded in the Tithe Yards as you come in, crystal still rough from the cut, and a brass "
                   "tag swinging from its trace. The tally-master's desk is under an awning at the yard's end, the book open on "
                   "it. The legionaries on the gate move to stop you."),
            between=["The constructs lumber round the stacked crates and a binder starts to pull at the ground under your feet. "
                     "Somebody is shouting for the inquisitor.",
                     "The inquisitor comes out of the yard office with a hand already raised. Behind him the tally-master has "
                     "grabbed the book and is looking for somewhere to hide it."],
            won=("The yard's quiet, the cart half unloaded and the tally-master gone over the back wall without his book. It's "
                 "on the desk under the awning, open at today's date, and every line on the page carries the crown and the "
                 "lance."),
            where="the tally-master's desk in the Tithe Yards"),
    },
    quests=[
        dict(id="wc_crown_scales", title="The Blocks That Never Reach the Scales", giver="wc_briony_cattermole",
             turn_in="wc_briony_cattermole", zone="Low Hoist", level=13,
             desc=("Weigh-Master Briony Cattermole weighs every block of Brightvein crystal at Low Hoist before it goes up the "
                   "lift to become somebody's anchor. The Splitstone crews who walked off the job last spring come back at night "
                   "to strip the seam, and she's been trying to work out what they do with it. Nobody in the sky buys crystal "
                   "without asking where it came from, or so everybody says. She's found something on a wrecked Splitstone cart "
                   "that suggests otherwise. Ask her about it."),
             objectives=[{"type": "dialogue", "topics": ["the_stripping", "the_carts", "the_tags"],
                          "label": "Ask Weigh-Master Briony what she's found"}],
             topics={
                 "the_stripping": T(
                     "What are the Splitstone taking?",
                     "The best of the seam, newcomer, the clear crystal that an anchor needs, cut out by night with a saw and a "
                     "sack. What they leave behind is cracked so badly nobody can cut it again. The quarrymaster's lost a year's "
                     "worth of good faces to them. Every block they take is an island that waits longer for its anchor."),
                 "the_carts": T(
                     "Where do the carts go?",
                     "South, down the Haul Road and over the Hoist Bridge onto the Lenswold, and that's as far as anybody here has "
                     "followed one. A cart of raw crystal is worth more than a cutter earns in a year. Somebody's paying for them, "
                     "and paying well. Nobody honest buys crystal without a quarry mark on it."),
                 "the_tags": T(
                     "What did you find on the cart?",
                     "A brass tag, wired to the trace, stamped with a crown over a crossed lance and a number scratched under it. "
                     "It isn't a quarry mark and it isn't a house mark, I know all of those. The cart it came off went over the "
                     "edge of the Haul Road in the rain, so I only had the one. I'd like more, so I can be sure."),
             },
             accept=("Sit down by the scales, newcomer. I've been waiting for somebody with a sword who'll listen to a clerk."),
             done=("I'd like more of those tags before I go accusing anybody. The cart-robbers on the Haul Road carry them, I'd "
                   "wager. Bring me a handful and I'll know whether it's one bad cart or a whole road of them.")),
        dict(id="wc_crown_haul", title="Tags on the Haul Road", giver="wc_briony_cattermole", turn_in="wc_briony_cattermole",
             zone="The North Shardcut", level=14,
             desc=("Weigh-Master Briony wants more of the brass tags she found on a wrecked Splitstone cart, stamped with a "
                   "crown over a crossed lance. The Splitstone cart-robbers and their bruisers work the narrow stretch of the Haul "
                   "Road in the North Shardcut, where the lantern posts are. If they're moving stolen crystal under that stamp, "
                   "they'll carry the tags on them. Bring them down. Then bring Briony what they carry."),
             objectives=[{"type": "kill", "target": "Splitstone Cart-Robber",
                          "alt_targets": ["Splitstone Bruiser", "Splitstone Lookout"], "count": 8,
                          "zone": "The North Shardcut", "label": "Take the tags off the Splitstone crews on the Haul Road"}],
             accept=("Up the Haul Road, where it narrows above the lantern posts. They'll see you coming, they always do, so "
                     "don't bother being quiet about it."),
             done=("Seven tags, all the same stamp, all with a number. One road, newcomer, one buyer, and a lot of crystal. I "
                   "don't know the mark, but I know who might. There's a warden on the Lenswold who wore that crown once, before "
                   "he walked away from it.")),
        dict(id="wc_crown_warden", title="A Mark From the Old Uniform", giver="wc_briony_cattermole",
             turn_in="lz_warden_deserter", zone="Low Hoist", level=16, grant=["wc_brass_tag"],
             desc=("The Splitstone cart-robbers all carry the same brass tag, a crown over a crossed lance, and Weigh-Master "
                   "Briony doesn't know the mark. She knows who might. Warden Ivo Kessel keeps the doors of the Meridian Athenaeum "
                   "on the Lenswold now, but before that he served the Ascendancy, and he left it. Take him one of the tags, over "
                   "the Hoist Bridge and down to the Athenaeum's doors. See what he says."),
             objectives=[{"type": "deliver", "target": "wc_brass_tag", "count": 1,
                          "label": "Show the brass tag to Warden Ivo Kessel at the Meridian Athenaeum"}],
             accept=("Over the Hoist Bridge, onto the Lenswold, and south to the Athenaeum. Ivo's not a friendly man, but he's "
                     "an honest one, which up here is rarer."),
             done=("Where did you get this? No, I can see where, it's got Shardcut dust on it. I haven't seen this mark since I "
                   "handed my lance back. Sit yourself down, because you'd better hear what it means from somebody who used to stamp it.")),
        dict(id="wc_crown_chop", title="Bought Off the Books", giver="lz_warden_deserter", turn_in="cr_bridge_warden",
             zone="The Lenswold", level=17,
             desc=("Warden Ivo Kessel served the Ascendancy before he walked away from it, and he knows the crown-and-lance "
                   "stamp on the Splitstone tags at a glance. He used to press it himself. He doesn't much like talking about "
                   "those years. But he's angry, and he thinks somebody should know what the stamp means. Hear him out."),
             objectives=[{"type": "dialogue", "topics": ["the_stamp", "the_quotas", "the_light_bridge"],
                          "label": "Ask Warden Ivo Kessel what the crown and lance means"}],
             topics={
                 "the_stamp": T(
                     "What is the crown and lance?",
                     "A requisition chop, the Ascendancy's own, for goods bought outside the houses' accounts. When I served, we "
                     "used it for food in a bad winter, nothing worse. A number on the tag, a weight in the book, and the goods go "
                     "where the book says. Nobody asks where they came from. That was the whole point of it."),
                 "the_quotas": T(
                     "Why would they buy stolen crystal?",
                     "Because every block that comes up the Low Hoist lift is counted against a house's quota, and the houses "
                     "watch each other's numbers like hawks. Crystal bought off a deserter's cart is counted against nobody. It "
                     "doesn't exist, as far as the council knows. The Ascendancy could be sitting on a mountain of it."),
                 "the_light_bridge": T(
                     "Where does the crystal go?",
                     "East, I'd bet my pension, over the light bridge to the Coffer Ring and into the Tithe Yards, where the "
                     "Ascendancy keeps its books. There's a reader on the bridge, Ysa Ottery, who counts every cart that crosses. "
                     "She'll have seen them. Go and ask her what she's counted."),
             },
             accept=("Sit down, newcomer. I don't talk about the lance much, but you've earned the truth about this one."),
             done=("Carts with brass tags? Two hundred and eleven of them since the spring, newcomer, every one going east and "
                   "not one coming back. I've written them all down and nobody's ever asked to see the list. Now somebody has.")),
        dict(id="wc_crown_yards", title="The Tally-Master's Book", giver="cr_bridge_warden", turn_in="cr_bridge_warden",
             zone="The Coffer Ring", level=20,
             desc=("Reader Ysa Ottery has counted two hundred and eleven tagged carts over the light bridge since spring, all "
                   "going east into the Coffer Ring and none coming back. Warden Kessel says the Ascendancy keeps its books in "
                   "the Tithe Yards. If the stolen crystal is logged anywhere, it's in the tally-master's book. Ysa wants that "
                   "book, because her count means nothing without the other half. Take it from the yards and bring it to her."),
             objectives=[{"type": "fight", "target": "wc_crown_tithe", "count": 1,
                          "label": "Take the tally-master's book from the Tithe Yards"}],
             accept=("The Tithe Yards are on the Ring's far side, past the Wrack Shore. The tally-master keeps his book under "
                     "an awning at the end of the yard. They'll fight for it, newcomer, so don't expect a handshake."),
             done=("Two hundred and eleven lines, and my two hundred and eleven carts, date for date. Look at the last column, "
                   "though. Not one of these went to the capital's engines. Every one of them went to the Levy Vaults in the "
                   "Crownlands. They're not using it, newcomer. They're keeping it.")),
        dict(id="wc_crown_council", title="A Copy for Every House", giver="cr_bridge_warden", turn_in="cl_gate_clerk",
             zone="The Coffer Ring", level=21, grant=["wc_tithe_book"],
             desc=("The Tithe Yard's tally book shows two hundred and eleven carts of stolen Brightvein crystal bought under the "
                   "Ascendancy's crown-and-lance chop and sent to the Levy Vaults in the Crownlands. It isn't being used. It's "
                   "being stockpiled, while islands wait for anchors. Reader Ysa wants the book in front of the houses, not the "
                   "Ascendancy. Gate-Clerk Barnaby Stowe has kept the north gate's records for fifty years, and every house on "
                   "the council trusts his hand. Take him the book."),
             objectives=[{"type": "deliver", "target": "wc_tithe_book", "count": 1,
                          "label": "Take the tally book to Gate-Clerk Barnaby Stowe at Aurelion's north gate"}],
             accept=("Barnaby's at the north gate on the far side of the Crownlands. Give it to him and nobody else. If the "
                     "Ascendancy gets this back, my count is just a clerk's numbers again."),
             done=("Two hundred and eleven carts of anchor crystal, in the Levy Vaults, and the council told every year there "
                   "isn't enough to go round. I've written down every name the Ascendancy turned away at this gate for three "
                   "years, and none of it ever mattered. This is going to matter. I'll copy it tonight, once for every house, in my own hand, "
                   "and they'll all have it before the council sits. Tell the weigh-master at Low Hoist she was right."),
             rewards=[("legs", "armor", "leather", "rogue_crit"), ("chest", "armor", "cloth", "arcane"),
                      ("hands", "armor", "plate", "crusader")],
             prefix="Quarry-Warden's"),
    ],
)

# =====================================================================================================================
# THE ROLL OF THUNDER BLUFF, in two parts, Linken's-Sword style.
# Part one, THE CROSSED-OFF PAGE (47-48): Freewind Post -> Camp Mojache -> the High Wilderness -> Camp Taurajo. The
# Rememberer at Freewind holds the names of everyone who was in Thunder Bluff when it fell, and says them through as the
# dead. Nobody has ever held his roll against the lists of the living: Brann Tallgrass's at Mojache, Longtread's at
# Taurajo, Hamuul's from Moonglade. Opens once the Rememberer has his five salt-crew names (fw_the_drowned).
# Part two, ONE ROLL (57-58): Moonglade -> Freewind. Opens once part one is done and Elder Mahala's totem is raised
# (mg_moonwell_water_for_the_totems). Mahala reads the joined roll aloud at the raised totem, living and dead together,
# and the Rememberer strikes the living off his roll of the dead. (Cairne is only named as missing, as everywhere else;
# nothing is said of Mulgore beyond what every tauren already knows.)
# =====================================================================================================================
CHAINS["crossed_off_page"] = dict(
    people=[],
    items={
        "wc_rememberer_roll": ("A Copy of the Rememberer's Roll", "Forty pages in a slow, heavy hand: every name the "
                               "Rememberer holds, lodge by lodge, the way he says them through each season."),
        "wc_joined_pages": ("Brann's Joined Pages", "Brann Tallgrass's list of the living laid beside the Rememberer's "
                            "roll of the dead, name against name. Wherever one appears on both, he's drawn a line."),
    },
    fights={},
    quests=[
        dict(id="wc_roll_rememberer", title="Everyone Who Was in the City", giver="fw_rememberer",
             turn_in="fw_rememberer", zone="Freewind Post", level=47, requires=["fw_the_drowned"],
             desc=("The Rememberer holds the name of everyone who was in Thunder Bluff when the ground took it, lodge by lodge, "
                   "and says them through once a season as the dead. It takes most of a night. Since the salt crews' five came "
                   "home to him, he's been unable to stop thinking about a question nobody has asked. Nobody has ever held his "
                   "roll against the lists of the living, kept at Mojache and Taurajo and Moonglade. Sit with him and hear it."),
             objectives=[{"type": "dialogue", "topics": ["the_roll", "the_living", "what_if"],
                          "label": "Hear the Rememberer's question"}],
             topics={
                 "the_roll": T(
                     "What is the roll?",
                     "Every name, in the order the lodges stood on the rises, the way my grandmother taught me to hold a lodge's "
                     "line. I learned the city's names the year after it fell, from anybody who could tell me one. I say them "
                     "through once a season as the dead, because nobody else will. It's the only work I've ever been good at."),
                 "the_living": T(
                     "Who keeps the lists of the living?",
                     "Brann Tallgrass, at Camp Mojache in Feralas, keeps everyone who walked in out of the Needles. Elder "
                     "Longtread at Camp Taurajo keeps another, and a third came down from Moonglade with Hamuul's hand on it. I "
                     "know they exist. I've never asked to see them."),
                 "what_if": T(
                     "Why haven't you asked?",
                     "Because if a name on my roll is on theirs too, then I've been saying a living person through as dead, "
                     "every season, for three years. That's a terrible thing to have done to somebody. It's also the best thing "
                     "I could possibly find out. I've been too much of a coward to look, and I'm done being one."),
             },
             accept=("Sit down with me, please. I'm going to ask you something, and I've put off asking it for three years."),
             done=("I've had my roll copied, every page, slowly, so there's no mistake. Take it to Brann at Mojache and ask him "
                   "to lay it beside his. If he draws a line through any of mine, I want to know which.")),
        dict(id="wc_roll_brann", title="Forty Pages for Brann", giver="fw_rememberer", turn_in="moj_brann",
             zone="Freewind Post", level=47, grant=["wc_rememberer_roll"],
             desc=("The Rememberer has had his roll of Thunder Bluff's dead copied out, forty pages, and wants it laid beside "
                   "Brann Tallgrass's list of the living at Camp Mojache, in Feralas. Brann keeps everyone who walked in out of the "
                   "Needles, and a second page for the names he's crossed off. If any of the Rememberer's dead are on Brann's "
                   "living, he wants to know. He'd rather know the worst than keep saying it wrong. Carry the copy west to Mojache."),
             objectives=[{"type": "deliver", "target": "wc_rememberer_roll", "count": 1,
                          "label": "Take the Rememberer's roll to Brann Tallgrass at Camp Mojache"}],
             accept=("Mind the pages, the ink takes a long time to dry up here. And tell Brann I'm sorry it took me so long."),
             done=("Forty pages, in his hand? I've wanted this for three years and never dared ask him. Give me a day with it "
                   "and the fire. No, give me a night. I'll start now.")),
        dict(id="wc_roll_cords", title="What the Grimtotem Took", giver="moj_brann", turn_in="moj_brann",
             zone="Camp Mojache", level=47,
             desc=("Brann Tallgrass has laid the Rememberer's roll beside his list, and drawn lines through the names on both. "
                   "There are more than he expected. There are also gaps, refugees he knows walked out of the Needles and never "
                   "reached Mojache. The Grimtotem at their compound in the High Wilderness have been stopping travellers on "
                   "the forest road and taking their lodge cords, the knotted cords every tauren carries with their line in them. "
                   "Brann wants those cords back, because they're names."),
             objectives=[{"type": "kill", "target": "Grimtotem Usurper",
                          "alt_targets": ["Grimtotem Bonecaller", "Grimtotem Pathfinder", "Grimtotem Earthbreaker"],
                          "count": 8, "zone": "The High Wilderness",
                          "label": "Take the lodge cords back from the Grimtotem at their compound"},
                         {"type": "explore", "target": "The High Wilderness", "sub": "Grimtotem Compound", "radius": 8,
                          "count": 1, "label": "Search the Grimtotem compound for the cords they've hung up"}],
             accept=("The compound is east of here, in the High Wilderness. They hang the cords on a pole by the fire, like "
                     "scalps. Bring every one you can find."),
             done=("You found thirty-one cords. I can read the knots on twenty of them, and nine of those are on the Rememberer's roll, "
                   "and none of them reached me, so they're his to keep. I'll add them tonight, properly. The rest of the lines "
                   "I've drawn go to Longtread.")),
        dict(id="wc_roll_longtread", title="The Joined Pages", giver="moj_brann", turn_in="taurajo_elder",
             zone="Camp Mojache", level=48, grant=["wc_joined_pages"],
             desc=("Brann has laid his list of the living against the Rememberer's roll of the dead, and drawn a line wherever a "
                   "name is on both. Forty-four of the Rememberer's dead walked into Mojache alive. Elder Longtread at Camp "
                   "Taurajo holds the third list, and the one Hamuul sent down from Moonglade, and he keeps Cairne's seat. The "
                   "joined pages belong with him before they go anywhere else. Carry them east to Taurajo."),
             objectives=[{"type": "deliver", "target": "wc_joined_pages", "count": 1,
                          "label": "Take Brann's joined pages to Elder Longtread at Camp Taurajo"}],
             accept=("Forty-four names, and every one of them has been said through as dead at Freewind for three years. Take "
                     "it to Longtread. He'll know what to do with the rest."),
             done=("Forty-four from Brann, and with Hamuul's list beside them, another eleven. Fifty-five people that the "
                   "Rememberer has been mourning. I'll keep a copy with the seat. Elder Mahala at Moonglade has raised one totem "
                   "for those who were carried out, and this belongs beside it. When you're ready to go up the mountain, I'll "
                   "have sent word ahead."),
             rewards=[("back", "armor", None, "traveller"), ("feet", "armor", "leather", "feral"),
                      ("wrist", "armor", "mail", "mail_caster")],
             prefix="Lodge-Cord"),
    ],
)

CHAINS["one_roll"] = dict(
    people=[],
    items={
        "wc_one_roll": ("The One Roll of Thunder Bluff", "Every name of the city in one book: the living and the dead "
                        "together, as Elder Mahala read them at the raised totem, with fifty-five lines drawn in red."),
    },
    fights={},
    quests=[
        dict(id="wc_one_reading", title="At the Raised Totem", giver="mg_tauren_elder", turn_in="mg_tauren_elder",
             zone="Moonglade", level=57, requires=["wc_roll_longtread", "mg_moonwell_water_for_the_totems"],
             desc=("Elder Longtread sent the joined pages up the mountain to Elder Mahala Dawnhorn, who raised one totem in "
                   "Moonglade for the tauren who were carried out of Thunder Bluff. Last night, by the totem, she read the whole "
                   "roll aloud, living and dead together, the first time anyone has. Half of Moonglade's tauren came to listen. "
                   "Some of them heard their own names. Ask her about the reading."),
             objectives=[{"type": "dialogue", "topics": ["the_reading", "the_names", "the_rememberer"],
                          "label": "Ask Elder Mahala about the reading at the totem"}],
             topics={
                 "the_reading": T(
                     "How did the reading go?",
                     "I read it lodge by lodge, the old way, from the top of the first rise to the foot of the last, and it took "
                     "until dawn. When I came to a name with a red line through it, I said it twice, once for the dead and once "
                     "for the living. Nobody made a sound the whole night. The young ones held the old ones' hands."),
                 "the_names": T(
                     "What happened with the names?",
                     "Three of the people listening heard their own names said as dead, and then said again as living. One of "
                     "them laughed so hard he had to sit down in the grass. Another wept, and her daughter, who'd come up the "
                     "mountain with Hamuul, held her. I've never seen a promise and a grave sit so close together."),
                 "the_rememberer": T(
                     "What about the Rememberer?",
                     "He's been saying fifty-five living people through as dead every season, and he'll take that hard, because "
                     "he takes everything hard. He should hear it from somebody who sat by the fire. I've had the whole roll "
                     "written out clean, the one roll, every name. Take it down to him at Freewind."),
             },
             accept=("Sit by the totem with me. I haven't slept, and I don't want to yet. Ask me anything."),
             done=("The book's bound, with the red lines kept in, because they matter. Carry it to Freewind for me. It's his "
                   "roll before it's anybody's, and he should be the first to hold all of it.")),
        dict(id="wc_one_freewind", title="Every Name of the City", giver="mg_tauren_elder", turn_in="fw_rememberer",
             zone="Moonglade", level=57, grant=["wc_one_roll"],
             desc=("Elder Mahala has had the joined roll of Thunder Bluff bound into one book, the living and the dead together, "
                   "with fifty-five red lines drawn through names the Rememberer has been saying through as dead. She kept the red lines in on purpose. It's his roll "
                   "before it's anyone's, she says, and he should be the first to hold all of it. Carry it down the mountain to "
                   "Freewind Post. Give it to him yourself, and stay while he reads it."),
             objectives=[{"type": "deliver", "target": "wc_one_roll", "count": 1,
                          "label": "Take the one roll to the Rememberer at Freewind Post"}],
             accept=("Go gently with him. He'll want to read every red line before he says a word to you."),
             done=("I said fifty-five living people through as dead, every season, for three years, and every "
                   "one of them was somewhere, eating and sleeping and missing someone. Give me a little while. I'd like to "
                   "read their names as living before I do anything else.")),
        dict(id="wc_one_season", title="Said Through as Living", giver="fw_rememberer", turn_in="fw_rememberer",
             zone="Freewind Post", level=58,
             desc=("The Rememberer has read every red line in the one roll, slowly, the way he does everything. Fifty-five people "
                   "he's mourned for three years are alive. He's been sitting with the book in his lap since, and he's decided "
                   "how this season's saying-through will go. He'd like you to hear it from him before anyone else does. Sit with "
                   "him."),
             objectives=[{"type": "dialogue", "topics": ["fifty_five", "this_season", "the_book"],
                          "label": "Hear how the Rememberer will say the names this season"}],
             topics={
                 "fifty_five": T(
                     "How do you feel about the fifty-five?",
                     "Ashamed, for about an hour, and then something I don't have a good word for. Every one of them is a person "
                     "I said goodbye to, a season at a time, and they were never gone. I'm going to write to each of them, if they "
                     "can be reached. I owe them an apology, and I'd like to hear their voices."),
                 "this_season": T(
                     "How will you say the names this season?",
                     "All of them, the whole city, lodge by lodge, the way I always have, but not as the dead. I'll say every name "
                     "as a person of Thunder Bluff, living or dead, because both are true of the city. The ones with red lines "
                     "I'll say last, so everybody listening gets to end the night on them. It'll take longer than ever."),
                 "the_book": T(
                     "What will you do with the book?",
                     "Keep it, and keep it open, so anybody who walks up the ramp can find their line in it. Every list in the "
                     "world that's got a tauren name in it should end up in here, Brann's, Longtread's, Hamuul's, whatever comes "
                     "next. When the High Chieftain comes home, it's the first thing he'll read, Longtread says. I'd like it to be "
                     "complete by then."),
             },
             accept=("Sit down, please. I've decided something, and I'd like a witness who isn't a tauren."),
             done=("Thank you for carrying it all this way, up and down the mountains and over the Barrens. It's the most "
                   "important thing I'll ever hold. Come back at the end of the season, if you can, and hear the names said "
                   "through. You're in the book now too, as the one who carried it."),
             rewards=[("neck", "armor", None, "healer"), ("hands", "armor", "plate", "tank"),
                      ("chest", "armor", "leather", "hunter")],
             prefix="Rememberer's"),
    ],
)


# =====================================================================================================================
# THE ENDGAME CHAINS (9 Dec 2026): four long chains across the 55-60 zones, each opened by a monster drop that only falls
# once two other zones' stories are done, each ending in a choice of named epics and a title. Written in their own file.
# =====================================================================================================================
from tools.world_chains_endgame import add_endgame  # noqa: E402

add_endgame(CHAINS, T)

# THE EPIC SET (9 Dec 2026): long chains that cross all three continents, with quest-only creatures.
from tools.world_chains_epic import add_epic  # noqa: E402

add_epic(CHAINS, T)
from tools.world_chains_long import add_long  # noqa: E402

add_long(CHAINS, T)
from tools.world_chains_copper import add_copper  # noqa: E402

add_copper(CHAINS, T)
