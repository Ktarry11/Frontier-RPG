#!/usr/bin/env python3
"""The Caelora route's heroic-only bosses (17 Dec 2026): one a wing, six in all. Idempotent.

    PYTHONPATH=. python3 tools/build_route_heroic_bosses.py [--dry]

Kyle, 17 Dec 2026: "Generally heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and
old bosses have stronger + new mechanics." Each wing's map lists its heroic-only boss in SPEC["heroic_bosses"] (in a
room that had none), and world/zone_manager.heroic_boss_positions adds it to the boss list only on a heroic run. The
fights are in combat/encounters/caelora_route.py. Each asks for two things no normal boss in its wing asks for.

  Elder Skrrath, Half-Moulted (30)    the Marrow Shaft, the Shed Hall      a row to brace, and spells to hold
  Railmaster Odo Pryce (34)            the Thunderwell, the Charging Rail   a wall to wait out, and a tank stack (magic)
  The Coldhearth (37)                 Vorgrun's Upper Hall, the Long Hall  a wall to wait out, and a race
  The Titan's Breath (39)             Vorgrun's Frozen Deep, the Throat    reflect, and a stack on someone (magic)
  Shipwright Dorcas Fenn (45)         the Admiralty's Slipways, West Slip  a grab to burst free, and a cast to interrupt
  Master-at-Arms Brannoc Teale (47)   the Admiralty's Flagship, the Waist  marines on the healer (taunt), and a wall

Each is a lean kit (a basic attack and one heavier hit; Teale's marines besides), four items of loot (ONE a kill,
item level = level + 3, not the final boss so no epics), Atlas lore, a weight-0 row in its dungeon's encounter table,
and a sprite: its own named art when it lands (the prompt is claude/route_heroic_bosses_art_prompt.md in the project),
a stand-in until then. The four route builders call this at the end, after lean_boss_kits, so a rerun of a builder (which
rewrites its dungeon's encounter rows) puts these back.
"""
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import build_gilded_canopy_content as GCC  # noqa: E402
from tools.build_return_voyage_content import CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, loot_audit, dmg  # noqa: E402
from tools.build_white_expanse_content import build_loot  # noqa: E402

LORE = ROOT / "data/atlas/lore.json"
LOOT = ROOT / "data/loot/caelora_route_heroic_loot.json"

#: name -> (template, lo, hi, multiplier, meant art, stand-in, kit shape, school, [basic attack], dungeon, map module)
ROSTER = {
    "Elder Skrrath, Half-Moulted": ("beast_large", 30, 30, 2.5, "ms_boss_skrrath", "cs_boss_root_gnawer", "boss",
                                    "physical", ["Old Chitin Rake"], "The Marrow Shaft", "handbuilt_marrow_shaft"),
    "Railmaster Odo Pryce": ("humanoid_warrior", 34, 34, 2.5, "tw_boss_pryce", "tf_survey_engineer", "boss", "nature",
                            ["Coupling Spanner"], "The Thunderwell", "handbuilt_thunderwell"),
    "The Coldhearth": ("elemental_caster", 37, 37, 2.5, "vh_boss_coldhearth", "tf_cold_store_wisp", "boss", "frost",
                       ["Cold Flame"], "Vorgrun Hall: The Upper Hall", "handbuilt_vorgrun_upper"),
    "The Titan's Breath": ("elemental_caster", 39, 39, 2.5, "vh_boss_titans_breath", "sf_breath_wraith", "boss",
                           "frost", ["Freezing Gust"], "Vorgrun Hall: The Frozen Deep", "handbuilt_vorgrun_deep"),
    "Shipwright Dorcas Fenn": ("humanoid_warrior", 45, 45, 2.5, "ay_boss_fenn", "st_venture_foreman", "boss",
                               "physical", ["Adze Cut"], "The Admiralty Yards: The Slipways",
                               "handbuilt_admiralty_slipways"),
    "Master-at-Arms Brannoc Teale": ("humanoid_warrior", 47, 47, 2.5, "ay_boss_teale", "human_marine", "boss",
                                     "physical", ["Boarding Cutlass"], "The Admiralty Yards: The Flagship",
                                     "handbuilt_admiralty_flagship"),
}
HEAVY = {"Elder Skrrath, Half-Moulted": "Half-Shed Slam", "Railmaster Odo Pryce": "Rail Spike",
         "The Coldhearth": "Gout of Blue Fire", "The Titan's Breath": "Whiteout",
         "Shipwright Dorcas Fenn": "Drive the Treenail", "Master-at-Arms Brannoc Teale": "Pommel to the Jaw"}


def sprite(name):
    meant, standin = ROSTER[name][4], ROSTER[name][5]
    return meant if (ROOT / "assets/creatures" / f"{meant}.png").exists() else standin


def kit(name):
    """Lean, like every route boss (tools/lean_boss_kits.py): the script makes the fight."""
    b = GCC.B(ROSTER[name][2])
    s = ROSTER[name][7]
    k = [dmg(ROSTER[name][8][0], int(b * 1.25), school=s), dmg(HEAVY[name], int(b * 1.6), cooldown=4, school=s)]
    if name == "Master-at-Arms Brannoc Teale":
        # the fixate mechanic in his script reads this summon (an "adds"/"fixate" mechanic needs the kit's own)
        k.append({"name": "Muster the Watch", "kind": "summon", "amount": 0, "cooldown": 6, "mana_cost": 0,
                  "summon": {"name": "Rootcutter Marine", "template": "humanoid_warrior", "kit": "rootcutter_marine",
                             "count": 1, "level_offset": -1, "max_alive": 2, "max_casts": 3}})
    return k


#: boss -> four (name, slot, suffix, (a|w, type) or None, template)
POOLS = {
    "Elder Skrrath, Half-Moulted": [
        ("Shed Shell Buckler", "off_hand", "of the Defender", ("w", "shield"), "str_physical"),
        ("Moult-Soft Leggings", "legs", "of the Tiger", ("a", "leather"), "agi_physical"),
        ("Marrow-Fed Mantle", "shoulder", "of the Prophet", ("a", "cloth"), "spi_healer"),
        ("Husk-Plated Coif", "head", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Railmaster Odo Pryce": [
        ("Railmaster's Coupling Hammer", "two_hand", "of the Champion", ("w", "mace_2h"), "str_physical"),
        ("Insulated Rail Gloves", "hands", "of the Owl", ("a", "leather"), "agi_int_hybrid"),
        ("Charged Crystal Wand", "ranged", "of the Sorcerer", ("w", "wand"), "int_caster"),
        ("Pryce's Rail Ledger", "off_hand", "of the Physician", ("w", "tome"), "spi_healer")],
    "The Coldhearth": [
        ("Banked-Ember Staff", "two_hand", "of the Prophet", ("w", "staff"), "spi_healer"),
        ("Cold Hearth Pendant", "neck", "of the Invoker", None, "int_caster"),
        ("Ash-Grey Bracers", "wrist", "of the Defender", ("a", "plate"), "str_physical"),
        ("Soot-Black Jerkin", "chest", "of the Monkey", ("a", "leather"), "agi_physical")],
    "The Titan's Breath": [
        ("Whiteout Cloak", "back", "of the Owl", None, "agi_int_hybrid"),
        ("Rime-Glazed Greaves", "legs", "of the Champion", ("a", "plate"), "str_physical"),
        ("Breath-Frozen Robe", "chest", "of the Restorer", ("a", "cloth"), "spi_healer"),
        ("Deep Throat Gauntlets", "hands", "of the Eagle", ("a", "mail"), "str_int_hybrid")],
    "Shipwright Dorcas Fenn": [
        ("Shipwright's Adze", "main_hand", "of the Tiger", ("w", "axe_1h"), "agi_physical"),
        ("Keel-Line Girdle", "waist", "of the Eagle", ("a", "mail"), "str_int_hybrid"),
        ("Pitch-Stained Apron", "chest", "of the Sorcerer", ("a", "cloth"), "int_caster"),
        ("Frame-Lifter's Spaulders", "shoulder", "of the Defender", ("a", "plate"), "str_physical")],
    "Master-at-Arms Brannoc Teale": [
        ("Teale's Boarding Cutlass", "main_hand", "of the Hunt", ("w", "sword_1h"), "agi_physical"),
        ("Muster-Roll Ring", "ring", "of the Physician", None, "spi_healer"),
        ("Watch-Captain's Hauberk", "chest", "of the Defender", ("a", "mail"), "str_physical"),
        ("Waist-Deck Cord", "waist", "of the Invoker", ("a", "cloth"), "int_caster")],
}

LORE_TEXT = {
    "Elder Skrrath, Half-Moulted": "Skrrath is the oldest Gnawer in the warren, and on a heroic run it's caught "
                                   "halfway out of its last shell in the Shed Hall, raw and starving. It throws the "
                                   "old shell off a piece at a time, and the pieces come down across a whole row of "
                                   "the party. While the new shell sets it's as hard as glass, and spells glance off "
                                   "it and come straight back at whoever cast them.",
    "Railmaster Odo Pryce": "Odo Pryce runs the charging rail for the Ascendancy, and on a heroic run he's standing on "
                           "it when the party comes through. He locks the couplings and the whole rail takes the "
                           "blows for him for a while, so there's no sense spending your best on him until they open. "
                           "His spanner leaves the charge in whoever's holding him, and it builds until someone "
                           "dispels it.",
    "The Coldhearth": "The great fire in Vorgrun's long hall kept the Kharad warm for a thousand years, and when the "
                      "titan's breath came up through the floor it didn't go out. It turned blue and cold and got "
                      "up. On a heroic run it's burning in the middle of the hall, and now and then it banks itself "
                      "down so low that blows pass straight through it. It's burning down all the while, and when it gutters it takes the "
                      "hall with it, so don't let the fight run long.",
    "The Titan's Breath": "Every breath Hrimthal lets out comes up the Throat, and on a heroic run one of them has "
                          "stayed there. It's thick enough to turn spells straight back on whoever cast them, and "
                          "when its mirror of rime goes up the casters should hold off. The cold settles into "
                          "someone and deepens, and only a dispel thaws it.",
    "Shipwright Dorcas Fenn": "Dorcas Fenn is laying the keel of the newest hull on the west slip, and on a heroic "
                              "run she's not letting anyone near it. She drops a frame on whoever she can reach and "
                              "leaves them pinned under it until the party hurts her enough to make her let go. "
                              "When she calls to launch the hull the whole slip comes down the ways, and somebody "
                              "had better stop her before she finishes the call.",
    "Master-at-Arms Brannoc Teale": "Brannoc Teale drills the flagship's marines in her open waist, and on a heroic "
                                    "run he's mustered the watch. His marines go straight for whoever's keeping the "
                                    "party alive, and they won't leave off until someone pulls them away. When he "
                                    "calls them to close ranks round him, every blow glances off the shields until "
                                    "they part again.",
}


def _dungeon_row(enc, dungeon):
    found = []

    def walk(node, key=None):
        if isinstance(node, dict):
            if (node.get("name") or key) == dungeon and isinstance(node.get("creatures"), dict):
                found.append(node)
            for k, v in node.items():
                walk(v, k)
    walk(enc)
    return found


RULES_START = "    # CAELORA ROUTE HEROIC BOSSES (generated by tools/build_route_heroic_bosses.py; do not edit by hand)\n"
RULES_END = "    # END CAELORA ROUTE HEROIC BOSSES\n"


def write_sprite_rules():
    from tools import build_admiralty_yards_content as AY
    path = ROOT / "creature_sprites.py"
    s = path.read_text(encoding="utf-8")
    block = RULES_START + "".join(f'    (r"^{re.escape(n.lower())}$", "{sprite(n)}"),\n' for n in ROSTER) + RULES_END
    if RULES_START in s:
        a, b = s.index(RULES_START), s.index(RULES_END) + len(RULES_END)
        s = s[:a] + block + s[b:]
    else:
        assert AY.RULES_START in s
        s = s.replace(AY.RULES_START, block + AY.RULES_START, 1)
    path.write_text(s, encoding="utf-8")


def check(loot):
    import importlib
    bad = []
    if set(POOLS) != set(ROSTER) or set(LORE_TEXT) != set(ROSTER) or set(HEAVY) != set(ROSTER):
        bad.append("pools, lore, heavies and the roster differ")
    for name, r in ROSTER.items():
        M = importlib.import_module(f"tools.{r[10]}")
        z, _ = M.build()
        if [n for (_x, _y, n) in z.heroic_boss_positions] != [name]:
            bad.append(f"{r[9]}'s map lists heroic bosses {[n for (_x, _y, n) in z.heroic_boss_positions]}, not {name}")
        if name in {n for (_x, _y, n) in z.boss_positions}:
            bad.append(f"{name} is in {r[9]}'s normal boss list")
    from combat.encounters import _load, BOSSES as SCRIPTED
    _load()
    bad += [f"{n} has no encounter script" for n in ROSTER if n not in SCRIPTED]
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name, r in ROSTER.items():
        prior = existing.get(name)
        if prior and list(prior.get("level_range") or [])[:2] != [r[1], r[2]]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{sprite(name)}.png").exists():
            bad.append(f"{name}'s sprite {sprite(name)} is not on disk")
    from entities.monster import Monster
    for name, r in ROSTER.items():
        try:
            Monster(name, r[0], r[2])
        except Exception as e:                       # noqa: BLE001
            bad.append(f"{name} doesn't spawn: {type(e).__name__}: {e}"[:200])
    names = [i["name"] for v in loot.values() for i in v]
    bad += [f"duplicate item name {n}" for n, c in Counter(names).items() if c > 1]
    from tools.build_tempest_quests import voice_problems
    for k, t in LORE_TEXT.items():
        bad += [f"lore {k}: {p}" for p in voice_problems(t)]
    import creature_sprites as CS
    importlib.reload(CS)
    for name, r in ROSTER.items():
        if CS.sprite_for(name, r[0]) != sprite(name):
            bad.append(f"creature_sprites.py draws {name} as {CS.sprite_for(name, r[0])}, not {sprite(name)}")
    return bad


def main():
    write_sprite_rules()
    roster = {n: r[:9] for n, r in ROSTER.items()}
    loot, rows = build_loot(POOLS, roster, 3, "crh_")
    bad = check(loot) + loot_audit(rows)
    if "--dry" in sys.argv or bad:
        print("\n".join(bad) if bad else f"dry run clean: {len(ROSTER)} heroic-only bosses")
        return 1 if bad else 0
    creatures = {n: {"template": r[0], "level_range": [r[1], r[2]], "is_boss": True, "ability_kit": kit_slug(n),
                     "boss_multiplier": r[3], "heroic_only": True} for n, r in ROSTER.items()}
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): kit(n) for n in ROSTER}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for name, r in ROSTER.items():
        rows_ = _dungeon_row(enc, r[9])
        if len(rows_) != 1:
            print(f"{r[9]}: {len(rows_)} encounter rows")
            return 1
        rows_[0]["creatures"][name] = 0           # a boss: never rolled as trash
    GCC._write(ENCOUNTERS, enc, raw)
    from tools.atlas_lore import write_lore      # into "dungeons"/"bosses", where the Atlas reads it
    write_lore(LORE_TEXT)
    out = {"_notes": ("Boss loot for the Caelora route's six heroic-only bosses, one a wing. ONE item per kill from "
                      "the boss's four; item_level = boss level + 3. Hand-authored in "
                      "tools/build_route_heroic_bosses.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/whole_number_gear.py")], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, stdout=subprocess.DEVNULL)
    print(f"{len(ROSTER)} heroic-only bosses; {sum(len(v) for v in loot.values())} items")
    return 0


if __name__ == "__main__":
    sys.exit(main())
