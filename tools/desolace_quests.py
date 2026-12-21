"""
Desolace's quests (30-40, and the dungeons up to 52): the three open maps, Shadowprey Village, the three caves, Thunder
Axe Fortress and Maraudon. Read by tools/build_desolace_quests.py, which holds them to every rule before anything is
written. The brief is the project doc claude/desolace_brief.md; the writing bar is the giver talking, first person,
five or six sentences, a short accept beat that adds something, and a turn-in that reacts and moves the story.

Kyle, 20 Dec 2026: "Let's see if you can make desolace not boring", and about 70% of the quests from Shadowprey.

THE STORY
  THE BURNING ROAD (30-33). The closed road out of Stonetalon is open again, and the first people anyone meets are an
    orc on the gate and the Ghost Walkers' camp on the road. The fires on Thunder Axe came back the week the world
    changed, the Kolkar raid anything that moves, and the camp sends word down to Shadowprey, because nobody else is
    going to help. From the village the work goes back north: the Burning Blade on the ridge and in the fortress, the
    Kolkar's spring and their den, the drowned ruins of Ethel Rethor, and the first gold badland of the graft.

VOICE (Kyle): whole sentences the way a person says them, contractions, no dashes, no sentence of one or two words,
the useful thing first, every kill target named, no count beside an objective word. ASCII only. Earth only in speech,
and light at these levels: the Earthborn who came through with Death Valley carry it.
"""
from tools.build_durotar_quests import kill, fetch  # noqa: F401
from tools.shattered_reaches_quests import R, explore as _explore, deliver, gather, carry, boss  # noqa: F401

DN = "desolace_north"
DM = "desolace_middle"
DSO = "desolace_south"
TOWN = "shadowprey_village"
HOOF = "hoofrock_hollow"
TAF = "thunder_axe_fortress"

# ---- Shadowprey Village (the hub)
HEADMAN, CRIER, TERESA, ROY, WAYA = "sp_headman", "sp_crier", "sp_ranger", "sp_prospector", "sp_ghost_walker"
HASHA, TAHWA, VASHIRA, GRENZIK, ZULDEN = "sp_net_mender", "pt_sp_fish", "pt_sp_herbs", "pt_sp_hide", "pt_sp_works"
TIKKI, OZENJI, SHAYNU, NAKOA, KAZU = "pt_sp_cloth", "pt_sp_wood", "ct_shadowprey", "sp_wind_rider", "sp_gate_guard"
# ---- Desolace North: the Ghost Walkers' camp, and the Stonetalon gate
MAHKOH, HANOQA, KEHALA, DAKRATH = "dn_ghostwalker_elder", "dn_ghostwalker_scout", "dn_ghostwalker_healer", \
    "dn_road_warden"

HUB_GIVERS = {HEADMAN, CRIER, TERESA, ROY, WAYA, HASHA, TAHWA, VASHIRA, GRENZIK, ZULDEN, TIKKI, OZENJI, SHAYNU, NAKOA,
              KAZU}
#: who pays: Shadowprey is the Darkspear's, the Ghost Walkers answer to Thunder Bluff, the grunt to Orgrimmar.
#: Teresa and Roy came through with Death Valley and pay nobody.
FACTIONS = {**{g: "darkspear_tribe" for g in HUB_GIVERS - {TERESA, ROY}},
            MAHKOH: "thunder_bluff", HANOQA: "thunder_bluff", KEHALA: "thunder_bluff", DAKRATH: "orgrimmar"}


def k(target, n, zone=DN):
    return kill(target, n, zone=zone)


def explore(x, y, label, zone=DN, radius=4):
    return _explore(x, y, label, zone=zone, radius=radius)


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Waste Scorpid": [("dsq_scorpid_venom", "Waste Scorpid Venom Sac", "A swollen grey sac from the base of a scorpid's "
                       "sting. Kehala boils them down into the only thing that keeps a Kolkar arrow wound clean.")],
    "Kolkar Windcaller": [("dsq_mail_satchel", "Shadowprey Mail Satchel", "A runner's satchel stitched with the "
                           "village's shadow mark, the strap cut through. Some of the letters inside are still "
                           "sealed.")],
    "Grey Shore Strider": [("dsq_strider_drumstick", "Strider Drumstick", "A long, lean drumstick off one of the "
                            "grey birds that wade the shallows at Ethel Rethor. There's more meat on it than it "
                            "looks.")],
    "Breaks Rattler": [("dsq_rattler_skin", "Breaks Rattler Skin", "A banded skin in gold and rust, the colours of "
                        "the rock it came off. It's tougher than it looks, and it doesn't crack in the sun.")],
}
STARTER_DROPS = {
    "Burning Blade Summoner": [("dsq_summoners_letter", "A Summoner's Letter", "Orders in a cramped hand on scorched "
                                "paper, sealed with a blade in black wax. The last line asks for more blood for the "
                                "pit, and soon.", 0.15)],
}
STARTER_IDS = {"dsq_summoners_letter": "dsx_the_summoners_letter"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=DN, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
STRAY_BONES = (85, 146)         # Desolace North: the strays' boneyard south of the Burning Road
RIDGE_WATCH = (118, 84)         # Desolace North: the foot of the Ashen Approach, where Hanoqa counts the fires


def build():
    out = []
    A = out.append

    # ============================================================================== THE STONETALON GATE (30)
    A(Q("dsx_the_road_opens", "The Road Opens", DAKRATH, 30, 30, "Dakrath's",
        "That road behind me was shut for three years, and the day it opened the Kolkar found it before the caravans "
        "did. The Kolkar Waylayer sits in the rocks along the Stonetalon Road and waits for anyone who looks tired. "
        "I've buried two traders since the rockfall came down, and I didn't know either of their names. Orgrimmar "
        "gave me one grunt and a gate, and the grunt's in Kehala's tent with an arrow in his leg. Walk the road "
        "west of the gate and put the waylayers down.",
        [k("Kolkar Waylayer", 6)],
        "They like to come at you two at a time from the same rock, so don't stop to catch your breath beside one.",
        "That's the first quiet the road's had since it opened.\n\nYou'll want to head down to the Ghost Walkers' "
        "camp next, because that's where anything on this road ends up. Wait while I write you up for the elder.",
        nxt="dsx_dakraths_tally"))
    A(Q("dsx_dakraths_tally", "Dakrath's Tally", DAKRATH, 30, 30, "Dakrath's",
        "Elder Mahkoh Stillwind keeps the Ghost Walkers' camp down the road, and he keeps a count of everyone who comes "
        "through the gate. I mark them on a board, and every few days somebody carries the board down to him. "
        "Today that's you, because my grunt can't walk and I can't leave. Tell him the waylayers are cleared off the "
        "road for now. Tell him as well that I've stopped counting the arrows, because he'll ask.",
        [deliver("dsq_gate_tally", "Take Dakrath's tally board to Elder Mahkoh Stillwind at Ghost Walker Post")],
        "It's a long walk with a board under your arm, but the camp's right on the road and you won't miss it.",
        "Dakrath's board, and four more names than last time.\n\nThree years that gate was a wall of rock, and every "
        "one of us on this side of it thought Desolace had been forgotten. Now the world's coming through it, and "
        "the first thing the world meets is the Kolkar. Rest a while, because I've got work for you.",
        grant_items=carry("dsq_gate_tally", "Dakrath's Tally Board", "A slab of planed board with notches cut down one "
                          "edge and names scratched beside them. The last few notches are deeper than the rest."),
        turn_in_npc_id=MAHKOH))

    # ============================================================================== GHOST WALKER POST (30-31)
    A(Q("dsx_hyenas_round_the_post", "Hyenas Round the Post", MAHKOH, 30, 30, "Mahkoh's",
        "The Ashen Hyena hunts the grey in packs, and since the road opened they've learned that this camp means "
        "food. They circle the tents at night and dig under the hides for whatever we've hung up to dry. Last "
        "week they dragged off a calf from the herd Sun Rock sent with me, and we found what was left of it by "
        "morning. I'm a Ghost Walker, and I walk the dead home, but I won't feed the living to the hyenas. Go out "
        "into the waste around the camp and break up the packs.",
        [k("Ashen Hyena", 7)],
        "They laugh when they've found something weak, so if you hear them laughing, make sure it isn't you.",
        "The camp slept through the night, which it hasn't done since we raised the tents.\n\nThe calves will "
        "be glad of it, and so will I. Kehala's been asking for you as well, and she won't ask twice.",
        zone=DN))
    A(Q("dsx_the_stray_bones", "The Stray Bones", MAHKOH, 31, 31, "Mahkoh's",
        "For as long as my people have walked Desolace, the kodo have walked to the Graveyard to die, and we've "
        "walked with them. When the land moved three years ago it cut the old trail, and some of the herd lost "
        "the way and lay down south of the Burning Road instead. We call that place the Stray Bones. The Bonepicker "
        "Vulture strips them before we can sing them home, and I can't send a Ghost Walker down there alone. "
        "Walk out to the Stray Bones for me and drive the vultures off the dead.",
        [explore(*STRAY_BONES, "Walk out to the Stray Bones, south of the Burning Road"),
         k("Bonepicker Vulture", 6)],
        "The bones there are too big to step over, so walk round them, and don't take anything from that place.",
        "The bones lie quiet for a little while, at least, and I'll go down tonight and sing over them.\n\nThey "
        "shouldn't be there at all. Some day I'd like to know who moved the land, and whether they knew what was "
        "walking on it when they did.",
        zone=DN))
    A(Q("dsx_venom_for_the_wounded", "Venom for the Wounded", KEHALA, 30, 30, "Kehala's",
        "Every Kolkar arrow I've pulled out of somebody's back has been dipped in something, and a clean dressing "
        "isn't enough on its own. The Waste Scorpid's venom is the cure, if you boil it down long enough, the same "
        "way my mother made it at Sun Rock. I've got three people on bedrolls in this tent and no sacs left to "
        "boil. The scorpids dig in all over the grey waste around the camp, and they're not hard to find. Bring me "
        "their venom sacs, and try not to need any of the medicine yourself.",
        [fetch("dsq_scorpid_venom", 6)],
        "Cut the sac out from under the sting, not the sting itself, or you'll have nothing worth bringing back.",
        "These are good, fat ones, and they'll keep the rot out of three wounds at least.\n\nThe smell when it "
        "boils is enough to wake the dead, and the Ghost Walkers in the next tent have asked me to stop "
        "joking about that.",
        zone=DN))
    A(Q("dsx_arrows_from_the_road", "Arrows from the Road", KEHALA, 31, 31, "Kehala's",
        "Every one of my patients was shot from the same stretch of the Burning Road, west of the camp where it "
        "bends round the rocks. The Kolkar Road Raider lies up on the high ground there, shoots whatever passes, "
        "and rides off before anyone can reach him. I'm a healer, and I'd rather sew people up than send them out "
        "to kill. I'd rather do neither again this week, though, and that means the archers have to go. Ride the "
        "Burning Road and clear the raiders off the rocks.",
        [k("Kolkar Road Raider", 6)],
        "They're better shots from the rocks than they are fighters on the ground, so close the distance first.",
        "Nobody came in with an arrow in them today, and I don't remember the last day I could say that.\n\n"
        "I've made up a dressing kit for you as well. You'll need it further down the road, because the Kolkar "
        "aren't the worst thing on it.",
        zone=DN))
    A(Q("dsx_fires_on_the_ridge", "Fires on the Ridge", HANOQA, 31, 31, "Hanoqa's",
        "The Horde drove the Burning Blade off Thunder Axe years before the world changed, and the fortress sat "
        "dark ever since. The week the sky split, the fires came back on the ridge. I count the summoners every "
        "night from the bottom of the Ashen Approach, where the road runs closest, and every night there are more "
        "of them. I need somebody else to see what I'm seeing before I send word south, because a scout's count is "
        "only worth what she's willing to swear to. Go to the foot of the Approach after dark and count the fires "
        "with me.",
        [explore(*RIDGE_WATCH, "Count the fires from the foot of the Ashen Approach")],
        "Stay below the line of the rocks while you count, because they've got eyes on that slope as well.",
        "Then you've seen it, and I'm not losing my mind out here.\n\nThat's more fires than the Blade "
        "ever kept on that ridge in the old days, and they keep adding to them. I'll write it down, and you can "
        "help me get it to someone who'll do something about it.",
        nxt="dsx_word_to_shadowprey", zone=DN))
    A(Q("dsx_word_to_shadowprey", "Word to Shadowprey", HANOQA, 31, 31, "Hanoqa's",
        "Sun Rock is too far, Orgrimmar sent us one grunt, and the only people close enough to help are the trolls "
        "at Shadowprey Village. Shadowprey sits on the west coast, down the Burning Road and across the middle of "
        "Desolace, and it's grown into a proper town since everyone who lost a home started walking there. "
        "Headman Ro'tash runs it, and he's the kind who answers letters. Take him my count of the fires on Thunder "
        "Axe. Tell him that I'll swear to every one of them, and so will you.",
        [deliver("dsq_fire_count", "Take Hanoqa's count of the fires to Headman Ro'tash in Shadowprey Village")],
        "Follow the road south past the stray bones and then west at the fork, and you'll smell the fish before you see the huts.",
        "A Ghost Walker scout's count, and it's worse than the last one she sent.\n\nShadowprey was twenty huts "
        "when I was a boy, and now I've got every centaur who quit a clan and every tauren who lost a home sleeping "
        "on my beach. I can't send an army north. What I can send is people who can do a job, and you look like "
        "one of them.",
        grant_items=carry("dsq_fire_count", "Hanoqa's Count", "A strip of hide with rows of small knots tied along it, "
                          "one row for every night. The rows get longer toward the end."),
        turn_in_npc_id=HEADMAN))

    # ============================================================================== THE BURNING BLADE (31-33)
    A(Q("dsx_the_blade_on_the_approach", "The Blade on the Approach", HEADMAN, 31, 32, "Ro'tash's",
        "If the Burning Blade are filling that ridge with fires, then they're filling it with demons, and they "
        "need bodies on the slope to keep the summoning going. The Burning Blade Reaver guards the camps on the "
        "Ashen Approach, and the Burning Blade Summoner stands at the stones and calls things through. I fought "
        "the Blade once, before I was anybody's headman, and the only thing that ever slowed them down was losing "
        "people faster than they could replace them. North up the Burning Road, under the ridge, you'll find the "
        "camps. Cut down the reavers and the summoners together, so neither one can cover the other.",
        [k("Burning Blade Reaver", 6), k("Burning Blade Summoner", 4)],
        "Kill a summoner mid-chant if you can, because whatever he's calling goes back where it came from.",
        "Fewer fires on the slope tonight, and Hanoqa will see the difference from the road.\n\nThe ones higher up "
        "on the ridge are worse, though. Those are the Blade's sworn, and they don't break.",
        nxt="dsx_felsworn_on_the_ridge", zone=TOWN))
    A(Q("dsx_felsworn_on_the_ridge", "Felsworn on the Ridge", HEADMAN, 32, 33, "Ro'tash's",
        "Above the camps, right up under the fortress walls, the Blade keeps its sworn. The Burning Blade Felsworn "
        "have given themselves over to the fel, and the Burning Blade Augur reads the fires for them and tells them "
        "where to strike. Those two together are the reason the fortress keeps growing. My grandmother used to say "
        "you don't fight a fire by sweeping up the ash. Climb Thunder Axe Ridge and put down the felsworn and the "
        "augurs who guide them.",
        [k("Burning Blade Felsworn", 6), k("Burning Blade Augur", 4)],
        "The augurs see you coming in the fires, so they'll be ready, and you might as well walk straight in.",
        "The ridge is burning a little lower, and that's the best news I've had out of the north.\n\nWhatever they're "
        "doing inside the fortress, though, they're still doing it. That one's a job for more than one pair of hands.",
        zone=TOWN))
    A(Q("dsx_imps_in_the_grey", "Imps in the Grey", KAZU, 31, 32, "Kazu's",
        "The Blade summons more than it can keep, and the little ones slip their leashes and wander. The Blade-Bound "
        "Imp comes down off the Ashen Approach and runs wild along the Burning Road, setting fire to whatever will "
        "burn. Two of our carts came back last week with their covers burned away and the drivers' eyebrows gone. "
        "I keep this gate, and everything that comes along that road ends up in front of me sooner or later. Go "
        "north to the Approach and catch the imps before they reach the road.",
        [k("Blade-Bound Imp", 8)],
        "They're quick and they're cowards, so don't chase one into a camp full of its friends.",
        "No fires on the road this week, and the drivers are growing their eyebrows back.\n\nI'll tell the carters "
        "the way north is safe, and they'll tell me I'm lying, but they'll go anyway, because we need what they bring.",
        zone=TOWN))
    A(Q("dsx_hounds_off_the_leash", "Hounds off the Leash", NAKOA, 32, 33, "Nakoa's",
        "I fly the mail north to the Ghost Walkers, and I land on the ridge road because it's the only flat ground "
        "for miles. The Blade-Bound Felhound has learned what a wind rider landing looks like. They wait in the "
        "rocks on Thunder Axe Ridge, and when we touch down they go for the beast's throat before we're out of the "
        "saddle. My wyvern still won't land north of the Stray Bones, and I don't blame her. Go up on the ridge and "
        "kill the felhounds, so the mail can get through.",
        [k("Blade-Bound Felhound", 6)],
        "They drink magic, so if you've got any, they'll smell it and come for you first.",
        "My wyvern landed on the ridge road this morning and didn't flinch once.\n\nThe Ghost Walkers got their "
        "letters, and the elder sent one back for you. I couldn't read it, because tauren write with the pen "
        "held wrong, but it looked friendly.",
        zone=TOWN))
    A(Q("dsx_the_summoners_letter", "A Summoner's Letter", "item:dsq_summoners_letter", 32, 33, "Summoner's",
        "The letter's written in Orcish, in a cramped hand, and it's sealed with a blade pressed into black wax. It "
        "orders the summoners on the Approach to send their captives up to the fortress, and not to waste any more "
        "on the small summonings. It promises them the Warlord's own reward when the pit is full. Somebody inside "
        "Thunder Axe is collecting blood, and it's for something bigger than imps. Headman Ro'tash in Shadowprey "
        "should see this before anyone else does.",
        [deliver("dsq_summoners_letter", "Take the summoner's letter to Headman Ro'tash in Shadowprey Village")],
        "It's still warm, and the wax hasn't quite set, which means the summoner who carried it was due somewhere soon.",
        "Warlord Kazhrok, and a pit, and a lot of blood that isn't his.\n\nI've heard that name before. He's the one "
        "who brought the Blade back up that ridge, and if he's filling a pit, he's opening a door. Whatever comes "
        "through that door will come to my beach next.",
        turn_in_npc_id=HEADMAN, zone=DN))

    # ============================================================================== THUNDER AXE FORTRESS (34-38)
    A(Q("dsx_the_warlords_pit", "The Warlord's Pit", HEADMAN, 37, 38, "Ro'tash's",
        "Warlord Kazhrok holds Thunder Axe Fortress, and he's filling the Fel Pit at the back of it with blood. "
        "When it's full he'll open something, and nobody who's read the Blade's orders thinks it'll be small. "
        "My village is three days' march from that pit, and there are more children on my beach than there are "
        "huts to put them in. I can't send soldiers, but I can send you, and you can bring friends. Go into Thunder "
        "Axe Fortress, through the Burned Gate and down to the pit, and kill Warlord Kazhrok.",
        [boss("Warlord Kazhrok", TAF)],
        "The way to the pit goes through the library or round the yard, so pick one, but don't try both.",
        "Kazhrok's dead, and the pit's just a hole full of something nobody should touch.\n\nThe fires on the ridge "
        "went out last night, one after another, from the top of the slope down. Half my village stood on the beach "
        "watching them go. Come and eat with us before you go anywhere else.",
        zone=TOWN, elite=True))
    A(Q("dsx_the_kennel_cut", "The Kennel Cut", SHAYNU, 35, 36, "Shaynu's",
        "I train the village's hunters, and I've lost two of them to the same pack. The felhounds that run the "
        "grey round Thunder Axe are bred in the fortress, in the Kennel Cut, by a woman called Houndmaster Skarra. "
        "She feeds them on fel and on whatever her raiders bring back, and every litter is hungrier than the last. "
        "A hunter knows you can't thin a pack forever when somebody's breeding it. Go into Thunder Axe Fortress, "
        "find the Kennel Cut, and kill Houndmaster Skarra.",
        [boss("Houndmaster Skarra", TAF)],
        "She'll set the hounds on your healer before she sets them on you, so keep them off whoever's keeping you alive.",
        "Skarra's dead, and the kennels are empty.\n\nThe hounds that are already loose will die off now that nobody's "
        "feeding them fel. I'll give my two hunters' names to the sea tonight, and I'll tell them it's done.",
        zone=TOWN, elite=True))
    A(Q("dsx_the_fouled_moonwell", "The Fouled Moonwell", VASHIRA, 36, 36, "Vashira's",
        "Inside Thunder Axe there's a moonwell older than the fortress, from when the night elves held this coast. "
        "Felweaver Ishkara has fouled it with fel, and she's drawing the poison up out of it to weave into the "
        "Blade's charms. Every spring in the north tastes of it now, all the way to Kolkar Village. I make "
        "medicine out of what grows by water, and nothing I've picked north of the Stray Bones this season has "
        "been fit to use. Go into Thunder Axe Fortress, find the Fouled Moonwell, and kill Felweaver Ishkara.",
        [boss("Felweaver Ishkara", TAF)],
        "When she's nearly finished, the well boils over, so make sure your healers are ready for it before you push her.",
        "Ishkara's dead, and the well will clear in a season or two, if nobody else fouls it.\n\nI tasted the water "
        "at the Kolkar spring on my way back, and it's already sweeter. The Kolkar won't thank you for it, but I "
        "will.",
        zone=TOWN, elite=True))

    # ============================================================================== KOLKAR VILLAGE AND HOOFROCK HOLLOW (32-34)
    A(Q("dsx_the_last_spring", "The Last Spring", SHAYNU, 32, 33, "Shaynu's",
        "The Kolkar hold the last good spring in the north of Desolace, in their village in the north-west corner of "
        "the map. Every raider who shoots at our carts on the Burning Road goes home to drink from it. The Kolkar "
        "Hoofbreaker leads the raids, and the Kolkar Spring-Warden stands guard over the water. I'm not asking you "
        "to take the spring from them, because nobody could hold it. Go to Kolkar Village and break the warriors "
        "who keep it, so their raids stay home for a season.",
        [k("Kolkar Hoofbreaker", 6, zone=DN), k("Kolkar Spring-Warden", 4, zone=DN)],
        "The wardens fight hardest close to the water, so you'll want to draw them out onto the dry ground first.",
        "That's a lot of empty saddles in Kolkar Village, and the carters will notice it before I do.\n\nThe khan's "
        "still in his den behind the village, though, and he'll want to know who emptied them.",
        nxt="dsx_khan_ozhars_den", zone=TOWN))
    A(Q("dsx_khan_ozhars_den", "Khan Ozhar's Den", SHAYNU, 33, 34, "Shaynu's",
        "Behind Kolkar Village there's a cave the Kolkar call Hoofrock Hollow, and Khan Ozhar keeps his war "
        "council in it. Every raid on the Burning Road is planned in that hall, and every captive they take goes "
        "into the pens down there. As long as he's alive, the Kolkar will keep coming, however many riders we "
        "break. I've hunted most things in this land, but I'm too old now to hunt a khan in his own hole. Take "
        "some friends into Hoofrock Hollow and kill Khan Ozhar in his hall.",
        [boss("Khan Ozhar", HOOF)],
        "The windcaller's spring has two ways in, so take the one the Kolkar aren't watching.",
        "Ozhar's dead, and the war fire in the hollow has gone out.\n\nThe Kolkar will choose another khan, they "
        "always do, but it'll take them a long time to agree on one. Long enough for the road to get some use.",
        zone=TOWN, elite=True))
    A(Q("dsx_gnashmaw", "Gnashmaw", GRENZIK, 33, 34, "Grenzik's",
        "The Kolkar keep a hyena in Hoofrock Hollow bigger than any I've ever skinned, and they call it Gnashmaw. "
        "They feed it on what's left of the people they take off the road, and they let it loose on the pens when "
        "the captives get loud. I'm a tanner, and I'll tell you honestly that I want the hide. I want that beast "
        "dead even more, though, because one of the carters it ate owed me money and was my friend. Go into "
        "Hoofrock Hollow and kill Gnashmaw.",
        [boss("Gnashmaw", HOOF)],
        "It's in the pens, off to the side, so you can leave it until last or kill it first, depending on your nerve.",
        "Gnashmaw's dead, and it was even bigger than they said.\n\nI'm not making anything out of it, in the end. "
        "Some hides you burn, and I'll do that on the beach tonight for the carter who never paid me back.",
        zone=TOWN, elite=True))
    A(Q("dsx_the_runners_satchels", "The Runners' Satchels", CRIER, 32, 33, "Moz'ji's",
        "Before the wind riders came, the village sent its letters north on foot, and some runners still go that "
        "way. The Kolkar Windcaller rides out from Kolkar Village and calls a dust storm down on them, and while "
        "the runners can't see, the raiders take everything. Three satchels have gone missing this month, and one "
        "of them had my sister's letter in it. News is my job, and I can't shout news that never arrived. Go to "
        "Kolkar Village and take the satchels back off the windcallers.",
        [fetch("dsq_mail_satchel", 5)],
        "The windcallers keep the satchels on their saddles, because they've taken to reading the letters out loud.",
        "That's the mail, and my sister's letter is still sealed.\n\nShe's in Orgrimmar and she's fine, and she "
        "wants to know why I never write. I've got a few things to tell her now, and you're in most of them.",
        zone=TOWN))

    # ============================================================================== ETHEL RETHOR (31-33)
    A(Q("dsx_ley_hunters", "Ley Hunters", TIKKI, 32, 32, "Tikki's",
        "Ethel Rethor was a Highborne town on the west coast before the Sundering, and the ley lines still run "
        "under its stones. The Ley Hunter is a fel beast that sniffs them out and drinks them, and every time one "
        "feeds, the old enchantments in the ruins go dark for good. I enchant for a living, and I've been "
        "picking dust out of those ruins since I was a girl. If the hunters drain it all, there'll be nothing "
        "left for anyone. Go up the coast to Ethel Rethor and kill the ley hunters.",
        [k("Ley Hunter", 6, zone=DN)],
        "They go for magic before they go for meat, so a caster's the bait, and everyone else should stand ready to hit them.",
        "The stones at Ethel Rethor are humming again, which means the ley's coming back up.\n\nI'll go north next "
        "week and pick the dust before the hunters breed again. Come with me, and you can carry the bag.",
        nxt="dsx_echoes_at_ethel_rethor", zone=TOWN))
    A(Q("dsx_echoes_at_ethel_rethor", "Echoes at Ethel Rethor", TIKKI, 33, 33, "Tikki's",
        "With the hunters gone, the ley's come back up, and it's woken something. The Highborne Echo walks the "
        "ruins at Ethel Rethor now, a shadow of somebody who lived there before the sea came in, doing the same "
        "thing over and over again. They don't know they're dead, and they don't like company. I went up to pick "
        "dust and one of them threw me into the harbour for being in its parlour. Go back to Ethel Rethor and "
        "lay the echoes to rest, so the living can work in the ruins.",
        [k("Highborne Echo", 6, zone=DN)],
        "They're angriest in the rooms that still have walls, so you'll find most of them there.",
        "The ruins are quiet, and the echoes are only echoes again.\n\nI'm sorry for them, a little. Ten thousand "
        "years of sweeping the same floor is a long time, and nobody ever came to tell them to stop.",
        zone=TOWN))
    A(Q("dsx_strider_drumsticks", "Strider Drumsticks", TAHWA, 31, 32, "Tahwa's",
        "The grey birds that wade the shallows at Ethel Rethor have the best meat on this coast, if you're quick "
        "enough to catch one. The Grey Shore Strider stands taller than you, kicks like a kodo, and runs off "
        "across the water when it sees you coming. Half the village has never eaten one, because nobody here "
        "is fast enough. I cook for a town of refugees, and I'd like to give them something better than fish "
        "for once. Go up the coast to Ethel Rethor and bring me strider drumsticks.",
        [fetch("dsq_strider_drumstick", 6)],
        "Come at them from the land side, because they'll only ever run toward the water.",
        "Look at the size of those, and there's real fat on them, which you don't see out here.\n\nThe refugees "
        "on the beach are going to eat well tonight. Sit at the front of the line, because I'll make sure nobody "
        "argues with you.",
        zone=TOWN))
    A(Q("dsx_the_thrice_drowned", "The Thrice-Drowned", HASHA, 32, 33, "Hasha's",
        "My nets come back empty from the north, and my fishers won't go past Ethel Rethor any more. Something "
        "sings from the ruins at night, and it sounds like a woman calling the boats in. The two who followed it "
        "came back with their lungs full of water and no idea how. The Ghost Walkers call it The Thrice-Drowned, "
        "because the sea's taken it three times and it keeps walking back out. Find it in the ruins at Ethel "
        "Rethor and put it down for the fourth time, and the last.",
        [boss("The Thrice-Drowned", DN)],
        "Don't answer it when it calls your name, because the fishers who answered were the ones who went into the water.",
        "No singing last night, and the boats went north for the first time this month.\n\nThe catch came back full "
        "of things I've never seen before, but it came back. That's more than I could say yesterday.",
        zone=TOWN))

    # ============================================================================== THE GOLDEN BREAKS AND THE STRAY BONES (32-33)
    A(Q("dsx_mules_of_stone", "Mules of Stone", ROY, 32, 32, "Haskins's",
        "My granddad hauled borax out of Death Valley with twenty mules, and when the valley came through here, it "
        "brought the mules' great-great-grandkids with it. I run a team of eight out to the Golden Breaks for the "
        "gold in the banded rock. The Breaks Basilisk sits in the narrow cuts out there, and anything it stares at "
        "turns grey and stiff and doesn't come back. I've lost three mules to them already, and the last one is "
        "still standing in the cut like a statue. Go out to the Golden Breaks and kill the basilisks before I lose "
        "the rest of the team.",
        [k("Breaks Basilisk", 6)],
        "Don't look it in the eye, because that's how it gets you, and I mean that for real.",
        "Eight mules went out this morning and eight came back, which is a better day than I've had in a month.\n\n"
        "The one in the cut is still stone. I've been bringing it water anyway, and I know how that sounds.",
        zone=TOWN))
    A(Q("dsx_sandbiter", "Sandbiter", ROY, 33, 33, "Haskins's",
        "There's one basilisk in the Golden Breaks bigger than the rest, and my team won't go near the eastern cuts "
        "because of it. Sandbiter doesn't stare, because it doesn't need to. It buries itself in the gravel and "
        "comes up under you, and it took my driver's leg clean off at the knee. Out in the valley, back home, "
        "the worst thing under the ground was a rattler. Go out to the Golden Breaks and find Sandbiter.",
        [boss("Sandbiter", DN)],
        "You'll know it's close when the gravel starts moving, so stand on rock and let it come up to you.",
        "Sandbiter's dead, and my driver says the leg's itching, which the healer says is a good sign.\n\nI've "
        "never paid anybody to kill something before. I guess there's a first time for everything out here.",
        zone=TOWN))
    A(Q("dsx_dust_devils", "Dust Devils", TERESA, 32, 33, "Ochoa's",
        "I was a ranger at Furnace Creek for fifteen years, and the valley had dust devils every afternoon in "
        "summer. They'd lift a tent, maybe, and then fall apart. The Breaks Dust Devil out in the Golden Breaks "
        "doesn't fall apart, and it has a mind. It knocked one of Roy's drivers off a ledge and sat on him till he "
        "stopped breathing. Something about the graft woke the air out there, and I'd like it to go back to sleep. "
        "Go out to the Golden Breaks and break up the dust devils.",
        [k("Breaks Dust Devil", 6)],
        "They're mostly grit and wind, so hit them hard and fast before they can pull themselves back together.",
        "The Breaks are just wind again, and that's how it should be.\n\nIn the valley we used to tell visitors that "
        "Death Valley wasn't trying to kill them, it just didn't care. Out here I'm less sure of that than I was.",
        zone=TOWN))
    A(Q("dsx_rattler_skins", "Rattler Skins", GRENZIK, 32, 32, "Grenzik's",
        "The Earthborn who came through with the valley wear hatbands out of snakeskin, and now everybody on the "
        "beach wants one. The Breaks Rattler is the only snake out here with the right colours, all gold and rust "
        "in bands, like the rock it lives in. I've got orders from half the village and nothing to fill them with. "
        "I'm a tanner, and I'll pay you fair for every skin you bring. Go out to the Golden Breaks and bring me "
        "rattler skins.",
        [fetch("dsq_rattler_skin", 6)],
        "Take the skins off whole, because a hatband with a hole in it won't sell.",
        "Those are perfect, and the banding's even all the way down.\n\nI'll have hatbands on half the beach by the "
        "end of the week. Roy says they're the wrong kind of rattler, but Roy says that about everything.",
        zone=TOWN))
    A(Q("dsx_hyenas_on_the_strays", "Hyenas on the Strays", WAYA, 32, 32, "Waya's",
        "I'm a Ghost Walker, like the elder at the post, and I read the kodo trail. The strays who lost the way "
        "and lay down south of the Burning Road can't walk any more, and the Grey Hyena knows it. The hyenas run "
        "them down before they're dead, and they don't wait for them to finish. I can sing the dead home, but "
        "I can't do anything for a kodo that dies screaming. Go out to the Stray Bones and drive the hyenas off "
        "the strays.",
        [k("Grey Hyena", 7)],
        "The strays will try to stand when you come near, so go slowly and they'll lie down again.",
        "The strays can lie down in peace now, and that's all any of them wanted.\n\nThe elder will sing for them "
        "at the post. I'll sing for them here, facing north, so that the songs meet somewhere in the middle.",
        zone=TOWN))
    A(Q("dsx_makesh_the_unbound", "Ma'kesh the Unbound", KAZU, 33, 33, "Kazu's",
        "The summoners on the Ashen Approach called something through that they couldn't hold. The thing they "
        "called is Ma'kesh the Unbound, and it broke its chains and killed the summoner who made them. Now it walks "
        "the Approach on its own, and even the Blade keeps out of its way. Two carters saw it from the road last "
        "week and haven't spoken since. Go up to the Ashen Approach and kill Ma'kesh before it decides the road "
        "is more interesting.",
        [boss("Ma'kesh the Unbound", DN)],
        "It pulls the shadows in around itself before it strikes, so that's when you've got to hit it hardest.",
        "Ma'kesh is gone, and the Blade's summoners are a little more careful now about what they call.\n\nThe "
        "carters have started talking again. They mostly talk about you, and I'd let them, if I were you.",
        zone=TOWN, elite=True))
    return out
