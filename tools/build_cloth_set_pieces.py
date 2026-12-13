#!/usr/bin/env python3
"""Fourteen tailoring pieces that finish cloth sets: one more slot for a look that had only two.

    PYTHONPATH=. python3 tools/build_cloth_set_pieces.py && PYTHONPATH=. python3 tools/build_crafted_sets.py \
        && PYTHONPATH=. python3 tools/curve_pass.py

(The curve pass matters: author() writes stats a little above the item-level line, and the full QA fails anything off
it. Rerunning this without it put twenty pieces back above the curve on 12 Dec 2026.)

Kyle, 11 Dec 2026, on cloth having the fewest crafted sets: "We don't [need more cloth], we can use current cloth and
just make more items at that level". So no new material and no new art: each piece is cut from the same bolt, at the
same level, skill and source as the pair it joins, with the same stat identity (so a frost caster's pair gets a frost
caster's third piece), stats from tools/build_crafted_gear.author and an icon from the cloth palette.

ADDITIVE: merges by recipe id into data/crafting/recipes.json's tailoring book and touches nothing else, so it is safe
to run twice. Run tools/build_crafted_sets.py after it to put the pieces into their sets.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
PATH = ROOT / "data/crafting/recipes.json"

#: (sibling recipe, new slot, name, flavour)
ADD = [
    ("p300_ta_frostweave_hands", "head", "Frostweave Hood", "Frostweave. It keeps your thoughts cool, or so the tailors say."),
    ("p300_ta_frostweave_waist", "wrist", "Frostweave Cuffs", "Frostweave, cut narrow. The frost on the hem never melts."),
    ("p300_ta_emberweave_head", "hands", "Emberweave Gloves", "Warm enough to hold a coal, if you don't hold it long."),
    ("p300_ta_moonsilk_wrist", "feet", "Moonsilk Slippers", "Moonsilk soles. They make no sound at all on stone."),
    ("p300_ta_shadowsilk_head", "hands", "Shadowsilk Gloves", "Your hands go dim in them, as if they're not quite there."),
    ("p300_ta_starweave_wrist", "feet", "Starweave Slippers", "Starweave, with a faint glint in the weave when you walk."),
    ("p300_ta_bloodsilk_legs", "hands", "Bloodsilk Gloves", "Bloodsilk. The red never fades, however often it's washed."),
    ("p300_ta_felcloth_chest", "legs", "Felcloth Leggings", "Felcloth, cut and hemmed by someone who knew better."),
    ("p300_ta_soulcloth_legs", "hands", "Soulcloth Gloves", "Soulcloth. They're always a little colder than your hands."),
    ("p300_ta_windwool_head", "legs", "Windwool Leggings", "Windwool. They ripple when there's no wind at all."),
    ("p300_ta_windwool_shoulder", "hands", "Windwool Gloves", "Windwool, light as breath and warm as a held hand."),
    ("p300_ta_imperial_silk_hands", "head", "Imperial Silk Hood", "Imperial silk, cut for a court that no longer exists."),
    ("p300_ta_imperial_silk_waist", "chest", "Imperial Silk Robe", "Imperial silk in a robe fit for a healer of the court."),
    # Kyle, 12 Dec 2026: "expand out uses with them to more patterns" (tools/build_windwool_silk.py)
    ("p300_ta_windwool_wrist", "waist", "Windwool Sash", "Windwool, knotted loose. It lifts a little whenever you cast."),
    ("p300_ta_windwool_wrist", "feet", "Windwool Slippers", "Windwool soles. You land from a jump like a leaf does."),
    ("p300_ta_windwool_shoulder", "back", "Windwool Cloak", "A cloak of windwool that billows in still rooms."),
    ("p300_ta_imperial_silk_waist", "shoulder", "Imperial Silk Mantle", "Imperial silk, pleated the way the old court liked it."),
    ("p300_ta_imperial_silk_waist", "wrist", "Imperial Silk Cuffs", "Imperial silk cuffs, stitched with a crest nobody remembers."),
    ("p300_ta_imperial_silk_hands", "back", "Imperial Silk Cloak", "Imperial silk, heavy as a promise and twice as fine."),
    ("p300_ta_voidweave_head", "legs", "Voidweave Leggings", "Voidweave. Looking at the folds too long makes you dizzy."),
]


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    # the piece takes its pair's identity exactly: author() varies identities by recipe id, which would put a
    # healer's slippers in a caster's set (Kyle, 11 Dec 2026: "Bro....")
    C.override_identity = lambda rid, ident: ident
    d = json.loads(PATH.read_text(encoding="utf-8"))
    book = d["professions"]["tailoring"]["recipes"]
    # a cloth icon for the slot: the one an existing cloth piece of that slot uses, nearest in item level
    cloth_icons = {}
    for _r in book.values():
        _it = (_r.get("output") or {}).get("item") or {}
        if _it.get("armor_type") == "cloth" and _it.get("icon_id"):
            cloth_icons.setdefault(_it["slot"], []).append((_it["item_level"], _it["icon_id"]))
    bad, n = [], 0
    for sib_id, slot, name, flav in ADD:
        sib = book.get(sib_id)
        if not sib:
            bad.append(f"{sib_id}: no such tailoring recipe")
            continue
        rid = f"{sib_id.rsplit('_', 1)[0]}_{slot}_set"
        r = copy.deepcopy(sib)
        r["name"] = name
        if r.get("source") == "quest":
            # a quest rewards the sibling, not this piece: copied as "quest", nothing would ever teach it
            # (tools/qa_recipe_sources.py, 12 Dec 2026), so the new piece is a world drop instead
            r["source"] = "drop"
        out = r["output"]
        old = out.pop("item")
        out["slot"] = slot
        out.pop("set_id", None)
        item = C.author(rid, {"name": name, "output": dict(out)}, old["identity"], flav)
        bad += C.audit_item("cloth set piece", rid, item)
        item["required_level"] = old["required_level"]
        item["flavor_text"] = flav
        pool = sorted(cloth_icons.get(slot, []), key=lambda x: (abs(x[0] - item["item_level"]), x[1]))
        if pool:
            item["icon_id"] = pool[0][1]
        out["item"] = item
        book[rid] = r
        n += 1
    if bad:
        raise SystemExit("\n".join(bad))
    PATH.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{n} cloth set pieces written")


if __name__ == "__main__":
    main()
