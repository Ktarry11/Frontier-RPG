#!/usr/bin/env python3
"""The spellbook refine pass: fewer, better buttons for a turn-based game.

    PYTHONPATH=. python3 tools/refine_class_kits.py [--check]

Kyle, 14 Nov 2026: "we don't need every single ability as they become too heavy. I mean look at
runemaster. So abilities need to be refined for turn based, 'usable while moving' is pointless.
Some CoA are coming off as clunky messes."

So the CoA port is trimmed class by class. For each class below:
  CUT     abilities that leave the game: a near-duplicate of something kept, a stance that repeats
          another stance, a rider that only means something in real time. The entry leaves the
          class file and the spellbook tabs, any talent number that only tuned it goes with it, and
          it is listed in data/reference/retired_abilities.json so an old save drops it off the hotbar.
  REWORD  description fixes, mostly deleting real-time clauses ("Usable while moving.").
  PASSIVE a talent node that used to unlock a cut ability becomes a passive that strengthens what
          is left, so a tree keeps its shape, its tiers and its point count.

Idempotent: running it again changes nothing. --check reports what it would do and exits 1 if
anything is still to be done.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AB = ROOT / "data" / "abilities"
TABS = ROOT / "data" / "spellbook_tabs_coa.json"
TALENTS = ROOT / "data" / "talents"
RETIRED = ROOT / "data" / "reference" / "retired_abilities.json"

#: real-time clauses that mean nothing on a turn-based board
REALTIME = [r"\s*Usable while (?:moving|stealthed|stunned|casting)[^.]*\.",
            r"\s*Cannot move while active[^.]*\.", r"\s*Can be cast while moving[^.]*\."]

def P(name, description, effects, drop_proc=False):
    """A talent node rewritten as a passive."""
    out = {"name": name, "description": description, "node_type": "passive", "effects": effects,
           "_refined": "14 Nov 2026 spellbook refine (tools/refine_class_kits.py)"}
    if drop_proc:
        out["proc"] = None
    return out


CLASSES = {
    "Runemaster": {
        "CUT": {
            # baseline: stances and riders that repeat each other
            "runemaster_weapon_engraving_earth": "five Weapon Engravings is four choices nobody makes; Fire, Ice and Air stay",
            "runemaster_weapon_engraving_water": "five Weapon Engravings is four choices nobody makes; Fire, Ice and Air stay",
            "runemaster_runic_tattoos_frost": "slows attackers, a movement effect; Earth (armour) and Water (mana) stay",
            "runemaster_runic_tattoos_air": "haste again - the Air Engraving already does it",
            "runemaster_palm_sigil_fire": "a next-spell rider that costs a turn to set up; Earth (stun) and Arcane (silence) stay",
            "runemaster_palm_sigil_water": "a next-spell rider that costs a turn to set up; Earth (stun) and Arcane (silence) stay",
            "runemaster_palm_sigil_frost": "a next-spell rider that costs a turn to set up; Earth (stun) and Arcane (silence) stay",
            "runemaster_etching_of_the_dextrous": "+10 Agility to the party when Etching of the Leylines gives +10% to everything",
            "runemaster_inscription_leyline": "a debuff you put on your own ally",
            "runemaster_leyline_adjustment": "a threat redirect at level 60",
            # talent unlocks: a second of something each tree already has
            "runemaster_manuscription": "a second Glyphic AoE beside Primordial Pulse",
            "runemaster_devour_mana": "a mana burn in a game where few enemies run on mana",
            "runemaster_silencing_rune": "a delayed silence zone when Ley Lock already interrupts",
            "runemaster_rune_master": "a third burst cooldown that also says 'cannot move'",
            "runemaster_runic_tempest": "a button that only resets Fist of the Ancients",
            "runemaster_runes_of_quickness": "a second haste aura beside Leyline Disturbance",
            "runemaster_resonance_rune": "an area dispel when Leyfeed already dispels",
            "runemaster_power_engraving": "a third damage zone",
            "runemaster_turbulence": "a second Nature AoE zone beside Hurricane",
            "runemaster_echo_rune": "'warp back to your mark' means nothing on a turn-based board",
            "runemaster_ley_power_riftblade": "a copy of Engravement's Ley Power",
            "runemaster_elder_magi_rune": "a third Riftblade AoE",
            "runemaster_runecarve": "clears Sigils to no purpose",
            "runemaster_aspect_of_the_rune_knight": "an Aspect stance on top of Tattoos and Engravings",
        },
        "REWORD": {},
        "PASSIVE": {
            # Glyphic
            "runemaster_glyphic_manuscription": P("Lingering Script", "Primordial Pulse deals 15% more damage.",
                                                  {"ability_runemaster_primordial_pulse_damage": 0.15}),
            "runemaster_glyphic_devour_mana": P("Leyline Thirst", "Primordial Blast deals 8% more damage.",
                                                {"ability_runemaster_primordial_blast_damage": 0.08}),
            "runemaster_glyphic_silencing_rune": P("Silent Script", "Ley Lock's cooldown is 1 turn shorter.",
                                                   {"ability_runemaster_ley_lock_cooldown": 1}),
            "runemaster_glyphic_rune_master": P("Rune Master", "Your spells have 3% more critical strike chance.",
                                                {"crit_chance_spell": 3.0}),
            # Engravement
            "runemaster_engravement_runic_tempest": P("Ancient Momentum", "Fist of the Ancients' cooldown is 1 turn shorter.",
                                                      {"ability_runemaster_fist_of_the_ancients_cooldown": 1}),
            "runemaster_engravement_leyline_disturbance_boost": P("Quickened Leylines", "Increases your haste by 2.",
                                                                  {"haste": 2.0}),
            "runemaster_engravement_resonance_rune": P("Resonant Wards", "Guarding Rune's cooldown is 20% shorter.",
                                                       {"ability_runemaster_guarding_rune_cooldown_pct": 0.2}),
            "runemaster_engravement_power_engraving": P("Power Engraving", "Your Arcane, Fire, Frost and Nature damage is increased by 4%.",
                                                        {"arcane_fire_frost_nature_damage_pct": 0.04}),
            "runemaster_engravement_rune_of_the_kirin_tor": P("Rune of the Kirin Tor", "Zenith lasts 2 turns longer.",
                                                              {"ability_runemaster_zenith_duration": 2}, drop_proc=True),
            # Riftblade
            "runemaster_riftblade_echo_rune": P("Echoing Ward", "Augur's Shield's cooldown is 20% shorter.",
                                                {"ability_runemaster_augurs_shield_cooldown_pct": 0.2}),
            "runemaster_riftblade_turbulence": P("Gale Force", "Hurricane deals 15% more damage.",
                                                 {"ability_runemaster_hurricane_damage": 0.15}),
            "runemaster_riftblade_aspect_of_the_rune_knight": P("Rune Knight's Bearing", "Increases your maximum Mana by 4%.",
                                                                {"max_mana_pct": 0.04}),
            "runemaster_riftblade_ley_power": P("Riftborn Fury", "Your attacks have 2% more critical strike chance.",
                                                {"crit_chance_physical": 2.0}),
            "runemaster_riftblade_elder_magi_rune": P("Elder Runes", "Hoarfrost deals 10% more damage.",
                                                      {"ability_runemaster_hoarfrost_damage": 0.1}),
            "runemaster_riftblade_runecarve": P("Carved Edge", "Your attacks have 1% more critical strike chance.",
                                                {"crit_chance_physical": 1.0}),
        },
    },
    # Bloodmage had 65 buttons and no talent unlocks - every one of them on every Bloodmage. Four specs
    # (Sanguine caster, Accursed melee, Eternal tank, Fleshweaver healer) each had a second of
    # something. The talents say what each spec is built around (the three Blood Princes, Vampiric
    # Fang, Sanguine Rupture, Crimson Tide), so those stay and the copies beside them go.
    "Bloodmage": {
        "CUT": {
            "bloodmage_transfusion": "a second single-target heal beside Fleshcraft and Sanguine Mend",
            "bloodmage_shadow_howl": "crowd-control immunity again - Blood Craving does it",
            "bloodmage_wicked_howl": "+25% max health again - Eternal Resolve does it",
            "bloodmage_aneurysm": "a 1-turn interrupt beside Hemostasis's 2-turn one",
            "bloodmage_scarlet_delirium": "one of five area DoTs; every spec keeps its own",
            "bloodmage_hypovolemic_shock": "a third single-target DoT",
            "bloodmage_ravenous_bite": "the same leeching bite as Ravenous Strike",
            "bloodmage_bare_fangs": "a threat button beside Eternal's Blood Howl",
            "bloodmage_blood_cursed_armor": "a self armour buff on the healing spec",
            "bloodmage_sacrificial_rite": "a third Sanguine cooldown",
            "bloodmage_puncturing_fangs": "a second plain Accursed strike beside Crimson Maw",
            "bloodmage_hemoburst": "Veinburst again, later",
            "bloodmage_infuse": "a second Fleshweaver DoT beside Vampyr's Kiss",
        },
        "REWORD": {},
        "PASSIVE": {},
        "TALENT_TEXT": {
            "Cursed Strikes": "Increases the damage of Rotclaw by up to 27%.",
        },
    },
    # Witch Hunter: four specs (Black Knight tank, Boltslinger ranged, Houndmaster pets, Inquisition
    # melee), 53 buttons on everyone. Cut what no talent is built around and something else covers.
    "Witch Hunter": {
        "CUT": {
            "witch_hunter_burrow_bolt": "a fourth plain ranged shot",
            "witch_hunter_vampiric_tonic": "an unnamed self-buff no talent touches",
            "witch_hunter_death_trap": "a third trap that is just a DoT",
            "witch_hunter_knights_seal": "a second Black Knight Shadow DoT beside Shadow Brand",
            "witch_hunter_daring_escape": "Vault again, a little bigger",
            "witch_hunter_hunt": "a plain Inquisition strike with nothing of its own",
            "witch_hunter_darkslayers_lantern": "an area stun beside Shadow Trap's",
        },
        "REWORD": {},
        "PASSIVE": {
            "witch_hunter_boltslinger_escape_artist": P("Escape Artist", "Vault's cooldown is 1 turn shorter.",
                                                        {"ability_witch_hunter_vault_cooldown": 0.34}, drop_proc=True),
            "witch_hunter_inquisition_the_hunt_continues": P("The Hunt Continues", "Purifier's Edge costs 15% less Focus.",
                                                             {"ability_witch_hunter_purifiers_edge_cost_pct": 0.05}, drop_proc=True),
            "witch_hunter_inquisition_duskwood_renegade": P("Duskwood Renegade", "Shadowblast deals 6% more damage.",
                                                            {"ability_witch_hunter_shadowblast_damage": 0.02}),
        },
        "TALENT_TEXT": {
            "Calm Under Pressure": "Reduces the cooldown of Stoicism by 39%.",
        },
    },
    # Ranger: 53 buttons. Farstrider alone carried eight party buffs; Brigand four plain strikes.
    "Ranger": {
        "CUT": {
            "ranger_snatch": "a small Attack Power debuff no talent touches",
            "ranger_cutthroat": "a damage-and-stun beside Knockout's interrupt-and-stun",
            "ranger_skirmish": "Elude again (+15% crit)",
            "ranger_backstep": "a smaller Briar Veil",
            "ranger_brutal_shot": "a third Archery area shot between Hunting Shot and Incendiary Shot",
            "ranger_rusty_shiv": "a plain strike beside Wild Strike",
            "ranger_hookshot": "a plain strike with nothing of its own",
            "ranger_outmaneuver": "a plain strike with nothing of its own",
            "ranger_bushwhack": "a damage-and-stun beside Knockout",
            "ranger_battle_prowess": "+2 hit as a party buff, beside four better ones",
            "ranger_defense_of_the_ancients": "a party armour buff on the archer spec",
            "ranger_queldorei_poison": "a second Farstrider DoT beside Thalassian Brand",
            "ranger_falcons_call": "a third slow beside Crippling Shot and Throatpunch",
        },
        "REWORD": {},
        "PASSIVE": {},
        "TALENT_TEXT": {
            "Excessive But Necessary": "Reduces the cooldown of Elude and Knockout by 36%.",
        },
    },
    # Witch Doctor: 50 buttons, six of them personal defensives and five party buffs.
    "Witch Doctor": {
        "CUT": {
            "witch_doctor_mirage": "a fourth personal defensive (threat and dodge)",
            "witch_doctor_slither": "a fifth personal defensive (dodge and haste)",
            "witch_doctor_stasis_ward": "a 1-turn area stun beside Amphibimorph's 2-turn interrupt",
            "witch_doctor_swift_idol": "a small party haste buff nothing is built around",
            "witch_doctor_cursed_effigy": "a party damage-reduction buff beside Frog Bones and Big Bad Voodoo",
            "witch_doctor_shadow_avatar": "a core damage cooldown when every spec has its own",
            "witch_doctor_tiki_splash": "a second party heal beside Splash Potion",
            "witch_doctor_base_beast_blood": "a third party damage-reduction buff",
            "witch_doctor_shadowstalker": "a dodge-and-threat escape on the damage spec",
        },
        "REWORD": {},
        "PASSIVE": {},
    },
    # Barbarian: 46 buttons, six of them single-target throws.
    "Barbarian": {
        "CUT": {
            "barbarian_skull_smash": "the same 1-turn interrupt as Jawbreaker",
            "barbarian_battle_vigor": "a third personal cooldown no talent touches",
            "barbarian_whirling_advance": "a fourth Brutality area swing",
            "barbarian_barbed_spear": "one of six single-target throws",
            "barbarian_spite": "one of six single-target throws",
            "barbarian_ancestral_combat": "a self haste buff beside Ancestral Fury's party one",
            "barbarian_cheers": "a small single-ally buff nothing is built around",
            "barbarian_ale_of_the_god_king": "a Spell Power buff on a class that hits things",
        },
        "REWORD": {},
        "PASSIVE": {},
        "TALENT_TEXT": {
            "Whirling Assault": "Increases the damage of Barbaric Whirl by 15%.",
            "Unified Rage": "Reduces the cooldown of Unbridled Rage by 36% and increases your physical damage by 6%.",
            "No Survivors": "Increases the duration of Maiming Spear and Gutspiller by 2 turns.",
        },
    },
    # Felsworn: 43 buttons, three big damage cooldowns, three interrupts and three DoTs side by side.
    "Felsworn": {
        "CUT": {
            "felsworn_blood_of_mannoroth": "a third damage cooldown beside Inner Demon and Annihilation",
            "felsworn_felbreak": "a 1-turn interrupt beside Whispers of the Pit's 2-turn one",
            "felsworn_skull_of_guldan": "a third personal defensive",
            "felsworn_manaburn": "a mana burn in a game where few enemies run on mana",
            "felsworn_doomscarring": "an armour debuff beside Bane of Frailty",
            "felsworn_manafeed": "a leech nothing is built around",
            "felsworn_felstrike": "a third Infernal DoT",
        },
        "REWORD": {
            "felsworn_fel_fireball": "A slow green ball of fel fire.",
        },
        "PASSIVE": {},
    },
    # Reaper: 49 buttons; three leeches, four personal defensives, two resource taps, two stuns, plain
    # strikes with nothing of their own.
    "Reaper": {
        "CUT": {
            "reaper_soul_harvest": "a second leech beside Soul Strike",
            "reaper_scythe_rush": "a third Soul builder beside Reap and Murder",
            "reaper_soul_shear": "a plain Shadow nuke nothing is built around",
            "reaper_veilwalk": "a 'step half out of the world' escape - movement",
            "reaper_soul_tap": "a mana tap beside Sinister Litany's Soul tap",
            "reaper_ghost_claw": "a slow beside Harvesting Grounds",
            "reaper_jailers_bargain": "a third personal defensive",
            "reaper_shade": "a fourth personal defensive",
            "reaper_masochistic_rage": "a damage cooldown when every spec has its own",
            "reaper_mark_of_terror": "an area stun beside Soulstone Lure",
            "reaper_decimate": "a plain strike with nothing of its own",
            "reaper_sever": "a third leech",
        },
        "REWORD": {},
        "PASSIVE": {},
    },
    # Venomancer: the 'for 2 hrs', 'rush forward', 'pushback' and 'attack speed' text came straight
    # from a real-time game; three ally buffs did one job; webs that root mean nothing here.
    "Venomancer": {
        "CUT": {
            "venomancer_spider_pheromones": "a party Agility buff beside Beetle Pheromones",
            "venomancer_toxic_pheromones": "an ally Spell Power buff beside Beetle Pheromones",
            "venomancer_shadras_boon": "a party Nature Resistance aura",
            "venomancer_venom_shield": "a small magic-damage shield nothing is built around",
            "venomancer_nullifying_venom": "a fourth Venom, slowing casts",
            "venomancer_spindlebind": "webs that root - movement",
        },
        "REWORD": {
            "venomancer_antivenom": "Cure a poison effect on the target, and again over the next few turns.",
            "venomancer_chitin_rush": "Crash into the enemies in front of you. Generates increased threat.",
            "venomancer_debilitating_venom": "Activate Debilitating Venom: your casts have a chance to inject a target and nearby enemies with a crippling venom that slows them.",
            "venomancer_rejuvenating_venom": "Activate Rejuvenating Venom: your casts have a chance to heal your most wounded ally.",
            "venomancer_blight_venom": "Activate Blight Venom: your harmful spells and abilities have a chance to poison an enemy.",
            "venomancer_venomtip_poison": "Spray poison on an enemy and nearby enemies, slowing them.",
            "venomancer_weaver_form": "Shapeshift into Weaver Form, granting periodic mana return.",
            "venomancer_spider_form": "Shapeshift into Spider Form, allowing the use of claw-based abilities and increasing Agility and critical strike chance.",
        },
        "PASSIVE": {},
    },
    # Guardian: 41 buttons; four area swings, three decrees, two taunts, two -damage cooldowns.
    "Guardian": {
        "CUT": {
            "guardian_challenging_cry": "a threat cooldown beside Shield Challenge",
            "guardian_cavalry_charge": "a fourth 3-target swing",
            "guardian_hammer_of_kings": "a core area swing beside Broad Sweep and Sound of War",
            "guardian_liberation": "an ally crowd-control immunity nothing is built around",
            "guardian_heros_decree": "a third decree",
            "guardian_net_throw": "a slow nothing is built around",
            "guardian_glorious_arena": "an area DoT beside Song of Battle",
            "guardian_fearless": "-10% damage taken beside Bastion's -15%",
        },
        "REWORD": {
            "guardian_tower_formation": "Take a braced stance: more Armor and Block, at the cost of a little haste.",
            "guardian_centurion_strike": "A practised, heavy strike - the kind that buys you another turn behind the shield.",
        },
        "PASSIVE": {},
    },
    # Necromancer: 40 buttons; five interrupts and five personal defensives.
    "Necromancer": {
        "CUT": {
            "necromancer_command_hook": "a 1-turn interrupt beside Ghoulify's 2-turn one",
            "necromancer_heartchill": "another 1-turn interrupt",
            "necromancer_bone_tithe": "a third personal defensive",
            "necromancer_fetid_ward": "a fourth personal defensive",
            "necromancer_foul_invocation": "a fifth personal defensive",
            "necromancer_march_of_the_dead": "a fourth Shadow area spell",
        },
        "REWORD": {},
        "PASSIVE": {},
    },
    # Cultist: 73 abilities (30 baseline, 43 from talents). Four Whispers where two do the job, a
    # raid aura, two talents that only unlocked a second copy of a baseline ability, a ground
    # obelisk whose point was movement speed - and a lot of real-time wording.
    "Cultist": {
        "CUT": {
            "cultist_whispers_of_yshaarj": "a third Whisper; Whispers of N'Zoth and C'Thun stay",
            "cultist_greater_whispers_of_cthun": "the raid-wide copy of Whispers of C'Thun",
            "cultist_void_resilience": "a raid Shadow Resistance aura",
            "cultist_tentacle_of_yoggsaron": "a tentacle whose whole effect is +6% healing received",
            "cultist_netherstrike_talent": "a second copy of Netherstrike",
            "cultist_dark_infusion_talent": "a second copy of Dark Infusion",
            "cultist_eldritch_obelisk": "a ground obelisk for tentacle damage and ally movement speed",
        },
        "REWORD": {
            "cultist_sanity_tap": "Regain your sanity, reducing Insanity and restoring a portion of missing mana.",
            "cultist_presence_of_yoggsaron": "Assume a crazed Presence: damage dealt has a chance to deal bonus Shadow damage and slow the target. Only 1 Presence active at a time.",
            "cultist_empires_grasp": "Seize an enemy with the Empire's grasp, wrenching them off balance and slowing them.",
            "cultist_voidborne": "Increase damage dealt and critical strike chance, grant stun immunity, and generate Insanity each turn.",
            "cultist_shatter_void_rune": "Consume a Void Rune to deal Shadow damage to every nearby enemy.",
            "cultist_forbidden_ritual": "Chant a forbidden ritual that shields your whole party.",
            "cultist_summon_faceless_servant": "Summon a minion that raises your party's critical strike chance.",
            "cultist_dreadfall": "A charging strike that deals Shadow damage to the enemies in front of you and generates extra threat.",
            "cultist_dreadfall_tank": "A shield charge that deals Shadow damage to the enemies in front of you and generates extra threat.",
        },
        "PASSIVE": {
            "cultist_godblade_netherstrike": P("Netherstrike Mastery", "Netherstrike deals 10% more damage.",
                                               {"ability_cultist_netherstrike_damage": 0.1}),
            "cultist_heretic_dark_infusion_talent": P("Deep Infusion", "Dark Infusion's cooldown is 1 turn shorter.",
                                                      {"ability_cultist_dark_infusion_cooldown": 1}),
            "cultist_godblade_eldritch_obelisk": P("Eldritch Might", "Hammer of Twilight deals 12% more damage.",
                                                   {"ability_cultist_hammer_of_twilight_damage": 0.12}),
        },
    },
    # Starcaller: 57 abilities. A mount, a sprint, stealth, a tether-and-grip and a knockback came over
    # from a real-time game and do nothing on a turn-based board.
    "Starcaller": {
        "CUT": {
            "starcaller_huntress_saber": "a mount for movement speed and casting on the run",
            "starcaller_shooting_star": "a sprint",
            "starcaller_cosmic_shift": "stealth for an ally, mid-fight",
            "starcaller_bonds_of_justice": "a tether that grips an enemy back to you - positioning",
            "starcaller_stellar_drift": "a slow and a knockback - positioning",
            "starcaller_celestial_mind": "+3 Intellect to the party",
            "starcaller_tidal_rebirth": "a plain heal beside Moonwell Splash and Hand of Elune",
        },
        "REWORD": {
            "starcaller_command": "Taunt an enemy to attack you.",
            "starcaller_moonflow": "Send forth moonwell waters to heal your whole party.",
            "starcaller_starburst": "Smash up to 8 enemies for Arcane damage, scaling with block value and maximum mana, and slowing them. Applies 1 Scattered Star per hit. Double threat while you're tanking.",
            "starcaller_shrouded_stars": "Grant your party a damage reduction buff. Does not stack with similar effects.",
            "starcaller_starlight": "A beam that repeatedly deals Arcane damage to the enemies in its path and slows them.",
            "starcaller_stellar_convergence": "Apply Eclipsing Arrows to your party, letting a Sentinel's Huntress Shot heal them.",
            "starcaller_vigil_of_the_watchers": "Grant your party a critical strike chance buff. Does not stack with similar effects.",
            "starcaller_avatar_of_vengeance": "Transform into an avatar of vengeance, greatly increasing your Intellect.",
        },
        "PASSIVE": {
            "starcaller_warden_bonds_of_justice": P("Bound by Justice", "Astral Blade deals 10% more damage.",
                                                    {"ability_starcaller_astral_blade_damage": 0.1}),
            "starcaller_warden_shooting_star": P("Falling Star", "Sentinel Glaive deals 12% more damage.",
                                                 {"ability_starcaller_sentinel_glaive_damage": 0.12}),
            "starcaller_moon_priest_cosmic_shift": P("Moonwell Depths", "Moonwell Splash heals 10% more.",
                                                     {"ability_starcaller_moonwell_splash_healing": 0.1}),
            "starcaller_sentinel_huntress_saber": P("Huntress's Eye", "Huntress Shot deals 10% more damage.",
                                                    {"ability_starcaller_huntress_shot_damage": 0.1}),
            "starcaller_sentinel_stellar_drift": P("Stellar Fury", "Starcall deals 15% more damage.",
                                                   {"ability_starcaller_starcall_damage": 0.03}),
        },
        "TALENT_TEXT": {
            "Flowing Grace": "Increases Prayer of Elune healing by 2% per rank.",
        },
    },
    # Sun Cleric: a light baseline (19); the talent unlocks carried a blink and a scouting orb.
    "Sun Cleric": {
        "CUT": {
            "sun_cleric_sun_gate": "a forward blink that clears roots - movement",
            "sun_cleric_scrying_orb": "a controllable orb for reconnaissance",
        },
        "REWORD": {
            "sun_cleric_march_of_the_valkyr": "Grant your party a damage buff, and increase your parry chance. Does not stack with similar effects.",
            "sun_cleric_valkyrs_calling": "Soar at a target, untouchable for the moment you are in the air, then land dealing Holy damage to every nearby enemy.",
            "sun_cleric_scroll_of_hope": "Reduce the Magic damage your party takes. Anyone below 35% health during it receives a one-time heal.",
            "sun_cleric_dawnbreak_talent": "Bring down the light of An'she on the battlefield for a few turns. Allies receive increased healing, enemies take increased damage and periodic Solar Flare.",
        },
        "PASSIVE": {
            "sun_cleric_valkyrie_scrying_orb": P("Far Sight", "Justice deals 8% more damage.",
                                                 {"ability_sun_cleric_justice_damage": 0.08}),
            "sun_cleric_piety_sun_gate": P("Gate of the Sun", "Rapture deals 12% more damage.",
                                           {"ability_sun_cleric_rapture_damage": 0.12}),
        },
    },
    # Chronomancer: 49 abilities; four 2-turn stuns, three dispels, five personal or ally shields.
    "Chronomancer": {
        "CUT": {
            "chronomancer_chronostasis": "a single-target slow beside Clasp of Infinity's area one",
            "chronomancer_waves_of_time": "a third Arcane area spell",
            "chronomancer_infinite_shield": "an ally absorb beside Timeguard",
            "chronomancer_temporal_focus": "crowd-control immunity nothing is built around",
            "chronomancer_temporal_anomaly": "a self absorb beside Time Out",
            "chronomancer_slipstream": "a third 2-turn stun",
            "chronomancer_collapse": "a fourth 2-turn stun",
            "chronomancer_timerend": "a third Infinite DoT",
            "chronomancer_displacement": "a magic-only dispel beside Roll Back, which takes magic, poison and disease",
            "chronomancer_continuum_restoration": "a third dispel",
        },
        "REWORD": {},
        "PASSIVE": {},
        "TALENT_TEXT": {
            "Fate Twister": "Reduces the cooldown of Unstable Chronoglass by 51%.",
        },
    },
    # Pyromancer: seven baseline area spells, two mana taps, a 'step'.
    "Pyromancer": {
        "CUT": {
            "pyromancer_circle_of_fire": "a second area burn beside Firestorm",
            "pyromancer_slag_barrage": "another hit-everything Fire spell",
            "pyromancer_ignis_ultimatus": "an area leech; Cleansing Flames does it for Flameweaving",
            "pyromancer_cataclysm": "an area stun beside Meteor's",
            "pyromancer_flame_step": "a one-turn haste-and-immunity 'step'",
            "pyromancer_essence_of_malygos": "a mana tap beside Draconic Invocation",
            "pyromancer_grace_of_alexstrasza": "party crowd-control immunity nothing is built around",
        },
        "REWORD": {},
        "PASSIVE": {},
    },
    # Templar: four Librams and five Testaments; two of each did the same job.
    "Templar": {
        "CUT": {
            "templar_libram_of_fervor": "a stat-conversion Libram nothing is built around",
            "templar_libram_of_tenacity": "-20% physical damage beside Testament of Hope's -20% all damage",
            "templar_spiritual_abdication": "a third personal defensive",
            "templar_mortal_abdication": "a plain strike with nothing of its own",
            "templar_divine_fury": "a third Holy area spell beside Holy Cleave and Reckoning",
            "templar_silverhand_incantation": "an area leech nothing is built around",
        },
        "REWORD": {
            "templar_temple_guardian": "Plant yourself at your allies' side and heal your whole party. Everyone near you is steadier for it.",
        },
        "PASSIVE": {},
    },
    # Knight of Xoroth: plain strikes and a hook with nothing of their own, three personal
    # cooldowns, two imps.
    "Knight of Xoroth": {
        "CUT": {
            "knight_of_xoroth_suffuse": "a small self heal beside Sacrificial Circle",
            "knight_of_xoroth_flesh_hook": "a hook shot nothing is built around",
            "knight_of_xoroth_chainwhip": "a plain strike with nothing of its own",
            "knight_of_xoroth_burning_rage": "a third personal cooldown",
            "knight_of_xoroth_hellfire_bellows": "a second Defiance area burn beside Implosion",
            "knight_of_xoroth_chains_of_xoroth": "an area slow nothing is built around",
            "knight_of_xoroth_decimation": "a crit cooldown beside Burning Blade",
            "knight_of_xoroth_summon_greater_imp": "a second imp beside Call Hellfire Imp",
        },
        "REWORD": {},
        "PASSIVE": {},
    },
    # Stormbringer: one Pressure was pure movement; one Call buffed resistances; 'allied player'.
    "Stormbringer": {
        "CUT": {
            "stormbringer_barometric_pressure": "a Pressure that slows movement and casting speed",
            "stormbringer_call_of_the_lightning": "a third Call, for resistances",
        },
        "REWORD": {
            "stormbringer_call_of_the_storm": "Call upon the power of the storm to empower an ally, increasing their Intellect. Does not stack with Call of the Wind.",
            "stormbringer_call_of_the_wind": "Call upon the power of the wind to empower an ally, restoring mana over time. Does not stack with Call of the Storm.",
            "stormbringer_conjure_storm": "Conjure a storm over the enemy, instantly dealing Nature damage plus additional damage over time.",
            "stormbringer_gust_of_wind": "Send a gust of wind through the enemy line, staggering them and interrupting their current spell cast.",
            "stormbringer_crushing_pressure": "Thicken the air around the target until it can barely stand: it takes 5% more damage from every source. Only 1 Pressure spell can be active at a time.",
            "stormbringer_aeroblast": "Crush an enemy with the weight of the winds, dealing Nature damage now and more next turn.",
        },
        "PASSIVE": {},
    },
    # Tinker: six pets, four party-mana buffs, two armour-pen rounds, and an 'ally' buff that makes
    # them take 75% more magic damage.
    "Tinker": {
        "CUT": {
            "tinker_explosive_augmentation": "an unnamed 'strengthens you' augment",
            "tinker_round_armor_pen": "armour-piercing rounds beside the Piercing Augmentation",
            "tinker_nanobot_recharger": "a second party mana buff beside the Mana Module",
            "tinker_build_replenishment_beacon": "a third party mana buff",
            "tinker_strength_bionics": "an ally 'buff' that makes them take 75% more magic damage",
            "tinker_build_clockwork_assistant": "a sixth pet",
        },
        "REWORD": {
            "tinker_zap": "Fires a zap of electricity that heals an ally. Scales with modifiers to Repair Shot.",
        },
        "PASSIVE": {},
    },
    # Primalist: five Boons (one was movement speed, one resisted fear and charm), two
    # resistance buffs, 'players may only', 'rush forward in a line' and 'spell cast time'.
    "Primalist": {
        "CUT": {
            "primalist_boon_of_the_wolf": "a Boon for movement speed",
            "primalist_boon_of_the_lion": "a Boon that resists fear, charm and sleep",
            "primalist_essence_of_nature": "a single-ally Nature Resistance buff",
        },
        "REWORD": {
            "primalist_primal_instinct": "Invoke a savage instinct on an ally, increasing Attack Power. An ally can only carry one Instinct at a time.",
            "primalist_grove_instinct": "Invoke a calm and earthly instinct on an ally, restoring mana over time. An ally can only carry one Instinct at a time.",
            "primalist_primal_rush": "Crash through the enemy line, striking everyone in your way and generating Rage.",
            "primalist_golem_form": "Shapeshift into an earthen golem, increasing Armor and quickening your spells.",
            "primalist_earthen_avatar": "Take the shape of the earth itself: slower to fall, quicker to strike, and harder to bring down.",
        },
        "PASSIVE": {},
    },
    # The classic nine are WoW Classic kits at Classic sizes; they only needed their real-time
    # words turned into turn-based ones.
    "Rogue": {
        "CUT": {},
        "REWORD": {
            "rogue_slice_and_dice": "Increases your haste for a short time.",
            "rogue_sprint": "Greatly increases your haste for a short time.",
            "rogue_blade_flurry": "For 3 turns your attacks are 20% faster and each hit also strikes a second enemy.",
        },
        "PASSIVE": {},
    },
    "Mage": {
        "CUT": {},
        "REWORD": {
            "mage_icy_veins": "Increases your haste for a short time.",
        },
        "PASSIVE": {},
    },
}


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def dump(p, doc, indent=2):
    p.write_text(json.dumps(doc, indent=indent, ensure_ascii=False) + "\n", encoding="utf-8")


def _drop_from_lists(node, cut, fname, tid):
    """Take cut ids out of any list in a talent node (a proc's ability_filter, a cooldown reset).
    A list left empty means the talent only ever touched cut abilities: that needs a PASSIVE."""
    changed = False
    if isinstance(node, dict):
        for v in node.values():
            changed |= _drop_from_lists(v, cut, fname, tid)
    elif isinstance(node, list):
        if any(isinstance(x, str) and x in cut for x in node):
            kept = [x for x in node if not (isinstance(x, str) and x in cut)]
            if not kept:
                raise SystemExit(f"{fname}: {tid} only names cut abilities {node} - give it a PASSIVE")
            node[:] = kept
            changed = True
        for v in node:
            changed |= _drop_from_lists(v, cut, fname, tid)
    return changed


def strip_realtime(text):
    for pat in REALTIME:
        text = re.sub(pat, "", text)
    return text.strip()


#: Cut on 14 Nov, back as talents in the CoA ports (28 Nov), and kept (Kyle, 14 Dec 2026: "Keep them"). Never cut
#: again and never on the retired list, which would clear them off the hotbar of anyone who talented into them.
KEPT = frozenset({"bloodmage_scarlet_delirium", "chronomancer_timerend", "knight_of_xoroth_chainwhip", "knight_of_xoroth_suffuse", "necromancer_bone_tithe", "necromancer_foul_invocation", "pyromancer_essence_of_malygos", "reaper_jailers_bargain", "reaper_masochistic_rage", "runemaster_elder_magi_rune", "templar_divine_fury", "templar_libram_of_fervor", "templar_libram_of_tenacity", "witch_hunter_burrow_bolt"})


def refine(cls, spec, dry):
    todo = []
    prefix = cls.lower().replace(" ", "_")
    path = AB / f"{prefix}.json"
    doc = load(path)
    cut = {k: v for k, v in spec["CUT"].items() if k not in KEPT}
    keep = [a for a in doc["abilities"] if a["ability_id"] not in cut]
    if len(keep) != len(doc["abilities"]):
        todo.append(f"{cls}: remove {len(doc['abilities']) - len(keep)} abilities")
    for a in keep:
        new = strip_realtime(a.get("description", ""))       # REWORD went in in November, and every line of it has been
        # rewritten since (docs/skill_text_standard.md), so it's kept for the record and never put back
        if new != a.get("description", ""):
            todo.append(f"{cls}: reword {a['name']}")
            a["description"] = new
    doc["abilities"] = keep

    tabs = load(TABS)
    t = tabs.get(cls, {})
    gone = [k for k in t if k in cut]
    if gone:
        todo.append(f"{cls}: {len(gone)} spellbook tab entries")
        for k in gone:
            del t[k]

    talent_docs = {}
    for tp in sorted(TALENTS.glob(f"{prefix}_*.json")):
        td = load(tp)
        changed = False
        for n in td.get("nodes", []):
            if n["talent_id"] in spec["PASSIVE"] and n.get("_refined") is None:
                n.update(spec["PASSIVE"][n["talent_id"]])
                if n.get("proc", 0) is None:
                    del n["proc"]
                changed = True
            eff = n.get("effects") or {}
            had = bool(eff)
            for k in list(eff):
                if any(k.startswith(f"ability_{c}_") for c in cut):
                    del eff[k]
                    changed = True
            if had and not eff and not n.get("proc") and n["talent_id"] not in spec["PASSIVE"]:
                raise SystemExit(f"{tp.name}: {n['talent_id']} only tuned cut abilities - give it a PASSIVE")
            if _drop_from_lists(n, cut, tp.name, n["talent_id"]):
                changed = True
            u = eff.get("unlock_ability")
            if u in cut:
                rep = spec["PASSIVE"].get(n["talent_id"])
                if not rep:
                    raise SystemExit(f"{tp.name}: {n['talent_id']} unlocks cut {u} and has no PASSIVE")
                n.update(rep)
                changed = True
            if "proc" in n and n["proc"] is None:
                del n["proc"]
            txt = spec.get("TALENT_TEXT", {}).get(n.get("name"))
            if txt and n.get("description") != txt:
                n["description"] = txt
                changed = True
        if changed:
            todo.append(f"{cls}: talents in {tp.name}")
            talent_docs[tp] = td

    retired = load(RETIRED) if RETIRED.exists() else {"ids": {}}
    back = [k for k in retired["ids"] if k in KEPT and k.startswith(prefix + "_")]
    if back:
        todo.append(f"{cls}: {len(back)} kept ids off the retired list")
        for k in back:
            del retired["ids"][k]
    new_ret = {k: v for k, v in cut.items() if k not in retired["ids"]}
    if new_ret:
        todo.append(f"{cls}: {len(new_ret)} ids to the retired list")
        retired["ids"].update(new_ret)

    if not dry and todo:
        dump(path, doc)
        dump(TABS, tabs)
        for tp, td in talent_docs.items():
            dump(tp, td)
        retired["_note"] = ("Abilities taken out in the spellbook refine pass (tools/refine_class_kits.py). "
                            "A save that still has one on its hotbar drops it on load.")
        dump(RETIRED, retired)
    return todo


def main():
    dry = "--check" in sys.argv
    todo = []
    for cls, spec in CLASSES.items():
        todo += refine(cls, spec, dry)
    for t in todo:
        print(" ", t)
    print(f"{len(todo)} change(s) {'to make' if dry else 'made'}")
    return 1 if (dry and todo) else 0


if __name__ == "__main__":
    sys.exit(main())
