"""The Necromancer's: Morthaniel. A village that got up on purpose, so that its children could get away, and the man who came to find out how."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, kill, look, proc, step, talk, who

ID, CLASS, TITLE = "necromancer", "Necromancer", "The Night Shift"
EW, WP, HB = "Eastern Plaguelands West", "Western Plaguelands North", "Western Hillsbrad"
START = {"item_id": "clwq_work_roster", "name": "Work Roster, Very Old", "icon": "qi_ledger",
         "description": "It's a list of who's on nights. There are sixty names, and it's been signed every evening for nineteen years. Tonight's been signed too."}
PEOPLE = [
    who("tamsin", "Reeve Tamsin Cobb", EW, 68, 124, "undead", "female", "forsaken/forsaken_w4", "You'll have to excuse the hand, it's somebody else's. My own's drying."),
    who("ellery", "Ellery Cobb", HB, 104, 82, "human", "male", "human/male/earth_m5", "If it's about the fence, I know about the fence."),
]
FORMS = [
    form("grave_choir", "Animation", "Morthaniel, the Grave Choir", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .36, .9, 1.0), {"intellect": 96, "stamina": 54}, {"spell_power": 248, "haste": 28, "hit_rating": 14},
         lambda g: proc("damage_cast", 15, 5, f"Your damaging spells have a chance to wake the Choir: sixty hands reach up for {round(300 * g)} Shadow damage, and you gain {round(80 * g)} spell power for 4 turns.",
                        buff("grave_choir", "The Grave Choir", 4, spell_power=round(80 * g)), damage_flat=round(300 * g), school="shadow"),
         "They'll come if you ask nicely. They all remember who didn't."),
    form("quiet_scythe", "Death", "Morthaniel, the Quiet Scythe", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .78, 1.1, .85), {"intellect": 98, "stamina": 46}, {"spell_power": 250, "crit_chance_spell": 46, "haste": 14},
         lambda g: proc("damage_cast", 14, 5, "Your damaging spells have a chance to bring the Quiet: Shadow damage over 4 turns equal to 105% of your spell power, and 20% of the spell's damage comes back to you as health.",
                        dot("quiet", "The Quiet", 4, "shadow", 1.05), leech_pct=.2),
         "It doesn't cut anything. It only reminds things that they were going to stop."),
    form("first_frost", "Rime", "Morthaniel, the First Frost", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .55, 1.0, 1.15), {"intellect": 94, "stamina": 50}, {"spell_power": 248, "crit_chance_spell": 56},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to lay the First Frost: {round(240 * g)} Frost damage, the target loses 25 Haste Rating for 3 turns, and 2 other enemies take 35% of the spell's damage.",
                        curse("first_frost", "The First Frost", 3, haste=-25), damage_flat=round(240 * g), school="frost", splash_damage={"pct": .35, "school": "frost", "max_targets": 2}),
         "It's the kind that comes in October, on the inside of the window."),
]
QUESTS = [
    step(ID, 1, "Who's on Nights", EW, None, "tamsin",
         "It's an ordinary roster. There are sixty names down the side and the days across the top, and everybody's signed themselves in at sundown and out again at dawn. The first page is from the winter of the plague, and nobody on it's missed a shift since.\n\nThe top of it says the Marris Stead. You've been past there. You thought that it was empty.",
         [talk("clwq_work_roster", "Take the roster to the Marris Stead, in Eastern Plaguelands West")], "You read down the names. You can feel every one of them, a long way off, working.",
         "That's ours, thank you. We've been signing the back of a door.\n\nYou're a necromancer, aren't you? You needn't put on the voice. Nobody raised us, love. We got up by ourselves.\n\nWhen the plague came, we'd got thirty-one children here and nowhere to send them. So we all sat down in the hall on the last night and had a talk about it, and we took a vote. We'd see to it that we came back, and we'd stand on that road, and nothing would get by until the little ones were well away. Sixty of us voted yes. It's just that nobody ever came to tell us if they'd got there."),
    step(ID, 2, "The End of the Rope", HB, "tamsin", "ellery",
         "We can't leave the road to go and look, and nobody living will stop long enough to be asked. But you don't mind us, do you? I can tell. You wiped your feet.\n\nThey were going to Hillsbrad. My lad Ellery had the front of the rope, and he was nine. If you could find out, that's all we'd like. If they didn't get there then you can tell me, and I'll find some way of telling the others.",
         [look(HB, "Ask after the children of the Marris Stead in Hillsbrad Fields and Southshore, in Western Hillsbrad", [
             (96, 80, 6, "There's a long table in the big barn with thirty-one names cut into the edge. They've been cut by children, and then cut again, deeper, by the same people when they were grown."),
             (96, 126, 6, "The harbormaster's got one leg, and he laughs when you ask him. \"I was seventh on that rope,\" he says. \"You'll want Ellery. He's got the end of it hung up over his door.\"")])],
         "Wipe your feet when you get there, too. I brought him up properly.",
         "You've seen my mum?\n\nThey told us that they were only going to stay behind and lock up. She said that she'd be along. I had the rope, and I'd promised that I wouldn't look back, and I didn't, and I've had nineteen years of wondering about it.\n\nWe all got here, every one of us. There's fifty-odd grandchildren. Will you tell her that? No, don't, I'll come and tell her myself. I'm going to go and get everybody."),
    step(ID, 3, "The Pleasant Man", WP, "ellery", "tamsin",
         "There's something that I ought to mention, before I bring children up that road. A man came through here on Monday. He was very pleasant. He said that he was a Gravewright, and he was looking for sixty people who'd got up by themselves, because that isn't supposed to be possible, and he'd very much like to take one of them apart.\n\nHe'd got a cart with him. There were things on it that were still moving. Somebody ought to see where he's camped, up by Gahrron's Withering.",
         [look(WP, "Find the Gravewright's camp near Gahrron's Withering, in Western Plaguelands North", [
             (126, 84, 6, "He's left his notebook open on a barrel. He's written that the raised dead obey, and that these ones decided. If he can find where they keep it, he can take it out and put it in an army. There's a drawing underneath of a woman with an odd hand."),
             (134, 78, 6, "There's a pen here with six of the road's wardens in it, and they've had the names taken out of them. They look at you, and there's nobody home. He's already been to the Marris Stead once.")]), kill("Rotting Worg", 8, WP)],
         "I'd be quick, if I were you. He's got a very good horse.",
         "That'll be the Harker brothers, and old Jem, and the Pruitts. I'd wondered why they hadn't signed in.\n\nThey got there? You're sure that it was all of them?\n\nOh, that's lovely. There's fifty-odd grandchildren! Give me a minute, love. I can't cry, I haven't got the parts, but I'd like to stand here and go through the motions."),
    step(ID, 4, "The Baron's Backscratcher", "Stratholme: Service Entrance", "tamsin", "tamsin",
         "He's coming back for the rest of us, and we can't fight him. He just says a word and our knees go. We need somebody who can say it louder.\n\nThere was a staff that the old gravekeepers used. It's called Morthaniel. It doesn't order the dead about. It asks them, and it holds the door. Baron Rivendare's got it in Stratholme, and I'm told that he scratches his back with it. He'll have it by him when he's holding court.",
         [boss_down("Baron Rivendare", "Stratholme: Service Entrance", heroic=True), fetch("clwq_morthaniel")],
         "He's a baron. He'll expect you to bow, and it'll give you a clear swing at his ankles.",
         "It's cold, isn't it? It's a nice sort of cold, like the other side of the pillow.\n\nIt won't wake up, though. I knew the last gravekeeper, and she told me that it only works for somebody who's been given leave by the dead, and not just by one or two of them."),
    step(ID, 5, "Leave to Ask", "The Fallen Bluff", "tamsin", "tamsin",
         "You've got ours. We took a vote, and it was sixty to nothing, or fifty-four, I should say.\n\nIt'll want an older voice than that. There's a choir of elders on the Fallen Bluff, tauren, hundreds of years of them, and somebody's strung them all together and he's playing them like a fiddle. If you cut them loose, they'll owe you a word. Don't ask for it. Just wait and see if it's offered.",
         [boss_down("The Choir of Elders", "The Fallen Bluff"), fetch("clwq_elders_leave")],
         "Take your hat off to them, even if you have to put it back on in a hurry.",
         "They gave it to you. I heard that from here, and all of us did. It went through the ground like a train.\n\nLook at that, it's woken up. It knows your name.\n\nIt's just in time, too. There's a cart on the road."),
    step(ID, 6, "The End of the Shift", EW, "tamsin", "ellery",
         "He's got our six with him, and he's got a good many more. He uses them up. When he's hurt he takes one of them to bits and he patches himself with it, and he comes back at you better than he was. So don't leave him anybody to do it with. Put them down gently, before he can get to them. They'd thank you.\n\nWe'll hold the road behind you. It's what we do. Take your friends and go for him.\n\nAnd if you see a lot of people coming up from the south with a rope, for pity's sake tell them to wait.",
         [fight("clw_gravewright", "Stop the Gravewright with your party on the road by the Marris Stead, in Eastern Plaguelands West")],
         "I've signed you in. It's only for tonight.",
         "We waited till you waved. Then we went up, all of us, holding on to the rope.\n\nThey'd lined up, and they'd washed. She'd found her own hand from somewhere. She looked at me, and I'm twenty-eight, and I've got a beard, and she told me that I needed a haircut.\n\nWe had the one night. We had the big table out on the road, and everybody told everybody everything. And in the morning they all signed out, one after another, and she was last, and she put a line under it.\n\nShe told me to give you the staff. She said that you'd wiped your feet. Ask them nicely, and they'll sing for you, or they'll be quiet for you, or they'll bring the cold. They'll always come if it's you."),
]
DROPS = {
    "Baron Rivendare": ("clwq_morthaniel", "Sleeping Morthaniel", "There's a hook been screwed into the end of it, for the difficult bit between the shoulders.", 1.0, "cb_finger_bone"),
    "The Choir of Elders": ("clwq_elders_leave", "The Elders' Leave", "You can't see it. It's as if somebody's got a hand on your shoulder.", 1.0, "cb_wisp_jar"),
}
CREATURES = {
    "The Gravewright": ("humanoid_caster", 61, 2.4, "pl_boss_abom_butcher", "boss", "shadow", ["Pulls a Thread", "Loose Stitching", "Fresh Parts"], "Takes You to Pieces"),
    "Nameless Warden": ("humanoid_warrior", 60, 1.0, "skeleton_warrior_2", "warrior", "physical", ["Farmer's Fists", "Forgets Why", "Stands in the Road"], None),
    "Cart Horse, Reassembled": ("beast_large", 60, 1.0, "pl_skeletal_warhorse", "beast", "physical", ["Shoe Like an Anvil", "Drags the Cart", "Too Many Knees"], None),
}
TUNE = {"The Gravewright": (2.8, 1.9)}
FIGHTS = [
    dict(id="clw_gravewright", zone=EW, at=(60, 128), radius=6, level=60, trial="feast", where="the road by the Marris Stead", tune={"health": 2.2, "damage": 4.8}, waves=[["The Gravewright"]], plates=["Nameless Warden", "Cart Horse, Reassembled"],
         intro="He climbs down off a cart that's still twitching, and he wipes his hands on his apron. \"I'm looking for a Mrs. Cobb,\" says the Gravewright. \"I only need the inside.\"",
         won="He looks around for another piece, and there aren't any left. Along the road, fifty-four people are standing with their arms folded. \"But how do you do it?\" he asks them, and he falls down.",
         trial_words={"title": "Until he needs a part", "eats": "The Gravewright takes {who} apart in two quick movements, and he patches himself up with it!", "hungry": "He reaches behind him for a spare part, and there's nobody there. Something important falls off him.", "rage_name": "Good as New"}),
]
