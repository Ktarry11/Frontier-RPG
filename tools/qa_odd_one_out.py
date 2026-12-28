"""Does the same thing work the same way for every class? And is anything you pay for worse than swinging your weapon?

    PYTHONPATH=. python3 tools/qa_odd_one_out.py [--all]

Kyle, 27 Dec 2026: a Stormbringer's staff out-hit a Tinker's polearm, because seven classes' plain Attack still had a hidden 42 damage in it. "didnt monkeys look for weird
bugs like this? or terrible talents? or balance issues". They don't: a monkey finds crashes, and the damage sims add up a whole fight. This compares one class with the rest.

  1  every class's plain Attack is the same thing: no damage of its own, the same speed, free
  2  a talent isn't worth a third of what the same kind of talent is worth everywhere else
  3  a spec's own damage skills beat its plain Attack for the time they take (a cat's Wrath doesn't have to: it's not a cat's skill)
"""
import collections
import contextlib
import io
import json
import os
import random
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
#: looked at, and it's meant to be like that: (skill, why)
MEANT = {"Judgement": "spends a Seal, which adds its own damage", "Throw Weapon": "a tank's or a fighter's way to hit the back row", "Seeking Flame": "it burns after it lands", "Soulspear": "it gives souls", "Frozen Tankard": "it slows what it hits"}
bad, done = [], 0
books = {}
for f in sorted((ROOT / "data/abilities").glob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    books[f.stem] = [a for a in (d.get("abilities", []) if isinstance(d, dict) else d) if isinstance(a, dict)]
kinds = collections.defaultdict(list)
for cls, book in books.items():
    for a in book:
        if a.get("ability_id") == f"{cls}_attack":
            kinds[(a["ranks"][0]["effect_value"], a["ranks"][0].get("cost", 0), a.get("cooldown", 0), a.get("cast_speed"))].append(cls)
done += sum(map(len, kinds.values()))
if len(kinds) > 1:
    for k, who in sorted(kinds.items(), key=lambda kv: -len(kv[1]))[1:]:
        bad.append(f"plain Attack is (damage, cost, cooldown, speed) {k} for {', '.join(who)} and not for anybody else")

worth = collections.defaultdict(list)
for f in sorted((ROOT / "data/talents").glob("*.json")):
    for n in json.loads(f.read_text(encoding="utf-8"))["nodes"]:
        eff = {k: v for k, v in (n.get("effects") or {}).items() if isinstance(v, (int, float)) and not isinstance(v, bool)}
        for k, v in eff.items():
            tail = re.search(r"_(damage|healing|crit|cost_pct|cooldown|cooldown_pct|duration)$", k)
            worth[("ability " + tail[1]) if k.startswith("ability_") and tail else k].append((abs(v), n, f.stem, len(n.get("effects") or {}) == 1 and not n.get("proc")))
for k, rows in worth.items():
    if len(rows) < 6:
        continue
    mid = statistics.median(r[0] for r in rows)
    for v, n, tree, alone in rows:
        done += 1
        if alone and v < mid * .33:
            bad.append(f"{tree}: {n['name']} gives {v:g} of {k} a point, and the middle of the game is {mid:g}")

with contextlib.redirect_stdout(io.StringIO()):
    import sim_matrix as M
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
specs = json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8"))
MELEE_KITS = ("druid_feral",)


def lands(a, c):
    """What the skill's own card says that it hits for."""
    for line in a.get_tooltip_lines(c):
        m = re.search(r"(?:Hits|Deals|Shoots|Strikes)[^\d]*about ([\d,]+)(?: to ([\d,]+))?", line)
        if m:
            lo = int(m[1].replace(",", ""))
            return (lo + int((m[2] or m[1]).replace(",", ""))) / 2
    return 0


for level in (8, 20, 40, 60):
    for spec in specs:
        random.seed(3)
        with contextlib.redirect_stdout(io.StringIO()):
            try:
                c = M.build(spec, "dps", level, "geared", gen)
            except Exception:                                   # noqa: BLE001  (a spec that has no damage build)
                continue
        mine = [a for a in c.ability_book.abilities.values() if getattr(a, "is_learned", False)]
        swing = next(a for a in mine if a.name == "Attack" and a.ability_id.endswith("_attack"))
        base = lands(swing, c) / (swing.cast_speed or 1)
        for a in mine:
            if a is swing or a.target_type != "enemy" or a.effect_type not in ("damage", "spell_damage", "ranged_damage") or spec not in (getattr(a, "specs", None) or ()):
                continue
            if a.name in MEANT or a.effect_type != "damage" and spec in MELEE_KITS:
                continue
            hit = lands(a, c)
            if hit:
                done += 1
                if hit / (a.cast_speed or 1) < base * .85:
                    bad.append(f"level {level} {spec}: {a.name} lands for {hit / (a.cast_speed or 1) / base:.0%} of a plain swing, for the time that it takes")
print("FAIL\n  " + "\n  ".join(bad) if bad else f"PASS: {done} things compared with the same thing on everybody else")
sys.exit(bool(bad))
