"""The second helping of Thunvald's crafting (Kyle, 30 Dec 2026: "Have more of each crafting. Don't skimp out."). tools/build_thunvald_crafting.py takes these rows in with its own; nothing's run from here.

Every kind of armor has a piece for every job in it now, each kind of weapon has one that's taught, and enchanting has a scroll for each job on each slot."""
A, W = "armor", "weapon"
S1, S2 = (328, 80, "rare"), (338, 83, "rare")
BS, LW, TA, WW, JC, EN = "blacksmithing", "leatherworking", "tailoring", "woodworking", "jewelcrafting", "engineering"
GEAR = [(*g, None, None) for g in [
    # ---- plate: for hitting with, for standing in, and for looking after people in
    ("thc_stormveined_chestguard", BS, "Stormveined Chestguard", "chest", A, "plate", "strength_crit", S2, "Knock on it and it answers, a few seconds later, from a long way off."),
    ("thc_stormveined_legplates", BS, "Stormveined Legplates", "legs", A, "plate", "strength_hit", S1, "The left one's a bit ahead of the right one. You'll get used to running."),
    ("thc_stormveined_barbute", BS, "Stormveined Barbute", "head", A, "plate", "strength_haste", S1, "Your hair will never be the same."),
    ("thc_starforged_bulwark", BS, "Starforged Bulwark", "chest", A, "plate", "tank", S2, "It came down through four miles of sky and a barn, and it hasn't got a scratch on it."),
    ("thc_starforged_legguards", BS, "Starforged Legguards", "legs", A, "plate", "warden", S1, "You won't be going anywhere quickly. Neither will anything that's in front of you."),
    ("thc_starforged_faceguard", BS, "Starforged Faceguard", "head", A, "plate", "bulwark", S2, "There's a small star in the brow. It's warm when somebody's about to hit you."),
    ("thc_starforged_handguards", BS, "Starforged Handguards", "hands", A, "plate", "tank", S1, "Try not to scratch your nose."),
    ("thc_sunforged_legplates", BS, "Sunforged Legplates", "legs", A, "plate", "plate_healer", S2, "Kneel in them all you like. They're padded, and somebody thought of that."),
    ("thc_sunforged_spaulders", BS, "Sunforged Spaulders", "shoulder", A, "plate", "plate_healer", S1, "Anybody walking behind you can see where they're putting their feet."),
    ("thc_sunforged_crown", BS, "Sunforged Crown", "head", A, "plate", "high_healer", S2, "It isn't for a king. It's for whoever's up first."),
    ("thc_sunforged_sabatons", BS, "Sunforged Sabatons", "feet", A, "plate", "plate_healer", S1, "Snow gives up about a yard in front of you."),
    ("thc_sunforged_girdle", BS, "Sunforged Girdle", "waist", A, "plate", "plate_healer", S1, "It's got a loop for a lantern, and it doesn't need one."),
    # ---- mail
    ("thc_thunderlizard_hauberk", LW, "Thunderlizard Hauberk", "chest", A, "mail", "hunter_crit", S2, "Don't pet it. It isn't alive, but it still doesn't like it."),
    ("thc_thunderlizard_legguards", LW, "Thunderlizard Legguards", "legs", A, "mail", "marksman", S1, "They've got a spring in them that you'd not have had by yourself."),
    ("thc_thunderlizard_handguards", LW, "Thunderlizard Handguards", "hands", A, "mail", "hunter_precise", S1, "Your bowstring hums a little higher."),
    ("thc_thunderlizard_treads", LW, "Thunderlizard Treads", "feet", A, "mail", "sharpshooter", S2, "One footstep, and then the crack, a moment after."),
    ("thc_frostwyrm_coif", LW, "Frostwyrm Coif", "head", A, "mail", "mail_caster", S1, "You can see your breath in it. In June."),
    ("thc_frostwyrm_pauldrons", LW, "Frostwyrm Pauldrons", "shoulder", A, "mail", "mail_caster", S2, "Each of them was one scale. She'd hardly have noticed."),
    ("thc_frostwyrm_legguards", LW, "Frostwyrm Legguards", "legs", A, "mail", "mail_caster", S1, "They were blue before you got cold."),
    ("thc_frostwyrm_grips", LW, "Frostwyrm Grips", "hands", A, "mail", "mail_caster", S2, "Hold a cup of tea, and you've got a cup of cold tea."),
    ("thc_frostwyrm_breastguard", LW, "Frostwyrm Breastguard", "chest", A, "mail", "tide_healer", S2, "It's packed with snow, and it's the good kind, for a sprain."),
    ("thc_frostwyrm_circlet", LW, "Frostwyrm Circlet", "head", A, "mail", "tide_healer", S1, "Cool head. It's what they always ask for."),
    ("thc_frostwyrm_kilt", LW, "Frostwyrm Kilt", "legs", A, "mail", "tide_healer", S2, "It rings, very quietly, like glasses in a cupboard."),
    ("thc_frostwyrm_sabatons", LW, "Frostwyrm Sabatons", "feet", A, "mail", "tide_healer", S1, "You could cross a pond with them, if you kept going."),
    # ---- leather
    ("thc_thunderlizard_mask", LW, "Thunderlizard Mask", "head", A, "leather", "assassin", S2, "It's got the lizard's own expression on it, and he wasn't pleased."),
    ("thc_thunderlizard_shoulderpads", LW, "Thunderlizard Shoulderpads", "shoulder", A, "leather", "skirmisher", S1, "The frills go up when you do."),
    ("thc_thunderlizard_breeches", LW, "Thunderlizard Breeches", "legs", A, "leather", "rogue_crit", S2, "Sit down carefully. Better yet, don't."),
    ("thc_frostwyrm_vest", LW, "Frostwyrm Vest", "chest", A, "leather", "caster_crit", S2, "There's a draft in it that isn't coming from anywhere."),
    ("thc_frostwyrm_cowl", LW, "Frostwyrm Cowl", "head", A, "leather", "arcane_crit", S1, "Everything's a little clearer, and a little farther away."),
    ("thc_frostwyrm_mitts", LW, "Frostwyrm Mitts", "hands", A, "leather", "haste_caster", S1, "You'll want to keep them moving."),
    ("thc_frostwyrm_trousers", LW, "Frostwyrm Trousers", "legs", A, "leather", "spirit_caster", S2, "The knees crackle. It's only ice."),
    ("thc_behemoth_tunic", LW, "Behemoth-Hide Tunic", "chest", A, "leather", "mender", S2, "One hide does eleven people and a tent. This is the bit with the scar on it."),
    ("thc_behemoth_mantle", LW, "Behemoth-Hide Mantle", "shoulder", A, "leather", "mender", S1, "Somebody small could sleep on it, and somebody small has."),
    ("thc_behemoth_gloves", LW, "Behemoth-Hide Gloves", "hands", A, "leather", "healer", S1, "They're as soft as anything, once you've hit them with a mallet for a week."),
    ("thc_behemoth_moccasins", LW, "Behemoth-Hide Moccasins", "feet", A, "leather", "mender", S2, "It didn't make a sound either, and it was as big as a church."),
    ("thc_behemoth_headguard", LW, "Behemoth-Hide Headguard", "head", A, "leather", "bear", S2, "It's mostly forehead."),
    ("thc_behemoth_legguards", LW, "Behemoth-Hide Legguards", "legs", A, "leather", "bear", S1, "You can sit on anything in these. A thistle. A wolf."),
    ("thc_behemoth_shoulders", LW, "Behemoth-Hide Shoulders", "shoulder", A, "leather", "bear", S2, "Go through the door sideways."),
    # ---- cloth
    ("thc_titanweave_trousers", TA, "Titanweave Trousers", "legs", A, "cloth", "caster", S2, "Four inches of thread went into these. It was thick thread."),
    ("thc_titanweave_gloves", TA, "Titanweave Gloves", "hands", A, "cloth", "caster_crit", S1, "They were the ends of the fingers of somebody else's gloves."),
    ("thc_titanweave_boots", TA, "Titanweave Boots", "feet", A, "cloth", "haste_caster", S2, "They're very keen to get where they're going."),
    ("thc_stormweave_cuffs", TA, "Stormweave Cuffs", "wrist", A, "cloth", "precise_caster", S1, "Mind the static. Mind other people's static."),
    ("thc_ghostgauze_robe", TA, "Ghostgauze Robe", "chest", A, "cloth", "high_healer", S2, "You can see the candle through it, if you hold it up. You can see a good deal through it, so there's a lining."),
    ("thc_ghostgauze_veil", TA, "Ghostgauze Veil", "head", A, "cloth", "healer", S2, "Everybody looks a bit better, and that's half of it done."),
    ("thc_ghostgauze_mantle", TA, "Ghostgauze Mantle", "shoulder", A, "cloth", "mender", S1, "It feels like somebody's just put a hand there."),
    ("thc_ghostgauze_cord", TA, "Ghostgauze Cord", "waist", A, "cloth", "spirit_healer", S1, "Tie it twice. It's shy."),
    ("thc_stormweave_robe", TA, "Stormweave Robe", "chest", A, "cloth", "spirit_caster", S2, "The hem's always wet, and it's always just about to clear up."),
    # ---- weapons
    ("thc_stormveined_cleaver", BS, "Stormveined Cleaver", "main_hand", W, "axe_1h", "strength_crit", S1, "It's good for wood, and doors, and arguments."),
    ("thc_stormveined_greataxe", BS, "Stormveined Greataxe", "main_hand", W, "axe_2h", "strength_hit", S2, "Lift with your knees."),
    ("thc_starforged_greatsword", BS, "Starforged Greatsword", "main_hand", W, "sword_2h", "strength_crit", S2, "It leaves a line behind it in the air, for a moment, like a signature."),
    ("thc_starforged_claw", BS, "Starforged Claw", "main_hand", W, "fist_weapon", "assassin", S1, "Three stars fell close together. You can see where this is going."),
    ("thc_starforged_warhammer", BS, "Starforged Warhammer", "main_hand", W, "mace_1h", "tank_weapon", S2, "It's half handle, and it's all business."),
    ("thc_sunforged_spellblade", BS, "Sunforged Spellblade", "main_hand", W, "sword_1h", "caster", S2, "You could read by it, and then you could burn the letter."),
    ("thc_sunforged_athame", BS, "Sunforged Athame", "main_hand", W, "dagger", "caster_crit", S1, "It cuts bread and toasts it."),
    ("thc_sylvanheart_warspear", WW, "Sylvanheart War-Spear", "main_hand", W, "polearm", "trailblazer", S1, "It was a sapling this spring. They grow up so fast."),
    ("thc_sylvanheart_cudgel", WW, "Sylvanheart Greatcudgel", "main_hand", W, "staff", "bear_weapon", S2, "There's a knot in it. It's in the right place."),
    ("thc_sylvanheart_codex", WW, "Sylvanheart Codex", "off_hand", W, "tome", "precise_caster", S2, "It turns over a new leaf by itself. It's an actual leaf."),
    ("thc_sylvanheart_hymnal", WW, "Sylvanheart Hymnal", "off_hand", W, "tome", "healer", S1, "The birds know all of these."),
    ("thc_sylvanheart_bough_wand", WW, "Sylvanheart Bough", "ranged", W, "wand", "healer", S2, "It's still flowering. Shake it gently."),
    ("thc_cloud_piercer", EN, "Cloud-Piercer", "ranged", W, "gun", "sharpshooter", S2, "There's a hole in that cloud. There was a goose behind it."),
    # ---- to wear with it
    ("thc_stormglass_loop", JC, "Stormglass Loop", "ring", A, None, "marksman", S2, "It hums before rain, and before trouble."),
    ("thc_sunstone_signet", JC, "Sunstone Signet", "ring", A, None, "mender", S2, "Press it into the wax, and the wax stays warm."),
    ("thc_moonstone_ring", JC, "Moonstone Ring", "ring", A, None, "spirit_healer", S1, "It's brighter some weeks than others. So are you."),
    ("thc_ruby_warband", JC, "Wyrmheart Band", "ring", A, None, "strength_crit", S2, "It's warm enough to keep your hand from going stiff. That's all most people ever ask of one."),
    ("thc_starforged_gorget", JC, "Starforged Gorget", "neck", A, None, "tank_any", S1, "Chin up. You haven't got a choice."),
    ("thc_opal_pendant", JC, "Cataclysm Pendant", "neck", A, None, "caster_crit", S2, "There's something going on in there, and it's best to leave them to it."),
    ("thc_jade_torc", JC, "Dreamer's Torc", "neck", A, None, "spirit_healer", S1, "You'll sleep well. You'll sleep very well. Take it off if you're on watch."),
    ("thc_ruby_choker", JC, "Wyrmheart Choker", "neck", A, None, "strength_haste", S2, "It's got a pulse, and it isn't yours."),
    ("thc_box_of_weather", EN, "Box of Weather", "trinket", A, None, "haste_caster", S2, "Shake it. If it rattles, that's hail."),
    ("thc_giants_button", TA, "A Giant's Button", "trinket", A, None, "tank_any", S2, "It's off a coat. You've been using it as a shield, and that's fine, nobody's asked for it back."),
    ("thc_hourglass_on_its_side", JC, "Hourglass on Its Side", "trinket", A, None, "healer", S2, "It isn't that you've got more time. It's only that nobody's counting."),
    ("thc_tooth_of_the_wyrm", LW, "Milk Tooth of a Frostwyrm", "trinket", A, None, "strength_crit", S2, "She'd have put it under a pillow. It'd have been a big pillow."),
]]
#: these are made of the new materials too, and by the rule of their names. {id's start: {the old: the new}}, filled in by the builder's own names
MADE = {"thc_moonstone": "sun", "thc_ruby": "star", "thc_opal": "sun", "thc_jade": "sun", "thc_box_of": "star", "thc_hourglass": "sun", "thc_cloud_piercer": "star", "thc_giants_button": "titan", "thc_tooth_of": "wyrm"}


def _p(trig, ch, icd, eid, name, turns, mods, text, stacks=1):
    return {"trigger": trig, "chance": ch, "icd": icd, "describe": text,
            "apply_effect": {"effect_id": eid, "name": name, "effect_type": "buff", "duration": turns, "potency": 0, "stat_mods": mods, "on_target": False, "max_stacks": stacks}}


PROCS = {
    "thc_box_of_weather": {"trigger": "on_damage_cast", "chance": 10, "icd": 4, "splash_damage": {"pct": 0.6, "school": "frost", "max_targets": 2}, "describe": "10% chance on each damaging spell for the lid to come off, and up to 2 other enemies take 60% as much frost damage. Can't happen again for 4 turns."},
    "thc_giants_button": _p("on_damage_taken", 15, 5, "thc_done_up", "Done Up to the Neck", 4, {"damage_taken_pct": -0.08}, "When you're struck you have a 15% chance to do the coat up: 8% less damage taken for 4 turns. Can't happen again for 5 turns."),
    "thc_hourglass_on_its_side": {"trigger": "on_heal_cast", "chance": 15, "icd": 3, "smart_heal_pct": 30, "describe": "15% chance on each heal for there to have been time for another: your most wounded ally is healed for 30% as much. Can't happen again for 3 turns."},
    "thc_tooth_of_the_wyrm": _p("on_crit", 20, 5, "thc_growing_pains", "Growing Pains", 4, {"attack_power": 150}, "Your critical strikes have a 20% chance to bring it on: 150 Attack Power for 4 turns. Can't happen again for 5 turns."),
}
#: (what it goes on, what it's called, skill, stats by weight, what it takes besides the essence)
SCROLLS = [
    ("bracer", "Lantern Cuffs", 329, {"spell_power": 2, "crit_rating": 1}, "LILY"), ("bracer", "Steady Hands", 331, {"healing_power": 2, "spirit": 1}, "FROST"), ("bracer", "Braced Arms", 334, {"stamina": 2, "defense_rating": 1}, "HERB"),
    ("chest", "Held Thunder", 336, {"intellect": 2, "spell_power": 1}, "HERB"), ("chest", "Lungful of Sky", 339, {"healing_power": 2, "mp5": 1}, "FROST"), ("chest", "Four Hearts", 344, {"strength": 1, "agility": 1, "intellect": 1, "stamina": 1}, "GLASS"),
    ("ring", "Quarrel", 340, {"attack_power": 2, "crit_rating": 1}, "STARFALL"), ("ring", "Small Kindness", 341, {"healing_power": 3, "spirit": 1}, "SUNSTONE"), ("ring", "Ballast", 342, {"stamina": 3, "defense_rating": 1}, "GLASS"),
    ("gloves", "Static", 330, {"spell_power": 2, "haste_rating": 1}, "HERB"), ("gloves", "Warm Palms", 333, {"healing_power": 2, "haste_rating": 1}, "LILY"), ("gloves", "Firm Grip", 337, {"stamina": 1, "parry_rating": 1}, "FROST"),
    ("boots", "Long Stride", 331, {"agility": 2, "haste_rating": 1}, "HERB"), ("boots", "Light Landing", 335, {"intellect": 2, "haste_rating": 1}, "FROST"), ("boots", "Quiet Floor", 338, {"spirit": 2, "stamina": 1}, "LILY"),
    ("cloak", "Tailwind", 332, {"agility": 1, "crit_rating": 1}, "HERB"), ("cloak", "Thunderhead", 336, {"spell_power": 2, "spell_hit_rating": 1}, "FROST"), ("cloak", "Storm Shutters", 340, {"stamina": 1, "dodge_rating": 1}, "HERB"),
    ("shield", "Window Shutter", 335, {"healing_power": 2, "mp5": 1}, "LILY"), ("shield", "Weather Glass", 339, {"spell_power": 2, "stamina": 1}, "FROST"),
    ("2h", "Lightning Rod", 341, {"spell_power": 3, "crit_rating": 1}, "GLASS"), ("2h", "Lighthouse", 343, {"healing_power": 3, "spirit": 1}, "SUNSTONE"), ("2h", "Falling Timber", 345, {"agility": 2, "stamina": 1}, "HERB"),
    ("off_hand", "Night Watch", 343, {"healing_power": 2, "spirit": 1}, "SUNSTONE"),
]
#: and three for a weapon, taught at the top of the book
BLADES = {
    "enchant_weapon_hold_the_door": ("Hold the Door", 347, {"trigger": "on_damage_taken", "chance": 12, "icd": 5, "apply_effect": {"effect_id": "thc_hold_the_door", "name": "Hold the Door", "effect_type": "buff", "duration": 3, "potency": 0, "stat_mods": {"armor_pct": 15}, "on_target": False},
                                     "describe": "When you're struck you have a 12% chance to put your shoulder to it: 15% more armor for 3 turns. Can't happen again for 5 turns."}),
    "enchant_weapon_clear_sky": ("Out of a Clear Sky", 348, {"trigger": "on_crit", "chance": 15, "icd": 5, "apply_effect": {"effect_id": "thc_clear_sky", "name": "Out of a Clear Sky", "effect_type": "buff", "duration": 3, "potency": 0, "stat_mods": {"haste_rating": 110}, "on_target": False},
                                 "describe": "Your critical strikes have a 15% chance to come out of a clear sky: 110 Haste Rating for 3 turns. Can't happen again for 5 turns."}),
    "enchant_weapon_deep_well": ("A Bucket From the Deep Well", 349, {"trigger": "on_cast", "chance": 12, "icd": 2, "grant_resource": {"resource": "mana", "amount": 140}, "describe": "12% chance on each spell to bring up a full bucket: 140 mana. Can't happen again for 2 turns."}),
}
#: the other raw stones, out of Kyle's sheets: (stone, the ore it's in, how often, the first cut's skill, and how much harder each one after it is)
STONES = [("gem_astral_moonstone", "ore_stormveined", .035, 330, 3), ("gem_ebon_spinel", "ore_stormveined", .03, 328, 2), ("gem_wyrmheart_ruby", "ore_starforged_iron", .035, 332, 3), ("gem_dreamers_jade", "ore_starforged_iron", .03, 331, 2),
          ("gem_hourglass_topaz", "ore_sunforged_gold", .035, 333, 2), ("gem_cataclysm_opal", "ore_sunforged_gold", .03, 332, 2), ("gem_worldheart_crystal", "ore_starforged_iron", .008, 350, 0)]
#: a fourth rank for every rune that had stopped at three: (family, skill, effects, procs, what it says)
_hit = "on_damage_taken"
RUNES = [
    ("thorns", 326, {"healing_received_pct": -0.10}, [{"trigger": _hit, "chance": 100, "icd": 0, "describe": "Whoever hits you takes 62 damage.", "damage_flat": 62, "school": "physical"}], "Whoever hits you takes 62 damage. But heals on you are 10% weaker."),
    ("ironhide", 328, {"armor": 720, "dodge_rating": -5}, [], "+720 armor. But you dodge 5% less often."),
    ("last_stand", 331, {"low_health_damage_reduction_pct": 0.28, "max_health_pct": -0.07}, [], "Below 35% health you take 28% less damage. But your health is 7% lower."),
    ("rampart", 334, {"magic_damage_taken_pct": 0.07}, [{"trigger": "on_block", "chance": 100, "icd": 0, "describe": "Blocking heals you for 190.", "heal_flat": 190}], "Blocking a hit heals you for 190. But you take 7% more magic damage."),
    ("wild_hide", 337, {"healing_done": -0.10}, "WILD", "While in any shapeshift form, being hit can harden your hide: +850 armor for 2 turns. But your heals are 10% weaker."),
    ("menace", 327, {"threat_generation_pct": 0.8, "all_damage": -0.08}, [], "You make 80% more threat. But you deal 8% less damage."),
    ("steadfast", 329, {"stun_duration_reduction_pct": 0.7, "all_damage": -0.07}, [], "Stuns on you last 70% shorter. But you deal 7% less damage."),
    ("bloodlust", 335, {"max_health_pct": -0.07}, [{"trigger": "on_kill", "chance": 100, "icd": 0, "describe": "A kill grants 290 attack power and 145 spell power for 3 turns.",
                                                   "apply_effect": {"effect_id": "rune_bloodlust", "name": "Bloodlust", "effect_type": "buff", "duration": 3, "stat_mods": {"attack_power": 290, "spell_power": 145}, "on_target": False}}], "Kills grant 290 attack power and 145 spell power for 3 turns. But your health is 7% lower."),
    ("devastation", 339, {"crit_damage_pct": 0.38, "crit_chance": -4}, [], "Your crits do 38% more. But you crit 4% less often."),
    ("sweeping", 332, {"aoe_damage": 0.38, "all_damage": -0.08}, [], "Your area attacks do 38% more. But you deal 8% less damage overall."),
    ("overload", 342, {"all_damage": 0.19, "all_ability_cost_pct": -0.32}, [], "You deal 19% more damage. But abilities cost 32% more."),
    ("piercing", 330, {"spell_penetration": 48, "all_ability_cost_pct": -0.08}, [], "+48 spell penetration: your spells ignore that much resistance. But abilities cost 8% more."),
    ("wellspring", 340, {"spell_damage": -0.07}, [{"trigger": "on_cast", "chance": 10, "icd": 2, "describe": "Your spells can give you 170 mana back.", "grant_resource": {"resource": "mana", "amount": 170}}], "Casting has a chance to give you 170 mana back. But your spells do 7% less damage."),
    ("reaping", 333, {"max_mana_pct": -0.13}, [{"trigger": "on_kill", "chance": 100, "icd": 0, "describe": "Killing an enemy gives you 270 mana.", "grant_resource": {"resource": "mana", "amount": 270}}], "Kills give 270 mana. But your mana pool is 13% smaller."),
    ("condensing", 343, {"rune_condense": 0.42, "all_ability_cost_pct": -0.13}, [], "Your DoTs and HoTs last half as long and do 42% more in total. But abilities cost 13% more."),
    ("lingering", 345, {"rune_linger": 1.5}, [], "Your DoTs and HoTs last 150% longer, each tick a quarter softer."),
    ("atonement", 346, {"healing_done": -0.16}, [{"trigger": "on_damage_cast", "chance": 100, "icd": 0, "describe": "Your damage heals up to two allies for 19% of it.", "splash_heal": {"pct": 0.19, "max_targets": 2}}], "Your damage heals up to two allies for 19% of it. But your heals are 16% weaker."),
    ("blood_pact", 348, {"all_ability_cost_pct": 0.18, "max_health_pct": -0.13}, [], "Abilities cost 18% less. But your health is 13% lower."),
    ("fortune", 326, {"gold_find_pct": 0.5, "all_damage": -0.07}, [], "You find 50% more gold. But you deal 7% less damage."),
]
#: brews: (id, the list it's in, name, kind of thing, category, stats or effect, skill, inputs, the words before the numbers)
MINUTES = 1800
#: each: (list, id, name, type, words, {what's in the record}, bottle, trade, how many, skill, inputs)
_V = {"vial_crystal": 1}
GOODS = [
    # ---- alchemy
    ("elixirs", "thc_elixir_oxs_shadow", "Elixir of the Ox's Shadow", "elixir", "+34 Strength and +50 Attack Power for 30 minutes. Battle elixir: one at a time.", {"buff_category": "battle", "sell_price": 320, "stat_bonuses": {"strength": 34, "attack_power": 50}}, ("sea_elixir_tides", .99, 1.1, .85), "alchemy", 1, 329, {"HERB": 2, "herb_golden_sansam": 2, **_V}),
    ("elixirs", "thc_elixir_keen_gale", "Elixir of the Keen Gale", "elixir", "+34 Agility and +25 Haste Rating for 30 minutes. Battle elixir: one at a time.", {"buff_category": "battle", "sell_price": 320, "stat_bonuses": {"agility": 34, "haste_rating": 25}}, ("sea_elixir_tides", .4, 1.0, 1.1), "alchemy", 1, 333, {"FROST": 2, "herb_golden_sansam": 2, **_V}),
    ("elixirs", "thc_elixir_nine_lamps", "Elixir of Nine Lamps", "elixir", "+66 Spell Power and +12 Spell Hit Rating for 30 minutes. Battle elixir: one at a time.", {"buff_category": "battle", "sell_price": 320, "stat_bonuses": {"spell_power": 66, "spell_hit_rating": 12}}, ("sea_elixir_deep_sight", .77, 1.2, 1.0), "alchemy", 1, 341, {"LILY": 3, "herb_dreamfoil": 2, **_V}),
    ("elixirs", "thc_elixir_still_pond", "Elixir of the Still Pond", "elixir", "+13 Mana every 5 seconds and +22 Spirit for 30 minutes. Guardian elixir: one at a time.", {"buff_category": "guardian", "sell_price": 320, "stat_bonuses": {"mp5": 13, "spirit": 22}}, ("sea_elixir_deep_sight", .5, 1.0, 1.0), "alchemy", 1, 334, {"FROST": 2, "HERB": 1, "herb_dreamfoil": 1, **_V}),
    ("elixirs", "thc_elixir_barn_door", "Elixir of the Barn Door", "elixir", "+45 Stamina and +600 Armor for 30 minutes. Guardian elixir: one at a time.", {"buff_category": "guardian", "sell_price": 320, "stat_bonuses": {"stamina": 45, "armor": 600}}, ("sea_elixir_tides", .08, .7, .8), "alchemy", 1, 339, {"HERB": 2, "FROST": 1, "herb_golden_sansam": 1, **_V}),
    ("elixirs", "thc_elixir_wide_awake", "Elixir of the Wide-Awake", "elixir", "+32 Intellect and +32 Stamina for 30 minutes. Guardian elixir: one at a time.", {"buff_category": "guardian", "sell_price": 320, "stat_bonuses": {"intellect": 32, "stamina": 32}}, ("sea_elixir_deep_sight", .15, 1.3, 1.15), "alchemy", 1, 336, {"LILY": 2, "HERB": 1, "herb_dreamfoil": 1, **_V}),
    ("elixirs", "thc_flask_open_sky", "Flask of the Open Sky", "elixir", "+32 to all five stats for 1 hour. Flask: one at a time.", {"buff_category": "flask", "sell_price": 2600, "effect_duration": 3600, "stat_bonuses": {"strength": 32, "agility": 32, "intellect": 32, "spirit": 32, "stamina": 32}}, ("raid_flask_zero_light", .57, 1.0, 1.25), "alchemy", 1, 350, {"HERB": 6, "FROST": 4, "LILY": 4, "gem_stormglass": 1, **_V}),
    ("status_potions", "thc_potion_thunder_in_a_cup", "Thunder in a Cup", "status_potion", "Drink it quickly: 200 Haste Rating for 5 turns.", {"cooldown_seconds": 30, "sell_price": 420, "apply_effect": {"effect_id": "thc_thunder_cup", "name": "Thunder in a Cup", "effect_type": "buff", "duration": 5, "stat_mods": {"haste_rating": 200}}}, ("sea_potion_kelpheart", .55, 1.1, 1.2), "alchemy", 1, 343, {"HERB": 3, "LILY": 1, **_V}),
    ("status_potions", "thc_potion_mountains_opinion", "The Mountain's Opinion", "status_potion", "You won't be moved: 25% less damage taken for 3 turns.", {"cooldown_seconds": 30, "sell_price": 420, "apply_effect": {"effect_id": "thc_mountains_opinion", "name": "The Mountain's Opinion", "effect_type": "buff", "duration": 3, "stat_mods": {"damage_taken_pct": -0.25}}}, ("sea_potion_sunweed", .07, .6, .75), "alchemy", 1, 344, {"FROST": 3, "HERB": 1, **_V}),
    ("cures", "thc_cure_fresh_air", "Bottled Fresh Air", "cure", "It's from the very top. Clears every poison, disease and curse from whoever drinks it.", {"effect_duration": 0, "sell_price": 260, "cleanse": ["poison", "disease", "curse"]}, ("sea_potion_kelpheart", .52, .3, 1.5), "alchemy", 2, 327, {"HERB": 1, "FROST": 1, **_V}),
    # ---- stones, for the ones who'd sooner not use oil
    ("weapon_oils", "thc_whetstone_starforged", "Starforged Whetstone", "elixir", "Run it down your weapon: +28 Attack Power and +22 Critical Strike Rating for 30 minutes. It takes the place of an oil.", {"buff_category": "oil", "sell_price": 430, "stat_bonuses": {"attack_power": 28, "crit_rating": 22}}, ("blac_x29_brace_55", .6, .5, 1.1), "blacksmithing", 2, 332, {"STAR": 1, "GLASS": 1}),
    ("weapon_oils", "thc_weightstone_sunforged", "Sunforged Weightstone", "elixir", "Set it in the pommel: +24 Stamina and +14 Defense Rating for 30 minutes. It takes the place of an oil.", {"buff_category": "oil", "sell_price": 430, "stat_bonuses": {"stamina": 24, "defense_rating": 14}}, ("blac_x29_brace_40", .12, 1.2, 1.15), "blacksmithing", 2, 336, {"SUN": 1, "SUNSTONE": 1}),
    ("status_potions", "thc_brace_stormveined", "Stormveined Battle Brace", "status_potion", "Snap it shut and dig in: 45% less damage taken for 2 turns.", {"cooldown_seconds": 30, "sell_price": 380, "apply_effect": {"effect_id": "thc_storm_brace", "name": "Battle Brace", "effect_type": "buff", "duration": 2, "stat_mods": {"damage_taken_pct": -0.45}}}, ("blac_x29_brace_55", .56, .9, 1.1), "blacksmithing", 1, 340, {"BAR": 4}),
    # ---- wood
    ("status_potions", "thc_charm_sylvanheart", "Sylvanheart Charm", "status_potion", "It takes the worst of it for you: +60 to every resistance for 10 turns.", {"cooldown_seconds": 5, "sell_price": 360, "apply_effect": {"effect_id": "thc_sylvan_charm", "name": "Sylvanheart Charm", "effect_type": "buff", "duration": 10, "stat_mods": {f"{s}_resistance": 60 for s in ("fire", "frost", "nature", "shadow", "arcane", "holy")}}}, ("wood_x29_arcane_charm_50", .3, 1.0, 1.1), "woodworking", 2, 334, {"PLANK": 3, "HERB": 1}),
    # ---- stones that wake you up
    ("status_potions", "thc_waking_stone", "Stormglass Waking Stone", "status_potion", "Hold it tight. Nothing can stun, root or scare you for 5 turns.", {"cooldown_seconds": 5, "sell_price": 460, "apply_effect": {"effect_id": "thc_waking", "name": "Wide Awake", "effect_type": "buff", "duration": 5, "stat_mods": {"cc_immune": 1}}}, ("jewe_x29_waking_58", .56, 1.1, 1.1), "jewelcrafting", 1, 338, {"GLASS": 1, "BAR": 1}),
    # ---- engineering
    ("explosives", "thc_bomb_thunder_keg", "Thunder-Keg", "explosive", "Light it, roll it, and don't stop to see. Hits every enemy for 1,500 fire damage (more as you level). Uses your turn.", {"effect_value": 1500, "effect_duration": 0, "cooldown_seconds": 30, "sell_price": 1300, "damage_school": "fire"}, ("bomb_goblin_sapper", .57, 1.0, 1.05), "engineering", 2, 342, {"BAR": 3, "part_unstable_trigger": 2}),
    ("explosives", "thc_bomb_starfall", "Starfall Grenade", "explosive", "It comes down after it's gone up. Hits every enemy for 850 fire damage (more as you level) and leaves them burning for 3 turns. Uses your turn.", {"effect_value": 850, "effect_duration": 0, "cooldown_seconds": 30, "sell_price": 1300, "damage_school": "fire", "apply_effect_targets": {"effect_id": "thc_starfall_burn", "name": "Starfall", "effect_type": "dot", "duration": 3, "potency": 190, "damage_school": "fire"}}, ("bomb_deepfire_charge", .62, .8, 1.2), "engineering", 2, 335, {"STAR": 2, "part_unstable_trigger": 1}),
    ("ammos", "thc_arrow_starforged", "Starforged Arrow", "ammo", "They whistle on the way down. Grants +50 Attack Power for 30 minutes. Ammo buff (one pouch at a time).", {"cooldown_seconds": 0, "stack_limit": 200, "sell_price": 1000, "buff_category": "ammo", "stat_bonuses": {"attack_power": 50}}, ("arrow_deepfire", .6, .7, 1.15), "engineering", 200, 330, {"STAR": 1, "PLANK": 2}),
    ("ammos", "thc_shot_sunforged", "Sunforged Shot", "ammo", "It's a bright day for somebody. Grants +50 Attack Power for 30 minutes. Ammo buff (one pouch at a time).", {"cooldown_seconds": 0, "stack_limit": 200, "sell_price": 1000, "buff_category": "ammo", "stat_bonuses": {"attack_power": 50}}, ("shot_brinesilver", .13, 1.4, 1.1), "engineering", 200, 330, {"SUN": 2}),
    ("ammos", "thc_arrow_splitting", "Hail-Head Arrow", "ammo", "Grants +30 Attack Power and +25 Critical Strike Rating for 30 minutes. Ammo buff (one pouch at a time).", {"cooldown_seconds": 0, "stack_limit": 200, "sell_price": 1000, "buff_category": "ammo", "stat_bonuses": {"attack_power": 30, "crit_rating": 25}}, ("arrow_deepfire", .52, .6, 1.3), "engineering", 200, 339, {"BAR": 1, "GLASS": 1, "PLANK": 2}),
    ("gadgets", "thc_device_storm_cables", "Storm-Fed Jumper Cables", "revive", "Clip one end to a cloud. Use it on a fallen ally: they get back up with 70% of their health.", {"effect_value": 70, "effect_duration": 0, "cooldown_seconds": 0, "sell_price": 1500}, ("device_jumper_cables_xl", .57, 1.0, 1.15), "engineering", 1, 344, {"BAR": 4, "GLASS": 1, "part_gear_assembly": 1}),
]
#: id: (name, what it does, the words, the picture it's made from, skill, inputs)
MEALS = {
    "thc_meal_thunder_chops": ("Thunder Chops", {"haste_rating": 30, "stamina": 20}, "They're still jumping.", ("horn_meal_bloodthistle_ribs", .57, .7, 1.05), 332, {"meat_select": 3, "HERB": 1, "salt": 1}),
    "thc_meal_sharp_supper": ("A Sharp Supper", {"attack_power": 34, "crit_rating": 22}, "It's mostly mustard.", ("raid_meal_tidewardens_steak", .13, 1.2, 1.1), 335, {"meat_aged": 3, "cook_spice": 2}),
    "thc_meal_scholars_omelet": ("Scholar's Omelet", {"spell_power": 34, "crit_rating": 22}, "You can fold it, and read it.", ("meal_cooked_x16_pie_59", .15, 1.1, 1.2), 337, {"egg_giant": 2, "FROST": 1, "salt": 1}),
    "thc_meal_shepherds_pot": ("The Shepherd's Pot", {"healing_power": 40, "mp5": 7}, "There's always enough, and nobody's ever caught her adding any.", ("raid_meal_survey_camp_stew", .28, .7, 1.05), 341, {"meat_marbled": 2, "LILY": 1, "cook_water": 1}),
    "thc_meal_wall_of_bread": ("Wall of Bread", {"stamina": 30, "armor": 260}, "You can eat it, or you can get behind it.", ("sea_meal_trevally_steak", .09, .7, 1.1), 343, {"egg_giant": 1, "cook_spice": 1, "salt": 2}),
    "thc_meal_giants_biscuit": ("Half a Giant's Biscuit", {"intellect": 31, "stamina": 31}, "It's got a bite out of it already. You could stand in the bite.", ("cvc_meal_yesterdays_loaf", .1, 1.0, 1.1), 330, {"egg_giant": 1, "HERB": 1, "salt": 1}),
}
DRINKS = {
    "thc_drink_cloud_tea": ("Cloud Tea", {"spirit": 28, "mp5": 9}, "You don't pour it so much as let it out.", ("sea_drink_sunweed_tea", .55, .3, 1.4), 329, {"FROST": 1, "cook_water": 2}),
    "thc_drink_bucket_of_coffee": ("Coffee, by the Bucket", {"haste_rating": 26, "stamina": 14}, "It's a small, for them.", ("cvc_drink_violet_cordial", .07, .8, .7), 334, {"HERB": 1, "cook_water": 2, "cook_spice": 1}),
    "thc_drink_long_table_mead": ("Long Table Mead", {"strength": 20, "agility": 20, "stamina": 14}, "Pass it along when you're done. It's a long table.", ("sea_drink_sunweed_tea", .12, 1.3, 1.05), 338, {"LILY": 1, "cook_water": 2}),
    "thc_drink_northlight_cordial": ("Northlight Cordial", {"spell_power": 36, "mp5": 7}, "It goes green, and then it goes violet, and then it's gone.", ("cvc_drink_violet_cordial", .42, 1.1, 1.2), 340, {"FROST": 1, "LILY": 1, "cook_water": 2}),
}
#: every one of these pieces has a picture of its own: one of the game's for that kind of thing, turned to its material's color. id's start: the color
COLORS = {"thc_stormveined": .58, "thc_starforged": .66, "thc_sunforged": .12, "thc_thunderlizard": .15, "thc_frostwyrm": .57, "thc_behemoth": .06, "thc_titanweave": .09, "thc_ghostgauze": .55, "thc_stormweave": .63, "thc_sylvanheart": .3,
          "thc_cloud_piercer": .57, "thc_stormglass": .55, "thc_sunstone": .13, "thc_moonstone": .6, "thc_ruby": .99, "thc_opal": .07, "thc_jade": .4, "thc_box_of": .56, "thc_giants_button": .1, "thc_hourglass": .14, "thc_tooth_of": .53}
#: the ones where the kind of thing isn't enough to go by: a helm's file doesn't say what it's made of
STARTS = {"thc_stormveined_chestguard": "gear_inv_chest_plate11", "thc_starforged_bulwark": "gear_inv_chest_plate01", "thc_sunforged_legplates": "gear_wow_legs_plate_14", "thc_thunderlizard_hauberk": "gear_inv_chest_chain_13", "thc_frostwyrm_breastguard": "gear_inv_chest_chain_15",
          "thc_behemoth_gloves": "gear_inv_gauntlets_18", "thc_behemoth_mantle": "gear_inv_shoulder_06", "thc_behemoth_shoulders": "gear_inv_shoulder_08", "thc_stormveined_greataxe": "gear_inv_axe_17", "thc_stormveined_cleaver": "gear_inv_axe_23",
          "thc_stormveined_barbute": "gear_inv_helmet_57", "thc_starforged_faceguard": "gear_inv_helmet_23", "thc_sunforged_crown": "gear_epic_fq_starwake_hood", "thc_frostwyrm_coif": "gear_inv_helmet_35", "thc_frostwyrm_circlet": "gear_inv_helmet_24",
          "thc_thunderlizard_mask": "gear_inv_helmet_54", "thc_frostwyrm_cowl": "gear_inv_helmet_26", "thc_behemoth_headguard": "gear_inv_helmet_20", "thc_ghostgauze_veil": "gear_inv_helmet_38", "thc_starforged_claw": "gear_wow_fist_hooked",
          "thc_giants_button": "gear_epic_shield_2", "thc_tooth_of_the_wyrm": "vt_tusk", "thc_hourglass_on_its_side": "hourglass_of_eternity", "thc_box_of_weather": "storm_clouds"}


def color(rid):
    return next(v for k, v in COLORS.items() if rid.startswith(k))


#: what isn't taught: it turns up on somebody in Thunvald, the way that any trade's patterns do (Kyle: about half of a trade's book is taught)
FOUND = {"rc_rune_lingering_4", "rc_rune_atonement_4", "rc_rune_blood_pact_4", "rc_rune_condensing_4", "rc_rune_overload_4", "rc_rune_last_stand_4", *("sea_" + k for k in BLADES),
         *("sea_enchant_" + k for k in ("chest_four_hearts", "2h_lighthouse", "2h_lightning_rod", "2h_falling_timber", "ring_ballast", "ring_quarrel", "ring_small_kindness", "gloves_firm_grip", "off_hand_night_watch", "cloak_storm_shutters")),
         *("jc_cut_" + k for k in ("stormy_astral_moonstone", "lustrous_astral_moonstone", "royal_ebon_spinel", "regal_ebon_spinel", "purified_ebon_spinel", "fluorescent_ebon_spinel", "teardrop_wyrmheart_ruby", "bright_wyrmheart_ruby", "dazzling_dreamers_jade", "sundered_dreamers_jade", "lambent_dreamers_jade", "vivid_dreamers_jade", "rigid_hourglass_topaz", "thick_hourglass_topaz", "quick_hourglass_topaz", "potent_cataclysm_opal", "luminous_cataclysm_opal", "wicked_cataclysm_opal", "veiled_cataclysm_opal", "prismatic_worldheart_crystal"))}
