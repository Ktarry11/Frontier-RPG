"""The Mage's: Aethrys, and Hrimveil. A spell that she wouldn't write down, a pupil who used the cold to mend people, and somebody who's reading the end of the book."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, look, proc, step, talk, who

ID, CLASS, TITLE = "mage", "Mage", "The Unwritten Spell"
LW, CA, WW, FF, ET, HW = "The Lenswold", "Central Azshara", "Winterspring West", "The Fading Firmament", "Eastern Tirisfal", "The High Wilderness"
START = {"item_id": "clwq_blank_page", "name": "Page With Nothing on It", "icon": "qi_page",
         "description": "It's blank, and it's humming. If you look away from it, you're sure that there was a word there."}
PEOPLE = [
    who("orsolya", "Orsolya Venn-Marek", LW, 100, 88, "human", "female", "human/female/earth_w17", "If you've come about the noise, that's the library. It's never done that before."),
    who("isenvar", "Isenvar the Quiet", WW, 62, 45, "night_elf", "male", "night_elf/night_elf_1", "You can come in. Mind the ice by the door, it's holding somebody's leg together."),
]
FORMS = [
    form("unwritten_star", "Arcane", "Aethrys, the Unwritten Star", "main_hand", "staff", "caster", ("gear_epic_staff_3", .83, 1.2, 1.1), {"intellect": 112, "stamina": 40}, {"spell_power": 246, "crit_chance_spell": 34, "hit_rating": 24},
         lambda g: proc("damage_cast", 14, 5, f"Your damaging spells have a chance to finish the Unwritten Spell: a falling star hits for {round(300 * g)} Arcane damage, and 4% of your mana comes back.",
                        damage_flat=round(300 * g), school="arcane", grant_resource={"resource": "mana", "pct_max": .04}),
         "She said that the best line she ever wrote was the one she kept to herself."),
    form("last_ember", "Fire", "Aethrys, the Last Ember", "main_hand", "staff", "caster", ("gear_epic_staff_3", .04, 1.3, 1.1), {"intellect": 96, "stamina": 40}, {"spell_power": 252, "crit_chance_spell": 62, "haste": 12},
         lambda g: proc("damage_cast", 17, 5, "Your damaging spells have a chance to wake the Last Ember: Fire damage over 4 turns equal to 100% of your spell power, and 2 other enemies are caught in it for 30% of the spell's damage.",
                        dot("last_ember", "The Last Ember", 4, "fire", 1.0), splash_damage={"pct": .3, "school": "fire", "max_targets": 2}),
         "Every library that ever burned is in there somewhere, and it's sorry."),
    form("endless_winter", "Frost", "Aethrys, the Endless Winter", "main_hand", "staff", "caster", ("gear_epic_staff_3", .56, 1.0, 1.15), {"intellect": 98, "stamina": 50}, {"spell_power": 248, "crit_chance_spell": 38, "haste": 26},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to bring the Endless Winter: your target loses 30 Haste Rating and takes 5% more damage for 3 turns, and you gain {round(34 * g)} Spell Crit Rating.",
                        curse("endless_winter", "The Endless Winter", 3, haste=-30, damage_taken_pct=.05), buff("winter_eye", "Winter's Eye", 3, crit_chance_spell=round(34 * g))),
         "It snowed in her study once for eleven years. She said that it helped her think."),
    form("hrimveil", "Cryotherapist", "Hrimveil, the Merciful Frost", "main_hand", "staff", "healer", ("gear_epic_staff_1", .5, .6, 1.2), {"intellect": 100, "stamina": 40}, {"spell_power": 150, "healing_power": 130, "crit_chance_spell": 34},
         lambda g: proc("damage_cast", 20, 4, "Your damaging spells have a chance to spread the Merciful Frost: your most wounded ally is healed for 40% of the damage, and you gain a ward that absorbs 5% of your maximum health for 3 turns.",
                        {"effect_id": "clw_merciful_frost", "name": "Merciful Frost", "effect_type": "buff", "duration": 3, "stat_mods": {}, "absorb_pct_max_health": .05, "on_target": False}, smart_heal_pct=40),
         "Put it against a fever, and count to ten. That's all that he ever told anybody about it."),
]
QUESTS = [
    step(ID, 1, "The Blank Page", LW, None, "orsolya",
         "It's a sheet of very old paper, and it's perfectly blank. It hums against your palm in a rising note, like somebody who's about to remember a name.\n\nThere's a watermark, and it's a lens with a star in it. That's the Lenswold, in Caelora, where the great library of the Meridian Athenaeum is.",
         [talk("clwq_blank_page", "Take the blank page to the Orrery Gardens in the Lenswold, in Caelora")], "You hold it up against the light, and for half a second the light reads it.",
         "Put it down, very gently, on the felt.\n\nThis was full yesterday. I know that it was, because I've got the catalog card for it. It's page nine of the Lumen Codex. This morning I had four hundred and six blank pages, and tonight I've got nine hundred.\n\nSomebody's reading them. I don't mean that somebody's stealing the words. When he's read a thing then it hasn't been written anymore. There's a man in Tirisfal who's forgotten how to light a candle."),
    step(ID, 2, "The Last Reader", CA, "orsolya", "orsolya",
         "I've only ever found one book that mentions it, and it's blank now, but I'd made notes. There was a highborne scholar at Eldarath called Vaelithas, who wanted to have read everything. He got as far as the last shelf. Then the sea came in, and there he was with one book left, and nobody alive to have written another.\n\nI'd like you to go to the ruins in Azshara and see if he's still there. I'm rather afraid that he's finished his break.",
         [look(CA, "Search the Ruins of Eldarath, in Central Azshara", [
             (113, 140, 6, "The library's roof has come down, and the shelves are still standing. Every book is blank. The dust has been wiped off the last chair, and there's a cup on the arm of it, and it's warm."),
             (108, 150, 6, "He's left a list scratched into the marble, thousands and thousands of titles long, and all of them are crossed out. The bottom line's fresh. It says, \"The one that she never wrote down.\""),
             (120, 146, 6, "Your own shadow's on the wall here, and it's holding a book, and it turns the page. When you spin around there's only a cold place in the air, and the sound of somebody chuckling at a footnote.")])],
         "Don't read anything aloud. He listens for that.",
         "\"The one that she never wrote down.\"\n\nOh, that's clever. That's horribly clever. Everything else is only a page. But there was one mage who made a spell so good that she refused to put it on paper. She said that anything you write down belongs to whoever reads it. Her name was Aethrys.\n\nIf he gets that one, then he's read everything, and I don't think that there'll be such a thing as magic by the morning."),
    step(ID, 3, "The Pupil in the Snow", WW, "orsolya", "isenvar",
         "Aethrys has been dead for two hundred years. She had three pupils. One of them went for the stars, and one went for the fire, and they're both dead too, and they were both extremely loud about it.\n\nThe third was a night elf named Isenvar. He was the best of them, and he disappointed her. He took all that she knew about ice, and he used it to set bones. He's still alive, as far as I know. Try Starfall, in Winterspring.",
         [look(WW, "Find Isenvar's house at Starfall Village, in Winterspring West", [
             (58, 48, 5, "There's a queue outside the door. A trapper's at the front of it with his arm in a sleeve of blue ice. \"It doesn't hurt a bit,\" he says. \"He just looks at it, and it goes cold, and then it's better.\"")])],
         "Take him some tea. He won't talk until he's got something hot to hold.",
         "She said that I'd wasted it. We didn't speak again, and then she died, and so that's what I've got.\n\nI do know the spell. She told it to the three of us one night, by the stove, a third of it each, so that nobody would ever have the whole. Mine's the end of it. I've never said it aloud.\n\nHe came to my window last night. He asked me how it ends."),
    step(ID, 4, "Two Dead Pupils", FF, "isenvar", "isenvar",
         "Corianne had the beginning. She went up to the Fading Firmament, because she said that you could see the edges of the stars from there. Bram had the middle, and he burned down with his own tower in Tirisfal, which surprised nobody.\n\nThe dead don't forget the way that paper does. Go and ask them for their thirds, before he does. Tell them that Isenvar sent you. Bram owes me a hat.",
         [look(FF, "Ask Corianne's shade for her part of the spell at the Moorage, in the Fading Firmament", [
             (184, 124, 7, "She's sitting on the last mooring post with her feet over the edge, and you can see the stars through her. She wants to know if he's still putting ice on people. She laughs, and then she leans over and tells you eleven words, and every one of them has a light in it.")]),
          look(ET, "Ask Bram's shade for his part at the Scarlet Watch Post road, in Eastern Tirisfal", [
             (63, 40, 7, "There's a burned ring in the grass where nothing's grown for a hundred years, and a cross little flame in the middle of it. It says that it was a terrible hat. It's quiet for a moment. \"Tell him that he was right, and she knew it.\" And it gives you the middle.")])],
         "Don't put them together in your head. Think about something else, all the way home.",
         "She knew it? Bram said that?\n\nGive me a minute. There's something in my eye, and I seem to have frozen it."),
    step(ID, 5, "The Prince's Private Library", "Dire Maul: The Capital Gardens", "isenvar", "isenvar",
         "Three people can't carry this forever. It needs somewhere to live, and there's only one thing that was ever made to hold it. She had a staff. It's got her name, because she never got around to thinking of another.\n\nIt was given to the highborne to look after, and that means that Prince Tortheldrin's got it in Dire Maul, in the Capital Gardens, holding up a curtain. He only opens the private rooms when the whole court's sitting.",
         [boss_down("Prince Tortheldrin", "Dire Maul: The Capital Gardens", None, heroic=True), fetch("clwq_staff_of_aethrys")],
         "He'll tell you that it's his. He tells everybody that everything's his.",
         "There it is. She used to bang on the ceiling with it when we were laughing.\n\nIt's empty, and it's thirsty. It wants a light in the top. She used a piece of a star, but I don't know where you'd find one that hasn't already been read about."),
    step(ID, 6, "Nothing Behind the Glass", "Gallery Zero", "isenvar", "orsolya",
         "Orsolya's written to me. She says that there's a place called Gallery Zero, underneath the Crystalline Underdark, where they've been cataloging things that don't exist yet. There's a hinge down there, and on the other side of it there isn't anything at all. No light's ever touched it. Nobody's ever described it.\n\nA light from there won't have a single word stuck to it. He couldn't read that if he tried.",
         [boss_down("The Hinge", "Gallery Zero"), fetch("clwq_undescribed_light")],
         "Please don't tell me what it looks like. Not even afterward.",
         "Is it in the bag? Then don't open it, and don't say anything about it.\n\nI'll fit it with my eyes shut.\n\nOh, I can feel that. It's like a room with the window open.\n\nWe've got no time left. Every page in this building went blank an hour ago. He's upstairs, and he's got a chair."),
    step(ID, 7, "The End of the Book", LW, "orsolya", "isenvar",
         "He's sitting in the Orrery, and he's reading aloud, and it's the last page there is. He's got it out of the air, I think, out of you, from the three of you carrying it about. There are seven lines. When he gets to the end of it then that's that.\n\nYou've got to interrupt him. That's all that you can do to a reader. Cut him off in the middle of a verse, and he'll lose his place. Hurt him, and he'll have to go back. He'll hate it. I'd hate it.\n\nTake your friends in with you, all of them, and make as much noise as you possibly can. I've been a librarian for thirty years, and I can't tell you how much I've wanted to say that.",
         [fight("clw_last_reader", "Stop Vaelithas, the Last Reader at the Orrery Gardens, in the Lenswold")],
         "Shout as loudly as you like. I'll allow it.",
         "I've heard all about it. Orsolya sent me a page, and it had writing on it. It had writing all over it, and it was only a bill for the window, and I've never been so glad to see anything.\n\nThey're all coming back. There are people all over the world who've just remembered how to boil water.\n\nKeep the staff. It knows the whole of it now, and it'll never tell. Stars, or fire, or winter, whichever you've got a mind to. And there's one more in there that's mine. I asked it if it would, and it said yes. That one's for when somebody's hurt. You just hold it near them, and you wait.\n\nShe's put a note in the wood. It wasn't there before. It says, \"Not wasted.\""),
]
DROPS = {
    "Prince Tortheldrin": ("clwq_staff_of_aethrys", "Empty Staff of Aethrys", "There's a curtain ring still on it.", 1.0, "cb_brass_tube"),
    "The Hinge": ("clwq_undescribed_light", "Something in a Bag", "It's probably best not to say.", 1.0, "cb_lantern_cap"),
}
CREATURES = {
    "Vaelithas, the Last Reader": ("humanoid_caster", 61, 2.4, "dm_boss_kalendris", "boss", "arcane", ["Marginal Note", "Struck From the Page", "Can't Put It Down"], "Licks His Thumb"),
}
TUNE = {"Vaelithas, the Last Reader": (4.6, 3.6)}
FIGHTS = [
    dict(id="clw_last_reader", zone=LW, at=(100, 90), radius=6, level=60, trial="ritual", school="arcane", where="the Orrery Gardens", tune={"health": 2.5, "damage": 5.6}, waves=[["Vaelithas, the Last Reader"]],
         intro="He's sitting in a high-backed chair among the brass planets, with a book open on his knee that isn't there. He holds up one finger without looking at you. \"I'm nearly at the end,\" says Vaelithas.",
         won="The book shuts. Every word that he ever took goes up past you like birds off a field, and there's an old man in the chair with an empty lap. \"How did it end?\" he asks you. Then there's only the chair.",
         trial_words={"title": "The last page, line by line", "verse": "The Closing Verse", "verse_done": "He finishes the verse, and he skips ahead!", "verse_stopped": "You've cut him off in the middle of the verse! He's lost his place!",
                      "hurt": "He flinches, and he has to go back a line.", "ends": "Vaelithas reads the last line, and for a moment there's no such thing as light! He wets his thumb, and he turns back to read it again.", "rage_name": "One More Chapter"}),
]
