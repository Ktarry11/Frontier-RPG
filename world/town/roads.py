"""Roads in your town (Kyle, 12 Dec 2026: "we can do roads... drag and extend? Dirt, brick, etc." and "For roads we
need to ensure they're not 1x1 tiles or they look hard on the eyes").

PAINTED, NOT PLACED. A road isn't a row of tile pieces. You drag the road tool across your land with a brush BRUSH
tiles wide (2 to 4, never 1), and the tiles it covers are marked with that surface in TownState.roads. When the town's
map is built, every ground chunk with road in it is repainted (bake_chunk): the surface's seamless texture is sampled
continuously in world pixels, so the pattern runs unbroken from tile to tile and chunk to chunk, and it's laid over
the ground through a soft mask with a slightly ragged, noisy edge and a faint darkened rim. The result reads as one
continuous road, not as squares. Painted chunks are kept in CACHE under a name made from what's in them, so only
chunks that change are repainted.

SURFACES. Each has a seamless texture and a cost per tile in town goods (SURFACES). Dirt and red earth are free;
stone surfaces cost Stone. Taking a road up gives the goods back. The RD1 sheet
(claude/town_buildings_tb2_tb4_prompts.md) adds brick, boardwalk, gravel, sand, snow, terracotta, elven and seam-glass;
each of those shows up in the tool once its texture is on disk.

Roads go only on open land. Buildings can stand on them; they're ground, and walkable like any open land.
"""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / "data" / "saves" / "town_cache"
VERSION = 13
TILE = 32
#: brush widths the tool offers, in tiles
BRUSHES = (2, 3, 4)
NEW_ART = "assets/tiles/frontier_town/roads/"
#: sheets still to be drawn; the QA lets these be missing until they are
RD2_PENDING = set()

#: id: (name, texture, repeat in pixels on the map, cost per tile)
SURFACES = {
    "dirt": ("Dirt track", "assets/tiles/aspen/materials/asp_dirt_path.png", 192, {}),
    "red_earth": ("Red earth", "assets/tiles/orgrimmar_city/materials/org_plaza.png", 192, {}),
    "cobble": ("Cobbles", "assets/tiles/silverpine/materials/sp_old_cobble.png", 160, {"town_stone": 1}),
    "mossy_cobble": ("Mossy cobbles", "assets/tiles/hillsbrad/materials/hb_cobble.png", 160, {"town_stone": 1}),
    "flagstone": ("Flagstones", "assets/tiles/hillsbrad/materials/hb_flagstone.png", 192, {"town_stone": 2}),
    # RD1 (not drawn yet): each is offered once its file exists
    "brick": ("Red brick", NEW_ART + "road_brick.png", 192, {"town_stone": 2}),
    "boardwalk": ("Boardwalk", NEW_ART + "road_boardwalk.png", 192, {"town_timber": 2}),
    "gravel": ("Gravel", NEW_ART + "road_gravel.png", 192, {"town_stone": 1}),
    "sand": ("Packed sand", NEW_ART + "road_sand.png", 192, {}),
    "snow": ("Packed snow", NEW_ART + "road_snow.png", 192, {}),
    "terracotta": ("Terracotta", NEW_ART + "road_terracotta.png", 192, {"town_stone": 2}),
    "elven": ("Elven paving", NEW_ART + "road_elven.png", 192, {"town_stone": 3}),
    "seamglass": ("Seam-glass", NEW_ART + "road_seamglass.png", 192, {"town_stone": 3}),
    # RD2 (Kyle, 12 Dec 2026: sixteen more)
    "basalt": ("Basalt cobbles", NEW_ART + "road_basalt.png", 192, {"town_stone": 2}),
    "limestone": ("Limestone setts", NEW_ART + "road_limestone.png", 192, {"town_stone": 2}),
    "mud": ("Mud and straw", NEW_ART + "road_mud.png", 192, {}),
    "corduroy": ("Log road", NEW_ART + "road_corduroy.png", 192, {"town_timber": 2}),
    "shell": ("Crushed shell", NEW_ART + "road_shell.png", 192, {}),
    "sandstone": ("Sandstone slabs", NEW_ART + "road_sandstone.png", 192, {"town_stone": 2}),
    "pine": ("Pine-needle path", NEW_ART + "road_pine.png", 192, {}),
    "autumn": ("Leafy path", NEW_ART + "road_autumn.png", 192, {}),
    "reed": ("Woven reed", NEW_ART + "road_reed.png", 192, {"town_cloth": 1}),
    "ash": ("Black ash gravel", NEW_ART + "road_ash.png", 192, {"town_stone": 1}),
    "glowmoss": ("Glowmoss path", NEW_ART + "road_glowmoss.png", 192, {}),
    "moonstone": ("Moonstone pavers", NEW_ART + "road_moonstone.png", 192, {"town_stone": 3}),
    "orcish": ("Orcish planks", NEW_ART + "road_orcish.png", 192, {"town_timber": 2, "town_iron": 1}),
    "frostslate": ("Frost slate", NEW_ART + "road_frostslate.png", 192, {"town_stone": 2}),
    "mosaic": ("Mosaic tiles", NEW_ART + "road_mosaic.png", 192, {"town_stone": 3}),
    "overgrown": ("Overgrown cobbles", NEW_ART + "road_overgrown.png", 192, {"town_stone": 1}),
    # TERRAFORMING (Kyle, 12 Dec 2026: "We should be able to do some minor terraforming. Like water."): dig a pond or
    # a stream with the same brush. It's free, it can't be walked on or built on, and taking it "up" fills it back in.
    "water": ("Water (a pond or a stream)", "assets/tiles/silverpine/materials/sp_river_deep.png", 256, {}),
}
#: GROUND COVERS (Kyle, 12 Dec 2026: "flowers and alternative ground could work?"): painted with the same brush,
#: free, walkable and built on like any ground. They blend in with soft, irregular edges and no worn rim, sit under
#: any road, and a road painted across one simply replaces it there.
COVERS = {
    "c_wildflowers": ("Wildflower meadow", "assets/tiles/aspen/materials/asp_wildflower.png"),
    "c_violets": ("Violet meadow", "assets/tiles/moonglade/ground/mg_wildflowers.png"),
    "c_heather": ("Lavender heather", "assets/tiles/sky/ground/sk_heather.png"),
    "c_buttercups": ("Buttercups", "assets/tiles/sky/ground/sk_gold_flowers.png"),
    "c_bluebells": ("Bluebells", "assets/tiles/sky/ground/sk_skyflower_meadow.png"),
    "c_daisies": ("Daisies", "assets/tiles/sky/ground/sk_blossom_grass.png"),
    "c_white_clover": ("White clover", "assets/tiles/sky/ground/sk_clover.png"),
    "c_starflowers": ("Starflowers", "assets/tiles/moonglade/ground/mg_star_flowers.png"),
    "c_violet_carpet": ("Violet carpet", "assets/tiles/moonglade/ground/mg_petal_carpet.png"),
    "c_clover": ("Clover", "assets/tiles/moonglade/ground/mg_clover.png"),
    "c_moss": ("Moss", "assets/tiles/moonglade/ground/mg_moss.png"),
    "c_summer_grass": ("Summer grass", "assets/tiles/aspen/materials/asp_grass_summer.png"),
    "c_dry_grass": ("Dry highland grass", "assets/tiles/silverpine/materials/sp_highland_meadow.png"),
    "c_leaves": ("Fallen leaves", "assets/tiles/frontier_town/ground/ft_autumn_leaves.png"),
    "c_forest_floor": ("Forest floor", "assets/tiles/frontier_town/ground/ft_peat_moss.png"),
    "c_snow": ("Snow", "assets/tiles/frontier_town/ground/ft_snow_powder.png"),
}
#: MF1 (Kyle, 12 Dec 2026: "another variety of 16 absolutely stunning meadows and flowers"): each shows up in the
#: Ground tab once its texture is in (claude/town_meadows_mf1_prompt.md, tools/slice_town_roads.py mf1)
MF1 = {
    "c_poppies": "Poppy field", "c_lupines": "Lupines", "c_cornflowers": "Cornflowers and poppies",
    "c_forget_me_nots": "Forget-me-nots", "c_tulips": "Tulip bed", "c_pansies": "Pansies",
    "c_dandelions": "Dandelion meadow", "c_fireweed": "Fireweed", "c_blossom_petals": "Fallen blossom",
    "c_marigolds": "Marigolds", "c_wild_roses": "Wild roses", "c_edelweiss": "Alpine edelweiss",
    "c_moonflowers": "Moonflowers", "c_frost_flowers": "Frost flowers", "c_desert_bloom": "Desert bloom",
    "c_crocus": "Autumn crocus",
}
for _k, _n in MF1.items():
    COVERS[_k] = (_n, NEW_ART + "cover_" + _k[2:] + ".png")
for _k, (_n, _p) in COVERS.items():
    SURFACES[_k] = (_n, _p, 192, {})
#: covers still waiting on their sheet; the QA lets these be missing until they come
MF1_PENDING = {k for k in MF1 if not (ROOT / COVERS[k][1]).exists()}

#: FANTASY MEADOWS (Kyle, 12 Dec 2026: "I wanted fantasy ones that can be unlocked"), sheet MF2. Each is a ground
#: cover like the rest, earned by how the town's doing: (name, what earns it, the line the Ground tab shows while
#: it's locked). Once earned it stays earned (TownState.covers_earned), even if a settler moves out.
FANTASY = {
    "f_starlily": ("Azure starlilies", ("rank", 3), "Reach Steading (town rank 3)."),
    "f_twilight_lily": ("Twilight lilies", ("seasons", 1), "See your first season's festival."),
    "f_flame_lily": ("Flame lilies", ("raids", 1), "Beat back your first raid."),
    "f_glowcap": ("Glowcap meadow", ("settlers", 4), "Have four settlers living in town."),
    "f_sunfire_lily": ("Sunfire lilies", ("rank", 4), "Reach Hamlet (town rank 4)."),
    "f_pearl_lily": ("Pearl lilies", ("envoys", 2), "Welcome envoys from two factions."),
    "f_moonbell": ("Moonbells", ("settlers", 8), "Have eight settlers living in town."),
    "f_starlight_lily": ("Starlight lilies", ("rank", 5), "Reach Village (town rank 5)."),
    "f_bloodrose": ("Bloodroses", ("raids", 3), "Beat back three raids."),
    "f_fey_plume": ("Fey plumes", ("sworn", 1), "Have a settler you're Sworn with."),
    "f_arcane_wisp": ("Arcane wisps", ("envoys", 5), "Welcome envoys from five factions."),
    "f_storm_iris": ("Storm irises", ("rank", 6), "Reach Town (town rank 6)."),
    "f_silverfrost_lily": ("Silverfrost lilies", ("seasons", 4), "See a whole year of festivals."),
    "f_emberbud": ("Emberbuds", ("rank", 7), "Reach Market Town (town rank 7)."),
    "f_duskheart": ("Duskheart blooms", ("raids", 10), "Beat back ten raids."),
    "f_sky_lotus": ("Sky lotus", ("rank", 8), "Reach Borough (town rank 8)."),
}
for _k, (_n, _w, _h) in FANTASY.items():
    COVERS[_k] = (_n, NEW_ART + "cover_" + _k[2:] + ".png")
    SURFACES[_k] = (_n, COVERS[_k][1], 192, {})


def _progress(what, t):
    if what == "rank":
        from world.town.rank import rank
        return rank(t)
    if what == "raids":
        return int(getattr(t, "raids_won", 0) or 0)
    if what == "seasons":
        return int(getattr(t, "seasons_seen", 0) or 0)
    if what == "envoys":
        return len(getattr(t, "envoys_seen", None) or [])
    if what == "settlers":
        return len(t.settlers)
    if what == "sworn":
        from world.town.settlers import SWORN
        from world.bond_manager import get_bond_manager
        bm = get_bond_manager()
        return sum(1 for r in t.settlers if bm.get(r) is not None and bm.get(r).stage >= SWORN)
    return 0


def earned(surface, state=None):
    """Whether a surface can be painted: everything but the fantasy meadows always can, and those once earned."""
    if surface not in FANTASY:
        return True
    from world.town.state import get_town
    t = state or get_town()
    if surface in (getattr(t, "covers_earned", None) or []):
        return True
    what, need = FANTASY[surface][1]
    return bool(t.founded) and _progress(what, t) >= need


def newly_earned(state=None):
    """Record the fantasy meadows earned since the last market day and return a news line for them, or None."""
    from world.town.state import get_town
    t = state or get_town()
    if getattr(t, "covers_earned", None) is None:
        t.covers_earned = []
    new = [k for k in FANTASY if k not in t.covers_earned and earned(k, t)]
    if not new:
        return None
    t.covers_earned += new
    names = [FANTASY[k][0] for k in new]
    said = names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]
    return f"New ground to paint in build mode: {said}. You'll find {'it' if len(new) == 1 else 'them'} under Ground."

#: painted like a road but not one (world/town/roads.py bake_chunk; town_map marks it unwalkable)
WATER = "water"
#: what a pond is drawn with: shallows near the bank, deep water in the middle, and a muddy bank
SHALLOW = ("assets/tiles/hillsbrad/materials/hb_river_shallow.png", 256)
BANK = ("assets/tiles/ashenvale/materials/av_lake_mud.png", 192)
#: how far past its own edge a ground chunk looks for road and water, so blurred edges meet without a seam
PAD_TILES = 4


def available(state=None, locked=False):
    """Surface ids whose texture is on disk, in SURFACES order. Fantasy meadows not yet earned are left out, unless
    locked is set (the Ground tab shows them dimmed, with what earns them)."""
    return [k for k, v in SURFACES.items() if (ROOT / v[1]).exists() and (locked or earned(k, state))]


def key(wx, wy):
    return f"{int(wx)},{int(wy)}"


def unkey(k):
    x, y = k.split(",")
    return int(x), int(y)


def brush(wx, wy, width):
    """The world tiles a brush of `width` covers, centred on (wx, wy): a rounded square, so strokes have soft ends."""
    width = max(BRUSHES[0], int(width))
    lo = -(width // 2)
    out = set()
    for dy in range(lo, lo + width):
        for dx in range(lo, lo + width):
            if width >= 4 and dx in (lo, lo + width - 1) and dy in (lo, lo + width - 1):
                continue                    # round off a wide brush's corners
            out.add((wx + dx, wy + dy))
    return out


def stroke(a, b, width):
    """Every tile a brush covers dragged in a straight line from a to b (world tiles)."""
    (x0, y0), (x1, y1) = a, b
    n = max(abs(x1 - x0), abs(y1 - y0), 1)
    out = set()
    for i in range(n + 1):
        out |= brush(round(x0 + (x1 - x0) * i / n), round(y0 + (y1 - y0) * i / n), width)
    return out


def changes(state, tiles, surface):
    """{key: new surface or None} for laying `surface` (None to take up) on these tiles: open land only, and only the
    tiles it actually changes."""
    out = {}
    blocked = _keep_dry(state) if surface == WATER else set()
    for (wx, wy) in tiles:
        if not state.is_open(wx, wy) or (wx, wy) in blocked:
            continue
        k = key(wx, wy)
        if surface not in (None, WATER) and state.roads.get(k) == WATER:
            continue                   # a road stops at the water's edge: fill the water in first
        if state.roads.get(k) != surface:
            if surface is None and k not in state.roads:
                continue
            out[k] = surface
    return out


def is_water(state, wx, wy):
    return state.roads.get(key(wx, wy)) == WATER


def _keep_dry(state):
    """World tiles water can't go: under anything solid you've built, on a doorstep, and in front of your waystone."""
    from world.town.build import occupied, _reserved
    from world.town.town_map import to_world
    from world.town import settlers as S
    out = {to_world(*m) for m in occupied(state)} | {to_world(*m) for m in _reserved(state)}
    out |= set(S.doors(state))
    from world.town.town_map import base_tiles
    out |= {(r["x"], r["y"] + 1) for r in state.placed if base_tiles(r)}     # no door opens onto water
    return out


def cost(state, change):
    """(goods to pay, goods to give back) for a set of changes."""
    pay, back = {}, {}
    for k, new in change.items():
        old = state.roads.get(k)
        for g, n in (SURFACES.get(new, (0, 0, 0, {}))[3] if new else {}).items():
            pay[g] = pay.get(g, 0) + n
        for g, n in (SURFACES.get(old, (0, 0, 0, {}))[3] if old else {}).items():
            back[g] = back.get(g, 0) + n
    for g in list(pay):                  # swapping one stone road for another only charges the difference
        both = min(pay[g], back.get(g, 0))
        pay[g] -= both
        if g in back:
            back[g] -= both
    return {g: n for g, n in pay.items() if n}, {g: n for g, n in back.items() if n}


def apply(state, change, wallet=None):
    """Make the changes, paying for them. Returns None, or why it can't (nothing is changed then)."""
    if not change:
        return "nothing to change there"
    pay, back = cost(state, change)
    if wallet is not None and pay:
        short = wallet.short(0, pay)
        if short:
            return f"that needs {short} more"
        wallet.pay(goods=pay)
    if wallet is not None and back:
        wallet.give(back)
    for k, new in change.items():
        if new is None:
            state.roads.pop(k, None)
        else:
            state.roads[k] = new
    return None


# ---------------------------------------------------------------------------------------------------- painting
_TEX = {}
_NOISE = None


def _texture(surface):
    import numpy as np
    from PIL import Image
    if surface not in _TEX:
        _name, path, size, _c = SURFACES[surface]
        with Image.open(ROOT / path) as im:
            h = max(1, round(size * im.height / im.width))        # keep the picture's shape (RD1 cells are tall)
            _TEX[surface] = np.asarray(im.convert("RGB").resize((size, h), Image.LANCZOS), dtype=np.float32)
    return _TEX[surface]


def _noise():
    """A seamless 256 px field of soft noise, the same everywhere, for ragged edges. It wraps cleanly (built from a
    tiled 3 x 3 field and cut from the middle), so stretching it for slow wobbles never leaves a straight seam."""
    global _NOISE
    if _NOISE is None:
        import numpy as np
        from PIL import Image
        rng = np.random.default_rng(7)

        def wrapped(cells):
            n = rng.random((cells, cells)).astype(np.float32)
            big = Image.fromarray((np.tile(n, (3, 3)) * 255).astype("uint8")).resize((768, 768), Image.BICUBIC)
            return np.asarray(big, np.float32)[256:512, 256:512]
        _NOISE = (wrapped(32) * 0.7 + wrapped(64) * 0.3) / 255.0 - 0.5
    return _NOISE


def _weight(state, x, y, surface):
    """How solid the road is at a tile: full along its length, fading over its last three tiles at a dead end, so a
    road tapers out instead of stopping square (Kyle, 12 Dec 2026)."""
    def run(dx, dy):
        n = 0
        for i in range(1, 4):
            if state.roads.get(key(x + dx * i, y + dy * i)) is None:     # any road carries on
                break
            n += 1
        return n
    if surface == WATER or surface in COVERS:
        return 255                       # a pond or a meadow doesn't taper like a road's end
    axes = [(run(1, 0), run(-1, 0)), (run(0, 1), run(0, -1))]
    a, b = max(axes, key=lambda p: p[0] + p[1])      # the way the road runs
    return int(255 * (0.3 + 0.7 * min(a, b) / 3))


def chunk_roads(state, wx0, wy0, size, pad=2):
    """{(wx, wy): surface} of road in a square of `size` world tiles from (wx0, wy0), plus `pad` tiles round it."""
    out = {}
    for k, s in state.roads.items():
        x, y = unkey(k)
        if wx0 - pad <= x < wx0 + size + pad and wy0 - pad <= y < wy0 + size + pad:
            out[(x, y)] = s
    return out


def bake_chunk(ground_path, state, wx0, wy0, size):
    """The ground chunk at world tile (wx0, wy0), `size` tiles square, with its roads painted on, as a cached file
    path; or None if there's no road on it."""
    near = chunk_roads(state, wx0, wy0, size, pad=PAD_TILES)
    inside = [p for p in near if wx0 <= p[0] < wx0 + size and wy0 <= p[1] < wy0 + size]
    # a pond's bank and wobble reach a little past its own tiles, so a chunk near water is painted too
    if not inside and not any(v == WATER or v in COVERS for v in near.values()):
        return None
    sig = hashlib.sha1(repr((VERSION, str(ground_path), wx0, wy0, size, sorted(near.items()))).encode()).hexdigest()
    out = CACHE / f"road_{sig[:20]}.webp"
    if out.exists():
        return str(out)
    import numpy as np
    from PIL import Image, ImageDraw, ImageFilter
    px = size * TILE
    with Image.open(ground_path) as g:
        ground = np.asarray(g.convert("RGB").resize((px, px)), dtype=np.float32)
    ys = (np.arange(px) + wy0 * TILE)[:, None]
    xs = (np.arange(px) + wx0 * TILE)[None, :]
    noise = _noise()[ys % 256, xs % 256]
    result = ground.copy()
    rim_total = np.zeros((px, px), np.float32)
    pad = PAD_TILES * TILE
    order = lambda s_: (0 if s_ in COVERS else 2 if s_ == WATER else 1, s_)      # noqa: E731
    for surface in sorted(set(near.values()), key=order):
        # the mask: every tile of this surface, a little fattened, blurred, then given a ragged noisy edge
        m = Image.new("L", (px + 2 * pad, px + 2 * pad), 0)
        d = ImageDraw.Draw(m)
        for (x, y), s in near.items():
            if s != surface:
                continue
            sx, sy = (x - wx0) * TILE + pad, (y - wy0) * TILE + pad
            d.rectangle([sx - 3, sy - 3, sx + TILE + 2, sy + TILE + 2], fill=_weight(state, x, y, surface))
        raw = m
        m = m.filter(ImageFilter.GaussianBlur(10)).crop((pad, pad, pad + px, pad + px))
        a = np.asarray(m, np.float32) / 255.0
        if surface in COVERS:
            # a cover blends into the ground: a wider, softer, more irregular edge, and no worn rim
            soft = np.asarray(raw.filter(ImageFilter.GaussianBlur(16)).crop((pad, pad, pad + px, pad + px)),
                              np.float32) / 255.0
            big = _noise()[(ys // 2) % 256, (xs // 2) % 256]
            a = np.clip((soft - 0.45 + big * 1.1 + noise * 0.5) * 2.0 + 0.5, 0.0, 1.0) * (soft > 0.02)
            tex = _texture(surface)
            t = tex[ys % tex.shape[0], xs % tex.shape[1]]
            result = result * (1.0 - a[..., None]) + t * a[..., None]
            continue
        a = np.clip((a - 0.45 + noise * 0.9) * 2.4 + 0.5, 0.0, 1.0)
        tex = _texture(surface)
        t = tex[ys % tex.shape[0], xs % tex.shape[1]]
        if surface == WATER:
            result = _water(result, raw, pad, px, ys, xs, np, ImageFilter)
            continue
        rim_total = np.maximum(rim_total, a * (1.0 - a) * 4.0)
        result = result * (1.0 - a[..., None]) + t * a[..., None]
    result *= (1.0 - 0.16 * rim_total)[..., None]              # a faint worn rim where road meets ground
    CACHE.mkdir(parents=True, exist_ok=True)
    Image.fromarray(np.clip(result, 0, 255).astype("uint8")).save(out, "WEBP", quality=90)
    return str(out)


def _tex_of(path, size):
    import numpy as np
    from PIL import Image
    k = ("_raw", path, size)
    if k not in _TEX:
        with Image.open(ROOT / path) as im:
            _TEX[k] = np.asarray(im.convert("RGB").resize((size, size), Image.LANCZOS), dtype=np.float32)
    return _TEX[k]


def _water(result, raw, pad, px, ys, xs, np, ImageFilter):
    """Paint a pond: a muddy bank a little way out from the water, shallows round its edge and deep water only in the
    middle, with a wobbling natural shoreline and a soft dark line where water meets bank."""
    big = _noise()[(ys // 3) % 256, (xs // 3) % 256]                       # slow wobble: bays and points
    noise2 = _noise()[(ys * 2 + 97) % 256, (xs * 2 + 31) % 256]            # fine ragged detail
    noise = big
    box = (pad, pad, pad + px, pad + px)          # blurred before it's cut to the chunk, so chunks meet without seams
    base = np.asarray(raw.filter(ImageFilter.GaussianBlur(10)).crop(box), np.float32) / 255.0
    wide = np.asarray(raw.filter(ImageFilter.GaussianBlur(20)).crop(box), np.float32) / 255.0
    deep_m = np.asarray(raw.filter(ImageFilter.GaussianBlur(30)).crop(box), np.float32) / 255.0
    # the shoreline wobbles with two scales of noise, so it never follows the tiles it was painted on
    # the wobble only works near the water's edge (it moves the shore, it never makes puddles in the grass)
    near_edge = np.clip(wide * 2.5, 0.0, 1.0)
    water = np.clip((base - 0.5 + (big * 1.3 + noise2 * 0.35) * near_edge) * 3.2 + 0.5, 0.0, 1.0) * (wide > 0.02)
    bank = np.clip((wide - 0.22 + big * 0.7 * near_edge) * 3.0 + 0.5, 0.0, 1.0) * (wide > 0.01)
    depth = np.clip((deep_m - 0.62) * 2.6, 0.0, 0.85)
    b = _tex_of(*BANK)
    sh = _tex_of(*SHALLOW)
    d = _texture(WATER)
    tb = b[ys % b.shape[0], xs % b.shape[1]]
    ts = sh[ys % sh.shape[0], xs % sh.shape[1]]
    td = d[ys % d.shape[0], xs % d.shape[1]]
    out = result * (1.0 - 0.85 * bank[..., None]) + tb * (0.85 * bank[..., None])
    wet = ts * (1.0 - depth[..., None]) + td * depth[..., None]
    out = out * (1.0 - water[..., None]) + wet * water[..., None]
    edge = water * (1.0 - water) * 4.0                                     # a dark wet line at the waterline
    return out * (1.0 - 0.3 * edge)[..., None]


#: one-click road upgrades as the town grows (Kyle, 12 Dec 2026: "roads that... upgrade as you rank up (dirt -> gravel
#: -> cobble)"; it's your call when, so it's a button on the Town panel, never automatic): from, to, the rank it opens
UPGRADES = [("dirt", "gravel", 3), ("dirt", "cobble", 5), ("gravel", "cobble", 5), ("cobble", "flagstone", 7)]


def upgrades(state):
    """[(from, to, change, cost)] the town can do now: surfaces on disk, rank reached, and some road to change."""
    from world.town.rank import rank
    r = rank(state)
    have = set(available())
    out = []
    for a, b, need in UPGRADES:
        if r < need or b not in have:
            continue
        change = {k: b for k, v in state.roads.items() if v == a}
        if change:
            out.append((a, b, change, cost(state, change)[0]))
    return out
