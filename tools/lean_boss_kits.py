#!/usr/bin/env python3
"""Lean kits for the Caelora route's dungeon bosses (17 Dec 2026). Idempotent.

    PYTHONPATH=. python3 tools/lean_boss_kits.py [--check]

Kyle, 17 Dec 2026: "Currently Dungeons are 'themes' which feels like every boss is the same." Every boss these wings'
builders made carries the generic boss kit (tools/build_gilded_canopy_content.kit, the "boss" shape): the same heavy hit,
area hit, stun, lingering damage and last stand, plus its own extras, often with the same ability twice. So each boss
here keeps its basic attack, its own heavier hit, and the summon its encounter script hangs adds on, and nothing else:
the script (combat/encounters/caelora_route.py) makes the fight.

The builders that wrote these kits (build_rootdark_content / build_stormbelt_content / build_stonefallen_content /
build_admiralty_yards_content) call this at the end, so a rerun of a builder can't put the old kits back.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KITS = ROOT / "data/creatures/ability_kits.json"
CREATURES = ROOT / "data/creatures/creatures.json"

#: boss -> the ability names it keeps after its basic attack (the first ability, always kept): its heavier hit, and any
#: summon its script needs (an "adds" or "fixate" mechanic reads the kit's own adds)
LEAN = {
    # the Marrow Shaft (26-30)
    "Tunnelmaster Krrik": ["Drive the Borers"],
    "The Grindstone": ["Grind"],
    "Brood Matron Ssiv": ["Hatch"],
    "Warden-Captain Orrin Vale, Broodbound": ["Hold the Line"],
    "The Marrowmaw": ["Swallow Whole"],
    # the Thunderwell (30-34)
    "Press-Captain Orrel Dask": ["Shackled", "Gang, to Me"],
    "The Bottled Tempest": ["Static Cling"],
    "Chief Artificer Maren Coyle": ["Overload", "Constructs, Forward"],
    "Stormwright Ilsabeth Quist": ["Called Bolt"],
    "The Thunderwell's Heart": ["Struck Senseless"],
    # Vorgrun Hall: the Upper Hall (35-37)
    "Hallwarden Bjarnok": ["Stamp the Floor"],
    "The Tomb-Choir": ["The Wrong Song"],
    "Keeper Saldrun": ["Chained to the Anvil"],
    "Queen Asvra the Frostcrowned": ["Crown of Shards"],
    # Vorgrun Hall: the Frozen Deep (37-39)
    "Skaldi the Unthawed": ["Sing the Chains"],
    "Fenrok": ["Howl"],
    "The Shiver-Wyrm": ["Frost Breath"],
    "Ulvgrim the First Thrall": ["Break the Floor", "Knights of the Winter"],
    "Hrimthal, the Bound Winter": ["The Bound Winter"],
    # the Admiralty Yards: the Slipways (43-45)
    "Yard Bosun Harrow Quaile": ["Whip Crack", "Back to Work"],
    "The Riveting Engine": ["Hammer Down"],
    "Master Loftsman Severin Ash": ["Taking Your Measure", "Draw Up a Construct"],
    "Commodore Ilona Sarth": ["Pour the Plate"],
    # the Admiralty Yards: the Flagship (45-47)
    "Gantry-Captain Sefton Morrow": ["Kicked Off the Gantry", "Marines, to the Cradle"],
    "Battery-Master Ysolde Vantry": ["Broadside"],
    "Ensign Commander Vellan Shrike": ["Marked for the Lancers"],
    "The Anchor Heart": ["The Pull of Every Anchor", "Throw Off Shards"],
    "Rear Admiral Corvina Sallow": ["Signal the Broadside"],
}

#: boss -> (kept heavy's old name, its new name). The heavier hit keeps swinging on its own cooldown; its old name went to
#: the script's signature mechanic, and a mechanic that shares a kit ability's name silences that ability (the script
#: owns it), which left these bosses with a basic attack alone on normal (measured 17 Dec 2026).
RENAME = {
    "The Marrowmaw": ("Swallow Whole", "Grinding Jaws"),
    "Press-Captain Orrel Dask": ("Shackled", "Belaying Pin"),
    "The Bottled Tempest": ("Static Cling", "Arc Lash"),
    "The Thunderwell's Heart": ("Struck Senseless", "Pulse of the Well"),
    "Hallwarden Bjarnok": ("Stamp the Floor", "Gatebreaker Swing"),
    "The Tomb-Choir": ("The Wrong Song", "Grave Chorus"),
    "Keeper Saldrun": ("Chained to the Anvil", "Forge Hammer"),
    "Queen Asvra the Frostcrowned": ("Crown of Shards", "Frostcrowned Strike"),
    "The Shiver-Wyrm": ("Frost Breath", "Rime Fang"),
    "Hrimthal, the Bound Winter": ("The Bound Winter", "Weight of Winter"),
    "Yard Bosun Harrow Quaile": ("Whip Crack", "Knotted Rope"),
    "The Riveting Engine": ("Hammer Down", "Rivet Burst"),
    "Master Loftsman Severin Ash": ("Taking Your Measure", "Loftsman's Rule"),
    "Commodore Ilona Sarth": ("Pour the Plate", "Molten Ladle"),
    "Gantry-Captain Sefton Morrow": ("Kicked Off the Gantry", "Gantry Hook"),
    "Battery-Master Ysolde Vantry": ("Broadside", "Swivel Gun"),
    "Ensign Commander Vellan Shrike": ("Marked for the Lancers", "Academy Lunge"),
    "Rear Admiral Corvina Sallow": ("Signal the Broadside", "Admiral's Cutlass"),
}

#: boss -> max_casts for its kit summon. A guard boss whose adds respawn after they die punishes the party that kills
#: them: a careless party leaves two standing and never sees the third (measured 17 Dec 2026, Severin Ash).
SUMMON_CASTS = {"Master Loftsman Severin Ash": 2, "Chief Artificer Maren Coyle": 2}


def _named(boss, kit):
    """The kit with this boss's heavy renamed (a copy; the entries themselves are copied where renamed)."""
    old, new = RENAME.get(boss, (None, None))
    out = [dict(a, name=new) if old and a.get("name") == old else a for a in kit]
    if boss in SUMMON_CASTS:
        out = [dict(a, summon=dict(a["summon"], max_casts=SUMMON_CASTS[boss])) if a.get("kind") == "summon" else a
               for a in out]
    return out


def lean(kit, keep):
    """The basic attack, then the first plain-damage entry of each kept name (a summon entry for a summon name)."""
    out = [kit[0]]
    for name in keep:
        cands = [a for a in kit[1:] if a.get("name") == name]
        if not cands:
            raise KeyError(name)
        summon = [a for a in cands if a.get("kind") == "summon"]
        hit = [a for a in cands if a.get("kind", "damage") == "damage" and not a.get("hp_below") and not a.get("is_aoe")]
        pick = summon[0] if summon else (hit[0] if hit else cands[0])
        if pick not in out:
            out.append(pick)
    return out


def main():
    check = "--check" in sys.argv
    raw = KITS.read_text(encoding="utf-8")
    data = json.loads(raw)
    cre = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    bad, changed = [], 0
    for boss, keep in LEAN.items():
        kid = (cre.get(boss) or {}).get("ability_kit")
        if not kid or kid not in data["kits"]:
            bad.append(f"{boss}: no kit")
            continue
        kit = data["kits"][kid]
        old, new = RENAME.get(boss, (None, None))
        keep2 = [new if k == old else k for k in keep]
        try:
            want = lean(_named(boss, kit), keep2)
        except KeyError as e:
            bad.append(f"{boss}: no ability named {e}")
            continue
        if want != kit:
            changed += 1
            data["kits"][kid] = want
    if bad:
        print("\n".join(bad))
        return 1
    if check:
        print(f"{changed} kit(s) would change")
        return 1 if changed else 0
    if changed:
        KITS.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"lean boss kits: {changed} rewritten, {len(LEAN) - changed} already lean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
