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
HUB_GIVERS = {NENEK, DANILO, MALIA, JAHMU, HALIA, TOTES}
#: the Deepcallers' faction comes in build order step 5; until then nothing pays rep
FACTION_BY_GIVER = {}

# ---- places (each one is checked walkable from its map's way in)
WALL_BELL, FAN_LEDGES = (32, 18), (104, 42)
GROVE, SHELF = (78, 58), (132, 86)
PICKETS, THRONE_DOOR = (84, 22), (80, 104)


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
                      "slimy, still sealed. It went down a grouper whole and came back up the hard way.", 0.6)],
    "Pallid Polyp": [("kcq_pallid_tissue", "Pallid Tissue", "A scrap of the pale thing, cold and soft. Held close "
                      "to your ear, it seems to murmur.", 0.6),
                     ("kcq_lightless_coral", "Lightless Coral", "A branch of coral that's grown in the dark its whole "
                      "life, black-blue and faintly warm, the polyps on it closed tight.", 0.5)],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Throne Sentinel": [("kcq_sentinel_sigil", "A Sentinel's Sigil", "A disc of pearl from a sentinel's chest, "
                         "carved with a crowned eel. Underneath the eel, scratched out but still there, is an older "
                         "carving, and it glows faintly when you turn it in the light.", 0.12)],
}
STARTER_IDS = {"kcq_sentinel_sigil": "kcq_older_than_the_court"}
FACTION_BY_STARTER = {}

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
    a(Q("cw_the_pale_shark", "The Pale Shark", MALIA, "Palewatcher",
        "I've seen her twice now, out in the blue between the ledges, and she's the length of Rizzle's boat. She's "
        "white all over, like something that's lived in the dark, and she doesn't make a sound when she passes. "
        "She's why the reef sharks came up, and she'll take a diver off a ledge one day without anyone hearing a "
        "thing. Nobody takes her alone, so bring the strongest friends you've got. Go down the wall and kill the "
        "Pale Shark.",
        [boss("The Pale Shark", WALL)],
        "She comes up out of the blue on any ledge. When the small fish all vanish at once, she's close.",
        "She's gone, and the sharks are already drifting back down to the deep. I'll be telling my children about "
        "you, and they'll think I've made you up.", elite=True))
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
        "Da naga breed eels in pens on da west side of deir ground, and da eel-masters train dem wit' whips. Dey "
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
        "it so loud. Dat song's callin' somet'ing, and I want it stopped. Go down da Crowned Way and kill da Brine "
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
    return out
