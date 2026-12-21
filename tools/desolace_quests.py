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
SINK = "salt_sink"

# ---- Shadowprey Village (the hub)
HEADMAN, CRIER, TERESA, ROY, WAYA = "sp_headman", "sp_crier", "sp_ranger", "sp_prospector", "sp_ghost_walker"
HASHA, TAHWA, VASHIRA, GRENZIK, ZULDEN = "sp_net_mender", "pt_sp_fish", "pt_sp_herbs", "pt_sp_hide", "pt_sp_works"
TIKKI, OZENJI, SHAYNU, NAKOA, KAZU = "pt_sp_cloth", "pt_sp_wood", "ct_shadowprey", "sp_wind_rider", "sp_gate_guard"
NITA, ZALJANI, MURKA, NIX = "sp_walkin_keeper", "sp_shadow_hunter", "sp_legionnaire", "sp_salvager"
# ---- Desolace North: the Ghost Walkers' camp, and the Stonetalon gate
MAHKOH, HANOQA, KEHALA, DAKRATH = "dn_ghostwalker_elder", "dn_ghostwalker_scout", "dn_ghostwalker_healer", \
    "dn_road_warden"
# ---- Desolace Middle: the Unclaimed at Freewater
VAREKH, TIHRA, OSHANA, BRAKHUN = "dm_unclaimed_elder", "dm_unclaimed_scout", "dm_unclaimed_herbalist", "dm_unclaimed_smith"
EHRENE, KADESH = "dm_unclaimed_water_keeper", "dm_unclaimed_guard"
UNCLAIMED = {VAREKH, TIHRA, OSHANA, BRAKHUN, EHRENE, KADESH}

HUB_GIVERS = {HEADMAN, CRIER, TERESA, ROY, WAYA, HASHA, TAHWA, VASHIRA, GRENZIK, ZULDEN, TIKKI, OZENJI, SHAYNU, NAKOA,
              KAZU, NITA, ZALJANI, MURKA, NIX}
#: who pays: Shadowprey is the Darkspear's, the Ghost Walkers answer to Thunder Bluff, the grunt to Orgrimmar.
#: Teresa and Roy came through with Death Valley and pay nobody.
FACTIONS = {**{g: "darkspear_tribe" for g in HUB_GIVERS - {TERESA, ROY, MURKA, NIX}},
            MAHKOH: "thunder_bluff", HANOQA: "thunder_bluff", KEHALA: "thunder_bluff", DAKRATH: "orgrimmar",
            MURKA: "orgrimmar", **{g: "the_unclaimed" for g in UNCLAIMED}}
#: quests given in town that pay the Unclaimed instead of the giver's own: the ones carried to Freewater, and the ones
#: against the clans' warbands (Kyle, 20 Dec 2026: their standing comes from fighting all four clans)
PAYS = {qid: "the_unclaimed" for qid in (
    "dsx_timber_for_freewater", "dsx_a_sample_for_oshana", "dsx_the_last_spring", "dsx_khan_ozhars_den",
    "dsx_maraudine_on_the_road", "dsx_khan_hratha")}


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
FETCH_DROPS.update({
    "Bloom Lizard": [("dsq_lizard_tail", "Bloom Lizard Tail", "A thick, ringed tail, gold along the top where the "
                      "lizard's been rolling in pollen. Tahwa says it eats like chicken, and she says that about "
                      "everything.")],
    "Goldwing Moth": [("dsq_moth_dust", "Goldwing Dust", "A pinch of golden scale-dust brushed off a moth's wings into "
                       "a twist of paper. It glitters, and it smells faintly of honey and something sharper.")],
    "Saltglass Basilisk": [("dsq_salt_gizzard", "Salt-Packed Gizzard", "A basilisk's gizzard, packed hard with white "
                            "crystal. Roy says it's borax, and he says it like a prayer.")],
    "Maraudine Wrangler": [("dsq_crystal_spearhead", "Maraudine Spearhead", "A spearhead knapped out of orange "
                            "crystal instead of flint. It's sharper than steel, and it's warm in the hand.")],
    "Dustcoat Hyena": [("dsq_dustcoat_hide", "Dustcoat Hide", "A coarse, grey hide that sheds grit like a rug. "
                        "Underneath the dust it's soft, and it's very warm.")],
    "Gelkis Windchaser": [("dsq_windchaser_feather", "Windchaser Feather", "A long white feather wound with blue "
                           "thread, from a Gelkis rider's braid. The thread hums when the wind's up.")],
    "Gelkis Earthcaller": [("dsq_earthcaller_stone", "Earthcaller's Stone", "A smooth river stone carved with the "
                            "Gelkis mark for the earth mother. It's heavier than it should be for its size.")],
})
STARTER_DROPS = {
    "Burning Blade Summoner": [("dsq_summoners_letter", "A Summoner's Letter", "Orders in a cramped hand on scorched "
                                "paper, sealed with a blade in black wax. The last line asks for more blood for the "
                                "pit, and soon.", 0.15)],
}
STARTER_DROPS["Restless Herdwalker"] = [("dsq_ghost_walker_bell", "A Ghost Walker's Bell", "A small copper bell on a "
                                          "braided cord, green with age, the kind the Ghost Walkers hang on a kodo "
                                          "they walk home. It rings by itself when nobody's touching it.", 0.15)]
STARTER_IDS = {"dsq_summoners_letter": "dsx_the_summoners_letter", "dsq_ghost_walker_bell": "dsx_a_ghost_walkers_bell"}


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, rewards=None, nxt=None, zone=DN, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


# ------------------------------------------------------------------------------ places (walkable, checked)
STRAY_BONES = (85, 146)         # Desolace North: the strays' boneyard south of the Burning Road
RIDGE_WATCH = (118, 84)         # Desolace North: the foot of the Ashen Approach, where Hanoqa counts the fires
TRAIL_END = (146, 120)          # Desolace Middle: where the Old Kodo Trail runs into the Saltglass
SALT_EDGE = (138, 132)          # Desolace Middle: the Saltglass's new edge, west of the Salt Sink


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
    A(Q("dsx_hyenas_on_the_strays", "Hyenas on the Strays", SHAYNU, 32, 32, "Shaynu's",
        "Waya Saltreader came to me in tears last week, and Ghost Walkers don't cry easily. The kodo strays who lost "
        "the way and lay down south of the Burning Road can't walk any more, and the Grey Hyena knows it. The hyenas "
        "run them down before they're dead, and they don't wait for them to finish. I'm a hunter, and I know there's "
        "a clean way to die and a dirty one. Go out to the Stray Bones and drive the hyenas off the strays.",
        [k("Grey Hyena", 7)],
        "The strays will try to stand when you come near, so go slowly and they'll lie down again.",
        "The strays can lie down in peace now, and that's all any of them wanted.\n\nWaya's going to sing for them "
        "tonight, facing north, and the elder at the post will sing back. I've been asked to keep the drums quiet "
        "while they do.",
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

    # ============================================================================== THE LONG GREY AND THE SHADOWPREY ROAD (33-35)
    A(Q("dsx_crabs_on_the_shingle", "Crabs on the Shingle", HASHA, 33, 33, "Hasha's",
        "We dry the nets on the rocks along the Shadowprey Road, just outside the gate where the sea comes up to the "
        "road. The Shadowprey Shore Crab has found out that a drying net is full of fish scraps. They climb all over "
        "them at low tide and cut through the mesh to get at the bits, and a cut net is a week of my evenings. My "
        "mother mended nets on this beach, and I'd rather not die mending the same one. Go out along the road and "
        "clear the crabs off the rocks.",
        [k("Shadowprey Shore Crab", 7, zone=DM)],
        "Flip them if you can, because they're all claw and shell from the front and soft as bread underneath.",
        "The nets dried clean last night, and not one of them's got a new hole in it.\\n\\nI'll mend the old holes "
        "tomorrow. Sit with me if you like, because the work goes quicker with somebody to talk to.",
        zone=TOWN))
    A(Q("dsx_maraudine_on_the_road", "Maraudine on the Road", KAZU, 34, 34, "Kazu's",
        "The Maraudine came up out of the south a season ago and started working the Shadowprey Road. The Maraudine "
        "Marauder stops the carts and takes whatever they're carrying, and the Maraudine Wrangler takes the kodo "
        "that pull them, every single one. They drive the beasts south to the ravine and we never see them again. A "
        "road that carts can't use won't feed anybody. Go out along the Shadowprey Road and break the "
        "marauders and the wranglers.",
        [k("Maraudine Marauder", 6, zone=DM), k("Maraudine Wrangler", 4, zone=DM)],
        "The wranglers fight from behind the kodo they've taken, so be careful you don't hit the kodo.",
        "Two carts came in this morning with their kodo still pulling them, and the carters are drinking to you.\\n\\n"
        "The stoneshapers are still out there, though. They're the ones who make the others brave.",
        nxt="dsx_the_stoneshapers", zone=TOWN))
    A(Q("dsx_the_stoneshapers", "The Stoneshapers", KAZU, 35, 35, "Kazu's",
        "Every Maraudine raiding party on the road brings a Maraudine Stoneshaper along with it. They pull rock up "
        "out of the ground to wall the carts in, and they crack the earth under anyone who tries to run. One of "
        "them split the road outside the gate last week, and we're still filling the hole. As long as the "
        "stoneshapers ride with them, the raiders think the land itself is on their side. Go back out along the "
        "Shadowprey Road and kill the stoneshapers.",
        [k("Maraudine Stoneshaper", 6, zone=DM)],
        "When the ground starts to shake under you, step off it, because the stoneshaper's about to lift it.",
        "No new holes in the road, and the old one's nearly filled.\\n\\nThe raiders hang back now when they see a "
        "cart, and that's all I need from them. I don't need them to like us.",
        zone=TOWN))
    A(Q("dsx_khan_hratha", "Khan Hratha", CRIER, 35, 35, "Moz'ji's",
        "Every raid on the Shadowprey Road answers to one khan, and the whole beach knows his name. Khan Hratha rides "
        "at the head of his Maraudine whenever there's a cart worth taking, and he leaves the drivers alive so they "
        "can tell us about him. He wants us to know who's starving us. I shout the news on this beach every morning, "
        "and I'd like one morning to shout that he's dead. Find Khan Hratha on the Shadowprey Road and kill him.",
        [boss("Khan Hratha", DM)],
        "He rides with the raiders, so find the biggest raiding party on the road and you'll have found him.",
        "Khan Hratha's dead, and I've already told the whole beach, twice.\\n\\nThe carters are saying they'll run the "
        "road at night now. I'm saying they're mad, but I said it quietly, so they'd still go.",
        zone=TOWN, elite=True))
    A(Q("dsx_names_on_the_long_grey", "Names on the Long Grey", NITA, 33, 33, "Nita's",
        "Everybody who walks into Shadowprey walks across the Long Grey to get here, and most of them arrive with "
        "nothing. The Long Grey Scorpid lies in the dust along the way and stings whatever steps on it. A girl came "
        "in yesterday who'd walked from Mulgore, and she died at the gate with her name half said. I keep the list "
        "of everyone who walks in, and I'd like to stop writing the names on it twice. Go out onto the Long Grey "
        "and kill the scorpids along the way in.",
        [k("Long Grey Scorpid", 7, zone=DM)],
        "They bury themselves until only the sting shows, so watch the ground for anything that's shaped like a dead twig.",
        "Four people walked in today, and all four of them walked in on their own feet.\\n\\nI read their names out at "
        "the fire, and somebody in the crowd shouted when she heard one of them. That happens about once a month, "
        "and it's the best thing that ever happens here.",
        zone=TOWN))
    A(Q("dsx_vultures_on_the_timber", "Vultures on the Timber", OZENJI, 33, 33, "Ozenji's",
        "Every board in this village came off a wreck, and I stack the good timber out on the Long Grey to dry "
        "where the wind blows hardest. The Long Grey Vulture has decided my stacks are the tallest perches in "
        "Desolace. They roost on them by the dozen and foul them so badly that the wood won't take a nail. I can't "
        "build huts for a beach full of refugees with planks I can't use. Go out onto the Long Grey and drive the "
        "vultures off my timber.",
        [k("Long Grey Vulture", 7, zone=DM)],
        "They take off heavy, so hit them on the ground while they're still trying to get into the air.",
        "The stacks are clean, and the wood's drying the way it's meant to.\\n\\nI've got enough for six huts now, and "
        "Nita's got six families at the top of her list waiting for a roof.",
        nxt="dsx_timber_for_freewater", zone=TOWN))
    A(Q("dsx_timber_for_freewater", "Timber for Freewater", OZENJI, 34, 34, "Ozenji's",
        "The Unclaimed at Freewater have the only good spring in the middle of Desolace and not a single tree "
        "within a day's walk. Brakhun the smith came down last month to ask me for planks, and he paid in iron "
        "that was so badly made I couldn't refuse him. I've cut him a bundle out of the best of the dried timber. "
        "Freewater is east of here, up the Shadowprey Road and north off it, on the spring. Take Brakhun his planks, "
        "and tell him the next lot costs better iron.",
        [deliver("dsq_freewater_planks", "Take the planks to Brakhun at Freewater")],
        "It's heavy, so carry it on your shoulder, and don't carry it on your back, or you'll never stand up straight again.",
        "Ozenji's planks, and they're straight, too, which I didn't expect from anything that came off a wreck.\\n\\n"
        "Tell him I'll make better iron when I've got a better forge, and I'll have a better forge when he "
        "sends me more planks. That's how this works out here. Stay and drink from the spring, because everyone "
        "here did, the first day.",
        grant_items=carry("dsq_freewater_planks", "A Bundle of Planks", "Six lengths of seasoned timber off an old "
                          "ship, roped together. They still smell faintly of tar and salt."),
        turn_in_npc_id=BRAKHUN, zone=TOWN))
    A(Q("dsx_dustcoat_hides", "Dustcoat Hides", GRENZIK, 33, 34, "Grenzik's",
        "The nights in Desolace are colder than anyone who arrives here ever expects, and half the walk-ins are "
        "sleeping in what they walked in wearing. The Dustcoat Hyena has the warmest hide in the grey, under all "
        "the dust. They hunt the Long Grey in packs, so nobody but a fool or a hunter goes after them. I'll tan "
        "every hide you bring into a blanket and give it to Nita for her list. Go out onto the Long Grey and bring "
        "me dustcoat hides.",
        [fetch("dsq_dustcoat_hide", 6)],
        "Shake the hides out before you roll them up, or you'll carry half the Long Grey home in them.",
        "These are good hides, and there's a blanket in every one of them.\\n\\nNita's got a family of four from "
        "Thunder Bluff sleeping under one cloak. They won't be tonight.",
        zone=TOWN))
    A(Q("dsx_lizard_tails", "Lizard Tails", TAHWA, 34, 34, "Tahwa's",
        "The Desert Gold is the field of flowers in the middle of the grey, south of the Shadowprey Road, and nobody "
        "knows why it's there. The Bloom Lizard rolls in it all day and grows fat on the bugs, and its tail is the "
        "best meat I've had since the land changed. I cook for more people than this village has ever held, and "
        "I'd like to feed them something that didn't come out of the sea. They're slow when they're full of pollen. "
        "Go out to the Desert Gold and bring me lizard tails.",
        [fetch("dsq_lizard_tail", 6)],
        "They drop the tail and run if you frighten them, so it's quicker if you don't let them see you coming.",
        "That's a whole pot of tails, and they're still gold with the pollen.\\n\\nRoast lizard on the beach tonight. "
        "The trolls will love it, the tauren will be polite about it, and the Earthborn will ask what they're eating "
        "and then have seconds.",
        zone=TOWN))
    A(Q("dsx_goldwing_dust", "Goldwing Dust", VASHIRA, 34, 34, "Vashira's",
        "That field of gold in the middle of the grey is full of flowers I've never seen and a few I have, and I "
        "don't know which of them is safe. The Goldwing Moth feeds on all of them, and the dust on its wings carries "
        "a bit of every flower it's touched. If I boil the dust down, I'll know what the field's made of without "
        "picking every bloom in it. I'm an alchemist, and I don't put anything into a potion that I can't name. Go out "
        "to the Desert Gold and bring me the moths' dust.",
        [fetch("dsq_moth_dust", 6)],
        "Brush the dust off into paper, and don't touch your eyes afterward, because it stings like you wouldn't believe.",
        "That's a lot of dust, and some of it's already telling me things.\\n\\nThere's poppy in there, and desert gold, "
        "and a sharp thing I can't place, the same sharp thing that's in the air all over the field. I'd like a "
        "second opinion before anyone eats a single petal.",
        nxt="dsx_a_sample_for_oshana", zone=TOWN))
    A(Q("dsx_a_sample_for_oshana", "A Sample for Oshana", VASHIRA, 34, 34, "Vashira's",
        "Oshana is the Unclaimed's herbalist at Freewater, and she's been picking in Desolace since before I was "
        "born. She doesn't trust the field, and I'd rather have her distrust on my side than nobody's. I've boiled "
        "down a vial of what the moths carried, and I've written down what I think is in it. The thing I can't name "
        "is underlined twice. Take her the vial and my notes, and ask her if she's ever smelled it before.",
        [deliver("dsq_gold_vial", "Take Vashira's vial and notes to Oshana at Freewater")],
        "Keep the stopper in and the vial upright, because that one's pretty strong stuff.",
        "I know that smell, and I wish I didn't.\\n\\nThat's what the ground smells like where the Maraudine go down "
        "into their mother's caves. Whatever feeds those flowers is coming up from underneath, from the "
        "same place. Tell Vashira not to let anyone eat from that field, and then come back to me, because the field "
        "needs looking after.",
        grant_items=carry("dsq_gold_vial", "Vashira's Vial", "A stoppered vial of cloudy gold liquid, wrapped in a "
                          "page of notes. One word on the page is underlined twice and followed by a question mark."),
        turn_in_npc_id=OSHANA, zone=TOWN))

    # ============================================================================== THE OLD KODO TRAIL AND THE BONE FIELDS (34-37)
    A(Q("dsx_the_long_walk", "The Long Walk", WAYA, 34, 34, "Waya's",
        "The Old Kodo Trail runs from the hills in the north-east down to the Bone Fields, and the herds have walked it "
        "to die for longer than anybody's counted. When the land moved, the salt pan landed across the end of it. I "
        "read the trail, and I've read the tracks of kodo walking into that salt and never coming out the other "
        "side. I need somebody with younger legs to walk the trail to where it ends. Follow the Old Kodo Trail south "
        "to the Saltglass, and tell me what you find at the end of it.",
        [explore(*TRAIL_END, "Follow the Old Kodo Trail to where the Saltglass cuts it", zone=DM)],
        "Walk beside the trail, not on it, because the ghost herd doesn't step aside for anybody.",
        "Bones in the salt, all lying the same way, and all of them facing the Bone Fields.\\n\\nThey walked as far as "
        "they could, and the salt took them before they got there. Some of them didn't stay down, either, and that's "
        "what I'm afraid of.",
        nxt="dsx_ghosts_of_the_herd", zone=TOWN))
    A(Q("dsx_ghosts_of_the_herd", "Ghosts of the Herd", WAYA, 35, 35, "Waya's",
        "The kodo who died in the salt still walk the Old Kodo Trail, trying to finish the walk. Most of the ghost "
        "herd only passes, and you can stand and watch them go by. The Ghost of the Herd that stays on the trail has "
        "turned angry, though, because it's lost and it knows it. They're trampling anything they meet, and they "
        "trampled one of my own Ghost Walkers last week. Go up the Old Kodo Trail and lay the angry ones down, "
        "gently if you can.",
        [k("Ghost of the Herd", 6, zone=DM)],
        "They aren't evil, they're just lost, so make it quick, and say something kind while you do it.",
        "The trail's quieter, and the ones that are left pass through without stopping.\\n\\nI went up last night and "
        "sang for the ones you laid down. I think a few of them heard me, and I think they turned toward the Bone "
        "Fields when they went.",
        nxt="dsx_the_bone_fields", zone=TOWN))
    A(Q("dsx_the_bone_fields", "The Bone Fields", WAYA, 36, 36, "Waya's",
        "The Bone Fields are where every kodo in Desolace has lain down for ten thousand years, and the dead there "
        "have always stayed dead. Since the land moved, something under the Fields has been waking them. The Risen "
        "Kodo stands up out of its own bones, and the Restless Herdwalker wanders the Fields with them, a Ghost Walker "
        "who died out there and can't remember what he was doing. My people sing the dead to sleep, and the dead aren't "
        "listening. Go to the Bone Fields and put the risen kodo and the herdwalkers back to rest.",
        [k("Risen Kodo", 6, zone=DM), k("Restless Herdwalker", 4, zone=DM)],
        "Don't stand in the middle of the Fields for long, because the bones will start to move under your feet.",
        "The Fields are lying still for now, and that's more than they've done in three years.\\n\\nThey'll get up again, "
        "though, because whatever's waking them hasn't gone back to sleep. The oldest of them has, at least, if you "
        "can believe that.",
        zone=TOWN))
    A(Q("dsx_the_unburied_matriarch", "The Unburied Matriarch", WAYA, 37, 37, "Waya's",
        "There's one kodo in the Bone Fields older than all the rest, and the Ghost Walkers' songs say she was the "
        "first to lie down there. The Unburied Matriarch has stood up out of her bones, and she's calling the others "
        "up after her. As long as she walks, the Fields won't stay down, however many times we sing over them. "
        "My grandmother taught me her song when I was too small to say it. Go to the Bone Fields and lay the "
        "Unburied Matriarch to rest.",
        [boss("The Unburied Matriarch", DM)],
        "She'll call the herd up around her when she's hurt, so stand where the bones are thinnest when you fight her.",
        "She's down, and the whole Field went quiet around her when she fell.\\n\\nI sang her song last night, all the "
        "way through, the first time anyone's sung it to her in a thousand years. I hope she heard it.",
        zone=TOWN, elite=True))
    A(Q("dsx_a_ghost_walkers_bell", "A Ghost Walker's Bell", "item:dsq_ghost_walker_bell", 36, 36, "Bell's",
        "The bell is copper, green with age, on a braided cord, the kind the Ghost Walkers tie round a kodo they "
        "walk home. It rings on its own whenever nobody's holding it still. The herdwalker who carried it wasn't "
        "walking anybody home, and he didn't seem to know he was dead. Somebody ought to know where he fell. Waya "
        "Saltreader reads the trail in Shadowprey Village, and she'll know what to do with it.",
        [deliver("dsq_ghost_walker_bell", "Take the Ghost Walker's bell to Waya Saltreader in Shadowprey Village")],
        "It rings louder the closer you get to Shadowprey, as if it knows where it's going.",
        "That's Honaw's bell, and I'd know it anywhere, because I braided that cord myself.\\n\\nHe went out to the Bone "
        "Fields the summer the land moved and never came back. I'll hang his bell on the post by the fire, so the "
        "walk-ins can hear it ring, and I'll tell them it's somebody's way home.",
        turn_in_npc_id=WAYA, zone=DM))
    A(Q("dsx_the_old_bulls", "The Old Bulls", ZULDEN, 35, 35, "Zul'den's",
        "The ore carts come down the Old Kodo Trail from the hills in the north-east, because it's the only road out "
        "there that's flat enough. The Old Bull Kodo used to lead the herds down that trail, and since it was cut "
        "the old bulls have gone mad with it. They charge anything they see, carts and all. I asked Waya first, "
        "because I won't kill a kodo without a Ghost Walker's word, and she gave it to me with tears in her eyes. "
        "Go up the Old Kodo Trail and put the old bulls down.",
        [k("Old Bull Kodo", 5, zone=DM)],
        "They'll charge from a long way off, so step aside at the last moment and let them run past you.",
        "The carts came down the trail today without a scratch on them.\\n\\nWaya went up after you and sat with the "
        "bulls for a while. She says they were tired, and I believe her.",
        zone=TOWN))

    # ============================================================================== THE CLANS (34-37)
    A(Q("dsx_crystal_spearheads", "Crystal Spearheads", ZULDEN, 35, 35, "Zul'den's",
        "The Maraudine knap their spears out of orange crystal instead of flint, and they're sharper than anything "
        "I can forge. I'm a smith, and it's killing me that a centaur with a rock can out-sharpen my anvil. "
        "The Maraudine Wrangler on the Shadowprey Road carries the best of them, because he needs them for the "
        "kodo. I want to know how they're made before I'll admit I can't match them. Go out along the road and take "
        "their spearheads off the wranglers.",
        [fetch("dsq_crystal_spearhead", 6)],
        "Handle them by the base, because the edges can open your hand before you've felt a thing.",
        "Look at the edge on that, and it's just one flake of stone, struck once.\\n\\nThere's crystal in the hills "
        "past the trail, and I'm going to try it. If it works, I'll put my name on the first one and I'll tell "
        "everyone a centaur taught me.",
        zone=TOWN))
    A(Q("dsx_magram_scouts", "Magram Scouts", NAKOA, 35, 36, "Nakoa's",
        "I fly over the east of the map on my way down to the south, and the Magram have started shooting at me. "
        "The Magram Scout climbs the stakes round Magram Village and shoots arrows up at anything with wings, and "
        "they're getting closer every time. My wyvern took one through the wing last week and we came down in the "
        "salt. I don't care about the Magram, and I'd like them to stop caring about me. Go to Magram Village and "
        "kill the scouts on the stakes.",
        [k("Magram Scout", 6, zone=DM)],
        "They'll be up on the stakes, so wait for them to climb down, or knock them off if you can.",
        "I flew over Magram Village this morning, and nobody shot at me once.\\n\\nMy wyvern's wing is healing, and "
        "she's stopped flinching when we pass the stakes. That's worth more to me than you'd think.",
        zone=TOWN))
    A(Q("dsx_windchaser_feathers", "Windchaser Feathers", TIKKI, 35, 35, "Tikki's",
        "The Gelkis riders braid white feathers wound with blue thread into their hair, and the thread hums when "
        "the wind's up. Every Gelkis Windchaser wears a few, and the hum is a charm, an old one, older than anything "
        "I can weave. I want to unpick one and see how it's done. They ride out from Gelkis Village in the "
        "south-west, below the Desert Gold. Go to Gelkis Village and bring me windchaser feathers.",
        [fetch("dsq_windchaser_feather", 6)],
        "Listen for the humming, because you'll hear them coming long before you see them.",
        "These still hum, and the thread's spun so fine I can hardly see it.\\n\\nThere's no enchantment in it at all, "
        "just thread twisted so tight it sings. I've been an enchanter for twenty years, and I'm embarrassed.",
        zone=TOWN))

    # ============================================================================== THE SALTGLASS AND THE SALT SINK (36-37)
    A(Q("dsx_the_salt_moves", "The Salt Moves", TERESA, 36, 36, "Ochoa's",
        "Badwater Basin was the lowest place in North America, and every summer the salt crust there would shift "
        "a little, cracking into hexagons. The Saltglass is Badwater's crust, and it's moving faster than any salt "
        "should, eating a little more of Desolace every week. The Saltglass Walker is part of it, salt that's "
        "learned to walk, and it walks the edge of the pan as if it's measuring how far to go next. I'd like to know "
        "where the edge is today, and I'd like those walkers to stop pushing it. Go to the Saltglass, find its "
        "western edge, and break the walkers you find there.",
        [explore(*SALT_EDGE, "Find the Saltglass's western edge", zone=DM), k("Saltglass Walker", 6, zone=DM)],
        "Don't walk out on the crust where it's darker, because there's brine under it, and it's deeper than it looks.",
        "That's forty yards further west than it was a month ago.\\n\\nThe walkers are dead, and the edge should hold "
        "for a while. I'd like to tell you the pan is just salt, but in fifteen years I never saw salt move like that.",
        zone=TOWN))
    A(Q("dsx_borax", "Borax", ROY, 36, 36, "Haskins's",
        "My granddad's team hauled borax out of the valley, and I always swore I'd never touch the stuff. Then the "
        "Saltglass came through here with the valley, and it's full of it. The Saltglass Basilisk eats the crust "
        "and keeps the crystal in its gizzard, and every one of them's carrying a pound or so. Borax cleans, it "
        "preserves and it fluxes a forge, and Zul'den wants all he can get. Go out to the Saltglass and bring me the "
        "basilisks' gizzards.",
        [fetch("dsq_salt_gizzard", 6)],
        "Same as the ones in the Breaks, don't look them in the eye, and I'm going to keep saying it.",
        "That's borax, sure as I'm standing here, and it's clean, too.\\n\\nMy granddad would laugh at me, hauling "
        "borax at my age. He'd be glad of it, though, I think. It paid for his house.",
        zone=TOWN))
    A(Q("dsx_old_greyshell", "Old Greyshell", GRENZIK, 36, 36, "Grenzik's",
        "Under the Saltglass there's a cave of brine called the Salt Sink, and the biggest crab I've ever heard of "
        "lives in its lake. Old Greyshell is grey from shell to claw, and the brine's made its shell harder than "
        "steel. One plate of that shell would make the best shield in Desolace. Teresa went down to look at the "
        "brine and came back up with a cut down her arm from shoulder to wrist. Go down into the Salt Sink and kill "
        "Old Greyshell.",
        [boss("Old Greyshell", SINK)],
        "It's in the shallows on the salt flat, and it's slow, so don't let it get hold of you.",
        "That's a shell plate as wide as I am, and it'll take a week to cut.\\n\\nThe first shield goes to the "
        "gate, because Kazu's been asking for one for months. The next one's yours, if you want it.",
        zone=TOWN, elite=True))
    A(Q("dsx_the_brine_mourner", "The Brine Mourner", HEADMAN, 37, 37, "Ro'tash's",
        "Waya says the ghost herd walks into the Saltglass and doesn't come out, and the Ghost Walkers say it goes "
        "down. There's something at the bottom of the Salt Sink, in the deep brine lake, and the walk-ins who camp "
        "near the pan hear it weeping at night. They call it the Brine Mourner, and three of them walked into the "
        "salt after it and never came back up. I've got enough people to bury without the salt taking more. Go "
        "down into the Salt Sink and kill the Brine Mourner.",
        [boss("The Brine Mourner", SINK)],
        "The way down to the deep lake is through the neck at the bottom of the flat, so keep going until there's nowhere further down.",
        "The Mourner's gone, and the walk-ins by the pan slept through the night.\\n\\nWaya says the ghost herd walked "
        "out of the Saltglass last night, for the first time, and turned toward the Bone Fields. I don't know what "
        "you did down there, but keep doing it.",
        zone=TOWN, elite=True))

    # ============================================================================== FREEWATER (34-37)
    A(Q("dsx_neither_clan", "Neither Clan", VAREKH, 34, 35, "Varekh's",
        "I was a Gelkis for sixty years, and I left the day my khan sent my sons to poison a Magram spring. The "
        "Gelkis and the Magram have fought over every drop of water in Desolace since before I was born, and since "
        "the salt came, there's less water to fight over. Their raiders cross the grey to reach each other, and "
        "Freewater sits in the middle. The Gelkis Outrunner rides through our camp on the way east, and the Magram "
        "Wrangler drives his kodo through it on the way west. Break both of them, so my people can drink in peace.",
        [k("Gelkis Outrunner", 6, zone=DM), k("Magram Wrangler", 5, zone=DM)],
        "Neither of them will thank you, and both of them will call you the other clan's friend, so let them.",
        "No riders through the spring for three days, and the foals are playing in the water again.\\n\\nThe Gelkis "
        "will say you took the Magram's side, and the Magram will say you took the Gelkis's. Here, nobody "
        "takes sides, and you're welcome at the spring.",
        nxt="dsx_the_shamans_drums", zone=DM))
    A(Q("dsx_the_shamans_drums", "The Shamans' Drums", VAREKH, 36, 36, "Varekh's",
        "The warriors in the two villages fight because their shamans tell them the earth wants them to. The Gelkis "
        "Mystic says the earth mother wants her children pure, and the Magram Boneshaper says she's dead and wants "
        "revenge. Every night both of them beat the drums, and every morning another camp's burned. I sat at those "
        "drums once, and I said the same things. Go to Gelkis Village and Magram Village and silence the shamans who "
        "keep the war going.",
        [k("Gelkis Mystic", 5, zone=DM), k("Magram Boneshaper", 5, zone=DM)],
        "Break the drums as well if you can, because a drum's going to outlive the shaman who beat it.",
        "The drums are quiet in both villages, and the night was quiet too.\\n\\nThey'll find new shamans, because "
        "they always do. Maybe one of the new ones will listen to a quiet night and wonder why it felt so good.",
        zone=DM))
    A(Q("dsx_tihras_old_band", "Tihra's Old Band", TIHRA, 36, 37, "Tihra's",
        "I rode for the Magram until the day they told me to burn a Gelkis camp with the foals still in it. The "
        "riders I left behind still ride, and the Magram Marauder still burns camps the way I was told to. I know "
        "every one of their faces, and some of them taught me to ride. They've sworn to bring my head back to Khan "
        "Jehn. Go to Magram Village and kill the marauders before they find me first.",
        [k("Magram Marauder", 6, zone=DM)],
        "They fight in pairs, and they always circle to the left, because that's how I was taught.",
        "That's my old band broken, and I can't say I feel nothing about it.\\n\\nThe one who'll never stop "
        "coming is Jehn himself. He told me once that a deserter's worse than a Gelkis, and he meant it.",
        nxt="dsx_khan_jehn", zone=DM))
    A(Q("dsx_khan_jehn", "Khan Jehn", TIHRA, 37, 37, "Tihra's",
        "Khan Jehn rules the Magram, and he's the one who gave the order to burn the camp with the foals in it. "
        "He's put a price on my head and on everybody else's at this spring, because he says a centaur without a "
        "clan is an insult to the earth. As long as he lives, the Magram will ride for Freewater. I can't kill him, "
        "because if I did, I'd be what he made me again. Go to Magram Village and kill Khan Jehn for me.",
        [boss("Khan Jehn", DM)],
        "He'll call his marauders round him, so kill them first, or you'll be fighting the whole village.",
        "Jehn's dead, and the Magram are already arguing over who'll be khan.\\n\\nThey'll be arguing for a while. "
        "Nobody at this spring will be sorry, and some of us will even sleep.",
        zone=DM, elite=True))
    A(Q("dsx_the_bloomdrunk", "The Bloomdrunk", OSHANA, 35, 35, "Oshana's",
        "Vashira's vial told me what I already suspected, and the field told me the rest. The kodo who graze in the "
        "Desert Gold eat the flowers, and the flowers are full of whatever's coming up from underneath. The Bloomdrunk "
        "Kodo staggers about the field half mad, and it charges anything that moves, including its own calves. I "
        "can't cure them, and I've tried. Go to the Desert Gold and put the bloomdrunk kodo out of their misery.",
        [k("Bloomdrunk Kodo", 6, zone=DM)],
        "They don't see straight, so let them miss you once and then close in while they're turning.",
        "That's a kindness, and I'm sorry it had to be you who did it.\\n\\nI've told Vashira to keep everyone away "
        "from the flowers until we know more. She agreed, and she sent me a jar of honey, so she must be worried.",
        zone=DM))
    A(Q("dsx_earthcallers_stones", "Earthcaller's Stones", BRAKHUN, 35, 35, "Brakhun's",
        "The Maraudine taught me stone before I left them and taught myself iron. The Gelkis Earthcaller carries "
        "river stones carved with the earth mother's mark, and he can make the ground heave with one. They're "
        "heavier than they should be, and I want to know why. If I can find out, I might make iron that doesn't "
        "bend the first time somebody hits it. Go to Gelkis Village and bring me the earthcallers' stones.",
        [fetch("dsq_earthcaller_stone", 6)],
        "Don't let one of them drop the stone near your feet, because it'll be the last thing you hear.",
        "Feel the weight of that, and it's no bigger than an egg.\\n\\nThere's something in the stone that isn't stone. "
        "I'm going to put one in the forge and see what comes out, and I'll warn the camp first.",
        zone=DM))
    A(Q("dsx_the_salt_is_coming", "The Salt Is Coming", EHRENE, 36, 36, "Ehrene's",
        "This spring is the only reason any of us are alive, and the salt pan's been creeping toward it for three "
        "years. The springs it's already swallowed have gone to brine, and the Brine Rattler nests in the brine pools "
        "where the water used to be sweet. They breed out there, and every season there are more, and they come a "
        "little closer to Freewater. I carry water to whoever needs it, and I'd like there to be water left to "
        "carry. Go to the Saltglass and kill the rattlers in the brine pools.",
        [k("Brine Rattler", 6, zone=DM)],
        "Their venom's salty, so if you're bitten, drink, and drink a lot, because it'll dry you out from the inside.",
        "The pools are quiet, and the rattlers won't come any closer this season.\\n\\nThe salt still will, of course. "
        "I can carry water, but I can't carry a spring.",
        zone=DM))
    A(Q("dsx_khan_shaka", "Khan Shaka", KADESH, 36, 36, "Kadesh's",
        "I've killed for a khan before, and the khan was Shaka of the Gelkis. He told us the earth mother would "
        "forgive anything done in her name, and I believed him for longer than I like to admit. He's the reason "
        "half the people at this spring can't go home, and he's sworn to drown the spring in our blood before the "
        "salt takes it. I'd rather not start killing again, and I won't, unless he comes here. Go to Gelkis Village "
        "and kill Khan Shaka, so he never does.",
        [boss("Khan Shaka", DM)],
        "He calls the earth up round him like a wall, so get inside it before it's closed.",
        "Shaka's dead, and I haven't had to lift my weapon.\\n\\nI thought I'd feel something when I heard it, but I "
        "don't. Maybe that's what being free feels like, or maybe it just takes longer than I thought.",
        zone=DM, elite=True))
    return out
