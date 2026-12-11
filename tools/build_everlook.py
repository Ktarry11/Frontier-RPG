#!/usr/bin/env python3
"""Everlook's people and its faction: the Mayor and his counting house, the Everlook Guard, the shops and the works,
the transplants on Sourdough Row, the inn, the zeppelin tower, the trainers, the bank, the linked goblin auction house,
and Everlook's quartermaster and shelf. Idempotent.

    PYTHONPATH=. python3 tools/build_everlook.py

docs/winterspring_brief.md. Kyle, 4 Dec 2026: Everlook is "intact, booming", the one town for all four Winterspring
zones and "massive", and "Everlook is new rep". The goblin auction houses are linked, the way the Horde's are, so
Everlook's auctioneer opens the Steamwheedle book (world/market/market.py AUCTIONEER_MARKET).

Every person stands where tools/handbuilt_everlook.py NPC_POSITIONS says; a person in one and not the other stops the
script. The people out in the four zones are written by tools/build_winterspring_people.py.

THE SHELF is TBC-style like every other faction (tools/build_faction_rewards.author_unique() and the crafted gear's
author(), neither of those scripts re-run): friendly a supply of Everlook's own, honored a neck piece and a pattern,
revered six ilvl 67 blues and a pattern, exalted three ilvl 73 epics and two recipes. Everlook's quests pay it, the
Winterfall pay it to Honored, and Mazthoril's and Darkwhisper Gorge's bosses and trash pay it on to exalted.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_faction_rewards as BFR  # noqa: E402
from tools import handbuilt_everlook as EV  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
HOME = zone_key(EV.NAME)
FID = "everlook"
QM = "ev_qm"

SERVICES = {"ev_innkeeper": ["inn"], "ev_flightmaster": ["flight"], "ev_auctioneer": ["auction"]}
FLIGHT_NODES = [
    ("everlook", {"name": "Everlook", "zone": EV.NAME, "master": "ev_flightmaster", "pos": [60, -130],
                  "continent": "kalimdor"}),
]
CLASS_TRAINER = "ct_everlook"
TRAINERS = {
    "pt_ev_works": ["mining", "blacksmithing"],
    "pt_ev_engineering": ["engineering"],
    "pt_ev_herbs": ["herbalism", "alchemy"],
    "pt_ev_hide": ["skinning", "leatherworking"],
    "pt_ev_cloth": ["tailoring", "enchanting"],
    "pt_ev_fish": ["cooking", "fishing"],
    "pt_ev_wood": ["woodcutting", "woodworking"],
}
#: the bank is MerchantTusk, the one troll banker in every town; the mailbox is the inn's
BANKER = "ev_banker"
MAILBOX = ("mailbox_ev_innkeeper", (82, 96), "assets/tiles/market/props/mailbox_goblin.png",
           "The inn's mailbox. Innkeeper Fizzwick sorts the letters, the parcels and whatever the auction house owes "
           "you, and he only reads the interesting ones.")

#: vendor_id -> (name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "ev_qm": ("Quartermaster Zixie Coldbolt", "goblin", F, 3, "down", 58, True,
              ["kit_field_repair", "healing_potion_masterwork", "mana_potion_masterwork"],
              "Everlook rewards the people who keep it running, and I keep the list of who that is. Do some work for "
              "the town and your name moves up the page. Further up the page, the better the shelf gets."),
    "ev_emporium": ("Proprietor Gazlo Nickelnose", "goblin", M, 4, "down", 56, False,
                    ["parchment", "cook_water", "cook_flour", "kit_field_repair", "whetstone"],
                    "If it's sold anywhere in Kalimdor, I stock it, and if I don't stock it, I can get it by Tuesday. "
                    "Prices are fair. Fair to me, anyway, and I'm the one who carried it up the mountain."),
    "ev_fireworks": ("Sparkle Fusebright", "goblin", F, 2, "right", 56, False,
                     ["bomb_ember_cluster", "bomb_emberglass", "bomb_sapper", "spc_bomb_goblin_rocket"],
                     "Nothing cheers up a town under six feet of snow like a rocket going off over it. Most of my "
                     "stock is meant for yetis, though, and the Mayor made me promise to stop testing it indoors."),
    "ev_cook": ("Cookie Grubsnout", "goblin", M, 5, "down", 56, False,
                ["meal_ember_glazed_ribs", "drink_starfall_wine", "high_table_feast", "cook_flour", "cook_spice",
                 "cook_water", "cook_mushroom"],
                "Up here you eat hot or you don't eat at all. Everything on my stove has been boiling since the "
                "Integration, and I'm not letting it stop now."),
    "ev_smith": ("Forgeboss Ratchet Cogsmelt", "goblin", M, 3, "left", 56, True,
                 ["kit_field_repair", "whetstone", "flux_strong"],
                 "Cold steel snaps. That's not a saying up here, it's a warning. Let me warm your gear through and "
                 "look it over before it fails you halfway up a glacier."),
}
#: npc_id -> (name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---- Boomtown Square
    "ev_rusk": ("Captain Rusk Boltjaw", "goblin", M, 4, "down",
                "The Everlook Guard keeps the peace in town and the trouble outside the gates. Out there you've got "
                "furbolgs gone mad, dragons in the caves and worse in the gorge. In here you've got me."),
    "ev_crier": ("Gabby Sprocketmouth", "goblin", F, 3, "down",
                 "Hear ye, hear ye! Fur prices are up, the lake ice is holding, and the Mayor says the weather is "
                 "nobody's fault but the newcomers'. That last one's his opinion, not mine."),
    "ct_everlook": ("Trainer Boomwhistle", "goblin", M, 2, "down",
                    "Everlook trains anyone who pays, and that's everyone who's ever come through those gates. Tell me "
                    "what you are and I'll show you what comes next."),
    "ev_wicket": ("Wicket Gearspanner", "goblin", M, 5, "right",
                  "I've drawn every map of Winterspring there's ever been, and since the Integration I've had to tear "
                  "up all of them. The rivers moved, the mountains changed shape, and there's spruce where there "
                  "used to be nothing."),
    # ---- the Exchange
    "ev_grizzle": ("Mayor Grizzle Frostcog", "goblin", M, 6, "down",
                   "Welcome to Everlook, the richest town north of anywhere! Three years ago a whole new country "
                   "fell out of the sky onto my doorstep. Some call that a disaster. I call it new customers."),
    "ev_pip": ("Pip Ledgerwhistle", "goblin", F, 4, "down",
               "Every bounty in Winterspring goes through my book, and every coin that pays for one goes through my "
               "hands. The book balances. My hands are a little lighter than they used to be."),
    "ev_banker": ("MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "ev_auctioneer": ("Auctioneer Tinkle Goldcrank", "goblin", F, 2, "down",
                      "Same house as Booty Bay, Ratchet and the Port, honey. Steamwheedle rules, everybody trades, "
                      "nobody fights, and the house takes fifteen percent off the top."),
    "ev_ilana": ("Magister Ilana Coldspark", "blood_elf", F, 4, "left",
                 "The blue dragonflight has kept Mazthoril's caves for longer than Everlook has stood. Since the "
                 "Integration, the magic coming out of them has turned strange and much colder. I'd very much like "
                 "to know why before it reaches the town."),
    # ---- Trade Row
    "ev_vizzle": ("Vizzle Furbottom", "goblin", M, 3, "down",
                  "Winterspring pelts are the warmest in the world, and the new country brought new animals with "
                  "furs nobody here has ever seen. Bring me the good ones and I'll make us both rich."),
    "ev_postmaster": ("Postmaster Quill Sparkfeather", "goblin", F, 3, "down",
                      "Letters come up the mountain once a week and go down again with whatever's left. Half of them "
                      "are addressed to places that aren't there any more. I deliver what I can."),
    # ---- Skyward
    "ev_flightmaster": ("Zeppelin Master Grubbs", "goblin", M, 4, "down",
                        "The tower's the only way in and out of Everlook that doesn't involve walking through a "
                        "blizzard. I'll take you anywhere the wind lets us go, and it usually lets us."),
    "ev_nixa": ("Customs Officer Nixa Brassbuckle", "goblin", F, 5, "right",
                "Everything that comes into Everlook gets counted, taxed and stamped, in that order. Some of the "
                "things people try to bring in through my gate would make your ears curl."),
    "ev_dazzle": ("Dazzle Quickspark", "goblin", M, 2, "down",
                  "Sled racing on the lake ice! Fastest sport in Kalimdor, and only half as dangerous as it looks. "
                  "My last sled went through the ice, but I'm told that's character building."),
    # ---- the Hearth
    "ev_innkeeper": ("Innkeeper Fizzwick", "goblin", M, 4, "down",
                     "Warmest beds in Winterspring, and the only ones with a roof that doesn't leak snow. I'll bind "
                     "your hearth here if you want somewhere to come back to."),
    "ev_silas": ("Silas Okpik", "human", M, 6, "right",
                 "I ran a trapline out of Aklavik, up in the Mackenzie Delta, for forty winters. Then one morning "
                 "the delta was gone and the snow was the wrong colour. The cold here's the right kind, though. I'll "
                 "give it that."),
    "ev_shaela": ("Warden Shaela Frostbrand", "night_elf", F, 3, "down",
                  "The Watchers kept Darkwhisper Gorge sealed for a very long time. Something down there has been "
                  "pushing at the seal since the Integration, and it's been winning. I'm here to make sure it "
                  "doesn't win for good."),
    # ---- the Works
    "ev_tazz": ("Chief Engineer Tazz Rivetsnap", "goblin", M, 5, "down",
                "Everything in this town runs on steam, and steam runs on coal, and coal runs out. I've got boilers "
                "freezing, pipes bursting and a hangar full of shredders that won't start in the cold."),
    "ev_mizzy": ("Mizzy Vialtwist", "goblin", F, 3, "left",
                 "Winterspring grows things that don't grow anywhere else, and now it grows things that didn't grow "
                 "anywhere on this world at all. I'm testing them. Mostly on myself, which explains the colour."),
    "ev_krank": ("Krank Scrapmonger", "goblin", M, 4, "right",
                 "There's money in the snow if you know where to dig. Old elven bits, broken gear, whatever the "
                 "Integration dropped out here. I buy it all and sell it back to the engineers at a markup."),
    "pt_ev_works": ("Foreman Dregg Hammerstone", "goblin", M, 3, "down",
                    "Mining and blacksmithing. The hills round here are full of ore and the forge is always hot, "
                    "so I'll teach you both and you can put them to work."),
    "pt_ev_engineering": ("Professor Sprocket Fizzlebang", "goblin", M, 5, "down",
                          "Engineering's the art of making things explode on purpose. I'll teach you the purpose. "
                          "The explosions you'll pick up on your own."),
    "pt_ev_herbs": ("Herbalist Fennra Mossgrip", "goblin", F, 4, "down",
                    "Herbs and alchemy. The snow hides more growing things than you'd think, so I'll teach you to "
                    "find them and then what to do with them."),
    # ---- Sourdough Row
    "ev_rosalie": ("Rosalie Kassi", "human", F, 6, "down",
                   "My people have lived on the Porcupine River at Old Crow for longer than anyone's counted. We "
                   "followed the caribou every spring. When the Integration came, the caribou came with us, and "
                   "they're still out there somewhere in all this snow."),
    "ev_bud": ("Bud Halvorsen", "human", M, 5, "right",
               "Fifty-one winters in Dawson City, and that makes me a sourdough where I come from. Here it makes me "
               "a newcomer, which I don't care for. I've panned every creek out there, and there's gold in two of "
               "them."),
    "ev_karin": ("Karin Sorli", "human", F, 4, "down",
                 "I ran a dog team out of Fairbanks, and I ran the Yukon Quest four times. When the worlds came "
                 "together, my dogs were in harness and I was on the runners. We're all still here, and they still "
                 "pull."),
    "ev_anais": ("Dr. Anais Mercier", "human", F, 3, "left",
                 "I was on night shift at Whitehorse General when the lights went out. I've been the doctor in this "
                 "town ever since, which mostly means frostbite, burns and goblins who've blown themselves up."),
    "pt_ev_hide": ("Hidewright Snorri Pelthook", "goblin", M, 4, "down",
                   "Skinning and leatherworking. Winterspring hides make the best leather there is, and the cold "
                   "keeps them fresh. I'll teach you to skin clean and work them right."),
    "pt_ev_cloth": ("Seamstress Vix Silkspindle", "goblin", F, 3, "down",
                    "Tailoring and enchanting. Up here a good coat is the difference between living and freezing, so "
                    "I'll teach you to sew one, and then to make it glow."),
    "pt_ev_fish": ("Angler Brix Hooklip", "goblin", M, 4, "down",
                   "Cooking and fishing. You cut a hole in the lake ice, you drop a line, and you wait. Then you cook "
                   "whatever comes up, and you don't ask what it is."),
    "pt_ev_wood": ("Woodsboss Gilda Splintergrin", "goblin", F, 3, "down",
                   "Woodcutting and woodworking. There's spruce out there now as far as you can see, and every log of "
                   "it burns. I'll teach you to cut it and to make something better than firewood."),
    # ---- the gates
    "ev_tm_envoy": ("Envoy Hruk Snowmane", "furbolg", M, 4, "right",
                    "The Elders sent me to Everlook to speak for the Timbermaw. The Winterfall were our cousins once. "
                    "Something in the snow has turned them, and we want them back before there's nothing left to "
                    "bring back."),
    "ev_west_guard": ("Everlook Guard Sprokkit", "goblin", M, 2, "down",
                      "West gate's the road to the tunnel and the Timbermaw. Anything coming the other way gets "
                      "stopped here, searched, and charged a toll."),
    "ev_east_guard": ("Everlook Guard Nettle", "goblin", F, 2, "down",
                      "East gate's the road to Winterfall country. Keep your eyes on the treeline out there. The "
                      "furbolgs have stopped trading and started throwing things."),
}

# ---------------------------------------------------------------------------------------------- the faction
FACTION = {
    "name": "Everlook",
    "description": ("The Steamwheedle goblins' boomtown in Winterspring, and everyone who's come to it: traders, "
                    "trappers, transplants and the Everlook Guard."),
    "home_zone": HOME,
    "home_name": "Everlook, in Winterspring",
    "leader": {
        "title": "Mayor",
        "name": "Grizzle Frostcog",
        "npc_id": "ev_grizzle",
        "location": "The Mayor's counting house, the Exchange",
        "line": ("Everlook doesn't take sides. It takes payment. Do right by the town and the town does right by you, "
                 "and the furs, the ore and the dragons' leftovers make us all rich together."),
    },
    "_lore_note": "Kyle, 4 Dec 2026: 'Everlook is new rep'; Everlook is 'intact, booming'.",
    "lore": [
        "Everlook was a Steamwheedle trading post at the top of the world, selling furs and ore to anyone who'd make "
        "the climb. Then the Integration dropped a whole new country into Winterspring, spruce forest and rivers and "
        "all, and the post became a boomtown overnight.",
        "Mayor Grizzle Frostcog runs it from the counting house. He'll tell anyone who listens that the newcomers "
        "ruined the weather, and then he'll sell them a coat.",
        "Transplants live here too, on Sourdough Row: trappers, mushers and prospectors from the Yukon and Alaska, "
        "who found the cold here familiar and the goblins strange.",
        "Everlook has three troubles at its gates: the Winterfall furbolgs gone mad in the east, the blue "
        "dragonflight's caves at Mazthoril, and something stirring in Darkwhisper Gorge. None of them have anything "
        "to do with each other, and the Mayor finds that very inconvenient.",
    ],
    "quest_rep": {"_comment": "Per quest, paid by giver (tools/build_winterspring_quests.py).",
                  "default": 225, "boss": 250, "capstones": {}, "zones": []},
    # the road to exalted runs through Winterspring's two dungeons (tools/build_winterspring_dungeons_content.py),
    # like the Liquidators' through the Exclusion Zone: 75 a boss, and the dungeons' trash 10 a kill to Revered
    "dungeon_rep": {"_comment": "A boss kill in Mazthoril or Darkwhisper Gorge pays 75.", "per_boss": 75,
                    "dungeons": ["Mazthoril", "Mazthoril: The Deep Lair", "Darkwhisper Gorge",
                                 "Darkwhisper Gorge: The Rift"]},
}
#: the Winterfall in the open (10 a kill to Honored) and the dungeons' trash (10 a kill to Revered)
KILL_REP_HONORED = ["Winterfall Runner", "Winterfall Mystic", "Winterfall Ravager", "Winterfall Ursa",
                    "Winterfall Shaman", "Winterfall Den Watcher", "Winterfall Doorguard", "Winterfall Rot-Tender"]
KILL_REP_REVERED = ["Mazthoril Frostguard", "Azure Spellweaver", "Mazthoril Crystal Guardian", "Rime Elemental",
                    "Clutch Whelp", "Hoard Drake", "Seal-Breaker Felguard", "Whispering Eredar", "Rift Imp",
                    "Pit Felhound", "Rift Doomguard", "Fallen Watcher"]

#: (id, name, slot, kind, type, identity, price in gold, flavour)
HONORED = [("ev_shareholders_medallion", "Everlook Shareholder's Medallion", "neck", "armor", None, "agility", 40,
            "One share in Everlook, stamped in brass. It pays a dividend every winter, and so far every winter has "
            "paid.")]
REVERED = [
    ("ev_toll_clerks_robe", "Toll Clerk's Robe", "chest", "armor", "cloth", "precise_caster", 64,
     "Lined with three layers of wool and one of ledger paper, because Nixa never stops working."),
    ("ev_snowdrift_treads", "Snowdrift Treads", "feet", "armor", "cloth", "spirit_healer", 52,
     "Dr. Mercier's own boots, copied by the town's cobbler. They've walked to every bed in Everlook."),
    ("ev_furtraders_parka", "Furtrader's Parka", "chest", "armor", "leather", "agility", 64,
     "Vizzle's best pelts, stitched into a coat nobody's ever been cold in."),
    ("ev_sled_racers_goggles", "Sled-Racer's Goggles", "head", "armor", "mail", "hunter", 58,
     "Dazzle swears they make you faster. They certainly make you look faster."),
    ("ev_boilermans_gauntlets", "Boilerman's Gauntlets", "hands", "armor", "plate", "strength", 58,
     "Heavy enough to shovel coal into the town's boilers all night, and to hit things with all morning."),
    ("ev_ironbelly_girdle", "Ironbelly Girdle", "waist", "armor", "plate", "shield_tank", 52,
     "Riveted from the hull of a shredder that froze solid. Captain Boltjaw's guards wear them on the gates."),
]
EXALTED = [
    ("ev_frostcog_boomstick", "The Frostcog Boomstick", "ranged", "weapon", "gun", "wildheart", 290,
     "The Mayor's own rifle, built by Tazz Rivetsnap. It's loud, it's gold-plated, and it's never missed a bill."),
    ("ev_mayors_gavel", "The Mayor's Gavel", "main_hand", "weapon", "mace_1h", "healer", 300,
     "Grizzle Frostcog bangs it once at every town meeting and twice when he wins the vote."),
    ("ev_avalanche_cleaver", "Avalanche Cleaver", "main_hand", "weapon", "axe_2h", "strength", 310,
     "Forged in the Works from ore out of Mazthoril's foothills, and heavy enough to start the thing it's named "
     "for."),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon): the icon is the pack's, for no crafted epic shares one
EXALTED_RECIPES = [
    ("rep_ev_frostweave_overcoat", "tailoring", "Frostweave Overcoat", "chest", "armor", "cloth", "spirit_healer",
     "Vix Silkspindle's pattern, woven so tight the wind gives up. She only teaches it to friends of the town.",
     "gear_wow_chest_cloth_10"),
    ("rep_ev_sourdough_sharpshooter", "engineering", "Sourdough Sharpshooter", "ranged", "weapon", "gun", "hunter",
     "Bud Halvorsen's old rifle, rebuilt by Professor Fizzlebang. It still shoots straight, and so does Bud.",
     "gear_inv_gun_uploaded_01"),
]
#: (id, trade, name, slot, kind, type, identity, flavour, icon or None, tier): the patterns before exalted, blue
SHELF_PATTERNS = [
    ("rep_ev_trappers_fur_bracers", "leatherworking", "Trapper's Fur Bracers", "wrist", "armor", "leather", "agility",
     "Silas Okpik's pattern from the Mackenzie Delta: fur turned in, so the cold stays out.", None, "honored"),
    ("rep_ev_riveted_iron_sabatons", "blacksmithing", "Riveted Iron Sabatons", "feet", "armor", "plate", "tank",
     "The Everlook Guard's boots, riveted the goblin way and heavy enough not to slide on the ice.", None,
     "revered"),
]
#: Everlook's own supply, written into data/consumables/consumable_types.json
CONSUMABLE = ("elixirs", {
    "consumable_id": "ev_furnace_tonic", "name": "Frostcog Furnace Tonic", "consumable_type": "elixir",
    "description": ("A goblin tonic that tastes like hot pennies and keeps you warm for hours. +25 Stamina for 30 "
                    "minutes. Guardian elixir: one at a time."),
    "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 52,
    "cooldown_seconds": 5, "stack_limit": 20, "vendor_price": 9000, "sell_price": 90, "buff_category": "guardian",
    "stat_bonuses": {"stamina": 25},
})
HONORED_SUPPLIES = ["flask_mending"]
#: where the picker's choice doesn't fit (a tabard for a robe, plate boots for cloth), a free icon of the right kind
ICONS = {"ev_toll_clerks_robe": "gear_epic_chest_cloth_1", "ev_snowdrift_treads": "gear_epic_feet_cloth_1"}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def people(bad):
    from tools.build_tempest_quests import voice_problems
    roster = set(VENDORS) | set(AMBIENT)
    want = set(EV.NPC_POSITIONS)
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
        x, y = EV.NPC_POSITIONS[vid]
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
        x, y = EV.NPC_POSITIONS[nid]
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
    mrec = dict(npc_id=mid, name="Mailbox", zone=HOME, x=mx, y=my, greeting=mgreet, facing="down", race="goblin",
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
        "_comment": ["The Winterfall in the open: 10 a kill to Honored. Mazthoril's and Darkwhisper's trash: 10 a "
                     "kill to Revered, since the dungeons are the road past Honored."],
        "creatures": {**{n: [10, "honored"] for n in KILL_REP_HONORED}, **{n: [10, "revered"] for n in KILL_REP_REVERED}}}
    if keep_also:
        rec["quest_rep"]["also"] = keep_also
    rw = keep_rewards or {}
    rw["vendor_stock"] = {QM: {
        "friendly": [CONSUMABLE[1]["consumable_id"]],
        "honored": list(HONORED_SUPPLIES) + [f"unique:{r[0]}" for r in HONORED]
                   + [r[0] for r in SHELF_PATTERNS if r[-1] == "honored"],
        "revered": [f"unique:{r[0]}" for r in REVERED] + [r[0] for r in SHELF_PATTERNS if r[-1] == "revered"],
        "exalted": [f"unique:{r[0]}" for r in EXALTED] + [r[0] for r in EXALTED_RECIPES],
    }}
    rw["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).",
                      "TBC-style shelf (tools/build_everlook.py, 4 Dec 2026): friendly Everlook's supply, honored a "
                      "neck piece and a pattern, revered six ilvl 67 blues and a pattern, exalted three ilvl 73 "
                      "epics and two recipes."]
    rw.setdefault("quests", {})
    rec["rewards"] = rw
    fd["factions"][FID] = rec


def write_market():
    """Everlook's auctioneer opens the Steamwheedle book: the goblin houses are linked (world/market/market.py)."""
    p = ROOT / "world/market/market.py"
    s = p.read_text(encoding="utf-8")
    if '"ev_auctioneer": "goblin"' not in s:
        s = s.replace('"bb_auctioneer": "goblin", "ratchet_auctioneer": "goblin", "stw_auctioneer": "goblin",',
                      '"bb_auctioneer": "goblin", "ratchet_auctioneer": "goblin", "stw_auctioneer": "goblin",\n'
                      '    "ev_auctioneer": "goblin",     # Everlook (tools/build_everlook.py): the same goblin book')
        p.write_text(s, encoding="utf-8")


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
    write_market()
    # the authored numbers go through the game's one item curve, like every other item (tools/curve_pass.py skips the
    # protected files on its own)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   stdout=subprocess.DEVNULL)
    print(f"Everlook: {made} created, {moved} moved ({len(VENDORS) + len(AMBIENT)} people and a mailbox); the "
          f"faction with 7 blues, 3 epics, 2 recipes, 2 patterns and a supply")
    return 0


if __name__ == "__main__":
    sys.exit(main())
