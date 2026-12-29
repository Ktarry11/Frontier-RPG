"""The Starcaller's: Lunareth. The two halves of a moon that had an argument, and the girl who used to be the third person in it."""
from tools.class_weapon_chains import boss_down, buff, curse, fetch, fight, form, hot, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "starcaller", "Starcaller", "The Quarrel of the Moon"
AE, MG, TC, FE, NF = "Ashenvale East", "Moonglade", "The Twin Colossals", "Fenris Isle", "The Fading Firmament"
START = {"item_id": "clwq_moon_sliver", "name": "Sliver of Moon", "icon": "cb_crystal_dust",
         "description": "It's as thin as a fingernail, and it shines. Tonight the moon's got a little nick out of the edge."}
PEOPLE = [
    who("ilyana_dew", "Keeper Thessaly Dewmantle", MG, 150, 74, "night_elf", "female", "night_elf/night_elf_8", "Lower your voice, please. She can hear us. Both of her can."),
    who("orrel", "Orrel Fenwick", FE, 66, 24, "human", "male", "human/male/earth_m20", "Is it full tonight? You'd better come in, then. You'd better come in quickly."),
]
FORMS = [
    form("full_moon", "Moon Guard", "Lunareth, the Full Moon", "main_hand", "mace_1h", "tank", ("gear_epic_mace_1h_2", .58, .6, 1.2), {"strength": 34, "stamina": 62}, {"defense_rating": 38, "block_value": 52},
         lambda g: proc("block", 34, 5, f"When you block, the Full Moon has a chance to rise: you gain {round(900 * g)} armor and {round(60 * g)} Stamina for 3 turns, and the attacker deals 8% less damage.",
                        buff("full_moon", "The Full Moon", 3, armor=round(900 * g), stamina=round(60 * g)), curse("moonblind", "Moonblind", 3, damage_dealt_pct=-8)),
         "It's a very big shield, if you think about it. It's just a long way up."),
    form("new_moon", "Moon Priest", "Lunareth, the New Moon", "main_hand", "mace_1h", "healer", ("gear_epic_mace_1h_2", .64, .5, 1.0), {"intellect": 42, "spirit": 24, "stamina": 18}, {"healing_power": 138},
         lambda g: proc("heal_cast", 16, 4, "Your heals have a chance to bring the New Moon: a ward absorbs 7% of the ally's maximum health for 3 turns, and they're healed over 4 turns for 85% of your healing power.",
                        ward("new_moon", "The New Moon", 3, .07, healed=True), hot("new_moon_mend", "Moon's Mending", 4, .85)),
         "You can't see it tonight. It's there, though. It's always there."),
    form("falling_sky", "Sentinel", "Lunareth, the Falling Sky", "main_hand", "staff", "caster", ("gear_epic_staff_2", .65, .8, 1.2), {"intellect": 104, "stamina": 44}, {"spell_power": 248, "crit_chance_spell": 42, "haste": 18},
         lambda g: proc("damage_cast", 16, 5, f"Your damaging spells have a chance to bring down the sky: {round(280 * g)} Arcane damage to your target, and up to 3 other enemies take 45% of the spell's damage.",
                        damage_flat=round(280 * g), school="arcane", splash_damage={"pct": .45, "school": "arcane", "max_targets": 3}),
         "There are a great many stars. Nobody's going to miss a few."),
    form("crescent", "Warden", "Lunareth, the Crescent", "two_hand", "mace_2h", "melee_dps", ("gear_epic_mace_2h_3", .6, .7, 1.2), {"strength": 152, "stamina": 66}, {"crit_chance_physical": 72, "hit_rating": 42},
         lambda g: proc("crit", 21, 4, f"Your critical strikes have a chance to swing the Crescent: {round(360 * g)} Arcane damage, and you gain {round(90 * g)} Strength for 3 turns.",
                        buff("crescent", "The Crescent", 3, strength=round(90 * g)), damage_flat=round(360 * g), school="arcane"),
         "She's got a sharp side. Everybody writes poems about the other one."),
]
QUESTS = [
    step(ID, 1, "A Nick Out of the Edge", MG, None, "ilyana_dew",
         "You held it up, and you closed one eye, and it fits. There's a bit missing from the edge of the moon, and you've got it between your finger and thumb.\n\nA moon doesn't just chip. Moonglade ought to know about this. They've kept a pool there for ten thousand years that's never had a wrong reflection in it.",
         [talk("clwq_moon_sliver", "Take the sliver to the keeper of the Great Moonwell, in Moonglade")], "It gets lighter in your hand as you go.",
         "Come and look at the water. Don't touch it.\n\nThere are two of them. Do you see? There's the bright one, on that side, and there's the dark one behind her. They ought to be back to back. They've been back to back forever. And they've turned around. They're face to face.\n\nThere's an old song about it. The bright half does the shining, and the dark half does the remembering, and there's somebody who stands in between and passes the messages, because they don't get on. There's always been a girl who does it. Hers was called Lunareth. She hasn't come to the water for nine nights."),
    step(ID, 2, "The Go-Between", TC, "ilyana_dew", "orrel",
         "She'd have gone from here to the Dream Bough, in Feralas, where you can see both sides at once. After that I don't know, but I'd start there.\n\nAnd there's a man who might help. He's on Fenris Isle, and it's the worst place in the world on a full moon, and he's never left. Nobody watches the moon like Orrel Fenwick. He's got to.",
         [look(TC, "Look for Lunareth at the Dream Bough, in the Twin Colossals", [
             (130, 22, 6, "There are two beds of moss here, a silver one and a black one, and a little stool between them. The stool's been knocked over. The girl who sat here's bitten all her nails."),
             (124, 28, 6, "She's scratched something on the bark, over and over. \"She says you're cold. She says you're vain. She says that you never look at her. She says that you never stop. I can't, I can't, I can't. Tell her yourself.\"")])],
         "Look at them both when you talk to them. It's only fair.",
         "You're the first one who's ever come at this time of the month. Sit there, by the door, on the outside of the chain.\n\nI've been watching it. It's been full for nine nights. Do you know what that's like, for the likes of me? There are sixty of us on this island. It's meant to be one night in the month, and you grit your teeth.\n\nShe came by here, that girl, and she was running. She'd a staff with her. She threw it in the lake, and she put her hands over her ears, and she said, \"Let them shout at each other, then.\" And then they did."),
    step(ID, 3, "What They Said", AE, "orrel", "ilyana_dew",
         "They came down. I saw it. There were two lights, a white one and one that wasn't a light at all, and they came down a mile apart, in the east of Ashenvale. They're looking for her. They want to tell her that it's the other one's fault.\n\nI'd go and see what they've done. And if you find that lass, would you tell her there's a man on an island who knows what it's like to be two things at once, and it can be lived with?",
         [look(AE, "Look for where the two lights came down, by Raynewood Retreat and Twilight Barrow, in Ashenvale East", [
             (18, 132, 6, "It's as bright as noon here, and it's the middle of the night. All the flowers have opened, and they can't shut, and they're dying of it. Somebody's voice is still hanging in the air. \"She never says anything. She just stands there behind me and thinks it.\""),
             (166, 88, 6, "You can't see your hand. The owls are sitting in rows on the ground with their eyes open. There's another voice, a low one. \"Ten thousand years, and she's never turned around to see if I was there.\"")])],
         "I'll be all right. I've got the chain.",
         "They're both right. That's always the trouble with a quarrel, isn't it?\n\nThey don't hate each other. Nobody ever shouted like that at somebody they didn't love. But if they go on, one of them's going to win. And I don't know what happens to the tide when there's only half of a moon.\n\nThey'll have to be got into the same place, and they'll have to be made to listen, both at the same time. You'll need what the girl had."),
    step(ID, 4, "Something That Reflects", "The Empty Glade", "ilyana_dew", "orrel",
         "Orrel's fished the staff out of the lake, bless him. But the glass is gone from the top. It was a mirror, two-sided, so that they could each see how they looked to the other.\n\nThere's a place under this one, the Empty Glade. You'll have heard of it. There's a thing down there that's called the Moon's Dream of Itself, and it's what she sees when she shuts her eyes. When the glade's deepest asleep, it's got both faces. Bring me one flake of it.",
         [boss_down("The Moon's Dream of Itself", "The Empty Glade", heroic=True), fetch("clwq_two_sided_glass")],
         "Don't look into it for too long. You might not like how you look from there.",
         "I had a go with it. I hope you don't mind.\n\nI looked in the one side, and there I was. And I turned it over, and there he was, with his teeth. And he looked every bit as frightened of me.\n\nI've been chaining up the poor beggar for twenty years. I went and said sorry. I felt a fool. But it's the tenth night, and I've not needed the chain."),
    step(ID, 5, "A Voice That Carries", "The Sunless Call", "orrel", "ilyana_dew",
         "They won't hear you. They're both talking. You need something that'd make a tide stop and listen.\n\nThere's a singing thing in the Sunless Call, isn't there, the Chorus of Nine? The sailors tell about it. Nine voices, and there's never been two of them out of step. I'd like to know how they manage it. If you could get the note that they start on, she could put it in the staff.",
         [boss_down("The Chorus of Nine", "The Sunless Call"), fetch("clwq_first_note")],
         "Take some wax for your ears. I've got plenty.",
         "Put it in the water first, so that it's clean.\n\nI've sent word up. I said that each of them had asked to say sorry to the other. It's not true, but it's not all that far off.\n\nThey'll meet up at the top of the World Tree, in the Fading Firmament, where the sky's thin. They've both said that they're going to be early, so as to be there first."),
    step(ID, 6, "Face to Face", NF, "ilyana_dew", "orrel",
         "Listen, because this matters. You mustn't let either one of them win. If one's a lot worse hurt than the other, she'll see it, and she'll go wild. Keep them even. And when one goes down, you've got to have the other down as well, and soon, or she'll be dragged straight back up by the hair.\n\nI know, it's a dreadful thing, hitting the moon. Think of it as a very loud way to change the subject.",
         [fight("clw_quarrel", "Settle the Quarrel of the Moon with your party at the Last Green, in the Fading Firmament")],
         "Hold the glass up. Let them both see.",
         "It's properly dark! I'd forgotten about the stars.\n\nShe came, you know, that girl. She'd been on the mainland, asleep in a barn. She'd slept for ten days. I gave her some soup, and I told her what you did. She cried a bit. She asked who was going to carry the messages now, and I said, well, nobody. They've turned back to back again, but they're holding hands. You can see it, if you know where to look. There's just that thin bright line.\n\nShe doesn't want the staff. She said it's named after her, and I ought to give it to somebody who'd make a better job of it. She's going to learn to swim.\n\nSo there you are, that's Lunareth. It's got a full side, and a dark one, and a sharp one, and there's a bit of falling sky. Come by any time. It doesn't matter what night it is."),
]
DROPS = {
    "The Moon's Dream of Itself": ("clwq_two_sided_glass", "Two-Sided Glass", "You look very tired in one side, and the other side's waving.", 1.0, "cb_vent_glass"),
    "The Chorus of Nine": ("clwq_first_note", "The Note They Start On", "It's in a bottle. If you put your ear to it, everything goes quiet for a while.", 1.0, "cb_highborne_silver"),
}
CREATURES = {
    "The Bright Half": ("demon_caster", 61, 2.0, "md_boss_moondream", "boss", "holy", ["Does All the Shining", "Too Much Noon", "Never Turns Around"], "Look at Me"),
    "The Dark Half": ("demon_caster", 61, 2.0, "md_boss_other_moon", "boss", "shadow", ["Does All the Remembering", "Thinks It at You", "The Tide Goes Out"], "Ten Thousand Years Behind You"),
}
TUNE = {"The Bright Half": (1.5, 1.9), "The Dark Half": (1.5, 1.9)}
FIGHTS = [
    dict(id="clw_quarrel", zone=NF, at=(16, 26), radius=6, level=60, trial="twins", where="the Last Green", tune={"health": 2.5, "damage": 5.6}, waves=[["The Bright Half"]], twin="The Dark Half",
         intro="One of them's too bright to look at, and the other you can only see because there aren't any stars there. Neither of them will look at the other. \"Oh, so she sent somebody,\" they say, at exactly the same moment.",
         won="You hold up the glass between them. Each of them sees how she looks from the other side. It's a long while before anybody speaks. \"I didn't know that you were cold,\" says the bright one.",
         trial_words={"title": "Who's getting the worst of it", "left": "The dark one", "even": "Even", "right": "The bright one", "apart_name": "Always Me", "apart": "{who} sees that she's losing, and she isn't having it!",
                      "down": "{who} falls down on the grass. Quickly, before the other one gets the last word!", "back": "\"I hadn't finished!\" shouts the other, and she drags {who} back up by the hair!"}),
]
