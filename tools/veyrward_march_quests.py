"""
The Veyrward March's quests (36-41): the roads in, the Supply Yards, Wardenrise, the North Bastion and the Sallyports,
the Trenches, the Fallen Bastion and its Undercroft, the Talon Camps, the Roost Spires and the Hollow Nest, and the
Sundered Bastion's two wings. Read by
tools/build_veyrward_march_quests.py, which holds them to every rule before anything is written. The brief is the
project doc claude/caelora_24_48_brief.md; the writing bar is the giver talking, first person, five or six sentences, a
short accept beat that adds something, and a turn-in that reacts and moves the story.

Kyle, 15 Dec 2026: "Siege line", "Veyr warbands", "A fortress on the wall", "Breached in places", "Light on veyr", and
"not much kharad or veyr".

THE STORY
  THE ROADS IN (36). Both roads end in the Supply Yards, where Quartermaster Halvard Grieg counts what the wall eats and
    the Gnawers steal it from under him. His manifest takes you to Wardenrise.
  WARDENRISE (36-37). The fortress in the wall. Warden-Commander Ysolde Carrow lost the south bastion this season and
    means to take it back; her adjutant keeps everything else running. Everyone in town has a job for a pair of hands.
  THE NORTH BASTION (37). Still held, climbed every night. Under it the Sallyports, the garrison's old sally tunnels,
    where the Gnawers have come up and are chewing toward the wall's foundations.
  THE TRENCHES (37-38). No-man's land, and the last sergeant in it.
  THE FALLEN BASTION (38-39). The Veyr took it through its own undercroft. Warleader Kaskra Bloodcrest holds the
    crossing underneath, and taking the bastion back means going down there.
  THE TALON CAMPS AND THE SPIRES (39-41). The warbands' camps, their thunder-priests driving them at the wall, and the
    spires their riders fly from. A Veyr prisoner in the stockade and a Veyr deserter between the lines both want to
    know why the warbands left one of their own on the wall to die. In the tallest spire, Mother Skreeva's brood is
    where every war-bird on the March comes from.
  THE SUNDERED BASTION (39-43). Retaking the Undercroft put Ysolde's people back on the bastion, but not in its keep:
    its own garrison was sealed inside when it broke away, and they've held it all season, sure the wall left them to
    die. Under it, in the footings, the piers were sawn through. The Ascendancy dropped the bastion and told nobody.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech.
Nobody here says who built the islands with whom.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

VM = "veyrward_march"
TOWN = "wardenrise"
SALLY = "sallyports"
CROFT = "bastion_undercroft"
NEST = "hollow_nest"
KEEP = "sundered_bastion:_the_keep"          # the March's dungeon, its Keep (17 Dec 2026)
FOOTINGS = "sundered_bastion:_the_footings"  # and its Footings

# ---- Wardenrise (the hub)
YSOLDE, PELL, OSRIC, MABRY = "wr_commander", "wr_adjutant", "wr_gatewarden_e", "wr_gatewarden_w"
GARRICK, ALDOUS, MARISOL, HAMISH = "wr_wallwarden", "wr_surgeon", "pt_wardenrise_herbs", "pt_wardenrise_cook"
BETTANY, TAMSIN, CORWEN, JUNA = "wr_innkeeper", "wr_trainer", "wr_ballista_master", "wr_armourer"
CORALIE, DELE, SKIRRA = "wr_skymaster", "wr_earthborn", "wr_veyr_prisoner"
# ---- out on the line
HALVARD, ILSE, ROWENA, BRAM = "vm_quartermaster", "vm_road_warden", "vm_bastion_captain", "vm_trench_sergeant"
WREN, KESH = "vm_breach_scout", "vm_veyr_deserter"

HUB_GIVERS = {YSOLDE, PELL, OSRIC, MABRY, GARRICK, ALDOUS, MARISOL, HAMISH, BETTANY, TAMSIN, CORWEN, JUNA, CORALIE,
              DELE, SKIRRA}
#: the Aetherians pay the Aetherians; the Earthborn and the Veyr pay nobody
AETHERIAN_GIVERS = {YSOLDE, PELL, OSRIC, MABRY, GARRICK, ALDOUS, MARISOL, HAMISH, BETTANY, TAMSIN, CORWEN, JUNA,
                    CORALIE, HALVARD, ILSE, ROWENA, WREN}


def k(target, n, zone=VM):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=VM, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Gnawer Cart-Robber": [("vmq_herb_bundle", "Stolen Herb Bundle", "A bundle of dried herbs in the hospital's "
                            "twine, chewed at one end. The Gnawers take anything that smells like it might be food.")],
    "Camp War-Bird": [("vmq_drumstick", "War-Bird Drumstick", "A drumstick the size of a man's forearm, tough as old "
                       "boots. Stewed for a day, it'll feed a whole table.")],
    "Warband Champion": [("vmq_talon_steel", "Talon-Steel Blade", "A curved Veyr blade, folded steel with a feather "
                          "pattern in the grain. Their smiths are better than anyone on the wall likes to admit.")],
}
STARTER_DROPS = {
    "Warband Thunder-Priest": [("vmq_war_chant", "A Thunder-Priest's War-Chant", "A strip of painted hide covered in "
                                "Veyr marks, with a crude drawing of the wall and the south bastion circled in red.",
                                0.15)],
}
STARTER_IDS = {"vmq_war_chant": "vmx_the_war_chant"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=VM, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
BREACH_EDGE = (139, 130)       # the stub above the breach, looking across at the Fallen Bastion


def build():
    out = []
    A = out.append

    # ============================================================================== THE ROADS IN (36)
    A(Q("vmx_war_birds_on_the_road", "War-Birds on the Road", ILSE, 36, 36, "Ilse's",
        "The road in from the Stormbelt is the wall's supply line, and the carts come along it every day. The Runaway "
        "War-Bird is a Veyr mount that's thrown its rider or lost it, and it's gone wild in the Supply Yards. They're "
        "big enough to knock a cart over and mean enough to eat the driver. I've had two carts lost this week to the "
        "same pair of them. Clear the war-birds off the road, and the carts can come through again.",
        [k("Runaway War-Bird", 5)],
        "They'll go for the horses first, so stand between the bird and the cart if you can.",
        "The carts came through this morning without a feather on them.\n\nYou'll want to report to the "
        "quartermaster in the yards. He counts everything that comes off that road, and he'll want to count you too.",
        nxt="vmx_the_road_report"))
    A(Q("vmx_the_road_report", "The Road Report", ILSE, 36, 36, "Ilse's",
        "Quartermaster Halvard Grieg runs the Supply Yards, and nothing gets to the wall without going through his "
        "ledger first. He likes a report from the road every day, and I can't leave the road to give him one. This "
        "one says how many carts came in, how many didn't, and who cleared the war-birds. Take it to him in the "
        "yards. He'll be in the middle of the tents, shouting at somebody about flour.",
        [deliver("vmq_road_report", "Take the road warden's report to Quartermaster Halvard Grieg in the Supply Yards")],
        "If he's shouting, wait till he stops, because he won't hear you till then.",
        "Ilse's writing, and the numbers are better than yesterday's.\n\nShe says you cleared the war-birds. "
        "Good, because I've got more trouble in these yards than I've got soldiers to deal with it.",
        grant_items=carry("vmq_road_report", "The Road Report", "A folded page in a neat hand, every cart on the road "
                          "counted, with a line at the bottom about you."),
        turn_in_npc_id=HALVARD))
    A(Q("vmx_cart_robbers", "Cart-Robbers", HALVARD, 36, 37, "Halvard's",
        "Two roads bring everything the wall eats, burns and shoots, and the Gnawers come up out of the ground at night "
        "and steal it. The Gnawer Cart-Robber chews straight through a sack, a crate or an axle, and drags whatever "
        "falls out back down its hole. I lost a week of the hospital's herbs to them the night before last. I'd like "
        "to keep the next week's. Go through the Supply Yards and thin them out.",
        [k("Gnawer Cart-Robber", 6)],
        "They'll come up between the tents, so watch the ground as well as the carts.",
        "The yards had a quiet night, and the sacks are still where I left them.\n\nI've been on the March twenty "
        "years, and I've never seen the Gnawers this far up. Something's driving them out of the deep, and I'd like "
        "to know what it is.",
        nxt="vmx_the_manifest"))
    A(Q("vmx_the_manifest", "The Manifest", HALVARD, 37, 37, "Halvard's",
        "Wardenrise is the fortress in the middle of the wall, west of here across the span, and it's where the "
        "commander and everyone who matters is. Her adjutant, Pell Waverly, takes my manifest every day, so he knows "
        "what's coming and what isn't. Today it's short, because of the Gnawers, and he won't like it. Take it to him "
        "anyway. Tell him you're the one who cleared the yards, and he'll find you work.",
        [deliver("vmq_manifest", "Take the quartermaster's manifest to Adjutant Pell Waverly in Wardenrise")],
        "Go in by the east gate. The west one opens onto the Trenches, and you don't want to walk through it by mistake.",
        "It's short again, and I'd hoped it wouldn't be.\n\nHalvard says you cleared the yards, so you're more use than "
        "half the reinforcements we've had this season. Welcome to Wardenrise. Find a bed at the Last Rampart, and "
        "come back to me when you've eaten.",
        grant_items=carry("vmq_manifest", "The Quartermaster's Manifest", "A long list of supplies in a cramped "
                          "hand, with the short ones underlined twice."),
        zone=TOWN, turn_in_npc_id=PELL))

    # ============================================================================== WARDENRISE AND THE YARDS (36-37)
    A(Q("vmx_kites_over_the_carts", "Kites over the Carts", OSRIC, 36, 37, "Osric's",
        "Everything that comes in my gate has come across the Supply Yards first, and lately half of it arrives pecked "
        "open. The Yard Kite circles over the carts, drops on anything soft and flies off with it. They've learned the "
        "carts' bells mean food. A carter came in last night with his hand torn open, and he'd only been holding a "
        "loaf. Go out into the yards and bring the kites down.",
        [k("Yard Kite", 6)],
        "Wait for one to drop, because they're slow climbing back up with something in their claws.",
        "The carts came in whole today, and the carters are buying their own drinks again.\n\nIf you're staying, "
        "you'll find there's always somebody at this gate who needs something done.",
        zone=TOWN))
    A(Q("vmx_rats_in_the_flour", "Rats in the Flour", HAMISH, 36, 37, "Hamish's",
        "I feed four hundred soldiers twice a day, and that's harder when the rats eat the flour before I can. The Yard "
        "Rat came in with the carts and found the stores before I did. They're fat and bold, and they bite anyone who "
        "tries to shift them. I've lost three sacks this week. Go out to the Supply Yards and kill every rat you can "
        "find near the stores.",
        [k("Yard Rat", 8)],
        "Shake out the sacks before you stack them, and you'll find the nests.",
        "The stores are clean, and the bread tomorrow won't have anything in it that shouldn't be there.\n\nI'll make "
        "you something better than bread tonight, and you can tell the rest of them what you did.",
        zone=TOWN))
    A(Q("vmx_the_hospitals_herbs", "The Hospital's Herbs", MARISOL, 36, 37, "Marisol's",
        "The field hospital runs on the herbs I grow and the ones that come in on the carts, and the Gnawers have been "
        "taking the ones on the carts. The Gnawer Cart-Robber drags the bundles down its burrow and chews on them "
        "later, which does neither of us any good. Some of them will still be whole if you're quick. The surgeon's "
        "short of everything. Bring me back the stolen bundles from the Supply Yards.",
        [fetch("vmq_herb_bundle", 6)],
        "They'll have the hospital's twine on them. If the twine's chewed through, bring it anyway.",
        "Most of these are still good, and the ones that aren't will make a poultice.\n\nAldous will stop shouting "
        "for an hour, which is the best thing that's happened in the hospital this week.",
        zone=TOWN))
    A(Q("vmx_a_keg_for_the_bastion", "A Keg for the Bastion", BETTANY, 37, 37, "Bettany's",
        "The North Bastion's been climbed every night for a month, and Captain Rowena Lisle hasn't let her people come "
        "down off it once. They're drinking rainwater and sleeping on the stones. I can't send them beds, but I can "
        "send them this. It's the Last Rampart's best, which isn't saying much, but it's wet. Take it up to Captain "
        "Lisle on the North Bastion, north along the wall from here.",
        [deliver("vmq_keg", "Take Bettany's keg to Captain Rowena Lisle on the North Bastion")],
        "Don't drop it on the wall-walk, because it'll roll all the way to the Supply Yards.",
        "Is that from the Last Rampart? Bettany's a saint, and I'll tell her so myself when this is over.\n\nMy "
        "people will drink to her tonight, and then they'll get back on the wall. You've arrived at a good moment, "
        "because I've got more climbers than I've got soldiers.",
        grant_items=carry("vmq_keg", "Keg of Rampart Ale", "A small keg of the Last Rampart's ale, strapped to a frame "
                          "so it can be carried on a back."),
        zone=TOWN, turn_in_npc_id=ROWENA))
    A(Q("vmx_report_to_the_commander", "Report to the Commander", PELL, 37, 37, "Pell's",
        "Warden-Commander Ysolde Carrow wants to meet everyone who's done something useful on her wall, and she asked "
        "about you this morning. She's at the keep, in the north of the Inner Ward, and she'll be busy. Wait till "
        "she's finished with whoever's in front of her. She lost the south bastion this season, and she hasn't "
        "forgiven herself. Go and introduce yourself.",
        [deliver("vmq_adjutants_note", "Take the adjutant's note to Warden-Commander Ysolde Carrow at the keep")],
        "Don't tell her it wasn't her fault. Everyone tells her that, and she doesn't believe any of them.",
        "Pell says you cleared the yards and carried the keg up to Rowena without dropping it.\n\nI held this wall "
        "for eleven years without losing a stone, and this season the Veyr took a whole bastion off me through its "
        "own cellars. I mean to take it back. Stay, and I'll find a use for you on the way.",
        grant_items=carry("vmq_adjutants_note", "The Adjutant's Note", "A short note in Pell Waverly's careful hand, "
                          "with your name on it and three lines about what you've done."),
        zone=TOWN, turn_in_npc_id=YSOLDE, requires_quests=["vmx_the_manifest"]))

    # ============================================================================== THE NORTH BASTION (37)
    A(Q("vmx_climbers", "Climbers", ROWENA, 37, 37, "Rowena's",
        "The North Bastion's still ours, and every warband on the March thinks it's next. It isn't only the Veyr "
        "climbing it, either. The Gnawer Wall-Climber has started coming up the outside of the bastion at night, "
        "chewing handholds into the stone as it goes. Every hole it leaves is a hole a Veyr can put a hook in. Clear "
        "them off the North Bastion before the stones give out.",
        [k("Gnawer Wall-Climber", 6)],
        "Knock them off the edge if you can, because that'll finish the job for you.",
        "The bastion's clean tonight, and my people are sleeping in shifts instead of not at all.\n\nThe wallwarden "
        "will want to hear about those holes. He knows every stone in this wall by name, and he'll take it personally.",
        nxt="vmx_wall_scalers"))
    A(Q("vmx_wall_scalers", "Wall-Scalers", ROWENA, 37, 38, "Rowena's",
        "The Veyr Wall-Scaler is how the south bastion fell. They come over the parapet at night with grapnels, three "
        "or four at once, and while we're fighting them the rest of the warband comes up the ropes behind. We've "
        "thrown back every attempt on this bastion so far. I'd like to keep it that way. Go out on the North Bastion "
        "and kill the scalers before they get their hooks in.",
        [k("Veyr Wall-Scaler", 5)],
        "Cut the rope before you fight the one on it, and the rest'll go back down the hard way.",
        "No hooks on the parapet tonight, and nobody's had to sleep with their sword in their hand.\n\nThe "
        "commander will hear about this from me. She needs to hear something good."))
    A(Q("vmx_stoop_hawks", "Stoop-Hawks", GARRICK, 37, 38, "Garrick's",
        "I keep the wall, which means I keep the people on it as well as the stones. The Bastion Stoop-Hawk comes down "
        "out of the smoke at the sentries on the North Bastion, and it knocks them off the parapet before they see it. "
        "We've lost two good soldiers that way this month, and neither of them saw what hit them. I'd like the next "
        "one to see it. Go up to the North Bastion and bring the hawks down.",
        [k("Bastion Stoop-Hawk", 6)],
        "Look up into the smoke, not out at the sky, because that's where they wait.",
        "The sentries can stand up straight again, and that's half of keeping watch.\n\nThere's something else on "
        "the bastion I'd like you to see, when you're ready. It's under it, which is worse.",
        zone=TOWN, nxt="vmx_under_the_bastion"))
    A(Q("vmx_under_the_bastion", "Under the Bastion", GARRICK, 37, 37, "Garrick's",
        "There are sally tunnels under the North Bastion, old ones, from when the garrison used to slip out behind the "
        "Veyr and burn their camps. Nobody's used them in years. Last week the stones over them started to settle, "
        "and I sent a lamp down and it came back with teeth marks on it. The Gnawers are in the Sallyports, and "
        "Gnashmother is the reason. Go down under the bastion and kill her before she chews through the wall's feet.",
        [boss("Gnashmother", SALLY)],
        "The stair down's at the very tip of the North Bastion. Bring friends, because she won't be alone down there.",
        "The stones stopped settling the night you came back up.\n\nYou've saved the north end of my wall, and I don't "
        "say that lightly. I'll have the sally doors bricked up properly this time, and I'll put your name on the "
        "first brick.",
        zone=TOWN, elite=True, requires_quests=["vmx_climbers"]))

    # ============================================================================== THE TRENCHES (37-38)
    A(Q("vmx_trench_rats", "Trench Rats", BRAM, 37, 37, "Bram's",
        "I'm from Leeds, and the last time I saw a trench it was in a history book. Now I live in one, and the Trench "
        "Rat lives in it with me. They're in the boards, the dugouts and the rations, and they bite in the night. Two "
        "of my lads have fever from the bites already. Kill the rats in the Trenches, as many as you can stand to, "
        "and my lads might get a night's sleep.",
        [k("Trench Rat", 8)],
        "They nest under the duckboards, so lift a board and you'll find a dozen.",
        "That's the first night in a week I haven't woken up with something on my chest.\n\nIf anyone tells you "
        "trench warfare's glamorous, send them to me and I'll show them the rats.",
        nxt="vmx_bone_pickers"))
    A(Q("vmx_bone_pickers", "Bone-Pickers", ALDOUS, 37, 38, "Aldous's",
        "When someone falls in the Trenches, the Bone-Picker Vulture finds them before the stretcher-bearers do, and "
        "sometimes they're not dead yet. I've had soldiers carried in with their eyes pecked out. I can't do anything "
        "for that. I can ask you to make sure it doesn't happen again. Go out into the Trenches and kill the vultures, "
        "every one of them you see.",
        [k("Bone-Picker Vulture", 6)],
        "They circle before they land. If you see them circling, someone's down, so go there first.",
        "The stretcher-bearers brought two in today, and both of them still have their eyes.\n\nThat's the best "
        "news this hospital's had in a month. Go and eat something, and don't bleed on my floor.",
        zone=TOWN))
    A(Q("vmx_raiders_over_the_boards", "Raiders over the Boards", MABRY, 37, 38, "Mabry's",
        "I shut this gate at dusk whether everyone's back or not, and I hate every night I've got to do it. The Veyr "
        "Trench-Raider comes over the boards in the dark and cuts off anyone still in the Trenches. They're how I end "
        "up shutting the gate on people. If there were fewer of them, I'd have fewer names to write down. Go out "
        "through my gate into the Trenches and kill the raiders.",
        [k("Veyr Trench-Raider", 6)],
        "Be back before dusk, because I won't wait for you either.",
        "Everyone came back through the gate tonight before I shut it.\n\nThat's never happened before in my time on "
        "this gate. I didn't know what to do with my hands.",
        zone=TOWN))
    A(Q("vmx_sappers", "Sappers", TAMSIN, 37, 38, "Tamsin's",
        "The muster ground's where I turn farmers into soldiers, and the Trenches are where they find out if I did it "
        "right. The Gnawer Sapper is undermining the trench walls from below. A section caved in yesterday and buried "
        "three of my best recruits up to their necks, and they were lucky. Go out into the Trenches and kill the "
        "sappers, and I'll count it as your drill for the week.",
        [k("Gnawer Sapper", 6)],
        "Stamp on the boards and listen. Where it sounds hollow, there's one under you.",
        "No collapses today, and my recruits came back with their boots on.\n\nThat's the kind of drill I like. "
        "Come back to the muster ground whenever you want to learn something new.",
        zone=TOWN))
    A(Q("vmx_letters_home", "Letters Home", PELL, 37, 38, "Pell's",
        "The post comes to Wardenrise on the carts, and the soldiers in the Trenches don't get to Wardenrise much. "
        "Sergeant Bram Okonkwo is the last sergeant still out there, and he hasn't had his section's letters for two "
        "weeks. Some of those letters are the only reason people keep going. This bag's theirs. Take it out to the "
        "sergeant in the Trenches, west through the gate.",
        [deliver("vmq_letter_bag", "Take the letter bag to Sergeant Bram Okonkwo in the Trenches")],
        "Keep it dry. Nobody wants to read a letter from home that's been in a trench.",
        "Is that the post? You've no idea what you're carrying, have you.\n\nHalf my section's going to cry and the "
        "other half's going to pretend they're not. Thank you for bringing it out here yourself.",
        grant_items=carry("vmq_letter_bag", "A Bag of Letters", "An oilcloth bag of letters tied with string, every "
                          "one addressed to someone in the Trenches."),
        zone=TOWN, turn_in_npc_id=BRAM, requires_quests=["vmx_report_to_the_commander"]))
    A(Q("vmx_a_medic_run", "A Medic Run", DELE, 38, 38, "Dele's",
        "I was a paramedic in Lagos before I woke up on these islands, and I still patch people up between shifts. "
        "Scout Wren Tallis watches the Fallen Bastion from the end of the old supply span, and she hasn't come in for "
        "days. She took a Veyr arrow in the shoulder last week and didn't think it was worth mentioning. I've made her "
        "a kit. Take it to her at the span, and tell her to clean the wound properly this time.",
        [deliver("vmq_medic_kit", "Take Dele's medic kit to Scout Wren Tallis by the old supply span")],
        "She'll say she's fine. Make her open the kit while you're standing there.",
        "Dele made me a kit? I told him I was fine.\n\nAll right, I'm not fine, and the shoulder's gone hot. Tell "
        "him I'll use it, and tell him thank you. Then stay a moment, because I've been watching something over there.",
        grant_items=carry("vmq_medic_kit", "Dele's Medic Kit", "A neat roll of bandages, a flask of spirit and a "
                          "tin of salve, tied up with a note in Dele's handwriting."),
        zone=TOWN, turn_in_npc_id=WREN))

    # ============================================================================== THE FALLEN BASTION (38-39)
    A(Q("vmx_bastion_holders", "Bastion-Holders", WREN, 38, 39, "Wren's",
        "From here I can see the whole of the Fallen Bastion, and the Veyr can see me if I'm careless. The Veyr "
        "Bastion-Holder is a warband veteran set to hold the stones they've taken. They're dug in on our own parapets, "
        "behind our own stones, and every night there are more fires. If the commander's going to take it back, "
        "there need to be fewer of them first. Cross the span and kill the holders on the Fallen Bastion.",
        [k("Veyr Bastion-Holder", 6)],
        "They'll try to fight on the stairs where you can only come at them one at a time, so don't let them.",
        "I counted their fires tonight, and there were fewer.\n\nThat's the first time since the bastion fell. I'll "
        "send word to the commander, and she'll want to see you."))
    A(Q("vmx_war_birds_on_the_bastion", "War-Birds on the Bastion", CORWEN, 38, 39, "Corwen's",
        "My ballistae can put a bolt through a war-bird at four hundred paces, but not when it's sitting on a bastion "
        "we used to own, behind stones we built. The Raptor War-Bird nests on the Fallen Bastion now. The Veyr ride "
        "them off its towers and come down on us from the side we never used to have to watch. I'd like to have one "
        "side again. Go to the Fallen Bastion and kill the raptors.",
        [k("Raptor War-Bird", 6)],
        "They pounce from above. When one crouches, it's about to jump, so be somewhere else.",
        "No raptors came over the wall today, and my crews could load without looking over their shoulders.\n\nThat's "
        "worth more than a crate of bolts to me. I've got more work for you, if you want it.",
        zone=TOWN, nxt="vmx_wind_archers"))
    A(Q("vmx_wind_archers", "Wind-Archers", CORWEN, 38, 39, "Corwen's",
        "The Veyr Wind-Archer shoots from the Fallen Bastion's towers, and the wind on the March bends every arrow I've "
        "ever fired. Theirs, it doesn't bend. They've learned the wind better than we have, and they pick off my "
        "crews at the ballistae from towers we built ourselves. I'd like the towers empty. Go to the Fallen Bastion "
        "and kill the archers.",
        [k("Veyr Wind-Archer", 6)],
        "Close the distance fast. Up close, they're just birds with bows.",
        "My crews loaded and fired all day without losing a man.\n\nI'll tell you something I don't tell my crews. I "
        "used to think the Veyr were savages. Nobody who shoots like that's a savage.",
        zone=TOWN))
    A(Q("vmx_the_breach", "The Breach", GARRICK, 38, 38, "Garrick's",
        "The south bastion didn't fall to the Veyr alone. When they took the undercroft under it, something gave way, "
        "and the bastion broke off the wall and dropped a hand's width. There's a gap between it and the rest of the "
        "wall now that you could ride a cart through. I need to know how bad it's got before the commander tries to take "
        "it back. Go to the stub of wall above the breach and look across it for me.",
        [explore(*BREACH_EDGE, "Look across the breach from the stub of wall above it", radius=3)],
        "Go along the wall-walk south from Wardenrise. Don't lean over the edge, because it's further down than it looks.",
        "As bad as that.\n\nWe can't bridge it, then, not under fire. The only way back onto that bastion is the way "
        "the Veyr took it, up through its own undercroft. I'll tell the commander. She won't like it either.",
        zone=TOWN, requires_quests=["vmx_under_the_bastion"]))
    A(Q("vmx_the_undercroft", "The Undercroft", YSOLDE, 39, 39, "Ysolde's",
        "Garrick says we can't bridge the breach, so we go in the way the Veyr did, from underneath. The Bastion "
        "Undercroft is two cloisters of stores and a chapel, and the Veyr broke in through the roof of the south one "
        "when they took it. Their warleader, Warleader Kaskra Bloodcrest, holds the crossing between the two, and while "
        "he holds it, they hold the bastion. The way down is at the bastion's south end. Take a group, go down into "
        "the Undercroft, and break him.",
        [boss("Warleader Kaskra Bloodcrest", CROFT)],
        "He'll pin whoever reaches him and call his warband at the end. Don't let him hold the crossing long.",
        "Kaskra's dead, and the warband on the bastion ran when they heard.\n\nWe hold the south bastion again. It's "
        "broken off the wall and it'll never be what it was, but it's ours. I've waited all season to say that, and "
        "I'll say it at supper tonight in front of everyone.",
        zone=TOWN, elite=True, requires_quests=["vmx_the_breach"]))

    # ============================================================================== THE TALON CAMPS (39-40)
    A(Q("vmx_a_feather_token", "A Feather Token", SKIRRA, 39, 39, "Skirra's",
        "You're staring at me again. I'm a prisoner here, and I'll be one till your commander decides what to do with "
        "me. My warband left me on the wall when the bastion fell, and nobody leaves their own on a wall. I need to "
        "know why. There's a deserter out between the lines, Kesh Greyquill, who used to fly with my clan. Take him "
        "this feather, so he knows it's me who's asking.",
        [deliver("vmq_feather_token", "Take Skirra's feather token to Kesh Greyquill at the edge of the Talon Camps")],
        "He'll want to kill you before he wants to talk. Show him the feather first.",
        "This is Skirra's. I'd know her colours anywhere.\n\nSo she's alive, and she's asking why. I'll tell you "
        "what I told nobody. The thunder-priests ordered the warband to leave her. They said the storm wanted it, "
        "and nobody argues with a thunder-priest.",
        grant_items=carry("vmq_feather_token", "Skirra's Feather Token", "A single banded feather tied with a strip of "
                          "red cord. Veyr clans mark their own with it."),
        zone=TOWN, turn_in_npc_id=KESH))
    A(Q("vmx_thunder_priests", "Thunder-Priests", KESH, 39, 40, "Kesh's",
        "The Warband Thunder-Priest is why the warbands throw themselves at your wall every season. They say the storm "
        "speaks to them, and that it wants the wall. Half of the warband believes them, and the other half's afraid "
        "of them. They told my clan to leave Skirra on the wall, and they told me I'd be next if I spoke up. Go into "
        "the Talon Camps and kill the priests. Without them, the warbands might start asking questions.",
        [k("Warband Thunder-Priest", 5)],
        "Break their chant before they finish, or you'll be the one the lightning finds.",
        "The camps are quieter tonight. I can hear arguing from the fires, which I haven't heard in years.\n\nTell "
        "Skirra the ones who gave the order are dead. She'll know what that means."))
    A(Q("vmx_the_war_chant", "The War-Chant", "item:vmq_war_chant", 40, 40, "Ysolde's",
        "Painted hide, Veyr marks, a war-chant meant to be sung before an attack. Under the marks is a drawing of the "
        "wall, plain as any map, and the south bastion has a red circle round it. Next to the North Bastion there's a "
        "second circle, drawn more recently. Whoever wrote this was planning the next attack before the last one was "
        "finished. The commander at Wardenrise needs to see it.",
        [deliver("vmq_war_chant", "Take the war-chant to Warden-Commander Ysolde Carrow in Wardenrise")],
        "The North Bastion's circled. The commander will want to know that tonight, not tomorrow.",
        "They meant the North Bastion next. I knew it, and I hate being right.\n\nI'll double Rowena's people "
        "tonight and send Garrick up to look at every stone. You might have just saved the north end of my wall for "
        "the second time.",
        zone=TOWN, turn_in_npc_id=YSOLDE))
    A(Q("vmx_warband_champions", "Warband Champions", YSOLDE, 39, 40, "Ysolde's",
        "Every attack on my wall has a Warband Champion at the front of it, the biggest and bravest the warbands have. "
        "When one falls, the attack stops, because the rest won't go on without them. They sit in the Talon Camps "
        "between attacks, sharpening their axes and waiting. I'd rather they never got to the wall. Go into the camps "
        "and kill the champions there.",
        [k("Warband Champion", 5)],
        "They'll call you out one at a time, so answer if you're sure, and bring friends if you're not.",
        "There'll be no attack this week. Their champions are dead, and the warbands won't come without them.\n\n"
        "A week without an attack is the longest rest this wall's had since I took it. Thank you.",
        zone=TOWN, requires_quests=["vmx_the_undercroft"]))
    A(Q("vmx_talon_steel", "Talon-Steel", JUNA, 39, 40, "Juna's",
        "Every soldier who goes out the west gate goes out in something I've mended, and the Veyr's blades go through "
        "my mending like it isn't there. The Warband Champion carries a talon-steel blade, folded in a way I've never "
        "seen. If I can study a few of them, I can learn how they cut, and I can mend against it. Bring me their "
        "blades from the Talon Camps.",
        [fetch("vmq_talon_steel", 4)],
        "Wrap them before you carry them. They'll cut through a pack as easily as a shirt.",
        "Look at the grain on that. It's folded like a feather, a hundred layers at least.\n\nI'll have to rethink "
        "half my rivets. Give me a month and your armour will turn one of these, and I'll owe you for every life "
        "it saves.",
        zone=TOWN))
    A(Q("vmx_drumsticks", "Drumsticks", HAMISH, 39, 40, "Hamish's",
        "The Veyr ride war-birds, and the war-birds eat better than my soldiers do. The Camp War-Bird is kept fat in "
        "the Talon Camps for the riders, and a drumstick off one would feed a table for a day. My soldiers haven't "
        "had fresh meat in a month. They'd fight twice as hard for a proper stew. Bring me drumsticks from the camps' "
        "war-birds.",
        [fetch("vmq_drumstick", 6)],
        "They're tough, so don't expect them to cook quickly. Expect them to be worth waiting for.",
        "That's a stew for the whole garrison, with some left over for the hospital.\n\nThe soldiers will want to "
        "know where it came from, and I'm going to tell them. They'll like that even more than the stew.",
        zone=TOWN))

    # ============================================================================== THE ROOST SPIRES (40-41)
    A(Q("vmx_storm_hawks", "Storm-Hawks", CORALIE, 40, 40, "Coralie's",
        "My skiffs fly east, away from the front, and the Spire Storm-Hawk follows them anyway. They nest on the Roost "
        "Spires and hunt anything that flies, and a skiff is slow, loud and full of meat. I lost a skiff and its pilot "
        "last week, a mile out of Wardenrise. I'd like to stop losing skiffs. Go out to the Roost Spires and kill the "
        "hawks.",
        [k("Spire Storm-Hawk", 6)],
        "They drag lightning off the spires behind them, so don't fight one next to a tall rock.",
        "The skiffs went out today and came back with nothing following them.\n\nYou can fly with me any time you "
        "like, for nothing. I don't make that offer to many people.",
        zone=TOWN, nxt="vmx_dive_bombers"))
    A(Q("vmx_dive_bombers", "Dive-Bombers", CORALIE, 40, 41, "Coralie's",
        "The Roost Dive-Bomber flies off the spires with a fire pot under each arm, and drops them on whatever's below. "
        "Mostly that's the supply carts and my skiff landing. Last night they set the landing alight, and I spent till "
        "dawn putting it out with buckets. I'd rather spend tonight asleep. Go out to the Roost Spires and kill the "
        "dive-bombers before they take off.",
        [k("Roost Dive-Bomber", 6)],
        "Catch them on the ground. Once they're in the air, they're the ones choosing where you stand.",
        "Not a single fire pot fell on Wardenrise tonight.\n\nI slept till dawn, which I haven't done in a month. "
        "There's one more thing out there, if you're up to it, and it's the worst of the lot.",
        zone=TOWN, nxt="vmx_mother_skreeva"))
    A(Q("vmx_mother_skreeva", "Mother Skreeva", CORALIE, 41, 41, "Coralie's",
        "Every war-bird on the March comes from the same nest. The tallest of the Roost Spires is hollow, and inside it "
        "the Veyr have bred war-birds for generations, and the brood is ruled by one matriarch, Mother Skreeva. While "
        "she lives, the warbands never run short of mounts, however many you bring down. The way in is at the foot of "
        "the tallest spire. Take a group, go into the Hollow Nest and kill her.",
        [boss("Mother Skreeva", NEST)],
        "Her brood will come at you from every cell at once when she's losing, so finish it fast.",
        "Skreeva's dead, and the brood's scattered.\n\nThe warbands will run short of war-birds by spring, and a "
        "warband with no mounts is a warband that walks. I'll fly you anywhere on Caelora for this, and I'll never "
        "charge you a coin.",
        zone=TOWN, elite=True, requires_quests=["vmx_storm_hawks"]))
    A(Q("vmx_talon_riders", "Talon-Riders", CORWEN, 40, 41, "Corwen's",
        "The Spire Talon-Rider comes off the Roost Spires with a lance and charges whatever's on the wall-walk. My "
        "ballistae can hit a war-bird, but they can't turn fast enough to hit one that's coming straight at them. "
        "That's how the riders get through. I've lost three crews to them this season. Go out to the Roost Spires and "
        "kill the riders before they mount.",
        [k("Spire Talon-Rider", 5)],
        "Kill the rider before the bird. Without the rider, the bird's only going to fly home.",
        "Not one rider came off the spires today.\n\nMy crews will drink to you tonight. I'll be drinking with them, "
        "and I don't drink, so you'll know it means something.",
        zone=TOWN, requires_quests=["vmx_wind_archers"]))
    A(Q("vmx_the_wall_holds", "The Wall Holds", YSOLDE, 41, 41, "Ysolde's",
        "Kaskra's dead and the south bastion's ours. The thunder-priests are dead, the champions are dead, and Skreeva's "
        "brood is scattered. For the first time in eleven years I think the wall will hold through the winter. I've "
        "written to Aurelion to say so, and I'd like it carried by someone who was here for it. Take my letter to the "
        "quartermaster in the yards, and he'll put it on the first cart east.",
        [deliver("vmq_commanders_letter", "Take the commander's letter to Quartermaster Halvard Grieg in the Supply Yards")],
        "Tell him to send it with the fastest driver he's got. I'd like Aurelion to read it before they forget us again.",
        "The commander's seal, on a letter to Aurelion? I've never put one of these on a cart.\n\nIt'll go on the "
        "first cart east, with my best driver, and I'll stand at the gate and watch it go. Whatever you're doing next, "
        "the March owes you, and the March doesn't forget its debts.",
        grant_items=carry("vmq_commanders_letter", "The Commander's Letter", "A sealed letter to Aurelion in "
                          "Ysolde Carrow's hand, the Warden-Commander's seal pressed into the wax."),
        zone=TOWN, turn_in_npc_id=HALVARD, requires_quests=["vmx_the_undercroft", "vmx_mother_skreeva"]))
    # ---- the road on (Kyle, 15 Dec 2026): north out of the yards, to the Drydock Reach
    A(Q("vmx_the_timber_manifest", "The Timber Manifest", CORALIE, 41, 41, "Coralie's",
        "Halvard's carts take windwood north to the Drydock Reach, where the Admiralty builds its ships, and I fly his "
        "manifests up after them so the counts can be checked. The Admiralty's doubled the order this season and "
        "stopped saying what it's for. Worse, the tally clerk on the Reach's Timberyards says her count and Halvard's "
        "haven't matched in a month, so somebody's taking timber between his gate and her stacks. My skiff's grounded "
        "till the landing's mended, and you're walking that way anyway. Take her the manifest, and find out whose "
        "count is wrong.",
        [deliver("vmq_timber_manifest", "Take the timber manifest to Tally Clerk Prudence Holt on the Drydock Reach")],
        "The road north leaves the March at its top. You'll smell the sawdust before you see the slips.",
        "That's Grieg's manifest, and I've been waiting a month for someone to bring it. His count's right.\n\nThe "
        "timber's arriving, it's just not staying in my stacks. Something's carrying it off at night, and the "
        "Admiralty's docking my crews for every log of it.",
        grant_items=carry("vmq_timber_manifest", "The Timber Manifest", "Halvard Grieg's manifest of every windwood "
                          "cart that went north this month, signed at the gate."),
        zone=TOWN, turn_in_npc_id="yd_tally_clerk", requires_quests=["vmx_the_wall_holds"]))
    # ============================================================================== THE SUNDERED BASTION (39-43)
    # Kyle, 17 Dec 2026: "The fallen bastion", "Two wings". The Keep (39-41) and the Footings (41-43) are separate runs.
    A(Q("vmx_the_sealed_keep", "The Sealed Keep", YSOLDE, 41, 41, "Ysolde's",
        "We hold the bastion again, and its keep is still shut against us. Castellan Odo Brevard commanded the south "
        "bastion for "
        "twenty years, and when it broke off the wall, he and his garrison were sealed inside it. I sent runners to "
        "his gate all season, and his crossbowmen shot every one of them. He thinks I left him there to die, and "
        "nothing I've written has reached him. The keep's gate is at the bastion's north end. Take a group in, get to "
        "him, and if he won't hear you, end it.",
        [boss("Castellan Odo Brevard", KEEP)],
        "Tell him I came for him the first night, and every night after that. He won't believe it, but tell him "
        "anyway.",
        "So he wouldn't listen, even at the end.\n\nHe was the best officer I ever had, and he died thinking the wall "
        "had forgotten him. I'll have his name cut into the gate, where the next garrison will see it every morning.",
        zone=TOWN, elite=True, requires_quests=["vmx_the_undercroft"]))
    A(Q("vmx_left_in_the_tower", "Left in the Tower", SKIRRA, 40, 40, "Skirra's",
        "Kesh told me something I didn't want to hear. Skyreaver Talvesh, my clan's war-chief, led the night the "
        "bastion fell, and he was in its tower when it broke away. The warband flew home without him, the same way it "
        "left me on your wall. Your people say he's still in there, holding the broken tower against anyone who comes. "
        "He'll never surrender to an Aetherian, and he'd rather die in that tower than in your stockade. Go into the "
        "keep and give him the death he'd choose.",
        [boss("Skyreaver Talvesh", KEEP)],
        "Don't tell him I sent you. Tell him the warband's ashamed of itself, even if it isn't.",
        "Then it's done, and he went down fighting, the way he'd want.\n\nI'll sing for him tonight, quietly, so your "
        "guards don't think I'm calling the warbands. Somebody from his clan ought to, and I'm the only one of us left "
        "on this side of the sky.",
        zone=TOWN, elite=True, requires_quests=["vmx_the_undercroft", "vmx_a_feather_token"]))
    A(Q("vmx_cut_clean_through", "Cut Clean Through", GARRICK, 41, 41, "Garrick's",
        "I've been down under the bastion since we took the Undercroft back, and I don't like what I found there. The "
        "piers on the east side of the footings aren't cracked, they're cut, with saw marks as straight as a ruler. "
        "The Veyr don't use saws. There's a crew still working down there in Ascendancy colours, and their chief "
        "sapper is Chief Sapper Maudie Renn. The way down to the footings is the stair in the middle of the bastion. "
        "Go down and stop her before she takes the rest of the piers.",
        [boss("Chief Sapper Maudie Renn", FOOTINGS)],
        "Bring me anything with writing on it. I'd like to know who signed the order.",
        "Renn's done cutting, then, and her orders came back with you.\n\nThe Ascendancy cut the wall out from under "
        "us, and they never told a soul on it. I'm taking this to the commander tonight, and I'd like you standing "
        "next to me when I do.",
        zone=TOWN, elite=True, requires_quests=["vmx_the_undercroft"]))
    A(Q("vmx_the_order_to_drop_it", "The Order to Drop It", PELL, 43, 43, "Pell's",
        "Garrick brought Renn's papers to the commander, and she read them twice to be sure. Engineer-Commander Lysander Quell "
        "signed the order to drop the south bastion, garrison and all, so the Veyr couldn't hold it. Nobody asked the "
        "commander, and nobody told Brevard either. Quell's still down there, in the works under the keystone, "
        "finishing what he started. The commander can't arrest an Ascendancy officer, and he knows it. Go down and make "
        "sure he never signs another order like that one.",
        [boss("Engineer-Commander Lysander Quell", FOOTINGS)],
        "If he says he was saving the wall, remind him it's our wall, not his.",
        "Quell's dead, and the footings will hold now that nobody's cutting them.\n\nThe Ascendancy will send someone "
        "to ask what happened to him. When they do, the commander will tell them, and she'll write to Aurelion as well. "
        "Brevard's garrison deserves at least that much.",
        zone=TOWN, elite=True, requires_quests=["vmx_cut_clean_through"]))
    return out
