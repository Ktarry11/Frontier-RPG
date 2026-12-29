"""The Runemaster's: Eldrunir. There's a letter missing out of the oldest alphabet in the world, and somebody's been going around spelling things without it."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "runemaster", "Runemaster", "The Twenty-Fifth Rune"
SF, BS, AW, WS, TH = "The Stonefallen", "Badlands South", "Arathi West", "Winterspring East", "The Shimmering Flats"
START = {"item_id": "clwq_blank_runestone", "name": "Blank Runestone", "icon": "cb_gray_stone",
         "description": "It's been carved. You can feel it under your thumb. You can't see it, though, and when you look away you can't remember the shape."}
PEOPLE = [
    who("hakon", "Hakon Greywhistle", SF, 146, 98, "dwarf", "male", "dwarf/dwarf_1", "There are twenty-four runes. There've always been twenty-four. Why does everybody look at me like that?"),
    who("signy", "Signy Underhill", BS, 128, 114, "dwarf", "female", "dwarf/dwarf_8", "If you're here about the hole, it's over there. It was a word yesterday."),
]
FORMS = [
    form("first_line", "Engravement", "Eldrunir, the First Line", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .58, 1.1, 1.1), {"intellect": 106, "stamina": 44}, {"spell_power": 248, "crit_chance_spell": 36, "hit_rating": 22},
         lambda g: proc("damage_cast", 15, 5, f"Your damaging spells have a chance to cut a deeper line: {round(320 * g)} Arcane damage, and the target takes 5% more damage from everybody for 3 turns.",
                        curse("cut_deep", "Cut Deep", 3, damage_taken_pct=.05), damage_flat=round(320 * g), school="arcane"),
         "Everything that's ever been written down started with somebody making this mark."),
    form("whole_alphabet", "Glyphic", "Eldrunir, the Whole Alphabet", "main_hand", "staff", "caster", ("gear_epic_staff_of_the_long_count", .8, 1.1, 1.1), {"intellect": 100, "stamina": 42}, {"spell_power": 252, "crit_chance_spell": 44, "haste": 18},
         lambda g: proc("damage_cast", 15, 5, "Your damaging spells have a chance to spell something out: Arcane damage over 5 turns equal to 125% of your spell power, and up to 2 other enemies take 35% of the spell's damage.",
                        dot("spelled_out", "Spelled Out", 5, "arcane", 1.25), splash_damage={"pct": .35, "school": "arcane", "max_targets": 2}),
         "It knows your name, and it's been good enough not to say it out loud."),
    form("torn_page", "Riftblade", "Eldrunir, the Torn Page", "main_hand", "sword_1h", "caster", ("gear_epic_sword_1h_1", .75, 1.2, 1.1), {"intellect": 42, "stamina": 20}, {"spell_power": 92, "crit_chance_spell": 26},
         lambda g: proc("damage_cast", 24, 4, f"Your spell crits have a chance to tear the page: {round(300 * g)} Arcane damage, and you gain {round(34 * g)} Haste Rating and a ward that absorbs 5% of your maximum health for 3 turns.",
                        buff("torn_page", "Between the Lines", 3, haste=round(34 * g)), ward("margin", "The Margin", 3, .05), crit_only=True, damage_flat=round(300 * g), school="arcane"),
         "There's a whole other side to everything. Hold it up to the light and look."),
]
QUESTS = [
    step(ID, 1, "The One You Can't Remember", SF, None, "hakon",
         "You learned your runes in order. Everybody does, there's a tune to it. And there's a place toward the end where the tune's got one beat more than there are runes. You asked about it once. You were told that it's just how the tune goes.\n\nThis stone's got a rune on it. You've looked at it eleven times now, and you've forgotten it eleven times. There's an old dwarf in the Stonefallen who teaches the tune.",
         [talk("clwq_blank_runestone", "Take the stone to Hakon Greywhistle at Kindlewatch Isle, in the Stonefallen")], "You hum it all the way there, and it still doesn't fit.",
         "Give me that. Now, where did you put it? You were holding something. No, you've still got it. What is it?\n\nOh, lad, or lass, I've taught that tune for a hundred and ten years. I've told every child who asked me that the extra beat's for breathing. I believed it. And I've just turned that over in my hand, and I've gone cold right down to my boots. There were twenty-five.\n\nSomebody's taken one out. And they didn't just take it off the stones, they've taken it out of us."),
    step(ID, 2, "The Hole in the Badlands", BS, "hakon", "signy",
         "You can't take a letter out and leave the words alone. There'd be holes. Every word that had it in would have a bit missing.\n\nThere's a digger in the Badlands, Signy Underhill. She wrote to me last month, and I couldn't make head or tail of it, because she'd left gaps. I thought that she'd been drinking. Go by the old wall in Arathi first. It's got more runes on it than anywhere, and I'd like to know how many holes there are.",
         [look(AW, "Read the runes on Thoradin's Wall, in Arathi West", [
             (14, 108, 6, "It's a list of names, from the people who built it. About one in ten's got a gap in it. The stone isn't chipped. It's smooth there, as if there'd never been a letter, but the names on either side have been spaced to leave room."),
             (22, 118, 6, "There's a crack in the wall, and it runs through nine of the gaps, one after another. Whatever that word was, it was holding the wall up.")])],
         "Hum as you go. I don't think that it likes the tune.",
         "Is it holding up, that wall? I ask because mine didn't.\n\nI had a temple here. I'd got it out of the ground, and it was perfect, and there was a rune over the door as long as your arm. I went to bed. In the morning there was no rune, and there was no door, and about an hour later there was no temple. You can go and look. It's a hole.\n\nThey weren't writing about things, those old folk. They were writing the things. I don't know what that letter means, but there's something of it in everything that stays up."),
    step(ID, 3, "The Proofreader", WS, "signy", "hakon",
         "I'll tell you what I saw, though I'll sound daft. That night there was a light on in the dig. And there was this tall, thin fellow with a little brush, going along the wall, and he was tutting. He looked like a schoolmaster. He'd got his sleeves rolled up. He'd brush at the stone, and the rune would come away as if it was dust, and he'd put it in a jar.\n\nHe went north. There's an old circle of stones up by the Muskeg, in the snow. I'd get there before he does. I'd say that you're too late, mind.",
         [look(WS, "Look for the stone circle at the Muskeg, in Winterspring East", [
             (72, 104, 6, "There were nine stones. There are four now, and the other five are only smooth round pebbles, sitting in five big holes. There's a line of small, neat footprints, and a drip of ink."),
             (78, 110, 6, "He's left a slip of paper under a rock. It's a very tidy hand. \"This was superfluous, and I've removed it for clarity. See also: hills, bridges, the word for home. Yours in haste, V.\"")])],
         "If he offers to correct you, run.",
         "The V would be for Vessarin.\n\nHe was a runemaster, the cleverest there's ever been. I only know because he's in the front of my own book. He'd a theory that the world was badly written. It had got too much in it. He thought that if you took out everything that wasn't needed, it'd be perfect.\n\nHe went off to find out what was needed. And I suppose that he's still crossing out."),
    step(ID, 4, "Something to Write With", "Mazthoril", "hakon", "signy",
         "You can't put back a letter that you can't remember. But there's one thing that remembers everything, and that's a dragon.\n\nIt won't tell you. They're like that. But the blues used to write with their own claws, and the oldest of them, Azurmaw, at the very bottom of Mazthoril, wrote down that whole alphabet when it was new. A claw remembers. When all the lair's awake he sharpens them. Bring me one, and if you drag it over a stone it might just write the thing by itself.",
         [boss_down("Azurmaw, Eldest of Mazthoril", "Mazthoril", heroic=True), fetch("clwq_dragons_claw")],
         "Take the big one, on the left.",
         "Give it here, and stand back. I'll use the slate.\n\nIt's gone right across by itself. It's done twenty-four of them, and it's stopped, and it's shaking. It wants to. It knows that there's one more, and it can't.\n\nIt isn't enough to remember, then. Somebody's got to mean it. There's got to be something in the ink."),
    step(ID, 5, "Something Worth Writing", "The Fallen Bluff", "signy", "hakon",
         "I've been thinking about that slip. \"See also: the word for home.\" That's what it was for, wasn't it? It wasn't a sound. It was that thing you put on the end of a word when it's yours.\n\nThere are some tauren up on the Fallen Bluff who've had everything taken off them. There's one that the others call the Mourning Mother. She's got a name written on the inside of her hand, and nobody's been able to get it off her, whatever they did. It must have that letter in it. Set her free, and ask if you can have the ink.",
         [boss_down("The Mourning Mother", "The Fallen Bluff"), fetch("clwq_mothers_ink")],
         "Ask her nicely, and tell her why.",
         "Come and look at it.\n\nI can see it, and I can still see it. Oh, it's such a little thing. It's only two lines and a dot. I had it on my mother's door.\n\nThe staff wrote itself. The minute that the claw touched the ink it ran right up the wood, all twenty-five, and it's called Eldrunir. It means \"the whole of it.\"\n\nHe'll come for it. He can't stand it, you see. It's a mistake, and it's in ink."),
    step(ID, 6, "Superfluous", TH, "hakon", "signy",
         "He's on the Shimmering Flats, on the Crust. It's the emptiest place in the world, and he thinks it's his best work.\n\nHe'll read you out. He'll start a sentence, and it'll take him a few breaths, and there are three marks to a line, and if he gets to the end of it then you'll be crossed out, or something very near to it. So interrupt him. Stun him, silence him, make a noise. He can't abide being interrupted. If he does lose his place he'll start again from the top.\n\nAnd I'd like it if you hummed.",
         [fight("clw_vessarin", "Interrupt Vessarin with your party on the Crust, in the Shimmering Flats")],
         "It's twenty-five, so say it with me.",
         "My hole's gone! It was there when I went to bed, and now it's a temple! There's a door on it. There's a rune on the door!\n\nHakon's had letters from all over. There's a bridge in Loch Modan, and there's a hill that somebody'd been missing. And people keep writing to say that they've remembered what their gran used to call them.\n\nHe's got forty children up at Kindlewatch, and they've been singing it since the morning, with all the beats in. He's cried into his beard until it's stuck together.\n\nThe staff's yours. It'll cut a line, or it'll spell it out, or there's a blade in it for the page. And you know what your own name looks like now. It's got one more letter in it than you thought."),
]
DROPS = {
    "Azurmaw, Eldest of Mazthoril": ("clwq_dragons_claw", "Azurmaw's Writing Claw", "It's worn down on one side, the way that a pen gets.", 1.0, "cb_jadefire_horn"),
    "The Mourning Mother": ("clwq_mothers_ink", "Ink From a Mother's Hand", "It's only a smear. It won't come off your fingers, and you find that you don't mind.", 1.0, "cb_vial_dust"),
}
CREATURES = {
    "Vessarin the Editor": ("humanoid_caster", 61, 2.3, "archmage_robed", "boss", "arcane", ["A Line Straight Through You", "See Also", "A Little Soft Brush"], "Removed for Clarity"),
}
TUNE = {"Vessarin the Editor": (2.6, 2.4)}
FIGHTS = [
    dict(id="clw_vessarin", zone=TH, at=(58, 28), radius=6, level=60, trial="ritual", school="arcane", where="the Crust", tune={"health": 2.5, "damage": 5.0}, waves=[["Vessarin the Editor"]],
         intro="He's standing in the middle of all that white with his sleeves rolled up. He looks at each of you in turn, and he sighs. \"There are too many of you,\" he says at last. \"I think that the sense would be perfectly clear with none.\"",
         won="He's lost his place. He goes back to the top, and there's a tune in the way, and he can't get past it. \"But what's it for?\" he asks you. His own name's got the rune in it. You write it out for him, and he looks at it, and he goes out like a lamp.",
         trial_words={"title": "He's reading you out", "verse": "Reads It Aloud", "verse_done": "He gets to the end of the line, and he draws his brush straight through all of you!", "verse_stopped": "Somebody interrupts him! \"Do you mind?\" he snaps, and he's lost his place!", "hurt": "There's a blot on his sleeve, and he can't stop looking at it.",
                      "ends": "He's got to the last line, and he turns the page. There isn't anything on the other side of it!", "rage_name": "Final Draft"}),
]
