#!/usr/bin/env python3
"""Narache's creatures (Mulgore Act 3, docs/mulgore_act3_plan.md): definitions, kits, encounter table and tuning.

    PYTHONPATH=. python3 tools/build_narache_creatures.py

Writes into data/creatures/creatures.json, ability_kits.json and encounters.json (idempotent: it replaces its own
entries every run). The same hand-crafted rule as the Quillboar Ground (tools/build_mulgore_creatures.py): each
creature has its own kit and its own TUNE, fitted with tools/sim_mulgore.py --act3 and tools/tune_mulgore.py --act3.

THE ECLIPSE'S OWN (Kyle, 5 Dec 2026). Not the Burning Legion, and nobody on Azeroth has a name for them: torturers made
out of what died here. Kyle's art is MN6 to MN8 (docs/mulgore_act3_art_prompts.md).

REUSE FIRST (Kyle, 5 Dec 2026: "lets try to reuse demons and props when possible. we dont want to flood everything
right"). The open mesa, the March and the Southern Shelf are mostly the Quillboar Ground's own creatures, which walk on
up the road (their kits and tunes are theirs, in tools/build_mulgore_creatures.py). The new demons hold their own
places: the pit-born in the pits, the Hookwrights and the Choir in the Orchard, the Penitents in the camp, the Stitched
round Ottavin's ledge. Nothing more gets drawn for Act 3.

THE RIFT CHOICE CHANGES THE PITS (docs/mulgore_act3_plan.md, Use It or Seal It; Kyle: "lets add different effects for
use/seal rift" and "pits rares not showing is punishment"). The Never-Finished is the pits' rare while they're open
(gone_after_quest mq3_seal_it); sealing them brings the Pit-Warden instead (needs_quest mq3_seal_it), and the pit-born
come up far less often (after_quest_weights). world/creature_manager.get_encounter_table reads all three.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from build_mulgore_creatures import A, enrage, summon  # noqa: E402

ZONE = "Narache"
SEAL, USE = "mq3_seal_it", "mq3_use_it"


def hook(name, amount, cd=3):
    """Hooked and dragged out of the line: a hit that holds you for a turn (Kyle's plan: "pulls a party member out of
    reach for a few turns"; one turn is what the engine's stun gives, and what's fair in a pair)."""
    return A(name, "damage", amount, cd, rider={"effect": "debuff", "duration": 1, "stat_mods": {"attack_power": 20},
                                                 "is_stun": True}, authored_mechanic="stun")


def hush(name, cd=4):
    """The Choir sings at casters: a silence for a turn (stat_mods silenced, as the dungeons' Hush)."""
    return A(name, "debuff", 0, cd, school="shadow", duration=1, stat_mods={"silenced": 1})


#: name -> (template, levels, kit id, kit, extra)   extra: is_boss / boss_multiplier / needs_quest / gone_after_quest
CREATURES = {
    # ---- the Pit-born: fresh out of the Spawning Pits, half-made, many
    "Pitborn Wretch": ("undead_basic", [60, 61], "na_pitborn_wretch", [
        A("Wet Claws", "damage", 230),
        A("Born Hungry", "damage", 260, 3, lifesteal=0.3),
        A("Clutch", "debuff", 0, 4, duration=3, stat_mods={"armor": -160}),
    ], {}),
    "Pitborn Crawler": ("vermin_swarm", [60, 61], "na_pitborn_crawler", [
        A("Mouthparts", "damage", 215),
        A("Afterbirth", "dot", 58, 3, school="nature", duration=3, dispel_type="disease"),
    ], {}),
    "Pitborn Spawnling": ("vermin_swarm", [59, 60], "na_pitborn_spawnling", [
        A("Nip", "damage", 150),
        A("Cling", "dot", 40, 3, duration=3),
    ], {}),
    "Unfinished Hulk": ("elemental_bruiser", [60, 61], "na_unfinished_hulk", [
        A("Too Many Arms", "damage", 255),
        A("Topple", "damage", 185, 4, is_aoe=True),
        enrage("Half-Made Fury", 22),
    ], {}),
    # ---- the Hookwrights: the torturers
    "Hookwright": ("humanoid_warrior", [60, 61], "na_hookwright", [
        A("Hook", "damage", 240),
        hook("Hook and Drag", 200),
        A("Barbed Flesh", "dot", 62, 3, duration=3, authored_mechanic="bleed"),
    ], {}),
    "Hookwright Pilgrim": ("humanoid_rogue", [60, 61], "na_hookwright_pilgrim", [
        A("Pilgrim's Hook", "damage", 235),
        A("Penance", "dot", 60, 3, duration=3),
        hook("Drag to the Altar", 190, 4),
    ], {}),
    "Chainwarden": ("humanoid_warrior", [60, 61], "na_chainwarden", [
        A("Chain Lash", "damage", 230),
        A("Sweep of Chains", "damage", 175, 3, is_aoe=True),
        A("Chain Mail of Chains", "buff", 0, 6, duration=3, self_only=True, absorb=240, stat_mods={},
          authored_mechanic="shield"),
    ], {}),
    "Iron Confessor": ("demon_caster", [60, 61], "na_iron_confessor", [
        A("Confession", "damage", 240, school="shadow"),
        A("Tell Me", "dot", 66, 3, school="shadow", duration=3, dispel_type="curse"),
        A("Absolution", "heal", 300, 5, school="shadow"),
    ], {}),
    # ---- the Stitched: made of more than one person
    "Stitched Brute": ("undead_warrior", [60, 61], "na_stitched_brute", [
        A("Two Fists, Two Men", "damage", 250),
        A("Borrowed Strength", "buff", 0, 5, duration=3, self_only=True, absorb=260, stat_mods={"armor": 200},
          authored_mechanic="shield"),
    ], {}),
    "Stitched Pair": ("undead_warrior", [60, 61], "na_stitched_pair", [
        A("Both Arms", "damage", 240),
        A("Two Swings", "damage", 175, 3, is_aoe=True),
        summon("The Seams Split", "Seam Hound", "demon_hound", "na_seam_hound", 1, cd=5, max_alive=1, max_casts=1),
    ], {}),
    "Seam Hound": ("demon_hound", [60, 61], "na_seam_hound", [
        A("Bite", "damage", 225),
        A("Torn Seam", "dot", 58, 3, duration=3),
        A("Hunt Together", "buff", 0, 5, duration=3, self_only=True, stat_mods={"attack_power": 12}),
    ], {}),
    "Patchwork Kodo": ("undead_beast", [60, 61], "na_patchwork_kodo", [
        A("Sewn Horns", "damage", 255),
        A("Stitched Stampede", "damage", 185, 4, is_aoe=True),
        A("Restitch", "heal", 340, 99, school="shadow", self_only=True, hp_below=0.5),
    ], {}),
    # ---- the Choir: they sing at casters, in the Hook Orchard
    "Choir Cantor": ("demon_caster", [60, 61], "na_choir_cantor", [
        A("Dirge", "damage", 235, school="shadow"),
        hush("Hush"),
    ], {}),
    "Choir Wailer": ("demon_caster", [60, 61], "na_choir_wailer", [
        A("Wail", "damage", 220, school="shadow"),
        A("Keening", "damage", 165, 3, school="shadow", is_aoe=True),
    ], {}),
    "Choir Lantern-Bearer": ("undead_caster", [60, 61], "na_choir_lantern_bearer", [
        A("Lantern Flare", "damage", 225, school="fire"),
        A("Candle for the Choir", "heal", 300, 5, school="shadow"),
    ], {}),
    "Choirmaster": ("demon_caster", [60, 61], "na_choirmaster", [
        A("The Last Note", "damage", 245, school="shadow"),
        hush("Silence in the Orchard", 5),
        A("Swell", "buff", 0, 6, duration=3, self_only=True, stat_mods={"spell_power": 18}),
    ], {}),
    # ---- the Penitents: risen tauren the demons keep as hounds
    "Penitent Brave": ("undead_warrior", [60, 61], "na_penitent_brave", [
        A("Broken Spear", "damage", 240),
        A("Old War Stomp", "damage", 170, 4, is_aoe=True),
    ], {}),
    "Leashed Penitent": ("undead_basic", [60, 61], "na_leashed_penitent", [
        A("Lunge on the Leash", "damage", 230),
        A("Gnaw", "dot", 56, 3, duration=3),
    ], {}),
    "Penitent Kodo": ("undead_beast", [60, 61], "na_penitent_kodo", [
        A("Bridled Horns", "damage", 250),
        A("Dragging Charge", "damage", 270, 3),
    ], {}),
    "Kennel-Keeper": ("humanoid_warrior", [60, 61], "na_kennel_keeper", [
        A("Goad", "damage", 230),
        summon("Slip the Leash", "Leashed Penitent", "undead_basic", "na_leashed_penitent", 1, cd=6, max_alive=2),
        A("Crack the Whip", "buff", 0, 5, duration=3, self_only=True, stat_mods={"attack_power": 14}),
    ], {}),
    # ---- the rares
    "The Well-Thing": ("elemental_bruiser", [61, 61], "na_rare_well_thing", [
        A("Up From the Dark", "damage", 300),
        A("Cold Water", "damage", 210, 3, school="frost", is_aoe=True),
        A("Pull Under", "damage", 260, 4, rider={"effect": "debuff", "duration": 1, "stat_mods": {"armor": 30},
                                                  "is_stun": True}, authored_mechanic="stun"),
        enrage("It Answers", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    "The Horned Hookwright": ("humanoid_warrior", [61, 61], "na_rare_horned_hookwright", [
        A("Hook", "damage", 300),
        hook("Drag by the Horn", 240, 3),
        A("Gore With the Horn", "damage", 230, 4, is_aoe=True),
        enrage("Wears It Proudly", 22),
    ], {"is_boss": True, "boss_multiplier": 2.2}),
    "The Unfinished Golem": ("elemental_bruiser", [61, 61], "na_rare_the_unfinished", [
        A("Every Hand It Has", "damage", 300),
        A("Fall Apart", "damage", 220, 3, is_aoe=True),
        summon("Shed", "Pitborn Spawnling", "vermin_swarm", "na_pitborn_spawnling", 2, cd=5),
        A("Pull Itself Together", "heal", 420, 6, school="shadow", self_only=True),
    ], {"is_boss": True, "boss_multiplier": 2.2, "gone_after_quest": SEAL}),
    "The Pit-Warden": ("humanoid_warrior", [61, 61], "na_rare_pit_warden", [
        A("Warden's Hook", "damage", 300),
        A("Scrape at the Seal", "damage", 220, 3, is_aoe=True),
        A("Iron Cage", "buff", 0, 6, duration=3, self_only=True, absorb=360, stat_mods={},
          authored_mechanic="shield"),
        enrage("Let Me Back In", 24),
    ], {"is_boss": True, "boss_multiplier": 2.2, "needs_quest": SEAL}),
    # ---- the act's boss fight (a quest fight, tools/mulgore_act3_quests.py mq3_the_midwife_of_hooks)
    "The Midwife of Hooks": ("demon_caster", [62, 62], "na_boss_midwife_of_hooks", [
        A("Delivering Hook", "damage", 330),
        A("Labour", "damage", 240, 3, school="shadow", is_aoe=True),
        hook("Drawn Up From the Pit", 260, 4),
        summon("Bring Them Forth", "Pitborn Spawnling", "vermin_swarm", "na_pitborn_spawnling", 2, cd=6),
        enrage("The Last Delivery", 28),
    ], {"is_boss": True, "boss_multiplier": 3.0}),
}

#: each creature's own fit (tools/tune_mulgore.py --act3, 5 Dec 2026, 8 fights a step, 16 to check), on the Quillboar
#: Ground's targets: a regular at health x1.6, damage so an item level 66 party averages 0.3 deaths a pair; a rare alone,
#: damage so h66 wins about 82% (it came out 81 to 88%, fresh 60s in normal-dungeon blues 12 to 44%). The Midwife is
#: fitted with her quest fight. The Leashed Penitent and the Kennel-Keeper carry the biggest factors (about 61): the
#: keeper spends turns slipping the leash, and the penitents it slips are the threat.
TUNE = {
    "Pitborn Wretch": {"health": 1.6, "damage": 28.87},
    "Pitborn Crawler": {"health": 1.6, "damage": 14.59},
    "Pitborn Spawnling": {"health": 1.6, "damage": 14.59},     # summoned only: the Crawler's fit
    "Unfinished Hulk": {"health": 1.6, "damage": 21.55},
    "Hookwright": {"health": 1.6, "damage": 16.62},
    "Hookwright Pilgrim": {"health": 1.6, "damage": 21.55},
    "Chainwarden": {"health": 1.6, "damage": 18.92},
    "Iron Confessor": {"health": 1.6, "damage": 13.24},
    "Stitched Brute": {"health": 1.6, "damage": 23.76},
    "Stitched Pair": {"health": 1.6, "damage": 19.55},
    "Seam Hound": {"health": 1.6, "damage": 32.88},
    "Patchwork Kodo": {"health": 1.6, "damage": 12.4},
    "Choir Cantor": {"health": 1.6, "damage": 15.57},
    "Choir Wailer": {"health": 1.6, "damage": 6.48},
    "Choir Lantern-Bearer": {"health": 1.6, "damage": 8.68},
    "Choirmaster": {"health": 1.6, "damage": 30.81},
    "Penitent Brave": {"health": 1.6, "damage": 14.59},
    "Leashed Penitent": {"health": 1.6, "damage": 62.97},
    "Penitent Kodo": {"health": 1.6, "damage": 12.4},
    "Kennel-Keeper": {"health": 1.6, "damage": 60.96},
    "The Well-Thing": {"health": 1.0, "damage": 10.21},
    "The Horned Hookwright": {"health": 1.0, "damage": 15.57},
    "The Unfinished Golem": {"health": 1.0, "damage": 24.54},
    "The Pit-Warden": {"health": 1.0, "damage": 23.0},
    # fitted with her quest fight (tools/sim_quest_fight.py mq3_the_midwife_of_hooks, 16 fights a point): an item
    # level 66 party wins 81% at a death, fresh 60s 19% (Hesk's fight, in the same harness: h66 50%, fresh 62%)
    "The Midwife of Hooks": {"health": 0.9, "damage": 5.0},
}

#: subzone -> creature weights (0 = the subzone's rare, rolled at the rare chance). Names from the Quillboar Ground are
#: reused as they are.
ENCOUNTERS = {
    "open_zone": {"Thornback Prairie Wolf": 2, "Splithorn Kodo": 2, "Hollowed Plainstrider": 2, "Pitborn Wretch": 2,
                  "Seam Hound": 2, "Penitent Brave": 1},
    "Camp Narache": {"Penitent Brave": 4, "Leashed Penitent": 3, "Kennel-Keeper": 2, "Penitent Kodo": 2,
                     "Hookwright": 2, "The Well-Thing": 0},
    "The Spawning Pits": {"Pitborn Wretch": 4, "Pitborn Crawler": 4, "Unfinished Hulk": 2, "Stitched Brute": 1,
                          "The Unfinished Golem": 0, "The Pit-Warden": 0},
    "The Hook Orchard": {"Hookwright": 3, "Hookwright Pilgrim": 2, "Chainwarden": 2, "Iron Confessor": 2,
                         "Choir Cantor": 3, "Choir Wailer": 2, "Choir Lantern-Bearer": 2, "Choirmaster": 1,
                         "The Horned Hookwright": 0},
    "The Engine Ledge": {"Stitched Brute": 3, "Stitched Pair": 2, "Seam Hound": 3, "Patchwork Kodo": 2},
    "The Gorge": {"Riftlit Scavenger": 4, "Hollowed Plainstrider": 2},
    "The March": {"Gorehide Brute": 2, "Thornback Prairie Wolf": 2, "Splithorn Kodo": 2, "Pitborn Wretch": 1},
    "The Southern Shelf": {"Seam Hound": 2, "Thornback Prairie Wolf": 2, "Patchwork Kodo": 2, "Pitborn Crawler": 1},
}
#: sealing the pits: the pit-born come up a quarter as often, everywhere on the mesa
AFTER_QUEST_WEIGHTS = {SEAL: {"Pitborn Wretch": 0.25, "Pitborn Crawler": 0.25, "Unfinished Hulk": 0.4}}


def build():
    cpath = ROOT / "data/creatures/creatures.json"
    kpath = ROOT / "data/creatures/ability_kits.json"
    epath = ROOT / "data/creatures/encounters.json"
    C = json.loads(cpath.read_text(encoding="utf-8"))
    K = json.loads(kpath.read_text(encoding="utf-8"))
    E = json.loads(epath.read_text(encoding="utf-8"))
    for name, (template, levels, kit_id, kit, extra) in CREATURES.items():
        d = {"template": template, "level_range": levels, "is_boss": bool(extra.get("is_boss")),
             "ability_kit": kit_id, "zone_tag": "mulgore"}
        for key in ("boss_multiplier", "needs_quest", "gone_after_quest"):
            if extra.get(key):
                d[key] = extra[key]
        if name in TUNE:
            d["tune"] = TUNE[name]
        C["creatures"][name] = d
        K["kits"][kit_id] = kit
    for wts in ENCOUNTERS.values():
        for n in wts:
            assert n in C["creatures"], f"{n} isn't a creature"
    t = {"name": ZONE, "open_zone": {"name": ZONE, "creatures": ENCOUNTERS["open_zone"]}, "subzones": {},
         "after_quest_weights": AFTER_QUEST_WEIGHTS}
    for sub, weights in ENCOUNTERS.items():
        if sub != "open_zone":
            t["subzones"][sub] = {"name": sub, "creatures": weights}
    # the survivors' cave is the five's and nobody else's: nothing rolls there (creature_manager.is_safe_subzone)
    t["subzones"]["The Survivors' Cave"] = {"name": "The Survivors' Cave", "creatures": {}, "safe": True}
    E["zones"][ZONE] = t
    for p, d in ((cpath, C), (kpath, K), (epath, E)):
        p.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(CREATURES)} creatures, {len(ENCOUNTERS) - 1} subzones -> {ZONE}")


if __name__ == "__main__":
    sys.exit(build())
