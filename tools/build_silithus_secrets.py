#!/usr/bin/env python3
"""Silithus's hidden caches, on its three open maps. Idempotent; replaces its own entries in data/world/secrets.json
(tagged "silithus") and never touches anyone else's. The rules and the choosing are Desolace's
(tools/build_desolace_secrets.py): a spot the eye goes to, placed blind, clear of every road, person and giant's walk.
This prints counts only. Kyle is never told where.

    PYTHONPATH=. python3 tools/build_silithus_secrets.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_desolace_secrets as D      # noqa: E402

D.TAG = "silithus"
D.MAPS = {"The Salt Road": ("tools.handbuilt_silithus_east", 3, 56),
          "The Drowned Dunes": ("tools.handbuilt_silithus_south", 3, 57),
          "The Hivelands": ("tools.handbuilt_silithus_west", 3, 59)}
D.FOUND = {
    "glade": ["The wind's never found its way in here.", "There's a ring of stones, and somebody's sat on every one of them.",
              "It's cool in here, and it's the first cool place all day.", "The sand's been smoothed over by hand."],
    "behind": ["Somebody's been keeping out of the sun back here.", "You can't be seen from the road at all."],
    "island": ["There's solid ground out here."],
}

#: the hidden map and the Easter eggs, by docs/secret_rules.md: a nod never announces itself, and its words are our own
HIDDEN = {"The Old Sky": "The Drowned Dunes"}
EGGS = {
    "The Salt Road": ("egg_si_farmhand", dict(
        name="Jorrin of the Two Suns", race="human", gender="male", appearance_variant=4,
        greeting=("I was only meant to be fixing the water machines, and my uncle's going to have my hide. I come out here at sunset and "
                  "I look at the two moons, and I think that there's got to be more than this. There's an old man who lives over the "
                  "ridge. People say he's mad. He told me that he used to know my dad."),
        sells=["high_table_feast", "drink_starfall_wine", "engi_x29_barrier_50", "healing_potion_supreme"])),
    "The Drowned Dunes": ("egg_si_walker", dict(
        name="The Man Who Walks Without Rhythm", race="human", gender="male", appearance_variant=6,
        greeting=("Step, drag, stop. Step, step, drag. You'll feel foolish for the first mile, and after that you'll feel alive, because you "
                  "are. I drink about a cupful a day. Don't ask me where it comes from. If you ever want to ride the big one, you'll need "
                  "two hooks and no sense at all, and I've got the hooks."),
        sells=["alch_x29_antivenom_45", "healing_potion_supreme", "drink_starfall_wine", "leat_x29_tourniquet_45"])),
    "The Hivelands": ("egg_si_linguist", dict(
        name="Dr. Ifeoma Bankole", race="human", gender="female", appearance_variant=6,
        greeting=("Sorry, one second, I'm holding up a sign with my name on it. You have to begin with your name. Everybody wants me to ask "
                  "them what they're here for, and I keep on explaining that they don't know what a question is yet. The odd thing is, I've "
                  "started dreaming in it. I dreamed this. You were standing right there."),
        sells=["parchment", "mana_potion_supreme", "drink_starfall_wine", "high_table_feast"])),
}


def ways_in(doc, mine):
    """The way into the hidden map: a room cut in its parent's wall, the deepest one clear of every other secret."""
    import contextlib
    import importlib
    import io
    import build_secrets_pass3 as P3
    from tools.handbuilt_skull_zones import PORTALS
    out = []
    for to, parent in HIDDEN.items():
        mod = importlib.import_module(D.MAPS[parent][0])
        with contextlib.redirect_stdout(io.StringIO()):
            tm = next(getattr(mod, f) for f in dir(mod) if f.startswith("generate_"))()
        taken = P3.taken_tiles([s for s in doc["secrets"] if not s.get(D.TAG)] + mine + out, parent)
        cands = P3.glades(tm, taken) or P3.nooks(tm, taken)
        cands = [c for c in cands if D._hinted(tm, mod, dict(c, kind="glade"), 11)] or cands
        if not cands:
            return out, f"no room for the way into {to}"
        c = max(cands, key=lambda c: c["depth"])
        sx, sy = c["spot"]
        tx, ty = PORTALS[to]
        sid = "door_" + "".join(ch for ch in to.lower().replace(" ", "_") if ch.isalnum() or ch == "_")
        out.append({"id": sid, "zone": parent, "kind": "glade", "passage": c["passage"], "area": c["area"],
                    "mask": c.get("mask"), "cache": None, "vendor": None,
                    "door": {"x": sx, "y": sy + 1, "to": to, "tx": tx, "ty": ty},
                    "found_text": "It's noon outside, and there's a star showing at the end of this.", D.TAG: True})
    return out, None


def eggs(secrets, alone=False):
    """One hidden seller on each map, standing in a cache's own room. Where no room's big enough for two and `alone` is
    set, the map's last spot is the seller's and holds no cache."""
    from world.zone_keys import zone_key
    path = ROOT / "data/npcs/vendors.json"
    vd = json.loads(path.read_text(encoding="utf-8"))
    by = {v["vendor_id"]: v for v in vd["vendors"]}
    n = 0
    for zone, (vid, egg) in EGGS.items():
        room = max((s for s in secrets if s["zone"] == zone and s.get("cache") and len(s["area"]) >= 3),
                   key=lambda s: (len(s["area"]), s["id"]), default=None)
        if room is None and alone:
            room = [s for s in secrets if s["zone"] == zone and s.get("cache")][-1]
            x, y = room["cache"]["x"], room["cache"]["y"]
            room["cache"] = None
        else:
            spot = (room["cache"]["x"], room["cache"]["y"])
            x, y = max((tuple(t[:2]) for t in room["area"] if tuple(t[:2]) != spot),
                       key=lambda t: (min(3, abs(t[0] - spot[0]) + abs(t[1] - spot[1])), t))
        room["vendor"] = vid
        rec = by.get(vid)
        if rec is None:
            rec = {"vendor_id": vid}
            vd["vendors"].append(rec)
        rec.update(egg, zone=zone_key(zone), x=x, y=y, tile_sprite="npc", buys_from_player=True, faction="neutral",
                   gear_level=D.MAPS[zone][2], sells_gear=False, hidden=True)
        n += 1
    path.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return n


def main():
    doc, secrets, bad = D.build()
    more, why = ways_in(doc, secrets)
    if why:
        bad.append(why)
    if bad:
        print("FAILED - fix the maps, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    from tools.build_tempest_quests import voice_problems
    wrong = [f"{e['name']}: {p}" for _v, e in EGGS.values() for p in voice_problems(e["greeting"])]
    if wrong:
        print("FAILED - fix the words, not the check:\n  " + "\n  ".join(wrong))
        return 1
    n_eggs = eggs(secrets)
    secrets += more
    for s in secrets:
        s["added"] = "22 Dec 2026 (tools/build_silithus_secrets.py)"
    doc["secrets"] = [s for s in doc["secrets"] if not s.get(D.TAG)] + secrets
    D.PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    c = Counter(s["zone"] for s in secrets if s.get("cache"))
    print(f"{sum(c.values())} Silithus caches: " + ", ".join(f"{z} {c[z]}" for z in D.MAPS)
          + f"; {n_eggs} Easter eggs; {len(more)} hidden map")
    return 0


if __name__ == "__main__":
    sys.exit(main())
