#!/usr/bin/env python3
"""Every crafted piece gets an upgrade kit. Idempotent.

    PYTHONPATH=. python3 tools/build_missing_kits.py

Kyle, 2 Dec 2026: "We 100% need kits". Measured that day: 489 of the 1,441 crafted gear patterns were made from a
material with no kit (world/upgrade_manager.MATERIAL_KITS), so they could never be upgraded. Nearly all were the top
of every trade, the Master tier at skill 300 and up, so the best crafted gear was the one gear you couldn't improve.

Two fixes:
  1. RETAG what was mis-tagged or untagged, onto a kit that already exists:
     - engineering's gear made from parts carried no material: it takes the metal kit of its band (Engineering's gear
       already shares Blacksmithing's metal kits, see MATERIAL_KITS);
     - enchanting's wands carried none: the wood kit of the plank they're turned from, else of their band;
     - one jewelcrafting piece of truesilver carried none, and one engineering gun said "dark" for dark iron.
  2. A NEW KIT for every material left without one (manticore, frostforged silver, chronoweave and the rest): a kit
     material (data/gathering/materials.json), its icon (a tint of the trade's top kit toward the material's own
     colour, a stand-in until kit art is drawn), a trainer recipe in the trade that works the material, and the
     material -> kit entry in data/professions/extra_kits.json (merged into MATERIAL_KITS at import).
The kit costs what the trade's other kits cost, scaled up at the Master tier, and needs a little less skill than the
first gear it upgrades. tools/qa_upgrade_kits.py checks that every crafted gear pattern has a kit.
"""
import collections
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

FILES = {"blacksmithing": ROOT / "data/blacksmithing/recipes.json",
         "leatherworking": ROOT / "data/leatherworking/recipes.json",
         "jewelcrafting": ROOT / "data/jewelcrafting/recipes.json",
         "enchanting": ROOT / "data/enchanting/recipes.json"}
CRAFTING = ROOT / "data/crafting/recipes.json"          # tailoring, woodworking, engineering
MATERIALS = ROOT / "data/gathering/materials.json"
EXTRA = ROOT / "data/professions/extra_kits.json"
ICONS = ROOT / "assets/gathering_nodes/upgrade_kits"

#: the trade that makes a material's kit, and a model kit of theirs whose icon is tinted for the new one
MAKER_ICON = {"blacksmithing": "upgrade_kit_elementium", "leatherworking": "upgrade_kit_fiendish",
              "tailoring": "upgrade_kit_runecloth", "woodworking": "upgrade_kit_sunheart",
              "jewelcrafting": "upgrade_kit_truesilver", "engineering": "upgrade_kit_resonant"}
#: what a kit eats besides the material itself, by trade (the trade's existing kits' shape)
EXTRAS = {"woodworking": {"fiber_warded": 2, "resin": 1}, "tailoring": {"thread_silken": 2},
          "leatherworking": {"thread_silken": 2}, "blacksmithing": {"flux_strong": 2},
          "jewelcrafting": {"flux_strong": 1}, "engineering": {"flux_strong": 1}}
#: how many of the material, by trade (Master tier doubles it)
COUNT = {"blacksmithing": 6, "leatherworking": 10, "tailoring": 5, "woodworking": 4, "jewelcrafting": 4,
         "engineering": 4}
CRAFTER = {"blacksmithing": "a blacksmith", "leatherworking": "a leatherworker", "tailoring": "a tailor",
           "woodworking": "a woodworker", "jewelcrafting": "a jeweller", "engineering": "an engineer"}
MAIN_PREFIX = ("bar_", "leather_", "bolt_", "plank_", "crystal_")


def recipe_files():
    """(path, doc, {rid: recipe}) for every file a crafted pattern can live in."""
    out = []
    for p, f in FILES.items():
        d = json.loads(f.read_text(encoding="utf-8"))
        out.append((f, d, d["recipes"]))
    d = json.loads(CRAFTING.read_text(encoding="utf-8"))
    for prof, v in d["professions"].items():
        out.append((CRAFTING, d, v["recipes"]))
    return out


def kit_skill(kits):
    """{kit material tier: the skill its recipe asks}"""
    from world.recipe_manager import _load_all_recipes
    out = {}
    for rid, (p, r) in _load_all_recipes().items():
        mid = str((r.get("output") or {}).get("material_id", ""))
        if mid in kits:
            out[kits[mid]] = min(out.get(kits[mid], 999), r.get("skill_required", 0))
    return out


def tint(src, dst, colour):
    from PIL import Image
    im = Image.open(src).convert("RGBA")
    px = im.load()
    r0, g0, b0 = colour
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            lum = (0.3 * r + 0.59 * g + 0.11 * b) / 255.0
            px[x, y] = (int(min(255, (0.45 * r + 0.55 * r0 * lum * 1.6))),
                        int(min(255, (0.45 * g + 0.55 * g0 * lum * 1.6))),
                        int(min(255, (0.45 * b + 0.55 * b0 * lum * 1.6))), a)
    im.save(dst)


def mean_colour(path):
    from PIL import Image
    im = Image.open(path).convert("RGBA")
    s = [0, 0, 0]
    n = 0
    for (r, g, b, a) in (im.get_flattened_data() if hasattr(im, "get_flattened_data") else im.getdata()):
        if a > 128:
            s[0] += r
            s[1] += g
            s[2] += b
            n += 1
    return tuple(int(v / max(1, n)) for v in s) if n else (180, 180, 180)


def main():
    from world.upgrade_manager import MATERIAL_KITS
    from world.gathering_manager import MATERIAL_TYPE_FOLDERS
    files = recipe_files()
    mats_doc = json.loads(MATERIALS.read_text(encoding="utf-8"))
    mats = mats_doc["materials"]
    have = set(MATERIAL_KITS.values())
    ks = kit_skill(MATERIAL_KITS)
    metals = sorted((s, m) for m, s in ks.items() if m in {
        "copper", "bronze", "iron", "steel", "mithril", "truesilver", "thorium", "arcanite", "elementium"})
    woods = sorted((s, m) for m, s in ks.items() if f"plank_{m}" in mats or m in ("ashwood", "ironbark"))

    def by_band(ladder, skill):
        pick = ladder[0][1]
        for s, m in ladder:
            if s <= skill:
                pick = m
        return pick

    # 1 retag
    retagged = collections.Counter()
    touched = set()
    for f, doc, recipes in files:
        for rid, r in recipes.items():
            o = r.get("output") or {}
            if o.get("kind") not in ("armor", "weapon"):
                continue
            m = o.get("material_tier")
            prof = f.stem if f != CRAFTING else next(p for p, v in doc["professions"].items() if v["recipes"] is recipes)
            prof = {"recipes": None}.get(prof, prof)
            if f in FILES.values():
                prof = next(p for p, ff in FILES.items() if ff == f)
            new = None
            if m == "dark":
                new = "dark_iron"
            elif not m:
                inputs = r.get("inputs") or {}
                bar = next((k[4:] for k in inputs if k.startswith("bar_") and k[4:] in have), None)
                plank = next((k[6:] for k in inputs if k.startswith("plank_") and k[6:] in have), None)
                if prof == "enchanting":
                    new = plank or by_band(woods, r.get("skill_required", 0))
                else:
                    new = bar or by_band(metals, r.get("skill_required", 0))
            if new and new != m:
                o["material_tier"] = new
                retagged[prof] += 1
                touched.add(f)
    for f in touched:
        doc = next(d for ff, d, _r in files if ff == f)
        f.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    files = recipe_files()

    # 2 new kits for whatever material is still without one
    need = collections.defaultdict(lambda: {"prof": collections.Counter(), "inputs": collections.Counter(),
                                            "skill": 999})
    for f, doc, recipes in files:
        prof_of = None
        if f == CRAFTING:
            prof_of = next(p for p, v in doc["professions"].items() if v["recipes"] is recipes)
        else:
            prof_of = next(p for p, ff in FILES.items() if ff == f)
        for rid, r in recipes.items():
            o = r.get("output") or {}
            m = o.get("material_tier")
            if o.get("kind") not in ("armor", "weapon") or not m or m in have:
                continue
            n = need[m]
            n["prof"][prof_of] += 1
            n["skill"] = min(n["skill"], r.get("skill_required", 0))
            for k in r.get("inputs") or {}:
                n["inputs"][k] += 1
    extra = json.loads(EXTRA.read_text(encoding="utf-8")) if EXTRA.exists() else {"kits": {}}
    folder = ROOT / "assets/gathering_nodes"
    made = []
    crafting = json.loads(CRAFTING.read_text(encoding="utf-8"))
    others = {p: json.loads(f.read_text(encoding="utf-8")) for p, f in FILES.items()}
    for m, n in sorted(need.items()):
        main = next((k for k, _c in n["inputs"].most_common() if k.startswith(MAIN_PREFIX) and k.endswith(m)), None) \
            or next((k for k, _c in n["inputs"].most_common() if k.startswith(MAIN_PREFIX)), None)
        if main is None:
            print(f"  ! {m}: no main material to build a kit from")
            continue
        # the trade that WORKS the material makes the kit (a frostforged silver ring still takes the smith's kit)
        maker = {"bar_": "blacksmithing", "leather_": "leatherworking", "bolt_": "tailoring",
                 "plank_": "woodworking", "crystal_": "engineering"}[next(p for p in MAIN_PREFIX if main.startswith(p))]
        if main.startswith("bar_") and m in ("gold", "silver"):
            maker = "jewelcrafting"                         # precious metals make jewellery, not armour
        master = n["skill"] >= 300
        kid = f"upgrade_kit_{m}"
        pretty = mats.get(main, {}).get("name", m.replace("_", " ").title()).replace(" Bar", "").replace(
            " Bolt", "").replace("Bolt of ", "").replace(" Plank", "").replace(" Leather", "")
        mats[kid] = {"name": f"{pretty} Upgrade Kit", "material_type": "upgrade_kit", "profession": maker,
                     "tier": "kit", "icon_id": kid, "stack_limit": 20,
                     "sell_price": int(mats.get(main, {}).get("sell_price", 400) * COUNT[maker] * (2 if master else 1)
                                       * 0.6),
                     "description": f"Everything needed to rework {pretty.lower()} gear, made by {CRAFTER[maker]}. "
                                    f"It only fits gear crafted from {pretty.lower()}."}
        icon = ICONS / f"{kid}.png"
        if not icon.exists():
            src_mat = mats.get(main, {})
            src = folder / MATERIAL_TYPE_FOLDERS.get(src_mat.get("material_type", ""), "") / \
                f"{src_mat.get('icon_id', main)}.png"
            colour = mean_colour(src) if src.exists() else (190, 190, 200)
            tint(ICONS / f"{MAKER_ICON[maker]}.png", icon, colour)
        inputs = {main: COUNT[maker] * (2 if master else 1)}
        inputs.update(EXTRAS[maker])
        skill = 300 if master else max(1, n["skill"] - 5)
        rec = {"name": f"{pretty} Upgrade Kit", "skill_required": skill,
               "skill_range": [skill + 5, skill + 15, skill + 25, skill + 35], "source": "trainer",
               "inputs": inputs, "output": {"kind": "material", "material_id": kid}}
        rid = f"kit_{m}"
        if maker in others:
            others[maker]["recipes"][rid] = rec
        else:
            crafting["professions"][maker]["recipes"][rid] = rec
        extra["kits"][kid] = m
        made.append((m, maker, skill))
    for p, d in others.items():
        FILES[p].write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    CRAFTING.write_text(json.dumps(crafting, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MATERIALS.write_text(json.dumps(mats_doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    extra["_notes"] = "tools/build_missing_kits.py writes this; world/upgrade_manager.py merges it into MATERIAL_KITS."
    EXTRA.write_text(json.dumps(extra, indent=1, sort_keys=True) + "\n", encoding="utf-8")
    print(f"retagged {sum(retagged.values())} ({dict(retagged)}); {len(made)} new kits:")
    for m, maker, skill in made:
        print(f"  {m:20} {maker:15} skill {skill}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
