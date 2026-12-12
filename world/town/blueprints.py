"""Blueprints: save a piece of your town and lay it down again, here or in someone else's town
(claude/unmapped_town_design.md, 3.2: "Blueprints: save a layout or a room, and export or import it as a file to
share").

A blueprint is a small JSON file in data/saves/blueprints/: the pieces you'd selected, each as its catalogue id, its
offset from the top-left piece and whether it's mirrored. Sharing one is sharing the file: drop a friend's file into
that folder and it shows up in build mode.

Laying a blueprint down works like copying: every piece has to fit, or nothing goes down. Buildings you can't afford
yet become plans, the same as placing them by hand, and the queue builds them as goods come in. What a blueprint
never carries:
  - one-of-a-kind pieces (your first tent, the Unmapped gate), which you can only ever have one of;
  - props you haven't unlocked yet: they're left out, and you're told how many.
"""
import json
import re
from pathlib import Path

DIR = Path(__file__).resolve().parents[2] / "data" / "saves" / "blueprints"
VERSION = 1
#: never carried, whatever the catalogue says: there's only ever one of each
ONE_ONLY = {"first_tent", "unmapped_gate", "waystone"}


def _slug(name):
    s = re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
    return s or "blueprint"


def make(name, recs):
    """A blueprint dict from placed records."""
    from world.town.catalog import get as item
    keep = [r for r in recs if r["item"] not in ONE_ONLY and not (item(r["item"]) or {}).get("unique")]
    if not keep:
        return None
    x0, y0 = min(r["x"] for r in keep), min(r["y"] for r in keep)
    pieces = [{"item": r["item"], "dx": r["x"] - x0, "dy": r["y"] - y0, "mirror": bool(r.get("mirror"))}
              for r in sorted(keep, key=lambda r: (r["y"], r["x"], r["item"]))]
    return {"version": VERSION, "name": name, "pieces": pieces}


def save(bp, folder=None):
    """Write a blueprint to the folder under a free file name. Returns the path."""
    folder = Path(folder or DIR)
    folder.mkdir(parents=True, exist_ok=True)
    base = _slug(bp["name"])
    path, n = folder / f"{base}.json", 2
    while path.exists():
        path, n = folder / f"{base}_{n}.json", n + 1
    path.write_text(json.dumps(bp, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return path


def next_name(folder=None):
    have = {b["name"] for b in saved(folder)}
    n = 1
    while f"Blueprint {n}" in have:
        n += 1
    return f"Blueprint {n}"


def load(path):
    """A blueprint from a file, cleaned: unknown pieces dropped. None if it isn't one."""
    from world.town.catalog import get as item
    try:
        d = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None
    if not isinstance(d, dict) or not isinstance(d.get("pieces"), list):
        return None
    pieces = []
    for p in d["pieces"]:
        try:
            iid, dx, dy = str(p["item"]), int(p["dx"]), int(p["dy"])
        except (KeyError, TypeError, ValueError):
            continue
        if item(iid) and iid not in ONE_ONLY and not item(iid).get("unique"):
            pieces.append({"item": iid, "dx": dx, "dy": dy, "mirror": bool(p.get("mirror"))})
    if not pieces:
        return None
    return {"version": VERSION, "name": str(d.get("name") or Path(path).stem)[:40], "pieces": pieces,
            "path": str(path)}


def saved(folder=None):
    """Every blueprint in the folder, by name."""
    folder = Path(folder or DIR)
    if not folder.is_dir():
        return []
    out = [b for b in (load(p) for p in sorted(folder.glob("*.json"))) if b]
    return sorted(out, key=lambda b: b["name"].lower())


def lay(builder, bp, wx, wy):
    """Lay a blueprint down with its top-left piece at (wx, wy). All or nothing.
    Returns (placed, left_out) or a reason it can't go there."""
    from world.town.build import why_not, base_tiles
    st = builder.state
    left_out = sum(1 for p in bp["pieces"] if builder.unlock_cost(p["item"]))
    new = []
    for p in bp["pieces"]:
        if builder.unlock_cost(p["item"]):
            continue
        n = {"uid": st._next_uid + len(new), "item": p["item"], "x": wx + p["dx"], "y": wy + p["dy"], "rot": 0,
             "mirror": p["mirror"]}
        why = why_not(st, n)
        if why:
            return why
        new.append(n)
    if not new:
        return "nothing in it is unlocked yet"
    seen = set()
    for n in new:
        tiles = set(base_tiles(n))
        if tiles & seen:
            return "its pieces overlap"
        seen |= tiles
    for n in new:
        st._next_uid = n["uid"] + 1
        builder._pay_for(n)
        st.placed.append(n)
        builder.undo_stack.append(("place", dict(n)))
    builder.redo_stack.clear()
    builder.on_change()
    return len(new), left_out
