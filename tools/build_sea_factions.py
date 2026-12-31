#!/usr/bin/env python3
"""The sea's two factions: the Deepcallers (Pearlwatch's divers, goblins, trolls and castaways together) and the Oaren
(the deep's own old, gentle people). Their records, standing, quartermasters' shelves and mounts. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_factions.py

claude/underwater_zone_brief.md, finishing list step 8. Kyle, 9 Dec 2026: "Two factions", the Deepcallers and the
Oaren, "Each one can get about 3 to 4 mounts". 10 Dec 2026: the mounts are "Sea only, faster there", "Ground mounts
don't work underwater", "Some from initial quests", and the dailies come from "Faction givers, pay rep".

WHO PAYS WHAT
  * Quests: tools/sea_faction_map.py, by the giver's people (an Oaren giver pays the Oaren). 250 a quest.
  * Dailies: tools/build_sea_dailies.py, twelve each, four a day, 150 each (quest_rep capstones).
  * Kills: the Deepcallers for the Brine Court and the lurkers in the wrecks, the Oaren for what eats the gardens and
    what climbs out of the trench. 10 a kill, to Honored, then on to Revered for the harder ones.
  * Dungeons: the Coral Throne (the Deepcallers) and the Drowned Lantern (the Oaren), when they're built.

THE SHELVES are TBC-style, like every other faction's (tools/build_nine_banners.py): Friendly the tabard (10 gold,
tools/build_tabards.py) and the faction's own supply; Honored a neck piece, a pattern and the first mount; Revered six
blues, two patterns and the second mount; Exalted three epics, two recipes and the showpiece mount. The quest mounts
(the Green Sea Turtle and the Great Seahorse) are tools/build_collection.py's SEA_MOUNTS. Patterns and recipes are
made of the sea's own materials (tools/build_sea_recipes.py GEAR_INPUTS).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402
import build_sea_recipes as SR  # noqa: E402
import build_sea_dailies as SD  # noqa: E402
from sea_faction_map import FACTION_BY_GIVER, FACTION_BY_STARTER, DEEPCALLERS, OAREN  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

QUEST_FILES = ("sea_shallows", "sea_kelp", "sea_coral", "sea_abyss")
QUEST_REP = 250

FACTIONS = {
    DEEPCALLERS: {
        "name": "The Deepcallers",
        "description": ("Pearlwatch's people, all of them together: the Earthborn pearl divers, Grindla's goblin "
                        "salvagers, Zabari's coastal trolls and the castaways off the Leeward Star, who hang bells "
                        "under the sea and go down after whatever's in it."),
        "home_zone": zone_key("Pearlwatch"),
        "home_name": "Pearlwatch",
        "leader": {"title": "Eldest of the Divers", "name": "Nenek Sari Laut", "npc_id": "pw_elder_diver",
                   "location": "The Diving Platform, Pearlwatch",
                   "line": ("We didn't choose each other. The sea threw us onto the same atoll, and we decided not to "
                            "drown out of spite. That's a Deepcaller.")},
        "_lore_note": "Kyle, 9 Dec 2026: two factions, the Deepcallers (Pearlwatch's) and the Oaren, met deeper.",
        "lore": [
            "The Deepcallers aren't one people. They're the divers, the goblins, the trolls and the castaways who all "
            "washed up on the same atoll, and found that the only way any of them would get under the sea was "
            "together.",
            "They take their name from the bells. Every one they hang under the water calls the next diver down: the "
            "Air-Bell in the kelp, the Wall-Bell on the reef, and the Last Bell at the foot of the shelf.",
            "Nenek Sari Laut speaks for them because she's the oldest and because she taught the rest to breathe. "
            "Grindla runs the money, Zabari reads the tides, and Captain Marsh keeps everyone fed.",
            "The Brine Court wants the sea for its queen. The Deepcallers just want to keep diving, and they've "
            "found they'll have to fight for that.",
        ],
        "quest_rep": {"_comment": "Per quest, paid by giver (tools/sea_faction_map.py); dailies by capstone.",
                      "default": QUEST_REP, "boss": QUEST_REP, "capstones": {}, "zones": []},
        "dungeon_rep": {"_comment": "The Drowned Fleet, the Tide-Spire and the Coral Throne (tools/build_sea_dungeons.py).",
                        "per_boss": 75, "dungeons": ["The Drowned Fleet", "The Tide-Spire", "The Coral Throne"]},
    },
    OAREN: {
        "name": "The Oaren",
        "description": ("The deep's own people: slow, long-lived and bioluminescent, who speak in light, tend the "
                        "coral gardens and keep a watch over the trench that they won't explain."),
        "home_zone": zone_key("Tidelight"),
        "home_name": "Tidelight, in the Deep Coral",
        "leader": {"title": "Eldest of the Oaren", "name": "The First Light", "npc_id": "td_first_light",
                   "location": "The Court of Light, Tidelight",
                   "line": ("You're quick and loud and very new, and you mean well. We've decided that's enough, "
                            "for now.")},
        "_lore_note": "Kyle, 9 Dec 2026: a brand-new people, old and gentle, who speak in light.",
        "lore": [
            "The Oaren were in the deep before anyone on the surface had a word for it. They live slowly, for a very "
            "long time, and they speak in patterns of light that the surface folk are only just learning to read.",
            "They tend the coral gardens the way other people farm, and they light their city with pearls that hold "
            "the glow. A dark light-post in Tidelight is a sorrow, and they mourn it.",
            "Once they lived where the Brine Court sits now. They left for a reason the council won't name, and some "
            "of them went further down and sealed themselves behind a door on the Lantern Floor.",
            "They don't trust quickly, and they don't forget. A friend of the Oaren is a friend for a very long "
            "time.",
        ],
        "quest_rep": {"_comment": "Per quest, paid by giver (tools/sea_faction_map.py); dailies by capstone.",
                      "default": QUEST_REP, "boss": QUEST_REP, "capstones": {}, "zones": []},
        "dungeon_rep": {"_comment": "The Black Chimneys and the Drowned Lantern (tools/build_sea_dungeons.py).",
                        "per_boss": 75, "dungeons": ["The Black Chimneys", "The Drowned Lantern"]},
    },
}
QM = {DEEPCALLERS: "pw_deepcallers_quartermaster", OAREN: "td_oaren_quartermaster"}

#: (creature, standing it pays to): 10 a kill
KILL_REP = {
    DEEPCALLERS: {"honored": ["Brine Court Scout", "Brine Court Sea-Witch", "Brine Court Myrmidon", "Brine Court Siren",
                              "Brine Court Tidehunter", "Wreck Lurker", "Kelp Lurker"],
                  "revered": ["Brine Court Eelmaster", "Brine Court Royal Guard", "Brine Court Tidecaller",
                              "Throne Sentinel", "Crowned Eel"]},
    OAREN: {"honored": ["Crown-of-Thorns Devourer", "Pallid Polyp", "Brine Court Coral-Cutter", "Garden Octopus"],
            "revered": ["Whisper Wisp", "Whisperspawn", "Trench Horror", "Drowned Thrall"]},
}

#: (id, name, slot, kind, type, identity, price in gold, flavour)
HONORED = {
    DEEPCALLERS: [("dc_cowrie_string", "Cowrie String", "neck", "armor", None, "hunter_crit", 40,
                   "Cowrie shells on a cord of braided fibre, the kind Nenek ties on every new diver.")],
    OAREN: [("oa_lantern_pearl", "Lantern Pearl Necklace", "neck", "armor", None, "haste_caster", 40,
             "A pearl that holds a little of the Oaren's light. It brightens when you're kind to someone, which is "
             "embarrassing.")],
}
REVERED = {
    DEEPCALLERS: [
        ("dc_pearl_divers_wrap", "Pearl-Diver's Wrap", "legs", "armor", "cloth", "healer", 64,
         "A faded batik sarong, knotted at the hip the way the divers tie them before they go down."),
        ("dc_salvagers_harness", "Salvager's Harness", "chest", "armor", "mail", "strength", 64,
         "Brass buckles, canvas straps and a hook for every tool. Grindla's own design, and she'll tell you so."),
        ("dc_shark_tooth_bracers", "Shark-Tooth Bracers", "wrist", "armor", "leather", "rogue_crit", 52,
         "Kojo's work: a row of reef-shark teeth sewn edge-out along each cuff."),
        ("dc_castaways_oilskin", "Castaway's Oilskin Mantle", "shoulder", "armor", "leather", "rogue_crit", 58,
         "Cut down from the Leeward Star's foul-weather coats. It still smells of the hold."),
        ("dc_tide_speakers_sash", "Tide-Speaker's Sash", "waist", "armor", "mail", "healer", 52,
         "Zabari's people knot a bead into it for every tide they've read right."),
        ("dc_pressure_plated_gauntlets", "Pressure-Plated Gauntlets", "hands", "armor", "plate", "tank", 52,
         "Riveted for the depth. The goblins swear they'll hold at the bottom of the trench, and nobody's tested it."),
    ],
    OAREN: [
        ("oa_sea_silk_vestments", "Sea-Silk Vestments", "chest", "armor", "cloth", "holy", 64,
         "Woven on the Weavers' Terraces over a whole season, slowly, the only way the Oaren do anything."),
        ("oa_wardens_scaled_legguards", "Warden's Scaled Legguards", "legs", "armor", "plate", "shield_tank", 64,
         "Pale plates overlapping like a fish's scales. A warden wears them for a century before they're worn in."),
        ("oa_glow_script_mantle", "Glow-Script Mantle", "shoulder", "armor", "cloth", "arcane", 58,
         "Lines of their writing run along the seams, and they light up when someone says your name."),
        ("oa_bed_tenders_gloves", "Bed-Tender's Gloves", "hands", "armor", "leather", "nature", 52,
         "Soft as a ray's underside, for handling coral that's still growing."),
        ("oa_current_riders_boots", "Current-Rider's Boots", "feet", "armor", "mail", "agility", 52,
         "Finned at the heel, so the current carries you a little further each stride."),
        ("oa_lightwell_cord", "Lightwell Cord", "waist", "armor", "leather", "rogue_crit", 52,
         "Braided from the threads that hang in the Lightwell. They glow when you move quickly."),
    ],
}
EXALTED = {
    DEEPCALLERS: [
        ("dc_nenek_s_pearl_knife", "Nenek's Pearl Knife", "main_hand", "weapon", "dagger", "agility", 300,
         "A diver's short blade with a pearl in the pommel. She's opened ten thousand clams with it and never "
         "cut a pearl."),
        ("dc_brass_salvage_hook", "Brass Salvage Hook", "main_hand", "weapon", "axe_1h", "strength_haste", 310,
         "A heavy brass hook for dragging wreckage out of the holds. It works on other things just as well."),
        ("dc_tide_speakers_conch", "Tide-Speaker's Conch", "off_hand", "weapon", "tome", "tide_healer", 290,
         "Hold it to your ear and you'll hear the tide coming in, wherever you are."),
    ],
    OAREN: [
        ("oa_glaive_of_the_slow_wardens", "Glaive of the Slow Wardens", "main_hand", "weapon", "polearm",
         "hunter_crit", 310,   # not "agility": that copied Darkspear's Spear of the Last Island to the point
         "Long, pale and patient. The wardens train for a century before they're trusted to carry one."),
        ("oa_rod_of_the_first_light", "Rod of the First Light", "main_hand", "weapon", "mace_1h", "precise_caster",
         290, "A rod of white coral with a light in the tip that's older than any city on the surface."),
        ("oa_lantern_keepers_wand", "Lantern-Keeper's Wand", "ranged", "weapon", "wand", "arcane_crit", 280,
         "It doesn't shoot so much as remember being a light, very suddenly, at whatever you point it at."),
    ],
}
#: (id, trade, name, slot, kind, type, identity, flavour, tier or "exalted")
RECIPES = {
    DEEPCALLERS: [
        ("rep_dc_lagoon_pearl_signet", "jewelcrafting", "Lagoon Pearl Signet", "ring", "armor", None,
         "precise_caster", "A white pearl pressed into a brinesilver seal. Danilo stamps the tally with one.",
         "honored"),
        ("rep_dc_salvaged_brass_bracers", "blacksmithing", "Salvaged Brass Bracers", "wrist", "armor", "plate",
         "plate_healer", "Hammered out of a wreck's brass fittings. The rivets are still the old ship's.", "revered"),
        ("rep_dc_net_menders_gloves", "tailoring", "Net-Mender's Gloves", "hands", "armor", "cloth", "healer",
         "Lolo's pattern, cut so the fingers bend the way his do after sixty years of knots.", "revered"),
        ("rep_dc_wreck_divers_helm", "blacksmithing", "Wreck-Diver's Helm", "head", "armor", "plate", "crusader",
         "A brass diving helm, cut down and armoured. The little round window's thick enough to stop a spear.",
         "exalted"),
        ("rep_dc_sharkskin_reef_walkers", "leatherworking", "Sharkskin Reef-Walkers", "feet", "armor", "leather",
         "physical", "Rough on the sole and smooth on top, so the coral can't cut you and the current can't grab you.",
         "exalted"),
    ],
    OAREN: [
        ("rep_oa_sea_silk_sash", "tailoring", "Sea-Silk Sash", "waist", "armor", "cloth", "caster_crit",
         "Wound three times and tied the Oaren way, which takes surface folk a week to learn.", "honored"),
        ("rep_oa_staghorn_light_wand", "woodworking", "Staghorn Light-Wand", "ranged", "weapon", "wand", "healer",
         "A fallen branch of staghorn with a seed-pearl in the tip. It's never cut from a living reef.", "revered"),
        ("rep_oa_stingray_ward_vest", "leatherworking", "Stingray Ward-Vest", "chest", "armor", "mail",
         "hunter_crit", "Pale stingray leather over mail, the way the trench scouts wear it on the long watch.", "revered"),
        ("rep_oa_lightweave_cowl", "tailoring", "Lightweave Cowl", "head", "armor", "cloth", "spirit_caster",
         "Woven with threads that hold the light, so the wearer's face is always a little lit.", "exalted"),
        ("rep_oa_darklight_pendant", "jewelcrafting", "Darklight Pendant", "neck", "armor", None, "haste_caster",
         "A darklight pearl on a cord of sea silk. It glows brightest a moment before you need it.", "exalted"),
    ],
}
#: the mounts on each shelf (tools/build_collection.py SEA_MOUNTS)
SHELF_MOUNTS = {
    DEEPCALLERS: {"honored": "deepcallers_bottlenose_dolphin", "revered": "deepcallers_salvage_skiff",
                  "exalted": "deepcallers_tame_reef_shark"},
    OAREN: {"honored": "oaren_lantern_jellyfish", "revered": "oaren_whale_calf", "exalted": "oaren_glowing_manta"},
}
#: each faction's own supply, written into data/consumables/consumable_types.json
CONSUMABLE = {
    DEEPCALLERS: ("elixirs", {
        "consumable_id": "dc_salvagers_grog", "name": "Salvager's Grog", "consumable_type": "elixir",
        "description": ("Rum, lime and something Grindla won't name, out of a dented brass flask. +22 Stamina for 30 "
                        "minutes. Guardian elixir: one at a time."),
        "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
        "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 12000, "sell_price": 120, "buff_category": "guardian",
        "stat_bonuses": {"stamina": 22}}),
    OAREN: ("elixirs", {
        "consumable_id": "oa_glowwater", "name": "Glowwater", "consumable_type": "elixir",
        "description": ("Water from the Lightwell, sealed in a shell. It tastes of nothing and makes your thoughts "
                        "very clear. +22 Intellect for 30 minutes. Battle elixir: one at a time."),
        "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60,
        "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 12000, "sell_price": 120, "buff_category": "battle",
        "stat_bonuses": {"intellect": 22}}),
}
HONORED_SUPPLIES = ["flask_mending"]
#: what a shelf recipe takes: the sea's Abyss-tier inputs for its trade (tools/build_sea_recipes.py)
RECIPE_SKILL = {"honored": 310, "revered": 315, "exalted": 320}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def _inputs(trade, tier):
    depth = SR.ABYSS if tier == "exalted" else SR.CORAL if tier == "revered" else SR.SHALLOW
    book = SR.GEAR_INPUTS[trade]
    return dict(book.get(depth) or book[sorted(book)[-1]])


def shelves(bad):
    import build_crafted_gear as C
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    C.PICKER = Picker()
    cd = load("data/consumables/consumable_types.json")
    fr = load("data/items/faction_rewards.json")
    picks = load("data/items/crafted_icons.json")
    items = fr["items"]
    docs = {}
    known = set(load("data/gathering/materials.json")["materials"])
    for fid in FACTIONS:
        cat, rec = CONSUMABLE[fid]
        cd[cat][:] = [x for x in cd[cat] if x.get("consumable_id") != rec["consumable_id"]] + [dict(rec)]
        for (iid, name, slot, kind, typ, ident, price, flav) in HONORED[fid] + REVERED[fid]:
            items[iid], b = BFR.author_unique(iid, name, slot, kind, typ, ident, BFR.BLUE_ILVL, "rare", flav, price)
            items[iid]["faction"] = fid
            unclash(items[iid])
            bad += b
        for (iid, name, slot, kind, typ, ident, price, flav) in EXALTED[fid]:
            items[iid], b = BFR.author_unique(iid, name, slot, kind, typ, ident, BFR.EPIC_ILVL, "epic", flav, price)
            items[iid]["faction"] = fid
            bad += b
        for rid, trade, name, slot, kind, typ, ident, flav, tier in RECIPES[fid]:
            blue = tier != "exalted"
            path = ROOT / "data" / BFR.TRADE_FILE[trade] / "recipes.json"
            d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
            book = d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]
            inputs = _inputs(trade, tier)
            bad += [f"{rid}: unknown input {m}" for m in inputs if m not in known]
            out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1],
                   "item_level": BFR.BLUE_ILVL if blue else BFR.EPIC_ILVL, "rarity": "rare" if blue else "epic",
                   "material_tier": SR.KIT_TIER[trade], "identity": ident, "flavor": flav,
                   "fixed_item_level": True, "required_level": BFR.WORN_AT}
            gid = ident
            if kind == "weapon":
                out["weapon_type"] = typ
                gid = C.weapon_identity(typ, ident)
            else:
                out["armor_type"] = typ
            item = C.author(rid, {"name": name, "output": dict(out)}, gid, flav)
            bad += C.audit_item("reputation recipe", rid, item)
            item["required_level"] = BFR.WORN_AT
            out["item"] = item
            skill = RECIPE_SKILL[tier]
            book[rid] = {"name": name, "inputs": inputs, "skill_required": skill, "output": out,
                         "skill_range": [skill, skill + 5, skill + 10, skill + 15], "source": "vendor",
                         "faction": fid, "sea": True}
            picks["icons"][name] = item.get("icon_id")
    return cd, fr, picks, docs


def quest_links():
    """{faction: [quest ids it pays for]} off the four sea quest files, by giver."""
    out = {fid: [] for fid in FACTIONS}
    for f in QUEST_FILES:
        for q in load(f"data/quests/{f}.json")["quests"]:
            g = q["giver_npc_id"]
            fid = FACTION_BY_STARTER.get(q["quest_id"]) if g.startswith("item:") else FACTION_BY_GIVER.get(g)
            if fid:
                out[fid].append(q["quest_id"])
    return out


def write_factions(fd, bad):
    links = quest_links()
    dailies = {fid: [q[0] for q in SD.DAILIES if q[1] == fid] for fid in FACTIONS}
    cre = load("data/creatures/creatures.json")["creatures"]
    for fid, spec in FACTIONS.items():
        rec = fd["factions"].get(fid, {})
        keep_rewards = rec.get("rewards")
        tiers = rec.get("tiers")
        rec.update(json.loads(json.dumps(spec)))
        if tiers:
            rec["tiers"] = tiers
        rec["quest_rep"]["also"] = links[fid]
        rec["quest_rep"]["capstones"] = {qid: SD.REP for qid in dailies[fid]}
        kills = {}
        for standing, names in KILL_REP[fid].items():
            for n in names:
                if n not in cre:
                    bad.append(f"{fid}: kill rep for {n}, who doesn't exist")
                kills[n] = [10, standing]
        rec["kill_rep"] = {"_comment": [f"10 a kill, to the standing named (tools/build_sea_factions.py)."],
                           "creatures": kills}
        rw = keep_rewards or {}
        m = SHELF_MOUNTS[fid]
        rw["vendor_stock"] = {QM[fid]: {
            "friendly": [f"unique:tabard_{fid}", CONSUMABLE[fid][1]["consumable_id"]],
            "honored": list(HONORED_SUPPLIES) + [f"unique:{r[0]}" for r in HONORED[fid]]
                       + [r[0] for r in RECIPES[fid] if r[-1] == "honored"] + [f"collection:{m['honored']}"],
            "revered": [f"unique:{r[0]}" for r in REVERED[fid]] + [r[0] for r in RECIPES[fid] if r[-1] == "revered"]
                       + [f"collection:{m['revered']}"],
            "exalted": [f"unique:{r[0]}" for r in EXALTED[fid]] + [r[0] for r in RECIPES[fid] if r[-1] == "exalted"]
                       + [f"collection:{m['exalted']}"],
        }}
        rw["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).",
                          "TBC-style shelf (tools/build_sea_factions.py, 10 Dec 2026): friendly the tabard and the "
                          "faction's supply, honored a neck piece, a pattern and a mount, revered six blues, two "
                          "patterns and a mount, exalted three epics, two recipes and the showpiece mount."]
        rw.setdefault("quests", {})
        rec["rewards"] = rw
        fd["factions"][fid] = rec


def main():
    bad = []
    cd, fr, picks, docs = shelves(bad)
    fd = load("data/factions/factions.json")
    write_factions(fd, bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    save("data/factions/factions.json", fd)
    save("data/items/faction_rewards.json", fr)
    save("data/items/crafted_icons.json", picks)
    save("data/consumables/consumable_types.json", cd)
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   stdout=subprocess.DEVNULL)
    links = quest_links()
    print("the sea's factions: " + ", ".join(
        f"{FACTIONS[f]['name']} {len(links[f])} quests, {len([q for q in SD.DAILIES if q[1] == f])} dailies"
        for f in FACTIONS) + "; per faction 7 blues, 3 epics, 5 patterns and recipes, 3 shelf mounts and a supply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
