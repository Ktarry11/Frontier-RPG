"""
Sprite sheet loader/cache for tile textures.

Loads each source PNG sheet exactly once (keyed by path) and caches
individually-cropped, tile-size-scaled Surfaces so the renderer never
re-decodes or re-scales the same rect twice. All texture data flows
through this module - nothing else touches raw sheet files directly.

Usage:
    from ui.sprite_loader import get_tile_sprite
    surf = get_tile_sprite("assets/tiles/undead/Ground_rocks.png",
                            rect=(24, 24, 32, 32), tile_size=32)

If the source file is missing or the crop fails, returns None so callers
(tilemap_renderer.py) can fall back to the flat-color rect rendering that
already exists - texturing a tile is additive, never a hard requirement.
"""
import os
import pygame


class _Shelf(dict):
    """A picture cache that doesn't grow for ever. Nothing was ever let go, so a long session that walked through 140 maps was holding over a gigabyte of
    pictures (two of the monkeys ran out of memory, 24 Dec 2026). Past its limit the oldest quarter goes, and anything that's still wanted loads again.
    Reading it is a plain dict's, so it costs a frame nothing; only pictures count, and only pictures are ever let go."""

    def __init__(self, megabytes):
        super().__init__()
        self.limit, self.held = megabytes * 2 ** 20, 0

    @staticmethod
    def _size(v):
        return v.get_width() * v.get_height() * v.get_bytesize() if isinstance(v, pygame.Surface) else 0

    def __setitem__(self, k, v):
        self.held += self._size(v) - self._size(self.get(k))
        super().__setitem__(k, v)
        if self.held > self.limit:
            for old in list(self):
                if self.held <= self.limit * 0.75:
                    break
                if old != k and self._size(self.get(old)):
                    del self[old]

    def __delitem__(self, k):
        self.held -= self._size(self.get(k))
        super().__delitem__(k)

    def clear(self):
        self.held = 0
        super().clear()


# sheet path -> loaded pygame.Surface (raw, unscaled, convert_alpha'd)
_sheet_cache = _Shelf(400)            # the biggest open maps' painted ground is most of 370 MB on its own, so never less than that

# (sheet path, rect tuple, output tile_size) -> final scaled Surface
_sprite_cache = _Shelf(450)


def _load_sheet(path):
    """Load and cache a full sheet. Returns None if the file is missing
    or fails to load, rather than raising - a missing texture pack should
    degrade to flat colors, not crash the game."""
    if path in _sheet_cache:
        return _sheet_cache[path]

    if not os.path.isfile(path):
        _sheet_cache[path] = None
        return None

    try:
        surf = pygame.image.load(path)
        # convert_alpha requires a display to be initialized; guard for
        # headless/test contexts where it isn't.
        if pygame.display.get_surface() is not None:
            surf = surf.convert_alpha()
    except pygame.error:
        surf = None

    _sheet_cache[path] = surf
    return surf


def get_tile_sprite(sheet_path, rect, tile_size):
    """
    Get a cropped-and-scaled sprite ready to blit at (0,0) of a tile cell.

    sheet_path: path to the source PNG, relative to the project root
                (e.g. "assets/tiles/undead/Ground_rocks.png").
    rect: (x, y, w, h) source pixel rect within the sheet to crop.
    tile_size: final on-screen pixel size to scale to (square). Scaling
               uses nearest-neighbor for pixel-art sheets so edges stay
               crisp; sheets wanting smooth scaling (e.g. the high-res
               Forgotten Memories pack) should pre-scale via
               get_tile_sprite_smooth instead.

    Returns a pygame.Surface, or None if the sheet/crop is unavailable -
    callers must handle None by falling back to flat-color rendering.
    """
    return _get_tile_sprite_impl(sheet_path, rect, tile_size, smooth=False)


def get_icon_sprite(path, size):
    """A whole single-icon image scaled to `size`, whatever size it was drawn at.

    Material icons were drawn through get_tile_sprite with a fixed (0, 0, 32, 32) crop, which is
    right for the 32px gathering art and wrong for everything since: the 64px gems, the 60px kits
    and settings and the enchanting icons all showed only their top-left quarter in the bags and
    on the crafting list. This takes the image's own size, and smooths anything drawn larger than
    32px rather than leaving it aliased.
    """
    sheet = _load_sheet(path)
    if sheet is None:
        return None
    w, h = sheet.get_size()
    return _get_tile_sprite_impl(path, (0, 0, w, h), size, smooth=max(w, h) > 32)


def get_tile_sprite_smooth(sheet_path, rect, tile_size):
    """
    Same as get_tile_sprite, but uses smoothscale (bilinear) instead of
    nearest-neighbor. Use this for high-res painterly source art (e.g.
    Forgotten Memories' ~170px tiles) being downscaled to a much smaller
    on-screen tile_size - nearest-neighbor on a large downscale produces
    aliasing/moire on soft art; smoothscale reads much cleaner.
    Pixel-art sheets (16px-native packs) should keep using the crisp
    get_tile_sprite instead - smoothing those blurs deliberate hard edges.
    """
    return _get_tile_sprite_impl(sheet_path, rect, tile_size, smooth=True)


def _get_tile_sprite_impl(sheet_path, rect, tile_size, smooth):
    cache_key = (sheet_path, tuple(rect), tile_size, smooth)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]

    sheet = _load_sheet(sheet_path)
    if sheet is None:
        _sprite_cache[cache_key] = None
        return None

    x, y, w, h = rect
    sheet_w, sheet_h = sheet.get_size()
    if x < 0 or y < 0 or x + w > sheet_w or y + h > sheet_h:
        # Rect falls outside the sheet bounds - a bad mapping entry.
        # Fail soft (None -> flat-color fallback) rather than crash,
        # since a single bad rect shouldn't take down the whole renderer.
        _sprite_cache[cache_key] = None
        return None

    try:
        cropped = sheet.subsurface(pygame.Rect(x, y, w, h)).copy()
        if smooth:
            scaled = pygame.transform.smoothscale(cropped, (tile_size, tile_size))
        else:
            scaled = pygame.transform.scale(cropped, (tile_size, tile_size))
    except (pygame.error, ValueError):
        scaled = None

    _sprite_cache[cache_key] = scaled
    return scaled


def get_feathered_chunk_sprite(sheet_path, target_width, target_height, feather_px=48):
    """
    Same scaling as get_landmark_sprite, but with a soft alpha gradient
    baked into all 4 edges (fully opaque center fading to transparent at
    the border). Built for Tilemap.ground_chunks - Kyle: "fix the seams
    bro" after a real rendered screenshot showed a visible hard line
    where adjacent 20x20-tile ground chunks met (each chunk was a clean
    rectangle with zero blend into its neighbor, confirmed by directly
    sampling collision/base/chunk data at the seam - NOT the initial
    wrong diagnosis of "the old per-tile grid is back", which turned out
    to be the zone's boundary wall/cliff collision tiles rendering
    correctly on top of a chunk that WAS working).

    The renderer draws each chunk oversized by feather_px on every side
    (so chunks overlap their neighbors) and relies on later-drawn chunks'
    faded edges blending into earlier-drawn chunks showing through -
    same alpha-blended-edge-overlay principle as the tiling article Kyle
    found, adapted to not require a second logic-vs-visual grid: chunks
    still snap to the same 32px logic grid, only the DRAWN rectangle is
    oversized, purely a render-time effect.

    feather_px is in SOURCE-SCALED pixels (i.e. relative to
    target_width/height, after scaling) - 48px default blends over
    ~1.5 tiles at TILE_SIZE=32, enough to hide the seam without eating
    a large fraction of a 640px chunk's real detail.
    """
    cache_key = ("feathered", sheet_path, target_width, target_height, feather_px)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]

    base = get_landmark_sprite(sheet_path, target_width, target_height)
    if base is None:
        _sprite_cache[cache_key] = None
        return None

    try:
        w, h = base.get_size()
        f = min(feather_px, w // 2, h // 2)
        if f < 2:
            _sprite_cache[cache_key] = base
            return base

        import numpy as np
        # Alpha ramp per axis via numpy instead of a per-pixel PixelArray
        # loop (an earlier draft did a plain Python double-loop over
        # every pixel - correct but slow, ~260ms per unique 640x640
        # chunk image on a cache miss; harmless today with only 3 unique
        # source images, but not something to leave in a "1000s of
        # zones" system where a much bigger/more numerous chunk image
        # set is a real possibility later). Same min-of-4-edges logic,
        # vectorized: alpha ramps linearly from 0 at the very edge to
        # 255 at f pixels in, on all 4 sides, taking the min so corners
        # fade in both axes at once.
        x_idx = np.arange(w)
        y_idx = np.arange(h)
        ramp_x = np.minimum(np.minimum(x_idx, w - 1 - x_idx) / f, 1.0)
        ramp_y = np.minimum(np.minimum(y_idx, h - 1 - y_idx) / f, 1.0)
        alpha_2d = np.minimum(ramp_x[None, :], ramp_y[:, None])
        alpha_2d = np.clip(alpha_2d * 255, 0, 255).astype(np.uint8)

        feathered = base.copy().convert_alpha()
        # pygame.surfarray.pixels_alpha gives a (width, height) view
        # directly into the surface's alpha channel - alpha_2d was built
        # as (height, width) (row=y, col=x, the natural numpy/image
        # convention), so .T aligns it to pygame's (width, height) axis
        # order. Writing through this view mutates the surface itself.
        alpha_view = pygame.surfarray.pixels_alpha(feathered)
        alpha_view[:, :] = alpha_2d.T
        del alpha_view  # release the array's lock on the surface
    except (pygame.error, ValueError, ImportError):
        feathered = base

    _sprite_cache[cache_key] = feathered
    return feathered


def get_landmark_sprite(sheet_path, target_width, target_height):
    """
    Load a full source image (landmarks are stored as standalone PNGs, not
    cropped from a shared sheet) and scale it to an arbitrary WxH pixel
    size - unlike get_tile_sprite/_smooth, which always force a square
    tile_size x tile_size output. Multi-tile landmarks (Tilemap.landmarks)
    need rectangular scaling since their tile footprint usually isn't
    square (e.g. a wide cave-mouth arch spanning 5x4 tiles).

    Uses smoothscale since landmark source art (stock cave-entrance
    illustrations, etc.) is painterly/high-res, not native pixel-art -
    same reasoning as get_tile_sprite_smooth.
    """
    cache_key = (sheet_path, target_width, target_height)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]

    # MIRRORED ("<path>#mirror"): the same picture flipped left to right. The town places things mirrored, never
    # rotated (Kyle, 11 Dec 2026: "Mirror is fine!"), and putting the flip in the key means every place that draws a
    # landmark gets it for free.
    if isinstance(sheet_path, str) and sheet_path.endswith("#mirror"):
        base = get_landmark_sprite(sheet_path[:-len("#mirror")], target_width, target_height)
        flipped = pygame.transform.flip(base, True, False) if base is not None else None
        _sprite_cache[cache_key] = flipped
        return flipped

    sheet = _load_sheet(sheet_path)
    if sheet is None:
        _sprite_cache[cache_key] = None
        return None

    try:
        scaled = pygame.transform.smoothscale(sheet, (target_width, target_height))
    except (pygame.error, ValueError):
        scaled = None

    _sprite_cache[cache_key] = scaled
    return scaled


def get_npc_sprite(base_path, direction, tile_width=None, tile_height=None):
    """
    Load a pre-cropped NPC/player directional frame (see
    world/race_registry.py for how race+gender+variant resolves to
    base_path) and scale it, preserving the source's aspect ratio.

    HEIGHT-anchored, not width-anchored: pass tile_height and the width
    is derived from the source aspect ratio. Source art sizes vary wildly
    across packs (80x120 human, 48x48 orc, 33x44 orc_pack2, 30x52
    goblin) - anchoring to a fixed WIDTH let each pack's differing aspect
    ratio produce a wildly different on-screen HEIGHT, which is what made
    the goblin pack (tall/narrow source, 30x52) render nearly 3 tiles
    tall while orc (square, 48x48) rendered under 2 (Kyle: "the goblin
    NPC is fucking massive"). Anchoring to height instead means every
    race stands the same height on screen regardless of its source art's
    native proportions, which is what actually matters for a top-down
    tile grid - width can vary (a stockier build reads fine narrower or
    wider), height is what has to line up with everything else standing
    on the same size tile.

    tile_width is still accepted (and still anchors if provided instead
    of tile_height) for any caller not yet migrated, but new callers
    should pass tile_height.

    base_path: folder containing down.png/left.png/right.png/up.png
               (no trailing slash), e.g. "assets/npcs/orc/orc_3".
    direction: "down" | "left" | "right" | "up".

    Returns None on any failure (missing folder, bad direction, corrupt
    file) so callers fall back to the flat-color square every NPC/player
    tile rendered with until now - never a hard crash from a missing
    sprite.
    """
    if not base_path or direction not in ("down", "left", "right", "up"):
        return None
    if tile_width is None and tile_height is None:
        return None
    # FRONT-ONLY LOOKS. Many NPC looks are drawn facing the viewer and nothing else (the 48 blood elf townsfolk, the
    # Aetherians, every recruit). An NPC placed facing left on one of them asked for a left.png that doesn't exist
    # and drew as the flat gold square (Kyle, 21 Nov 2026, of Provisioner Faelin Sunleaf: "the blank square").
    # A missing facing falls back to the front view.
    path = f"{base_path}/{direction}.png"
    if direction != "down" and not os.path.exists(path):
        path = f"{base_path}/down.png"
    return _npc_frame(path, tile_width, tile_height)


def walk_frame_count(base_path):
    """8 for a look cut from an 8-frame sheet (walk_down_8.png), 3 for the older left/stand/right cycle, 0 for none."""
    key = ("walk_count", base_path)
    if key not in _sprite_cache:
        n = 0
        if base_path:
            if os.path.exists(f"{base_path}/walk_down_8.png"):
                n = 8
            elif os.path.exists(f"{base_path}/walk_down_1.png"):
                n = 3
        _sprite_cache[key] = n
    return _sprite_cache[key]


def get_walk_sprite(base_path, direction, frame, tile_height):
    """One walk-cycle frame (walk_<direction>_<1..8>.png, cut by tools/slice_walk_sheet.py), scaled
    like get_npc_sprite. None when this character has no such frame, so the caller keeps the
    standing pose."""
    if not base_path or direction not in ("down", "left", "right", "up") or frame not in range(1, 9):
        return None
    path = f"{base_path}/walk_{direction}_{frame}.png"
    key = ("walk_exists", path)
    if key not in _sprite_cache:
        _sprite_cache[key] = os.path.exists(path)
    if not _sprite_cache[key]:
        return None
    return _npc_frame(path, None, tile_height)


def _npc_frame(sheet_path, tile_width, tile_height):
    cache_key = ("npc", sheet_path, tile_width, tile_height)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]

    sheet = _load_sheet(sheet_path)
    if sheet is None:
        _sprite_cache[cache_key] = None
        return None

    try:
        src_w, src_h = sheet.get_size()
        if tile_height is not None:
            # Height-anchored (preferred): derive width from aspect ratio.
            out_h = tile_height
            out_w = round(src_w * (tile_height / src_h))
        else:
            # Legacy width-anchored path, kept for any unmigrated caller.
            out_w = tile_width
            out_h = round(src_h * (tile_width / src_w))
        scaled = pygame.transform.scale(sheet, (out_w, out_h))
    except (pygame.error, ValueError, ZeroDivisionError):
        scaled = None

    _sprite_cache[cache_key] = scaled
    return scaled


# Side-view length of each mount in TILES.  The four facings of one mount share one pixel scale (derived from its
# left/right art) so turning on the spot never makes the animal grow or shrink.
MOUNT_LENGTH_TILES = {
    "timber_wolf": 3.8, "dire_wolf": 4.1, "brown_kodo": 4.9, "war_kodo": 5.6,
    "razormane_raptor": 3.9, "swift_raptor": 4.2,
    # the Collection's six (docs/archive/collection_art_prompts.md, Sheet C)
    "bone_white_kodo": 5.0, "steamwheedle_runabout": 3.4, "tidecaller_sea_turtle": 4.6, "dread_elk_of_felwood": 4.0,
    "sunreach_hawkstrider": 3.8, "ashen_nightmare": 4.1,
    # the raids' (sheets RM1 and RM2, 24 Dec 2026): bigger than most, because of where they come from
    "unhinged": 4.2, "shade_of_the_hush": 4.4, "caged_thunder": 4.6, "eclipse_kodo": 5.0, "pearl_ray_of_the_lee": 4.2, "elk_of_every_window": 4.4, "anchor_backed_turtle": 4.0, "marble_destrier": 4.3, "least_coil": 3.7,
    "red_glass_destrier": 4.0, "wolf_that_fell_upward": 4.5, "festival_fox": 4.1, "moon_drowned_moth": 4.3,
    "freewater_oryx": 3.8, "unjoined_own_camel": 3.8, "long_hunt_smoke_stag": 4.1,
}
#: every other mount. It was 2.8, which left a hundred of them shorter than the people riding them (24 Dec 2026)
MOUNT_LENGTH_DEFAULT = 3.5
# A saddle that isn't in the middle: facing -> (how far across, how far up) as fractions of the picture.
MOUNT_SADDLE = {
    "least_coil": {"left": (0.66, 0.40), "right": (0.34, 0.40), "down": (0.72, 0.38), "up": (0.45, 0.42)},
    "unjoined_own_camel": {"left": (0.62, 0.72), "right": (0.38, 0.72)},
}
# Where the saddle seat sits, as a fraction of the sprite's height up from its feet, per view.
MOUNT_SEAT = {"down": 0.56, "up": 0.56, "left": 0.52, "right": 0.52}


def _mount_sheet(mount_id, direction):
    """One facing of a mount: its own file, or a Collection colourway coloured from its base mount on first use
    (world/collection_art.py)."""
    sheet = _load_sheet(f"assets/mounts/{mount_id}_{direction}.png")
    if sheet is not None:
        return sheet
    from world.collection_art import split_colourway, colorize
    cw = split_colourway(mount_id)
    if cw is None:
        return None
    key = f"colourway:{mount_id}:{direction}"
    if key in _sheet_cache:
        return _sheet_cache[key]
    surf = None
    try:
        from PIL import Image
        colour, base = cw
        im = colorize(Image.open(f"assets/mounts/{base}_{direction}.png"), colour)
        surf = pygame.image.fromstring(im.tobytes(), im.size, "RGBA")
        if pygame.display.get_surface() is not None:
            surf = surf.convert_alpha()
    except (OSError, pygame.error, ValueError):
        surf = None
    _sheet_cache[key] = surf
    return surf


def get_mount_sprite(mount_id, direction, tile_size):
    """Scaled mount sprite (assets/mounts/<id>_<dir>.png) or None.  Returns (surface, seat_fraction, across): how far
    up and how far across the picture its saddle is."""
    if direction not in MOUNT_SEAT:
        return None
    cache_key = ("mount", mount_id, direction, tile_size)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]
    result = None
    try:
        sheet = _mount_sheet(mount_id, direction)
        sides = [_mount_sheet(mount_id, d) for d in ("left", "right")]
        sides = [x for x in sides if x is not None]
        if sheet is not None and sides:
            avg_w = sum(x.get_width() for x in sides) / len(sides)
            from world.collection_art import split_colourway
            base = (split_colourway(mount_id) or (None, mount_id))[1]
            k = MOUNT_LENGTH_TILES.get(base, MOUNT_LENGTH_DEFAULT) * tile_size / avg_w
            scaled = pygame.transform.smoothscale(
                sheet, (max(1, round(sheet.get_width() * k)), max(1, round(sheet.get_height() * k))))
            across, seat = MOUNT_SADDLE.get(base, {}).get(direction, (0.5, MOUNT_SEAT[direction]))
            result = (scaled, seat, across)
    except (pygame.error, ValueError, ZeroDivisionError):
        result = None
    _sprite_cache[cache_key] = result
    return result


def get_form_sprite(path, facing, tile_height):
    """A Collection form (world/collection.py): one creature picture, scaled to stand a little taller than a person
    and mirrored when walking left, because creature art faces one way."""
    cache_key = ("form", path, facing, tile_height)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]
    out = None
    sheet = _load_sheet(path)
    if sheet is not None:
        try:
            w, h = sheet.get_size()
            out_h = tile_height
            out = pygame.transform.smoothscale(sheet, (max(1, round(w * out_h / h)), out_h))
            if facing == "left":
                out = pygame.transform.flip(out, True, False)
        except (pygame.error, ValueError, ZeroDivisionError):
            out = None
    _sprite_cache[cache_key] = out
    return out


def prewarm_chunk_sprites(tilemap, tile_size, feather_px=48):
    """Pre-scale every ground/water/obstacle chunk sprite for a zone,
    once, right when the zone is entered - rather than lazily on first
    draw. Fixes Kyle's "I step once and a whole new chunk just pops into
    existence" bug: get_landmark_sprite/get_feathered_chunk_sprite cache
    by (sheet_path, width, height), but that cache is only populated on
    first call, which happens inside the per-frame render loop the first
    time a chunk's footprint scrolls into the buffered tile range. A
    cold pygame.transform.smoothscale of a 512-627px source chunk image
    is slow enough to show up as a single dropped/late frame - visually
    identical to the chunk having not been there the frame before. Since
    chunk dicts (ground_chunks/water_chunks/obstacle_chunks) are fully
    known the moment a zone is built, every chunk's sprite - both the
    plain get_landmark_sprite and the feathered variant the renderer
    also draws for every chunk - can be warmed into _sprite_cache up
    front instead, so the render loop only ever hits a cache HIT.

    Call this once per zone, right when ZoneManager switches
    current_zone to it (both the initial zone and every
    transition_to_zone) - not every frame, this does real image scaling
    work.
    """
    drop_other_zones_chunks(tilemap)
    ground = getattr(tilemap, "ground_chunks", [])
    for chunks in (ground,
                   getattr(tilemap, "water_chunks", []),
                   getattr(tilemap, "obstacle_chunks", [])):
        for chunk in chunks:
            px_w = chunk["width_tiles"] * tile_size
            px_h = chunk["height_tiles"] * tile_size
            _warm_ground(chunk["sprite_key"], px_w, px_h)
            # only what the renderer draws (ui/tilemap_renderer.py _draw_chunk_layer): a painted map's chunks are "exact" and never get
            # the feathered pass, nor do water and rock, and the rest are drawn oversized by the feather. Until 25 Dec 2026 this made a feathered
            # copy of every chunk at a size that nothing ever asked for, a third of a zone change and of its memory
            if chunks is ground and not chunk.get("exact") and chunk.get("only") is None:
                get_feathered_chunk_sprite(chunk["sprite_key"], px_w + 2 * feather_px, px_h + 2 * feather_px, feather_px=feather_px)


def _warm_ground(path, w, h):
    """One piece of painted ground, held once. It's drawn at the size that it's painted, so the scaled copy would be the
    same picture again; and ground with no see-through in it is kept as a solid picture, which draws several times faster."""
    key = (path, w, h)
    if key in _sprite_cache:
        return
    known = path in _sheet_cache
    if known or not isinstance(path, str) or path.endswith("#mirror") or not os.path.isfile(path):
        get_landmark_sprite(path, w, h)
        return
    try:
        surf = pygame.image.load(path)
        solid = not surf.get_masks()[3] and surf.get_colorkey() is None
        if pygame.display.get_surface() is not None:
            surf = surf.convert() if solid else surf.convert_alpha()
        if surf.get_size() != (w, h):
            surf = pygame.transform.smoothscale(surf, (w, h))
    except (pygame.error, ValueError):
        surf = None
    _sprite_cache[key] = surf


def drop_other_zones_chunks(tilemap):
    """Forget every OTHER zone's ground chunks. Returns how many cache entries were dropped.

    A zone's ground is a few dozen large images, each cached three times (the sheet, the scaled
    copy, the feathered copy) and never released. Measured 13 Nov 2026 by teleporting town to
    town: 200-400 MB per zone visited, 2.1 GB at the first town and 4 GB by the ninth, and the
    process was killed before the twentieth. A long session on foot did the same thing more
    slowly. Chunks belong to exactly one zone, so the ones for the zone just left can go; props,
    NPCs and icons are shared between zones and stay cached.
    """
    keep = set()
    for name in ("ground_chunks", "water_chunks", "obstacle_chunks"):
        keep.update(chunk["sprite_key"] for chunk in getattr(tilemap, name, []) or [])

    def is_stale_chunk(path):
        # "/baked" and not "/baked/": most zones since November bake into baked_<name>/ folders (Mulgore's
        # baked_quillboar_ground, the sky's baked_anchorfields...), which the old test never matched, so half the
        # game's ground was kept forever and a session grew 100-450 MB per zone visited (re-measured 4 Dec 2026)
        return isinstance(path, str) and "/baked" in path.replace("\\", "/") and path not in keep

    dropped = 0
    for key in [k for k in _sprite_cache
                if any(is_stale_chunk(part) for part in (k if isinstance(k, tuple) else (k,)))]:
        del _sprite_cache[key]
        dropped += 1
    for key in [k for k in _sheet_cache if is_stale_chunk(k)]:
        del _sheet_cache[key]
        dropped += 1
    return dropped


def clear_cache():
    """Drop all cached sheets/sprites. Useful for hot-reloading art during
    development without restarting the game."""
    _sheet_cache.clear()
    _sprite_cache.clear()


def cache_stats():
    """Debug helper: how many sheets/sprites are currently cached."""
    return {
        "sheets_loaded": sum(1 for v in _sheet_cache.values() if v is not None),
        "sheets_failed": sum(1 for v in _sheet_cache.values() if v is None),
        "sprites_cached": sum(1 for v in _sprite_cache.values() if v is not None),
        "sprites_failed": sum(1 for v in _sprite_cache.values() if v is None),
    }


#: How tall a creature stands on a dungeon floor, in tiles. A boss is unmistakable at a glance -
#: Kyle, 2026-09-09: "boss sprites in dungeon need to be way bigger" - and trash is a little over
#: a tile so a pull of four reads as four bodies rather than a wall.
#: the storm giants, who stand 2 to 3 times your height wherever they're met (Kyle, 27 Dec 2026); you're 2.4 tiles
GIANT_TILES = {**{f"th_{n}": 5.4 for n in ("brewer", "cook", "smith", "shipwright", "skald", "fisherman", "seer", "healer", "shieldmaiden", "herder", "hunter", "farmer", "miner", "carver", "gatherer", "flenser")},
               **{f"th_{n}": 6.4 for n in ("captain", "gate_guard", "berserker", "drummer", "chain_warden", "thunder_striker", "sand_statue")}, **{f"th_{n}": 7.2 for n in ("jarl", "high_keeper")},
               **{f"th_boss_{n}": 7.4 for n in ("barrow_king", "chain_master", "first_duelist", "forge_mother", "green_huntsman", "high_king", "statue", "storm_queen", "chisel", "heart")}}
CREATURE_TILES = {"trash": 1.7, "boss": 4.0, "elite": 2.6}   # elite: a raid's elites (raid_elite in creatures.json)


def get_creature_sprite(name, template=None, tile_size=48, boss=False, elite=False):
    """Scaled creature sprite for a dungeon floor, or None if the art is missing.

    Resolution lives in creature_sprites.sprite_file (name, then title, then family, then stat
    template), so this only turns the resulting id into a Surface. Scaled by HEIGHT in tiles so a
    long low crawler and a tall skeleton both stand the right size rather than both being squeezed
    into a square.
    """
    from creature_sprites import sprite_file, sprite_path
    kind = "boss" if boss else ("elite" if elite else "trash")
    sid = sprite_file(name, template)
    cache_key = ("creature", sid, kind, tile_size)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]
    result = None
    try:
        raw = _load_sheet(str(sprite_path(sid)))
        if raw is not None and raw.get_height():
            k = max(CREATURE_TILES[kind], GIANT_TILES.get(sid, 0)) * tile_size / raw.get_height()
            result = pygame.transform.smoothscale(
                raw, (max(1, round(raw.get_width() * k)), max(1, round(raw.get_height() * k))))
    except Exception:
        result = None
    _sprite_cache[cache_key] = result
    return result


def get_creature_sprite_by_id(sprite_id, tile_size=48, tiles=1.6):
    """A creature picture by its file id (assets/creatures/<id>.png), scaled to `tiles` tall.
    For sellers who are not people (world/secrets.py)."""
    cache_key = ("creature_id", sprite_id, tile_size, tiles)
    if cache_key in _sprite_cache:
        return _sprite_cache[cache_key]
    result = None
    try:
        from creature_sprites import sprite_path
        path = sprite_path(sprite_id)
        if not path.exists():
            path = sprite_path(f"{sprite_id}_1")       # a family name stands for its first variant
        raw = _load_sheet(str(path))
        if raw is not None and raw.get_height():
            k = tiles * tile_size / raw.get_height()
            result = pygame.transform.smoothscale(
                raw, (max(1, round(raw.get_width() * k)), max(1, round(raw.get_height() * k))))
    except Exception:
        result = None
    _sprite_cache[cache_key] = result
    return result
