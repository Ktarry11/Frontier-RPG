#!/usr/bin/env python3
"""Add the six Legionnaire recruits (28 Dec 2026; project doc claude/recruit_legionnaire_route.md) to everything a recruit is in.

    PYTHONPATH=. python3 tools/build_legionnaire_recruits.py --waves     # their text files -> Waves 2 and 3, group lines, Sworn
                                                                         # skills, keepsakes, town, letters, the Unmapped
    PYTHONPATH=. python3 tools/build_legionnaire_recruits.py             # dry run of where they stand
    PYTHONPATH=. python3 tools/build_legionnaire_recruits.py --write     # records and kits

Runs on tools/build_sheet6_recruits.py, as the Tideweaver's six did. WHO they are is tools/writing/legionnaire_recruits.py.
What they SAY is one text file each, tools/legionnaire_recruits/<id>.txt, a line to a line:

    [section]            voice, traits, bond and arc (JSON), stages, w2lines, banter, w3lines, group, settler, sworn, keepsake,
                         letters (drop, cod, order, paid, trade, big, miss), quiet, unmapped
    key | what they say                      (the same key twice makes a list)
    [moment <id> <stage> <when>]             prompt | ...   line | ...   opt | you say => they say ; trust ; mood
    [history <id> <stage>]                   open | ...     opt | you say => they say ; trust ; how it looks
    [milestone <friend|sworn|reconciled>]    open | ...     opt | you say => they say ; trust
"""
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)

import build_sheet6_recruits as S6  # noqa: E402
from build_sheet4_recruits import A, P  # noqa: E402
from writing.legionnaire_recruits import BATCH  # noqa: E402

#: id -> (name, spec, class, level, zone, gender, colour, row)
ROSTER = {
    "davit_legionnaire": ("Davit Sargsyan", "legionnaire_requital", "Legionnaire", 11, "The Underbed", "male", "#D9792B", "front"),
    "brody_legionnaire": ("Brody Kowalchuk", "legionnaire_requital", "Legionnaire", 16, "Auberdine", "male", "#3F7D4E", "front"),
    "amadou_legionnaire": ("Amadou Sarr", "legionnaire_ravager", "Legionnaire", 13, "The Wandering Wood", "male", "#3553A4", "front"),
    "adnan_legionnaire": ("Adnan Begic", "legionnaire_ravager", "Legionnaire", 20, "The Backwater", "male", "#A8432F", "front"),
    "vikram_legionnaire": ("Vikram Dahiya", "legionnaire_cataclysm", "Legionnaire", 25, "The Undelivered", "male", "#E3A02E", "back"),
    "itzel_legionnaire": ("Itzel Solares", "legionnaire_cataclysm", "Legionnaire", 23, "Arrebol", "female", "#C8375B", "back"),
}
PINNED = {
    "davit_legionnaire": (70, 42),      # Keel-Up, by Rigger Sprock Two-Lunches
    "brody_legionnaire": (103, 69),     # Auberdine's south side, by Bartley Snook
    "amadou_legionnaire": (109, 105),   # Tanglefoot, by Walkmaster Ansel Thorne
    "adnan_legionnaire": (47, 147),     # Millward, by Greta Anvilhand's forge
    "vikram_legionnaire": (91, 87),     # Postmark, by Runner Kit Swift
    "itzel_legionnaire": (101, 85),     # Ocaso, by Leopoldo Varga
}
TAKEN = ("physical_damage_taken_pct", "magic_damage_taken_pct")


def T(rid, name, frm, engine, et, tt, cd, dur, value, desc, **kw):
    """A kit ability with no Force to pay: the bar's empty when a fight starts, and a trait shouldn't have to wait for it."""
    return A(rid, name, frm, engine, et, tt, cd, dur, value, desc, cost=0, **kw)


KITS = {
    "davit_legionnaire": (P("Twelve Years on His Belly", "'one square meter at a time'", max_health_pct=8, armor_pct=6), [
        T("davit_legionnaire", "One Square Meter", "'You make the world very small. It's one meter by one meter'",
          "live: cc_immune and damage taken reductions (self), as Jogvan's Ballast", "buff", "self", 12, 2, 100,
          "Davit makes the world one meter wide. For 2 turns nothing can stun, fear or charm him, and he takes 30% less damage.",
          stat_mods={"cc_immune": 1, **{k: -30 for k in TAKEN}}),
        T("davit_legionnaire", "Marked in Red", "'puts a red flag at the end of every one'",
          "live: damage taken up on one enemy (stat_mods on a debuff)", "debuff", "enemy", 12, 3, 100,
          "Davit puts a red flag by one enemy, so that everybody knows where to hit. For 3 turns it takes 15% more damage.",
          stat_mods={k: 15 for k in TAKEN}),
        T("davit_legionnaire", "Flat on Your Belly", "'Flat on the ground, everybody, now!'",
          "live: party damage reduction, as Mizan's Cyclone Shelter", "buff", "party", 14, 2, 100,
          "Davit shouts, and everybody's down before it goes off. For 2 turns the party takes 20% less damage.",
          stat_mods={k: -20 for k in TAKEN}),
    ]),
    "brody_legionnaire": (P("Nine Teams in Eleven Years", "'played hockey for nine teams in eleven years'", max_health_pct=10,
                            armor_pct=5), [
        T("brody_legionnaire", "Drop the Gloves", "'If you ran the goalie, you had to come and talk to Brody about it.'",
          "live: taunt on every enemy; spares_bosses (as Callum's)", "debuff", "all_enemies", 12, 2, 100,
          "Brody drops the gloves, and nobody on the other side can look at anything else. For 2 turns every enemy attacks him. Does "
          "not work on bosses.", stat_mods={"taunt": 1}, spares_bosses=True),
        T("brody_legionnaire", "You Want Him, You Get Me", "'he put his arm across Dougie like his mom does when she brakes'",
          "live: damage_share on one ally (as Sione's)", "buff", "ally", 12, 3, 100,
          "Brody puts his arm across an ally. For 3 turns half of every hit on them goes to Brody, 30% lighter.",
          damage_share={"pct": 50, "reduction_pct": 30}),
        T("brody_legionnaire", "Ice Pack", "'Ice, water, and then we'll look at the tape.'",
          "live: heals_pct_max", "heal", "ally", 12, 0, 40,
          "Brody slaps a bag of ice on an ally and tells them that they're good. Heals them for 30% of their maximum health.",
          heals_pct_max=30),
    ]),
    "amadou_legionnaire": (P("The Lion of Pikine", "'He'd won twenty-four fights out of twenty-six'", crit_chance_physical=5,
                             max_health_pct=6), [
        T("amadou_legionnaire", "Sabar Drums", "'the drums don't stop'", "live: party haste (as Djeni's Trade Wind)", "buff",
          "party", 12, 3, 100, "Amadou beats the time on his breastplate. For 3 turns every ally gains 10% haste.",
          stat_mods={"haste": 10}),
        T("amadou_legionnaire", "Put Him on the Sand", "'throwing older boys into the fish baskets'",
          "live: single-target physical damage", "damage", "enemy", 11, 0, 125,
          "Amadou picks one enemy up and puts it down again, on both shoulders, for heavy physical damage."),
        T("amadou_legionnaire", "Gris-Gris", "'Pape filled the third one himself, with sand off the beach.'",
          "live: cc_immune and damage taken reductions (self)", "buff", "self", 12, 3, 100,
          "Amadou holds the charm band, and he's standing on his own beach. For 3 turns nothing can stun, fear or charm him, and he "
          "takes 20% less damage.", stat_mods={"cc_immune": 1, **{k: -20 for k in TAKEN}}),
    ]),
    "adnan_legionnaire": (P("Fifth in a Row", "'the fifth coppersmith in his family'", armor_pct=6, crit_chance_physical=5), [
        T("adnan_legionnaire", "Beat It Flat", "'You take a flat sheet, and you hit it nine thousand times'",
          "live: single-target physical damage", "damage", "enemy", 11, 0, 125,
          "Adnan finds the raised spot on one enemy and hits it until there isn't one. Heavy physical damage."),
        T("adnan_legionnaire", "Red Hot", "'you put it in the fire, and it forgets'",
          "live: damage_dealt_pct on self", "buff", "self", 12, 3, 100,
          "Adnan heats the metal until it'll go wherever he likes. For 3 turns he deals 20% more damage.",
          stat_mods={"damage_dealt_pct": 20}),
        T("adnan_legionnaire", "Coffee, Slowly", "'He gives everybody coffee'", "live: heals_party_pct_max (as Sione's Sunday Choir)",
          "heal", "party", 12, 0, 40, "Adnan pours for everybody, and nobody's allowed to stand up while they drink it. Heals every ally "
          "for 15% of their maximum health.", heals_party_pct_max=15),
    ]),
    "vikram_legionnaire": (P("Eighty-Five Thirty-Two", "'his best was eighty-five meters and thirty-two centimeters'",
                             crit_chance_physical=6, haste=3), [
        T("vikram_legionnaire", "Run-Up", "'You ran in there for thirty meters and let go of a spear.'",
          "live: turn_meter_boost and damage_dealt_pct (self)", "buff", "self", 12, 2, 100,
          "Vikram takes his run-up. He takes his next turn straight away, and deals 15% more damage for 2 turns.",
          stat_mods={"damage_dealt_pct": 15}, turn_meter_boost=1.0),
        T("vikram_legionnaire", "Ninety Meters", "'He tells people that he wants ninety meters.'",
          "live: single-target ranged physical damage", "ranged_damage", "enemy", 11, 0, 130,
          "Vikram throws for the record, and one enemy's standing in the way. Heavy physical damage from any distance."),
        T("vikram_legionnaire", "Wind at Your Back", "'I can tell you what the wind was doing.'",
          "live: party crit chance (stat_mods on a party buff)", "buff", "party", 13, 3, 100,
          "Vikram licks a finger, holds it up, and tells everybody when to let go. For 3 turns every ally has 8% more chance to land a "
          "critical hit or spell.", stat_mods={"crit_chance_physical": 8, "crit_chance_spell": 8}),
    ]),
    "itzel_legionnaire": (P("She Doesn't Lose People", "'she'd never lost anybody in her life'", crit_chance_physical=4,
                            fire_damage_pct=5), [
        T("itzel_legionnaire", "Lava Bomb", "'a red-hot rock landed next to her foot'",
          "live: an area spell aimed at a row hits that row (as Djeni's)", "spell_damage", "enemy_aoe", 10, 0, 75,
          "Itzel sends one over from next door. It lands on one enemy row and hits everything in it with fire.",
          damage_school="fire"),
        T("itzel_legionnaire", "Hot Chocolate at the Top", "'You drink it at the top, in the dark, and you forgive everybody.'",
          "live: heals_pct_max", "heal", "ally", 12, 0, 40,
          "Itzel puts a hot cup into an ally's hands and holds them round it. Heals them for 30% of their maximum health.",
          heals_pct_max=30),
        T("itzel_legionnaire", "Read the Smoke", "'I can tell you what a volcano had for breakfast.'",
          "live: reveals_intent on every enemy and miss chance (as Kit's and Mizan's)", "debuff", "all_enemies", 12, 3, 100,
          "Itzel reads what's coming off them. For 3 turns the party sees what every enemy means to do, and they all miss 10% more "
          "often.", stat_mods={"miss_chance_pct": 10}, reveals_intent="all"),
    ]),
}

SRC = ROOT / "tools/legionnaire_recruits"
WHEN = ("drop", "cod", "order", "paid", "trade", "big", "miss")


def _opt(text, moment):
    said, rest = text.split(" => ", 1)
    parts = [p.strip() for p in rest.split(" ; ")]
    o = {"text": said.strip(), "reply": parts[0], "trust": int(parts[1])}
    if len(parts) > 2:
        o["mood" if moment else "impression"] = int(parts[2]) if moment else parts[2]
    return o


def read(rid):
    """Their text file as {section: {key: line or [lines]}}, plus "moments", "history" and "milestones"."""
    out, name, rows = {"moments": [], "history": [], "milestones": {}}, None, []

    def close():
        if name is None:
            return
        kind, *args = name.split()
        if kind == "voice":
            out["voice"] = "\n".join(rows).strip() + "\n"
        elif kind in ("traits", "bond", "arc", "sworn", "keepsake"):
            out[kind] = json.loads("\n".join(rows))
        else:
            pairs = [tuple(p.strip() for p in r.split(" | ", 1)) for r in rows if r.strip()]
            if kind == "letters":
                out[kind] = pairs
            elif kind in ("moment", "history", "milestone"):
                d = {k: v for k, v in pairs if k != "opt"}
                d["options"] = [_opt(v, kind == "moment") for k, v in pairs if k == "opt"]
                if kind == "moment":
                    out["moments"].append({"id": args[0], "stage": args[1], "when": args[2], **d})
                elif kind == "history":
                    out["history"].append({"id": args[0], "stage": int(args[1]), **d})
                else:
                    out["milestones"][args[0]] = d
            else:
                sec = {}
                for k, v in pairs:
                    sec.setdefault(k, []).append(v)
                out[kind] = {k: v if len(v) > 1 else v[0] for k, v in sec.items()}
    for line in (SRC / f"{rid}.txt").read_text(encoding="utf-8").splitlines():
        m = re.fullmatch(r"\[([a-z0-9_ ]+)\]", line.strip())
        if m:
            close()
            name, rows = m.group(1), []
        else:
            rows.append(line)
    close()
    return out


def _json(rel, change):
    p = ROOT / rel
    raw = p.read_text(encoding="utf-8")
    d = json.loads(raw)
    change(d)
    ind = len(re.match(r"[{\[]\n( *)", raw).group(1))
    p.write_text(json.dumps(d, indent=ind, ensure_ascii=False) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")


def _py(rel, rid, text, end):
    """Put a recruit's entry into a hand-kept Python table, just before the line that closes it."""
    p = ROOT / rel
    s = p.read_text(encoding="utf-8")
    s = re.sub(r'(?ms)^    "%s": .*?(?=^    "\w+": |^\})' % rid, "", s, count=1)
    at = s.index("\n" + end) + 1
    p.write_text(s[:at] + text + s[at:], encoding="utf-8")


def write_waves(ids):
    q = lambda x: json.dumps(x, ensure_ascii=False)                                         # noqa: E731
    letters = {}
    for rid in ids:
        r = read(rid)
        banter = {}
        for k, v in r["banter"].items():
            when, kind = k.split()
            banter.setdefault(when, []).append({"text": v, "kind": kind})
        wave2 = {"bond": {**r["bond"], "stages": r["stages"], "moments": r["moments"], "lines": r["w2lines"]}, "banter": banter}
        wave3 = {"traits": r["traits"], "lines": r["w3lines"]}
        lines = {k: v if isinstance(v, list) or k.startswith("lately_") else [v] for k, v in r["group"].items()}
        group = {"voice": f"{rid}.voice.md", "arc": r["arc"], "lines": lines, "history": r["history"],
                 "milestones": r["milestones"]}
        for folder, data in (("wave2", wave2), ("wave3", wave3), ("group_lines", group)):
            (ROOT / "tools" / folder / f"{rid}.json").write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n",
                                                                 encoding="utf-8")
        (ROOT / "tools/group_lines" / f"{rid}.voice.md").write_text(r["voice"], encoding="utf-8")

        s = r["settler"]
        first = rid.split("_")[0]
        town = {"ask_subject": s["ask_subject"], "ask_body": s["ask_body"].replace("\\n", "\n"),
                **{k: s[k] for k in ("yes", "no_room", "move_in", "home", "sworn_home")},
                "errand_back": {k[7:]: v for k, v in s.items() if k.startswith("errand_")},
                "complain": {k[2:]: v for k, v in s.items() if k.startswith("c_")},
                "party_year": s["party_year"], "party_sworn": s["party_sworn"]}
        _json("data/town/settlers.json", lambda d: d["settlers"].__setitem__(rid, town))
        ab = dict(r["sworn"]["ability"])
        slug = re.sub(r"[^a-z0-9]+", "_", ab["name"].lower()).strip("_")
        cost, value = ab.pop("cost"), ab.pop("effect_value")
        ab = {"ability_id": f"personal_sworn_{first}_{slug}", **ab, "resource_type": "force",
              "stat_mods": ab.get("stat_mods", {}), "ranks": [{"rank": 1, "level_req": 1, "cost": 0 * cost, "effect_value": value}]}
        _json("tools/wave4/sworn_skills.json", lambda d: d.__setitem__(rid, {"from": r["sworn"]["from"], "ability": ab}))
        _json("data/npcs/keepsakes.json", lambda d: d["keepsakes"].__setitem__(
            rid, {**r["keepsake"], "icon": f"col_keepsake_{first}", "stand_in": "col_charm_beast"}))
        u = r["unmapped"]
        _py("tools/unmapped_recruit_lines.py", rid, f'    "{rid}": {{\n' + "".join(f"        {q(k)}: {q(u[k])},\n" for k in
            ("first", "deep", "wipe", "remember")) + "    },\n", "}")
        _py("tools/quiet_banter.py", rid, f'    "{rid}": ({q(r["quiet"]["open"])},\n        {q(r["quiet"]["reply"])}),\n',
            "}\n\n\ndef _line")
        letters[rid] = r["letters"]
        print(f"  waves written: {rid}")
    p = ROOT / "tools/friend_letters/b09.py"
    p.write_text('"""Letters from friends, batch 9, the Legionnaires, out of tools/legionnaire_recruits/ by '
                 'tools/build_legionnaire_recruits.py --waves:\nthe order is drop, cod, order, paid, trade, big, miss."""\nL = {\n'
                 + "".join(f'"{rid}": [\n' + "".join(f" ({q(a)}, {q(b)}),\n" for a, b in rows) + "],\n"
                           for rid, rows in letters.items()) + "}\n", encoding="utf-8")


if __name__ == "__main__":
    if "--waves" in sys.argv:
        write_waves(list(ROSTER))
        sys.exit(0)
    S6.ROSTER, S6.KITS, S6.PINNED, S6.BATCH = ROSTER, KITS, PINNED, BATCH
    sys.exit(S6.main())
