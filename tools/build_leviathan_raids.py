#!/usr/bin/env python3
"""The sea's four leviathans made raid level. Idempotent.

    SDL_VIDEODRIVER=dummy PYTHONPATH=. python3 tools/build_leviathan_raids.py

Kyle, 11 Dec 2026: "Make leviathan raid level perhaps". Before this they were rare-roll elites (multiplier 5.0, loot at
item level 68) that could come up out of nowhere on any roll in their maps, and three story quests sent a party to kill
them. A raid-level fight can't ambush a party that's out gathering, so:

  * THE HUNT IS A CHOICE. Each leviathan is quest_only (world/creature_manager: never in an ordinary roll) and is fought
    at its lair as a scripted fight (data/quests/quest_fights.json): the Serpent's Coil, the Shark's Run, the Glowfields
    and the Ghost's Hollow. The shadows overhead (world/underwater_effects) still show them passing.
  * ONCE A WEEK. The hunts are weeklies (world/faction_dailies "weekly"), each from someone who wants it dead for their own
    reasons: Trader Skeezle in Bellmoor (the Coil eats his cargo), Bellkeeper Noz at the Wall-Bell (the Shark), and
    Lastglow's Deep-Hunter (the Lure and the Ghost). Each pays 250 standing, the quest cap.
  * THE STORY QUESTS SCOUT instead of kill (tools/sea_kelp_quests.py, sea_coral_quests.py, sea_abyss_quests.py): find the
    lair and learn its ways, and the weekly opens after. Nothing later in the story waits on a raid kill.
  * RAID LOOT. Item level 75, every piece epic (T1's level), two of eight a kill, spread across armour types, roles and
    weapon kinds (data/loot/sea_leviathan_loot.json; entities/boss_loot.MULTI_DROP reads it).
  * RAID MECHANICS. combat/encounters/leviathans.py: three phases, six or seven mechanics each.
  * RAID NUMBERS. Their health and damage ("tune" in creatures.json) are fitted with tools/sim_quest_fight.py: a party in
    heroic gear with consumables and enchants (h66_prepared) wins rarely, a T1 party (t1) usually.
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

CREATURES = ROOT / "data/creatures/creatures.json"
FIGHTS = ROOT / "data/quests/quest_fights.json"
QUESTS = ROOT / "data/quests/sea_leviathans.json"
LOOT = ROOT / "data/loot/sea_leviathan_loot.json"
FACTIONS = ROOT / "data/factions/factions.json"
ILVL = 75
A, W = "armor", "weapon"
G = 10000
COIL, SHARK, LURE, GHOST = "Grandmother Coil", "The Pale Shark", "The Lure", "The Trench Ghost"

#: leviathan -> its health and damage on top of its rare row and multiplier, fitted with tools/sim_quest_fight.py
#: (11 Dec 2026, 10-12 fights a config: heroic gear prepared wins about one fight in five, T1 every time; the Coil, the first, a little more)
TUNE = {COIL: {"health": 1.6, "damage": 2.9}, SHARK: {"health": 2.0, "damage": 4.5},
        LURE: {"health": 1.6, "damage": 3.7}, GHOST: {"health": 1.3, "damage": 1.9}}

#: the lair fights: id -> (leviathan, map, lair spot (tools: build_recruit_quests._sub_spot), where, intro, won)
LAIRS = {
    "lev_grandmother_coil": (
        COIL, "The Kelp Halls", (123, 95), "Grandmother Coil's bed in the Serpent's Coil",
        "The kelp round the Serpent's Coil goes still, all of it at once. Grandmother Coil comes down out of the stalks "
        "without a sound, and she's bigger than the bell.",
        "Grandmother Coil sinks into her own bed and doesn't move again. Her brood scatters into the halls."),
    "lev_the_pale_shark": (
        SHARK, "The Reef Wall", (81, 74), "the Shark's Run",
        "Every small fish on the Shark's Run vanishes in the same moment. The Pale Shark comes up out of the blue, "
        "white as bone and the length of Rizzle's boat.",
        "The Pale Shark rolls over and sinks into the blue, slowly, until even her white is gone."),
    "lev_the_lure": (
        LURE, "The Glow Plains", (55, 35), "the brightest of the Glowfields",
        "A light like an Oaren's drifts toward you across the Glowfields. Behind it, the dark opens into a mouth.",
        "The light on the stalk flickers out, and the plains are only as bright as their own glowfields again."),
    "lev_the_trench_ghost": (
        GHOST, "The Lantern Trench", (28, 57), "the Ghost's Hollow",
        "The motes round the Ghost's Hollow go dark one by one. Something pale and long as the trench slides down the "
        "ledges toward you, and it doesn't make a sound.",
        "The Trench Ghost drifts down past the ledges, into the dark it came from, and the motes come back on."),
}

#: the weeklies: id -> (title, leviathan's fight, giver, faction, scouting quest it waits on, desc, accept, done)
WEEKLIES = {
    "lev_wk_grandmother_coil": (
        "Grandmother's Week", "lev_grandmother_coil", "bm_trader", "oaren", "kf_grandmother_coil",
        "That serpent ate a crate of my best deepglass on its way through the halls, and she's been eating my porters' "
        "nerve ever since. Ama'zuri found where she sleeps, and Ama'zuri also says nobody's going to kill her with "
        "fewer friends than a war party. I'll pay for a war party, because leviathan scale sells for more than pearls up "
        "top. She heals up and comes back every week, so I'll pay every week too. Go down to the Serpent's Coil and put "
        "Grandmother Coil in the ground.",
        "Take flasks, take food, and take a healer who doesn't panic. I'm not paying for funerals, I'm paying for scale.",
        "You did it, and the porters are carrying again without being bribed. Same time next week, friend? She'll be "
        "back, and so will my money."),
    "lev_wk_the_pale_shark": (
        "White in the Blue", "lev_the_pale_shark", "cw_bellkeeper", "deepcallers", "cw_the_pale_shark",
        "My brother rings his bell up in the kelp, and I ring mine here, and twice this month I've rung it for a diver "
        "who didn't come back up the wall. It's her, the Pale Shark, every time. Malia's learned her run and I've "
        "learned that she doesn't stay dead, because the old Deepcallers killed her once and she came back the next "
        "season. Fine, then we'll kill her every week. Take a proper crew down to the Shark's Run and kill the Pale "
        "Shark.",
        "When she drags somebody out into the blue, hit her hard and fast. That's the only thing that makes her let go.",
        "The bell's quiet tonight, and I like it quiet. I'll ring it once for you, which is a thing I never do for "
        "anybody alive."),
    "lev_wk_the_lure": (
        "The False Light", "lev_the_lure", "lg_deep_hunter", "oaren", "db_the_lure",
        "I hunt with my light dimmed so the deep forgets I'm here, and the Lure hunts with a light like mine turned up "
        "as bright as it'll go. It's taken eleven of my people since the winter, and it took them because they thought "
        "it was one of us calling. It grows the light back every week, the way a weed grows back. Bring every friend "
        "you trust and kill the Lure out on the Glowfields, before somebody else swims toward it.",
        "When its light breaks into little lights, they're the ones it's sending to fetch you. Put them out first.",
        "The plains are dark the right way again. I'll go out tonight with my light dimmed, and nothing will be "
        "pretending to be me."),
    "lev_wk_the_trench_ghost": (
        "Long as the Trench", "lev_the_trench_ghost", "lg_deep_hunter", "oaren", "db_the_trench_ghost",
        "Tikka thinks the Ghost guards the sealed door, and I think it guards nothing and is simply hungry. Either way "
        "it comes up the ledges every week, it takes whoever's on them, and our scouts have stopped going past the "
        "Hollow. I won't send them into the trench while it's there. Gather a war party, go down to the Ghost's Hollow "
        "and kill the Trench Ghost.",
        "Listen for the whisper getting louder. When it does, the Ghost goes for whoever is keeping you all alive.",
        "The scouts went past the Hollow this morning, and every one of them came back. That's the best thing I've "
        "heard all week."),
}

#: leviathan -> eight (name, slot, kind, type, identity, flavour); all epic at ILVL, two a kill
LOOT_ROWS = {
    COIL: [
        ("Grandmother's Patience", "main_hand", W, "staff", "nature",
         "Cut from a stalk she'd coiled round for a hundred years. It still bends toward warm water."),
        ("Fang of the Coil", "main_hand", W, "dagger", "assassin",
         "One of her front teeth. She has others."),
        ("Coilbreaker Greataxe", "main_hand", W, "axe_2h", "strength_crit",
         "Ama'zuri says the blade went into her neck and came out notched. The notch is still there."),
        ("Coilscale Battleplate", "chest", A, "plate", "tank",
         "Her scales overlap the way good plate should, and they've taken worse hits than yours."),
        ("Coil-Hide Leggings", "legs", A, "leather", "healer",
         "Soft as kelp and as tough as her. Healers who wear them say the halls feel smaller."),
        ("Kelpwoven Coil Vestments", "chest", A, "cloth", "high_healer",
         "Bellmoor's weavers used her shed skin for the lining. They wouldn't take money for it."),
        ("Shed Skin of the Coil", "back", A, None, "wildheart",
         "A whole season's shed skin, light enough to swim in and old enough to remember the bell going down."),
        ("Eye of the Old Serpent", "neck", A, None, "caster_crit",
         "Pearl-white and as big as a fist. If you look into it long enough, it looks back."),
    ],
    SHARK: [
        ("Pale Hunter's Spear", "main_hand", W, "polearm", "trailblazer",
         "The old Deepcallers' boat-spear that killed her once. They fished it out of her the second time."),
        ("Shark-Jaw Knuckles", "main_hand", W, "fist_weapon", "agility",
         "Two rows of her teeth riveted to brass. The goblins call them the dentist."),
        ("Sharkskin Bulwark", "off_hand", W, "shield", "shield_tank",
         "Pale hide stretched on a reefiron frame. Blades slide off it the way they slid off her."),
        ("Ghost-Shark Hauberk", "chest", A, "mail", "hunter",
         "Scale as white as she was. On the wall it's very hard to see the wearer against the blue."),
        ("Ampullae Circlet", "head", A, "mail", "mail_caster",
         "Set with the little pores she felt you through. The wearer feels the water move before anything comes."),
        ("Pale Fin Mantle", "shoulder", A, "cloth", "frost",
         "Two fin-tips of a shark the length of a boat, and they're still cold."),
        ("Wallrunner Treads", "feet", A, "leather", "bear",
         "Made for the switchbacks on the wall, so you can stand on a ledge and not be knocked off it."),
        ("Shark's-Tooth Choker", "neck", A, None, "rogue_crit",
         "Three teeth on a sealskin cord. Malia wears the fourth."),
    ],
    LURE: [
        ("The Lure's Own Light", "off_hand", W, "tome", "arcane_crit",
         "The lamp off her stalk, bound in black coral. It still glows like an Oaren saying hello."),
        ("Deeplight Wand", "ranged", W, "wand", "arcane",
         "A filament from the lure's edge, sealed in deepglass. It points at whatever is hiding."),
        ("Abyssal Crossbow", "ranged", W, "crossbow", "deadeye",
         "Strung with her jaw sinew. It has never once missed a light in the dark."),
        ("Lanternfish Aegis", "off_hand", W, "shield", "mender",
         "A shield of her lit scales. Allies standing behind it glow a little warmer."),
        ("Anglerhide Jerkin", "chest", A, "leather", "skirmisher",
         "Black hide that drinks light. In the Abyss the wearer is a shadow among shadows."),
        ("Gulf-Jaw Greaves", "legs", A, "plate", "plate_healer",
         "Hinged like her jaw, so they open wide and close tight."),
        ("Bait-Line Cord", "waist", A, "mail", "tide_healer",
         "The stalk she dangled her light from, braided into a belt that never tangles."),
        ("Lure-Lit Signet", "ring", A, None, "haste_caster",
         "A tiny lit pearl from her throat. It flickers faster when there's danger."),
    ],
    GHOST: [
        ("Ghostbone Greatsword", "main_hand", W, "sword_2h", "vanguard",
         "A spar of her pale bone, ground to an edge. It's lighter than it looks, which is unsettling."),
        ("Ghost-Light Glaives", "ranged", W, "thrown", "sharpshooter",
         "Thin bone blades that whistle in water. She never made a sound, and these are louder than she was."),
        ("Translucent Shroud", "chest", A, "cloth", "shadow",
         "You can see through it, mostly. What you can't see through moves."),
        ("Trench-Ghost Visage", "head", A, "plate", "crusader",
         "A helm cut from the front of her skull. The eye-holes were her eye-holes."),
        ("Hollowed Grips", "hands", A, "leather", "rogue_crit",
         "Cold, always, as cold as the bottom of the trench. Your hands get used to it."),
        ("Trench Warden's Gauntlets", "hands", A, "mail", "earthen",
         "Lastglow's wardens made them from her fin-bones, and they gave them away because nobody would wear them."),
        ("Cold-Water Cloak", "back", A, None, "tank_any",
         "A sheet of her torn-sail fin. Water runs off it, and so do most other things."),
        ("Pale Lamp Band", "ring", A, None, "strength_hit",
         "A ring of her bone round a speck of Oaren light that she swallowed and never put out."),
    ],
}


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def build_loot(bad):
    import build_crafted_gear as C
    import build_faction_rewards as BFR
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    from tools.build_return_voyage_content import kit_slug
    C.PICKER = Picker()
    out, names = {}, set()
    for lev, rows in LOOT_ROWS.items():
        if len(rows) != 8:
            bad.append(f"{lev}: eight pieces, not {len(rows)}")
        built = []
        for (name, slot, kind, typ, ident, flavour) in rows:
            if name in names:
                bad.append(f"{name}: twice")
            names.add(name)
            iid = "lev_" + kit_slug(name)
            d, b = BFR.author_unique(iid, name, slot, kind, typ, ident, ILVL, "epic", flavour, 0)
            bad += [f"{lev}: {x}" for x in b]
            for k in ("price", "faction"):
                d.pop(k, None)
            d["item_id"] = iid
            d["flavor_text"] = flavour
            d["sell_price"] = max(d.get("sell_price", 0), ILVL * 80)
            unclash(d)
            fit_to_curve(d)
            built.append(d)
        out[lev] = built
    return out


def main():
    bad = []
    loot = build_loot(bad)
    if bad:
        print("FAILED:\n  - " + "\n  - ".join(bad))
        return 1

    cr = load(CREATURES)
    for lev, t in TUNE.items():
        c = cr["creatures"][lev]
        c["quest_only"] = True
        c["raid_boss"] = True
        c["tune"] = dict(t)
    save(CREATURES, cr)

    fj = load(FIGHTS)
    for fid, (lev, zone, at, where, intro, won) in LAIRS.items():
        fj["fights"][fid] = {"zone": zone, "at": list(at), "radius": 3, "level": 60, "waves": [[lev]],
                             "intro": intro, "between": [], "won": won, "objective": fid, "where": where,
                             "scales": False}
    save(FIGHTS, fj)

    quests = []
    for qid, (title, fid, giver, faction, after, desc, acc, done) in WEEKLIES.items():
        lev, zone = LAIRS[fid][0], LAIRS[fid][1]
        from world.zone_keys import zone_key
        quests.append({
            "quest_id": qid, "title": title, "giver_npc_id": giver, "turn_in_npc_id": giver,
            "zone": zone_key(zone), "level_min": 60, "level_max": 60, "description": desc,
            "objectives": [{"type": "fight", "target": fid, "count": 1, "label": f"Kill {lev} at {LAIRS[fid][3]}"}],
            "accept_text": acc, "turn_in_text": done, "requires_quests": [after], "repeatable": True,
            "reward_gold": 30 * G, "reward_exp": 0, "elite": True,
            "faction_daily": {"faction": faction, "giver": giver, "kind": "leviathan", "weekly": True}})
    save(QUESTS, {"_about": "The leviathans' weekly hunts (tools/build_leviathan_raids.py).", "quests": quests})

    fac = load(FACTIONS)
    for qid, (_t, _f, _g, faction, *_r) in WEEKLIES.items():
        f = fac["factions"][faction] if "factions" in fac else fac[faction]
        f.setdefault("quest_rep", {}).setdefault("capstones", {})[qid] = 250
    save(FACTIONS, fac)

    save(LOOT, dict({"_notes": "The leviathans, raid level (tools/build_leviathan_raids.py): two of eight a kill, every "
                               "piece epic at item level 75."}, **loot))
    # the armour line (fit_to_curve sets the stats; the curve pass sets armour the way every other item's is)
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT,
                   env={**os.environ, "PYTHONPATH": str(ROOT)}, stdout=subprocess.DEVNULL)
    print(f"{len(LAIRS)} lairs, {len(quests)} weeklies, {sum(len(v) for v in loot.values())} items at {ILVL}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
