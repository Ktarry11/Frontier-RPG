"""Who in a party could wear a piece of gear, and who it would be an upgrade for.

One rule, used by the vendor's upgrade arrows (ui/screens/vendor_screen.py) and the Need/Greed roll card
(ui/coop_rolls.py), so the two always agree.

Can wear: the member has a slot for it and the proficiency (entities/proficiency.can_equip).

Upgrade: a higher item level than the weakest piece they have in that slot (or an empty slot), and all of this too:
  - its stats are ones their SPEC gears for (world/spec_gear_needs), or their class while they've no spec yet;
  - it isn't made for another job: no defense or block rating for a damage dealer or a healer, no healing power for
    anybody but a healer, and a tank or a healer doesn't swap a piece made for the job for a plain one until the plain
    one is JOB_GAP item levels ahead;
  - a weapon suits how they fight (hands()). Kyle, 29 Dec 2026: "a warrior tank with sword and board, can technically
    use a 2H axe, would that show as an upgrade?" It did. It doesn't now.

Sidegrade (Kyle, the same morning: "we can do sidegrades too"): the stats are right, it's no more than NEAR item levels
behind, and it's a choice instead of an improvement. Either it's another way to fight (that two-hander), or it's made for
another job, or it's level with what they've got and has different stats on it.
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


TANK_STATS = {"defense_rating", "dodge_rating", "parry_rating", "block_rating", "block_value"}
HEAL_STATS = {"healing_power", "mp5", "healing_done_pct"}
#: how far ahead a plain piece has to be before it beats one that's made for tanking or healing
JOB_GAP = 10
#: how far behind a piece can be and still be worth a look as a sidegrade
NEAR = 3

_SPEC_WEAPONS = None


def spec_weapons(spec):
    """({"main_hand", "off_hand", "ranged"} -> the weapon types a spec fights with, whether it's a weapon in each hand), from data/items/spec_gear.json."""
    global _SPEC_WEAPONS
    if _SPEC_WEAPONS is None:
        import json
        from pathlib import Path
        try:
            _SPEC_WEAPONS = json.loads((Path(__file__).resolve().parent.parent / "data/items/spec_gear.json").read_text(encoding="utf-8"))
        except Exception:                                    # noqa: BLE001
            _SPEC_WEAPONS = {}
    row = _SPEC_WEAPONS.get(spec) or {}
    return row.get("weapons") or {}, bool(row.get("dual_wield"))


def _kind(item):
    """"two", "shield", "one" (a weapon for either hand) or "held" (a tome or the like). None for nothing."""
    if item is None:
        return None
    from entities.equipment import _load_weapon_type_hand
    hand = _load_weapon_type_hand(getattr(item, "weapon_type", None))
    if hand == "two_hand":
        return "two"
    if getattr(item, "block_value", 0) or "shield" in (getattr(item, "weapon_type", None), getattr(item, "armor_type", None)):
        return "shield"
    return "one" if hand in ("main_or_off", "one_hand", "main_hand") else "held"


def _level(item):
    return (getattr(item, "item_level", 0) or 0) if item is not None else 0


def hands(m, item, spec, tanks):
    """What a weapon, shield or off-hand would have to beat: (True, the worn piece or None), or (False, None) when it doesn't suit how they fight.
    What they're holding counts as a choice: a better two-hander is an upgrade over the two-hander in their hands, whatever the spec's book says."""
    from entities.equipment import _load_weapon_type_hand
    from entities.proficiency import can_dual_wield
    main, off = m.equipment.get_equipped("main_hand"), m.equipment.get_equipped("off_hand")
    weapons, pair = spec_weapons(spec)
    kind, big, no = _kind(item), _kind(main) == "two", (False, None)
    pair = pair and can_dual_wield(m)
    spec_big = _load_weapon_type_hand(weapons.get("main_hand")) == "two_hand"
    shielded = weapons.get("off_hand") == "shield" or (_kind(off) == "shield" and (tanks or (spec is not None and not spec_big and not pair)))
    if kind == "two":
        if big:
            return True, main
        if shielded or pair:
            return no
        return True, main if off is None or _kind(off) == "shield" else max(main, off, key=_level)          # it takes the place of both
    if kind == "one":
        if big:
            return (True, main) if shielded or pair or not spec_big else no
        if pair and _kind(off) in (None, "one"):
            return True, min(main, off, key=_level)
        return True, main
    if kind == "shield":
        if shielded:
            return True, off if _kind(off) == "shield" else None
        return no if big or pair or spec_big else (True, off)
    return no if big or shielded or pair else (True, off)


def _stats(item):
    return set(getattr(item, "primary_stats", None) or {}) | set(getattr(item, "secondary_stats", None) or {}) if item is not None else set()


KINDS = {"two": "two-hander", "one": "one-hander", "shield": "shield", "held": "off-hand"}


def _shape(item):
    return tuple(sorted((getattr(item, "primary_stats", None) or {}).items())) + tuple(sorted((getattr(item, "secondary_stats", None) or {}).items())) + (
        str(getattr(item, "proc", None)), str(getattr(item, "use", None)))


def weigh(m, item, cmap=None):
    """What a piece of gear is to one member: None (they can't wear it) or (verdict, item levels better, the worn piece, why), where the verdict is
    "up", "side" or "can". `why` is a word or two about a sidegrade."""
    from combat.party_role import role_of
    from entities.equipment import PAIRED_SLOTS
    from entities.proficiency import ARMOR_LADDER, active_spec, can_equip
    from world.spec_gear_needs import SPEC_GEAR
    cmap = class_map() if cmap is None else cmap
    eq = m.equipment
    if getattr(m, "recruit_id", None) == "asher" or not eq.has_slot_for(item) or not can_equip(m, item)[0]:
        return None
    can = ("can", 0, None, "")
    if (getattr(item, "required_level", 0) or 0) > m.level:
        return can
    tmpl, spec, role = getattr(item, "stat_template", None), active_spec(m), role_of(m)
    row = SPEC_GEAR.get(spec) if spec else None
    jobs = {role} | (set(row[2].split("/")) if row else set())
    theirs = row[1] if row else cmap.get(m.char_class)
    uses = USES.get(theirs)
    if uses and "healer" in jobs:
        uses = uses | {"int", "spi"}
    if tmpl and theirs and tmpl != theirs and not (tmpl in USES and uses and USES[tmpl] <= uses):
        return can
    has, why = _stats(item), ""
    if row and has & TANK_STATS and "tank" not in jobs:
        why = "for tanking"
    elif row and has & HEAL_STATS - {"mp5"} and "healer" not in jobs and theirs != "spi_healer":
        why = "for healing"
    slot = eq._resolve_slot(item)
    if slot in ("main_hand", "off_hand"):
        suits, weakest = hands(m, item, spec, role == "tank")
        if not suits:
            why = why or KINDS[_kind(item)]
            weakest = eq.get_equipped("main_hand") or eq.get_equipped("off_hand")
    else:
        worn = [eq.get_equipped(sl) for sl in PAIRED_SLOTS.get(getattr(item, "slot", None)) or [slot]]
        weakest = min(worn, key=_level)
    gain = _level(item) - _level(weakest)
    if role == "tank" and weakest is not None:                      # a tank doesn't give up plate for leather
        new, old = getattr(item, "armor_type", None), getattr(weakest, "armor_type", None)
        if new in ARMOR_LADDER and old in ARMOR_LADDER and ARMOR_LADDER.index(new) < ARMOR_LADDER.index(old):
            return can
    made_for = TANK_STATS if role == "tank" else HEAL_STATS if role == "healer" else set()
    if not why and _stats(weakest) & made_for and not has & made_for and gain < JOB_GAP:
        why = "for damage"
    if not why and tmpl and theirs and tmpl != theirs and getattr(weakest, "stat_template", None) == theirs:
        why = "other stats"                                         # it would do, and what they've got there now was made for them
    if weakest is None and slot not in ("main_hand", "off_hand"):
        why = ""                                                    # anything they can use beats a bare wrist
    if not why and gain > 0:
        return "up", gain, weakest, ""
    if gain < -NEAR or weakest is None or (not why and _shape(item) == _shape(weakest)):
        return can
    return "side", gain, weakest, why or "other stats"


def _each(item, members, cmap=None):
    for m in members:
        try:
            got = weigh(m, item, cmap)
        except Exception:                                    # noqa: BLE001
            got = None
        if got:
            yield m, got


def who_wants(item, members, cmap=None):
    """([members who can wear it], [(member, item levels better than what they wear there, the worn piece)]),
    upgrades best first."""
    all_ = list(_each(item, members, cmap))
    return [m for m, _g in all_], sorted(((m, g[1], g[2]) for m, g in all_ if g[0] == "up"), key=lambda t: -t[1])


def sidegrades(item, members, cmap=None):
    """[(member, why, the worn piece)]: the ones it's a choice for, and not an improvement."""
    return [(m, g[3], g[2]) for m, g in _each(item, members, cmap) if g[0] == "side"]


ROW = 28
BETTER, SOON, SIDE = (130, 225, 130), (225, 195, 100), (135, 190, 240)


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
        words = "empty slot" if worn is None else f"+{gain} item level{'s' if gain != 1 else ''}"
        out.append((m, words, BETTER) if m.level >= need else (m, f"upgrade at level {need}", SOON))
    out.sort(key=lambda t: t[2] is SOON)
    if ups or users:
        for m, why, _worn in sidegrades(any_level, users):
            out.append((m, f"sidegrade, {why}" if m.level >= need else f"sidegrade at level {need}", SIDE))
    better = {id(m) for m, _w, _c in out}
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
        elif colour == SIDE:                                # two arrows, one each way
            pygame.draw.polygon(screen, colour, [(tx, y + 8), (tx + 5, y + 5), (tx + 5, y + 11)])
            pygame.draw.polygon(screen, colour, [(tx + 11, y + 14), (tx + 6, y + 11), (tx + 6, y + 17)])
            tx += 16
        text = f"{name}: {words}"
        if renderer._get_font(font_size=13).size(text)[0] > x + w - tx:         # a narrow card says it's a sidegrade and leaves the reason off
            text = text.split(",")[0]
        renderer.draw_text(screen, renderer.truncate(text, x + w - tx, font_size=13), (tx, y + 3), font_size=13, color=colour)
        y += ROW
    return ROW * len(rows)


_MARKED = {}


def arrow(screen, rect, item, party):
    """A green arrow in the corner of a bag slot when what's in it would be better for somebody in the party (Kyle's friend, 29 Dec 2026: "I haven't seen
    any flags yet for upgrade gear even though I have upgrades". He was looking in his bags). -> whether it drew one."""
    import pygame

    from entities.proficiency import active_spec
    if party is None or not getattr(item, "is_gear", False) or getattr(item, "bag_capacity", 0):
        return False
    who = list(getattr(party, "members", None) or ())
    now = tuple((id(m), m.level, active_spec(m), getattr(m, "party_role", None), tuple(id(w) for w in m.equipment.slots.values())) for m in who)
    if _MARKED.get("party") != now:                         # somebody's changed what they're wearing
        _MARKED.clear()
        _MARKED["party"] = now
    key = (id(item), item.name, item.item_level)
    if key not in _MARKED:
        _MARKED[key] = bool(who_wants(item, who)[1])
    if not _MARKED[key]:
        return False
    x, y = rect.right - 15, rect.y + 13
    pygame.draw.polygon(screen, (12, 30, 14), [(x, y - 9), (x - 10, y + 6), (x + 10, y + 6)])
    pygame.draw.polygon(screen, BETTER, [(x, y - 6), (x - 7, y + 4), (x + 7, y + 4)])
    return True


def under_card(sm, screen, item, box, avoid=()):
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
    if at.y < 0 or at.collidelist(list(avoid)) >= 0:        # no room over it or under it: beside it, then
        beside = [pygame.Rect(x, max(0, min(box.y, screen.get_height() - h)), at.w, h) for x in (box.right + 4, box.x - 4 - at.w)]
        at = next((b for b in beside if screen.get_rect().contains(b) and b.collidelist(list(avoid)) < 0), None)
        if at is None:
            return box
    pygame.draw.rect(screen, (14, 14, 22), at, border_radius=6)
    kit.plate(screen, at, (22, 22, 32), (90, 90, 110), 1)
    strip(sm.states[GameState.INVENTORY].renderer, screen, item, party, at.x + 10, at.y + 8, at.w - 20)
    return box.union(at)
