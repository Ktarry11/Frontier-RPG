"""
The Deep Coral's quests (level 60): the Wall-Bell, the Reef Wall, the Coral Gardens and the Brine Marches. Read by
tools/build_sea_coral_quests.py, which holds them to every rule before anything is written. The brief is
claude/underwater_zone_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: first person, five sentences and up, contractions, nobody giving more than four (Danilo counts
his Shallows and Kelp quests too), about 70% given in a hub (Pearlwatch and the Wall-Bell), no escorts, nothing in the
world moves when a quest ends, a drop-started quest.

THE THREADS:
  THE BREATH. The fourth breath: coral that's never seen the sun, cut from under the pale things on the Lightless
    Shelf, set into the pearl by Nenek. It opens the way down to the Darklight Abyss (built next).
  THE WALL-BELL. Noz Tallowbrass's bell on the Lip, and the four who work the Coral from it.
  THE PALE SHARK. The Coral's leviathan: Malia's sharks lead to her, and a group can take her.
  THE OAREN. Seen only from a distance yet: Halia's grove, their beds, the coral-cutters robbing them.
  THE COURT. The Brine Marches: the pickets, the pens, the tidecallers' song, the Throne Door. A sentinel's sigil hints
    the Crowned Way is older than the naga.
  THE DEEP (hinted only): the pallid polyps, bleached and whispering, growing where the light never reaches.

IN: over the Brink (the third breath). OUT: the Lightless Shelf, toward the Darklight Abyss.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

PW = "pearlwatch"
WALL, GARD, MARCH = "reef_wall", "coral_gardens", "brine_marches"

NENEK, DANILO = "pw_elder_diver", "pw_pearl_reader"
MALIA, JAHMU, HALIA, TOTES = "cw_diver_malia", "cw_witch_doctor", "cw_light_reader", "cw_bell_rigger"
#: Tidelight, the Oaren's city (tools/build_sea_tidelight_people.py), and the grove's Light-Speaker who sends you there
TIDE = "tidelight"
SPEAKER = "oa_light_speaker"
FIRST_LIGHT, WAR_LEADER, CAPTAIN = "td_first_light", "td_war_leader", "td_warden_captain"
LIGHT_MAGE, ELDER_PEARL = "td_light_mage", "td_council_pearl"
#: the town rule: a town on its own map is a hub (Kyle: about 70% of a tier's quests given in one)
HUB_GIVERS = {NENEK, DANILO, MALIA, JAHMU, HALIA, TOTES, FIRST_LIGHT, WAR_LEADER, CAPTAIN, LIGHT_MAGE, ELDER_PEARL}
#: the Deepcallers' faction comes in build order step 5; until then nothing pays rep
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_GIVER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_GIVER  # noqa: E402

# ---- places (each one is checked walkable from its map's way in)
WALL_BELL, FAN_LEDGES = (32, 18), (104, 42)
GROVE, SHELF = (78, 58), (132, 86)
PICKETS, THRONE_DOOR = (84, 22), (80, 104)
COURT_OF_LIGHT, BARRACKS = (60, 40), (128, 58)


def k(target, n, zone):
    return kill(target, n, zone=zone)


def boss(target, zone):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone}


def explore(xy, label, zone, radius=5):
    return dict(type="explore", target=zone, target_x=xy[0], target_y=xy[1], radius=radius, label=label)


def fetch(item, n, label):
    return dict(type="fetch", target=item, count=n, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Wall Grouper": [("kcq_bell_supplies", "Swallowed Bell Supplies", "A tin of the Wall-Bell's supplies, dented and "
                      "slimy, still sealed. It went down a grouper whole and came back up the hard way.", 0.6),
                     ("kcq_well_pearl", "Swallowed Well-Pearl", "One of the great pearls from Tidelight's Lightwell, "
                      "dull from a grouper's belly, but the light inside it's still there.", 0.5)],
    "Pallid Polyp": [("kcq_pallid_tissue", "Pallid Tissue", "A scrap of the pale thing, cold and soft. Held close "
                      "to your ear, it seems to murmur.", 0.6),
                     ("kcq_lightless_coral", "Lightless Coral", "A branch of coral that's grown in the dark its whole "
                      "life, black-blue and faintly warm, the polyps on it closed tight.", 0.5),
                     ("kcq_bleached_light", "Bleached Light", "A knot of the polyp's glow that didn't go out when it "
                      "died. It's the wrong colour for light, grey-white, and it flickers in a slow pattern.", 0.5)],
    "Garden Octopus": [("kcq_lamp_pearl", "Stolen Lamp-Pearl", "A pearl the size of a plum with a soft light inside "
                        "it, tucked away in an octopus's den with a heap of shells.", 0.6)],
    "Crown-of-Thorns Devourer": [("kcq_seed_pearl", "Seed-Pearl", "A tiny pearl the Oaren plant in the beds to grow "
                                  "coral round. This one's been swallowed and spat up, and it's still whole.", 0.6)],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Throne Sentinel": [("kcq_sentinel_sigil", "A Sentinel's Sigil", "A disc of pearl from a sentinel's chest, "
                         "carved with a crowned eel. Underneath the eel, scratched out but still there, is an older "
                         "carving, and it glows faintly when you turn it in the light.", 0.12)],
}
STARTER_IDS = {"kcq_sentinel_sigil": "kcq_older_than_the_court"}
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_STARTER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_STARTER  # noqa: E402

_cyc = [419]


def _fits(r, prefix, lo, hi):
    import build_sea_coral_quests as B
    q = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=lo, level_max=hi, _prefix=prefix, _rewards=r)
    return not B.author_rewards(q, set())[3]


def R(prefix=None, lo=None, hi=None):
    r = None
    for _ in range(len(CYCLE)):
        r = list(CYCLE[_cyc[0] % len(CYCLE)])
        _cyc[0] += 1
        if prefix is None or _fits(r, prefix, lo, hi):
            return r
    return r


def Q(qid, title, giver, prefix, desc, objs, accept, done, nxt=None, zone=WALL, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, 60, 60))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 419
    out = []
    a = out.append
    IN = ["cw_the_wall_bell"]

    # =================================================================== THE WALL-BELL
    a(Q("cw_the_wall_bell", "The Wall-Bell", DANILO, "Wallbell",
        "Fizzik's brother Noz has hung a second bell off the top of the reef wall, below the Brink, and he swears it's "
        "better than Fizzik's. They haven't spoken since, which is how goblin brothers show they care. The divers "
        "working the Deep Coral rest there now, and Malia Fonoti scouts the ledges from it. Your pearl will carry "
        "you over the Brink, so go down and find the Wall-Bell on the Lip. Tell Malia I said the wall is hers to "
        "show you.",
        [explore(WALL_BELL, "The Wall-Bell, on the Lip", WALL)],
        "Over the Brink at the south of the Holdfasts. The bell's hanging off the cliff, so you can't miss it.",
        "The pearl reader sent you, so you've got the breath for it. Good, because the wall's no place for anyone "
        "who's counting their air. Drop your things, and I'll show you the ledges.",
        turn_in_npc_id=MALIA, zone=WALL, requires_quests=["kf_the_third_breath"]))

    # =================================================================== THE REEF WALL
    a(Q("cw_mapping_the_ledges", "Mapping the Ledges", MALIA, "Ledgewalker",
        "There are four ledges down the wall, and the second one is where the fans grow out over the blue like "
        "hands. Nenek wants it charted, because a diver who knows the ledges can rest on them. The lionfish have "
        "taken it, though, and their spines put two divers in Noz's bunks this week. Back home we'd never swim near "
        "a lionfish, and here they come looking for you. Chart the Fan Ledges and thin out the Ledge Lionfish while "
        "you're down there.",
        [explore(FAN_LEDGES, "The Fan Ledges", WALL), k("Ledge Lionfish", 8, WALL)],
        "Go down the ramp at the east end of the Lip. Don't touch the spines, even the dead ones.",
        "Charted, and the fans are safe to rest on again. Nenek will have that chart on her wall by tomorrow, next "
        "to the one of the lagoon.", requires_quests=IN))
    a(Q("cw_sharks_on_the_run", "Sharks on the Run", MALIA, "Sharkrunner",
        "The third ledge is the one we call the Shark's Run, because the reef sharks patrol it end to end like "
        "they're paid to. One or two is just the reef, and they mostly leave a diver alone. This many means "
        "something's pushed them up off the deep, and they're hungry and they're not shy any more. I want to know "
        "what pushed them, but first I want them off my ledge. Go down to the Shark's Run and kill the Reef Sharks.",
        [k("Reef Shark", 10, WALL)],
        "Face them when they come, and never turn your back. A shark that's seen your face thinks twice.",
        "That's a lot quieter on the Run. They weren't fleeing anything with teeth, either, because sharks don't run from teeth. "
        "Something big and pale has been moving in the blue.", requires_quests=IN, nxt="cw_the_pale_shark"))
    # RAID LEVEL since 11 Dec 2026 (Kyle: "Make leviathan raid level perhaps"): this one learns her run, and the kill
    # is Bellkeeper Noz's weekly (tools/build_leviathan_raids.py)
    a(Q("cw_the_pale_shark", "The Pale Shark", MALIA, "Palewatcher",
        "I've seen her twice now, out in the blue between the ledges, and she's the length of Rizzle's boat. She's "
        "white all over, like something that's lived in the dark, and she doesn't make a sound when she passes. "
        "Noz says the old Deepcallers killed her once with a whole crew, and she came back up the wall the next "
        "season. I'm not sending you after her with a few friends and a hope. Go down to the Shark's Run where she "
        "hunts, watch for her from the ledge, and kill the Reef Sharks riding in her wake so we can see her coming.",
        [explore((81, 74), "Watch for the Pale Shark on the Shark's Run", WALL), k("Reef Shark", 6, WALL)],
        "When the small fish all vanish at once, she's close. Get your back against the wall and stay there.",
        "So she turns at the end of the Run and comes back along the same ledge every time. That's the first thing "
        "anybody's learned about her that's worth knowing. Noz is putting money on her every week now, if you can "
        "find a crew big enough.", elite=True))
    a(Q("cw_chains_and_kraits", "Chains and Kraits", TOTES, "Chainrigger",
        "The bell hangs off the Lip on four chains, and the sea kraits have decided the chain links are the best "
        "nests in the sea. They curl up in the links by the dozen, and they bite whoever comes to check the chains, "
        "which is me. Aunt Grindla says a rigger who's scared of snakes should find another trade. She's never been "
        "bitten by one, though. Clear the Banded Sea Kraits off the Lip and the ledges, so I can check my chains in "
        "peace.",
        [k("Banded Sea Krait", 10, WALL)],
        "They're slow out of the water and fast in it, which is the only kind of water we've got down here.",
        "Not one krait in the links this morning, and I checked every chain twice for fun. I'll tell Aunt Grindla "
        "it was all me.", requires_quests=IN))
    a(Q("cw_grouper_trouble", "Grouper Trouble", TOTES, "Supplyrunner",
        "We drop the bell's supplies down the wall in tins, and the groupers have worked out that the tins have food "
        "in them. They swallow them whole as they sink, tins and all, and then they just sit on the ledges looking "
        "pleased with themselves. Noz has been rationing the stew, and nobody's happy about it. Those tins cost "
        "money, and they're sealed, so the stuff inside is fine. Get the swallowed supplies back out of the Wall "
        "Groupers.",
        [fetch("kcq_bell_supplies", 6, "Swallowed Bell Supplies")],
        "The fat ones have eaten the most. You'll know them by the dents in their bellies.",
        "Six tins, slimy but sealed. Noz says the stew's back on, and he's even talking about dessert, which he's "
        "never once made.", requires_quests=IN))

    # =================================================================== THE CORAL GARDENS
    a(Q("cw_good_morning_in_light", "Good Morning in Light", HALIA, "Lightreader's",
        "East along the foot of the wall there's a reef that someone planted, with the coral in rows and the brain "
        "coral set out in rings. It's the Oaren's, and they tend it like my grandmother tended her taro. They're old "
        "and slow, and they speak in light, and they don't trust anybody who rushes. Go to their Lantern Grove in "
        "the middle of the gardens and just sit with them for a while. Don't do anything, and they'll decide about "
        "you.",
        [explore(GROVE, "The Lantern Grove", GARD)],
        "Go slowly, and keep your hands where they can see them. They'll watch your hands more than your face.",
        "They glowed gold when you sat down, and that's the colour for a guest. It took me a week to get gold. "
        "You've got a gift, or they're getting used to us.", zone=GARD, requires_quests=IN))
    a(Q("cw_thorns_in_the_beds", "Thorns in the Beds", HALIA, "Bedkeeper",
        "The crown-of-thorns have come up into the Oaren's beds, and they eat coral the way a fire eats grass. A "
        "single one can strip a bed bare in a night, and there are dozens. The Oaren just watch it happen, because "
        "they're too slow to fight anything and too gentle to try. I asked them in light if they wanted help, and "
        "they glowed a colour I'd never seen. I think it was yes. Go into the Tended Beds and kill the "
        "Crown-of-Thorns Devourers.",
        [k("Crown-of-Thorns Devourer", 10, GARD)],
        "Don't grab them, whatever you do. The thorns go through gloves.",
        "The beds are safe, and the Oaren have been glowing that new colour all afternoon. I'm going to call it "
        "thank you until somebody tells me otherwise.", zone=GARD, requires_quests=["cw_good_morning_in_light"]))
    a(Q("cw_the_coral_cutters", "The Coral-Cutters", HALIA, "Cuttersbane",
        "The Brine Court sends cutters into the gardens with coral saws, and they take the beds back to the "
        "Marches by the sackload. They're building something down there, and they're building it out of the "
        "Oaren's gardens. The Oaren won't fight them, and the naga know it, so they don't even post a guard. That's "
        "the part that makes me angry. Go into the gardens and kill the Brine Court Coral-Cutters.",
        [k("Brine Court Coral-Cutter", 8, GARD)],
        "They work the Tended Beds and the Spawning Terraces. Their saws are loud, so you'll hear them first.",
        "No saws in the gardens today. The Oaren replanted two beds before I'd even finished my tea, and they "
        "glowed at me the whole time.", zone=GARD, requires_quests=["cw_good_morning_in_light"]))
    a(Q("cw_something_pale", "Something Pale", JAHMU, "Pallidbane",
        "Dere's t'ings growin' on da east edge of da gardens dat ain't coral, mon. Dey're pale like bone, wit' one "
        "dark eye, and when you stand near dem you hear da same whisper dat was in Zabari's song-shell. Da Oaren "
        "won't go near dem, and dey go near everyt'ing. I want to know what dey are before dey spread. Go to da "
        "Lightless Shelf, kill da Pallid Polyps, and bring me pieces of dem.",
        [k("Pallid Polyp", 6, GARD), fetch("kcq_pallid_tissue", 5, "Pallid Tissue")],
        "Don't listen to dem, mon. If you hear your name, kill dat one first.",
        "Dis ain't from da sea. It's from somewhere under it, and it's lookin' up. I'll send pieces to Zabari, "
        "and she won't sleep tonight.", zone=GARD, requires_quests=IN, nxt="cw_the_lightless_shelf"))
    a(Q("cw_the_lightless_shelf", "The Lightless Shelf", JAHMU, "Shelfwalker",
        "Dose polyps grow on da Lightless Shelf, at da east end of da gardens, where da reef goes out over da deep. "
        "Below it dere's no light at all, except what da deep makes for itself. Halia says da Oaren call it a word "
        "she can't read, a flicker and den dark. I need to see where da whisper comes up from. Go out on da shelf "
        "to da very end and look down, and tell me what you see.",
        [explore(SHELF, "The end of the Lightless Shelf", GARD)],
        "Out to da very end of da tongue of reef. Don't lean, mon.",
        "Lights down dere, movin' slow, in colours, and somet'ing big turnin' over in da dark. Da whisper's comin' "
        "up from under dat. We'll need your pearl deeper before anybody goes to see.", zone=GARD))
    a(Q("cw_the_fourth_breath", "Coral That's Never Seen the Sun", HALIA, "Lightless",
        "Nenek sent word down the line, and your pearl's next deepening needs coral that's never seen the sun. "
        "There's only one place I know of where it grows, and that's under the Lightless Shelf, in the dark the "
        "pale things love. They've grown over all of it, so you'll have to cut it out from under them. The Oaren "
        "flickered when I asked, and I think they said be careful. Bring Lightless Coral off the Pallid Polyps up to "
        "Nenek at Pearlwatch, and she'll give you your fourth breath.",
        [fetch("kcq_lightless_coral", 4, "Lightless Coral")],
        "The coral's under the polyps, so they have to die first. Nenek's on the Diving Platform, as ever.",
        "It's warm, coral that's never seen the sun. Hold still while I work it in, and breathe slow. That's your "
        "fourth breath, child, and the dark below the Shelf is open to you.",
        turn_in_npc_id=NENEK, zone=GARD, requires_quests=["cw_the_lightless_shelf"]))

    # =================================================================== THE BRINE MARCHES
    a(Q("cw_the_pickets", "The Pickets", MALIA, "Picketbreaker",
        "South from the foot of the wall is the Brine Court's own ground, and they've got a picket line across the "
        "north of it like a fence. Their royal guard walk it in pairs, all pearl plate and glaives, and they've "
        "started coming up the wall to look at the bell. I don't like being looked at by people with glaives. "
        "Somebody has to push them back before they push us. Go down onto the Brine Marches, look over the Pickets, "
        "and kill the Brine Court Royal Guard.",
        [explore(PICKETS, "The Pickets", MARCH), k("Brine Court Royal Guard", 8, MARCH)],
        "The way down's at the west end of the foot. Watch their glaives, because they swing wide.",
        "They've pulled back behind the first trench, and none of them have come up the wall today. That's a good "
        "trade for a morning's work.", zone=MARCH, requires_quests=IN))
    a(Q("cw_the_eel_masters", "The Eel-Masters", JAHMU, "Eelbreaker",
        "Da naga breed eels in pens on da south side of deir ground, and da eel-masters train dem wit' whips. Dey "
        "grow 'em big and give 'em crowns of gold, and den dey set 'em on anyt'ing dey don't like. Dat's us, mon. "
        "Zabari says a troll who leaves da beasts alive and kills only da master is a fool. Go into da Spawning "
        "Pens and kill da Brine Court Eelmasters and da Crowned Eels.",
        [k("Brine Court Eelmaster", 6, MARCH), k("Crowned Eel", 8, MARCH)],
        "Da eels spark when dey bite, so don't let 'em get a grip on you, mon.",
        "Da pens are quiet. No eels comin' up da wall for a while, and I'll sleep better for it.", zone=MARCH,
        requires_quests=IN))
    a(Q("cw_the_tidecallers_song", "The Tidecallers' Song", JAHMU, "Songbreaker",
        "Da tidecallers sing on da Crowned Way every night, and it's da same song dat was in da shell. Da queen's "
        "words on top, and da whisper underneat'. Dey don't know what dey're singin', I t'ink, or dey wouldn't sing "
        "it so loud. Dat song's callin' somet'ing, and I want it stopped. Swim south to da Crowned Way and kill da Brine "
        "Court Tidecallers.",
        [k("Brine Court Tidecaller", 8, MARCH)],
        "Stop up your ears if dey start singin'. I mean it, mon.",
        "No singin' tonight. Da whisper's still dere, but it's quieter wit'out da song to carry it.", zone=MARCH,
        requires_quests=["cw_something_pale"]))
    a(Q("cw_the_throne_door", "The Throne Door", TOTES, "Doorwatch",
        "At the south of the Marches, down the Crowned Way, there's a door set into a cliff of coral, and Aunt "
        "Grindla wants to know how big it is. She's thinking about salvage, because she's always thinking about "
        "salvage. Malia says it's the Coral Throne, where the queen herself sits, and nobody comes out of it who "
        "wasn't born there. I'd rather you looked than me. Go down the Crowned Way to the Throne Door, take a good "
        "look and come back and tell me.",
        [explore(THRONE_DOOR, "The Throne Door", MARCH)],
        "It's down the middle of the Marches, over the second trench, and please don't knock.",
        "Twice the height of the bell, black coral and pearl, and violet light between the doors. Aunt Grindla "
        "will be thrilled, and I'm going to tell her it's locked.", zone=MARCH,
        requires_quests=["cw_the_pickets"]))
    a(Q("kcq_older_than_the_court", "Older Than the Court", "item:kcq_sentinel_sigil", "Sigilbearer",
        "The sigil's pearl, carved with the Brine Court's crowned eel. Under the eel there's an older carving, "
        "scratched out but not quite gone, a spiral of small circles that glows faintly when you tilt it toward "
        "the light. The sentinels that guard the Crowned Way wear these, and the columns of the way are older than "
        "the naga too. Somebody was here before the Court. Take the sigil to Light-Reader Halia at the Wall-Bell, "
        "because she reads the Oaren's light.",
        [deliver("kcq_sentinel_sigil", "The sigil taken to Light-Reader Halia")],
        "Halia's at the Wall-Bell on the Lip. Keep it out of the light on the way, or it'll keep glowing.",
        "Those circles are Oaren light, frozen in pearl. That's their word for home. The Brine Court's sitting on "
        "an Oaren city, and they've scratched out the name.", turn_in_npc_id=HALIA, zone=MARCH))
    # =================================================================== TIDELIGHT (the Oaren's city, 10 Dec 2026)
    a(Q("cw_the_city_of_light", "The City of Light", SPEAKER, "Citylight",
        "You've walked in our grove and you've helped Halia's garden, so the Light-Speaker of the grove says you're "
        "a friend, and a friend may see the city. There's a city of ours beyond the gardens, and we call it Tidelight. "
        "Very few of the surface folk have seen it, and fewer have been asked. The First Light keeps the city, and "
        "she's asked to meet the one who glows gold for a guest. Take the path out of the gardens to Tidelight, and "
        "go to the Court of Light.",
        [explore(COURT_OF_LIGHT, "The Court of Light", TIDE)],
        "The path leaves the gardens past the Tended Beds. When the ground turns to pale stone, you're nearly there.",
        "So you're the guest whose light the grove keeps talking about. Be welcome in Tidelight, and don't mind the "
        "children staring at you. Surface folk are louder than they know, and the little ones think it's wonderful. "
        "We'll lend you one of our seahorses while you're with us, so you don't have to swim everywhere like a fish "
        "that's lost its way.",
        turn_in_npc_id=FIRST_LIGHT, zone=TIDE, requires_quests=["cw_good_morning_in_light"]))
    CITY = ["cw_the_city_of_light"]
    a(Q("cw_bumpheads_in_the_beds", "Bumpheads in the Beds", CAPTAIN, "Bedwarden",
        "The bumpheads come through the Tended Beds like a herd of cattle and butt the coral to pieces for the "
        "polyps inside. Every bed they break takes a century to grow back, and we're not as many as we were. My "
        "wardens can turn one away, but they come in herds now, and they don't turn easily. That's because the Court "
        "has been driving them toward us, I think. Go out to the Tended Beds and kill the Bumphead Brutes.",
        [k("Bumphead Brute", 8, GARD)],
        "They'll charge with their heads down, so step aside and hit them as they pass.",
        "The beds are quiet, and my wardens can rest their spears tonight. You fight like the old stories say "
        "the surface folk fight, loudly and well.", zone=GARD, requires_quests=CITY))
    a(Q("cw_ink_in_the_grove", "Ink in the Grove", CAPTAIN, "Inkchaser",
        "Our lamps are pearls with light kept in them, and the octopuses have started stealing them from the "
        "grove's posts. They drag them back to their dens and sit on them like hens on eggs. Every lamp they take "
        "makes the grove darker, and darkness is where the pale things grow. A clever thief's still a thief, even with "
        "eight arms. Find the Garden Octopuses in the gardens and bring back the lamp-pearls they've stolen.",
        [fetch("kcq_lamp_pearl", 6, "Stolen Lamp-Pearls")],
        "They'll ink when they're hurt, so wait for the water to clear before you follow.",
        "Six lamps back on their posts, and the grove's as bright as it was when I was young. The octopuses will "
        "find something else to sit on.", zone=GARD, requires_quests=["cw_bumpheads_in_the_beds"]))
    a(Q("cw_the_pale_light", "The Pale Light", LIGHT_MAGE, "Palewise",
        "Every light in the sea means something, and our whole speech is built on knowing what. The pale things "
        "Jahmu's been hunting give off a light that means nothing, a slow grey pulse that isn't a word in any tongue "
        "we know. That frightens me more than teeth do. When it doesn't die with them, it can be held and studied. "
        "They grow on the Lightless Shelf, south-east of here. Bring me Bleached Light from the Pallid Polyps, so I can learn what it's trying to say.",
        [fetch("kcq_bleached_light", 5, "Bleached Light")],
        "It's not dangerous to carry, as far as I know. Don't stare into it for long, all the same.",
        "It's a pattern, and it repeats, and it isn't ours. Something taught the polyps to glow this way. I'll "
        "watch it every night until I understand it, or until it understands me.", zone=GARD,
        requires_quests=["cw_something_pale"]))
    a(Q("cw_the_wells_pearls", "The Well's Pearls", LIGHT_MAGE, "Wellkeeper",
        "Tidelight's Lightwell holds the great pearls that light the whole city, and every year the current carries "
        "a few out over the wall. The groupers on the ledges swallow anything that shines, and they've swallowed "
        "more than their share. Without those pearls, the far streets go dark early, and the old ones can't read the "
        "light to find their way home. Totes tells me you know the groupers well, and I'd rather ask you than my "
        "wardens. Bring back the Swallowed Well-Pearls "
        "from the Wall Groupers on the Reef Wall.",
        [fetch("kcq_well_pearl", 5, "Swallowed Well-Pearls")],
        "They're on the ledges below the Wall-Bell. The fat ones have swallowed the most.",
        "Dull, but they'll brighten in the well after a night or two. The far streets will be lit by the next "
        "tide, and the old ones will thank you in a light you won't understand.", zone=WALL, requires_quests=CITY))
    a(Q("cw_seed_pearls", "Seed-Pearls", ELDER_PEARL, "Seedbearer",
        "We grow the coral round seed-pearls, one in every bed, and it takes the coral a lifetime to close over "
        "them. The crown-of-thorns swallow the seeds along with the coral and spit them up wherever they wander. "
        "Every seed that's lost is a bed that won't be planted. The beds outlive all of us, and that's why we plant "
        "them. Find the Crown-of-Thorns Devourers and bring back the Seed-Pearls they've swallowed.",
        [fetch("kcq_seed_pearl", 6, "Seed-Pearls")],
        "They're slow, and they'll still be eating when you reach them. Mind the thorns.",
        "These will go back into the beds before the next tide turns. In a hundred years there'll be coral over "
        "them, and somebody will wonder who planted it.", zone=GARD, requires_quests=CITY))
    a(Q("cw_the_court_at_the_gate", "The Court at the Gate", WAR_LEADER, "Courtbreaker",
        "The Brine Court's royal guard has started coming up the Crowned Way in full armour, and they don't come "
        "to talk. Twice now they've reached the edge of the gardens before my wardens turned them back. We're not a "
        "warlike people, but we've been at war with the Court since before your grandparents were born. Now we need "
        "someone who fights the way they do. Go into the Brine Marches and kill the Brine Court Royal Guard.",
        [k("Brine Court Royal Guard", 8, MARCH)],
        "They're on the causeways in pairs, so pull one at a time if you can.",
        "That will keep them behind their causeways for a while. My wardens tell me you didn't flinch once, "
        "and they mean it as high praise.", zone=MARCH, requires_quests=CITY))
    a(Q("cw_sentinels_of_a_stolen_door", "Sentinels of a Stolen Door", WAR_LEADER, "Sentinelbane",
        "The sentinels that stand on the Crowned Way wear our carvings scratched over with the Court's eel. They "
        "guard the old road as if it were theirs, and they stand where our wardens stood once. Every one of them is "
        "an insult to the dead. The First Light won't say it aloud, but she wants them gone. Go down the Crowned Way "
        "and kill the Throne Sentinels.",
        [k("Throne Sentinel", 6, MARCH)],
        "They're slow and heavy. Don't trade blows with them, wear them down.",
        "The road's ours to walk again, for a little while. Some of my wardens went down to look at it, and they "
        "came back without a word.", zone=MARCH, requires_quests=["cw_the_court_at_the_gate"]))
    a(Q("cw_what_the_court_took", "What the Court Took", FIRST_LIGHT, "Courtsorrow",
        "The sentinels you put down wore our word for home, scratched over with the Court's eel. Nobody in Tidelight "
        "has said that word aloud in a very long time. There was a city before this one, and the Court is living in it now, "
        "in our halls, under our carvings. Some of us remember why we left, and we don't speak of it. Go to the "
        "Barracks of the Crowned Eel and see what they've done with our home.",
        [explore(BARRACKS, "The Barracks of the Crowned Eel", MARCH)],
        "Go quietly, and don't stay long. The queen's statue stands where ours stood.",
        "So it's still standing, and they've hung their eel over every door. Thank you for looking, when none of us "
        "could bear to. Don't ask me why we left it, friend, because that's the one thing I can't tell you.",
        zone=MARCH, requires_quests=["cw_sentinels_of_a_stolen_door"]))
    return out
