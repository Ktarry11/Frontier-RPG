#!/usr/bin/env python3
"""Crafting as a gearing path: every gear profile can craft a full set at 51-60 and about half its slots in every
earlier ten-level band (idempotent: every recipe it writes is keyed "path_..." and rewritten on each run).

    PYTHONPATH=. python3 tools/build_crafting_path_dec02.py          # write
    PYTHONPATH=. python3 tools/build_crafting_path_dec02.py --dry    # print the plan, write nothing

Kyle, 2 Dec 2026, choosing all four crafting directions and "Full set at 51-60" for the gearing path. Standing vision:
"crafting must be a full gearing path from 1 to 60 just like dungeons and the open world". tools/audit_crafting_path.py
measured the holes: cloth casters were covered, hybrids weren't (leather agi/int at 24% of their slots, str/int plate at
29%, plate and leather casters about 30%), and hybrids had almost no crafted rings, necks, cloaks or trinkets.

HOW EACH PIECE IS MADE, the way WoW's crafted collections are (build_crafted_gear's own rules):
  - every profile gets named COLLECTIONS, one per level band, and the name says who it's for: Oathbound is a
    crusader's plate, Tidewoven a resto shaman's mail, Juju-Stitched a witch doctor's leather. Collection + the
    armour type's own word for the slot (plate Sabatons, mail Greaves, leather Boots).
  - the stats are build_crafted_gear.author's: the loot generator's budget for the slot, level and rarity, split by the
    profile's identity (crusader, tide_healer, wildheart...). The identity is pinned on the output, so a rebuild
    keeps it.
  - the trade is the one that makes that armour (plate and caster mail: blacksmithing; leather and hunter mail:
    leatherworking; cloth and cloaks: tailoring; rings and necks: jewelcrafting; trinkets: engineering for fighters,
    woodworking charms for casters and healers; weapons: blacksmithing).
  - the materials are copied from the trade's nearest existing recipe for the same slot and armour, preferring one
    made for the same role, so every input exists and a role keeps its material (cotton for healers and so on).
  - level 60 pieces are epics at item level 66, beside the crafted epics and heroic drops already there; lower
    bands are greens under 30 and blues from 30.
  - every trinket DOES something (Kyle, 10 Nov: "theyre NOT stat sticks"): a proc sized off the existing ones.
  - flavour text only on the epics (Kyle: "Having 1% items having flavor text is fine").

WHERE THE RECIPES COME FROM (Kyle, 2 Dec: "we have a mix of stuff that is learnt from trainers, but most of it is
from open world, auction house maybe, hidden vendors...bosses dungeons, even quest rewards" and "People should be
rewarded for exploring!"): below 60, a third from trainers, the rest from world drops (which also reach the auction
house) and town vendors. At 60 (Kyle: "we can move a lot to the open world"), a Master blue is a world drop or a
vendor's three times in five and taught the other two; a Master epic drops only from a heroic boss.
tools/build_recipe_vendors.py puts the vendor ones on a counter; the recipe-hunting pass adds hidden sellers, caches,
rares and quests on top.

RUN ORDER: tools/build_crafting_path_dec02.py, then tools/build_specialisation_recipes.py, then
tools/build_recipe_vendors.py. Each steers its icons around the other's, so the first round after a change can move
a few icons; a second round is steady (checked 2 Dec 2026).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

TAG = "2 Dec 2026 crafting path (tools/build_crafting_path_dec02.py)"
BANDS = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 50), (51, 60)]
LEVEL = {(1, 10): 8, (11, 20): 17, (21, 30): 26, (31, 40): 36, (41, 50): 46, (51, 60): 60}
#: Level 60 is the MASTER tier (Kyle, 18 Nov 2026: "I'll ALWAYS want crafting to be competitive to raiding/Dungeons";
#: tools/qa_master_crafting.py): a Master blue is item level 66 and taught by the trainer, a Master epic is item level
#: 68 and its pattern drops only from a heroic boss, and both are made of level 60's materials.
MASTER_SKILL = 310
MASTER_BLUE, MASTER_EPIC = 66, 68

FILES = {
    "tailoring": ("data/crafting/recipes.json", "tailoring"),
    "engineering": ("data/crafting/recipes.json", "engineering"),
    "woodworking": ("data/crafting/recipes.json", "woodworking"),
    "blacksmithing": ("data/blacksmithing/recipes.json", None),
    "leatherworking": ("data/leatherworking/recipes.json", None),
    "jewelcrafting": ("data/jewelcrafting/recipes.json", None),
}

NOUNS = {
    "plate": {"head": "Helm", "shoulder": "Pauldrons", "chest": "Breastplate", "wrist": "Vambraces",
              "hands": "Gauntlets", "waist": "Girdle", "legs": "Legplates", "feet": "Sabatons"},
    "mail": {"head": "Coif", "shoulder": "Spaulders", "chest": "Hauberk", "wrist": "Bracers", "hands": "Gloves",
             "waist": "Belt", "legs": "Leggings", "feet": "Greaves"},
    "leather": {"head": "Cap", "shoulder": "Shoulderpads", "chest": "Tunic", "wrist": "Bracers", "hands": "Gloves",
                "waist": "Belt", "legs": "Leggings", "feet": "Boots"},
    "cloth": {"head": "Hood", "shoulder": "Mantle", "chest": "Robe", "wrist": "Cuffs", "hands": "Gloves",
              "waist": "Sash", "legs": "Pants", "feet": "Slippers"},
}
ACCESSORY = {"back": "Cloak", "neck": "Pendant", "finger": "Band"}
WEAPON_NOUN = {"fist_weapon": "Knuckles", "mace_1h": "Cudgel", "dagger": "Shiv", "sword_1h": "Blade"}

# ---------------------------------------------------------------------------------------------
# THE COLLECTIONS. profile (armour, template) -> identities (rotated over the pieces), each band's collection name,
# the trinket's noun and proc kind, and the epics' flavour lines.
# ---------------------------------------------------------------------------------------------
PROFILES = {
    # Felsworn and Witch Doctor: agility and intellect in leather, fetishes and fel brands
    ("leather", "agi_int_hybrid"): {
        "idents": ["wildheart", "hunter"],
        "bands": ["Charmstrung", "Juju-Stitched", "Bonecharm", "Felbrand", "Hexwarden's", "Soulbrand"],
        "trinket": ("Fetish", "attack_power"),
        "flavour": ["Every charm on it was paid for, one way or another.",
                    "The brands still smoulder where the leather meets the skin."]},
    # Protection Paladin, Primalist, Sun Cleric, Cultist and Knight of Xoroth tanks and fighters: strength and intellect
    ("plate", "str_int_hybrid"): {
        "idents": ["crusader", "earthen"],
        "bands": ["Squire's", "Vowkeeper", "Oathsworn", "Oathbound", "Lightforged", "Dawnsworn"],
        "trinket": ("Emblem", "absorb"),
        "flavour": ["Forged to be prayed in and bled in, often on the same day.",
                    "The oath's engraved inside, where only the wearer reads it."]},
    # Starcaller Sentinel: a plate caster
    ("plate", "int_caster"): {
        "idents": ["caster", "caster_crit", "battlemage"],
        "bands": ["Moonlit", "Starward", "Lunar-Etched", "Nightfall", "Starforged", "Astral Sentinel's"],
        "trinket": ("Starstone", "spell_power"),
        "flavour": ["Moonlight pools in the engraving and doesn't run out.",
                    "Heavy as any warplate, and it hums when the stars come out."]},
    # Balance Druid: a leather caster
    ("leather", "int_caster"): {
        # intellect, not spirit (Kyle, 2 Dec 2026: "Swap evergrove to int, yes")
        "idents": ["caster", "caster_crit"],
        "bands": ["Thornleaf", "Wildmoon", "Starhide", "Dreamhide", "Stormfeather", "Evergrove"],
        "trinket": ("Seed", "spell_power"),
        "flavour": ["It smells of rain on old leaves, whatever the weather.",
                    "Stitched with thread spun from a moonlit thistle."]},
    # Demolition Tinker and Venom Venomancer: agility and intellect in mail
    ("mail", "agi_int_hybrid"): {
        "idents": ["hunter", "wildheart"],
        "bands": ["Riveted", "Fuse-Scaled", "Venomscale", "Blackpowder", "Toxinward", "Detonator's"],
        "trinket": ("Gizmo", "attack_power"),
        "flavour": ["Blast-proof, mostly. The scorch marks are from testing.",
                    "Every plate's oiled against acid, and it needs to be."]},
    # Restoration Shaman, Invention Tinker, Vizier Venomancer: healers in mail
    ("mail", "spi_healer"): {
        "idents": ["tide_healer"],
        "bands": ["Rivershell", "Tidewoven", "Coralscale", "Mendscale", "Wavecaller's", "Tidemother's"],
        "trinket": ("Shell", "healing_power"),
        "flavour": ["Hold it to your ear and you'll hear the tide coming in.",
                    "The scales are cool to the touch, like the sea at dawn."]},
    # Holy Paladin, Heretic Cultist, Grovekeeper Primalist, Moon Priest Starcaller, Blessings Sun Cleric: plate healers
    ("plate", "spi_healer"): {
        "idents": ["plate_healer"],
        "bands": ["Acolyte's", "Devout", "Chapelguard", "Sanctified", "Lightbearer's", "Hallowed"],
        "trinket": ("Reliquary", "healing_power"),
        "flavour": ["Blessed so often the steel's gone warm.",
                    "Whoever wears it is the last to fall, and they make sure of it."]},
    # leather strength fighters
    ("leather", "str_physical"): {
        "idents": ["bruiser", "strength"],
        "bands": ["Brawler's", "Knucklehide", "Gutpunch", "Maulhide", "Warbrand", "Bloodhorn"],
        "trinket": ("Trophy", "attack_power"),
        "flavour": ["Cut big, for someone who doesn't plan to dodge.",
                    "The horn on the shoulder is real. Ask where it came from, if you dare."]},
    # hunters and every agility fighter in mail
    ("mail", "agi_physical"): {
        "idents": ["hunter_crit", "hunter_precise"],
        "bands": ["Trapper's", "Tracker's", "Ridgerunner", "Huntsman's", "Wildstalker", "Apex Stalker's"],
        "trinket": ("Lure", "attack_power"),
        "flavour": ["Quiet at the shoulder, so the bowstring never catches.",
                    "Made for the last hunt of a long season."]},
    # leather healers
    ("leather", "spi_healer"): {
        "idents": ["spirit_healer", "healer"],
        "bands": ["Sproutling", "Mosshide", "Dewleaf", "Bloomhide", "Grovemender's", "Lifebinder's"],
        "trinket": ("Blossom", "healing_power"),
        "flavour": ["There's a seed stitched into the lining. It's still alive.",
                    "Soft as moss, and somehow it never tears."]},
    # plate strength fighters and tanks
    ("plate", "str_physical"): {
        "idents": ["strength", "tank"],
        "bands": ["Footman's", "Shieldline", "Breachguard", "Bulwark", "Siegewall", "Siegebreaker"],
        "trinket": ("Warhorn", "attack_power"),
        "flavour": ["Every dent's been hammered out but one, and that one's on purpose.",
                    "Built to walk through a gate after the ram's done."]},
    # elemental mail casters
    ("mail", "int_caster"): {
        "idents": ["mail_caster", "storm"],
        "bands": ["Sparklink", "Gale-Linked", "Stormlink", "Thunderlink", "Thunderlink", "Stormcrown"],
        "trinket": ("Lodestone", "spell_power"),
        "flavour": ["The rings chime before the lightning comes.",
                    "It's never quite still, like the air before a storm."]},
    # cloth healers
    ("cloth", "spi_healer"): {
        "idents": ["healer", "high_healer"],
        "bands": ["Novice's Mending", "Mender's", "Hearthsong", "Mercyweave", "Mercyweave", "Grace-Spun"],
        "trinket": ("Prayer Bead", "healing_power"),
        "flavour": ["Spun by healers, for healers, and it shows.",
                    "Light as a breath and twice as kind."]},
    # leather agility fighters
    ("leather", "agi_physical"): {
        "idents": ["rogue_crit", "agility"],
        "bands": ["Cutpurse", "Sneakthief", "Shadowstep", "Shadowstep", "Nightblade", "Nightblade"],
        "trinket": ("Coin", "attack_power"),
        "flavour": ["Not a sound when it moves, not a shine when it's still.",
                    "Made for someone who's already gone when the shouting starts."]},
}


def trade_for(slot, armor, tmpl):
    if slot in ("finger", "neck"):
        return "jewelcrafting"
    if slot == "back":
        return "tailoring"
    if slot == "trinket":
        # the trade that would make that thing: a carved fetish, seed or blossom is woodwork (Hawk Fetish,
        # Moonpetal Blossom), a gizmo, lure or warhorn is engineering, and a cut stone, shell, emblem or relic is
        # jewelcrafting
        noun = PROFILES[(armor, tmpl)]["trinket"][0]
        if noun in ("Fetish", "Seed", "Blossom"):
            return "woodworking"
        if noun in ("Gizmo", "Lure", "Warhorn"):
            return "engineering"
        return "jewelcrafting"
    if slot == "weapon":
        return "blacksmithing"
    if armor == "plate":
        return "blacksmithing"
    if armor == "cloth":
        return "tailoring"
    if armor == "mail" and tmpl in ("spi_healer", "int_caster", "str_int_hybrid"):
        return "blacksmithing"
    return "leatherworking"


def proc_for(kind, level):
    """A trinket's proc, sized off the existing ones (build_crafted_gear.ENGINEERING_PROCS, claude/
    trinkets_must_do_things.md: about +40 spell power for 3 turns at 55), scaled by level."""
    f = max(0.3, level / 55)
    if kind == "attack_power":
        n = int(round(50 * f))
        return {"trigger": "on_crit", "chance": 15, "icd": 4,
                "apply_effect": {"effect_id": "path_trinket_ap", "name": "Quickened", "effect_type": "buff",
                                 "duration": 3, "stat_mods": {"attack_power": n}, "on_target": False},
                "describe": f"Your critical hits have a chance to grant {n} attack power for 3 turns."}
    if kind == "spell_power":
        n = int(round(40 * f))
        return {"trigger": "on_damage_cast", "chance": 8, "icd": 5,
                "apply_effect": {"effect_id": "path_trinket_sp", "name": "Gathered Power", "effect_type": "buff",
                                 "duration": 3, "stat_mods": {"spell_power": n}, "on_target": False},
                "describe": f"Your damaging spells have a chance to grant {n} spell power for 3 turns."}
    if kind == "healing_power":
        n = int(round(40 * f))
        return {"trigger": "on_heal_cast", "chance": 10, "icd": 4,
                "apply_effect": {"effect_id": "path_trinket_hp", "name": "Welling Grace", "effect_type": "buff",
                                 "duration": 3, "stat_mods": {"healing_power": n}, "on_target": False},
                "describe": f"Your healing spells have a chance to grant {n} healing power for 3 turns."}
    pct = 5 if level < 45 else 8
    return {"trigger": "on_damage_taken", "chance": 10, "icd": 5,
            "apply_effect": {"effect_id": "path_trinket_ward", "name": "Oath Ward", "effect_type": "buff",
                             "duration": 3, "absorb_pct_max_health": pct / 100, "stat_mods": {}, "on_target": False},
            "describe": f"When you're struck, you have a chance to raise a ward that absorbs {pct}% of your health."}


def name_for(prof, band_i, slot, armor, weapon_type):
    coll = PROFILES[prof]["bands"][band_i]
    if slot == "trinket":
        return f"{coll} {PROFILES[prof]['trinket'][0]}"
    if slot == "weapon":
        return f"{coll} {WEAPON_NOUN[weapon_type]}"
    if slot in ACCESSORY:
        return f"{coll} {ACCESSORY[slot]}"
    return f"{coll} {NOUNS[armor][slot]}"


def assign_icons(items, epic_crafted=frozenset()):
    """One fixed icon per new piece, by tools/assign_crafted_icons.py's own rules, added to what's already assigned
    (that tool needs Kyle's icon pack, and a full run reshuffles every crafted icon): the icon nearest the
    collection's colour, never twice inside a collection, never a named world or dungeon epic's icon; an epic takes
    one nothing else in the game draws, from the pack icons already installed or the game's own. The picks are
    written to data/items/crafted_icons.json, which build_crafted_gear.icon_for reads, so a rebuild keeps them."""
    import collections
    import re
    import crafted_icon_palette as CP
    from assign_crafted_icons import icons_used_elsewhere, pack_id, WEAPON_LABEL
    path = ROOT / "data/items/crafted_icons.json"
    doc = json.loads(path.read_text(encoding="utf-8"))
    names = {it["name"] for it in items}
    assigned = {n: i for n, i in doc["icons"].items() if n not in names}
    elsewhere = icons_used_elsewhere()
    ep = json.loads((ROOT / "data/loot/epic_drops.json").read_text(encoding="utf-8"))
    epic_owned = {d.get("icon_id") for k in ("world", "dungeon") for d in ep.get(k, [])}
    used = collections.Counter(assigned.values())
    epic_taken = set(epic_crafted)
    by_set = collections.defaultdict(set)
    for n, i in assigned.items():
        by_set[n.split()[0].lower()].add(i)
    labels = json.loads((ROOT / "tools/pack_icon_labels.json").read_text(encoding="utf-8"))
    installed = {}
    for source, (kind, material) in labels.items():
        pid = pack_id(source, kind)
        if (ROOT / "assets/icons/gear" / f"{pid}.png").exists():
            installed[pid] = (kind, material)

    def packs(slot, armor, weapon):
        kind = WEAPON_LABEL.get(weapon) if weapon else re.sub(r"\d+$", "", slot)
        return sorted(i for i, (k, m) in installed.items() if k == kind and (not m or not armor or m == armor))

    import gear_icons as GI
    every = sorted(GI._all_gear_files())
    SLOT_WORDS = {"head": r"head|helm|hat|cap\b|hood|crown|mask|circlet", "shoulder": r"shoulder",
                  "chest": r"chest|robe|tunic|vest", "wrist": r"wrist|bracer", "hands": r"hand|glove|gauntlet",
                  "waist": r"belt|waist|girdle", "legs": r"pant|leg", "feet": r"boot|feet|shoe",
                  "back": r"cape|cloak|back", "neck": r"neck|amulet|necklace", "ring": r"ring",
                  "trinket": r"trinket"}
    ARMOUR_WORDS = {"plate": "plate", "mail": "mail|chain", "leather": "leather", "cloth": "cloth"}

    def loose(slot, armor):
        pat = SLOT_WORDS.get(re.sub(r"\d+$", "", slot))
        if not pat:
            return []
        out = []
        for i in every:
            if i.startswith("gear_epic_crafted_") or not re.search(pat, i):
                continue
            said = [a for a, w in ARMOUR_WORDS.items() if re.search(w, i)]
            if armor and said and armor not in said:
                continue
            out.append(i)
        return out

    for it in sorted(items, key=lambda x: (x["rarity"] != "epic", x["name"])):
        slot, armor, weapon = it["slot"], it.get("armor_type"), it.get("weapon_type")
        coll = it["name"].split()[0].lower()
        want = CP.target(it["name"], armor)
        base = CP.pool(slot, armor, weapon) + packs(slot, armor, weapon)
        if it["rarity"] == "epic":
            pool = [i for i in base if not used[i] and not elsewhere.get(i) and i not in epic_owned]
            if not pool:
                # the pack's labelled icons of this kind have all gone: any icon of the game's own whose file name
                # says this slot (and this armour, where it says one) and that nothing draws
                pool = [i for i in loose(slot, armor) if not used[i] and not elsewhere.get(i) and i not in epic_owned]
            cost = lambda i: CP.distance(want, CP.measure(i))
        else:
            pool = [i for i in base if i not in epic_owned and i not in epic_taken and i not in by_set[coll]] or \
                   [i for i in base if i not in epic_owned and i not in epic_taken]
            cost = lambda i: CP.distance(want, CP.measure(i)) + 0.5 * used[i] + (1.0 if elsewhere.get(i) else 0)
        if not pool:
            print(f"  no free icon for {it['name']}; it keeps {it['icon_id']}")
            continue
        best = min(pool, key=lambda i: (cost(i), i))
        if it["rarity"] == "epic":
            epic_taken.add(best)
        it["icon_id"] = best
        assigned[it["name"]] = best
        used[best] += 1
        by_set[coll].add(best)
    doc["icons"] = dict(sorted(assigned.items()))
    path.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def skill_of(level):
    return MASTER_SKILL if level >= 60 else max(0, min(295, 5 * level - 5))


def main():
    dry = "--dry" in sys.argv
    import build_crafted_gear as CG
    from crafted_icon_palette import Picker
    from build_jewelcrafting import skill_range
    CG.PICKER = Picker()
    from audit_crafting_path import crafted_gear, ARMOR_SLOTS, ANY_SLOTS

    docs, recipes, own_names = {}, {}, set()
    for trade, (rel, key) in FILES.items():
        if rel not in docs:
            docs[rel] = json.loads((ROOT / rel).read_text(encoding="utf-8"))
        d = docs[rel]
        recipes[trade] = d["professions"][key]["recipes"] if key else d["recipes"]
        for rid in [r for r in recipes[trade] if r.startswith(("path_", "m60_path_"))]:
            own_names.add(recipes[trade][rid]["name"])
            del recipes[trade][rid]
    taken = {r["name"] for rs in recipes.values() for r in rs.values()}

    # the holes, measured without this tool's own recipes (or a second run would find nothing to fill)
    gear, _ = crafted_gear()
    # ...and without specialisations' exclusives, which only one specialist can make: the general path is everyone's
    gear = [g for g in gear if g["name"] not in own_names and not g.get("spec")]
    specs = {k: v for k, v in json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8")).items()
             if not k.startswith("_")}
    cwm = json.loads((ROOT / "data/items/weapon_types.json").read_text(encoding="utf-8"))["class_weapon_map"]
    ORDER = ["chest", "legs", "head", "hands", "weapon", "feet", "shoulder", "waist", "wrist", "finger", "neck",
             "back", "trinket"]
    plan = []
    for prof in PROFILES:
        armor, tmpl = prof
        sids = [s for s, v in specs.items() if (v["armor_type"], v["stat_template"]) == prof]
        can = set()
        for s in sids:
            can |= set(cwm.get(specs[s]["class"], []))
        mh = sorted({specs[s]["weapons"].get("main_hand") for s in sids} & set(WEAPON_NOUN))
        for bi, (lo, hi) in enumerate(BANDS):
            have = set()
            for sl in ORDER:
                for g in gear:
                    if g["tmpl"] != tmpl or not (lo <= g["req"] <= hi):
                        continue
                    if (sl in ARMOR_SLOTS and g["slot"] == sl and g["armor"] == armor) or \
                            (sl in ANY_SLOTS and g["slot"] == sl) or \
                            (sl == "weapon" and g["slot"] in ("main_hand", "two_hand", "one_hand", "weapon")
                             and g["weapon"] in can):
                        have.add(sl)
                        break
            need = (13 if lo == 51 else 7) - len(have)
            for sl in [s for s in ORDER if s not in have][:max(0, need)]:
                if sl == "weapon" and not mh:
                    continue
                plan.append((prof, bi, sl, mh[len(plan) % len(mh)] if sl == "weapon" else None))
    # an accessory planned for two profiles with the same template is one piece
    seen, uniq = set(), []
    for p in plan:
        prof, bi, sl, wt = p
        key = (prof[1], bi, sl) if sl in ANY_SLOTS else (prof, bi, sl)
        if key in seen:
            continue
        seen.add(key)
        uniq.append(p)
    plan = uniq

    written, bad, by_prof, n_master = [], [], {}, {}
    for i, (prof, bi, slot, wt) in enumerate(plan):
        armor, tmpl = prof
        P = PROFILES[prof]
        L = LEVEL[BANDS[bi]]
        master = L >= 60
        # one Master piece in three is the heroic epic; never a cloak (the game has no cloak art left that no other
        # item draws, and a crafted epic's icon is its own)
        epic = master and slot != "back" and n_master.get(prof, 0) % 3 == 2
        if master and slot != "back":
            n_master[prof] = n_master.get(prof, 0) + 1
        trade = trade_for(slot, armor, tmpl)
        n_here = by_prof.get(prof, 0)
        by_prof[prof] = n_here + 1
        ident = P["idents"][n_here % len(P["idents"])]
        name = name_for(prof, bi, slot, armor, wt)
        if name in taken:
            name = f"{name} of the {'Vanguard' if 'str' in tmpl else 'Wilds' if 'agi' in tmpl else 'Order'}"
        if name in taken:
            bad.append(f"name taken: {name}")
            continue
        taken.add(name)
        out_slot = {"finger": "ring", "weapon": "main_hand"}.get(slot, slot)
        if slot == "weapon":
            kind, out_armor = "weapon", None
        else:
            kind = "armor"
            out_armor = "cloth" if slot == "back" else (armor if slot in NOUNS["plate"] else None)
        sk = skill_of(L)
        # MATERIALS: the trade's nearest existing recipe by skill, the same slot first and the same role next, never
        # more than 25 skill away when anything closer exists; zone-specific mob reagents (mob_...) stay with the
        # recipes that were written for those zones
        pool = []
        for rid, r in recipes[trade].items():
            o = r.get("output") or {}
            it = o.get("item") or {}
            r_slot = o.get("slot") or it.get("slot")
            if not r.get("inputs") or (o.get("kind") != kind and not (slot == "trinket" and r_slot == "trinket")):
                continue
            if kind == "weapon":
                if (o.get("weapon_type") or it.get("weapon_type")) not in WEAPON_NOUN:
                    continue
            elif slot in NOUNS["plate"]:
                if r_slot not in NOUNS["plate"] or (o.get("armor_type") or it.get("armor_type")) != out_armor:
                    continue
            elif r_slot not in (out_slot, slot):
                continue
            if master != rid.startswith("m60_"):
                continue
            gap = abs(r.get("skill_required", 0) - sk)
            score = gap + (0 if r_slot == out_slot else 15) - (10 if it.get("stat_template") == tmpl else 0)
            pool.append((gap > 25, score, rid, r))
        if not pool and master:
            # no Master recipe of this slot in this trade (blacksmithing's Master pieces are plate, nobody had a
            # Master trinket): any of the trade's Master recipes, so it's still made of level 60's materials, the
            # same armour first
            for rid, r in recipes[trade].items():
                if rid.startswith("m60_") and r.get("inputs"):
                    o = r.get("output") or {}
                    it = o.get("item") or {}
                    same = (o.get("armor_type") or it.get("armor_type")) == out_armor
                    pool.append((False, 50 - (20 if same else 0) + abs(r.get("skill_required", 0) - sk), rid, r))
        if not pool:
            bad.append(f"{trade}: no recipe to take materials from for {name}")
            continue
        pool = [(s2, rid, r) for far, s2, rid, r in sorted(pool, key=lambda x: (x[0], x[1]))]
        _d, src_id, src = min(pool, key=lambda x: x[0])
        inputs = {m: n for m, n in src["inputs"].items() if not m.startswith("mob_")}
        tier = (src.get("output") or {}).get("material_tier")
        ROLE = {"int_caster": {"intellect", "spell_power", "fire_spell_power", "frost_spell_power",
                               "arcane_spell_power", "shadow_spell_power", "nature_spell_power", "holy_spell_power"},
                "spi_healer": {"intellect", "spirit", "healing_power"},
                "agi_physical": {"agility"}, "str_physical": {"strength"},
                "agi_int_hybrid": {"agility"}, "str_int_hybrid": {"strength"}}[tmpl]
        # EVERY PIECE CARRIES ITS ROLE'S OWN STAT (a stamina-only "caster" breastplate is nobody's): the profile's
        # identities are tried in turn from this piece's place in the rotation, and the first that does is kept.
        # Low down a split's power and ratings round away, so a starter piece ends up on the plainer identity.
        order = P["idents"][n_here % len(P["idents"]):] + P["idents"][:n_here % len(P["idents"])]
        item = None
        for ident in order:
            out = {"kind": kind, "slot": out_slot, "armor_type": out_armor,
                   "stat_template": CG.IDENTITIES[ident][1],
                   "item_level": (MASTER_EPIC if epic else MASTER_BLUE) if master else L + 2,
                   "rarity": "epic" if epic else ("rare" if L >= 30 else "uncommon"),
                   "material_tier": tier, "identity": ident, "flavor": P["flavour"][n_here % 2] if epic else ""}
            if kind == "weapon":
                out["weapon_type"] = wt
            if master:
                out["fixed_item_level"] = True
                out["required_level"] = 60
            try:
                cand = CG.author(f"path_{i}", {"name": name, "output": out}, ident, out["flavor"])
            except Exception as exc:          # surface it, don't hide it
                bad.append(f"{name}: {exc}")
                break
            # ON THE ONE ITEM CURVE (tools/curve_pass.py, the QA gate's rule: 0.9-1.1 of the line, the stat mix kept;
            # Kyle, 1 Dec: "Theres no sense of progress when things are all over")
            from curve_pass import fit_stats, fix_armour
            fit_stats(cand)
            fix_armour(cand)
            if (set(cand["primary_stats"]) | set(cand["secondary_stats"])) & ROLE:
                item = cand
                break
        if item is None:
            bad.append(f"{name}: no identity of {P['idents']} gives a {tmpl} its own stat at level {L}")
            continue
        if slot == "trinket":
            item["proc"] = proc_for(P["trinket"][1], L)
        out["item"] = item
        if master:
            # a Master blue is found in the world more often than it's taught (Kyle, 2 Dec 2026: "we can move a lot
            # to the open world"); the epic still drops only from a heroic boss
            source = "heroic" if epic else ["drop", "trainer", "drop", "vendor", "drop"][n_master.get(prof, 0) % 5]
        else:
            source = ["trainer", "drop", "drop", "vendor", "trainer", "drop"][n_here % 6]
        rid = f"{'m60_' if master else ''}path_{trade[:2]}_{armor}_{tmpl}_{slot}_{L}"
        recipes[trade][rid] = {"name": name, "inputs": inputs, "skill_required": sk, "skill_range": skill_range(sk),
                               "source": source, "output": out, "_source": TAG, "_materials_from": src_id}
        written.append((trade, rid, name, source, L, out["rarity"]))

    if bad:
        print("PROBLEMS:")
        for b in bad:
            print("  -", b)
    from collections import Counter
    print(f"{len(written)} pieces: by trade {dict(Counter(w[0] for w in written))}")
    print(f"  sources {dict(Counter(w[3] for w in written))}; rarity {dict(Counter(w[5] for w in written))}")
    if not dry:
        mine = [r["output"]["item"] for trade, rs in recipes.items() for rid, r in rs.items()
                if rid.startswith(("path_", "m60_path_"))]
        # every crafted epic's icon is its own: greens and blues keep off them
        epic_crafted = {(r.get("output") or {}).get("item", {}).get("icon_id") for rs in recipes.values()
                        for rid, r in rs.items() if not rid.startswith(("path_", "m60_path_"))
                        and isinstance((r.get("output") or {}).get("item"), dict)
                        and r["output"]["item"].get("rarity") in ("epic", "legendary")}
        assign_icons(mine, epic_crafted)
    if dry:
        for w in written:
            print("  ", w)
        return
    for rel, d in docs.items():
        (ROOT / rel).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
