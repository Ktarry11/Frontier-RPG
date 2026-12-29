#!/usr/bin/env python3
"""Procs and on-use buttons for the hand-crafted trinkets and relics, level 30 and up. Writes data/items/item_effects.json.

    PYTHONPATH=. python3 tools/build_item_effects.py

Kyle, 30 Nov 2026: "we need to ensure we have a wide variety of trinkets, totems, librams, idols etc. Right now most of
them are just half-ass stat sticks with no proc or on use function." Then: "trinkets and relics generally wont have
anything special until post 30 as we can keep the hand crafted ones being special and the procedurally generated ones
as stat sticks." Classic WoW is the model for the shapes; the numbers are ours.

Why a table and not the item files: these items are written by two dozen content builders, and a rebuild of any of
them would wipe an effect written into its output. entities/item.py reads this file when an Item is made, and gives
the effect to any item of that name and slot that has no proc or on-use of its own. Saves pick it up on load too.

Every effect suits the player the item's stats are for (Kyle: a spell power trinket with a healing proc is
"interesting... we should be careful of these"); tools/qa_proc_fit.py checks it. Relics fire off their class's own
spells (ability_filter), across every class that can wear them: an idol for Druids, a libram for Paladins, Sun
Clerics and Templars, a totem for Shamans and Primalists. Nothing hands out a sliver of a stat: every buff is sized
off the item level (tools/qa_item_effects.py).

Flat heals and strikes are authored on the old line and grow with the wearer's level through combat/world_curve.py.
A description quotes the base number and says "a chance"; the tooltip (combat/proc_text.py) puts in the real number,
the percentage and the cooldown, for every item, so nothing written here can drift from what the proc does.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from combat.world_curve import world_scale  # noqa: E402

OUT = ROOT / "data/items/item_effects.json"
from entities.item_effects import RARITY, GROUPS, SPELLS, buff, effect, pretty, slug  # noqa: E402,F401
from entities.item_effects import *  # noqa: E402,F401,F403


# name -> (kind, buff name, arg). Item level, rarity and slot come from the item itself.
TABLE = {
    "Page With a Coffee Ring on It": ("ap_crit", "Shaded In", None),
    "Plate She Kept Warm": ("sp_proc", "Still Warm", None),
    "Crust From Her Kitchen": ("str_use", "Smells of Home", None),
    "Bell He Rang at Every Door": ("hp_proc", "Good Night, All", None),
    "Stub With His Father's Name on It": ("sp_use", "I Shan't Be Long", None),
    "Four Hundred and Eleven": ("str_use", "One More Bead", None),
    "What Thirty People Walked Toward": ("sp_proc", "Pretty Light", None),
    # ---- 30s
    "Ancient's Heartwood Charm": ("mana_use", "Heartwood Calm", None),
    "Jade Owl": ("mana_cast", "Owl's Patience", None),
    "Libram of the Standing Oath": ("relic_buff", "Standing Oath", ("LIB_STRIKE", "attack_power")),
    "Marksman's Eye Glass": ("ap_crit", "Steady Eye", None),
    "Millstone Shard Charm": ("heal_hit", "Millstone", None),
    "Rifleman's Powder Horn": ("ap_use", "Dry Powder", None),
    "Sergeant's Whistle": ("str_use", "Fall In", None),
    "Rim-Watch Charm": ("sp_proc", "Rim-Watch Focus", None),
    "Sable's Houndhorn": ("swing_dmg", "Houndcall", None),
    "Tear of the Weeping Ice": ("sp_use", "Weeping Ice", None),
    "Yvaine's Ledger Clasp": ("mana_heal", "Balanced Ledger", None),
    "Bloodhorn Totem": ("relic_buff", "Bloodhorn Thunder", ("TOTEM_NUKE", "spell_power")),
    "Freewind Gambler's Charm": ("mana_crit", "Gambler's Luck", None),
    "Pumice-Stone Charm": ("armor_hit", "Pumice Skin", None),
    "Thawstone": ("sp_use", "Thaw", None),
    "Carnelian Fox": ("agi_use", "Fox's Quickness", None),
    "Goblin-in-Amber Trinket": ("hp_proc", "Amber Glow", None),
    "Goldenleaf Grove Idol": ("relic_mana", "Goldenleaf Bloom", ("DRUID_HOTS",)),
    "Goldenleaf Tide Totem": ("relic_mana", "Goldenleaf Tide", ("TOTEM_HEAL",)),
    "Libram of Thin Dawn": ("relic_buff", "Thin Dawn", ("LIB_HEAL", "healing_power")),
    "Magmacore Heart": ("sp_proc", "Magmacore Surge", None),
    "Mistwalker Charm": ("splash", "Mistwalk", None),
    "Totem of the Smouldering Vent": ("relic_buff", "Warm Spring", ("TOTEM_HEAL", "healing_power")),
    "Feather of the Storm": ("relic_splash", "Storm-Feather", ("TOTEM_HEAL",)),
    "Goldenleaf Libram of Mercy": ("relic_mana", "Goldenleaf Mercy", ("LIB_HEAL",)),
    "Idol of the Eldest": ("relic_buff", "Eldest's Light", ("DRUID_NUKES", "spell_power")),
    "Libram of the Standing Giants": ("relic_reset", "Standing Giants",
                                      ("LIB_HEAL", LIB_BIG_HEALS, "Holy Shock, Daybreak and Testament of Faith")),
    "Living Bark Idol": ("relic_heal_self", "Living Bark", ("DRUID_BEAR",)),
    "Nightshade Moon Idol": ("relic_mana", "Nightshade", ("DRUID_DOTS",)),
    "Sapglow Storm Totem": ("relic_buff", "Sapglow Charge", ("TOTEM_SHOCK", "spell_power")),
    "Seal of the Pale Flame Initiate": ("ap_crit", "Pale Flame", None),
    "Idol of the Long Winter": ("relic_buff", "Long Winter Hunger", ("DRUID_CAT", "attack_power")),
    "Keyring of the Outer Ward": ("tank_use", "Bar the Gate", None),
    "Trophy of the Standing Count": ("kill_ap", "Counted", None),
    "Witherbark Harbinger's Totem": ("relic_mana", "Harbinger's Due", ("TOTEM_HEAL",)),
    "Censer of Grey Smoke": ("mana_use", "Grey Smoke", None),
    "Floodmark Pendant": ("mana_crit", "Floodmark", None),
    "Libram of the Kept Vigil": ("relic_splash", "Vigil Light", ("LIB_HEAL",)),
    "Redbark Earthshaker Totem": ("relic_buff", "Earthshake", ("TOTEM_STRIKE", "attack_power")),
    "Redbark Libram of Zeal": ("relic_buff", "Zeal", ("LIB_STRIKE", "attack_power")),
    "Thornveil Claw Idol": ("relic_dmg", "Thornveil Rend", ("DRUID_CAT",)),
    "Idol of the Thornmother": ("relic_reset", "Thornmother's Haste", ("DRUID_HOTS", ["druid_swiftmend"], "Swiftmend")),
    "Lens of the Saltspur Surveyor": ("sp_use", "Surveyor's Focus", None),
    "Pan-Glass Charm": ("mana_use", "Pan-Glass Gleam", None),
    "Ysmil's Clutch-Brooch": ("mana_crit", "Clutch", None),
    # ---- 40s
    "Bloodroot Barkguard Idol": ("relic_buff", "Barkguard", ("DRUID_BEAR", "armor")),
    "Bloodroot Libram of the Bulwark": ("relic_buff", "Bulwark", ("LIB_TANK", "armor")),
    "Charm Against the Dark": ("heal_hit", "Against the Dark", None),
    "Fisherman's Lucky Knot": ("ap_use", "Lucky Catch", None),
    "Libram of the Last Rite": ("relic_mana", "Last Rite", ("LIB_HEAL",)),
    "Pearl of the Drowned Mere": ("hp_use", "Drowned Pearl", None),
    "Silt-Mother's Spawning Idol": ("relic_splash", "Spawning", ("DRUID_HOTS",)),
    "Warden's Splitting Lens": ("sp_proc", "Split Light", None),
    "Betting Token of the Last Pit": ("mana_heal", "Last Pit Odds", None),
    "Catalogue-Totem of the Stacks": ("relic_mana", "Catalogued", ("TOTEM_NUKE",)),
    "The Last Open Space": ("swing_dmg", "Open Space", None),
    "Libram of the Steadfast Oath": ("relic_heal_self", "Steadfast", ("LIB_STRIKE",)),
    "Whistle of the Lower Shift": ("block_buff", "Shift Change", None),
    "Grinding-Stone Fragment": ("str_use", "Grindstone Edge", None),
    "Keenest Eye": ("ap_crit", "Keenest Sight", None),
    "Lure of the Pearl Floor": ("sp_use", "Pearl Lure", None),
    "Nursery Candle-Stub": ("hp_proc", "Candlelight", None),
    "The Whole Network Answers": ("splash", "Network Answers", None),
    "What the Deep Floor Gave Up": ("sp_proc", "Deep Floor Echo", None),
    "Medallion of the Tanaris Watch": ("tank_use", "Watch Stand", None),
    "Totem of the Rolling Thunder": ("relic_reset", "Rolling Thunder",
                                     ("TOTEM_NUKE", ["shaman_lava_burst", "primalist_magma_fissure"],
                                      "Lava Burst and Magma Fissure")),
    "Drowned Purser's Signet": ("mana_use", "Purser's Purse", None),
    "Tapmaster's Spyglass": ("ap_use", "Spotted", None),
    "Feather of the Sunward Crown": ("hp_use", "Sunward Grace", None),
    "Talisman of the Restless Dead": ("sp_proc", "Restless Dead", None),
    # ---- 50s
    "Moonpetal Grove Idol": ("relic_buff", "Moonpetal Bloom", ("DRUID_HOTS", "healing_power")),
    "Old Riser's Tooth": ("kill_heal", "Old Riser's Hunger", None),
    "Velvet Antler Charm": ("mana_crit", "Velvet Antler", None),
    "Fallen-Ground Charm": ("mana_heal", "Fallen Ground", None),
    "Moonpetal Libram of Mercy": ("relic_buff", "Moonpetal Mercy", ("LIB_HEAL", "healing_power")),
    "Eye of the Hollow Storm": ("sp_use", "Hollow Storm", None),
    "Old Walker's Granite Heart": ("armor_hit", "Granite Heart", None),
    "Frostheart Claw Idol": ("relic_buff", "Frostheart Fury", ("DRUID_CAT", "attack_power")),
    "Shard of the Unbound Core": ("sp_proc", "Unbound", None),
    "Frostheart Tide Totem": ("relic_buff", "Frostheart Tide", ("TOTEM_HEAL", "healing_power")),
    "Ebonthorn Barkguard Idol": ("relic_heal_self", "Ebonthorn Bark", ("DRUID_BEAR",)),
    "Ebonthorn Earthshaker Totem": ("relic_dmg", "Ebonthorn Quake", ("TOTEM_STRIKE",)),
    "Ebonthorn Libram of the Bulwark": ("relic_heal_self", "Ebonthorn Ward", ("LIB_TANK",)),
    "Engine Seven's Governor": ("agi_use", "Overdrive", None),
    "Keel-Heart Crystal": ("mana_crit", "Keel-Heart", None),
    "Shard of Starfall": ("sp_proc", "Starfall", None),
    "Starleaf Moon Idol": ("relic_buff", "Starleaf", ("DRUID_NUKES", "spell_power")),
    "Chieftain's Grave Totem": ("relic_splash", "Chieftain's Blessing", ("TOTEM_HEAL",)),
    "Stormoak Libram of Zeal": ("relic_dmg", "Stormoak Zeal", ("LIB_STRIKE",)),
    "Idol of the Glade": ("relic_buff", "Glade's Gift", ("DRUID_HOTS", "healing_power")),
    "Stormoak Storm Totem": ("relic_buff", "Stormoak Charge", ("TOTEM_NUKE", "spell_power")),
    # Dire Maul (21 Dec 2026)
    "Pane of the Whole Glasshouse": ("sp_proc", "Unbroken Light", None),
    "Seed of the Warpwood": ("splash", "Overgrown", None),
    "Wildshaper's Knotted Totem": ("relic_reset", "Another Shape",
                                   ("TOTEM_SHOCK", ["shaman_lava_burst", "primalist_magma_fissure"],
                                    "Lava Burst and Magma Fissure")),
    "Ferra's Harness-Buckle": ("str_use", "Bear and Huntress", None),
    "Eyestalk of Immol'thar": ("mana_crit", "Ten Thousand Years Hungry", None),
    "Palace Doorknob": ("tank_use", "Shut the Door", None),
    "Kreeg's Mug": ("ap_use", "One for the Road", None),
    "Captain's Lucky Shrunken Head": ("ap_crit", "Lucky Head", None),
    "Gate-Lamp Lens": ("mana_heal", "Lamplight", None),
    "Ilthalas's Pocket Orrery": ("sp_use", "Aligned Stars", None),
    "The Stopped Clock, Restarted": ("sp_use", "Catching Up", None),
    "Idol of the Last Shape": ("relic_buff", "Every Shape at Once", ("DRUID_CAT", "attack_power")),
    # Moonglade's three dungeons (23 Dec 2026)
    "Carpenter's Thumb-Guard": ("ap_use", "Measured Twice", None),
    "Dose at Bedtime": ("mana_heal", "One Spoonful", None),
    "Idol of the Long Lie-In": ("relic_buff", "Five More Minutes", ("DRUID_NUKES", "spell_power")),
    "Seed Nobody Planted": ("hp_proc", "Up Overnight", None),
    "Totem of the Upside-Down Lake": ("relic_splash", "Falls Both Ways", ("TOTEM_HEAL",)),
    "Alarm That Didn't Go Off": ("agi_use", "Overslept", None),
    "Moon in a Hand Mirror": ("sp_use", "Look at Me", None),
    "Libram of the Lock": ("relic_dmg", "Turned Twice", ("LIB_STRIKE",)),
    "Lens Ground From the Moon": ("sp_proc", "Burning Glass", None),
    "Governor Weight": ("tank_use", "Held Level", None),
    "Sliver of the Other Moon": ("mana_crit", "Second Moonrise", None),
    # the Unwound Hours (23 Dec 2026)
    "Patience of Small Things": ("hp_proc", "All of Them at Once", None),
    "The Better Idea": ("sp_use", "Start Again", None),
    "Smelling Salts": ("hp_use", "Sat Bolt Upright", None),
    "Chip of the Ninth Stone": ("tank_use", "Set in the Road", None),
    "Unused Holiday": ("sp_proc", "An Afternoon Off", None),
    "Boomstick's One Last Shell": ("ap_crit", "One Last Shell", None),
    "Eleven Minutes": ("ap_use", "Terribly Sorry", None),
    # Silithus (22 Dec 2026)
    "Tooth From the Third Row": ("ap_use", "Halfway Down", None),
    "Badge With No Name": ("tank_use", "Nobody Moves", None),
    "The Merchant's Thumb": ("agi_use", "Pressed on the Scale", None),
    "Face It Was Practising": ("sp_proc", "Nearly You", None),
    "Heart of Amber": ("mana_crit", "Five Minutes' Peace", None),
    "The Throat's First Word": ("ap_use", "Hello", None),
    "Speech-Giver's Totem": ("relic_buff", "Friends, Neighbours", ("TOTEM_SHOCK", "spell_power")),
    "Idol of the Planted Ear": ("relic_buff", "Heard You Coming", ("DRUID_CAT", "attack_power")),
    "Hello Box": ("sp_use", "Says It Again", None),
    # Un'Goro (21 Dec 2026)
    "Lock of the Forty-First Cell": ("tank_use", "Locked In", None),
    "Scale-Pan of the Arbiter": ("mana_crit", "Balanced", None),
    "Blazerunner's Heel": ("agi_use", "One More Lap", None),
    "Lap-Marker Totem": ("relic_buff", "Running Fire", ("TOTEM_SHOCK", "spell_power")),
    "Idol of the Broken Wall": ("relic_buff", "Through the Wall", ("DRUID_CAT", "attack_power")),
    "Ember of the Open Roof": ("sp_proc", "Up and Out", None),
    "Tooth of King Mosh": ("ap_use", "Bigger Than You", None),
    "Eye of the Duchess": ("sp_proc", "She's Seen You", None),
    "Pylon Regulator": ("sp_use", "All Four Lit", None),
    "Libram of the Last Column": ("relic_dmg", "Entered in the List", ("LIB_STRIKE",)),
    # Maraudon (20 Dec 2026)
    "Khan's Spirit Totem": ("relic_mana", "Spirit of the Khans", ("TOTEM_NUKE",)),
    "Ashkesh's Fungal Totem": ("relic_buff", "Spore Shock", ("TOTEM_SHOCK", "spell_power")),
    "Totem of the Rotting Bloom": ("relic_buff", "Bloom of the Heart", ("TOTEM_NUKE", "spell_power")),
    # the Hollow Below (20 Dec 2026)
    "High Shaman's Spring Totem": ("relic_splash", "Water of the Old Spring", ("TOTEM_HEAL",)),
    # ---- 60s
    "Every Gun Loaded": ("sp_use", "Every Gun", None),
    "Black Lattice Shard": ("sp_proc", "Lattice Light", None),
    "Couto's Charm": ("ap_crit", "Couto's Nerve", None),
    "The Unsung's Song": ("hp_proc", "Unsung Verse", None),
    "One Last Step Charm": ("sp_use", "One Last Step", None),
    "Heart of the Wound": ("relic_reset", "The Wound Closes", ("DRUID_HOTS", ["druid_swiftmend"], "Swiftmend")),
    "Every Ship at Once": ("swing_dmg", "Broadside", None),
    "Totem of the Lost Spires": ("relic_mana", "Lost Spires", ("TOTEM_NUKE",)),
    "Voidwood Idol": ("relic_mana", "Voidwood Bloom", ("DRUID_HOTS",)),
    "Voidwood Libram": ("relic_buff", "Voidwood Zeal", ("LIB_STRIKE", "attack_power")),
    "Voidwood Totem": ("relic_buff", "Voidwood Storm", ("TOTEM_NUKE", "spell_power")),
    "Totem of the Four Spires": ("relic_splash", "Four Spires", ("TOTEM_HEAL",)),
    # 24 Dec 2026: thirty-nine from the last week's zones that came in as stat sticks (tools/qa_trinket_procs.py)
    # Dire Maul
    "Pane of the Whole Glasshouse": ("sp_splash", "Whole Glasshouse", "arcane"),
    "Seed of the Warpwood": ("heal_hot", "Warproot", None),
    "Ferra's Harness-Buckle": ("ap_use", "Pull", None),
    "Eyestalk of Immol'thar": ("sp_dot", "Immol'thar's Stare", "shadow"),
    "Palace Doorknob": ("ward_hit", "Door Shut", None),
    "Kreeg's Mug": ("ap_haste", "One for the Road", None),
    "Captain's Lucky Shrunken Head": ("ap_dot", "Unlucky", "shadow"),
    "Gate-Lamp Lens": ("splash", "Gate-Lamp", None),
    "Ilthalas's Pocket Orrery": ("sp_haste", "Orbit", None),
    # Un'Goro
    "Tooth of King Mosh": ("ap_dot", "King's Bite", "physical"),
    "Eye of the Duchess": ("sp_haste", "Cold Stare", None),
    "Lock of the Forty-First Cell": ("ward_hit", "Locked In", None),
    "Scale-Pan of the Arbiter": ("mana_cast", "Fair Measure", None),
    "Blazerunner's Heel": ("ap_dot", "Hot Footprint", "fire"),
    "Ember of the Open Roof": ("sp_dot", "Open Roof", "fire"),
    "Pylon Regulator": ("sp_haste", "All Four Lit", None),
    # Silithus
    "Tooth From the Third Row": ("ap_crit", "Third Row", None),
    "Badge With No Name": ("ward_block", "Unnamed Watch", None),
    "The Merchant's Thumb": ("ap_haste", "Thumb on the Scale", None),
    "Face It Was Practising": ("sp_proc", "Nearly a Face", None),
    "Heart of Amber": ("mana_cast", "Amber Pulse", None),
    "The Throat's First Word": ("ap_splash", "First Word", "nature"),
    "Hello Box": ("sp_splash", "Hello", "nature"),
    # Moonglade's deeps
    "Carpenter's Thumb-Guard": ("swing_dmg", "Mind Your Thumb", None),
    "Dose at Bedtime": ("heal_hot", "Two Spoonfuls", None),
    "Seed Nobody Planted": ("mana_heal", "Came Up Anyway", None),
    "Alarm That Didn't Go Off": ("agi_use", "Slept In", None),
    "Moon in a Hand Mirror": ("sp_use", "Mirror Moon", None),
    "Lens Ground From the Moon": ("sp_splash", "Moonbeam", "arcane"),
    "Governor Weight": ("dodge_hit", "Balance", None),
    "Sliver of the Other Moon": ("sp_dot", "Other Moonlight", "arcane"),
    # the Unwound Hours, whose theme's a turn given back
    "Patience of Small Things": ("heal_hot", "Patience", None),
    "The Better Idea": ("sp_haste", "Better Idea", None),
    "Smelling Salts": ("heal_haste", "Wide Awake", None),
    "Chip of the Ninth Stone": ("ward_hit", "Ninth Stone", None),
    "Unused Holiday": ("mana_use", "Day Off", None),
    "Boomstick's One Last Shell": ("ap_splash", "One Last Shell", "fire"),
    "Eleven Minutes": ("ap_haste", "Making Up Time", None),
    "The Stopped Clock, Restarted": ("sp_haste", "Catching Up", None),
}

SKIP_FILES = ("secret_uniques", "unnamed_rewards", "hidden")


def hand_crafted():
    """{name: item dict} every hand-authored trinket and relic at level 30+ in data/, hidden ones left out."""
    out = {}
    for f in sorted((ROOT / "data").rglob("*.json")):
        if "saves" in f.parts or any(s in f.name for s in SKIP_FILES) or f.name == OUT.name:
            continue
        try:
            data = json.loads(f.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            continue

        def walk(o):
            if isinstance(o, dict):
                if (o.get("name") and "does" not in o and (o.get("item_level") or 0) >= 30          # a Storied row builds its own (qa_storied)
                        and (o.get("slot") in ("trinket", "relic") or o.get("weapon_type") in ("idol", "libram", "totem"))):
                    out.setdefault(o["name"], o)
                for v in o.values():
                    walk(v)
            elif isinstance(o, list):
                for v in o:
                    walk(v)
        walk(data)
    return out


def main():
    items = hand_crafted()
    effects, missing = {}, []
    for name, (kind, nm, arg) in TABLE.items():
        it = items.get(name)
        if it is None:
            missing.append(name)
            continue
        e = effect(kind, int(it["item_level"]), RARITY.get(it.get("rarity"), 1.0), nm, arg)
        e["slot"] = it.get("slot")
        e["kind"] = kind
        effects[name] = e
    OUT.write_text(json.dumps({"_notes": "Written by tools/build_item_effects.py; read by entities/item.py. "
                                         "An item of this name and slot with no proc or on-use of its own gets this.",
                               "effects": effects}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    left = [n for n, it in items.items() if not it.get("proc") and not it.get("use") and n not in effects]
    print(f"wrote {len(effects)} effects to {OUT.relative_to(ROOT)}")
    if missing:
        print("not found:", missing)
    if left:
        print("still bare:", left)
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
