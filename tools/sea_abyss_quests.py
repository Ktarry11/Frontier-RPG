"""
The Darklight Abyss's quests (level 60, elite-heavy): the Last Bell, the Glow Plains, the fifth breath and the Lantern
Trench. Read by tools/build_sea_abyss_quests.py, which holds them to every rule before anything is written. The brief is
claude/underwater_zone_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: first person, five sentences and up, contractions, nobody giving more than four (Totes counts his
Coral quests), about 70% given in a hub (Pearlwatch, the Wall-Bell and the Last Bell), no escorts, nothing in the world
moves when a quest ends, a drop-started quest.

THE THREADS:
  THE BREATH. The fifth and last: a spark of the Abyss's glow, from the siphonophores' chains, set into the pearl by
    Nenek. It opens the trench.
  THE LAST BELL. Mother Gizzel's bell at the shelf's foot, and the three who work the Abyss from it.
  THE LEVIATHANS. The Lure on the plains (Hana) and the Trench Ghost (Tikka), each a group's kill.
  THE DEEP (hinted only, louder here): divers the whisper drowned and kept, wisps of wrong light, things coming up the
    trench, and an old diver's log. Nobody names what's at the bottom.
  THE OAREN. Their sealed door on the Lantern Floor, dark light-posts round it; nobody's opened it.

IN: off the Lightless Shelf (the fourth breath). OUT: the Lantern Floor and the sealed door (the heroic dungeon, later).
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

PW = "pearlwatch"
PLAINS, TRENCH = "glow_plains", "lantern_trench"

NENEK, TOTES = "pw_elder_diver", "cw_bell_rigger"
HANA, INES, TIKKA = "db_ama_hana", "db_surgeon_ines", "db_bone_seer"
HUB_GIVERS = {NENEK, TOTES, HANA, INES, TIKKA}
#: the Deepcallers' faction comes with the factions; until then nothing pays rep
FACTION_BY_GIVER = {}

# ---- places (each one is checked walkable from its map's way in)
LAST_BELL, CROSSING, VENTS = (62, 10), (44, 66), (124, 38)
LANTERN_FLOOR = (70, 136)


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
    "Vent Crawler": [("kdq_scalded_carapace", "Scalded Carapace", "A plate of a vent crawler's shell, still warm, "
                      "the inside crusted with something that glitters like metal.", 0.6)],
    "Darklight Siphonophore": [("kdq_darklight_spark", "Darklight Spark", "One bead of a siphonophore's chain, "
                                "still glowing in your hand, cold and steady as a star.", 0.5)],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Drowned Thrall": [("kdq_divers_log", "A Drowned Diver's Log", "A diver's log in an oilskin pouch, the pages "
                        "stuck together. The last entry is in a shaking hand, and it says the same three words over "
                        "and over.", 0.12)],
}
STARTER_IDS = {"kdq_divers_log": "kdq_the_last_entry"}
FACTION_BY_STARTER = {}

_cyc = [541]


def _fits(r, prefix, lo, hi):
    import build_sea_abyss_quests as B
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


def Q(qid, title, giver, prefix, desc, objs, accept, done, nxt=None, zone=PLAINS, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, 60, 60))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 541
    out = []
    a = out.append
    IN = ["db_the_last_bell"]
    DEEP = ["db_a_spark_of_the_glow"]

    # =================================================================== THE LAST BELL
    a(Q("db_the_last_bell", "The Last Bell", TOTES, "Lastbell",
        "You won't believe this, but there's a third bell, and it's at the bottom of the Lightless Shelf in the dark. "
        "Mother Gizzel built it, Fizzik and Noz's mother, to show her boys how a bell ought to be made. She lowered "
        "it down the shelf on a chain I rigged for her, and she rode down inside it, at her age. Hana Kaito's down "
        "there diving the plains, and she'll want company. Go down off the end of the Shelf and find the Last Bell.",
        [explore(LAST_BELL, "The Last Bell", PLAINS)],
        "Your pearl will take you now. Don't look for the bottom of the Shelf, just go down till you're there.",
        "Totes sent you down? Good, because I've been talking to myself for a week. My grandmother would've liked "
        "this place, I think. It's cold and dark and there's nobody to tell you how to dive.",
        turn_in_npc_id=HANA, zone=PLAINS, requires_quests=["cw_the_fourth_breath"]))

    # =================================================================== THE GLOW PLAINS
    a(Q("db_lights_in_the_dark", "Lights in the Dark", HANA, "Lanternbane",
        "Down here, a light means something's alive, and most of the time it means something's hungry. The "
        "lanternfish swim in shoals over the glowfields, and a diver who sees them thinks it's the bell's lamp. "
        "My first night, I followed one for an hour before I knew I was lost. Ama dive by feel and by breath, and "
        "it's harder when the dark keeps lying to you. Go out into the Glowfields and kill the Abyssal Lanternfish.",
        [k("Abyssal Lanternfish", 10, PLAINS)],
        "Their lights flash when they're about to bite. Watch the flash, not the fish.",
        "The glowfields are quieter, and the lights out there are only the coral now. I'll find my way home by "
        "them tonight.", requires_quests=IN))
    a(Q("db_the_rift_crossings", "The Rift Crossings", HANA, "Riftcrosser",
        "There's a rift through the middle of the plains, and below it there's nothing my lamp can find. Two "
        "crossings go over it, narrow and old, and the gulper eels wait in the rift under them with their mouths "
        "open. They swallow anything that drifts off the edge, and that'll be a diver one day. I'd like it not to be "
        "me. Find the western crossing over the Rift and kill the Gulper Eels that hunt under it.",
        [explore(CROSSING, "The western crossing over the Rift", PLAINS), k("Gulper Eel", 8, PLAINS)],
        "It's south of the bell, down the path through the glowfields. Keep to the middle of the crossing.",
        "The crossing's safe, or as safe as anything over a hole with no bottom. I walked it twice just to prove I "
        "could.", requires_quests=IN))
    a(Q("db_the_lure", "The Lure", HANA, "Lurewatcher",
        "Halia told me the Oaren speak in light, and I've seen a light out on the plains that looks just like "
        "theirs, but it isn't theirs at all. It hangs on a stalk in front of a mouth wider than this bell, and when "
        "you swim toward it "
        "the mouth closes. Two divers swam to it before I understood. I'll never forgive myself for not "
        "understanding sooner. Bring your strongest friends, find the angler they call the Lure, and kill it.",
        [boss("The Lure", PLAINS)],
        "Fight her where the glowfields are brightest, so you'll see the jaws open before they close.",
        "The light's gone out on the plains. I can't bring those divers back, but nobody else will follow it now, "
        "and that will have to be enough.", elite=True, requires_quests=["db_lights_in_the_dark"]))
    a(Q("db_specimens_from_the_vents", "Specimens from the Vents", INES, "Ventwise",
        "There's a field of vents to the east, black chimneys pouring out water hot enough to cook you, and life "
        "all round them that shouldn't exist at all. The crawlers there have shells with metal growing in them, "
        "real metal, out of the water. I'm a surgeon, not a naturalist, but I know impossible when I see it. If I'm "
        "right, the goblins will want to know before anybody else does. Go to the Vent Fields, have a look at them "
        "for me, and bring me shells off the Vent Crawlers.",
        [explore(VENTS, "The Vent Fields", PLAINS), fetch("kdq_scalded_carapace", 6, "Scalded Carapaces")],
        "Don't touch the chimneys, whatever you do. The water coming out of them is hotter than a kettle.",
        "Silver, and something darker under it that I can't name. The vents are making ore, and the crawlers are "
        "wearing it. The goblins are going to lose their minds when they hear.", requires_quests=IN))
    a(Q("db_smoke_and_fire", "Smoke and Fire", INES, "Smokebreaker",
        "Some of the smoke from the vents doesn't drift away like smoke ought to. It gathers itself up and moves, "
        "and it's hot enough to scald a diver through a suit. I took a burn off one last week that I'm still "
        "dressing. Elementals, Tikka calls them, and she says they're angry about something. Go into the Vent Fields "
        "and put down the Smoker Elementals before they spread.",
        [k("Smoker Elemental", 8, PLAINS)],
        "They're hard to see in the smoke, so watch for the water boiling round them.",
        "The vents are just vents again. I'll still keep my distance, because I'm a doctor and I know what burns "
        "look like.", requires_quests=["db_specimens_from_the_vents"]))
    a(Q("db_the_drowned_deepcallers", "The Drowned Deepcallers", TIKKA, "Drownedrest",
        "Dere are divers walkin' on da plains, mon, divers from Pearlwatch who went down years ago and never came "
        "up. Da whisper drowned dem and kept dem, and now dey walk da Sinkholes wit' deir knives still in deir "
        "hands. Nenek knew some of dem by name, and I've seen deir faces in da pictures on her wall. Dey can't rest, "
        "and dey'll take anyone who comes near. Go to da "
        "Sinkholes and put da Drowned Deepcallers to rest.",
        [k("Drowned Deepcaller", 8, PLAINS)],
        "Don't look at deir faces too long. Some of dem you might know from da pictures in Pearlwatch.",
        "Dey're restin' now, and I'll send deir names up to Nenek, every one I can read off deir gear. She'll want "
        "to sing for dem.", requires_quests=IN))
    a(Q("db_a_spark_of_the_glow", "A Spark of the Glow", HANA, "Glowsparked",
        "Nenek sent the last word down the line, and the trench needs one more breath from your pearl. It wants "
        "the Abyss's own light set into it, a spark that's never come from the sun. The siphonophores carry chains "
        "of it, beads of light that stay lit even when the creature's gone. My grandmother used to say the sea "
        "gives you what you need if you're patient. Bring Darklight Sparks off the Darklight Siphonophores up to "
        "Nenek at Pearlwatch, and she'll give you your last breath.",
        [fetch("kdq_darklight_spark", 4, "Darklight Sparks")],
        "They're drifting over the glowfields and the rift. The beads that still glow after it dies are the ones you "
        "want.",
        "It's cold as a star, child. Hold still while I work it in, and breathe slow, slower than that. That's your "
        "last breath, and there's nowhere in the sea it can't take you now. Come back to me.",
        turn_in_npc_id=NENEK, requires_quests=["db_the_rift_crossings"]))

    # =================================================================== THE LANTERN TRENCH
    a(Q("db_things_that_shouldnt_glow", "Things That Shouldn't Glow", INES, "Wispbane",
        "Everything down here glows for a reason, to hunt or to hide or to find a mate. In the trench there are "
        "lights with no reason at all, no body under them, drifting and turning to follow you. I watched one lead a "
        "lanternfish off a ledge, and it didn't even eat it. That's not biology, and I don't have a word for what it "
        "is. Go down into the trench and destroy the Whisper Wisps.",
        [k("Whisper Wisp", 8, TRENCH)],
        "They'll try to lead you off the ledges. Keep your eyes on your feet.",
        "Gone, and the trench is darker for it, which is a strange thing to be glad of. I've started a new chapter "
        "in my notes, and it's titled things I can't explain.", zone=TRENCH, requires_quests=DEEP))
    a(Q("db_the_lantern_floor", "The Lantern Floor", INES, "Floorwalker",
        "Tikka says the trench goes all the way down to a floor of stone, laid by hand, with a door in it. She says "
        "the Oaren made it, and the Oaren lights round it have all gone dark. A door at the bottom of the sea is "
        "the most interesting thing I've ever heard of, and I'd give my right hand to see it. I'd rather keep my "
        "right hand, though, so I'm asking you. Go down the trench to the Lantern Floor and tell me what you find.",
        [explore(LANTERN_FLOOR, "The Lantern Floor", TRENCH)],
        "It's at the very bottom, down every ledge. Count them as you go, so you can count them back up.",
        "Shut from the inside, you say, and dark light-posts all round it. Somebody sealed themselves in down there, "
        "and I don't think they were hiding from the naga.", zone=TRENCH,
        requires_quests=["db_things_that_shouldnt_glow"]))
    a(Q("db_up_from_below", "Up From Below", TIKKA, "Deepward",
        "Somet'ing's sendin' t'ings up da trench, mon. Little ones dat whisper, all mouths and arms, and big ones "
        "dat crawl up da ledges and pull divers off. Dey come from below da Whisperin' Ledges, and dey come more "
        "every night. Da loa won't answer me down here, so I'm askin' you instead. Go down to da Whisperin' Ledges "
        "and kill da Whisperspawn and da Trench Horrors.",
        [k("Whisperspawn", 8, TRENCH), k("Trench Horror", 4, TRENCH)],
        "Da horrors come up from under da ledges, so don't stand near da edge when you fight dem.",
        "Fewer of dem comin' up tonight. Whatever sends dem knows we're here now, and I can feel it lookin'.",
        zone=TRENCH, requires_quests=DEEP))
    a(Q("db_kept", "Kept", TIKKA, "Thrallbreaker",
        "In da trench dere are more drowned, and dese ones are older, mon, much older dan Pearlwatch. Sailors, "
        "fishermen, folk from ships dat sank before anybody up dere was born. Da whisper kept dem all dis time, "
        "walkin' up and down da ledges like dey're on watch. Dat's da cruelest t'ing I've ever seen. Go down da "
        "trench and set da Drowned Thralls free.",
        [k("Drowned Thrall", 10, TRENCH)],
        "Dey don't feel pain no more, so don't wait for dem to fall, just keep swingin'.",
        "Free, every one of dem, after all dis time. I'll sing for dem tonight, de old way, even if da loa don't "
        "listen.", zone=TRENCH, requires_quests=DEEP))
    a(Q("db_the_trench_ghost", "The Trench Ghost", TIKKA, "Ghostbane",
        "Dere's somet'ing in da trench as long as da trench, pale as bone, wit' fins like torn sails. It don't make "
        "a sound, mon, not one, and it comes up da ledges and takes whoever it likes. Da Oaren lights went dark "
        "round dat door, and I t'ink it's been guardin' it ever since. Nobody kills it alone, so bring friends. Go "
        "down da trench and kill da Trench Ghost.",
        [boss("The Trench Ghost", TRENCH)],
        "When da motes go dark round you, it's passin' over. Dat's your warnin', and it's da only one.",
        "It's gone, and da trench is quiet for da first time since I came down. Da whisper's still dere, though, "
        "under everyt'ing, and now it's waitin' for us.", zone=TRENCH, elite=True,
        requires_quests=["db_up_from_below"]))
    a(Q("kdq_the_last_entry", "The Last Entry", "item:kdq_divers_log", "Logkeeper",
        "The log's oilskin has kept the pages dry for longer than you'd think possible. It belonged to a pearl "
        "diver from Pearlwatch, from a generation before Nenek, and the early entries are about pearls and weather "
        "and a girl he liked. Then he starts writing about a sound under the water, and the writing gets worse. The "
        "last page is the same three words over and over, and they're in no language you know. Bone-Seer Tikka at "
        "the Last Bell reads the old signs, so take the log to her.",
        [deliver("kdq_divers_log", "The log taken to Bone-Seer Tikka")],
        "Tikka's at the Last Bell, at the foot of the Shelf. Don't read the last page aloud on the way.",
        "I know dose words, mon, and I wish I didn't. Dey're not a language, dey're a name, and it's da name of "
        "what's down dere. I won't say it, and you shouldn't eider.", turn_in_npc_id=TIKKA, zone=TRENCH))
    return out
