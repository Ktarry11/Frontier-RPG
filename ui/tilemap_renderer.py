"""
Tilemap visualizer. Renders zones as textured grids (falling back to flat
colors where no texture is mapped) with camera follow.
"""
import math
import os
import pygame
from world.tiles import get_tile_color
from world.tile_textures import TILE_SIZE, get_biome_for_zone, get_texture_entry, get_subzone_biome
from ui.sprite_loader import (get_walk_sprite, walk_frame_count, get_tile_sprite, get_tile_sprite_smooth, get_landmark_sprite,
                             get_feathered_chunk_sprite, get_npc_sprite, get_mount_sprite,
                             get_creature_sprite)
from world.race_registry import sprite_base_path
from world.chest_looks import chest_look, chest_sprite, is_boss_chest
from world.gathering_manager import MATERIAL_TYPE_FOLDERS
from boss_icons import get_boss_icon_path
from world.tiles import WATER_BASE_TILES

def _secret_door(zone_name, x, y):
    from world.mythic import door_run
    from world.secrets import get_secrets
    return get_secrets().is_door(zone_name, x, y) or door_run(zone_name, x, y) is not None      # a mythic wing's glows only when it's open



def _landmark_key(lm):
    """A landmark's sprite, or its "after" sprite once its quest is turned in: Mulgore's world changes (Kyle, 30 Nov
    2026, the one exception to "no quest-driven world changes"), e.g. Hakan's war totem cleansed. A landmark carries
    {"after_quest": quest_id, "after_sprite": path}. A landmark that changes more than once carries "later":
    [[quest_id, path], ...] too, checked last first (Act 6: Velanthe's door, lit, then burning with Bael'dun's heart)."""
    if lm.get("mythic"):                      # a mythic wing's door: shut, or open on a mythic run (world/mythic.py)
        from world.mythic import active
        return lm["open_sprite"] if active() else lm["sprite_key"]
    for q, spr in reversed(lm.get("later") or ()):
        try:
            from world.quest_manager import get_quest_manager
            quest = get_quest_manager().quests.get(q)
            if quest is not None and quest.ever_done:
                return spr
        except Exception:
            pass
    q = lm.get("after_quest")
    if q:
        try:
            from world.quest_manager import get_quest_manager
            quest = get_quest_manager().quests.get(q)
            if quest is not None and quest.ever_done:
                return lm.get("after_sprite") or lm["sprite_key"]
        except Exception:
            pass
    return lm["sprite_key"]


def _recruit_pos(recruit):
    """Where a recruit stands now: their spot, their home, or their doorstep in your town (world/town/settlers.py)."""
    try:
        from world.recruit_manager import get_recruit_manager
        loc = get_recruit_manager().current_location(recruit)
        if loc:
            return loc[1], loc[2]
    except Exception:          # noqa: BLE001
        pass
    return recruit.x, recruit.y

#: layer tiles that never draw anything themselves (render_tilemap's loop says why, one by one), and the rock its chunks paint
_MARKERS = {"landmark", "npc", "chest", "boss_marker", "gathering_node", "water", "tropical_water", "tropical_shallow", "deep_water",
            "shallow_water", "link"}
_ROCK = {"cliff", "wall", "rock"}

#: how much bigger than a person some peoples stand
BIG_FOLK = {"ogre": 1.35, "kharad": 2.4}
#: the storm giants aren't all the one height. Kyle, 27 Dec 2026: "These guys should be bigger than us. 2-3x". By look, in world/race_registry.py's order: jarl brewer cook smith
#: shipwright skald captain fisherman seer healer gate_guard shieldmaiden berserker herder hunter farmer miner carver drummer gatherer flenser chain_warden high_keeper thunder_striker
KHARAD_TALL = (3.0, 2.3, 2.2, 2.6, 2.4, 2.3, 2.6, 2.3, 2.1, 2.1, 2.8, 2.6, 2.9, 2.2, 2.3, 2.3, 2.5, 2.2, 2.7, 2.1, 2.3, 2.9, 3.0, 2.9,
               2.0, 2.4, 2.2, 2.4, 2.2, 2.8, 2.2, 2.6, 2.2, 2.2, 2.3, 2.5, 2.4, 2.2, 2.3, 2.6, 2.2, 2.5, 2.6, 2.2, 2.6, 2.1, 2.4, 2.4)      # and SC4's, the ordinary ones


def tall_as(npc):
    """How many times your height somebody stands."""
    race = getattr(npc, "race", None)
    if race == "kharad":
        look = int(getattr(npc, "appearance_variant", 0) or 0)
        return KHARAD_TALL[look] if 0 <= look < len(KHARAD_TALL) else BIG_FOLK[race]
    return BIG_FOLK.get(race, 1.0)

class TilemapRenderer:
    """Renders tilemaps as textured (or flat-color fallback) grids with camera viewport."""

    def __init__(self, tile_size=TILE_SIZE):
        """Initialize renderer. tile_size = pixels per tile on screen.
        Defaults to world.tile_textures.TILE_SIZE (32) rather than a
        hardcoded literal, so the render scale has one source of truth -
        see tools/tile_mapping/NOTES.md "resolution decision" for why 32."""
        self.tile_size = tile_size
        # Character sprites (player/vendor/recruit/ambient NPC) render
        # larger than their footprint tile - the real Zelda/FF convention
        # Kyle asked for ("we look like ants"). This is now a HEIGHT
        # multiplier (get_npc_sprite's tile_height), not a width one -
        # source art sizes vary wildly across race packs (80x120 human,
        # 48x48 orc, 30x52 goblin), and anchoring by width let each
        # pack's own aspect ratio produce a wildly different on-screen
        # HEIGHT, which is what made the goblin pack render nearly 3
        # tiles tall while orc rendered under 2 (Kyle: "the goblin NPC
        # is fucking massive"). Anchoring by height instead means every
        # race stands the same height on screen - 1.6x was tuned by eye
        # off that fixed height, big enough to read as a real character,
        # not so big that two adjacent NPCs visually collide constantly.
        # 1.6x was the prior tuned baseline (see comment above - height-
        # anchored, big enough to read as a real character without
        # constant visual collision between adjacent NPCs). Kyle then
        # played it in-game and asked to "increase NPC and player size
        # by 1.5x if we can" - applied ON TOP of that baseline (1.6 * 1.5
        # = 2.4), not replacing it, since the ask came from looking at
        # the already-1.6x-scaled result and wanting it bigger still.
        self.npc_sprite_scale = 1.6 * 1.5
        # Per-tilemap biome cache so we don't recompute the zone->biome
        # lookup every single tile every single frame - keyed by the
        # tilemap object itself since a Tilemap's name/is_cave never
        # change after creation.
        self._biome_cache = {}
        # Boss portrait icons for the live overworld/cave view (not the
        # map screen, which has its own identical cache - see
        # ui/screens/map_screen.py's _get_boss_icon). Kept separate rather
        # than shared since the two screens are different Surface
        # consumers with different lifetimes; duplicating a small
        # in-memory image cache is cheap and avoids coupling them.
        self._boss_icon_cache = {}

    _ICON_SIZES = {}

    def _icon_size(self, path):
        """(width, height) of an icon file, read once."""
        size = self._ICON_SIZES.get(path)
        if size is None:
            try:
                size = pygame.image.load(path).get_size()
            except (pygame.error, FileNotFoundError, OSError):
                size = (32, 32)
            self._ICON_SIZES[path] = size
        return size

    def _biome_for(self, tilemap, x=None, y=None):
        """Resolve the biome for a tile. Checks a per-tile subzone override
        first (e.g. Field of Giants inside The Barrens) when x/y are given,
        falling back to the whole-map zone biome otherwise - same as before
        this was subzone-aware. The whole-map biome is still cached since
        it never changes; subzone lookups are cheap per-tile rect checks
        and not worth caching on top of that."""
        biome = self._biome_cache.get(id(tilemap))
        if biome is None:
            biome = get_biome_for_zone(tilemap.name, is_cave=getattr(tilemap, "is_cave", False))
            self._biome_cache[id(tilemap)] = biome
        if x is not None and y is not None:
            override = get_subzone_biome(tilemap, x, y)
            if override:
                return override
        return biome

    #: Overworld/dungeon boss marker size in tiles (it was 1.3, which read as a trash mob).
    BOSS_ICON_TILES = 4.0

    def _get_boss_icon(self, template, size):
        """Loaded-and-scaled boss portrait Surface for a creature template,
        cached by (template, size). Returns None if the file can't be
        loaded so the caller can fall back to a plain marker instead of
        crashing the whole map render. Mirrors
        ui/screens/map_screen.py's _get_boss_icon exactly - see that
        method's docstring for the full reasoning; kept as a separate
        cache here rather than shared, see the cache's own comment in
        __init__."""
        cache_key = (template, size)
        if cache_key in self._boss_icon_cache:
            return self._boss_icon_cache[cache_key]
        try:
            path = get_boss_icon_path(template)
            raw = pygame.image.load(str(path)).convert_alpha()
            icon = pygame.transform.smoothscale(raw, (size, size))
        except (pygame.error, FileNotFoundError):
            icon = None
        self._boss_icon_cache[cache_key] = icon
        return icon

    def _get_sprite_for_tile(self, tilemap, tile_id, x=None, y=None):
        """Look up the textured sprite for a tile_id in this tilemap's
        biome. Returns None if unmapped/unavailable - caller falls back
        to the flat-color rect exactly as before."""
        if not tile_id:
            return None
        biome = self._biome_for(tilemap, x, y)
        # x, y forwarded so get_texture_entry can deterministically pick
        # a variant when a tile_id maps to a LIST of textures rather than
        # one fixed texture (Kyle: "I don't want one uniform tile across
        # the board") - same tile position always renders the same
        # variant, no per-frame flicker.
        entry = get_texture_entry(biome, tile_id, x, y)
        if not entry:
            return None
        sheet_path, rect, smooth = entry
        if smooth:
            return get_tile_sprite_smooth(sheet_path, rect, self.tile_size)
        return get_tile_sprite(sheet_path, rect, self.tile_size)

    def _draw_quest_indicator(self, screen, indicator, sprite_x, sprite_top_y):
        """Draw the gold/grey !/? marker above an NPC's head. indicator
        is one of "gold_exclaim"/"grey_exclaim"/"gold_question"/
        "grey_question"/"green_exclaim" (flight master)/None (see
        QuestManager.get_indicator_for_npc for what each means) - None draws nothing.

        sprite_x/sprite_top_y are the NPC sprite's actual on-screen
        top-left (not the tile's), so the marker sits centered above
        wherever that NPC's real head is, whether the sprite is 32px or
        61px tall - using the tile position instead would put the marker
        at an inconsistent height across different sprite sizes.
        """
        if not indicator:
            return
        self.__dict__.setdefault("_marked", []).append((indicator, sprite_x, sprite_top_y))
        is_gold = indicator.startswith("gold")
        glyph = "!" if indicator.endswith("exclaim") else "?"
        # "green_exclaim" = flight master (see OverworldScreen / travel_manager); gold/grey are quest markers.
        color = (80, 220, 100) if indicator.startswith("green") else ((255, 215, 0) if is_gold else (140, 140, 140))
        if indicator.startswith("blue"):
            color = (90, 170, 255)          # a daily (world/callboard.py): blue, the way WoW marks them

        cx = sprite_x + self.tile_size // 2
        cy = sprite_top_y - 12
        pygame.draw.circle(screen, (20, 20, 20), (cx, cy), 9)
        pygame.draw.circle(screen, color, (cx, cy), 9, 2)
        kept = self.__dict__.setdefault("_marks", {})
        text_surf = kept.get((glyph, color))
        if text_surf is None:
            from ui import theme
            text_surf = kept[(glyph, color)] = pygame.font.Font(theme.FONT_REGULAR, 14).render(glyph, True, color)
        text_rect = text_surf.get_rect(center=(cx, cy))
        screen.blit(text_surf, text_rect)

    def _draw_chunk_layer(self, screen, camera, viewport_rect, chunks,
                           tile_left, tile_top, tile_right, tile_bottom, feather_px,
                           tilemap=None, only_base_tiles=None, only_collision_tiles=None):
        """Two-pass opaque+feathered draw for a list of chunk dicts
        (ground_chunks, water_chunks, or obstacle_chunks - same shape,
        same technique). Extracted from the original inline ground-chunk
        drawing code so water/obstacle chunks can reuse it exactly,
        rather than duplicating the two-pass logic. See render_tilemap's
        call site comment for why two passes (not one) are needed.

        only_base_tiles / only_collision_tiles: mutually exclusive
        clipping options - if given (a set of tile_ids), pass 1's opaque
        draw is CLIPPED per-tile to only tiles whose base_layer (or
        collision_layer) value is actually in that set. Real bug this
        fixes: a chunk's rectangle is always bigger than the true shape
        of what it represents (a round pond, an irregular mountain
        range) - an unclipped blit paints real water/mountain pixels
        onto tiles that were never actually water/mountain, and nothing
        downstream expected that leak (caught via a rendered screenshot:
        road art appearing to fail to yield to water, root-caused to the
        water chunk itself painting past its real tiles). Pass 2
        (feathered) is intentionally NOT clipped the same way - the
        feather's job is to soften into neighboring content past the
        chunk's exact edge, which is the desired look for an isolated
        pond/mountain range with no neighboring chunk of the same type
        to conflict with.
        """
        visible_chunks = []
        for chunk in chunks:
            cx0, cy0 = chunk["anchor_x"], chunk["anchor_y"]
            cx1, cy1 = cx0 + chunk["width_tiles"], cy0 + chunk["height_tiles"]
            if cx1 <= tile_left or cx0 >= tile_right or cy1 <= tile_top or cy0 >= tile_bottom:
                continue
            visible_chunks.append(chunk)

        clip_tiles = only_base_tiles or only_collision_tiles
        clip_layer = "base" if only_base_tiles else "collision"

        for chunk in visible_chunks:
            cx0, cy0 = chunk["anchor_x"], chunk["anchor_y"]
            screen_x, screen_y = camera.world_to_screen(cx0, cy0, self.tile_size)
            screen_x += viewport_rect.x
            screen_y += viewport_rect.y
            px_w = chunk["width_tiles"] * self.tile_size
            px_h = chunk["height_tiles"] * self.tile_size
            sprite = get_landmark_sprite(chunk["sprite_key"], px_w, px_h)
            if sprite is None:
                continue
            only = chunk.get("only")
            if only is not None:
                # A STITCHED DEPTH of the Unmapped (world/unmapped/weird.py): this chunk belongs to one side of the
                # tear, and draws only on that side's tiles (and, for water and rock, only where its kind is)
                for (tx, ty) in only:
                    if not (tile_left <= tx < tile_right and tile_top <= ty < tile_bottom):
                        continue
                    if clip_tiles is not None and tilemap is not None and \
                            tilemap.get_tile(tx, ty, clip_layer) not in clip_tiles:
                        continue
                    tscreen_x, tscreen_y = camera.world_to_screen(tx, ty, self.tile_size)
                    screen.blit(sprite, (tscreen_x + viewport_rect.x, tscreen_y + viewport_rect.y),
                                area=pygame.Rect((tx - cx0) * self.tile_size, (ty - cy0) * self.tile_size,
                                                 self.tile_size, self.tile_size))
            elif clip_tiles is not None and tilemap is not None:
                # Clipped draw: one small blit per tile that actually
                # matches, instead of one big rectangle blit. More calls,
                # but only for a chunk's own footprint intersected with
                # the visible range - affordable for a single pond or
                # mountain range, would need revisiting for a much
                # bigger clipped feature later.
                #
                # A RUN OF THEM AT ONCE (23 Dec 2026): neighbours in a row go down as one blit, and rows alike go down as one
                # block, so a cave's rock is a few dozen blits and not eight hundred.
                cw_tiles, ch_tiles = chunk["width_tiles"], chunk["height_tiles"]
                size = self.tile_size
                rows = tilemap.base_layer if clip_layer == "base" else tilemap.collision_layer
                x_from, x_to = max(cx0, tile_left), min(cx0 + cw_tiles, tile_right)
                y_to = min(cy0 + ch_tiles, tile_bottom)
                open_runs, open_from = (), 0
                for ty in range(max(cy0, tile_top), y_to + 1):
                    runs = []
                    if ty < y_to:
                        row, start = rows[ty], None
                        for tx in range(x_from, x_to):
                            if row[tx] in clip_tiles:
                                if start is None:
                                    start = tx
                            elif start is not None:
                                runs.append((start, tx))
                                start = None
                        if start is not None:
                            runs.append((start, x_to))
                    if runs == open_runs:
                        continue
                    for a, b in open_runs:
                        sx, sy = camera.world_to_screen(a, open_from, size)
                        screen.blit(sprite, (sx + viewport_rect.x, sy + viewport_rect.y),
                                    area=pygame.Rect((a - cx0) * size, (open_from - cy0) * size,
                                                     (b - a) * size, (ty - open_from) * size))
                    open_runs, open_from = runs, ty
            else:
                screen.blit(sprite, (screen_x, screen_y))

        for chunk in visible_chunks:
            # Real bug found & fixed here: this feathered pass 2 used to
            # run UNCLIPPED for every chunk type, including water/
            # obstacle chunks - fine for ground_chunks (meant to blend
            # into a neighboring chunk of similar ground), but wrong for
            # a single isolated water/mountain chunk, whose bounding
            # rectangle is always bigger than its real (round/organic)
            # shape. The unclipped redraw painted semi-transparent water
            # pixels over the dry sand/ground fringe inside that
            # rectangle - a real, confirmed checkerboard-looking bug
            # (verified: base_layer water tiles form a clean solid
            # circle with zero gaps, so the visible grid pattern in the
            # rendered pond was 100% a render-time artifact from this
            # unclipped pass, not carve-time data). Clipped chunks
            # (clip_tiles is not None) skip this pass entirely and rely
            # on pass 1's per-tile clipping alone - clean edges without
            # a blended fade are the correct look for an isolated
            # feature with no neighboring same-type chunk to blend into.
            if clip_tiles is not None or chunk.get("only") is not None:
                continue
            # "exact" chunks are one continuous painting (tools/terrain_painter.py):
            # already seamless, and the feather pass draws an OFFSET copy that would
            # misalign them against the exact water/obstacle blits.
            if chunk.get("exact"):
                continue
            cx0, cy0 = chunk["anchor_x"], chunk["anchor_y"]
            screen_x, screen_y = camera.world_to_screen(cx0, cy0, self.tile_size)
            screen_x += viewport_rect.x
            screen_y += viewport_rect.y
            px_w = chunk["width_tiles"] * self.tile_size
            px_h = chunk["height_tiles"] * self.tile_size
            # OVERSIZED, which is what the offset blit below has always assumed and never got.
            # Kyle, 2026-10-31: "water tiles are badly cropped, im looking at the ones in STV
            # there is a lot of black overlap."
            #
            # This asked for a sprite of exactly px_w x px_h and then blitted it at
            # -feather_px on BOTH axes. A same-sized image drawn 48px up and left is not a
            # feathered margin, it is a misaligned semi-transparent copy of the chunk laid over
            # the opaque one pass 1 already drew - a 48px-offset ghost of the texture, repeating
            # on the chunk grid. On broken ground it reads as noise; on a large flat water
            # texture it reads as exactly the banding Kyle is looking at.
            #
            # get_feathered_chunk_sprite's own docstring says the renderer "draws each chunk
            # oversized by feather_px on every side (so chunks overlap their neighbors)". It
            # does now: at (w + 2f) x (h + 2f) blitted at -f, the alpha ramp's opaque core lands
            # exactly on the chunk's true rectangle and only the faded margin spills onto the
            # neighbours, which is the whole idea.
            feathered = get_feathered_chunk_sprite(
                chunk["sprite_key"], px_w + 2 * feather_px, px_h + 2 * feather_px,
                feather_px=feather_px)
            if feathered is not None:
                screen.blit(feathered, (screen_x - feather_px, screen_y - feather_px))
            # No flat-color fallback here deliberately - a chunk with a
            # bad/missing sprite_key falls through to the per-tile base
            # loop drawing each covered tile's OWN base_layer value
            # normally, so a broken chunk degrades to the pre-chunk
            # rendering instead of a blank/black hole.

    def _draw_road_segments(self, screen, camera, viewport_rect, tilemap,
                             tile_left, tile_top, tile_right, tile_bottom):
        """Layer 3b: linear road/path overlays, drawn stamped per-tile
        along each segment's real line (not one big image stretched
        across a bounding rectangle - a road is a 1-to-a-few-tile-wide
        LINE, stretching the source art across its full length would
        smear/distort it).

        Each segment's source image tiles seamlessly (verified via the
        asset pipeline's 3x3 preview before being wired in) and has a
        baked-in orientation - Kyle asked directly whether horizontal
        vs vertical rotation would be handled: a segment's direction is
        computed from (x0,y0)-(x1,y1), and if the segment runs the
        opposite way from the source art's native orientation (roads_
        drawn as VERTICAL strips, per this session's source images),
        the crop is rotated 90 degrees before stamping. Diagonal
        segments are not specially handled (falls back to whichever
        axis has the larger delta) - no VoT road is currently diagonal.
        """
        for seg in getattr(tilemap, "road_segments", []):
            x0, y0, x1, y1 = seg["x0"], seg["y0"], seg["x1"], seg["y1"]
            width_tiles = seg.get("width_tiles", 1)
            dx, dy = x1 - x0, y1 - y0
            is_horizontal = abs(dx) > abs(dy)

            # Bounding box cull, same shape as the chunk visibility check.
            seg_left, seg_right = min(x0, x1) - width_tiles, max(x0, x1) + width_tiles
            seg_top, seg_bottom = min(y0, y1) - width_tiles, max(y0, y1) + width_tiles
            if seg_right < tile_left or seg_left > tile_right or seg_bottom < tile_top or seg_top > tile_bottom:
                continue

            base_sprite = get_landmark_sprite(seg["sprite_key"], self.tile_size, self.tile_size)
            if base_sprite is None:
                continue
            # Source art's worn strip runs VERTICALLY (confirmed against
            # this session's actual road images) - rotate 90 degrees for
            # a horizontal segment so the strip follows the road's real
            # direction instead of cutting across it.
            oriented_sprite = pygame.transform.rotate(base_sprite, 90) if is_horizontal else base_sprite

            steps = max(abs(dx), abs(dy))
            if steps == 0:
                tiles_on_path = [(x0, y0)]
            else:
                tiles_on_path = []
                for i in range(steps + 1):
                    t = i / steps
                    tiles_on_path.append((round(x0 + dx * t), round(y0 + dy * t)))

            half_w = width_tiles // 2
            for (tx, ty) in tiles_on_path:
                for w_off in range(-half_w, width_tiles - half_w):
                    px, py = (tx, ty + w_off) if is_horizontal else (tx + w_off, ty)
                    if not (tile_left <= px < tile_right and tile_top <= py < tile_bottom):
                        continue
                    # Kyle: "roads into the water? Water supersedes
                    # roads." A road segment's WIDTH padding can extend
                    # past its own endpoint into a pond's footprint even
                    # though the road's own tile data (base_layer=="path")
                    # never claims that tile - confirmed via direct
                    # inspection: VoT's north road segment genuinely ends
                    # at y=47 with base_layer=="path", y=48 is "sand", and
                    # the pond doesn't even start until much further in,
                    # yet road art was painting over water anyway purely
                    # because roads drew in a later pass than water,
                    # unconditionally. This checks the REAL tile under
                    # each individual road stamp and skips it if that
                    # tile is actually water, rather than relying on
                    # draw order to keep the two apart - water wins by
                    # construction now, not by which pass happens last.
                    if tilemap.get_tile(px, py, "base") in WATER_BASE_TILES:
                        continue
                    screen_x, screen_y = camera.world_to_screen(px, py, self.tile_size)
                    screen_x += viewport_rect.x
                    screen_y += viewport_rect.y
                    screen.blit(oriented_sprite, (screen_x, screen_y))

    # Walk cycle (claude/walk_cycle_prompts.md). The player moves a tile at a time, so each step
    # advances the cycle one frame: left foot, standing, right foot, standing. A pause longer than a
    # held key's repeat shows the standing frame. Characters without walk frames keep their pose.
    WALK_CYCLE = (1, 2, 3, 2)
    WALK_IDLE_MS = 220

    #: 8-frame looks (claude/walk_cycle_8frame_prompts.md) play by distance, not by step: one full cycle per
    #: WALK8_TILES tiles, so at 10 tiles a second the legs keep pace with the ground (about 20 fps)
    WALK8_TILES = 4

    def _walk_frame(self, player_pos, frames=3, draw_pos=None):
        """The walk frame to draw. 3-frame looks: left, stand, right, stand, one per step. 8-frame looks: the
        frame for how far along the cycle the player is, counting the part of a tile the current step has slid;
        None at rest, so the caller draws the standing pose."""
        now = pygame.time.get_ticks()
        last = getattr(self, "_walk_pos", None)
        if last != player_pos:
            if last is not None and player_pos is not None and \
                    abs(last[0] - player_pos[0]) + abs(last[1] - player_pos[1]) == 1:
                self._walk_step = getattr(self, "_walk_step", 0) + 1
                self._walk_t = now
            self._walk_pos = player_pos
        idle = now - getattr(self, "_walk_t", -10**9) > self.WALK_IDLE_MS
        if frames == 8:
            if idle:
                return None
            slid = 1.0
            if draw_pos is not None and player_pos is not None:
                slid = max(0.0, 1.0 - abs(draw_pos[0] - player_pos[0]) - abs(draw_pos[1] - player_pos[1]))
            dist = (self._walk_step - 1) + slid
            return int(dist * 8 / self.WALK8_TILES) % 8 + 1
        if idle:
            return 2
        return self.WALK_CYCLE[(self._walk_step - 1) % 4]

    #: the mount's gait: how high it rises (a share of a tile) and how fast, while the player is moving
    RIDE_BOB = 0.07
    RIDE_BOB_MS = 95.0

    def _ride_bob(self):
        """Pixels the mount (and the rider on it) rise this frame: a quick rise and fall while moving, nothing at
        rest. Mounts are drawn four ways with no gait frames, so this is what makes one look like it's running
        rather than sliding. Keyed to the same step clock as the walk cycle (_walk_frame)."""
        import math
        now = pygame.time.get_ticks()
        if now - getattr(self, "_walk_t", -10**9) > self.WALK_IDLE_MS:
            return 0
        return int(round(abs(math.sin(now / self.RIDE_BOB_MS)) * self.tile_size * self.RIDE_BOB))

    _PROPS = {}

    def _prop_sprite(self, path, height):
        key = (path, height)
        if key not in self._PROPS:
            try:
                img = pygame.image.load(path).convert_alpha()
                w = max(1, int(img.get_width() * height / img.get_height()))
                self._PROPS[key] = pygame.transform.smoothscale(img, (w, height))
            except Exception:
                self._PROPS[key] = None
        return self._PROPS[key]

    def _draw_town_raiders(self, screen, camera, viewport_rect, creature_manager):
        from world.town import raids as _raids
        from world.town.state import get_town
        t = get_town()
        if not _raids.armed(t):
            return
        from world.town.town_map import to_map
        from ui.sprite_loader import get_creature_sprite
        mx, my = to_map(*t.raid["at"])
        names = list(_raids.KINDS[t.raid["kind"]]["waves"][0]) + [_raids.leader_of(t.raid)]
        for i, name in enumerate(names):
            dx = (i - (len(names) - 1) / 2) * 1.4
            sx, sy = camera.world_to_screen(mx + dx, my, self.tile_size)
            sx += viewport_rect.x
            sy += viewport_rect.y
            if not viewport_rect.collidepoint(sx, sy):
                continue
            template = ((creature_manager.creatures.get(name, {}) or {}).get("template")
                        if creature_manager is not None else None)
            art = get_creature_sprite(name, template, self.tile_size, i == len(names) - 1)
            if art is not None:
                screen.blit(art, art.get_rect(midbottom=(int(sx) + self.tile_size // 2,
                                                         int(sy) + self.tile_size + self.tile_size // 4)))

    def _game_icon(self, path, size):
        cache = self.__dict__.setdefault("_game_icons", {})
        if (path, size) not in cache:
            try:
                img = pygame.image.load(path).convert_alpha()
                cache[(path, size)] = pygame.transform.smoothscale(img, (size, size))
            except Exception:          # noqa: BLE001
                cache[(path, size)] = None
        return cache[(path, size)]

    def _lantern_art(self, ts):
        cache = self.__dict__.setdefault("_game_icons", {})
        key = ("lantern", ts)
        if key not in cache:
            from world.town import games as G
            try:
                img = pygame.image.load(G.LANTERN_ART).convert_alpha()
                h = int(ts * 1.7)
                cache[key] = pygame.transform.smoothscale(img, (max(1, int(img.get_width() * h / img.get_height())), h))
            except Exception:          # noqa: BLE001
                cache[key] = None
        return cache[key]

    def _lantern_glow(self, ts, strength):
        """A radial glow, faint at the edge and only a wash in the middle."""
        cache = self.__dict__.setdefault("_game_icons", {})
        key = ("glow", ts, strength)
        if key not in cache:
            rad = int(ts * 1.6)
            surf = pygame.Surface((rad * 2, rad * 2), pygame.SRCALPHA)
            for r in range(rad, 0, -2):
                f = 1.0 - r / rad
                pygame.draw.circle(surf, (255, 205, 120, int(150 * strength * f ** 1.6)), (rad, rad), r)
            cache[key] = surf
        return cache[key]

    def _draw_town_games(self, screen, camera, viewport_rect, tilemap):
        from world.town import games as G
        ts = self.tile_size
        now = pygame.time.get_ticks() / 1000.0

        def at(mx, my):
            sx, sy = camera.world_to_screen(mx, my, ts)
            return int(sx + viewport_rect.x), int(sy + viewport_rect.y)

        # the station: its icon bobbing over the spot, like a quest mark
        st = G.station()
        if st:
            sx, sy = at(st["x"], st["y"])
            icon = self._game_icon(G.STATION_ICON[st["town_game"]], int(ts * 1.25))
            if icon is not None and viewport_rect.collidepoint(sx, sy):
                # a warm ring on the ground where you stand to play, and the game's mark bobbing over it
                ring = pygame.Surface((ts * 2, ts), pygame.SRCALPHA)
                pygame.draw.ellipse(ring, (255, 215, 120, 120 + int(50 * math.sin(now * 3))), ring.get_rect(), 3)
                screen.blit(ring, (sx - ts // 2, sy + ts // 2))
                bob = int(math.sin(now * 3) * 4)
                if st["town_game"] == "race":
                    # the start line: a chequered strip on the ground and a tall flag at its end
                    sq = max(4, ts // 4)
                    for i in range(8):
                        for j in range(2):
                            col = (235, 235, 230) if (i + j) % 2 == 0 else (30, 30, 34)
                            pygame.draw.rect(screen, col, (sx - ts // 2 + i * sq, sy + ts - sq * 2 + j * sq, sq, sq))
                    fx = sx - ts // 2 + 8 * sq
                    pygame.draw.line(screen, (90, 70, 50), (fx, sy + ts), (fx, sy - ts), 3)
                    wave = math.sin(now * 6) * 4
                    pygame.draw.polygon(screen, (240, 80, 90), [(fx, sy - ts), (fx + ts * 0.8, sy - ts * 0.75 + wave),
                                                                (fx, sy - ts * 0.45)])
                else:
                    screen.blit(icon, icon.get_rect(midbottom=(sx + ts // 2, sy + ts // 2 + bob)))
        # the footrace: every ribbon still to run, the next one bright, and the start once they're done
        v = G.race_view()
        if v:
            ribbons, nxt, start, _secs = v
            marks = [(p, i == nxt) for i, p in enumerate(ribbons) if i >= nxt]
            if nxt >= len(ribbons):
                marks = [(start, True)]
            for (mx, my), lit in marks:
                sx, sy = at(mx, my)
                if not viewport_rect.collidepoint(sx, sy):
                    continue
                cx, cy = sx + ts // 2, sy + ts // 2
                pygame.draw.line(screen, (90, 70, 50), (cx, cy + ts // 2), (cx, cy - ts), 3)
                wave = math.sin(now * 6 + mx) * 4
                col = (240, 80, 90) if lit else (170, 120, 130)
                pygame.draw.polygon(screen, col, [(cx, cy - ts), (cx + ts * 0.7, cy - ts * 0.8 + wave),
                                                  (cx, cy - ts * 0.55)])
                if lit:
                    ring = pygame.Surface((ts * 2, ts * 2), pygame.SRCALPHA)
                    pygame.draw.circle(ring, (255, 220, 120, 90 + int(40 * math.sin(now * 5))), (ts, ts), ts - 2, 3)
                    screen.blit(ring, (cx - ts, cy - ts + ts // 3))
        # the lantern hunt: a lantern's glow only shows when you're close; found ones stay lit where they were
        lv = G.lanterns_view(tilemap)
        if lv:
            px, py = getattr(self, "_last_player_tile", (None, None))
            art = self._lantern_art(ts)
            for (mx, my), found in lv:
                near = px is not None and abs(mx - px) <= G.LANTERN_SEEN and abs(my - py) <= G.LANTERN_SEEN
                if not (found or near):
                    continue
                sx, sy = at(mx, my)
                if not viewport_rect.collidepoint(sx, sy):
                    continue
                # a soft warm glow round the lantern, breathing a little while it's still to be found
                strength = 0.55 if found else 0.8 + 0.2 * math.sin(now * 4 + mx)
                glow = self._lantern_glow(ts, round(strength, 1))
                cx, cy = sx + ts // 2, sy - ts // 4
                screen.blit(glow, glow.get_rect(center=(cx, cy)))
                if art is not None:
                    screen.blit(art, art.get_rect(midbottom=(cx, sy + ts)))

    def _draw_chimney_smoke(self, screen, sx, sy, seed, dark, season_mul, season):
        """Soft grey puffs rising from a chimney top at (sx, sy) on screen, dimmed with the night and the season."""
        from world.town import chimneys as _ch
        from world.town import night as _night
        ts = self.tile_size
        night = _night.multiply(dark) if dark > 0 else (255, 255, 255)
        col = tuple(int(205 * season_mul[i] / 255 * night[i] / 255) for i in range(3))
        cache = self.__dict__.setdefault("_smoke_puffs", {})
        for dx, dy, r, a in _ch.puffs(pygame.time.get_ticks() / 1000.0, int(seed), season):
            rad = max(2, int(r * ts))
            key = (rad, a // 8, col)
            puff = cache.get(key)
            if puff is None:
                if len(cache) > 600:
                    cache.clear()
                puff = pygame.Surface((rad * 2, rad * 2), pygame.SRCALPHA)
                for k in range(3):          # a soft edge: three rings, faint outside, fuller in the middle
                    rr = int(rad * (1.0 - k * 0.28))
                    pygame.draw.circle(puff, col + (int((a // 8 * 8) * (0.4 + 0.3 * k)),), (rad, rad), rr)
                cache[key] = puff
            screen.blit(puff, (int(sx + dx * ts - rad), int(sy + dy * ts - rad)))

    def _draw_town_weather(self, screen, camera, viewport_rect, dark, season, density=None, is_town=True):
        from world.town import weather as _w
        from world.town.state import get_town
        from world.town import night as _night
        ts = self.tile_size
        now = pygame.time.get_ticks() / 1000.0
        last = self.__dict__.get("_weather_t")
        self._weather_t = now
        dt = 0.0 if last is None else now - last
        x0, y0 = camera.camera_x / ts, camera.camera_y / ts
        view = (x0, y0, x0 + viewport_rect.w / ts, y0 + viewport_rect.h / ts)
        # the meadows in view are looked up once a second, not every frame
        if not is_town:
            self._weather_sheds = []
        elif now - self.__dict__.get("_weather_shed_t", -9) > 1.0:
            self._weather_shed_t = now
            self._weather_sheds = _w.sheds_in_view(get_town(), view)
        w = _w.get_weather()
        if dt > 1.0:
            w.pieces = []          # back after a while away (another zone, a menu): start fresh, fading in
        w.step(dt, view, season, dark, self._weather_sheds, density)
        night = _night.multiply(dark) if dark > 0 else None
        cache = self.__dict__.setdefault("_weather_cache", {})
        for p in w.pieces:
            a = p.alpha()
            if a <= 0.02:
                continue
            px = max(4, int(p.size * ts))
            angle = int(p.angle) // 15 * 15 % 360
            flap = round(p.flap(), 1)
            dim = night if (night and not p.glows()) else None
            key = (p.file, px, angle, flap, int(a * 10), dim)
            img = cache.get(key)
            if img is None:
                if len(cache) > 1500:
                    cache.clear()
                raw = self.__dict__.setdefault("_weather_raw", {})
                src = raw.get(p.file)
                if src is None:
                    try:
                        src = raw[p.file] = pygame.image.load(str(_w.ROOT / p.file)).convert_alpha()
                    except (pygame.error, FileNotFoundError):
                        raw[p.file] = False
                        continue
                if src is False:
                    continue
                sw, sh = src.get_size()
                scale = px / max(sw, sh)
                img = pygame.transform.smoothscale(src, (max(1, int(sw * scale * flap)), max(1, int(sh * scale))))
                if angle:
                    img = pygame.transform.rotate(img, angle)
                img = img.copy()
                mul = dim or (255, 255, 255)
                img.fill(tuple(mul) + (int(255 * min(1.0, int(a * 10) / 10)),), special_flags=pygame.BLEND_RGBA_MULT)
                cache[key] = img
            sx = viewport_rect.x + p.x * ts - camera.camera_x - img.get_width() / 2
            sy = viewport_rect.y + p.y * ts - camera.camera_y - img.get_height() / 2
            screen.blit(img, (int(sx), int(sy)))

    def _town_night_sprite(self, lm, sprite, w, h, dark, season_mul=(255, 255, 255)):
        """A town landmark at this darkness and season: tinted for the season and night blue, with its lit art faded
        over it if it has some."""
        cache = self.__dict__.setdefault("_night_cache", {})
        key = (lm["sprite_key"], w, h, dark, season_mul)
        got = cache.get(key)
        if got is None:
            from world.town import night as _night
            got = sprite.copy()
            mul = tuple(a * b // 255 for a, b in zip(_night.multiply(dark), season_mul))
            got.fill(mul + (255,), special_flags=pygame.BLEND_RGBA_MULT)
            base, _sep, tail = str(lm["sprite_key"]).partition("#")
            lit = _night.night_art(base)
            if lit:
                n = get_landmark_sprite(lit + (_sep + tail if _sep else ""), w, h)
                if n is not None:
                    n = n.copy()
                    n.fill((255, 255, 255, int(255 * dark)), special_flags=pygame.BLEND_RGBA_MULT)
                    got.blit(n, (0, 0))
            if len(cache) > 600:
                cache.clear()
            cache[key] = got
        return got

    def _glint(self, screen, sid, x, y):
        import math
        import zlib
        h = zlib.crc32(sid.encode())
        every = 3200 + h % 1700
        t = (pygame.time.get_ticks() + h % every) % every
        if t > 900:
            return
        art = self.__dict__.setdefault("_glints", {})
        n = 1 + h % 11
        if n not in art:
            path = f"assets/effects/find_sparkle_{n}.png"
            art[n] = pygame.image.load(path).convert_alpha() if os.path.exists(path) else None
        if art[n] is None:
            return
        k = math.sin(math.pi * t / 900)
        side = max(6, int(self.tile_size * (.55 + .55 * k)))
        pic = pygame.transform.smoothscale(art[n], (side, side))
        pic.set_alpha(int(235 * k))
        screen.blit(pic, pic.get_rect(center=(int(x + (h >> 5) % 9 - 4), int(y - 4 - (h >> 9) % 7))))

    def render_tilemap(self, screen, tilemap, player_pos=None, camera=None, viewport_rect=None,
                        vendors=None, recruits=None, ambient_npcs=None, cave_spawns=None,
                        gathering_nodes=None,
                        player=None, player_facing="down", quest_indicators=None, player_draw_pos=None, roamers=None,
                        creature_manager=None):
        """Render tilemap using camera viewport.
        
        Args:
            screen: Pygame surface to render to
            tilemap: Tilemap object
            player_pos: (x, y) player tile coords
            camera: CameraManager object (handles coordinate conversion)
            viewport_rect: Pygame Rect for viewport bounds on screen
            vendors: List of VendorNPC objects to render (Phase 6)
            recruits: List of RecruitNPC objects to render (distinct npc_color)
            ambient_npcs: List of AmbientNPC objects to render - lightweight
                    flavor NPCs (guards, townsfolk) with no shop/recruit
                    behavior, see world/ambient_npc_manager.py.
            cave_spawns: List of (x, y, is_boss, creature_name) tuples from
                    CaveSpawnManager.active_positions() - previously caves
                    and dungeons never rendered their fixed monster spawns
                    at all, so bosses (and trash) were invisible until you
                    walked onto them blind. Bosses render as their real
                    portrait icon (see boss_icons.py) rather than a flat
                    marker, so a boss room reads on sight AND shows what's
                    actually in there - a flat red square with a white X
                    read as a broken/missing texture (Kyle, 2026-09-09:
                    "the Redbox with an X. that needs to be replaced with
                    the actual boss icon"), which is exactly what it looked
                    like even though it was intentional placeholder art,
                    not an error.
            gathering_nodes: List of GatheringNode objects from
                    GatheringNodeManager.active_nodes - herb/ore nodes.
                    Each renders its own hand-authored material icon (see
                    assets/gathering_nodes/) rather than a generic marker,
                    same "show what's actually there" reasoning as
                    cave_spawns above - a player should be able to tell a
                    Peacebloom patch from a Copper vein at a glance, not
                    just "something is gatherable here".
            player: The player Character, for race/gender/appearance_variant -
                    used to pick a real sprite (see world/race_registry.py).
                    Falls back to a flat white square if None or if sprite
                    resolution fails for any reason (missing file, bad
                    race/variant combo), same fail-soft convention every
                    other sprite lookup in this renderer already follows.
            player_facing: "down"/"up"/"left"/"right" - ZoneManager.player_facing,
                    the last direction the player moved (see move_player).
            quest_indicators: dict of npc_id -> one of "gold_exclaim"/
                    "grey_exclaim"/"gold_question"/"grey_question"/None,
                    from QuestManager.get_indicator_for_npc - drawn above
                    vendor/ambient NPCs that have an npc_id matching a key
                    here. None or a missing key draws nothing.
            creature_manager: CreatureManager, needed to resolve a boss's
                    creature_name into its template (see
                    world/creature_manager.py and boss_icons.py's
                    TEMPLATE_ICON) for icon lookup. None falls back to the
                    "_default" boss icon rather than crashing if this is
                    ever omitted by a caller.
        """
        self._last_player_tile = tuple(player_pos) if player_pos is not None else (None, None)
        if not camera or not viewport_rect:
            return
        
        # Get viewport bounds in world pixel coords
        cam_left, cam_top, cam_right, cam_bottom = camera.get_viewport_bounds()
        
        # Calculate tile ranges to render (only render what's visible).
        # +1/-1 buffer on ALL FOUR sides (not just right/bottom) - the
        # previous version only buffered tile_right/tile_bottom, leaving
        # tile_left/tile_top with zero margin. Kyle: "some graphic
        # glitches with the outer portion vanishing and reappearing" -
        # reproduced directly: when cam_left/cam_top aren't perfectly
        # tile-aligned (the normal case while walking, not just at rest),
        # int(cam_left/tile_size) truncates toward zero with no margin,
        # so a tile/chunk/wall sprite straddling the left or top edge of
        # the viewport can flicker in and out as the camera's sub-tile
        # position changes by a pixel between frames. The symmetric
        # buffer here costs at most one extra row/column of off-screen
        # tiles rendered - trivial compared to the pop-in bug it fixes.
        tile_left = max(0, int(cam_left / self.tile_size) - 1)
        tile_top = max(0, int(cam_top / self.tile_size) - 1)
        tile_right = min(tilemap.width, int(cam_right / self.tile_size) + 1)
        tile_bottom = min(tilemap.height, int(cam_bottom / self.tile_size) + 1)
        
        # Draw viewport background
        pygame.draw.rect(screen, (20, 20, 20), viewport_rect)
        _sky = getattr(tilemap, "sky", None)
        if _sky:
            self._draw_sky(screen, camera, viewport_rect, _sky)

        # Kyle's 3-layer model: (1) collision/pass-block - untouched by
        # any of this, handled per-tile below as always; (2) baseline
        # ground chunks; (3) roads and water, layered ON TOP of the
        # baseline and always winning where they apply. Drawn in that
        # order - ground chunks first, then water chunks, then roads -
        # so water/roads always paint over ground, never under it.
        #
        # Ground and water each use the same two-pass opaque+feathered
        # technique (_draw_chunk_layer helper below) - Kyle: "fix the
        # seams bro" after a visible line where adjacent chunks met; a
        # single feathered pass made it WORSE (thick dark cross-bands)
        # because each chunk's fade-to-transparent edge was blending
        # onto the dark viewport background for whichever neighbor
        # hadn't been drawn yet, not onto real content. Two passes fixes
        # this: pass 1 draws every chunk fully opaque (guarantees full
        # coverage), pass 2 redraws oversized with faded edges so the
        # fade always blends onto real ground from pass 1.
        FEATHER_PX = 48
        self._draw_chunk_layer(screen, camera, viewport_rect, tilemap.ground_chunks,
                                tile_left, tile_top, tile_right, tile_bottom, FEATHER_PX)
        self._draw_chunk_layer(screen, camera, viewport_rect, tilemap.water_chunks,
                                tile_left, tile_top, tile_right, tile_bottom, FEATHER_PX,
                                tilemap=tilemap, only_base_tiles=WATER_BASE_TILES)
        # Real bug (finally fully found and fixed this session) - a
        # PARALLEL, separate "cliff"/"wall" tuple to the one already
        # fixed earlier in this file (the per-tile skip-check at the
        # "layer_tile in (...)" line below). THIS is the call site that
        # actually controls whether obstacle_chunks' pixels get drawn
        # at all - only_collision_tiles gates _draw_chunk_layer's
        # per-tile clip loop, and it never included "rock" even after
        # the other check was fixed. Confirmed via a direct call-trace
        # during a real render: get_landmark_sprite was genuinely being
        # called 839 times with the right wall sprite paths (proving
        # the OTHER check's fix was working), but the clipped per-tile
        # blit loop inside _draw_chunk_layer was silently skipping
        # every "rock" tile because "rock" wasn't in THIS set - so the
        # sprite was loaded/cached but never actually blitted anywhere.
        # Both The Den and Burning Blade Coven use "rock" for walls, so
        # this was the true, complete explanation for "walls not
        # loading" in both caves - the earlier fix was real but
        # incomplete, only addressing one of two places this same tuple
        # needed the same addition.
        self._draw_chunk_layer(screen, camera, viewport_rect, tilemap.obstacle_chunks,
                                tile_left, tile_top, tile_right, tile_bottom, FEATHER_PX,
                                tilemap=tilemap, only_base_tiles=None,
                                only_collision_tiles={"cliff", "wall", "rock"})
        self._draw_road_segments(screen, camera, viewport_rect, tilemap,
                                  tile_left, tile_top, tile_right, tile_bottom)
        if getattr(tilemap, "stitch", None):
            self._draw_stitch(screen, camera, viewport_rect, tilemap)
        if getattr(tilemap, "void", None) or getattr(tilemap, "seams", None):
            self._draw_unmapped_ground(screen, camera, viewport_rect, tilemap,
                                       tile_left, tile_top, tile_right, tile_bottom)

        # MOST TILES HAVE NOTHING OF THEIR OWN TO DRAW (23 Dec 2026): their ground was painted by its chunk above, and what's on
        # them is a marker or rock its own chunk painted. Those are passed over here without the work below.
        _rows = (tilemap.base_layer, tilemap.visual_layer, tilemap.collision_layer, tilemap.interaction_layer)
        _painted = {}

        def _has_art(chunk):
            """Whether this chunk's picture is really there. Asked once a chunk a frame."""
            if chunk is None:
                return False
            hit = _painted.get(id(chunk))
            if hit is None:
                hit = _painted[id(chunk)] = get_landmark_sprite(
                    chunk["sprite_key"], chunk["width_tiles"] * self.tile_size, chunk["height_tiles"] * self.tile_size) is not None
            return hit

        # Render only visible tiles
        for y in range(tile_top, tile_bottom):
            _b, _v, _c, _i = (r[y] for r in _rows)
            for x in range(tile_left, tile_right):
                _t = _c[x]
                if (not _i[x] or _i[x] in _MARKERS) and (not _v[x] or _v[x] in _MARKERS) and (
                        not _t or _t in _MARKERS or (_t in _ROCK and (
                            (_sky and _t == "cliff") or _has_art(tilemap.get_obstacle_chunk_at(x, y))))) and \
                        _has_art(tilemap.get_water_chunk_at(x, y) if _b[x] in WATER_BASE_TILES
                                 else tilemap.get_ground_chunk_at(x, y)):
                    continue
                # Same priority order as before (interaction > collision >
                # base) - just resolving to a textured sprite where one is
                # mapped, falling back to the flat color otherwise.
                #
                # IMPORTANT: "visual" tiles (flowers, grass_tuft, small_rocks,
                # bramble/root bushes) are decorative SCATTER meant to sit ON
                # TOP of the ground, not replace it. The old single-"winning
                # tile" model (pick the topmost non-empty layer, draw only
                # that) was correct for collision/interaction (a wall or NPC
                # really does fully occupy the tile) but wrong for visual -
                # it drew the rock/flower sprite's transparent margins over
                # a blank/background-color square instead of the actual
                # ground texture, since the base layer's draw call was
                # skipped entirely whenever a visual tile existed. That's
                # what produced "black box behind the rock" artifacts.
                #
                # Fix: always draw base first (sprite or flat-color fallback
                # if unmapped), THEN blit visual/collision/interaction sprites
                # on top in that priority order if they resolve to a real
                # sprite. A layer with no sprite mapping still falls back to
                # its own flat-color rect on top of base, same as before -
                # only a layer that actually has nothing set is skipped.
                base_tile = tilemap.get_tile(x, y, "base")
                visual_tile = tilemap.get_tile(x, y, "visual")
                collision_tile = tilemap.get_tile(x, y, "collision")
                interaction_tile = tilemap.get_tile(x, y, "interaction")

                # Convert world coords to screen coords (needed before any
                # drawing now that we may draw multiple layers per tile).
                screen_x, screen_y = camera.world_to_screen(x, y, self.tile_size)
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y
                rect = pygame.Rect(screen_x, screen_y, self.tile_size, self.tile_size)

                # Base layer - always drawn first, sprite or flat color -
                # UNLESS a ground chunk already covers this tile with a
                # sprite that actually loaded (get_chunk_at is O(1), see
                # Tilemap.add_ground_chunk). A chunk whose sprite failed
                # to load (bad path, missing file) is treated as if no
                # chunk existed here at all, so this tile falls back to
                # BASE LAYER: ground and water chunks are fully separate
                # structures now (Tilemap.get_ground_chunk_at /
                # get_water_chunk_at - see that class's comment for why
                # the old single-list "kind"-tagged design broke). A
                # water tile only ever consults water_chunks; everything
                # else only ever consults ground_chunks. No cross-
                # contamination is possible by construction, so no
                # redraw-to-correct-a-wrong-chunk hack is needed anymore
                # - each tile's OWN chunk (if any) was already drawn
                # correctly in the two independent chunk passes above,
                # and this loop just needs to know whether to skip its
                # own base_layer draw or not.
                is_water_tile = base_tile in WATER_BASE_TILES
                if is_water_tile:
                    chunk = tilemap.get_water_chunk_at(x, y)
                else:
                    chunk = tilemap.get_ground_chunk_at(x, y)
                chunk_covers_this_tile = False
                if chunk is not None:
                    px_w = chunk["width_tiles"] * self.tile_size
                    px_h = chunk["height_tiles"] * self.tile_size
                    chunk_covers_this_tile = get_landmark_sprite(chunk["sprite_key"], px_w, px_h) is not None

                if chunk_covers_this_tile:
                    pass  # already drawn by the ground/water chunk pass above
                elif base_tile:
                    base_sprite = self._get_sprite_for_tile(tilemap, base_tile, x, y)
                    if base_sprite is not None:
                        screen.blit(base_sprite, rect)
                    else:
                        pygame.draw.rect(screen, get_tile_color(base_tile), rect)
                        pygame.draw.rect(screen, (100, 100, 100), rect, 1)
                else:
                    pygame.draw.rect(screen, (50, 50, 50), rect)
                    pygame.draw.rect(screen, (100, 100, 100), rect, 1)

                # Higher layers composite on top, in priority order. Each
                # only draws if that layer actually has a tile_id set -
                # otherwise base (already drawn above) shows through
                # untouched, which is the whole point of the fix.
                #
                # "landmark" is a special case: it's the collision tile
                # add_landmark() stamps across a multi-tile structure's
                # footprint, but it has no texture-entry mapping (its
                # visual comes from the separate landmark image drawn
                # after this whole per-tile loop, not from the per-tile
                # pipeline) - so it must NOT fall back to a flat-color
                # rect here, or every tile under the landmark image shows
                # a gray/brown square through the art's transparent
                # corners. Skipping it lets the actual ground texture
                # (already drawn as base, above) show through instead,
                # which is what should be visible at the structure's edges.
                for layer_tile in (visual_tile, collision_tile, interaction_tile):
                    if not layer_tile or layer_tile == "landmark":
                        continue
                    # "npc" is a placement marker only (says "an NPC entity
                    # stands here"), not a texture - real NPCs/vendors/
                    # recruits/ambient townsfolk all render their own sprite
                    # separately, later in this function. Falling back to
                    # this tile's flat gold color when unmapped painted a
                    # gold square under every NPC's feet (Kyle: "ugly yellow
                    # box"), so it's excluded the same way "landmark" is.
                    if layer_tile == "npc":
                        continue
                    # "chest" is the same story: the real chest art is drawn
                    # in its own pass below (world/chest_looks.py).
                    if layer_tile == "chest":
                        continue
                    # "boss_marker" is the same story as "npc" above - a
                    # placement marker, not a texture. The real boss visual
                    # is drawn separately, later in this function, from
                    # cave_spawns (a proper portrait icon - see
                    # boss_icons.py). Without this exclusion, this flat red
                    # tile painted a solid red square UNDER that portrait
                    # icon, which was most of what actually read as
                    # "Redbox with an X" (Kyle, 2026-09-09) - the X came
                    # from the old cave_spawns marker (already fixed
                    # separately), but the red backing square was this
                    # tile bleeding through underneath the fix.
                    if layer_tile == "boss_marker":
                        continue
                    # A SECRET DOOR (world/secrets.py) is never painted as a portal tile: it is a
                    # room in the wall, and its glow is drawn later only once you're in there.
                    if layer_tile == "portal" and _secret_door(tilemap.name, x, y):
                        continue
                    # "gathering_node" is the same story - a placement
                    # marker for GatheringNodeManager, not a texture. The
                    # real material icon (Peacebloom, Copper Ore, ...) is
                    # drawn separately below from the gathering_nodes list,
                    # same pattern as ambient_npcs/cave_spawns.
                    if layer_tile == "gathering_node":
                        continue
                    # "water" is a pure movement-blocker marker (Echo Isles
                    # stamps it across the whole open sea so the player
                    # can't swim off the crossings), not a texture. It has
                    # no tiles.py entry, so it fell back to a flat gray
                    # box + gray grid line on top of the real water art -
                    # the whole ocean read as a gray graph-paper grid
                    # (Kyle: "still fallback tiles"). Skipped like
                    # "landmark" so the base-layer water shows through.
                    #
                    # THE SAME BUG, AGAIN, ON THE SHIPS. The boat dungeons (The Crossing, the
                    # Bloodsail Raider, the Anchorage) use "tropical_water" as their WALL - "the
                    # sea is the wall" - stamped on the collision layer so the player cannot
                    # walk off the deck. It has no sprite either, so the whole sea round every
                    # ship drew as flat teal squares with a grey grid over the baked water.
                    # Kyle, 10 Nov: "the crossing (and all the boat dungeons) has a water
                    # glitch." Any water id on these layers is a marker; the water itself is
                    # the base layer, already drawn.
                    if layer_tile in ("water", "tropical_water", "tropical_shallow",
                                      "deep_water", "shallow_water"):
                        continue
                    # a link's pad (world/links.py) is a marker too: its art is the pad prop, and it glows below
                    if layer_tile == "link":
                        continue
                    # Kyle: "mountain tiles should also be in the third
                    # layer... since they're still read as movement=false,
                    # right?" - confirmed (cliff/wall are both
                    # walkable=False, collision layer, per tiles.py) and
                    # given their own obstacle_chunks structure (see that
                    # attribute's comment on Tilemap for why it's not
                    # merged into water_chunks/road_segments - different
                    # axis, collision not base). When a real obstacle
                    # chunk covers this exact tile, skip the normal per-
                    # tile texture draw here - the obstacle-chunk pass
                    # (drawn before this per-tile loop, same two-pass
                    # opaque+feathered technique as ground/water) already
                    # painted it with real large-format mountain art
                    # instead of a tiny crop repeated per-32px-tile.
                    # Real bug found & fixed here (Kyle: rendering
                    # Burning Blade Coven showed a flat gray grid
                    # instead of the real chunked wall art) - this check
                    # only recognized "cliff"/"wall" as chunk-eligible,
                    # but both The Den and Burning Blade Coven's cave
                    # generators use "rock" for their wall collision
                    # tile_id, not "cliff"/"wall". Confirmed directly:
                    # obstacle_chunks/get_obstacle_chunk_at had entirely
                    # correct data (right sprite key, right chunk
                    # bounds) for a "rock" tile, and the sprite file
                    # itself loaded fine in isolation - the ONLY thing
                    # wrong was this tuple never including "rock", so
                    # every rock-walled cave (both existing dedicated
                    # cave functions this session) was silently falling
                    # through to the old per-tile flat-color fallback
                    # for its entire wall footprint. The Den's own walls
                    # likely have this same bug and were never caught
                    # because those screenshots happened to frame mostly
                    # lake/boss-room close-ups where walls were a small
                    # fraction of the shot, not a wide-open corridor view.
                    # On a sky map the "cliff" on the collision layer is the drop itself (the open sky the baker
                    # cut out): it's a movement-blocker only, and its autotiled edges drew pale blocks hugging
                    # every edge of the land over the cloud sea.
                    if layer_tile == "cliff" and _sky:
                        continue
                    if layer_tile in ("cliff", "wall", "rock"):
                        obstacle_chunk = tilemap.get_obstacle_chunk_at(x, y)
                        if obstacle_chunk is not None:
                            px_w = obstacle_chunk["width_tiles"] * self.tile_size
                            px_h = obstacle_chunk["height_tiles"] * self.tile_size
                            if get_landmark_sprite(obstacle_chunk["sprite_key"], px_w, px_h) is not None:
                                continue
                    layer_sprite = self._get_sprite_for_tile(tilemap, layer_tile, x, y)
                    if layer_sprite is not None:
                        screen.blit(layer_sprite, rect)
                    else:
                        pygame.draw.rect(screen, get_tile_color(layer_tile), rect)
                        pygame.draw.rect(screen, (100, 100, 100), rect, 1)

        # Multi-tile landmarks (cave-mouth entrance art, statues, etc.) -
        # drawn as one scaled image spanning their whole footprint, after
        # the per-tile grid above so the landmark art fully covers the
        # "landmark" collision tile's flat-color fallback underneath it.
        # See Tilemap.add_landmark's docstring for why these aren't routed
        # through the normal per-tile texture pipeline.
        self._marked = []
        from world.cutscenes import get_cutscenes
        _cs = get_cutscenes()
        if getattr(tilemap, "sky", None):
            self._draw_contact_shadows(screen, camera, viewport_rect, tilemap,
                                       player_draw_pos or player_pos, vendors, recruits, ambient_npcs)
        # NIGHT IN YOUR TOWN (world/town/night.py): the ground goes night blue, and buildings fade to their lit art
        _dark, _mul = 0.0, (255, 255, 255)
        if getattr(tilemap, "is_player_town", False):
            from world.town import night as _night
            _dark = _night.step(_night.town_hour())
            from world.town import seasons as _seasons
            from world.town.works import now as _now
            _mul, _add = _seasons.TINT[_seasons.season(_now())]
            screen.fill(_mul, viewport_rect, special_flags=pygame.BLEND_RGB_MULT)
            if any(_add):
                screen.fill(_add, viewport_rect, special_flags=pygame.BLEND_RGB_ADD)
            if _dark > 0:
                screen.fill(_night.multiply(_dark), viewport_rect, special_flags=pygame.BLEND_RGB_MULT)
        _smoke, _season_now = {}, None
        if getattr(tilemap, "is_player_town", False):
            from world.town import chimneys as _chimneys
            _smoke = _chimneys.lit()
            _season_now = _seasons.season(_now())
        for lm in getattr(tilemap, "landmarks", []):
            if (lm.get("cutscene_hide") or lm.get("cutscene_show")) and not _cs.shown(lm):
                continue        # a prop a cutscene changes (the Cloudbreak's mural, whole and then broken)
            lm_screen_x, lm_screen_y = camera.world_to_screen(
                lm["anchor_x"], lm["anchor_y"], self.tile_size)
            lm_screen_x += viewport_rect.x
            lm_screen_y += viewport_rect.y
            lm_w = lm["width_tiles"] * self.tile_size
            lm_h = lm["height_tiles"] * self.tile_size

            # Cull landmarks fully outside the viewport - cheap check,
            # avoids scaling/blitting a big image every frame for
            # structures nowhere near the camera.
            if (lm_screen_x + lm_w < viewport_rect.left or lm_screen_x > viewport_rect.right
                    or lm_screen_y + lm_h < viewport_rect.top or lm_screen_y > viewport_rect.bottom):
                continue

            rotation = lm.get("rotation", 0)
            if rotation:
                # Rotated landmarks (see Tilemap.add_landmark's rotation
                # param) need the UNROTATED footprint's dimensions when
                # requesting/scaling the source sprite - a 90/270 rotation
                # swaps which axis is "wide" after the fact, so asking
                # get_landmark_sprite for the already-swapped lm_w/lm_h
                # would scale the source art to the wrong aspect before
                # rotating it, distorting it. Request at the swapped
                # (pre-rotation) box, rotate, then it lands back at
                # lm_w x lm_h.
                if rotation in (90, 270):
                    sprite = get_landmark_sprite(lm["sprite_key"], lm_h, lm_w)
                else:
                    sprite = get_landmark_sprite(lm["sprite_key"], lm_w, lm_h)
                if sprite is not None:
                    sprite = pygame.transform.rotate(sprite, -rotation)
            else:
                sprite = get_landmark_sprite(_landmark_key(lm), lm_w, lm_h)
            if sprite is not None and lm.get("match_ground"):
                sprite = self._matched_to_ground(screen, lm, sprite,
                                                 pygame.Rect(lm_screen_x, lm_screen_y, lm_w, lm_h),
                                                 viewport_rect)
            if sprite is not None and getattr(tilemap, "is_player_town", False):
                sprite = self._town_night_sprite(lm, sprite, lm_w, lm_h, _dark, _mul)
            if sprite is not None:
                screen.blit(sprite, (lm_screen_x, lm_screen_y))
            # CHIMNEY SMOKE (world/town/chimneys.py): only where a fire's lit, drawn right after its building so
            # anything in front still covers it
            if _smoke and lm.get("town_uid") in _smoke:
                fx, fy = _smoke[lm["town_uid"]]
                self._draw_chimney_smoke(screen, lm_screen_x + fx * lm_w, lm_screen_y + fy * lm_h,
                                         lm["town_uid"], _dark, _mul, _season_now)
        
        # RAIDERS waiting at the edge of your town (world/town/raids.py): the first wave stands where the fight starts
        if getattr(tilemap, "is_player_town", False):
            self._draw_town_raiders(screen, camera, viewport_rect, creature_manager)
            # THE FESTIVAL GAMES (world/town/games.py): the station's mark, the footrace's ribbons, and lanterns close by
            try:
                self._draw_town_games(screen, camera, viewport_rect, tilemap)
            except Exception:          # noqa: BLE001
                pass

        # WEATHER (world/town/weather.py): your town's season (petals, seeds, leaves, snow, and what its meadows shed),
        # and a few zones of the wider world with their own, like Winterspring's snow
        from world.town import weather as _weather
        _is_town = getattr(tilemap, "is_player_town", False)
        from world import daylight as _day
        _wx = _weather.for_zone(getattr(tilemap, "name", None), _is_town)
        if _wx:
            self._draw_town_weather(screen, camera, viewport_rect, _dark if _is_town else _day.dark(tilemap.name), _wx[0], _wx[1], _is_town)

        # WAY-OUT MARKERS, ON TOP OF THE ART. A portal or boat tile is drawn as a purple square in
        # the per-tile pass above - and then the landmark pass just above this draws the
        # gatehouse, the cave mouth, the tree or the moored boat straight over it. 70 of the
        # game's 246 exits were under a sprite, so the player was left to guess which tile of
        # an archway was the door. Kyle, 12 Nov: "Undecity portal is hidden and cant be seen",
        # "Portals in brill are hidden". The marker is drawn again here, after the art, as a
        # warp glow sized to the tile - so entrance art FRAMES the door instead of hiding it,
        # and no prop can ever cover one again whatever is placed there later.
        self.portal_markers_drawn = 0
        glow = self._portal_glow()
        from world.secrets import get_secrets as _gs
        _sec = _gs()
        from world.mythic import door_refusal as _wing_shut
        _door_hidden = lambda x, y: ((_sec.is_door(tilemap.name, x, y)  # noqa: E731
                                      and not _sec.shows(tilemap.name, x, y, player_pos)) or _wing_shut(tilemap.name, x, y))
        for y in range(tile_top, tile_bottom):
            row = tilemap.interaction_layer[y]
            for x in range(tile_left, tile_right):
                if row[x] not in ("portal", "boat", "link"):
                    continue
                if row[x] == "portal" and _door_hidden(x, y):
                    continue        # a secret door glows only once you're in its room
                gx, gy = camera.world_to_screen(x, y, self.tile_size)
                screen.blit(glow, (gx + viewport_rect.x, gy + viewport_rect.y))
                self.portal_markers_drawn += 1

        # Draw chests (unlooted chest tiles keep "chest" on the interaction layer; looting clears it)
        from world.secrets import get_secrets
        _secrets = get_secrets()
        for y in range(tile_top, tile_bottom):
            for x in range(tile_left, tile_right):
                if tilemap.get_tile(x, y, "interaction") != "chest":
                    continue
                if not _secrets.shows(tilemap.name, x, y, player_pos):
                    continue        # a secret's cache: not drawn until you're in there with it
                _boss = is_boss_chest(tilemap, x, y)
                look = chest_look(tilemap.name, x, y, _boss, getattr(tilemap, "is_cave", False))
                csprite = chest_sprite(look, self.tile_size, _boss)
                if csprite is None:
                    continue
                cx, cy = camera.world_to_screen(x, y, self.tile_size)
                cx += viewport_rect.x
                cy += viewport_rect.y
                screen.blit(csprite, (cx + (self.tile_size - csprite.get_width()) // 2,
                                      cy + self.tile_size - csprite.get_height() + 4))

        # STORIED THINGS (world/storied.py): nothing but a small white glint now and then, where one's lying (Kyle, 24 Dec 2026: "a
        # small little white sparkle. Something subtle"). Each keeps its own time, so two never blink together.
        if player is not None:
            from world import storied as _storied
            for sid, x, y in _storied.lying(tilemap.name, player):
                if not (tile_left <= x < tile_right and tile_top <= y < tile_bottom) or not _secrets.shows(tilemap.name, x, y, player_pos):
                    continue
                cx, cy = camera.world_to_screen(x, y, self.tile_size)
                self._glint(screen, sid, cx + viewport_rect.x + self.tile_size // 2, cy + viewport_rect.y + self.tile_size // 2)

        # YOUR TENT, with its fire lit (world/camp.py), under everybody's feet but over the ground
        from world.camp import standing, table
        camp = standing(tilemap.name)
        laid = table(tilemap.name)
        if laid:
            self._draw_table(screen, camera, viewport_rect, laid)
        if camp:
            self._draw_camp(screen, camera, viewport_rect, camp)

        # Draw player position
        if player_pos:
            # player_draw_pos: where the player is DRAWN, part way between two tiles while a step
            # slides (OverworldScreen._slide_pos). Everything else goes by the tile they stand on.
            player_x, player_y = player_draw_pos or player_pos
            screen_x, screen_y = camera.world_to_screen(player_x, player_y, self.tile_size)
            screen_x, screen_y = int(round(screen_x)), int(round(screen_y))
            
            # Offset by viewport position on screen
            screen_x += viewport_rect.x
            screen_y += viewport_rect.y
            
            rect = pygame.Rect(screen_x, screen_y, self.tile_size, self.tile_size)

            sprite = None
            if player is not None:
                base_path = sprite_base_path(
                    getattr(player, "race", None), getattr(player, "gender", None),
                    getattr(player, "appearance_variant", 0))
                if base_path:
                    th = int(self.tile_size * self.npc_sprite_scale)
                    # always, so a mount's gait keeps time too
                    frame = self._walk_frame(player_pos, walk_frame_count(base_path), player_draw_pos)
                    # RIDING, THE RIDER SITS (Kyle, 20 Nov 2026: "when we mount up, we still 'walk'... our character
                    # moves and the wolf slides around"): the standing frame on the saddle, and the mount carries the
                    # motion (_ride_bob)
                    try:
                        from world.travel_manager import get_travel_manager as _gtm
                        _riding = bool(_gtm().mounted and _gtm().current_mount())
                    except Exception:
                        _riding = False
                    sprite = get_walk_sprite(base_path, player_facing, frame, th) if frame and not _riding else None
                    if sprite is None:
                        sprite = get_npc_sprite(base_path, player_facing, tile_height=th)
            # A CLASS SHAPESHIFT FORM (Bear, Cat, Tree of Life, Spider...): out of combat a shifter walks the map as
            # the form, turned four ways like a mount (assets/forms, sheets F1/F2), in a Collection look if one is
            # chosen. Kyle, 18 Nov 2026: "We need basic forms for shape shifting out of combat too for shifters."
            try:
                _cf = getattr(player, "current_form", None) if player is not None else None
                if _cf:
                    from world.travel_manager import get_travel_manager
                    from world.collection import class_form_path
                    from ui.sprite_loader import get_form_sprite
                    _tm = get_travel_manager()
                    _path = None if _tm.mounted else class_form_path(_cf, player_facing, _tm.form_looks)
                    if _path:
                        # facing "down": the picture is already turned the right way, so never mirror it
                        _fs = get_form_sprite(_path, "down", int(self.tile_size * self.npc_sprite_scale))
                        if _fs is not None:
                            sprite = _fs
            except Exception:
                pass
            # A Collection form (world/collection.py): the leader walks the map as the creature. Map only.
            try:
                from world.travel_manager import get_travel_manager
                _form = get_travel_manager().active_form
                if _form and not get_travel_manager().mounted:
                    from world.collection import form_sprite_path, form_facing_path, art_ready
                    from ui.sprite_loader import get_form_sprite
                    if art_ready(_form):
                        # turned four ways where it's drawn so (the picture already faces the right way: never
                        # mirrored), else its one picture, mirrored when walking left
                        _turned = form_facing_path(_form, player_facing)
                        _fs = get_form_sprite(_turned or form_sprite_path(_form), "down" if _turned else player_facing,
                                              int(self.tile_size * self.npc_sprite_scale))
                        if _fs is not None:
                            sprite = _fs
            except Exception:
                pass
            mount_art = None
            try:
                from world.travel_manager import get_travel_manager
                _tm = get_travel_manager()
                if _tm.mounted and _tm.current_mount():
                    mount_art = get_mount_sprite(_tm.current_mount()["id"], player_facing, self.tile_size)
            except Exception:
                mount_art = None
            if sprite is not None and mount_art is not None:
                # Mounted: the mount stands on the tile (bottom-centre), the rider is drawn over its saddle with the
                # legs hidden (cut at the seat) so they read as sitting rather than standing on the animal.
                mount, seat, across = mount_art
                mx = screen_x + (self.tile_size - mount.get_width()) // 2
                my = screen_y + self.tile_size - mount.get_height() + self.tile_size // 6 - self._ride_bob()
                screen.blit(mount, (mx, my))
                seat_y = my + mount.get_height() - int(mount.get_height() * seat)
                vis_h = max(1, int(sprite.get_height() * 0.74))
                sx = mx + int(mount.get_width() * across) - sprite.get_width() // 2
                screen.blit(sprite, (sx, seat_y - vis_h), pygame.Rect(0, 0, sprite.get_width(), vis_h))
            elif sprite is not None:
                # Anchor at the tile's bottom-center, not top-left - real
                # character art (80x120 human frames) is taller than one
                # tile, so it should stand ON the tile with its head/hair
                # rising above it, the same "sprite taller than its own
                # footprint" convention every tile RPG uses. Blitting at
                # (screen_x, screen_y) unscaled-for-height would instead
                # plant the sprite's HEAD at the tile's top edge, with
                # its feet floating a tile-size below the ground.
                sx = screen_x + (self.tile_size - sprite.get_width()) // 2
                sy = screen_y + self.tile_size - sprite.get_height()
                screen.blit(sprite, (sx, sy))
            else:
                pygame.draw.rect(screen, (255, 255, 255), rect)  # White square fallback
        
        # Draw vendor NPCs (Phase 6)
        if vendors:
            for vendor in vendors:
                if getattr(vendor, "hidden", False) and not _secrets.shows(
                        tilemap.name, vendor.x, vendor.y, player_pos, vendor_id=getattr(vendor, "vendor_id", None)):
                    continue        # a hidden seller: not drawn until you're in there with them
                screen_x, screen_y = camera.world_to_screen(vendor.x, vendor.y, self.tile_size)
                
                # Offset by viewport position on screen
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y
                
                rect = pygame.Rect(screen_x, screen_y, self.tile_size, self.tile_size)

                sprite = None
                base_path = sprite_base_path(
                    getattr(vendor, "race", None), getattr(vendor, "gender", "male"),
                    getattr(vendor, "appearance_variant", 0))
                # A vendor with a picture of their own (assets/npcs/leaders/<vendor_id>/) draws it,
                # the same override ambient NPCs have below. Onyxhollow's shopkeepers are Dark Iron
                # dwarves with their own figures; without this only the people who do NOT sell
                # anything would have looked like themselves.
                own = f"assets/npcs/leaders/{getattr(vendor, 'vendor_id', '')}"
                if getattr(vendor, "creature_sprite", None):
                    from ui.sprite_loader import get_creature_sprite_by_id
                    sprite = get_creature_sprite_by_id(vendor.creature_sprite, self.tile_size)
                elif os.path.exists(f"{own}/down.png"):
                    sprite = get_npc_sprite(own, "down", tile_height=int(self.tile_size * self.npc_sprite_scale))
                if sprite is None and base_path:
                    sprite = get_npc_sprite(base_path, getattr(vendor, "facing", "down"), tile_height=int(self.tile_size * self.npc_sprite_scale * tall_as(vendor)))
                if sprite is not None:
                    sx = screen_x + (self.tile_size - sprite.get_width()) // 2
                    sy = screen_y + self.tile_size - sprite.get_height()
                    screen.blit(sprite, (sx, sy))
                else:
                    pygame.draw.rect(screen, (200, 150, 50), rect)  # Gold square fallback

                if quest_indicators:
                    self._draw_quest_indicator(screen, quest_indicators.get(vendor.vendor_id),
                                                screen_x, sy if sprite is not None else screen_y)
        
        # Draw recruit NPCs (real human sprite, falling back to the
        # distinct npc_color square if sprite resolution fails)
        if recruits:
            for recruit in recruits:
                rx, ry = _recruit_pos(recruit)
                screen_x, screen_y = camera.world_to_screen(rx, ry, self.tile_size)
                
                # Offset by viewport position on screen
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y
                
                rect = pygame.Rect(screen_x, screen_y, self.tile_size, self.tile_size)

                sprite = None
                tile_h = int(self.tile_size * self.npc_sprite_scale)
                # Each recruit has their own one-direction (facing down) sprite at
                # assets/npcs/recruits/<recruit_id>/down.png; always drawn facing
                # down. Falls back to the generic human variant if it is missing.
                custom = f"assets/npcs/recruits/{recruit.recruit_id}"
                if recruit.recruit_id == "asher":
                    from world.asher import picture
                    custom = picture(custom)
                if os.path.exists(f"{custom}/down.png"):
                    sprite = get_npc_sprite(custom, "down", tile_height=tile_h)
                if sprite is None:
                    base_path = sprite_base_path(
                        getattr(recruit, "race", "human"), getattr(recruit, "gender", "male"),
                        getattr(recruit, "appearance_variant", 0))
                    if base_path:
                        sprite = get_npc_sprite(base_path, getattr(recruit, "facing", "down"), tile_height=tile_h)

                if sprite is not None:
                    sx = screen_x + (self.tile_size - sprite.get_width()) // 2
                    sy = screen_y + self.tile_size - sprite.get_height()
                    screen.blit(sprite, (sx, sy))
                else:
                    # Parse hex color or use default
                    hex_color = recruit.npc_color if hasattr(recruit, 'npc_color') else "#FFFFFF"
                    try:
                        # Convert hex string to RGB tuple
                        hex_color = hex_color.lstrip('#')
                        color = tuple(int(hex_color[i:i+2], 16) for i in (0, 2, 4))
                    except (ValueError, TypeError):
                        color = (255, 255, 255)  # Default white
                    
                    pygame.draw.rect(screen, color, rect)  # Bright distinctive color fallback

        # Draw ambient/flavor NPCs (guards, townsfolk) - real sprite only,
        # no colored-square fallback identity since these have no
        # npc_color field (they're not meant to be attention-grabbing the
        # way a recruit is) - a missing sprite just means nothing draws
        # for that one NPC rather than a jarring flat-color square.
        if ambient_npcs:
            for npc in ambient_npcs:
                screen_x, screen_y = camera.world_to_screen(npc.x, npc.y, self.tile_size)
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y

                # NAMED FIGURES GET THEIR OWN ART. Faction leaders and MerchantTusk live at
                # assets/npcs/leaders/<npc_id>/, checked before the generic race pool, exactly the
                # way recruits override at assets/npcs/recruits/<recruit_id>/. Everyone in that
                # folder was a generic race variant until this art landed - Thrall was orc variant
                # 0 - so the fallback below is the path they all used and still use if a file is
                # missing, which is what lets these land one at a time.
                # sprite_scale: a per-NPC multiplier on top of the global one, for a figure who
                # is meant to read as physically bigger than everyone around him. Kyle,
                # 2026-10-31: "make merchanttusk 2x bigger wherever he is found lol. hes a
                # running joke for my friend who also made a bank alt named that." Data-driven
                # rather than a name check in here, because MerchantTusk is FOUR npc_ids (one
                # banker per city, all the same troll - "dere is only one bank, mon") and a
                # hardcoded list here would be a fifth place to keep them in step. Sprites are
                # bottom-aligned below, so a bigger one grows upward and his feet stay on his
                # tile.
                tile_h = int(self.tile_size * self.npc_sprite_scale
                             * float(getattr(npc, "sprite_scale", 1.0) or 1.0) * tall_as(npc))
                sprite = None
                if getattr(npc, "invisible", False):
                    continue        # your town's board: the board you built is the picture
                prop = getattr(npc, "prop", None)
                if prop:
                    # a thing, not a person (a mailbox): its own image, about a tile and a half tall
                    sprite = self._prop_sprite(prop, int(self.tile_size * 1.5
                                                         * float(getattr(npc, "sprite_scale", 1.0) or 1.0)))
                    if sprite is not None:
                        sx = screen_x + (self.tile_size - sprite.get_width()) // 2
                        sy = screen_y + self.tile_size - sprite.get_height() + 2
                        screen.blit(sprite, (sx, sy))
                    continue
                leader_path = getattr(npc, "art_dir", None) or \
                    f"assets/npcs/leaders/{getattr(npc, 'art_of', None) or getattr(npc, 'npc_id', '')}"
                if "/recruits/asher" in leader_path:
                    from world.asher import picture
                    leader_path = picture(leader_path)
                if os.path.exists(f"{leader_path}/down.png"):
                    sprite = get_npc_sprite(leader_path, getattr(npc, "facing", "down"),
                                            tile_height=tile_h)
                if sprite is None:
                    base_path = sprite_base_path(
                        getattr(npc, "race", "human"), getattr(npc, "gender", "male"),
                        getattr(npc, "appearance_variant", 0))
                    sprite = get_npc_sprite(base_path, getattr(npc, "facing", "down"),
                                            tile_height=tile_h) if base_path else None
                if sprite is not None:
                    sx = screen_x + (self.tile_size - sprite.get_width()) // 2
                    sy = screen_y + self.tile_size - sprite.get_height()
                    screen.blit(sprite, (sx, sy))

                if quest_indicators:
                    self._draw_quest_indicator(screen, quest_indicators.get(npc.npc_id),
                                                screen_x, sy if sprite is not None else screen_y)

        # Draw cave/dungeon fixed spawns (trash + boss). These were
        # previously invisible - CaveSpawnManager tracked exactly where
        # every monster stood (including is_boss), but nothing ever drew
        # them, so a boss chamber looked identical to an empty room until
        # you walked in blind.
        # Draw gathering nodes (herbs, ore) - real per-material icon, same
        # "show what's actually there" treatment as cave_spawns above.
        # icon_id can be None for a material with no cropped art yet
        # (nothing in Phase 1's material set, but future tiers may add
        # entries before their art is ready) - falls soft to no sprite
        # rather than a placeholder square, matching every other
        # sprite-or-nothing fallback in this renderer.
        #
        # Kyle: "the nodes for plants/ore... are too small and hard to
        # see, I want them to stand out" - 2x taller, 1.5x wider than a
        # normal tile (was a flat 1x1 tile_size box). Anchored at
        # bottom-center of the node's actual world tile rather than
        # top-left, so the enlarged sprite grows up and out from its real
        # ground position instead of drifting off to the tile's
        # bottom-right - same anchoring idea as every multi-tile landmark
        # elsewhere in this renderer.
        if gathering_nodes:
            node_w = int(self.tile_size * 1.5)
            node_h = int(self.tile_size * 2)
            for (nx, ny, material_type, icon_id) in gathering_nodes:
                screen_x, screen_y = camera.world_to_screen(nx, ny, self.tile_size)
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y
                # bottom-center anchor: shift left by the extra width/2,
                # shift up by the extra height (so the sprite's bottom
                # edge still sits on the tile's bottom edge, same as
                # before the resize).
                rect = pygame.Rect(
                    screen_x - (node_w - self.tile_size) // 2,
                    screen_y - (node_h - self.tile_size),
                    node_w, node_h)

                if material_type == "fishing_pool":
                    # A pool lies flat on its water tile: a square three tiles across (Kyle: "these pools are tiny and hard to see"),
                    # centred on it, instead of the tall bottom-anchored box a herb or a vein gets.
                    side = int(self.tile_size * 3.0)
                    sheet_path = f"assets/gathering_nodes/fishing_pools/{icon_id}.png"
                    sprite = get_tile_sprite(sheet_path, (0, 0) + self._icon_size(sheet_path), side)
                    if sprite is not None:
                        screen.blit(pygame.transform.smoothscale(sprite, (side, side)),
                                    (screen_x - (side - self.tile_size) // 2,
                                     screen_y - (side - self.tile_size) // 2))
                    continue

                if icon_id:
                    folder = MATERIAL_TYPE_FOLDERS.get(material_type, material_type)
                    sheet_path = f"assets/gathering_nodes/{folder}/{icon_id}.png"
                    # THE WHOLE ICON, whatever size it is. This cropped a fixed 32x32 from the
                    # top-left, and the gem and fish icons are 64x64 - so a fishing spot drew the
                    # top-left quarter of a fish.
                    sprite = get_tile_sprite(sheet_path, (0, 0) + self._icon_size(sheet_path),
                                             max(node_w, node_h))
                    if sprite is not None:
                        scaled = pygame.transform.smoothscale(sprite, (node_w, node_h))
                        screen.blit(scaled, rect)

        if cave_spawns:
            for (sx, sy, is_boss, creature_name) in cave_spawns:
                screen_x, screen_y = camera.world_to_screen(sx, sy, self.tile_size)
                screen_x += viewport_rect.x
                screen_y += viewport_rect.y

                # REAL CREATURE ART FIRST. Trash was a flat (200,60,60) rectangle and bosses
                # shared 8 tinted portraits across 343 of them; creature_sprites resolves a
                # creature by name, then title, then family, and only then by its stat template.
                # Falls through to the old markers when a sprite is missing, so a creature added
                # before its art is a portrait or a red box rather than nothing at all.
                creature_art = None
                if creature_name:
                    template, elite = None, False
                    if creature_manager is not None:
                        cdef = creature_manager.creatures.get(creature_name, {}) or {}
                        template, elite = cdef.get("template"), bool(cdef.get("raid_elite"))
                    creature_art = get_creature_sprite(creature_name, template,
                                                       self.tile_size, bool(is_boss), elite=elite)
                if creature_art is not None:
                    # Standing ON the spawn tile: feet at its bottom edge, centred across it.
                    art_rect = creature_art.get_rect(midbottom=(
                        screen_x + self.tile_size // 2,
                        screen_y + self.tile_size + self.tile_size // 4))
                    screen.blit(creature_art, art_rect)
                elif is_boss:
                    # Real boss portrait (see boss_icons.py), same system
                    # the map screen uses - was a flat red square with a
                    # white X, which read as a broken/missing texture
                    # rather than deliberate placeholder art (Kyle,
                    # 2026-09-09). Sized a bit larger than a normal tile,
                    # same "unmistakable at a glance" goal the old marker
                    # had, just with a real picture instead of a color.
                    template = None
                    if creature_manager is not None and creature_name:
                        creature = creature_manager.creatures.get(creature_name, {})
                        template = creature.get("template")
                    # Dungeon bosses are BIG (Kyle: "boss sprites in dungeon need to be way bigger"):
                    # ~4 tiles, standing on the spawn tile so the feet sit at its bottom edge.
                    icon_size = int(self.tile_size * self.BOSS_ICON_TILES)
                    icon = self._get_boss_icon(template, icon_size)
                    if icon:
                        icon_rect = icon.get_rect(midbottom=(
                            screen_x + self.tile_size // 2,
                            screen_y + self.tile_size + self.tile_size // 4))
                        screen.blit(icon, icon_rect)
                    else:
                        # Icon file failed to load (shouldn't happen with
                        # the full template table - see boss_icons.py -
                        # but fails soft rather than silently drawing
                        # nothing where a boss actually is).
                        pad = 2
                        rect = pygame.Rect(screen_x - pad, screen_y - pad,
                                           self.tile_size + pad * 2, self.tile_size + pad * 2)
                        pygame.draw.rect(screen, (180, 0, 0), rect)
                        pygame.draw.rect(screen, (255, 60, 60), rect, 2)
                else:
                    # No art for this creature yet - the old placeholder, not nothing.
                    rect = pygame.Rect(screen_x, screen_y, self.tile_size, self.tile_size)
                    pygame.draw.rect(screen, (200, 60, 60), rect)  # dull red = trash mob

        if roamers:
            self._draw_roamers(screen, camera, viewport_rect, roamers, player_draw_pos or player_pos)

        # BEHIND A BUILDING. Every character is drawn after every landmark, so somebody standing in
        # the ground a building's picture covers used to stand on its roof. Kyle, 14 Nov: "people
        # behind buildings and exploration is rewarded." A building is drawn again, over the top, when
        # a hidden seller or a hidden cache is behind it (world/secrets.py), so they really are hidden;
        # and see-through when the player is behind it, so you can still see yourself back there.
        self._draw_occluders(screen, camera, viewport_rect, tilemap, player_pos, vendors)
        # THE PATHFINDER'S LANTERN (world/pathfinder.py): carried, it lights the walkable ground two tiles round you,
        # over the rock or trees a hidden passage is drawn as
        self._draw_pathfinder_light(screen, camera, viewport_rect, tilemap, player_pos, player)
        # ENVIRONMENT EFFECTS (docs/archive/environment_effects_art_prompts.md): shade first (multiplied), then the scrolling
        # weather and fog layers and the drifting particles, then light over everything
        # DAY, NIGHT AND WEATHER (world/daylight.py): the hour's color over everything, and the lamps and the windows that come up out of it
        from world import daylight as _daylight
        _out = _daylight.outdoors(getattr(tilemap, "name", None)) and not getattr(tilemap, "is_player_town", False)
        _night = _daylight.dark(tilemap.name) if _out else 0.0
        _spell, _much = _daylight.weather(tilemap.name) if _out else (None, 0.0)
        if _out and any(w["layer"].startswith("wx_") and w["layer"] not in ("wx_sea_spray", "wx_leaf_drift") for w in getattr(tilemap, "weather", None) or ()) and _spell not in ("snow", "blizzard"):
            _spell = None                                       # it's got a weather of its own
        if _night > 0:
            self._draw_night(screen, camera, viewport_rect, tilemap, player_draw_pos or player_pos, _night)
        if _spell and _much > 0:
            _c = int(255 * (1.0 - _daylight.KINDS[_spell].get("dim", 0.0) * _much))
            screen.fill((_c, _c, min(255, _c + 8)), viewport_rect, special_flags=pygame.BLEND_RGB_MULT)
            self._draw_shade(screen, camera, viewport_rect, dict(zip(("layer", "strength"), (_daylight.KINDS[_spell]["shade"][0], _daylight.KINDS[_spell]["shade"][1] * _much))))
        # THE VIOLET CAST of the deep Unmapped (world/unmapped/weird.py): multiplied over the world, under the effects
        _tint = getattr(tilemap, "tint", None)
        if _tint:
            screen.fill(_tint, viewport_rect, special_flags=pygame.BLEND_RGB_MULT)
        _shade = getattr(tilemap, "shade", None)
        for _s in (_shade if isinstance(_shade, list) else [_shade] if _shade else ()):
            self._draw_shade(screen, camera, viewport_rect, _s)
        for _layer in getattr(tilemap, "weather", None) or ():
            if _layer["layer"] == "sky_heat_shimmer" and (_night > 0 or _spell):
                continue                                        # nothing shimmers in the dark or the wet
            self._draw_weather(screen, camera, viewport_rect, _layer)
        if _spell and _much > 0:
            for _layer in _daylight.KINDS[_spell].get("layers", ()):
                self._draw_weather(screen, camera, viewport_rect, dict(_layer, strength=round(_layer["strength"] * _much * (1.0 - .35 * _night), 2)))
        if getattr(tilemap, "glows", None) or _night > 0:
            self._draw_glows(screen, camera, viewport_rect, tilemap, _night)
        if getattr(tilemap, "particles", None):
            self._draw_particles(screen, viewport_rect, tilemap)
        if getattr(tilemap, "life", None):
            self._draw_life(screen, viewport_rect, tilemap)
        if getattr(tilemap, "events", None):
            self._draw_events(screen, viewport_rect, tilemap)
        if _spell and _daylight.KINDS[_spell].get("flash") and _much > .6:
            self._draw_events(screen, viewport_rect, self.LIGHTNING)
        if _sky:
            self._draw_sun(screen, viewport_rect, _sky)
        elif getattr(tilemap, "light", None):
            _k = 1.0 if not _out else (.75 + .5 * _night if "moon" in tilemap.light.get("layer", "") else 1.0 - _night) * (1.0 - .8 * _much if _spell else 1.0)
            if _k > .05:
                self._draw_light(screen, viewport_rect, tilemap.light if _k == 1.0 else dict(tilemap.light, strength=tilemap.light.get("strength", .35) * _k))
        if _out and not _spell:
            _low = _daylight.low_sun()
            if _low:
                self._draw_light(screen, viewport_rect, {"layer": _low[0], "strength": .30 * _low[1], "breathe": 0.0})
        if getattr(tilemap, "overhead", None):
            self._draw_overhead(screen, viewport_rect, tilemap)

        # Draw viewport border
        from ui import theme as _theme
        pygame.draw.rect(screen, _theme.FRAME_INNER, viewport_rect, 2)   # gold keyline (blue and gold, 27 Nov 2026)

    # ------------------------------------------------------------------ the strange ground of the deep Unmapped
    def _draw_stitch(self, screen, camera, viewport_rect, tilemap):
        """A stitched depth (world/unmapped/weird.stitch): the other place's ground, water, rock and roads, painted
        once for the whole map, cut along the tear's smooth curve, and laid over this place; then the tear itself,
        a dark crack with a faint violet glow. Kept on the map after the first frame."""
        ts = self.tile_size
        surf = getattr(tilemap, "_stitch_surf", None)
        if surf is None or getattr(tilemap, "_stitch_ts", None) != ts:
            surf = self._paint_stitch(tilemap, ts)
            tilemap._stitch_surf, tilemap._stitch_ts = surf, ts
        sx, sy = camera.world_to_screen(0, 0, ts)
        screen.blit(surf, (sx + viewport_rect.x, sy + viewport_rect.y))

    def _paint_stitch(self, tilemap, ts):
        st = tilemap.stitch
        W, H = tilemap.width * ts, tilemap.height * ts
        art = pygame.Surface((W, H), pygame.SRCALPHA)
        for c in st["ground"]:
            img = get_landmark_sprite(c["sprite_key"], c["width_tiles"] * ts, c["height_tiles"] * ts)
            if img is not None:
                art.blit(img, (c["anchor_x"] * ts, c["anchor_y"] * ts))
        for kind, layer, ok in (("water", "base", WATER_BASE_TILES), ("obstacle", "collision", {"cliff", "wall", "rock"})):
            grid = st[layer]
            for c in st[kind]:
                img = get_landmark_sprite(c["sprite_key"], c["width_tiles"] * ts, c["height_tiles"] * ts)
                if img is None:
                    continue
                for ty in range(max(0, c["anchor_y"]), min(tilemap.height, c["anchor_y"] + c["height_tiles"])):
                    for tx in range(max(0, c["anchor_x"]), min(tilemap.width, c["anchor_x"] + c["width_tiles"])):
                        if grid[ty][tx] in ok:
                            art.blit(img, (tx * ts, ty * ts), area=pygame.Rect((tx - c["anchor_x"]) * ts,
                                     (ty - c["anchor_y"]) * ts, ts, ts))
        for seg in st["roads"]:
            spr = get_landmark_sprite(seg["sprite_key"], ts, ts)
            if spr is None:
                continue
            x0, y0, x1, y1 = seg["x0"], seg["y0"], seg["x1"], seg["y1"]
            horiz = abs(x1 - x0) > abs(y1 - y0)
            spr = pygame.transform.rotate(spr, 90) if horiz else spr
            steps = max(abs(x1 - x0), abs(y1 - y0), 1)
            for i in range(steps + 1):
                tx = round(x0 + (x1 - x0) * i / steps)
                ty = round(y0 + (y1 - y0) * i / steps)
                art.blit(spr, (tx * ts, ty * ts))
        # the cut: the other place's side of the curve, with a soft edge a few pixels wide
        pts = [(x * ts, y * ts) for x, y in st["curve"]]
        corner = {"left": [(0, H), (0, 0)], "right": [(W, H), (W, 0)],
                  "top": [(W, 0), (0, 0)], "bottom": [(W, H), (0, H)]}[st["side"]]
        if st["side"] in ("left", "right"):
            poly = [(pts[0][0], 0)] + pts + [(pts[-1][0], H)] + corner
        else:
            poly = [(0, pts[0][1])] + pts + [(W, pts[-1][1])] + corner
        mask = pygame.Surface((W, H), pygame.SRCALPHA)
        pygame.draw.polygon(mask, (255, 255, 255, 255), poly)
        small = pygame.transform.smoothscale(mask, (max(1, W // 3), max(1, H // 3)))
        mask = pygame.transform.smoothscale(small, (W, H))
        art.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
        # the tear: a soft violet glow, then a dark crack with a thin bright edge
        glow = pygame.Surface((W, H), pygame.SRCALPHA)
        pygame.draw.lines(glow, (150, 90, 235, 60), False, pts, 14)
        pygame.draw.lines(glow, (180, 125, 255, 90), False, pts, 7)
        glow = pygame.transform.smoothscale(pygame.transform.smoothscale(glow, (max(1, W // 4), max(1, H // 4))),
                                            (W, H))
        art.blit(glow, (0, 0))
        pygame.draw.lines(art, (34, 14, 52, 230), False, pts, 3)
        pygame.draw.aalines(art, (210, 170, 255, 170), False, [(x + 1, y) for x, y in pts])
        return art

    def _draw_unmapped_ground(self, screen, camera, viewport_rect, tilemap, tl, tt, tr, tb):
        """world/unmapped/weird.py: tilemap.void is the ground that has fallen away, ragged holes onto the dark;
        tilemap.seams are violet cracks lying over the ground, `size` tiles square, some mirrored. Both are painted
        once for the whole map, over the ground and roads and under everything standing on them."""
        ts = self.tile_size
        surf = getattr(tilemap, "_strange_surf", None)
        if surf is None or getattr(tilemap, "_strange_ts", None) != ts:
            surf = self._paint_strange_ground(tilemap, ts)
            tilemap._strange_surf, tilemap._strange_ts = surf, ts
        sx, sy = camera.world_to_screen(0, 0, ts)
        screen.blit(surf, (sx + viewport_rect.x, sy + viewport_rect.y))

    _aspects = {}

    def _seam_aspect(self, path):
        """A seam decal's width over its height, so it's drawn unstretched."""
        a = self._aspects.get(path)
        if a is None:
            try:
                w, h = pygame.image.load(path).get_size()
                a = w / float(h)
            except (pygame.error, FileNotFoundError):
                a = 1.0
            self._aspects[path] = a
        return a

    def _paint_strange_ground(self, tilemap, ts):
        import math
        from world.unmapped.weird import blob_radius
        W, H = tilemap.width * ts, tilemap.height * ts
        out = pygame.Surface((W, H), pygame.SRCALPHA)
        for sm in getattr(tilemap, "seams", None) or ():
            n = sm.get("size", 2)
            aspect = self._seam_aspect(sm["art"])
            w, h = (ts * n, max(1, int(ts * n / aspect))) if aspect >= 1 else (max(1, int(ts * n * aspect)), ts * n)
            img = get_landmark_sprite(sm["art"] + ("#mirror" if sm.get("mirror") else ""), w, h)
            if img is not None:
                out.blit(img, (sm["x"] * ts + (ts * n - w) // 2, sm["y"] * ts + (ts * n - h) // 2))
        void = getattr(tilemap, "void", None) or {}
        blobs = void.get("blobs") or ()
        if blobs:
            tex = get_landmark_sprite(void["art"], 512, 512)
            hole = pygame.Surface((W, H), pygame.SRCALPHA)
            if tex is not None:
                for y in range(0, H, 512):
                    for x in range(0, W, 512):
                        hole.blit(tex, (x, y))
            else:
                hole.fill((12, 6, 22, 255))
            mask = pygame.Surface((W, H), pygame.SRCALPHA)
            lip = pygame.Surface((W, H), pygame.SRCALPHA)
            for b in blobs:
                pts = [((b[0] + math.cos(a) * blob_radius(b, a)) * ts, (b[1] + math.sin(a) * blob_radius(b, a)) * ts)
                       for a in (i * math.tau / 72 for i in range(72))]
                pygame.draw.polygon(mask, (255, 255, 255, 255), pts)
                # the broken edge: a dark rim inside the hole, and the lip of the ground catching a little light
                pygame.draw.polygon(lip, (20, 8, 30, 150), pts, 9)
                pygame.draw.lines(lip, (120, 80, 170, 110), True, pts, 2)
            small = pygame.transform.smoothscale(mask, (max(1, W // 2), max(1, H // 2)))
            mask = pygame.transform.smoothscale(small, (W, H))
            hole.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MULT)
            # the rims first and the dark over them, so where two holes run together only the outer edge shows
            out.blit(lip, (0, 0))
            out.blit(hole, (0, 0))
        return out

    # ------------------------------------------------------------------ the sky
    # docs/worldtree_brief.md, "How it's drawn": a sky map stands over the cloud sea. Its baked ground is see-through
    # where the land ends (tools/bake_ashenvale.sky_cut), and under it the renderer paints three layers: the far cloud
    # sea (one of BK1's five moods), scrolled slower than the camera so the islands hang high above it and drifting a
    # little on its own; the near wisps, blended over it a little faster; and, over everything, BK6's golden sun from
    # the top-right corner. tilemap.sky = {"far": "sky_far_gold", "parallax": 0.35, "drift": 6, "wisps": 0.55,
    # "sun": 0.55, "far_tiles": 10}; every key optional.
    SKY_DIR = "assets/tiles/sky/backdrop/"
    _sky_cache = {}

    # CONTACT SHADOWS ON SKY MAPS. Kyle, 21 Nov 2026, on the Sunward Crown's cloud: "right now it looks like im out of
    # bounds... if we use cloud tiles they need to LOOK solid". A soft dark ellipse under everyone and everything
    # standing on a sky map puts their weight on the ground, so the cloud under them reads as a floor. Drawn once,
    # before the props and the people, so every one of them stands on its own shadow.
    def _shadow(self, w, h):
        key = ("contact_shadow", w, h)
        surf = self._sky_cache.get(key)
        if surf is None:
            surf = pygame.Surface((w, h), pygame.SRCALPHA)
            steps = 7
            for i in range(steps):
                f = 1 - i / steps
                r = pygame.Rect(0, 0, max(2, int(w * f)), max(2, int(h * f)))
                r.center = (w // 2, h // 2)
                pygame.draw.ellipse(surf, (34, 28, 54, 34), r)
            self._sky_cache[key] = surf
        return surf

    def _draw_pathfinder_light(self, screen, camera, viewport_rect, tilemap, player_pos, player):
        if not player_pos:
            return
        try:
            from world import pathfinder
            if not pathfinder.owns_lantern(player):
                return
            tiles = pathfinder.lit_tiles(tilemap, int(player_pos[0]), int(player_pos[1]))
        except Exception:
            return
        ts = self.tile_size
        cache = getattr(self, "_pathfinder_light_cache", None)
        if cache is None or cache["ts"] != ts:
            ring = pygame.Surface((ts, ts), pygame.SRCALPHA)
            pygame.draw.rect(ring, (170, 205, 230, 80), (1, 1, ts - 2, ts - 2), 1, border_radius=max(2, ts // 6))
            self._pathfinder_light_cache = cache = {"ts": ts, "ring": ring, "glow": {}}
        for x, y, strength in tiles:
            sx, sy = camera.world_to_screen(x, y, ts)
            sx += viewport_rect.x
            sy += viewport_rect.y
            if not viewport_rect.colliderect(pygame.Rect(sx, sy, ts, ts)):
                continue
            key = round(strength, 1)
            glow = cache["glow"].get(key)
            if glow is None:
                # warm lantern light, added to whatever is drawn there (rock and trees included)
                glow = pygame.Surface((ts, ts))
                glow.fill((int(52 * key), int(48 * key), int(30 * key)))
                cache["glow"][key] = glow
            screen.blit(glow, (sx, sy), special_flags=pygame.BLEND_RGB_ADD)
            screen.blit(cache["ring"], (sx, sy))

    def _draw_contact_shadows(self, screen, camera, viewport_rect, tilemap, player_pos, vendors, recruits, npcs):
        ts = self.tile_size
        people = [(getattr(o, "x", None), getattr(o, "y", None)) for o in (vendors or []) + (npcs or [])]
        people += [_recruit_pos(r) for r in (recruits or [])]
        if player_pos:
            people.append((player_pos[0], player_pos[1]))
        body = self._shadow(int(ts * 0.95), int(ts * 0.38))
        for x, y in people:
            if x is None or y is None:
                continue
            sx, sy = camera.world_to_screen(x, y, ts)
            sx += viewport_rect.x
            sy += viewport_rect.y
            if not viewport_rect.colliderect(pygame.Rect(sx - ts, sy - ts, ts * 3, ts * 3)):
                continue
            screen.blit(body, (sx + (ts - body.get_width()) // 2, sy + ts - body.get_height() * 2 // 3))
        for lm in getattr(tilemap, "landmarks", []):
            key = str(lm.get("sprite_key", ""))
            if "cave_entrances/" in key or lm.get("match_ground"):
                continue
            w_t, h_t = lm["width_tiles"], lm["height_tiles"]
            sx, sy = camera.world_to_screen(lm["anchor_x"], lm["anchor_y"], ts)
            sx += viewport_rect.x
            sy += viewport_rect.y
            if (sx + w_t * ts < viewport_rect.left or sx > viewport_rect.right
                    or sy + h_t * ts < viewport_rect.top or sy > viewport_rect.bottom + ts):
                continue
            w = int(w_t * ts * 0.72)
            h = max(int(ts * 0.5), int(w * 0.28))
            sh = self._shadow(w, h)
            screen.blit(sh, (sx + (w_t * ts - w) // 2, sy + h_t * ts - h * 2 // 3))

    def _sky_layer(self, name, size, strength=1.0):
        key = (name, size, round(strength, 2))
        surf = self._sky_cache.get(key)
        if surf is None and key not in self._sky_cache:
            surf = get_landmark_sprite(f"{self.SKY_DIR}{name}.png", size[0], size[1])
            if surf is not None and strength < 0.999:
                surf = surf.copy()
                k = int(255 * max(0.0, strength))
                surf.fill((k, k, k), special_flags=pygame.BLEND_MULT)    # dimmer light: black stays black
            self._sky_cache[key] = surf
        return surf

    def _tile_layer(self, screen, viewport_rect, surf, ox, oy, flags=0):
        w, h = surf.get_size()
        x0 = viewport_rect.x - int(ox % w)
        y0 = viewport_rect.y - int(oy % h)
        for y in range(y0, viewport_rect.bottom, h):
            for x in range(x0, viewport_rect.right, w):
                screen.blit(surf, (x, y), special_flags=flags)

    def _draw_sky(self, screen, camera, viewport_rect, sky):
        cam_left, cam_top = camera.get_viewport_bounds()[:2]
        t = pygame.time.get_ticks() / 1000.0
        size = int(self.tile_size * sky.get("far_tiles", 10))
        prev = screen.get_clip()
        screen.set_clip(viewport_rect)
        # LAYERS OF TREES. Kyle, 28 Nov 2026, on the Gilded Canopy: "rather than having bridges over the clouds, we can
        # have them appearing like they're over golden forests", "So it looks like layers of trees". sky["layers"] is a
        # list drawn back to front in place of the single far layer: {"name", "tiles", "parallax", "drift", "mist"},
        # each tiled at its own size and scrolled at its own speed, so the near crowns slide over the far ones as the
        # camera moves. "mist" (0-1) adds a pass of the sky's wisps over that layer, the air between it and the next.
        layers = sky.get("layers")
        if layers:
            for i, lay in enumerate(layers):
                ls = int(self.tile_size * lay.get("tiles", 10))
                surf = self._sky_layer(lay["name"], (ls, ls))
                if surf is not None:
                    par = lay.get("parallax", 0.35)
                    self._tile_layer(screen, viewport_rect, surf, cam_left * par + t * lay.get("drift", 0.0),
                                     cam_top * par)
                mist = lay.get("mist", 0.0)
                if mist:
                    # "mist_layer": the sea's haze between its depth layers (world/underwater_effects.py)
                    wl = self._sky_layer(lay.get("mist_layer", "sky_wisps"), (int(ls * 1.6), int(ls * 1.6)), mist)
                    if wl is not None:
                        par = lay.get("parallax", 0.35) + 0.06
                        self._tile_layer(screen, viewport_rect, wl, cam_left * par + t * (5.0 + 3.0 * i),
                                         cam_top * par + t * 1.2 + i * 97, flags=pygame.BLEND_ADD)
            screen.set_clip(prev)
            return
        far = self._sky_layer(sky.get("far", "sky_far_gold"), (size, size))
        if far is not None:
            par = sky.get("parallax", 0.35)
            self._tile_layer(screen, viewport_rect, far, cam_left * par + t * sky.get("drift", 6.0), cam_top * par)
        wisps = sky.get("wisps", 0.55)
        if wisps:
            wl = self._sky_layer("sky_wisps", (int(size * 1.3), int(size * 1.3)), wisps)
            if wl is not None:
                par = sky.get("wisp_parallax", 0.6)
                self._tile_layer(screen, viewport_rect, wl, cam_left * par + t * sky.get("wisp_drift", 14.0),
                                 cam_top * par + t * 2.0, flags=pygame.BLEND_ADD)
        screen.set_clip(prev)

    def _draw_sun(self, screen, viewport_rect, sky):
        # Kyle, 21 Nov 2026: "drop the overall lighting effect by about 20% - its fun to start but gets glaring"
        sun = sky.get("sun", 0.55) * 0.8
        if not sun:
            return
        surf = self._sky_layer("sun_rays", (viewport_rect.width, viewport_rect.height), sun)
        if surf is not None:
            screen.blit(surf, viewport_rect.topleft, special_flags=pygame.BLEND_ADD)

    # LIGHT ON THE GROUND (Kyle, 21 Nov 2026: "I do like the sunbeams you're doing in the sky too. Are visual things like
    # that in zones easy to do? They give a sense of depth"). Any map can carry tilemap.light = {"layer": "sun_rays",
    # "strength": 0.35, "breathe": 0.15}: a screen-space light overlay from assets/tiles/sky/backdrop/, added over the
    # world the way the sky maps' sun is, breathing slowly so the beams feel like weather and not a sticker.
    EFFECTS_DIR = "assets/effects/"

    def _effect(self, folder, name, size, strength=1.0, toward=(0, 0, 0), floor=0.0):
        """An effect image at a size, faded toward black (light, added) or white (shade, multiplied) by strength.

        floor (0 to 1) takes that much off every pixel of an added layer first, so the faint haze between a fog's wisps
        goes to nothing and only the wisps themselves are added. Kyle, 21 Nov 2026: weather effects "supplement zones
        but NOT dominate them. They should complement the zone"; without a floor a fog layer greys the whole screen."""
        key = (folder, name, size, round(strength, 2), toward, round(floor, 2))
        surf = self._sky_cache.get(key)
        if surf is None and key not in self._sky_cache:
            import os
            path = f"{self.EFFECTS_DIR}{folder}/{name}.png"
            if not os.path.exists(path):
                path = f"{self.SKY_DIR}{name}.png"          # the sky's own sun rays live there
            surf = get_landmark_sprite(path, size[0], size[1])
            if surf is not None and floor > 0 and toward == (0, 0, 0):
                surf = surf.copy()
                f = int(255 * min(1.0, floor))
                surf.fill((f, f, f), special_flags=pygame.BLEND_SUB)
                # stretch what's left back up, so the wisps keep their brightness
                gain = 255.0 / max(1, 255 - f)
                while gain > 1.01:
                    step = min(gain, 2.0)
                    copy = surf.copy()
                    k = int(255 * (step - 1.0))
                    copy.fill((k, k, k), special_flags=pygame.BLEND_MULT)
                    surf.blit(copy, (0, 0), special_flags=pygame.BLEND_ADD)
                    gain /= step
            if surf is not None and strength < 0.999:
                surf = surf.copy()
                if toward == (0, 0, 0):
                    k = int(255 * max(0.0, strength))
                    surf.fill((k, k, k), special_flags=pygame.BLEND_MULT)
                else:
                    # toward white: s * img + (1 - s) * white
                    k = int(255 * max(0.0, strength))
                    surf.fill((k, k, k), special_flags=pygame.BLEND_MULT)
                    w = 255 - k
                    surf.fill((w, w, w), special_flags=pygame.BLEND_ADD)
            self._sky_cache[key] = surf
        return surf

    def _draw_shade(self, screen, camera, viewport_rect, shade):
        """tilemap.shade = {"layer": "shade_canopy_dapple", "strength": 0.5, "tile": 12, "drift": (3, 1)}: multiplied
        over the screen. With "tile" (its size in tiles) it repeats across the ground and moves with it, drifting
        slowly the way leaf shadow and cloud shadow do; without, it's a vignette fixed to the screen."""
        import time
        k = float(shade.get("strength", 0.5))
        if shade.get("tile"):
            size = int(self.tile_size * shade["tile"])
            surf = self._effect("shade", shade["layer"], (size, int(size * 0.66)), k, toward=(255, 255, 255))
            if surf is not None:
                dx, dy = shade.get("drift", (2.0, 0.6))
                t = time.time()
                self._tile_layer(screen, viewport_rect, surf, camera.camera_x + t * dx, camera.camera_y + t * dy,
                                 flags=pygame.BLEND_MULT)
        else:
            surf = self._effect("shade", shade["layer"], (viewport_rect.width, viewport_rect.height), k,
                                toward=(255, 255, 255))
            if surf is not None:
                screen.blit(surf, viewport_rect.topleft, special_flags=pygame.BLEND_MULT)

    def _draw_weather(self, screen, camera, viewport_rect, layer):
        """One scrolling layer: {"layer": "wx_rain_light", "strength": 0.6, "tile": 14, "speed": (-60, 240),
        "parallax": 1.0}. Added over the screen, scrolling at its own speed on top of the camera's."""
        import time
        size = int(self.tile_size * layer.get("tile", 14))
        surf = self._effect(layer.get("folder", "weather"), layer["layer"], (size, int(size * 0.66)),
                            float(layer.get("strength", 0.5)), floor=float(layer.get("floor", 0.0)))
        if surf is None:
            return
        sx, sy = layer.get("speed", (0, 0))
        par = layer.get("parallax", 1.0)
        t = time.time()
        self._tile_layer(screen, viewport_rect, surf, camera.camera_x * par - t * sx, camera.camera_y * par - t * sy,
                         flags=pygame.BLEND_ADD)

    _particle_state = {}

    def _draw_particles(self, screen, viewport_rect, tilemap):
        """tilemap.particles = {"sprites": ["p_leaf_maple", ...], "count": 16, "size": 0.6, "fall": 40, "wind": 18,
        "sway": 26, "spin": 90}: things drifting down the screen (leaves, petals, snow, motes). Sizes in tiles, speeds
        in pixels a second. Screen-space, so they read as weather in the air above you. "beat": 3.2 makes it fall in pulses that many
        seconds apart, and "hold": (150, 8) hangs it all still in the air for eight seconds in every hundred and fifty."""
        import math
        import random
        import time
        cfg = tilemap.particles
        now = time.time()
        st = self._particle_state.get(tilemap.name)
        w, h = viewport_rect.width, viewport_rect.height
        # (cfg too: a friend's town is the same zone name with a different biome's weather, world/town/visit.py)
        if st is None or st.get("size") != (w, h) or st.get("cfg") is not cfg:
            rnd = random.Random(hash(tilemap.name) & 0xFFFF)
            sprites = []
            for name in cfg.get("sprites", []):
                px = max(6, int(self.tile_size * cfg.get("size", 0.6)))
                img = get_landmark_sprite(f"{self.EFFECTS_DIR}particles/{name}.png", px, px)
                if img is not None:
                    # eight turns of each sprite, made once
                    sprites.append([pygame.transform.rotate(img, a) for a in range(0, 360, 45)])
            parts = [[rnd.uniform(0, w), rnd.uniform(0, h), rnd.uniform(0, 6.28), rnd.uniform(0.7, 1.3),
                      rnd.randrange(max(1, len(sprites)))] for _ in range(int(cfg.get("count", 16)))]
            st = {"size": (w, h), "t": now, "sprites": sprites, "parts": parts, "cfg": cfg}
            self._particle_state[tilemap.name] = st
        if not st["sprites"]:
            return
        clip = screen.get_clip()
        screen.set_clip(viewport_rect)
        dt = min(0.1, now - st["t"])
        st["t"] = now
        fall, wind, sway = cfg.get("fall", 40.0), cfg.get("wind", 18.0), cfg.get("sway", 26.0)
        spin = cfg.get("spin", 90.0)
        if cfg.get("beat"):                                 # it comes down in beats, and "hold": (every, for how long) it stops where it is
            every, lasts = cfg.get("hold", (0, 0))
            if every and now % every < lasts:
                dt = 0.0
                now -= now % every
            fall *= 0.12 + 1.76 * math.sin(math.pi * now / cfg["beat"]) ** 4
        for p in st["parts"]:
            p[2] += dt * 1.3 * p[3]
            p[0] += (wind + math.sin(p[2]) * sway) * dt * p[3]
            p[1] += fall * dt * p[3]
            if p[1] > h + 20 or p[1] < -30 or p[0] < -30 or p[0] > w + 30:
                # back in at the edge it's coming from: the top for things that fall, the bottom for things that rise
                p[0], p[1] = random.uniform(-20, w), (-20 if fall >= 0 else h + 20)
            turns = st["sprites"][p[4] % len(st["sprites"])]
            img = turns[int((now * spin * p[3] / 45.0) + p[4]) % len(turns)]
            screen.blit(img, (viewport_rect.x + p[0] - img.get_width() // 2, viewport_rect.y + p[1] - img.get_height() // 2))
        screen.set_clip(clip)

    # LIGHT FROM THINGS THAT GIVE LIGHT. tilemap.glows = {"strength": 0.8}: every lantern, brazier, campfire, cauldron
    # and lit window on the map throws a soft pool of its own colour, added over the gloom, so a dark zone has warm
    # places in it. Which props glow and how is GLOW_KINDS, matched on the prop's art name, so new maps light themselves.
    #: (words in the art name, colour, radius in tiles, how high up the prop the light sits, 0 top to 1 bottom)
    GLOW_KINDS = (
        (("fel_brazier", "fel_fire", "fel_crystal", "fel_lamp", "fel_pylon", "fel_obelisk", "fel_mushroom",
          "fel_bonfire"), (90, 230, 60), 3.2, 0.35),
        (("plague_cauldron", "plague_vat", "plague_brazier"), (140, 220, 50), 3.0, 0.45),
        (("moon_lantern", "moonwell", "moon_lamp", "wisp_lamp", "moon_rune"), (120, 170, 255), 3.0, 0.3),
        (("glow_mushroom", "mushroom_ring", "glowcap"), (60, 220, 200), 2.4, 0.6),
        (("glow_coral", "coral_cluster"), (70, 210, 255), 2.2, 0.55),
        (("lightning_core", "thunder_tower", "storm_pillar", "lightning_stump", "spark"), (150, 190, 255), 2.8, 0.35),
        (("lava_pool", "lava_fissure", "lava_well", "slag_pool", "magma"), (255, 120, 40), 3.6, 0.5),
        (("void_crystal",), (170, 100, 255), 2.4, 0.5),
        (("crystal_blue", "crystal_cyan", "crystal_spire", "crystal_float", "lattice", "crystal_1", "crystal_2",
          "crystal_3", "crystal_shard", "crystal_pillar", "ice_crystal"), (120, 200, 255), 2.2, 0.5),
        (("lantern", "lamp_post", "lamppost", "channel_marker", "sconce", "candle", "candelabra", "lamp", "harbour_lamp"),
         (255, 180, 90), 2.6, 0.25),
        (("brazier", "bonfire", "campfire", "fire_basket", "fire_pit", "firepit", "pyre", "torch", "hearth", "forge", "beacon"),
         (255, 140, 50), 3.4, 0.55),
    )
    #: a word in the name that recolours whatever kind of light it is: a spirit brazier burns blue, a fel torch green
    GLOW_TINTS = (
        (("fel",), (90, 230, 60)),
        (("spirit", "blue", "frost", "ice", "moon"), (110, 170, 255)),
        (("void", "shadow", "twilight"), (170, 90, 255)),
        (("plague",), (140, 220, 50)),
        (("holy", "sun_"), (255, 220, 140)),
    )
    #: words that mean the fire's out (a burned pyre, an unlit brazier), whatever else the name says
    GLOW_NEVER = ("unlit", "burned", "burnt", "extinguished", "cold_", "_out", "_dim", "dim_", "dead_", "ashes")
    _glow_tex = {}

    @classmethod
    def _glow_spec(cls, sprite_key, own=()):
        """own: a map's own kinds (tilemap.glows["kinds"], same shape as GLOW_KINDS), tried first, so the Underdark
        can light its own mushrooms and crystals in their own colours."""
        name = sprite_key.rsplit("/", 1)[-1].lower()
        if any(w in name for w in cls.GLOW_NEVER):
            return None
        for words, colour, radius, height in tuple(own):
            if any(w in name for w in words):
                return (colour, radius, height) if colour else None     # a map's kind with no colour: stays dark
        for words, colour, radius, height in cls.GLOW_KINDS:
            if any(w in name for w in words):
                for tint_words, tint in cls.GLOW_TINTS:
                    if any(t in name for t in tint_words):
                        colour = tint
                        break
                return colour, radius, height
        return None

    def _glow_surface(self, colour, radius_px, strength):
        key = (colour, radius_px, round(strength, 2))
        surf = self._glow_tex.get(key)
        if surf is None:
            import numpy as np
            d = radius_px * 2
            yy, xx = np.mgrid[0:d, 0:d].astype(np.float32)
            r = np.sqrt((xx - radius_px) ** 2 + (yy - radius_px) ** 2) / radius_px
            fall = np.clip(1.0 - r, 0.0, 1.0) ** 2.2 * strength            # bright at the source, gone at the rim
            rgb = (fall[..., None] * np.array(colour, np.float32)[None, None, :]).astype(np.uint8)
            surf = pygame.surfarray.make_surface(rgb.transpose(1, 0, 2))
            self._glow_tex[key] = surf
        return surf

    def _glow_centre(self, lm, height):
        """Where on the prop the light comes from: the middle of its brightest pixels (the lit cap, the crystal, the
        flame), so the glow sits on the light whatever shape the art is. Falls back to `height` down the box."""
        w, h = lm["width_tiles"], lm["height_tiles"]
        fallback = (lm["anchor_x"] + w / 2.0, lm["anchor_y"] + h * height)
        try:
            import numpy as np
            sprite = get_landmark_sprite(lm["sprite_key"], int(w * self.tile_size), int(h * self.tile_size))
            if sprite is None:
                return fallback
            rgb = pygame.surfarray.array3d(sprite).astype(np.float32)
            alpha = pygame.surfarray.array_alpha(sprite).astype(np.float32) / 255.0
            lum = (rgb.max(axis=2) / 255.0) * alpha
            if lum.max() <= 0:
                return fallback
            cut = np.quantile(lum[alpha > 0.5], 0.9) if (alpha > 0.5).any() else lum.max() * 0.9
            wgt = np.where(lum >= cut, lum, 0.0)
            tot = wgt.sum()
            if tot <= 0:
                return fallback
            xs = np.arange(wgt.shape[0])[:, None]
            ys = np.arange(wgt.shape[1])[None, :]
            cx, cy = (wgt * xs).sum() / tot, (wgt * ys).sum() / tot
            return lm["anchor_x"] + cx / self.tile_size, lm["anchor_y"] + cy / self.tile_size
        except Exception:
            return fallback

    class LIGHTNING:
        """A thunderstorm's own flashes, for _draw_events."""
        name = "a thunderstorm"
        events = [{"layer": "sky_lightning_flash", "every": (12, 30), "dur": .7, "strength": .2, "flash": True}, {"layer": "sky_lightning_a", "every": (30, 70), "dur": .6, "strength": .5, "flash": True},
                  {"layer": "sky_lightning_b", "every": (40, 90), "dur": .6, "strength": .5, "flash": True}]

    def _lit_windows(self, art, lit, w, h, mul, dark):
        """What a building adds to the night, or None. With lit art it's whatever's brighter in that than in the dark one: the windows, the lamps and what
        they fall on. Without, it's the panes that were painted yellow to begin with, and a little of them spilling out."""
        day = get_landmark_sprite(art, w, h)
        if day is None:
            return None
        glow = pygame.Surface((w, h))
        k = int(255 * dark)
        if lit:
            glow.blit(get_landmark_sprite(lit, w, h), (0, 0))
            under = pygame.Surface((w, h))
            under.blit(day, (0, 0))
            under.fill(tuple(min(255, c + 45) for c in mul), special_flags=pygame.BLEND_MULT)
            glow.blit(under, (0, 0), special_flags=pygame.BLEND_SUB)
            glow.fill((k, int(k * .92), int(k * .72)), special_flags=pygame.BLEND_MULT)
            return glow
        import numpy as np
        glow.blit(day, (0, 0))
        px = pygame.surfarray.array3d(glow).astype(np.float32)
        r, g, b = px[..., 0], px[..., 1], px[..., 2]
        pane = np.clip((r - 205) / 30, 0, 1) * np.clip((g - 125) / 30, 0, 1) * np.clip((r - b - 90) / 40, 0, 1)
        if not .002 < pane.mean() < .10:                    # none, or it's a yellow building
            return None
        pygame.surfarray.blit_array(glow, (px * pane[..., None] * dark * .8).astype(np.uint8))
        small = pygame.transform.smoothscale(glow, (max(1, w // 14), max(1, h // 14)))
        halo = pygame.transform.smoothscale(small, (w, h))
        glow.blit(halo, (0, 0), special_flags=pygame.BLEND_ADD)
        return glow

    def _draw_night(self, screen, camera, viewport_rect, tilemap, hero, dark):
        """The open world after dark (world/daylight.py): everything goes night blue, then the lit windows of whatever's been painted with some
        (assets/buildings/*_night.png) come up over it, and a little light goes round with you."""
        from world import daylight
        from world.town.night import night_art
        mul = daylight.multiply(dark)
        screen.fill(mul, viewport_rect, special_flags=pygame.BLEND_RGB_MULT)
        clip = screen.get_clip()
        screen.set_clip(viewport_rect)
        cache = self.__dict__.setdefault("_windows", {})
        for lm in getattr(tilemap, "landmarks", ()):
            art = lm.get("sprite_key", "")
            if lm.get("rotation") or not art.startswith("assets/buildings/") or lm["width_tiles"] < 3:
                continue
            sx, sy = camera.world_to_screen(lm["anchor_x"], lm["anchor_y"], self.tile_size)
            w, h = int(lm["width_tiles"] * self.tile_size), int(lm["height_tiles"] * self.tile_size)
            at = pygame.Rect(viewport_rect.x + sx, viewport_rect.y + sy, w, h)
            if not at.colliderect(viewport_rect):
                continue
            key = (art, w, h, dark)
            if key not in cache:
                if len(cache) > 200:
                    cache.clear()
                cache[key] = self._lit_windows(art, night_art(art), w, h, mul, dark)
            glow = cache[key]
            if glow is None:
                continue
            screen.blit(glow, at.topleft, special_flags=pygame.BLEND_ADD)
        for mark in list(self.__dict__.get("_marked", ())):          # who's got work for you is as plain at midnight as at noon
            self._draw_quest_indicator(screen, *mark)
        if hero:
            sx, sy = camera.world_to_screen(hero[0] + .5, hero[1] + .5, self.tile_size)
            r = int(self.tile_size * 4.5)
            screen.blit(self._glow_surface((150, 116, 70), r, round(.34 * dark, 1)), (viewport_rect.x + sx - r, viewport_rect.y + sy - r), special_flags=pygame.BLEND_ADD)
        screen.set_clip(clip)

    def _draw_glows(self, screen, camera, viewport_rect, tilemap, dark=0.0):
        spots = getattr(tilemap, "_glow_spots", None)
        if spots is None:
            spots = []
            for lm in getattr(tilemap, "landmarks", []):
                spec = self._glow_spec(lm.get("sprite_key", ""), (getattr(tilemap, "glows", None) or {}).get("kinds", ()))
                if spec:
                    colour, radius, height = spec
                    gx, gy = self._glow_centre(lm, height)
                    spots.append((gx, gy, colour, radius))
            tilemap._glow_spots = spots
        if not spots:
            return
        k = float((getattr(tilemap, "glows", None) or {}).get("strength", 0.8 if dark else 0.0)) + round(.35 * dark, 1)
        clip = screen.get_clip()
        screen.set_clip(viewport_rect)
        for gx, gy, colour, radius in spots:
            sx, sy = camera.world_to_screen(gx, gy, self.tile_size)
            rp = int(radius * self.tile_size)
            x, y = viewport_rect.x + sx - rp, viewport_rect.y + sy - rp
            if x > viewport_rect.right or y > viewport_rect.bottom or x + 2 * rp < viewport_rect.x \
                    or y + 2 * rp < viewport_rect.y:
                continue
            screen.blit(self._glow_surface(tuple(colour), rp, k), (x, y), special_flags=pygame.BLEND_ADD)
        screen.set_clip(clip)

    # SKY EVENTS (EFX10). tilemap.events = [{"layer": "sky_shooting_stars", "every": (25, 50), "dur": 1.6,
    # "strength": 0.6}, ...]: now and then a light overlay fades in and out over the screen, a few shooting stars over
    # Moonglade or a lightning flash over a storm. Nothing moves; it shows and goes. "flash": true makes it snap on and
    # fade (lightning) instead of rising and falling.
    _event_state = {}

    def _draw_events(self, screen, viewport_rect, tilemap):
        import math
        import random
        import time
        now = time.time()
        states = self._event_state.setdefault(tilemap.name, {})
        for i, ev in enumerate(tilemap.events):
            st = states.get(i)
            lo, hi = ev.get("every", (25, 50))
            if st is None:
                st = states[i] = {"at": now + random.uniform(lo * 0.3, hi * 0.6)}
            u = (now - st["at"]) / float(ev.get("dur", 1.5))
            if u < 0:
                continue
            if u >= 1:
                st["at"] = now + random.uniform(lo, hi)
                continue
            shape = (1 - u) ** 2 if ev.get("flash") else math.sin(math.pi * u)
            k = round(float(ev.get("strength", 0.6)) * shape * 10) / 10
            if k <= 0:
                continue
            surf = self._effect("light", ev["layer"], (viewport_rect.width, viewport_rect.height), k)
            if surf is not None:
                screen.blit(surf, viewport_rect.topleft, special_flags=pygame.BLEND_ADD)

    # AMBIENT LIFE AND FLYOVER SHADOWS (EFX8). tilemap.life = {"flyers": ["life_crow", "shadow_hawk"], "every": (9, 20),
    # "size": 1.4, "speed": 70}: now and then one thing crosses the screen, a bird over you or the shadow of something big
    # much higher up. One at a time, so it stays a surprise. Shadows are drawn see-through; the creatures that are painted
    # from above (UP_FACING) are turned to face where they're going, and the rest are flipped to.
    LIFE_UP_FACING = {"shadow_dragon", "shadow_wyvern", "shadow_hawk", "life_vulture", "life_butterfly_blue",
                      "life_monarch", "life_moth", "life_bats", "life_bees"}
    #: a few of them together in one picture, so drawn bigger to keep each one readable
    LIFE_GROUPS = {"life_bats", "life_bees", "life_geese", "life_parrots", "life_fish_school", "shadow_flock",
                   "life_ghost_herd"}
    _life_state = {}

    def _draw_life(self, screen, viewport_rect, tilemap):
        import math
        import random
        import time
        cfg = tilemap.life
        now = time.time()
        st = self._life_state.get(tilemap.name)
        if st is None:
            # the first one is already on its way across when you arrive
            st = {"next": now, "fly": None, "first": True}
            self._life_state[tilemap.name] = st
        w, h = viewport_rect.width, viewport_rect.height
        if st["fly"] is None and now >= st["next"] and cfg.get("flyers"):
            name = random.choice(cfg["flyers"])
            shadow = name.startswith("shadow_")
            size = self.tile_size * cfg.get("size", 1.4) * (2.6 if shadow else 1.5 if name in self.LIFE_GROUPS else 1.0)
            img = get_landmark_sprite(f"{self.EFFECTS_DIR}life/{name}.png", int(size), int(size))
            if img is not None:
                left = random.random() < 0.5
                y0, y1 = random.uniform(0.1, 0.9) * h, random.uniform(0.1, 0.9) * h
                x0, x1 = (-size, w + size) if left else (w + size, -size)
                ang = math.degrees(math.atan2(-(y1 - y0), x1 - x0))
                if name in self.LIFE_UP_FACING:
                    img = pygame.transform.rotate(img, ang - 90)
                elif not left:
                    img = pygame.transform.flip(img, True, False)
                if shadow:
                    img = img.copy()
                    img.set_alpha(int(cfg.get("shadow_alpha", 95)))
                speed = cfg.get("speed", 70.0) * (1.8 if shadow else 1.0)
                dur = math.hypot(x1 - x0, y1 - y0) / max(1.0, speed)
                start = now - (dur * 0.35 if st["first"] else 0.0)
                st["fly"] = {"img": img, "a": (x0, y0), "b": (x1, y1), "t0": start, "dur": dur,
                             "bob": 0.0 if shadow else 6.0}
            st["first"] = False
        fly = st["fly"]
        if fly is None:
            return
        u = (now - fly["t0"]) / fly["dur"]
        if u >= 1.0:
            st["fly"] = None
            lo, hi = cfg.get("every", (9, 20))
            st["next"] = now + random.uniform(lo, hi)
            return
        x = fly["a"][0] + (fly["b"][0] - fly["a"][0]) * u
        y = fly["a"][1] + (fly["b"][1] - fly["a"][1]) * u + math.sin(now * 3.0) * fly["bob"]
        img = fly["img"]
        clip = screen.get_clip()
        screen.set_clip(viewport_rect)
        screen.blit(img, (viewport_rect.x + x - img.get_width() // 2, viewport_rect.y + y - img.get_height() // 2))
        screen.set_clip(clip)

    # SOMETHING PASSING OVERHEAD (Kyle, 10 Dec 2026: "A large shadow going overhead once in a while", "Where the screen
    # darkens a bit", "Shadows get bigger the further down we go"). tilemap.overhead = {"shapes": ["shadow_sea_shark"],
    # "every": (90, 180), "dur": (9, 13), "size": 1.15, "alpha": 0.5, "dim": 0.2}: now and then one silhouette (size
    # is a fraction of the view's width; a shape can carry its own as ["shadow_sea_ray", 0.6]) glides right across the
    # view, and the whole view darkens as it passes, deepest when it's overhead.
    # Drawn over the light, so it blocks the rays too. Silent, like the leviathans it belongs to.
    _overhead_state = {}

    def _draw_overhead(self, screen, viewport_rect, tilemap):
        import math
        import random
        import time
        cfg = tilemap.overhead
        now = time.time()
        st = self._overhead_state.get(tilemap.name)
        if st is None:
            lo, hi = cfg.get("first", (25, 70))
            st = {"next": now + random.uniform(lo, hi), "pass": None}
            self._overhead_state[tilemap.name] = st
        w, h = viewport_rect.width, viewport_rect.height
        if st["pass"] is None:
            if now < st["next"] or not cfg.get("shapes"):
                return
            pick = random.choice(cfg["shapes"])
            name, size = (pick, cfg.get("size", 1.15)) if isinstance(pick, str) else pick
            sw = int(w * size)
            img = get_landmark_sprite(f"{self.EFFECTS_DIR}life/{name}.png", sw, sw // 2)
            if img is None:
                st["next"] = now + 60
                return
            # any heading at all (Kyle: "make the shadows approach from different angles too... Not everything left
            # to right"), its path crossing somewhere near the middle of the view; the shape faces along it
            th = random.uniform(0, 2 * math.pi)
            dx, dy = math.cos(th), math.sin(th)
            img = pygame.transform.rotate(img, -math.degrees(th))
            cx, cy = w * random.uniform(0.3, 0.7), h * random.uniform(0.3, 0.7)
            reach = math.hypot(w, h) * 0.5 + max(img.get_width(), img.get_height()) * 0.5
            st["pass"] = {"img": img, "a": (cx - dx * reach, cy - dy * reach), "b": (cx + dx * reach, cy + dy * reach),
                          "t0": now,
                          "dur": random.uniform(*cfg.get("dur", (9, 13)))}
        p = st["pass"]
        u = (now - p["t0"]) / p["dur"]
        if u >= 1.0:
            st["pass"] = None
            lo, hi = cfg.get("every", (90, 180))
            st["next"] = now + random.uniform(lo, hi)
            return
        bell = math.sin(math.pi * u)
        clip = screen.get_clip()
        screen.set_clip(viewport_rect)
        dim = float(cfg.get("dim", 0.2)) * bell
        if dim > 0.005:
            veil = getattr(self, "_overhead_veil", None)
            if veil is None or veil.get_size() != (w, h):
                veil = pygame.Surface((w, h))
                veil.fill((2, 6, 16))
                self._overhead_veil = veil
            veil.set_alpha(int(255 * dim))
            screen.blit(veil, viewport_rect.topleft)
        x = p["a"][0] + (p["b"][0] - p["a"][0]) * u
        y = p["a"][1] + (p["b"][1] - p["a"][1]) * u + math.sin(now * 0.6) * h * 0.01
        img = p["img"]
        img.set_alpha(int(255 * float(cfg.get("alpha", 0.5)) * min(1.0, bell * 1.8)))
        screen.blit(img, (viewport_rect.x + x - img.get_width() // 2, viewport_rect.y + y - img.get_height() // 2))
        screen.set_clip(clip)

    def _draw_light(self, screen, viewport_rect, light):
        import math
        import time
        base = float(light.get("strength", 0.35))
        breathe = float(light.get("breathe", 0.15))
        # eight steps of brightness, so the cache holds eight copies instead of one a frame
        k = base * (1.0 - breathe * 0.5 * (1 + math.sin(time.time() * 0.35)))
        k = round(k * 8) / 8 if base >= 0.5 else round(k * 16) / 16
        surf = self._effect("light", light.get("layer", "sun_rays"), (viewport_rect.width, viewport_rect.height), k)
        if surf is not None:
            screen.blit(surf, viewport_rect.topleft, special_flags=pygame.BLEND_ADD)

    #: how tall a pitched tent is, in tiles, and its fire
    TENT_TALL, FIRE_TALL, FIRE_ART = 4.2, 1.5, "assets/tiles/burning_blade_coven/props/campfire_ring.png"

    def _draw_table(self, screen, camera, viewport_rect, laid):
        """The party's feast or keg (world/camp.lay)."""
        ts = self.tile_size
        cache = self.__dict__.setdefault("_table_art", {})
        key = (laid["picture"], ts)
        if key not in cache:
            try:
                im = pygame.image.load(laid["picture"]).convert_alpha()
                im = im.subsurface(im.get_bounding_rect())
                k = laid["tall"] * ts / im.get_height()
                cache[key] = pygame.transform.smoothscale(im, (max(1, int(im.get_width() * k)), max(1, int(im.get_height() * k))))
            except (pygame.error, OSError):
                cache[key] = None
        if cache[key] is not None:
            sx, sy = camera.world_to_screen(laid["x"], laid["y"], ts)
            screen.blit(cache[key], cache[key].get_rect(midbottom=(sx + viewport_rect.x + ts // 2, sy + viewport_rect.y + ts)))

    def _draw_camp(self, screen, camera, viewport_rect, camp):
        import math
        import time
        ts = self.tile_size
        cache = self.__dict__.setdefault("_camp_art", {})

        def art(path, tall):
            if (path, ts) not in cache:
                try:
                    im = pygame.image.load(path).convert_alpha()
                    im = im.subsurface(im.get_bounding_rect())
                    k = tall * ts / im.get_height()
                    cache[(path, ts)] = pygame.transform.smoothscale(im, (max(1, int(im.get_width() * k)), max(1, int(im.get_height() * k))))
                except (pygame.error, OSError, TypeError):
                    cache[(path, ts)] = None
            return cache[(path, ts)]
        sx, sy = camera.world_to_screen(camp["x"], camp["y"], ts)
        foot = (sx + viewport_rect.x + ts // 2, sy + viewport_rect.y + ts)
        tent = art(camp["picture"], self.TENT_TALL)
        if tent is not None:
            screen.blit(tent, tent.get_rect(midbottom=foot))
        fire = art(self.FIRE_ART, self.FIRE_TALL)
        if fire is not None:
            at = (foot[0] + int(ts * 1.9), foot[1] + ts // 2)
            glow = int(26 + 8 * math.sin(time.time() * 7) + 5 * math.sin(time.time() * 13))
            r = int(ts * 2.4)
            light = pygame.Surface((r * 2, r * 2))
            for i in range(6):
                pygame.draw.circle(light, (glow * (i + 1) // 6, glow * (i + 1) // 11, glow * (i + 1) // 30), (r, r), int(r * (1 - i / 6.5)))
            screen.blit(light, (at[0] - r, at[1] - r - ts // 2), special_flags=pygame.BLEND_RGB_ADD)
            screen.blit(fire, fire.get_rect(midbottom=at))

    def _draw_roamers(self, screen, camera, viewport_rect, roamers, hero=None):
        """The ones that walk (world/roaming.py): big, facing the way they're going, rocking as they step, with a mark
        over the head of one that's seen you."""
        import math

        from creature_sprites import sprite_for
        from ui.sprite_loader import get_creature_sprite_by_id
        ts = self.tile_size
        for r in roamers:
            tall = float(r.d.get("tiles", 5))
            art = get_creature_sprite_by_id(sprite_for(r.name, "beast_large"), ts, tall)
            if art is None:
                continue
            sx, sy = camera.world_to_screen(r.x, r.y, ts)
            foot = (sx + viewport_rect.x + ts // 2, sy + viewport_rect.y + ts + ts // 4)
            if not viewport_rect.inflate(art.get_width() * 2, art.get_height() * 2).collidepoint(foot):
                continue
            if not r.left:
                art = self._flipped(art)
            pace = {"chase": 0.34, "roar": 9.0}.get(r.state, 0.95)
            swing = math.sin((r.steps + r.step / pace) * math.pi)
            lift = int(abs(swing) * ts * (0.16 if r.state == "chase" else 0.07))
            shadow = self._shadow(int(art.get_width() * 0.7), int(ts * 1.1))
            screen.blit(shadow, shadow.get_rect(center=(foot[0], foot[1] - ts // 5)))
            rect = art.get_rect(midbottom=(foot[0], foot[1] - lift))
            if hero is not None and hero[1] < r.y:
                hx, hy = camera.world_to_screen(hero[0], hero[1], ts)
                if rect.inflate(-ts, -ts // 2).collidepoint(hx + viewport_rect.x + ts // 2, hy + viewport_rect.y + ts // 2):
                    art = art.copy()
                    art.set_alpha(150)               # you're behind it, and you can still see yourself, as with a building
            screen.blit(art, rect)
            if r.state in ("roar", "chase"):
                f = pygame.font.Font(None, int(ts * 3))
                at = (rect.left + rect.width * (0.2 if r.left else 0.8), rect.top - ts * 0.1)
                for off, colour in (((-3, 0), (40, 4, 0)), ((3, 0), (40, 4, 0)), ((0, 4), (40, 4, 0)),
                                    ((0, 0), (255, 92, 60))):
                    mark = f.render("!", True, colour)
                    screen.blit(mark, mark.get_rect(center=(at[0] + off[0], at[1] + off[1])))

    def _flipped(self, art):
        cache = self.__dict__.setdefault("_flip_cache", {})
        if id(art) not in cache:
            cache[id(art)] = (art, pygame.transform.flip(art, True, False))     # holds the original, so its id stays its own
        return cache[id(art)][1]

    def _draw_occluders(self, screen, camera, viewport_rect, tilemap, player_pos, vendors):
        from world import npc_clearance as NC
        from world.secrets import get_secrets
        hide = {(v.x, v.y) for v in (vendors or []) if getattr(v, "hidden", False)}
        hide |= get_secrets().hidden_points(tilemap.name)
        me = tuple(player_pos) if player_pos else None
        if not hide and me is None:
            return
        # the few things on a map that can hide somebody, picked out once and not from a thousand trees a frame
        marks = getattr(tilemap, "landmarks", [])
        kept = getattr(tilemap, "_can_hide", None)
        if kept is None or kept[0] != (id(marks), len(marks)):
            kept = tilemap._can_hide = ((id(marks), len(marks)), [
                lm for lm in marks if not lm.get("rotation") and (NC.is_building(lm) or lm.get("occluder"))])
        for lm in kept[1]:
            ax, ay, w, h = lm["anchor_x"], lm["anchor_y"], lm["width_tiles"], lm["height_tiles"]
            inside = lambda p: ax <= p[0] < ax + w and ay <= p[1] < ay + h - 1  # noqa: E731
            hides = [p for p in hide if inside(p)]
            mine = me is not None and inside(me)
            if not hides and not mine:
                continue
            if mine and NC.covered(lm, *me) < 0.5:
                mine = False
            if not hides and not mine:
                continue
            sx, sy = camera.world_to_screen(ax, ay, self.tile_size)
            sx += viewport_rect.x
            sy += viewport_rect.y
            sprite = get_landmark_sprite(lm["sprite_key"], w * self.tile_size, h * self.tile_size)
            if sprite is None:
                continue
            if mine:
                # you're back here too: the building goes see-through, so you can see yourself,
                # and whoever else has been hiding behind it
                sprite = sprite.copy()
                sprite.set_alpha(150)
            screen.blit(sprite, (sx, sy))
    
    #: How far a ground-matched sprite is pulled toward the colour of what it stands on. Not all
    #: the way: it should look like it belongs to the place, not like it is made of the floor.
    GROUND_MATCH = 0.6
    #: ...and no channel moves further than this, so a lantern stays lit and a shadow stays dark.
    GROUND_MATCH_MAX_SHIFT = 70

    def _matched_to_ground(self, screen, lm, sprite, rect, viewport_rect):
        """`sprite` recoloured toward the ground it is about to be drawn on.

        Kyle, 12 Nov 2026, of a warm orange stair standing on a grey ship's deck: "try to match
        the boat colour with the stairs." Entrance art is painted once and stood in forty
        places, so its timber is never the timber of the room it is in.

        The ground is read off the SCREEN, from the patch the sprite is about to cover - it has
        just been drawn, so this is the real floor, textures and all, with no second copy of
        the map's colours to keep in step. Done once per landmark and remembered. Until enough
        of the footprint is on screen to judge by, the sprite is drawn as it is.
        """
        cached = lm.get("_ground_matched")
        if cached is not None and cached[0] == sprite.get_size():
            return cached[1]
        patch = rect.clip(viewport_rect).clip(screen.get_rect())
        if patch.width * patch.height < 0.5 * rect.width * rect.height:
            return sprite
        ground = pygame.transform.average_color(screen, patch)
        own = pygame.transform.average_color(sprite, sprite.get_rect(), True)

        def sat(c):
            return (max(c[:3]) - min(c[:3])) / max(1, max(c[:3]))

        out = sprite.copy()
        # 1. Saturation. A grey deck under orange timber is mostly a saturation mismatch, and
        #    no amount of adding colour fixes that - so wash the sprite toward its own grey first.
        wash = self.GROUND_MATCH * max(0.0, 1.0 - sat(ground) / max(0.01, sat(own)))
        if wash > 0.03:
            grey = pygame.transform.grayscale(sprite)
            grey.fill((255, 255, 255, int(255 * wash)), special_flags=pygame.BLEND_RGBA_MULT)
            out.blit(grey, (0, 0))
        # 2. Colour. Slide the whole sprite by a share of the gap between the two averages.
        after = pygame.transform.average_color(out, out.get_rect(), True)
        lim = self.GROUND_MATCH_MAX_SHIFT
        delta = [max(-lim, min(lim, int(self.GROUND_MATCH * (ground[i] - after[i])))) for i in range(3)]
        add = tuple(max(0, d) for d in delta) + (0,)
        sub = tuple(max(0, -d) for d in delta) + (0,)
        if any(add):
            out.fill(add, special_flags=pygame.BLEND_RGB_ADD)
        if any(sub):
            out.fill(sub, special_flags=pygame.BLEND_RGB_SUB)
        lm["_ground_matched"] = (sprite.get_size(), out)
        return out

    def _portal_glow(self):
        """The warp marker for one tile, built once: a soft purple disc with a bright rim and
        a pale core. Translucent, so the ground or the entrance art under it still reads."""
        cached = getattr(self, "_portal_glow_surface", None)
        if cached is not None and cached.get_width() == self.tile_size:
            return cached
        ts = self.tile_size
        surf = pygame.Surface((ts, ts), pygame.SRCALPHA)
        c = ts // 2
        pygame.draw.circle(surf, (138, 43, 226, 120), (c, c), max(2, ts // 2 - 1))
        pygame.draw.circle(surf, (214, 170, 255, 235), (c, c), max(2, ts // 2 - 1), max(2, ts // 12))
        pygame.draw.circle(surf, (240, 225, 255, 200), (c, c), max(1, ts // 6))
        self._portal_glow_surface = surf
        return surf

    def render_legend(self, screen, font, x=20, y=20, max_width=200):
        """Render a compact tile-color legend, wrapped into two columns so
        it reads as a small reference block instead of an 8-row list eating
        the whole right-side panel between the resource bars and the cast
        panel tab (see mockup: 'Silverpine North' HUD screenshot)."""
        legend_items = [
            ("Grass", (34, 139, 34)),
            ("Water", (100, 149, 237)),
            ("Stone", (105, 105, 105)),
            ("Tree/Rock", (70, 70, 70)),
            ("NPC", (255, 215, 0)),
            ("Portal", (138, 43, 226)),
            # Boat was missing from this list while tiles.py has always drawn it crimson
            # (220,20,60) - close enough to the Boss red below that the Ratchet dock read as a
            # boss (Kyle, 2026-10-31: "Oh the portal from ratchet is there, its just red").
            # Both have real art now, so these colours only show where art is missing, but a
            # legend that omits a tile the game draws is its own small lie.
            ("Boat", (220, 20, 60)),
            ("Boss", (180, 0, 0)),
            ("Player", (255, 255, 255)),
        ]

        col_width = max_width // 2
        row_height = 18
        box_size = 12

        # Rows per column derived from the real item count rather than a hardcoded 4. With 4
        # baked in, adding a ninth entry spilled into a THIRD column at x + max_width, straight
        # out of the panel this is sized to fit.
        per_col = (len(legend_items) + 1) // 2
        for i, (label, color) in enumerate(legend_items):
            col = i // per_col
            row = i % per_col
            item_x = x + col * col_width
            item_y = y + row * row_height

            rect = pygame.Rect(item_x, item_y, box_size, box_size)
            pygame.draw.rect(screen, color, rect)

            text = font.render(label, True, (255, 255, 255))
            screen.blit(text, (item_x + box_size + 5, item_y - 2))
