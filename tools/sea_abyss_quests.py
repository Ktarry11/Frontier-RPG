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
#: Lastglow, the Oaren's vigil (tools/build_sea_lastglow_people.py): a town on its own map, so a hub
LG = "lastglow"
GUEST, HUNTER, WARDEN = "lg_guest_keeper", "lg_deep_hunter", "lg_vigil_warden"
WARD, MOURNER, SCOUT, DOOR = "lg_ward_keeper", "lg_mourner", "lg_scout", "lg_door_keeper"
#: the second tide (11 Dec 2026): Lastglow's townsfolk
KENJI, VEX, WOUNDED = "lg_tf_earth_photographer", "lg_tf_goblin_listener", "lg_tf_oaren_wounded_warden"
COUNTER, STONE_READER, LAMP_BEARER = "lg_tf_oaren_counter", "lg_tf_oaren_stone_reader", "lg_tf_oaren_lamp_bearer"
HUB_GIVERS = {NENEK, TOTES, HANA, INES, TIKKA, GUEST, HUNTER, WARDEN, WARD, MOURNER, SCOUT, DOOR, KENJI, VEX, WOUNDED,
              COUNTER, STONE_READER, LAMP_BEARER}
#: the Deepcallers' faction comes with the factions; until then nothing pays rep
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_GIVER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_GIVER  # noqa: E402

# ---- places (each one is checked walkable from its map's way in)
LAST_BELL, CROSSING, VENTS = (62, 10), (44, 66), (124, 38)
LANTERN_FLOOR = (70, 136)
TRENCH_WINDOW, EAST_CROSSING, GHOSTS_HOLLOW = (64, 70), (122, 66), (30, 60)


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
                                "still glowing in your hand, cold and steady as a star.", 0.5),
                               ("kdq_ward_bead", "Ward-Bead", "A cluster of a siphonophore's stinging beads, gone "
                                "still. Held near the Watchfire's ward, it hums faintly.", 0.5)],
    "Whisper Wisp": [("kdq_stolen_light", "Stolen Light", "A flicker of true Oaren light the wisp was carrying, "
                      "soft and blue-gold, cupped in your hands like a moth.", 0.6)],
    # the second tide (11 Dec 2026)
    "Gulper Eel": [("kdq_sketchbook", "Kenji's Sketchbook", "A waterproofed sketchbook, very slightly digested. The "
                    "drawings inside are beautiful, and one of them is of the eel that swallowed it.", 0.5)],
    "Drowned Thrall": [("kdq_carved_stone", "Carved Old Stone", "A flat stone carved with Oaren spirals, worn soft. "
                        "The thralls carry them up from somewhere below, clutched like they mean something.", 0.6)],
    "Abyssal Lanternfish": [("kdq_soft_light", "A Soft Light", "The little lamp from a lanternfish's brow, still "
                             "glowing a warm, kind gold.", 0.6)],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Drowned Thrall": [("kdq_divers_log", "A Drowned Diver's Log", "A diver's log in an oilskin pouch, the pages "
                        "stuck together. The last entry is in a shaking hand, and it says the same three words over "
                        "and over.", 0.12)],
}
STARTER_DROPS["Drowned Deepcaller"] = [("kdq_engraved_ring", "An Engraved Ring", "A diver's ring of tarnished "
                                        "silver, engraved inside the band: To Tomas, come home. M.", 0.12)]
STARTER_IDS = {"kdq_divers_log": "kdq_the_last_entry", "kdq_engraved_ring": "kdq_come_home"}
try:                                    # the Deepcallers and the Oaren (tools/sea_faction_map.py)
    from sea_faction_map import FACTION_BY_STARTER  # noqa: E402
except ImportError:
    from tools.sea_faction_map import FACTION_BY_STARTER  # noqa: E402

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
    # RAID LEVEL since 11 Dec 2026 (Kyle: "Make leviathan raid level perhaps"): this one finds where she hunts, and the
    # kill is Lastglow's Deep-Hunter's weekly (tools/build_leviathan_raids.py)
    a(Q("db_the_lure", "The Lure", HANA, "Lurewatcher",
        "Halia told me the Oaren speak in light, and I've seen a light out on the plains that looks just like "
        "theirs, but it isn't theirs at all. It hangs on a stalk in front of a mouth wider than this bell, and when "
        "you swim toward it the mouth closes. Two divers swam to it before I understood, and I'll never forgive "
        "myself for not understanding sooner. The Oaren say it's too big for any small group, and I believe them now. "
        "Go out to the Glowfields, find where its light hangs, and kill the Abyssal Lanternfish that follow it about, so we "
        "know its hunting ground.",
        [explore((55, 35), "Find where the Lure's light hangs in the Glowfields", PLAINS),
         k("Abyssal Lanternfish", 8, PLAINS)],
        "Don't swim toward any light that's alone. Swim round it, and count the teeth if you can.",
        "So it hunts the brightest part of the fields, where a light like that blends in. Lastglow's Deep-Hunter "
        "wants it dead more than anybody does, and she says she'll go after it every week with anyone who'll come.",
        elite=True, requires_quests=["db_lights_in_the_dark"]))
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
        "and dey'll take anyone who comes near. Swim south to da "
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
        "is. Go south and down into the trench, to the Descent, and destroy the Whisper Wisps.",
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
        "every night. Da loa won't answer me down here, so I'm askin' you instead. Swim south, all da way down to da Whisperin' Ledges, "
        "and kill da Whisperspawn and da Trench Horrors.",
        [k("Whisperspawn", 8, TRENCH), k("Trench Horror", 4, TRENCH)],
        "Da horrors come up from under da ledges, so don't stand near da edge when you fight dem.",
        "Fewer of dem comin' up tonight. Whatever sends dem knows we're here now, and I can feel it lookin'.",
        zone=TRENCH, requires_quests=DEEP))
    a(Q("db_kept", "Kept", TIKKA, "Thrallbreaker",
        "In da trench dere are more drowned, and dese ones are older, mon, much older dan Pearlwatch. Sailors, "
        "fishermen, folk from ships dat sank before anybody up dere was born. Da whisper kept dem all dis time, "
        "walkin' up and down da ledges like dey're on watch. Dat's da cruelest t'ing I've ever seen. Go south, down da "
        "trench to da Trench Mouth, and set da Drowned Thralls free.",
        [k("Drowned Thrall", 10, TRENCH)],
        "Dey don't feel pain no more, so don't wait for dem to fall, just keep swingin'.",
        "Free, every one of dem, after all dis time. I'll sing for dem tonight, de old way, even if da loa don't "
        "listen.", zone=TRENCH, requires_quests=DEEP))
    # RAID LEVEL since 11 Dec 2026 (Kyle: "Make leviathan raid level perhaps"): this one finds its hollow, and the kill
    # is Lastglow's Deep-Hunter's weekly (tools/build_leviathan_raids.py)
    a(Q("db_the_trench_ghost", "The Trench Ghost", TIKKA, "Ghostbane",
        "Dere's somet'ing in da trench as long as da trench, pale as bone, wit' fins like torn sails. It don't make "
        "a sound, mon, not one, and it comes up da ledges and takes whoever it likes. Da Oaren lights went dark "
        "round dat door, and I t'ink it's been guardin' it ever since. My bones say it's too much for a handful of "
        "us, and my bones ain't been wrong yet. Go down to da Ghost's Hollow where it rests, and kill da Whisper "
        "Wisps dat drift round it, so we can see what it's guardin'.",
        [explore((28, 57), "Find the Trench Ghost's resting place in the Ghost's Hollow", TRENCH),
         k("Whisper Wisp", 6, TRENCH)],
        "When da motes go dark round you, it's passin' over. Dat's your warnin', and it's da only one.",
        "It rests in da Hollow, under da Oaren warnings, and now we know dat. Killin' it'll take a war party, and "
        "da Deep-Hunter in Lastglow is lookin' for one every week. Da whisper's still dere, under everyt'ing, and "
        "it's waitin' for us.", zone=TRENCH, elite=True,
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
    # =================================================================== LASTGLOW (the Oaren's vigil, 10 Dec 2026)
    a(Q("db_the_trench_window", "The Trench Window", GUEST, "Vigilant",
        "Everyone who reaches Lastglow is shown the Window first, before they're given a stone to rest on. It's the "
        "lip of old stone at the south of the vigil, and from it you can see the trench go down and down. We keep "
        "this vigil because of what's down there. You can't understand Lastglow until you've seen it, so go and "
        "look. Walk to the Trench Window, look down, and then speak to the scout who keeps watch there.",
        [explore(TRENCH_WINDOW, "The Trench Window", LG)],
        "It's south of the Watchfire, past the stones. Don't lean too far over the edge.",
        "You've seen it, then, and now you know why we're here. On a still night there's a light at the very "
        "bottom, and it isn't ours. Count the lights with me sometime, and you'll see why I stopped sleeping.",
        turn_in_npc_id=SCOUT, zone=LG, requires_quests=IN))
    VIGIL = ["db_the_trench_window"]
    a(Q("db_dim_your_light", "Dim Your Light", HUNTER, "Dimlight",
        "The siphonophores drift over the plains in long chains, and every bead of them stings. They've started "
        "drifting closer to Lastglow, toward our lights, and the young watchers keep swimming out to look at them. "
        "Two of them came back stung so badly their light went out for a week. A hunter dims her light and waits, "
        "and then she strikes. Go out on the Glow Plains and kill the Darklight Siphonophores.",
        [k("Darklight Siphonophore", 8, PLAINS)],
        "They'll sting anything that glows, so keep your own lamp shuttered.",
        "The chains are thinner near the vigil now, and the young ones will have to find something else to stare "
        "at. You hunt well for someone so bright.", requires_quests=VIGIL))
    a(Q("db_hagfish_on_the_ledges", "Hagfish on the Ledges", HUNTER, "Hagbane",
        "On the trench's ledges there are hagfish, and they knot themselves round anything that's fallen and slime "
        "the water so thick a diver can't see. When a warden falls on the ledges, they're on him before he can "
        "rise. We lost a warden that way at the turn of the year. They aren't clever, but there are a great many of "
        "them. Go down into the Lantern Trench and kill the Trench Hagfish.",
        [k("Trench Hagfish", 10, TRENCH)],
        "When the water clouds, back away and let it clear. They're easy to hit once you can see them.",
        "The ledges are cleaner, and the wardens can walk them without slipping. That warden's light is dimmed "
        "for him on the Steps every night, and tonight it'll burn a little brighter.", zone=TRENCH,
        requires_quests=DEEP + VIGIL))
    a(Q("db_the_eastern_crossing", "The Eastern Crossing", WARDEN, "Crossingwatch",
        "Hana watches the western crossing over the Rift, and the vigil watches the eastern one. It's narrower, and "
        "the gulpers under it have grown fat on what falls. My wardens cross it every month on the way home to "
        "Tidelight, and every month I count them across. Last month the count came up one short. Go to the eastern "
        "crossing over the Rift and kill the Gulper Eels hunting under it.",
        [explore(EAST_CROSSING, "The eastern crossing over the Rift", PLAINS), k("Gulper Eel", 6, PLAINS)],
        "It's south-east of the Last Bell, past the vents. Keep to the middle and don't look down.",
        "I'll count my wardens across again next month, and this time I think the count will hold. That's all a "
        "warden ever wants.", requires_quests=VIGIL))
    a(Q("db_beads_for_the_ward", "Beads for the Ward", WARD, "Wardbead",
        "The pearls that circle me hold the Watchfire's ward, and the ward keeps the vigil safe. Lately something's "
        "been pressing on it from below, and the pearls are wearing thin. A siphonophore's beads hum at the same "
        "pitch as the ward, and they can be strung in among the pearls to bear some of the weight. It's an old "
        "trick, older than me, and I'm very old. Bring me Ward-Beads off the Darklight Siphonophores.",
        [fetch("kdq_ward_bead", 6, "Ward-Beads")],
        "The beads that are still humming are the ones I need. The dead ones aren't any use to me.",
        "There, and the ward's lighter already. Whatever's pressing on it from below will have to push a great deal "
        "harder now. Don't tell the young watchers how heavy it was, because they'd worry.",
        requires_quests=VIGIL))
    a(Q("db_lights_for_the_lost", "Lights for the Lost", MOURNER, "Mourning",
        "When one of us dies, our light doesn't go out at once, but drifts for a while. We gather it up and bring "
        "it to the Steps. The wisps in the trench have been gathering our lights before we can, and carrying them "
        "about like trophies. Those lights belong to the dead, and the dead belong to us. Go down into the trench "
        "and take back the Stolen Light the Whisper Wisps are carrying.",
        [fetch("kdq_stolen_light", 5, "Stolen Light")],
        "Hold the lights gently when you've got them. They're all that's left of somebody.",
        "Five of ours, home on the Steps where they ought to be. We'll sit with them tonight in silence, and "
        "you're welcome to sit with us.", zone=TRENCH, requires_quests=DEEP + VIGIL))
    a(Q("db_the_ghosts_hollow", "The Ghost's Hollow", SCOUT, "Hollowscout",
        "There's a hollow on the trench's west side where the ghost used to rest between its hunts. I went down to "
        "it once, with my light almost out, and I heard the whisper say a word I knew. I came back up faster than "
        "I've ever swum. Now that the ghost's gone, I need to know if the hollow's empty or if something else has "
        "moved in. Go down to the Ghost's Hollow in the trench and see what's there.",
        [explore(GHOSTS_HOLLOW, "The Ghost's Hollow", TRENCH)],
        "It's on the west side of the Descent, below the second ledge. Go dark before you go in.",
        "Empty, you say, and the stone's scratched with marks you can't read. Those are our marks, and they're "
        "warnings. Somebody went down there long before the ghost did, and they wanted us to stay away.",
        zone=TRENCH, requires_quests=["db_the_trench_ghost", "db_the_trench_window"]))
    a(Q("db_at_the_sealed_door", "At the Sealed Door", DOOR, "Doorkeeper",
        "You've seen the door at the bottom, and you've seen the dark posts round it. Those posts were lit once, "
        "every one, by the ones who went inside and shut it behind them. My light's been dim for them ever since, "
        "because I'm the last who remembers their names. Go back down to the Lantern Floor and stand before the "
        "door for me, because my light's too dim to make the journey now. Then come back and tell me it's still shut.",
        [explore(LANTERN_FLOOR, "The Lantern Floor", TRENCH)],
        "Don't touch the door, and don't call out. Just stand there a while, and then come home.",
        "Still shut, and still quiet. That's what I needed to hear. One day it'll open, and on that day I hope "
        "it's you standing there, because you came back when I asked.", zone=TRENCH,
        requires_quests=["db_the_lantern_floor", "db_the_trench_window"]))

    # =================================================================== THE SECOND TIDE (11 Dec 2026)
    # Kyle: "abundant quests. Things to do... I want the zones to be fun". Lastglow's townsfolk and its vigil.
    a(Q("db_drawings_of_the_deep", "Drawings of the Deep", KENJI, "Sketcher's",
        "I photographed the deep sea for a museum in Tokyo, and none of my cameras work down here. So I draw "
        "everything instead, and the Oaren glow at the drawings, which I've decided to take as praise. I've drawn "
        "Lastglow a hundred times, but I've never been out on the plains long enough to draw them properly. "
        "Would you go and look at the Vent Fields, the Rift and the Sinkholes for me, and remember them well? "
        "Come back and describe them, and I'll draw what you saw.",
        [explore(VENTS, "Look hard at the Vent Fields", PLAINS),
         explore((84, 60), "Look hard at the Rift", PLAINS),
         explore((84, 92), "Look hard at the Sinkholes", PLAINS)],
        "Notice the colours first and the shapes after. Shapes I can guess, but I can't guess colours down here.",
        "Orange vents in black smoke, a blue rift like a crack in glass, and sinkholes with nothing at the "
        "bottom. I've drawn all three, and I've put you in the corner of each one, small, for scale.", zone=PLAINS,
        nxt="db_the_one_that_got_away"))
    a(Q("db_the_one_that_got_away", "The One That Got Away", KENJI, "Sketchbound",
        "I went out to draw the Rift myself, because your description made me brave, and a Gulper Eel came up out of "
        "the dark and swallowed my sketchbook whole. Not me, the sketchbook, which I'm told is lucky. Three months "
        "of drawings were in it, including the only good one of the Watchfire I've ever done. The Oaren say the "
        "gulpers keep what they swallow for a long while. Please go to the Rift, kill the Gulper Eels and see if "
        "one of them still has my sketchbook.",
        [k("Gulper Eel", 8, PLAINS), fetch("kdq_sketchbook", 1, "Kenji's Sketchbook")],
        "It's oilskin, so it'll have kept, probably. It's got a red cord round it, if that helps.",
        "Every page is still there, and the Watchfire's the best it's ever been, because it's been inside an eel and "
        "come out again. I've drawn the eel too, the one that had it, and it looks very surprised.", zone=PLAINS,
        requires_quests=["db_drawings_of_the_deep"]))
    a(Q("db_what_the_trench_hums", "What the Trench Hums", VEX, "Listener's",
        "Fizzik's mother sent me down to listen for leaks in the Last Bell, and now I listen to the trench instead. "
        "It hums all night, and I'm the only goblin who'll admit it. The hum's not the same everywhere, though. It's "
        "different on the Trench Lip, different on the Descent and different again on the Whispering Ledges, like "
        "three notes of the same song. Go and listen at each one for me, and tell me which is loudest.",
        [explore((73, 12), "Listen on the Trench Lip", TRENCH), explore((64, 48), "Listen on the Descent", TRENCH),
         explore((73, 105), "Listen on the Whispering Ledges", TRENCH)],
        "Don't hum back. I did that once, and I couldn't stop for a whole day.",
        "Loudest on the ledges, quietest on the Lip, and the middle one changes when you're not looking at it. I've "
        "written it down. Fizzik's mother will think I've gone strange, and she's probably right.", zone=TRENCH))
    a(Q("db_an_arms_light", "An Arm's Light", WOUNDED, "Mender's",
        "Something came up the trench last month and took my arm's light with it. The menders say it'll come back, "
        "and I've stopped believing them, but I'd like to know the thing that did it can't do it to anyone else. "
        "It was one of the Trench Horrors, from the Whispering Ledges, and they come up the trench in the dark "
        "when the vigil's thinnest. My spear arm doesn't work, so I can't go. Go down to the ledges and kill the "
        "horrors there for me.",
        [k("Trench Horror", 8, TRENCH)],
        "They reach for your light first. If you've got any to spare, keep it covered.",
        "Something odd happened while you were down there, and I don't want to say it too loudly in case it stops. "
        "My arm's glowing again, just a little, at the fingertips. The menders are insufferable about it.",
        zone=TRENCH))
    a(Q("db_the_count_goes_up", "The Count Goes Up", COUNTER, "Counter's",
        "I count the lights that move in the trench every night, and I carve the count on a shell. The count's gone "
        "up every year for nine years, and this year it's gone up faster. Most of the new lights are Whisper Wisps "
        "and Whisperspawn, coming up from below the ledges where nobody goes. I don't know what to do about the "
        "count except make it smaller. Go down into the trench and kill the wisps and the whisperspawn, so tonight's "
        "shell has a smaller number on it.",
        [k("Whisperspawn", 8, TRENCH), k("Whisper Wisp", 6, TRENCH)],
        "Count them as you go, if you like. I won't, because I've counted enough this year.",
        "A smaller number than last night, for the first time in nine years. I've carved it very carefully. It'll "
        "go up again, but I've got one shell that went the other way, and I'll keep it.", zone=TRENCH))
    a(Q("db_they_were_happy", "They Were Happy", STONE_READER, "Stonereader's",
        "These old stones were laid by Oaren who lived down here before the vigil, and the carvings say they were "
        "happy. They don't say what happened next. The Drowned Thralls that climb up the trench carry carved "
        "stones like these, clutched against their chests, and nobody's ever taken one to see what it says. I'd "
        "like to read them. Go down to the trench, put the thralls to rest, and bring me the Carved Old Stones "
        "they carry.",
        [k("Drowned Thrall", 8, TRENCH), fetch("kdq_carved_stone", 5, "Carved Old Stones")],
        "Don't drop them. They've been carried a long way by someone who couldn't let go.",
        "They say the same as mine, that they were happy, over and over. Not one of them says what happened next. "
        "I think whoever carved them couldn't bear to.", zone=TRENCH))
    a(Q("db_the_long_walk_down", "The Long Walk Down", LAMP_BEARER, "Lampwalker's",
        "I carry the watch-light's flame down to the trench's lip every night and back up every morning. It's a "
        "long walk in the dark, and I sing the whole way. This month the Trench Hagfish have taken to waiting on "
        "the Lip for whatever comes down with a light, and twice now they've nearly had the flame out of my hands. "
        "If the flame goes out, the vigil goes blind for a night. Go down ahead of me, clear the hagfish off the "
        "Lip, and wait there till you see me coming.",
        [k("Trench Hagfish", 8, TRENCH), explore((73, 12), "Wait for the lamp-bearer on the Trench Lip", TRENCH)],
        "You'll hear me before you see me. I sing badly, but I sing loudly.",
        "Down and back up with the flame still burning, and not a single hagfish. I sang you a verse on the way, "
        "a rude one, and I hope you didn't understand it.", zone=TRENCH))
    a(Q("db_relieve_the_vigil", "Relieve the Vigil", WARDEN, "Vigilant",
        "The vigil holds the trench in shifts, a month at a time, and the wardens on the Ghost's Hollow watch have "
        "had a long one. The Whisper Wisps gather in the Hollow whenever the Ghost is away, and they drift up toward "
        "the wardens' lights and drink them dim. A warden with a dim light can't see what's coming. I'd like to send "
        "a fresh watch down, but first the Hollow needs clearing. Go down and kill the wisps, so the new watch starts "
        "bright.",
        [k("Whisper Wisp", 10, TRENCH)],
        "If the motes go dark all at once, it's the Ghost coming home. Leave the Hollow when they do.",
        "The fresh watch went down bright and came back up brighter. The old watch is asleep in the Wardens' Hall, "
        "every one of them, and I'm letting them stay that way.", zone=TRENCH))
    a(Q("db_pressing_from_below", "Pressing From Below", WARD, "Wardholder's",
        "These pearls circling me hold the watch-light's ward, and I've held it for two hundred years without a "
        "break. Something presses on it from below, harder every month, and when the Whisperspawn gather on the "
        "Whispering Ledges, the pressing gets worse. I can feel them leaning on it like a crowd against a door. I "
        "won't let go, but I'd like to breathe easier. Go down to the ledges and scatter the Whisperspawn.",
        [k("Whisperspawn", 10, TRENCH)],
        "Don't stand in the middle of the ledges. That's where the ward feels thinnest, and they know it.",
        "The pressure eased the moment you started, and I took my first deep breath in a month. It's still there, "
        "underneath, but it's leaning a little less. I'll take that.", zone=TRENCH))
    a(Q("db_a_gift_for_the_guests", "A Gift for the Guests", GUEST, "Host's",
        "Two surface folk keep the vigil with us on the Guest Stones, and they don't have to. Kenji draws, and Vex "
        "listens, and neither of them has a light of their own, so they sit in the dark when the Watchfire's low. "
        "I'd like to give them each a light to keep, and a host shouldn't give a gift that cost nothing. The "
        "Abyssal Lanternfish on the plains carry little lamps that glow for a month. Bring me A Soft Light from each "
        "of several lanternfish, and I'll make the gift.",
        [k("Abyssal Lanternfish", 6, PLAINS), fetch("kdq_soft_light", 4, "Soft Lights from the lanternfish")],
        "The gold ones are the kindest. The white ones are bright, but they're not kind.",
        "Kenji cried, a little, and drew his light straight away. Vex held his to his ear, which I didn't "
        "understand, and said it was quieter than the trench. They're both sitting in the light now.", zone=PLAINS))
    a(Q("db_names_nobody_remembers", "Names Nobody Remembers", MOURNER, "Mourner's",
        "We grieve the ones the deep took, and lately we've begun to grieve your people too. The Drowned Deepcallers "
        "in the Sinkholes were divers once, from the surface, and they came down here looking for something and "
        "stayed. Nobody in Lastglow knew their names, so nobody mourned them, and that's a sad thing to have "
        "happened twice. I can't give them names, but I can give them rest. Go to the Sinkholes and lay the drowned "
        "Deepcallers to rest.",
        [k("Drowned Deepcaller", 10, PLAINS)],
        "Be still for a moment after each one. That's what we'd do, if we could go there ourselves.",
        "I dimmed my light for each of them on the Steps tonight, one at a time. It took a long while, and it was "
        "worth it. Somebody's mourned them now, even if it's only us.", zone=PLAINS))
    a(Q("db_still_quiet", "Still Quiet", DOOR, "Doorwarden's",
        "Every season I ask someone to go down to the Lantern Floor and tell me whether the door is still quiet. "
        "It's been quiet for longer than Lastglow has stood, and I've asked every season all the same. The Drowned "
        "Thralls wander the Floor these days, more than there used to be, and they gather close to the door as if "
        "they're waiting for it. I'd like them gone from it. Go down to the Floor, put the thralls there to rest, and "
        "listen at the door before you come back.",
        [k("Drowned Thrall", 6, TRENCH), explore(LANTERN_FLOOR, "Listen at the sealed door", TRENCH)],
        "You're only to listen. If you knock, I'll know, and so will whatever's behind it.",
        "It's still quiet, then. You said it the way I hoped you would, and I'll carve it on the season's shell. The thralls "
        "will come back, but the door is quiet, and that's what matters to me.", zone=TRENCH))
    a(Q("kdq_come_home", "Come Home", "item:kdq_engraved_ring", "Homeward-Bound",
        "The ring is old silver, black with tarnish, and it fits a big hand. Inside the band someone has engraved To "
        "Tomas, come home, and signed it with a single letter. Whoever Tomas was, he wore it all the way down to the "
        "Sinkholes and never took it off. Hana Kaito keeps a list of every diver the plains have taken, from the "
        "Deepcallers' oldest records to now. She'll know if Tomas is on it.",
        [deliver("kdq_engraved_ring", "The ring shown to Hana Kaito")],
        "Hana's at the Last Bell, at the foot of the shelf. She keeps the list in a tin by her bunk.",
        "Tomas Reyes, lost with Captain Cole's expedition, forty years ago. His wife was Maria, and she waited at "
        "Pearlwatch until she died. I'll send the ring up to Nenek, and Nenek will know where Maria's buried.",
        turn_in_npc_id=HANA, zone=PLAINS))
    # THE WHALE FALL (11 Dec 2026, Kyle: "build some caves"): the Abyss's cave (tools/handbuilt_sea_caves.py)
    a(Q("db_the_whale_fall", "The Whale Fall", KENJI, "Bonewalker",
        "There's a whale on the Whispering Ledges that sank before Lastglow was built, and I've wanted to photograph "
        "it since the day I got here. A whole ecosystem eats it, hagfish and bone-worms and things that don't have "
        "names, and it's the best picture this sea has. The trouble is that something else is in there now, "
        "something big enough to have eaten whatever ate the whale. The drowned whalers who came for its ambergris "
        "still work the carcass, and they don't like visitors. Go in through the tail, kill the Drowned Flensers, "
        "and kill What Ate the Whale so I can get my shot.",
        [k("Drowned Flenser", 8, "whale_fall"), boss("What Ate the Whale", "whale_fall")],
        "Bring a light and a party, because the ribs make a maze in there and the dark between them's always moving.",
        "I got it, the whole skeleton lit from the skull end. It's the best photo I've ever taken, and I'm going to "
        "put your name on the back.", zone=TRENCH, elite=True))
    return out
