#!/usr/bin/env python3
"""The sea's second batch of crafting: sets of gear made from the sea's own materials, and the patterns you find down
there. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_sea_patterns.py
    then: PYTHONPATH=. python3 tools/build_crafted_sets.py; PYTHONPATH=. python3 tools/build_recipe_finds.py

Kyle, 11 Dec 2026: "Ensure high quality. Also recipes, crafting, bosses." and his standing crafting rules: "most of it is
from open world, auction house maybe, hidden vendors...bosses dungeons", "People should be rewarded for exploring!",
crafted sets of three or four that are "not class specific ever", caster and healer never in one set, and every armour
type and role looked after ("don't neglect people").

THE GEAR. tools/build_sea_recipes.py made 23 sea pieces, one or two per trade and depth, so no crafter could make more
than one piece of a look. This adds the rest of each look, so every armour type has sets in its roles:
  cloth   Sea Silk (caster), Tidewoven (healer), Darklight (shadow caster)
  leather Sharkskin (agility), Stingray (feral), Kelpweave (healer), Deephide (bear tank)
  mail    Reefscale (hunter), Leviathan Scale (healer), Brinecall (caster)
  plate   Brinesilver (tank), Reefiron (strength), Deepfire (healer), Coralforged (crusader)
plus five weapons the sea had none of (a tank shield, a 2H mace, a wand, a caster sword and a dagger). Their sets and
bonuses are tools/build_crafted_sets.py's, which groups them by name, armour, role and band like every crafted set.

THE PATTERNS. Thirty of them are found, not taught: each of the sea's thirty open-world rares carries one (world/
recipe_finds: one kill in four), and they leave the anonymous drop pool, so the place is where you get them (or now and
then the auction house). The rest are taught at the trainers. The four leviathans each carry a raid pattern: an epic at
item level 72, made with Leviathan Scale (Kyle, 7 Dec 2026: "the raid should drop a few bonus patterns crafters can
learn"). tools/build_recipe_finds.py places every "found_on" pattern on its creature before it hands out the rest.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_faction_rewards as BFR  # noqa: E402
import build_sea_recipes as SR  # noqa: E402

S, C, D = SR.SHALLOW, SR.CORAL, SR.ABYSS
A, W = "armor", "weapon"
EPIC = 72

#: (recipe id, trade, name, slot, kind, type, identity, item level, the rare it's found on or None, flavour)
GEAR = [
    # ---- cloth: Sea Silk (caster, with the Robe), Tidewoven (healer), Darklight (shadow, with the Cowl)
    ("sea_silk_hood", "tailoring", "Sea Silk Hood", "head", A, "cloth", "caster", S, "Sea-Witch Ilvenna",
     "Cut close to the head, so it doesn't drag in the water. The hem shimmers when you turn."),
    ("sea_silk_mantle", "tailoring", "Sea Silk Mantle", "shoulder", A, "cloth", "caster", S, None,
     "Two folds of silk pinned with abalone. They lift and settle with the current like gills."),
    ("sea_silk_slippers", "tailoring", "Sea Silk Slippers", "feet", A, "cloth", "caster", S, "Old Mudsnout",
     "Soft enough to swim in, which the Deepcallers say is the only test a shoe should have to pass."),
    ("sea_tidewoven_robe", "tailoring", "Tidewoven Robe", "chest", A, "cloth", "healer", C, "Eight-Hands Ola",
     "The Oaren weavers' pattern, copied stitch for stitch. It glows faintly when someone near it is hurt."),
    ("sea_tidewoven_gloves", "tailoring", "Tidewoven Gloves", "hands", A, "cloth", "healer", C, None,
     "The fingertips are left open, so a healer can feel the water move round a wound."),
    ("sea_tidewoven_cowl", "tailoring", "Tidewoven Cowl", "head", A, "cloth", "healer", C, "The Long Lantern",
     "Lined with red coral beads that clink softly. The Oaren find the noise very soothing."),
    ("sea_tidewoven_sash", "tailoring", "Tidewoven Sash", "waist", A, "cloth", "healer", C, None,
     "Light-dyed by an Oaren dyer. It says, if you can read it, that its wearer mends things."),
    ("sea_darklight_robe", "tailoring", "Darklight Robe", "chest", A, "cloth", "shadow", D, "The Dimmed Lamp",
     "Woven with deepglass thread that drinks the light. In the Abyss the wearer is a shape with eyes."),
    ("sea_darklight_handwraps", "tailoring", "Darklight Handwraps", "hands", A, "cloth", "shadow", D, None,
     "Wound tight round the fingers, black on black. Spells cast through them come out cold."),
    ("sea_darklight_leggings", "tailoring", "Darklight Leggings", "legs", A, "cloth", "shadow", D, "Hagmother",
     "The silk's been dyed in vent smoke, and it still smells faintly of it."),
    # ---- leather: Sharkskin (agility, with the Jerkin), Stingray (feral, with the Grips), Kelpweave (healer),
    #      Deephide (bear)
    ("sea_sharkskin_hood", "leatherworking", "Sharkskin Hood", "head", A, "leather", "agility", S, "Ironjaw",
     "Smooth from the front and rough from the back, like the shark it came off."),
    ("sea_sharkskin_leggings", "leatherworking", "Sharkskin Leggings", "legs", A, "leather", "agility", S, None,
     "Cut for swimming and for running, and they don't much mind which."),
    ("sea_sharkskin_boots", "leatherworking", "Sharkskin Boots", "feet", A, "leather", "agility", S,
     "Old Goldenwing", "The soles are ridged like a reef shark's skin, so they grip wet rock like dry."),
    ("sea_stingray_helm", "leatherworking", "Stingray Helm", "head", A, "leather", "feral", C, None,
     "Pebbled grey with blue spots. A druid in bear shape wears it like a second hide."),
    ("sea_stingray_belt", "leatherworking", "Stingray Belt", "waist", A, "leather", "feral", C, "Kingband",
     "The buckle's a stingray's barb, filed blunt, which is the only safe way to wear one."),
    ("sea_stingray_trousers", "leatherworking", "Stingray Trousers", "legs", A, "leather", "feral", C, None,
     "Stitched with ray sinew that never rots, wet or dry."),
    ("sea_kelpweave_vest", "leatherworking", "Kelpweave Vest", "chest", A, "leather", "healer", C,
     "Tangleking Mrrglash", "Sharkskin panels laced with kelp cord the murlocs braided. It breathes like seagrass."),
    ("sea_kelpweave_gloves", "leatherworking", "Kelpweave Gloves", "hands", A, "leather", "healer", C, None,
     "Soft leather with kelp-cord seams. They smell of the canopy for weeks."),
    ("sea_kelpweave_boots", "leatherworking", "Kelpweave Boots", "feet", A, "leather", "healer", C,
     "Chief Gurgleglint", "Laced with kelp. A Bellmoor healer swears they make the walk to a wound shorter."),
    ("sea_kelpweave_spaulders", "leatherworking", "Kelpweave Spaulders", "shoulder", A, "leather", "healer", C, None,
     "Two shoulder plates of cured stingray, edged in braided kelp."),
    ("sea_deephide_chestguard", "leatherworking", "Deephide Chestguard", "chest", A, "leather", "bear", D,
     "Rootgrinder", "Stingray leather backed with leviathan scale. Claws slide off it, and so do teeth."),
    ("sea_deephide_helm", "leatherworking", "Deephide Helm", "head", A, "leather", "bear", D, None,
     "Built for a bear's head as much as a person's, because in the Abyss that's often the same thing."),
    ("sea_deephide_leggings", "leatherworking", "Deephide Leggings", "legs", A, "leather", "bear", D,
     "Captain Abernathy Cole", "Heavy, layered and stubborn. They've stopped a horror's claw and kept walking."),
    # ---- mail: Reefscale (hunter), Leviathan Scale (healer, with the Mantle), Brinecall (caster)
    ("sea_reefscale_coif", "leatherworking", "Reefscale Coif", "head", A, "mail", "hunter", C, "The Brass Widow",
     "Small red scales sewn edge to edge, so it looks like the reef from a distance."),
    ("sea_reefscale_vest", "leatherworking", "Reefscale Vest", "chest", A, "mail", "hunter", C, None,
     "Reefiron rings under stingray scale. Quiet in the water, which a hunter cares about."),
    ("sea_reefscale_gauntlets", "leatherworking", "Reefscale Gauntlets", "hands", A, "mail", "hunter", C,
     "The Duchess of Spines", "Spined at the knuckle, so a hand that's grabbed is a hand that bites."),
    ("sea_reefscale_leggings", "leatherworking", "Reefscale Leggings", "legs", A, "mail", "hunter", C, None,
     "They flex like a fish's flank and turn a ray's barb at the thigh."),
    ("sea_leviathan_hauberk", "leatherworking", "Leviathan Scale Hauberk", "chest", A, "mail", "tide_healer", D,
     "The Vent King", "Scales off something that should never have been killed. The tide still listens to them."),
    ("sea_leviathan_girdle", "leatherworking", "Leviathan Scale Girdle", "waist", A, "mail", "tide_healer", D,
     None, "A belt of overlapping scales, each one as wide as a hand."),
    ("sea_leviathan_boots", "leatherworking", "Leviathan Scale Boots", "feet", A, "mail", "tide_healer", D, None,
     "Heavy as anchors on land and light as anything in the water."),
    ("sea_brinecall_vest", "leatherworking", "Brinecall Vest", "chest", A, "mail", "mail_caster", C,
     "Tidehunter Zhaliss", "Mail cut the way the Court's tidecallers wear it, but sewn by somebody honest."),
    ("sea_brinecall_gloves", "leatherworking", "Brinecall Gloves", "hands", A, "mail", "mail_caster", C, None,
     "The palms are lined with sea silk, so a spell slips out of them clean."),
    ("sea_brinecall_leggings", "leatherworking", "Brinecall Leggings", "legs", A, "mail", "mail_caster", C,
     "Eelmaster Szoth", "The scales are dyed the Court's blue. Wear them with a little irony."),
    # ---- plate: Brinesilver (tank, with the Breastplate), Reefiron (strength, with the Legplates), Deepfire
    #      (healer, with the Crown), Coralforged (crusader)
    ("sea_brinesilver_helm", "blacksmithing", "Brinesilver Helm", "head", A, "plate", "tank", S, None,
     "Sea-green and dented on purpose, so the dents go where the blows were going anyway."),
    ("sea_brinesilver_legguards", "blacksmithing", "Brinesilver Legguards", "legs", A, "plate", "tank", S,
     "Hymnback", "Heavy enough to stand still in a current that wants you somewhere else."),
    ("sea_brinesilver_sabatons", "blacksmithing", "Brinesilver Sabatons", "feet", A, "plate", "tank", S,
     "Old Shellgrin",
     "Flat-soled, so the wearer plants rather than steps. Nobody moves them easily."),
    ("sea_reefiron_breastplate", "blacksmithing", "Reefiron Breastplate", "chest", A, "plate", "strength", C,
     "Barnaby the Bumphead", "Red iron with coral's branching still showing through the polish."),
    ("sea_reefiron_gauntlets", "blacksmithing", "Reefiron Gauntlets", "hands", A, "plate", "strength", C, None,
     "The knuckles are reefiron left rough, the way the coral grew it."),
    ("sea_reefiron_helm", "blacksmithing", "Reefiron Helm", "head", A, "plate", "strength", C, "Stalk-Mistress Vashra",
     "A narrow visor for the dark under the kelp. It still looks like rust with a plan."),
    ("sea_deepfire_vestplate", "blacksmithing", "Deepfire Vestplate", "chest", A, "plate", "plate_healer", D,
     "The Hollow Diver", "Quenched in a black smoker's mouth. The orange veins in it are warm to lean on."),
    ("sea_deepfire_gauntlets", "blacksmithing", "Deepfire Gauntlets", "hands", A, "plate", "plate_healer", D, None,
     "Warm hands are a healer's first gift, the paladins say. These are always warm."),
    ("sea_deepfire_greaves", "blacksmithing", "Deepfire Greaves", "legs", A, "plate", "plate_healer", D, None,
     "Dark iron with deepglass set at the knee, faintly glowing."),
    ("sea_coralforged_helm", "blacksmithing", "Coralforged Helm", "head", A, "plate", "crusader", C, None,
     "Reefiron with a crest of red coral cabochons, like a crown the Oaren might approve of."),
    ("sea_coralforged_breastplate", "blacksmithing", "Coralforged Breastplate", "chest", A, "plate", "crusader", C,
     "The Unbowed Sentinel", "The spiral on the chest is an Oaren pattern, worked in iron. It means steadfast."),
    ("sea_coralforged_gauntlets", "blacksmithing", "Coralforged Gauntlets", "hands", A, "plate", "crusader", C, None,
     "Heavy enough to strike with, and fine enough to bless with, which is all a crusader asks."),
    # ---- weapons the sea had none of
    ("sea_brinesilver_bulwark", "blacksmithing", "Brinesilver Tower Shield", "off_hand", W, "shield", "shield_tank", S,
     None, "A tower shield of sea-green silver. Waves break on it, and so do most other things."),
    ("sea_reefiron_maul", "blacksmithing", "Reefiron Maul", "main_hand", W, "mace_2h", "strength_crit", C,
     "Old Hammerhead", "A head of solid reefiron, coral-branched, on a staghorn haft."),
    ("sea_staghorn_wand", "woodworking", "Staghorn Wand", "ranged", W, "wand", "frost", C, "Mother Thornback",
     "A tine of staghorn coral, hollowed and sealed. It fires a thread of cold water that stings."),
    ("sea_black_coral_spellblade", "woodworking", "Black Coral Spellblade", "main_hand", W, "sword_1h",
     "caster_crit", D, "Commander Ithrissa", "A blade of polished black coral, sharper than it has any right to be."),
    ("sea_deepfire_fang", "blacksmithing", "Deepfire Fang", "main_hand", W, "dagger", "rogue_crit", D,
     "Seven-Fangs", "Short and wicked, quenched in a vent. The edge glows orange for a moment after every cut."),
    ("sea_ironkelp_crossbow", "woodworking", "Ironkelp Crossbow", "ranged", W, "crossbow", "deadeye", S,
     "Captain Nerezza", "Ironkelp limbs and a brinesilver trigger. It never warps, which a crossbow in the sea must not."),
    ("sea_staghorn_greatstaff", "woodworking", "Staghorn Greatstaff", "main_hand", W, "staff", "storm", C,
     "The Drifting Queen", "Branched like lightning at the head. It crackles when the water's warm."),
]

#: the leviathans' raid patterns: (id, trade, name, slot, kind, type, identity, leviathan, flavour); epic at EPIC
RAID = [
    ("sea_raid_coil_scale_leggings", "leatherworking", "Coil-Scale Leggings", "legs", A, "mail", "hunter",
     "Grandmother Coil", "Grandmother Coil's own scales, each one as old as Pearlwatch, sewn onto ray-sinew."),
    ("sea_raid_pale_shark_shroud", "tailoring", "Pale Shark Shroud", "chest", A, "cloth", "caster_crit",
     "The Pale Shark", "Sea silk dyed in the white of her belly. In the blue, the wearer simply isn't there."),
    ("sea_raid_lure_light_crown", "blacksmithing", "Lure-Light Crown", "head", A, "plate", "plate_healer",
     "The Lure", "A crown set with the lamp off her stalk, relit with an Oaren's light this time."),
    ("sea_raid_ghostbone_pauldrons", "blacksmithing", "Ghostbone Pauldrons", "shoulder", A, "plate", "strength",
     "The Trench Ghost", "Two plates of the Ghost's pale bone, bolted to deepfire. They never make a sound."),
    ("sea_raid_hillshell_legguards", "leatherworking", "Hillshell Legguards", "legs", A, "leather", "bear",
     "The Walking Hill", "Leather from under the Walking Hill's shell, plated with moss-grown scale. Bears love them."),
    ("sea_raid_bell_silk_vestments", "tailoring", "Bell-Silk Vestments", "chest", A, "cloth", "high_healer",
     "The Bell Mother", "Sea silk spun through with threads of her bell. It glows when someone near you is hurt."),
    ("sea_raid_boiling_fist_warplate", "blacksmithing", "Boiling Fist Warplate", "chest", A, "plate", "strength_crit",
     "The Boiling Fist", "Reefiron hammered over its rainbow plates while they were still hot from the pen."),
]
RAID_INPUTS = {"leatherworking": {"leather_leviathan_scale": 10, "leather_stingray": 8, "tide_essence": 6,
                                  "mob_ambergris": 2},
               "tailoring": {"bolt_sea_silk": 16, "leather_leviathan_scale": 6, "tide_essence": 6, "mob_ambergris": 2},
               "blacksmithing": {"bar_deepfire": 16, "leather_leviathan_scale": 6, "tide_essence": 6, "mob_ambergris": 2}}
#: a piece's share of the full (chest) inputs
SHARE = {"chest": 1.0, "legs": 1.0, "head": 0.85, "shoulder": 0.75, "hands": 0.7, "feet": 0.7, "waist": 0.6,
         "main_hand": 1.0, "off_hand": 0.8, "ranged": 0.8}


def _inputs(trade, ilvl, slot):
    base = SR.GEAR_INPUTS[trade][ilvl]
    share = SHARE.get(slot, 0.8)
    return {m: max(1, round(n * share)) for m, n in base.items()}


def author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, rarity, flav, inputs, skill, found):
    import build_crafted_gear as C
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from curve_pass import fix_armour
    out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1], "item_level": ilvl,
           "rarity": rarity, "material_tier": SR.KIT_TIER[trade], "identity": ident, "flavor": flav,
           "fixed_item_level": True, "required_level": BFR.WORN_AT}
    gid = ident
    if kind == "weapon":
        out["weapon_type"] = typ
        gid = C.weapon_identity(typ, ident)
    else:
        out["armor_type"] = typ
    item = C.author(rid, {"name": name, "output": dict(out)}, gid, flav)
    bad += C.audit_item("sea pattern", rid, item)
    item["required_level"] = BFR.WORN_AT
    unclash(item)
    fit_to_curve(item)
    fix_armour(item)
    out["item"] = item
    rec = {"name": name, "inputs": dict(inputs), "skill_required": skill, "output": out,
           "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "drop" if found else "trainer",
           "sea": True}
    if found:
        rec["found_on"] = found
    SR._book(docs, trade)[rid] = rec
    picks["icons"][name] = item.get("icon_id")


def main():
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    C.PICKER = Picker()
    bad, docs = [], {}
    picks = SR.load("data/items/crafted_icons.json")
    known = set(SR.load("data/gathering/materials.json")["materials"])
    creatures = set(SR.load("data/creatures/creatures.json")["creatures"])
    names, found_on = set(), {}
    for (rid, trade, name, slot, kind, typ, ident, ilvl, found, flav) in GEAR:
        if name in names:
            bad.append(f"{name}: twice")
        names.add(name)
        if found:
            if found not in creatures:
                bad.append(f"{rid}: no creature {found}")
            if found in found_on:
                bad.append(f"{found} holds two patterns ({found_on[found]}, {rid})")
            found_on[found] = rid
        inputs = _inputs(trade, ilvl, slot)
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, ilvl, "rare", flav, inputs,
               SR.SKILL[ilvl], found)
    for (rid, trade, name, slot, kind, typ, ident, lev, flav) in RAID:
        inputs = {m: max(1, round(n * SHARE.get(slot, 0.8))) for m, n in RAID_INPUTS[trade].items()}
        bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
        author(bad, docs, picks, rid, trade, name, slot, kind, typ, ident, EPIC, "epic", flav, inputs, 325, lev)
        found_on[lev] = rid
    # every sea rare holds one (the thirty), and the leviathans their raid patterns
    rares = [n for n, d in SR.load("data/creatures/creatures.json")["creatures"].items()
             if d.get("is_boss") and d.get("boss_multiplier") == 1.8 and (
                 d.get("rare_in") or d.get("ability_kit", "") in KITS_OF_SEA_RARES)]
    missing = sorted(set(rares) - set(found_on))
    if missing:
        bad.append(f"sea rares with no pattern: {missing}")
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "data/items/crafted_icons.json").write_text(json.dumps(picks, indent=2, ensure_ascii=False) + "\n",
                                                        encoding="utf-8")
    print(f"{len(GEAR)} sea pieces ({sum(1 for g in GEAR if g[8])} found on rares), {len(RAID)} raid patterns")
    return 0


#: the tier builders' ten rares (by kit) beside the twenty "rare_in" ones
KITS_OF_SEA_RARES = {"old_shellgrin", "ironjaw", "the_drifting_queen", "seven_fangs", "commander_ithrissa",
                     "old_hammerhead", "mother_thornback", "captain_nerezza", "the_vent_king", "the_hollow_diver"}

if __name__ == "__main__":
    sys.exit(main())
