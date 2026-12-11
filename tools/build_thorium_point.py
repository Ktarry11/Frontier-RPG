#!/usr/bin/env python3
"""Thorium Point's people and its faction, the Thorium Brotherhood: Thane Hagra Coalbeard and her forge-clan, Dr. Sigrun
Hallsdottir's Icelandic drilling crew, the inn, the wind rider roost, the trainers, the bank, and the Brotherhood's
quartermaster and shelf. Idempotent.

    PYTHONPATH=. python3 tools/build_thorium_point.py

claude/badlands_gorge_steppes_brief.md. Kyle, 8 Dec 2026: "thorium brotherhood and The Herders can be new factions,
yes", and towns are their own maps. The Brotherhood is Dark Iron dwarves who broke with Ragnaros, working beside a crew
of Earthborn geothermal engineers from Iceland to vent the Seam before the Cauldron goes. It leans towards crafting:
smithing, engineering and jewelcrafting on its shelf.

Every person stands where tools/handbuilt_thorium_point.py NPC_POSITIONS says; a person in one and not the other stops
the script. The people out in the Gorge's two maps are written by tools/build_searing_gorge_people.py.

THE SHELF is TBC-style like every other faction (tools/build_faction_rewards.author_unique() and the crafted gear's
author(), neither of those scripts re-run): friendly the Brotherhood's own supply, honored a neck piece and a smithing
pattern, revered six blues and two patterns, exalted three epics and two recipes. The Gorge's quests pay it, the
Cauldron's loyalist Dark Irons pay it to Honored, and Khaz Varun, the Dark Irons' hold, pays it on to exalted. The
tabard is tools/build_tabards.py's, 10 gold at Friendly.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402
from tools import handbuilt_thorium_point as TP  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(TP.NAME)
FID = "thorium_brotherhood"
QM = "tp_quartermaster"

SERVICES = {"tp_innkeeper": ["inn"], "tp_flightmaster": ["flight"]}
FLIGHT_NODES = [
    ("thorium_point", {"name": "Thorium Point", "zone": TP.NAME, "master": "tp_flightmaster", "pos": [24, 136],
                       "continent": "eastern_kingdoms"}),
]
CLASS_TRAINER = "ct_thorium_point"
TRAINERS = {
    "pt_tp_works": ["mining", "blacksmithing"],
    "pt_tp_herbs": ["herbalism", "alchemy"],
    "pt_tp_hide": ["skinning", "leatherworking"],
    "pt_tp_cloth": ["tailoring", "enchanting"],
    "pt_tp_fish": ["cooking", "fishing"],
    "pt_tp_wood": ["woodcutting", "woodworking"],
}
#: the bank is MerchantTusk, the one troll banker in every town; the mailbox is the inn's
BANKER = "tp_banker"
MAILBOX = ("mailbox_tp_innkeeper", (66, 64), "assets/tiles/market/props/mailbox_orc.png",
           "The Quench Pool's mailbox, bolted to the wall where the steam won't warp it. The Brotherhood reads "
           "nobody's post, which the deserters find hard to believe.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "tp_quartermaster": ("Quartermaster Brokka Ashvein", "dwarf", F, 4, "down", 50, True,
                         ["healing_potion_major", "mana_potion_major", "whetstone", "flux_medium"],
                         "The Brotherhood pays its friends in steel, and I'm the one who keeps count of who our "
                         "friends are. Work for the Thane and your name goes up my slate. The higher it goes, the "
                         "better the shelf gets."),
    "tp_innkeeper": ("Innkeeper Durga Soothbrew", "dwarf", F, 4, "down", 48, False,
                     ["meal_spiced_haunch", "drink_honeyed_mead", "spiced_stew", "cook_flour", "cook_honey", "cook_spice",
                      "cook_mushroom", "cook_cheese", "cook_ale", "cook_fruit", "cook_roots", "cook_water"],
                     "Welcome to the Quench Pool. The water in the baths comes up hot out of the ground, and the ale "
                     "comes up cold out of the cellar. I'll bind your hearth here if you want to wake up somewhere "
                     "that isn't on fire."),
    "tp_flightmaster": ("Wind Rider Master Gorvak", "orc", M, 3, "down", 48, False,
                        ["meal_spiced_haunch", "drink_honeyed_mead", "healing_potion_major", "mana_potion_major"],
                        "Kargath's riders need somewhere to land between the Badlands and the Steppes, and the Thane "
                        "lets us use her ledge. The wyverns hate the steam. Tell me where you're going."),
    "tp_general": ("Trader Kelda Ironvein", "dwarf", F, 3, "right", 48, False,
                   ["parchment", "healing_potion_major", "mana_potion_major", "beast_lure_lesser", "beast_lure",
                    "heavy_arrows", "heavy_bolts", "meal_spiced_haunch", "drink_honeyed_mead", "verdant_reagent_case"],
                   "Everything a body needs on the rim: arrows, bandages, salves for the burns and boots that won't "
                   "melt. The Icelanders taught me to stock wool socks, and I've sold every pair."),
    "tp_armourer": ("Armourer Thrain Cinderhand", "dwarf", M, 4, "down", 50, True,
                    ["whetstone", "flux_medium", "coal"],
                    "Every piece on my rack was forged on this ledge, from ore the Firelord's people would have "
                    "thrown into the fire. Take something that'll stand up to the heat down there."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- the Forge Terrace
    "tp_thane": ("Thane Hagra Coalbeard", "dwarf", F, 5, "down",
                 "My clan worked the Firelord's forges for three hundred years. When the Seam opened, his priests "
                 "wanted to feed it, and I wanted to shut it, so we walked out with our hammers. The Brotherhood is "
                 "what's left when you stop kneeling."),
    "tp_forgemaster": ("Forgemaster Durn Blackanvil", "dwarf", M, 4, "right",
                       "Thorium doesn't care who you used to bow to. Heat it right and fold it right and it'll hold, "
                       "and that's more than you can say for most oaths."),
    "tp_deserter": ("Brannagh Slagwick", "dwarf", F, 3, "down",
                    "A month ago I was carrying slag for the loyalists in the Cauldron. Now I carry it for the Thane, "
                    "and nobody's whipped me once. The work's the same, and everything else is better."),
    # ---- the Drill Camp
    "tp_sigrun": ("Dr. Sigrun Hallsdottir", "human", F, 4, "down",
                  "We were drilling a geothermal well at Krafla when the ground opened and kept opening. I've spent "
                  "my whole career listening to a volcano, and I know when one is getting ready. This one is."),
    "tp_driller": ("Gunnar Olafsson", "human", M, 4, "left",
                   "Back home we'd drill two kilometres down to find heat like this. Here it comes up through the "
                   "floor of the bath house, and the dwarves think we're mad for wanting to cap it."),
    "tp_volcanologist": ("Dr. Elin Bjarnadottir", "human", F, 3, "down",
                         "I measure the Seam every morning, and every morning it's wider. The dwarves call it the "
                         "Firelord pushing through. My instruments don't have a column for that, but they agree "
                         "something's pushing."),
    # ---- the Market Ledge
    "tp_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ct_thorium_point": ("Trainer Torga Steelbraid", "dwarf", F, 4, "down",
                         "I trained the Firelord's guards before I walked out, and now I train anyone the Thane lets "
                         "through the gate. Tell me what you are and I'll show you what comes next."),
    "tp_crier": ("Little Bram Coalbeard", "dwarf", M, 1, "down",
                 "News from the rim! The Seam's two hands wider than yesterday, the slave pits are full again, and "
                 "the Icelanders have started a sauna. Auntie Hagra says I'm not allowed in it."),
    # ---- the Overlook
    "tp_lookout": ("Lookout Fenna Embersight", "dwarf", F, 3, "right",
                   "From up here you can see the whole Seam, from the slave pits to the Cauldron. At night it glows "
                   "all the way down, like somebody left a forge door open under the world."),
    # ---- trainers by trade
    "pt_tp_works": ("Smith-Master Orvald Thoriumhand", "dwarf", M, 5, "down",
                    "Mining and blacksmithing. The Gorge is the richest ground in the Eastern Kingdoms, if you can "
                    "stand the heat. I'll teach you to dig it out and work it the Brotherhood's way."),
    "pt_tp_herbs": ("Herbalist Ylva Eiriksdottir", "human", F, 3, "down",
                    "Herbalism and alchemy. Moss and lichen grow on cold lava faster here than they do back home, and "
                    "firebloom grows right next to them. I'll teach you to find both."),
    "pt_tp_hide": ("Tanner Gruff Ashhide", "dwarf", M, 4, "down",
                   "Skinning and leatherworking. Lava hound hide doesn't burn, and yeti hide off the glacier doesn't "
                   "freeze. I'll teach you to take both clean."),
    "pt_tp_cloth": ("Weaver Moira Cindercloth", "dwarf", F, 4, "down",
                    "Tailoring and enchanting. Icelandic wool and Dark Iron thread make a cloth that turns a spark. "
                    "I'll teach you to weave it, and then how to make it hold a charm."),
    "pt_tp_fish": ("Angler Birgir Thorsson", "human", M, 5, "down",
                   "Cooking and fishing. There are trout in the meltwater off the glacier, and you can boil them in "
                   "the hot spring right beside it. I'll teach you both, and we'll eat well."),
    "pt_tp_wood": ("Woodwright Haldor Pinehollow", "dwarf", M, 3, "down",
                   "Woodcutting and woodworking. There's no tree for a day's walk, so every plank up here is worth "
                   "its weight in thorium. I'll teach you to cut and build, and to waste nothing."),
    # ---- the gates
    "tp_north_guard": ("Brotherhood Guard Kael Ironbrow", "dwarf", M, 2, "down",
                       "North gate's the road up onto the rim and east to the Badlands. Watch for the slave-drivers "
                       "near the pits, and don't drink from the springs unless they're blue."),
    "tp_south_guard": ("Brotherhood Guard Ruda Flintcheek", "dwarf", F, 2, "down",
                       "South gate goes down into the Cauldron. Everything past it's either on fire or loyal to "
                       "the Firelord, and most of it's both."),
}

# ---------------------------------------------------------------------------------------------- the faction
FACTION = {
    "name": "The Thorium Brotherhood",
    "description": ("Dark Iron dwarves who walked out on Ragnaros, and the Icelandic engineers working beside them at "
                    "Thorium Point to vent the Searing Gorge before the Cauldron goes."),
    "home_zone": HOME,
    "home_name": "Thorium Point, in the Searing Gorge",
    "leader": {
        "title": "Thane",
        "name": "Hagra Coalbeard",
        "npc_id": "tp_thane",
        "location": "The Forge Terrace, Thorium Point",
        "line": ("My clan worked the Firelord's forges for three hundred years. When the Seam opened we put our "
                 "hammers down and walked. If you'll help us shut it, you'll eat at our table."),
    },
    "_lore_note": "Kyle, 8 Dec 2026: 'thorium brotherhood and The Herders can be new factions, yes'.",
    "lore": [
        "The Thorium Brotherhood was a guild of Dark Iron smiths before it was anything else, the best forge-clans "
        "under Blackrock Mountain. When the Integration came and the Searing Gorge started to split, Ragnaros's "
        "priests welcomed it as their lord pushing through.",
        "Thane Hagra Coalbeard didn't. She took her clan and every smith who'd follow her up onto the rim and built "
        "Thorium Point on a shelf of black rock over the Seam.",
        "A crew of Earthborn geothermal engineers from Iceland came through with the rift itself. Dr. Sigrun "
        "Hallsdottir's people know volcanoes the way the dwarves know metal, and the two of them have been arguing "
        "and drinking together ever since.",
        "Their plan is to vent the Seam's pressure before it opens the Cauldron all the way. The loyalists below have "
        "the opposite plan, and the slave pits on the rim keep both sides supplied with hands.",
    ],
    "quest_rep": {"_comment": "Per quest, paid by giver (tools/build_searing_gorge_quests.py).",
                  "default": 225, "boss": 250, "capstones": {}, "zones": []},
    # the road to exalted runs through Khaz Varun, the Dark Irons' hold (the Ashclaim's dungeon too)
    "dungeon_rep": {"_comment": "A boss kill in Khaz Varun pays 75.", "per_boss": 75,
                    "dungeons": ["Khaz Varun, the Black Hollow"]},
}
#: the slavers and the loyalists (10 a kill to Honored; tools/build_searing_gorge_content.py) and Khaz Varun's trash (10 a
#: kill to Revered)
KILL_REP_HONORED = ["Loyalist Smelter", "Loyalist Slagcaller", "Firelord's Zealot", "Flamekeeper Priest",
                    "Firesworn Guard", "Seam Cultist", "Dark Iron Slaver", "Dark Iron Taskmaster", "Tunnel Slaver",
                    "Tunnel Overseer"]
KILL_REP_REVERED = ["Ashclaim Trespasser", "Crazed Miner", "Masked Zealot", "Chained Berserker", "Fire-Worshipper",
                    "Iron Golem", "Stone Golem", "Clockwork Sentry", "Steam Automaton", "Forge Titan", "Iron Hound",
                    "Molten Thane"]

#: (id, name, slot, kind, type, identity, price in gold, flavour)
HONORED = [("tp_seamwatch_pendant", "Seamwatch Pendant", "neck", "armor", None, "strength", 40,
            "A thorium disc on a chain, hammered thin enough to warm in your hand. The lookouts wear them so the Seam "
            "never catches them cold.")]
REVERED = [
    ("tp_bath_house_robe", "Bath House Robe", "chest", "armor", "cloth", "spirit_healer", 64,
     "Icelandic wool, Dark Iron thread, and a hood for when the steam gets in your eyes."),
    ("tp_driller_s_gloves", "Driller's Thermal Gloves", "hands", "armor", "cloth", "caster_crit", 52,
     "Gunnar's own pattern. He's held a drill bit fresh out of the ground in them, and still has all his fingers."),
    ("tp_lava_walker_boots", "Lava-Walker Boots", "feet", "armor", "leather", "assassin", 52,
     "Lava hound hide, soled with pumice. They'll take you across cooling rock that would melt anything else."),
    ("tp_seam_survey_coif", "Seam-Survey Coif", "head", "armor", "mail", "agility", 58,
     "Dr. Bjarnadottir's field helm, with a slot over the brow for her measuring glass."),
    ("tp_forge_clan_breastplate", "Forge-Clan Breastplate", "chest", "armor", "plate", "shield_tank", 64,
     "Forged on the terrace from the first thorium the clan dug after they walked out."),
    ("tp_quench_tempered_bracers", "Quench-Tempered Vambraces", "wrist", "armor", "plate", "strength", 52,
     "Quenched in the hot spring, which the forgemaster swears is better than any oil."),
]
EXALTED = [
    ("tp_coalbeards_hammer", "Coalbeard's Hammer of Walking Out", "main_hand", "weapon", "mace_1h", "vanguard", 310,
     "The Thane's own forge hammer, the one she carried up out of the Cauldron. She'll lend the pattern to a friend."),
    ("tp_krafla_drillstaff", "Krafla Drill-Staff", "main_hand", "weapon", "staff", "tide_healer", 300,
     "A drill rod from the well that started it all, bound in thorium and still warm at the tip."),
    ("tp_seam_venting_rifle", "Seam-Venting Rifle", "ranged", "weapon", "gun", "trailblazer", 290,
     "Built by the Brotherhood's engineers to crack pressure pockets from a safe distance. It works on most things."),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is the pack's, for no crafted epic shares one
EXALTED_RECIPES = [
    ("rep_tp_thorium_seam_plate", "blacksmithing", "Thorium Seam-Plate", "chest", "armor", "plate", "tank",
     "The Brotherhood's best: thorium folded with the Gorge's black iron. Durn Blackanvil teaches it to nobody but "
     "friends of the Thane.", None),
    ("rep_tp_pressure_bolt_launcher", "engineering", "Pressure-Bolt Launcher", "ranged", "weapon", "crossbow",
     "hunter", "Gunnar's design, built to drive anchor bolts into hot rock. The Brotherhood found other uses.",
     None),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon or None, tier): the patterns before exalted, blue
SHELF_PATTERNS = [
    ("rep_tp_dark_iron_bracers", "blacksmithing", "Dark Iron Forge-Bracers", "wrist", "armor", "plate", "strength",
     "The first pattern every Brotherhood apprentice learns, and the last one they forget.", None, "honored"),
    ("rep_tp_magma_set_pendant", "jewelcrafting", "Magma-Set Pendant", "neck", "armor", None, "caster_crit",
     "A fire opal from the Seam's edge, set in thorium while it was still warm.", None, "revered"),
    ("rep_tp_vent_gauge_goggles", "engineering", "Vent-Gauge Goggles", "head", "armor", "leather", "agility",
     "Dr. Hallsdottir's crew wear them to read the pressure in a vent before they go near it.", None, "revered"),
]
#: the Brotherhood's own supply, written into data/consumables/consumable_types.json
CONSUMABLE = ("elixirs", {
    "consumable_id": "tp_quench_draught", "name": "Brotherhood Quench Draught", "consumable_type": "elixir",
    "description": ("A Dark Iron draught brewed from the quench pool, smoky and mineral. +22 Stamina for 30 minutes. "
                    "Guardian elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 44,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 7000, "sell_price": 70, "buff_category": "guardian",
    "stat_bonuses": {"stamina": 22},
})
HONORED_SUPPLIES = ["flask_mending"]
#: where the picker's choice doesn't fit, a free icon of the right kind
ICONS = {"tp_bath_house_robe": "gear_epic_chest_cloth_1"}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(TP.NPC_POSITIONS)
    if roster != want:
        bad.append(f"roster and layout disagree: {sorted(roster ^ want)}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        if k == BANKER:
            continue                       # MerchantTusk's line is his own, everywhere
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    bad += [f"{MAILBOX[0]}: {p}" for p in voice_problems(MAILBOX[3])]
    for sid in TRAINERS:
        if sid not in AMBIENT:
            bad.append(f"trainer {sid} has no record")


def write_people():
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = TP.NPC_POSITIONS[vid]
        rec = dict(vendor_id=vid, name=name, zone=HOME, x=x, y=y, tile_sprite="npc", buys_from_player=True,
                   faction="neutral", gear_level=gl, sells_gear=gear, race=race, gender=gender,
                   appearance_variant=var, facing=facing, greeting=greet)
        if vid in vby:
            moved += bool(safe_update(vby[vid], rec))
            vby[vid]["zone"] = HOME
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    rows = list(AMBIENT.items())
    for nid, (name, race, gender, var, facing, greet) in rows:
        x, y = TP.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=HOME, x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing)
        if nid == CLASS_TRAINER:
            rec["trains_class"] = "*"
        if nid == BANKER:
            rec.update(is_banker=True, sprite_scale=2.0, art_of="org_banker")
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            aby[nid]["zone"] = HOME
        else:
            ad["npcs"].append(rec)
            made += 1
    mid, (mx, my), prop, mgreet = MAILBOX
    mrec = dict(npc_id=mid, name="Mailbox", zone=HOME, x=mx, y=my, greeting=mgreet, facing="down", race="dwarf",
                appearance_variant=0, is_mailbox=True, prop=prop)
    if mid in aby:
        moved += bool(safe_update(aby[mid], mrec))
    else:
        ad["npcs"].append(mrec)
        made += 1
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)

    td = load("data/travel/travel_data.json")
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    for key, node in FLIGHT_NODES:
        td["flight_nodes"][key] = node
    save("data/travel/travel_data.json", td)
    tr = load("data/training/trainers.json")
    tr["class_trainers"].setdefault(CLASS_TRAINER, "*")
    for k, v in TRAINERS.items():
        tr["profession_trainers"][k] = list(v)
    (ROOT / "data/training/trainers.json").write_text(json.dumps(tr, indent=2) + "\n", encoding="utf-8")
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
        "_comment": ["Ragnaros's loyalist Dark Irons in the Cauldron: 10 a kill to Honored. Khaz Varun's trash: 10 a "
                     "kill to Revered, since the dungeon is the road past Honored."],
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
                      "TBC-style shelf (tools/build_thorium_point.py, 8 Dec 2026): friendly the Brotherhood's "
                      "supply, honored a neck piece and a smithing pattern, revered six blues and two patterns "
                      "(jewelcrafting, engineering), exalted three epics and two recipes (smithing, engineering)."]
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
    # the authored numbers go through the game's one item curve, like every other item (tools/curve_pass.py skips the
    # protected files on its own)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   stdout=subprocess.DEVNULL)
    print(f"Thorium Point: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox); "
          f"the Thorium Brotherhood with 7 blues, 3 epics, 2 recipes, 3 patterns and a supply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
