"""Main Hand or Off Hand? Asked when a dual-wielder casts a weapon imbue (Kyle, 30 Nov 2026: "Can we add shaman weapon
buffs to offhands too", then "Maybe when we select the skill it just....asks us").

Shared by the combat screen and the overworld cast screen, so the question looks and works the same in both. The
hand rides on the ability for the one cast (Ability._imbue_hand), and the buff branch in combat/abilities.py puts the
off hand's copy in its own one-at-a-time group with a proc that answers only the off hand's swings.
"""
import pygame

IMBUE_GROUP = "shaman_imbue"


def needs_hand_pick(actor, ability):
    """True when this cast is a weapon imbue and the caster has a weapon in each hand."""
    if getattr(ability, "exclusive_group", None) != IMBUE_GROUP:
        return False
    try:
        return bool(actor._offhand_weapon())
    except Exception:                                           # noqa: BLE001
        return False


def cast_on_hand(ability, hand, cast):
    """Run cast() with the imbue aimed at `hand` ("main" or "off"), and clear it after, whatever happens."""
    ability._imbue_hand = hand
    try:
        return cast()
    finally:
        ability._imbue_hand = None


def _current(actor, off):
    group = IMBUE_GROUP + ("_oh" if off else "")
    for e in (actor._effects() if hasattr(actor, "_effects") else []):
        if getattr(e, "exclusive_group", None) == group:
            return e.name.replace(" (Off Hand)", "")
    return None


class HandPicker:
    """A small centred box with two buttons. click() answers "main", "off", "cancel" or None (missed)."""
    W, H = 460, 190

    def __init__(self, actor, ability, screen_w, screen_h):
        self.actor, self.ability = actor, ability
        self.box = pygame.Rect((screen_w - self.W) // 2, (screen_h - self.H) // 2, self.W, self.H)
        bw = (self.W - 60) // 2
        self.main = pygame.Rect(self.box.x + 20, self.box.y + 70, bw, 80)
        self.off = pygame.Rect(self.main.right + 20, self.box.y + 70, bw, 80)

    def click(self, pos):
        if self.main.collidepoint(pos):
            return "main"
        if self.off.collidepoint(pos):
            return "off"
        if not self.box.collidepoint(pos):
            return "cancel"
        return None

    def render(self, screen, renderer, mouse_pos=None):
        shade = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        shade.fill((0, 0, 0, 140))
        screen.blit(shade, (0, 0))
        pygame.draw.rect(screen, (22, 24, 36), self.box, border_radius=6)
        pygame.draw.rect(screen, (200, 170, 90), self.box, 2, border_radius=6)
        renderer.draw_text(screen, f"{self.ability.name}: which weapon?", (self.box.x + 20, self.box.y + 18),
                           font_size=18, color=(255, 215, 120))
        renderer.draw_text(screen, "Esc or a click outside cancels it.", (self.box.x + 20, self.box.y + 44),
                           font_size=12, color=(160, 160, 170))
        try:
            mh = self.actor.equipment.get_main_hand_weapon()
        except Exception:                                       # noqa: BLE001
            mh = None
        try:
            oh = self.actor._offhand_weapon()
        except Exception:                                       # noqa: BLE001
            oh = None
        for rect, label, weapon, off in ((self.main, "Main Hand", mh, False), (self.off, "Off Hand", oh, True)):
            hot = mouse_pos is not None and rect.collidepoint(mouse_pos)
            pygame.draw.rect(screen, (50, 46, 26) if hot else (30, 32, 46), rect, border_radius=4)
            pygame.draw.rect(screen, (220, 190, 100) if hot else (120, 120, 140), rect, 2, border_radius=4)
            renderer.draw_text(screen, label, (rect.x + 10, rect.y + 8), font_size=16, color=(240, 240, 240))
            renderer.draw_text(screen, (getattr(weapon, "name", "") or "")[:28], (rect.x + 10, rect.y + 32),
                               font_size=12, color=(190, 190, 200))
            now = _current(self.actor, off)
            renderer.draw_text(screen, f"Now: {now}" if now else "Now: nothing", (rect.x + 10, rect.y + 54),
                               font_size=12, color=(150, 200, 150) if now else (140, 140, 150))
