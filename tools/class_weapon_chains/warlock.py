"""The Warlock's: Zhul'gorath. A demon who ate his own contract, and the woman who signed it so that a town didn't have to."""
from tools.class_weapon_chains import boss_down, buff, curse, dot, fetch, fight, form, hot, kill, look, proc, step, talk, ward, who

ID, CLASS, TITLE = "warlock", "Warlock", "The Small Print"
SF, DS, EB, TS, UC = "South Felwood", "Desolace South", "Central Azshara", "The Scorch", "Western Tirisfal"
START = {"item_id": "clwq_bitten_contract", "name": "Contract With a Bite Out of It", "icon": "cb_cinder_script",
         "description": "It's written on skin, and it's in very good order, apart from the place where the name should be. That's been bitten off."}
PEOPLE = [
    who("harrow", "Notary Harrowgate", UC, 90, 82, "undead", "male", "forsaken/forsaken_m17", "Have you got an appointment? No, nobody ever has. Sit down, and don't touch the seal."),
    who("vessik", "Vessik", DS, 64, 131, "goblin", "male", "goblin/goblin_10", "I know what you're thinking. I'm not an imp. I'm just short, and I've been set on fire."),
]
FORMS = [
    form("withering_word", "Affliction", "Zhul'gorath, the Withering Word", "main_hand", "staff", "caster", ("gear_epic_staff_2", .8, 1.2, .9), {"intellect": 98, "stamina": 50}, {"spell_power": 254, "haste": 30, "hit_rating": 20},
         lambda g: proc("damage_cast", 14, 5, "Your damaging spells have a chance to speak the Withering Word: Shadow damage over 6 turns equal to 140% of your spell power, and the target deals 6% less damage while it lasts.",
                        dot("withering_word", "The Withering Word", 6, "shadow", 1.4), curse("withered", "Withered", 6, damage_dealt_pct=-6)),
         "It's only one word, and nobody's ever asked to hear it twice."),
    form("chained_throne", "Demonology", "Zhul'gorath, the Chained Throne", "main_hand", "staff", "caster", ("gear_epic_staff_2", .33, 1.2, .95), {"intellect": 96, "stamina": 62}, {"spell_power": 246, "crit_chance_spell": 36},
         lambda g: proc("damage_cast", 15, 6, f"Your damaging spells have a chance to rattle the chains: you gain {round(90 * g)} spell power and a ward that absorbs 6% of your maximum health for 4 turns, and 3% of your mana comes back.",
                        buff("chained_throne", "The Chained Throne", 4, spell_power=round(90 * g)), ward("chained_ward", "Held by the Chain", 4, .06), grant_resource={"resource": "mana", "pct_max": .03}),
         "He was a king down there. You can hear him sit up straight when company comes."),
    form("burning_sky", "Destruction", "Zhul'gorath, the Burning Sky", "main_hand", "staff", "caster", ("gear_epic_staff_2", .03, 1.3, 1.1), {"intellect": 94, "stamina": 44}, {"spell_power": 250, "crit_chance_spell": 60},
         lambda g: proc("damage_cast", 14, 5, f"Your damaging spells have a chance to open the Burning Sky: {round(330 * g)} Fire damage, and 3 other enemies take 40% of the spell's damage.",
                        damage_flat=round(330 * g), school="fire", splash_damage={"pct": .4, "school": "fire", "max_targets": 3}),
         "There's a little window in the top, and it's always sunset on the other side."),
]
QUESTS = [
    step(ID, 1, "The Party of the First Part", UC, None, "harrow",
         "It's a demon's contract, and you've read enough of them to know a good one. It's watertight, and it's practically art. But somebody's taken a bite out of the signature, and the tooth marks belong to the demon.\n\nNo demon eats his own contract. It'd be like sawing off the branch that he's sitting on. There's a stamp from a notary in Tirisfal on the back.",
         [talk("clwq_bitten_contract", "Take the contract to Notary Harrowgate at Cold Hearth Manor, in Western Tirisfal")], "You fold it with the teeth on the inside.",
         "Where did you obtain this? It's one of mine. I witnessed it.\n\nThe demon's name was Zhul'gorath. He came to a town called Ashenmoor, and he asked for all of it. There were nine hundred people. A warlock named Ysanne Tarrow was living there, and nobody could stand her. She walked out to the gate in her slippers and she said, \"Take me, and I'll make it worth your while.\"\n\nI wrote it down. She read every clause of it. She was the only client I ever had who found the small print before I'd shown it to her. She made one change, and she signed."),
    step(ID, 2, "One Small Change", SF, "harrow", "harrow",
         "I shan't tell you what the change was. It's confidential, and, besides, somebody's bitten it off. But the demon found it eventually, and by the look of that he was extremely upset.\n\nA contract's always made in three copies. This was his. Hers will be with her. The third was lodged with the Shadow Council in Jaedenar, down in Felwood, and they'll have hidden it in the ruins to the south, where they thought nobody would look for paperwork.",
         [look(SF, "Search the Ruins of Constellas and Shatter Scar Vale for the third copy, in South Felwood", [
             (39, 100, 6, "There's a filing cabinet in the ruins, made out of a felguard. It opens when you give it the right change. The drawer for T's been forced, and there are bite marks on that as well."),
             (72, 55, 6, "Something's been eating here, and it's been eating demons. There are forty of them, and there's nothing left but the horns. On the biggest pair somebody's hung a scrap of skin with one line on it. \"...and shall NOT be released until he is FULL.\"")])],
         "Do get a receipt.",
         "Until he's full. Oh, that's magnificent! Oh, the clever, clever woman.\n\nHe'd have taken it for flattery. He's to serve her until he's full, and he's a demon of hunger. He can't ever be full. She tied him to her forever with his own stomach.\n\nAnd he's just worked out that if he eats the contract, and the council, and everybody who's ever heard of it, he might get there."),
    step(ID, 3, "The Apprentice", DS, "harrow", "vessik",
         "Ysanne had an assistant. He was a goblin, called Vessik, and he invoiced me for the slippers. If anybody knows where she went with that creature on the end of her chain, it'll be him.\n\nHe moved to Badwater, in the south of Desolace. He told me that he wanted to live somewhere nothing could possibly get worse. Mind the Coven on your way through. They'll be hungry too, if he's been at their larder.",
         [look(DS, "Find Vessik near Badwater Camp, in Desolace South", [
             (70, 122, 6, "There's a ring of salt around the camp, and it's been done properly, and a sign that says NO DEMONS, NO WARLOCKS, NO EXCEPTIONS. Under that somebody's added, in smaller letters, \"except her\".")]), kill("Coven Felguard", 8, DS)],
         "Kindly remind him that he still hasn't paid for the slippers.",
         "I can't pay for them! She was wearing them!\n\nI'll tell you what she did. She took him home. She lived with that thing for thirty years, and she made him carry the shopping, and she taught him to say thank you. Every night he'd ask if he could eat somebody, and she'd say, \"Are you full?\" He'd say no. And she'd say, \"Then you're still working for me, aren't you?\"\n\nShe died in the spring. She was eighty-one, and it was only her heart. I was holding her hand. And he was standing at the end of the bed, and he started to smile."),
    step(ID, 4, "Her Copy", "Scholomance", "vessik", "vessik",
         "She's got the last copy. It's in the staff, it's rolled up inside. She called it after him, for a joke. If you've got her copy then you've got his leash, and he'll have to come when he's told.\n\nBut they dug her up. They wanted her for the school. Darkmaster Gandling's got that staff in his study at Scholomance, and he hasn't got the first idea what's in it. He'll be teaching when the place is full, and he brings it to class to point at things.",
         [boss_down("Darkmaster Gandling", "Scholomance", "scholomance", heroic=True), fetch("clwq_ysannes_staff")],
         "She'd hate it in there. She couldn't abide a bad teacher.",
         "That one's hers. She used to bang it on the floor when I forgot the milk.\n\nIt's still in there! I can feel it rustling. The seal's gone, though. You'd have to sign it again, and you can't just use ink."),
    step(ID, 5, "Signed in Something That Burns", "The Underforge of the First House", "vessik", "vessik",
         "It's got to be signed in something that's as hungry as he is. She used her own temper. I'm not joking, it came out red.\n\nThere's a crucible down in the Underforge that's come alive. It's called Calyx, and it eats metal, and it's never stopped to ask what sort. If you got a cupful of what's inside of that, then you could sign the sky with it.".replace("never once stopped", "never stopped"),
         [boss_down("Calyx, the Living Crucible", "The Underforge of the First House"), fetch("clwq_hungry_ink")],
         "Don't get it on your sleeves. You won't have sleeves.",
         "Now, here's the line, and here's the pen. Read it all first. She'd haunt me if I let you sign something that you hadn't read.\n\nYou've read all of it? Then sign it.\n\nThere, did you hear that? Somewhere out there he's just dropped his fork."),
    step(ID, 6, "Feed Him a Dragon Eater", TS, "vessik", "harrow",
         "He's in the Scorch, in the bone fields. He's been eating dragons. He's nearly big enough that it might work, and if he ever says that he's full, and he means it, then he's nobody's, and he'll start with that town.\n\nHe keeps his dinner next to him while he fights. Every few turns he'll pick up whichever of them's closest to dead, and swallow it, and he'll be bigger and he'll be stronger. So don't leave him anything on the plate. Kill what he's brought, all of it, before he can reach for it. If there's nothing there then he'll bite himself. She taught me that.\n\nTake your friends. Tell them not to look delicious.",
         [fight("clw_the_hungry_one", "Defeat Zhul'gorath with your party at the Bone Field, in the Scorch")],
         "When he's down, ask him. You know what to ask him.",
         "Did you ask him? What did he say?\n\nHe said no. Of course he did. And so he's in the staff, where he belongs, and I've entered it in the register. \"Bound until full.\" I've allowed for a thousand years, and I've left space underneath.\n\nVessik's written to me. He says that he went to Ashenmoor last week. It's a nice little place, and they've got a school, and there's a statue in the square. Nobody there knows who she is. It's just an old woman, in slippers, looking annoyed.\n\nThe staff's yours. He'll wither things for you, or he'll sulk on his throne and lend you his strength, or he'll set fire to the sky. If he asks if he can eat somebody, you know what to say."),
]
DROPS = {
    "Darkmaster Gandling": ("clwq_ysannes_staff", "Ysanne's Staff", "Something inside of it's rustling, like a letter being read by somebody who disagrees with it.", 1.0, "cb_brass_tube"),
    "Calyx, the Living Crucible": ("clwq_hungry_ink", "Cup of Hungry Ink", "It's already eaten the first cup.", 1.0, "cb_sealed_jar"),
}
CREATURES = {
    "Zhul'gorath the Unfilled": ("elemental_bruiser", 61, 2.4, "fw_boss_doom_lord", "boss", "shadow", ["Licks the Plate", "Gnawing Pit", "Second Helping"], "Gone in a Single Gulp"),
    "Half-Eaten Imp": ("demon_caster", 60, 1.0, "fw_imp", "caster", "fire", ["Panicked Firebolt", "Not Me, Him", "Hides Behind the Salt"], None),
    "Half-Eaten Felguard": ("humanoid_warrior", 60, 1.1, "fw_felguard", "warrior", "physical", ["Axe With a Bite Out of It", "One-Armed Swing", "Too Proud to Run"], None),
}
TUNE = {"Zhul'gorath the Unfilled": (2.8, 1.8)}
FIGHTS = [
    dict(id="clw_the_hungry_one", zone=TS, at=(105, 145), radius=6, level=60, trial="feast", where="the Bone Field", tune={"health": 2.2, "damage": 4.8}, waves=[["Zhul'gorath the Unfilled"]], plates=["Half-Eaten Imp", "Half-Eaten Felguard"],
         intro="He's sitting among the ribs of something enormous with a napkin tucked into his armor. He sees the staff, and he stops chewing. \"Oh, no,\" says Zhul'gorath. \"She's dead, and I checked.\"",
         won="You ask him if he's full. He looks at the bones, and he looks at you, and his lip starts to shake. \"No,\" says the demon, in a very small voice, and the staff opens like a cupboard, and he goes inside.",
         trial_words={"title": "Until his next mouthful", "eats": "Zhul'gorath picks up {who} by the leg, and swallows! He's bigger than he was!", "hungry": "He reaches for his plate, and there's nothing on it. He bites his own arm, and howls!", "rage_name": "Better Fed"}),
]
