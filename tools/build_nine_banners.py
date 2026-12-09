#!/usr/bin/env python3
"""The Nine Banners: the Burning Steppes' herders, their people out on the three maps, their quartermaster and their
shelf. Idempotent.

    PYTHONPATH=. python3 tools/build_nine_banners.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: "Herders can have their own faction", then named it the Nine
Banners (after the Mongols' nine white horsehair standards) and chose its leader, Aigerim, a Kazakh eagle huntress.
Earthborn from the Mongolian and Kazakh steppe, riders who came through with their land. Their shelf leans towards
riders and hunters (agility, ranged, mobility), with other roles mixed in.

Every person stands where their map's NPC_POSITIONS says (tools/handbuilt_east_steppes.py, handbuilt_west_steppes.py,
handbuilt_the_scorch.py); a person in one and not the other stops the script. Flame Crest's own people, the envoy
Baatar among them, are tools/build_flame_crest.py's.

THE SHELF is TBC-style like every other faction (tools/build_faction_rewards.author_unique() and the crafted gear's
author()): friendly the Banners' airag, honored a neck piece and a leatherworking pattern, revered six blues and two
patterns, exalted three epics and two recipes. The Steppes' herder quests pay it, the burners in the grass pay it to
Honored, the dragonflight on the Scorch pays it to Revered, and Mazthoril (the blue dragons' lair) pays it on to
exalted until Blackrock Mountain has a dungeon of its own. The tabard is tools/build_tabards.py's, 10 gold at Friendly;
the horse at Exalted is tools/build_collection.py's.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402
from tools import handbuilt_east_steppes as ES, handbuilt_west_steppes as WS, handbuilt_the_scorch as SC  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
FID = "nine_banners"
QM = "ws_banners_quartermaster"
HOME = zone_key(WS.NAME)

#: vendor_id -> (map, name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "ws_banners_quartermaster": (WS, "Quartermaster Bolat", "human", M, 4, "down", 57, True,
                                 ["healing_potion_major", "mana_potion_major", "heavy_arrows", "heavy_bolts"],
                                 "Everything the Banners make, I keep, and everything I keep, I'll trade to a friend. "
                                 "Prove you're one out on the grass and you'll find my tent a lot friendlier."),
}
#: npc_id -> (map, name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the East Steppes
    "es_camp_elder": (ES, "Elder Dorj", "human", M, 5, "down",
                      "This is our first camp, where we stopped the night the sky changed. We move on every season, "
                      "but somebody always stays here to keep the fire going for whoever comes after."),
    "es_road_scout": (ES, "Scout Rakka", "orc", F, 3, "right",
                      "Flame Crest's south along the ridge road, and the Cauldron's back west. The ogres hold the "
                      "rock and the altar to the north, and the grass is burning to the south-east."),
    "es_storm_watcher": (ES, "Saruul", "human", F, 3, "down",
                         "I watch the altar for Elder Dorj. When the ogres call the storm, the grass catches, and when "
                         "the grass catches, we move. I'd like to move less."),
    # ---- the West Steppes
    "ws_aigerim": (WS, "Aigerim", "human", F, 4, "down",
                   "My eagle sees the burn line before I do, and the dragons before either of us. We came through "
                   "with our grass and our horses, and we'll keep both, whatever's flying over them."),
    "ws_banners_shaman": (WS, "Shaman Enkhjin", "human", F, 4, "down",
                          "I tie a blue scarf to the cairn every morning and ask the sky to keep the fire away. The "
                          "sky's listening, I think, but something else is louder."),
    "ws_burn_rider": (WS, "Rider Daulet", "human", M, 3, "left",
                      "I ride the burn line every day to see where it's gone. It moves like a herd, slow and then all "
                      "at once, and it always turns toward the grass we need."),
    "ws_kurgan_keeper": (WS, "Grandmother Zhanar", "human", F, 6, "down",
                         "The kurgans came through with the grass, and the old ones under them came too. We never "
                         "dug into them at home, because you don't. Something's dug out of them here."),
    # ---- the Scorch
    "sc_road_rider": (SC, "Rider Temirlan", "human", M, 4, "right",
                      "This is as far as a horse will go. Past here the ground's glass, and it cuts their hooves to "
                      "ribbons. I wait here for anyone foolish enough to walk."),
    "sc_horde_scout": (SC, "Scout Ghorza", "orc", F, 3, "down",
                       "From here you can count the fires at the stronghold, and the drakes over the hunting ground. "
                       "I've stopped counting the drakes, because the number doesn't help."),
}

# ---------------------------------------------------------------------------------------------- the faction
FACTION = {
    "name": "The Nine Banners",
    "description": ("The herders who came through with the steppe: Mongolian and Kazakh riders, their horses and their "
                    "eagles, living on the grass the black dragonflight keeps setting alight."),
    "home_zone": HOME,
    "home_name": "The Banners' Camp, in the West Steppes",
    "leader": {
        "title": "Eagle Huntress",
        "name": "Aigerim",
        "npc_id": "ws_aigerim",
        "location": "The Banners' Camp, the West Steppes",
        "line": ("We don't fight the fire. We move, and we let it go hungry. The dragons are another matter, and for "
                 "them we'll need friends."),
    },
    "_lore_note": "Kyle, 8 Dec 2026: named the Nine Banners, led by Aigerim, a Kazakh eagle huntress.",
    "lore": [
        "The Nine Banners take their name from the nine white horsehair standards the Mongols once carried before "
        "them. The herders brought the old standards through with them, and they plant them wherever the main camp "
        "stands.",
        "They came through with their grass. One night a whole steppe came down round Blackrock Mountain, with its "
        "families, their felt tents, their horses and their eagles. By morning the black dragonflight had found it.",
        "Aigerim was an eagle huntress from the Altai before she was anyone's leader. The families chose her because "
        "her eagle could see the fire coming before anyone else, and because she never once told them to stand and "
        "fight it.",
        "Flame Crest needs the Banners' riders, who see more of the steppe in a day than the Horde's wolves see in a "
        "week. The Banners need the Horde's walls when the dragons come low. Neither side has said so out loud.",
    ],
    "quest_rep": {"_comment": "Per quest, paid by giver (tools/build_burning_steppes_quests.py).",
                  "default": 225, "boss": 250, "capstones": {}, "zones": []},
    "dungeon_rep": {"_comment": ("A boss kill in the Black Ordu pays 75: the Tenth Banner's camp and the kiln under it "
                                 "(tools/build_black_ordu_content.py, Kyle 9 Dec 2026)."),
                    "per_boss": 75, "dungeons": ["The Black Ordu", "The Black Ordu: The Kiln Below"]},
}
#: the burners in the grass (10 a kill to Honored) and the black dragonflight on the Scorch (10 a kill to Revered)
KILL_REP_HONORED = ["Grassfire Elemental", "Smoke-Choked Wraith", "Camp-Raiding Whelp", "Burn Line Whelp",
                    "Burning Grass Elemental", "Black Dragonspawn Burner", "Burn Line Wraith"]
KILL_REP_REVERED = ["Scorch Drake", "Dragonspawn Hunter", "Dragonflight Flamecaller", "Brood Whelp", "Brood-Cell Whelp",
                    "Clutch Guardian", "Egg-Tender Flamecaller"]

#: (id, name, slot, kind, type, identity, price in gold, flavour)
HONORED = [("nb_blue_scarf_pendant", "Blue Scarf Pendant", "neck", "armor", None, "agility", 40,
            "A twist of pale blue silk round a silver bead, the kind the Banners tie to the cairn every morning.")]
REVERED = [
    ("nb_felt_riding_coat", "Felt Riding Coat", "chest", "armor", "leather", "agility", 64,
     "Thick white felt under a silk shell. It turns the wind and most sparks, and it smells of horse."),
    ("nb_eagle_gauntlet", "Eagle-Hunter's Gauntlet", "hands", "armor", "leather", "hunter", 52,
     "One heavy glove for the eagle's perch, one light one for the bow. Aigerim had these made for friends."),
    ("nb_herders_boots", "Herder's Riding Boots", "feet", "armor", "mail", "hunter_crit", 52,
     "Upturned toes so they don't catch in the stirrup, and iron rings sewn down the shin."),
    ("nb_shamans_cap", "Shaman's Fur Cap", "head", "armor", "cloth", "spirit_healer", 58,
     "Fox fur round a felt crown, with blue ribbons hanging at the back."),
    ("nb_nine_standard_mail", "Standard-Bearer's Mail", "chest", "armor", "mail", "tank", 64,
     "Worn by whoever carries the tallest of the nine banners, which means whoever's in front."),
    ("nb_wind_scarf_wraps", "Wind-Scarf Wraps", "wrist", "armor", "cloth", "caster_crit", 52,
     "Long silk scarves wound round the wrists, the way the shamans wear them to call the wind."),
]
EXALTED = [
    ("nb_aigerims_horn_bow", "Aigerim's Horn Bow", "ranged", "weapon", "bow", "agility", 310,
     "A short recurve of horn, sinew and birch, strung to be drawn from the saddle at a gallop."),
    ("nb_ninth_banner_sabre", "Sabre of the Ninth Banner", "main_hand", "weapon", "sword_1h", "rogue_crit", 300,
     "A curved rider's sabre. The hilt is wrapped in a strip of the ninth banner, the one that came through torn."),
    ("nb_sky_drum_mace", "Sky-Drum Mace", "main_hand", "weapon", "mace_1h", "high_healer", 290,
     "A shaman's drumstick weighted with silver. Beat it on the drum and the grass bends toward you, a little."),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is the pack's, for no crafted epic shares one
EXALTED_RECIPES = [
    ("rep_nb_steppe_rider_harness", "leatherworking", "Steppe Rider's Harness", "chest", "armor", "leather", "hunter",
     "The Banners' best riding leather, cut and stitched so you can draw a bow at a gallop and never feel it.", None),
    ("rep_nb_white_felt_mantle", "tailoring", "White Felt Mantle", "shoulder", "armor", "cloth", "spirit_healer",
     "Felt pressed from the herds' own wool, layered until no spark gets through. The shamans wear nothing else.",
     None),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon or None, tier): the patterns before exalted, blue
SHELF_PATTERNS = [
    ("rep_nb_saddle_leather_bracers", "leatherworking", "Saddle-Leather Bracers", "wrist", "armor", "leather",
     "agility", "The first thing a Banners child learns to stitch is a bracer for a bow arm.", None, "honored"),
    ("rep_nb_felt_lined_boots", "tailoring", "Felt-Lined Boots", "feet", "armor", "cloth", "caster_crit",
     "Thick felt inside, silk outside, and warm enough for a winter on the steppe.", None, "revered"),
    ("rep_nb_eagle_feather_cloak", "leatherworking", "Eagle-Feather Cloak", "back", "armor", None, "hunter",
     "Moulted eagle feathers stitched on soft hide. Nobody plucks an eagle for it, and they'll ask.", None,
     "revered"),
]
#: the Banners' own supply, written into data/consumables/consumable_types.json
CONSUMABLE = ("elixirs", {
    "consumable_id": "nb_airag", "name": "Banners' Airag", "consumable_type": "elixir",
    "description": ("Fermented mare's milk out of a leather skin, sour and fizzy. +22 Agility for 30 minutes. Battle "
                    "elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 51,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 8000, "sell_price": 80, "buff_category": "battle",
    "stat_bonuses": {"agility": 22},
})
HONORED_SUPPLIES = ["flask_mending"]
ICONS = {}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    for mod in (ES, WS, SC):
        want = set(mod.NPC_POSITIONS)
        have = {k for k, v in list(VENDORS.items()) + list(AMBIENT.items()) if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]


def write_people():
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (mod, name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = mod.NPC_POSITIONS[vid]
        home = zone_key(mod.NAME)
        rec = dict(vendor_id=vid, name=name, zone=home, x=x, y=y, tile_sprite="npc", buys_from_player=True,
                   faction="neutral", gear_level=gl, sells_gear=gear, race=race, gender=gender,
                   appearance_variant=var, facing=facing, greeting=greet)
        if vid in vby:
            moved += bool(safe_update(vby[vid], rec))
            vby[vid]["zone"] = home
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    for nid, (mod, name, race, gender, var, facing, greet) in AMBIENT.items():
        x, y = mod.NPC_POSITIONS[nid]
        home = zone_key(mod.NAME)
        rec = dict(npc_id=nid, name=name, zone=home, x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing)
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            aby[nid]["zone"] = home
        else:
            ad["npcs"].append(rec)
            made += 1
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)
    return made, moved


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
    cat, rec = CONSUMABLE
    cd[cat][:] = [x for x in cd[cat] if x.get("consumable_id") != rec["consumable_id"]] + [dict(rec)]
    for (iid, name, slot, kind, typ, ident, price, flav) in HONORED + REVERED:
        items[iid], b = BFR.author_unique(iid, name, slot, kind, typ, ident, BFR.BLUE_ILVL, "rare", flav, price)
        items[iid]["faction"] = FID
        unclash(items[iid])
        if iid in ICONS:
            items[iid]["icon_id"] = ICONS[iid]
        bad += b
    for (iid, name, slot, kind, typ, ident, price, flav) in EXALTED:
        items[iid], b = BFR.author_unique(iid, name, slot, kind, typ, ident, BFR.EPIC_ILVL, "epic", flav, price)
        items[iid]["faction"] = FID
        bad += b
    for rid, trade, name, slot, kind, typ, ident, flav, icon, *tier in EXALTED_RECIPES + SHELF_PATTERNS:
        blue = bool(tier)
        path = ROOT / "data" / BFR.TRADE_FILE[trade] / "recipes.json"
        d = docs.setdefault(path, json.loads(path.read_text(encoding="utf-8")))
        book = d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]
        inputs, mtier = BFR.PLACEHOLDER[trade]
        out = {"kind": kind, "slot": slot, "stat_template": C.IDENTITIES[ident][1],
               "item_level": BFR.BLUE_ILVL if blue else BFR.EPIC_ILVL, "rarity": "rare" if blue else "epic",
               "material_tier": mtier, "identity": ident, "flavor": flav,
               "fixed_item_level": True, "required_level": BFR.WORN_AT}
        if kind == "weapon":
            out["weapon_type"] = typ
            ident = C.weapon_identity(typ, ident)
        else:
            out["armor_type"] = typ
        item = C.author(rid, {"name": name, "output": dict(out)}, ident, flav)
        bad += C.audit_item("reputation recipe", rid, item)
        item["required_level"] = BFR.WORN_AT
        if icon:
            item["icon_id"] = icon
        out["item"] = item
        book[rid] = {"name": name, "inputs": dict(inputs), "skill_required": 300, "output": out,
                     "skill_range": [300, 305, 310, 315], "source": "vendor", "faction": FID,
                     "_rare_ingredients_todo": True}
        picks["icons"][name] = item.get("icon_id")
    return cd, fr, picks, docs


def write_faction(fd):
    rec = fd["factions"].get(FID, {})
    keep_rewards = rec.get("rewards")
    keep = {}
    keep_also = (rec.get("quest_rep") or {}).get("also")
    rec.update(json.loads(json.dumps(FACTION)))
    rec.update(keep)
    rec["kill_rep"] = {
        "_comment": ["The burners in the East and West Steppes: 10 a kill to Honored. The black dragonflight on the "
                     "Scorch and in the Ember Clutch: 10 a kill to Revered."],
        "creatures": {**{n: [10, "honored"] for n in KILL_REP_HONORED}, **{n: [10, "revered"] for n in KILL_REP_REVERED}}}
    if keep_also:
        rec["quest_rep"]["also"] = keep_also
    rw = keep_rewards or {}
    rw["vendor_stock"] = {QM: {
        "friendly": [f"unique:tabard_{FID}", CONSUMABLE[1]["consumable_id"]],
        "honored": list(HONORED_SUPPLIES) + [f"unique:{r[0]}" for r in HONORED]
                   + [r[0] for r in SHELF_PATTERNS if r[-1] == "honored"],
        "revered": [f"unique:{r[0]}" for r in REVERED] + [r[0] for r in SHELF_PATTERNS if r[-1] == "revered"],
        "exalted": [f"unique:{r[0]}" for r in EXALTED] + [r[0] for r in EXALTED_RECIPES],
    }}
    rw["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).",
                      "TBC-style shelf (tools/build_nine_banners.py, 8 Dec 2026): friendly the Banners' airag, "
                      "honored a neck piece and a leatherworking pattern, revered six blues and two patterns "
                      "(leatherworking, tailoring), exalted three epics and two recipes (leatherworking, tailoring)."]
    rw.setdefault("quests", {})
    rec["rewards"] = rw
    fd["factions"][FID] = rec


def main():
    bad = []
    people(bad)
    cd, fr, picks, docs = shelves(bad)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    made, moved = write_people()
    fd = load("data/factions/factions.json")
    write_faction(fd)
    save("data/factions/factions.json", fd)
    save("data/items/faction_rewards.json", fr)
    save("data/items/crafted_icons.json", picks)
    save("data/consumables/consumable_types.json", cd)
    for path, d in docs.items():
        path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   stdout=subprocess.DEVNULL)
    print(f"the Nine Banners: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people out on the Steppes); "
          f"7 blues, 3 epics, 2 recipes, 3 patterns and a supply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
