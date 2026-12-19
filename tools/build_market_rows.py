#!/usr/bin/env python3
"""Market rows: new specialist shops in the hubs and towns, a few old shops given a narrower trade, five wandering
pedlars and a black market that moves. Idempotent.

    python3 tools/build_market_rows.py            # dry run: what it would place, and each shelf
    python3 tools/build_market_rows.py --write    # write data/npcs/vendors.json and data/npcs/shop_kinds.json

Kyle, 19 Dec 2026: "So have more vendors types..expand out a lot bro!" His answers (claude/shop_revamp_design.md):
both respecialise the mixed shops and place new ones; the rare dealers (curios and relics, beasts and mounts, a
cartographer, a black market that moves); food and craft split "just a bit. Not too much"; market rows in the hubs,
with a specialist or two in the smaller towns; paintings for the new trades as they're built.

WHAT A NEW SHOP SELLS is drawn only from what some vendor somewhere already sells, at a level near its town's, so the
economy gets nothing new except the shelves themselves. A respecialised shop keeps everything it sold before and gains
its trade (its painting, its badge, and for a rare dealer the turning shelf); nothing is taken off any town.

Every new vendor id starts "mk_", and the tool takes all of those out before it puts them back, so running it twice
changes nothing. A shopkeeper stands on the nearest clear tile to their anchor (an existing seller of the town), by
the same rules as tools/place_market_npcs.py. A seller with a route stands near each town's innkeeper in turn.
"""
import json
import os
import re
import statistics
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)

# ------------------------------------------------------------------------------------------------ the new shopkeepers
#: zone -> (anchors, [(id, type, name, race, gender, greeting)])
HUBS = {
    "orgrimmar": (["orgrimmar_provisioner", "org_reagent_vendor", "org_engineer"], [
        ("mk_org_weaponsmith", "weaponsmith", "Weaponsmith Rakka Ironjaw", "orc", "female",
         "Every blade on this wall was quenched in Durotar water and tested on Durotar bone. Pick the one that sits "
         "right in your hand, not the one that looks best."),
        ("mk_org_armourer", "armourer", "Armourer Gath Brokenhorn", "orc", "male",
         "Mail for the ones who move and plate for the ones who don't. Tell me which you are and I'll tell you what "
         "you can afford."),
        ("mk_org_butcher", "butcher", "Butcher Ogra Redhand", "orc", "female",
         "Boar from the canyon, kodo from the plains and raptor when the hunters are feeling brave. It's all cooked, "
         "so stop sniffing it."),
        ("mk_org_brewer", "brewer", "Brewer Zul'kesh", "troll", "male",
         "You look thirsty, mon. This ale came over from the Echo Isles in barrels, and the barrels went back empty."),
        ("mk_org_leather", "leatherworker", "Hidemaster Tahna Longstride", "tauren", "female",
         "I tan the hides out past the gates, where the smell can't bother anyone. Leather should bend before it "
         "breaks, and mine does."),
        ("mk_org_curio", "curio", "Seldra Ashveil", "blood_elf", "female",
         "Everything here has a history, and some of it's even true. Look with your eyes before you touch anything "
         "with your hands."),
    ]),
    "undercity": (["uc_provisioner", "uc_innkeeper", "uc_reagent_vendor"], [
        ("mk_uc_weaponsmith", "weaponsmith", "Weaponsmith Cordell Vane", "forsaken", "male",
         "Steel doesn't rot, which is more than most of us can say. Take a blade that'll outlast you, and down here "
         "that's saying something."),
        ("mk_uc_armourer", "armourer", "Armourer Hester Graves", "forsaken", "female",
         "I rivet mail by candlelight because my eyes aren't what they were, and it still holds. Try to put a hole in "
         "it and see."),
        ("mk_uc_bowyer", "bowyer", "Bowyer Ansel Crane", "forsaken", "male",
         "I keep the strings dry in all this damp, which is the whole trick of it. Aim well and you'll never have to "
         "meet the thing you shot."),
        ("mk_uc_jeweller", "jeweller", "Jeweller Mirabel Locke", "forsaken", "female",
         "I kept my rings when I came back, which is more than most did. Now I sell other people's, cut and set and "
         "polished until they shine."),
        ("mk_uc_draper", "draper", "Draper Corvin Tamsworth", "forsaken", "male",
         "Thread, dye and bleach are the dull work of looking presentable. Even the dead want a clean collar, and I "
         "see that they get one."),
        ("mk_uc_vintner", "brewer", "Vintner Ophelia Marsh", "forsaken", "female",
         "Lordaeron's vineyards burned, but a few bottles came underground with me. The newer stuff's from Brill, and "
         "it's better than it has any right to be."),
        ("mk_uc_curio", "curio", "Curator Edgar Penhallow", "forsaken", "male",
         "These are relics of a kingdom that isn't there anymore, sold by someone who used to live in it. Please "
         "don't haggle, it's in poor taste."),
    ]),
    "booty_bay": (["bootybay_tavern_keeper", "bootybay_trader", "bootybay_fishmonger"], [
        ("mk_bb_rum", "brewer", "Kezzy Sloshpot", "goblin", "female",
         "Rum, grog and something green I'm not allowed to name. You want it, you pay for it, and you drink it "
         "outside."),
        ("mk_bb_tinker", "tinker", "Tinker Grizzo Sprocketjaw", "goblin", "male",
         "Bombs, goggles, gadgets and the odd thing that ticks. Every sale's final, mostly on account of the "
         "explosions."),
        ("mk_bb_curio", "curio", "Madame Velra Teak", "human", "female",
         "Sailors sell me what they find and I sell it to you, a little dearer. A few pieces are cursed, and I think "
         "I've marked all of those."),
        ("mk_bb_cartographer", "cartographer", "Chartmaker Ozzle Inkwick", "goblin", "male",
         "Every coast from here to the frozen north, drawn by people who nearly drowned finding it. The charts are "
         "cheap and the good stuff isn't."),
        ("mk_bb_jeweller", "jeweller", "Gemcutter Pia Goldfin", "goblin", "female",
         "Pearls from the reef, gems from the hills and rings off people who lost at cards. It's all honest work if "
         "you squint."),
        ("mk_bb_draper", "draper", "Sailmaker Dorrin Hale", "human", "male",
         "I sew sails all day and sell whatever thread's left over. There's canvas, cord, dye and needles, and none "
         "of it's gone mouldy yet."),
    ]),
    "ratchet": (["ratchet_trader", "ratchet_tavern_keeper", "ratchet_shipping_trader"], [
        ("mk_ra_draper", "draper", "Clothier Nessa Fizzlethread", "goblin", "female",
         "Thread, dye and bleach by the spool or by the crate. I don't care what you make with it as long as you pay "
         "first."),
        ("mk_ra_baker", "baker", "Baker Pitt Crumbworth", "goblin", "male",
         "Bread's fresh every morning and stale by noon in this heat. Buy early or buy cheap, and either way buy "
         "something."),
        ("mk_ra_leather", "leatherworker", "Tanner Gorka Hideslash", "orc", "female",
         "Barrens hides make tough leather if you can stand the smell while they cure. I can, so you don't have to."),
        ("mk_ra_gunsmith", "bowyer", "Gunsmith Zap Triggerly", "goblin", "male",
         "Guns, bows and crossbows, in order of how much I like them. Point the loud end away from my shop."),
        ("mk_ra_cartographer", "cartographer", "Surveyor Hanna Brightwater", "human", "female",
         "The Barrens look flat until you try to cross them. I've walked most of it and drawn all of it, so start "
         "with a chart."),
        ("mk_ra_menagerie", "menagerie", "Beastmonger Kragg Twohorn", "orc", "male",
         "Mounts, mostly, and a few charms for folk who'd rather look like a murloc than ride one. Everything here's "
         "been fed today."),
    ]),
    "steamwheedle_port": (["stw_general_goods", "stw_banker", "stw_smith"], [
        ("mk_stw_butcher", "butcher", "Butcher Grub Hookfast", "goblin", "male",
         "Fresh off the boats and onto the hooks by sunrise. The skewers sell fastest, so don't stand there "
         "dawdling."),
        ("mk_stw_armourer", "armourer", "Armourer Brixa Platewright", "goblin", "female",
         "Plate for the brave, mail for the clever and shields for everybody. The port's safe, but the roads out of "
         "it aren't."),
        ("mk_stw_weaponsmith", "weaponsmith", "Bladeseller Vonk Sharpnickel", "goblin", "male",
         "Swords, axes and maces at fair port prices, which means not fair at all. You'll be glad of it the first time "
         "something bites you."),
        ("mk_stw_bowyer", "bowyer", "Bowyer Lotte Fairwind", "human", "female",
         "I string every bow myself and test every one on the gulls. The gulls haven't learned a thing."),
        ("mk_stw_curio", "curio", "Collector Sprindle Quickcoin", "goblin", "male",
         "Heirlooms from families who needed money more than memories. I don't ask questions and neither should "
         "you."),
        ("mk_stw_cartographer", "cartographer", "Cartographer Elias Moor", "human", "male",
         "Half the ships in this port have one of my charts pinned by the wheel. Tell me where you're going and I'll "
         "tell you what's in the way."),
    ]),
    "everlook": (["ev_emporium", "ev_cook", "ev_smith"], [
        ("mk_ev_furrier", "leatherworker", "Furrier Tika Frostpelt", "goblin", "female",
         "Winterspring furs are the warmest in the world, and I've got the frostbite to prove I collected them. "
         "Everything here's sewn tight."),
        ("mk_ev_armourer", "armourer", "Armourer Bolt Coldrivet", "goblin", "male",
         "Cold makes steel brittle, so I temper mine twice. It'll hold up out there, which is more than I'd promise "
         "for you."),
        ("mk_ev_weaponsmith", "weaponsmith", "Weaponsmith Hulda Snowforge", "dwarf", "female",
         "Every edge on this rack has been honed against the cold. Buy something sharp before you go hunting yetis."),
        ("mk_ev_menagerie", "menagerie", "Stablekeeper Rizz Frostfoot", "goblin", "male",
         "Mounts that don't mind the snow and charms for folk who'd rather look like a furbolg. Take your pick and "
         "shut the door behind you."),
        ("mk_ev_baker", "baker", "Baker Mopsy Warmbelly", "goblin", "female",
         "Hot bread's the only reason anyone stays in Everlook. I keep the ovens going day and night, and the prices "
         "go up with the snow."),
        ("mk_ev_brewer", "brewer", "Brewmaster Fizzwig Hollowkeg", "goblin", "male",
         "Winter ale, mulled wine and spirits that'll thaw your toes. Drink slowly up here or you'll wake up in a "
         "snowbank."),
    ]),
    "aurelion": (["au_provisioner", "au_trader", "au_smith"], [
        ("mk_au_jeweller", "jeweller", "Jeweller Caelith Vaunt", "aetherian", "female",
         "Sky-silver settings and stones cut to catch the light up here. A ring from Aurelion is worth wearing to the "
         "ground and back."),
        ("mk_au_enchanter", "enchanter", "Enchanter Seravel Lune", "aetherian", "male",
         "Dusts, shards and the rods to bind them, sorted by colour and by temper. Mind the shelves, they hum."),
        ("mk_au_weaver", "draper", "Weaver Ilsa Cloudmere", "aetherian", "female",
         "We tell visitors our silk is spun from the clouds. The truth is duller, but the thread's every bit as "
         "fine."),
        ("mk_au_baker", "baker", "Baker Thessaly Bright", "aetherian", "female",
         "Honey cakes and sky bread, baked where the air's thin and the ovens run hot. Everyone comes back for the "
         "cakes."),
        ("mk_au_skywright", "cartographer", "Skywright Orren Vale", "aetherian", "male",
         "I chart the islands below as they drift, and they do drift. Today's map is right for today, at least."),
        ("mk_au_antiquarian", "curio", "Antiquarian Delphine Ash", "aetherian", "female",
         "Heirlooms and old tomes from houses that fell out of the sky long ago. I keep them dusted and I keep them "
         "dear."),
        ("mk_au_tailor", "outfitter", "Tailor Marec Silvan", "aetherian", "male",
         "Robes and cloaks cut for people who fight with their minds. I'll pin the hem while you wait."),
    ]),
    "crossroads": (["crossroads_provisioner", "crossroads_general_goods", "crossroads_alchemist"], [
        ("mk_xr_butcher", "butcher", "Butcher Grakk Saltbelly", "orc", "male",
         "Plainstrider, kodo and zhevra, salted and smoked out back. It's tough meat, but it'll carry you to Ratchet "
         "and back."),
        ("mk_xr_baker", "baker", "Baker Una Dustfield", "tauren", "female",
         "Cornbread and flat cakes from Mulgore grain, the way my mother made them. Eat one now and save one for the "
         "road."),
        ("mk_xr_brewer", "brewer", "Brewer Tok Muddyhoof", "tauren", "male",
         "Water's scarce out here, so I brew what we've got into something worth drinking. There's barley beer, cider "
         "and a little mead when the bees cooperate."),
        ("mk_xr_tanner", "leatherworker", "Tanner Hesk Dustmane", "orc", "male",
         "Raptor hide makes the best leather in the Barrens, and the raptors don't agree. I've got the scars and the "
         "stock to show for it."),
        ("mk_xr_armourer", "armourer", "Armourer Brakka Stonejaw", "orc", "female",
         "Caravans pay me to keep their guards alive, and you can pay me for the same. Mail and plate, fitted on the "
         "spot."),
        ("mk_xr_draper", "draper", "Seamstress Gilly Pennywhistle", "goblin", "female",
         "Thread and dye for patching whatever the Barrens tears. Bring me your ripped cloak and I'll sell you what "
         "you need to fix it."),
    ]),
    # the smaller towns: one each, fitting the place
    "freewind_post": (["fw_innkeeper"], [
        ("mk_frw_tanner", "leatherworker", "Tanner Ayasha Swiftbreeze", "tauren", "female",
         "Hides from the cliffs and the canyons, cured on the lifts in the wind. Leather from Freewind doesn't "
         "crack."),
    ]),
    "tarren_mill": (["tarren_mill_innkeeper"], [
        ("mk_tm_brewer", "brewer", "Brewer Gwendolyn Rook", "forsaken", "female",
         "The mill's water makes a decent ale and a better cider. I can't taste either anymore, but the living keep "
         "telling me so."),
    ]),
    "hammerfall": (["hammerfall_innkeeper"], [
        ("mk_hf_armourer", "armourer", "Armourer Gorm Ridgebreaker", "orc", "male",
         "Arathi is a war that never ends, so armour never stops selling. Strap in and get back out there."),
    ]),
    "gromgol": (["gromgol_innkeeper"], [
        ("mk_gg_butcher", "butcher", "Butcher Tazji", "troll", "male",
         "Raptor, tiger and whatever the hunters drag in, smoked over green wood. Eat it here or take it with you, "
         "mon."),
    ]),
    "kargath": (["kg_innkeeper"], [
        ("mk_kg_weaponsmith", "weaponsmith", "Weaponsmith Durza Ashfist", "orc", "female",
         "The Badlands breed hard things, and you need hard steel to answer them. Every blade here has been tried on "
         "something with teeth."),
    ]),
    "menethil_harbor": (["mh_innkeeper"], [
        ("mk_mh_draper", "draper", "Draper Rosalind Hythe", "human", "female",
         "Damp gets into everything in Menethil, so I keep my thread waxed and my dyes sealed. Buy what you need "
         "before the rain does."),
    ]),
    "thorium_point": (["tp_innkeeper"], [
        ("mk_tp_tinker", "tinker", "Tinker Bramble Copperpot", "gnome", "female",
         "Gadgets and blasting powder for the mines below, sold by somebody who's lost both eyebrows to them. Mind "
         "the crate with the lit fuse."),
    ]),
    "camp_taurajo": (["taurajo_innkeeper"], [
        ("mk_ct_butcher", "butcher", "Butcher Hakan Stillwind", "tauren", "male",
         "Kodo and plainstrider, salted for the long walk south. Take more than you think you'll need."),
    ]),
    "sepulcher": (["sepulcher_innkeeper"], [
        ("mk_sp_cartographer", "cartographer", "Cartographer Wilhelmina Grey", "forsaken", "female",
         "Silverpine's paths twist back on themselves, and I've mapped every one. Buy a chart and you'll get lost "
         "less often than I did."),
    ]),
    "kaels_bastion": (["kb_innkeeper"], [
        ("mk_kb_jeweller", "jeweller", "Jeweller Ilyrin Dawnvale", "blood_elf", "male",
         "Fine settings and stones that suit a magister's hand. We're far from home, but we haven't forgotten how to "
         "shine."),
    ]),
}

#: an old shop given its trade: vendor id -> type. It keeps everything it sold.
RESPEC = {
    "brill_butcher": "butcher",
    "org_engineer": "tinker", "stw_engineer": "tinker", "ratchet_explosives_dealer": "tinker",
    "ev_fireworks": "tinker", "kw_tinker": "tinker",
    "org_beast_vendor": "menagerie", "crossroads_stablemaster": "menagerie", "taurajo_beast_trainer": "menagerie",
    "org_scout": "cartographer", "ft_horn_scout": "cartographer",
    "sepulcher_relic_dealer": "curio", "fw_market_relics": "curio",
    "ratchet_black_market_fence": "black_market",
    "sw_reagents": "brewer", "stw_reagents": "brewer", "gv_reagents": "brewer", "ab_reagents": "brewer",
}

#: sellers who move: id -> (type, name, race, gender, greeting, [towns]). Each stands by the town's innkeeper.
WANDERERS = {
    "mk_pedlar_barrens": ("pedlar", "Pedlar Jory Hatchett", "human", "male",
                          "I walk from one town to the next and sell a little of each in the other. Whatever's on the "
                          "cart today won't be there tomorrow, so look now.",
                          ["razor_hill", "crossroads", "camp_taurajo", "splintertree_post", "astranaar",
                           "sun_rock_retreat", "zoram_strand"]),
    "mk_pedlar_lordaeron": ("pedlar", "Pedlar Ned Cobble", "human", "male",
                            "Brill to the coast and back again, with a cart full of whatever the last town didn't "
                            "want. Somebody always wants it.",
                            ["brill", "sepulcher", "tarren_mill", "arathi_west", "hammerfall", "menethil_harbor"]),
    "mk_pedlar_south": ("pedlar", "Pedlar Saffi Brightbuckle", "goblin", "female",
                        "I sell to anyone who's got coin and doesn't ask where I got things. Pots, pans, potions and a "
                        "sword or two.",
                        ["gromgol", "freewind_post", "saltwheel", "kargath", "camp_mojache", "feathermoon_stronghold",
                         "great_settlement"]),
    "mk_pedlar_north": ("pedlar", "Pedlar Bekka Twotoes", "goblin", "female",
                        "My mule carries the stock and I carry the mule's opinions. We go wherever the snow lets us.",
                        ["emerald_sanctuary", "timbermaw_hold", "talrendis_landing", "moonglade"]),
    "mk_pedlar_caelora": ("pedlar", "Pedlar Wren Halloway", "human", "female",
                          "Every inn on the climb knows my cart by the bells. I buy low in one town and sell a little "
                          "less low in the next.",
                          ["bracewell", "lanternhang", "kindlewatch", "rodhaven", "wardenrise", "ribhold"]),
    "mk_black_market": ("black_market", "The Ledgerman", "goblin", "male",
                        "You didn't see me and I didn't sell you anything. The prices are steep because forgetting is "
                        "expensive.",
                        ["orgrimmar", "undercity", "booty_bay", "ratchet", "steamwheedle_port", "everlook"]),
}

# ------------------------------------------------------------------------------------------------ the shelves
MEAT = re.compile(r"strip|jerky|skewer|roast|\brib|steak|sausage|chop|bacon|\bham\b|kebab|meat|haunch|flank|"
                  r"shank|cutlet|brisket|cured|smoked|boar|kodo|raptor|wolf|bear|venison", re.I)
BREAD = re.compile(r"bread|cake|\bpie\b|bun\b|toast|biscuit|loaf|muffin|\broll|pastry|tart|scone|cornbread|"
                   r"flatbread|crust|bake|dumpling|cheese", re.I)
SHELF_SIZE = 12


def main():
    write = "--write" in sys.argv
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from PIL import Image
    from core.game_state import GameStateManager
    from entities.character import Character
    from entities.consumable_manager import get_consumable_manager
    from entities.loot_generator import LootGenerator
    from world.gathering_manager import GatheringNodeManager
    from world.vendor_stock import resolve_vendor_item
    from world.zone_keys import zone_key
    from world.recipe_manager import get_recipe_info
    from world import shops as S

    vpath = ROOT / "data/npcs/vendors.json"
    doc = json.loads(vpath.read_text(encoding="utf-8"))
    vendors = [v for v in doc["vendors"] if not str(v["vendor_id"]).startswith("mk_")]
    by_id = {v["vendor_id"]: v for v in vendors}
    amb = json.loads((ROOT / "data/npcs/ambient_npcs.json").read_text(encoding="utf-8"))["npcs"]
    people = {r["npc_id"]: r for r in amb}
    travel = json.loads((ROOT / "data/travel/travel_data.json").read_text(encoding="utf-8"))["services"]

    # ---- what everything sold anywhere is
    cm, gm, lg = get_consumable_manager(), GatheringNodeManager(), LootGenerator()
    sold = {}
    for v in vendors:
        if v.get("hidden") or v.get("barter") or str(v["vendor_id"]).startswith(("cbq_", "fq_", "cg_")):
            continue
        lvl = int(v.get("gear_level") or 10)
        for sid in v.get("sells", []) or []:
            sold.setdefault(sid, []).append(lvl)
    things, kinds = {}, {}
    for sid in sorted(sold):
        try:
            t = resolve_vendor_item(sid, consumable_manager=cm, gathering_manager=gm, loot_generator=lg)
        except Exception:                               # noqa: BLE001
            t = None
        things[sid] = t
        kinds[sid] = S.kind_of(t)

    def lvl_of(sid):
        t = things.get(sid)
        if getattr(t, "recipe_id", None):
            # a pattern's level is its skill's: about a fifth of the skill it asks for
            _p, rec = get_recipe_info(t.recipe_id)
            sk = int((rec or {}).get("skill_required", 0) or 0)
            if sk:
                return max(1, sk // 5)
        req = getattr(t, "required_level", None) if t is not None else None
        return int(req) if req else min(sold.get(sid, [1]))

    def pick(pred, level, n=SHELF_SIZE, below=14, above=4):
        """Up to n things sold somewhere that pred likes, nearest the shop's level first."""
        out = []
        for sid, t in things.items():
            if t is None or not pred(sid, t):
                continue
            lv = lvl_of(sid)
            if getattr(t, "consumable_type", None) in ("health_potion", "mana_potion", "food", "drink", "meal",
                                                       "ammo"):
                # food, drink, potions and ammo climb in tiers: nothing more than 8 under the town
                # (tools/qa_vendor_stock.py's hard rule), and a level 1 waterskin is no exception
                if lv > level + above or lv < level - 8:
                    continue
            elif lv > level + above or lv < level - below and lv > 1:
                continue
            out.append((abs(lv - level), lv, sid))
        out.sort()
        return [sid for _d, _l, sid in out[:n]]

    def ctype(t):
        return getattr(t, "consumable_type", None)

    def mat(t, prof=None, mtype=None):
        return getattr(t, "material_id", None) is not None and (prof is None or getattr(t, "profession", None) == prof) \
            and (mtype is None or getattr(t, "material_type", None) == mtype)

    def recipe_of(prof):
        def ok(sid, t):
            if not getattr(t, "recipe_id", None):
                return False
            p, _r = get_recipe_info(t.recipe_id)
            return p == prof
        return ok

    def shelf(kind, level):
        if kind == "butcher":
            return pick(lambda s, t: ctype(t) in ("meal", "food") and MEAT.search(t.name or ""), level, 10) + \
                [s for s in ("curing_salt", "salt", "cook_spice") if s in things]
        if kind == "baker":
            return pick(lambda s, t: ctype(t) in ("meal", "food") and BREAD.search(t.name or ""), level, 10) + \
                [s for s in ("cook_flour", "cook_honey", "cook_fruit", "cook_cheese") if s in things]
        if kind == "brewer":
            return pick(lambda s, t: ctype(t) == "drink", level, 10) + \
                [s for s in ("cook_ale", "cook_water") if s in things] + \
                (["spiced_wine"] if "spiced_wine" in things and level <= 18 else [])
        if kind == "draper":
            return [s for s in ("thread_coarse", "thread_fine", "thread_silken", "dye_mild", "dye_bright", "bleach")
                    if s in things and (s != "thread_silken" or level >= 30) and (s != "thread_coarse" or level < 40)] \
                + pick(recipe_of("tailoring"), level, 4, below=12, above=3)
        if kind == "tinker":
            return pick(lambda s, t: ctype(t) in ("gadget", "explosive"), level, 8, 30, 4) + \
                pick(lambda s, t: ctype(t) == "ammo" and "shot" in s, level, 2) + \
                pick(recipe_of("engineering"), level, 3, below=12, above=3)
        if kind == "cartographer":
            extra = ["collection:feather_kalimdor", "collection:feather_eastern_kingdoms",
                     "collection:tome_swift_hearth", "collection:second_hearthstone"]
            if (ROOT / "assets/icons/consumables/surveyors_atlas.png").is_file():
                extra.append("surveyors_atlas")      # on sale once its icon is in (every item has one)
            return extra + [s for s in ("parchment", "device_compass") if s in things]
        if kind == "menagerie":
            return [s for s in ("beast_lure_lesser", "beast_lure", "beast_lure_greater") if s in things]
        if kind == "weaponsmith":
            return [s for s in ("whetstone", "coal", "flux_weak", "flux_medium") if s in things][:3]
        if kind == "armourer":
            return pick(lambda s, t: s.startswith("kit_"), level, 2) + [s for s in ("flux_medium", "coal")
                                                                         if s in things]
        if kind == "bowyer":
            return pick(lambda s, t: ctype(t) == "ammo", level, 6) + [s for s in ("fletching", "component_string")
                                                                       if s in things]
        if kind == "leatherworker":
            return [s for s in ("tanning_reagent", "curing_salt", "salt", "thread_coarse", "thread_fine", "sinew")
                    if s in things] + pick(recipe_of("leatherworking"), level, 3, below=12, above=3)
        if kind == "outfitter":
            return [s for s in ("thread_fine", "thread_silken", "dye_bright") if s in things]
        if kind == "jeweller":
            return pick(lambda s, t: mat(t, "jewelcrafting", "part") or s.startswith("setting_"), level, 6, 60, 6) + \
                [s for s in ("jewelers_kit",) if s in things]
        if kind == "enchanter":
            return pick(lambda s, t: mat(t, "enchanting"), level, 8, 60, 6)
        if kind == "curio":
            return []
        return []

    # ---- where to stand (tools/place_market_npcs.py's rules)
    sm = GameStateManager(pygame.display.get_surface())
    sm.player = Character(name="H", char_class="Warrior", level=60)
    zm = sm._live_zone_manager()
    zones = {zone_key(n): (n, e["tilemap"] if isinstance(e, dict) else e) for n, e in zm.zones.items()}
    cache = {}

    def cover(l, x, y):
        ax, ay, w, h = l["anchor_x"], l["anchor_y"], l["width_tiles"], l["height_tiles"]
        if not (ax <= x < ax + w and ay <= y < ay + h):
            return 0.0
        key = (l["sprite_key"], w, h)
        if key not in cache:
            try:
                cache[key] = Image.open(l["sprite_key"]).convert("RGBA").resize((w * 16, h * 16)).getchannel("A")
            except Exception:                           # noqa: BLE001
                cache[key] = None
        a = cache[key]
        if a is None:
            return 0.0
        px = list(a.crop(((x - ax) * 16, (y - ay) * 16, (x - ax) * 16 + 16, (y - ay) * 16 + 16)).getdata())
        return sum(1 for v in px if v > 128) / len(px)

    taken = {}
    for row in list(amb) + list(vendors):
        if row.get("x") is not None and row.get("zone"):
            taken.setdefault(zone_key(row["zone"]), set()).add((row["x"], row["y"]))
        for r in row.get("route") or []:
            taken.setdefault(zone_key(r[0]), set()).add((r[1], r[2]))

    # SPREAD THEM OUT (Kyle, 19 Dec 2026: "Don't clump up npcs that much, like Crossroads etc. You keep clumping."):
    # a new shopkeeper stands at least SPACING tiles from anyone, and no 8x8 patch round them holds more than
    # CLUMP_CAP people (qa_townsfolk's hard cap is six; this keeps well under it). The search reaches across the
    # town for open ground before it settles for the nearest tile.
    CLUMP_CAP = 4
    SPACING = 6

    def crowded(zk, nx, ny):
        P = list(taken.get(zk, set())) + [(nx, ny)]
        for (ax, ay) in P:
            if 0 <= nx - ax < 8 and 0 <= ny - ay < 8:
                if sum(1 for (a, b) in P if 0 <= a - ax < 8 and 0 <= b - ay < 8) > CLUMP_CAP:
                    return True
        return False

    def spot(zk, x, y):
        """Six tiles from anyone if the town has room for it anywhere near, five if it doesn't, never closer."""
        return _spot(zk, x, y, SPACING) or _spot(zk, x, y, SPACING - 1)

    def _spot(zk, x, y, gap):
        if zk not in zones:
            return None
        _n, t = zones[zk]
        lms = list(getattr(t, "landmarks", []) or [])
        npcs = {(i, j) for j in range(t.height) for i in range(t.width) if t.interaction_layer[j][i] == "npc"} | \
            set(taken.get(zk, set()))
        for d in range(3, 26):
            ring = [(x + dx, y + dy) for dx in range(-d, d + 1) for dy in range(-d, d + 1) if max(abs(dx), abs(dy)) == d]
            ring.sort(key=lambda p: (-(p[1] - y), abs(p[0] - x)))
            for (nx, ny) in ring:
                if not (1 <= nx < t.width - 1 and 1 <= ny < t.height - 1):
                    continue
                if not t.is_walkable(nx, ny) or t.interaction_layer[ny][nx]:
                    continue
                ground = str(t.base_layer[ny][nx]).lower()
                if any(w in ground for w in ("water", "sea", "river", "lake", "lava", "ice_hole")):
                    continue                     # shallows can be walked, but nobody keeps a shop in them
                if max([cover(l, nx, ny) for l in lms] or [0.0]) > 0.15:
                    continue
                if any(abs(nx - ox) < gap and abs(ny - oy) < gap for (ox, oy) in npcs):
                    continue
                if not any(t.is_walkable(nx + a, ny + b) for a, b in ((0, 1), (1, 0), (-1, 0), (0, -1))):
                    continue
                if crowded(zk, nx, ny):
                    continue
                taken.setdefault(zk, set()).add((nx, ny))
                return nx, ny
        return None

    def town_level(z):
        lv = [int(v["gear_level"]) for v in vendors if zone_key(v["zone"]) == z and v.get("gear_level")
              and int(v["gear_level"]) < 60 and not v.get("hidden")]
        return int(statistics.median(lv)) if lv else 30

    def innkeeper(z):
        for k, sv in travel.items():
            if "inn" not in sv:
                continue
            row = by_id.get(k) or people.get(k)
            if row and zone_key(row.get("zone", "")) == z and row.get("x") is not None:
                return row
        return None

    variant = {}

    def look(race):
        variant[race] = variant.get(race, 0) + 3
        span = {"orc": 20, "troll": 18, "goblin": 23, "tauren": 20, "forsaken": 15, "blood_elf": 11, "human": 23,
                "dwarf": 11, "gnome": 7, "aetherian": 28}.get(race, 8)
        return 1 + variant[race] % span

    added, missing, report = [], [], []
    for z, (anchors, rows) in HUBS.items():
        level = town_level(z)
        for i, (vid, kind, name, race, gender, greeting) in enumerate(rows):
            host = by_id.get(anchors[i % len(anchors)]) or people.get(anchors[i % len(anchors)]) or innkeeper(z)
            if host is None or host.get("x") is None:
                missing.append(f"{vid}: no anchor in {z}")
                continue
            pos = spot(zone_key(host["zone"]), host["x"], host["y"])
            if pos is None:
                missing.append(f"{vid}: no clear tile near {host.get('name')} in {z}")
                continue
            gear = kind in S.GEAR
            sells = shelf(kind, level)
            shop_level = level
            if gear:
                own = [int(v["gear_level"]) for v in vendors if zone_key(v["zone"]) == zone_key(z) and
                       v.get("sells_gear") and v.get("gear_level") and int(v["gear_level"]) < 60]
                shop_level = max([level] + own)
            row = {"vendor_id": vid, "name": name, "zone": host["zone"], "x": pos[0], "y": pos[1],
                   "tile_sprite": "npc", "sells": sells, "buys_from_player": True, "faction": "neutral",
                   "gear_level": shop_level, "sells_gear": gear, "race": race, "gender": gender,
                   "appearance_variant": look(race), "greeting": greeting, "shop_type": kind}
            added.append(row)
            report.append(f"{z:18} {kind:13} {name:34} L{level:<3} {pos}  {len(sells)} on the shelf")
            if "--shelves" in sys.argv:
                report.append("        " + ", ".join(f"{getattr(things.get(x), 'name', x)}" for x in sells))
    for vid, (kind, name, race, gender, greeting, towns) in WANDERERS.items():
        route = []
        for z in towns:
            host = innkeeper(zone_key(z))
            if host is None:
                missing.append(f"{vid}: no innkeeper in {z}")
                continue
            pos = spot(zone_key(host["zone"]), host["x"], host["y"])
            if pos is None:
                missing.append(f"{vid}: no clear tile by the inn in {z}")
                continue
            route.append([host["zone"], pos[0], pos[1], town_level(zone_key(z))])
        if not route:
            continue
        levels = [r[3] for r in route]
        level = int(statistics.median(levels))
        pool = []
        if kind == "pedlar":
            # what the towns on his road sell: food, drink, potions, thread and ammo
            towns_k = {zone_key(r[0]) for r in route}
            for v in vendors:
                if zone_key(v["zone"]) in towns_k and not v.get("hidden") and not v.get("barter") \
                        and not str(v["vendor_id"]).startswith(("cbq_", "fq_", "cg_")):
                    for sid in v.get("sells", []) or []:
                        if kinds.get(sid) not in ("consumable", "material") or sid in pool:
                            continue
                        if kinds.get(sid) == "consumable" and lvl_of(sid) < min(levels) - 8:
                            continue
                        pool.append(sid)
        row = {"vendor_id": vid, "name": name, "zone": route[0][0], "x": route[0][1], "y": route[0][2],
               "tile_sprite": "npc", "sells": pool, "buys_from_player": True, "faction": "neutral",
               "gear_level": level, "sells_gear": True, "race": race, "gender": gender,
               "appearance_variant": look(race), "greeting": greeting, "shop_type": kind, "route": route}
        if kind == "black_market":
            row["price_mult"] = 2.0
        added.append(row)
        report.append(f"{'(moves)':18} {kind:13} {name:34} L{level:<3} {len(route)} towns  {len(pool)} in the pool")

    changed = []
    for vid, kind in RESPEC.items():
        v = by_id.get(vid)
        if v is None:
            missing.append(f"respec {vid}: no such vendor")
            continue
        # it keeps everything it sold, and gains a little of its trade (a scout who's now a cartographer sells charts)
        old_extra = list(v.get("trade_extra") or [])
        own = [x for x in (v.get("sells") or []) if x not in old_extra]
        extra = [x for x in shelf(kind, town_level(zone_key(v["zone"]))) if x not in own][:6]
        before = (v.get("shop_type"), list(v.get("sells") or []))
        v["shop_type"] = kind
        v["sells"] = own + extra
        v["trade_extra"] = extra                  # what this tool added, so a rerun can take it back out
        if before != (kind, v["sells"]):
            changed.append(f"{vid} ({v['name']}) -> {kind}, +{len(extra)} of its trade")

    for r in report:
        print("  " + r)
    for c in changed:
        print("  retyped " + c)
    for m in missing:
        print("  ?? " + m)
    print(f"{len(added)} new sellers, {len(changed)} retyped, {len(missing)} problems")
    if write:
        doc["vendors"] = vendors + added
        vpath.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        kinds_all = dict(kinds)
        (ROOT / "data/npcs/shop_kinds.json").write_text(
            json.dumps({"_about": "sells id -> what it resolves to (world/shops._kinds; tools/build_market_rows.py)",
                        "kinds": {k: v for k, v in sorted(kinds_all.items()) if v}}, indent=1) + "\n",
            encoding="utf-8")
        print("written")


if __name__ == "__main__":
    main()
