#!/usr/bin/env python3
"""Add the Caelora route's twelve recruits (18 Dec 2026; project doc claude/recruit_caelora_route.md): records in
data/npcs/recruits.json, kits in data/npcs/personal_kits.json, and their Wave 2, Wave 3 and group-line files. Idempotent.
Runs on tools/build_sheet6_recruits.py's builder with this roster.

    PYTHONPATH=. python3 tools/build_caelora_recruits.py --waves          # write tools/wave2, wave3, group_lines files
    PYTHONPATH=. python3 tools/build_caelora_recruits.py                  # dry run of the placement
    PYTHONPATH=. python3 tools/build_caelora_recruits.py --write --only sjoerd_hunter,doina_starcaller

--only places just those (a pair goes into the world when every wave of theirs is written, because
tools/qa_recruit_complete.py fails a placed recruit who's half done); the ones already in recruits.json stay.

WHO is tools/writing/caelora_recruits.py, and each recruit's Waves 2 and 3 and group lines are one module in
tools/caelora_recruits/<id>.py (WAVE2, WAVE3, GROUP, VOICE), written out to the usual files by --waves. WHERE: beside the
people their stories know, at their zone's levels. Kits: one named passive and three abilities, every one quoting their
story and built only from mechanics other kits use, 10 to 15 turn cooldowns, instant.
"""
import importlib
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

import build_sheet6_recruits as S6  # noqa: E402
from build_sheet4_recruits import A, P  # noqa: E402
from writing.caelora_recruits import BATCH  # noqa: E402

TF, RD, SB, SF, VM, DR = ("The Tilting Fields", "The Rootdark", "The Stormbelt", "The Stonefallen",
                          "The Veyrward March", "The Drydock Reach")

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "sjoerd_hunter": ("Sjoerd Hoekstra", "hunter_survival", "Hunter", 25, TF, "male", "#5E7A3A", "back"),
    "doina_starcaller": ("Doina Rusu", "starcaller_moon_priest", "Starcaller", 27, TF, "female", "#8E2438", "back"),
    "urska_chronomancer": ("Urska Kranjc", "chronomancer_infinite", "Chronomancer", 28, "Lanternhang", "female",
                           "#2E6A78", "back"),
    "tibor_reaper": ("Tibor Hudak", "reaper_soul", "Reaper", 30, RD, "male", "#4A4E58", "front"),
    "karmenu_runemaster": ("Karmenu Borg", "runemaster_glyphic", "Runemaster", 31, SB, "male", "#2E5FA8", "back"),
    "stoyan_warlock": ("Stoyan Kolev", "warlock_affliction", "Warlock", 32, "Rodhaven", "male", "#5B2A6E", "back"),
    "reto_priest": ("Reto Brunner", "priest_discipline", "Priest", 35, "Kindlewatch", "male", "#C8C2B0", "back"),
    "edgars_cultist": ("Edgars Kalnins", "cultist_dreadnought", "Cultist", 36, SF, "male", "#4B2E7A", "front"),
    "arben_rogue": ("Arben Kola", "rogue_subtlety", "Rogue", 39, VM, "male", "#6E1E24", "front"),
    "markus_warlock": ("Markus Leitner", "warlock_destruction", "Warlock", 40, VM, "male", "#D2641E", "back"),
    "mantas_witchhunter": ("Mantas Zukauskas", "witch_hunter_black_knight", "Witch Hunter", 43, DR, "male", "#3A3F46",
                           "front"),
    "andreas_venomancer": ("Andreas Christodoulou", "venomancer_vizier", "Venomancer", 45, "Ribhold", "male", "#2E7A3C",
                           "back"),
}
PINNED = {
    "sjoerd_hunter": (180, 163),       # the low side of Widow Sorrel's orchard on the Leaning Acre
    "doina_starcaller": (126, 166),    # her eleven rows on the Millwater Isles' mill slope
    "urska_chronomancer": (48, 48),    # Lanternhang's Collar, by Lamplighter Tamsin Wick
    "tibor_reaper": (175, 74),         # the mouth of the Warrens, by Scout Ferra Quill
    "karmenu_runemaster": (180, 98),   # his sea wall on the Breakwater, by Stormwarden Hale Brennick
    "stoyan_warlock": (59, 37),        # Rodhaven's East Bank, between Elin's great rod and Kasimir Doyle
    "reto_priest": (82, 80),           # Kindlewatch's inner ring, by Mender Isolde Varrow's infirmary
    "edgars_cultist": (186, 126),      # on the span, guarding Fuel Runner Matt Delgado's sledges
    "arben_rogue": (99, 99),           # the Trenches, by Sergeant Bram Okonkwo
    "markus_warlock": (196, 74),       # the Supply Yards, by Quartermaster Halvard Grieg
    "mantas_witchhunter": (126, 103),  # the Long Slips, by Slipmaster Odette Fairley
    "andreas_venomancer": (51, 62),    # Ribhold's Midships, by Herbalist Linnet Grey
}
KITS = {
    "sjoerd_hunter": (P("Five O'Clock for Thirty Years", "'milking at five in the morning and five at night, every day "
                        "for thirty years, Christmas too'", max_health_pct=6, haste=4), [
        A("sjoerd_hunter", "Dike Watch", "'a dike between us and the water all my life'",
          "live: party damage reduction", "buff", "party", 12, 4, 100,
          "Sjoerd calls the ground before it moves. For 4 turns the party takes 15% less damage.",
          stat_mods={"physical_damage_taken_pct": -15, "magic_damage_taken_pct": -15}),
        A("sjoerd_hunter", "Four in the Morning", "'up at half four, the same for thirty years'",
          "live: cannot_miss and high_health_bonus", "ranged_damage", "enemy", 10, 0, 85,
          "A shot before anyone's awake. It cannot miss, and deals 50% more damage to a target above 80% health.",
          cannot_miss=True, high_health_bonus={"above": 80, "bonus": 50}),
        A("sjoerd_hunter", "Never Lost a Calf", "'After a storm you walk the whole herd, every one'",
          "live: party death_prevent", "buff", "party", 15, 3, 100,
          "For 3 turns, the first blow that would kill any ally leaves them at 1 health instead. Once each.",
          death_prevent={"hp": 1}),
    ]),
    "doina_starcaller": (P("Three Generations of Vines", "'on vines her grandfather planted in 1961'",
                           healing_done=6, haste=4), [
        A("doina_starcaller", "First Pressing", "'the first pressing is the one you keep for family'",
          "live: heals_pct_max", "heal", "ally", 10, 0, 50,
          "Heals an ally for 35% of their maximum health.", heals_pct_max=35),
        A("doina_starcaller", "Moon Over the Rows", "'the light came down cold and silver and settled on the leaves'",
          "live: wounded_allies_bonus_pct", "heal", "party", 12, 0, 55,
          "Moonlight over the whole party, healing 20% more for each ally below half health.",
          wounded_allies_bonus_pct=20),
        A("doina_starcaller", "Cellar Cool", "'a hundred kilometres of tunnels under the hill, the same cool all year'",
          "live: party magic damage reduction", "buff", "party", 12, 3, 100,
          "For 3 turns the party takes 20% less magic damage.", stat_mods={"magic_damage_taken_pct": -20}),
    ]),
    "urska_chronomancer": (P("Eleven Years Underground", "'Nine tours a day, five kilometres each, for eleven years'",
                             crit_chance_spell=4, haste=4), [
        A("urska_chronomancer", "Ten Thousand Years a Drop", "'stalactites that grow a millimetre in ten years'",
          "live: consecutive_target_bonus - 20% per cast in a row on the same target, to 100%", "spell_damage",
          "enemy", 10, 0, 75, "Time pressed into one drop. Deals 20% more damage for each consecutive turn Urska has "
          "struck this target, up to 100%.", damage_school="arcane", consecutive_target_bonus={"pct": 20, "cap": 100}),
        A("urska_chronomancer", "Torch Count", "'Nobody moves until I've counted'",
          "live: reveals_intent and sure_target", "debuff", "enemy", 12, 3, 0,
          "Her torch finds it. For 3 turns, shows what the target will do next, and the party's attacks on it cannot "
          "miss.", reveals_intent="all", sure_target=True),
        A("urska_chronomancer", "The Olm Can Wait", "'it can go ten years without eating'",
          "live: death_prevent (self)", "buff", "self", 15, 10, 100,
          "Urska waits it out. The next hit that would drop her below 20% health instead leaves her at 20%.",
          death_prevent={"pct": 20, "lethal_only": False}),
    ]),
    "tibor_reaper": (P("Thirty Years at the Face", "'thirty years restoring the shafts the old miners left'",
                       armor_pct=6, max_health_pct=6), [
        A("tibor_reaper", "Shift Bell", "'the klopacka rang and every man came up'",
          "live: party crit", "buff", "party", 12, 3, 100,
          "The bell calls the shift. For 3 turns the party gains 8% critical strike chance.",
          stat_mods={"crit_chance_physical": 8, "crit_chance_spell": 8}),
        A("tibor_reaper", "Zdar Boh", "'Zdar Boh, God give luck, the miners' greeting'",
          "live: heals_lowest_ally_pct 70 - the most wounded ally is healed for 70% of the damage dealt", "damage",
          "enemy", 10, 0, 80, "A heavy blow that heals the most wounded ally for 70% of the damage dealt.",
          heals_lowest_ally_pct=70),
        A("tibor_reaper", "Props Before Picks", "'You don't go to the face before the timbers are in'",
          "live: absorb_refreshes", "buff", "party", 15, 3, 100,
          "For 3 turns the party carries a shield that is rebuilt at the end of each of their turns. It does not "
          "stack.", absorb=50, absorb_refreshes=True),
    ]),
    "karmenu_runemaster": (P("Sea in the Morning, Stone in the Afternoon", "'Fishing in the morning and walls in the "
                             "afternoon, thirty years'", crit_chance_spell=5, max_health_pct=5), [
        A("karmenu_runemaster", "Eye on the Bow", "'so the boat can see where it's going and find the way home'",
          "live: mark", "debuff", "enemy_aoe", 12, 5, 30,
          "The painted eye finds them. Marks one enemy row for 5 turns, and the party deals 30% more damage to marked "
          "enemies.", mark={"pct": 30}),
        A("karmenu_runemaster", "Dry Stone", "'Each stone leans on the ones round it'",
          "live: absorb and absorb_refreshes", "buff", "party", 15, 4, 100,
          "A wall with no mortar. For 4 turns, shields every ally for 60 damage, and the shield refills each turn.",
          absorb=60, absorb_refreshes=True),
        A("karmenu_runemaster", "Salt Pans", "'the sea comes in, the sun takes the water, and the salt stays'",
          "live: missing_health_bonus_pct", "spell_damage", "enemy", 10, 0, 80,
          "A glyph that dries them out. Deals up to 80% more damage the more health the target is missing.",
          damage_school="arcane", missing_health_bonus_pct=80),
    ]),
    "stoyan_warlock": (P("Twenty-Six Years on the Towers", "'Twenty-six years I climbed towers for the grid company'",
                         haste=6, max_health_pct=4), [
        A("stoyan_warlock", "Live Wire", "'every wire is live until you've earthed it yourself'",
          "existing (spell_dot on an enemy row)", "spell_dot", "enemy_aoe", 12, 4, 45,
          "A crawling charge runs through one enemy row and burns it for 4 turns.", damage_school="shadow"),
        A("stoyan_warlock", "Earth the Line", "'You earth it before you touch it, every time'",
          "live: dispel and returns_dispelled_damage", "dispel", "ally", 12, 0, 0,
          "Grounds one harmful effect out of an ally and sends the damage it would have done back to its caster.",
          dispel_count=1, dispel_type=["magic", "curse", "poison", "disease"], returns_dispelled_damage=True),
        A("stoyan_warlock", "Martenitsa", "'you tie one on the people you love, for health'",
          "live: on_low_health", "buff", "ally", 12, 4, 100,
          "A red and white thread for luck. For 4 turns, the first time the ally drops below 35% health they're healed "
          "for 30% of their maximum.", on_low_health={"pct": 35, "heal_pct": 30}),
    ]),
    "reto_priest": (P("Twenty Winters on the Cable", "'Twenty winters I hung off the end of a helicopter's cable'",
                      healing_done=8, max_health_pct=4), [
        A("reto_priest", "Winch Line", "'When somebody falls somewhere a helicopter can't land, I'm the one on the end "
          "of the cable'", "live: damage_share", "buff", "party", 12, 2, 100,
          "Reto clips on. For 2 turns, he takes the next hit meant for any ally, at 50% less damage.",
          damage_share={"pct": 100, "reduction_pct": 50, "uses": 1}),
        A("reto_priest", "Golden Hour", "'Fifteen minutes and most of them live'",
          "live: heals_pct_max and requires_target_below_pct", "heal", "ally", 12, 0, 50,
          "Heals an ally below 30% health for 50% of their maximum health.",
          heals_pct_max=50, requires_target_below_pct=30),
        A("reto_priest", "Probe Line", "'a line of strangers searching for someone none of them have met'",
          "live: dispel and heals_dispelled_damage", "dispel", "party", 12, 0, 0,
          "Takes one harmful effect off every ally and heals them for the damage it would have done.",
          dispel_count=1, dispel_type=["magic", "curse", "poison", "disease"], heals_dispelled_damage=True),
    ]),
    "edgars_cultist": (P("Twelve Seasons on the Blue Line", "'Twelve seasons I played defence in the Latvian "
                         "league'", max_health_pct=8, armor_pct=8), [
        A("edgars_cultist", "Block the Lane", "'Nobody gets to the net'",
          "live: threat_generation_pct + damage taken reductions", "buff", "self", 12, 4, 100,
          "Edgars plants himself in front of the net. For 4 turns he draws far more attention and takes 20% less "
          "damage.", stat_mods={"threat_generation_pct": 200, "physical_damage_taken_pct": -20,
                                "magic_damage_taken_pct": -20}),
        A("edgars_cultist", "Drop the Gloves", "'I always apologise after a check'",
          "live: party damage reduction + taunts_all", "buff", "party", 12, 3, 100,
          "The gloves come off. For 3 turns every enemy turns on Edgars, and the party takes 15% less damage.",
          stat_mods={"physical_damage_taken_pct": -15, "magic_damage_taken_pct": -15}, taunts_all=True),
        A("edgars_cultist", "On the Boards", "'Into the boards and down'",
          "live: armor_ignore_pct", "damage", "enemy", 10, 0, 95,
          "Pins one enemy against the boards. Ignores 60% of its armour.", armor_ignore_pct=60),
    ]),
    "arben_rogue": (P("A Hundred and Seventy Thousand Bunkers", "'a hundred and seventy thousand concrete bunkers, "
                      "built for an invasion that never came'", crit_chance_physical=5, dodge=5), [
        A("arben_rogue", "Concrete Mushroom", "'the best place to hide is where you already are'",
          "live: self damage reduction (stat_mods on a self buff)", "buff", "self", 12, 3, 100,
          "Arben goes to ground like a boy in his grandfather's bunker. For 3 turns he takes 30% less damage.",
          stat_mods={"physical_damage_taken_pct": -30, "magic_damage_taken_pct": -30}),
        A("arben_rogue", "Besa", "'a promise you keep with your life'",
          "live: mark", "debuff", "enemy", 12, 5, 25,
          "Arben gives his word on one enemy. Marks it for 5 turns, and the party deals 25% more damage to it.",
          mark={"pct": 25}),
        A("arben_rogue", "Koman Fog", "'the fog sits on the water till ten every morning'",
          "live: always_crits and cannot_miss", "damage", "enemy", 15, 0, 80,
          "A strike out of the lake fog. It can't miss, and it always lands a critical hit.",
          always_crits=True, cannot_miss=True),
    ]),
    "markus_warlock": (P("Twenty Years at the Quarry Face", "'Twenty years I blew up a limestone hill for a living'",
                         fire_damage_pct=8, crit_chance_spell=4), [
        A("markus_warlock", "Fire in the Hole", "'you shout fire in the hole three times'",
          "live: delayed", "spell_damage", "enemy_aoe", 12, 2, 110,
          "Markus sets the charge and shouts the warning. Fire lands on one enemy row two turns from now.",
          damage_school="fire", delayed={"turns": 2, "mult": 1.0}),
        A("markus_warlock", "Shot Pattern", "'You drill the pattern, you set the charges'",
          "live: stacking debuff (physical and magic damage taken)", "debuff", "enemy", 10, 4, 0,
          "Another hole in the pattern. For 4 turns the target takes 15% more damage, stacking up to 3 times.",
          stat_mods={"physical_damage_taken_pct": 15, "magic_damage_taken_pct": 15}, max_stacks=3, stack_on="repeat"),
        A("markus_warlock", "Clear the Bench", "'nobody goes near the face until the blaster says all clear'",
          "live: party damage reduction", "buff", "party", 12, 3, 100,
          "Everybody behind the safety line. For 3 turns the party takes 20% less damage.",
          stat_mods={"physical_damage_taken_pct": -20, "magic_damage_taken_pct": -20}),
    ]),
    "mantas_witchhunter": (P("Twenty Years Under the Hood", "'Twenty years at the shipyard, welding hull blocks'",
                             armor_pct=10, max_health_pct=6), [
        A("mantas_witchhunter", "Root Pass", "'Every weld starts with a root pass'",
          "live: threat_generation_pct + damage taken reductions", "buff", "self", 12, 4, 100,
          "The first bead everything else sits on. For 4 turns Mantas draws far more attention and takes 20% less "
          "damage.", stat_mods={"threat_generation_pct": 200, "physical_damage_taken_pct": -20,
                                "magic_damage_taken_pct": -20}),
        A("mantas_witchhunter", "Under the Hood", "'if you're on the Long Slips you wear a hood or you go blind'",
          "live: damage_to_shield", "buff", "self", 12, 3, 100,
          "The hood comes down. For 3 turns, 40% of the magic damage Mantas takes becomes a shield on him.",
          damage_to_shield={"pct": 40, "school": "magic"}),
        A("mantas_witchhunter", "Stitch the Hull", "'one seam at a time'",
          "live: max_stacks and stack_on attack", "buff", "self", 10, 5, 100,
          "Stitch by stitch. For 5 turns, each attack Mantas lands raises his damage by 8%, up to five times.",
          stat_mods={"damage_dealt_pct": 8}, max_stacks=5, stack_on="attack"),
    ]),
    "andreas_venomancer": (P("Eighteen Years Behind the Counter", "'Eighteen years behind my family's counter'",
                             healing_done=8, mp5=5), [
        A("andreas_venomancer", "Dose by Weight", "'Every dose I've ever made up, I made by weight'",
          "live: tick_growth_pct - each tick heals 40% more than the last", "hot", "ally", 12, 5, 30,
          "A course of treatment, measured to the milligram. Heals an ally each turn for 5 turns, 40% more with each "
          "turn it continues.", tick_growth_pct=40),
        A("andreas_venomancer", "Counter Prescription", "'Nobody ever left without what they needed'",
          "live: low_health_bonus 30% under half health", "heal", "ally", 12, 0, 60,
          "Over the counter, quickly. Heals one ally, 30% more if they're below half health.",
          low_health_bonus={"below": 50, "bonus": 30}),
        A("andreas_venomancer", "The Antidote Shelf", "'a pharmacist knows where every antidote is kept'",
          "live: dispel and heals_dispelled_damage", "dispel", "party", 10, 0, 0,
          "Takes one poison or disease off every ally and heals them for the damage it would have done.",
          dispel_count=1, dispel_type=["poison", "disease"], heals_dispelled_damage=True),
    ]),
}

WAVE_IDS = list(ROSTER)


def write_waves(ids):
    """Each recruit's module -> tools/wave2/<id>.json, tools/wave3/<id>.json, tools/group_lines/<id>.json + voice."""
    for rid in ids:
        m = importlib.import_module(f"caelora_recruits.{rid}")
        importlib.reload(m)
        for folder, data in (("wave2", m.WAVE2), ("wave3", m.WAVE3), ("group_lines", m.GROUP)):
            (ROOT / "tools" / folder / f"{rid}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                                                                 encoding="utf-8")
        (ROOT / "tools/group_lines" / f"{rid}.voice.md").write_text(m.VOICE, encoding="utf-8")
        print(f"  waves written: {rid}")


def _only(argv):
    if "--only" not in argv:
        return None
    ids = set(argv[argv.index("--only") + 1].split(","))
    have = {r["recruit_id"] for r in json.loads((ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8"))["recruits"]}
    return ids | (have & set(ROSTER))


if __name__ == "__main__":
    if "--waves" in sys.argv:
        ids = sys.argv[sys.argv.index("--only") + 1].split(",") if "--only" in sys.argv else WAVE_IDS
        write_waves(ids)
        sys.exit(0)
    keep = _only(sys.argv)
    if keep is not None:
        ROSTER = {k: v for k, v in ROSTER.items() if k in keep}
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
