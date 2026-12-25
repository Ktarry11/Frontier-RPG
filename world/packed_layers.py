"""A saved map's layers stay packed until somebody looks at them (24 Dec 2026).

Every launch unpickled 530 maps into lists of lists: 380 MB and most of the load, for the handful of maps that anybody stands in that day. The ready world
(world/ready_world.py) now keeps each layer as a palette and a byte a tile, and the first look at one unpacks it into the plain lists that everything else has
always used.

It's put onto Tilemap from here, and not written in world/tilemap.py, because every map's own saved copy is keyed on that file: changing it would've made
everybody's next launch build all 530 maps from nothing, which is several minutes.
"""
LAYERS = ("base_layer", "visual_layer", "collision_layer", "interaction_layer")


def pack(rows):
    """A layer as (palette, width, bytes), or None if it isn't a plain grid of a few kinds of thing."""
    if not rows or type(rows) is not list:
        return None
    wide, ids, out = len(rows[0]), {}, bytearray()
    for row in rows:
        if type(row) is not list or len(row) != wide:
            return None
        for v in set(row):
            if v not in ids:
                if type(v) not in (str, type(None)) or len(ids) == 256:
                    return None
                ids[v] = len(ids)
        out += bytes([ids[v] for v in row])
    return tuple(ids), wide, bytes(out)


def unpack(packed):
    palette, wide, raw = packed
    cells = [palette[i] for i in raw]
    return [cells[k:k + wide] for k in range(0, len(cells), wide)]


def _getattr(self, name):
    """Only ever called for what isn't there yet."""
    if name in LAYERS:
        packed = self.__dict__.get("_packed")
        if packed and name in packed:
            rows = self.__dict__[name] = unpack(packed.pop(name))
            return rows
    raise AttributeError(f"{type(self).__name__!r} object has no attribute {name!r}")


def _getstate(self):
    state = dict(self.__dict__)
    packed = dict(state.pop("_packed", None) or {})
    for name in LAYERS:
        if name in state:
            p = pack(state[name])
            if p is not None:
                packed[name] = p
                del state[name]
    if packed:
        state["_packed"] = packed
    return state


def install():
    from world.tilemap import Tilemap
    Tilemap.__getattr__, Tilemap.__getstate__ = _getattr, _getstate
