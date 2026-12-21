#!/usr/bin/env python3
"""Add the six Tideweaver recruits (21 Dec 2026; project doc claude/tideweaver_recruits.md): records in
data/npcs/recruits.json, kits in data/npcs/personal_kits.json, and their Wave 2, Wave 3 and group-line files.
Idempotent. Runs on tools/build_sheet6_recruits.py's builder with this roster, as the Caelora route's twelve did.

    PYTHONPATH=. python3 tools/build_tideweaver_recruits.py --waves          # write tools/wave2, wave3, group_lines files
    PYTHONPATH=. python3 tools/build_tideweaver_recruits.py                  # dry run of the placement
    PYTHONPATH=. python3 tools/build_tideweaver_recruits.py --write --only djeni_tideweaver,nuwan_tideweaver

--only places just those (a pair goes into the world when every wave of theirs is written, because
tools/qa_recruit_complete.py fails a placed recruit who's half done); the ones already in recruits.json stay.

WHO is tools/writing/tideweaver_recruits.py, and each recruit's Waves 2 and 3 and group lines are one module in
tools/tideweaver_recruits/<id>.py (WAVE2, WAVE3, GROUP, VOICE). WHERE: on a coast at levels 12 to 30, each beside the
person their story knows (Kyle: "Low levels, 12 to 30"). Kits: one named passive and three abilities, every one quoting
their story and built only from mechanics other kits use, 10 to 15 turn cooldowns, instant.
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
from writing.tideweaver_recruits import BATCH  # noqa: E402

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "djeni_tideweaver": ("Djeni Fortes", "tideweaver_tempest", "Tideweaver", 13, "Northern Barrens", "female",
                         "#4FB3BF", "back"),
    "nuwan_tideweaver": ("Nuwan Perera", "tideweaver_wellspring", "Tideweaver", 15, "Ratchet", "male", "#E0B23A",
                         "back"),
    "jogvan_tideweaver": ("Jogvan Joensen", "tideweaver_abyss", "Tideweaver", 17, "Silverpine South", "male",
                          "#5B4B9A", "back"),
    "sione_tideweaver": ("Sione Taufa", "tideweaver_leviathan", "Tideweaver", 22, "Southshore", "male", "#2E8B7A",
                         "front"),
    "kit_tideweaver": ("Kit Ashby", "tideweaver_abyss", "Tideweaver", 25, "Zoram Strand", "female", "#7A5CC2", "back"),
    "mizan_tideweaver": ("Mizan Rahman", "tideweaver_tempest", "Tideweaver", 30, "Menethil Harbor", "male", "#3E9E9A",
                         "back"),
}
PINNED = {
    "djeni_tideweaver": (225, 236),    # the Merchant Coast beach, by Beachmaster Kizzle Fuseblast
    "nuwan_tideweaver": (45, 46),      # Ratchet's fish dock, by Fishmonger Gribble
    "jogvan_tideweaver": (140, 41),    # the Lordamere shore at the Decrepit Ferry, by Ferryman Gael
    "sione_tideweaver": (63, 53),      # Southshore Quay, by Netmender Rose Abernathy
    "kit_tideweaver": (17, 24),        # the Boatwrights' Beach at Zoram Strand, by Boatwright Illyen
    "mizan_tideweaver": (55, 80),      # the Drowned Row in Menethil Harbor, by Angler Celeste Boudreaux
}
DAMAGE_TAKEN = ("physical_damage_taken_pct", "magic_damage_taken_pct")
KITS = {
    "djeni_tideweaver": (P("Ten Thousand Hours on Kite Beach", "'the trade wind blows hard from November to June and "
                           "never once says sorry'", haste=5, crit_chance_spell=4), [
        A("djeni_tideweaver", "Trade Wind", "'the trade wind blows hard from November to June'",
          "live: party haste (stat_mods on a party buff, as Directing Traffic)", "buff", "party", 12, 3, 100,
          "Djeni calls the trade wind in behind the party. For 3 turns every ally gains 10% haste.",
          stat_mods={"haste": 10}),
        A("djeni_tideweaver", "Jump the Swell", "'She was the one they sent out when the wind got too strong'",
          "live: an area spell aimed at a row hits that row", "spell_damage", "enemy_aoe", 10, 0, 70,
          "Djeni rides a wave in over one enemy row and brings it down on them.", damage_school="nature"),
        A("djeni_tideweaver", "Quick Release", "'Kizzle Fuseblast cut her out of the crane'",
          "live: turn_meter_boost and damage taken reductions (self)", "buff", "self", 12, 2, 100,
          "Djeni pops her harness and is moving again at once. She takes her next turn straight away, and takes 20% "
          "less damage for 2 turns.", stat_mods={k: -20 for k in DAMAGE_TAKEN}, turn_meter_boost=1.0),
    ]),
    "nuwan_tideweaver": (P("Ten Summers on the Tower", "'he sat on Tower 3 for ten summers, watching swimmers'",
                           healing_done=6, haste=4), [
        A("nuwan_tideweaver", "Red Flag", "'a red flag morning'",
          "live: party damage reduction", "buff", "party", 12, 3, 100,
          "Nuwan raises the red flag and the whole party listens. For 3 turns the party takes 15% less damage.",
          stat_mods={k: -15 for k in DAMAGE_TAKEN}),
        A("nuwan_tideweaver", "Rescue Tube", "'pulling the foolish ones out of the rip'",
          "live: heals_pct_max and requires_target_below_pct", "heal", "ally", 12, 0, 50,
          "Nuwan throws the tube to an ally who's going under. Heals an ally below 40% health for 35% of their maximum "
          "health.", heals_pct_max=35, requires_target_below_pct=40),
        A("nuwan_tideweaver", "Rip Current", "'You never swim against a rip. You swim out of it sideways.'",
          "live: damage taken reductions on one ally (stat_mods on an ally buff)", "buff", "ally", 12, 2, 100,
          "Nuwan pulls an ally sideways out of the worst of it. For 2 turns they take 40% less damage.",
          stat_mods={k: -40 for k in DAMAGE_TAKEN}),
    ]),
    "jogvan_tideweaver": (P("Thirty Winters on the Longline", "'fished the deep water off the Faroe Islands for thirty "
                            "winters'", haste=3, crit_chance_spell=5), [
        A("jogvan_tideweaver", "Haul the Line", "'setting longlines a kilometre down for halibut and ling'",
          "live: single-target spell damage", "spell_damage", "enemy", 10, 0, 85,
          "Jogvan sets a line of cold into the deep and hauls it up through one enemy, hand over hand.",
          damage_school="frost"),
        A("jogvan_tideweaver", "Chain Dance", "'makes him go to the chain dance at Olavsoka every summer'",
          "live: party damage dealt and damage taken (stat_mods on a party buff)", "buff", "party", 13, 3, 100,
          "Jogvan starts the old ballad, and the whole party links arms and keeps the step. For 3 turns every ally deals "
          "10% more damage and takes 10% less.", stat_mods={"damage_dealt_pct": 10, **{k: -10 for k in DAMAGE_TAKEN}}),
        A("jogvan_tideweaver", "Ballast", "'like a man carrying a full net up a ladder'",
          "live: cc_immune and damage taken reductions (self)", "buff", "self", 12, 2, 100,
          "Jogvan sets his weight low like a boat in a swell. For 2 turns nothing can stun, fear or charm him, and he takes "
          "25% less damage.", stat_mods={"cc_immune": 1, **{k: -25 for k in DAMAGE_TAKEN}}),
    ]),
    "sione_tideweaver": (P("Fourteen Seasons in the Front Row", "'played prop for his village club every Saturday'",
                           max_health_pct=10, armor_pct=10), [
        A("sione_tideweaver", "Scrum Down", "'played rugby before he could read'",
          "live: taunt on every enemy; spares_bosses (as Callum's)", "debuff", "all_enemies", 12, 2, 100,
          "Sione drops his shoulder and binds on. For 2 turns every enemy attacks him and nobody else. Does not work on "
          "bosses.", stat_mods={"taunt": 1}, spares_bosses=True),
        A("sione_tideweaver", "Mother and Calf", "'in the water beside a mother and her calf'",
          "live: damage_share on one ally (as Ryan's, aimed at one)", "buff", "ally", 12, 3, 100,
          "Sione swims in close beside an ally the way the mother keeps her calf. For 3 turns half of every hit on them "
          "goes to Sione instead, 30% lighter.", damage_share={"pct": 50, "reduction_pct": 30}),
        A("sione_tideweaver", "Sunday Choir", "'leads the women's harmonies in the church choir'",
          "live: heals_party_pct_max (as Karmenu's Sworn)", "heal", "party", 12, 0, 40,
          "Sione starts a hymn in four parts and the party finds its breath. Heals every ally for 15% of their health.",
          heals_party_pct_max=15),
    ]),
    "kit_tideweaver": (P("Four Thousand Metres Down", "'flying it on a four kilometre tether through the black water'",
                         crit_chance_spell=5, haste=3), [
        A("kit_tideweaver", "Sonar Ping", "'flying it on a four kilometre tether through the black water'",
          "live: reveals_intent on every enemy and magic damage taken up (as Valeria's)", "debuff", "all_enemies", 12, 3,
          100, "Kit pings the whole fight like a seabed survey. For 3 turns every enemy takes 10% more magic damage, and "
          "the party sees what each one means to do.", stat_mods={"magic_damage_taken_pct": 10}, reveals_intent="all"),
        A("kit_tideweaver", "Tether", "'on a four kilometre tether'",
          "live: death_prevent on one ally (as Stoyan's Sworn, aimed at one)", "buff", "ally", 14, 3, 100,
          "Kit clips an ally to her line and doesn't let go. For 3 turns, the first blow that would kill them leaves them "
          "at 1 health instead.", death_prevent={"hp": 1}),
        A("kit_tideweaver", "Bioluminescence", "'fell in love with the deep sea at nine watching a documentary about "
          "anglerfish'", "live: an area effect lands on the row you aim it at (as Marcus's)", "spell_dot", "enemy_aoe",
          10, 4, 40, "Kit lights up the deep cold under an enemy row. For 4 turns everything standing in it takes frost "
          "damage.", damage_school="frost"),
    ]),
    "mizan_tideweaver": (P("Twenty Years of Warnings", "'cycling from village to village with a megaphone and a set of "
                           "signal flags'", haste=4, crit_chance_spell=4), [
        A("mizan_tideweaver", "Signal Flags", "'a set of signal flags whenever a storm came in off the Bay of Bengal'",
          "live: party haste and spell crit (stat_mods on a party buff)", "buff", "party", 13, 3, 100,
          "Mizan runs the flags up and the whole party moves as one. For 3 turns every ally gains 8% haste and 5% more "
          "chance to land a critical spell.", stat_mods={"haste": 8, "crit_chance_spell": 5}),
        A("mizan_tideweaver", "Megaphone", "'cycling from village to village with a megaphone'",
          "live: miss_chance_pct on every enemy (as Valeria's)", "debuff", "all_enemies", 12, 2, 100,
          "Mizan's voice cuts through everything. For 2 turns every enemy misses 20% more often.",
          stat_mods={"miss_chance_pct": 20}),
        A("mizan_tideweaver", "Cyclone Shelter", "'getting the last families inside'",
          "live: party damage taken reductions", "buff", "party", 14, 2, 100,
          "Mizan gets everybody under cover. For 2 turns the party takes 25% less damage.",
          stat_mods={k: -25 for k in DAMAGE_TAKEN}),
    ]),
}

WAVE_IDS = list(ROSTER)


def write_waves(ids):
    """Each recruit's module -> tools/wave2/<id>.json, tools/wave3/<id>.json, tools/group_lines/<id>.json + voice."""
    for rid in ids:
        m = importlib.import_module(f"tideweaver_recruits.{rid}")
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
