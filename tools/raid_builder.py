"""What every T2 raid's build file does with its rows: creatures, kits, sprites, encounter tables, its entry in raids.json, and its loot. (Himmelhval and the Three Nights came first and have their own copies.)

A raid's own file has the rows and calls creatures(...) or loot(...). It refuses a name, a kit or a pair of stats that somebody else has got.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
CREATURES, KITS = ROOT / "data/creatures/creatures.json", ROOT / "data/creatures/ability_kits.json"
SPRITES, ENCOUNTERS, RAIDS = ROOT / "data/raids/raid_sprites.json", ROOT / "data/creatures/encounters.json", ROOT / "data/raids/raids.json"
#: the loot of the T2 raids, in the order they were written: no two pieces have the same stats in the same slot
T2_LOOT = ["himmelhval", "three_nights", "longfall", "t2_hunts", "eighteen_thrones"]


def _read(p):
    return json.loads(p.read_text(encoding="utf-8"))


def _write(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def creatures(tag, prefix, parent, rows, sprites, raid, maps, adds=()):
    """rows: name -> (template, kit, elite, the map it walks)"""
    bosses = raid["bosses"]
    cdata, kdata = _read(CREATURES), _read(KITS)
    have, kits = cdata["creatures"], kdata["kits"]
    kid_of = lambda n: prefix + "_" + "".join(ch if ch.isalnum() else "_" for ch in n.lower()).strip("_")
    mine = {kid_of(n) for n in rows}
    taken = {a.get("name") for k, kit in kits.items() if k not in mine for a in kit} - {"Groan"}
    clash = sorted({a["name"] for _t, kit, _e, _w in rows.values() for a in kit} & taken)
    if clash:
        raise SystemExit(f"abilities that somebody else has: {clash}")
    for n in [n for n, r in have.items() if r.get("raid") == tag and n not in rows]:          # one that's been renamed
        kits.pop(have.pop(n).get("ability_kit"), None)
    for name, (template, kit, elite, where) in rows.items():
        kid, old = kid_of(name), have.get(name)
        if old is not None and old.get("raid") != tag:
            raise SystemExit(f"{name} is already a creature that isn't this raid's; rename it")
        row = {"template": template, "level_range": [60, 60], "is_boss": name in bosses, "ability_kit": kid, "raid": tag, "quest_only": True, "where": where}
        if name in bosses:
            row.update(raid_boss=True, boss_multiplier=5.0)
        if elite:
            row["raid_elite"] = True
        row["tune"] = {"health": 1.0, "damage": 10} if name in bosses or name in adds else {"health": 3.4, "damage": 12} if elite else {"health": 2.3, "damage": 10}
        have[name], kits[kid] = row, kit
    _write(CREATURES, cdata)
    _write(KITS, kdata)
    sp = _read(SPRITES)
    sp.update(sprites)
    _write(SPRITES, sp)
    enc = _read(ENCOUNTERS)
    caves = enc["zones"].setdefault(parent, {}).setdefault("caves", {})
    for where, mapname in maps.items():
        caves[mapname] = {"name": mapname, "creatures": {n: (0 if n in bosses else 4) for n, r in rows.items() if r[3] == where and n not in adds}}
    _write(ENCOUNTERS, enc)
    raids = _read(RAIDS)
    raids["raids"][tag] = raid
    _write(RAIDS, raids)
    missing = [s for s in set(sprites.values()) if not (ROOT / f"assets/creatures/{s}.png").exists()]
    print(f"{raid['name']}: {len(rows)} creatures and kits written" + (f"; art to come {missing}" if missing else ""))


def loot(tag, name, bosses, rows, trash=(), material=None, last=None, ilvl=86, top=89, out_name=None, fresh=False):
    """rows: boss -> [(name, slot, what it's made of, a line from tools/build_fallen_bluff_loot.LINES, flavor, proc)]"""
    import importlib

    import tools.build_gallery_zero_loot as GZ
    from tools.build_fallen_bluff_loot import _make
    ta, tw = GZ._templates()
    out = {"_notes": f"{name} (tools/build_{tag}_loot.py). Item level {ilvl}" + (f", and {last}'s are {top}." if last else ".")}
    for b in bosses:
        out[b] = [_make(r, ta, tw, top if b == last else ilvl) for r in rows[b]]
    if trash:
        out["_trash_epics"] = [_make(r, ta, tw, ilvl) for r in trash]
    if material:
        out["_material"] = material
    mine = [r for rs in rows.values() for r in rs] + list(trash)
    names = [r[0] for r in mine]
    seen, same = {}, []
    for other in () if fresh else T2_LOOT[:T2_LOOT.index(tag)] if tag in T2_LOOT else T2_LOOT:          # fresh: an item level that nothing before it's at
        m = importlib.import_module(f"tools.build_{other}_loot")
        seen.update({(r[1], r[2], r[3]): f"{r[0]} ({other})" for rs in list(m.LOOT.values()) + [list(getattr(m, "TRASH", ()))] for r in rs})
    for r in mine:
        k = (r[1], r[2], r[3])
        if k in seen:
            same.append(f"{r[0]} and {seen[k]}: {r[2]} {r[1]} {r[3]}")
        seen[k] = r[0]
    twice = {n for n in names if names.count(n) > 1}
    if twice or same:
        free = free_lines(tag)
        for r in mine:                                          # and what it could have in place of it
            free[(r[2], r[1])] = [x for x in free.get((r[2], r[1]), []) if x != r[3]]
        raise SystemExit(f"named twice: {twice}; the same line in the same slot:\n  " + "\n  ".join(f"{x}   (free: {' '.join(free.get(tuple(x.split(': ')[-1].split(' ')[:2]), []))})" for x in same))
    _write(ROOT / f"data/loot/{out_name or 'raid_' + tag}_loot.json", out)
    print(f"{name} loot: {len(names)} items written")
    if (ROOT / "data/items/t2_weapon_icons.json").exists():
        from tools import t2_loot_icons
        t2_loot_icons.main()


def free_lines(tag=None):
    """What's still free: for each kind of armor or weapon in each slot, the lines that no T2 raid before this one has used. For writing loot with."""
    import importlib

    from tools.build_fallen_bluff_loot import LINES
    used = {}
    for other in T2_LOOT[:T2_LOOT.index(tag)] if tag in T2_LOOT else T2_LOOT:
        m = importlib.import_module(f"tools.build_{other}_loot")
        for rs in list(m.LOOT.values()) + [list(getattr(m, "TRASH", ()))]:
            for r in rs:
                used.setdefault((r[2], r[1]), set()).add(r[3])
    return {k: [x for x in LINES if x not in v] for k, v in used.items()}
