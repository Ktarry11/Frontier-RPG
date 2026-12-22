"""What the recruits say in Silithus (22 Dec 2026). Read by tools/build_banter_lines.py after tools/ungoro_banter.py, with
the same rule: a line never names another companion and never assumes a past with one.

zone_arrive lines belong to one map ("zone") and are said the first time or two you walk onto it. giant_seen and giant_lost
belong to the Drowned Dunes here, where the giant is the Landlord.
"""
EAST, SOUTH, WEST, HOLD = "The Salt Road", "The Drowned Dunes", "The Hivelands", "Cenarion Hold"


def _z(zone, text):
    return {"text": text, "kind": "open", "zone": zone}


LINES = {
    "driss_shaman": {
        "zone_arrive": [_z(SOUTH, "I know this sand. I don't mean that it's like the sand at home. My uncle used to drive me out to "
                                  "the edge of it, and that's the very same colour, and I need a minute, please.")],
        "giant_seen": [_z(SOUTH, "My grandmother said that the desert would get up one day and ask us what we wanted, and I think that we should run!")]},
    "saif_hunter": {
        "zone_arrive": [_z(EAST, "Najma's gone up already, look at her. She hasn't flown like that since we left the Empty Quarter.")],
        "giant_lost": [_z(SOUTH, "You never run in a straight line from something under the sand. You'd be amazed who taught me that. It "
                                 "was a very nervous goat.")]},
    "omar_venomancer": {
        "zone_arrive": [_z(WEST, "They've planted in rows, and they've left a path down the middle for walking. Ants don't do that. "
                                 "That's somebody who's watched a person garden.")]},
    "tarek_templar": {
        "zone_arrive": [_z(EAST, "We had a road like this one, and I stood on it for two years with a rifle. I never once saw anybody "
                                 "carrying salt. I'd have liked to.")]},
    "karim_felsworn": {
        "zone_arrive": [_z(SOUTH, "Somebody's making tea. I could find that smell with my eyes shut, and the way that they are now, "
                                  "that's a relief.")]},
    "nizar_chronomancer": {
        "zone_arrive": [_z(SOUTH, "A school, under all that. You'll have to forgive me. I was a teacher for a very long time, and I've just started "
                                  "counting desks in my head.")]},
    "valentina_starcaller": {
        "zone_arrive": [_z(SOUTH, "It's a driest-place-on-Earth sort of sky, and I'd know. But they've brought the sand and left the stars "
                                  "behind, and I feel terrible for whoever used to steer by them.")]},
    "camila_venomancer": {
        "zone_arrive": [_z(EAST, "Don't kick that stone over. There's a mother under it, with about thirty on her back, and she's got "
                                 "enough to do.")]},
    "alvaro_venomancer": {
        "zone_arrive": [_z(WEST, "I kept bees for thirty years, and I talked to them every single day. It never crossed my mind that I'd "
                                 "have to listen to what I'd said.")]},
    "gilberto_paladin": {
        "zone_arrive": [_z(WEST, "That's adobe, or it's meant to be. They've got the colour right, and there's no straw in it. Whoever "
                                 "built that has only ever looked at a house.")]},
    "wyatt_ranger": {
        "zone_arrive": [_z(EAST, "That wash is dry the way that a rattlesnake's asleep. If you hear a noise like a train, go up, and don't "
                                 "stop to look.")]},
    "haruto_runemaster": {
        "zone_arrive": [_z(WEST, "It's writing the same line, again and again, until the line's right. I had students who wouldn't do that. I "
                                 "find that I respect it, and I wish I didn't.")]},
    "clara_primalist": {
        "zone_arrive": [_z(HOLD, "Somebody's got tomatoes growing, on a rock, in this! I'm going to need to speak to that person for about "
                                 "three hours.")]},
    "ulises_druid": {
        "zone_arrive": [_z(HOLD, "They've carried every drop of water up that hill by hand for a thousand years, and it's all for eleven "
                                 "trees. Well, I'd have done the same.")]},
    "matthias_necromancer": {
        "zone_arrive": [_z(SOUTH, "There are people under there who haven't been counted yet. I'd like us to go down, when there's time, "
                                  "and I'd like to bring a pencil.")]},
    "ximena_primalist": {
        "giant_seen": [_z(SOUTH, "Get up on the rock! It can't come through rock, so up, up, and don't look at the teeth!")]},
    "einar_tinker": {
        "giant_lost": [_z(SOUTH, "I felt that in my feet before I heard it. At home we'd have rung somebody up, and they'd have told us "
                                 "that it was nothing, and then we'd have moved house.")]},
    "ama_priest": {
        "giant_lost": [_z(SOUTH, "Is everybody here? Now empty your boots out, all of you, because I'm not treating blisters on top "
                                 "of that.")]},
    "callum_venomancer": {
        "zone_arrive": [_z(WEST, "I've been stung by most of what's in here, and none of it ever said good morning first. I don't know "
                                 "where to put my hands.")]},
    "hector_witchdoctor": {
        "zone_arrive": [_z(WEST, "A crowd that says hello all at once, every time! I used to dream about that. In the dream, they had "
                                 "faces.")]},
}
