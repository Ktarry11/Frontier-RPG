#!/usr/bin/env python3
"""Mulgore's people for Act 1: Eclipsed Taurajo's war council, the five allies, the gate sergeant and the camp's
services, and Sasha's post on the Quillboar Ground. Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_people.py

docs/mulgore_brief.md and docs/mulgore_act1_plan.md. Kyle, 30 Nov 2026:
  - the ten leaders are SECOND COPIES ("Thrall is STILL in org....but something like 'Thrall_2' will be in Eclipsed
    Taurajo"): each copy here is its own NPC drawing the original's own art (art_of), and they give quests;
  - the camp has every service: inn and hearth, bank and mail, supplies, trainers. No flight path in
    Mulgore;
  - Torvah Gloomwalker isn't here yet (Act 2).
The leaders never say Earth (they say "your planet"); the Earthborn say it freely.

Every person stands where their map's NPC_POSITIONS says; a person in one and not the other stops the script.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_eclipsed_taurajo as ET  # noqa: E402
from tools import handbuilt_mulgore_quillboar_ground as QG  # noqa: E402
from tools import handbuilt_mulgore_narache as NA  # noqa: E402
from tools import handbuilt_mulgore_survivors_cave as SC  # noqa: E402
from tools import handbuilt_mulgore_bloodhoof as BH  # noqa: E402
from tools import handbuilt_mulgore_west as WE  # noqa: E402
from tools import handbuilt_mulgore_venture_mine as VM  # noqa: E402
from tools import handbuilt_mulgore_north as NO  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
MAPS = {"camp": ET, "ground": QG, "narache": NA, "cave": SC, "bloodhoof": BH, "west": WE, "mine": VM, "north": NO}

SERVICES = {"et_innkeeper": ["inn"], "bt_kauth": ["inn"], "ft_innkeeper": ["inn"]}
#: No class trainer (Kyle, 1 Dec 2026: "we dont need class trainer since people must be lvl 60"). The profession
#: trainers stand along the crafters' row, each at their own station (Kyle, 5 Dec 2026), in the pairs the rest of the
#: game uses.
CLASS_TRAINERS = ()
TRAINERS = {
    "pt_et_herbs": ["herbalism", "alchemy"],
    "pt_et_smith": ["mining", "blacksmithing", "jewelcrafting"],
    "pt_et_wood": ["woodcutting", "woodworking"],
    "pt_et_hide": ["skinning", "leatherworking", "tailoring"],
    "pt_et_engineer": ["engineering"],
    "pt_et_enchant": ["enchanting", "runecrafting"],
    "pt_et_cook": ["cooking", "fishing"],
    # Act 6: Bloodhoof's own crafters' row, the Earthborn miners and the town's own (docs/mulgore_act6_plan.md)
    "pt_bt_smith": ["mining", "blacksmithing", "jewelcrafting"],
    "pt_bt_engineer": ["engineering"],
    "pt_bt_herbs": ["herbalism", "alchemy"],
    "pt_bt_hide": ["skinning", "leatherworking", "tailoring"],
}
#: people this script once made and has since taken out (removed from the data on every run)
REMOVED = ("ct_eclipsed",)

#: npc_id -> the original whose art the copy draws (assets/npcs/leaders/<id>/)
ART_OF = {
    "et_longtread": "taurajo_elder", "et_thrall": "org_thrall", "et_sylvanas": "uc_sylvanas",
    "et_aldren": "au_first_speaker", "et_velanthe": "tl_sunreach_magister", "et_halyna": "dw_halyna",
    "et_rory": "wpl_pf_flamekeeper", "et_ingrid": "mg_sandvik", "et_eligor": "epl_lh_commander",
    "et_aelyra": "es_arch_druid", "et_banker": "org_banker", "et_joel": "na_joel",
    # Act 4's bridgehead: the same people dug in at the bridge's end, drawing their own art
    "bh_grenna": "et_grenna", "bh_torvah": "et_torvah", "bh_keiko": "et_keiko", "bh_ottavin": "et_ottavin",
    "bh_hakan": "et_hakan", "bh_danny": "et_danny", "bh_bertrand": "et_bertrand", "bh_sasha": "qg_sasha",
    "bh_caelith": "et_caelith",
    # Act 5's hub: the same people again, moved into Bloodhoof's streets
    "bt_grenna": "et_grenna", "bt_torvah": "et_torvah", "bt_keiko": "et_keiko", "bt_caelith": "et_caelith",
    "bt_merrit": "et_merrit", "bt_sylvorin": "et_sylvorin", "bt_thrall": "org_thrall", "bt_halyna": "dw_halyna",
    # Act 7's siege camp at the foot of the bluffs: the same people, the same art
    "ft_torvah": "et_torvah", "ft_thrall": "org_thrall", "ft_keiko": "et_keiko", "ft_merrit": "et_merrit",
    "ft_caelith": "et_caelith", "ft_sylvorin": "et_sylvorin",
}

#: SOME OF THE CAMP CAME WITH IT (Kyle, 2 Dec 2026: "Ensure camp T and eclipsed T have same named vendors when
#: applicable - they are technically 'same'... dont do a perfect overlap though"). The innkeeper and the quartermaster
#: are Camp Taurajo's own, Innkeeper Mahkra and Hela Windhoof; everybody else here is their own person.
#: vendor_id -> (map, name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "et_quartermaster": ("camp", "Hela Windhoof", "tauren", F, 9, "down", 60, True,
                         ["healing_potion_sovereign", "mana_potion_sovereign", "kit_field_repair", "whetstone",
                          "flux_strong", "high_table_feast", "meal_ember_glazed_ribs", "drink_starfall_wine",
                          "beast_lure_greater"],
                         "Every leader in this camp sends me a list, and I fill all of them. Potions, field kits and "
                         "food that keeps in the dark are on the shelf. If it isn't there, the line out west ate it."),
    # Act 3 (docs/mulgore_act3_plan.md, Joel and the sutler): a goblin sutler who followed the army in, selling sundries
    # at three times what they're worth (VENDOR_EXTRA price_mult). The soldiers hate him.
    "et_rizzik": ("camp", "Rizzik Coinhook", "goblin", M, 0, "down", 60, False,
                  ["healing_potion_sovereign", "mana_potion_sovereign", "kit_field_repair", "whetstone",
                   "meal_ember_glazed_ribs", "drink_starfall_wine", "beast_lure_greater"],
                  "Everything's for sale, friend, and everything's in stock, which is more than Hela can say. Prices "
                  "are prices. You want cheap, go and queue behind forty grunts at the quartermaster's."),
}
# Act 5's choice (docs/mulgore_act5_plan.md): whoever you reached brings their trade to Bloodhoof
VENDORS["bt_well_elder"] = (
    "bloodhoof", "Elder Maha Winterhoof", "tauren", F, 6, "down", 60, False,
    ["beast_lure_greater", "meal_ember_glazed_ribs", "drink_starfall_wine", "healing_potion_sovereign"],
    "The Winterhoof well kept us alive for three years, and you kept us alive for one more night. The young ones "
    "tend the kodo now, and what we hunt, we sell fair.")
VENDORS["bt_crew_foreman"] = (
    "bloodhoof", "Foreman Dale Okonkwo", "human", M, 3, "down", 60, False,
    ["kit_field_repair", "whetstone", "flux_strong", "mana_potion_sovereign", "healing_potion_sovereign"],
    "We built Ottavin's bridge, and now we're building this town, one beam at a time. Whetstones, flux and field "
    "kits are on the bench, and they're cheaper than anything the goblins sell.")
VENDORS["na_joel_coat"] = (
    "camp", "Joel Varga", "human", M, 0, "down", 60, False,
    ["healing_potion_sovereign", "mana_potion_sovereign", "kit_field_repair", "whetstone", "meal_ember_glazed_ribs",
     "drink_starfall_wine", "beast_lure_greater", "meal_house_jerky"],
    "Everything's at a fair price now, I've seen to that. Try the House Jerky, it's the stall's own recipe, and it's "
    "the best thing in camp. I don't eat it myself, I'm never hungry.")
#: vendor_id -> fields the tuple above doesn't carry. Act 4 (mq4_joels_stall, only if you took Joel): Rizzik's gone,
#: and Joel has the stall, in Rizzik's coat (his own art, assets/npcs/leaders/na_joel_coat).
#: ACT 6 (docs/mulgore_act6_plan.md). Both sides of Gazzik's choice open the same barter stall in Bloodhoof's market,
#: paid in Eclipse Scrap (the barter system Squeak's cheese shelf uses): his if you spared him, dearer; Ines's if you
#: didn't, fairer. The hand-over path brings the Conclave's quartermaster to Eclipsed Taurajo (enchanting recipes and
#: the materials for them); the bury path brings the Liquidators' seal crew to Bloodhoof (wards and protection, and
#: enchanting recipes of their own). Every side pays the same weight; the stock is in tools/build_mulgore_act6_quests.py
#: (SHELVES), which writes the uniques both stalls sell.
from tools.mulgore_act6_shelves import SHELVES, BARTER  # noqa: E402
VENDORS["bt_gazzik"] = (
    "bloodhoof", "Gazzik Sparkvein", "goblin", M, 1, "down", 60, False, SHELVES["bt_gazzik"],
    "Scrap's the only coin worth anything out west, friend, and I've got the only shelf that takes it. Prices are what "
    "they are. Everyone who stood behind my barricade is alive, and that's not cheap either.")
VENDORS["bt_ines"] = (
    "bloodhoof", "Ines Carvalho", "human", F, 3, "down", 60, False, SHELVES["bt_ines"],
    "Bring me scrap and I'll make you something worth wearing. I'm charging what it costs and not a copper more. "
    "We've all had enough of the other way.")
VENDORS["bt_seal_crew"] = (
    "bloodhoof", "Mykola Hrytsenko", "human", M, 2, "down", 60, False, SHELVES["bt_seal_crew"],
    "Wards, potions, and a few of the chief's notes on enchanting, for anyone who'll stand near a rift. Sasha would "
    "have sold them cheaper, and I'm trying.")
VENDORS["et_conclave_qm"] = (
    "camp", "Quartermaster Ilyrel Dawnquill", "blood_elf", F, 2, "down", 60, False, SHELVES["et_conclave_qm"],
    "The heart is feeding the Grand Magister's door, and the Conclave is feeling generous. Formulae and dust, for "
    "anyone who can afford them.")
#: ACT 7 (docs/mulgore_act7_plan.md): which way up to the foot decides which stall the siege camp gets. Kyle, 6 Dec
#: 2026: "Ensure whatever is sold is a fit for the game. We don't have Stealth mechanics". Both sell only goods the
#: game already has and uses: the army's war consumables, or the Horn's hunting and trail goods.
VENDORS["ft_siege_qm"] = (
    "north", "Siege Quartermaster Drogga", "orc", F, 2, "down", 60, False,
    ["alch_x16_might_60", "alch_x16_grace_60", "alch_x16_fury_60", "alch_x16_sorcery_60", "alch_x16_vigor_60",
     "alch_x16_calm_60", "alch_x16_clarity_60", "alch_x16_mending_60", "bomb_arcanite", "healing_potion_sovereign",
     "mana_potion_sovereign", "kit_field_repair", "high_table_feast"],
    "The army came up the old road with everything it owns, and I'm selling what we can spare. Elixirs, charges and "
    "potions, all of it priced for people about to climb a cliff.")
VENDORS["ft_horn_scout"] = (
    "north", "Horn Scout Lessa Windrunner", "tauren", F, 6, "down", 60, False,
    ["starleaf_arrows", "starleaf_bolts", "shot_arcanite", "beast_lure_greater", "meal_ember_glazed_ribs",
     "meal_house_jerky", "drink_starfall_wine", "drink_deepwell_cordial", "healing_potion_sovereign"],
    "Torvah's path feeds a hunter better than the road ever fed the army. Arrows, shot, trail food and a lure or two "
    "for whatever you'd rather it came to you.")
#: THE HORN'S QUARTERMASTER (Kyle, 6 Dec 2026: "the horn quartermaster will be in bloodhoof once fully restored"):
#: the shelf is the faction's (tools/build_unbroken_horn.py writes vendor_stock); what he always has is the army's stores
VENDORS["bt_horn_qm"] = (
    "bloodhoof", "Quartermaster Tahsa Ironmane", "tauren", F, 4, "down", 60, False,
    ["healing_potion_sovereign", "mana_potion_sovereign"],
    "The Horn's stores are open to anyone who's stood with us, and the deeper stock is for the ones who've stood "
    "longest. You can see all of it from here. Earn it and it's yours.")
VENDOR_EXTRA = {"ft_siege_qm": {"appears_after": ["mq7_the_old_road"]},
                "ft_horn_scout": {"appears_after": ["mq7_torvahs_path"]},
                "bt_gazzik": {"appears_after": ["mq6_spare_gazzik"], "barter": BARTER["bt_gazzik"]},
                "bt_ines": {"appears_after": ["mq6_kill_gazzik"], "barter": BARTER["bt_ines"]},
                "bt_seal_crew": {"appears_after": ["mq6_bury_the_heart"]},
                "et_conclave_qm": {"appears_after": ["mq6_hand_over_the_heart"]},"et_rizzik": {"price_mult": 3.0, "appears_after": ["mq3_the_horn_goes_first"],
                              "gone_after": ["mq4_joels_stall"]},
                "na_joel_coat": {"appears_after": ["mq4_joels_stall"]},
                "bt_well_elder": {"appears_after": ["mq5_the_well_fire"]},
                "bt_crew_foreman": {"appears_after": ["mq5_the_ledge_fire"]},
                "bt_horn_qm": {"appears_after": ["mq6_a_full_town"]}}

#: npc_id -> (map, name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---------------------------------------------------------------- the war council (copies of the leaders)
    "et_longtread": ("camp", "Elder Longtread", "tauren", M, 7, "down",
                     "Cairne's seat is up on that bluff, and so is whatever sits in it now. I've waited three years "
                     "to walk back up there. I can wait a little longer if it means we arrive."),
    "et_thrall": ("camp", "Thrall", "orc", M, 0, "down",
                  "Every leader in this camp brought a plan, and most of them are good ones. The trouble is that "
                  "they need different things from the same ground. Hear the council out before you choose a job."),
    "et_sylvanas": ("camp", "Lady Sylvanas Windrunner", "forsaken", F, 1, "down",
                    "The dead here get up again. My people know something about that, and this isn't it. I'd like to "
                    "learn the cause before anyone else does."),
    "et_aldren": ("camp", "First Speaker Aldren Sorvaine", "aetherian", M, 12, "down",
                  "The houses sent me down to prove the ground is worth an alliance. Ottavin is proving it for me, one "
                  "bolt at a time, and you'll find him beside his engine."),
    "et_velanthe": ("camp", "Grand Magister Velanthe Sunreach", "blood_elf", F, 4, "down",
                    "The chasm cuts this camp off from Bloodhoof, and the only way over is a door I haven't "
                    "finished. Help me finish it, and we stop walking the long way round."),
    "et_halyna": ("camp", "Chief Liquidator Halyna Bondar", "human", F, 4, "down",
                  "That chasm is a rupture, and I've stood next to one before. You measure it first, you contain it "
                  "second, and you never take a piece of it home. Sasha's out on the lip with the instruments."),
    "et_rory": ("camp", "Flamekeeper Rory Callahan", "human", M, 8, "down",
                "The Order kills what doesn't think, and Red Rocks is full of things that don't. I sent Danny out "
                "ahead of you. He's a good kid, so bring him back in one piece."),
    "et_ingrid": ("camp", "Dr. Ingrid Sandvik", "human", F, 5, "down",
                  "Nobody in this camp has slept properly since we arrived, and that includes me. The dreams are the "
                  "same in every tent. I studied sleep for twenty years, so I'm writing them down."),
    "et_eligor": ("camp", "Commander Eligor Dawnbringer", "human", M, 7, "down",
                  "The Dawn holds walls and burns the dead, and here we do both every night. Brother Bertrand keeps the "
                  "pyres, and he'll tell you what they need."),
    "et_aelyra": ("camp", "Arch Druid Aelyra Moonbough", "night_elf", F, 6, "down",
                  "I've spent three years fighting corruption in Felwood, and I know how it smells. This growth isn't "
                  "fel. Whatever is coming up out of this ground is something I've never met."),
    # ---------------------------------------------------------------- the five allies, and the gate
    "et_hakan": ("camp", "Brave-Captain Hakan Duskhorn", "tauren", M, 8, "down",
                 "My braves held the line at Taurajo for three years, and now we hold this one. The quillboar took our "
                 "war totem out past the gate. I want it back before the eclipse makes something else of it."),
    "et_ottavin": ("camp", "Engineer Ottavin Serrane", "aetherian", M, 6, "left",
                   "Mind the arm, it swings. This is the first siege engine an Aetherian has ever built for the ground, "
                   "and Hakan says it'll be the first one a tauren ever trusted. We'll see which of us is right."),
    "et_bertrand": ("camp", "Brother Bertrand Ashford", "human", M, 3, "down",
                    "I bless the pyres twice a night, and twice a night something on them tries to sit up. The Light "
                    "hasn't left this place. It's only very busy here."),
    "et_danny": ("camp", "Danny Whitlock", "human", M, 2, "down",
                 "Hey, you're the one Rory said was coming. I'm Danny, and I used to run a youth group outside Tulsa, "
                 "which was honestly harder than this some days. Don't tell Rory I said that."),
    "qg_sasha": ("ground", "Oleksandr Moroz", "human", M, 9, "left",
                 "Stay behind the sandbags while the needles settle. I'm Sasha, the crew chief, and I've been reading "
                 "this rip since we got here. My watch still keeps Kharkiv time, and it's the only clock out here I "
                 "trust."),
    "et_gate_sergeant": ("camp", "Sergeant Mato Ironhide", "tauren", M, 5, "right",
                         "You walked in from Taurajo, so you've seen the sky go dark already. That's the eclipse, and "
                         "it doesn't lift. Report to Elder Longtread at the roundhouse, and keep your weapon close "
                         "inside the wall."),
    # ---------------------------------------------------------------- Act 2 (docs/mulgore_act2_plan.md, 5 Dec 2026): the
    # five new allies, who come down after the Turn, and Torvah Gloomwalker, who walks in after Hesk falls (APPEARS_AFTER)
    "et_grenna": ("camp", "War-Captain Grenna Splitjaw", "orc", F, 0, "down",
                  "Sixty grunts walked here from Orgrimmar behind me, and they're all waiting on an order. You look "
                  "like someone who'd rather be moving too."),
    "et_merrit": ("camp", "Apothecary Merrit Vossel", "forsaken", M, 0, "down",
                  "Good evening, and do mind the vials. The Dark Lady tells me you're the one who brought back her "
                  "samples, and I'd like to thank you properly."),
    "et_caelith": ("camp", "Magister Caelith Duskwane", "blood_elf", M, 0, "down",
                   "The Grand Magister's door will open, whatever the Liquidators' needles say. If you've come to "
                   "help, I'll find you something useful to carry."),
    "et_keiko": ("camp", "Keiko Arai", "human", F, 0, "down",
                 "Hi, I'm Keiko, Dr. Sandvik's scout. I'm the one in camp who actually sleeps, which everyone finds "
                 "much stranger than I do."),
    "et_sylvorin": ("camp", "Sylvorin Mossmantle", "night_elf", M, 0, "down",
                    "Sit, if you like, the fire's warm. I'm Sylvorin, and I kept the groves in Felwood for longer than "
                    "most of this camp has been alive."),
    "et_torvah": ("camp", "Torvah Gloomwalker", "tauren", M, 0, "down",
                  "Longtread vouched for you, and I'll take his word. Stand, or go home, and either way don't ask me "
                  "about the horn."),
    # ---------------------------------------------------------------- the camps' guards, two to a faction (Kyle, 5 Dec
    # 2026: each faction camp holds its leader, their general or ally, and two of its own guards)
    "et_guard_bh_1": ("camp", "Taurajo Brave", "tauren", M, 12, "down",
                      "The elder walked out of Taurajo with nothing but his staff, and we walked out behind him. We'll "
                      "walk him up the bluff the same way."),
    "et_guard_bh_2": ("camp", "Taurajo Brave", "tauren", F, 14, "down",
                      "I keep my spear pointed west and my back to the fire. The braves who held this camp for three "
                      "years taught me that much."),
    "et_guard_org_1": ("camp", "Orgrimmar Grunt", "orc", M, 11, "down",
                       "The Warchief came down from Orgrimmar himself, so the rest of us came too. Keep your voice down "
                       "near his tent. He hasn't slept."),
    "et_guard_org_2": ("camp", "Orgrimmar Grunt", "orc", F, 14, "down",
                       "I've stood guard in Durotar, the Barrens and Ashenvale, and none of them had a sky like this. "
                       "I'd still take it over another night in Ashenvale."),
    "et_guard_uc_1": ("camp", "Deathguard", "forsaken", M, 6, "down",
                      "The Dark Lady's tent is behind me, and you're close enough to it now. The dead out there don't "
                      "stay down, and neither do we, so we get the night watch."),
    "et_guard_uc_2": ("camp", "Deathguard", "forsaken", F, 9, "down",
                      "The apothecaries keep asking me to stand nearer the cauldrons. I've told them I've got no nose "
                      "left, and they still won't explain what's in them."),
    "et_guard_ae_1": ("camp", "Aetherian Lancer", "aetherian", M, 3, "down",
                      "The houses sent us down from the sky to stand on dirt. I don't mind the dirt, but this sky "
                      "makes my crystals ache."),
    "et_guard_ae_2": ("camp", "Aetherian Lancer", "aetherian", M, 9, "down",
                      "Engineer Ottavin's machine swings an arm every hour, so stand clear of it. The First Speaker "
                      "wants every bolt on it accounted for."),
    "et_guard_su_1": ("camp", "Sunreach Spellguard", "blood_elf", F, 3, "down",
                      "The Grand Magister works on her door through the night, and we guard it through the night. "
                      "Don't touch the frame, it hums."),
    "et_guard_su_2": ("camp", "Sunreach Spellguard", "blood_elf", M, 6, "down",
                      "The mana cells drain twice as fast under the eclipse. I've reported it, and the Grand "
                      "Magister found it fascinating, which wasn't the answer I wanted."),
    "et_guard_lq_1": ("camp", "Liquidator", "human", M, 4, "down",
                      "I measured fallout for a living before the sky opened. Our chief's rule is the same here as it "
                      "was back home, so keep your hands off anything that glows."),
    "et_guard_lq_2": ("camp", "Liquidator", "human", F, 6, "down",
                      "The dosimeters click louder every night we're here. Halyna logs every reading, and I log her "
                      "coffee, because somebody has to."),
    "et_guard_pf_1": ("camp", "Pale Flame Brother", "human", M, 5, "down",
                      "I was an electrician back on Earth. Now I keep a flame lit through the night for the Order, and "
                      "honestly it's the better job."),
    "et_guard_pf_2": ("camp", "Pale Flame Sister", "human", F, 3, "down",
                      "Rory says the things at Red Rocks don't think, and he's right. Mind how you go out there, and "
                      "bring Danny home if you see him."),
    "et_guard_wk_1": ("camp", "Wakened Watcher", "human", F, 7, "down",
                      "We take turns sleeping so somebody's always awake to write the dreams down. Mine are the same "
                      "as everyone's, and I'd rather not say them out loud."),
    "et_guard_wk_2": ("camp", "Wakened Watcher", "human", M, 8, "down",
                      "Dr. Sandvik ran the sleep clinic where I was a patient, back on Earth. I owe her a lot, so when "
                      "she asked, I followed her here."),
    "et_guard_ad_1": ("camp", "Argent Defender", "human", M, 6, "down",
                      "Brother Bertrand blesses the biers, and I stand by them with a hammer in case the blessing "
                      "isn't enough. It usually is."),
    "et_guard_ad_2": ("camp", "Argent Defender", "human", F, 2, "down",
                      "The Commander has held worse walls than this one, and he'll tell you about every one of them. "
                      "Ask about Light's Hope if you've got an hour."),
    "et_guard_er_1": ("camp", "Emerald Sentinel", "night_elf", F, 7, "down",
                      "The Arch Druid says the growth here isn't fel, and I believe her. I spent three years in "
                      "Felwood, and fel never looked at me back."),
    "et_guard_er_2": ("camp", "Emerald Sentinel", "night_elf", M, 5, "down",
                      "The healers in the hut beside us lose fewer of the wounded since we came. The Arch Druid sits "
                      "with every one of them before dawn."),
    # ---------------------------------------------------------------- the camp's services
    "et_innkeeper": ("camp", "Innkeeper Mahkra", "tauren", F, 5, "down",
                     "There's a fire and a bedroll, and that's the whole inn. Nobody sleeps well under the eclipse, "
                     "but you'll sleep. I'll bind your hearth here if you're staying."),
    "et_banker": ("camp", "MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "pt_et_herbs": ("camp", "Herbalist Kanti Bloodroot", "tauren", F, 11, "down",
                    "Herbs and alchemy. The plains out there grow things that weren't there before the eclipse, and a "
                    "few of them will save your life if you know which ones to boil."),
    "pt_et_smith": ("camp", "Smith Hosa Anvilhoof", "tauren", M, 4, "down",
                    "Mining, smithing and the setting of stones. I rebuilt this forge from what we carried out of "
                    "Taurajo, and it still rings true. Bring me ore and I'll show you what to make of it."),
    "pt_et_wood": ("camp", "Woodwright Takoda Ashbark", "tauren", M, 3, "down",
                   "Woodcutting and woodworking. Every stake in that wall came through my hands, and the trees out "
                   "there bleed when you cut them now. I'll teach you to cut them anyway."),
    "pt_et_hide": ("camp", "Hidewright Ayasha Greymane", "tauren", F, 7, "down",
                   "Skinning, leather and cloth. Half the camp is wearing something I stitched, and the other half "
                   "will be soon. What comes off the plains needs cleaning twice before it's fit to wear."),
    "pt_et_engineer": ("camp", "Grizzle Sparkwhistle", "goblin", M, 4, "down",
                       "I teach engineering. The Aetherians build siege engines and I build everything they forget, like "
                       "the bits that stop it shaking itself apart. Pull up a crate and I'll teach you."),
    "pt_et_enchant": ("camp", "Enchanter Lirael Dawnmere", "blood_elf", F, 5, "down",
                      "I teach enchanting and runecrafting. The Conclave lent me to the camp while the Grand "
                      "Magister builds her door. Magic behaves strangely under the eclipse, which makes this the most "
                      "interesting place I've worked."),
    # ---------------------------------------------------------------- Act 3 (docs/mulgore_act3_plan.md, 5 Dec 2026)
    # Joel at the pyres, if you took him out of the cave (his own art, assets/npcs/leaders/na_joel)
    "et_joel": ("camp", "Joel Varga", "human", M, 0, "down",
                "Brother Bertrand lets me sleep by the fire. It's very loud here, with everyone breathing, but I'm "
                "getting used to it. I'm not hungry, thanks, I've got bread in my pack."),
    # Ottavin's crew foreman, the one person out on the mesa
    "na_ledge_foreman": ("narache", "Foreman Kessa Brightrail", "aetherian", F, 4, "down",
                         "Ottavin's asleep on the drafting table, and if you wake him I'll throw you off the ledge "
                         "myself. The span's on schedule. Mind the winch cable, it bites."),
    # Act 4's bridgehead (tools/handbuilt_mulgore_bloodhoof.py): the leaders' seconds dug in at the bridge's end
    "bh_grenna": ("bloodhoof", "War-Captain Grenna Splitjaw", "orc", F, 0, "down",
                  "We hold this end of the bridge, and in the morning we take the town. Get some sleep if you can."),
    "bh_torvah": ("bloodhoof", "Torvah Gloomwalker", "tauren", M, 0, "up",
                  "That's Bloodhoof up there, behind its own wall. I've waited a long time to see it from this close."),
    "bh_keiko": ("bloodhoof", "Keiko Arai", "human", F, 0, "down",
                 "I dreamt about these walls for a week before we got here, and they look exactly how I dreamt them."),
    "bh_ottavin": ("bloodhoof", "Engineer Ottavin Serrane", "aetherian", M, 6, "up",
                   "The engine walked itself over the bridge with the army. She's got one more job in her, and then "
                   "she can rest."),
    "bh_hakan": ("bloodhoof", "Brave-Captain Hakan Duskhorn", "tauren", M, 8, "up",
                 "My grandmother was born in Bloodhoof. I'm going through that gate first, and nobody here is going to "
                 "talk me out of it."),
    "bh_danny": ("bloodhoof", "Danny Whitlock", "human", M, 2, "down",
                 "The letter's up to page six now. I keep it in my pack, in the oilskin, in case the weather turns."),
    "bh_bertrand": ("bloodhoof", "Brother Bertrand Ashford", "human", M, 3, "down",
                    "The wounded tent's ready, and I've got more bandages than I'd like. Pray we don't need them all."),
    "bh_sasha": ("bloodhoof", "Oleksandr Moroz", "human", M, 9, "up",
                 "Every needle I've got is pointing at the middle of that town. There's something under it that's bigger "
                 "than the pits."),
    "bh_caelith": ("bloodhoof", "Magister Caelith Duskwane", "blood_elf", M, 0, "down",
                   "The Grand Magister's door needs an anchor on this side, and the anchor needs that town quiet. I'd "
                   "be grateful if you'd make it quiet."),
    # ---------------------------------------------------------------- Act 5 (docs/mulgore_act5_plan.md)
    # the hub: the leaders' seconds in Bloodhoof's streets once the count's been read
    "bt_grenna": ("bloodhoof", "War-Captain Grenna Splitjaw", "orc", F, 0, "down",
                  "This town's ours, and it's going to stay ours. Now we fill it with the people who should be in it."),
    "bt_torvah": ("bloodhoof", "Torvah Gloomwalker", "tauren", M, 0, "down",
                  "Every lodge that's lit tonight is one more than last night. Keep bringing them home."),
    "bt_keiko": ("bloodhoof", "Keiko Arai", "human", F, 0, "down",
                 "I dream about the fires now, every night, and every night there's one I don't reach in time."),
    "bt_caelith": ("bloodhoof", "Magister Caelith Duskwane", "blood_elf", M, 0, "down",
                   "The door's holding, and it's holding better than I promised. Moroz would have hated how smug I am."),
    "bt_merrit": ("bloodhoof", "Apothecary Merrit Vossel", "forsaken", M, 0, "down",
                  "The jerky was exactly what I feared. I've decided not to tell anyone, and I'd advise you to do the "
                  "same."),
    "bt_sylvorin": ("bloodhoof", "Sylvorin Mossmantle", "night_elf", M, 0, "down",
                    "The grass inside the wall is coming back green. It's slow, and it's the best thing I've seen in "
                    "Mulgore."),
    "bt_thrall": ("bloodhoof", "Thrall", "orc", M, 0, "down",
                  "Four armies came this way, and this is the first one that stopped to build something. That's what "
                  "will take the bluffs."),
    "bt_halyna": ("bloodhoof", "Chief Liquidator Halyna Bondar", "human", F, 4, "down",
                  "My crew's down a chief, and I'm down the best man I ever hired. We keep working. He'd be furious "
                  "if we didn't."),
    # the people you bring home: where they're found, and where they settle
    "qg_kauth": ("ground", "Innkeeper Kauth", "tauren", M, 5, "down",
                 "Keep your voice down, the little ones are finally asleep. Three years I've fed them on whatever I "
                 "could catch."),
    "bt_kauth": ("bloodhoof", "Innkeeper Kauth", "tauren", M, 5, "down",
                 "The west longhouse is an inn again, and the fire's lit. Sit down, eat something, and I'll find you "
                 "a bed."),
    "qg_narm": ("ground", "Narm Skychaser", "tauren", M, 7, "down",
                "Don't touch the totem, and don't ask me to let go of it. If I let go, every grave at Red Rocks opens."),
    "bt_narm": ("bloodhoof", "Narm Skychaser", "tauren", M, 7, "down",
                "The spirits at Red Rocks are quiet, and my hands have stopped shaking. If you fall out there, they'll "
                "send you back here to me."),
    "na_osei": ("narache", "Dr. Amara Osei", "human", F, 2, "down",
                "I was an emergency doctor in Accra, and I've done more surgery out of this wagon than I ever did "
                "there. Hold this, please, and press hard."),
    "et_osei": ("camp", "Dr. Amara Osei", "human", F, 2, "down",
                "The field hospital's open, and it's never empty. Wash your hands before you come in, and don't touch "
                "anything that's labelled."),
    # Bloodhoof's townsfolk, by wave: the first when Kauth's inn opens, the second when the town's standing
    "bt_folk_1": ("bloodhoof", "Mother Ashwind", "tauren", F, 1, "down",
                  "My grandchildren slept under a roof last night for the first time in three years. They wouldn't "
                  "stop talking about it."),
    "bt_folk_2": ("bloodhoof", "Brave Tallgrass", "tauren", M, 2, "down",
                  "I held a ridge for three years with four other braves. Now there's a wall at my back, and I can "
                  "sleep."),
    "bt_folk_3": ("bloodhoof", "Hirsi Stonebull", "tauren", F, 3, "down",
                  "The lake was clear when I was a girl. Somebody will have to tell my children it was ever blue."),
    "bt_folk_4": ("bloodhoof", "Old Rain-on-Stone", "tauren", M, 4, "down",
                  "I'm too old to fight and too stubborn to die. They've given me a broom, and I'm using it."),
    "bt_folk_5": ("bloodhoof", "Kesa Runningwater", "tauren", F, 5, "down",
                  "We found the Wildmane well dry and walked to the Winterhoof one. It took us a year to walk four "
                  "miles."),
    "bt_folk_6": ("bloodhoof", "Marcus Hale", "human", M, 1, "down",
                  "I was a postman in Leeds, and I'm a postman here now. Thrall's lot gave me a satchel and a list of "
                  "names."),
    "bt_folk_7": ("bloodhoof", "Little Fern", "tauren", F, 6, "down",
                  "Mister Narm says the spirits are sleeping now, so I'm allowed to play outside the lodge."),
    "bt_folk_8": ("bloodhoof", "Brave Highcloud", "tauren", M, 6, "down",
                  "The Horn took me in the day I walked through the gate. I'll go up the bluffs when Torvah does."),
    "bt_folk_9": ("bloodhoof", "Sneha Kulkarni", "human", F, 3, "down",
                  "I taught maths in Pune. There are eleven children in this town now, and I've started a class in "
                  "the old council lodge."),
    "bt_folk_10": ("bloodhoof", "Tunka Earthsong", "tauren", M, 3, "down",
                   "My hands remember how to carve, even if I forgot for a while. This town needs totems again."),
    "bt_folk_11": ("bloodhoof", "Gwen Mallory", "human", F, 5, "down",
                   "I came through the door yesterday from Taurajo. Somebody said there were beds here, and there are."),
    # Eclipsed Taurajo's refugees, through Velanthe's door once Bloodhoof's streets are clear
    "et_refugee_1": ("camp", "Weary Brave", "tauren", M, 2, "down",
                     "I walked out of the Rolling Plains with nothing, and they gave me a blanket and a bowl. I'll "
                     "carry a spear for anyone who asks."),
    "et_refugee_2": ("camp", "Hoofless Mother", "tauren", F, 4, "down",
                     "My son's at the hospital tent with a fever. The doctor says he'll live, and I believe her."),
    "et_refugee_3": ("camp", "Tomasz Wrona", "human", M, 4, "down",
                     "I drove a lorry in Gdansk, and now I drive a kodo cart between two camps. It's honestly not so "
                     "different."),
    "et_refugee_4": ("camp", "Sabra Longmane", "tauren", F, 1, "down",
                     "We hid in the wells for three years. It's strange to see the whole sky again, even this one."),
    "et_refugee_5": ("camp", "Quiet Elder", "tauren", M, 6, "down",
                     "I don't talk much since the wells. I'm told it's normal, and that I'll talk again when I'm ready."),
    "et_refugee_6": ("camp", "Bea Lindqvist", "human", F, 2, "down",
                     "I'm a nurse from Gothenburg. Dr. Osei hired me the minute I came through the door."),
    # THE FIVE in the survivors' cave (tools/handbuilt_mulgore_survivors_cave.py; their own art, MW4). Completely gone,
    # harmless and talkative. Nobody says what's going on; the greetings are the suggestion.
    "na_ruth": ("cave", "Ruth Ekstrom", "human", F, 0, "down",
                "What's your name, dear? I'll need it for the register. Everyone's on the register, sooner or later."),
    "na_dev": ("cave", "Dev Malhotra", "human", M, 0, "down",
               "You're new, you haven't been reset yet, I can tell. Don't worry about the hunger meter, it goes back "
               "to full when you respawn, and so does everything else."),
    "na_augie": ("cave", "Augustus Pruitt", "human", M, 0, "down",
                 "We'll say grace in a little while, and you're welcome to join us. I always give thanks for the meal "
                 "by name. It's only right, when you know who you're thankful for."),
    "na_noor": ("cave", "Noor Rahimi", "human", F, 0, "down",
                "Let me see your hands. No, you're fine. It doesn't hurt as much the second time, whatever it is, and "
                "the thigh always comes back first. I don't know why the thigh."),
    "na_joel": ("cave", "Joel Varga", "human", M, 0, "down",
                "Hi, sorry, are you real? My name's Joel. Don't eat anything they give you, please, and don't tell them I "
                "said that."),
    "pt_et_cook": ("camp", "Cook Bear-Eats-Twice", "tauren", M, 9, "down",
                   "Cooking and fishing. Nothing out on the plains is safe to eat until I've had a go at it, and "
                   "even then I'd taste it first. The stream west of here still has fish in it, mostly."),
}
# ---------------------------------------------------------------- ACT 6, the west (docs/mulgore_act6_plan.md)
AMBIENT.update({
    # Wildmane Water Well, Western Mulgore: Sinaya's camp, until it walks home
    "wm_sinaya": ("west", "Sinaya Gloomwalker", "tauren", F, 8, "down",
                  "Someone said last night that Torvah's alive, and I've been sitting by this well since, waiting for "
                  "him to walk out of the grass. He hasn't come yet."),
    "wm_well_folk_1": ("west", "Haloh Wildmane", "tauren", M, 2, "down",
                       "We lived down the well for three years, so the open air's still strange to me. The children "
                       "keep looking up."),
    "wm_well_folk_2": ("west", "Pema Runningstream", "tauren", F, 5, "down",
                       "Sinaya kept us alive. She rationed the water, she buried our dead, and she never once cried "
                       "where anyone could see."),
    "wm_well_folk_3": ("west", "Little Tahu", "tauren", M, 3, "down",
                       "Are you from Bloodhoof? Mother says there's bread in Bloodhoof. I've never had bread."),
    # Gazzik's lookouts in the mine yard
    "wm_lookout_1": ("west", "Lookout Spizz", "goblin", M, 4, "down",
                     "Boss says nobody comes in without his say-so. You've got a lot of friends for somebody without "
                     "his say-so."),
    "wm_lookout_2": ("west", "Lookout Nix", "goblin", F, 2, "down",
                     "Three years and not one raid got through that barricade. Ask anyone in there, they'll tell you "
                     "it's because of the boss."),
    # the Venture Co. Mine
    "vm_gazzik": ("mine", "Foreman Gazzik Sparkvein", "goblin", M, 1, "down",
                  "Forty-five people in this mine, and every one of them breathing. You want to know how, you ask "
                  "the demons. I wouldn't recommend it."),
    "vm_goblin_1": ("mine", "Scrapper Wizzle", "goblin", M, 6, "down",
                    "Don't touch the cart, it's sorted. Scrap on the left, ore on the right, and nothing in the middle."),
    "vm_goblin_2": ("mine", "Cook Fenna", "goblin", F, 3, "down",
                    "There's stew, there's always stew, and we stopped asking what's in it about two years back."),
    "vm_goblin_3": ("mine", "Old Grindle", "goblin", M, 8, "down",
                    "I've worked for the Venture Company for sixty years, and this is the first job where nobody died. "
                    "Funny how it doesn't feel like it."),
    "vm_ines": ("mine", "Ines Carvalho", "human", F, 3, "down",
                "I was a welder in Porto. Now I sleep at the far end of a goblin mine, and I count the bunks every "
                "morning."),
    "vm_miner_1": ("mine", "Theo Brandt", "human", M, 2, "down",
                   "I was an engineer in Munich. Don't ask me about the iron door, ask Ines, because she keeps count."),
    "vm_miner_2": ("mine", "Abena Owusu", "human", F, 4, "down",
                   "We're fourteen now. We were twenty-seven when we came in here."),
    "vm_miner_3": ("mine", "Pavel Novak", "human", M, 5, "down",
                   "Joost would've liked you. He liked anyone who asked questions about rocks."),
    # Bloodhoof, stage 4
    "bt_sinaya": ("bloodhoof", "Sinaya Gloomwalker", "tauren", F, 8, "down",
                  "Torvah's in the hall, and he's always in the hall when I come by. I'm a patient woman, but I didn't "
                  "walk all this way to look at a door."),
    # every bank is MerchantTusk's (Kyle, 14 Dec 2026: "Make it MerchantTusk")
    "bt_banker": ("bloodhoof", "MerchantTusk", "troll", M, 3, "down",
                  "Bloodhoof got its vault back, mon, and it still be only one bank and only one me. Hand me ya things."),
    "pt_bt_smith": ("bloodhoof", "Smith Akosua Darko", "human", F, 4, "down",
                    "Mining, smithing and jewelcrafting. I learned the last two in a goblin mine, so I'm cheap and I "
                    "don't complain about the heat."),
    "pt_bt_engineer": ("bloodhoof", "Engineer Theo Brandt", "human", M, 2, "down",
                       "Engineering, the kind that holds a palisade up. I'll teach you if you promise not to blow up "
                       "anything I've built."),
    "pt_bt_herbs": ("bloodhoof", "Herbalist Rain-on-Stone", "tauren", F, 7, "down",
                    "Herbalism and alchemy. Very little in Mulgore grows clean any more, so I'll teach you what's safe "
                    "to pick and what to burn."),
    "pt_bt_hide": ("bloodhoof", "Tanner Pavel Novak", "human", M, 5, "down",
                   "Skinning, leatherworking and tailoring. I was a cobbler in Brno, and I've got more to teach than "
                   "you'd expect."),
    "bt_miner_1": ("bloodhoof", "Rui Ferreira", "human", M, 1, "down",
                   "First night in a real bed in three years. I didn't sleep, but I didn't care."),
    "bt_miner_2": ("bloodhoof", "Hanne Olsen", "human", F, 6, "down",
                   "We built the crafters' row in a week. Turns out you work faster when nobody's counting the bunks."),
    "bt_goblin_1": ("bloodhoof", "Scrapper Wizzle", "goblin", M, 6, "down",
                    "The boss says we're townsfolk now. I've never been townsfolk. It's mostly being stared at."),
    # Eclipsed Taurajo, stage 4: the market row fills
    "et_market_1": ("camp", "Trader Ossa Brightmane", "tauren", F, 4, "down",
                    "Bloodhoof's buying, Eclipsed Taurajo's selling, and the road between them is almost safe. I "
                    "haven't been this busy since before the eclipse."),
    "et_market_2": ("camp", "Kwadwo Darko", "human", M, 3, "down",
                    "I used to run a market stall in Kumasi, and now I run one under a dark sun. Same haggling, "
                    "stranger customers."),
    "et_market_3": ("camp", "Grizzle Tinwhistle", "goblin", F, 5, "down",
                    "I followed the money in from Ratchet. There's a lot of it, and almost nobody's shooting at it."),
})

#: npc_id -> the quests that must be completed before they're in the camp (world/ambient_npc_manager appears_after)
APPEARS_AFTER = {
    "et_grenna": ["mq_the_turn"], "et_merrit": ["mq_the_turn"], "et_caelith": ["mq_the_turn"],
    "et_keiko": ["mq_the_turn"], "et_sylvorin": ["mq_the_turn"], "et_torvah": ["mq2_hesk_thornmaw"],
    "et_joel": ["mq3_take_joel"], "na_ledge_foreman": ["mq3_steel_for_the_ledge"],
}
APPEARS_AFTER.update({
    "qg_kauth": ["mq5_signal_fires"], "bt_kauth": ["mq5_the_long_walk_home"],
    "qg_narm": ["mq5_signal_fires"], "bt_narm": ["mq5_let_go"],
    "na_osei": ["mq5_signal_fires"], "et_osei": ["mq5_triage"],
    "bt_halyna": ["mq4_the_count"],
})
for _bt in ("bt_grenna", "bt_torvah", "bt_keiko", "bt_caelith", "bt_merrit", "bt_sylvorin", "bt_thrall"):
    APPEARS_AFTER[_bt] = ["mq4_the_count"]
for _i in range(1, 6):
    APPEARS_AFTER[f"bt_folk_{_i}"] = ["mq5_the_long_walk_home"]       # Bloodhoof, stage 2
for _i in range(6, 12):
    APPEARS_AFTER[f"bt_folk_{_i}"] = ["mq5_a_town_standing"]          # Bloodhoof, stage 3
for _i in range(1, 7):
    APPEARS_AFTER[f"et_refugee_{_i}"] = ["mq5_a_town_again"]          # Eclipsed Taurajo, stage 2
for _bh in ("bh_grenna", "bh_torvah", "bh_keiko", "bh_ottavin", "bh_hakan", "bh_danny", "bh_bertrand", "bh_sasha",
            "bh_caelith"):
    APPEARS_AFTER[_bh] = ["mq3_across"]
#: npc_id -> the quests that take them out of the world (world/ambient_npc_manager gone_after): Joel leaves the cave
#: when you take him
GONE_AFTER = {"na_joel": ["mq3_take_joel"], "et_joel": ["mq4_joels_stall"],
              # THE FIVE DEATHS (docs/mulgore_act4_plan.md): gone from the camp and the bridgehead when they fall
              "et_ottavin": ["mq4_ottavins_last_engine"], "bh_ottavin": ["mq4_ottavins_last_engine"],
              "et_hakan": ["mq4_the_breach"], "bh_hakan": ["mq4_the_breach"],
              "et_danny": ["mq4_the_market"], "bh_danny": ["mq4_the_market"],
              "et_bertrand": ["mq4_the_long_night"], "bh_bertrand": ["mq4_the_long_night"],
              "qg_sasha": ["mq4_under_bloodhoof"], "bh_sasha": ["mq4_under_bloodhoof"],
              # Act 5: Dev's gone from the cave the first time you go back; the bridgehead empties into the town;
              # the people you bring home leave where you found them
              "na_dev": ["mq4_the_count"],
              "qg_kauth": ["mq5_the_long_walk_home"], "qg_narm": ["mq5_let_go"], "na_osei": ["mq5_triage"]}
for _bh in ("bh_grenna", "bh_torvah", "bh_keiko", "bh_caelith"):
    GONE_AFTER[_bh] = ["mq4_the_count"]
# Act 7 (docs/mulgore_act7_plan.md): the siege camp at the foot of the bluffs. Grenna falls taking the foot
# (mq7_taking_the_foot), so she's gone from Bloodhoof from then on, and never stands in the camp.
AMBIENT.update({
    "ft_torvah": ("north", "Torvah Gloomwalker", "tauren", M, 0, "down",
                  "I've stood on this ground before, and I said I never would again. The bluffs haven't moved."),
    "ft_thrall": ("north", "Thrall", "orc", M, 0, "down",
                  "Grenna held this ground so the rest of us could stand on it. I'll see it's worth what she paid."),
    "ft_keiko": ("north", "Keiko Arai", "human", F, 0, "down",
                 "I haven't dreamt since we took the foot. I don't know whether that's a good sign."),
    "ft_merrit": ("north", "Apothecary Merrit Vossel", "forsaken", M, 0, "down",
                  "Everything that dies up there gets back up. Professionally, I find that fascinating. Personally, "
                  "I'd like a quieter night."),
    "ft_caelith": ("north", "Magister Caelith Duskwane", "blood_elf", M, 0, "down",
                   "The wards round the camp are mine, and they'll hold. The rises are listening, and I can feel it."),
    "ft_sylvorin": ("north", "Sylvorin Mossmantle", "night_elf", M, 0, "down",
                    "The rises were mesas once, stone and grass. Whatever they've become, it's still growing."),
    "ft_innkeeper": ("north", "Kauth's Cousin Hesh", "tauren", M, 4, "down",
                     "Kauth sent me up with a cookpot and a stack of bedrolls. You can sleep here, if you can sleep "
                     "this close to the bluffs."),
    "ft_brave_1": ("north", "Brave Tohan", "tauren", M, 3, "down",
                   "My father went up those lifts on the second attempt. I'm going up them on the last."),
    "ft_brave_2": ("north", "Grunt Mak'gora", "orc", F, 2, "down",
                   "The War-Captain told me to hold this post, so I'm holding it. She'd have done the same."),
})
for _f in ("ft_torvah", "ft_thrall", "ft_keiko", "ft_merrit", "ft_caelith", "ft_sylvorin", "ft_brave_1", "ft_brave_2"):
    APPEARS_AFTER[_f] = ["mq7_taking_the_foot"]
APPEARS_AFTER["ft_innkeeper"] = ["mq7_the_camp_holds"]
GONE_AFTER["bt_grenna"] = ["mq7_taking_the_foot"]

# Act 6 (docs/mulgore_act6_plan.md): who's out west from the start of the act, who comes home when, and who leaves
for _w in ("wm_sinaya", "wm_well_folk_1", "wm_well_folk_2", "wm_well_folk_3", "wm_lookout_1", "wm_lookout_2",
           "vm_gazzik", "vm_goblin_1", "vm_goblin_2", "vm_goblin_3", "vm_ines", "vm_miner_1", "vm_miner_2",
           "vm_miner_3"):
    APPEARS_AFTER[_w] = ["mq5_a_town_standing"]
for _w in ("wm_sinaya", "wm_well_folk_1", "wm_well_folk_2", "wm_well_folk_3"):
    GONE_AFTER[_w] = ["mq6_sinaya"]
GONE_AFTER["vm_gazzik"] = ["mq6_spare_gazzik", "mq6_kill_gazzik"]
for _w in ("wm_lookout_1", "wm_lookout_2", "vm_goblin_1", "vm_goblin_2", "vm_goblin_3", "vm_ines", "vm_miner_1",
           "vm_miner_2", "vm_miner_3"):
    GONE_AFTER[_w] = ["mq6_the_miners_come_home"]
APPEARS_AFTER.update({
    "bt_sinaya": ["mq6_sinaya"], "bt_banker": ["mq6_a_full_town"],
    "pt_bt_smith": ["mq6_the_miners_come_home"], "pt_bt_engineer": ["mq6_the_miners_come_home"],
    "pt_bt_herbs": ["mq6_a_full_town"], "pt_bt_hide": ["mq6_the_miners_come_home"],
    "bt_miner_1": ["mq6_the_miners_come_home"], "bt_miner_2": ["mq6_the_miners_come_home"],
    "bt_goblin_1": ["mq6_spare_gazzik"],
    "et_market_1": ["mq6_a_full_town"], "et_market_2": ["mq6_a_full_town"], "et_market_3": ["mq6_a_full_town"],
})
MAILBOX = ("mailbox_et_innkeeper", "camp", "Innkeeper Mahkra")


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check():
    from tools.build_tempest_quests import voice_problems
    bad = []
    for key, mod in MAPS.items():
        mine = {k for k, v in list(VENDORS.items()) + list(AMBIENT.items()) if v[0] == key}
        if MAILBOX[1] == key:
            mine.add(MAILBOX[0])
        if mine != set(mod.NPC_POSITIONS):
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(mine ^ set(mod.NPC_POSITIONS))}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        if k != "et_banker":         # MerchantTusk speaks as he does everywhere
            bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    for k in ART_OF:
        if not (ROOT / "assets/npcs/leaders" / ART_OF[k]).is_dir():
            bad.append(f"{k}: no art at assets/npcs/leaders/{ART_OF[k]}")
    return bad


def main():
    bad = check()
    if bad:
        raise SystemExit("FAILED:\n  " + "\n  ".join(bad))
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = 0
    for vid, (key, name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        mod = MAPS[key]
        x, y = mod.NPC_POSITIONS[vid]
        rec = dict(vendor_id=vid, name=name, zone=zone_key(mod.NAME), x=x, y=y, tile_sprite="npc",
                   buys_from_player=True, faction="neutral", gear_level=gl, sells_gear=gear, race=race,
                   gender=gender, appearance_variant=var, facing=facing, greeting=greet)
        rec.update(VENDOR_EXTRA.get(vid, {}))
        if vid in vby:
            safe_update(vby[vid], rec)
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    for nid, (key, name, race, gender, var, facing, greet) in AMBIENT.items():
        mod = MAPS[key]
        x, y = mod.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender,
                   race=race, appearance_variant=var, facing=facing)
        if nid in ART_OF:
            rec["art_of"] = ART_OF[nid]
        if nid in APPEARS_AFTER:
            rec["appears_after"] = list(APPEARS_AFTER[nid])
        if nid in GONE_AFTER:
            rec["gone_after"] = list(GONE_AFTER[nid])
        if nid in CLASS_TRAINERS:
            rec["trains_class"] = "*"
        if nid == "et_banker":
            rec.update(is_banker=True, sprite_scale=2.0)
        if nid == "bt_banker":                       # Act 6: Bloodhoof's own vault (stage 4)
            rec.update(is_banker=True)
        if nid in aby:
            safe_update(aby[nid], rec)
        else:
            ad["npcs"].append(rec)
            made += 1
    box_id, key, keeper = MAILBOX
    x, y = MAPS[key].NPC_POSITIONS[box_id]
    box = dict(npc_id=box_id, name="Mailbox", zone=zone_key(MAPS[key].NAME), x=x, y=y,
               greeting=f"The camp's mailbox. {keeper} still sorts it, eclipse or no eclipse, the same way she "
                        "always has.", facing="down", race="tauren", appearance_variant=0,
               is_mailbox=True, prop="assets/tiles/market/props/mailbox_tauren.png")
    if box_id in aby:
        safe_update(aby[box_id], box)
    else:
        ad["npcs"].append(box)
        made += 1
    ad["npcs"] = [r for r in ad["npcs"] if r.get("npc_id") not in REMOVED]
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)

    td = load("data/travel/travel_data.json")
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    save("data/travel/travel_data.json", td)
    tr = load("data/training/trainers.json")
    for ct in CLASS_TRAINERS:
        tr["class_trainers"].setdefault(ct, "*")
    for gone in REMOVED:
        tr["class_trainers"].pop(gone, None)
        tr["profession_trainers"].pop(gone, None)
    for k, v in TRAINERS.items():
        tr["profession_trainers"][k] = list(v)
    (ROOT / "data/training/trainers.json").write_text(json.dumps(tr, indent=2) + "\n", encoding="utf-8")
    print(f"Mulgore's people: {made} new, {len(AMBIENT) + len(VENDORS) + 1} in all")


if __name__ == "__main__":
    sys.exit(main())
