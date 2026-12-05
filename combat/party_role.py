"""Each party member's role: tank, healer or dps (Kyle, 5 Dec 2026: "I think we need role selector in party. A small
indicator perhaps... Healer, tank, or dps").

A member's role is the one you picked on the Party screen (Character.party_role), else the one their spec is built
for (world/spec_gear_needs.SPEC_GEAR). A spec that does two jobs reads as its first until you choose.

Read by anything that has to know who's tanking, Rafa's Read the Room first of all ("Ensure it doesn't shed from
tank"): a member set to tank keeps every point of threat, whatever stance they're in.
"""

ROLES = ("tank", "healer", "dps")
LABEL = {"tank": "Tank", "healer": "Healer", "dps": "DPS"}
#: the indicator's colour, the usual three: blue tank, green healer, red damage
COLOR = {"tank": (90, 140, 225), "healer": (95, 200, 110), "dps": (215, 85, 80)}


def spec_role(character):
    """The role the character's spec is built for, or "dps" when there's no spec to read."""
    from entities.proficiency import active_spec
    from world.spec_gear_needs import SPEC_GEAR
    spec = active_spec(character)
    row = SPEC_GEAR.get(spec) if spec else None
    first = (row[2] if row else "dps").split("/")[0]
    return "tank" if first == "tank" else "healer" if first == "healer" else "dps"


def role_of(character):
    picked = getattr(character, "party_role", None)
    return picked if picked in ROLES else spec_role(character)


def next_role(character):
    """The role after this one, for the click-to-cycle button."""
    return ROLES[(ROLES.index(role_of(character)) + 1) % len(ROLES)]


def is_tanking(character):
    """Set to tank, or standing in a tank stance or form."""
    from combat.tank_stance import in_tank_posture
    return role_of(character) == "tank" or in_tank_posture(character)


def draw_role_icon(screen, character, rect, dim=False):
    """The role badge, a small round icon (Kyle: "a small icon perhaps. You can't put icon there since it blocks
    resource bar"): a shield for tank, a cross for healer, a sword for dps. Pinned to a portrait's top-left corner by
    the callers, which keeps it off every bar and off the form icon in the bottom-right."""
    import pygame
    role = role_of(character)
    # Kyle's art (5 Dec 2026): assets/ui/roles/role_<role>.png, a sun shield, a green cross and crossed swords. The
    # drawn badge below is only the fallback if a file's missing.
    img = _role_art(role, rect.width, dim)
    if img is not None:
        disc = pygame.Surface(rect.size, pygame.SRCALPHA)
        pygame.draw.circle(disc, (10, 9, 14, 190), (rect.width // 2, rect.height // 2), rect.width // 2)
        screen.blit(disc, rect.topleft)
        screen.blit(img, rect.topleft)
        return
    col = COLOR[role]
    if dim:
        col = tuple(c // 2 for c in col)
    r = rect.width // 2
    cx, cy = rect.center
    pygame.draw.circle(screen, (16, 15, 20), (cx, cy), r)
    pygame.draw.circle(screen, col, (cx, cy), r - 1)
    pygame.draw.circle(screen, (16, 15, 20), (cx, cy), r, 1)
    w = (250, 250, 250) if not dim else (170, 170, 170)
    u = max(1, rect.width / 14.0)
    if role == "tank":
        pts = [(cx - 4 * u, cy - 4 * u), (cx + 4 * u, cy - 4 * u), (cx + 4 * u, cy), (cx, cy + 5 * u), (cx - 4 * u, cy)]
        pygame.draw.polygon(screen, w, pts)
    elif role == "healer":
        t = max(2, int(2.2 * u))
        pygame.draw.rect(screen, w, pygame.Rect(int(cx - t / 2), int(cy - 4.5 * u), t, int(9 * u)))
        pygame.draw.rect(screen, w, pygame.Rect(int(cx - 4.5 * u), int(cy - t / 2), int(9 * u), t))
    else:
        # a sword point up and to the right: blade, crossguard across it, then the grip
        pygame.draw.line(screen, w, (cx - 1.5 * u, cy + 1.5 * u), (cx + 4.2 * u, cy - 4.2 * u), max(2, int(2.2 * u)))
        pygame.draw.line(screen, w, (cx - 3.0 * u, cy + 0.0 * u), (cx + 0.0 * u, cy + 3.0 * u), max(2, int(1.6 * u)))
        pygame.draw.line(screen, w, (cx - 3.8 * u, cy + 3.8 * u), (cx - 1.5 * u, cy + 1.5 * u), max(1, int(1.2 * u)))


_ART = {}


def _role_art(role, size, dim=False):
    key = (role, size, dim)
    if key not in _ART:
        import os
        import pygame
        path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "assets", "ui", "roles",
                            f"role_{role}.png")
        img = None
        try:
            img = pygame.transform.smoothscale(pygame.image.load(path).convert_alpha(), (size, size))
            if dim:
                img.fill((120, 120, 120, 255), special_flags=pygame.BLEND_RGBA_MULT)
        except Exception:                                           # noqa: BLE001
            img = None
        _ART[key] = img
    return _ART[key]
