#!/usr/bin/env python3
"""Put every built map in assets/world_maps, so a fresh download doesn't build them all on its first launch.

    PYTHONPATH=.:tools python3 tools/ship_maps.py          # run it last, right before the commit

Kyle, 31 Dec 2026: "We download the zip each time." A new folder has no .cache, and building all 889 maps took over ten
minutes on the test machine. This builds whatever's changed, then copies the saved maps and a list of what each was made
from (world/map_cache.py reads it back). A map that hasn't changed keeps its file, so a push only adds the new ones.
"""
import json
import os
import subprocess
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    import world.map_cache as M
    # a shipped map is read back without being written to .cache, so the build has to run without them
    keep = M.SHIPPED
    M.SHIPPED = ROOT / ".cache" / "nothing_here"
    from world import packed_layers
    packed_layers.install()
    from world.zone_generator import _build_all_zones
    _build_all_zones()
    M.SHIPPED = keep
    idx = json.loads(M.INDEX.read_text(encoding="utf-8"))
    keep.mkdir(parents=True, exist_ok=True)
    files, at, maps, new = [], {}, {}, 0
    names = set()
    for name, needs in sorted(idx["maps"].items()):
        src = M.MapCache._path(name)
        if not src.exists() or any(M.sha(f) != h for f, h in needs.items()):
            continue                                    # a map that isn't in the game any more
        needs = {f: h for f, h in needs.items() if h != "none"}         # what wasn't there isn't in the download either
        for f, h in needs.items():
            if f not in at:
                at[f] = len(files)
                files.append([f, M._size(f) if f.endswith(M.PICTURES) else h])
        maps[name] = [at[f] for f in needs]
        names.add(src.name)
        raw = src.read_bytes()
        out = keep / src.name
        if not out.exists() or out.read_bytes() != raw:
            out.write_bytes(raw)
            new += 1
    for old in keep.glob("*.pkl.z"):
        if old.name not in names:
            old.unlink()
    pics = [[p, M._size(p)] for p in sorted(idx["pictures"])]
    (keep / "index.z").write_bytes(zlib.compress(json.dumps({"version": M.VERSION, "files": files, "maps": maps, "pictures": pics}).encode(), 9))
    tracked = set(subprocess.run(["git", "ls-files", "-z", "-c", "-o", "--exclude-standard"], capture_output=True, text=True, cwd=ROOT).stdout.split("\0"))
    ignored = [p for p, _z in files + pics if p not in tracked and (ROOT / p).is_file()]
    size = sum(p.stat().st_size for p in keep.iterdir()) / 1e6
    print(f"{len(maps)} maps ready to ship, {new} of them new, {size:.1f} MB; {len(files)} files and {len(pics)} pictures watched")
    if ignored:
        print("not in the download, so these maps will be built again there:", ignored[:10])


if __name__ == "__main__":
    main()
