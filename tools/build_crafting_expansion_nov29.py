#!/usr/bin/env python3
"""The 29 Nov 2026 crafting expansion: everything a group brings to a dungeon to cover a gap in its line-up.

    PYTHONPATH=. python3 tools/build_crafting_expansion_nov29.py

Kyle, 29 Nov 2026, on how a group without a given cleanse handles the new dungeon mechanics (docs/encounter_rollout.md):
"if we ramp up crafting it could work?", "if we have a massively expanded auction house too that sells more
consumeables and also crafting materials", then "sure, you can massively expand both crafting and auction house. We
have the foundation, dont worry too much about holding back bro."

Every encounter mechanic tags its effect with a dispel school, and every answer is a class tool. This adds the paid
backup for each one, and spreads it across the trades (Kyle: "we cant just have alchemy fix everything too...thats a
copout. Enchanting, blacksmithing, engineering, woodworking etc. we have so many options"):

  Alchemy         Anti-Venom (poison), four tiers; protection potions at 20 and 30 below the old 40 and 55
  Tailoring       Poultices (disease), named for the cloth they're bound with
  Runecrafting    Hexbreaker Runes (curse), crushed in the fist
  Enchanting      Unbinding Dust (hostile magic)
  Leatherworking  Tourniquets (bleeds: physical damage over time, which no class cleanses)
  Engineering     Barrier Generators (a damage shield for three turns: "shield them"); the old stagger bombs already
                  interrupt, since a stun breaks a wind-up
  Blacksmithing   Battle Braces (less damage taken for two turns: "brace")
  Jewelcrafting   Waking Stones (can't be slept, rooted or stunned for a few turns; used on the warning, since a sleeper
                  can't reach their bags)
  Woodworking     Warding Charms, five schools (resistance for ten turns)
  Cooking         Warding dishes, five schools (resistance in the food slot, stacking with a protection potion)

A cure is a new consumable type ("cure"): every effect of its school(s) comes off the user (entities/consumable.py).
Everything else is a turn-based status (status_potion). Each party member carries their own; the player runs every
member's turn. The sim's smart party, with consumables, uses the cures, barriers, braces and bombs
(tools/sim_viability._prepared_move).

Skill is level x 5 less 5, as the 16 Nov expansion; half the recipes are taught and half drop. Icons are copies of the
nearest existing art until Kyle's sheet lands (docs/archive/crafting_nov29_icon_prompts.md).
"""
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_crafting_expansion_nov16 as X16  # noqa: E402  the ladders: herbs, vials, meats, skill curve

RECIPES = ROOT / "data/crafting/recipes.json"
CONS = ROOT / "data/consumables/consumable_types.json"
ICONS = ROOT / "assets/icons/consumables"
TAG = "29 Nov 2026 crafting expansion (tools/build_crafting_expansion_nov29.py)"
pick, HERBS, vial, skill_of = X16.pick, X16.HERBS, X16.vial, X16.skill_of

TIERS = [15, 30, 45, 58]
WORDS = ["Crude", "Sturdy", "Fine", "Masterwork"]


def ladder(mtype, prefix=None):
    """[(level, material id)] for an obtainable material family, by the level it's found or made at."""
    from world.market import catalog as C
    ok = C.obtainable()
    out = []
    for mid, m in MATS.items():
        if m.get("material_type") != mtype or mid not in ok or (prefix and not mid.startswith(prefix)):
            continue
        out.append((C.material_level(mid), mid))
    out.sort()
    # one per level band keeps the ladder readable
    seen, lad = set(), []
    for lv, mid in out:
        if lv not in seen:
            seen.add(lv)
            lad.append((lv, mid))
    return lad or [(1, next(iter(MATS)))]


def mix(*pairs):
    """{material: qty} from (material, qty) pairs, adding up repeats (a recipe's base herb can be its flavour herb)."""
    out = {}
    for mid, q in pairs:
        out[mid] = out.get(mid, 0) + q
    return out


#: classic enchanting and rune-ink ladders by level (the market's own levels for these are fuzzy)
DUSTS = [(1, "strange_dust"), (25, "soul_dust"), (35, "vision_dust"), (45, "dream_dust"), (55, "illusion_dust")]
ESSENCES = [(1, "lesser_magic_essence"), (15, "greater_magic_essence"), (20, "lesser_astral_essence"),
            (25, "greater_astral_essence"), (30, "lesser_mystic_essence"), (35, "greater_mystic_essence"),
            (40, "lesser_nether_essence"), (45, "greater_nether_essence"), (50, "lesser_eternal_essence"),
            (55, "greater_eternal_essence")]
CRYSTAL_LADDER = [(1, "crystal_quartz"), (15, "crystal_azure"), (30, "crystal_emberglass"), (42, "crystal_tideglass"),
                  (52, "crystal_voidglass")]
INKS = [(1, "rune_ink_strange"), (25, "rune_ink_soul"), (35, "rune_ink_vision"), (45, "rune_ink_dream"),
        (55, "rune_ink_illusion")]


def gem(L):
    """The rough gem a jewelcrafter finds around this level (the 16 Nov ladder is by skill)."""
    return pick([(s // 5 + 1, g) for s, g in X16.GEMS], L)


def cons_entry(cid, name, ctype, desc, L, sell, icon, **extra):
    c = {"consumable_id": cid, "name": name, "consumable_type": ctype, "description": desc, "effect_value": 0,
         "effect_duration": 0, "level_multiplier": 0.0, "required_level": L, "cooldown_seconds": 5,
         "stack_limit": 20, "vendor_price": 0, "sell_price": sell, "buff_category": None, "_source": TAG,
         "_icon_from": icon}
    c.update(extra)
    return c


def cure_line(prof, key, names, cleanse, words, inputs, icon):
    out = []
    for i, L in enumerate(TIERS):
        cid = f"{prof[:4]}_x29_{key}_{L}"
        c = cons_entry(cid, names[i], "cure", words, L, 12 + L * 3, icon, cleanse=list(cleanse))
        out.append((prof, f"{prof[:4]}_x29r_{key}_{L}", names[i], inputs(L), L, c))
    return out


def status_line(prof, key, rows, inputs, icon):
    """rows: [(level, name, description, apply_effect)]"""
    out = []
    for L, name, desc, eff in rows:
        cid = f"{prof[:4]}_x29_{key}_{L}"
        c = cons_entry(cid, name, "status_potion", desc, L, 20 + L * 4, icon, apply_effect=eff)
        out.append((prof, f"{prof[:4]}_x29r_{key}_{L}", name, inputs(L), L, c))
    return out


def recipes():
    """-> [(profession, recipe id, name, inputs, level, consumable)]: each trade owns one kind of answer.

    Kyle, 29 Nov 2026: "we cant just have alchemy fix everything too...thats a copout. Enchanting, blacksmithing,
    engineering, woodworking etc. we have so many options"."""
    CLOTH = ladder("cloth")
    LEATHER, PLANK, FIBER = ladder("leather"), ladder("plank"), ladder("fiber")
    out = []
    # ALCHEMY: poison
    out += cure_line("alchemy", "antivenom", ["Weak Anti-Venom", "Anti-Venom", "Strong Anti-Venom", "Potent Anti-Venom"],
                     ["poison"], "Bitter and green. Drink it and every poison in you is flushed out.",
                     lambda L: mix((pick(HERBS, L), 2), ("herb_briarthorn", 1), (vial(L), 1)), "elixir_agility_lesser")
    # TAILORING: disease (a poultice bound on with clean cloth)
    out += cure_line("tailoring", "poultice",
                     [f"{MATS[pick(CLOTH, L)]['name'].replace(' Cloth', '')} Poultice" for L in TIERS],
                     ["disease"], "Clean cloth soaked in herbs and bound tight. Every disease in you is drawn out.",
                     lambda L: mix((pick(CLOTH, L), 2), (pick(HERBS, L), 1), ("thread_coarse", 1)),
                     "elixir_fortitude_lesser")
    # RUNECRAFTING: curse (a rune you crush in your fist)
    out += cure_line("runecrafting", "hexbreaker", [f"{w} Hexbreaker Rune" for w in WORDS], ["curse"],
                     "Crush it in your fist and the rune's light runs up your arm. Every curse on you breaks.",
                     lambda L: mix((pick(INKS, L), 1), (gem(L), 1)), "elixir_of_insight")
    # ENCHANTING: magic (dust thrown over yourself)
    out += cure_line("enchanting", "unbinding", [f"{w} Unbinding Dust" for w in ("Faint", "Glowing", "Radiant",
                                                                                 "Brilliant")], ["magic"],
                     "A pinch of charged dust over your head. Every hostile spell on you comes apart.",
                     lambda L: mix((pick(DUSTS, L), 2), (pick(ESSENCES, L), 1)), "elixir_intellect_lesser")
    # LEATHERWORKING: bleeds (nothing else cleanses them)
    out += cure_line("leatherworking", "tourniquet", [f"{w} Tourniquet" for w in WORDS], ["bleed"],
                     "A strap of cured leather and a windlass. Every bleed on you is stopped.",
                     lambda L: {pick(LEATHER, L): 2, "thread_coarse": 1}, "elixir_dodge_lesser")
    # ENGINEERING: shields
    shields = [(L, f"{w} Barrier Generator", f"A brass puck that hums, then pops: a shield that soaks {amt} damage "
                f"for 3 turns. Smothers a blow the way a priest's shield would.",
                {"effect_id": f"barrier_generator_{L}", "name": "Barrier", "effect_type": "buff", "duration": 3,
                 "absorb": amt})
               for L, w, amt in ((20, "Pocket", 260), (35, "Field", 650), (50, "Reinforced", 1150),
                                 (60, "Overcharged", 1750))]
    out += status_line("engineering", "barrier", shields,
                       lambda L: mix((pick(X16.BARS, L), 1), (pick(X16.PARTS, L), 1), (pick(CRYSTAL_LADDER, L), 1)),
                       "device_goggleset")
    # BLACKSMITHING: brace
    braces = [(L, f"{w} Battle Brace", f"Plate straps you buckle over your guard: {cut}% less damage taken for 2 "
               f"turns. Buckle it on before the big one lands.",
               {"effect_id": f"battle_brace_{L}", "name": "Braced", "effect_type": "buff", "duration": 2,
                "stat_mods": {"damage_taken_pct": -cut / 100.0}})
              for L, w, cut in ((25, "Iron", 25), (40, "Mithril", 30), (55, "Thorium", 40))]
    out += status_line("blacksmithing", "brace", braces, lambda L: mix((pick(X16.BARS, L), 3), ("flux_weak", 1)),
                       "potion_free_action")
    # JEWELCRAFTING: waking stones (can't be slept, rooted or stunned for a while: use one on the warning)
    stones = [(L, f"{w} Waking Stone", f"Hold it and your mind stays your own: for {t} turns nothing can put you to "
               f"sleep, root you or stun you. Use it when the warning names you; a sleeper can't reach their bags.",
               {"effect_id": f"waking_stone_{L}", "name": "Wide Awake", "effect_type": "buff", "duration": t,
                "stat_mods": {"cc_immune": 1}})
              for L, w, t in ((20, "Dull", 2), (40, "Clear", 3), (58, "Flawless", 4))]
    out += status_line("jewelcrafting", "waking", stones, lambda L: mix((gem(L), 2)), "potion_free_action")
    # WOODWORKING: warding charms, resistance in its own slot of time
    for school, noun in (("fire", "Emberward"), ("frost", "Frostward"), ("nature", "Thornward"),
                         ("shadow", "Duskward"), ("arcane", "Spellward")):
        rows = [(L, f"{w}{noun} Charm", f"A carved charm that drinks {school}: +{amt} {school.title()} Resistance "
                 f"for 10 turns.",
                 {"effect_id": f"ward_charm_{school}_{L}", "name": f"{noun} Charm", "effect_type": "buff",
                  "duration": 10, "stat_mods": {f"{school}_resistance": amt}})
                for L, w, amt in ((30, "", 30), (50, "Greater ", 50))]
        out += status_line("woodworking", f"{school}_charm", rows,
                           lambda L: {pick(PLANK, L): 2, pick(FIBER, L): 1}, "elixir_of_warding")
    # ALCHEMY: protection potions below the old ones
    for school, icon in (("fire", "elixir_ward_fire_greater"), ("frost", "elixir_ward_frost_greater"),
                         ("nature", "elixir_ward_nature_greater"), ("shadow", "elixir_ward_shadow_greater"),
                         ("arcane", "elixir_of_warding")):
        for L, word, amt in ((20, "Minor ", 15), (30, "Lesser ", 25)):
            st = {f"{school}_resistance": amt}
            name = f"{word}{school.title()} Protection Potion"
            c = cons_entry(f"alch_x29_{school}_protection_{L}", name, "elixir",
                           f"{X16.stat_words(st)} for 30 minutes. Guardian elixir: one at a time.", L, 30 + L * 3,
                           icon, effect_duration=1800, buff_category="guardian", stat_bonuses=st)
            out.append(("alchemy", f"alch_x29r_{school}_protection_{L}", name,
                        mix((pick(HERBS, L), 2), ("herb_stranglekelp", 1), (vial(L), 1)), L, c))
    return out


WARDING = [
    ("fire", "Smoldering Chili", "fire_resistance", lambda L: {X16.pick(X16.MEATS, L): 2, "cook_spice": 2},
     "meal_cooked_firebrand_ribs", "Meat and peppers stewed until the heat gets into you and stays."),
    ("frost", "Thawing Broth", "frost_resistance", lambda L: {X16.pick(X16.MEATS, L): 1, "cook_stock": 1,
                                                              "cook_roots": 1},
     "meal_cooked_seared_cut", "A broth that warms you to the bone and keeps the cold out."),
    ("nature", "Bitterleaf Stew", "nature_resistance", lambda L: {X16.pick(HERBS, L): 1, "cook_roots": 1,
                                                                  "cook_water": 1},
     "meal_cooked_trail_dumplings", "Greens so bitter your blood forgets how to take a venom."),
    ("shadow", "Blackbread Trencher", "shadow_resistance", lambda L: {"cook_bread": 1, X16.pick(X16.MEATS, L): 1,
                                                                      "cook_mushroom": 1},
     "meal_cooked_cutlets", "Dark bread soaked in gravy, the kind priests swear keeps the shadows off."),
    ("arcane", "Spellward Pie", "arcane_resistance", lambda L: {X16.pick(X16.FISH, L): 1, "cook_flour": 1,
                                                                "cook_cheese": 1},
     "meal_cooked_sagefish_delight", "A pie with a crust that, somehow, hums."),
]


def cooking():
    out = []
    for key, noun, stat, inputs, icon, words in WARDING:
        for L, word, amt in ((35, "", 15), (55, "Hearty ", 25)):
            st = {stat: amt, "stamina": round(L / 5)}
            name = f"{word}{noun}"
            cid = f"meal_cooked_x29_{key}_{L}"
            hp = int(round(X16.interp(X16.HP_MEAL, L) / 10) * 10)
            secs = int(round(X16.interp(X16.SECS, L)))
            cons = {"consumable_id": cid, "name": name, "consumable_type": "meal",
                    "description": f"{words} Restores health over {secs} seconds while you rest, and leaves you "
                                   f"well fed ({X16.stat_words(st)}) for 30 minutes.",
                    "effect_value": hp, "effect_duration": secs, "level_multiplier": 0.0, "required_level": L,
                    "cooldown_seconds": 2, "stack_limit": 20, "vendor_price": 0, "sell_price": 8 + L * 3,
                    "buff_category": "food", "stat_bonuses": st, "_source": TAG, "_icon_from": icon}
            out.append(("cooking", f"cook_x29_{key}_{L}", name, inputs(L), L, cons))
    return out


FLAT = {p: ROOT / f"data/{p}/recipes.json" for p in ("blacksmithing", "leatherworking", "jewelcrafting",
                                                         "enchanting", "runecrafting")}


def main():
    global MATS
    MATS = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    X16.MATS = MATS
    rd = json.loads(RECIPES.read_text(encoding="utf-8"))
    flat = {p: json.loads(f.read_text(encoding="utf-8")) for p, f in FLAT.items()}
    cd = json.loads(CONS.read_text(encoding="utf-8"))

    def book(prof):
        return flat[prof]["recipes"] if prof in flat else rd["professions"][prof]["recipes"]
    taken = set()
    for lst in cd.values():
        if isinstance(lst, list):
            taken |= {c["name"] for c in lst if not str(c.get("_source", "")).startswith("29 Nov 2026 crafting")}
    for prof in list(rd["professions"]) + list(flat):
        taken |= {r["name"] for rid, r in book(prof).items() if isinstance(r, dict) and "x29" not in rid}
    taken |= {m["name"] for m in MATS.values()}
    rows = recipes() + cooking()
    for prof in list(rd["professions"]) + list(flat):
        R = book(prof)
        for k in [k for k in R if "x29" in k]:
            del R[k]
    bad, new_cons, counts, seen = [], {}, {}, {}
    for prof, rid, name, inputs, L, cons in rows:
        R = book(prof)
        if name in taken or name in seen:
            bad.append(f"{prof}: {name} is already a name")
        seen[name] = rid
        for mid in inputs:
            if mid not in MATS:
                bad.append(f"{prof}: {name} needs {mid}, which doesn't exist")
        sk = skill_of(L)
        n = counts.get(prof, 0)
        R[rid] = {"name": name, "inputs": dict(inputs), "skill_required": sk, "skill_range": X16.skill_range(sk),
                  "output": {"kind": "consumable", "consumable_id": cons["consumable_id"]},
                  "source": "trainer" if n % 2 == 0 else "drop"}
        if cons["consumable_type"] == "cure":
            R[rid]["count"] = 2
        if prof == "jewelcrafting":
            R[rid]["tool"] = "jewelers_kit"
        new_cons[cons["consumable_id"]] = cons
        counts[prof] = n + 1
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    homes = {"meal": "cooked_meals", "elixir": "elixirs", "status_potion": "status_potions", "cure": "cures"}
    for lst in list(cd.values()):
        if isinstance(lst, list):
            lst[:] = [c for c in lst if not str(c.get("_source", "")).startswith("29 Nov 2026 crafting")]
    for k in [k for k, v in cd.items() if isinstance(v, list) and not v]:
        del cd[k]
    ICONS.mkdir(parents=True, exist_ok=True)
    for old in ICONS.glob("*_x29_*.png"):
        if old.stem not in new_cons:
            old.unlink()
    missing = []
    for cid, c in new_cons.items():
        src = c.pop("_icon_from")
        cd.setdefault(homes[c["consumable_type"]], []).append(c)
        dst = ICONS / f"{cid}.png"
        if not dst.exists():
            s_ = ICONS / f"{src}.png"
            if s_.exists():
                shutil.copyfile(s_, dst)
            else:
                missing.append(cid)
    RECIPES.write_text(json.dumps(rd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    for p, f in FLAT.items():
        f.write_text(json.dumps(flat[p], indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    CONS.write_text(json.dumps(cd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{sum(counts.values())} recipes: {counts}; {len(new_cons)} consumables")
    if missing:
        print("  no icon to copy for:", missing)
    return 0


if __name__ == "__main__":
    sys.exit(main())
