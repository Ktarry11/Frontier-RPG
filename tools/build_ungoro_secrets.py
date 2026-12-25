#!/usr/bin/env python3
"""Un'Goro Crater's hidden caches, on its four open maps. Idempotent; replaces its own entries in data/world/secrets.json
(tagged "ungoro") and never touches anyone else's. The rules and the choosing are Desolace's
(tools/build_desolace_secrets.py): a spot the eye goes to, placed blind, clear of every road, person and giant's walk.
This prints counts only. Kyle is never told where.

    PYTHONPATH=. python3 tools/build_ungoro_secrets.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_desolace_secrets as D      # noqa: E402

D.TAG = "ungoro"
D.MAPS = {"The Lakkari Basin": ("tools.handbuilt_ungoro_basin", 3, 49),
          "The Terror Run": ("tools.handbuilt_ungoro_run", 3, 51),
          "Fire Plume Ridge": ("tools.handbuilt_ungoro_ridge", 3, 53),
          "The Understory": ("tools.handbuilt_ungoro_understory", 3, 54)}
D.FOUND = {
    "glade": ["The leaves close up again behind you.", "Something small has been sleeping in here.",
              "Nothing big could ever have fitted through that.", "Somebody was here before the jungle was."],
    "behind": ["Somebody's been hiding back here.", "You can't be seen from the path at all."],
    "island": ["There's solid ground out here."],
}


#: the hidden map and the Easter eggs (Kyle, 21 Dec 2026: "secrets can be zones, Easter eggs....not always caches").
#: The eggs keep docs/secret_rules.md's rules: a nod never announces itself, and its words are our own.
HIDDEN = {"Lost Property": "The Understory"}
EGGS = {
    "The Lakkari Basin": ("egg_ug_hamish", dict(
        name="Old Hamish Pell", race="human", gender="male", appearance_variant=11,
        greeting=("Oh, good, you've found the tour! Do come in. I had it all planned, you know, with little cars, and a "
                  "restaurant, and a very good cook. Everything was going to run on a rail. My grandchildren would've loved "
                  "it. Then the fences went off. I still think that it was a lovely idea. Would you like some ice cream before "
                  "it melts?"),
        sells=["high_table_feast", "meal_ember_glazed_ribs", "meal_cooked_feast_platter", "drink_starfall_wine"])),
    "The Terror Run": ("egg_ug_fenwick", dict(
        name="Fennik Saltwhistle", race="goblin", gender="male", appearance_variant=2,
        greeting=("Shh, he's asleep. I mean him, over there, the coconut, and his name's Willem. We came off the same boat, and he's been a "
                  "rock, he really has. I lost him once in the river, and I cried for a week, and I'm not ashamed of it. I "
                  "made fire, you know. I made it myself, with my own two hands. Willem was very impressed."),
        sells=["meal_house_jerky", "drink_deepwell_cordial", "tail_x29_poultice_45", "leat_x29_tourniquet_45"])),
    "Fire Plume Ridge": ("egg_ug_hermit", dict(
        name="The Old Man Between Two Fires", race="human", gender="male", appearance_variant=0,
        greeting=("Come in, come in, and stand between the fires where I can see you. You're out here all on your own? It "
                  "isn't safe. I've sat in this hole for a very long time, and I've got something laid out on the floor for "
                  "whoever comes in next, and it's always somebody young and dressed in green. I suppose that you'll do. Take what you need."),
        sells=["wood_x29_fire_charm_50", "blac_x29_brace_55", "healing_potion_supreme", "engi_x29_barrier_50"])),
    "The Understory": ("egg_ug_ripple", dict(
        name="Warrant Officer Ripplin", race="gnome", gender="female", appearance_variant=2,
        greeting=("Stay where you are! All right, you're breathing the ordinary way, so you can come in. There were seven of us "
                  "on the ore hauler, and somebody would answer a call for help. It's just me and the cat now. He's a ginger "
                  "one, and he hissed at the ceiling an hour ago, so I'd be grateful if you didn't stand under that bit."),
        sells=["bomb_x16_fire_54", "engi_x29_barrier_50", "alch_x29_antivenom_45", "healing_potion_supreme"])),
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
                    "found_text": "The floor's been swept here. It's the only floor in the whole crater that has.", D.TAG: True})
    return out, None


def eggs(secrets):
    """One hidden seller on each map, standing in a cache's own room."""
    from world.zone_keys import zone_key
    path = ROOT / "data/npcs/vendors.json"
    vd = json.loads(path.read_text(encoding="utf-8"))
    by = {v["vendor_id"]: v for v in vd["vendors"]}
    n = 0
    for zone, (vid, egg) in EGGS.items():
        room = max((s for s in secrets if s["zone"] == zone and s.get("cache") and len(s["area"]) >= 3),
                   key=lambda s: (len(s["area"]), s["id"]))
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
        s["added"] = "22 Dec 2026 (tools/build_ungoro_secrets.py)"
    doc["secrets"] = [s for s in doc["secrets"] if not s.get(D.TAG)] + secrets
    D.PATH.write_text(json.dumps(doc, ensure_ascii=False) + "\n", encoding="utf-8")
    c = Counter(s["zone"] for s in secrets if s.get("cache"))
    print(f"{sum(c.values())} Un'Goro caches: " + ", ".join(f"{z} {c[z]}" for z in D.MAPS)
          + f"; {n_eggs} Easter eggs; {len(more)} hidden map")
    return 0


if __name__ == "__main__":
    sys.exit(main())
