"""The quest overhaul holds: a zone that has been through the pass stays that way.

Kyle, 12 Nov 2026: "Either trash writing or trash directions", and "you need to be systematic
about this!... Keep records of what's done as you work."

tools/quest_overhaul_done.json is the record. For every zone in it this asserts what the
pass promises:

  * no quest's directions point the wrong way, and none sends you a long walk with no
    direction or place name (tools/audit_quest_directions.py, on the live maps)
  * every explore objective with a spot names the spot ("Find the prowler den..."), so the
    objective line is never "Scout <Zone>."
  * every NPC in the zone has a greeting, and it is not a line another NPC also says
  * no greeting or quest text is non-ASCII or over the dialog's length limit
"""
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))
os.chdir(ROOT)


def _in_own_process(module):
    """A check's findings(), run in a child process: the world it loads is freed when the child exits."""
    import subprocess
    code = (f"import json, sys; sys.path.insert(0, 'tools'); sys.path.insert(0, '.'); from {module} import findings; "
            "print('@@FINDINGS@@' + json.dumps([str(x) for x in findings()]))")
    env = dict(os.environ, SDL_VIDEODRIVER=os.environ.get("SDL_VIDEODRIVER", "dummy"), PYTHONPATH=".")
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True, env=env)
    for line in out.stdout.splitlines():
        if line.startswith("@@FINDINGS@@"):
            return json.loads(line[len("@@FINDINGS@@"):])
    tail = (out.stderr or out.stdout).strip().splitlines()[-3:]
    return [f"{module} didn't finish (exit {out.returncode}): {' | '.join(tail)}"]


def main():
    import audit_quest_directions as A
    done = json.load(open("tools/quest_overhaul_done.json", encoding="utf-8"))
    # The checks that run in a process of their own go FIRST, while this one still holds almost nothing: the in-process
    # world loads below (the five's lock, your town) are let go, but Python keeps the memory, and with the raid's
    # subprocess on top the machine ran out (15 Dec 2026, after the Stonefallen and Kindlewatch went in).
    # The Unmapped (tools/qa_unmapped.py): a run from the gate to the doors, banking, wipes and the screens
    # (17 Dec 2026, after the Drydock Reach went in: the in-process loads below still added up past 8 GB, so every
    # check that loads a world now runs in a process of its own, and this one only ever holds the audit's world.)
    early = [f"unmapped: {x}" for x in _in_own_process("qa_unmapped")]
    # The raid system: sealed way in, weekly saves, wipes, the key, trash drops (Kyle, 13 Dec 2026; tools/qa_raid.py)
    early += [f"raid: {x}" for x in _in_own_process("qa_raid")]
    # The Collection (tools/qa_collection.py): learn once for every character, each thing's effect, the AH shelf
    early += [f"collection: {x}" for x in _in_own_process("qa_collection")]
    # The five's lock (tools/qa_five_lock.py) and your town (tools/qa_town.py) each load the whole world. In this
    # process Python kept that memory after they let it go, and by the Veyrward March (15 Dec 2026) this process
    # passed 6 GB and was killed. Each runs in a process of its own now, so the memory goes back when it exits.
    early += [f"five lock: {x}" for x in _in_own_process("qa_five_lock")]
    early += [f"town: {x}" for x in _in_own_process("qa_town")]
    # Flasks hold both elixir slots, and every raid brew and meal is in the game (tools/qa_flasks.py, 14 Dec 2026)
    early += [f"flasks: {x}" for x in _in_own_process("qa_flasks")]
    # its affixes (tools/qa_unmapped_affixes.py): the rolling rules, and every affix staged in a real fight
    early += [f"unmapped affixes: {x}" for x in _in_own_process("qa_unmapped_affixes")]
    # The sea's way in: the letter at 60, the salvage boat, the breath-pearl's dive (tools/qa_sea_shallows.py). It loads
    # a world of its own, so it runs here, before this process holds the audit's (17 Dec 2026: the two together ran out).
    early += [f"sea: {x}" for x in _in_own_process("qa_sea_shallows")]
    # Two more that load a world of their own (17 Dec 2026), for the same reason as the sea's way in above.
    # the sea's factions: shelves, mounts that only swim, quest rep, the dailies (tools/qa_sea_factions.py)
    early += [f"sea factions: {x}" for x in _in_own_process("qa_sea_factions")]
    # the leviathans, raid level, and the sea's extra rares (tools/qa_leviathans.py)
    early += [f"leviathans: {x}" for x in _in_own_process("qa_leviathans")]
    # the Unwound Hours' seven, the same way (tools/qa_caverns_bosses.py)
    early += [f"caverns bosses: {x}" for x in _in_own_process("qa_caverns_bosses")]
    # a body type nobody's written crashes the fight as it starts (24 Dec 2026: eight demons in the Long Burning)
    from entities.monster import get_templates as _gt
    _have = set(_gt())
    with open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data/creatures/creatures.json"), encoding="utf-8") as _f:
        early += [f"{n}: there's no body type called {d['template']}" for n, d in json.load(_f)["creatures"].items() if d.get("template") and d["template"] not in _have]
    # Shops sell at the level of the zone they stand in (tools/qa_vendor_stock.py; tools/fix_vendor_levels.py fixes it)
    early += [f"vendor stock: {x}" for x in _in_own_process("qa_vendor_stock")]
    world = A.World()
    bad = list(early)
    findings, _seen, _judged = A.audit(world, list(done))
    for kind in ("WRONG", "SILENT"):
        for stem, title, why in findings[kind]:
            if (stem, title) not in {tuple(x) for x in done.get(stem, {}).get("direction_exceptions", [])}:
                bad.append(f"{stem}: {title} - {kind.lower()}: {why}")

    import re
    from world.quest_manager import QuestManager
    qm = QuestManager()
    NUMBERS = {w: i + 2 for i, w in enumerate("two three four five six seven eight nine ten eleven twelve".split())}
    COUNT = re.compile(r"\s*(" + "|".join(NUMBERS) + r")\s*[.,]", re.I)
    from world.ambient_npc_manager import get_ambient_npc_manager
    npcs = get_ambient_npc_manager().npcs
    said = {}
    for n in npcs.values():
        said.setdefault((n.greeting or "").strip(), []).append(n)
    for stem, rec in done.items():
        quests = json.load(open(f"data/quests/{stem}.json", encoding="utf-8")).get("quests", [])
        # The maps whose NPCs this pass covered: named in the record when a quest file reaches
        # into maps that belong to another pass (Tirisfal's file has quests set in Undercity).
        zones = ({A.slug(z) for z in rec["npc_zones"]} if rec.get("npc_zones")
                 else {A.slug(q.get("zone")) for q in quests if isinstance(q, dict)})
        for q in quests:
            for o in q.get("objectives", []):
                if o.get("type") == "explore" and o.get("target_x") is not None and not o.get("label"):
                    bad.append(f"{stem}: {q['title']} - its explore objective has no place name")
        # "Eight." said over six bears: a hand-in that opens with a bare count must match one.
        for q in quests:
            live = qm.quests.get(q.get("quest_id"))
            said_n = COUNT.match((live.get("turn_in_text") if isinstance(live, dict)
                                  else getattr(live, "turn_in_text", "")) or "") if live else None
            counts = [o.get("count") or 1 for o in q["objectives"]]
            # only where the quest counts something: "Two." about a survey peg is not a tally
            if said_n and max(counts) > 1 and NUMBERS[said_n.group(1).lower()] not in counts:
                bad.append(f"{stem}: {q['title']} - hands in with \"{said_n.group(1)}\" but asks for "
                           f"{[o.get('count') for o in q['objectives']]}")
        for n in npcs.values():
            if A.slug(n.zone) not in zones:
                continue
            text = (n.greeting or "").strip()
            if not text:
                bad.append(f"{stem}: {n.name} has no greeting")
            elif len(said[text]) > 1:
                bad.append(f"{stem}: {n.name} says the same line as {said[text][0].name if said[text][0] is not n else said[text][1].name}")
            if not text.isascii():
                bad.append(f"{stem}: {n.name}'s greeting is not plain ASCII")
            # A few later-zone NPCs open with a long speech written for the scrolling box; the
            # record names them rather than the check cutting good prose to length.
            if len(text) > 420 and n.npc_id not in rec.get("long_greetings", []):
                bad.append(f"{stem}: {n.name}'s greeting is {len(text)} characters")

    # Vendors greet you properly too: who they are and what they sell, no two alike.
    from world.vendor_manager import get_vendor_manager
    vsaid = {}
    for v in get_vendor_manager().vendors.values():
        text = (v.greeting or "").strip()
        vsaid.setdefault(text, []).append(v.name)
        if len(text) < 60:
            bad.append(f"vendor {v.name}: greeting is {len(text)} characters - says too little")
        if not text.isascii():
            bad.append(f"vendor {v.name}: greeting is not plain ASCII")
    for text, names in vsaid.items():
        if len(names) > 1:
            bad.append(f"vendors share a greeting: {names}")

    # Every kill / fetch / gather objective is NAMED in the offer text (tools/audit_quest_clarity.py).
    import subprocess
    out = subprocess.run([sys.executable, "tools/audit_quest_clarity.py"] + sorted(done),
                         capture_output=True, text=True).stdout
    for line in out.splitlines():
        if line.startswith("    "):
            bad.append("the text never names what you are sent after: " + line.strip())
    # Zones that have had the plain-voice pass (a "voice" entry in quest_overhaul_done.json) stay at zero
    # findings from tools/audit_quest_voice.py: no tics, fragments, aphorisms or missing contractions creep back.
    voiced = sorted(k for k, v in done.items() if isinstance(v, dict) and v.get("voice"))
    # zones that have had the voice pass but not yet the direction overhaul (tools/mark_voice_done.py)
    if os.path.exists("tools/quest_voice_done.json"):
        voiced = sorted(set(voiced) | set(json.load(open("tools/quest_voice_done.json", encoding="utf-8"))))
    if voiced:
        out = subprocess.run([sys.executable, "tools/audit_quest_voice.py"] + voiced,
                             capture_output=True, text=True, env=dict(os.environ, PYTHONPATH=".")).stdout
        for line in out.splitlines():
            if line.startswith("    "):
                bad.append("voice: " + line.strip())
        # and their talk-quest topics, where the zone has them
        from audit_topic_voice import topic_findings
        for stem in voiced:
            if os.path.exists(f"world/quest_dialogue_{stem}.py"):
                for qid, tid, p in topic_findings(stem):
                    bad.append(f"voice: {stem} topic {qid}/{tid}: {p}")
    # The world maps' bake covers every placed zone (tools/bake_world_maps.py; re-run it when a zone is placed)
    import json as _json
    _places = _json.loads(Path(ROOT, "data/world/world_maps.json").read_text(encoding="utf-8"))["continents"]
    _baked = _json.loads(Path(ROOT, "data/world/world_map_baked.json").read_text(encoding="utf-8"))["continents"]
    bad += [f"world map: {_z} is open country, and it isn't on any continent (place it in data/world/world_maps.json)" for _z in _json.loads(Path(ROOT, "data/world/world_map_baked.json").read_text(encoding="utf-8")).get("not_placed", ["(re-run tools/bake_world_maps.py)"])]
    _painted = _json.loads(Path(ROOT, "data/world/world_map_painted.json").read_text(encoding="utf-8"))["continents"]
    for _cid, _c in _places.items():
        for _z in list(_c.get("zones", {})) + list(_c.get("below") or {}):
            if _z not in _baked.get(_cid, {}).get("zones", {}):
                bad.append(f"world map: {_z} is placed on {_cid} but not baked (run tools/bake_world_maps.py)")
        # ...and no two of them are drawn on top of each other, nor off the edge of the continent (25 Dec 2026: the homebrew zones were lying over the Barrens and Stranglethorn)
        _at = {**{n: xy for n, xy in _c.get("zones", {}).items()}, **{n: i["at"] for n, i in (_c.get("below") or {}).items()}}
        _r = [(n, x, y, _baked[_cid]["zones"][n]["w"], _baked[_cid]["zones"][n]["h"]) for n, (x, y) in _at.items() if n in _baked.get(_cid, {}).get("zones", {})]
        for _i, (_n1, _x1, _y1, _w1, _h1) in enumerate(_r):
            if _x1 < 0 or _y1 < 0 or _x1 + _w1 > _c["size"][0] or _y1 + _h1 > _c["size"][1]:
                bad.append(f"world map: {_n1} runs off the edge of {_cid}")
            if _cid in _painted:                        # a painted continent's one picture (27 Dec 2026): two countries share a border on it, and nothing covers anything
                continue
            bad += [f"world map: {_n1} and {_n2} are drawn over each other on {_cid}" for (_n2, _x2, _y2, _w2, _h2) in _r[_i + 1:]
                    if min(_x1 + _w1, _x2 + _w2) - max(_x1, _x2) > 4 and min(_y1 + _h1, _y2 + _h2) - max(_y1, _y2) > 4]
    # Every zone's picture on the map screen is of the zone as it is now (tools/bake_zone_maps.py repaints what's changed)
    import subprocess as _sp
    _zm = _sp.run([sys.executable, "tools/bake_zone_maps.py", "--check"], capture_output=True, text=True, cwd=str(ROOT))
    bad += [ln.strip(" -") for ln in _zm.stdout.splitlines() if ln.startswith("  - ")]
    if _zm.returncode and "FAILED" not in _zm.stdout:
        bad.append("tools/bake_zone_maps.py --check fell over: " + _zm.stderr[-200:])
    # The zone map's arrows next door never lead into a hidden zone, onto secret ground or at the Crossing
    # (tools/qa_map_next_door.py; Kyle, 2 Dec 2026: "click out of VoT to the east and it shows durotar")
    _hidden = set(_json.loads(Path(ROOT, "data/world/hidden_zones.json").read_text(encoding="utf-8"))["zones"])
    from world.secrets import get_secrets as _gs
    for _cid, _c in _baked.items():
        for _z, _e in _c["zones"].items():
            for _n in _e.get("next", []):
                if _n["to"] in _hidden or _n.get("via") in _hidden or _gs().is_secret_tile(_z, _n["x"], _n["y"]):
                    bad.append(f"world map: {_z}'s arrow to {_n['to']} gives away something hidden")
                if _n["to"] in ("The Crossing", "The Bloodsail Anchorage") and _z not in ("The Crossing",
                                                                                         "The Bloodsail Anchorage"):
                    bad.append(f"world map: {_z}'s arrow points at {_n['to']}, which is found only by sailing")
    # The Pathfinder's Lantern counts wherever the party keeps it, the consumables bag included (Kyle, 2 Dec 2026:
    # "the lattern from org doesnt work"; a bought one lands in consumables, which nothing looked in)
    from world import pathfinder as _pf
    from entities.consumable_manager import get_consumable_manager as _gcm

    class _Who:
        inventory, equipment, consumables = [], None, []
    _w = _Who()
    _w.consumables = [_gcm().get_consumable(_pf.LANTERN_ID)]
    _pf.forget()
    if not _pf.owns_lantern(_w, now=1e9):
        bad.append("the Pathfinder's Lantern in a consumables bag doesn't light anything")
    _pf.forget()
    # Crafting specialisations (world/specialisations.py; Kyle, 2 Dec 2026: "unlock at 225, yes")
    from qa_specialisations import findings as spec_findings
    bad += [f"specialisations: {x}" for x in spec_findings()]
    # The places' own patterns: rares, bosses and a third of the hidden caches (Kyle: "People should be rewarded for
    # exploring!"; tools/qa_recipe_finds.py)
    from qa_recipe_finds import findings as finds_findings
    bad += [f"recipe finds: {x}" for x in finds_findings()]
    # Every crafted piece has an upgrade kit (Kyle: "We 100% need kits"; tools/qa_upgrade_kits.py)
    from qa_upgrade_kits import findings as kit_findings
    bad += [f"upgrade kits: {x}" for x in kit_findings()]
    # Reworking found gear: research, two reworks, the reroll (Kyle, 2 Dec 2026; tools/qa_rework.py)
    from qa_rework import findings as rework_findings
    bad += [f"rework: {x}" for x in rework_findings()]
    # Threat as a percentage, WoW's way (Kyle, 13 Dec 2026; tools/qa_threat_pct.py)
    from qa_threat_pct import findings as threat_findings
    bad += [f"threat: {x}" for x in threat_findings()]
    # Raid loot: about twelve a boss, every niche, on the curve, T1 tokens (Kyle, 13 Dec 2026; tools/qa_raid_loot.py)
    from qa_raid_loot import findings as raid_loot_findings
    bad += [f"raid loot: {x}" for x in raid_loot_findings()]
    # Gallery Zero's unlock chain, played through (tools/qa_gallery_zero_chain.py)
    from qa_gallery_zero_chain import findings as gz_chain_findings
    bad += [f"gallery zero chain: {x}" for x in gz_chain_findings()]
    # The Sunless Call's unlock chain, played through (tools/qa_sunless_call_chain.py)
    from qa_sunless_call_chain import findings as sun_chain_findings
    bad += [f"sunless call chain: {x}" for x in sun_chain_findings()]
    # The Underforge's unlock chain, played through (tools/qa_underforge_chain.py)
    from qa_underforge_chain import findings as uf_chain_findings
    bad += [f"underforge chain: {x}" for x in uf_chain_findings()]
    # Recruits' personal quests, the way to Sworn (Kyle, 2 Dec 2026; tools/qa_recruit_quests.py)
    from qa_recruit_quests import findings as recruit_quest_findings
    bad += [f"recruit quests: {x}" for x in recruit_quest_findings()]
    # Recruit scenes and the Unmapped's stretches still stand on real ground after a cave's rebuilt (tools/qa_cave_spots.py)
    from qa_cave_spots import findings as cave_spot_findings
    bad += [f"cave spots: {x}" for x in cave_spot_findings()]
    # World chains: quest chains that leave their zone and build to something (tools/qa_world_chains.py)
    from qa_world_chains import findings as world_chain_findings
    bad += [f"world chains: {x}" for x in world_chain_findings()]
    # Quests that start by mail (tools/qa_quest_mail.py)
    from qa_quest_mail import findings as quest_mail_findings
    bad += [f"quest mail: {x}" for x in quest_mail_findings()]
    # Crafted gear sets: 3-4 pieces, never a class, bonuses on in order (tools/qa_crafted_sets.py)
    from qa_crafted_sets import findings as crafted_set_findings
    bad += [f"crafted sets: {x}" for x in crafted_set_findings()]
    # Weapon enchantments in shapeshift forms (tools/qa_form_weapon_procs.py; Kyle: "MUST work in shape shift form")
    from qa_form_weapon_procs import findings as form_proc_findings
    bad += [f"form weapon procs: {x}" for x in form_proc_findings()]
    # Soul resonances, capstone pacts, living runes (tools/qa_rune_resonances.py)
    from qa_rune_resonances import findings as resonance_findings
    bad += [f"rune resonances: {x}" for x in resonance_findings()]
    # The sea's playability pass: quest floors, boards, weeklies, sets and patterns (tools/qa_sea_playability.py)
    from qa_sea_playability import findings as seaplay_findings
    bad += [f"sea playability: {x}" for x in seaplay_findings()]
    # No item is another item under a new name, and none carries a fraction (Kyle, 21 Dec 2026: "no reskinned same item
    # over and over"; tools/vary_clones.py fixes them)
    import vary_clones as _VC
    _clones = sorted({i["name"] for v in _VC.groups(_VC.load()).values() for i in v})
    bad += [f"reskinned item: {n} (run tools/vary_clones.py --write)" for n in _clones]
    # "X% of a stat as Y" pays once, and every pet can pay for its own abilities (tools/qa_stat_conversions.py)
    from qa_stat_conversions import findings as conversion_findings
    bad += [f"stat conversions: {x}" for x in conversion_findings()]
    # The compact tile lookups, which keep the world's memory near 1 GB instead of 5 (tools/qa_chunk_grid.py)
    # The compact tile lookups, which keep the world's memory near 1 GB instead of 5 (tools/qa_ground_once.py)
    import subprocess as _sp
    _cg = _sp.run([sys.executable, "tools/qa_chunk_grid.py"], capture_output=True, text=True)
    if _cg.returncode:
        bad.append("chunk grid: " + _cg.stdout.strip()[-300:])
    # The ground's loaded once, and nothing lives in a town (25 Dec 2026)
    # a backslash and an n, on the screen, where there ought to be a new line: 173 of them, in three zones, for days (26 Dec 2026)
    bad += [f"{_p.name}: {_n} new lines that would show as a backslash and an n" for _p in sorted(Path(ROOT, "data/quests").glob("*.json")) for _n in [_p.read_text(encoding="utf-8").count("\\\\n")] if _n]
    for _t in ("qa_ground_once", "qa_town_safe"):
        _tr = _sp.run([sys.executable, f"tools/{_t}.py"], capture_output=True, text=True)
        if _tr.returncode:
            bad.append(f"{_t}: " + (_tr.stdout.strip() or _tr.stderr.strip())[-300:])
    # Dire Maul's class books and the Gordok's tribute, every trade made (tools/qa_class_books.py)
    from qa_class_books import findings as class_book_findings
    bad += [f"class books: {x}" for x in class_book_findings()]
    # Dropped crafting materials can be crafted with, and dropped quest starters start (tools/qa_dropped_materials.py)
    from qa_dropped_materials import findings as dropped_findings
    bad += [f"dropped materials: {x}" for x in dropped_findings()]
    # Words the writing leans on too hard (tools/qa_worn_words.py)
    from qa_worn_words import findings as worn_findings
    bad += [f"worn words: {x}" for x in worn_findings()]
    # Five skills before level 10, talents that say their numbers, and skill text that explains (Kyle, 23 Dec 2026)
    for _t in ("qa_early_skills", "qa_talent_numbers", "plain_skill_words", "qa_map_cache",
               "qa_stamina_60", "qa_spellbook", "qa_lower_ranks", "qa_small_sets", "qa_text_numbers",
               "qa_integration", "qa_collection_mounts", "qa_storied", "qa_mythic", "qa_autoplay", "qa_dungeon_finder", "qa_friend_post", "qa_prestige", "qa_asher_road", "qa_victory_window", "qa_tracker_and_meter"):
        _r = _sp.run([sys.executable, f"tools/{_t}.py"], capture_output=True, text=True)
        if _r.returncode:
            bad.append(f"{_t}: " + "; ".join(x.strip() for x in _r.stdout.splitlines() if "FAIL" in x)[:400])
    # The creatures that walk the open world: their loops, their eyes, and getting away from them (tools/qa_roaming.py)
    from qa_roaming import findings as roaming_findings
    bad += [f"roaming: {x}" for x in roaming_findings()]
    # Every boss's drops spread across the roles (tools/qa_boss_loot_spread.py; Kyle: "dont pigeon hole people")
    from qa_boss_loot_spread import findings as spread_findings
    bad += [f"boss loot spread: {x}" for x in spread_findings()]
    # The level 60 world epics (tools/qa_world_epics.py)
    from qa_world_epics import findings as world_epic_findings
    bad += [f"world epics: {x}" for x in world_epic_findings()]
    # Every faction's shoulder and leg scrolls, blue at Revered, purple at Exalted (tools/qa_faction_enchants.py)
    from qa_faction_enchants import findings as faction_enchant_findings
    bad += [f"faction enchants: {x}" for x in faction_enchant_findings()]
    # Faction lore: three tiers, house rules (tools/qa_faction_lore.py)
    from qa_faction_lore import findings as faction_lore_findings
    bad += [f"faction lore: {x}" for x in faction_lore_findings()]
    # Party feasts (tools/qa_party_feasts.py)
    from qa_party_feasts import findings as feast_findings
    bad += [f"party feasts: {x}" for x in feast_findings()]
    # Callboards: level 60 dailies (tools/qa_callboard.py)
    from qa_callboard import findings as callboard_findings
    bad += [f"callboard: {x}" for x in callboard_findings()]
    # The Crafters' Guild: contracts at the desks, Commendations to a week's cap, tabard rep, the shelf
    # (tools/qa_crafters_guild.py)
    from qa_crafters_guild import findings as guild_findings
    bad += [f"crafters' guild: {x}" for x in guild_findings()]
    # The Unbroken Horn's quartermaster, 70/72/75 shelf and patterns (tools/qa_unbroken_horn.py)
    from qa_unbroken_horn import findings as horn_findings
    bad += [f"unbroken horn: {x}" for x in horn_findings()]
    # rep shelves don't sell one weapon under twenty names, and every faction has a tabard
    # (tools/qa_rep_weapon_variety.py)
    from qa_rep_weapon_variety import findings as variety_findings
    bad += [f"rep weapons: {x}" for x in variety_findings()]
    # leveling gear at 20-59 isn't one roll under many names (tools/qa_leveling_variety.py)
    from qa_leveling_variety import findings as leveling_findings
    bad += [f"leveling gear: {x}" for x in leveling_findings()]
    # weapon speed: swings spend the bar by weapon, damage per bar holds (tools/qa_weapon_speed.py)
    from qa_weapon_speed import findings as speed_findings
    bad += [f"weapon speed: {x}" for x in speed_findings()]
    # Timewalking: scaled down to the run and back, the day's cycle, the board (tools/qa_timewalking.py)
    from qa_timewalking import findings as timewalking_findings
    bad += [f"timewalking: {x}" for x in timewalking_findings()]
    # The hidden places' heroics: doors, runs, 68/69 loot, a heroic-only epic each (tools/qa_hidden_heroics.py)
    from qa_hidden_heroics import findings as hidden_heroic_findings
    bad += [f"hidden heroics: {x}" for x in hidden_heroic_findings()]
    # The T1 class sets: 78 versions, every bonus on, the new set mechanics in a fight (tools/qa_t1_sets.py)
    from qa_t1_sets import findings as t1_findings
    bad += [f"T1 sets: {x}" for x in t1_findings()]
    # Quest markers cheap enough for every frame in a capital (tools/qa_quest_marker_speed.py)
    from qa_quest_marker_speed import findings as marker_speed_findings
    bad += [f"quest markers: {x}" for x in marker_speed_findings()]
    # Every item on one curve: stats within 0.9-1.1 of their line, armour, block and weapon damage on the generator's
    # formulas (Kyle, 1 Dec 2026: "Theres no sense of progress when things are all over"; tools/curve_pass.py).
    from curve_pass import findings as curve_findings
    bad += curve_findings()
    # Every town keeps its people: Kyle's floors per tier, no big clumps, few "I" openers (tools/qa_townsfolk.py).
    from qa_townsfolk import findings as townsfolk_findings
    bad += townsfolk_findings()
    # The player's own Difficulty menu: 1x is the game as tuned, each tab moves only its own monsters and stat.
    from qa_player_difficulty import findings as player_difficulty_findings
    bad += player_difficulty_findings()
    # The interactive party: voices, moods, crews, talks, arguments, shades of grey, arcs, saves.
    from qa_group_dynamics import findings as group_dynamics_findings
    bad += group_dynamics_findings()
    # The Dungeon Atlas: every boss filed, hidden stays hidden, exact numbers, a fresh ability file (tools/qa_atlas.py).
    from qa_atlas import findings as atlas_findings
    bad += atlas_findings()
    # No drip stats on hand-authored gear (Kyle, 30 Nov 2026; tools/drip_stats.py).
    from qa_drip_stats import findings as drip_findings
    bad += drip_findings()
    # Cooking past skill 75 needs something gathered (Kyle, 3 Dec 2026; tools/qa_cooking_vendor_gate.py).
    from qa_cooking_vendor_gate import findings as cooking_gate_findings
    bad += cooking_gate_findings()
    # Potions, elixirs and flasks cost what they're worth (Kyle, 3 Dec 2026; tools/qa_vendor_potion_prices.py).
    from qa_vendor_potion_prices import findings as potion_price_findings
    bad += potion_price_findings()
    # The Valley of Trials arrival lines stay in the Valley (Kyle, 30 Nov 2026; tools/qa_reward_flavor.py).
    from qa_reward_flavor import findings as flavor_findings
    bad += flavor_findings()
    # A proc suits the player its item's stats are for (Kyle, 30 Nov 2026; tools/qa_proc_fit.py).
    from qa_proc_fit import findings as proc_fit_findings
    bad += proc_fit_findings()
    # Hand-crafted trinkets and relics at 30+ do something sound (Kyle, 30 Nov 2026; tools/qa_item_effects.py).
    from qa_item_effects import findings as item_effect_findings
    bad += item_effect_findings()
    # Talent trees are waterfalls, no zig-zags (Kyle, 30 Nov 2026; tools/qa_talent_layout.py).
    from qa_talent_layout import findings as talent_layout_findings
    bad += talent_layout_findings()
    print(f"{len(done)} zones through the overhaul: {', '.join(sorted(done))}")
    if voiced:
        print(f"{len(voiced)} held to the plain-voice bar: {', '.join(voiced)}")
    if bad:
        print(f"\n{len(bad)} problem(s):")
        for b in bad[:30]:
            print("  -", b)
        return 1
    print("\nquest overhaul OK - every finished zone points the right way, names its places and greets you properly.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
