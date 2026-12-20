"""Who in a party could wear a piece of gear, and who it would be an upgrade for.

One rule, used by the vendor's upgrade arrows (ui/screens/vendor_screen.py) and the Need/Greed roll card
(ui/coop_rolls.py), so the two always agree.

Can wear: the member has a slot for it and the proficiency (entities/proficiency.can_equip). Upgrade: on gear whose
stats are cut for their class, a higher item level than the weakest piece they have in that slot (or an empty
slot), and a level they've reached. A sword of intellect isn't an upgrade for a warrior however high it is.
"""

_CLASS_MAP = None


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
            if getattr(m, "recruit_id", None) == "asher_coleman":
                continue
            eq = m.equipment
            if not eq.has_slot_for(item):
                continue
            ok, _why = can_equip(m, item)
            if not ok:
                continue
            users.append(m)
            if tmpl and cmap.get(m.char_class) and tmpl != cmap.get(m.char_class):
                continue
            slot = m.auto_equip_slot(item) or getattr(item, "slot", None)
            slots = PAIRED_SLOTS.get(getattr(item, "slot", None)) or [slot]
            worn = [eq.get_equipped(sl) for sl in slots]
            weakest = min(worn, key=lambda w: (getattr(w, "item_level", 0) or 0) if w is not None else 0)
            have = (getattr(weakest, "item_level", 0) or 0) if weakest is not None else 0
            gain = (getattr(item, "item_level", 0) or 0) - have
            if gain > 0 and (getattr(item, "required_level", 0) or 0) <= m.level:
                ups.append((m, gain, weakest))
        except Exception:                                    # noqa: BLE001
            continue
    ups.sort(key=lambda t: -t[1])
    return users, ups
