"""
The title backdrop: the Valley of Trials (pinned, with drifting embers) and the rotating painted scenes after it.

Kyle, 5 Nov 2026, after seeing the moving version in the real game: "the title
screen is broken as the parallax is messed up... Let's do it stationary of the
VoT with only the embers moving... no zoom in with white flash on new game
either... once again, stationary, remove the blue mountains."

WHAT WAS HERE BEFORE AND WHY IT IS GONE
---------------------------------------
This module previously drifted all eight layers at different rates and dollied
them forward on New Game. It rendered correctly in stills and was fragmented in
motion - layers at different scales and offsets pull apart at their seams, and
the art was never cut for that: the layers are single paintings with hard
boundaries, not tiling plates with generous overlap.

The honest read is that selling a moving parallax needs art authored for it,
and grinding code against art that was not is how the last session went. A
still frame of a good painting with live embers over it looks better than a
moving one that comes apart, and it is a fraction of the work.

So: every layer is pinned. Only the embers move. No push-in, no bloom.

3_far_mesas is not loaded at all - those are Kyle's "blue mountains", painted
with a daytime blue-shift that never sat right under a red sunset. The cool
formations inside 4_mid_walls go the same way, cut by hue rather than by hand.
"""
import os

import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT

TITLE_DIR = os.path.join("assets", "backgrounds", "title")

#: (filename, ember drift x, ember drift y). Everything is pinned except the
#: dust, in screen-widths (or heights) per minute.
#:
#: 3_far_mesas is deliberately absent - see the module docstring.
LAYERS = (
    ("1_sky.png",           0.00,  0.00),
    ("2_clouds.png",        0.00,  0.00),
    ("4_mid_walls.png",     0.00,  0.00),
    ("5_valley.png",        0.00,  0.00),
    ("6_near_outcrops.png", 0.00,  0.00),
    ("7_fg_lip.png",        0.00,  0.00),
    ("8_dust.png",          0.25,  0.10),
)

#: Layers whose cool/lavender pixels are cut out rather than kept. Same
#: objection as the far mesas: wrong hue for this sky, and tinting them warm
#: only ever reached muddy.
CUT_COOL = {"4_mid_walls.png"}

_KEY_INNER = 70.0
_KEY_OUTER = 140.0


def _is_magenta_backed(surface):
    """True when the background is magenta rather than real alpha.

    Measured as a FRACTION of the image. Sampling corners instead got this
    wrong on the valley layer, whose bottom corners are solid rock: it scored
    2 of 4, was declared already-keyed, and blitted opaque over the sunset.
    """
    try:
        import numpy as np
    except ImportError:
        c = surface.get_at((1, 1))
        return c.r > 180 and c.b > 180 and c.g < 90
    rgb = pygame.surfarray.pixels3d(surface)
    mask = (rgb[:, :, 0] > 180) & (rgb[:, :, 2] > 180) & (rgb[:, :, 1] < 90)
    frac = float(mask.mean())
    del rgb
    return frac > 0.05


def _key_magenta(surface):
    """Replace a magenta background with alpha, feathering the edge.

    A distance threshold, not an exact colorkey: the magenta in these files
    measures ~(251, 3, 251) and differs between them, so matching (255, 0, 255)
    exactly removes almost nothing and leaves the layer opaque.
    """
    surface = surface.convert_alpha()
    bg = surface.get_at((1, 1))
    try:
        import numpy as np
    except ImportError:
        plain = surface.convert()
        plain.set_colorkey((bg.r, bg.g, bg.b))
        return plain

    rgb = pygame.surfarray.pixels3d(surface).astype("float32")
    alpha = pygame.surfarray.pixels_alpha(surface)
    dist = np.sqrt((rgb[:, :, 0] - bg.r) ** 2
                   + (rgb[:, :, 1] - bg.g) ** 2
                   + (rgb[:, :, 2] - bg.b) ** 2)
    ramp = np.clip((dist - _KEY_INNER) / (_KEY_OUTER - _KEY_INNER), 0.0, 1.0)
    alpha[:, :] = (ramp * 255).astype("uint8")
    del rgb, alpha
    return surface


def _clamp_faint_alpha(surface, floor=10):
    """Zero alpha too low to be art - it only ever shows up as a faint box."""
    try:
        import numpy as np
    except ImportError:
        return surface
    surface = surface.convert_alpha()
    alpha = pygame.surfarray.pixels_alpha(surface)
    alpha[alpha < floor] = 0
    del alpha
    return surface


def _cut_cool_pixels(surface, threshold=0.55):
    """Delete lavender pixels instead of trying to warm them.

    4_mid_walls holds both the warm canyon walls that frame the shot and a set
    of cool formations in the gap between them - measured, 12.3% of its rock
    at (177, 72, 120) against warm rock at (184, 63, 56). Tinting could not
    fix that: pushed hard enough to kill the purple it went muddy, because the
    colour is in the paint.

    They sit against open sky, so removing them costs nothing structurally.
    Keyed on blue relative to red, so warm rock scores zero and survives.
    """
    try:
        import numpy as np
    except ImportError:
        return surface
    surface = surface.convert_alpha()
    rgb = pygame.surfarray.pixels3d(surface).astype("float32")
    cool = np.clip((rgb[:, :, 2] - 0.45 * rgb[:, :, 0]) / 80.0, 0.0, 1.0)
    del rgb
    alpha = pygame.surfarray.pixels_alpha(surface)
    keep = np.clip((threshold - cool) / threshold, 0.0, 1.0)
    alpha[:, :] = (alpha * keep).astype("uint8")
    del alpha
    return surface


#: The rotating title scenes (Kyle, 3 Dec 2026: "the loading screen is a parrallex. Can we rotate a few loading
#: screens"). Each is four layers in assets/backgrounds/title/<key>/, sliced from one sheet by
#: tools/slice_title_scenes.py (claude/ui_background_prompts.md): the sky, then three keyed layers front to back.
#: The Valley of Trials stays as it was, pinned (Kyle, 5 Nov 2026); the new ones are painted as layers, so they're
#: allowed a slow, small sway by depth, scaled up just enough that no edge ever shows.
SCENE_LAYERS = ("1_sky.png", "2_far.png", "3_mid.png", "4_near.png")
SCENE_DEPTH = (0.0, 0.25, 0.55, 1.0)
#: (key, what drifts over it): "embers", "dust", "ash", "motes", "spores", "leaves"
SCENES = (
    ("barrens", "dust"),
    ("plaguelands", "ash"),
    ("sky", "motes"),
    ("deadwind", "spores"),
    ("azshara", "leaves"),
)
#: Crown of Storms (Kyle, 31 Dec 2026, his own four paintings): the expansion's opening. They're cut and ready, and shut with the rest of it until he says
#: so. Turn CROWN_OPEN on and they lead the rotation, with the expansion's name under the game's (ui/screens/menu_screen.py).
CROWN_OPEN = False
CROWN_SCENES = (
    ("crown_harbor", "snow"),
    ("crown_storm", "rain"),
    ("crown_kings", "snow"),
    ("crown_chain", "motes"),
)


def scene_list():
    return CROWN_SCENES + SCENES if CROWN_OPEN else SCENES


PARTICLES = {
    #  colour, count, size range, velocity (px/s), alpha
    "dust": ((235, 200, 150), 70, (1, 3), ((6, 18), (-4, 2)), 150),
    "ash": ((190, 190, 175), 90, (1, 3), ((-6, 6), (8, 22)), 140),
    "motes": ((255, 245, 210), 60, (1, 3), ((-4, 4), (-10, -3)), 200),
    "spores": ((200, 230, 110), 70, (1, 3), ((-5, 5), (-12, -4)), 170),
    "snow": ((235, 242, 255), 80, (1, 3), ((-10, 4), (14, 34)), 190),
    "rain": ((170, 195, 230), 130, (10, 18), ((-70, -50), (520, 700)), 90),
    "leaves": ((205, 90, 40), 45, (2, 4), ((10, 26), (10, 24)), 220),
}
#: Kyle, 4 Dec 2026: "the screens are a shaky mess... keep all layers stationary and just move motes of
#: dust/dirt/fire". The layers used to sway by depth, each stepping a whole pixel at its own moment, so the
#: painting juddered apart at its seams. Every layer is pinned again; only the particles and embers move.
SWAY_PX = 0
SWAY_PERIOD = 18.0
#: Kyle, 3 Dec 2026: "im liking the cycle on the title screen, crossfade every 10 seconds or so". Each scene holds
#: for CYCLE_SECONDS, then the next fades in over FADE_SECONDS. The next one is loaded early, while the current one
#: is just sitting there, so the fade never waits on the disk.
CYCLE_SECONDS = 10.0
FADE_SECONDS = 1.6
PRELOAD_AT = 2.0
_LAST = [None]
_VALLEY_CACHE = []


def available_scenes(root=None):
    """The scenes whose four layers are all in place, plus the Valley of Trials if it is."""
    base = root or TITLE_DIR
    out = []
    if os.path.exists(os.path.join(base, LAYERS[0][0])):
        out.append("valley_of_trials")
    for key, _p in scene_list():
        if all(os.path.exists(os.path.join(base, key, f)) for f in SCENE_LAYERS):
            out.append(key)
    return out


def _prepare_scene(root, key):
    """Read and scale one scene's layers. No display calls, so it can run on a worker thread."""
    pad = SWAY_PX * 2 + 4
    size = (SCREEN_WIDTH + pad, SCREEN_HEIGHT + pad)
    out = []
    for filename, depth in zip(SCENE_LAYERS, SCENE_DEPTH):
        try:
            raw = pygame.image.load(os.path.join(root, key, filename))
        except (pygame.error, FileNotFoundError):
            continue
        out.append((pygame.transform.smoothscale(raw, size), depth, filename == SCENE_LAYERS[0]))
    return out


class ParallaxBackdrop:
    """The title backdrop: one of the rotating scenes. With cycle=True (the title menu) it crossfades to another
    every CYCLE_SECONDS; without, it holds one scene.

    The Valley of Trials is pinned, with drifting embers (Kyle, 5 Nov 2026). Every other scene is four painted layers
    with a slow sway by depth and something drifting over it.

    Degrades rather than failing: a missing layer is skipped, and with no layers at all draw() paints a flat dusk
    and the menu still works.
    """

    def __init__(self, root=None, scene=None, cycle=False, prepared=None):
        self.root = root or TITLE_DIR
        self.cycle = cycle
        self.shown_for = 0.0      # seconds the current scene has been up
        self._next = None         # the scene fading in next (another ParallaxBackdrop, never cycling itself)
        self._fade_surf = None
        self.layers = []          # [(surface, drift_x, drift_y, depth), ...]
        self.particles = []
        self.particle_kind = None
        self.elapsed = 0.0
        self.scene = None
        self._loading = None      # [key, prepared layers or None] while a worker reads the next scene
        if cycle and not _VALLEY_CACHE and "valley_of_trials" in available_scenes(self.root):
            # build the Valley's keyed layers now, while the game is starting anyway, so the fade to it never stalls
            self._load_valley()
        self.reroll(scene, prepared)

    def reroll(self, scene=None, prepared=None):
        """Pick a scene (not the one shown last time, when there's a choice) and load it."""
        import random
        choices = available_scenes(self.root)
        if scene is None:
            pool = [c for c in choices if c != _LAST[0]] or choices
            if CROWN_OPEN and _LAST[0] is None:                    # the first thing that anybody sees when the game opens
                pool = [c for c in choices if c.startswith("crown_")] or pool
            scene = random.choice(pool) if pool else "valley_of_trials"
        _LAST[0] = scene
        self.scene = scene
        self.shown_for = 0.0
        self._next = None
        self._loading = None
        self.layers, self.particles, self.particle_kind = [], [], None
        if scene == "valley_of_trials":
            self._load_valley()
        else:
            self._load_scene(scene, prepared)

    def _load_valley(self):
        # keyed once and kept: the keying is the slow part, and the title comes back to this scene often
        if _VALLEY_CACHE:
            self.layers = list(_VALLEY_CACHE)
            return
        for filename, dx, dy in LAYERS:
            path = os.path.join(self.root, filename)
            if not os.path.exists(path):
                continue
            try:
                raw = pygame.image.load(path)
            except pygame.error:
                continue

            surf = _key_magenta(raw) if _is_magenta_backed(raw.convert_alpha()) \
                else raw.convert_alpha()
            surf = _clamp_faint_alpha(surf)
            if filename in CUT_COOL:
                surf = _cut_cool_pixels(surf)

            # Everything is pinned now, so each layer is scaled to cover the
            # screen exactly. The old build loaded them oversized to leave room
            # for drift; without drift that margin is just wasted memory and
            # pixels cropped off every edge.
            surf = pygame.transform.smoothscale(surf, (SCREEN_WIDTH, SCREEN_HEIGHT))
            self.layers.append((surf, dx, dy, 0.0))
        _VALLEY_CACHE[:] = self.layers

    def _load_scene(self, key, prepared=None):
        import random
        for surf, depth, sky in (prepared if prepared is not None else _prepare_scene(self.root, key)):
            surf = surf.convert() if sky else surf.convert_alpha()
            if not sky and _is_magenta_backed(surf):
                surf = _key_magenta(surf)
            self.layers.append((surf, 0.0, 0.0, depth))
        kind = dict(scene_list()).get(key)
        if kind in PARTICLES:
            self.particle_kind = kind
            colour, count, (lo, hi), ((vx0, vx1), (vy0, vy1)), alpha = PARTICLES[kind]
            for _ in range(count):
                self.particles.append([random.uniform(0, SCREEN_WIDTH), random.uniform(0, SCREEN_HEIGHT),
                                       random.uniform(vx0, vx1), random.uniform(vy0, vy1),
                                       random.randint(lo, hi), random.uniform(0, 6.28)])

    @property
    def loaded(self):
        return bool(self.layers)

    def _pick_next(self):
        import random
        pool = [c for c in available_scenes(self.root) if c != self.scene]
        return random.choice(pool) if pool else None

    def _start_loading(self, key):
        """Read the next scene on a worker thread (the Valley of Trials is cheap enough to build when it's due)."""
        job = [key, None]
        self._loading = job
        if key == "valley_of_trials":
            job[1] = []
            return
        import threading

        def work():
            try:
                job[1] = _prepare_scene(self.root, key)
            except Exception:
                job[1] = []
        threading.Thread(target=work, daemon=True).start()

    def _adopt(self, other):
        """Take over the faded-in scene's state, so the swap is invisible."""
        self.scene, self.layers = other.scene, other.layers
        self.particles, self.particle_kind, self.elapsed = other.particles, other.particle_kind, other.elapsed
        _LAST[0] = self.scene
        self.shown_for = 0.0
        self._next = None

    def update(self, dt):
        if self.cycle:
            self.shown_for += dt
            if self._next is None and self._loading is None and self.shown_for >= PRELOAD_AT:
                key = self._pick_next()
                if key:
                    self._start_loading(key)
            if self._loading is not None and self._loading[1] is not None:
                key, prepared = self._loading
                self._loading = None
                self._next = ParallaxBackdrop(self.root, scene=key, prepared=prepared or None)
                _LAST[0] = self.scene
            if self._next is not None and self.shown_for >= CYCLE_SECONDS:
                self._next.update(dt)
                if self.shown_for >= CYCLE_SECONDS + FADE_SECONDS:
                    self._adopt(self._next)
        self._advance(dt)

    def _advance(self, dt):
        self.elapsed += dt
        for p in self.particles:
            p[0] = (p[0] + p[2] * dt) % SCREEN_WIDTH
            p[1] = (p[1] + p[3] * dt) % SCREEN_HEIGHT

    def draw(self, screen):
        self._draw_scene(screen)
        nxt = self._next
        if self.cycle and nxt is not None and self.shown_for > CYCLE_SECONDS:
            t = min(1.0, (self.shown_for - CYCLE_SECONDS) / FADE_SECONDS)
            t = t * t * (3 - 2 * t)
            if self._fade_surf is None or self._fade_surf.get_size() != screen.get_size():
                self._fade_surf = pygame.Surface(screen.get_size()).convert()
            nxt._draw_scene(self._fade_surf)
            self._fade_surf.set_alpha(int(255 * t))
            screen.blit(self._fade_surf, (0, 0))

    def _draw_scene(self, screen):
        import math
        if not self.layers:
            screen.fill((42, 22, 48))
            return

        for surf, dx, dy, depth in self.layers:
            if surf.get_width() != SCREEN_WIDTH or surf.get_height() != SCREEN_HEIGHT:
                # a layered scene: centred and pinned (see SWAY_PX)
                screen.blit(surf, (-(surf.get_width() - SCREEN_WIDTH) // 2, -(surf.get_height() - SCREEN_HEIGHT) // 2))
                continue
            if dx == 0.0 and dy == 0.0:
                screen.blit(surf, (0, 0))
                continue

            # Embers: wrapped in both axes so the loop is seamless. Positive
            # drift_y rises, because the offset is subtracted from y.
            ox = (self.elapsed * dx * SCREEN_WIDTH / 60.0) % SCREEN_WIDTH
            oy = (self.elapsed * dy * SCREEN_HEIGHT / 60.0) % SCREEN_HEIGHT
            x, y = -ox, -oy
            screen.blit(surf, (x, y))
            screen.blit(surf, (x + SCREEN_WIDTH, y))
            screen.blit(surf, (x, y + SCREEN_HEIGHT))
            screen.blit(surf, (x + SCREEN_WIDTH, y + SCREEN_HEIGHT))

        if self.particles:
            colour, _n, _s, _v, alpha = PARTICLES[self.particle_kind]
            dot = pygame.Surface((10, 10), pygame.SRCALPHA)
            if self.particle_kind == "rain":
                sheet = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
                for x, y, vx, vy, size, _phase in self.particles:
                    pygame.draw.line(sheet, (*colour, alpha), (x, y), (x + vx * size / vy, y + size))
                screen.blit(sheet, (0, 0))
                return
            for x, y, _vx, _vy, size, phase in self.particles:
                a = int(alpha * (0.6 + 0.4 * math.sin(self.elapsed * 1.3 + phase)))
                dot.fill((0, 0, 0, 0))
                pygame.draw.circle(dot, (*colour, a), (5, 5), size)
                screen.blit(dot, (int(x) - 5, int(y) - 5))
