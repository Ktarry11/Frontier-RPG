#!/usr/bin/env python3
"""The homebrew towns' own factions, all off one table: who they are, their quartermaster's shelf, their kills, their tabard. Idempotent.

    PYTHONPATH=. python3 tools/build_town_factions.py            # every faction below
    PYTHONPATH=. python3 tools/build_town_factions.py <id> ...

Kyle, 25 Dec 2026: "Don't forget you can build new factions too." Until then every quest in the homebrew zones paid Orgrimmar. The shelf is the usual one (tools/build_moonglade.shelves): a supply at Friendly, a
neck piece and a pattern at Honored, six blues and a pattern at Revered, three epics, two recipes and a mount at Exalted, and a tabard. A quest pays by its giver (FACTIONS and DEFAULT_FACTION in the zone's
data module), so build this first and then the zone's quests. The mount and the title are rows in tools/build_collection.py, the enchants in tools/faction_enchants.py, the banner in world/town/catalog.py.
The quartermaster is the town's own shopkeeper, who's a vendor already and gives no quests.
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import build_feathermoon_sentinels as SEN  # noqa: E402
import build_moonglade as BM  # noqa: E402


def supply(cid, name, desc, level, cat, stats, sell=60):
    return ("elixirs", {"consumable_id": cid, "name": name, "consumable_type": "elixir", "description": desc, "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": level,
                        "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": level * 160, "sell_price": sell, "buff_category": cat, "stat_bonuses": stats})


ROWS = {
    # ================================================================ the Hinterlands
    "the_revantusk": dict(
        qm="hin_shop", colours=((24, 104, 112), (236, 220, 180)),
        record=dict(
            name="The Revantusk", description="Trolls who walked down off Jintha'Alor in the night with their boats on their heads, four generations ago, and have lived on the beach at the bottom of it ever since.",
            home_zone="hinterlands_east", home_name="Revantusk, on the Hinterlands' shore",
            leader=dict(title="Elder", name="Torntusk", npc_id="hin_elder", location="Revantusk, Hinterlands East", line="We're the ones who came down. If you've got sand in your boots, then you're one of us, near enough."),
            _lore_note="Kyle, 25 Dec 2026: 'Don't forget you can build new factions too.' docs/hinterlands_brief.md.",
            lore=["There's a mountain in the Hinterlands with a city going up the side of it, and all of the trolls who live up there are looking at the top. There were nineteen who looked down instead. They saw the sea. One night, when the drums were loud enough to cover it, they put their boats on their heads and they walked down to have a closer look.",
                  "That was four generations ago, and there's a village now. It's got an inn and a smith and a cook, and there's a jetty that's been mended so often that nobody's sure which bit is the first one. They fish, and they mend nets, and they grow beans in the sand, which everybody will tell you can't be done.",
                  "They haven't got any priests. Jin'zaro keeps the beat, and Zuka's got her jars, and Mishta sits on the cliff path and looks at people's hands. If you ask any of them who's in charge then they'll point at somebody else. It's usually the Elder, and he'll point at the soup.",
                  "They're friendly with the Horde, because Grom'gol buys their fish. They don't fly a flag. Somebody did make them one, and it was a good thick bit of cloth, and it's on the inn's second bed."],
            lore_revered=["When the nineteen went, a few people stayed behind so that somebody would be there in the morning to say that they'd gone fishing. It got them a day's start. The Revantusk know every one of those names. They say them when they push a new boat out, one for each oar.",
                          "Smith Vol'taro used to make chisels, up on the third landing. He was good at it and he was proud of it, and he never asked what they were for. He came down with the rest of them, and he's asked everybody what they want a thing for ever since. He once took a whole afternoon over a spoon.",
                          "They've still got cousins up there. On a quiet night they can hear them, and they're a little bit off the beat. Nobody in the village has ever thrown a stone back up that path. There are some who'd like to, and the Elder's told them that they'd only be throwing it at their aunt.",
                          "Their boats have eyes painted on them, so that they can see where they're going. The very first boat that came down that hill is upside down behind the inn. It leaks, and it's no use for anything, and somebody paints its eyes again every spring."],
            lore_exalted=["The oldest net in the village has got nineteen knots in it that don't do anything. A net-maker will tell you that they're a mistake. Every child in Revantusk gets shown them once, and is told which one's theirs, and which one belongs to somebody who didn't come.",
                          "The Vilebranch used to send people down to the beach to fetch them home. It'd be one every year or so, and he'd come with an axe and a speech. The Revantusk would give him some soup, and ask how his mother was. There are eleven families in the village who started that way.",
                          "The Elder has never told anybody that he counts the steps. He does it every morning before it's properly light, and he goes in and has his breakfast, and he doesn't say what he got to. His wife knows. She's been counting them too, and she thought that he didn't know.",
                          "They don't give out medals. If they've decided that you're one of them, then somebody will hand you the end of a net one morning, and go on talking about something else, and it'll be an hour before you notice that you've been mending it."],
            quest_rep=dict(default=200, boss=250, capstones={}, zones=[], _comment="Per quest, paid by giver (tools/hinterlands_data.py)."),
            dungeon_rep=dict(per_boss=75, dungeons=["Jintha'Alor", "The Stair Under the Stair"], _comment="A boss kill on the stair, and under it, pays 75."),
            kill_rep=dict(_comment=["The Vilebranch who'd have them back. 10 a kill, to the standing named."], creatures={"Vilebranch Scout": [10, "honored"], "Vilebranch Headhunter": [10, "honored"], "Vilebranch Soul-Drummer": [10, "revered"], "Vilebranch Kennel Dog": [10, "revered"]})),
        honored=[("rvt_boat_eye_pendant", "Boat-Eye Pendant", "neck", "armor", None, "skirmisher", 34, "It's a round of driftwood with an eye painted on it, so that you can see where you're going.")],
        revered=[("rvt_net_menders_gloves", "Net-Mender's Gloves", "hands", "armor", "cloth", "mender", 48, "The fingertips are cut off, and the palms are as tough as a sail. You could mend anything in these."),
                 ("rvt_cliff_path_boots", "Cliff-Path Boots", "feet", "armor", "leather", "assassin", 50, "They've got rope soles. You can come down a cliff in the dark in them, with a boat on your head."),
                 ("rvt_snapjaw_shell_breastplate", "Snapjaw-Shell Breastplate", "chest", "armor", "plate", "bulwark", 58, "It's one enormous shell, and Marrok's put hinges on it. The turtle was very old, and he'd had a good life."),
                 ("rvt_low_tide_hauberk", "Low-Tide Hauberk", "chest", "armor", "mail", "wildheart", 56, "Each of the links has been a fish hook. It never quite stops smelling of the sea, and you'll stop minding."),
                 ("rvt_off_the_beat_girdle", "Girdle of the Kept Beat", "waist", "armor", "plate", "strength_haste", 50, "There's a small flat drum let into the buckle. If you ever lose count of yourself, then you tap it."),
                 ("rvt_beanfield_leggings", "Leggings From the Bean Rows", "legs", "armor", "cloth", "traveller", 52, "They're green at the knee, and it won't wash out. Whoever wore these spent a lot of time kneeling down, and none of it was praying.")],
        exalted=[("rvt_nineteenth_oar", "The Nineteenth Oar", "main_hand", "weapon", "mace_2h", "bear_weapon", 300, "Eighteen of them were left on the beach. One was carried back up the hill by somebody who'd changed her mind, and it was put down very quietly outside a door."),
                 ("rvt_harpoon_that_asks", "Vol'taro's Last Question", "main_hand", "weapon", "polearm", "trailblazer", 310, "He asked what it was for. You told him, and he thought about it for a day, and then he went and lit the forge."),
                 ("rvt_first_boats_plank", "Plank of the First Boat", "off_hand", "weapon", "tome", "spirit_healer", 290, "It's off the one that's upside down behind the inn. They've left the eye on it, and it's been painted this spring.")],
        exalted_recipes=[("rep_rvt_driftglass_band", "jewelcrafting", "Driftglass Signet of the Shore", "ring", "armor", None, "haste_caster", "The sea does most of the work. You've only got to know when to take it out.", "gear_epic_rvt_driftglass"),
                         ("rep_rvt_snapjaw_legguards", "leatherworking", "Snapjaw Legguards", "legs", "armor", "leather", "bear", "You soak it for a week, and you hit it with a rock, and then you ask it nicely. The last bit's the pattern.", "gear_epic_rvt_snapjaw_legs")],
        patterns=[("rep_rvt_sailcloth_wraps", "tailoring", "Sailcloth Wraps", "wrist", "armor", "cloth", "precise_caster", "It's cut from a sail that's got no wind to be in. It's been folded for three years and there isn't a crease on it.", "gear_epic_wrist_cloth_1", "honored"),
                  ("rep_rvt_hook_link_spaulders", "blacksmithing", "Hook-Link Spaulders", "shoulder", "armor", "mail", "mail_caster", "Vol'taro makes three hundred hooks a week. These are the ones that came out bent.", "gear_epic_shoulder_mail_1", "revered")],
        supply=supply("rvt_big_othas_stock", "Big Otha's Stock", "It's fish stew that's been boiled right down to a spoonful, and there's some turtle in it. +18 Stamina and +6 Health per 5 seconds for 30 minutes. Guardian elixir: one at a time.", 45, "guardian", {"stamina": 18, "hp5": 6}),
        supplies=["flask_mending"], icons={}),
    # ================================================================ Dustwallow
    "the_long_table": dict(
        qm="dwm_shop", colours=((116, 34, 44), (238, 232, 214)),
        record=dict(
            name="The Long Table", description="The ogres of Brackenwall Village, who found a book of table manners on a barrel and have been doing their best with it.",
            home_zone="brackenwall_village", home_name="Brackenwall Village, in Dustwallow Marsh",
            leader=dict(title="Chief", name="Morok Twice-Washed", npc_id="dwm_chief", location="The long hut, Brackenwall Village", line="There's a chair for you. It's got a cushion on it. Morok sat on the cushion first, to see if it was all right."),
            _lore_note="Kyle, 25 Dec 2026: 'Don't forget you can build new factions too.' docs/dustwallow_brief.md.",
            lore=["Brackenwall was a village that you went around. It had a gate with an ogre on it who shouted 'WHO' at people, and then he'd hit them, whatever they said. Then a barrel came in on the tide, and there was a book on it. It's called 'The Young Officer at Table'.",
                  "Professor Dunt could read a bit. He read it out loud on the first night, and nobody hit anybody for an hour, because they all wanted to know how it ended. It ends with cheese. They've been trying to do what it says for three years, and they've worn out two copies that Dunt made by hand.",
                  "It isn't a joke to them. There's a long table in the big hut, and there are rules about it. You wash first. You ask who's hungry, and you serve them before you serve yourself. You don't put anybody on the menu if you've been introduced. When it's all been eaten, everybody helps to clear.",
                  "The Horde's sent them an envoy to ask for forty clubs. The Longshore folk have sent them a jar of pickles. The ogres have put the two of them next to each other at dinner, and they've been watching to see which one passes the salt."],
            lore_revered=["Chief Morok beat every ogre in the swamp to be chief. Then he read page four, which is about apologizing. He's been going around them one at a time. He's done more than half, and two of them hit him, and he said thank you to both.",
                          "Bim and Bom have got two heads and one waistcoat, and they've read that you should let the other fellow go first. They once stood in a doorway from breakfast until it was dark. Somebody's cut the door wider for them now, and they say that it isn't the same.",
                          "Old Mother Quagg says that the book didn't change anybody. She says that they'd all been wanting to be asked how they were for years, and hadn't known that you were allowed to. The book only gave them permission. She says that's what most books are for.",
                          "There's a page that's missing. It's twenty-six, and it's in the index as 'Conversation, how to end'. It explains a great deal about dinner at Brackenwall, which usually goes on until everybody's asleep."],
            lore_exalted=["Dunt has a secret, and he told it to Hum, and Hum told it to the gate. There's a name written inside of the cover, in a small boy's hand, and he's crossed out 'Officer' and he's put 'Baker'. They'd like to give the book back, one day, if they knew who to give it to. They've been keeping it dry.",
                          "The first guest who ever came to dinner was a tinker who'd got lost in the fog. He was so frightened that he couldn't hold his spoon. Olg cut up his meat for him, and nobody said a word about it, because that's on page eleven. He comes back every year, and he brings his own spoon now.",
                          "There've been ogres who've left. The table wasn't for them, and they went off to be ordinary somewhere. There's a place laid for each of them every night, and it's cleared away again after, and Tolla washes the napkins with the rest.",
                          "They've started writing a book of their own. It's got one line on each page, because of the size of the handwriting. The first page says, 'If somebody comes to the gate, find out if they have had their dinner.' They couldn't think of a second rule that wasn't in the first one."],
            quest_rep=dict(default=225, boss=250, capstones={}, zones=[], _comment="Per quest, paid by giver (tools/dustwallow_data.py)."),
            dungeon_rep=dict(per_boss=75, dungeons=["The Foundations", "The Foundations: The Lock-Up", "The Foundations: The Deep Moorings"], _comment="Everybody in the marsh had somebody under there. A boss kill pays 75."),
            kill_rep=dict(_comment=["What's in the marsh between the gate and the dinner guests. 10 a kill, to the standing named."], creatures={"Causeway Crocolisk": [10, "honored"], "Withervine Choker": [10, "honored"], "Stonemaul Straggler": [10, "honored"], "Rake-Born Drakonid": [10, "revered"], "Burnt Bog Lord": [10, "revered"]})),
        honored=[("lgt_napkin_ring_choker", "Napkin-Ring Choker", "neck", "armor", None, "vanguard", 34, "It went around an ogre's napkin. It'll go around your neck with room to spare.")],
        revered=[("lgt_waistcoat_of_a_whole_crocolisk", "Waistcoat of One Whole Crocolisk", "chest", "armor", "leather", "marksman", 58, "Nub does waistcoats. He says that this one was hardly any trouble, and that you should've seen the other fellow."),
                 ("lgt_iron_lace_cuffs", "Iron Lace Cuffs", "wrist", "armor", "plate", "tank_any", 46, "Bragga saw a picture of lace. She'd never seen the real thing, and nobody's had the heart to tell her that it's supposed to bend."),
                 ("lgt_hostess_bonnet", "The Hostess's Good Bonnet", "head", "armor", "cloth", "healer", 56, "It's got a great many flowers on it, and they've all been washed."),
                 ("lgt_gatekeepers_bow_tie_gorget", "Gatekeeper's Pauldrons", "shoulder", "armor", "mail", "hunter_precise", 52, "Hum wore these when he used to shout. He's polished the shouting off them."),
                 ("lgt_butlers_white_gloves", "White Gloves, Extra Extra Large", "hands", "armor", "cloth", "death", 48, "You could sleep in one of them. You'd be amazed at what people will tell you when you've got white gloves on."),
                 ("lgt_ring_of_the_second_helping", "Ring of the Second Helping", "ring", "armor", None, "melee_starter", 48, "It's given to somebody who asked for more, and said please, and then finished it.")],
        exalted=[("lgt_carving_knife_of_state", "The Carving Knife of State", "main_hand", "weapon", "sword_2h", "warblade", 320, "It's only for the joint. Morok's very clear about that. He was clear about it to the Stonemaul as well, at some length."),
                 ("lgt_page_nineteen", "Page Nineteen, Copied Out by Hand", "off_hand", "weapon", "tome", "battlemage", 285, "It's the page about the fish knife. Dunt's done it in his best writing, and in the margin he's put, 'So that everybody gets up from the table.'"),
                 ("lgt_ladle_of_the_first_course", "Ladle of the First Course", "main_hand", "weapon", "mace_1h", "plate_healer", 300, "They cried when Olg brought the second one out. They'd thought that the first thing was all there was.")],
        exalted_recipes=[("rep_lgt_tailcoat", "tailoring", "Tailcoat of the Long Table", "chest", "armor", "cloth", "blood", "It's an ogre's pattern, so you'll have some cloth left over. You'll have most of it left over.", "gear_wow_chest_cloth_10"),
                         ("rep_lgt_soup_plate_helm", "blacksmithing", "Soup-Plate Helm", "head", "armor", "plate", "crusader_crit", "It's worn on the head, and it's rinsed before dinner. The rim keeps the rain off.", "gear_wow_head_99")],
        patterns=[("rep_lgt_napkin_silk_sash", "tailoring", "Napkin-Silk Sash", "waist", "armor", "cloth", "sturdy_caster", "Tolla's own hem, double-stitched. It's held an ogre's dinner off his lap for a year.", "gear_epic_waist_cloth_1", "honored"),
                  ("rep_lgt_dancing_boots", "leatherworking", "Ogre Dancing Boots", "feet", "armor", "leather", "rogue_crit", "They were made for somebody very large who was trying hard not to tread on somebody very small.", "gear_epic_feet_leather_1", "revered")],
        supply=supply("lgt_olgs_gravy", "Olg's Good Gravy", "It comes in a bottle with a cork in, and there's a note on it that says to shake it and to say thank you. +14 Strength and +14 Agility for 30 minutes. Battle elixir: one at a time.", 45, "battle", {"strength": 14, "agility": 14}),
        supplies=["flask_mending"], icons={}),
    # ================================================================ the Tallows
    "the_kept_flame": dict(
        qm="tal_shop", colours=((214, 160, 30), (84, 54, 34)),
        record=dict(
            name="The Kept Flame", description="The kobolds of Wick End, who live in hills made of their own old candle wax, and who'd like you to wipe your feet.",
            home_zone="tallows", home_name="Wick End, in the Tallows",
            leader=dict(title="Mother", name="Snub", npc_id="tal_priest", location="The temple in Wick End, the Tallows", line="I don't lead anybody, dear. I light them, and then I watch where they go."),
            _lore_note="Kyle, 25 Dec 2026: 'Don't forget you can build new factions too.' docs/tallows_brief.md.",
            lore=["Past the last of the Codex's lamps, in the Crystalline Underdark, there's a place where the light stops. If you keep on walking with your hand on the wall then it starts again, and it's a different color. It's warm, and it's low down, and there are hundreds of them, and they're bobbing.",
                  "Kobolds have lived in the Tallows for three thousand years. Everybody's got a candle, and they wear it on their head, and it drips. It's run down off of so many hats for so long that it's set into hills. There are cliffs of it, and there are trees. The town's built out of planks and tin, and it's mostly wax by now.",
                  "They're four feet tall and they worry. They worry about drafts. They're also very kind, and they'll feed you, and they'll tell you how sorry they are about your candle. It takes most visitors about a day to work out what they mean by that.",
                  "The ones who live up in the mines on the surface are their cousins. They went up to dig, a long time ago, and they send word now and then. It's usually not good news. Nobody in Wick End has ever understood why people up there are so angry."],
            lore_revered=["When a baby's born, somebody goes across to the Dipping House, and they stand there while the candle's made. They're supposed to say what they hope for. Most people say 'long'. Crimp dipped candles for forty years, and she says that the best one she ever heard was 'funny'.",
                          "There's a candle on the hill that nobody lit. It was burning when they got here. It's the one that every other flame in the Tallows was lit from, if you go back far enough, and it hasn't got any shorter. The children are told not to measure it, and they all do.",
                          "Stitch has been making the same coat for thirty years. It's got a bit of everybody's old one in it. If somebody's going on a long journey then he'll let them wear it for an evening, so that they can say goodbye to the whole town at once.",
                          "When a candle's burned right down, they keep what's left. It goes in a saucer, on a shelf, and somebody comes to dust it. There are some on the lowest rows with no name left on them, and those are the ones that get dusted first."],
            lore_exalted=["Mother Snub says that people think they're a town of four hundred candles, and that they've got it the wrong way around. She says that it's one flame, and it's been handed along for three thousand years by people who were frightened of dropping it.",
                          "The children have got a game. You shut your eyes, and somebody leads you by the tail all the way through the town, and you've got to say whose light that is, and that one, and that one, by how warm it is on your nose. The old people are very good at it. They don't remember when they stopped playing.",
                          "Derek Plumb has written a book of rules for them. There were two hundred and thirteen of them to begin with, and he's got it down to one. It says, 'If somebody's hat's on fire, tell them.' He's very proud of it. There hasn't been an incident since.",
                          "They've given you a place on the shelf. There isn't anything in it. It's only a clean saucer with your name scratched on the bottom, on the fourth row, where it gets a bit of light. They'd like you to be a very long time about it."],
            quest_rep=dict(default=225, boss=250, capstones={}, zones=[], _comment="Per quest, paid by giver (tools/tallows_data.py)."),
            dungeon_rep=dict(per_boss=75, dungeons=["The Dipping House"], _comment="It was everybody's house once. A boss kill pays 75."),
            kill_rep=dict(_comment=["The King's people, and what the draft's blown in. 10 a kill, to the standing named."], creatures={"King's Snuffer": [10, "revered"], "Draft-Soot": [10, "honored"], "Cold Runoff": [10, "honored"], "Poured Guard": [10, "revered"]})),
        honored=[("kpt_drip_catcher", "Drip-Catcher Locket", "neck", "armor", None, "arcane", 34, "It hangs just under your chin, and it's a very small saucer. You'd be surprised how often you need it.")],
        revered=[("kpt_stitchs_spare_sleeve", "Stitch's Spare Sleeve", "wrist", "armor", "leather", "hunter_crit", 46, "It's from the coat. He says that you can have the one sleeve, and that you've got to bring it back."),
                 ("kpt_forty_pocket_vest", "Vest of Forty Pockets", "chest", "armor", "mail", "hunter", 58, "There's something in every one of them. You're allowed to keep whatever's in the ninth."),
                 ("kpt_wax_plate_greaves", "Digger-Plate Greaves", "legs", "armor", "plate", "tank", 56, "They're off the coat that a digger's grown out of. They're as light as biscuits, and a sword won't go through them."),
                 ("kpt_seven_flame_collar", "Seven-Flame Collar", "shoulder", "armor", "cloth", "high_healer", 54, "There are seven little holders sewn along it. Mother Snub's left the wicks for you to put in yourself."),
                 ("kpt_felt_running_shoes", "Fenwick's Second-Best Shoes", "feet", "armor", "leather", "trailblazer", 50, "They're felt, so that the flame doesn't jog. He's done Wick End to the Dipping House in them in under an hour."),
                 ("kpt_hinge_smiths_grips", "Hinge-Smith's Grips", "hands", "armor", "plate", "earthen", 50, "Brannock made these after he'd made the hinge. He'd got the hang of it by then.")],
        exalted=[("kpt_snuffer_turned_around", "Snuffer, Turned Around", "main_hand", "weapon", "staff", "haste_caster", 300, "It's one of the King's long poles. Somebody's taken off the cap, and they've put a wick in the end."),
                 ("kpt_the_first_hinge", "The First Hinge", "main_hand", "weapon", "mace_1h", "crusader_crit", 290, "It opens outward. It's also three pounds of white-hot mithril that somebody loved a great deal."),
                 ("kpt_nibs_frying_pan", "Nib's Frying Pan", "off_hand", "weapon", "shield", "plate_healer", 285, "There's a bit of egg on it from a long time ago. He says that it's the luckiest pan in the world, and he won't say why.")],
        exalted_recipes=[("rep_kpt_poured_crown", "blacksmithing", "Poured-Gold Circlet", "head", "armor", "mail", "mail_caster", "You pour it, and you don't touch it. That's the whole of the pattern, and there's a drip on the page.", "gear_epic_kpt_poured_circlet"),
                         ("rep_kpt_wick_silk_robe", "tailoring", "Robe of Plaited Wick", "chest", "armor", "cloth", "spirit_caster", "It's four hundred wicks, and none of them have been lit. It's very important to know that before you put it on.", "gear_epic_kpt_wick_robe")],
        patterns=[("rep_kpt_moth_proof_mitts", "tailoring", "Moth-Proof Mitts", "hands", "armor", "cloth", "frost", "They've been chewed once, by a moth, and it was sorry.", "gear_epic_hands_cloth_1", "honored"),
                  ("rep_kpt_dippers_apron_belt", "leatherworking", "Dipper's Apron-Strings", "waist", "armor", "leather", "feral", "It goes around you twice, and it ties at the front, so that you can do it with your elbows.", "gear_epic_waist_leather_1", "revered")],
        supply=supply("kpt_dark_honey", "Jar of Dark Honey", "It's off the bad hives. It won't hurt you, and it hums a bit going down. +30 Spell Power for 30 minutes. Battle elixir: one at a time.", 40, "battle", {"spell_power": 30}),
        supplies=["flask_mending"], icons={}),
    # ================================================================ the Hush
    "the_fold": dict(
        qm="hsh_shop", colours=((222, 224, 226), (74, 104, 146)),
        record=dict(
            name="The Fold", description="The dwarves of Coldbyre, who keep white sheep in the dark, and find their way home by the sound of it.",
            home_zone="white_fold", home_name="Coldbyre, in the Hush",
            leader=dict(title="Grandmother", name="Hesper", npc_id="hsh_elder", location="By the fire in Coldbyre, the White Fold", line="You come in, and you say who you are, and you say it loud enough to get to the back. That's all of the ceremony that we've got."),
            _lore_note="Kyle, 25 Dec 2026: 'Don't forget you can build new factions too.' docs/hush_brief.md.",
            lore=["There's a rope that goes from one end of the Hush to the other, and there's a post every so often, and every post's got a bell on it. If you're out on the hill, you ring as you go by. Somebody at home will be listening. They'll know which bell it was, and how you were walking, and they'll put your supper on.",
                  "Three hundred dwarves came down here a hundred and forty years ago, to dig. They'd brought lamps. The lamps ran out, and they didn't have a map, and by the time that anybody had stopped being frightened there were babies. So they stayed. They'd found some sheep.",
                  "They cast bells, and they weave cloth that you read with your thumb, and they make three sorts of cheese, and one of them's dangerous. They can tell you what you had for breakfast from the other side of the room. They think that visitors are very noisy, and that they stand about a lot, facing things.",
                  "They'll tell you that it's a beautiful place. They mean the way that it sounds. There's grass, and there's a slow river, and when the evening bell goes out there's nothing for it to bump into for miles."],
            lore_revered=["Nobody gets lost in the Hush for more than an hour. If your bell stops, then the next one along starts ringing, and it doesn't leave off until you've answered it. There was a boy who fell in the river when he was seven, and there were sixty people holding hands across it before he'd got to the bend.",
                          "Una's cloths are kept in the long barn. There's one for every year since they came. You can walk down the whole row with your hand out, and you'll feel the houses getting built, and the flock getting bigger. There's a night near the start that's only knots.",
                          "They don't have a word for strangers. It used to be 'the ones who haven't rung yet'. It got shortened, and now it just sounds like 'not yet', and it's what they say to you when you come in at the door.",
                          "The bells have all got names. The big one in the tower's called Himself. The one at the Last Post is called Patience, after the woman who stood there for the first eleven years, and it's got her note. They tuned it to the way she used to say hello."],
            lore_exalted=["Hesper can remember her grandmother's hands. They were always up in front of her face, a little way off, and they'd turn over, and turn back. Nobody ever asked her what she was doing. Hesper used to think that she was cold.",
                          "There's a corner of the churchyard where they bury the lambs that didn't do. It's got a very small bell. They ring it the once, and it's too quiet to hear from the road, and everybody stops anyway.",
                          "Gudrun counts them in at night. She's got a number for the sheep, and she's got another one that she does under her breath, and it's for people. It was two hundred and six for a long time. She's started to count it one higher, and she hasn't told you why.",
                          "They've hung a bell for you. It's on the rope, between the river and the inn, and nobody else is to ring it. You're not to think that you've got to come. They'd only like to know that it's you."],
            quest_rep=dict(default=225, boss=250, capstones={}, zones=[], _comment="Per quest, paid by giver (tools/hush_data.py)."),
            dungeon_rep=dict(per_boss=75, dungeons=["The Last Lamp", "The Last Lamp: Under the Oil"], _comment="Everybody in Coldbyre had somebody down there. A boss kill pays 75."),
            kill_rep=dict(_comment=["What comes over the wall. 10 a kill, to the standing named."], creatures={"Listening Hound": [10, "honored"], "Pale Mole": [10, "honored"], "Quiet One": [10, "revered"], "Far Hound": [10, "revered"], "Shore Listener": [10, "revered"]})),
        honored=[("fld_your_own_bell", "Bell With Your Note", "neck", "armor", None, "shadow_sturdy", 34, "Hilda had you say hello, and then she went away and filed it a bit. That's you. That's what you sound like.")],
        revered=[("fld_whisker_brimmed_hat", "Whisker-Brimmed Hat", "head", "armor", "leather", "skirmisher", 56, "There's a bear's whisker on each side. You'll never walk into a door again, and you'll always know who's behind you."),
                 ("fld_rope_walkers_mitts", "Rope-Walker's Mitts", "hands", "armor", "cloth", "caster_crit", 48, "There's a groove worn across both palms. It's the width of the rope, and it fits your hand already."),
                 ("fld_shepherds_long_coat", "Shepherd's Long Coat", "chest", "armor", "leather", "hunter_precise", 58, "It's got a pocket on the inside for a lamb. There's some hay in it, and a bit of cheese."),
                 ("fld_wall_builders_girdle", "Drystone Girdle", "waist", "armor", "plate", "tank_any", 50, "There's no mortar in it. Every piece has been put where it wanted to go, and it won't be shifted."),
                 ("fld_quiet_boots", "Boots That Don't Upset the Sheep", "feet", "armor", "mail", "hunter", 50, "They're soled with felt. You could walk right through a flock at midnight, and they'd only shuffle up."),
                 ("fld_cloth_of_the_last_year", "Una's Cloth of Last Year", "shoulder", "armor", "cloth", "tide_healer", 52, "You're in it. You've got to know where to put your thumb. You're the big step, just after the bridge.")],
        exalted=[("fld_himself_in_little", "Himself, in Little", "main_hand", "weapon", "mace_1h", "earthen", 300, "It's the great bell of Coldbyre, only smaller, and on a stick. She says that you've got to mean it."),
                 ("fld_bow_strung_with_harp", "Wind-Harp Bow", "ranged", "weapon", "bow", "marksman", 300, "It's strung off the harp, and it sings a third when you let go. Anneliese has checked it. She says that it's a proper third."),
                 ("fld_the_first_thing_hesper_saw", "The First Thing That Hesper Saw", "off_hand", "weapon", "tome", "precise_caster", 285, "It's a small drawing of an old woman's hand, and it's turned over. Yusuf did it in four minutes, and he's never done a better one.")],
        exalted_recipes=[("rep_fld_fleece_hauberk", "leatherworking", "Fleece-Backed Hauberk", "chest", "armor", "mail", "wildheart", "You put the wool on the inside. Everybody gets that wrong the first time, and then they've got to walk about like that.", "gear_epic_fld_fleece_hauberk"),
                         ("rep_fld_bell_metal_legguards", "blacksmithing", "Bell-Metal Legguards", "legs", "armor", "plate", "strength_crit", "It's four parts to one, and you listen to it while it cools. If it goes flat, then you start again.", "gear_epic_fld_bell_metal_legs")],
        patterns=[("rep_fld_knotwork_cuffs", "tailoring", "Knotwork Cuffs", "wrist", "armor", "cloth", "arcane_crit", "There's a joke knitted into the left one. You'll need cold fingers to get it.", "gear_epic_wrist_cloth_1", "honored"),
                  ("rep_fld_moleskin_belt", "leatherworking", "Moleskin Belt", "waist", "armor", "leather", "assassin", "It's got no nap to it, so you can't tell which way it's been put on, and nor can anybody else.", "gear_epic_waist_leather_1", "revered")],
        supply=supply("fld_the_blue", "Wedge of the Blue", "Nobody in Coldbyre knows why it's called that. +20 Agility and +10 Stamina for 30 minutes. Battle elixir: one at a time.", 42, "battle", {"agility": 20, "stamina": 10}),
        supplies=["flask_mending"], icons={}),
}


def _tabard(fid, colours):
    p = ROOT / "tools/build_tabards.py"
    s = p.read_text(encoding="utf-8")
    if f'"{fid}"' not in s:
        a = '    "the_long_hunt": ((92, 62, 40), (214, 156, 72)),\n'
        assert a in s
        p.write_text(s.replace(a, a + f'    "{fid}": {colours!r},\n'), encoding="utf-8")


def main():
    want = sys.argv[1:] or list(ROWS)
    for fid in want:
        R = ROWS[fid]
        fd = BM.load("data/factions/factions.json")
        old = fd["factions"].get(fid, {})
        rec = copy.deepcopy(R["record"])
        BM.FACTIONS = {fid: rec}
        for name, key in (("HONORED", "honored"), ("REVERED", "revered"), ("EXALTED", "exalted"), ("EXALTED_RECIPES", "exalted_recipes"), ("SHELF_PATTERNS", "patterns"), ("CONSUMABLES", "supply"), ("HONORED_SUPPLIES", "supplies")):
            setattr(BM, name, {fid: copy.deepcopy(R[key])})
        BM.QM, BM.EPIC_ICONS, BM.OLD_NAMES = {fid: R["qm"]}, dict(R["icons"]), []
        bad = []
        cd, fr, picks, docs = BM.shelves(bad)
        if bad:
            print(f"FAILED at {fid} - fix the data, not the check:\n  - " + "\n  - ".join(map(str, bad)))
            return 1
        if old:
            fd["factions"][fid] = old
        BM.write_factions(fd)
        fd["factions"][fid]["rewards"]["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).", "The usual shelf (tools/build_town_factions.py, 25 Dec 2026)."]
        BM.save("data/factions/factions.json", fd)
        BM.save("data/items/faction_rewards.json", fr)
        BM.save("data/items/crafted_icons.json", picks)
        BM.save("data/consumables/consumable_types.json", cd)
        for path, d in docs.items():
            path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        SEN.EXALTED_RECIPES, SEN.SHELF_PATTERNS = {SEN.FID: R["exalted_recipes"]}, {SEN.FID: R["patterns"]}
        n = SEN.real_ingredients()
        _tabard(fid, R["colours"])
        print(f"{rec['name']}: 7 blues, 3 epics, 2 recipes, 2 patterns, a supply and a tabard; {n} patterns on their real ingredients")
    subprocess.run([sys.executable, str(ROOT / "tools/build_tabards.py"), "--write"], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/faction_enchants.py"), "--write"], check=True, stdout=subprocess.DEVNULL)      # it hangs its scrolls on the shelves
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)      # the shelf goes onto the same line as everything else
    return 0


if __name__ == "__main__":
    sys.exit(main())
