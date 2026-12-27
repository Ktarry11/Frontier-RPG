"""No two props stand on the same ground.

Kyle, 10 Nov 2026 ([83]): "Randomly dropped overlapping props" - ruined pillars dropped on a tent.

A prop's position lives in whichever zone module, scatter loop or set-piece list put it there, and
120 maps have been dressed by a dozen different passes. So, like world/npc_clearance.py and
world/portal_art.clear_exits, the rule is enforced once, on each finished map, where no generator
can get round it: where two props share a FOOTPRINT, the lesser one goes.

FOOTPRINT, NOT PICTURE. A crate in front of a tent is drawn over the tent's wall, and that is just
how a top-down scene looks. What is wrong is two things on the same ground, so only the bottom of
each sprite - where it meets the floor - is compared.

WHAT IS LEFT ALONE: anything that grows (a thicket overlaps on purpose), rock against rock (that
is a rock pile), entrance art, and a pair of buildings (tools/qa_building_overlap.py owns those
and they are fixed by moving one, not deleting it).

WHICH ONE GOES: never a building; otherwise the one with fewer solid pixels.
"""
import re

import pygame

from world.npc_clearance import is_building, remove_landmarks
from world.portal_art import is_entrance_art

#: A pair counts when the shared footprint is more than this share of the smaller one.
OVER = 0.40
#: How much of a sprite, from the bottom up, is where it stands.
BASE = 0.35

#: Things that grow, lie flat, or are meant to stand in a run.
SOFT = re.compile(
    r"tree|palm|pine|aspen|oak|acacia|willow|birch|bamboo|shroom|mushroom|fung|fern|grass|bush|"
    r"shrub|scrub|thorn|vine|moss|lily|cattail|reed|flower|weed|kelp|coral|cactus|saguaro|sage|"
    r"root|stump|log|deadfall|snag|sapling|canopy|frond|ivy|lichen|web|mangrove|hibiscus|banana|"
    r"huckleberry|fireweed|thicket|tussock|krummholz|redwood|sequoia|sorrel|salal|"
    r"puddle|pool|crack|fissure|rug|circle|rune_floor|shadow|glow|light|ember|smoke|"
    r"streamers|banner|rope_railing|fence|wall_section|palisade|bridge|plank|deck|stair|ramp|"
    # the World Tree's canopy and Felwood's dead ironwood are trees by another name (14 Dec 2026: 157 of the 160
    # props the pass took were their crowns and branches, eaten as if they were crates)
    r"leaf|branch|ironwood|blossom|bromeliad|curtain|spruce|wax_pillar", re.I)
#: Rock on rock is a rock pile. Only compared against something made.
ROCK = re.compile(r"rock|boulder|spire|stone|stack|stalag|crystal|rubble|slag|cairn|bramble|spikes|"
                  r"obelisk|bones|skull|rib", re.I)

_feet = {}

# THE FOOTPRINTS ARE KEPT ON DISK (Kyle, 4 Dec 2026: "Can you check initial frontier load time please?"). Reading and
# scaling some 3,500 prop pictures to find where each one meets the floor was a third of the whole launch, every
# launch, for answers that only change when a picture does. Each footprint is stored against its file's size and
# modified time, so a repainted prop is measured again and nothing else is.
_DISK = None
_DISK_DIRTY = [False]
_DISK_PATH = None


def _disk():
    global _DISK, _DISK_PATH
    if _DISK is None:
        import os
        import pickle
        import zlib
        root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        _DISK_PATH = os.path.join(root, ".cache", "prop_feet_v1.pkl.z")
        try:
            with open(_DISK_PATH, "rb") as f:
                _DISK = pickle.loads(zlib.decompress(f.read()))
        except Exception:                                   # none yet, or unreadable: measure afresh
            _DISK = {}
    return _DISK


def save_footprints():
    """Write the footprints measured this launch, if any are new (world/zone_manager.py calls it once)."""
    if not _DISK_DIRTY[0] or _DISK is None:
        return
    import os
    import pickle
    import zlib
    try:
        os.makedirs(os.path.dirname(_DISK_PATH), exist_ok=True)
        tmp = _DISK_PATH + ".tmp"
        with open(tmp, "wb") as f:
            f.write(zlib.compress(pickle.dumps(_DISK, protocol=5), 1))
        os.replace(tmp, _DISK_PATH)
        _DISK_DIRTY[0] = False
    except Exception:
        pass                                                # the next launch measures again; nothing breaks


def _name(lm):
    return str(lm["sprite_key"]).split("/")[-1]


def _stamp(path):
    import os
    try:
        st = os.stat(path)
        return st.st_size, st.st_mtime_ns
    except OSError:
        return None


def _measure(path, w, h):
    """(band rows as bytes, band height, solid pixels in the whole sprite) or None."""
    img = pygame.image.load(path)
    img = pygame.transform.scale(img, (w, h))
    if not img.get_masks()[3]:
        return None
    whole = pygame.mask.from_surface(img, 128)
    band = max(8, int(h * BASE))
    band = min(band, h)
    sub = whole.to_surface(setcolor=(255, 255, 255, 255), unsetcolor=(0, 0, 0, 0)).subsurface((0, h - band, w, band))
    return pygame.image.tobytes(sub, "RGBA"), band, whole.count()


def footprint(lm):
    """(mask of the sprite's bottom band at 16px a tile, solid pixels in the whole sprite)."""
    key = (lm["sprite_key"], lm["width_tiles"], lm["height_tiles"])
    if key not in _feet:
        w, h = lm["width_tiles"] * 16, lm["height_tiles"] * 16
        stamp = _stamp(lm["sprite_key"])
        disk = _disk()
        rec = disk.get(key)
        if rec is None or rec[0] != stamp:
            try:
                rec = (stamp, _measure(lm["sprite_key"], w, h))
            except (pygame.error, FileNotFoundError, OSError, ValueError):
                rec = (stamp, None)
            disk[key] = rec
            _DISK_DIRTY[0] = True
        got = rec[1]
        if got is None:
            _feet[key] = (None, 0)
        else:
            raw, band, count = got
            strip = pygame.mask.from_surface(pygame.image.frombytes(raw, (w, band), "RGBA"), 128)
            m = pygame.mask.Mask((w, h))
            m.draw(strip, (0, h - band))
            _feet[key] = (m, count)
    return _feet[key]


def considered(lm):
    return (not SOFT.search(_name(lm)) and not lm.get("rotation")
            and not is_entrance_art(lm["sprite_key"]))


def shared_ground(tilemap):
    """[(share, a, b)] for every pair of props standing on the same ground."""
    lms = [lm for lm in (getattr(tilemap, "landmarks", None) or []) if considered(lm)]
    out = []
    for i, a in enumerate(lms):
        fa, _na = footprint(a)
        if fa is None:
            continue
        for b in lms[i + 1:]:
            if (a["anchor_x"] >= b["anchor_x"] + b["width_tiles"]
                    or b["anchor_x"] >= a["anchor_x"] + a["width_tiles"]
                    or a["anchor_y"] >= b["anchor_y"] + b["height_tiles"]
                    or b["anchor_y"] >= a["anchor_y"] + a["height_tiles"]):
                continue
            if ROCK.search(_name(a)) and ROCK.search(_name(b)):
                continue
            if is_building(a) and is_building(b):
                continue
            fb, _nb = footprint(b)
            if fb is None:
                continue
            shared = fa.overlap_area(fb, ((b["anchor_x"] - a["anchor_x"]) * 16,
                                          (b["anchor_y"] - a["anchor_y"]) * 16))
            small = min(fa.count(), fb.count())
            if small and shared / small > OVER:
                out.append((shared / small, a, b))
    return out


def clear_props_through_props(tilemap):
    """Remove the lesser prop of every pair sharing ground. Returns the number removed.

    The same picture placed twice on the same tile (a scatter clamping two picks to the map's edge) is one prop
    drawn twice: the copy goes first and isn't counted, since nothing the player could see was lost."""
    seen, copies = set(), []
    for lm in getattr(tilemap, "landmarks", None) or []:
        key = (lm.get("sprite_key"), lm.get("anchor_x"), lm.get("anchor_y"))
        if key in seen and not is_building(lm):
            copies.append(lm)
        seen.add(key)
    if copies:
        remove_landmarks(tilemap, copies)
    doomed = []
    hidden = _secret_passages(getattr(tilemap, "name", None))
    for (_share, a, b) in shared_ground(tilemap):
        if any(a is d or b is d for d in doomed):
            continue                      # one of them is already going; the pair is settled
        if is_building(a):
            loser = b
        elif is_building(b):
            loser = a
        else:
            loser = a if footprint(a)[1] <= footprint(b)[1] else b
        # a prop standing over a secret's hidden passage is the rock that passage is drawn as (world/secrets.py):
        # take it away and the way in shows. It wins the pair; if both are hiding one, both stay.
        if hidden and _covers(loser, hidden):
            other = b if loser is a else a
            if _covers(other, hidden) or is_building(other):
                continue
            loser = other
        doomed.append(loser)
    return remove_landmarks(tilemap, doomed)


_PASSAGES = None


def _secret_passages(zone_name):
    """The hidden passage tiles of every glade on this map (data/world/secrets.json), read once."""
    global _PASSAGES
    if _PASSAGES is None:
        import json
        from pathlib import Path
        _PASSAGES = {}
        path = Path(__file__).resolve().parent.parent / "data/world/secrets.json"
        try:
            for s in json.loads(path.read_text(encoding="utf-8"))["secrets"]:
                if s.get("kind", "glade") == "glade":
                    _PASSAGES.setdefault(s["zone"], set()).update(tuple(p) for p in s.get("passage") or [])
        except (OSError, ValueError, KeyError):
            _PASSAGES = {}
    return _PASSAGES.get(zone_name) or set()


def _covers(lm, tiles):
    ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
    return any(ax <= x < ax + w and ay <= y < ay + h for (x, y) in tiles)
