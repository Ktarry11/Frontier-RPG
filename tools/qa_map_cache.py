#!/usr/bin/env python3
"""A map read back from its own saved copy (world/map_cache.py) is the map its builder makes, and an update only builds what it changed.

    PYTHONPATH=. python3 tools/qa_map_cache.py          # the rules, on a few maps (seconds)
    PYTHONPATH=. python3 tools/qa_map_cache.py --world  # the whole world built and read back, map against map (about 6 minutes)
"""
import hashlib
import os
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def _ser(v, h, seen):
    import numpy as np
    if isinstance(v, (str, int, float, bool, type(None), bytes)):
        h.update(repr(v).encode())
    elif isinstance(v, np.ndarray):
        h.update(f"{v.dtype}{v.shape}".encode() + v.tobytes())
    elif isinstance(v, np.generic):
        h.update(repr(v.item()).encode())
    elif id(v) in seen:
        h.update(b"@")
    elif isinstance(v, (list, tuple)):
        h.update(b"[")
        for x in v:
            _ser(x, h, seen)
        h.update(b"]")
    elif isinstance(v, (set, frozenset)):
        h.update(repr(sorted(v, key=repr)).encode())
    elif isinstance(v, dict):
        h.update(b"{")
        for k in v:
            h.update(repr(k).encode())
            _ser(v[k], h, seen)
        h.update(b"}")
    elif hasattr(v, "__getstate__") and not callable(v):
        h.update(type(v).__name__.encode())
        _ser(v.__getstate__(), h, seen | {id(v)})
    else:
        h.update(repr(v).split(" at 0x")[0].encode())


def fingerprint(zone):
    """Everything a map holds, as one short string."""
    h = hashlib.md5()
    for k, v in sorted(zone.__dict__.items()):
        h.update(k.encode())
        _ser(v, h, frozenset())
    return h.hexdigest()


def findings():
    import world.map_cache as M
    if not M.usable():
        return []
    bad = []
    from tools import handbuilt_first_caves as first
    from tools import handbuilt_brill as brill
    real_dir, real_index, real_shipped = M.DIR, M.INDEX, M.SHIPPED
    with tempfile.TemporaryDirectory() as t:
        M.DIR, M.INDEX, M.SHIPPED = Path(t), Path(t) / "index.json", Path(t) / "none"        # not the ones that ship ready-made
        try:
            one = M.MapCache()
            made = {"Skull Rock": one("Skull Rock", lambda: first.generate("Skull Rock")), "Brill": one("Brill", brill.generate_brill)}
            want = {n: fingerprint(z) for n, z in made.items()}
            one.close()
            two = M.MapCache()
            back = {n: two(n, lambda: None) for n in made}
            for n, z in back.items():
                if z is None or fingerprint(z) != want[n]:
                    bad.append(f"{n}: the saved copy isn't the map its builder makes")
            deps = two.index["maps"]
            for n, must in (("Skull Rock", ("tools/handbuilt_first_caves.py", "tools/cave_kit.py", "world/tilemap.py", "world/tiles.py")),
                            ("Brill", ("tools/handbuilt_brill.py", "world/tilemap.py"))):
                for f in must:
                    if f not in deps[n]:
                        bad.append(f"{n}: nothing would notice {f} changing")
                if not any("/baked" in f for f in deps[n]):
                    bad.append(f"{n}: nothing would notice its painted ground changing")
            if "tools/handbuilt_brill.py" in deps["Skull Rock"]:
                bad.append("a change to Brill builds Skull Rock again")
            M._sha["tools/handbuilt_brill.py"] = "changed"
            ran = []
            three = M.MapCache()
            three("Brill", lambda: ran.append("Brill") or made["Brill"])
            three("Skull Rock", lambda: ran.append("Skull Rock") or made["Skull Rock"])
            if ran != ["Brill"]:
                bad.append(f"after a change to Brill's builder, these were built: {ran}")
        finally:
            M.DIR, M.INDEX, M.SHIPPED = real_dir, real_index, real_shipped
            M._sha.pop("tools/handbuilt_brill.py", None)
    return bad


def whole_world():
    import world.zone_generator as Z
    os.environ["FRONTIER_NO_MAP_CACHE"] = "1"
    t = time.time()
    fresh = {n: fingerprint(z) for n, z in Z._build_all_zones().items()}
    a = time.time() - t
    del os.environ["FRONTIER_NO_MAP_CACHE"]
    Z._build_all_zones()
    t = time.time()
    back = {n: fingerprint(z) for n, z in Z._build_all_zones().items()}
    print(f"{len(fresh)} maps: {a:.0f} s to build, {time.time() - t:.0f} s to read back")
    return [f"{n}: read back differently" for n in fresh if fresh[n] != back.get(n)]


if __name__ == "__main__":
    problems = findings() + (whole_world() if "--world" in sys.argv else [])
    print("\n".join(f"  FAIL {p}" for p in problems) or "map cache OK - what's read back is what's built, and a change builds only its own maps.")
    sys.exit(1 if problems else 0)
