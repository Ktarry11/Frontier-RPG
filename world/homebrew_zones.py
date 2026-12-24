"""
The homebrew levelling zones (tools/levelling_zone.py builds what's in them): one row a zone, and every table in the game that has to know about a map reads it
from here. Kyle, 24 Dec 2026: "build a bunch more leveling zones from 1 to 60... Actually more home brew like underdark."

  open       {map name: module in tools/}        painted open maps, with PORTALS and SUBZONES
  deeps      the cave_kit module with the dungeon and the caves (DOOR, START, OUTSIDE), or None
  dungeon    which of the deeps is a dungeon (the rest are caves)
  doors      [(old map, door tile, landing on the old map, picture, (wide, tall), new map, landing on the new map)]: cut into maps that were here already
  biome, background, effects     the look; see world/tile_textures.py, world/combat_backgrounds.py, world/zone_effects.py
"""
import importlib

ZONES = {
    "The Underbed": dict(
        open={"The Underbed": "handbuilt_underbed"}, deeps="handbuilt_underbed_deeps", dungeon=("The Pumphouse",),
        doors=[("Durotar", (25, 67), (25, 70), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Underbed", (190, 94)),
               ("Central Barrens", (262, 46), (262, 49), "cave_entrances/ent_sinkhole_stairs", (7, 6), "The Underbed", (10, 94))],
        biome="mythical_forest", backgrounds={"The Underbed": "drowned_seep", "The Pumphouse": "cb_tithe_yards", "The Long Drop": "drowned_seep"}, effects="UNDERBED"),
    "The Quiet Kingdom": dict(
        open={"The Quiet Kingdom": "handbuilt_home_quiet_kingdom"}, deeps="handbuilt_home_quiet_kingdom_deeps", dungeon=("The King's Second Funeral",),
        doors=[("Silverpine North", (78, 44), (78, 47), "cave_entrances/ent_gate_lychgate", (7, 7), "The Quiet Kingdom", (10, 111)),
               ("Eastern Tirisfal", (72, 13), (72, 16), "cave_entrances/ent_gate_lychgate", (7, 7), "The Quiet Kingdom", (198, 111))],
        biome="mythical_forest", backgrounds={"The Quiet Kingdom": "aridens_watch", "The King's Second Funeral": "cb_undercroft", "The Paupers' Vault": "dw_depths"}, effects="QUIET_KINGDOM"),
}


def _mod(name):
    return importlib.import_module("tools." + name)


def deeps(z):
    return _mod(z["deeps"]) if z.get("deeps") else None


def maps(make):
    """{map name: tilemap}, through the generator's own _map."""
    out = {}
    for z in ZONES.values():
        for name, m in z["open"].items():
            out[name] = make(name, lambda m=m: _mod(m).generate())
        d = deeps(z)
        for f in d.FLOORS if d else ():
            out[f] = make(f, lambda f=f, d=d: d.generate_floor(f))
    return out


def links():
    """[(map, x, y, to, tx, ty)] both ways. The portal manager stands you two tiles below a landing."""
    out = []
    for z in ZONES.values():
        for m in z["open"].values():
            mod = _mod(m)
            olds = {(d[5], d[0]): d for d in z["doors"]}
            for (x, y), (to, _back) in mod.DOORS.items():
                d = olds.get((mod.NAME, to))
                if d:
                    out += [(mod.NAME, x, y, to, d[2][0], d[2][1] - 2), (to, *d[1], mod.NAME, *d[6])]
        d = deeps(z)
        for f in d.FLOORS if d else ():
            door, back = d.OUTSIDE[f], _mod(z["open"][d.REGION[f]]).DOORS[d.OUTSIDE[f]][1]
            out += [(d.REGION[f], *door, f, d.START[f][0], d.START[f][1] - 2), (f, *d.DOOR[f], d.REGION[f], back[0], back[1] - 2)]
            for ex in d.PLANS[f].get("more_doors") or ():
                out.append((f, *ex, d.REGION[f], back[0], back[1] - 2))
    return out


def install_doors(zones):
    """The holes that lead down to a new zone, cut into the old maps on every launch after the maps are ready."""
    for z in ZONES.values():
        for old, (x, y), _land, art, (w, h), new, _to in z["doors"]:
            tm = zones.get(old)
            if tm is None or any(lm.get("homebrew") == new for lm in tm.landmarks):
                continue
            tm.set_tile(x, y, "portal", "interaction")
            tm.collision_layer[y][x] = None
            tm.landmarks.append({"sprite_key": f"assets/tiles/{art}.png", "homebrew": new, "anchor_x": x - w // 2, "anchor_y": y - h + 2, "width_tiles": w, "height_tiles": h, "rotation": 0})


def biomes():
    return {n: z["biome"] for z in ZONES.values() for n in z["open"]}


def backgrounds():
    return {n: b for z in ZONES.values() for n, b in z["backgrounds"].items()}


def dungeons():
    return {n for z in ZONES.values() for n in z["dungeon"]}
