"""One saved copy for each map, so an update only builds the maps it changed.

Kyle, 4 Dec 2026: "Can you check initial frontier load time please?" The whole world is saved as one file with one key
(world/zone_generator.py), so any change to any map built all 470 again on the next launch: about four minutes on the
test machine. Now each map is kept on its own as well, straight out of its builder, with a key made from what builds it:

  - every file of ours that ran while it was being built (sys.monitoring says which), and what those import, by what's
    in them;
  - every data file those name, and every file that was opened, listed or looked for;
  - its painted ground.

A map whose key hasn't changed is read back. The passes that run over every map afterwards (packs, dressing, portal
tiles) still run each time, because they read other things.

A picture is measured once and remembered, so the second map to use a prop never opens it. If any picture that ANY map
read has changed, they're all built again. New pictures don't count.

Python before 3.12 has no cheap way to say what ran, so it does what it always did and builds them all.
tools/qa_map_cache.py builds the world both ways and compares every map.
"""
import ast
import builtins
import hashlib
import io
import json
import os
import pickle
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / ".cache" / "maps"
INDEX = DIR / "index.json"
#: the maps that come with the game, already built (tools/ship_maps.py writes them; tools/qa_ship_maps.py checks them).
#: Kyle, 31 Dec 2026: "We download the zip each time", and a new folder has nothing saved, so every zip built all 889
#: maps on its first launch. They're checked by what's in the files, never by when a file was written.
SHIPPED = ROOT / "assets" / "world_maps"
VERSION = 3
#: files that change with nearly every update and that no builder reads. A module that's only imported can mention one of
#: these without it counting; one that ran can't.
CHURN = {"secrets.json", "vendors.json", "smoothed_caves.json", "ambient_npcs.json", "recruits.json"}
PICTURES = (".png", ".webp", ".jpg")
_ROOT = str(ROOT) + os.sep
_TOOL = 4                                       # sys.monitoring's slot: debuggers, coverage and profilers have the others

_text, _sha, _facts, _tops, _stats, _files = {}, {}, {}, {}, {}, {}
_data_by_name = None


def usable():
    return hasattr(sys, "monitoring") and not os.environ.get("FRONTIER_NO_MAP_CACHE")


# ------------------------------------------------------------------------------------------------ what's in a file
def _source(rel):
    if rel not in _text:
        src = (ROOT / rel).read_text(encoding="utf-8")
        if rel == "world/zone_generator.py":            # the list of every map: adding one doesn't change the others
            src = src.split("\n# ---------------------------------------------------------------------------------------------- the saved world")[0]
        _text[rel] = src
    return _text[rel]


def sha(rel):
    """A file by its content, a folder by the names in it: a checkout that puts the same words back changes nothing."""
    if rel not in _sha:
        p = ROOT / rel
        try:
            if p.is_dir():
                _sha[rel] = "dir:" + hashlib.sha1("|".join(sorted(os.listdir(p))).encode()).hexdigest()
            elif rel == "world/zone_generator.py":
                _sha[rel] = hashlib.sha1(_source(rel).encode()).hexdigest()
            else:
                _sha[rel] = hashlib.sha1(p.read_bytes()).hexdigest()
        except OSError:
            _sha[rel] = "none"
    return _sha[rel]


def _stat(rel):
    if rel not in _stats:
        try:
            st = os.stat(ROOT / rel)
            _stats[rel] = f"{st.st_size}|{st.st_mtime_ns}"
        except OSError:
            _stats[rel] = "none"
    return _stats[rel]


def _file_of(mod):
    if mod not in _files:
        p = mod.replace(".", "/")
        _files[mod] = next((rel for rel in (p + ".py", p + "/__init__.py") if (ROOT / rel).is_file()), None)
    return _files[mod]


def _ours(mod):
    return _file_of(mod) or (_file_of("tools." + mod) if "." not in mod else None)


def _in_code(code):
    """(files of ours a function imports, .json files it names), out of its own compiled code."""
    words = set()
    for c in code.co_consts:
        words |= {c} if isinstance(c, str) else {x for x in c if isinstance(x, str)} if isinstance(c, tuple) else set()
    mods = {m for n in code.co_names for m in (n, *(f"{n}.{w}" for w in words if w.isidentifier())) if _ours(m)}
    return {_ours(m) for m in mods}, {w.rsplit("/", 1)[-1] for w in words if w.endswith(".json")}


def _read_facts(rel):
    """(files it imports as it loads, the names of the .json files it mentions)."""
    if rel in _facts:
        return _facts[rel]
    top, names = set(), set()
    try:
        tree = ast.parse(_source(rel))
    except (OSError, SyntaxError, UnicodeDecodeError):
        tree = ast.Module([], [])
    package = rel[:-3].replace("/", ".").split(".")[:-1]

    def walk(node, loading):
        for n in ast.iter_child_nodes(node):
            mods = []
            if isinstance(n, ast.Import):
                mods = [a.name for a in n.names]
            elif isinstance(n, ast.ImportFrom):
                base = n.module or ""
                if n.level:
                    up = package[: len(package) - n.level + 1]
                    base = ".".join(up + ([base] if base else []))
                mods = [base] + [f"{base}.{a.name}" for a in n.names]
            elif isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.endswith(".json"):
                names.add(n.value.rsplit("/", 1)[-1])
            for m in mods if loading else ():
                f = _ours(m)
                if f and f != rel:
                    top.add(f)
            walk(n, loading and not isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.Lambda)))
    walk(tree, True)
    _facts[rel] = (top, names)
    return _facts[rel]


def _loads(rel):
    """rel and everything that loads along with it."""
    if rel not in _tops:
        seen, todo = set(), [rel]
        while todo:
            f = todo.pop()
            if f not in seen:
                seen.add(f)
                todo += _read_facts(f)[0]
        _tops[rel] = frozenset(seen)
    return _tops[rel]


def _data_files(names):
    global _data_by_name
    if _data_by_name is None:
        _data_by_name = {}
        for dirpath, dirs, files in os.walk(ROOT / "data"):
            rd = os.path.relpath(dirpath, ROOT).replace(os.sep, "/")
            if rd.startswith(("data/saves", "data/_saves")):
                dirs[:] = []
                continue
            for f in files:
                _data_by_name.setdefault(f, []).append(f"{rd}/{f}")
    return [p for n in names for p in _data_by_name.get(n, ())]


# ------------------------------------------------------------------------------------------------ watching a build
class _Watch:
    """What ran and what was read between start and stop."""

    def __init__(self):
        self.ran, self.read, self.code = set(), set(), set()

    def _note(self, f):
        try:
            p = os.path.abspath(os.fspath(f))
        except (TypeError, ValueError):
            return
        if isinstance(p, str) and p.startswith(_ROOT) and f"{os.sep}.cache" not in p and "__pycache__" not in p \
                and f"{os.sep}saves" not in p:
            self.read.add(p[len(_ROOT):].replace(os.sep, "/"))

    def __enter__(self):
        mon = sys.monitoring
        if mon.get_tool(_TOOL) is None:
            mon.use_tool_id(_TOOL, "map_cache")

        def started(code, _offset):
            f = code.co_filename
            if f.startswith(_ROOT):
                self.ran.add(f[len(_ROOT):].replace(os.sep, "/"))
                self.code.add(code)
            return mon.DISABLE                  # once a function is enough
        mon.register_callback(_TOOL, mon.events.PY_START, started)
        mon.set_events(_TOOL, mon.events.PY_START)
        mon.restart_events()
        self._real = []

        def hook(owner, name):
            real = getattr(owner, name)

            def through(path=".", *a, **k):
                self._note(path)
                return real(path, *a, **k)
            self._real.append((owner, name, real))
            setattr(owner, name, through)
        for owner, name in ((builtins, "open"), (io, "open"), (os, "stat"), (os, "listdir"), (os, "scandir"),
                            (os.path, "exists"), (os.path, "isfile"), (os.path, "isdir")):
            hook(owner, name)
        return self

    def __exit__(self, *exc):
        for owner, name, real in self._real:
            setattr(owner, name, real)
        sys.monitoring.set_events(_TOOL, 0)
        sys.monitoring.register_callback(_TOOL, sys.monitoring.events.PY_START, None)
        return False

    def made_from(self):
        """-> ({file: what's in it}, {picture: size and time})."""
        ran = {f for f in self.ran if f.endswith(".py") and f != "world/map_cache.py"}
        code, named = set(), set()
        for f in ran:
            code |= _loads(f)
        for c in self.code:                         # what each function that ran imports and names, not what its whole file does
            mods, told = _in_code(c)
            named |= told
            for g in mods:
                code |= _loads(g)
        names = set().union(*(_read_facts(f)[1] for f in code)) - CHURN | named if code else set()
        pics = {f for f in self.read if f.endswith(PICTURES) and "/baked" not in f}
        other = {f for f in self.read if f not in pics and not f.endswith((".py", ".pyc"))}
        return ({f: sha(f) for f in sorted(code | other | set(_data_files(names)))}, {f: _stat(f) for f in sorted(pics)})


# ------------------------------------------------------------------------------------------------ the maps
def _size(rel):
    try:
        return os.path.getsize(ROOT / rel)
    except OSError:
        return -1


def shipped_index():
    """The name of every map that comes with the game and is still what its builder would make. The pictures go by their
    size, because there are 2 GB of them to read; the code and the data go by what's in them."""
    if os.environ.get("FRONTIER_NO_MAP_CACHE"):
        return set()
    try:
        got = json.loads(zlib.decompress((SHIPPED / "index.z").read_bytes()))
    except (OSError, ValueError, zlib.error):
        return set()
    if got.get("version") != VERSION or any(_size(p) != z for p, z in got["pictures"]):
        return set()
    same = [(_size(f) if isinstance(h, int) else sha(f)) == h for f, h in got["files"]]
    return {name for name, needs in got["maps"].items() if all(same[i] for i in needs)}


class MapCache:
    """`cache(name, build)` -> the saved map when what it's made from hasn't changed, else build() and save it."""

    def __init__(self):
        self.on, self.kept, self.built = usable(), 0, []
        self.index = {"version": VERSION, "maps": {}, "pictures": {}}
        self.shipped = shipped_index()
        if not self.on:
            return
        try:
            got = json.loads(INDEX.read_text(encoding="utf-8"))
            if got.get("version") == VERSION and got.get("python") == sys.version_info[:2].__repr__() \
                    and all(_stat(p) == was for p, was in got["pictures"].items()):
                self.index = got
        except (OSError, ValueError, KeyError):
            pass
        self.index["python"] = sys.version_info[:2].__repr__()

    @staticmethod
    def _path(name):
        return DIR / (re.sub(r"[^A-Za-z0-9]+", "_", name) + "_" + hashlib.sha1(name.encode()).hexdigest()[:6] + ".pkl.z")

    def _ready_made(self, name):
        if name in self.shipped:
            try:
                zone = pickle.loads(zlib.decompress((SHIPPED / self._path(name).name).read_bytes()))
                self.kept += 1
                return zone
            except Exception:                                       # noqa: BLE001 - a bad download: build it
                pass
        return None

    def __call__(self, name, build):
        if not self.on:
            zone = self._ready_made(name)
            return build() if zone is None else zone
        was = self.index["maps"].get(name)
        if was and all(sha(f) == h for f, h in was.items()):
            try:
                zone = pickle.loads(zlib.decompress(self._path(name).read_bytes()))
                self.kept += 1
                return zone
            except Exception:                                       # noqa: BLE001 - half-written: build it
                pass
        zone = self._ready_made(name)
        if zone is not None:
            return zone
        with _Watch() as seen:
            zone = build()
        files, pics = seen.made_from()
        self.built.append(name)
        try:
            DIR.mkdir(parents=True, exist_ok=True)
            tmp = self._path(name).with_suffix(".tmp")
            tmp.write_bytes(zlib.compress(pickle.dumps(zone, protocol=5), 1))
            tmp.replace(self._path(name))
            self.index["maps"][name] = files
            self.index["pictures"].update(pics)
        except Exception as e:                                      # noqa: BLE001 - a map that can't be kept is still a map
            self.index["maps"].pop(name, None)
            print(f"[world] {name} couldn't be saved on its own ({e})")
        return zone

    def close(self):
        if not self.on or not self.built:
            return
        try:
            tmp = INDEX.with_suffix(".tmp")
            tmp.write_text(json.dumps(self.index), encoding="utf-8")
            tmp.replace(INDEX)
        except OSError as e:
            print(f"[world] couldn't write the maps' index ({e})")
