#!/usr/bin/env python3
"""Everything that's pinned to a spot in an open zone, and whether you can still get to it.

    PYTHONPATH=. python3 tools/zone_pins.py "Eastern Plaguelands West"          list them (secrets only as a count)
    PYTHONPATH=. python3 tools/zone_pins.py --rehome epl_west                   its secrets cut into its new land
    PYTHONPATH=. python3 tools/zone_pins.py --check [zone ...]                  every one can be stood on or beside, and reached

When a zone's land is redrawn (docs/zone_rebuild.md) these stay on their own tiles and the land's drawn round them, so every quest, line
of directions and road out is still true. --check with no names does every zone in docs/zone_rebuild.md's "Done" list.
"""
import contextlib
import glob
import io
import json
import os
import re
import sys
from collections import deque
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower().replace("'", "")).strip("_")


def _load(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def pins(name, links=None, zone=None):
    """[(kind, x, y, reach, what)]: reach is how near you have to be able to stand."""
    out = []
    if links is None:
        from world.portal_manager import PortalManager
        links = PortalManager()._links
    for (x, y), dest in links.get(name, {}).items():
        out.append(("way out", x, y, 0, dest[0]))
    for src, m in links.items():
        for _at, dest in m.items():
            if dest[0] == name:
                out.append(("way in", dest[1], dest[2], 6, src))              # the game steps you clear of a doorway's art
    me = {slug(name), "the_" + slug(name), re.sub(r"^the_", "", slug(name)), name}

    def objectives(o, f):
        if isinstance(o, dict):
            if "target_x" in o and o.get("target") in me:
                out.append(("quest spot", o["target_x"], o["target_y"], max(1, int(o.get("radius", 4))), f"{f}: {o.get('label', '')}"))
            for v in o.values():
                objectives(v, f)
        elif isinstance(o, list):
            for v in o:
                objectives(v, f)
    for f in sorted(glob.glob("data/quests/*.json")):
        objectives(_load(f), Path(f).stem)
    for k, v in _load("data/quests/quest_fights.json")["fights"].items():
        if v.get("zone") == name:
            out.append(("quest fight", *v["at"], max(1, v.get("radius", 3) - 1), k))
    for r in _load("data/npcs/recruits.json")["recruits"]:
        if r.get("zone") == name:
            out.append(("recruit", r["x"], r["y"], 1, r["name"]))
    kept = {s.get("vendor") for s in _load("data/world/secrets.json")["secrets"]}
    vs = _load("data/npcs/vendors.json")
    for v in (vs["vendors"] if isinstance(vs, dict) else vs):          # a seller who isn't anybody's secret stands where the data says
        if v.get("zone") in me and v.get("x") is not None and (v.get("vendor_id") or v.get("id")) not in kept:
            out.append(("seller", v["x"], v["y"], 1, v.get("name", "")))
    for p in _load("data/creatures/spawn_points.json").get(name, []) or []:
        if isinstance(p, dict) and "x" in p:
            out.append(("spawn", p["x"], p["y"], 0, p.get("creature", "")))
    if zone is not None:
        npcs = {(n["x"], n["y"]): n.get("name", "") for n in (getattr(zone, "npcs", None) or []) if isinstance(n, dict) and "x" in n}
        for y in range(zone.height):
            for x in range(zone.width):
                k = zone.interaction_layer[y][x]
                if k == "npc":
                    out.append(("person", x, y, 1, npcs.get((x, y), "")))
                elif k in ("chest", "sign", "mailbox", "callboard"):
                    out.append((k, x, y, 1, ""))
        for s in getattr(zone, "secret_pins", []) or []:
            out.append(("secret", *s, 0, ""))
    return out


def flood(z, starts):
    from world.links import edges
    jumps = edges(z)
    seen = {s for s in starts if z.is_walkable(*s)}
    q = deque(seen)
    while q:
        x, y = q.popleft()
        steps = [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        if (x, y) in jumps:
            steps.append(jumps[(x, y)])
        for n in steps:
            if n not in seen and 0 <= n[0] < z.width and 0 <= n[1] < z.height and z.is_walkable(*n):
                seen.add(n)
                q.append(n)
    return seen


def lost(name, z, links):
    P = pins(name, links, z)
    door = next(((x, y) for k, x, y, _r, _w in P if k == "way in" and z.is_walkable(x, y)), None)
    seen = flood(z, [door]) if door else set()
    if not seen:
        return P, [("way in", *(door or (0, 0)), 0, "nobody can stand there")]
    # a secret's own door is meant to be shut, and tools/qa_secrets.py checks those
    bad = [p for p in P if p[0] != "secret" and not any((p[1] + dx, p[2] + dy) in seen for dx in range(-p[3], p[3] + 1)
                                                      for dy in range(-p[3], p[3] + 1))]
    return P, bad


def rehome(module, seed=0, also_open=()):
    """The zone's same secrets (same ids, same rewards), cut into its new land. Counts only, never where. Nothing's put near a pin, in a
    chasm or out past the edge of the land; which of the good places each one gets is a roll of the dice, so there's no habit to learn."""
    import importlib
    import random
    sys.path.insert(0, str(ROOT / "tools"))
    import build_secrets_pass3 as P3
    M = importlib.import_module(f"tools.handbuilt_{module}")
    tm = M.build_layout().zone
    name = getattr(M, "NAME", tm.name)
    path, vpath = ROOT / "data/world/secrets.json", ROOT / "data/npcs/vendors.json"
    doc, vdoc = _load(path), _load(vpath)
    vendors = {v.get("vendor_id") or v.get("id"): v for v in (vdoc["vendors"] if isinstance(vdoc, dict) else vdoc)}
    mine = [s for s in doc["secrets"] if s["zone"] == name]
    rest = [s for s in doc["secrets"] if s["zone"] != name]
    hold = {(x, y) for k, x, y, _r, _w in pins(name) if k != "way out" or not any(
        s.get("door") and (s["door"]["x"], s["door"]["y"]) == (x, y) for s in mine)}
    # the game opens the ground round everybody (world/zone_manager.py), so a hidden path beside somebody would show
    opened, slugs = set(also_open), {slug(name), re.sub(r"^the_", "", slug(name)), name}
    for r in _load("data/npcs/ambient_npcs.json")["npcs"] + list(vendors.values()):
        if r.get("zone") in slugs and r.get("x") is not None:
            opened |= {(r["x"] + dx, r["y"] + dy) for dx in range(-1, 2) for dy in range(-1, 2)}
    spec = getattr(M, "SPEC", None)
    if spec is None and not getattr(M, "LAND", None):
        print(f"{name}: only its paint changed, so its secrets are where they were")
        return
    if getattr(spec, "chasm", None):
        import numpy as np
        ys, xs = np.mgrid[0:tm.height, 0:tm.width]
        hold |= {(int(x), int(y)) for y, x in zip(*np.nonzero(spec.chasm_field(xs + .5, ys + .5) > -1))}
    rnd, done, sold = random.Random(f"{name}{seed}"), [], False
    for s in mine:
        taken = P3.taken_tiles(rest + done, name) | hold
        cs = P3.glades(tm, taken) or P3.nooks(tm, taken)
        assert cs, (name, "nowhere to put", s["id"])
        cs = [c for c in cs if not opened & {tuple(p) for p in c["passage"]}] or cs
        c = rnd.choice(cs)
        sx, sy = c["spot"]
        s.update(kind=c["kind"], passage=c["passage"], area=c["area"], mask=c.get("mask"), ground=c.get("ground"))
        for k in ("cache", "door"):
            if s.get(k):
                s[k].update(x=sx, y=sy)
        if s.get("vendor"):
            vendors[s["vendor"]].update(x=sx, y=sy)
            sold = True
        done.append(s)
    path.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    if sold:
        txt = vpath.read_text(encoding="utf-8")
        ind = 2 if txt.startswith(("{\n  ", "[\n  ")) and not txt.startswith(("{\n   ", "[\n   ")) else (1 if "\n " in txt[:9] else None)
        vpath.write_text(json.dumps(vdoc, ensure_ascii=False, indent=ind) + ("\n" if txt.endswith("\n") else ""), encoding="utf-8")
    print(f"{name}: {len(done)} of {len(mine)} secrets kept")


def done_list():
    p = ROOT / "docs/zone_rebuild.md"
    s = p.read_text(encoding="utf-8") if p.exists() else ""
    s = s[s.index("\n## Done"):] if "\n## Done" in s else ""
    return [m for m in re.findall(r"^\| \*\*(.+?)\*\* \|", s, re.M)]


def main():
    if "--rehome" in sys.argv:                              # a zone's secrets into its new land (give the module, epl_west)
        for m in sys.argv[sys.argv.index("--rehome") + 1:]:
            rehome(m)
        return 0
    check = "--check" in sys.argv
    names = [a for a in sys.argv[1:] if not a.startswith("--")] or (done_list() if check else [])
    with contextlib.redirect_stdout(io.StringIO()):
        from world.zone_manager import ZoneManager
        from world.portal_manager import PortalManager
        zm = ZoneManager()
        links = PortalManager()._links
    n = bad_n = 0
    for name in names:
        z = zm.zones[name]["tilemap"]
        P, bad = lost(name, z, links)
        n += len(P)
        if not check:
            secrets = sum(1 for s in _load("data/world/secrets.json")["secrets"] if s["zone"] == name)
            print(f"== {name} {z.width}x{z.height}: {len(P)} pinned, {secrets} secrets")
            for p in sorted(P):
                print("  ", *p)
        for b in bad:
            bad_n += 1
            print(f"  LOST {name}: {b}")
    print(f"zone pins: {'OK' if not bad_n else str(bad_n) + ' LOST'} ({n} on {len(names)} zones)")
    return 1 if bad_n else 0


if __name__ == "__main__":
    sys.exit(main())
