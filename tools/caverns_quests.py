"""
The Caverns of Time's quests (level 60): the letter, the Long Lodge and the first three ages (docs/caverns_of_time_brief.md).
Read by tools/build_caverns_quests.py.

THE STORY. Time's cracked, and nobody down here did it. Oryon's people, the Long Hunt, live in the lodge under it, and he's
hunting somebody. She's been through every one of the ages and left the same fever behind in each of them: in a few animals on
the first day of the world, in the people who drank her wine on the last night of the old empire, and out on the quiet plains
where none of us ever came. The player finds the red thread in all three, takes it back, and gets told her name.

WHAT NOBODY SAYS. What Oryon is, or what Morrigan is. Why Oryon's so interested in the player. Who or what caused the
Integration, or that anybody did: in the Quiet Azeroth nobody came, and that's all. (The brief, "What the game must never say".)

NOTHING CHANGES THE PAST. The Night Before is still the night before when you've finished. Kyle's rule that no quest changes the
world is the whole sadness of the place, and the hunters say so.

The One Who Was Left to Tidy Up is a Kharad and talks like one, so tools/build_caverns_quests.py lets him off the contractions.
"""
from tools.build_durotar_quests import kill, fetch
from tools.shattered_reaches_quests import R, explore as _explore, deliver, carry

LODGE, SHORE, HILLS, LANTERN, ROAD, QUIET = (
    "long_lodge", "unnamed_shore", "unfinished_hills", "lantern_provinces", "moon_road", "quiet_azeroth")

ORYON, HALLAYA, SEVRIAN, BERTOLT, PELL, ODALIND, SNIB, REKKA, ARAVEL, YSMERA, ZANDIBU, FIRST, SECOND, THIRD, ISTAS = (
    "cvl_oryon", "cvl_keeper", "cvl_quartermaster", "cvl_cook", "cvl_reader", "cvl_innkeeper", "cvl_general", "cvl_late",
    "cvl_silver", "pt_cvl_cloth", "cvl_troll", "cvl_door_first", "cvl_door_second", "cvl_door_third", "pt_cvl_herbs")
RUVO, AIYANA, PIP, TANAGER, ODA, HALLE, DEOH = (
    "cvs_door_hunter", "cvs_elder", "cvs_namer", "cvs_cook", "cvs_wader", "cvs_nursemaid", "cvs_tracker")
BRANNOCH, KAYA, EWAN, WICK, TIDY = "cvh_mason", "cvh_hunter", "cvh_shepherd", "cvh_measurer", "cvh_lost_maker"
ELOWAS, TALISSA, BOATMAN, RUVENNA, CAELWYN, DORREN, NIVIENNE, ITHRIEL, GRAN, MAELIS = (
    "cvn_door_hunter", "cvn_hostess", "cvn_boatman", "cvn_baker", "cvn_astronomer", "cvn_farmer", "cvn_glazier", "cvn_captain",
    "cvn_grandmother", "cvn_steward")
YSSANDE, ORIVEL, SENDRATH, REYLA, ANVESS, TESSALY, ONDRIENNE = (
    "cvm_pilgrim", "cvm_calendar", "cvm_quartermaster", "cvm_soldier", "cvm_nurse", "cvm_hunter", "cvm_lady")
VOSS, YAZKA, GROSHKA, KURZUL, URZOTH, ORGUL, SORRIN, HINTO, GAZRA, HAKKA, DORG, RAGATH, LAKOZ = (
    "cvq_door_hunter", "cvq_grunt", "cvq_innkeeper", "cvq_smith", "cvq_cook", "cvq_gate_guard", "cvq_thork", "cvq_drover",
    "cvq_sergra", "cvq_trainer", "cvq_young", "cvq_farseer", "cvq_fisher")

HUB_GIVERS = {ORYON, HALLAYA, SEVRIAN, BERTOLT, PELL, ODALIND, SNIB, REKKA, ARAVEL, YSMERA, ZANDIBU, FIRST, SECOND, THIRD, ISTAS,
              # the First Fire, the festival green and Razor Hill are safe places with several people in them
              AIYANA, PIP, TANAGER, TALISSA, RUVENNA, GRAN, YAZKA, GROSHKA, KURZUL, URZOTH}
BROKEN = {TIDY}
#: everybody's quests down here pay the Long Hunt. Most of the people in the ages have never heard of it, and it keeps a ledger
#: of what's been done for them anyway
FACTIONS = {}
FIGHTS = {}
STARTER_DROPS = {}
STARTER_IDS = {"cvq_own_letter": "cv_in_your_own_hand"}

LETTER = {
    "id": "caverns_letter", "quest_id": "cv_in_your_own_hand", "trigger": {"level": 60}, "sender": "You",
    "subject": "Read this one before you do anything else",
    "body": ("I know. I didn't believe it either, and I remember sitting where you're sitting and reading this twice. It's your handwriting. "
             "Look at the way you do your sevens.\n\nGo to Tanaris, and then go under it. There's a stair in the Abyssal Sands that wasn't there "
             "last week, and it goes down a very long way. At the bottom there's a big hall with a fire in it, and a tauren called Hallaya who'll "
             "ask you to wipe your feet. Do what she says. There's a man there as well, and you'll like him. Everybody does. Don't let that make "
             "your mind up for you.\n\nI can't tell you the rest, because I'm looking at the letter that I got, and it stops here too. Eat something "
             "before you go down.\n\nP.S. It's dated next year because it's next year. You'll see."),
    "item": {"id": "cvq_own_letter", "name": "A Letter From Yourself",
             "description": "It's your handwriting, on paper that you don't own yet. The date at the top is a year from now, and you've drawn a little face at the bottom.",
             "icon": "qi_letter"},
    "delay_hours": 0,
}


def k(target, n, zone):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone, radius=5):
    return _explore(x, y, label, zone=zone, radius=radius)


FETCH_DROPS = {
    # ---- the First Morning
    "Tidepool Clatter": [("cvq_first_crab_claw", "Enormous Crab Claw", "It's as long as your arm, and it's got meat all the way down to the tip. It pinched you after you'd cut it off, which you didn't think that "
                          "they could do.")],
    "Wadewing": [("cvq_wade_feather", "Wadewing Feather", "A long blue feather with a white bar on it. The bar's in a different place on every one, as if nobody's settled on it.")],
    "Fernstalker": [("cvq_new_claw", "Brand New Claw", "A hooked black claw without a scratch on it. It's never been used for anything until this week.")],
    "Fevered Thrumble": [("cvq_red_thread_shore", "Scrap of Red Thread", "A short piece of red silk thread, tied in a neat bow. There isn't any silk here. There isn't anybody to have made it.")],
    "Mossback Wander": [("cvq_back_berries", "Back-Berries", "A handful of soft gold berries that grow in the moss on a Mossback's shoulders. They taste like a peach that's trying hard.")],
    # ---- the Unfinished Hills
    "Rough Cut": [("cvq_makers_chip", "Clean Chip of Stone", "A chip as big as a dinner plate, cut off in one stroke. You can see your face in the side of it.")],
    "Block-Hauler": [("cvq_haul_rope", "Length of Hauling Rope", "It's plaited out of something grey that isn't plant and isn't metal. It doesn't fray, and it hums a bit when it's pulled tight.")],
    "Plumb Wisp": [("cvq_true_bob", "A True Weight", "A little bronze weight on a hair. It doesn't swing. It hangs straight down no matter which way up you hold it.")],
    "Fevered Clay": [("cvq_red_clay", "Lump of Red Clay", "It's soft, and it's warm, and there's a red streak through the middle that moves when you're not looking straight at it.")],
    # ---- the Lantern Provinces
    "Lamp-Drunk Moth": [("cvq_moth_silk", "Lamp-Moth Silk", "A twist of pale silk that glows for a minute after you've breathed on it.")],
    "Canal Serpent": [("cvq_eel_oil", "Flask of Serpent Oil", "It's clear and it doesn't smell of anything, and it burns blue. The boatmen won't use any other kind.")],
    "Garden Engine": [("cvq_blue_pane", "Small Blue Pane", "A piece of blue glass out of a garden engine's eye. It's a blue that you haven't got a name for.")],
    "Fever-Bright Guest": [("cvq_wine_glass", "Glass With a Red Rim", "A tall thin glass. There's a red line round the inside where the wine was, and it won't wash off.")],
    "Fever-Bright Footman": [("cvq_wine_glass", "Glass With a Red Rim", "A tall thin glass. There's a red line round the inside where the wine was, and it won't wash off.")],
    # ---- the Moon Road
    "Eclipse Shade": [("cvq_moon_chip", "Chip of Black Marble", "It came off the ninth stone. Hold it up and there's a green light in it, a long way down, like a lamp at the bottom of a well.")],
    "Red-Thread Courier": [("cvq_courier_note", "A Note Tied in Red", "A little folded card, tied with red thread. It says: 'Of course you may have another year. Do send me the names.' There isn't a signature.")],
    "Cracklight Scout": [("cvq_fel_tally", "Scout's Tally Stick", "A stick with notches cut into it. They're in groups of a hundred, and it's a very long stick.")],
    "Road Sentinel": [("cvq_moonglass", "Moon-Glass Edge", "A strip of clear glass with an edge on it that'd shave a peach. It's off a sentinel's blade.")],
    # ---- the Quiet Azeroth
    "Unarrived Traveller": [("cvq_unsent_letter", "Letter to Nobody", "It's got a stamp on it, and a street, and the name of a town, and none of those are places. The envelope's never been opened.")],
    "Unarrived Builder": [("cvq_house_plan", "Plan of a House", "A pencil drawing of a small house with a blue door. Somebody's written 'kitchen gets the morning sun' in the corner.")],
    "Fever-Struck Boar": [("cvq_quiet_bacon", "Good Side of Boar", "The fever hadn't got into this end of it. It's a very ordinary piece of pork, and it smells of home.")],
    "Quiet Coast Crawler": [("cvq_quiet_shell", "Plain Grey Shell", "It's a crab shell. There's nothing the matter with it at all.")],
    "Fever-Struck Kodo": [("cvq_red_thread_quiet", "Knot of Red Thread", "It was tied round a kodo's horn, in a bow, the way that you'd do up a present.")],
    "Thunder Ridge Longtail": [("cvq_storm_tooth", "Buzzing Tooth", "A flat grey tooth that makes your fingers go numb. The smith says it'll do for a hinge pin, and he says that about everything.")],
}


#: this zone's own run of rewards. The shared cycle has seventeen threes in it, and with a hundred quests down here the same
#: glove kept coming round: this one goes through every kind of thing in turn and doesn't repeat (tools/vary_clones.py)
_BY = {"cloth": ("caster", "healer", "fire", "shadow", "arcane_crit", "spirit_healer", "frost", "haste_caster", "nature", "high_healer", "precise_caster", "holy", "void", "caster_crit"),
       "leather": ("agility", "healer", "feral", "strength", "assassin", "bear", "mender", "rogue_crit"), "mail": ("hunter", "tide_healer", "storm", "wildheart", "hunter_crit", "mail_caster", "earthen", "hunter_precise"),
       "plate": ("strength", "tank", "plate_healer", "strength_crit", "bulwark", "crusader", "strength_haste", "warden", "strength_hit", "crusader_crit")}
_SLOTS = ("chest", "hands", "head", "feet", "shoulder", "waist", "legs", "wrist")
_LOOSE = [(sl, "armor", None, i) for i in ("caster", "physical", "tank_any", "healer", "strength", "agility", "arcane", "shadow_sturdy") for sl in ("neck", "ring", "back")]
_ARMS = [("main_hand", "weapon", t, i) for t, i in (
    ("staff", "caster"), ("sword_1h", "strength"), ("dagger", "agility"), ("mace_1h", "healer"), ("axe_2h", "strength_crit"), ("polearm", "agility"), ("staff", "agility"), ("sword_2h", "strength"), ("staff", "healer"), ("axe_1h", "strength_haste"), ("mace_2h", "strength_hit"),
    ("dagger", "caster_crit"), ("mace_1h", "strength"), ("sword_1h", "rogue_crit"), ("polearm", "strength"), ("staff", "shadow"), ("axe_1h", "hunter"))] + [
    ("off_hand", "weapon", t, i) for t, i in (("shield", "shield_tank"), ("tome", "healer"), ("shield", "haste_caster"), ("tome", "caster"))] + [("ranged", "weapon", t, i) for t, i in (("bow", "hunter"), ("gun", "hunter_crit"), ("wand", "caster"), ("crossbow", "agility"), ("wand", "fire"), ("bow", "agility"))]


def _run():
    """[(three rewards)], each one of three different sorts, every slot and every kind of player in turn."""
    pools = {t: [(sl, "armor", t, ids[(n + k) % len(ids)]) for k in range(len(ids)) for n, sl in enumerate(_SLOTS)] for t, ids in _BY.items()}
    pools["loose"], pools["arms"] = list(_LOOSE), list(_ARMS)
    order = [("arms", "leather", "cloth"), ("mail", "plate", "loose"), ("cloth", "mail", "leather"), ("plate", "arms", "cloth"), ("leather", "loose", "mail"), ("cloth", "plate", "mail"), ("leather", "plate", "cloth")]
    at, seen = 0, dict.fromkeys(pools, 0)
    while True:
        three = []
        for t in order[at % len(order)]:
            three.append(pools[t][seen[t] % len(pools[t])])
            seen[t] += 1
        at += 1
        yield three


def _own_rewards(out):
    import build_shattered_reaches_quests as B
    run = _run()
    for q in out:
        if q["quest_id"] in OWN_REWARDS:
            q["_rewards"] = OWN_REWARDS[q["quest_id"]]
            continue
        for _ in range(60):
            r = next(run)
            probe = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=60, level_max=60, _prefix=q["_prefix"], _rewards=r)
            if not B.author_rewards(probe, set())[3]:
                q["_rewards"] = r
                break


def Q(qid, title, giver, prefix, desc, objs, accept, done, zone, nxt=None, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60, description=desc, objectives=objs,
             accept_text=accept, turn_in_text=done, next_quest_id=nxt, _prefix=prefix, _rewards=rewards or R(prefix, 60, 60))
    q.update({kk: v for kk, v in engine.items() if v})
    return q


#: the few whose rewards aren't off the shared cycle, which had started to repeat itself
OWN_REWARDS = {
    "cv_until_they_need_to_know": [("ranged", "weapon", "gun", "marksman"), ("chest", "armor", "leather", "healer"), ("neck", "armor", None, "holy")],
    "cv_the_fourth_letter": [("off_hand", "weapon", "tome", "arcane_crit"), ("hands", "armor", "mail", "mail_caster"), ("feet", "armor", "leather", "bear")],
    "cv_they_are_warm": [("main_hand", "weapon", "mace_2h", "strength_crit"), ("chest", "armor", "leather", "strength"), ("hands", "armor", "cloth", "nature")],
    "cv_captains_supper": [("main_hand", "weapon", "sword_1h", "rogue_crit"), ("wrist", "armor", "mail", "tide_healer"), ("waist", "armor", "plate", "strength_haste")],
    "cv_her_handwriting": [("ranged", "weapon", "crossbow", "hunter_crit"), ("chest", "armor", "cloth", "shadow"), ("wrist", "armor", "plate", "crusader")],
    "cv_follow_the_thread": [("main_hand", "weapon", "dagger", "assassin"), ("shoulder", "armor", "cloth", "shadow_sturdy"), ("waist", "armor", "plate", "crusader")],
}


def build():
    out = []
    A = out.append

    # ================================================================================= THE LONG LODGE
    A(Q("cv_in_your_own_hand", "In Your Own Hand", "item:cvq_own_letter", "Next Year's",
        "The letter's from you. It's your handwriting, down to the way you do your sevens, and it's dated a year from now. It says to go to Tanaris and then to go under it, by a "
        "stair in the Abyssal Sands that wasn't there last week. There's a hall at the bottom with a fire in it, and somebody called Hallaya who'll want you to wipe your "
        "feet. It also says to eat something first, and that does sound like you.",
        [deliver("cvq_own_letter", "Take your own letter down the new stair in the Abyssal Sands, to Keeper Hallaya Ironkey")],
        "It's your handwriting, so if this is a trick then you're the one who's playing it.",
        "That's a good clear hand. Now, your feet, please.\n\nThere we are, thank you. You'll have questions, and I'll save you the trouble. Yes, it's really from you. No, you don't get to know what happens. "
        "And yes, you do have to remember to write it, or there'll be a terrible muddle.",
        LODGE, nxt="cv_a_look_at_you", turn_in_npc_id=HALLAYA))
    A(Q("cv_a_look_at_you", "A Look at You", HALLAYA, "Keeper's",
        "Everybody who comes down that stair gets a guest key and gets looked at, in that order. The key's from me. The looking's done by Oryon, and it's his hall, and all of these people "
        "are here because he asked them to be. I should tell you how it goes. You'll want to kneel, and your knees will do it before you've been asked, and he finds it very boring, so do try to stay "
        "standing. He'll be charming to you. He's charming to everybody, and he means it every time. Take him your key so that he knows I've let you in.",
        [deliver("cvq_guest_key", "Take your guest key to Oryon, at the head of the Long Hall")],
        "He's at the end of the hall by the big chair. He doesn't sit in it, he says that it's for visitors.",
        "Look at that, you're still on your feet. Do you know how long it's been since anybody managed that? I'll have to think of something harder.\n\nKeep the key. I like you. I liked the last one too, and what was her "
        "name? She had wonderful hands. Anyway, you'll be wanting to know what I'm hunting, and I'm not going to tell you until you've seen what she's done.",
        LODGE, nxt="cv_three_doors", turn_in_npc_id=ORYON,
        grant_items=carry("cvq_guest_key", "Guest Key", "A big iron key on a loop of leather. It fits every door in the lodge, and there's a dent in it the size of a thumb.")))
    A(Q("cv_three_doors", "Three Doors", ORYON, "Lodge-Warmed",
        "I've got three doors in my house. One of them goes to the first morning that there ever was, and it's lovely, you'll want to take your boots off. One goes to the last night of an empire. They're having a party. "
        "And one goes to your own front step, on an afternoon when you never turned up. I want you to put your head round each of them and have a sniff. Something's been through all three, and it wasn't "
        "me. You people have got such funny little noses, and I'd like to know if you can smell it.",
        [explore(16, 143, "Step through the First Door, into the first morning", SHORE), explore(14, 92, "Step through the Second Door, into the night before", LANTERN),
         explore(108, 164, "Step through the Third Door, into the quiet", QUIET)],
        "Don't be long. I'm not worried about you, I'm just very easily bored.",
        "So what did you get? Roses, for me. Roses, and pennies, and a bit of smoke, and she'd have hated that I noticed the smoke.\n\nThere's a fever in all three of those places, and she carried it in on her skirts. My "
        "people are through there already. Go and make yourself useful to them, would you, and bring me anything red.",
        LODGE))
    A(Q("cv_whats_gone_sick", "What's Gone Sick", SEVRIAN, "Falconer's",
        "The Long Hunt has one rule about killing, and it's older than the lodge is. We take what's gone sick, and we leave what's well. In every age that we've got a door to, there's something that's caught the same fever, and it doesn't make them "
        "weak. It makes them strong, and it makes them hurry, and they never sleep again. It's kinder to be quick. Put down the Fevered Thrumble on the first morning, the Fever-Bright Guest on the last night, and the Fever-Struck Boar out in the quiet. Then come and tell me "
        "if you still like the work.",
        [k("Fevered Thrumble", 4, SHORE), k("Fever-Bright Guest", 4, LANTERN), k("Fever-Struck Boar", 4, QUIET)],
        "Don't be fooled by how well they look. That's what it does, and it's the cruel part of it.",
        "You've got the look, so I won't ask you.\n\nI kept hawks when I was alive the first time, in a city that I won't bore you with. If one of them took sick you did it yourself, and you did it that same day. You didn't leave it to a servant. "
        "Your name's in the ledger now.",
        LODGE))
    A(Q("cv_the_stew", "It Never Goes Out", BERTOLT, "Stewpot",
        "That stew's older than your country, so you'll forgive me if I'm particular about what goes in. Everybody who hunts for the lodge puts something in the pot once. Unn started it off with a mammoth. I put in a turnip, and I'm still hearing about "
        "it. You've got three doors to go through, so I'll have a claw off a Tidepool Clatter from the first sea there ever was, and some decent boar out of the quiet, and I'll have a flask of the oil that comes out of those Canal Serpents, only a drop, for the shine. "
        "Then it's your stew too.",
        [fetch("cvq_first_crab_claw", 2), fetch("cvq_quiet_bacon", 2), fetch("cvq_eel_oil", 1)],
        "Don't let anybody tell you that you've got to stir it clockwise. It's a stew, it isn't a clock.",
        "In it goes, and stand back, because it spits when it's pleased.\n\nThere we are. That's a bit of the first day, and a bit of the last night, and a bit of a place where nobody ever burnt the dinner, all in the one spoon. Go on, you have the first taste. "
        "It needs salt, doesn't it? It's always needed salt.",
        LODGE))
    A(Q("cv_letters_to_nobody", "Letters to Nobody", PELL, "Archivist's",
        "I collect the letters that people send themselves, and I've got four hundred and six of them, and they all make sense in the end. These ones don't. Tracker Voss found the first one out in the quiet, on one of the Unarrived. It was stamped and sealed. It was "
        "addressed to a street that doesn't exist, in a town that I can't find in any century, and I've looked in all of them. I think they've all got one. I'd like to see some more, if you'd be so kind, and I'd like you not to open them. The Unarrived Traveller is the one who "
        "carries them.",
        [fetch("cvq_unsent_letter", 6)],
        "Please don't read them on the way back. You'll want to, and then you'll wish that you hadn't.",
        "Oh, there are so many different hands! This one's in green ink, look, and she's underlined 'love' twice.\n\nThey weren't sent, that's all it is. They're what people would've written home, if they'd ever got here to write home from. I'm going to need a bigger "
        "drawer. I don't think that I'll file them under Nobody, either. I'll think of something better.",
        LODGE))
    A(Q("cv_a_trap_for_nothing", "A Trap for Something", SNIB, "Tripwire",
        "I'm the best trapper that ever came out of Ratchet, and I've been down here a year, and I've caught myself twice! You know what the trouble is? It's the rope. Everything back there on the first morning is so big that it walks off with the whole trap, and it isn't even angry, it just doesn't "
        "notice. But I've seen what those Block-Haulers pull with. That's real rope. You could tie up a week with that stuff. Get me some, and I'll build you a trap that'd hold the big fella himself, and don't you tell him I said so.",
        [fetch("cvq_haul_rope", 6)],
        "If it hums when you pull it, that's the good kind, and if it hums when you don't then drop it.",
        "Will you feel that! That isn't coming undone, not ever.\n\nRight, so what I'm going to do is a triple noose with a drop. No, hold on, a double. You just stand there a second, and put your foot on that, so I can see. I'm joking, mostly. Here, take your pay before I "
        "think of something.",
        LODGE))
    A(Q("cv_the_low_drag", "A Bed in Razor Hill", REKKA, "Low Drag",
        "I grew up under the city, in the Low Drag, and there's a song that the old ones sing down there about an inn. It's got six beds, and a big table, and the woman who runs it always lays too many places. I thought that they'd made it up. Then I "
        "went through the Third Door on a job, and I walked into Razor Hill, and there she was with a stack of plates. I couldn't talk to her. I got as far as the step. I've had this spoon since I was born, and it's got the inn's mark on the back of it. Would you give it to Groshka? "
        "Tell her that you found it.",
        [deliver("cvq_low_drag_spoon", "Take Rekka's spoon through the Third Door to Innkeeper Groshka in Razor Hill")],
        "Don't tell her who it's from, and if she asks you, say you found it on the road.",
        "Well, that's one of mine. That's my own mark, I burn them in myself, every winter.\n\nIt's funny, though. I've only got the twenty four, and I counted them this morning, and they're all there. And look how it's worn down! You'd think that somebody'd been eating with this for "
        "a hundred years. I'll put it at the big table. It can go at the end, by the window.",
        LODGE, turn_in_npc_id=GROSHKA,
        grant_items=carry("cvq_low_drag_spoon", "Rekka's Spoon", "A horn spoon, worn thin on one side by a great many suppers. There's an inn's mark burnt into the back of the handle.")))
    A(Q("cv_silk_for_midnight", "Silk Before Midnight", YSMERA, "Festival",
        "I was a weaver there, on that very night, and I had a stall by the water. So I'm in there twice, if you like, and I'm careful not to walk past myself. The silk's what I go back for. The moths round those lamps spin it once in the year, on the one night, and it "
        "holds a light like nothing you'll ever touch. By morning there weren't any moths. I can't cut the threads myself any more, my hands shake as soon as I hear the music. Would you go, and take it from the Lamp-Drunk Moths? You'll "
        "have till midnight, and it's always a long time till midnight.",
        [fetch("cvq_moth_silk", 8)],
        "If you see a weaver by the lake with a blue scarf on, then don't say that I sent you.",
        "It's still warm. It's still got the lamp in it, look.\n\nShe was laughing, wasn't she? I don't remember what at. I've been back sixty times, and I've stood behind the lamp post, and I've listened as hard as I can, and the band always starts up just before I hear. This'll make "
        "something fine. Thank you.",
        LODGE))
    A(Q("cv_captains_supper", "The Captain's Supper", ARAVEL, "Outrider's",
        "There were nine of us at that table. I had the end seat, because I was the captain, and there was a pie, and I saw a stag go by the window the colour of smoke. I said that I'd be two minutes. My company were on the road to the palace by midnight, and I'd like to tell you what became "
        "of them, but I know it and so do you. There's a Moon Guard camp on that road. A sentinel there called Reyla Farsong was my sergeant's daughter. I'd like her to have my badge. She won't know what it's for, and I don't mind that.",
        [deliver("cvq_outrider_badge", "Take Aravel's badge along the Moon Road to Sentinel Reyla Farsong, at the last plaza")],
        "She's at the far end of the road, by the wall, and I'm told that she could do with the company.",
        "It's an outrider captain's badge. We had one go missing at supper time, out of the east company, and he's never done anything like that in his life. Is he all right?\n\nOh, that's good, I'm glad of that. I hope that he's a long way off. I didn't mean to say that, I don't know why I said that. It's "
        "only the festival.",
        LODGE, turn_in_npc_id=REYLA,
        grant_items=carry("cvq_outrider_badge", "Outrider Captain's Badge", "A silver crescent with a running stag on it. It's been polished every day for ten thousand years, and the stag's nearly gone.")))

    # ================================================================================= THE UNNAMED SHORE
    A(Q("cv_somebody_lit_a_fire", "Somebody Lit a Fire", RUVO, "First-Light",
        "Take a breath in. Go on, do it for me, and hold it. I can't do that any more, or I couldn't, up there, and down here I've been standing at this door for a month just breathing in and out. It's the first morning. I mean that there's never been one before. Nobody's ever trodden "
        "on that grass. There's a camp up the hill, a big ring of stones with a fire in it, and Aiyana keeps it going. She'll want to know that somebody new's come through. Take her this kindling, and please walk on the sand where you can.",
        [deliver("cvq_first_kindling", "Take Ruvo's kindling up to First Mother Aiyana at the Ring of First Fire")],
        "You can't get lost. There's only the one fire in the whole world, and that's it over there.",
        "Kindling, and it's dry. He dries it inside his coat, you know. He hasn't got any body heat, so I don't know how he thinks that it helps, and I've never liked to say.\n\nSit down by me. You're welcome here. You might be the ninth person who's ever been welcome anywhere.",
        SHORE, nxt="cv_the_fever_in_the_ferns", turn_in_npc_id=AIYANA,
        grant_items=carry("cvq_first_kindling", "Dry Kindling", "A small bundle of twigs tied up with a bootlace. They're from the first tree that ever dropped one.")))
    A(Q("cv_the_fever_in_the_ferns", "The Fever in the Ferns", AIYANA, "First Mother's",
        "Nothing here has ever been ill. I want you to understand how strange a thing I've just said. I've sat by this fire a very long time, and I've seen things born with three eyes, and with none, and they all got up and walked about and were happy. Then the Thrumbles started to run. A Thrumble doesn't run, it hasn't "
        "anywhere to be. There's a red sweat on them, and they go until they drop, and then they get up again. Something's touched them. Bring the Fevered Thrumble its rest, and look at them closely when you have. I found something tied to one, and I'd like you to tell me that I "
        "imagined it.",
        [k("Fevered Thrumble", 6, SHORE), fetch("cvq_red_thread_shore", 3)],
        "They're out by the great prints, north of here. Go gently if you can, they don't know what's wrong with them.",
        "So I didn't imagine it. That's silk, and it's tied in a bow. There isn't a worm in the world yet, nor anybody to keep one.\n\nSomebody came here on the first day there ever was and tied a ribbon on it, the way that you'd mark a thing you meant to come back for. I'll "
        "keep the fire up tonight. You should take that thread to Oryon, and I'd go now, if I were you.",
        SHORE, nxt="cv_anything_red"))
    A(Q("cv_anything_red", "Anything Red", AIYANA, "Red-Bow",
        "I don't leave the fire, or I'd walk this up to the lodge myself. He asked us for anything red, and he asked for it laughing, and I've known him since this was the only fire that there was, and I know which laugh that is. Take him the thread. Watch his hands when you give it to him and "
        "don't watch his face. He's very good with his face. Then come back and tell me what his hands did.",
        [deliver("cvq_wrapped_thread", "Take the red thread back to Oryon in the Long Lodge")],
        "I've wrapped it in a leaf, so you won't have to touch it, and I'd rather that you didn't.",
        "Now that's pretty. She always did tie a lovely bow.\n\nHere, on the first day! She'd have had to walk a very long way back for that, and she hates walking. She'll have done it because I like it there. That's all, there won't be any more to it than that. I once told her that it was my favourite. No, keep the leaf, I "
        "don't want the leaf.",
        SHORE, turn_in_npc_id=ORYON,
        grant_items=carry("cvq_wrapped_thread", "Thread in a Leaf", "Three scraps of red silk, folded up in a leaf that hasn't got a name yet.")))
    A(Q("cv_that_ones_called_kevin", "That One's Called Something", PIP, "Thistledew",
        "I've got two hundred and eleven names down already! You can't do it any old how, you have to have a good look at it first, and then ask it. The trouble's the wing feathers. I've done the Wadewing four times, and every single one of them's got its white bar in a different place, and I've got it down as four "
        "birds, and it can't be four birds, can it? Bring me a good handful of feathers and I'll lay them out in a row. I think that somebody's still making up their mind. I think it's the bird!",
        [fetch("cvq_wade_feather", 6)],
        "Don't name anything while you're down there, because it sticks, and I've got a system.",
        "Look at that, look, if you put them in order it moves! It's going down the feather a little bit at a time, and this one's nearly at the end.\n\nThey're still deciding! They're doing it now, while we're standing here. I'm not going to write any of them down until they've finished. It'd be rude. Oh, I'm going to have to cross out so much of "
        "this.",
        SHORE, nxt="cv_no_name_for_it"))
    A(Q("cv_no_name_for_it", "No Name for It", PIP, "Name-Giver's",
        "There are places here as well, you know, not just animals, and nobody's done the places. You ought to go and look at them before you write anything down. I've got it down to three that really need one. There's the warm water where all the crabs are, and there's the ferns, the enormous ones, and there's that big round lake in the middle that "
        "Deoh gets so funny about. Go and stand in each of them for a minute. Then come and tell me the first word that comes into your head, and I'll put that.",
        [explore(80, 158, "Stand in the warm water in the south", SHORE), explore(38, 44, "Stand under the tallest ferns", SHORE), explore(104, 124, "Stand beside the round lake", SHORE)],
        "It's got to be the first word, mind. If you think about it then it comes out clever, and nobody can spell it.",
        "Shallows, that's good, that's just right. And you said ferns! Well, yes, they are.\n\nWhat did you say for the lake? No, you went quiet. Deoh goes quiet too. I'll leave that one blank for now. It's all right to have a blank. I'll put a little line there, and somebody can fill it in when they're not "
        "scared.",
        SHORE))
    A(Q("cv_it_looked_in_the_pot", "It Looked in the Pot", TANAGER, "Leaf-Fed",
        "I been cookin' thirty years, mon, and I never had dis problem. Dey come up and put dere whole head in de pot to see what I'm doin'. How you gonna eat a t'ing dat's helpin' you? I been livin' on leaves. But dere's a gold berry dat grows in de moss, up on de "
        "shoulders of de Mossback Wander, and dem ones ain't friendly, dey walk on you and don't even look down. I got no feelin's about a t'ing dat walk on me. Get me some of dem berries, and tonight we're gonna have a pie.",
        [fetch("cvq_back_berries", 6)],
        "Don't stand in front of dem, dey don't stop, and don't stand behind dem either, I ain't sayin' why.",
        "Oh, smell dat! Dat's de first pie in de world, dat is. I'm gonna cut it in nine, and one of dem's for de big fella dat keep lookin' in de pot.\n\nYou see him over dere? He brought me a stick dis mornin'. I didn't ask him for no stick. He just t'ought I'd like it.",
        SHORE))
    A(Q("cv_the_big_claw", "Which Claw Is It", ODA, "Netmaker's",
        "I don't fish here any more, I just mend the net and put things back. The fish aren't ready. The crabs, though, they were ready before anybody. Every Tidepool Clatter comes up the sand with one great claw out in front, and they've worked out nets, and they've worked out ankles, and I'd swear that they're "
        "working on rope. There's a place in the south where the little half-made things come in to finish off, and the crabs stand round it and wait. Somebody should make them stand somewhere else.",
        [k("Tidepool Clatter", 8, SHORE)],
        "It's the big claw that hurts, and it's the little claw that holds you still for it.",
        "That's a lot quieter. I went down after, and there was one of the small fish in the shallows with a whole tail on. It went round and round, showing me.\n\nI've been a netmaker all my life, and my mother was, and I think that I might be finished with it. I haven't told anybody that yet. I've told you, I "
        "suppose.",
        SHORE))
    A(Q("cv_until_they_need_to_know", "Until They Need to Know", HALLE, "Nursemaid's",
        "They'll come right up and go to sleep on your feet, so do be careful how you stand. Every mother on this coast leaves her little ones in this hollow, and goes off to feed, and doesn't look back. She's got no reason to. Nothing's ever eaten one. But something's started following them home. It's got new claws, and it's learning to go quiet, and yesterday one of the Fernstalkers lay "
        "in the ferns up there and watched me count them. It isn't wicked. It's only the first one to think of it. I'm not ready for it to be today.",
        [k("Fernstalker", 8, SHORE), fetch("cvq_new_claw", 3)],
        "I know that it's got to happen one day. I'd just like it not to be on my watch.",
        "Thank you, and could you hold this one? He won't settle.\n\nI had two of my own, in Silvermoon. I was away for an hour. So when I tell you that I'll sit here until they're big enough, I want you to know that I've thought about it, and I'm not being silly. There, look, he's gone right off. He "
        "likes you.",
        SHORE))
    A(Q("cv_it_was_walking", "It Was Walking", DEOH, "Marksman's",
        "I've tracked things for forty years, and I'll tell you what a track says. It says how heavy, and how long ago, and what it was feeling. You'll have come past the round lake in the middle. That's the first one. It's the heel that gives it away, the reeds don't grow where it pressed down hardest. I'd like "
        "somebody else to walk it, from there up to here, one print at a time, and not to listen to me while they do it. Then I want you to tell me what it was doing.",
        [explore(110, 118, "Walk the edge of the first print", SHORE), explore(104, 64, "Walk the edge of the next print", SHORE), explore(150, 44, "Walk the edge of the last print", SHORE)],
        "Look at how far apart they get, and don't tell me until you're sure about it.",
        "It was walking, and then it wasn't. That's what I got too, and I was hoping you'd say something else.\n\nThe stride's twice as long by the time it gets up here. Something the size of a hill, on the first day of the world, with nothing alive that could hurt it, and it "
        "ran. I've sat here looking at that for a month. I don't mind telling you that I've started to sleep with my boots on.",
        SHORE, nxt="cv_what_it_ran_from"))
    A(Q("cv_what_it_ran_from", "What It Ran From", DEOH, "Long-Stride",
        "A track that big's got other tracks in it. Everything that came along after has been walking about in the bottom of it, and I can't read what's underneath. The Fevered Thrumbles are the worst, they go round and round in there and they churn it up. Clear them out, and the Wadewings too, they dig. And I want you to look for something for me. There'll be another "
        "set of prints alongside. They'll be small. I saw one this morning, and it had a heel on it, like a lady's shoe, and I thought that I'd better have a witness.",
        [k("Fevered Thrumble", 5, SHORE), k("Wadewing", 5, SHORE), explore(150, 52, "Look for the small prints beside the last one", SHORE)],
        "They'll be on the inside of the curve, right up close, and she wasn't in any hurry.",
        "That's a heel, all right. It's a neat little foot, and she's walking. She's out for a stroll! It's running for its life, and she's walking beside it, and she's keeping up.\n\nI've written that down just the way it is. I'm going to send it up to the lodge, and then I'm going to move my camp to where I can see the "
        "door.",
        SHORE))

    # ================================================================================= THE UNFINISHED HILLS
    A(Q("cv_mind_the_edge", "Mind the Edge", FIRST, "Doorwarden's",
        "You'll have seen the shore by now, and that's the finished end of it. North of there, past the ferns, there's a road up into the hills, and they aren't done. I mean that somebody's still building them! The makers have gone off somewhere and left all of their tools out. Brannoch Levelstone went through last week, he's a mason, and he sent "
        "word back that he'd be a day or two, and then he sent word back that he'd like his bed sent on. Take him this spirit level, he forgot it. He'll be up by the end of the river.",
        [deliver("cvq_spirit_level", "Take the spirit level through the First Door and up to Brannoch Levelstone in the Unfinished Hills")],
        "If you come to a bit where there isn't any more hill, then don't go and look over it.",
        "Would you look at that, my good level! I was lost without it. Hold on, let me just put it down here on the bedrock.\n\nIt's dead on. The bubble hasn't even moved. Do you know, I've laid eleven thousand floors, and I've never had that? I need to sit down again.",
        LODGE, nxt="cv_theyve_left_it_out", turn_in_npc_id=BRANNOCH,
        grant_items=carry("cvq_spirit_level", "Brannoch's Spirit Level", "A brass level in a leather case. Somebody's scratched BRANNOCH'S, HANDS OFF into the lid, and somebody else has scratched NO underneath.")))
    A(Q("cv_theyve_left_it_out", "They've Left It Out", BRANNOCH, "Levelstone",
        "There's a chisel up there as long as a church, and they've just left it lying. You wouldn't leave a chisel out, would you? It'll go to rust! I want to see what kind of an edge they put on a stone, because nobody at home's ever going to believe me. There are these big lads wandering about in the Blocks, the Rough Cuts. They're the bits that got knocked off, "
        "and they've got up and they're cross about it, and I would be too. Every one of them's got a clean face somewhere on it. Fetch me some of the chips. I'll do the rest with a lens.",
        [fetch("cvq_makers_chip", 6)],
        "Don't let one of them sit on you. It's what they were for, being sat on, and they're bitter about it.",
        "It's one stroke. It's one stroke, look at it, there isn't a second mark on there anywhere. He hit it once, and it was a mountain.\n\nMy father used to say that you should leave a wall so that the next man thinks it grew there. I'd always thought that he was just being hard on me. I'm going to take this home "
        "and put it on his grave, and then I'll go back to work.",
        HILLS))
    A(Q("cv_the_hands_are_still_going", "The Hands Are Still Going", KAYA, "Yard-Watcher's",
        "The makers went off, and nobody told the tools. There are things in there shaped like a hand with a chisel on it, and they get up every morning and go on with the job. They don't have a plan. They cut whatever's in front of them, and it was a hill yesterday, and it was my tent the day before. If they get down on to the finished side they'll "
        "start again on the grass and the deer. Stop the Chisel-Hands, and the Block-Haulers that carry for them. The gate behind me's shut, and it stays that way, so it's only the ones on this side that we need to think about.",
        [k("Chisel-Hand", 6, HILLS), k("Block-Hauler", 6, HILLS)],
        "When one of them stops and looks at you, it isn't angry. It's working out where to start.",
        "The banging's stopped. I'd got so used to it that I can't hear what I'm thinking now.\n\nYou can hear the others, though, can't you? They're behind the wall. If you listen, that one's trying to be a horse. He's nearly got it. He does it every night, and every night he's a little bit "
        "closer, and I sit here and I hope for him.",
        HILLS))
    A(Q("cv_ewans_sheep", "Where the Hill Stops", EWAN, "Shepherd's",
        "I'd a hundred and twelve, and I've got a hundred and four. It's the cats. They come down off the high folds at night, and they've not seen a sheep before, nobody has. They don't know what one is. First they played with it. My Bess is fourteen, and she chased one off on her own, and she's not got up much since. I'd go "
        "after them myself, but if I leave the flock they walk up to where the hill stops, and they stand there and look over. I don't like to think of them doing it by themselves. Drive the Fold Cats off for me, would you?",
        [k("Fold Cat", 10, HILLS)],
        "Take a stick as well as whatever that is. A cat'll respect a stick.",
        "That's a hundred and four, and I've counted them twice.\n\nBess had a bit of dinner. Do you know what they're looking at, over there? I went and stood with them last night. There's nothing there at all, and it's not dark, and it isn't frightening. It's just that somebody's going to put something in it. "
        "They want to see what it'll be.",
        HILLS))
    A(Q("cv_dead_true", "Dead True", WICK, "Fennelby",
        "I've got the finest instruments in Gnomeregan, and I've measured one of those chalk lines eleven times, and do you know how far out it is? It isn't out at all. It's three miles long, and it's perfect. I've never been so upset. I need something as good to check it with, and I've seen what they used. Every Plumb Wisp has got one. It's a little weight on a hair, and it doesn't "
        "swing. They won't give them up, I did ask. While you're about it, you might walk down to the dry riverbed and see if the line really does go straight through, because I'd bet my hat that it does.",
        [fetch("cvq_true_bob", 5), explore(120, 152, "See whether the line runs through the dry riverbed", HILLS)],
        "Carry them by the string, and don't be alarmed if you start to feel as though you're the one that's leaning.",
        "It hangs true if you hold it upside down! It's hanging up! Oh, that's horrible, that's wonderful, put it in the box.\n\nAnd it goes straight through the river? Of course it does. They drew the line first, and then they put the river where they liked. I've been doing it the wrong way round for my "
        "whole career.",
        HILLS, nxt="cv_the_only_mistake"))
    A(Q("cv_the_only_mistake", "The Only Mistake", WICK, "Out-by-One",
        "I've found it. A Plumb Wisp was sitting right on top of it. There's one mistake on the entire plan, and it's right over there by the big plumb line, and I'd like a second pair of eyes before I say it out loud. I've been over the rest of it. They've got every hill, and every river, and all of the coast from top to bottom, and it's the coast that we've got at home. It's all as it should "
        "be, except for one little bay, and I know that bay, I've had a holiday there. Go and stand at the end of the line, and look down at it, and then come back and tell me I'm not going mad.",
        [k("Plumb Wisp", 5, HILLS), explore(166, 158, "Look down at the plan from the end of the plumb line", HILLS)],
        "Tilt your head to the left when you look at it. You'll see what I mean, and you'll wish that you hadn't.",
        "You saw it. It's Booty Bay, and it's backwards. They've drawn it in the wrong way round! There's a hammer mark next to it as well, where somebody threw something.\n\nThey built the whole world to the width of a hair, and they got one pub on the wrong side of the water, and they left it. I can't tell you how much better I "
        "feel. I'm going to have it framed.",
        HILLS))
    A(Q("cv_they_are_warm", "THEY ARE WARM", TIDY, "Dust-Keeper's",
        "YOU ARE SMALL. THAT IS GOOD. YOU CAN REACH THE CORNERS. The others said to me, keep the dust off until we are back. I have kept it off. But the clay has gone wrong. It was put down here to be animals, and it was cold, and it waited. Now some of it is hot, and there is red in it, and it will not hold still. "
        "I did not put the red in. I have looked in all of the jars, and there is no red. TAKE THE FEVERED CLAY AWAY. Bring me some of it in your hand, so that I can show the others that it was not me.",
        [k("Fevered Clay", 6, HILLS), fetch("cvq_red_clay", 3)],
        "Do not get it on the hill. I've just done the hill.",
        "IT IS NOT OUR RED. I knew that. I am glad that somebody else has seen it.\n\nI WILL TELL YOU A THING THAT I HAVE NOT TOLD THE OTHERS. When they had gone I picked up one of the animals to dust it. It put its nose in my hand. IT WAS WARM. Nobody told me that they would be warm. I have not put it down. It is in my "
        "pocket, and it is asleep.",
        HILLS))
    A(Q("cv_half_a_ram", "The Good End", KAYA, "Half-Made",
        "I've got a soft spot for the ones in the yard, but the ones that get out are a different matter. There's a kind of a ram that they stopped halfway through. The front half's splendid, it's got horns and temper and everything. There isn't really a back half. It doesn't seem to know, and it charges, and then it's surprised every time that it can't turn round. They've "
        "hurt two of the lodge's people this week. I don't think that they're in any pain, but I don't think that it's much of a life, either. See to them for me, the ones called Half a Ram.",
        [k("Half a Ram", 8, HILLS)],
        "Stay behind them, and you'll be quite safe, because there's nothing there.",
        "Thank you. I didn't want to be the one who did it.\n\nI asked Oryon about it, whether it was wrong of them to leave a thing like that half finished and go off. He thought about it for longer than he does as a rule. He said, 'They'll have meant to come back.' Then he went and looked at the fire for a "
        "while. I haven't asked him anything since.",
        HILLS))

    # ================================================================================= THE LANTERN PROVINCES
    A(Q("cv_the_blue_dress", "The Blue Dress", ELOWAS, "Pathfinder's",
        "You mustn't tell them. That comes first, because you're going to want to. They're kind, and they'll ask you to stay for supper, and by tomorrow the lake will be the sea. We've told them. We've told them every way there is, and they laugh, and they fill your glass up, and it's still the night before. So all that you can do is to go to the party. Take this "
        "ribbon to Talissa on the green, she's doing the lanterns, and ask her to tie it on one. She doesn't need to know who it's for. My mother'll be somewhere near, in a blue dress.",
        [deliver("cvq_blue_ribbon", "Take Elowas's ribbon to Lanternkeeper Talissa on the Festival Green")],
        "If you hear somebody laughing down by the water, that's her, and don't stop.",
        "What a pretty ribbon! It's the same blue as Miri's dress. She's over there by the water, look, she's making the poor boatman laugh so hard that he's dropped his oar.\n\nI'll put it on the biggest one, and it can go out first. Who shall I say it's from? Oh, you're as bad as she is. All right, it's a secret.",
        LANTERN, nxt="cv_a_lantern_for_everybody", turn_in_npc_id=TALISSA,
        grant_items=carry("cvq_blue_ribbon", "Blue Ribbon", "It's been folded and unfolded so many times that it's gone soft as skin. It must be ten thousand years old, and it hasn't faded.")))
    A(Q("cv_a_lantern_for_everybody", "A Lantern for Everybody", TALISSA, "Lanternkeeper's",
        "I've got four hundred lanterns, and I've got six hundred people, and nobody's going without. That's how my mother did it, and she'd have my ears off. I've plenty of paper and I've plenty of string. It's the lining that I'm short of, the moth silk, because it's the silk that holds the light in when it goes out on the water. They're all round the lamps tonight, and "
        "they've gone quite silly with it. Catch me the Lamp-Drunk Moths and bring me their silk. Then you're to write one yourself, and I won't take no for an answer.",
        [fetch("cvq_moth_silk", 6), explore(108, 100, "Take a lantern down to the water's edge", LANTERN)],
        "Write what you want for next year on the side of it. It needn't be anything clever, mine always says 'dry weather'.",
        "Out it goes! Look at yours, it's overtaken the baker's. That means it's going to come true, everybody knows that.\n\nWhat did you put? No, you've got to keep it to yourself. You've gone ever so quiet. It gets some people like that, all of those lights. We'll do it again next year, and you'll come, won't you? Say that you'll "
        "come.",
        LANTERN))
    A(Q("cv_flour_in_places", "Flour in Places", RUVENNA, "Silverloaf",
        "I've got sixty dozen moon cakes to do, and I've got no light to do them by, because the good oil's run out. It's got to be serpent oil. Anything else and they taste of lamp. Boatman Ferelas used to bring it round for me, but the Canal Serpents have turned nasty this week, and they tipped him in on Tuesday. He came up with a duck on his head. I'd laugh, but "
        "I've got sixty dozen to do. Go and see to the serpents, my love, and fetch me back some oil, and I'll put a cake by for you with two sugars.",
        [k("Canal Serpent", 6, LANTERN), fetch("cvq_eel_oil", 4)],
        "Don't go near the edge in those boots, because if you go in then I'll never hear the end of it from Ferelas.",
        "You're an angel. Mind the tray. There's yours, and that's Ferelas's, and there's one for your friend by the door who never comes in. I've seen her. She looks as if she could do with feeding.\n\nI do this every year, and I'm on my feet for two days, and I say that I won't do it again. Then I see their faces. I'll do it again. Of course I "
        "will.",
        LANTERN))
    A(Q("cv_the_cat", "A Cat for Next Year", GRAN, "Grandmother's",
        "She's six, and she's asked for a cat, and I've been and got one. It's a black one with one white foot. It was going to be such a lovely surprise in the morning. Only it's got out, and it's gone up into the west gardens, and those hedges aren't safe after dark. The Clipped Wardens don't know the difference between a cat and a weed. I can't go chasing about at my "
        "age. Would you clear a path for it? You needn't catch it. If the hedges are quiet then it'll come home by itself, because I've left the fish out.",
        [k("Clipped Warden", 8, LANTERN)],
        "It answers to Biscuit, or it doesn't, but that's its name.",
        "It's come back! It's on top of the dresser, and it's eaten the fish and the cream as well, and it's looking at me as if I owed it money.\n\nShe's fast asleep. I put her lantern out on the water for her myself. I'm going to sit up for a bit, I think, and wait for the morning. I want to see "
        "her face.",
        LANTERN))
    A(Q("cv_four_panes", "Four Panes", NIVIENNE, "Glazier's",
        "Keep talking, I can listen and cut. It's eleven years' work, this one. Every pane is a different blue, and I've matched them by eye, and they're coming to see it on the first day of the new year. I've got four to go. I know just which four I want, too, and I can't make them, I haven't the ovens. But the Garden Engines have got them. It's in the eye. "
        "Some clever person set those things to trim the roses, and since the lights went green they've been trimming everybody. So you'd be doing us all a favour, and I'd have my blues.",
        [k("Garden Engine", 6, LANTERN), fetch("cvq_blue_pane", 4)],
        "Wrap them in something, and if you scratch one then I'll cry, and then I'll cut myself, and it'll be your fault.",
        "That's the one, that goes there, by the wing. That's the second.\n\nDo you know, I'm nearly afraid to put the last one in? I've had it to look forward to for so long. I think I'll leave it until tomorrow. There's no rush, is there? It'll look better in the "
        "daylight.",
        LANTERN))
    A(Q("cv_the_field_next_door", "The Field Next Door", DORREN, "Reedwater",
        "I've bought it! I signed the paper this morning. That's sixty more rows, right down to the water. I'll tell you what I didn't buy, and that's his lordship's guests. They've been coming down off the terraces all week, and they dance in it. In the crop! They never sit down. I asked a footman to fetch them out, and he smiled at me, and he put me through a "
        "fence. He used to carry the bags, that lad. He couldn't lift a sack of barley in the spring. Get every Fever-Bright Footman off my land, would you, before there's nothing left to cut.",
        [k("Fever-Bright Footman", 8, LANTERN)],
        "They'll ask you ever so nicely to go away, and that's when you want to duck.",
        "Oh, that's grand. It'll stand up again, barley does, if it gets a bit of sun on it.\n\nI'm giving half to each of my boys. They fight like cats, so I've put a ditch down the middle. You come by in the spring and I'll show you. We'll have the first rows in by then, and you won't know the "
        "place.",
        LANTERN))
    A(Q("cv_the_fourth_letter", "The Fourth Letter", CAELWYN, "Astronomer's",
        "I've written to the palace three times, and each time I've had back a very nice card with a ribbon on it that says how busy everybody is. There's a light in the sky, there, over the wall. It wasn't on last year's chart. It's green, and it's getting bigger, and I've measured it, and it isn't in the sky at all. It's just behind the sky, and it's coming through. I won't write "
        "to the palace again. There's an old moonpriest on the processional called Orivel, and he keeps the calendar, and he's as stubborn as I am. Take this one to him.",
        [deliver("cvq_star_letter", "Take Caelwyn's letter up the Moon Road to Moonpriest Orivel, at the Full Moon plaza")],
        "Don't show it to anybody with a ribbon on. I've started to dislike that ribbon.",
        "He's still up on that hill, is he? He told me in my fortieth year that my leap day was wrong, and he was right, and I've never forgiven him.\n\nLet me read it. Yes, I see. He's marked where it'll come through, and he's marked when, and he's asked me to check his sums. They're quite correct. I'm going to put this in my "
        "robe, and I'll go on with the service. I don't know what else to do.",
        LANTERN, turn_in_npc_id=ORIVEL,
        grant_items=carry("cvq_star_letter", "The Fourth Letter", "Two pages of sums and one line of writing. The line says: 'Tell me that I'm wrong.'")))
    A(Q("cv_ask_me_nothing", "Asked Not to Ask", ITHRIEL, "Moonward",
        "The light's for the festival. There, I've said it, and that's my duty done. Now I'm going to tell you something that isn't my duty. There are people coming down from the big house, through my gate, dressed for a ball, and they haven't slept in nine days. I've had to stop one of them walking into the lake. She said that she felt wonderful. She broke my "
        "sergeant's arm. I've been ordered to let them by, because they're guests of the crown. Nobody's ordered you to do anything, though, have they? Every Fever-Bright Guest has to come by the rose walk, and there's always a Rosewalk Saber or two in among the roses.",
        [k("Fever-Bright Guest", 8, LANTERN), k("Rosewalk Saber", 4, LANTERN)],
        "I didn't see you, and I'm going to go on not seeing you until about midnight.",
        "I didn't see any of that, and I'm grateful.\n\nThere's a ribbon on every one of them, did you notice? It's on the wrist, a red one. I thought that it was the fashion. Then I found one on my sergeant's pillow, with a card, and it said that she was so sorry about his arm, and would he like it to stop hurting.",
        LANTERN))
    A(Q("cv_never_better", "Never Better", MAELIS, "Steward's",
        "His lordship isn't receiving. He's never been better. I nursed him all through the spring, and I'd ordered the black cloth, and then a lady came to call. She had a red coat on. She was so charming to everybody. She brought a case of wine, and he had one glass, and he got up out of bed and ate a whole goose. Now they're all having it. I'm only the "
        "steward. But I've been doing the washing up, and it won't come off the glasses, and the lady asked me so sweetly for a list of everybody's names. Would you gather the glasses in from the guests and the footmen, and take them to somebody who knows about wine?",
        [fetch("cvq_wine_glass", 8)],
        "I haven't had any myself. She did offer it to me, and she looked at me for quite a while when I said no.",
        "Is that all of them? I've counted, and there are more glasses than there were guests.\n\nI gave her the list. I thought that you should know. I'd written half of it before I thought to ask her what it was for, and she patted my cheek. She said, 'It's only so that I know who to thank.' There's a nurse up on the Moon Road, and I'd like her to have "
        "one of these.",
        LANTERN, nxt="cv_a_tray_of_glasses"))
    A(Q("cv_a_tray_of_glasses", "A Tray of Glasses", MAELIS, "Red-Rimmed",
        "I've wrapped the cleanest one up in a napkin, and I've put the cork in with it. Healer Anvess has a tent at the top of the Moon Road, behind a rope. She sent down to us four days ago to ask what the first of them had been drinking, and his lordship told me not to answer. I've been in service in this house for two hundred years, and I've done as I was told for all of them. "
        "Take it to her, and tell her that I'm sorry that it's late.",
        [deliver("cvq_wrapped_glass", "Take the wrapped glass up the Moon Road to Healer Anvess Greymantle, in the Quarantine")],
        "Go by the garden door. He's awake, he's always awake, and he does like to look out of the windows.",
        "Put it down there, on the cloth, and don't touch the rim. I asked them for this four days ago!\n\nThat isn't wine. There's a little wine in it, for the look of the thing. It's blood, and it's very old, and it isn't dead. Do you see? It's climbing up the side towards your hand. Well, now I know what I'm "
        "nursing, and I think I was happier before.",
        LANTERN, turn_in_npc_id=ANVESS,
        grant_items=carry("cvq_wrapped_glass", "Glass in a Napkin", "A tall glass, wrapped up in a linen napkin with a lord's crest on it. There's a red mark on the linen that wasn't there a minute ago.")))

    # ================================================================================= THE MOON ROAD
    A(Q("cv_a_month_in_one_night", "A Month in One Night", YSSANDE, "Pilgrim's",
        "We always said that we'd do it next year. My husband was a clockmaker, he couldn't leave the shop, and then he couldn't leave his bed, and now I've got sixty years of next year to walk off. You start on the dark plaza, and you go along while the moon fills up, and then you go along while it empties, and by the end you've had a whole month. You can put a lot down in a month. My "
        "knees have gone, though, and I've only got as far as the camp. Would you walk it for the two of us? Stop at each one, and don't hurry it. I'll know if you've hurried.",
        [explore(26, 94, "Stand on the First Dark", ROAD), explore(119, 86, "Stand on the Full Moon", ROAD), explore(204, 58, "Stand on the Last Dark", ROAD)],
        "You're meant to think about somebody. It doesn't have to be a dead one.",
        "You were a good long time, so that's all right.\n\nI could hear the bells from here. Did you put something down? You look lighter. He'd have liked you, he'd have shown you the shop. I'm going to stay here for the night, I think, and go home in the morning, and open up. The clocks'll want "
        "winding.",
        ROAD))
    A(Q("cv_the_ninth_stone_cracked", "It Cracked on Tuesday", ORIVEL, "Moonpriest's",
        "I've swept this road for six hundred years. I know every stone of it, and there isn't a mark on one of them, because I wouldn't have it. On Tuesday the ninth stone cracked, right across, and it's warm to the touch, and at night there's a light in it. They told me it was the frost. Then the shadows began to get up and walk about, off the dark side of the "
        "plazas. The Eclipse Shades, I call them, and they've each got a bit of my stone in them. I want them off my road, and I want the pieces back. I'll mend it. I don't care what it is, I'll mend it.",
        [k("Eclipse Shade", 8, ROAD), fetch("cvq_moon_chip", 5)],
        "Keep to the bright side of the plazas, and if your shadow turns round and it's looking at you, hit it.",
        "That's all of the edge, and most of the middle. I can set that. It'll take me until the morning.\n\nHold this piece for a moment. Can you hear that? I thought it was water. It isn't water, it's a great many people walking, a very long way down, and they're all in step. I'm going to set it anyway. You can't leave a road with a "
        "hole in it.",
        ROAD))
    A(Q("cv_eleven_thousand_glaives", "Eleven Thousand Glaives", SENDRATH, "Quartermaster's",
        "Eleven thousand, it says here, and to be at the wall by midnight. Then it's another thousand, by hand, in the same writing. I've been a quartermaster for three centuries, and I know what a festival needs. It needs trestle tables. So I went up to the wall and had a look for myself, and there's a green light up there, and there are things coming out of it with axes. They're only scouts, "
        "and they had a good look at me too. I'm not a brave man. I'd like you to go and get me one of the sticks that the Cracklight Scouts carry. They keep cutting notches in them, and I know a tally when I see it.",
        [k("Cracklight Scout", 6, ROAD), fetch("cvq_fel_tally", 3)],
        "It's the second plaza from the end, and you'll see the green before you hear them.",
        "It's a tally. They're in hundreds. That's a hundred hundreds, and then he's started again on the other side.\n\nI've got eleven thousand glaives, and four hundred soldiers, and one of them's asked me for the day off tomorrow, because it's his sister's wedding. I gave it to him. I told him to go tonight. I told "
        "him that he should go a long way away.",
        ROAD))
    A(Q("cv_stand_here_with_me", "Stand Here With Me", REYLA, "Sentinel's",
        "I've told two hundred people tonight that it's nothing. I've got it down so well that I can do it with a smile. I've been in for eight months. I joined because I liked the cloak. There's a gap in the light over there, about as wide as a door, and little ones come through it, and they giggle. I've been told to say that they're fireworks. I can hold the front of the "
        "plaza if somebody'll do the side. I don't need you to be a hero, I'd only like it not to be just me. Every Cracklight Imp comes through giggling, and then there's a Cracklight Scout behind it.",
        [k("Cracklight Imp", 8, ROAD), k("Cracklight Scout", 4, ROAD)],
        "If I start laughing, don't worry about it, I do that. My hands are fine, look, they're quite steady.",
        "We did that. We did that, you and me! Did you see the last one's face?\n\nI'm going to tell my mother about you. I'm on till dawn, and then I've got two days off, and I'm going to sleep for all of it. Thank you for standing with me. You didn't have to, and I don't think you're "
        "the sort who says so, but I noticed.",
        ROAD))
    A(Q("cv_theyre_getting_better", "They're Getting Better", ANVESS, "Greymantle",
        "I've nursed the red pox and the shaking sickness, and I've sat with people while they went, and none of that ever frightened me. This one does. She was ninety. She couldn't lift a spoon on Sunday. On Monday she thanked me and folded up her blanket and put her hand through the tent pole. They get better, and they go on getting better, and there's less "
        "of them in there every day. I've got a rope up, and I've got nothing to hold it with. If the Recovered Patients come back over it, they'll be in the villas by midnight. I'm asking you to do what I can't. I took an oath.",
        [k("Recovered Patient", 10, ROAD)],
        "They'll know your name if you've told anybody it. Don't answer them, and don't let them take your hand.",
        "I've written all of their names down. Somebody ought to, and it oughtn't to be her.\n\nShe came by, you know, at the start. She had a red coat on, and she stood just there, on the other side of the rope, with her head on one side. She asked me if it hurt them. I said no, not that I could tell. She looked so "
        "disappointed.",
        ROAD))
    A(Q("cv_follow_the_thread", "Follow the Thread", TESSALY, "Red-Thread",
        "The orders are to follow the red thread. It runs through this whole night like a stitch, from the big house to the wall, and it's carried by couriers. They wear grey, they walk fast, and you can see through them a bit when they're in front of a lamp. Each of them has a card to deliver. I've been in the Hunt for nine years, and I've been told not to save anybody, so what I'm "
        "going to do is ruin her post. Stop the Red-Thread Couriers, and bring me the cards. If he asks me then I'll say that I was following it. I was just following it from in front.",
        [k("Red-Thread Courier", 6, ROAD), fetch("cvq_courier_note", 5)],
        "They're only quick in a straight line. Get in front of them, and be somewhere that they don't expect.",
        "'Of course you may have another year. Do send me the names.' They're all the same card. She hasn't even changed the wording.\n\nThat's what it costs, then. You get your year, and somebody on a list pays for it, and she doesn't say so, she just asks you for the list. He asked her for one more year, that lord down there. "
        "He's got four hundred guests.",
        ROAD, nxt="cv_her_handwriting"))
    A(Q("cv_her_handwriting", "Her Handwriting", TESSALY, "Ranger's",
        "Take these up to the lodge. Put them in his hand, and don't let him make a joke of it. I wrote him a very long letter about this place, and I asked him how he could stand to have a door to it and not lift a finger. He wrote back. It was one word, and it was my name. I've thought about that a good deal. I was furious for a week. Then I thought that he "
        "doesn't remember names. He's never got anybody's right. He'd have had to go and ask somebody.",
        [deliver("cvq_courier_cards", "Take the couriers' cards to Oryon in the Long Lodge")],
        "Tell him that Vane says it's her handwriting, and tell him I spelled it right too.",
        "It's her best writing, too. Look at the tail on that y. She must have been having a lovely evening.\n\nVane's angry with me. Good, I like her angry, she shoots straighter. She wants to know why I don't stop it. You do as well, it's all over your face. If I put my hand in there and saved the one girl, in the blue dress, do you know what she'd do? She'd "
        "be so pleased. She'd know what I liked.",
        ROAD, turn_in_npc_id=ORYON,
        grant_items=carry("cvq_courier_cards", "Bundle of Cards", "Little cards, tied up in red. They've all got the same thing written on them, and they smell of roses.")))
    A(Q("cv_the_dreadful_noise", "The Dreadful Noise", ONDRIENNE, "Starfall",
        "I'm so glad that somebody's come. Are you from the council? You can see for yourself what it's like. There's the green light, all night, straight in at the bedroom window. There's the marching. And now somebody's let the Garden Sabers out, and they've been at my white peacocks! I had eleven. I've got a dinner on Thursday, for "
        "sixteen, and I can't have half eaten peacocks on the lawn. I've told my husband that I want to be gone from here by the spring. Do something about the cats, and then you might go and have a word with somebody about the noise.",
        [k("Garden Saber", 8, ROAD), k("Road Sentinel", 4, ROAD)],
        "And tell those great clanking Road Sentinels to keep off the camellias, or knock them over, I don't mind which.",
        "Well, that's something. I've got four peacocks, and one of them's sulking.\n\nYou're not from the council, are you? You keep looking over at the wall. Everybody does it, and then they see me looking, and they say something about the weather. I'm not a stupid woman. I've ordered the flowers for Thursday anyway. I thought that somebody "
        "should.",
        ROAD))

    # ================================================================================= THE QUIET AZEROTH
    A(Q("cv_nobody_came", "Nobody Came", THIRD, "Ferry",
        "This one's the hard one, and I say so to everybody, and nobody believes me until they've come back. There aren't any monsters through there to speak of. It's only Durotar. It's the same hill, and the same well, and a woman sweeping the same step. It's only that none of you ever came. No ships, no strangers, nothing fell out of the sky, and nobody ever got "
        "stuck here and had to make the best of it. They're all quite well. Tracker Voss is just inside, and he'll walk you through it. Take him his flask, he's been on his own for a while.",
        [deliver("cvq_voss_flask", "Take Voss's flask through the Third Door to Tracker Iden Voss")],
        "It isn't sad while you're in there, so you'll think that you've got away with it.",
        "He's sent me tea, bless him. He always puts too much honey in.\n\nI'll tell you how I do it. You pick one thing that's still the same, and you go and stand next to it for a bit. I do the well. Then you can go and look at the rest. They'll like you, they like everybody. They just "
        "won't know what you're for.",
        LODGE, nxt="cv_go_and_say_hello", turn_in_npc_id=VOSS,
        grant_items=carry("cvq_voss_flask", "Voss's Flask", "A dented tin flask of tea with a great deal of honey in it. The label says NOT WHISKY, and then under that, in different writing, PITY.")))
    A(Q("cv_go_and_say_hello", "Go and Say Hello", VOSS, "Quiet-Road",
        "You know where you are, don't you? You've stopped looking at the map. Then you'll know the way to Razor Hill, and I think you should just walk in, the way that you did the first time. Have a look at the cliffs on the way, over by the start of the valley. There's nobody in the tents there. Somebody put up a hundred of them, and they couldn't tell me why. Say hello to Yazka on the "
        "gate. She'll tell you that you're not on her list, and you're not to mind. She says it to me every single day.",
        [explore(166, 136, "See the empty tents at the mouth of the valley", QUIET), explore(156, 64, "Walk into Razor Hill", QUIET)],
        "Don't tell them where they've seen you before. They haven't, and it only worries them.",
        "Good afternoon to you! You're not on my list. That's all right, though, there's only the four on it, and one of them's a goat.\n\nYou came in by that gate as if you'd done it a thousand times. You even ducked for the low beam, and everybody hits their head on the low beam. Where did you say that you were "
        "from?",
        QUIET, turn_in_npc_id=YAZKA))
    A(Q("cv_the_short_list", "The Short List", YAZKA, "Gatewatch",
        "Nothing's happened here since the spring. In the spring a cart lost a wheel. So when the boars started running I thought, well, that's something, and then one of them went through the wall of the smithy and out by the other side, and it didn't stop to look at the hole. It had red eyes. It was sweating. I've been round boars my whole life, and they're lazy. I've put "
        "'BOARS' on my list. It's the fifth thing. Would you see to the Fever-Struck Boars for me? I'd go, but I'm the only one on the gate, and if I leave it then there's nobody to be on it.",
        [k("Fever-Struck Boar", 10, QUIET)],
        "They're down along the river, mostly. Mind the big one, he's just big.",
        "That's five things on the list, and one of them crossed off! I've never had one crossed off.\n\nYou're good at that. I mean it, you're better than our sergeant, and he saw a war. What do people need you for, where you're from? It must be terrible there. Or it must be wonderful. I can't tell from "
        "your face.",
        QUIET))
    A(Q("cv_the_big_table", "The Big Table", GROSHKA, "Guest-House",
        "I had the carpenter make me a table for twenty. There are nine of us in the village. He asked me who it was for, and I said I'd know when they got here. That was six years ago. I lay it on feast days. I know that it's silly. Only they've started coming up the road at night, in ones and twos, and they stop outside, and I can see the lamp through "
        "them. They look so tired. I put a plate out on the step, and in the morning it's still there. Urzoth says that they're spirits and that somebody should send them on. If each Unarrived Traveller has got to go, then I'd like it to be somebody kind who sends them.",
        [k("Unarrived Traveller", 8, QUIET)],
        "They'll ask if you know them. Say yes, if you can bear to, it doesn't cost you anything.",
        "Did they say anything? No, don't tell me. Tell me when I'm sitting down.\n\nI think that I was meant to have a full house. I've thought so ever since I was a girl. I think there was going to be noise, and people treading mud in, and somebody singing the wrong words on the stairs, and I'd have complained about it every day of my "
        "life. I'm going to leave the table up.",
        QUIET))
    A(Q("cv_good_hinges", "Good Hinges", KURZUL, "Hingemaker's",
        "You want something with an edge on it, and I can see that, and I haven't got one. I've got hinges. I've made four thousand hinges, and there isn't a squeak in the lot. A door that hangs right's a thing of beauty. The trouble's the pins, because they wear. Then my nephew brought me a tooth off a Thunder Ridge Longtail, and I put it in the kitchen door, and it's "
        "not worn at all, and it closes itself. You do get a bit of a tingle. I'd like enough to do the whole village. You look as if you know which end of a lizard to stand at.",
        [k("Thunder Ridge Longtail", 6, QUIET), fetch("cvq_storm_tooth", 4)],
        "Hold them with a bit of cloth. My nephew didn't, and he couldn't feel his nose until the Wednesday.",
        "Listen to that. You can't, can you? That's what a good hinge sounds like.\n\nThat's quite a blade you've got. May I see it? It's lovely work. Somebody sat up all night over that. I'd have liked to do that, once. I think that I'd have been good. But nobody's ever come in and needed one, and it doesn't do to make a thing "
        "like that for nothing.",
        QUIET))
    A(Q("cv_fruit_with_boar", "Fruit With It", URZOTH, "Cookfire",
        "I'm going to tell you something, and I'll thank you not to repeat it. It's boar, and it's always boar. I've cooked it every day for eleven years, and it's good, and everybody says so, and I could cry. There's a troll in the Crossroads, and she told me that you could put fruit with it. I told her she was an animal. I've not slept since. I want you to bring me the good end of some of those "
        "boars, and I've already got an apple. I'm going to do it at the back, where nobody'll see.",
        [fetch("cvq_quiet_bacon", 6)],
        "If anybody asks you, then the apple's for the goat.",
        "Shut the door, and try that.\n\nIt's good, isn't it? It's so good. Where's that been? It's as if there were a hundred things that you could've put with boar, and there was somebody who was going to come and tell me all of them, and they got held up. I'm going to try it with a plum. Don't look at me like that, I'm "
        "allowed.",
        QUIET))
    A(Q("cv_nine_silver", "Nine Silver", SORRIN, "Four-Roads",
        "I bet Gazra nine silver that somebody'd come down one of these roads one day that I didn't know. I've sat here for a year. I know everybody who comes by, there are thirty one of them, and I know what they had for breakfast. And now there's you, and I've lost it, or I've won it, I can't remember which way round we had it. Nobody's ever asked me to scout anything. I've got the "
        "horn, and I've got the wolf, and I'm an outrider! So here's what I'd like. I'd like a report. Go up to the still water, and down along the coast, and come back and tell me about it as if it mattered.",
        [explore(36, 31, "Scout the still water", QUIET), explore(194, 104, "Scout the quiet coast", QUIET)],
        "Do it properly, won't you? I want numbers, and I want to know which way the wind was.",
        "'Wind from the east, light, and the water's clear. One troll, fishing.' That's a report! That's a real one. I'm going to pin it on the wall.\n\nI don't know what I'd be scouting for. I sit here some nights, and I look up the road, and I've got my hand on the horn, and I'm ready. I couldn't tell you what for. I just think that somebody "
        "ought to be.",
        QUIET))
    A(Q("cv_four_days_to_the_bluff", "Four Days to the Bluff", HINTO, "Drover's",
        "She'll have the lamp out, on the high rise, and she'll be able to see me from a day off. I bring forty down for the grass and I take forty home. It's thirty six, just now. They've got a fever, some of the kodo from the wild herd, and they come through mine at a run and take a few along with them. A kodo that runs until its heart stops! I've never "
        "seen it. There was something tied on the horn of the one that I put down myself. I don't know who'd do that. Stop every Fever-Struck Kodo that you see, before they get the rest. I want to be home by the new moon.",
        [k("Fever-Struck Kodo", 6, QUIET), fetch("cvq_red_thread_quiet", 3)],
        "They'll not turn once they've started. So you get out of the way first, and be brave after.",
        "You're kind to do it. I'll tell her about you. She'll want to know what you looked like, and what you ate.\n\nYou've got a strange look on you. It's when I say about the Bluff. It's only a town. It's got windmills, and a lift that sticks, and my wife. Have you never been there? Then I don't know why you'd be sorry. Come up and see it. It isn't going "
        "anywhere.",
        QUIET))
    A(Q("cv_somebody_outside", "Somebody Outside", GAZRA, "Huntress's",
        "Every night de same, mon. I wake up, and I t'ink, I left somebody outside. I go round de camp and I count. Dey're all in. So I lie down, and I hear dem again, walkin' about, out south of here, where de grass don't grow right. I went down dere. Dere's shapes on de ground, all laid out in rows, like somebody marked out a town and den forgot. And dere's "
        "people in it, tryin' to build it. Dey got no hands to hold de hammer. I hunt what's hungry, I don' hunt dat. So you go, and lay each Unarrived Builder down, and den maybe dey let me sleep.",
        [k("Unarrived Builder", 8, QUIET), fetch("cvq_house_plan", 4)],
        "Don' step inside de lines if you can help it. It feel like walkin' into somebody's kitchen.",
        "Dis one got a blue door. 'Kitchen gets de mornin' sun.' Somebody t'ought about dat. Somebody walked round and round and looked where de light was.\n\nI ain't never gonna meet dem, am I? I don' know who dey are, and I miss dem. You ever hear anyt'ing so stupid? I'm gonna keep dis. I'm gonna put it up over my bed, "
        "and den somebody's home.",
        QUIET, nxt="cv_youre_too_loud"))
    A(Q("cv_youre_too_loud", "You're Too Loud", GAZRA, "Farseer's",
        "Dere's an old orc sittin' in de middle of dem shapes, name of Ragath. He was a farseer, a good one. Nine years ago he got up in de middle of supper, and he said, 'Where is everybody?' And we was all sittin' dere, mon! He been out dere ever since, wit' chalk. He don' eat unless I bring it. Take him dis, and sit wit' him while he have it. He only shout because he can't hear himself. He "
        "say it's too quiet, and den he say it's too loud. Maybe you make some sense of him. You got de look of somebody he been waitin' on.",
        [deliver("cvq_ragaths_supper", "Take Ragath's supper to him in the middle of the Outlines")],
        "He gonna cry when he see you. He cry at everybody, but I t'ink dis time he gonna mean it.",
        "It's one of you! Sit down, sit there, that's your one, I drew that one six years ago. Put your feet in it. Do they fit? Oh, they do, they fit!\n\nI'm not mad. They've been very kind about it, but I'm not mad. There's a noise that ought to be here, and it isn't, and I'm the only one who can hear that it's not. I've been drawing round the "
        "holes.",
        QUIET, nxt="cv_everyone_ive_drawn", turn_in_npc_id=RAGATH,
        grant_items=carry("cvq_ragaths_supper", "Ragath's Supper", "Boar, with an apple in it. There's a note pinned to the cloth that says EAT IT WHILE IT'S HOT YOU OLD FOOL.")))
    A(Q("cv_everyone_ive_drawn", "Everyone I've Drawn", RAGATH, "Chalk-Drawn",
        "I've got nine years of them down here. That's a tall one, he laughed all the time. That's two sisters. I don't know their names, I only get the shape, and how loud they'd have been. I did them all so that when somebody came they'd know that they'd been missed. But there's a thing here now that's rubbing them out. It isn't the poor lost ones. It's the Watchmen. They go up and down my rows with a "
        "lamp, and they put their boots on the faces. They didn't come out of a hole in the world. Somebody sent for them. Drive off every Unarrived Watchman, up by the city gate. Then I'll show you yours.",
        [k("Unarrived Watchman", 8, QUIET)],
        "Go round the edges of them, not across. You wouldn't walk over a person, would you?",
        "Look, here's yours. I did it the winter that I nearly gave up. I didn't have your face, I just had how loud you were, and I ran out of chalk, and I went on with a bit of brick.\n\nI don't know why you never came. I don't know if there's a why. The spirits won't say, and when I ask them they all look the other way, like "
        "children. But you'd have been so much trouble! It'd have been so good. Here, this was tied to a Watchman's lamp, and I don't like how red it is.",
        QUIET, nxt="cv_three_kinds_of_red"))
    A(Q("cv_three_kinds_of_red", "Three Kinds of Red", RAGATH, "Lamp-Red",
        "Take it away from here. I don't like it near my drawings. It's silk, and it was tied on that lamp in a bow, and when I touched it I heard somebody laughing. I've listened to this place for nine years, and it's the only thing that I've ever heard laugh. It was a woman, and she wasn't laughing at anything. She'd come here because it was sad, and she wanted to have a look. "
        "There's a man that your friend by the door works for. He came out here once, and stood at the edge, and he took his hat off. Give it to him.",
        [deliver("cvq_lamp_ribbon", "Take the red ribbon back to Oryon in the Long Lodge")],
        "Come back afterwards, if you can. You needn't do anything. You can just sit in yours.",
        "She went there too. Now why would she do that? There's nothing for her to eat.\n\nOh, I see. She went to look at it. She went to a place where nobody ever came, and walked about in it by herself, and had a lovely time. I'd forgotten that about her. I went there once, you know. I didn't stay. It's very quiet, and I kept "
        "thinking that you'd be along.",
        QUIET, turn_in_npc_id=ORYON,
        grant_items=carry("cvq_lamp_ribbon", "Ribbon off a Lamp", "A foot of red silk ribbon. It was tied in a bow, and it's kept the shape.")))
    A(Q("cv_what_the_drillmaster_ordered", "Tents for a Hundred", HAKKA, "Drillmaster's",
        "I don't hold with feelings. I've got three recruits. I've got a hundred tents, and a hundred bedrolls, and I air them, every week, because an order's an order. One of the three's no good, one of them's homesick, and the third is Dorg. Dorg gets up before I do and hits a post until his hands bleed. There's nothing to fight! I tell him that, and "
        "he says, 'Not yet.' So I'd like him to see what a fight looks like, and then he might take up baking. Go down to the coast and deal with the Quiet Coast Crawlers. He'll be watching you from the rocks. He thinks that I don't know.",
        [k("Quiet Coast Crawler", 8, QUIET), fetch("cvq_quiet_shell", 4)],
        "Make it look difficult, if you can. I don't want him to get ideas.",
        "Well, that didn't work. He's been back an hour, and he's hit the post four hundred times.\n\nHe asked me who trained you. I said that I didn't know. He said, 'I bet it was somebody like you.' I've got something in my eye. It's the dust off these tents. I'm going to put a few more bedrolls out, just the one row. It does no harm to be "
        "ready.",
        QUIET))

    # ================================================================================= HER NAME
    A(Q("cv_her_name", "Her Name", ORYON, "Hunt-Sworn",
        "You've been to all three, and you've brought me a ribbon out of each of them, and you didn't ask me to hold your hand. I'm very nearly impressed. So I'll tell you who she is. Her name's Morrigan. You can say it as loudly as you like, it isn't that kind of name. She's old, and she's clever, and she's never let go of a grudge in her life, and it was her on the first day, and at the party, and out in "
        "all that quiet. She does it because she likes it. There isn't any more to it than that, and I've looked. Now go and thin out what she's left. The Fevered Clay, the Recovered Patients, the Fever-Struck Prowlers. I want her to notice.",
        [k("Fevered Clay", 6, HILLS), k("Recovered Patient", 6, ROAD), k("Fever-Struck Prowler", 6, QUIET)],
        "I'd come with you, but then it wouldn't be any fun, and you'd be dead.",
        "She'll have felt that. She'll be sitting very straight, somewhere, and pretending that she hasn't.\n\nThe cracks go further down from here. There's worse underneath, and she's at the bottom of it, and I'm not going to send you there yet. You're not ready. That isn't a kindness, I just hate a short hunt. Go and get "
        "strong. I'll be thinking about you, and then I'll forget, and then you'll come in and I'll be so pleased.",
        LODGE, requires_quests=["cv_anything_red", "cv_her_handwriting", "cv_three_kinds_of_red"]))
    out += LOWER.build(Q, k, explore, fetch, deliver, carry)
    out += DEEPS.build(Q)
    _own_rewards(out)
    return out


#: the chains' last quests pay in things made by hand, all of them item level 66 (tools/build_caverns_quests.py):
#: quest -> [(name, slot, made of or kind of weapon, stat line, flavour)]
FINALES = {
    "cv_anything_red": [
        ("Hearth-Mother's Hood", "head", "cloth", "w_mp5", "It smells of the first smoke there ever was."), ("Mantle of the Only Fire", "shoulder", "leather", "a_crit", "Fringed with grass that nobody had trodden on."),
        ("Ember-Kept Bulwark", "off_hand", "shield", "t_block", "Aiyana props it round the fire when the wind gets up."), ("Band of the Ninth Guest", "ring", "accessory", "c_crit", "There weren't many rings yet, so she had to explain it."),
        ("Firekeeper's Links", "waist", "mail", "h_mana", "It's warm on the side that you wear facing the camp.")],
    "cv_what_it_ran_from": [
        ("Boots-On-to-Sleep", "feet", "leather", "a_hit", "Deoh laced them himself. They come off in one pull, and he's timed it."), ("Marksman's Second Opinion", "ranged", "bow", "a_crit", "He wanted a witness, and he gave the witness a bow."),
        ("Heel-Print Pendant", "neck", "accessory", "c_haste", "A plaster cast of a very small footprint. Nobody likes to look at it for long."), ("Sabatons of the Long Stride", "feet", "plate", "s_hit", "You take bigger steps in them than you meant to.")],
    "cv_the_only_mistake": [
        ("Fennelby's Backwards Compass", "off_hand", "tome", "c_hit", "It's right about everything but one bay."), ("Plan-Reader's Spectacles", "head", "mail", "h_crit", "Tilt your head to the left and it all makes sense."),
        ("Hammer Somebody Threw", "main_hand", "mace_1h", "t_def", "It landed next to the mistake. You can still feel how annoyed they were."), ("Chalk-Line Wraps", "wrist", "cloth", "w_haste", "Every thread in it is dead straight."),
        ("Three-Mile Greatsword", "main_hand", "sword_2h", "s_crit", "It isn't three miles long, but it was cut along something that is.")],
    "cv_a_tray_of_glasses": [
        ("Steward's White Gloves", "hands", "cloth", "w_crit", "Two hundred years in service, and not a mark on them."), ("Black Cloth, Not Needed", "back", "cloth", "c_haste", "He'd ordered it in the spring. It's very good cloth."),
        ("Garden Door Key", "main_hand", "dagger", "a_haste", "It's a big key, and somebody's put an edge on it."), ("Serving-Tray Vambraces", "wrist", "plate", "t_dodge", "Silver plate, beaten round the arm, with a crest upside down on it.")],
    "cv_her_handwriting": [
        ("Vane's Angry Quiver-Strap", "waist", "leather", "a_pen", "She shoots straighter when she's cross, and she's been cross for nine years."), ("Ruined Post", "neck", "accessory", "w_crit", "A card that never got there, folded up small."),
        ("Lamplit Rifle", "ranged", "gun", "a_ap", "You can see a courier through it a moment before you ought to be able to."), ("Moonroad Breastplate", "chest", "plate", "p_crit", "Every plaza on the road's cut into it, from the dark one to the dark one."),
        ("One-Word Reply", "ring", "accessory", "s_crithit", "There's a name inside the band, and it's spelled right.")],
    "cv_three_kinds_of_red": [
        ("Brick and Chalk", "main_hand", "staff", "w_big", "Ragath drew with one end until it ran out, and then he drew with the other."), ("Your Own Outline", "chest", "leather", "bear", "He drew it six years ago, and it fits."),
        ("Spaulders of Being So Much Trouble", "shoulder", "plate", "s_haste", "It would've been so good."), ("Loud Boots", "feet", "mail", "a_crithaste", "He could hear you coming in these, and he was glad of it."),
        ("Cowl of the One Who Noticed", "head", "cloth", "c_crit", "Put it on, and you can hear what isn't there.")],
}
#: the zone's story ends here, and this one's a pick of five epics (item level 69, what the heroic dungeons are)
EPIC_FINALE = ("cv_her_name", [
    ("Hers, Untied", "neck", "accessory", "any_sp", "Three red ribbons, plaited together. She'd be livid."),
    ("The Hunter's Good Opinion", "ring", "accessory", "any_ap", "He took it off his own hand, looked at it as if he'd never seen it before, and gave it to you."),
    ("Cloak for a Clever Animal", "back", "cloth", "any_heal", "He says that you looked cold. He didn't ask."),
    ("Last One Standing", "waist", "plate", "t_parry", "Everybody else in the room was on one knee."),
    ("A Short Hunt", "main_hand", "dagger", "a_crit", "He hates those, so he'd like you to have it."),
])


# the ages underneath and the Red Court (tools/caverns_lower_quests.py)
from tools import caverns_lower_quests as LOWER  # noqa: E402
HUB_GIVERS |= LOWER.HUB_GIVERS
for _c, _rows in LOWER.FETCH_DROPS.items():
    FETCH_DROPS.setdefault(_c, []).extend(_rows)
# and the five dungeons' (tools/caverns_deeps_quests.py)
from tools import caverns_deeps_quests as DEEPS  # noqa: E402
CALLED = DEEPS.CALLED
LOWER_FINALES, EPIC_FINALES = LOWER.FINALES, [EPIC_FINALE, LOWER.EPIC_FINALE, DEEPS.EPIC_FINALE]
