"""
Map screen - full-zone overview, opened with M.

Renders the current map scaled to fit the window, with the player position,
portals, subzone regions and points of interest marked. Zones are up to
200x160 tiles, far larger than the ~40x22 tile viewport the overworld
renders, so without this there was no way to see the shape of a zone or
where its exits were.
"""
import math

import pygame
from ui import kit
from config import SCREEN_WIDTH, SCREEN_HEIGHT
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.renderer import Renderer
from boss_icons import get_boss_icon_path


FLIGHT_GREEN = (80, 220, 100)
INN_AMBER = (240, 170, 60)
MOUNT_BLUE = (100, 170, 245)
HEARTH_GOLD = (255, 215, 70)
CLASS_VIOLET = (190, 130, 240)
PROF_TEAL = (90, 210, 205)
FORGE_ORANGE = (255, 125, 45)
SAW_TAN = (210, 170, 105)
#: Shop vendors. Kyle, 2026-10-31: "Can we get a map icon indicating vendors?
#: Since I can't find vendors in towns without clicking on every single person."
#: Deliberately a warm yellow, distinct from INN_AMBER and FORGE_ORANGE, because
#: all three cluster in the same few tiles of a town square.
SHOP_YELLOW = (255, 215, 90)
#: Mailboxes and auctioneers. Kyle, 16 Nov 2026: "We should also add icons for mailbox and also auction house."
#: The mailbox is a pale envelope, the auction house a gavel in rose, both kept clear of the reds the player
#: marker and bosses use and of the town square's yellows and ambers.
MAIL_WHITE = (225, 230, 245)
AUCTION_ROSE = (240, 125, 160)
#: Reputation quartermasters. Kyle, 17 Nov 2026: "Let's have a map icon for Rep Vendors? So they're easy to find."
#: A banner on a pole in lime, so it reads apart from the shop's coin and the flight master's green "!" by shape
#: as well as colour. It replaces the coin on a quartermaster: one glyph per person. Since 22 Nov 2026 it's the
#: mercantile mark instead (Kyle: "a special mercantile icon on the map for rep vendors"): a merchant's balance, ringed
#: in lime and gold and a size larger than the other glyphs.
REP_LIME = (175, 240, 85)
#: The order glyphs are drawn in: later ones sit on top. Mailboxes stand beside the inn, so they go under it.
MARKER_ORDER = ("mail", "auction", "bank", "shop", "rep", "frontier", "story", "forge", "sawmill", "prof", "class", "inn",
                "ride", "flight", "leader")
#: A point of interest's painted medallion (the npc dot stays a dot: towns are full of them)
POI_MEDALLION = {"portal": "portal", "boat": "boat", "chest": "chest", "quest_marker": "poi"}
#: The Frontier Quartermasters (heroic stage 2, tools/build_heroic_rewards.py). Kyle, 21 Nov 2026: "we should have an
#: icon for them on the map, maybe use the frontier mark to indicate where they are". Drawn as the mark itself.



def clear_label_rect(lrect, placed, bounds=None):
    """Move a label rect just far enough that it overlaps none already placed.

    Subzones overlap on several maps (Shimmering Flats, the Drowned Barrow), and two names
    centred on overlapping regions printed on top of each other. Tries the spot asked for,
    then steps down and up a line at a time, and keeps inside `bounds` when given.
    """
    def free(r):
        return not any(r.colliderect(o.inflate(4, 2)) for o in placed)
    if free(lrect):
        return lrect
    step = lrect.height + 2
    for n in range(1, 9):
        for dy in (n * step, -n * step):
            cand = lrect.move(0, dy)
            if bounds is not None and not bounds.contains(cand):
                continue
            if free(cand):
                return cand
    return lrect

class MapScreen(BaseScreen):
    """Scaled overview of the current zone."""

    # Base terrain colours. Deliberately muted so the markers drawn on top
    # (player, portals, POIs) read clearly against them.
    TERRAIN_COLORS = {
        "grass": (58, 92, 50),
        "grass_tuft": (58, 92, 50),
        "flowers": (68, 100, 56),
        "dirt": (104, 82, 56),
        "sand": (150, 118, 74),
        "stone": (104, 104, 112),
        "small_rocks": (104, 104, 112),
        "shallow_water": (60, 106, 150),
        "deep_water": (34, 66, 116),
        "tropical_shallow": (72, 158, 154),
        "tropical_water": (20, 96, 110),
        "ice": (168, 200, 216),
        "lava": (168, 62, 30),
        "wood": (96, 70, 44),
    }
    COLLISION_COLORS = {
        "tree": (32, 62, 34),
        "deep_forest": (24, 48, 26),
        "bushes": (44, 74, 40),
        "rock": (86, 76, 68),
        "cliff": (70, 62, 56),
        "wall": (60, 56, 60),
        "ore": (120, 100, 60),
    }
    UNKNOWN = (44, 44, 52)

    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.renderer = Renderer()
        self.close_button = pygame.Rect(SCREEN_WIDTH - 120, 20, 100, 40)
        self.world_button = pygame.Rect(SCREEN_WIDTH - 260, 20, 130, 40)
        self.world_mode = False
        self.browse = None              # a neighbour's map being looked at instead of the current zone's
        self._next_rects = []           # (rect, zone) for this frame's arrows
        self.looking = None             # what the journal asked to be shown (world/quest_spots.look_at)

        # Cached render of the terrain. Rebuilding a 200x160 map every frame
        # is wasteful when it only changes on zone transition, so the surface
        # is cached and keyed by zone name.
        self._cached_surface = None
        self._cached_zone = None

        # Boss portrait icons (see boss_icons.py), keyed by the resolved
        # filename - loaded from disk once and reused, same reasoning as
        # the terrain cache above. A plain dict rather than clearing per
        # zone: there are only 12 distinct files total (one per creature
        # template), so nothing is gained by ever evicting entries.
        self._boss_icon_cache = {}

    # ------------------------------------------------------------------

    def _zone_manager(self):
        return getattr(self.state_manager, "zone_manager", None)

    def _build_terrain_surface(self, tilemap):
        """Render the whole map to a 1px-per-tile surface, once."""
        if getattr(tilemap, "is_unmapped", False):
            pic = self._unmapped_picture(tilemap)
            if pic is not None:
                return pic
        else:
            from ui.zone_map_art import picture             # the zone painted small, where it's been baked
            pic = picture(tilemap)
            if pic is not None:
                return pic
        surf = pygame.Surface((tilemap.width, tilemap.height))
        # THE MAP LIES (world/secrets.py). A hidden path and the ground behind it are drawn as
        # whatever they pretend to be until the player has stood on them.
        mask = getattr(tilemap, "map_mask", None) or {}
        for y in range(tilemap.height):
            row_base = tilemap.base_layer[y]
            row_coll = tilemap.collision_layer[y]
            for x in range(tilemap.width):
                coll = row_coll[x]
                lie = mask.get((x, y))
                if lie:
                    color = self.COLLISION_COLORS.get(lie) or self.TERRAIN_COLORS.get(lie, (72, 68, 66))
                elif coll:
                    color = self.COLLISION_COLORS.get(coll, (72, 68, 66))
                else:
                    color = self.TERRAIN_COLORS.get(row_base[x], self.UNKNOWN)
                surf.set_at((x, y), color)
        return surf

    #: pixels per tile in the Unmapped's map picture (a depth is 40 by 30, so this is 640 by 480)
    UM_TILE = 16

    def _unmapped_picture(self, tilemap):
        """A depth of the Unmapped is small and made of painted pieces, so its map is the depth itself, painted
        small: the ground, any tear and the other place sewn in, the holes and seams, the violet cast, and its props
        and the gate. Built once per depth."""
        from world.unmapped.clips import _painted
        if not _painted(tilemap):
            return None                     # a cave drawn tile by tile keeps the plain map
        try:
            from ui.sprite_loader import get_landmark_sprite
            from ui.tilemap_renderer import TilemapRenderer, WATER_BASE_TILES
            ts = self.UM_TILE
            W, H = tilemap.width * ts, tilemap.height * ts
            surf = pygame.Surface((W, H))
            surf.fill((24, 20, 30))
            for c in tilemap.ground_chunks:
                img = get_landmark_sprite(c["sprite_key"], c["width_tiles"] * ts, c["height_tiles"] * ts)
                if img is not None:
                    surf.blit(img, (c["anchor_x"] * ts, c["anchor_y"] * ts))
            for chunks, layer, ok in ((tilemap.water_chunks, tilemap.base_layer, WATER_BASE_TILES),
                                      (getattr(tilemap, "obstacle_chunks", []) or [], tilemap.collision_layer,
                                       {"cliff", "wall", "rock"})):
                for c in chunks:
                    img = get_landmark_sprite(c["sprite_key"], c["width_tiles"] * ts, c["height_tiles"] * ts)
                    if img is None:
                        continue
                    for ty in range(max(0, c["anchor_y"]), min(tilemap.height, c["anchor_y"] + c["height_tiles"])):
                        for tx in range(max(0, c["anchor_x"]), min(tilemap.width, c["anchor_x"] + c["width_tiles"])):
                            if layer[ty][tx] in ok:
                                surf.blit(img, (tx * ts, ty * ts), area=pygame.Rect(
                                    (tx - c["anchor_x"]) * ts, (ty - c["anchor_y"]) * ts, ts, ts))
            stub = TilemapRenderer.__new__(TilemapRenderer)
            stub.tile_size = ts
            if getattr(tilemap, "stitch", None):
                surf.blit(TilemapRenderer._paint_stitch(stub, tilemap, ts), (0, 0))
            if getattr(tilemap, "void", None) or getattr(tilemap, "seams", None):
                surf.blit(TilemapRenderer._paint_strange_ground(stub, tilemap, ts), (0, 0))
            for lm in sorted(tilemap.landmarks, key=lambda l: l["anchor_y"] + l["height_tiles"]):
                if lm.get("rotation"):
                    continue
                img = get_landmark_sprite(lm["sprite_key"], lm["width_tiles"] * ts, lm["height_tiles"] * ts)
                if img is not None:
                    surf.blit(img, (lm["anchor_x"] * ts, lm["anchor_y"] * ts))
            tint = getattr(tilemap, "tint", None)
            if tint:
                surf.fill(tint, special_flags=pygame.BLEND_RGB_MULT)
            return surf
        except Exception as exc:                            # noqa: BLE001  a picture must never cost the map
            print(f"[Map] Unmapped picture: {exc}")
            return None

    def _map_rect(self, tilemap):
        """Where the scaled map is drawn, preserving aspect ratio.

        Durotar is 110x240 (tall) while the Barrens is 200x160 (wide), so a
        fixed draw rect would distort one or the other badly. Scale is chosen
        from whichever axis is tighter.
        """
        avail_w = SCREEN_WIDTH - 340   # leave a legend column on the right
        avail_h = SCREEN_HEIGHT - 150  # leave room for title and footer
        scale = min(avail_w / tilemap.width, avail_h / tilemap.height)
        w = int(tilemap.width * scale)
        h = int(tilemap.height * scale)
        x = 30 + (avail_w - w) // 2
        y = 100 + (avail_h - h) // 2
        return pygame.Rect(x, y, w, h)

    def _tile_to_screen(self, tilemap, rect, tx, ty):
        return (rect.x + int(tx / tilemap.width * rect.width),
                rect.y + int(ty / tilemap.height * rect.height))

    # ------------------------------------------------------------------
    # SHOWN FROM THE JOURNAL (Kyle, 27 Dec 2026: "anyway we can click the blue thing and it shows where the subzone is? im lazy")
    def look_for(self, spots):
        """Open on spots["zone"] with the named places lit up. Shutting the map goes back to the journal."""
        self.looking, self.world_mode, self.browse = spots, False, spots["zone"]
        self.state_manager.transition_to(GameState.MAP)

    def _shut(self):
        self.world_mode, self.browse = False, None
        was, self.looking = self.looking, None
        self.state_manager.transition_to(GameState.QUEST_JOURNAL if was else GameState.OVERWORLD)

    def _draw_looking(self, screen, zone, rect):
        look = self.looking
        if not look or look["zone"] != zone:
            return
        tilemap = self._zone_manager().zones[zone]["tilemap"]
        beat = .5 + .5 * math.sin(pygame.time.get_ticks() / 260)
        glow = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        for sz in tilemap.subzones:
            if sz["name"] in look["names"]:
                a, b = self._tile_to_screen(tilemap, rect, sz["x"], sz["y"]), self._tile_to_screen(tilemap, rect, sz["x"] + sz["w"], sz["y"] + sz["h"])
                r = pygame.Rect(a, (max(6, b[0] - a[0]), max(6, b[1] - a[1])))
                pygame.draw.rect(glow, (255, 214, 90, int(46 + 60 * beat)), r, border_radius=6)
                pygame.draw.rect(glow, (255, 232, 150, 235), r, 3, border_radius=6)
        for x, y in look["doors"]:
            c = self._tile_to_screen(tilemap, rect, x + .5, y + .5)
            pygame.draw.circle(glow, (255, 214, 90, int(60 + 60 * beat)), c, int(16 + 8 * beat))
            pygame.draw.circle(glow, (255, 236, 160, 240), c, int(16 + 8 * beat), 3)
        screen.blit(glow, (0, 0))
        words = look["words"] if look["names"] or look["doors"] else look["words"] + ". They're anywhere in the open."
        font = self.renderer.bold(16)
        w = font.size(words)[0]
        band = pygame.Rect(rect.centerx - w // 2 - 16, rect.y + 8, w + 32, 32)
        band.clamp_ip(screen.get_rect())
        pygame.draw.rect(screen, (24, 20, 14), band, border_radius=6)
        pygame.draw.rect(screen, (222, 184, 96), band, 2, border_radius=6)
        self.renderer.draw_text_shadow(screen, words, (band.x + 16, band.y + 6), font, color=(255, 236, 190))

    # THE WORLD MAPS (Kyle, 2 Dec 2026): one per continent, behind the World button or Tab (ui/world_map_view.py)
    def _world(self):
        if getattr(self, "_world_view", None) is None:
            from ui.world_map_view import WorldMapView
            self._world_view = WorldMapView(self.renderer)
        return self._world_view

    def _toggle_world(self):
        self.world_mode = not getattr(self, "world_mode", False)
        if self.world_mode:
            zm = self._zone_manager()
            self._world().open_on(zm.current_zone.name if zm and zm.current_zone else "")

    def handle_event(self, event):
        world = getattr(self, "world_mode", False)
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE and self.browse and not world:
                self.browse = None
            elif event.key in (pygame.K_ESCAPE, pygame.K_m):
                self._shut()
            elif event.key == pygame.K_TAB:
                self._toggle_world()
            elif world and event.key in (pygame.K_LEFT, pygame.K_RIGHT):
                self._world().cycle(1 if event.key == pygame.K_RIGHT else -1)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            hit = None if world else next((z for r, z in self._next_rects if r.collidepoint(event.pos)), None)
            if hit:
                self.browse = hit
            elif not world and self.browse and getattr(self, "_back_button", None) \
                    and self._back_button.collidepoint(event.pos):
                self.browse = None
            elif self.close_button.collidepoint(event.pos):
                self._shut()
            elif self.world_button.collidepoint(event.pos):
                self._toggle_world()
            elif world:
                self._world().handle_click(event.pos)
                self._dragging = True
            elif getattr(self, "_ping_area", None) and self._ping_area[1].collidepoint(event.pos):
                # your own pin (ui/quest_tracker.py): a click puts it there, and a click on it takes it out
                from ui.quest_tracker import toggle_pin
                from world.quest_manager import get_quest_manager
                tilemap, rect = self._ping_area
                toggle_pin(get_quest_manager(), tilemap.name, int((event.pos[0] - rect.x) / rect.w * tilemap.width), int((event.pos[1] - rect.y) / rect.h * tilemap.height),
                           near=max(3, tilemap.width * 9 // rect.w))
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
            # CO-OP: right-click pings the spot for friends (coop/pings.py)
            note = self._world().ping_at(event.pos) if world else self._zone_ping(event.pos)
            self._ping_note = (note, pygame.time.get_ticks()) if note else None
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            self._dragging = False
        elif event.type == pygame.MOUSEMOTION and world and getattr(self, "_dragging", False):
            self._world().drag(event.rel)
        elif event.type == pygame.MOUSEWHEEL and world:
            self._world().zoom_at(1 if event.y > 0 else -1, pygame.mouse.get_pos())

    def _zone_ping(self, pos):
        spot = getattr(self, "_ping_area", None)
        if not spot:
            return None
        tilemap, rect = spot
        if not rect.collidepoint(pos):
            return None
        from coop.pings import get_pings
        tx = int((pos[0] - rect.x) / rect.w * tilemap.width)
        ty = int((pos[1] - rect.y) / rect.h * tilemap.height)
        return get_pings().ping(tilemap.name, tx, ty)

    def _coop_footer(self, screen):
        """The co-op line along the bottom: how to ping, or why a ping didn't go."""
        from coop.session import get_session
        note = getattr(self, "_ping_note", None)
        note = note[0] if note and pygame.time.get_ticks() - note[1] < 4000 else None
        if not (get_session().connected or note):
            return
        text = note or "Right-click: ping for friends"
        w = self.renderer.font_small.size(text)[0]
        self.renderer.draw_text(screen, text, (SCREEN_WIDTH // 2 - w // 2, SCREEN_HEIGHT - 56), size="small",
                                color=(230, 200, 120) if note else (130, 170, 210))

    def _draw_world_button(self, screen):
        world = getattr(self, "world_mode", False)
        self.renderer.draw_button(screen, self.world_button, "Zone Map" if world else "World Map")

    def render(self, screen):
        self._ping_area = None                  # set again by the zone map when it's the one on screen
        if getattr(self, "world_mode", False):
            screen.fill((14, 16, 24))
            self.renderer.draw_text(screen, "World Map", (30, 14), size="large", color=(220, 200, 120))
            self._world().render(screen, self._zone_manager())
            self.renderer.draw_button(screen, self.close_button, "Close")
            self._draw_world_button(screen)
            self.renderer.draw_text(screen, "Tab: zone map   Left/Right: continent   Wheel: zoom   Drag: move   M or Esc: close",
                                    (30, SCREEN_HEIGHT - 18), size="small", color=(130, 130, 150))
            self._coop_footer(screen)
            return
        zm = self._zone_manager()
        here = zm.current_zone.name if zm and zm.current_zone else None
        if self.browse and self.browse != here:
            self._render_browse(screen, here)
        else:
            self.browse = None
            self._render_zone(screen)
            if zm and zm.current_zone:
                self._draw_next(screen, here, self._map_rect(zm.current_zone))
                self._draw_looking(screen, here, self._map_rect(zm.current_zone))
        self._draw_world_button(screen)

    # ------------------------------------------------------------------
    # NEXT DOOR (Kyle, 2 Dec 2026): "Maybe if we have some way to just look at adjacent zones on the map. Like we can
    # click out of VoT to the east and it shows durotar but as a grey map if we havent been there?" He picked the
    # greyed-out real map: a zone you haven't stood in shows its own map in grey, with its name and levels and no
    # towns, people or flight points; once you've been there it's in colour. The arrows are the zone's open-world
    # exits from tools/bake_world_maps.py ("next"), which never lists a hidden zone, a secret path or a surprise.

    _baked = None

    @classmethod
    def _baked_zone(cls, name):
        if cls._baked is None:
            import json
            try:
                with open("data/world/world_map_baked.json", encoding="utf-8") as fh:
                    doc = json.load(fh)
            except (OSError, ValueError):
                doc = {"continents": {}}
            cls._baked = {}
            for c in doc.get("continents", {}).values():
                for zn, z in c.get("zones", {}).items():
                    if zn not in cls._baked or (z.get("next") and not cls._baked[zn].get("next")):
                        cls._baked[zn] = z
        return cls._baked.get(name)

    @staticmethod
    def _visited():
        try:
            from world.travel_manager import get_travel_manager
            return getattr(get_travel_manager(), "visited_zones", set()) or set()
        except Exception:
            return set()

    def _draw_next(self, screen, zone, rect):
        """The arrows off this map's edge, one per neighbour, clickable."""
        self._next_rects = []
        b = self._baked_zone(zone)
        if not b or not b.get("next"):
            return
        font = self.renderer.font_small if hasattr(self.renderer, "font_small") else self.renderer.font_normal
        placed = []
        for n in b["next"]:
            px = rect.x + int((n["x"] + 0.5) / b["w"] * rect.width)
            py = rect.y + int((n["y"] + 0.5) / b["h"] * rect.height)
            px = max(rect.x + 10, min(rect.right - 10, px))
            py = max(rect.y + 10, min(rect.bottom - 10, py))
            # point at the map edge the exit is nearest to (a road off the east edge points east)
            ex, ey = n["x"], n["y"]
            ux, uy = min(((-1, 0, ex), (1, 0, b["w"] - 1 - ex), (0, -1, ey), (0, 1, b["h"] - 1 - ey)),
                         key=lambda e: e[2])[:2]
            pygame.draw.circle(screen, (40, 30, 12), (px, py), 13)
            pygame.draw.circle(screen, (232, 200, 92), (px, py), 11)
            tip = (px + ux * 5, py + uy * 5)            # a bold chevron
            back = (px - ux * 3, py - uy * 3)
            pygame.draw.lines(screen, (40, 30, 12), False, [(back[0] - uy * 6, back[1] + ux * 6), tip,
                                                           (back[0] + uy * 6, back[1] - ux * 6)], 3)
            label = n["to"] + (f" (through {n['via']})" if n.get("via") else "")
            t = font.render(label, True, (245, 235, 205))
            lr = t.get_rect(midtop=(px, py + 15))
            lr.clamp_ip(pygame.Rect(4, 80, SCREEN_WIDTH - 8, SCREEN_HEIGHT - 120))
            lr = clear_label_rect(lr, placed)
            placed.append(lr)
            bg = pygame.Surface((lr.width + 6, lr.height + 2), pygame.SRCALPHA)
            bg.fill((0, 0, 0, 160))
            screen.blit(bg, (lr.x - 3, lr.y - 1))
            screen.blit(t, lr)
            self._next_rects.append((pygame.Rect(px - 13, py - 13, 26, 26).union(lr), n["to"]))

    def _render_browse(self, screen, here):
        """A neighbour's map: in colour if you've been there, in grey with no detail if you haven't."""
        from types import SimpleNamespace
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False)
        name = self.browse
        b = self._baked_zone(name)
        if not b:
            self.browse = None
            return
        seen = name in self._visited()
        lo, hi = b.get("levels", [1, 1])
        lv = f"Level {lo}" if lo == hi else f"Levels {lo}-{hi}"
        self.renderer.draw_text(screen, name, (30, 22), size="large", color=(220, 200, 120))
        self.renderer.draw_text(screen, f"{lv}   {'Explored' if seen else 'Not yet explored'}", (30, 56),
                                color=(170, 170, 190) if seen else (150, 150, 160))
        cache = getattr(self, "_thumb_cache", None)
        if cache is None:
            cache = self._thumb_cache = {}
        key = (name, seen)
        if key not in cache:
            try:
                from ui.zone_map_art import small
                img = small(b["thumb"].rsplit(".", 1)[0], by=1)
                if img is None:
                    raise KeyError(name)
            except (pygame.error, FileNotFoundError, KeyError):
                img = pygame.Surface((b["w"], b["h"]))
                img.fill(self.UNKNOWN)
            if not seen:
                img = pygame.transform.grayscale(img)
                shade = pygame.Surface(img.get_size(), pygame.SRCALPHA)
                shade.fill((26, 26, 32, 95))
                img.blit(shade, (0, 0))
            cache[key] = img
        rect = self._map_rect(SimpleNamespace(width=b["w"], height=b["h"]))
        screen.blit(pygame.transform.smoothscale(cache[key], rect.size), rect.topleft)
        kit.gilt(screen, rect)
        self._draw_next(screen, name, rect)
        self._draw_looking(screen, name, rect)

        self.renderer.draw_button(screen, self.close_button, "Close")
        self._back_button = pygame.Rect(SCREEN_WIDTH - 260, 70, 240, 34)
        words = f"Back to {here}" if here and self.renderer.font_bold.size(f"Back to {here}")[0] < 222 else "Back to your zone" if here else "Back"
        self.renderer.draw_button(screen, self._back_button, words)
        footer = "Click an arrow: next zone   Backspace: back to your zone   M or ESC: close map"
        fw = self.renderer.font_normal.size(footer)[0]
        self.renderer.draw_text(screen, footer, (SCREEN_WIDTH // 2 - fw // 2, SCREEN_HEIGHT - 34),
                                color=(150, 150, 150))

    def _render_zone(self, screen):
        self._seen = {"player"}           # every marker kind this map draws, for the legend
        kit.panel(screen, pygame.Rect(2, 2, SCREEN_WIDTH - 4, SCREEN_HEIGHT - 4), "case", 0.36, shadow=False, clasp=False)
        zm = self._zone_manager()
        if not zm or not zm.current_zone:
            self.renderer.draw_text(screen, "No map available", (40, 40),
                                    size="large", color=(200, 200, 100))
            return

        tilemap = zm.current_zone

        # Title: zone name, plus the specific subzone/cave you're standing in
        location = zm.get_location_name() if hasattr(zm, "get_location_name") else tilemap.name
        title = tilemap.name
        self.renderer.draw_text(screen, title, (30, 22), size="large",
                                color=(220, 200, 120))
        sub = location if location != tilemap.name else (tilemap.region or "")
        if getattr(tilemap, "is_unmapped", False):
            sub = tilemap.description           # "Depth 170 of the Unmapped. It was part of Feralas once."
        if sub:
            self.renderer.draw_text(screen, sub, (30, 56), color=(170, 170, 190))

        # Close button
        self.renderer.draw_button(screen, self.close_button, "Close")

        # Terrain (cached per zone)
        # keyed on the mask version too, so a secret found mid-zone redraws the truth
        # and on the map itself: every Unmapped depth (and every room in your town) shares one zone name, so the name
        # alone showed the first depth's picture on every depth after it (Kyle, 18 Dec 2026)
        key = (tilemap.name, getattr(tilemap, "map_mask_version", 0), id(tilemap))
        if self._cached_zone != key or self._cached_surface is None:
            self._cached_surface = self._build_terrain_surface(tilemap)
            self._cached_zone = key

        rect = self._map_rect(tilemap)
        _scale = pygame.transform.smoothscale if self._cached_surface.get_width() > tilemap.width else pygame.transform.scale
        screen.blit(_scale(self._cached_surface, (rect.width, rect.height)), (rect.x, rect.y))
        kit.gilt(screen, rect)

        # Subzone region outlines + labels. Every subzone gets a visible
        # name - previously any region under 60x20 screen px, or whose
        # rendered name didn't fit inside its own rect at the default
        # font size, silently got NO label at all (Kyle: "only some are
        # [labeled]. players need to be able to see what each subzone is
        # called"). Dungeon chambers, small landmarks and cave nooks are
        # routinely smaller than that threshold, so this wasn't a rare
        # edge case - it was most of a typical dungeon's subzones.
        #
        # Fixed by never skipping a label outright: shrink the font
        # first (tries progressively smaller sizes until the name fits
        # the region's width, floor 10px - still legible at the map's
        # zoomed-out scale), and if even the smallest size can't fit
        # inside a genuinely tiny region, place the label just above the
        # region instead of inside it, rather than dropping it.
        #
        # Adjacent subzones (sharing a long edge, both wide enough to
        # qualify for a label) can have their centered text strings
        # visually collide even though the RECTS themselves don't overlap
        # - each label used to be positioned with zero awareness of its
        # neighbors. Confirmed in Durotar: "Thunder Ridge" and "Skull Rock
        # Approach" sit side by side and their names ran into each other.
        # Stable per-name vertical stagger (hash-based, not random per
        # frame) still spreads same-row neighbors across a couple of rows.
        # A subzone authored as a CHAIN of rectangles (e.g. Southern Barrens' winding Rift canyon) is one region:
        # group by name, outline only the outer boundary (no seams between chain links) and label it ONCE.
        groups = {}
        for sz in tilemap.subzones:
            sx, sy = self._tile_to_screen(tilemap, rect, sz["x"], sz["y"])
            ex, ey = self._tile_to_screen(tilemap, rect,
                                          sz["x"] + sz["w"], sz["y"] + sz["h"])
            region = pygame.Rect(sx, sy, max(2, ex - sx), max(2, ey - sy))
            groups.setdefault(sz["name"], []).append(region)

        def _free_spans(lo, hi, covered):
            """Pieces of [lo, hi] not inside any (a, b) interval in `covered`."""
            spans = [(lo, hi)]
            for a_, b_ in covered:
                nxt = []
                for l, h in spans:
                    if b_ <= l or a_ >= h:
                        nxt.append((l, h))
                        continue
                    if a_ > l:
                        nxt.append((l, a_))
                    if b_ < h:
                        nxt.append((b_, h))
                spans = nxt
            return spans

        # On a painted map the names carry a dark edge so they read over grass, sand or snow alike, and the regions' lines
        # are only a hint, so the picture isn't cut up into boxes.
        painted = self._cached_surface.get_width() > tilemap.width and not getattr(tilemap, "is_unmapped", False)
        outline = (170, 160, 110)
        lines = pygame.Surface(screen.get_size(), pygame.SRCALPHA) if painted else screen
        if painted:
            outline = (255, 240, 190, 60)
        sizes = (18, 16, 14, 13) if painted else (16, 14, 12, 10)

        def _name(text, size):
            font = self.renderer._get_font(font_size=size)
            if not painted:
                return font.render(text, True, (200, 190, 140))
            face, edge = font.render(text, True, (255, 240, 200)), font.render(text, True, (18, 14, 10))
            out = pygame.Surface((face.get_width() + 4, face.get_height() + 4), pygame.SRCALPHA)
            for ox, oy in ((0, 1), (1, 0), (4, 3), (3, 4), (0, 3), (3, 0), (1, 4), (4, 1), (2, 0), (2, 4), (0, 2), (4, 2)):
                out.blit(edge, (ox, oy))
            out.blit(face, (2, 2))
            return out

        names = []           # drawn after the lines, so no line runs through one
        placed = []          # label rects already drawn, so no two names print over each other
        for name, regions in groups.items():
            for r in regions:
                pygame.draw.line(lines, outline, (r.left, r.top), (r.right, r.top))
                pygame.draw.line(lines, outline, (r.left, r.bottom), (r.right, r.bottom))
                # side edges: skip the stretch shared with a same-name neighbour (the chain's internal seams)
                for edge_x, other_edge in ((r.left, "right"), (r.right, "left")):
                    covered = [(o.top, o.bottom) for o in regions
                               if o is not r and abs(getattr(o, other_edge) - edge_x) <= 1]
                    for lo, hi in _free_spans(r.top, r.bottom, covered):
                        pygame.draw.line(lines, outline, (edge_x, lo), (edge_x, hi))

            # label once: on the link that holds the group's horizontal centre (single-rect groups: itself)
            cx = (min(r.left for r in regions) + max(r.right for r in regions)) // 2
            region = min(regions, key=lambda r: abs(r.centerx - cx)) if len(regions) > 1 else regions[0]
            max_label_width = max(1, (max(r.right for r in regions) - min(r.left for r in regions)) - 8
                                  if len(regions) > 1 else region.width - 8)
            label = None
            for font_size in sizes:
                candidate = _name(name, font_size)
                if candidate.get_width() <= max_label_width:
                    label = candidate
                    break
            if label is None:
                # Even the smallest size doesn't fit the region's width -
                # region is too narrow to ever hold this name inline, so
                # place it just above instead of shrinking further into
                # illegibility.
                label = _name(name, sizes[-1])
                lrect = label.get_rect(midbottom=(region.centerx, region.y - 2))
                lrect = clear_label_rect(lrect, placed, rect)
                placed.append(lrect)
                names.append((label, lrect))
                continue

            # (sum of code points, not hash(): hash() of a string changes every run)
            row_offset = (sum(map(ord, name)) % 3) * 14
            label_y = region.y + 12 + row_offset
            # If the staggered row would push the label below the
            # region's own bottom edge (small/short regions), clamp back
            # to vertically centered instead - better than drifting the
            # name out of its own box.
            if label_y + label.get_height() > region.bottom:
                label_y = region.centery - label.get_height() // 2
            lrect = label.get_rect(center=((cx if len(regions) > 1 else region.centerx),
                                           label_y + label.get_height() // 2))
            lrect = clear_label_rect(lrect, placed, rect)
            placed.append(lrect)
            names.append((label, lrect))
        if painted:
            screen.blit(lines, (0, 0))
        for label, lrect in names:
            screen.blit(label, lrect)

        # Points of interest from the interaction layer
        poi_colors = {
            "portal": (170, 90, 230),
            # A boat crossing is a way out of the zone like any portal, and was missing from
            # the map entirely - only tiles typed "portal" were marked.
            "boat": (170, 90, 230),
            "npc": (230, 200, 90),
            "chest": (230, 150, 60),
            "quest_marker": (110, 210, 230),
        }
        # Hidden sellers and hidden caches get no dot (world/secrets.py): finding them is the point.
        from world.secrets import get_secrets
        unmarked = set(get_secrets().hidden_points(tilemap.name))
        for v in (getattr(zm, "vendor_manager", None) and zm.vendor_manager.get_vendors_in_zone(tilemap.name) or []):
            if getattr(v, "hidden", False):
                unmarked.add((v.x, v.y))
        from world.mythic import door_refusal as _wing_shut
        for y in range(tilemap.height):
            row = tilemap.interaction_layer[y]
            for x in range(tilemap.width):
                kind = row[x]
                if kind == "portal" and _wing_shut(tilemap.name, x, y):
                    continue                    # a mythic wing's door, on any other run (world/mythic.py)
                if kind in poi_colors and (x, y) not in unmarked:
                    px, py = self._tile_to_screen(tilemap, rect, x, y)
                    medal = POI_MEDALLION.get(kind, "")
                    self._seen.add({"npc": "npc", "quest_marker": "poi"}.get(kind, kind))
                    if kind == "portal" and self._leads_to_raid(zm, tilemap.name, x, y):
                        medal = "raid"
                        self._seen.add("raid")
                    elif kind == "portal" and self._leads_to_dungeon(zm, tilemap.name, x, y):
                        medal = "dungeon"
                        self._seen.add("dungeon")
                    elif kind == "portal" and self._leads_to_town(zm, tilemap.name, x, y):
                        medal = "town"
                        self._seen.add("town")
                        if not self._medallion(screen, medal, px, py):
                            self._draw_town_glyph(screen, px, py)
                        continue
                    if self._medallion(screen, medal, px, py):
                        continue
                    pygame.draw.circle(screen, poi_colors[kind], (px, py), 4)
                    pygame.draw.circle(screen, (20, 20, 20), (px, py), 4, 1)

        # Towns inside an open map (Kyle, 29 Nov 2026: "do we have a unique minimap icon showing towns on the map
        # yet"): a settlement subzone flagged safe gets the town mark at its middle, the same mark a portal into a
        # town map gets, so a player who comes in at the far end of a zone can see where the town is.
        # ONLY A REAL SETTLEMENT (Kyle, 2 Dec 2026, on Deadwind: "Looks like similar named towns or town icons for
        # open world 'towns'"). "Safe" only means nothing jumps you there, and it's set on gates, camps, landings
        # and one corporal's fence too, so Deadwind West showed three town marks (Delgado's Fence, Deadman's
        # Crossing, and the way into Ariden's Watch on top of it) and Deadwind East a fourth at Ariden's Camp, none
        # of them a town. The mark now needs an innkeeper, flight master or class trainer inside the subzone (_inn_tiles);
        # a gate in front of a town map already gets the mark on its portal. Kept: Lastwater, Ashclaim Landing,
        # Amberwatch, Farbeacon.
        if not getattr(tilemap, "is_town", False):
            cm = getattr(zm, "creature_manager", None)
            settled = self._inn_tiles(zm, tilemap.name)
            for sz in getattr(tilemap, "subzones", []) or []:
                key = sz.get("table_key")
                if cm is None or not key or not cm.is_safe_subzone(tilemap.name, key):
                    continue
                if not any(sz["x"] <= x < sz["x"] + sz["w"] and sz["y"] <= y < sz["y"] + sz["h"]
                           for x, y in settled):
                    continue
                px, py = self._tile_to_screen(tilemap, rect, sz["x"] + sz["w"] // 2, sz["y"] + sz["h"] // 2)
                self._seen.add("town")
                if not self._medallion(screen, "town", px, py):
                    self._draw_town_glyph(screen, px, py)

        # Boss portraits. boss_marker interaction tiles carry no creature
        # identity of their own (they're just a red ground tile - see
        # world/tiles.py) - the actual boss NAME for a given chamber only
        # exists on CaveSpawnManager's live SpawnPoint list, built by
        # ZoneManager.transition_to_zone() -> cave_spawns.populate() on
        # entry (world/zone_manager.py). That's why this reads
        # zm.cave_spawns.spawns instead of scanning the interaction layer
        # like the poi_colors loop above - it only has real data while
        # you're actually inside the dungeon/cave the spawns were
        # populated for, which is exactly when a boss map is useful.
        # Each boss's template (humanoid_caster, beast_large, ...) maps to
        # a themed portrait icon via boss_icons.py - see that module for
        # why this is template-level, not one bespoke icon per boss name.
        cave_spawns = getattr(zm, "cave_spawns", None)
        if cave_spawns:
            for spawn in cave_spawns.spawns:
                if not spawn.is_boss or spawn.defeated:
                    continue
                creature = zm.creature_manager.creatures.get(spawn.creature_name, {})
                template = creature.get("template")
                icon = self._get_boss_icon(template, name=spawn.creature_name)
                self._seen.add("boss")
                px, py = self._tile_to_screen(tilemap, rect, spawn.x, spawn.y)
                if icon:
                    icon_rect = icon.get_rect(center=(px, py))
                    screen.blit(icon, icon_rect)
                else:
                    # Icon file failed to load (shouldn't happen with the
                    # full template table, but fails soft rather than
                    # silently drawing nothing where a boss actually is).
                    pygame.draw.circle(screen, (255, 0, 0), (px, py), 6)
                    pygame.draw.circle(screen, (20, 20, 20), (px, py), 6, 1)

        # THE UNMAPPED: the pulls still standing, the chest, the shrine or event on the way, and the way on
        if getattr(tilemap, "is_unmapped", False):
            if cave_spawns:
                for spawn in cave_spawns.spawns:
                    if spawn.is_boss or spawn.defeated:
                        continue
                    self._seen.add("enemies")
                    px, py = self._tile_to_screen(tilemap, rect, spawn.x + 0.5, spawn.y + 0.5)
                    pygame.draw.circle(screen, (20, 12, 16), (px, py), 8)
                    pygame.draw.circle(screen, (230, 110, 60), (px, py), 6)
            try:
                from world.unmapped import run as _UR
                run = _UR.current()
            except Exception:                   # noqa: BLE001
                run = None
            if run is not None:
                for key, spot, colour in (("chest", run.chest_spot(), poi_colors["chest"]),
                                          ("um_event", run.event_spot(), (120, 220, 200)),
                                          ("um_gate", getattr(run, "way_on", None), (180, 130, 255))):
                    if not spot:
                        continue
                    self._seen.add(key)
                    px, py = self._tile_to_screen(tilemap, rect, spot[0] + 0.5, spot[1] + 0.5)
                    if key == "chest" and self._medallion(screen, "chest", px, py, 1.0):
                        continue
                    pygame.draw.circle(screen, (20, 12, 16), (px, py), 8)
                    pygame.draw.circle(screen, colour, (px, py), 6)

        # Travel services: inns, riding trainers / mount vendors and flight masters. These NPCs live in two
        # places (ambient NPCs and vendors), so both are scanned. Flight masters go on top.
        from world.ambient_npc_manager import get_ambient_npc_manager
        from world.travel_manager import services_for_npc, get_travel_manager
        service_npcs = list(get_ambient_npc_manager().get_npcs_in_zone(tilemap.name))
        vendor_mgr = getattr(zm, "vendor_manager", None)
        if vendor_mgr is not None:
            service_npcs += list(vendor_mgr.get_vendors_in_zone(tilemap.name))
        markers = {"inn": set(), "ride": set(), "flight": set(), "class": set(), "prof": set(),
                   "forge": set(), "sawmill": set(), "shop": set(), "rep": set(), "mail": set(), "auction": set(),
                   "frontier": set(), "story": set(), "bank": set(), "leader": set()}
        # FACTION LEADERS wear the crown and banner, BANKERS the strongbox (sheet MI1's last three, wired 22 Nov
        # 2026). A leader is whoever data/factions/factions.json names; the secret faction names nobody.
        leaders = self._leader_ids()
        from world.faction_manager import quartermaster_ids
        rep_vendors = quartermaster_ids()
        for npc in service_npcs:
            if getattr(npc, "hidden", False):
                continue
            # a mailbox is an "NPC" that's a prop (world/ambient_npc_manager.py); it gets its own glyph
            if getattr(npc, "is_mailbox", False):
                markers["mail"].add((npc.x, npc.y))
                continue
            if (getattr(npc, "npc_id", None) or getattr(npc, "vendor_id", None)) in leaders:
                markers["leader"].add((npc.x, npc.y))
            if getattr(npc, "is_banker", False):
                markers["bank"].add((npc.x, npc.y))
                continue
            svcs = services_for_npc(npc)
            for svc in svcs:
                kind = {"inn": "inn", "riding": "ride", "mounts": "ride", "flight": "flight",
                        "train_class": "class", "train_prof": "prof", "auction": "auction", "stories": "story"}.get(svc)
                if kind:
                    markers[kind].add((npc.x, npc.y))
            # PLAIN SHOPS. Kyle: "I can't find vendors in towns without clicking
            # on every single person." Trainers, innkeepers and flight masters
            # already had their own glyph; the NPC who simply sells you things
            # had nothing but the same grey dot every other person in town gets,
            # which made the actual shop the one thing on the map you could not
            # find. Only tagged when the NPC has stock and no service glyph of
            # its own, so an innkeeper who also sells food stays an innkeeper
            # rather than collecting a second marker on the same tile.
            if svcs:
                continue
            # FRONTIER QUARTERMASTERS show the Frontier Mark they trade for (Kyle, 21 Nov 2026)
            if getattr(npc, "shelf", None) == "frontier":
                markers["frontier"].add((npc.x, npc.y))
                continue
            # REPUTATION QUARTERMASTERS get their own banner instead of the coin (Kyle, 17 Nov 2026)
            if getattr(npc, "vendor_id", None) in rep_vendors:
                markers["rep"].add((npc.x, npc.y))
                continue
            sells = (list(getattr(npc, "sells", None) or [])
                     or bool(getattr(npc, "sells_gear", False)))
            if sells:
                markers["shop"].add((npc.x, npc.y))
        # Crafting stations: forges (ore -> bars) and sawmills (logs -> planks)
        for forge in getattr(zm, "forge_manager", None) and zm.forge_manager.get_forges_in_zone(tilemap.name) or []:
            markers["forge"].add((forge.x, forge.y))
        for mill in getattr(zm, "sawmill_manager", None) and zm.sawmill_manager.get_forges_in_zone(tilemap.name) or []:
            markers["sawmill"].add((mill.x, mill.y))
        # Hearthstone: a gold star behind the innkeeper icon (only when the bind is in this zone)
        bind = get_travel_manager().bind
        if bind and bind.get("zone") == tilemap.name:
            hx, hy = self._tile_to_screen(tilemap, rect, bind["x"], bind["y"])
            self._draw_service_icon(screen, "hearth", hx, hy)

        for kind in MARKER_ORDER:
            for tx, ty in sorted(markers[kind]):
                fx, fy = self._tile_to_screen(tilemap, rect, tx, ty)
                self._draw_service_icon(screen, kind, fx, fy)

        # GATHERING TRACKING. Kyle, 10 Nov: WoW-style Find Minerals / Find Herbs on the map.
        # Every node in this zone that has not been gathered, for a gathering trade the player
        # has LEARNED - a miner sees veins, a herbalist sees herbs, someone with neither sees
        # nothing new. Drawn under the player marker and the service icons, so a node never
        # hides a flight master.
        self._tracked_nodes = []
        known = self._tracked_professions()
        if known:
            gm = zm.gathering_manager
            from world.secrets import get_secrets
            secrets = get_secrets()
            for node in getattr(gm, "active_nodes", []) or []:
                if node.gathered:
                    continue
                # never a marker on secret ground nobody has found (Kyle, 14 Nov: "herb is
                # spoiling where a secret area is")
                if secrets.is_hidden_tile(tilemap.name, node.x, node.y):
                    continue
                data = gm.materials.get(node.material_id) or {}
                if data.get("profession") not in known:
                    continue
                kind = data.get("material_type")
                if kind not in self.TRACK_COLORS:
                    continue
                nx, ny = self._tile_to_screen(tilemap, rect, node.x, node.y)
                self._draw_track_dot(screen, kind, nx, ny)
                self._tracked_nodes.append((kind, node.x, node.y))

        # Player marker. It used to be drawn last, as a solid disc, "so it is never hidden" -
        # and so it hid whatever was under it. Open the map while talking to the flight
        # master, which is exactly when anyone looks for the flight master, and the disc sat
        # on his icon: Kyle, 10 Nov, "some flight masters not showing on map (like zoram
        # strand)". The icon was drawn; it was underneath.
        #
        # The disc still goes down, and then any service icon it would cover is drawn again
        # ON TOP of it. The player is never where an NPC is (they stand beside them), so the
        # disc stays readable next to the icon instead of over it.
        px, py = self._tile_to_screen(tilemap, rect, zm.player_x, zm.player_y)
        if not self._medallion(screen, "player", px, py):
            pygame.draw.circle(screen, (255, 255, 255), (px, py), 7)
            pygame.draw.circle(screen, (220, 40, 40), (px, py), 5)
        self._icons_over_player = 0
        for kind in MARKER_ORDER:
            for tx, ty in sorted(markers[kind]):
                fx, fy = self._tile_to_screen(tilemap, rect, tx, ty)
                if abs(fx - px) < 18 and abs(fy - py) < 18:
                    self._draw_service_icon(screen, kind, fx, fy)
                    self._icons_over_player += 1

        # QUESTS READY TO HAND IN: the yellow "?" the NPC wears overhead, on the map too (Kyle, 23 Nov 2026: "is
        # there ANY way to put a yellow ? at a NPC whos ready to turn in a quest"). Same answer as the overhead one
        # (QuestManager.get_indicator_for_npc), drawn last and just above the NPC so it covers nothing.
        self._turn_in_marks = []
        try:
            from world.quest_manager import get_quest_manager
            from world.secrets import get_secrets
            qm = get_quest_manager()
            player = getattr(self.state_manager, "player", None)
            level = getattr(player, "level", 1) or 1
            secrets = get_secrets()
            for npc in service_npcs:
                if getattr(npc, "hidden", False) or getattr(npc, "is_mailbox", False):
                    continue
                nid = getattr(npc, "vendor_id", None) or getattr(npc, "npc_id", None)
                mark = qm.get_indicator_for_npc(nid, level) if nid else None
                # Kyle, 29 Nov 2026: "Let's also have an ! On quest givers like we have? For turn ins": the gold
                # "!" the NPC wears overhead when they've a quest for you at your level, on the map too
                if mark not in ("gold_question", "gold_exclaim", "blue_question", "blue_exclaim"):
                    continue
                if secrets.is_hidden_tile(tilemap.name, npc.x, npc.y):
                    continue
                qx, qy = self._tile_to_screen(tilemap, rect, npc.x, npc.y)
                self._draw_turn_in_mark(screen, qx, qy - 14, glyph="?" if mark.endswith("question") else "!",
                                        color=(90, 170, 255) if mark.startswith("blue") else None)
                if mark == "gold_question":
                    self._turn_in_marks.append(nid)
        except Exception as exc:                                        # a marker must never cost the map
            print(f"[Map] turn-in markers: {exc}")

        # Legend. Kyle, 29 Nov 2026: "Our legend is getting populated. I think we should find a way to fix it." It
        # lists only what THIS map shows (a wilderness map has no bank, a cave has no flight master), in three groups
        # under their own headings; the crafting and gathering group gets the second column when one won't fit.
        seen = set(self._seen)
        lx = SCREEN_WIDTH - 290
        ly = 110
        self.renderer.draw_text(screen, "Legend", (lx, ly), size="large",
                                color=(220, 200, 120))
        ly += 36
        groups = [
            ("Places", [
                ("player", "dot", (220, 40, 40), "You are here"),
                ("town", "town", (236, 196, 90), "Town"),
                ("portal", "dot", poi_colors["portal"], "Portal / cave entrance"),
                ("boat", "dot", poi_colors["boat"], "Boat"),
                ("dungeon", "dot", (170, 30, 40), "Dungeon entrance"),
                ("raid", "dot", (220, 130, 40), "Raid entrance"),
                ("boss", "boss", None, "Boss"),
                ("enemies", "dot", (230, 110, 60), "Enemies"),
                                ("um_event", "dot", (120, 220, 200), "Shrine or event"),
                ("um_gate", "dot", (180, 130, 255), "Gate to the next depth"),
                ("chest", "dot", poi_colors["chest"], "Treasure"),
                ("poi", "dot", poi_colors["quest_marker"], "Point of interest"),
                ("quest", "quest", None, "Quest available"),
                ("turn_in", "turn_in", None, "Quest ready to turn in"),
                ("npc", "dot", poi_colors["npc"], "NPC"),
            ]),
            ("Services", [(k, "glyph", None, t) for k, t in (
                ("flight", "Flight master"), ("inn", "Innkeeper (bind hearth)"), ("hearth", "Your hearth is bound here"),
                ("ride", "Riding trainer / mounts"), ("shop", "Vendor (buy / sell)"), ("class", "Class trainer"),
                ("rep", "Reputation quartermaster"), ("frontier", "Frontier Quartermaster"), ("story", "Storykeeper"), ("mail", "Mailbox"),
                ("auction", "Auction house"), ("bank", "Bank"), ("leader", "Faction leader"))]),
            ("Crafting and gathering", [(k, "glyph", None, t) for k, t in (
                ("prof", "Profession trainers"), ("forge", "Forge (ore to bars)"),
                ("sawmill", "Sawmill (logs to planks)"))]
             + [(k, "track", None, t) for k, t in (
                ("ore", "Ore vein (Mining)"), ("herb", "Herb (Herbalism)"), ("wood", "Tree (Woodcutting)"),
                ("fish", "Fishing pool (Fishing)"))
                if self.TRACK_PROFESSION[k] in known]),
        ]
        # the nodes you track always get their row (you chose them); everything else only if this map has one
        tracked = {k for k in ("ore", "herb", "wood", "fish") if self.TRACK_PROFESSION[k] in known}
        groups = [(head, [r for r in rows if r[0] in seen or r[0] in tracked]) for head, rows in groups]
        groups = [(head, rows) for head, rows in groups if rows]
        bottom = SCREEN_HEIGHT - 60 - 64
        n_rows = sum(len(r) for _h, r in groups) + len(groups)
        step = max(16, min(24, (bottom - ly) // max(1, n_rows)))
        # one column if it fits, otherwise crafting and gathering moves to a second column to the left
        cols = [groups] if n_rows * step <= bottom - ly or len(groups) < 2 else [groups[:-1], groups[-1:]]
        icon_scale = 0.8 if step >= 20 else 0.7
        top = ly
        col_x = [lx] if len(cols) == 1 else [lx, lx - 250]
        bottoms = []
        for cx_, col in zip(col_x, cols):
            y = top
            for head, rows in col:
                self.renderer.draw_text(screen, head, (cx_, y), color=(220, 200, 120))
                y += step
                for key, how, color, text in rows:
                    ix, iy = cx_ + 7, y + 7
                    if how == "turn_in":
                        self._draw_turn_in_mark(screen, ix, iy + 1, radius=7)
                    elif how == "quest":
                        self._draw_turn_in_mark(screen, ix, iy + 1, radius=7, glyph="!")
                    elif how == "glyph":
                        self._draw_service_icon(screen, key, ix, iy, scale=0.7)
                    elif how == "track":
                        self._draw_track_dot(screen, key, ix, iy)
                    elif how == "town":
                        if not self._medallion(screen, "town", ix, iy, icon_scale):
                            self._draw_town_glyph(screen, ix, iy + 2)
                    elif how == "boss":
                        boss_sample = self._get_boss_icon(None, size=20)
                        if boss_sample:
                            screen.blit(boss_sample, (cx_ - 3, y - 2))
                        else:
                            pygame.draw.circle(screen, (255, 0, 0), (ix, iy), 6)
                    elif not self._medallion(screen, key, ix, iy, icon_scale):
                        pygame.draw.circle(screen, color, (ix, iy), 6)
                    self.renderer.draw_text(screen, text, (cx_ + 22, y), color=(200, 200, 210))
                    y += step
            bottoms.append(y)
        ly = bottoms[0]
        self._legend_bottom = ly + 14 + 24 + 20

        # These three were UNREACHABLE: at some point a method got spliced into the middle of
        # this one and they ended up below `return icon` inside _get_boss_icon, where they also
        # referenced four locals (tilemap, zm, lx, ly) that only exist here. Python never
        # complained because dead code is not checked, so the map has quietly had no size
        # readout, no position readout and no "close map" hint for however long that has been
        # true. Moved back where they belong.
        ly += 14
        self.renderer.draw_text(screen, f"Size: {tilemap.width} x {tilemap.height}",
                                (lx, ly), color=(150, 150, 165))
        ly += 24
        self.renderer.draw_text(screen, f"Position: {zm.player_x}, {zm.player_y}",
                                (lx, ly), color=(150, 150, 165))
        # THE UNMAPPED: how much stronger the boss is for the groups of enemies still standing (world/unmapped/run.py)
        if getattr(tilemap, "is_unmapped", False):
            try:
                from world.unmapped import run as _UR
                _run = _UR.current()
                st = _run.standing() if _run is not None and getattr(_run, "boss", None) else None
            except Exception:                   # noqa: BLE001
                st = None
            if st is not None:
                n, elites, bonus = st
                ly += 40
                self.renderer.draw_text(screen, "The boss", (lx, ly), color=(220, 200, 120))
                ly += 26
                if n:
                    pct = round(bonus * 100)
                    self.renderer.draw_text(screen, f"+{pct}% health and damage", (lx, ly), color=(235, 150, 120))
                    ly += 24
                    what = f"{n} group{'s' if n != 1 else ''} of enemies standing"
                    self.renderer.draw_text(screen, what, (lx, ly), color=(170, 170, 185))
                    if elites:
                        ly += 22
                        self.renderer.draw_text(screen, f"({elites} of them elite)", (lx, ly), color=(170, 170, 185))
                else:
                    self.renderer.draw_text(screen, "No groups of enemies standing", (lx, ly), color=(150, 220, 140))

        # THE SECRETS COUNTER, bottom right (Kyle, 22 Nov 2026: "We could put it in the map, when we hit M in the bottom
        # right maybe? So per zone"). Open-world maps and towns only, and only where there's something to find.
        from world.secrets import get_secrets
        if get_secrets().counts_secrets(tilemap):
            got, total = get_secrets().zone_progress(tilemap.name)
            if total:
                label = f"Secrets {got}/{total}"
                sw = self.renderer.font_normal.size(label)[0]
                self.renderer.draw_text(screen, label, (SCREEN_WIDTH - sw - 24, SCREEN_HEIGHT - 34),
                                        color=(230, 200, 120) if got < total else (150, 230, 120))

        # CO-OP: friends in this zone and pings (ui/coop_maps.py); right-click pings (handle_event)
        self._ping_area = (tilemap, rect)
        from ui.quest_tracker import draw_flag
        from world.quest_manager import get_quest_manager
        pin = getattr(get_quest_manager(), "map_pin", None)
        if pin and pin["zone"] == tilemap.name:
            draw_flag(screen, *self._tile_to_screen(tilemap, rect, pin["x"], pin["y"]))
        try:
            from ui import coop_maps
            coop_maps.draw_zone(screen, self.renderer, tilemap.name,
                                lambda tx, ty: self._tile_to_screen(tilemap, rect, tx, ty))
        except Exception as exc:                      # noqa: BLE001 - co-op never takes the map down
            print(f"co-op zone map: {exc}")
        self._coop_footer(screen)
        footer = "Click an arrow: next zone   Click the map: leave a pin   M or ESC: close map"
        if getattr(tilemap, "is_unmapped", False):
            footer = "M or ESC: close map"
        fw = self.renderer.font_normal.size(footer)[0]
        self.renderer.draw_text(screen, footer,
                                (SCREEN_WIDTH // 2 - fw // 2, SCREEN_HEIGHT - 34),
                                color=(150, 150, 150))

    #: Tracked node colours: a small diamond, so it cannot be mistaken for the round NPC and
    #: portal dots.
    TRACK_COLORS = {"ore": (235, 150, 60), "herb": (110, 220, 90), "wood": (170, 120, 70),
                    "fish": (90, 190, 235)}
    TRACK_PROFESSION = {"ore": "mining", "herb": "herbalism", "wood": "woodcutting", "fish": "fishing"}

    def _tracked_professions(self):
        """The gathering trades the player has learned."""
        player = getattr(self.state_manager, "player", None)
        if player is None:
            return set()
        known = set(getattr(player, "known_professions", []) or [])
        return known & set(self.TRACK_PROFESSION.values())

    #: THE PAINTED MEDALLIONS (sheet MI1, docs/archive/map_icon_art_prompts.md, 22 Nov 2026). Kyle: "Let's just get an art
    #: prompt for all the map icons bro." Every glyph has its painted medallion in assets/icons/map/<name>.png; the
    #: drawn ones below stay as the fallback if a file's missing. Size is the diameter at scale 1.
    MEDALLION_SIZE = {"town": 22, "hearth": 26, "rep": 24, "player": 22, "portal": 16, "boat": 16, "chest": 16, "poi": 16,
                      "ore": 16, "herb": 16, "wood": 16, "fish": 16, "dungeon": 20, "leader": 24, "bank": 20,
                      "raid": 24, "story": 26}

    def _draw_turn_in_mark(self, screen, cx, cy, radius=9, glyph="?", color=None):
        """A gold "?" (ready to turn in) or "!" (a quest to take) on a dark disc with a gold ring: the overhead
        markers, map-sized."""
        getattr(self, "_seen", set()).add("turn_in" if glyph == "?" else "quest")
        gold = color or (255, 214, 92)
        pygame.draw.circle(screen, (20, 20, 20), (cx, cy), radius)
        pygame.draw.circle(screen, gold, (cx, cy), radius, 2)
        from ui import theme
        font = pygame.font.Font(theme.FONT_BOLD if hasattr(theme, "FONT_BOLD") else theme.FONT_REGULAR,
                                radius + 6)
        g = font.render(glyph, True, gold)
        screen.blit(g, g.get_rect(center=(cx, cy)))

    @staticmethod
    def _leader_ids():
        """The npc ids of the faction leaders data/factions/factions.json names (secret factions name none)."""
        if not hasattr(MapScreen, "_leaders_cache"):
            import json
            try:
                with open("data/factions/factions.json", encoding="utf-8") as f:
                    facs = json.load(f)["factions"]
            except (OSError, ValueError, KeyError):
                facs = {}
            MapScreen._leaders_cache = {(f.get("leader") or {}).get("npc_id") for f in facs.values()
                                        if not f.get("secret")} - {None}
        return MapScreen._leaders_cache

    @staticmethod
    def _inn_tiles(zm, zone):
        """Where this zone's settlement services stand: an innkeeper, a flight master or a class trainer (ambient
        people and vendors alike). A camp with a seller or two is a camp; a place with one of these is a town."""
        try:
            from world.ambient_npc_manager import get_ambient_npc_manager
            from world.travel_manager import services_for_npc
            npcs = list(get_ambient_npc_manager().get_npcs_in_zone(zone))
            vm = getattr(zm, "vendor_manager", None)
            if vm is not None:
                npcs += list(vm.get_vendors_in_zone(zone))
            hub = {"inn", "flight", "train_class"}
            return [(n.x, n.y) for n in npcs
                    if not getattr(n, "hidden", False) and hub & set(services_for_npc(n))]
        except Exception:
            return []

    @staticmethod
    def _leads_to_town(zm, zone, x, y):
        """Is the portal at (x, y) the way into a town map (tilemap.is_town)? Hidden ways in stay plain portals."""
        pm = getattr(zm, "portal_manager", None)
        dest = pm.get_destination(zone, x, y) if pm is not None else None
        if not dest:
            return False
        from world.hidden_zones import is_hidden
        from world.secrets import get_secrets
        if is_hidden(dest[0]) or get_secrets().is_hidden_tile(zone, x, y):
            return False
        z = (getattr(zm, "zones", {}) or {}).get(dest[0])
        tm = z.get("tilemap") if isinstance(z, dict) else getattr(z, "tilemap", z)
        return bool(getattr(tm, "is_town", False))

    @staticmethod
    def _draw_town_glyph(screen, cx, cy):
        """The town mark until its painted medallion lands: a gold house with a pennant, outlined dark."""
        gold, dark = (236, 196, 90), (30, 24, 16)
        body = pygame.Rect(cx - 6, cy - 2, 12, 8)
        roof = [(cx - 8, cy - 2), (cx, cy - 9), (cx + 8, cy - 2)]
        pygame.draw.rect(screen, gold, body)
        pygame.draw.polygon(screen, gold, roof)
        pygame.draw.rect(screen, dark, body, 1)
        pygame.draw.polygon(screen, dark, roof, 1)
        pygame.draw.rect(screen, dark, pygame.Rect(cx - 1, cy + 1, 3, 5))
        pygame.draw.line(screen, dark, (cx + 4, cy - 6), (cx + 4, cy - 13), 1)
        pygame.draw.polygon(screen, (200, 60, 50), [(cx + 5, cy - 13), (cx + 10, cy - 11), (cx + 5, cy - 9)])

    @staticmethod
    def _leads_to_dungeon(zm, zone, x, y):
        """Is the portal at (x, y) a dungeon's door? Never true for a hidden zone's way in, which stays a plain
        portal so the map doesn't tell anyone that one door is special."""
        pm = getattr(zm, "portal_manager", None)
        dest = pm.get_destination(zone, x, y) if pm is not None else None
        if not dest:
            return False
        from world.hidden_zones import is_hidden
        from world.secrets import get_secrets
        from world.zone_classification import is_dungeon
        # and never a door standing on secret ground nobody has found yet: that stays a plain portal too
        return is_dungeon(dest[0]) and not is_hidden(dest[0]) and not get_secrets().is_hidden_tile(zone, x, y)

    @staticmethod
    def _leads_to_raid(zm, zone, x, y):
        """Is the portal at (x, y) the way into a raid (world/raid.py)? Not its doors between its own maps, nor its way
        back out: only the door you go in by gets the raid's medallion (sheet MI3, Kyle, 13 Dec 2026)."""
        pm = getattr(zm, "portal_manager", None)
        dest = pm.get_destination(zone, x, y) if pm is not None else None
        if not dest:
            return False
        from world.raid import raid_of_zone
        return raid_of_zone(dest[0]) is not None and raid_of_zone(zone) is None
    _medallions = {}

    def _medallion(self, screen, name, cx, cy, scale=1.0):
        """Blit the painted medallion `name` centred on (cx, cy); False if there's no art for it."""
        size = max(8, int(self.MEDALLION_SIZE.get(name, 20) * scale))
        key = (name, size)
        if key not in self._medallions:
            import os
            path = f"assets/icons/map/{name}.png"
            art = None
            if os.path.exists(path):
                from ui.sprite_loader import get_icon_sprite
                art = get_icon_sprite(path, size)
            self._medallions[key] = art
        art = self._medallions[key]
        if art is None:
            return False
        screen.blit(art, (cx - art.get_width() // 2, cy - art.get_height() // 2))
        return True

    def _draw_track_dot(self, screen, kind, cx, cy):
        getattr(self, "_seen", set()).add(kind)
        if self._medallion(screen, kind, cx, cy):
            return
        color = self.TRACK_COLORS[kind]
        pts = [(cx, cy - 5), (cx + 5, cy), (cx, cy + 5), (cx - 5, cy)]
        pygame.draw.polygon(screen, (10, 10, 12), [(x + (1 if x > cx else -1 if x < cx else 0),
                                                    y + (1 if y > cy else -1 if y < cy else 0)) for x, y in pts])
        pygame.draw.polygon(screen, color, pts)

    def _draw_service_icon(self, screen, kind, cx, cy, scale=1.0):
        """Small procedural map glyphs: flight '!' / inn house / horseshoe / hearth star. The painted medallion wins
        where there is one (the Frontier Mark keeps its own art and ring below)."""
        getattr(self, "_seen", set()).add(kind)
        if kind != "frontier" and self._medallion(screen, kind, cx, cy, scale):
            return
        dark = (20, 20, 20)
        if kind == "flight":
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, FLIGHT_GREEN, (cx, cy), 8, 2)
            font = self.renderer._get_font(font_size=14)
            glyph = font.render("!", True, FLIGHT_GREEN)
            screen.blit(glyph, glyph.get_rect(center=(cx, cy)))
        elif kind == "inn":
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, INN_AMBER, (cx, cy), 8, 2)
            pygame.draw.polygon(screen, INN_AMBER, [(cx - 5, cy), (cx, cy - 5), (cx + 5, cy)])
            pygame.draw.rect(screen, INN_AMBER, (cx - 3, cy, 6, 4))
            pygame.draw.rect(screen, dark, (cx - 1, cy + 1, 2, 3))
        elif kind == "ride":
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, MOUNT_BLUE, (cx, cy), 8, 2)
            pygame.draw.arc(screen, MOUNT_BLUE, (cx - 4, cy - 4, 8, 8), 3.14159, 6.28318, 2)
            pygame.draw.line(screen, MOUNT_BLUE, (cx - 4, cy), (cx - 4, cy - 3), 2)
            pygame.draw.line(screen, MOUNT_BLUE, (cx + 3, cy), (cx + 3, cy - 3), 2)
        elif kind == "class":
            # sword: diagonal blade, crossguard, pommel
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, CLASS_VIOLET, (cx, cy), 8, 2)
            pygame.draw.line(screen, CLASS_VIOLET, (cx - 4, cy + 4), (cx + 4, cy - 4), 2)
            pygame.draw.line(screen, CLASS_VIOLET, (cx - 4, cy - 1), (cx + 1, cy + 4), 2)
        elif kind == "prof":
            # hammer: handle + head
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, PROF_TEAL, (cx, cy), 8, 2)
            pygame.draw.line(screen, PROF_TEAL, (cx - 3, cy + 4), (cx + 2, cy - 2), 2)
            pygame.draw.rect(screen, PROF_TEAL, (cx - 1, cy - 5, 6, 4))
        elif kind == "forge":
            # flame over an anvil base
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, FORGE_ORANGE, (cx, cy), 8, 2)
            pygame.draw.polygon(screen, FORGE_ORANGE, [(cx, cy - 5), (cx + 3, cy), (cx + 2, cy + 3), (cx - 2, cy + 3), (cx - 3, cy)])
            pygame.draw.rect(screen, dark, (cx - 1, cy - 1, 2, 3))
        elif kind == "sawmill":
            # circular saw blade
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, SAW_TAN, (cx, cy), 8, 2)
            pygame.draw.circle(screen, SAW_TAN, (cx, cy), 4)
            pygame.draw.circle(screen, dark, (cx, cy), 1)
            for dx, dy in ((0, -5), (0, 5), (-5, 0), (5, 0)):
                pygame.draw.rect(screen, SAW_TAN, (cx + dx - 1, cy + dy - 1, 2, 2))
        elif kind == "mail":
            # an envelope: a pale card with the flap's V across it
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, MAIL_WHITE, (cx, cy), 8, 2)
            pygame.draw.rect(screen, MAIL_WHITE, (cx - 4, cy - 3, 9, 6))
            pygame.draw.lines(screen, dark, False, [(cx - 4, cy - 3), (cx, cy + 1), (cx + 4, cy - 3)], 1)
        elif kind == "auction":
            # a gavel: a long head tipped across the top left, the handle down to the right, and the
            # block it strikes along the bottom
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, AUCTION_ROSE, (cx, cy), 8, 2)
            pygame.draw.line(screen, AUCTION_ROSE, (cx - 5, cy - 1), (cx - 1, cy - 5), 3)
            pygame.draw.line(screen, AUCTION_ROSE, (cx - 2, cy - 2), (cx + 3, cy + 3), 1)
            pygame.draw.line(screen, AUCTION_ROSE, (cx - 4, cy + 4), (cx + 1, cy + 4), 2)
        elif kind == "rep":
            # THE MERCANTILE MARK (Kyle, 22 Nov 2026: "a special mercantile icon on the map for rep vendors"). A
            # merchant's balance in lime inside a double ring, lime within gold, and a size up from every other glyph,
            # so a quartermaster reads as a different kind of shop from the plain coin at a glance: the beam across
            # the top on its post, a pan hanging from each end, and the foot it stands on.
            r = max(9, int(10 * scale))
            pygame.draw.circle(screen, dark, (cx, cy), r + 1)
            pygame.draw.circle(screen, HEARTH_GOLD, (cx, cy), r + 1, 1)
            pygame.draw.circle(screen, REP_LIME, (cx, cy), r - 1, 2)
            pygame.draw.line(screen, REP_LIME, (cx, cy - 5), (cx, cy + 4), 2)            # the post
            pygame.draw.line(screen, REP_LIME, (cx - 5, cy - 4), (cx + 5, cy - 4), 2)    # the beam
            pygame.draw.line(screen, REP_LIME, (cx - 3, cy + 5), (cx + 3, cy + 5), 2)    # the foot
            for px in (cx - 5, cx + 5):                                                   # the pans
                pygame.draw.line(screen, REP_LIME, (px, cy - 3), (px, cy - 1), 1)
                pygame.draw.polygon(screen, REP_LIME, [(px - 3, cy), (px + 3, cy), (px + 1, cy + 2), (px - 1, cy + 2)])
            pygame.draw.circle(screen, HEARTH_GOLD, (cx, cy - 5), 1)                     # the pin at the top
        elif kind == "frontier":
            # the Frontier Mark itself, ringed in gold so it sits with the other glyphs
            from ui.sprite_loader import get_icon_sprite
            size = max(10, int(18 * scale))
            art = get_icon_sprite("assets/icons/ui/frontier_mark.png", size)
            pygame.draw.circle(screen, dark, (cx, cy), size // 2 + 2)
            if art is not None:
                screen.blit(art, (cx - size // 2, cy - size // 2))
            pygame.draw.circle(screen, HEARTH_GOLD, (cx, cy), size // 2 + 2, 2)
        elif kind == "shop":
            # a coin: filled disc with a rim and a slot, which reads at 8px where
            # a coin-purse outline just turns into a blob
            pygame.draw.circle(screen, dark, (cx, cy), 8)
            pygame.draw.circle(screen, SHOP_YELLOW, (cx, cy), 8, 2)
            pygame.draw.circle(screen, SHOP_YELLOW, (cx, cy), 4)
            pygame.draw.line(screen, dark, (cx, cy - 3), (cx, cy + 3), 2)
        elif kind == "hearth":
            import math
            pts = []
            for i in range(10):
                ang = -math.pi / 2 + i * math.pi / 5
                r = (14 if i % 2 == 0 else 6.5) * scale
                pts.append((cx + r * math.cos(ang), cy + r * math.sin(ang)))
            pygame.draw.polygon(screen, dark, [(x + (x - cx) * 0.2, y + (y - cy) * 0.2) for x, y in pts])
            pygame.draw.polygon(screen, HEARTH_GOLD, pts)

    def _get_boss_icon(self, template, size=18, name=None):
        """Map marker for a boss, cached by (name, template, size).

        THE REAL CREATURE FIRST. boss_icons.py maps a stat template to one of eight themed
        portraits, which was the best available when nothing had art; now that every creature
        resolves to its own sprite, the map can show the thing the player is about to fight
        instead of a category. Compared side by side at 18px the sprite also simply reads
        better - the portraits are dark and low-contrast and half vanish against the map, while
        the sprites keep their colour and silhouette - so this is not consistency bought at the
        cost of legibility.

        Falls back to the old portrait, and then to None so callers can draw the plain dot,
        rather than letting a missing PNG crash the map's render loop."""
        cache_key = (name, template, size)
        if cache_key in self._boss_icon_cache:
            return self._boss_icon_cache[cache_key]
        if name:
            try:
                from ui.sprite_loader import get_creature_sprite
                # Asked for at a tile size that makes the 4.0 boss multiplier land on `size`,
                # so this marker and the dungeon floor are driven by the same scale table
                # rather than by a second opinion about how big a boss is.
                art = get_creature_sprite(name, template, max(1, round(size / 4.0)), boss=True)
                if art is not None and art.get_height():
                    k = size / art.get_height()
                    art = pygame.transform.smoothscale(
                        art, (max(1, round(art.get_width() * k)), size))
                    self._boss_icon_cache[cache_key] = art
                    return art
            except Exception:
                pass
        try:
            path = get_boss_icon_path(template)
            raw = pygame.image.load(str(path)).convert_alpha()
            icon = pygame.transform.smoothscale(raw, (size, size))
        except (pygame.error, FileNotFoundError):
            icon = None
        self._boss_icon_cache[cache_key] = icon
        return icon
