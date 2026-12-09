#!/usr/bin/env python3
"""Add the Sheet 9 companions (the Wetlands, the Badlands, the Searing Gorge and the Burning Steppes, 9 Dec 2026):
records in data/npcs/recruits.json, kits in data/npcs/personal_kits.json. Idempotent. Runs on
tools/build_sheet6_recruits.py's builder with this sheet's roster.

    PYTHONPATH=. python3 tools/build_sheet9_recruits.py            # dry run
    PYTHONPATH=. python3 tools/build_sheet9_recruits.py --write
    PYTHONPATH=. python3 tools/build_sheet9_recruits.py --write --only beau_druid,ulises_druid

--only places just those (a pair goes into the world when every wave of theirs is written, because
tools/qa_recruit_complete.py fails a placed recruit who's half done); the ones already in recruits.json stay.

Kyle, 9 Dec 2026: "Lets clear recruits first for wetlands, badlands, stepps, and gorge... maybe about 8 recruits in
total? lets have 5 white guys, 2 latinos, and 1 middle eastern", and "feel free to remove the ban on class specs. We
can have resto and feral druid." WHO is tools/writing/sheet9_recruits.py. WHERE: beside the people their stories
already know, each at his region's levels. Kits: one named passive and three abilities, every one quoting his story and
built only from mechanics other kits use, 10 to 15 turn cooldowns, instant.
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

import build_sheet6_recruits as S6  # noqa: E402
from build_sheet4_recruits import A, P  # noqa: E402
from writing.sheet9_recruits import BATCH  # noqa: E402

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "beau_druid": ("Beau Thibodeaux", "druid_feral", "Druid", 35, "Wetlands South", "male", "#6B7A3A", "front"),
    "ulises_druid": ("Ulises Cardenas", "druid_restoration", "Druid", 31, "Menethil Harbor", "male", "#4E8A4A",
                     "back"),
    "wyatt_ranger": ("Wyatt Sorensen", "ranger_farstrider", "Ranger", 38, "Badlands North", "male", "#B0542E", "back"),
    "gilberto_paladin": ("Gilberto Baca", "paladin_retribution", "Paladin", 44, "Badlands South", "male", "#B8442E",
                         "front"),
    "mathieu_primalist": ("Mathieu Belanger", "primalist_mountain_king", "Primalist", 47, "Thorium Point", "male",
                          "#6A6E78", "front"),
    "einar_tinker": ("Einar Hallgrimsson", "tinker_invention", "Tinker", 50, "The Cauldron", "male", "#B08A3A",
                     "back"),
    "jack_warrior": ("Jack Riordan", "warrior_fury", "Warrior", 53, "Flame Crest", "male", "#8A5A32", "front"),
    "saif_hunter": ("Saif Al Ketbi", "hunter_beast_mastery", "Hunter", 56, "The West Steppes", "male", "#C8B48A",
                    "back"),
}
PINNED = {
    "beau_druid": (54, 62),          # out on the water past the Arceneaux landing, by Thibault
    "ulises_druid": (72, 86),        # the drowned row, beside Herbalist Wenna Thorne
    "wyatt_ranger": (120, 94),       # the slot canyons, near Priya Natarajan's survey
    "gilberto_paladin": (120, 120),  # his family's chapel among the hoodoos, near Lorraine Pike
    "mathieu_primalist": (18, 74),   # the freed people's yard, between Freed Kerra and Jory Coalsack
    "einar_tinker": (98, 32),        # with Helga Sveinsdottir's forward vent team
    "jack_warrior": (60, 96),        # the Herders' Yard, by Herd-Master Ganbold
    "saif_hunter": (56, 40),         # the Banners' camp, by Aigerim
}
KITS = {
    "beau_druid": (P("Twenty Years on the Water", "'Beau ran a shrimp boat out of Houma for twenty years'",
                     max_health_pct=8, armor_pct=8), [
        A("beau_druid", "Went In After Him", "'Beau went in after him without thinking'",
          "live: damage_share - every hit on the chosen ally lands on Beau instead, 40% smaller", "buff", "ally", 12, 3,
          100, "For 3 turns, every hit aimed at the chosen ally lands on Beau instead, and he takes 40% less from it.",
          damage_share={"pct": 100, "reduction_pct": 40}),
        A("beau_druid", "Everything With Teeth", "'keep everything with teeth on the other side of the channel'",
          "live: party damage reduction + taunts_all", "buff", "party", 12, 4, 100,
          "For 4 turns enemies target Beau first and the party takes 15% less damage.",
          stat_mods={"physical_damage_taken_pct": -15, "magic_damage_taken_pct": -15}, taunts_all=True),
        A("beau_druid", "There's a Pot On", "'if you're hungry there's a pot on'",
          "live: heals_party_pct_max and party_resource_pct", "heal", "party", 15, 0, 40,
          "He feeds everyone. Heals the party for 15% of their maximum health and gives back 10% of their resource.",
          heals_party_pct_max=15, party_resource_pct=10),
    ]),
    "ulises_druid": (P("Fifteen Years in the Lagoon", "'Ulises studied mangroves for fifteen years'",
                       healing_done=6, haste=5), [
        A("ulises_druid", "Knee High in Three Weeks", "'three weeks later they were knee high, which isn't possible'",
          "live: tick_growth_pct - each tick heals 50% more than the last", "hot", "ally", 10, 5, 26,
          "Heals an ally each turn for 5 turns, healing 50% more with each turn it continues.", tick_growth_pct=50),
        A("ulises_druid", "The Roots Hold the Coast", "'the only thing holding this shore together'",
          "live: absorb_refreshes", "buff", "party", 15, 4, 100,
          "For 4 turns the party carries a shield that is rebuilt at the end of each of their turns. It does not "
          "stack.", absorb=60, absorb_refreshes=True),
        A("ulises_druid", "Because Nobody Else Was Coming", "'because nobody else was coming'",
          "live: requires_target_below_pct and heals_pct_max", "heal", "ally", 12, 0, 50,
          "Usable on an ally below 30% health. Heals them for at least half their maximum.",
          requires_target_below_pct=30, heals_pct_max=50),
    ]),
    "wyatt_ranger": (P("Fourteen Years on the Towers", "'Wyatt guided climbers out of Moab for fourteen years'",
                       crit_chance_physical=4, dodge=4), [
        A("wyatt_ranger", "The Fun Way", "'I know the fun way'",
          "live: a ranged attack reaches any row (combat/rows.py) and high_health_bonus", "ranged_damage", "enemy", 10,
          0, 85, "A shot at any enemy in any row, dealing 50% more damage to a target above 60% health.",
          high_health_bonus={"above": 60, "bonus": 50}),
        A("wyatt_ranger", "Clipped In", "'the one that was clipped to the rope the day it was cut'",
          "live: verified against its text 13 Nov 2026 (death_prevent)", "buff", "self", 15, 10, 100,
          "The next hit that would drop Wyatt below 20% health instead leaves him at 20%.",
          death_prevent={"pct": 20, "lethal_only": False}),
        A("wyatt_ranger", "Reading the Rock", "'he could get to places nobody else could'",
          "live: reveals_intent - the combat log says what each revealed enemy will do on its next turn", "buff",
          "party", 12, 3, 0, "For 3 turns the party sees each enemy's next ability before it is used, and gains 8% "
          "critical strike chance.", stat_mods={"crit_chance_physical": 8, "crit_chance_spell": 8},
          reveals_intent="all"),
    ]),
    "gilberto_paladin": (P("Nine Generations", "'Gilberto's family has lived in Chimayo for nine generations'",
                           armor_pct=6, crit_chance_physical=3), [
        A("gilberto_paladin", "Brick by Brick", "'brick by brick, with whoever will help'",
          "live: consecutive_target_bonus - 20% per attack in a row on the same target, to 100%", "damage", "enemy",
          10, 0, 70, "Deals 20% more damage for each consecutive turn Gilberto has attacked this target, up to 100%.",
          consecutive_target_bonus={"pct": 20, "cap": 100}),
        A("gilberto_paladin", "Built to Last a Hundred Years", "'He builds things to last a hundred years'",
          "live: armor_ignore_pct 60, added to the caster's armour penetration for this one swing", "damage", "enemy",
          10, 0, 95, "A heavy blow that ignores 60% of the target's armour.", armor_ignore_pct=60),
        A("gilberto_paladin", "Warm and Gold and Very Patient", "'Something answered him there, warm and gold and very "
          "patient'", "live: heals_lowest_ally_pct 70", "spell_damage", "enemy", 12, 0, 80,
          "Holy damage to one enemy that heals the most wounded ally for 70% of the amount.", damage_school="holy",
          heals_lowest_ally_pct=70),
    ]),
    "mathieu_primalist": (P("Two Kilometres Down", "'two kilometres underground, on a crew of six'",
                            armor_pct=10, max_health_pct=8), [
        A("mathieu_primalist", "Stand on the Stone", "'Stand on the stone, not the crust'",
          "live: party damage reduction + taunts_all", "buff", "party", 12, 4, 100,
          "For 4 turns enemies target Mathieu first and the party takes 20% less damage.",
          stat_mods={"physical_damage_taken_pct": -20, "magic_damage_taken_pct": -20}, taunts_all=True),
        A("mathieu_primalist", "Held Up the Tunnel", "'he could hold up a tunnel with his hands, and he did'",
          "live: verified against its text 13 Nov 2026 (party death_prevent)", "buff", "party", 15, 3, 100,
          "For 3 turns, the first blow that would kill any ally leaves them at 1 health instead. Once each.",
          death_prevent={"hp": 1}),
        A("mathieu_primalist", "Counting Heads", "'he still counts them every morning in his head'",
          "live: heals_lowest_ally_pct 80 - the most wounded living ally is healed for 80% of the damage dealt",
          "damage", "enemy", 10, 0, 75, "An axe blow that heals the most wounded ally for 80% of the damage dealt.",
          heals_lowest_ally_pct=80),
    ]),
    "einar_tinker": (P("Svartsengi", "'a geothermal engineer at the Svartsengi plant'", healing_done=6,
                       fire_resistance=10), [
        A("einar_tinker", "A Valve for Everything", "'a valve for every problem'",
          "live: grants_turn - the healed ally's turn meter is filled", "heal", "ally", 12, 0, 55,
          "Heals an ally and lets them act again immediately.", grants_turn=True),
        A("einar_tinker", "Mind the Crust", "'Mind the crust there, it's thinner than it looks'",
          "live: verified against its text 13 Nov 2026 (party damage_taken_pct)", "buff", "party", 10, 2, 100,
          "Einar reads the gauge and calls the blow before it lands. For 2 turns the party takes 25% less damage.",
          stat_mods={"damage_taken_pct": -0.25}),
        A("einar_tinker", "Hot Water Through Winter", "'so nobody there spends another winter cold'",
          "live: wounded_allies_bonus_pct", "heal", "party", 12, 0, 60,
          "Heals the party, healing 25% more for each ally below half health.", wounded_allies_bonus_pct=25),
    ]),
    "jack_warrior": (P("Thirty Years in the Saddle", "'Jack drove cattle across the Kimberley for thirty years'",
                       haste=5, crit_chance_physical=4), [
        A("jack_warrior", "Twelve Hundred Head", "'walking twelve hundred head down the Gibb River Road'",
          "live: an area attack aimed at a row hits that row", "damage", "enemy_aoe", 10, 0, 65,
          "Strikes every enemy in one row once."),
        A("jack_warrior", "Never Stayed Anywhere", "'he never stayed in one place long enough to call it home'",
          "live: turn_on_kill", "buff", "self", 10, 4, 100,
          "Jack is ready to act at once, and for 4 turns a killing blow from him gives him his next action at once.",
          turn_meter_boost=1.0, turn_on_kill=True),
        A("jack_warrior", "Best Man in a Crisis", "'the best man in a crisis'",
          "live: cannot_miss and always_crits", "damage", "enemy", 15, 0, 130,
          "One attack that cannot miss and always critically strikes.", cannot_miss=True, always_crits=True),
    ]),
    "saif_hunter": (P("A Falcon at Six", "'his father put a falcon on his wrist when he was six'", pet_damage=10,
                      crit_chance_physical=3), [
        A("saif_hunter", "Najma", "'this is Najma, and she's already decided whether she likes you'",
          "live: summon_pet", "summon_pet", "self", 12, 0, 40, "Calls Najma, his saker falcon, to fight beside him.",
          summon_pet_template="war_falcon", pet_name="Najma"),
        A("saif_hunter", "She's Already Decided", "'she's already decided whether she likes you'",
          "live: reveals_intent and sure_target", "debuff", "enemy", 12, 3, 0,
          "For 3 turns, shows what the target will do next, and the party's attacks on it cannot miss.",
          reveals_intent="all", sure_target=True),
        A("saif_hunter", "The Stoop", "'he brought in more than any eagle that winter'",
          "live: high_health_bonus", "ranged_damage", "enemy", 10, 0, 85,
          "A falcon's dive. Deals 60% more damage to a target above 80% health.",
          high_health_bonus={"above": 80, "bonus": 60}),
    ]),
}

def _only(argv):
    """The ids after --only, plus every Sheet 9 recruit already in the world, so a rerun never drops one."""
    import json
    if "--only" not in argv:
        return None
    ids = set(argv[argv.index("--only") + 1].split(","))
    have = {r["recruit_id"] for r in json.loads((ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8"))["recruits"]}
    return ids | (have & set(ROSTER))


if __name__ == "__main__":
    keep = _only(sys.argv)
    if keep is not None:
        ROSTER = {k: v for k, v in ROSTER.items() if k in keep}
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
