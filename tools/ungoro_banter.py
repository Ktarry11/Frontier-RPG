"""What the recruits say in Un'Goro Crater (22 Dec 2026). Read by tools/build_banter_lines.py, with its rule: a line never
names another companion and never assumes a past with one.

zone_arrive lines here belong to one map ("zone") and are said the first time or two you walk onto it.
giant_seen is what somebody says the moment one of the giants (world/roaming.py) has turned its head, and giant_lost is
what they say once it's given up. Nobody has to be brave about it.
"""
BASIN, RUN, RIDGE, UNDER = "The Lakkari Basin", "The Terror Run", "Fire Plume Ridge", "The Understory"


def _z(zone, text):
    return {"text": text, "kind": "open", "zone": zone}


def _o(text):
    return {"text": text, "kind": "open"}


def _r(text):
    return {"text": text, "kind": "reply"}


LINES = {
    "matthias_necromancer": {
        "zone_arrive": [_z(RUN, "I put one of those together in Leipzig, you know, from about sixty percent of it. We guessed the "
                                "rest. Give me a minute, please, because I'd like to see what we got wrong.")],
        "giant_seen": [_o("I know every bone in that animal by name. That isn't helping me at all.")],
        "giant_lost": [_o("The way the hip turned! We had it mounted wrong for thirty years, and I'll never be able to write "
                          "and tell them.")]},
    "callum_venomancer": {
        "zone_arrive": [_z(BASIN, "Everything in here's going to look angry at you, and nearly all of it's only frightened. The "
                                  "trick's working out which ones are the nearly.")],
        "giant_seen": [_o("Right, that one isn't frightened, so I'd like us all to run now!")],
        "giant_lost": [_o("That's the most beautiful animal I've ever seen, and I need to sit down.")]},
    "rosa_hunter": {
        "zone_arrive": [_z(RUN, "It's just like the first week of the season back home. Everything's looking at us, and the "
                                "important ones are the ones we can't see.")],
        "giant_seen": [_o("She's not cruel, she's hungry, and I've never been so tired of being right about that. Get to the trees!")],
        "giant_lost": [_o("You'll remember that all your life. Guests used to pay me four hundred dollars a day and never get "
                          "half as close.")]},
    "wade_barbarian": {
        "zone_arrive": [_z(BASIN, "I had a fella once offer me fifty thousand for a grizzly. I'd love to see his face right now.")],
        "giant_seen": [_o("I've told people for thirty years that you never run. I take it all back.")],
        "giant_lost": [_o("That one's welcome to the whole valley. I'm not even going to argue.")]},
    "dale_reaper": {
        "zone_arrive": [_z(RUN, "There's one of these in the ground two counties over from us. We drove out to see it when I was "
                                "nine. It didn't move around so much.")],
        "giant_seen": [_o("I believe we ought to be going, folks.")]},
    "raul_barbarian": {
        "giant_seen": [_o("All I'd need up there's eight seconds, I swear to you, just eight seconds!")],
        "giant_lost": [_o("I could've ridden it. Don't anybody laugh, I could have!")]},
    "khalid_hunter": {
        "zone_arrive": [_z(RIDGE, "Look at those wings. I'd need a glove up to my shoulder, and I'd need another shoulder.")],
        "giant_lost": [_r("A falcon gives up when the chase costs more than the meat. I'm glad it's the same all the way up.")]},
    "rhys_ranger": {
        "zone_arrive": [_z(RIDGE, "I used to fly a hawk down the aisle with the rings on. I'm looking at that thing on the rocks, and "
                                  "I'm thinking about the size of the church.")]},
    "einar_tinker": {
        "zone_arrive": [_z(RIDGE, "Don't mind the smoke, it's the steam you want to watch. I grew up next to one of these, and it was "
                                  "a very good neighbour, right up until it wasn't.")]},
    "skye_pyromancer": {
        "zone_arrive": [_z(RIDGE, "Wind's going round to the west, so we stay on the black bits and we don't stop for a chat. That "
                                  "hill's got a mood on.")]},
    "ramiro_primalist": {
        "zone_arrive": [_z(RIDGE, "My father used to put his hand flat on the wall and wait. So I'm waiting. This one's talking a lot, "
                                  "and it isn't talking to us yet.")]},
    "anjali_druid": {
        "zone_arrive": [_z(BASIN, "That's a tree fern, and that's a cycad, and that one has tried to bite me. I've thirty one years "
                                  "of lecture notes, and I'm going to have to add a page.")],
        "giant_lost": [_r("If anybody would like to stand quietly and look at a fern now, I'd find that very restful.")]},
    "ulises_druid": {
        "zone_arrive": [_z(UNDER, "Nobody go near the water for a second. There's crabs down there with no eyes, and I've counted "
                                  "eleven, and I think they've counted us.")]},
    "ines_druid": {
        "zone_arrive": [_z(UNDER, "Somebody planted this. Look at the spacing! They must have come round every single day with a "
                                  "watering can, for years, and then one day they didn't.")]},
    "mathieu_primalist": {
        "zone_arrive": [_z(UNDER, "Two kilometres down, we had a lunchroom with a microwave. I'm only saying that whoever built this "
                                  "had their priorities all wrong.")],
        "giant_seen": [_o("Oh, tabarnak, it's seen us! Get everybody moving!")]},
    "clara_primalist": {
        "zone_arrive": [_z(BASIN, "I'd love to take a core out of one of these. I think that the rings would just say 'fine, fine, "
                                  "fine' for ten thousand years, and then there'd be a very strange one.")]},
    "taras_witchhunter": {
        "zone_arrive": [_z(UNDER, "I know this kind of quiet. The lights are on, the beds are made, and nobody's coming back. Please "
                                  "don't touch the toys.")]},
    "camila_venomancer": {
        "giant_seen": [_o("I like an animal I can pick up with tweezers. I don't like it when it's the other way round!")],
        "zone_arrive": [_z(RIDGE, "Those wasps down in the hole have a stinger as long as my arm. I'd need a bigger pair of tweezers, "
                                  "and I'd need a much bigger jar.")]},
    "renata_rogue": {
        "giant_seen": [_o("They'd have done this bit with a tennis ball on a stick. Where's the man with the stick?")],
        "giant_lost": [_o("Can we go again? I'm joking, or at least I'm mostly joking.")]},
    "etienne_mage": {
        "giant_seen": [_o("That's bigger than my Zamboni, and it corners better!")]},
    "iker_guardian": {
        "giant_seen": [_o("Get those knees up, come on, this is what all the running was for!")],
        "giant_lost": [_o("Good lap, everybody. Shake your legs out, and I want to see some water going in.")]},
    "hugo_guardian": {
        "giant_seen": [_o("I've stood in front of big strikers. None of them had a tail.")]},
    "camille_ranger": {
        "giant_seen": [_o("It needs four metres to turn round, and I need one. Follow me and don't be slow.")],
        "giant_lost": [_o("It's fine, I've had worse from a bus.")]},
    "pavlo_knight": {
        "zone_arrive": [_z(RUN, "I had a boy in my third row who knew every one of these by heart, and he never knew one date for me. "
                                "I'd give anything for him to see this.")]},
    "gunnar_barbarian": {
        "giant_seen": [_o("Would you LOOK at the size of that thing! Oh, now it's looking at us.")],
        "giant_lost": [_r("I'm naming a beer after that. It'll be strong, and you'll regret it.")]},
    "vuk_knight": {
        "giant_lost": [_o("I looked at it, and I thought about the oven I'd need. Then I thought about how it was looking at me, and it "
                          "was having the same idea.")]},
    "sebastian_bloodmage": {
        "zone_arrive": [_z(BASIN, "You see that one with the plates on its back? The rib on that would feed a whole street on a Sunday. "
                                  "I'm not saying anything, I'm just looking.")]},
    "marisol_priest": {
        "giant_lost": [_o("Everybody show me ten fingers, please. Good, and now breathe out, because you've all stopped.")]},
    "minh_chronomancer": {
        "giant_seen": [_o("I've got it coming in fast from behind, and I've got trees at two o'clock. Turn now, please.")]},
    "reka_necromancer": {
        "zone_arrive": [_z(RUN, "The first film I ever loved had one of these in it, made of wire and rubber, moved by hand. It took "
                                "him a year. This one's just walking about for free.")]},
    "beau_druid": {
        "zone_arrive": [_z(BASIN, "Hot, wet, and full of things with teeth. I'll be honest with y'all, it's the first place out here "
                                  "that's smelled like home.")],
        "giant_lost": [_r("My daughter had a poster of that on her door. I'm gonna tell her about this one day.")]},
    "ivan_warrior": {
        "giant_seen": [_o("My tram weighed eighteen tons, and it always stopped when I asked it to.")]},
    "neil_felsworn": {
        "giant_lost": [_o("I'll put that down as a near miss. There's a form for it, or there was.")]},
    "haruto_runemaster": {
        "zone_arrive": [_z(UNDER, "Each lamp was placed by the same hand. You can see where that hand grew old.")]},
}
