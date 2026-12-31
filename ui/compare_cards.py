"""What somebody's wearing, next to something they might get (30 Dec 2026). A friend of Kyle's, at the auction house: "I can see the items I can use but they don't show me a comparison of what I am wearing currently". Kyle: "We should have it on the main
and also recruits", and "I like the option to select faces to see who's what". So there's a face for everybody in the party, the main character's picked to start with, and it stays picked from
one screen to the next. The auction house, the vendors and the quest rewards share this; the bags have cards of their own (ui/screens/inventory_screen.py) and the same rule for what's compared.
"""
import pygame

from ui import kit, theme

FACE = 30

BETTER, WORSE = (30, 255, 0), (230, 70, 60)


def worn_where(member, item):
    """What they're wearing where this would go: the one item in its slot, or both rings or both trinkets. Empty for anything that isn't gear, and for
    an empty slot."""
    eq = getattr(member, "equipment", None)
    if eq is None or not getattr(item, "is_gear", True) or not eq.has_slot_for(item) or getattr(item, "slot", None) == "bag":      # a bag isn't swapped for a bag, it's added
        return []
    from entities.equipment import PAIRED_SLOTS
    slots = PAIRED_SLOTS.get(getattr(item, "slot", None)) or [eq._resolve_slot(item)]
    return [w for w in (eq.get_equipped(s) for s in slots) if w is not None and w is not item]


def comparing(sm):
    """Whose gear things are compared with: the face that's picked, while they're still in the party. Nobody picked is the player."""
    who = getattr(sm, "compare_with", None)
    return who if any(m is who for m in sm.get_party().members) else sm.player


def pick(sm, faces, event):
    """A click on one of picker()'s faces. -> whether it was one"""
    if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
        for r, m in faces or ():
            if r.collidepoint(event.pos):
                sm.compare_with = m
                return True
    return False


def first(member):
    return str(member.name).split()[0]


def changes(member, item):
    """[(text, color)] for the bottom of the item's own card: what wearing it would change, and why they can't when they can't."""
    if not getattr(item, "is_gear", False) or getattr(item, "bag_capacity", 0) or getattr(item, "recipe_id", None):
        return []
    from entities.proficiency import can_equip
    from ui.screens.inventory_screen import _stat_deltas
    import copy
    any_level = copy.copy(item)
    any_level.required_level = 0
    ok, why = can_equip(member, any_level)
    if not ok:
        return [(f"{first(member)} can't use this: {why}", WORSE)]
    worn = worn_where(member, item)
    if not worn:
        return [(f"{first(member)} has nothing in that slot.", BETTER)]
    out = [(f"If {first(member)} equips this:", theme.TEXT_DIM)]
    return out + ([(t, BETTER if gain else WORSE) for t, gain in _stat_deltas(item, worn[:1])] or [("Nothing changes.", theme.TEXT_DIM)])


def cards(renderer, screen, member, item, box, width=300, lead=None):
    """The worn pieces' cards beside `box`, under `lead` (more lines, in a box of their own) when there is one. -> their boxes"""
    from ui.market_widgets import draw_tooltip, good_lines
    from world.market import goods as G
    if not getattr(item, "is_gear", False) or getattr(item, "recipe_id", None):
        return []
    from entities.proficiency import can_equip
    import copy
    any_level = copy.copy(item)
    any_level.required_level = 0
    able = can_equip(member, any_level)[0]                     # nothing to weigh it against when they could never use it
    out, x = [], box.right + 6
    if x + width > screen.get_width() - 6:
        x = box.x - 6 - width
    y = box.y
    if lead:
        out.append(draw_tooltip(renderer, screen, lead, (x, y), width=width, exactly=True))
        y = out[-1].bottom + 6
    for worn in worn_where(member, item) if able else []:
        lines = [(t, c) for t, c in good_lines(G.pack(worn), member) if not str(t).startswith("__coins__")]
        b = draw_tooltip(renderer, screen, [(f"{first(member)} is wearing", theme.TEXT_DIM)] + lines, (x, y), width=width, exactly=True)
        out.append(b)
        y = b.bottom + 6
    return out


def reward(renderer, screen, sm, item, box=None):
    """Pointing at a quest's reward: its own card first when `box` is None (the small ones haven't room for everything), then what it'd change and what
    they're wearing."""
    from ui.market_widgets import draw_tooltip, good_lines
    from world.market import goods as G
    who = comparing(sm)
    if box is None:
        lines = [(t, c) for t, c in good_lines(G.pack(item), who, party=sm.get_party()) if not str(t).startswith("__coins__")]
        box = draw_tooltip(renderer, screen, lines + changes(who, item), pygame.mouse.get_pos())
        cards(renderer, screen, who, item, box)
    else:
        cards(renderer, screen, who, item, box, lead=changes(who, item))


def faces(renderer, screen, members, picked, right, y, label=""):
    """A face for each of them, right-aligned, and the picked one has a gold frame. -> [(rect, member)]"""
    from ui.class_portrait import get_class_icon
    from ui.recruit_portrait import get_recruit_face
    out = []
    x = right - len(members) * (FACE + 6) + 6
    if label:
        renderer.draw_text(screen, label, (x - 10 - renderer._get_font("small").size(label)[0], y + 7), size="small", color=theme.TEXT_DIM)
    for m in members:
        r = pygame.Rect(x, y, FACE, FACE)
        face = get_recruit_face(getattr(m, "recruit_id", None), FACE) or get_class_icon(getattr(m, "char_class", None), FACE)
        pygame.draw.rect(screen, (16, 15, 20), r)
        if face is not None:
            screen.blit(face, face.get_rect(center=r.center))
        pygame.draw.rect(screen, kit.GILT if m is picked else (92, 82, 62), r.inflate(2, 2), 2 if m is picked else 1, border_radius=3)
        out.append((r, m))
        x += FACE + 6
    return out


def picker(renderer, screen, sm, right, y, label="Compare with"):
    """A face for everybody in the party, right-aligned. The picked one has a gold frame. -> [(rect, member)], for pick()"""
    return faces(renderer, screen, list(sm.get_party().members), comparing(sm), right, y, label)
