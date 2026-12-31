#!/usr/bin/env python3
"""The class weapons: what they are at every rank, and the chain of quests that ends in one (world/class_weapons.py says how they work, docs/class_weapons.md why).

    PYTHONPATH=.:tools python3 tools/build_class_weapons.py [--check]

Writes data/items/class_weapons.json, data/quests/class_weapons.json, the fights (data/quests/quest_fights.json), the people (data/npcs/ambient_npcs.json), what's dropped,
the creatures and their kits, and the icons. A class is one module in tools/class_weapon_chains/, and that's all there is to add for a new one.
"""
import colorsys
import contextlib
import copy
import importlib
import io
import json
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
MODULES = ("priest", "warrior", "hunter", "shaman", "mage", "druid", "paladin", "rogue", "warlock", "barbarian", "necromancer", "chronomancer", "bloodmage", "cultist", "felsworn", "guardian", "knight_of_xoroth", "legionnaire", "primalist", "pyromancer", "ranger", "reaper", "runemaster", "starcaller", "stormbringer", "sun_cleric", "templar", "tideweaver", "tinker", "venomancer", "witch_doctor", "witch_hunter")


def chains():
    return [importlib.import_module(f"tools.class_weapon_chains.{m}") for m in MODULES]


# ------------------------------------------------------------------------------------------------ the weapons
#: what a class weapon's stats come to, beside an ordinary epic of its level
OVER = 1.04
#: the armor and block that every raid shield has at 75
SHIELD = (1898, 221)


def ranked(cid, form, fitted=True):
    """Every stat's written by hand, in the chain's own file, for the first rank. The later ones are the same weapon, grown the way that everything else's stats grow."""
    from tools.build_gallery_zero_loot import _templates, _weapon
    from world import storied
    from world.class_weapons import RANKS
    from world.heroic import _weapon_hit
    from entities.item_budget import gear_level
    _, table = _templates()
    hit = _weapon(form["weapon"], table)
    size = {}
    for il, *_ in RANKS:                                  # what a plain pile of one stat comes to at each
        d = storied.shape({"slot": form["slot"], "item_level": 75, "rarity": "epic", "weapon_type": form["weapon"], "mix": {"stamina": 1.0}, "does": ["crit:mend", "x", None]}, il, "epic", 60)
        size[il] = d["primary_stats"]["stamina"]
    out, first = [], RANKS[0][0]
    grow = lambda il: gear_level(il, "epic") / gear_level(75, "epic")                    # noqa: E731  (a shield's armor and block: every raid's shield grows by this)
    form = dict(form)
    if fitted:                                            # the mix is the chain's own, and one factor puts it exactly where the level says
        by = OVER / spent(cid, form)
        for g in ("primary", "secondary"):
            form[g] = {k: v * by for k, v in form[g].items()}
    for il, *_ in RANKS:
        g = size[il] / size[first]
        w = _weapon_hit(gear_level(il, "epic")) / _weapon_hit(gear_level(75, "epic"))
        out.append({"name": form["name"], "slot": form["slot"], "item_level": il, "rarity": "epic", "armor_type": None, "weapon_type": form["weapon"],
                    "armor_value": round(SHIELD[0] * grow(il)) if form["weapon"] == "shield" else 0, **({"block_value": round(SHIELD[1] * grow(il))} if form["weapon"] == "shield" else {}),
                    "required_level": 60, "sell_price": 1, "flavor_text": form["flavor"], "identity": form["identity"], "icon_id": icon_of(cid, form),
                    "primary_stats": {k: round(v * g) for k, v in form["primary"].items()}, "secondary_stats": {k: round(v * g) for k, v in form["secondary"].items()},
                    **({} if form["weapon"] == "shield" else {"weapon_damage_min": round(hit["weapon_damage_min"] * w), "weapon_damage_max": round(hit["weapon_damage_max"] * w), "attack_speed": hit["attack_speed"]}),
                    "proc": form["effect"](g)})
        if form["weapon"] == "shield":
            from tools.curve_pass import fix_armour
            fix_armour(out[-1])
    return out


def spent(cid, form):
    """What its stats cost, beside what an item of its level has to spend. A class weapon's meant to be about a tenth over (LEAST, MOST)."""
    from entities.item_budget import fit_to_curve
    from world.jewelcrafting import stat_costs
    costs = stat_costs()
    costs = {**costs, "spell_hit_rating": costs["hit_rating"]}
    d = ranked(cid, form, fitted=False)[0]
    cost = lambda x: sum(v * costs.get(k, 0) for g in ("primary_stats", "secondary_stats") for k, v in x[g].items())     # noqa: E731
    fair = copy.deepcopy(d)
    for _ in range(3):
        fit_to_curve(fair, 1.0)
    return cost(d) / cost(fair)


def icon_of(cid, form):
    return f"gear_epic_clw_{cid}_{form['key']}"


def icons():
    """A tinted stand-in for any form that hasn't been drawn. Kyle's own pictures (tools/cut_class_weapon_icons.py) are never written over."""
    from PIL import Image
    for m in chains():
        for f in m.FORMS:
            if (ROOT / "assets/icons/gear" / f"{icon_of(m.ID, f)}.png").exists():
                continue
            src, hue, sat, light = f["icon"]
            im = Image.open(ROOT / "assets/icons/gear" / f"{src}.png").convert("RGBA")
            px = im.load()
            for y in range(im.height):
                for x in range(im.width):
                    r, g, b, a = px[x, y]
                    h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
                    r, g, b = colorsys.hsv_to_rgb(hue if s > .12 else h, min(1, s * sat), min(1, v * light))
                    px[x, y] = int(r * 255), int(g * 255), int(b * 255), a
            im.save(ROOT / "assets/icons/gear" / f"{icon_of(m.ID, f)}.png")


# ------------------------------------------------------------------------------------------------ the quests
def quests():
    out = []
    for m in chains():
        for i, q in enumerate(m.QUESTS):
            q = copy.deepcopy(q)
            for o in q["do"]:
                o.pop("zone_name", None)
            last = i == len(m.QUESTS) - 1
            q = {"quest_id": q["id"], "title": q["title"], "giver_npc_id": f"item:{m.START['item_id']}" if i == 0 else q.get("frm"), "turn_in_npc_id": q["to"],
                 "zone": q["zone"].lower().replace(" ", "_").replace("'", ""), "level_min": 60, "level_max": 60, "description": q["asks"], "objectives": q["do"],
                 "accept_text": q["yes"], "turn_in_text": q["done"], "next_quest_id": None if last else m.QUESTS[i + 1]["id"], "for_class": m.CLASS,
                 "reward_exp": 6000 if i else 2500, "reward_gold": 24000 if i else 9000}
            if last:
                q["class_weapon"] = m.ID
            out.append(q)
    return out


def fights():
    fit = ROOT / "tools/class_weapon_chains/fit.json"                      # how each came out when it was sized (tools/fit_trials.py)
    fit = json.loads(fit.read_text(encoding="utf-8")) if fit.exists() else {}
    out = {f["id"]: {**{k: (list(v) if isinstance(v, tuple) else v) for k, v in f.items() if k != "id"}, "objective": f["id"]} for m in chains() for f in m.FIGHTS}
    for fid, f in out.items():
        f["tune"] = {k: round(v * fit.get(fid, {}).get(k, 1.0), 3) for k, v in f["tune"].items()}
    return out


# ------------------------------------------------------------------------------------------------ checking
#: his own lines, or his jokes: they stand as they are
KYLES = ("What mage?", "No one likes a stamina stacker.", "Stop fighting and just pull already.", "What do you mean taken? That sounds grim.")


def spoken():
    for m in chains():
        for q in m.QUESTS:
            for k in ("asks", "yes", "done"):
                yield q["id"], q[k]
            for o in q["do"]:
                for s in o.get("spots") or ():
                    yield q["id"], s["text"]
        for f in m.FIGHTS:
            for t in (f["intro"], f["won"], *(f.get("between") or ())):
                yield f["id"], t
            for v in (f.get("trial_words") or {}).values():
                for t in (v if isinstance(v, (list, tuple)) else [v]):
                    if " " in t and t.endswith((".", "!", '"')):
                        yield f["id"], t
        for p in m.PEOPLE:
            yield p["npc_id"], p["greeting"]
        yield m.ID, m.START["description"]
        for x in m.FORMS:
            if x["flavor"] not in KYLES:
                yield m.ID, x["flavor"]
        for r in m.DROPS.values():
            yield m.ID, r[2]


def settle():
    """Every place a chain names is moved to the nearest ground that you can walk to, so a chain can be written off the map's own labels."""
    from world.zone_manager import ZoneManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    # where they're standing already: a person blocks their own tile, and without this they'd be moved along by one at every build
    old = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))
    old = {(n["zone"], n["x"], n["y"]) for n in (old["npcs"] if isinstance(old, dict) else old) if str(n.get("npc_id", "")).startswith("clw_")}
    places = {}
    for m in chains():
        for p in m.PEOPLE:
            places.setdefault(p["zone_name"], []).append((p, "x", "y"))
        for f in m.FIGHTS:
            at = f["at"] = list(f["at"])
            places.setdefault(f["zone"], []).append((at, 0, 1))
        for q in m.QUESTS:
            for o in q["do"]:
                for s in o.get("spots") or ():
                    places.setdefault(o["zone_name"], []).append((s, "x", "y"))
    for zone, rows in places.items():
        with contextlib.redirect_stdout(io.StringIO()):
            zm.transition_to_zone(zone)
        t = zm.current_zone
        if t is None or t.name != zone:
            raise SystemExit(f"there's no zone called {zone}")
        ground, best = None, set()
        seen = set()
        for y in range(0, t.height, 3):
            for x in range(0, t.width, 3):
                if (x, y) in seen or not t.is_walkable(x, y):
                    continue
                part, todo = {(x, y)}, deque([(x, y)])
                while todo:
                    a, b = todo.popleft()
                    for n in ((a + 1, b), (a - 1, b), (a, b + 1), (a, b - 1)):
                        if n not in part and 0 <= n[0] < t.width and 0 <= n[1] < t.height and t.is_walkable(*n):
                            part.add(n)
                            todo.append(n)
                seen |= part
                if len(part) > len(best):
                    best = part
        ground = best
        for row, i, j in rows:
            x, y = row[i], row[j]
            if (x, y) not in ground and not (isinstance(row, dict) and (row.get("zone"), x, y) in old and ground & {(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)}):
                row[i], row[j] = min(ground, key=lambda g: (g[0] - x) ** 2 + (g[1] - y) ** 2)


def problems():
    from tools.build_tempest_quests import voice_problems
    from world.zone_manager import ZoneManager
    bad = [f"{w}: {p}" for w, t in spoken() for p in voice_problems(t.replace("\n\n", " "))]
    npcs = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]
    mine = {p["npc_id"] for m in chains() for p in m.PEOPLE}
    names = {n["name"] for n in npcs if n["npc_id"] not in mine}
    recruits = (ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8")
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    kits = json.loads((ROOT / "data/creatures/ability_kits.json").read_text(encoding="utf-8"))["kits"]
    own = {n for m in chains() for n in m.CREATURES}
    from levelling_zone import kit_slug
    taken = {a.get("name") for k, v in kits.items() if k not in {kit_slug(n) for n in own} for a in v if isinstance(a, dict)}
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    for m in chains():
        bad += [f"{p['name']} is somebody else's name" for p in m.PEOPLE if p["name"] in names or f'"{p["name"]}"' in recruits]
        bad += [f"{q['id']}: nobody's called {w}" for q in m.QUESTS for w in (q.get("frm"), q["to"]) if w and w not in mine]
        need = {o["target"] for q in m.QUESTS for o in q["do"] if o["type"] in ("kill", "kill_boss")} | set(m.DROPS)
        for f in m.FIGHTS:
            need |= {n for w in f["waves"] for n in w} | {n for w in f.get("comes") or [] for n in ([w] if isinstance(w, str) else w)} | set(f.get("champions") or ()) | set(f.get("torn") or ())
            need |= {f["boss"]} if f.get("boss") else set()
        bad += [f"{m.ID}: {p['npc_id']} is somebody else's id too" for p in m.PEOPLE if sum(q["npc_id"] == p["npc_id"] for o in chains() for q in o.PEOPLE) > 1]
        bad += [f"{m.ID}: there's no creature called {n}" for n in need if n not in cre and n not in own]
        for n, b in m.CREATURES.items():
            bad += [f"{n}: {a} is another creature's" for a in (*b[6], b[7]) if a in taken]
        spots = [(p["zone_name"], (p["x"], p["y"]), p["name"]) for p in m.PEOPLE] + [(f["zone"], tuple(f["at"]), f["id"]) for f in m.FIGHTS]
        spots += [(o["zone_name"], (s["x"], s["y"]), q["title"]) for q in m.QUESTS for o in q["do"] for s in o.get("spots") or ()]
        for zone, at, what in spots:
            with contextlib.redirect_stdout(io.StringIO()):
                zm.transition_to_zone(zone)
            t = zm.current_zone
            if not t.is_walkable(*at):
                bad.append(f"{m.ID}, {what}: {at} in {zone} can't be stood on")
                continue
            seen, todo = {at}, deque([at])
            while todo and len(seen) < 3000:
                x, y = todo.popleft()
                for n in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                    if n not in seen and 0 <= n[0] < t.width and 0 <= n[1] < t.height and t.is_walkable(*n):
                        seen.add(n)
                        todo.append(n)
            if len(seen) < 1500:
                bad.append(f"{m.ID}, {what}: {at} in {zone} is cut off")
            bad += [f"{m.ID}: {n['name']} is standing at {at}, where {what} is" for p in m.PEOPLE if p["name"] == what for n in npcs
                    if n["zone"] == p["zone"] and n["npc_id"] not in mine and abs(n["x"] - at[0]) + abs(n["y"] - at[1]) < 3]
    return bad


# ------------------------------------------------------------------------------------------------ writing
def write():
    import subprocess

    import levelling_zone as LZ
    from tools import build_silithus_content as SI
    from tools.build_asher_road import _merge
    icons()
    all_of = chains()
    classes = {m.ID: {"class": m.CLASS, "title": m.TITLE, "first": m.QUESTS[0]["id"], "last": m.QUESTS[-1]["id"], "start": m.START,
                      "forms": [{"key": f["key"], "label": f["label"], "ranks": ranked(m.ID, f)} for f in m.FORMS]} for m in all_of}
    (ROOT / "data/items/class_weapons.json").write_text(json.dumps({"_notes": "Written by tools/build_class_weapons.py (world/class_weapons.py).", "classes": classes},
                                                                   indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "data/quests/class_weapons.json").write_text(json.dumps({"_notes": "Written by tools/build_class_weapons.py.", "quests": quests()}, indent=1, ensure_ascii=False) + "\n",
                                                         encoding="utf-8")

    class D:
        ROSTER = {n: (b[0], b[1], b[1], b[2], b[3], b[4], b[5], b[6], None) for m in all_of for n, b in m.CREATURES.items()}
        HEAVY = {n: b[7] for m in all_of for n, b in m.CREATURES.items() if b[7]}
    SI.SPRITE_HEAD, SI.SPRITE_FOOT = "    # THE CLASS WEAPONS (generated by tools/build_class_weapons.py; do not edit by hand)\n", "    # end of the class weapons\n"
    SI.write_sprite_rules(D.ROSTER)
    kit = LZ._shapes(D)
    LZ.merge_json(LZ.CREATURES, "creatures", {n: {"template": b[0], "level_range": [b[1], b[1]], "is_boss": b[4] == "boss", "ability_kit": LZ.kit_slug(n),
                                                  **({"boss_multiplier": b[2]} if b[4] == "boss" else {}),
                                                  **({"tune": dict(zip(("health", "damage"), m.TUNE[n]))} if n in getattr(m, "TUNE", {}) else {})} for m in all_of for n, b in m.CREATURES.items()}, "creatures.json")
    LZ.merge_json(LZ.KITS, "kits", {LZ.kit_slug(n): kit(n) for n in D.ROSTER}, "ability_kits.json")
    _merge(ROOT / "data/quests/quest_fights.json", lambda d: d.update(fights={**{k: v for k, v in d["fights"].items() if not k.startswith("clw_")}, **fights()}))

    def drops(d):
        for n, rows in list(d["drops"].items()):
            d["drops"][n] = [r for r in rows if not r["item_id"].startswith("clwq_")]
        for m in all_of:
            for n, (i, name, desc, chance, icon) in m.DROPS.items():
                d["drops"].setdefault(n, []).append({"item_id": i, "name": name, "category": "quest", "description": desc, "chance": chance, "icon_id": icon})
        d["drops"] = {n: r for n, r in d["drops"].items() if r}
    _merge(ROOT / "data/creatures/quest_drops.json", drops)

    def people(d):
        d["npcs"] = [n for n in d["npcs"] if not n["npc_id"].startswith("clw_")]
        d["npcs"] += [{k: v for k, v in p.items() if k != "zone_name"} for m in all_of for p in m.PEOPLE]
    _merge(ROOT / "data/npcs/ambient_npcs.json", people)
    subprocess.run([sys.executable, str(ROOT / "tools/vary_clones.py"), "--write"], check=True, stdout=subprocess.DEVNULL, cwd=ROOT)


def main():
    settle()
    bad = problems()
    if bad:
        print("\n".join("  - " + b for b in bad))
        print(f"class weapons: {len(bad)} things to put right, nothing written")
        return 1
    if "--check" not in sys.argv:
        write()
    print(f"class weapons: OK, {len(chains())} classes, {len(quests())} quests")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
