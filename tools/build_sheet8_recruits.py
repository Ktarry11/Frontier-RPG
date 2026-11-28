#!/usr/bin/env python3
"""Add the sheet-8 companions (the Caelora start route) as each is placed: records in data/npcs/recruits.json, kits in
data/npcs/personal_kits.json. Idempotent. Runs on tools/build_sheet6_recruits.py's builder with this sheet's roster.

    PYTHONPATH=. python3 tools/build_sheet8_recruits.py            # dry run
    PYTHONPATH=. python3 tools/build_sheet8_recruits.py --write

WHO is tools/writing/sheet8_recruits.py, from the profiles in docs/recruits/. WHERE: the posts the maps already keep for
them (RECRUIT_SPOTS in tools/handbuilt_caelora_lumen_reach.py and tools/handbuilt_caelora_white_expanse.py): Pedro
Alves (healer, 3) at his dispensary in Lumen Reach's Earthborn Lodge, Marcelo Ibanez (melee, 5) at his tent below the
White Expanse's Fallen Arches. The other six wait for their zones. Their bonds, banter, relationships, Sworn skills and
keepsakes are in the usual places (tools/wave2/, tools/wave3/, tools/wave4/, data/npcs/keepsakes.json). Kits: one named
passive and three abilities, every one quoting his story and built only from mechanics other kits use, 10 to 15 turn
cooldowns.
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
from writing.sheet8_recruits import BATCH  # noqa: E402

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "pedro_witchdoctor": ("Pedro Alves", "witch_doctor_brewing", "Witch Doctor", 3, "Lumen Reach", "male",
                          "#6F8F3A", "back"),
    "marcelo_barbarian": ("Marcelo Ibanez", "barbarian_brutality", "Barbarian", 5, "The White Expanse", "male",
                          "#8A6A4A", "front"),
}
PINNED = {"pedro_witchdoctor": (26, 68),     # at his dispensary in the Earthborn Lodge
          "marcelo_barbarian": (94, 103)}    # by his tent below the Fallen Arches

KITS = {
    "pedro_witchdoctor": (P("Third Generation Behind the Counter", "'the third generation behind the same counter'",
                            healing_done=8, mp5=6), [
        A("pedro_witchdoctor", "One More Cup", "'always makes one more cup than there are people'",
          "live: wounded_allies_bonus_pct", "heal", "party", 10, 0, 50,
          "Heals the party, 20% more for each wounded ally.", wounded_allies_bonus_pct=20),
        A("pedro_witchdoctor", "Sit Down When You're Hurt", "'people who won't sit down when they're hurt'",
          "live: missing_health_bonus_pct 100 - the heal grows in a straight line to double on a target at no health",
          "heal", "ally", 10, 0, 70,
          "Heals an ally for more the lower their health is, up to double at critical.",
          missing_health_bonus_pct=100),
        A("pedro_witchdoctor", "Rest and a Good Tea", "'most things get better with rest, a good tea and someone "
          "listening'", "live: tick_growth_pct - each tick heals 40% more than the last", "hot", "ally", 12, 5, 30,
          "Heals an ally each turn for 5 turns, healing 40% more with each turn it continues.", tick_growth_pct=40),
    ]),
    "marcelo_barbarian": (P("The Only Thing He Was Best At", "'the only thing he's ever been the best at'",
                            crit_chance_physical=5, armor_penetration_pct=5), [
        A("marcelo_barbarian", "Knocks to Hear What's Inside", "'knocks on walls to hear what's inside'",
          "live: armor_ignore_pct", "damage", "enemy", 10, 0, 90,
          "He finds where it gives. An attack that ignores 50% of the target's armour.", armor_ignore_pct=50),
        A("marcelo_barbarian", "That One's Coming Down", "'Okay, that one's coming down.'",
          "existing (damage on an enemy row)", "damage", "enemy_aoe", 12, 0, 70,
          "One wide swing of the hammer through every enemy in one row."),
        A("marcelo_barbarian", "Too Tired to Think", "'he likes hard work because it leaves him too tired to think'",
          "existing (self buff stat_mods)", "buff", "self", 12, 4, 100,
          "For 4 turns, Marcelo deals 20% more damage and acts 15% faster.",
          stat_mods={"damage_dealt_pct": 20, "haste": 15}),
    ]),
}

if __name__ == "__main__":
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
