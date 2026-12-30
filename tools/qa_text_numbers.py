#!/usr/bin/env python3
"""Every number a skill's words give has to be one of its own numbers.

    PYTHONPATH=. python3 tools/qa_text_numbers.py

Rejuvenation said "over 4 turns" for seven weeks after it was made to last 3. The words and the numbers live side by side in
data/abilities/*.json, and nothing compared them. This does, for turns and for percentages: a number in the words that isn't anywhere in the
skill's data (as itself, as a share of one, or the other way round, "33% less" for 0.67) is reported. What's true and can't be found
that way is in ALLOW, with the reason.
"""
import glob
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORDS = dict(zip("one two three four five six seven eight nine ten".split(), range(1, 11)))
#: ability id -> why the number's right
STANCE = "combat/tank_stance.py TANK_DAMAGE"
TIDE = "combat/tide.py's own constants, read there"
FORCE = "combat/force.py's own constants, read there one by one on 28 Dec 2026"
ALLOW = {
    **{f"legionnaire_{i}": FORCE for i in (
        "borrowed_blow", "payback_stance", "drum_the_shield", "fire_temper", "stone_temper", "frost_temper", "storm_temper", "come_and_try_it", "executioners_fall", "draw_back",
        "drop_the_sky", "ravager_knows_when", "requital_spills_over")},
    **{i: STANCE for i in (
        "cultist_twilight_domain", "felsworn_tyrants_mantle", "guardian_bulwark_stance", "knight_of_xoroth_aura_of_dread", "paladin_righteous_fury",
        "primalist_stoneheart", "reaper_dominion", "starcaller_lunar_authority", "sun_cleric_seraphs_vigil", "templar_oath_of_the_wall",
        "witch_hunter_black_knights_vigil")},
    **{i: TIDE for i in (
        "tideweaver_brinebreak", "tideweaver_barnacle_skin", "tideweaver_bleed_the_tide", "tideweaver_spring_tide", "tideweaver_springs_return",
        "tideweaver_blackwater_lance", "tideweaver_hadal_collapse", "tideweaver_surface", "tideweaver_rogue_wave", "tideweaver_call_of_the_trench_ghost")},
    "legionnaire_requital_holding_a_grudge": "combat/force.py HELD_ANSWER is the usual 30%",
    "mage_cryotherapist_cryolance": "combat/abilities.py CRYO_HEAL_SHARE",
    **{i: TIDE for i in ("tideweaver_abyss_surface_tension", "tideweaver_tempest_endless_wave", "tideweaver_wellspring_endless_spring")},
    "starcaller_aspect_of_the_goddess": "combat/class_riders.py GODDESS_HEAL",
    "tideweaver_wellspring_spring_shield": TIDE,
    "mage_arcane_arcane_potency": "30 at both points: 15 a point",
    "bloodmage_eternal_curse": "combat/forms.py, the eternal entry",
    "shaman_earthen_guardian": "combat/guardian_stance.py",
    "mage_cryotherapy_stance": "combat/spec_kits.py's stance numbers",
}


def numbers(o, out):
    if isinstance(o, bool):
        return out
    if isinstance(o, (int, float)):
        out.add(round(float(o), 4))
    elif isinstance(o, dict):
        for k, v in o.items():
            if not k.startswith("_") and k not in ("description", "level_req", "cost", "rank"):
                numbers(v, out)
    elif isinstance(o, list):
        for v in o:
            numbers(v, out)
    return out


def problems(a):
    text, have, bad = a.get("description") or "", numbers(a, set()), []
    for m in re.finditer(r"\b(\d+|one|two|three|four|five|six|seven|eight|nine|ten)\s+(?:more\s+|full\s+|of (?:your|its|their)\s+)?turns?\b", text, re.I):
        w = m.group(1).lower()
        n = int(w) if w.isdigit() else WORDS[w]
        if n > 1 and float(n) not in have and float(-n) not in have:
            bad.append(m.group(0))
    for m in re.finditer(r"(\d+(?:\.\d+)?)%", text):
        n = float(m.group(1))
        near = {round(v, 4) for v in (n, -n, n / 100, -n / 100, 1 + n / 100, 1 - n / 100)}
        if not near & have:
            bad.append(m.group(0))
    return bad


def talent_problems(t):
    """A talent's words give what it's worth with every point in it (or say "per rank")."""
    pts, base = t.get("max_points") or 1, numbers(t, set())
    have = [h * k for h in base for k in range(1, pts + 1)]
    bad = []
    for m in re.finditer(r"(\d+(?:\.\d+)?)%|\b(\d+) turns?", t["description"]):
        v = float(m.group(1) or m.group(2))
        if v == 1 or re.search(r"(below|above|under|over)\s*$", t["description"][:m.start()]):
            continue
        near = [abs(abs(h) - v) for h in have] + [abs(abs(h) * 100 - v) for h in have] + [abs(abs(1 - h) * 100 - v) for h in have if h > .2]
        if min(near, default=9) > 1.01:
            bad.append(m.group(0))
    return bad


def talents(o):
    if isinstance(o, dict):
        if o.get("talent_id") and o.get("description") and not (o.get("effects") or {}).get("unlock_ability"):
            yield o
        for k, v in o.items():
            if k != "_source":
                yield from talents(v)
    elif isinstance(o, list):
        for v in o:
            yield from talents(v)


def main():
    out, seen = [], 0
    for f in sorted(glob.glob(str(ROOT / "data/talents/*.json"))):
        for t in talents(json.loads(Path(f).read_text(encoding="utf-8"))):
            seen += 1
            if t["talent_id"] not in ALLOW:
                out += [f"{t['talent_id']}: the words say \"{p}\", its numbers don't. {t['description'][:170]}" for p in talent_problems(t)]
    for f in sorted(glob.glob(str(ROOT / "data/abilities/*.json"))):
        d = json.loads(Path(f).read_text(encoding="utf-8"))
        rows = d.get("abilities", d) if isinstance(d, dict) else d
        for a in (rows.values() if isinstance(rows, dict) else rows):
            if not isinstance(a, dict) or not a.get("ability_id"):
                continue
            seen += 1
            for p in problems(a):
                if a["ability_id"] not in ALLOW:
                    out.append(f"{a['ability_id']} ({a['name']}): the words say \"{p}\", its numbers don't. {a['description'][:170]}  [duration {a.get('duration')}, cooldown {a.get('cooldown')}]")
    print("\n".join("  - " + o for o in out))
    print(f"{seen} skills and talents read, {len(out)} numbers in the words that aren't in the skill")
    return 1 if out else 0


if __name__ == "__main__":
    sys.exit(main())
