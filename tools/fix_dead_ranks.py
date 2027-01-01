#!/usr/bin/env python3
"""Every rank of a talent buys something (31 Dec 2026; one-off, safe to run again).

A cooldown is whole turns, so "6% shorter a rank" on a three-turn skill was 0/0/1/1/1 turns: four points out of five did nothing. Each of those talents keeps its
cooldown and its skills are also a little stronger, or a little cheaper when there's no damage in them, with every point. The pairs that took a cooldown below
its one-turn floor between them are cut to fit. And twelve trees had two talents with one name; the one that doesn't teach the skill has a name of its own.

    PYTHONPATH=. python3 tools/fix_dead_ranks.py        tools/qa_talent_words.py holds it
"""
import glob
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ADD = {
    "sun_cleric_seraphim_seraphim_20": {"ability_sun_cleric_gavel_of_light_damage": .02},
    "cultist_dreadnought_shadowy_symbiosis": {"ability_cultist_void_strikes_damage": .02},
    "tinker_mechanics_bombs_bombs": {"ability_tinker_sticky_bomb_damage": .03},
    "witch_hunter_boltslinger_escape_artist": {"dodge": 1.0},
    "sun_cleric_valkyrie_solar_crusader": {"ability_sun_cleric_dawn_cost_pct": .05},
    "stormbringer_wind_child_of_the_storm": {"ability_stormbringer_razorwind_cost_pct": .05, "ability_stormbringer_gust_of_wind_cost_pct": .05},
    "shaman_elemental_reverberation": {"ability_shaman_earth_shock_damage": .02, "ability_shaman_flame_shock_damage": .02, "ability_shaman_frost_shock_damage": .02},
    "ranger_brigand_excessive_but_necessary": {"ability_ranger_elude_cost_pct": .05, "ability_ranger_knockout_cost_pct": .05},
    "chronomancer_time_cycling_aeons": {f"ability_chronomancer_aeon_of_{x}_cost_pct": .05 for x in ("protection", "renewal", "oblivion")},
    "knight_of_xoroth_war_ripper": {"ability_knight_of_xoroth_gore_damage": .03},
    "knight_of_xoroth_war_screamin_demon": {"ability_knight_of_xoroth_unleash_pestilence_damage": .03},
    "witch_hunter_houndmaster_reload": {"ability_witch_hunter_quickdraw_damage": .03},
    "cultist_corruption_glimpse_of_madness": {"ability_cultist_obliteration_beam_damage": .02},
    "cultist_corruption_shatter_void_rune": {"ability_cultist_shatter_void_rune_damage": .05},
    "reaper_soul_reaver": {f"ability_reaper_{x}_damage": .03 for x in ("soulslam", "spectre_stride", "requiem")},
    "templar_oathkeeper_justicar_of_the_light": {"ability_templar_benediction_healing": .03},
    "ranger_farstrider_forest_fighter": {"ability_ranger_woodland_arrow_damage": .03, "ability_ranger_emerald_arrow_damage": .03},
    "pyromancer_flameweaving_flame_bonding": {"ability_pyromancer_inferno_barrier_cost_pct": .05},
    "ranger_archery_mortal_shots": {"ability_ranger_skullpiercer_damage": .03},
    "sun_cleric_piety_sunburn": {"ability_sun_cleric_rapture_damage": .02},
    "pyromancer_draconic_ascender": {"ability_pyromancer_dragon_leap_damage": .03},
    "runemaster_glyphic_expert_elementalist": {"ability_runemaster_elemental_burst_damage": .02, "ability_runemaster_glyphic_ruin_damage": .02},
    "stormbringer_maelstrom_washed_away": {"ability_stormbringer_drown_damage": .03},
    "guardian_vanguard_battle_wary": {"ability_guardian_advance_damage": .03, "ability_guardian_battle_rush_damage": .03},
    "templar_zealot_battle_hardened": {"ability_templar_righteous_upheaval_damage": .03},
}
SET = {
    "pyromancer_incineration_roasted_alive": {"ability_pyromancer_fired_up_cooldown_pct": .1},
    "paladin_protection_improved_hammer_of_justice": {"ability_paladin_hammer_of_justice_cooldown": 1},
    "paladin_protection_sacred_duty": {"ability_paladin_divine_shield_cooldown": 1},
    "shaman_elemental_booming_echoes": {"ability_shaman_flame_shock_cooldown": None, "ability_shaman_frost_shock_cooldown": .5},
}
CHANCE = {"primalist_geomancy_volcanic_blast": 34, "primalist_grovekeeper_power_hammer": 34}
SAY = {
    "reaper_harvest_extinction": "Your critical strikes have a 10/20/30% chance to let your next Slaughter be used on a target at any health.",
    "ranger_archery_silent_but_deadly": "Your ranged attacks have a 7/14/21% chance to let your next Deadshot be used on a target at any health.",
}
NAMES = {
    "cultist_heretic_instill_despair": "Draining Despair", "barbarian_brutality_storm_of_steel": "Improved Storm of Steel",
    "knight_of_xoroth_hellfire_flamewrath": "Improved Seeking Flame", "witch_hunter_houndmaster_decimate": "Attack Dog Training",
    "starcaller_moon_guard_blanket_of_stars": "Starlit Shield", "witch_doctor_brewing_master_mixologist": "Potent Brews",
    "tinker_demolition_rockadier": "Bigger Rockets", "cultist_godblade_seething_void": "Seeping Wounds",
    "pyromancer_draconic_aspects_blessing": "Aspect's Focus", "knight_of_xoroth_defiance_sacrificial_circle": "Improved Sacrificial Circle",
    "knight_of_xoroth_defiance_legions_presence": "Legion's Bulwark", "templar_zealot_divine_fury": "Zealous Fury",
}


def main():
    seen, names = set(), {}
    for f in sorted(glob.glob(str(ROOT / "data/talents/*.json"))):
        raw = Path(f).read_text(encoding="utf-8")
        d = json.loads(raw)

        def walk(o):
            if isinstance(o, dict):
                t = o.get("talent_id")
                if t:
                    names.setdefault(o["name"], []).append(t)
                    for table in (ADD, SET):
                        for k, v in (table.get(t) or {}).items():
                            o["effects"].pop(k, None) if v is None else o["effects"].__setitem__(k, v)
                    if t in CHANCE:
                        o["proc"]["chance"] = CHANCE[t]
                    o["description"] = SAY.get(t, o.get("description"))
                    o["name"] = NAMES.get(t, o["name"])
                    if t in ADD or t in SET or t in CHANCE or t in SAY or t in NAMES:
                        seen.add(t)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(d)
        for indent in (1, 2, 4):
            if json.dumps(json.loads(raw), indent=indent, ensure_ascii=False) == raw.rstrip("\n"):
                new = json.dumps(d, indent=indent, ensure_ascii=False) + ("\n" if raw.endswith("\n") else "")
                if new != raw:
                    Path(f).write_text(new, encoding="utf-8")
                break
        else:
            print("can't keep the layout of", f)
    want = {*ADD, *SET, *CHANCE, *SAY, *NAMES}
    print(f"{len(seen)} talents put right; not found: {sorted(want - seen)}; names taken: {[n for n in NAMES.values() if set(names.get(n, [])) - set(NAMES)]}")


if __name__ == "__main__":
    main()
