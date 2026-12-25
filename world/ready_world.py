"""The world as the zone manager leaves it, saved, so a launch skips the passes it runs after loading the maps.

Kyle, 4 Dec 2026: "optimization ... Launch / first load". The saved world (world/zone_generator.create_all_zones) is
the maps as built. ZoneManager then runs half a dozen passes over all of them on every launch: props off exits,
zone effects, recruit and townsfolk tiles carved, exits framed, filler thinned, props off people and off each other.
They gave the same answer every time and cost about three seconds. This keeps the maps as they stand after those
passes, with the counts the QA reads, and loads that instead.

THE KEY is the saved world's own key, every project module the passes and the build have loaded under world/, the
zone manager itself, and any file the passes opened (written down the first time, like world_deps.json). Change any
of those and the passes run again, about three seconds, once.

NOT USED when a pass has been swapped out (a QA that replaces frame_exits with a stub to count bare exits), or when
FRONTIER_NO_ZONE_CACHE is set: then the passes run live, as before.
"""
import hashlib
import json
import os
import pickle
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CACHE = ROOT / ".cache"
VERSION = 2
DEPS = CACHE / "ready_deps.json"

#: where each pass is expected to live; a pass found anywhere else has been swapped out
PASSES = {"clear_exits": "world/portal_art.py", "apply": "world/zone_effects.py",
          "frame_exits": "world/exit_frames.py", "thin_all": "world/prop_thinning.py",
          "clear_props_over_npcs": "world/npc_clearance.py",
          "clear_props_through_props": "world/prop_clearance.py"}


def genuine():
    """True when every pass is the real one."""
    from world import portal_art, zone_effects, exit_frames, prop_thinning, npc_clearance, prop_clearance
    mods = {"clear_exits": portal_art, "apply": zone_effects, "frame_exits": exit_frames, "thin_all": prop_thinning,
            "clear_props_over_npcs": npc_clearance, "clear_props_through_props": prop_clearance}
    for name, mod in mods.items():
        fn = getattr(mod, name, None)
        code = getattr(fn, "__code__", None)
        if code is None or not os.path.abspath(code.co_filename).endswith(PASSES[name].replace("/", os.sep)):
            return False
    return True


def key(world_key):
    if not world_key:
        return None
    h = hashlib.sha1(f"ready-v{VERSION}|{world_key}".encode())
    files = {"world/zone_manager.py", "config.py"}
    for p in sorted((ROOT / "world").rglob("*.py")):
        files.add(p.relative_to(ROOT).as_posix())
    try:
        files.update(json.loads(DEPS.read_text(encoding="utf-8")).get("files", []))
    except Exception:
        pass
    for rel in sorted(files):
        try:
            st = (ROOT / rel).stat()
        except OSError:
            continue
        h.update(f"{rel}|{st.st_size}|{st.st_mtime_ns}".encode())
    return "r" + h.hexdigest()[:15]


#: how far the load has got, for the loading screen (main.py): bytes read of the unpacked world
PROGRESS = {"done": 0, "total": 0}


class _Feed:
    """The unpacked world handed to the unpickler a piece at a time. Each piece runs a little Python, so the loading
    screen on the main thread gets its turn and the bar moves, where one pickle.loads would hold everything still."""

    def __init__(self, data):
        self.data = memoryview(data)
        self.pos = 0
        PROGRESS["done"], PROGRESS["total"] = 0, len(data)

    def read(self, n=-1):
        end = len(self.data) if n is None or n < 0 else min(len(self.data), self.pos + n)
        out = self.data[self.pos:end].tobytes()
        self.pos = end
        PROGRESS["done"] = end
        return out

    def readinto(self, buf):
        n = min(len(buf), len(self.data) - self.pos)
        buf[:n] = self.data[self.pos:self.pos + n]
        self.pos += n
        PROGRESS["done"] = self.pos
        return n

    def readline(self):
        i = bytes(self.data[self.pos:self.pos + 4096]).find(b"\n")
        return self.read(i + 1 if i >= 0 else 4096)

    def peek(self, n=0):
        return self.data[self.pos:self.pos + max(n, 1)].tobytes()


def load(k):
    if not k or os.environ.get("FRONTIER_NO_ZONE_CACHE"):
        return None
    path = CACHE / f"ready_{k}.pkl.z"
    if not path.exists():
        return None
    import gc
    from world import packed_layers
    packed_layers.install()
    # Unpickling makes millions of objects, and the collector kept stopping to look through them all: about half the
    # load. Paused while it runs, then the whole world is frozen out of the collector's sight for good. It lives for
    # the whole session, so nothing is lost, and nothing later stalls to walk it.
    was = gc.isenabled()
    gc.disable()
    try:
        world = pickle.Unpickler(_Feed(zlib.decompress(path.read_bytes()))).load()
        gc.freeze()
        return world
    except Exception as e:
        print(f"[world] saved ready world unreadable ({e}); running the passes")
        return None
    finally:
        if was:
            gc.enable()


def save(world_key, payload, opened):
    """Write the files the passes read first, then key on them, so the next launch computes the same key."""
    if not world_key or os.environ.get("FRONTIER_NO_ZONE_CACHE"):
        return
    try:
        CACHE.mkdir(exist_ok=True)
        DEPS.write_text(json.dumps({"version": VERSION, "files": sorted(opened)}, indent=0), encoding="utf-8")
        k = key(world_key)
        from world import packed_layers
        packed_layers.install()
        tmp = CACHE / f"ready_{k}.tmp"
        tmp.write_bytes(zlib.compress(pickle.dumps(payload, protocol=5), 1))
        for old in CACHE.glob("ready_*.pkl.z"):
            old.unlink()
        tmp.replace(CACHE / f"ready_{k}.pkl.z")
    except Exception as e:
        print(f"[world] couldn't save the ready world ({e}); the next launch runs the passes again")


class recording:
    """Notes every project file opened inside the block (data the passes read)."""

    def __enter__(self):
        import builtins
        import io
        self.opened = set()
        root = str(ROOT)
        self._real = (builtins.open, io.open)

        def note(f):
            try:
                p = os.path.abspath(os.fspath(f))
            except TypeError:
                return
            if p.startswith(root) and os.sep + ".cache" + os.sep not in p and "data" + os.sep + "saves" not in p:
                self.opened.add(os.path.relpath(p, root).replace(os.sep, "/"))

        real_open, real_io_open = self._real

        def _open(file, *a, **k):
            note(file)
            return real_open(file, *a, **k)

        def _io_open(file, *a, **k):
            note(file)
            return real_io_open(file, *a, **k)

        builtins.open, io.open = _open, _io_open
        return self

    def __exit__(self, *exc):
        import builtins
        import io
        builtins.open, io.open = self._real
        return False
