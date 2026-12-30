#!/usr/bin/env python3
"""Build the Legionnaire's three talent trees (class 32): data/talents/legionnaire_<spec>.json, and their icons.

    PYTHONPATH=. python3 tools/build_legionnaire_talents.py [--icons]

The design is claude/legionnaire_design.md. 28 talents a tree in seven rows of four, as the Tideweaver's (tools/build_tideweaver_talents.py), at the game's median strength. Every value is for one rank. The keys are the
engine's own, or `legionnaire_*` ones that combat/force.py reads.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
from talent_builder import build_tree  # noqa: E402

P = "legionnaire_"


def A(skill):
    return {"unlock_ability": P + skill}


def S(skill, what, v):
    return {f"ability_{P}{skill}_{what}": v}


REQUITAL = [
    ("thick_plate", "Thick Plate", 0, 0, 3, {"armor_pct": 3}, "Increases your Armor by 3% per rank."),
    ("quick_to_answer", "Quick to Answer", 0, 1, 3, {P + "answer_pct": .04}, "Your Retaliation deals 4% more damage per rank."),
    ("good_boots", "Good Boots", 0, 2, 3, {"stamina_pct": 3}, "Increases your Stamina by 3% per rank."),
    ("behind_the_boss", "Behind the Boss", 0, 3, 3, {"block": 2}, "Increases your chance to block by 2% per rank."),
    ("slow_burner", "Slow Burner", 1, 0, 3, {P + "scorch_pct": .10}, "Scorched deals 10% more damage per rank."),
    ("bite_of_the_cold", "Bite of the Cold", 1, 1, 2, {P + "frost_weaken": 1}, "A Frostbitten enemy deals 1% less damage per rank."),
    ("loud_as_anything", "Loud as Anything", 1, 2, 3, {"threat_generation_pct": .05}, "Increases the threat you cause by 5% per rank."),
    ("cracks_in_it", "Cracks in It", 1, 3, 2, {P + "crush_armor": 2}, "Crushed lowers the enemy's armor by another 2% per rank."),
    ("runs_hot", "Runs Hot", 2, 0, 1, {P + "scorch_turns": 1}, "Scorched lasts 1 turn longer."),
    ("one_more_spark", "One More Spark", 2, 1, 1, {P + "more_jumps": 1}, "In Storm Temper, the spark from your Retaliation jumps to 1 more enemy."),
    ("both_ways", "Both Ways", 2, 2, 3, {P + "both_ways": .10}, "In Payback Stance, Edge of the Shield and Wide of the Shield also trigger your Retaliation on every enemy they hit, at 10% strength per rank."),
    ("bruises", "Bruises", 2, 3, 3, {P + "struck_force": 1}, "Each hit you take gives you 1 more Force per rank."),
    ("fire_in_the_belly", "Fire in the Belly", 3, 0, 3, {P + "fire_pct": .05}, "The Fire damage of your Retaliation is increased by 5% per rank."),
    ("cold_blooded_answer", "Cold Answer", 3, 1, 3, {P + "frost_pct": .05}, "The Frost damage of your Retaliation is increased by 5% per rank."),
    ("live_wire_answer", "Bare Wire", 3, 2, 3, {P + "storm_pct": .05}, "The Nature damage of your Retaliation is increased by 5% per rank."),
    ("weight_behind_it", "Weight Behind It", 3, 3, 3, {P + "stone_pct": .05}, "In Stone Temper, the Physical damage of your Retaliation is increased by 5% per rank."),
    ("send_it_round", "Send It Round", 4, 0, 1, A("send_it_round"), "Teaches Send It Round, which hits every enemy with extra threat. They deal 5% less damage for 2 turns."),
    ("through_and_through", "Through and Through", 4, 1, 5, {P + "turned": .10}, "Your temper turns more of your Retaliation into its own kind of damage: another 10% per rank."),
    ("nobody_home", "Nobody Home", 4, 2, 2, {P + "restless_force": 8}, "If no enemy has hit you since your last turn, you gain 8 Force per rank."),
    ("settled_scores", "Settled Scores", 4, 3, 3, {P + "settle_pct": .08}, "The effects that Settle Up sets off are 8% stronger per rank."),
    ("plenty_of_room", "Plenty of Room", 5, 0, 1, {P + "deep_breath": 1}, "You no longer take extra damage above 75 Force."),
    ("still_here", "Still on His Feet", 5, 1, 2, {P + "still_here": .12}, "When a hit leaves you below 35% health, you heal for 12% of your maximum health per rank and gain 50 Force. This can happen once every 8 turns."),
    ("fresh_temper", "Fresh Temper", 5, 2, 2, {P + "fresh_temper": .25}, "After you change temper, your next Retaliation deals 25% more damage per rank."),
    ("magic_or_not", "Magic or Not", 5, 3, 3, {"magic_damage_taken_pct": -0.02}, "Reduces the magic damage you take by 2% per rank."),
    ("the_last_word", "The Last Word", 6, 0, 1, A("last_word"), "Teaches The Last Word, which raises your maximum health by 30% for 3 turns."),
    ("room_for_everybody", "Room for Everybody", 6, 1, 1, {P + "less_thin": .10}, "Your Retaliation loses less damage for each extra enemy. Against four enemies, each one takes about 10% more."),
    ("holding_a_grudge", "Holding a Grudge", 6, 2, 1, {P + "held_answer": .20}, "Force adds more damage to your Retaliation: up to 20% more on top of the usual 30%, at 100 Force."),
    ("spills_over", "Spills Over", 6, 3, 1, {P + "spills_over": 1}, "When an enemy hits you at 75 Force or more, your Retaliation hits every enemy for 25% more damage and uses 60 Force. This can happen once every 4 turns."),
]
RAVAGER = [
    ("heavy_hands", "Heavy Handed", 0, 0, 3, {"physical_damage": .02}, "Increases your Physical damage by 2% per rank."),
    ("strong_back", "Strong Back", 0, 1, 3, {"strength_pct": 2}, "Increases your Strength by 2% per rank."),
    ("eye_for_a_gap", "Eye for a Gap", 0, 2, 3, {"crit_chance_physical": 1}, "Increases your chance to strike critically by 1% per rank."),
    ("sure_footed_swing", "Sure of His Feet", 0, 3, 3, {"hit_rating": 1}, "Increases your chance to hit by 1% per rank."),
    ("staved_right_in", "Staved Right In", 1, 0, 3, S("stave_in", "damage", .05), "Stave In deals 5% more damage per rank."),
    ("no_gap_between", "No Gap Between", 1, 1, 2, S("one_after_the_other", "damage", .07), "One After the Other deals 7% more damage per rank."),
    ("found_the_seam", "Found the Seam", 1, 2, 3, {"armor_penetration_pct": 3}, "Your attacks ignore 3% of an enemy's armor per rank."),
    ("came_in_running", "Came In Running", 1, 3, 2, S("headfirst", "cooldown", 1), "Headfirst's cooldown is 1 turn shorter per rank."),
    ("all_the_way_through", "All the Way Through", 2, 0, 2, {P + "carry_pct": .08}, "During Follow-Through, your swings deal another 8% of their damage per rank to the second enemy."),
    ("something_left", "Something Left", 2, 1, 2, {P + "finisher_keeps": 8}, "After a finisher, you keep 8 Force per rank."),
    ("thought_so", "Thought So", 2, 2, 3, {P + "counter_pct": .10}, "The damage that Counterstroke deals back is increased by 10% per rank."),
    ("wide_enough", "Wide Enough", 2, 3, 3, S("swing_through", "damage", .05), "Swing Through deals 5% more damage per rank."),
    ("cruel_edge", "Cruel Edge", 3, 0, 5, {"crit_damage_physical": .1}, "Your critical strikes deal 10% more damage per rank."),
    ("cant_be_cooled", "Can't Be Cooled", 3, 1, 1, {P + "never_cools": 1}, "You no longer lose Force at the start of your turn while above 75."),
    ("knows_when", "Knows When", 3, 2, 2, {P + "finish_below": .05}, "Executioner's Fall deals its extra damage to enemies below 25% health at one rank, and below 30% at two. Without this it's 20%."),
    ("mean_streak", "Mean Streak", 3, 3, 3, {"attack_power_pct": 2}, "Increases your Attack Power by 2% per rank."),
    ("both_boots", "Both Boots", 4, 0, 1, A("both_boots"), "Teaches Both Boots, which deals Physical damage and stuns the enemy for 1 turn."),
    ("down_it_comes", "Down It Comes", 4, 1, 3, S("bring_it_down", "damage", .05), "Bring It Down deals 5% more damage per rank."),
    ("falls_harder", "Falls Harder", 4, 2, 3, S("executioners_fall", "damage", .05), "Executioner's Fall deals 5% more damage per rank."),
    ("in_a_hurry", "In a Hurry", 4, 3, 3, {"haste": 1}, "Increases your haste by 1% per rank."),
    ("bloody_minded", "Bloody-Minded", 5, 0, 2, S("still_swinging", "cooldown", 1), "Still Swinging's cooldown is 1 turn shorter per rank."),
    ("worse_for_wear", "Worse for Wear", 5, 1, 3, {"low_health_damage_pct": .03}, "You deal 3% more damage per rank to enemies below 35% health."),
    ("out_of_the_way", "Out of the Way", 5, 2, 2, S("overrun", "cooldown", 1), "Overrun's cooldown is 1 turn shorter per rank."),
    ("nothing_new", "Nothing New", 5, 3, 3, {"damage_taken_pct": -.01}, "Reduces all damage you take by 1% per rank."),
    ("red_mist", "Red Mist", 6, 0, 1, A("red_mist"), "Teaches Red Mist, which raises your chance to strike critically by 20% for 3 turns."),
    ("keeps_on_going", "Keeps On Going", 6, 1, 1, {P + "longer_follow": 1}, "Follow-Through lasts 1 turn longer."),
    ("and_the_next_one", "And the Next One", 6, 2, 1, {P + "kill_refund": 1}, "When a finisher kills its target, you get back all the Force you spent on it."),
    ("plate_and_all", "Plate and All", 6, 3, 1, {P + "armor_ap": .02}, "You gain Attack Power equal to another 2% of the armor on your gear."),
]
CATACLYSM = [
    ("good_arm", "Good Arm", 0, 0, 3, {"physical_damage": .02}, "Increases the damage of your strikes and throws by 2% per rank, whatever kind of damage they deal."),
    ("rung_like_a_bell", "Rung Like a Bell", 0, 1, 3, S("force_bolt", "damage", .05), "Force Bolt deals 5% more damage per rank."),
    ("fair_wind", "Fair Wind", 0, 2, 3, {"crit_chance_physical": 1}, "Increases your chance to strike critically by 1% per rank."),
    ("knows_the_range", "Knows the Range", 0, 3, 3, {"hit_rating": 1}, "Increases your chance to hit by 1% per rank."),
    ("breaks_deeper", "Breaks Deeper", 1, 0, 3, S("faultline", "damage", .05), "Faultline deals 5% more damage per rank."),
    ("burns_brighter", "Burns Brighter", 1, 1, 3, S("cinderfall", "damage", .05), "Cinderfall deals 5% more damage per rank."),
    ("cracks_louder", "Cracks Louder", 1, 2, 3, S("chain_discharge", "damage", .05), "Chain Discharge deals 5% more damage per rank."),
    ("full_stretch", "Full Stretch", 1, 3, 2, {P + "draw_force": 5}, "Draw Back gives you 5 more Force per rank."),
    ("quick_wrist", "Quick Wrist", 2, 0, 2, {P + "bolt_force": 4}, "Force Bolt gives you 4 more Force per rank."),
    ("set_his_feet", "Set His Feet", 2, 1, 1, {P + "steady": 10}, "Being hit no longer costs you Force, and being stunned no longer cancels Draw Back."),
    ("fills_the_room", "Fills the Room", 2, 2, 3, {P + "reach_pct": .04}, "After Draw Back, your throws deal another 4% of their damage per rank to the other enemies they hit."),
    ("shoulder_to_the_rim", "Shoulder to the Rim", 2, 3, 2, S("behind_the_rim", "cooldown", 1), "Behind the Rim's cooldown is 1 turn shorter per rank."),
    ("drawn_to_the_ear", "Drawn to the Ear", 3, 0, 3, {P + "draw_power": .05}, "Each Draw Back increases the damage of your next throw by another 5% per rank."),
    ("splits_the_sky", "Splits the Sky", 3, 1, 5, {"crit_damage_physical": .1}, "Your critical strikes deal 10% more damage per rank."),
    ("comes_down_twice", "Comes Down Twice", 3, 2, 2, {P + "second_stone": .10}, "On Live Air, the second hit of Faultline deals 10% more damage per rank."),
    ("long_way_off", "Long Way Off", 3, 3, 3, S("the_long_throw", "damage", .05), "The Long Throw deals 5% more damage per rank."),
    ("glass_the_field", "Glass the Field", 4, 0, 1, A("glass_the_field"), "Teaches Glass the Field, which deals Fire damage to a whole row and leaves Scorched Ground."),
    ("always_comes_back", "Always Comes Back", 4, 1, 1, {P + "comes_back": 1}, "You can use Draw Back right after Hurl the Shield, without waiting a turn for your shield."),
    ("mean_arm", "Mean Arm", 4, 2, 3, {"attack_power_pct": 2}, "Increases your Attack Power by 2% per rank."),
    ("in_good_time", "In Good Time", 4, 3, 3, {"haste": 1}, "Increases your haste by 1% per rank."),
    ("second_wind_up", "Second Go at It", 5, 0, 2, S("second_draw", "cooldown", 1), "Second Draw's cooldown is 1 turn shorter per rank."),
    ("through_the_plate", "Through the Plate", 5, 1, 3, {"armor_penetration_pct": 3}, "Your attacks ignore 3% of an enemy's armor per rank."),
    ("more_sky", "More Sky", 5, 2, 2, {P + "sky_per_ground": .05}, "Drop the Sky deals another 5% damage per rank for each of Broken Ground, Scorched Ground and Live Air you have active."),
    ("plate_at_the_back", "Plate at the Back", 5, 3, 3, {"damage_taken_pct": -.01}, "Reduces all damage you take by 1% per rank."),
    ("the_eye_of_it", "The Eye of It", 6, 0, 1, A("eye_of_it"), "Teaches The Eye of It. For 3 turns every throw counts as drawn back once and costs 20% less Force."),
    ("no_time_to_draw", "No Time to Draw", 6, 1, 1, {P + "quick_ground": 1}, "Faultline, Cinderfall and Chain Discharge leave their ground effect even without Draw Back."),
    ("still_smoking", "Still Smoking", 6, 2, 1, {P + "ground_stays": 1}, "Drop the Sky no longer removes your ground effects."),
    ("keeps_rolling", "It Keeps Rolling", 6, 3, 1, {P + "rolls_on": .3}, "When a throw strikes critically, you have a 30% chance to gain one Draw Back for free and 20 Force."),
]
TREES = [("legionnaire_requital", "Requital", REQUITAL, "The tank. Everything you do to him, you get back. He picks what it comes back as: fire, frost, storm or stone."),
         ("legionnaire_ravager", "Ravager", RAVAGER, "Melee. He makes his own force and puts all of it into one blow, and then the follow-through takes the next one along."),
         ("legionnaire_cataclysm", "Cataclysm", CATACLYSM, "Ranged. He draws back, hits his shield, and what comes off it takes a wall down. What it leaves on the ground sets up the next one.")]
#: the empty column (0 to 4) in each row. Requital's a shield, Ravager's a blade, Cataclysm's a bowstring
GAPS = {"legionnaire_requital": [2, 0, 4, 2, 4, 0, 2], "legionnaire_ravager": [4, 3, 3, 2, 1, 1, 0], "legionnaire_cataclysm": [0, 1, 2, 3, 2, 1, 0]}
COLS = [-0.8, -0.4, 0.0, 0.4, 0.8]


def branch(tid, nodes):
    import build_tideweaver_talents as T
    T.GAPS[tid] = GAPS[tid]
    T._branch(tid, nodes)


def main(icons):
    out = ROOT / "data/talents"
    for tid, spec, rows, desc in TREES:
        assert len(rows) == 28, (tid, len(rows))
        tree = build_tree(tid, spec, desc, rows)
        from entities.talent_layout import waterfall
        for n in tree["nodes"]:
            n["connected_to"] = [c for c in n["connected_to"] if next(m for m in tree["nodes"] if m["talent_id"] == c)["tier"] < n["tier"]]
        waterfall(tree["nodes"])
        branch(tid, tree["nodes"])
        for n in tree["nodes"]:
            u = n["effects"].get("unlock_ability")
            if u:
                n["node_type"] = "active"
            n["icon_id"] = u or n["talent_id"]
        tree["_source_note"] = "Built by tools/build_legionnaire_talents.py from claude/legionnaire_design.md. Values are for one rank."
        (out / f"{tid}.json").write_text(json.dumps(tree, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(tid, len(tree["nodes"]), "talents,", sum(n["max_points"] for n in tree["nodes"]), "points")
        if icons:
            paint(tid, tree["nodes"])


def paint(tid, nodes):
    """Other trees' pictures in his colors, until there's art (claude/legionnaire_art_prompts.md)."""
    from PIL import Image
    from tools.build_legionnaire import BLOOD, FIRE, GOLD, ICE, STEEL, STONE, STORM, TINT
    from tools.petrified_art import turn
    d = ROOT / "assets/icons/talents"
    src = {"legionnaire_requital": ("warrior_protection", "paladin_protection"), "legionnaire_ravager": ("warrior_arms", "warrior_fury"), "legionnaire_cataclysm": ("guardian_gladiator", "hunter_marksmanship", "shaman_elemental")}[tid]
    pool = [p for s in src for p in sorted(d.glob(s + "_*.png"))]
    pals = {"legionnaire_requital": (STEEL, FIRE, GOLD, ICE, STONE, STORM), "legionnaire_ravager": (BLOOD, STEEL, GOLD), "legionnaire_cataclysm": (GOLD, FIRE, STORM, STONE)}[tid]
    want = {"fire": FIRE, "burn": FIRE, "scorch": FIRE, "cold": ICE, "frost": ICE, "spark": STORM, "wire": STORM, "crack": STORM, "stone": STONE, "weight": STONE, "breaks": STONE}
    step, k = max(1, len(pool) // 28), 0
    for i, n in enumerate(nodes):
        if n["icon_id"] != n["talent_id"] or (d / f"{n['talent_id']}.png").exists():          # Kyle's own are in (tools/slice_legionnaire_art.py)
            continue
        tint = next((c for w, c in want.items() if w in n["talent_id"]), pals[i % len(pals)])
        src_ = {"eye_for_a_gap": "rogue_expose_armor", "came_in_running": "rogue_sprint"}.get(n["talent_id"][len(tid) + 1:])     # these two fell on pictures that were cut badly
        im = turn(Image.open(ROOT / f"assets/icons/abilities/{src_}.png" if src_ else pool[(k * step) % len(pool)]).convert("RGBA"), TINT[tint], .22, 1.05)
        (im if isinstance(im, Image.Image) else Image.fromarray(im)).save(d / f"{n['talent_id']}.png")
        k += 1


if __name__ == "__main__":
    main("--icons" in sys.argv)
