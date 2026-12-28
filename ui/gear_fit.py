"""Who in a party could wear a piece of gear, and who it would be an upgrade for.

One rule, used by the vendor's upgrade arrows (ui/screens/vendor_screen.py) and the Need/Greed roll card
(ui/coop_rolls.py), so the two always agree.

Can wear: the member has a slot for it and the proficiency (entities/proficiency.can_equip). Upgrade: on gear whose
stats their class has a use for, a higher item level than the weakest piece they have in that slot (or an empty
slot), and a level they've reached. A sword of intellect isn't an upgrade for a warrior however high it is.
"""

import copy

_CLASS_MAP = None
#: what each cut of gear is for. It suits a class when there's nothing on it that the class has no use for: a healer who lives on spirit AND intellect is
#: glad of a caster's gloves, and a warrior still isn't glad of a sword with intellect on it (27 Dec 2026).
USES = {"str_physical": {"str"}, "agi_physical": {"agi"}, "int_caster": {"int"}, "spi_healer": {"int", "spi"}, "str_int_hybrid": {"str", "int"}, "agi_int_hybrid": {"agi", "int"}}


def class_map():
    """The class -> stat template map from the loot tables (loaded once)."""
    global _CLASS_MAP
    if _CLASS_MAP is None:
        try:
            from entities.loot_generator import LootGenerator
            _CLASS_MAP = LootGenerator().stat_templates.get("class_stat_template_map", {}) or {}
        except Exception:                                    # noqa: BLE001
            _CLASS_MAP = {}
    return _CLASS_MAP


def who_wants(item, members, cmap=None):
    """([members who can wear it], [(member, item levels better than what they wear there, the worn piece)]),
    upgrades best first."""
    from entities.equipment import PAIRED_SLOTS
    from entities.proficiency import can_equip
    cmap = class_map() if cmap is None else cmap
    tmpl = getattr(item, "stat_template", None)
    users, ups = [], []
    for m in members:
        try:
            if getattr(m, "recruit_id", None) == "asher":
                continue
            eq = m.equipment
            if not eq.has_slot_for(item):
                continue
            ok, _why = can_equip(m, item)
            if not ok:
                continue
            users.append(m)
            theirs = cmap.get(m.char_class)
            if tmpl and theirs and tmpl != theirs and not (tmpl in USES and theirs in USES and USES[tmpl] <= USES[theirs]):
                continue
            slot = m.auto_equip_slot(item) or getattr(item, "slot", None)
            slots = PAIRED_SLOTS.get(getattr(item, "slot", None)) or [slot]
            worn = [eq.get_equipped(sl) for sl in slots]
            weakest = min(worn, key=lambda w: (getattr(w, "item_level", 0) or 0) if w is not None else 0)
            have = (getattr(weakest, "item_level", 0) or 0) if weakest is not None else 0
            if tmpl and theirs and tmpl != theirs and getattr(weakest, "stat_template", None) == theirs:
                continue                                    # it would do, and what they've got there now was made for them
            gain = (getattr(item, "item_level", 0) or 0) - have
            if gain > 0 and (getattr(item, "required_level", 0) or 0) <= m.level:
                ups.append((m, gain, weakest))
        except Exception:                                    # noqa: BLE001
            continue
    ups.sort(key=lambda t: -t[1])
    return users, ups


ROW = 28
BETTER, SOON = (130, 225, 130), (225, 195, 100)


def says(item, party):
    """[(member, words, colour)]: the ones it would be an upgrade for, and then the ones who could only wear it. Kyle, 27 Dec 2026: "it should show who in
    our party can use it and who it'd be an upgrade for"."""
    if not getattr(item, "is_gear", False) or getattr(item, "bag_capacity", 0) or party is None:
        return []
    need = getattr(item, "required_level", 0) or 0
    any_level = copy.copy(item)
    any_level.required_level = 0
    users, ups = who_wants(any_level, list(getattr(party, "members", None) or ()))
    out = []
    for m, gain, worn in ups:
        words = "fills an empty slot" if worn is None else f"+{gain} item level{'s' if gain != 1 else ''}"
        out.append((m, words, BETTER) if m.level >= need else (m, f"upgrade at level {need}", SOON))
    out.sort(key=lambda t: t[2] is SOON)
    better = {id(m) for m, _g, _w in ups}
    return out + [(m, "can use it" if m.level >= need else f"can use it at level {need}", (165, 165, 178)) for m in users if id(m) not in better]


def strip(renderer, screen, item, party, x, y, w):
    """Draw who it's for, a face and a line each, from (x, y) down. -> how tall it was."""
    import pygame

    from ui.class_portrait import get_class_icon
    from ui.recruit_portrait import get_recruit_face
    rows = says(item, party)
    if not rows:
        renderer.draw_text(screen, "Nobody in your party can use it.", (x, y + 4), font_size=13, color=(150, 140, 140))
        return ROW
    for m, words, colour in rows:
        face = get_recruit_face(getattr(m, "recruit_id", None), ROW - 4) or get_class_icon(getattr(m, "char_class", None), ROW - 4)
        if face is not None:
            screen.blit(face, (x, y))
        up = colour in (BETTER, SOON)
        name = str(m.name).split()[0]
        tx = x + ROW + 4
        if up:
            pygame.draw.polygon(screen, colour, [(tx, y + 15), (tx + 5, y + 7), (tx + 10, y + 15)])
            tx += 16
        renderer.draw_text(screen, renderer.truncate(f"{name}: {words}", x + w - tx, font_size=13), (tx, y + 3), font_size=13, color=colour)
        y += ROW
    return ROW * len(rows)


def under_card(sm, screen, item, box):
    """The same, in a box of its own under an item's card (or over it, where there's no room under). -> the two boxes together."""
    import pygame

    from ui import kit
    party = getattr(sm, "get_party", lambda: None)()
    rows = says(item, party)
    if not rows or box is None:
        return box
    from core.game_states import GameState
    h = ROW * len(rows) + 14
    at = pygame.Rect(box.x, box.bottom + 4, max(box.w, 210), h)
    if at.bottom > screen.get_height():
        at.bottom = box.y - 4
    if at.y < 0:
        return box
    pygame.draw.rect(screen, (14, 14, 22), at, border_radius=6)
    kit.plate(screen, at, (22, 22, 32), (90, 90, 110), 1)
    strip(sm.states[GameState.INVENTORY].renderer, screen, item, party, at.x + 10, at.y + 8, at.w - 20)
    return box.union(at)
