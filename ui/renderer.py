"""
Placeholder renderer. Uses rectangles and text for UI.
"""
import pygame
from config import (
    COLOR_WHITE, COLOR_BLACK, COLOR_DARK_GRAY, COLOR_LIGHT_GRAY,
    COLOR_RED, COLOR_GREEN, COLOR_BLUE, FONT_SIZE_NORMAL, FONT_SIZE_LARGE
)
from ui import theme

#: "small" was accepted as a `size=` value in 24+ call sites across the UI
#: (item quantity corners, tooltips, ...) but _get_font's size branch only
#: ever recognized "normal" vs falling back to "large" for anything else -
#: so every one of those call sites was silently rendering at 40px (large)
#: instead of something actually smaller than normal. Found via a real
#: rendered screenshot of the materials tooltip showing overlapping text
#: lines, not a code-inspection guess. Every existing size="small" caller
#: gets a genuinely smaller font for free the moment this constant exists
#: and _get_font checks for it - no caller code needs to change.
FONT_SIZE_SMALL = 16



def _mix(a, b, t):
    """Colour a moved t of the way toward colour b."""
    t = max(0.0, min(1.0, t))
    return tuple(int(x + (y - x) * t) for x, y in zip(a[:3], b[:3]))

# DRAWN ONCE, THEN KEPT (Kyle, 23 Dec 2026: "with all the new changes we need to test lag and fps"). Seventeen buttons and
# five party frames were shading their gradients a line at a time and setting their words in type again on every frame.
_GRADIENTS, _WORDS = {}, {}


def gradient(width, height, top, bottom):
    """A top-to-bottom shade, as a picture. Don't draw on it: it's shared."""
    key = (width, height, tuple(top[:3]), tuple(bottom[:3]))
    surf = _GRADIENTS.get(key)
    if surf is None:
        if len(_GRADIENTS) > 500:
            _GRADIENTS.clear()
        surf = pygame.Surface((width, height))
        h = max(1, height - 1)
        for i in range(height):
            t = i / h
            pygame.draw.line(surf, tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3)), (0, i), (width - 1, i))
        _GRADIENTS[key] = surf
    return surf


def words(font, text, color):
    """`text` in type. The same words in the same face and colour are the same picture. Don't draw on it: it's shared."""
    key = (id(font), str(text), tuple(color))
    hit = _WORDS.get(key)
    if hit is None or hit[0] is not font:
        if len(_WORDS) > 1500:
            _WORDS.clear()
        hit = _WORDS[key] = (font, font.render(str(text), True, color))
    return hit[1]


class Renderer:
    """Shared UI drawing. Styled by ui/theme.py (Frontier Dark).

    Every screen draws through this, which is what lets the look change in
    one place: all 365 text draws in the UI call draw_text, all 55 buttons
    call draw_button. The font swap below therefore restyles all 26 screens
    at once.
    """

    def __init__(self):
        # Real vendored serif instead of pygame's built-in default font. The
        # sizes come from theme, NOT from config's old numbers - a TTF
        # measures `size` differently and the old values would overflow every
        # panel; see theme.FONT_SIZE_NORMAL's note on how they were chosen.
        self.font_large = pygame.font.Font(theme.FONT_BOLD, theme.FONT_SIZE_LARGE)
        self.font_normal = pygame.font.Font(theme.FONT_REGULAR, theme.FONT_SIZE_NORMAL)
        self.font_small = pygame.font.Font(theme.FONT_REGULAR, theme.FONT_SIZE_SMALL)
        self.font_bold = pygame.font.Font(theme.FONT_BOLD, theme.FONT_SIZE_NORMAL)
        self._font_cache = {}

    def draw_rect(self, screen, rect, color, fill=True):
        """Draw a plain rectangle.

        Left as-is on purpose. Many of its 57 call sites are selection
        highlights, bar backgrounds and swatches rather than windows, and
        turning all of them into framed panels would put a gold border around
        things that should not have one. Real windows use draw_panel.
        """
        if fill:
            pygame.draw.rect(screen, color, rect)
        else:
            pygame.draw.rect(screen, color, rect, 2)

    # ------------------------------------------------------------------ panels

    def draw_vgradient(self, screen, rect, top, bottom):
        """Vertical gradient fill. The single biggest visual difference
        between this theme and the flat fills it replaces."""
        if rect.width > 0 and rect.height > 0:
            screen.blit(gradient(rect.width, rect.height, top, bottom), rect.topleft)

    def draw_panel(self, screen, rect, selected=False, inset=False,
                   disabled=False, studs=True):
        """A Frontier Dark window: gradient body, gold frame, inner keyline,
        corner studs.

        This is the primitive screens migrate their raw pygame.draw.rect
        panels onto.

        inset     - darker body for a panel nested inside another panel (a
                    list row inside a list), so nesting reads without
                    stacking two gold frames.
        selected  - brighter frame, for the row the player has picked.
        disabled  - grey frame, for something visible but not currently
                    usable (an upgrade the player cannot afford yet), so the
                    ladder stays legible instead of being hidden.
        studs     - corner dots; turn them off for small or tightly packed
                    rects where four dots just read as noise.
        """
        rect = pygame.Rect(rect)
        if not inset and rect.width >= 260 and rect.height >= 180:
            # a whole window: the painted navy and gold frame (ui/kit.py, 24 Dec 2026)
            from ui import kit
            if kit.panel(screen, rect.inflate(12, 12), "case", 0.42, shadow=True, clasp=False):
                return
        top = theme.PANEL_INSET_TOP if inset else theme.PANEL_TOP
        bottom = theme.PANEL_INSET_BOTTOM if inset else theme.PANEL_BOTTOM
        self.draw_vgradient(screen, rect, top, bottom)

        frame = (theme.FRAME_DISABLED if disabled
                 else theme.FRAME_SELECTED if selected else theme.FRAME)
        pygame.draw.rect(screen, frame, rect, 2)
        if rect.width > 24 and rect.height > 24:
            pygame.draw.rect(screen, theme.FRAME_INNER, rect.inflate(-6, -6), 1)
        if studs and rect.width > 40 and rect.height > 40:
            colour = theme.FRAME_CORNER if not disabled else theme.FRAME_DISABLED
            for cx, cy in ((rect.x, rect.y), (rect.right - 1, rect.y),
                           (rect.x, rect.bottom - 1), (rect.right - 1, rect.bottom - 1)):
                pygame.draw.circle(screen, colour, (cx, cy), theme.CORNER_STUD)
    
    def _get_font(self, size="normal", font_size=None):
        """
        Resolve a font. `font_size` (an int pixel size) wins if given and is
        cached, otherwise fall back to the named 'small'/'normal'/'large'
        fonts - anything unrecognized still falls back to 'normal' (not
        'large'), so a typo'd size name degrades to a readable default
        instead of unexpectedly blowing up to the biggest font.
        """
        if font_size is not None:
            font_size = int(font_size)
            font = self._font_cache.get(font_size)
            if font is None:
                # Explicit pixel sizes go through the themed face too, so a
                # caller asking for font_size=18 gets Lora at 18 rather than
                # dropping back to pygame's default font mid-screen.
                font = pygame.font.Font(theme.FONT_REGULAR, font_size)
                self._font_cache[font_size] = font
            return font
        if size == "large":
            return self.font_large
        if size == "small":
            return self.font_small
        return self.font_normal

    def draw_text(self, screen, text, pos, y=None, color=COLOR_WHITE,
                  size="normal", font_size=None, center=False):
        """
        Draw text.

        Position may be given either as a tuple `(x, y)` or as two separate
        positional args `x, y`. `center` treats the position as the text's
        horizontal centre rather than its top-left. `font_size` requests an
        explicit pixel size instead of the named 'normal'/'large' fonts.
        """
        if y is not None and not isinstance(pos, (tuple, list)):
            x, y_pos = pos, y
        else:
            x, y_pos = pos

        font = self._get_font(size, font_size)
        surface = words(font, text, color)
        if size == "large" and font_size is None:                   # a heading lifts off whatever's behind it
            under = words(font, text, (8, 8, 14))
            spot = surface.get_rect(center=(x, y_pos + surface.get_height() // 2)).topleft if center else (x, y_pos)
            screen.blit(under, (spot[0] + 1, spot[1] + 2))
        if center:
            screen.blit(surface, surface.get_rect(center=(x, y_pos + surface.get_height() // 2)))
        else:
            screen.blit(surface, (x, y_pos))
    
    def wrap_text(self, text, max_width, size="normal", font_size=None):
        """
        Word-wrap text to fit within max_width pixels, measuring actual
        rendered text width rather than guessing by character count (which
        breaks for variable-width fonts and cuts messages off mid-word).
        Returns a list of line strings.

        MEASURE THE FONT YOU WILL ACTUALLY DRAW WITH. This used to resolve
        only 'normal' and 'large' - anything else, including the 'small' that
        every tooltip body is drawn in, silently measured at NORMAL size. That
        is wrong in the safe direction (over-wrapping), but it meant no caller
        wanting small text could wrap properly, so tooltips guessed their width
        at ~7px per character instead and the long ones ran off the box. Now it
        takes the same size/font_size pair draw_text does and resolves them
        through the same _get_font, so a wrap and the draw that follows it can
        no longer disagree about which font is on screen.
        """
        font = self._get_font(size=size, font_size=font_size)
        lines = []
        # a "\n" in the text is a line break (a blank line between paragraphs stays blank): the font has no glyph
        # for it, so it used to draw as a box mid-sentence
        for para in (text or "").split("\n"):
            current_line = ""
            for word in para.split(' '):
                test_line = f"{current_line} {word}".strip()
                if font.size(test_line)[0] <= max_width:
                    current_line = test_line
                else:
                    if current_line:
                        lines.append(current_line)
                    current_line = word
            lines.append(current_line)
        while len(lines) > 1 and not lines[-1]:
            lines.pop()

        return lines if lines else [""]

    def truncate(self, text, max_width, size="normal", font_size=None, ellipsis=".."):
        """Shorten `text` until it actually FITS max_width pixels.

        Screens used to truncate by character count (name[:12] + "..") with
        the counts hand-tuned against pygame's old default font. A real serif
        is proportional and measures differently, so those counts under-cut
        short words and overflowed on wide ones - visible as equipped item
        names spilling out of their slot boxes after the font swap.

        Measuring the real rendered width fixes it for every font, and keeps
        working if the theme's sizes change again.
        """
        font = self._get_font(size, font_size)
        if font.size(text)[0] <= max_width:
            return text
        ell = font.size(ellipsis)[0]
        budget = max(0, max_width - ell)
        lo, hi = 0, len(text)
        while lo < hi:
            mid = (lo + hi + 1) // 2
            if font.size(text[:mid])[0] <= budget:
                lo = mid
            else:
                hi = mid - 1
        return (text[:lo].rstrip() + ellipsis) if lo else ""

    def draw_button(self, screen, rect, text, color=None, text_color=None):
        """A themed button.

        All 55 button call sites across the UI come through here, so this one
        change restyles every button in the game.

        `color` is still accepted because callers pass a meaning with it -
        green for confirm, red for danger, grey for disabled. Rather than
        ignore it (which would flatten that meaning) or fill with it (which
        would undo the theme), it tints the FRAME while the body keeps the
        theme's gradient. A caller passing nothing gets the plain gold frame.
        """
        # HOVER AND PRESS (Kyle, 4 Dec 2026: "Hover and click feel"): under the mouse a button eases into a lighter
        # body, a brighter frame and a soft gold glow round it; held down, it sinks a pixel and darkens. The ease is
        # kept per button, so moving across a row of them reads as light following the pointer.
        rect = pygame.Rect(rect)
        h = self._hover_amount(rect)
        down = h > 0.5 and pygame.mouse.get_pressed()[0]
        if h > 0.02:
            glow = pygame.Surface((rect.w + 12, rect.h + 12), pygame.SRCALPHA)
            for i, a in enumerate((26, 44, 70)):
                pygame.draw.rect(glow, (*theme.ACCENT, int(a * h)), glow.get_rect().inflate(-4 * i, -4 * i),
                                 border_radius=6)
            screen.blit(glow, (rect.x - 6, rect.y - 6))
        if str(text) in ("Close", "Close (Esc)", "Close (J)", "Close (U)", "Close (T)") and rect.h >= 28:
            # every window closes on the same red wax seal (24 Dec 2026); the whole of the button still answers a click
            from ui import kit
            side = min(rect.h + 6, 50)
            if kit.seal(screen, pygame.Rect(rect.right - side, rect.centery - side // 2, side - 2, side)):
                return
        body = rect.move(0, 1) if down else rect
        # KYLE'S PAINTED BUTTONS (24 Dec 2026, ui/kit.py): blue enamel in a gold frame, red for careful, green for yes,
        # grey for not now, lit under the mouse. The drawn one below is only for when the art isn't there.
        from ui import kit
        name = kit.button_for(color)
        if min(rect.w, rect.h) >= 16 and kit.button(screen, body, name):
            if name in ("btn", "btn_down") and h > 0.02:
                kit.button(screen, body, "btn_hot", int(255 * h))
            if down:
                kit.button(screen, body, "btn_down", 170)
            ink = text_color or ((168, 164, 158) if name == "btn_off" else (246, 236, 214))
            font = self.font_bold if rect.h >= 24 else self._get_font(None, 12)
            while font.size(str(text))[0] > rect.w - 10 and font is not self._font_cache.get(10):
                font = self._get_font(None, 12) if font is self.font_bold else self._get_font(None, 10)
            self.draw_text_shadow(screen, text, body.center, font, color=_mix(ink, (255, 252, 240), h * 0.5), center=True)
            return
        top = _mix(theme.BTN_TOP, theme.BTN_TOP_HOVER, h)
        bottom = _mix(theme.BTN_BOTTOM, theme.BTN_BOTTOM_HOVER, h)
        if down:
            top, bottom = _mix(top, (0, 0, 0), 0.25), _mix(bottom, (0, 0, 0), 0.25)
        self.draw_vgradient(screen, body, top, bottom)
        pygame.draw.rect(screen, _mix(color or theme.FRAME, theme.FRAME_SELECTED, h * 0.6), body, 2)
        pygame.draw.line(screen, theme.FRAME_INNER,
                         (body.x + 3, body.y + 2), (body.right - 4, body.y + 2))

        text_surface = words(self.font_normal, text, _mix(text_color or theme.TEXT, (255, 248, 230), h * 0.5))
        text_rect = text_surface.get_rect(center=body.center)
        screen.blit(text_surface, text_rect)

    def _hover_amount(self, rect):
        """0..1, eased toward 1 while the mouse is over rect and back to 0 when it leaves (about a tenth of a second)."""
        import time
        now = time.perf_counter()
        key = (rect.x, rect.y, rect.w, rect.h)
        states = self.__dict__.setdefault("_hover", {})
        value, last = states.get(key, (0.0, now))
        if now - last > 0.5:
            value = 0.0                     # not drawn for a while: a fresh screen starts unlit
        want = 1.0 if rect.collidepoint(pygame.mouse.get_pos()) else 0.0
        step = min(1.0, (now - last) / 0.09)
        value += (want - value) * step if want < value else min(want - value, step)
        states[key] = (value, now)
        if len(states) > 600:
            for k in [k for k, (_v, t) in states.items() if now - t > 2.0]:
                del states[k]
        return value
    
    def draw_character_box(self, screen, char, pos):
        """Draw a character representation (placeholder)."""
        box_width, box_height = 150, 200
        box_rect = pygame.Rect(pos[0], pos[1], box_width, box_height)
        
        # Draw background
        self.draw_rect(screen, box_rect, COLOR_DARK_GRAY)
        self.draw_rect(screen, box_rect, COLOR_LIGHT_GRAY, fill=False)
        
        # Draw character info
        y_offset = pos[1] + 10
        self.draw_text(screen, f"{char.name}", (pos[0] + 10, y_offset))
        y_offset += 30
        self.draw_text(screen, f"Lvl {char.level} {char.char_class}", (pos[0] + 10, y_offset))
        y_offset += 30
        self.draw_text(screen, f"HP: {char.display_health}/{round(char.health)}", (pos[0] + 10, y_offset))
        y_offset += 25
        self.draw_text(screen, f"Mana: {char.display_mana}/{round(char.mana)}", (pos[0] + 10, y_offset))
    
    def bold(self, font_size):
        """The bold face at a pixel size (names and headings)."""
        key = ("bold", int(font_size))
        font = self._font_cache.get(key)
        if font is None:
            font = pygame.font.Font(theme.FONT_BOLD, int(font_size))
            self._font_cache[key] = font
        return font

    def draw_text_shadow(self, screen, text, pos, font, color=COLOR_WHITE, center=False):
        """Text with a one-pixel dark shadow, for anything drawn over a bar or art."""
        shadow = words(font, text, (8, 8, 10))
        face = words(font, text, color)
        r = face.get_rect(center=pos) if center else face.get_rect(topleft=pos)
        screen.blit(shadow, r.move(1, 1))
        screen.blit(face, r)
        return r

    def draw_health_bar(self, screen, pos, current, max_val, width=100, height=20, bar_color=None, show_text=True):
        """
        Draw a health/resource bar with the current/max numbers overlaid by
        default. bar_color lets callers use the right color per resource
        (green=HP, blue=mana, red=rage, yellow=energy); falls back to green
        if not specified, matching prior behavior.

        RESTYLED 27 Nov 2026 (Kyle: "the general UI isn't nice with character names, levels, resources"). It was a flat
        grey box, a flat fill and a light-grey outline with 14px numbers on top, on every screen. Now: a dark rounded
        trough, the fill shaded top to bottom with a thin highlight, and the numbers sized to the bar with a shadow.
        One function, so every screen's bars change together.
        """
        x, y = int(pos[0]), int(pos[1])
        width, height = max(4, int(width)), max(3, int(height))
        bar_rect = pygame.Rect(x, y, width, height)
        radius = min(4, height // 2)
        fill_color = bar_color if bar_color is not None else COLOR_GREEN

        pygame.draw.rect(screen, (16, 15, 19), bar_rect, border_radius=radius)
        frac = 0.0 if max_val <= 0 else max(0.0, min(1.0, current / max_val))
        fill_w = int(round(width * frac))
        if fill_w > 0:
            fill = pygame.Surface((fill_w, height), pygame.SRCALPHA)
            top = tuple(min(255, int(c * 1.18 + 18)) for c in fill_color[:3])
            bottom = tuple(int(c * 0.62) for c in fill_color[:3])
            fill.blit(gradient(fill_w, height, top, bottom), (0, 0))
            if height >= 6:
                pygame.draw.line(fill, (*[min(255, c + 60) for c in top], 120), (1, 1), (max(1, fill_w - 2), 1))
            mask = pygame.Surface((fill_w, height), pygame.SRCALPHA)
            pygame.draw.rect(mask, (255, 255, 255, 255), mask.get_rect(), border_radius=radius)
            fill.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
            screen.blit(fill, (x, y))
        pygame.draw.rect(screen, (74, 68, 60), bar_rect, 1, border_radius=radius)

        # Numeric overlay (e.g. "196/196"), centered on the bar. round()
        # not int() - current can be a real float (out-of-combat regen
        # ticks fractional HP every frame), and truncating would visibly
        # undercount by up to ~1 point vs. the character sheet's own
        # display_health, which rounds (see StatusEffectMixin.display_health).
        if show_text and height >= 9:
            text = f"{max(0, round(current))}/{round(max_val)}"      # overkill leaves health below 0
            font = self._get_font(None, max(9, min(14, height - 3)))
            self.draw_text_shadow(screen, text, bar_rect.center, font, color=(244, 242, 236), center=True)

    def draw_tabs(self, screen, tabs, active, x, y, width=None):
        """A row of tabs: names in the serif, the active one bright with a gold underline and a soft glow, the rest
        dim, over a thin rule the width of the panel. tabs is [(name, label)]; returns [(name, rect)] for clicks.
        Replaces the grey boxed buttons the tabbed screens used (Kyle, 27 Nov 2026: "make the tabs look more
        elegant")."""
        rects = []
        font = self.bold(15)
        cx = x
        h = 30
        for name, label in tabs:
            tw = font.size(label)[0]
            rect = pygame.Rect(cx, y, tw + 28, h)
            on = name == active
            hover = rect.collidepoint(pygame.mouse.get_pos())
            if on:
                glow = pygame.Surface(rect.size, pygame.SRCALPHA)
                for row in range(h):
                    a = int(34 * (row / h))
                    pygame.draw.line(glow, (214, 180, 96, a), (0, row), (rect.w, row))
                screen.blit(glow, rect.topleft)
                pygame.draw.line(screen, theme.FRAME_CORNER, (rect.x + 6, rect.bottom - 2),
                                 (rect.right - 6, rect.bottom - 2), 2)
            colour = theme.TEXT_HEADING if on else ((214, 206, 190) if hover else theme.TEXT_DIM)
            self.draw_text_shadow(screen, label, (rect.centerx, rect.centery - 1), font, color=colour, center=True)
            rects.append((name, rect))
            cx = rect.right + 4
        rule_w = (width if width else cx - x)
        pygame.draw.line(screen, theme.FRAME_INNER, (x, y + h), (x + rule_w, y + h), 1)
        return rects

    def draw_class_portrait(self, screen, center, radius, icon_surface,
                            border_color=None, border_width=3,
                            bg_color=(20, 20, 25)):
        """
        Round unit-frame portrait: a filled background disc, the class icon
        clipped to a circle on top, and a ring border - the "nicer bars"
        request's portrait half, WoW-unit-frame style. icon_surface may be
        None (custom CoA classes with no sourced icon, or a load failure);
        in that case only the empty ring + background disc draw, same
        "WIP" treatment as the character sheet's blank portrait box rather
        than guessing at a substitute face.
        """
        from config import COLOR_GOLD
        border_color = border_color if border_color is not None else COLOR_GOLD

        pygame.draw.circle(screen, bg_color, center, radius)

        if icon_surface is not None:
            # Clip the (square) icon to a circle via a mask surface, so a
            # square PNG reads as a round portrait instead of a square peg
            # sitting inside a circular border.
            diameter = radius * 2
            icon_scaled = pygame.transform.smoothscale(icon_surface, (diameter, diameter))
            mask = pygame.Surface((diameter, diameter), pygame.SRCALPHA)
            pygame.draw.circle(mask, (255, 255, 255, 255), (radius, radius), radius)
            clipped = icon_scaled.copy()
            clipped.blit(mask, (0, 0), special_flags=pygame.BLEND_RGBA_MIN)
            screen.blit(clipped, (center[0] - radius, center[1] - radius))

        pygame.draw.circle(screen, border_color, center, radius, border_width)
