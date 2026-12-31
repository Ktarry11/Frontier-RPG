"""What each spec's part of the sky holds, first half (tools/build_constellation.py reads it; the little language is explained there).
Four lines a spec: two notables, then the two halves of its choice."""
S = {
"barbarian_ancestry": [
 ("Grandfather's Lungs", "d:breath_of_the_north:12; d:hodirs_wrath:12"),
 ("Second Barrel", "@hit 20 2 frozen_tankard+breath_of_the_north > buff dmg 8 2"),
 ("Old Voices", "h:ancestral_roar:25; k:ancestral_roar:1"),
 ("Cold Voices", "d:frozen_tankard:18; @crit 25 2 > foe haste -10 2")],
"barbarian_brutality": [
 ("Heavy End First", "d:smash:10; d:brutal_swing:10"),
 ("Nothing Left Standing", "d:hullbreaker:15; c:hullbreaker:6"),
 ("Storm That Walks", "d:storm_of_steel:20; k:storm_of_steel:1"),
 ("One Clean Blow", "d:decapitate:25; @kill 100 0 > reset decapitate")],
"barbarian_headhunting": [
 ("Long Arm", "d:headhunters_spear:12; d:javelin_toss:12"),
 ("Barbs", "d:gutspiller:14; d:impaling_spear:14"),
 ("Twin Throw", "@hit 20 1 throw_weapon+berserker_axe > bonus 60"),
 ("Marked for the Pot", "@crit 35 2 headhunters_spear+javelin_toss > foe taken 6 3")],
"bloodmage_accursed": [
 ("Longer Nails", "d:claw_sweep:12; d:reave:12"),
 ("Under a Red Moon", "d:bloodmoon_blast:14; c:bloodmoon_blast:5"),
 ("Let It Out", "d:veinburst:18; x:veinburst:20"),
 ("Keep It In", "@crit 30 1 > leech 25")],
"bloodmage_eternal": [
 ("Thick Blood", "g:max_health_pct:4; g:healing_taken_pct:4"),
 ("Howl at Nothing", "k:blood_howl:1; k:night_hunters_howl:1"),
 ("What Won't Die", "@hurt 20 3 > shield 60"),
 ("What Bites Back", "d:bloodfang_bite:20; g:threat_generation_pct:15")],
"bloodmage_fleshweaver": [
 ("Good Stitching", "h:fleshcraft:14; h:sanguine_mend:14"),
 ("Warm to the Touch", "h:hemoglobe:16; l:hemoglobe:1"),
 ("Pass It On", "@hit 25 1 > smart 35"),
 ("Bottled", "@heal 20 1 > shield 25")],
"bloodmage_sanguine": [
 ("Slow Poison, Old Vintage", "d:taldarams_torment:14; d:atheranns_anguish:14"),
 ("Red on the Teeth", "d:vampiric_fang:14; c:vampiric_fang:5"),
 ("Drink Deep", "@crit 35 1 > leech 30"),
 ("Drink Fast", "@crit 25 2 > buff haste 12 2")],
"chronomancer_artificer": [
 ("Finer Cogs", "d:artificers_wand:10; d:crystal_cannon:10"),
 ("The Same Second Twice", "@hit 15 1 crystal_cannon+artificers_wand > bonus 70"),
 ("Wound Tight", "d:shatter_echo:20; k:shatter_echo:1"),
 ("Left Running", "l:singularity_core:1; l:flux_emitter:1; g:haste:3")],
"chronomancer_infinite": [
 ("Loose Thread", "d:melt_reality:14; d:timerend:14"),
 ("Bad Hour", "d:unmake:12; d:anomaly_spike:12"),
 ("Pull It Apart", "d:gravity_bomb:25; k:gravity_bomb:2"),
 ("Pull It Forward", "@hit 15 2 > turn melt_reality+timerend+gravity_bomb 1")],
"chronomancer_time": [
 ("A Minute Spare", "h:epoch:12; h:reverse_wound:12"),
 ("It Hadn't Happened Yet", "h:correct_the_mistake:20; k:correct_the_mistake:1"),
 ("Longer Afternoons", "l:accelerated_recovery:1; h:accelerated_recovery:15"),
 ("Quicker Mornings", "@heal 20 2 > buff haste 10 2")],
"cultist_corruption": [
 ("Whisper Louder", "d:horrorbolt:10; d:shatter_void_rune:12"),
 ("Damp in the Walls", "d:darkwither:14; d:ancient_curse:14"),
 ("Look at It Properly", "d:obliteration_beam:20; c:obliteration_beam:8"),
 ("Don't Look at It", "@hit 20 2 darkwither+ancient_curse+abyssal_decay > foe dealt -8 2")],
"cultist_dreadnought": [
 ("Black Iron", "g:armor_pct:5; g:block:2"),
 ("Heavy Tread", "d:entropic_slam:14; d:dreadfall_tank:14"),
 ("The Wall Has Eyes", "p:bulwark_of_shadow:20; k:bulwark_of_shadow:1"),
 ("The Wall Has Teeth", "@block 40 1 > buff dmg 6 2")],
"cultist_godblade": [
 ("Edge of the Map", "d:netherstrike:12; d:hammer_of_twilight:12"),
 ("Something in the Blade", "@swing 15 2 > buff dmg 8 2"),
 ("Swallowed Star", "d:dreadfall:20; x:dreadfall:20"),
 ("Hungry Star", "d:entropic_strike:16; @hit 20 1 entropic_strike+netherstrike > leech 25")],
"cultist_heretic": [
 ("Kinder Dark", "h:void_embrace:14; h:entropic_host:14"),
 ("What the Curse Owed", "h:devour_curse:18; d:malevolence:12"),
 ("Hold the Door", "p:void_shield:20; $:void_shield:15"),
 ("Open the Door", "@hit 25 1 malevolence+eldritch_shock > smart 40")],
"druid_balance": [
 ("Two Moons Up", "d:starfire:12; c:starfire:5"),
 ("Green Lightning", "d:wrath:10; @crit 25 2 wrath > buff haste 10 2"),
 ("All the Stars at Once", "d:starfall:22; k:starfall:1"),
 ("One Star, Very Near", "d:moonfire:18; d:insect_swarm:18")],
"druid_feral": [
 ("Claws Out", "d:claw:10; d:shred:12"),
 ("Winter Weight", "g:armor_pct:4; g:stamina_pct:3"),
 ("Cat in the Long Grass", "d:rake:20; c:shred:10"),
 ("Bear in the Doorway", "d:maul:15; @hurt 20 2 > buff taken -6 2")],
"druid_restoration": [
 ("Deep Roots", "h:rejuvenation:12; h:regrowth:12"),
 ("New Leaves", "h:wild_growth:15; k:wild_growth:1"),
 ("Everything Grows", "g:hot_star:12"),
 ("One Thing Blooms", "h:swiftmend:25; c:swiftmend:15")],
"felsworn_infernal": [
 ("Green at the Edges", "d:fel_fireball:12; d:felwrath:10"),
 ("The Long Burn", "d:sargeras_embrace:14; d:immolation_aura:14"),
 ("Let It Rain", "d:ruin:20; c:ruin:8"),
 ("Let It Smoulder", "d:bane_of_chaos:22; @hit 15 2 bane_of_chaos+sargeras_embrace > res felfury 10")],
"felsworn_slayer": [
 ("Two Blades, One Grudge", "d:azzinoths_assault:12; d:annihilan_strike:12"),
 ("Hooves on Stone", "d:chaos_rush:14; d:felhoof_charge:14"),
 ("Blind and Better for It", "c:oblivion:10; d:oblivion:12"),
 ("Never Stand Still", "@avoid 50 1 > buff dmg 10 2")],
"felsworn_tyrant": [
 ("Hide Like Slag", "g:magic_damage_taken_pct:-3; g:armor_pct:4"),
 ("Chain on the Neck", "d:felrend:12; d:carve:12"),
 ("Stare Them Down", "d:tyrants_gaze:20; k:tyrants_gaze:1"),
 ("Burn Them Off", "p:hateforged_barrier:20; @hurt 15 2 > bonusfire 60")],
"guardian_gladiator": [
 ("Sand in Their Eyes", "d:centurion_strike:14; c:centurion_strike:5"),
 ("The Crowd Leans In", "@crit 25 3 > buff dmg 8 2"),
 ("Thumbs Down", "d:final_verdict:22; g:low_health_damage_pct:6"),
 ("Encore", "d:press_the_attack:20; k:press_the_attack:2")],
"guardian_inspiration": [
 ("On the Beat", "d:sound_of_war:12; d:ballad_of_steel:12"),
 ("Second Verse", "l:song_of_steel:1; l:inspiring_presence:1"),
 ("Sing It Louder", "d:song_of_battle:18; d:ballad_of_the_dragonslayer:18"),
 ("Sing It Together", "k:voice_of_an_angel:4; k:standard_of_valiance:2")],
"guardian_vanguard": [
 ("Feet Planted", "g:block:2; g:stamina_pct:3"),
 ("Hammer Falls Twice", "d:hammer_of_the_law:16; k:hammer_of_the_law:1"),
 ("Nobody Gets Past", "p:bastion:20; @block 35 1 > ward 4"),
 ("Somebody Has to Go First", "d:bastion_slam:20; h:lionheart:20")],
"hunter_beast_mastery": [
 ("Best of the Litter", "g:pet_damage:8"),
 ("Thick Coat", "g:pet_health:12; g:pet_armor:10"),
 ("Off the Lead", "l:bestial_wrath:1; k:bestial_wrath:1"),
 ("At My Heel", "d:steady_shot:14; d:arcane_shot:14")],
"hunter_marksmanship": [
 ("Wait for It", "d:aimed_shot:14; c:aimed_shot:5"),
 ("Every Arrow Counted", "d:steady_shot:10; $:arcane_shot:15"),
 ("Between Two Heartbeats", "x:aimed_shot:30; x:chimera_shot:30"),
 ("As Fast as I Can Draw", "@crit 30 2 > buff haste 12 2")],
"hunter_survival": [
 ("Good Rope", "d:explosive_trap:14; l:freezing_trap:1"),
 ("Black Feathers", "d:black_arrow:16; d:serpent_sting:12"),
 ("Boom", "d:explosive_shot:20; @crit 25 1 explosive_shot > splash 35"),
 ("Hush", "d:counterattack:25; @hurt 20 2 > buff dodge 8 2")],
"knight_of_xoroth_defiance": [
 ("Hot Shoes", "d:shieldgore:12; d:melt:12"),
 ("Iron and Brimstone", "g:armor_pct:4; g:block_value_pct:6"),
 ("Come and Get Me", "k:sacrificial_circle:2; h:sacrificial_circle:20"),
 ("Come Here", "d:chainwhip:22; g:threat_generation_pct:15")],
"knight_of_xoroth_hellfire": [
 ("Hoofbeats and Sparks", "d:seeking_flame:12; d:hellmaw:12"),
 ("The Coat's on Fire", "d:flames_of_xoroth:16; c:flames_of_xoroth:5"),
 ("All of It at Once", "d:unseal:20; d:flamewrath:20"),
 ("Bank the Coals", "k:demon_heart:2; g:dot_damage:8")],
"knight_of_xoroth_war": [
 ("Run Them Through", "d:gore:12; d:skulltaker:12"),
 ("Sharpened in the Saddle", "d:sever:10; g:armor_penetration_pct:3"),
 ("Bring the Bridge Down", "d:brimstone_bludgeon:25; k:brimstone_bludgeon:1"),
 ("Ride Them Down", "d:warbringer:20; @kill 100 0 > buff dmg 12 2")],
"mage_arcane": [
 ("Doing the Sum Twice", "d:arcane_missiles:12; d:arcane_barrage:10"),
 ("A Tidy Mind", "g:max_mana_pct:5; g:intellect_pct:2"),
 ("Spend It All", "l:arcane_power:1; k:arcane_power:2"),
 ("Waste Nothing", "@crit 40 1 > res mana 2%")],
"mage_fire": [
 ("Matches", "d:fireball:10; c:fireball:4"),
 ("Bigger Matches", "d:pyroblast:14; x:pyroblast:20"),
 ("Stand Well Back", "d:living_bomb:20; @crit 25 1 living_bomb+blast_wave+fire_blast > splash 40"),
 ("Stand Very Close", "d:blast_wave:20; d:dragons_breath:20")],
"mage_frost": [
 ("First Frost", "d:frostbolt:10; c:frostbolt:4"),
 ("Thicker Ice", "p:ice_barrier:15; k:ice_barrier:1"),
 ("Black Ice", "d:deep_freeze:25; x:frostbolt:20"),
 ("White Out", "d:blizzard:20; d:cone_of_cold:20")],
"necromancer_animation": [
 ("Better Bones", "g:pet_damage:8; g:pet_health:6"),
 ("Many Hands", "d:animate_skeletal_archers:16; $:raise_ghoul:20"),
 ("One Big One", "d:animate_bone_wraith:18; g:pet_armor:15"),
 ("Wake the Whole Yard", "k:foul_invocation:3; k:bone_tithe:3")],
"necromancer_death": [
 ("Something Going Round", "d:lichplague:14; d:noxious_corpserot:14"),
 ("Still Warm", "d:corpse_explosion:16; d:plaguebomb:14"),
 ("Catch It from Your Neighbour", "@kill 100 0 > buff dmg 12 3; d:virulency:15"),
 ("It Gets in the Chest", "g:dot_damage:8; @hit 15 2 lichplague+plague_of_undeath+flesh_to_worms > foe dealt -7 2")],
"necromancer_rime": [
 ("Cold Hands", "d:lichfrost:10; d:ice_barrage:12"),
 ("Colder Heart", "d:soulfreeze:15; c:soulfreeze:6"),
 ("Wings of Ice", "d:animate_frost_wyrm:25; k:animate_frost_wyrm:1"),
 ("Grave Under Snow", "d:glacial_impact:20; p:frigid_ward:15")],
"paladin_holy": [
 ("Lamp Oil", "h:holy_light:12; $:holy_light:10"),
 ("A Hand on the Shoulder", "h:flash_of_light:12; c:holy_shock:8"),
 ("Light Enough to Share", "@heal 25 1 holy_light+flash_of_light > spread 20"),
 ("Light Enough to Keep", "@healcrit 100 1 > res mana 3%")],
"paladin_protection": [
 ("Shoulder to It", "g:block:2; g:block_value_pct:6"),
 ("Consecrated Boots", "d:hammer_of_the_righteous:14; d:avengers_shield:14"),
 ("Stand Behind Me", "k:divine_sacrifice:2; p:holy_shield:20"),
 ("Stand With Me", "@block 35 1 > ward 5")],
"paladin_retribution": [
 ("The Sentence", "d:judgement:12; c:judgement:5"),
 ("What Comes After It", "d:hammer_of_wrath:18; d:exorcism:12"),
 ("Swift Justice", "k:divine_storm:1; d:divine_storm:12"),
 ("Slow Justice", "x:crusader_strike:25; x:judgement:25")],
"priest_discipline": [
 ("Say It Again", "h:penance:14; c:penance:6"),
 ("A Firmer Word", "p:power_word_shield:12; $:power_word_shield:15"),
 ("Pain Is Information", "k:pain_suppression:3; g:damage_taken_pct:-3"),
 ("So Is Joy", "k:power_infusion:3; @healcrit 100 1 > shield 25")],
"priest_holy": [
 ("Everybody in the Room", "h:circle_of_healing:14; h:prayer_of_healing:12"),
 ("The Long Night Shift", "h:renew:15; l:renew:1"),
 ("For the Worst of Them", "g:low_health_healing_pct:15"),
 ("For All of Them", "k:prayer_of_healing:1; @healcrit 50 1 > spread 25")],
"priest_shadow": [
 ("Down Under the Words", "d:mind_flay:12; d:mind_blast:12"),
 ("Thinking of You", "d:shadow_word_pain:14; d:vampiric_touch:14"),
 ("Quiet, All of You", "d:mind_sear:22; k:silence:1"),
 ("Quiet, Me", "k:dispersion:3; @hit 20 1 > leech 12")],
"primalist_geomancy": [
 ("Loose Footing", "d:seismic_tremor:14; d:quake:12"),
 ("Quarryman's Eye", "d:stoneshard:14; c:stoneshard:5"),
 ("Bring the Hill", "d:mountain_fury:25; k:mountain_fury:1"),
 ("Bring the Fire Under It", "d:magma_fissure:22; d:geode_barrage:12")],
"primalist_grovekeeper": [
 ("Watered Twice a Day", "h:grove_tender:14; h:sacred_grove:14"),
 ("Rain on the Way", "h:primal_pulse:16; k:primal_pulse:1"),
 ("Tend", "h:hand_of_the_earthmother:15; l:earthmothers_binding:1"),
 ("Prune", "d:seismic_wave:16; @hit 25 1 seismic_wave+seismic_crash > smart 35")],
"primalist_mountain_king": [
 ("Older Than the Road", "g:armor_pct:5; g:max_health_pct:3"),
 ("Hammer and Hill", "d:quake:14; d:terrasurge:14"),
 ("Let It Rest on Me", "p:rock_barrier:20; k:rock_barrier:1"),
 ("Let It Rest on Them", "l:mountain_hammer:1; k:mountain_hammer:1; g:threat_generation_pct:10")],
"primalist_wildwalker": [
 ("Teeth and Totems", "d:totemic_smash:12; d:rylaks_bite:12"),
 ("Smell of Rain", "@crit 25 2 > buff haste 10 2"),
 ("Run with the Pack", "g:pet_damage:15"),
 ("Run Ahead of It", "d:primal_shred:20; d:raptor_talons:15")],
"pyromancer_draconic": [
 ("Old Fire", "d:lava_shard:12; d:dragons_wrath:12"),
 ("Smoke in the Blood", "d:blaze:15; d:dragonfire:12"),
 ("Up High", "d:death_from_above:25; k:death_from_above:1"),
 ("Down Low", "d:flames_of_neltharion:20; c:flames_of_neltharion:8")],
"pyromancer_flameweaving": [
 ("Hearth", "h:cinderheart:12; h:kindle:12"),
 ("The Egg Stays Warm", "h:phoenix_egg:18; k:phoenix_egg:1"),
 ("Bank It for the Night", "h:roaring_pyre:20; l:roaring_pyre:1"),
 ("Blow on It", "h:cleansing_flames:20; @healcrit 60 1 > spread 25")],
"pyromancer_incineration": [
 ("Short Fuse", "d:explode:14; c:explode:5"),
 ("Dry Grass", "d:scalding_brand:15; d:flare_bolt:10"),
 ("One Big Bang", "d:pyroclasm:25; x:pyroclasm:25"),
 ("Several Small Ones", "d:firebomb:16; d:firefall:16; @hit 15 1 > turn explode+firebomb 1")],
"legionnaire_requital": [
 ("Shield Hand", "d:borrowed_blow:14; d:edge_of_the_shield:12"),
 ("Plant Your Feet", "g:block:2; g:armor_pct:4"),
 ("Every Last Copper", "d:settle_up:20; k:everything_you_gave_me:1"),
 ("The Slow Payment", "p:lean_into_it:15; k:take_it_all:2")],
"legionnaire_ravager": [
 ("Through the Door", "d:stave_in:12; d:swing_through:12"),
 ("It Was Falling Anyway", "d:bring_it_down:14; d:one_after_the_other:12"),
 ("The Last Swing", "d:executioners_fall:20; x:executioners_fall:20"),
 ("The Next Swing", "k:headfirst:2; @kill 100 0 > buff dmg 12 2")],
"legionnaire_cataclysm": [
 ("Crack in the Paving", "d:faultline:14; d:cinderfall:12"),
 ("Hold It Till It Hums", "d:force_bolt:14; c:the_long_throw:6"),
 ("All the Weather at Once", "d:chain_discharge:18; k:drop_the_sky:2"),
 ("One Good Throw", "x:the_long_throw:25; d:hurl_the_shield:16")],
}
