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
}
PINNED = {
    "sjoerd_hunter": (180, 163),       # the low side of Widow Sorrel's orchard on the Leaning Acre
    "doina_starcaller": (126, 166),    # her eleven rows on the Millwater Isles' mill slope
    "urska_chronomancer": (48, 48),    # Lanternhang's Collar, by Lamplighter Tamsin Wick
    "tibor_reaper": (175, 74),         # the mouth of the Warrens, by Scout Ferra Quill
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
