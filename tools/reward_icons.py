"""Keep an epic's icon its own: a quest or reputation reward that drew one gets another (Kyle, 16 Nov 2026: "every
unique item in the game can only have ONE icon"; tools/qa_crafted_icons.py check 5).

Used by the reward builders that author through build_crafted_gear.author (whose colour picker knows nothing about
epics): tools/build_scarlet_monastery_quests.py, tools/build_plaguelands_rewards.py.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_EPIC = None


def epic_icons():
    """Every icon an epic owns: the named epics, the crafted epics, the reputation epics."""
    global _EPIC
    if _EPIC is not None:
        return _EPIC
    out = set()
    ep = json.loads((ROOT / "data/loot/epic_drops.json").read_text(encoding="utf-8"))
    out |= {d.get("icon_id") for k in ("world", "dungeon") for d in ep.get(k, [])}
    for path in sorted((ROOT / "data").glob("*/recipes.json")):
        d = json.loads(path.read_text(encoding="utf-8"))
        for book in (d["professions"].values() if "professions" in d else [d]):
            for r in (book.get("recipes") or {}).values():
                it = (r.get("output") or {}).get("item") or {}
                if it.get("rarity") in ("epic", "legendary"):
                    out.add(it.get("icon_id"))
    fr = json.loads((ROOT / "data/items/faction_rewards.json").read_text(encoding="utf-8"))["items"]
    out |= {i.get("icon_id") for i in fr.values() if i.get("rarity") == "epic"}
    out.discard(None)
    _EPIC = out
    return out


def unclash(item):
    """Give a non-epic item another icon if the one it drew belongs to an epic. True if it changed."""
    if item.get("rarity") in ("epic", "legendary") or item.get("icon_id") not in epic_icons():
        return False
    from entities.boss_loot import resolve_icon
    for i in range(1, 80):
        ic = resolve_icon(slot=item.get("slot"), armor_type=item.get("armor_type"),
                          weapon_type=item.get("weapon_type"), rarity=item.get("rarity"),
                          seed=f"unclash{i}:{item.get('name')}", explicit=None)
        if ic and ic not in epic_icons():
            item["icon_id"] = ic
            return True
    return False


#: which of the game's pictures a painted icon starts from: slot, slot and armour, or kind of weapon
_FAMILY = {
    "ring": ["gear_inv_jewelry_ring"], "neck": ["gear_inv_jewelry_necklace", "gear_inv_jewelry_amulet"],
    "back": ["gear_inv_misc_cape", "gear_wow_back_cape"], "trinket": ["gear_inv_jewelry_talisman", "gear_wow_trinket_aq"],
    "shield": ["gear_inv_shield"], "staff": ["gear_inv_staff"], "wand": ["gear_inv_wand"], "tome": ["gear_wow_tome_book", "gear_inv_tome"],
    "sword_1h": ["gear_inv_sword"], "sword_2h": ["gear_inv_sword"], "axe_1h": ["gear_inv_axe"], "axe_2h": ["gear_inv_axe"],
    "mace_1h": ["gear_inv_mace"], "mace_2h": ["gear_inv_hammer"], "dagger": ["gear_inv_weapon_shortblade"], "bow": ["gear_inv_weapon_bow"],
    "crossbow": ["gear_inv_weapon_crossbow"], "gun": ["gear_inv_weapon_rifle", "gear_wow_gun_rifle"],
    "polearm": ["gear_inv_weapon_halberd", "gear_inv_spear"], "libram": ["gear_inv_libram"], "idol": ["gear_wow_idol_idol", "gear_inv_idol"],
    ("chest", "cloth"): ["gear_inv_chest_cloth"], ("chest", "leather"): ["gear_inv_chest_leather", "gear_wow_chest_leather"],
    ("chest", "mail"): ["gear_inv_chest_chain", "gear_wow_chest_mail"], ("legs", "leather"): ["gear_wow_legs_leather"],
    ("legs", "mail"): ["gear_wow_legs_mail"], ("legs", "cloth"): ["gear_wow_legs_cloth"], ("legs", "plate"): ["gear_wow_legs_plate"],
    ("waist", "leather"): ["gear_inv_belt"], ("waist", "mail"): ["gear_inv_belt"], ("waist", "plate"): ["gear_inv_belt"],
    ("waist", "cloth"): ["gear_inv_belt"], ("hands", "leather"): ["gear_inv_gauntlets"], ("hands", "mail"): ["gear_inv_gauntlets"],
    ("hands", "plate"): ["gear_inv_gauntlets"], ("wrist", "leather"): ["gear_inv_bracer"], ("wrist", "mail"): ["gear_inv_bracer"],
    ("wrist", "plate"): ["gear_inv_bracer"], ("wrist", "cloth"): ["gear_inv_bracer"], ("shoulder", "leather"): ["gear_inv_shoulder"],
    ("shoulder", "mail"): ["gear_inv_shoulder"], ("shoulder", "plate"): ["gear_inv_shoulder"], ("shoulder", "cloth"): ["gear_inv_shoulder"],
    ("feet", "plate"): ["gear_inv_boots_plate"], ("feet", "leather"): ["gear_wow_feet_leather"], ("feet", "cloth"): ["gear_wow_feet_cloth"],
    ("feet", "mail"): ["gear_wow_feet_chain"],
}
_DRAWN = set()


def own_icon(d, uid, hue, pull=0.5, prefix="gear_epic_", start=None):
    """Give an epic a picture nothing else has: one of the game's for that kind of thing, turned toward `hue` (0..1), saved
    under the item's own name. A picture that's already there is left alone (Kyle, 19 Dec 2026: "colour-tinting or
    reusing existing icons is fine")."""
    import colorsys
    import re
    import zlib
    from PIL import Image
    own = prefix + re.sub(r"[^a-z0-9]+", "_", d["name"].lower().replace("'", "")).strip("_")
    path = ROOT / f"assets/icons/gear/{own}.png"
    d["icon_id"] = own
    if path.exists():
        return own
    kind = d.get("weapon_type") or d["slot"]
    want = _FAMILY.get(kind) or _FAMILY.get((d["slot"], d.get("armor_type"))) or ()
    pool = [p for p in sorted((ROOT / "assets/icons/gear").glob("*.png")) if any(re.match(w + r"(_|\d|\.)", p.name) for w in want)]
    if start:                                   # the caller knows which picture it wants
        pool = [ROOT / f"assets/icons/gear/{start}.png"]
        if not pool[0].exists():                # a letter, a scroll: it lives with the quest or the book pictures
            pool = sorted((ROOT / "assets/icons").rglob(f"{start}.png"))[:1]
    fresh = [p for p in pool if p.name not in _DRAWN] or pool
    if fresh:
        src = fresh[zlib.crc32(uid.encode()) % len(fresh)]
        _DRAWN.add(src.name)
    else:
        from entities.boss_loot import resolve_icon
        base = resolve_icon(slot=d["slot"], armor_type=d.get("armor_type"), weapon_type=d.get("weapon_type"), rarity="epic", seed=uid, explicit=None)
        src = next(iter((ROOT / "assets/icons").rglob(f"{base}.png")), None)
    if src is None:
        raise SystemExit(f"{d['name']}: no picture for a {kind}")
    im = Image.open(src).convert("RGBA")
    hue += (zlib.crc32(uid.encode()) % 9 - 4) / 100
    px = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a:
                h, s, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
                turn = ((hue - h + 0.5) % 1.0 - 0.5) * pull * min(1.0, 0.35 + s)
                r, g, b = colorsys.hsv_to_rgb((h + turn) % 1.0, min(1.0, s * 0.9 + 0.12), v)
                px[x, y] = (int(r * 255), int(g * 255), int(b * 255), a)
    im.save(path)
    return own
