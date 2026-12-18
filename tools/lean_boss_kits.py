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


#: boss -> its own extra moves (Kyle, 17 Dec 2026, on the audit: "Yes, richer kits"). (name, shape, school): shape "area"
#: an area hit, "dot" a lingering hurt nobody has to cure (no new answer in a dungeon whose answers are all taken),
#: "late" a desperation move under 35%. Amounts scale off the boss's basic attack, and stay small (the first cut, at
#: 0.6/0.2/0.15 of it, took Keeper Saldrun's careless normal from 11/12 to 2/12): they colour a fight, the script runs it.
EXTRA = {
    # the Marrow Shaft
    "Tunnelmaster Krrik": [("Tailings Slide", "area", "physical"), ("Bore-Grit", "dot", "physical"),
                           ("Dig Deeper", "late", "physical")],
    "The Grindstone": [("Chaff Burst", "area", "physical"), ("Ground Fine", "dot", "physical"),
                       ("The Wheel Spins Faster", "late", "physical")],
    "Brood Matron Ssiv": [("Ichor Spray", "area", "nature"), ("Mother's Venom", "dot", "nature"),
                          ("Matron's Fury", "late", "nature")],
    "Warden-Captain Orrin Vale, Broodbound": [("Sweep of the Halberd", "area", "physical"),
                                               ("Brood-Rot", "dot", "nature"), ("Last of the Watch", "late", "physical")],
    "The Marrowmaw": [("Marrow Spray", "area", "nature"), ("Crushing Gullet", "dot", "physical"),
                      ("Bottomless Hunger", "late", "physical")],
    # the Thunderwell
    "Press-Captain Orrel Dask": [("Press-Gang Rush", "area", "physical"), ("Rope Burn", "dot", "physical"),
                                 ("No Deserters", "late", "physical")],
    "The Bottled Tempest": [("Bottle-Burst", "area", "nature"), ("Ozone Sting", "dot", "nature"),
                            ("The Cork Gives", "late", "nature")],
    "Chief Artificer Maren Coyle": [("Arc Fault", "area", "nature"), ("Galvanic Burn", "dot", "fire"),
                                    ("Full Voltage", "late", "nature")],
    "Stormwright Ilsabeth Quist": [("Chain of Storms", "area", "nature"), ("Storm-Deafened", "dot", "nature"),
                                   ("Eye of the Storm", "late", "nature")],
    "The Thunderwell's Heart": [("Wellspring Arc", "area", "nature"), ("Burning Static", "dot", "nature"),
                                ("The Well Brims", "late", "nature")],
    # Vorgrun Hall: the Upper Hall
    "Hallwarden Bjarnok": [("Shieldwall Shove", "area", "physical"), ("Hallwarden's Rime", "dot", "frost"),
                           ("None Pass", "late", "physical")],
    "The Tomb-Choir": [("Choir of the Barrow", "area", "shadow"), ("Echo in the Bones", "dot", "shadow"),
                       ("Final Chorus", "late", "shadow")],
    "Keeper Saldrun": [("Sparks Off the Anvil", "area", "fire"), ("Cold Iron Burn", "dot", "frost"),
                       ("Strike While It's Hot", "late", "physical")],
    "Queen Asvra the Frostcrowned": [("Court of Rime", "area", "frost"), ("Cold Majesty", "dot", "frost"),
                                     ("The Queen Commands", "late", "frost")],
    # Vorgrun Hall: the Frozen Deep
    "Skaldi the Unthawed": [("Verse of Ice", "area", "frost"), ("Song in the Marrow", "dot", "frost"),
                            ("Last Stanza", "late", "frost")],
    "Fenrok": [("Double Snarl", "area", "physical"), ("Twin Bites", "dot", "physical"), ("Both Heads Rage", "late", "physical")],
    "The Shiver-Wyrm": [("Tail Through the Ice", "area", "physical"), ("Under-Ice Cold", "dot", "frost"),
                        ("Wyrm Wakes Fully", "late", "frost")],
    "Ulvgrim the First Thrall": [("Thrall's Sweep", "area", "physical"), ("Winter in the Blood", "dot", "frost"),
                                 ("First and Last", "late", "physical")],
    "Hrimthal, the Bound Winter": [("Glacier Calves", "area", "frost"), ("Glacial Grip", "dot", "frost"),
                                   ("Winter Unbound", "late", "frost")],
    # the Admiralty Yards: the Slipways
    "Yard Bosun Harrow Quaile": [("Clear the Deck", "area", "physical"), ("Bosun's Knot", "dot", "physical"),
                                 ("No Shore Leave", "late", "physical")],
    "The Riveting Engine": [("Rivet Hail", "area", "physical"), ("Hot Rivets", "dot", "fire"),
                            ("Redline", "late", "fire")],
    "Master Loftsman Severin Ash": [("Chalk Line", "area", "arcane"), ("Measured Cut", "dot", "physical"),
                                    ("Final Draft", "late", "arcane")],
    "Commodore Ilona Sarth": [("Ladle Tide", "area", "fire"), ("Commodore's Brand", "dot", "fire"),
                              ("Every Furnace Lit", "late", "fire")],
    # the Admiralty Yards: the Flagship
    "Gantry-Captain Sefton Morrow": [("Boom Swing", "area", "physical"), ("Cable Burn", "dot", "physical"),
                                     ("Hold the Gantry", "late", "physical")],
    "Battery-Master Ysolde Vantry": [("Canister Shot", "area", "fire"), ("Touch-Hole Flash", "dot", "fire"),
                                     ("Every Gun Primed", "late", "fire")],
    "Ensign Commander Vellan Shrike": [("Lancer Sweep", "area", "physical"), ("Academy Cut", "dot", "physical"),
                                       ("Graduated With Honours", "late", "physical")],
    "The Anchor Heart": [("Pull of the Deep Yard", "area", "nature"), ("Barnacled Grip", "dot", "physical"),
                         ("All Anchors Drop", "late", "nature")],
    "Rear Admiral Corvina Sallow": [("Rake the Deck", "area", "fire"), ("Oak Shrapnel", "dot", "physical"),
                                    ("Never Strike the Colours", "late", "physical")],
}


def _extra(boss, base):
    """The extra moves for a boss, sized off its basic attack's amount."""
    out = []
    for name, shape, school in EXTRA.get(boss, ()):
        if shape == "area":
            out.append(dict(name=name, kind="damage", amount=int(base * 0.35), cooldown=6, mana_cost=0, school=school,
                            is_aoe=True))
        elif shape == "dot":
            out.append(dict(name=name, kind="dot", amount=int(base * 0.12), cooldown=6, mana_cost=0, school=school,
                            duration=3))
        else:
            out.append(dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                            self_only=True, hp_below=0.35, stat_mods={"attack_power": int(base * 0.1)}))
    return out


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
        mine = {n for n, _, _ in EXTRA.get(boss, ())}
        try:
            want = lean(_named(boss, [a for a in kit if a.get("name") not in mine]), keep2)
        except KeyError as e:
            bad.append(f"{boss}: no ability named {e}")
            continue
        want = want + _extra(boss, int(want[0].get("amount", 0)))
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
