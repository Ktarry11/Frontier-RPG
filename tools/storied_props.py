"""The drawings standing in a zone, for tools/build_storied.py: [(name, x, y)], each at the middle of its foot."""
import os


def props_of(name, t):
    out = []
    for m in t.landmarks:
        w, h = m.get("width_tiles") or 1, m.get("height_tiles") or 1
        out.append((os.path.basename(m["sprite_key"]).rsplit(".", 1)[0], int(m["anchor_x"] + w / 2), int(m["anchor_y"] + h - 1)))
    return out
