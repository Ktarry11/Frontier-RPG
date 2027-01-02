"""Talents no swap could put near their skill (1 Jan 2027). Kyle: "If nothing can swap, feel free to move the talent up and make a new talent perhaps".

MOVES: the talent goes to the row nearest its skill, and a new one that works on a skill you already have takes the place it left.
ALSO:  its skill comes so late (44 and on) that no row would do, so the talent does something for an earlier skill as well.

    python3 tools/late_talents.py        puts all of it in; running it again changes nothing
Run it after any tool that rebuilds one of these trees, then tools/fix_talent_order.py --write.
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

#: tree, the talent that moves, its new row (from 1), then the new talent: id, name, ranks, effects, the skill its picture comes from
MOVES = [
    ("priest_holy", "Healing Prayers", 6, "brighter_flash", "Brighter Flash", 2, {"ability_priest_flash_heal_healing": 0.05}, "priest_flash_heal"),
    ("cultist_heretic", "Dark Matter", 6, "steady_gaze", "Steady Gaze", 5, {"ability_cultist_gaze_of_cthun_healing": 0.03}, "cultist_gaze_of_cthun"),
    ("cultist_heretic", "Saronite Mind", 7, "dark_mending", "Dark Mending", 1, {"ability_cultist_eldritch_mending_crit": 8}, "cultist_eldritch_mending"),
    ("witch_doctor_brewing", "Fresh Ingredients", 6, "bigger_bottles", "Bigger Bottles", 3,
     {"ability_witch_doctor_potion_toss_cost_pct": 0.05, "ability_witch_doctor_splash_potion_cost_pct": 0.05}, "witch_doctor_splash_potion"),
    ("barbarian_headhunting", "Spite", 7, "heavy_spears", "Heavy Spears", 3,
     {"ability_barbarian_headhunters_spear_damage": 0.04, "ability_barbarian_impaling_spear_damage": 0.04}, "barbarian_impaling_spear"),
    ("legionnaire_cataclysm", "Falling Sky", 7, "better_aim", "Better Aim", 2, {"ability_legionnaire_the_long_throw_crit": 5}, "legionnaire_the_long_throw"),
    ("pyromancer_draconic", "Molten Fury", 7, "falling_embers", "Falling Embers", 3, {"ability_pyromancer_firefall_damage": 0.05}, "pyromancer_firefall"),
    ("ranger_farstrider", "Thalassian Brand", 7, "keen_arrowheads", "Keen Arrowheads", 1, {"ability_ranger_emerald_arrow_damage": 0.12}, "ranger_emerald_arrow"),
    ("tideweaver_abyss", "Ten Thousand More", 7, "sharp_ice", "Sharp Ice", 1, {"ability_tideweaver_fathom_spike_crit": 10}, "tideweaver_fathom_spike"),
    ("tideweaver_tempest", "Storm Front Rising", 7, "hard_sleet", "Hard Sleet", 2, {"ability_tideweaver_sleet_squall_damage": 0.05}, "tideweaver_sleet_squall"),
    ("tideweaver_wellspring", "Bell's Echo", 7, "rising_spring", "Rising Spring", 2, {"ability_tideweaver_upwelling_healing": 0.05}, "tideweaver_upwelling"),
    ("tideweaver_wellspring", "Sanctuary Deepened", 7, "higher_water", "Higher Water", 2, {"ability_tideweaver_high_water_healing": 0.04}, "tideweaver_high_water"),
    ("warrior_fury", "Improved Whirlwind", 7, "finish_them", "Finish Them", 2, {"ability_warrior_execute_damage": 0.05}, "warrior_execute"),
    ("warrior_protection", "Gag Order", 7, "improved_taunt", "Improved Taunt", 2, {"ability_warrior_taunt_cooldown": 1}, "warrior_taunt"),
    ("witch_hunter_boltslinger", "Neverending Pursuit", 7, "sharper_bolts", "Sharper Bolts", 3, {"ability_witch_hunter_darkslayer_crit": 4}, "witch_hunter_darkslayer"),
    ("witch_hunter_boltslinger", "Witching Bolt", 7, "stronger_frenzy", "Stronger Frenzy", 3, {"ability_witch_hunter_twilight_frenzy_damage": 0.05},
     "witch_hunter_twilight_frenzy"),
    ("witch_hunter_inquisition", "Stake", 7, "bright_torch", "Bright Torch", 3, {"ability_witch_hunter_torchlight_crit": 4}, "witch_hunter_torchlight"),
    ("witch_hunter_inquisition", "Heartstopper", 7, "practiced_blades", "Practiced Blades", 3,
     {"ability_witch_hunter_dawn_blade_damage": 0.04, "ability_witch_hunter_dusk_blade_damage": 0.04}, "witch_hunter_dusk_blade"),
]
ALSO = [
    ("guardian_inspiration", "Bard's Manuscript", {"ability_guardian_song_of_battle_cooldown_pct": 0.13}),
    ("paladin_retribution", "Sanctified Wrath", {"ability_paladin_exorcism_crit": 5}),
    ("primalist_mountain_king", "Earth Destroyer", {"ability_primalist_terrasurge_damage": 0.05}),
    ("witch_hunter_boltslinger", "Dead and Gone", {"ability_witch_hunter_darkslayer_damage": 0.04}),
]


def picture(skill, icon_id):
    """The skill's own picture, a shade warmer and darker, so the two aren't mistaken for each other."""
    src = next(p for p in (ROOT / "assets/icons/abilities" / f"{skill}.{e}" for e in ("png", "webp")) if p.exists())
    im = Image.open(src).convert("RGBA")
    r, g, b, a = im.split()
    im = Image.merge("RGBA", (r.point(lambda v: min(255, int(v * 1.08))), g.point(lambda v: int(v * .88)), b.point(lambda v: int(v * .74)), a))
    im.save(ROOT / "assets/icons/talents" / f"{icon_id}.png", optimize=True)


def main():
    from entities.talent_layout import waterfall
    paths, trees = {}, {}

    def tree(t):
        if t not in trees:
            paths[t] = ROOT / "data/talents" / f"{t}.json"
            trees[t] = json.loads(paths[t].read_text(encoding="utf-8"))
        return trees[t]["nodes"]

    for t, name, row, key, new, ranks, effects, skill in MOVES:
        nodes, tid = tree(t), f"{t}_{key}"
        n = next(x for x in nodes if x["name"] == name)
        if not any(x["talent_id"] == tid for x in nodes):
            nodes.append({"talent_id": tid, "name": new, "description": "", "node_type": "passive", "tier": n["tier"], "max_points": ranks, "cost_per_point": 1,
                          "hex_x": n.get("hex_x", 0), "hex_y": n.get("hex_y", 0), "effects": effects, "connected_to": [], "icon_id": tid})
            picture(skill, tid)
        n["tier"] = row - 1
    for t, name, more in ALSO:
        next(x for x in tree(t) if x["name"] == name)["effects"].update(more)
    war = next(x for x in tree("guardian_inspiration") if x["name"] == "Warbringer's Manuscript")
    war["proc"]["reset_cooldown"]["abilities"] = ["guardian_ballad_of_steel", "guardian_heros_march"]

    from entities.character import Character
    for t, d in trees.items():
        waterfall(d["nodes"])
        paths[t].write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    # the stored line says what the game's own line says, so read it back from the trees as they are now
    from combat.talent_text import lines
    from entities.talent_manager import get_talent_manager
    from fix_talent_order import every_class
    tm = get_talent_manager()
    changed = {f"{m[0]}_{m[3]}" for m in MOVES}
    names = {(t, n) for t, n, _e in ALSO} | {("guardian_inspiration", "Warbringer's Manuscript")}
    for cls in every_class():
        mine = [t for t in trees if t in tm.get_trees_for_class(cls)]
        who = Character(name="x", char_class=cls, level=60) if mine else None
        for t in mine:
            for n in trees[t]["nodes"]:
                if n["talent_id"] in changed or (t, n["name"]) in names:
                    n["description"] = " ".join(lines(tm.trees[t].nodes[n["talent_id"]], who))
                    print(f"  {t} row {n['tier'] + 1} {n['name']}: {n['description']}")
            paths[t].write_text(json.dumps(trees[t], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
