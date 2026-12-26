"""What each spec's part of the sky holds, second half (see specs_a.py)."""
S = {
"ranger_archery": [
 ("Straight Shafts", "d:precision_shot:12; d:quick_shot:12"),
 ("Notched on Purpose", "d:serrated_shot:15; d:hunting_shot:12"),
 ("The Long Shot", "d:deadshot:22; x:deadshot:20"),
 ("The Whole Quiver", "@hit 18 1 quick_shot+precision_shot > bonus 60")],
"ranger_brigand": [
 ("Whatever's to Hand", "d:wild_strike:10; d:flank:14"),
 ("Dirty Knife", "d:venom_blade:14; d:toxic_dart:14"),
 ("Fire the Cannon", "d:cannon_blast:25; k:cannon_blast:1"),
 ("Leave by the Window", "k:elude:1; @avoid 50 1 > buff dmg 10 2")],
"ranger_farstrider": [
 ("Green Feathers", "d:woodland_arrow:12; d:emerald_arrow:14"),
 ("Bird's-eye", "d:falconstrike:16; c:falconstrike:6"),
 ("Blow the Horn", "l:horn_of_war:1; k:horn_of_war:2"),
 ("Hold the Horn", "h:survival_potion:30; k:survival_potion:3")],
"reaper_domination": [
 ("Held by the Collar", "d:soul_strike:14; d:dreadwake:12"),
 ("Nothing to Bleed", "g:physical_damage_taken_pct:-3; g:armor_pct:4"),
 ("Sit Down", "k:soulshroud:2; p:soulshroud:15"),
 ("Stay Down", "k:eater_of_souls:2; @hurt 20 2 > leech 60")],
"reaper_harvest": [
 ("Whetstone", "d:reap:10; d:slaughter:12"),
 ("The Last Row", "d:cull:18; g:low_health_damage_pct:5"),
 ("Take Them All In", "d:soulslam:20; k:harvest_time:3"),
 ("Take Them One by One", "x:murder:30; @kill 100 0 > reset cull")],
"reaper_soul": [
 ("Thin Places", "d:deathchaser:14; d:corporeal_flay:14"),
 ("Something Left Behind", "d:reliquary_of_the_lost:14; d:soulspear:14"),
 ("Go Through Them", "l:ghostly_weapon:1; d:wraithblade:18"),
 ("Go Around Them", "k:endbringer:4; @crit 25 2 > buff haste 12 2")],
"rogue_assassination": [
 ("Between the Ribs", "d:mutilate:10; c:mutilate:5"),
 ("Second Vial", "d:deadly_poison:15; d:envenom:12"),
 ("Slow Work", "d:rupture:20; d:garrote:20"),
 ("Quick Work", "k:cold_blood:2; x:eviscerate:30")],
"rogue_combat": [
 ("Fair's for Other People", "d:sinister_strike:10; d:riposte:15"),
 ("Both Hands Busy", "g:offhand_damage_pct:10; g:haste:2"),
 ("The Whole Tavern", "l:blade_flurry:1; d:killing_spree:18"),
 ("The One Who Started It", "@crit 30 2 > buff dmg 9 2")],
"rogue_subtlety": [
 ("Hat Over the Lamp", "d:ambush:16; d:garrote:12"),
 ("Soft Boots", "g:dodge:2; d:ghostly_strike:14"),
 ("Dance With Me", "l:shadow_dance:1; k:shadow_dance:2"),
 ("You Never Saw Me", "k:preparation:5; k:shadowstep:2")],
"runemaster_engravement": [
 ("Cut Deep", "d:runeblade:12; d:fist_of_the_ancients:14"),
 ("Ink That Burns", "d:runic_brand:16; d:primordial_blast:10"),
 ("Fists First", "@swing 15 2 > buff dmg 9 2"),
 ("Stone First", "p:guarding_rune:20; k:granite_resolve:1; g:damage_taken_pct:-2")],
"runemaster_glyphic": [
 ("Neat Handwriting", "d:thaumaturgy:10; d:glyphic_ruin:12"),
 ("Underlined Twice", "d:elemental_burst:14; c:elemental_burst:6"),
 ("Write It Large", "d:runic_obliteration:20; d:primordial_pulse:15"),
 ("Write It Fast", "k:glyphic_overload:2; @crit 25 2 > buff haste 12 2")],
"runemaster_riftblade": [
 ("Fire in One Hand", "d:fire_blade:12; d:smolder:12"),
 ("Frost in the Other", "d:frost_blade:12; d:hoarfrost:14"),
 ("Bring Them Together", "d:fracture:22; c:fracture:8"),
 ("Keep Them Apart", "d:hurricane:18; k:augurs_shield:1")],
"shaman_elemental": [
 ("Taste of Copper", "d:lightning_bolt:10; c:lightning_bolt:4"),
 ("Under the Crust", "d:lava_burst:14; d:flame_shock:14"),
 ("It Jumps", "d:chain_lightning:18; t:chain_lightning:1"),
 ("It Strikes Twice", "@hit 15 1 lightning_bolt+chain_lightning > bonus 60")],
"shaman_enhancement": [
 ("Weather Coming In", "d:stormstrike:14; d:lava_lash:14"),
 ("Paws in the Snow", "d:earth_shock:12; k:feral_spirit:2"),
 ("Third Wind", "@swing 14 1 > extra"),
 ("Rock Under the Skin", "g:damage_taken_pct:-4; @hurt 20 3 > buff taken -8 2")],
"shaman_restoration": [
 ("Clear Water", "h:healing_wave:12; $:healing_wave:10"),
 ("Quick Water", "h:riptide:16; $:riptide:15"),
 ("Down the Line", "@heal 25 1 healing_wave+riptide > spread 22"),
 ("Stone in the Stream", "p:earth_shield:20; k:mana_tide_totem:2")],
"starcaller_moon_guard": [
 ("Silver on Steel", "d:moonblade:14; d:starsweep:14"),
 ("Night Watch", "g:armor_pct:4; g:parry:2"),
 ("Half-Moon", "p:moonlit_bulwark:20; k:moonlit_bulwark:2"),
 ("Full Moon", "@avoid 40 1 > bonusarcane 70; d:starburst:15")],
"starcaller_moon_priest": [
 ("High Water at Midnight", "h:prayer_of_elune:16; h:moonwater_blessing:12"),
 ("Cold and Clean", "h:pond:16; $:moonwater_blessing:15"),
 ("Pour It Out", "k:prayer_of_elune:1; @healcrit 60 1 > spread 25"),
 ("Hold It in Both Hands", "p:aegis_of_neptulon:20; g:max_mana_pct:6")],
"starcaller_sentinel": [
 ("Pale Fletching", "d:huntress_shot:10; d:moon_arrow:12"),
 ("Lines Between Them", "d:starfire_shot:14; d:lunar_lance:14"),
 ("Everything Falls", "d:rain_of_comets:20; d:starcall:20"),
 ("One Thing Falls", "x:trueshot:30; d:trueshot:15")],
"starcaller_warden": [
 ("The Glaive Comes Back", "d:sentinel_glaive:14; c:sentinel_glaive:5"),
 ("Lantern Shuttered", "d:umbral_blade:14; d:astral_blade:12"),
 ("Ten Thousand Nights", "l:avatar_of_vengeance:1; k:avatar_of_vengeance:3"),
 ("And One More", "@crit 25 2 > buff dmg 9 2")],
"stormbringer_lightning": [
 ("Hair on End", "d:shock:10; d:electrocute:12"),
 ("Fork in the Road", "d:forked_lightning:16; d:volt:12"),
 ("Bring It Down", "d:arm_of_thorim:20; x:arm_of_thorim:20"),
 ("Bring It Round Again", "@crit 25 1 > turn arm_of_thorim+forked_lightning+electrocute 1")],
"stormbringer_maelstrom": [
 ("Down for the Third Time", "d:drown:16; d:stormflow:14"),
 ("Black Water", "d:torrential_wrath:14; d:deluge:12"),
 ("Swell", "g:aoe_damage:12"),
 ("Undertow", "@hit 20 2 > foe haste -10 2; d:megawatt_missile:15")],
"stormbringer_wind": [
 ("Leaning Into It", "d:freewind:14; d:aeroblast:14"),
 ("Hat Gone", "g:haste:3; d:shock:8"),
 ("The Gale", "d:aeroblast:16; @crit 30 2 > buff haste 14 2"),
 ("The Eye of It", "l:kiss_of_the_clouds:1; l:tailwind:1; g:damage_taken_pct:-3")],
"sun_cleric_blessings": [
 ("Morning, Everyone", "h:illumination:12; h:bless:12"),
 ("Curtains Open", "h:daybreak:18; k:daybreak:1"),
 ("Noon", "h:radiant_cascade:16; @healcrit 60 1 > spread 25"),
 ("Late Afternoon", "h:sunshine:18; l:sunshine:1")],
"sun_cleric_piety": [
 ("Don't Look Straight at It", "d:sunflare:10; d:flash:12"),
 ("Left Out in It", "d:radiant_flame:16; d:sunslam:14"),
 ("High Summer", "d:rapture:22; k:rapture:1"),
 ("Dry Lightning", "d:dawnsear:16; @crit 25 2 > buff haste 12 2")],
"sun_cleric_seraphim": [
 ("Bronze Feathers", "g:armor_pct:4; g:magic_damage_taken_pct:-3"),
 ("The Gavel Comes Down", "d:gavel_of_light:16; d:justicars_wrath:14"),
 ("Wings In", "p:seraphic_bulwark:20; k:seraphic_bulwark:2"),
 ("Wings Out", "k:solar_prayer:3; @hurt 20 2 > leech 60")],
"sun_cleric_valkyrie": [
 ("Who Gets to Stay", "d:glorious_execution:14; c:glorious_execution:5"),
 ("Horse Made of Morning", "d:justice:16; d:radiance:14"),
 ("Down Out of the Sun", "d:valkyrs_calling:25; k:valkyrs_calling:3"),
 ("On Foot, Then", "@swing 15 2 > buff dmg 9 2")],
"templar_crusader": [
 ("Plain Steel", "d:vindication:10; d:argent_blade:12"),
 ("Said Under the Breath", "d:condemn:15; d:chastise:12"),
 ("Down the Middle", "d:scarlet_hammer:22; c:scarlet_hammer:8"),
 ("Round and Round", "d:holy_cleave:16; d:righteous_tempest:20")],
"templar_oathkeeper": [
 ("Kept It This Long", "g:stamina_pct:3; g:parry:2"),
 ("The Vow Has a Weight", "d:sacred_swing:14; d:reckoning:14"),
 ("Bar the Gate", "k:temple_guardian:1; h:temple_guardian:25"),
 ("Hold It Open for Them", "h:benediction:20; @avoid 40 1 > ward 5")],
"templar_zealot": [
 ("Never Tired", "d:righteous_upheaval:14; d:titanstrike:12"),
 ("Louder Every Time", "@crit 25 2 > buff haste 10 2"),
 ("All the Fury of It", "d:divine_fury:22; k:norgannons_wrath:2"),
 ("All the Calm of It", "d:righteous_lunge:18; x:righteous_lunge:20")],
"tideweaver_abyss": [
 ("Where Light Stops", "d:fathom_pressure:12; d:blackwater_lance:12"),
 ("Cold Spot", "d:fathom_spike:15; d:sinking_field:12"),
 ("Let It Crush", "x:blackwater_lance:25; x:fathom_spike:25"),
 ("Let It Hold", "l:benthic_prison:1; k:benthic_prison:1; @hit 20 2 > foe dealt -7 2")],
"tideweaver_leviathan": [
 ("Barnacles", "g:armor_pct:5; g:spirit_pct:2"),
 ("Slow Turning", "d:brine_tremor:14; d:leviathans_grip:12"),
 ("The Shell", "p:coral_plating:20; k:coral_plating:1"),
 ("What's Under the Shell", "k:shed_the_hide:2; g:healing_taken_pct:8")],
"tideweaver_tempest": [
 ("White Horses", "d:shorebreak:14; d:crosscurrent:12"),
 ("Rope Round the Mast", "d:coils_thrash:14; c:coils_thrash:5"),
 ("The Seventh Wave", "d:rogue_wave:22; x:rogue_wave:20"),
 ("The Six Before It", "d:whirlpool:16; d:ebbing_wake:20")],
"tideweaver_wellspring": [
 ("Follow It Downhill", "h:current:14; h:spring_rain:12"),
 ("The Bell Under the Bay", "h:the_bell_mothers_toll:18; k:the_bell_mothers_toll:1"),
 ("Fill Every Cup", "h:over_the_banks:18; h:tidal_bloom:18"),
 ("Fill This One", "h:still_pool:20; c:still_pool:8")],
"tinker_demolition": [
 ("More Powder", "d:bomb_toss:14; d:scrap_shot:10"),
 ("Glue and Nails", "d:sticky_bomb:16; d:spider_bomb:12"),
 ("Oh, That's Loud", "d:hyperblast_barrage:20; k:hyperblast_barrage:1"),
 ("Oh, That's Neat", "d:rocket_launcher:22; c:rocket_launcher:10")],
"tinker_invention": [
 ("Held Together With Tape", "h:zap:12; h:repair_shot:12"),
 ("Read the Label", "h:med_pack:18; k:med_pack:1"),
 ("Smaller Robots", "h:nanobot_reconstruction:18; k:nanobot_swarm:1"),
 ("Bigger Needle", "h:emergency_heal:22; c:emergency_heal:8")],
"tinker_mechanics": [
 ("Oil Every Sunday", "d:spanner_smash:12; d:curb_stomp:14"),
 ("Bolt Something On", "g:pet_damage:8; g:pet_armor:10"),
 ("Red Button", "d:mechsuit_combustion:20; d:mechsuit_laser_beam:20"),
 ("Green Button", "k:mechsuit_form:5; k:build_shield_beacon:3")],
"venomancer_fortitude": [
 ("Shell Before Skin", "g:armor_pct:5; g:max_health_pct:3"),
 ("Don't Lick It", "g:magic_damage_taken_pct:-4"),
 ("Curl Up", "@hurt 20 2 > buff taken -7 2"),
 ("Uncurl", "d:carapace_crash:20; d:chitin_rush:20")],
"venomancer_stalking": [
 ("Eight Good Legs", "d:serpents_fang:14; d:venom_fang:10"),
 ("Under the Lid", "@crit 25 2 > buff dmg 8 2"),
 ("Pounce", "g:crit_damage_pct:10"),
 ("Wrap", "@hit 20 2 > foe taken 5 3")],
"venomancer_venom": [
 ("Milked Twice", "d:rotfang:14; d:facemelter:12"),
 ("Slow Numbness", "g:dot_damage:7"),
 ("Overfull", "d:widowmaker:22; c:widowmaker:8"),
 ("Drip by Drip", "g:dot_damage:7; @hit 15 1 > leech 20")],
"venomancer_vizier": [
 ("The Dose Makes It", "h:mending_mist:15"),
 ("Bitter First", "h:alkahest:16; h:unity:14"),
 ("Breathe It In", "@heal 25 1 > spread 22"),
 ("Sweat It Out", "g:hot_star:12")],
"warlock_affliction": [
 ("Bad Handwriting", "d:corruption:14; d:curse_of_agony:14"),
 ("Wasting", "g:dot_damage:7"),
 ("Slow Rot", "d:unstable_affliction:18; d:haunt:18"),
 ("Fever", "@hit 20 1 > leech 18; d:corruption:12")],
"warlock_demonology": [
 ("Small Print", "g:pet_damage:8; g:pet_health:6"),
 ("Hide Like Theirs", "p:demon_armor:20; g:stamina_pct:3"),
 ("They Work for Me", "g:pet_damage:12; k:metamorphosis:2"),
 ("We Work Together", "g:all_damage:4; g:pet_health:15")],
"warlock_destruction": [
 ("Nothing Subtle", "d:immolate:14; d:shadowburn:12"),
 ("Sparks Off the Horns", "g:crit_damage_spell:10"),
 ("Burn the Lot", "g:aoe_damage:12"),
 ("Burn That One", "d:chaos_bolt:22; c:chaos_bolt:8")],
"warrior_arms": [
 ("Good Steel, Kept Sharp", "d:mortal_strike:12; d:overpower:12"),
 ("Open Old Wounds", "d:rend:16; x:mortal_strike:15"),
 ("Patience", "@avoid 100 0 > buff crit 15 2"),
 ("No Patience", "d:execute:20; g:low_health_damage_pct:6")],
"warrior_fury": [
 ("Both Axes", "d:bloodthirst:12; d:whirlwind:12"),
 ("Red Mist", "@crit 25 2 > buff haste 10 2"),
 ("Won't Lie Down", "@crit 30 1 > leech 25"),
 ("Won't Calm Down", "k:recklessness:3; g:crit_damage_physical:12")],
"warrior_protection": [
 ("Dents Tell a Story", "g:block:2; g:armor_pct:4"),
 ("The Flat of It", "d:devastate:12; d:concussion_blow:16"),
 ("A Door With Legs", "k:shield_wall:3; g:damage_taken_pct:-3"),
 ("Hit Me Again", "@block 40 1 > buff dmg 8 2; g:threat_generation_pct:15")],
"witch_doctor_brewing": [
 ("Stir It Clockwise", "h:loas_brew:12; h:splash_potion:14"),
 ("Two Pinches", "h:ingredient_jungle_shrooms:18; h:mojo_beam:14"),
 ("Feed Them All", "@heal 25 1 > spread 22"),
 ("Strong Stuff", "h:potion_toss:18; c:potion_toss:8")],
"witch_doctor_shadowhunting": [
 ("Bone Tips", "d:malefic_arrow:14; d:spirit_glaive:12"),
 ("Snakes in the Basket", "d:call_of_sseratus:16; d:spirit_eclipse:14"),
 ("Down in the Reeds", "@crit 30 2 > foe taken 6 2"),
 ("Up in the Branches", "@crit 25 2 > buff haste 12 2")],
"witch_doctor_voodoo": [
 ("A Lock of Hair", "d:malefic_wrath:14; d:bad_juju:14"),
 ("Pins", "d:shadowflare:14; c:shadowflare:5"),
 ("Make Him Dance", "@hit 20 2 > foe dealt -8 2"),
 ("Make Him Fall Down", "g:low_health_damage_pct:12")],
"witch_hunter_black_knight": [
 ("Soot on the Crest", "g:parry:2; g:armor_pct:4"),
 ("Swears by Nothing", "d:guard_strike:16; d:noctis_blade:12"),
 ("Visor Down", "@avoid 40 1 > ward 5"),
 ("Visor Up", "@avoid 50 1 > buff dmg 10 2")],
"witch_hunter_boltslinger": [
 ("Oiled Crank", "d:quickdraw:12; d:heartseeking_bolt:14"),
 ("Silver Heads", "g:crit_damage_physical:10"),
 ("Load Two", "@hit 15 1 > bonus 60"),
 ("Load the Big One", "d:grimshade_arbalest:22; c:grimshade_arbalest:8")],
"witch_hunter_houndmaster": [
 ("Fed Before Me", "g:pet_health:12; g:pet_damage:5"),
 ("Good Nose", "d:houndmasters_call:16; d:repulse:14"),
 ("Loose the Lot", "g:pet_damage:15"),
 ("Whistle Them In", "g:all_damage:4; g:pet_armor:15")],
"witch_hunter_inquisition": [
 ("The Question", "d:purifiers_edge:14; d:fiery_judgement:14"),
 ("The Question Again", "@crit 25 2 > foe taken 5 2"),
 ("Hot Irons", "d:torchlight:18; d:shadow_brand:18"),
 ("Cold Patience", "g:crit_damage_pct:12")],
}
