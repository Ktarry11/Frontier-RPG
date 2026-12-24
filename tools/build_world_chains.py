#!/usr/bin/env python3
"""
World chains: quest chains that leave their zone and build to something (Kyle, 12 Nov 2026: "Since we have more zones,
let's connect them properly", "I love multichain quests or ones that build to something important too"; the writing
pass on the task list, 3 Dec 2026). Every chain walks at least two zones, most three or four.

    SDL_VIDEODRIVER=dummy SDL_AUDIODRIVER=dummy python3 tools/build_world_chains.py [--check]

The writing is in tools/world_chains_content.py. This writes data/quests/world_chains.json (quests and their
conversation topics, read by world/quest_dialogue_world_chains.py), adds the chains' scripted fights to
data/quests/quest_fights.json (marked "chain") and places the chains' new people in data/npcs/ambient_npcs.json (marked
"world_chain"). It holds the same bar as the recruits' builder (tools/build_recruit_quests.py), whose checks it reuses:
  - voice: contractions, no dashes, ASCII, no one- or two-word sentences, the I-share, no stock tics;
  - descriptions of five sentences or more, three topics to a conversation and four sentences to a topic;
  - every giver and turn-in exists, at most five quests on any giver across the whole game;
  - every creature exists, every kill names its zone, every fight and new person stands on a walkable tile;
  - every chain leaves the zone it starts in, and every gate (requires) names a quest that exists;
  - the last step of a chain pays a hand-made reward on the item curve.
"""
import collections
import json
import os
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import build_recruit_quests as B                      # noqa: E402
from tools import world_chains_content as C          # noqa: E402
from world.zone_keys import zone_key                  # noqa: E402

OUT = ROOT / "data/quests/world_chains.json"
FIGHTS = ROOT / "data/quests/quest_fights.json"
AMBIENT = ROOT / "data/npcs/ambient_npcs.json"
DROPS = ROOT / "data/creatures/quest_drops.json"
MAX_PER_GIVER = 5
#: a chain's named epic sits this many item levels over the step's level
EPIC_STEP = 4
SKIP_FILES = {OUT.name, "quest_fights.json", "recruit_quests.json"}


def _all_other_quests():
    out = []
    for path in sorted((ROOT / "data/quests").glob("*.json")):
        if path.name in SKIP_FILES:
            continue
        try:
            d = json.loads(path.read_text(encoding="utf-8"))
        except ValueError:
            continue
        qs = d.get("quests", []) if isinstance(d, dict) else d
        out += [q for q in qs if isinstance(q, dict)]
    rq = json.loads((ROOT / "data/quests/recruit_quests.json").read_text(encoding="utf-8")).get("quests", [])
    return out + rq


def _pay(others):
    exp, gold = collections.defaultdict(list), collections.defaultdict(list)
    for q in others:
        lv = q.get("level_min")
        if lv and q.get("reward_exp") and not q.get("repeatable") and not q.get("recruit"):
            exp[lv].append(q["reward_exp"])
            gold[lv].append(q.get("reward_gold", 0))

    def at(table, lv):
        for d in range(0, 61):
            for l2 in (lv - d, lv + d):
                if table.get(l2):
                    return int(statistics.median(table[l2]))
        return 0
    return lambda lv: (at(exp, lv), at(gold, lv))


def _made(rw, ilvl, lv):
    """A long chain's prize, made whole by hand (tools/world_chains_long.py): name, slot, stats, line of lore and effect in
    one row, as the raids' are, with a picture of its own."""
    import tools.build_gallery_zero_loot as GZ
    from curve_pass import fix_armour
    from tools.build_fallen_bluff_loot import _make
    import tools.build_sea_exalted  # noqa: F401  (its stat lines for jewellery anybody can wear)
    from tools.reward_icons import own_icon
    ta, tw = GZ._templates()
    d = _make(rw["row"], ta, tw, ilvl)
    fix_armour(d)
    own_icon(d, "wc_" + d["name"], rw["hue"], 0.6, start=rw.get("start"))
    d["required_level"] = lv
    return d


def _rewards(q, lv, used, step=EPIC_STEP):
    """The chain's prize: hand-made off the crafted identities, fitted to the item curve (tools/audit_item_curve.py)."""
    import build_crafted_gear as G
    from entities.item_budget import budget_ratio, fit_to_curve
    from build_anchorfields_quests import NOUNS, WEAPON_NOUNS, WEAPON_SLOT
    out, bad = [], []
    ilvl = lv + 2
    for rw in q["rewards"]:
        epic = isinstance(rw, dict)
        if epic and "row" in rw:
            if rw["row"][0] in used:
                bad.append(f"{q['id']}: {rw['row'][0]} is named twice")
            used.add(rw["row"][0])
            bad += [f"{q['id']} {rw['row'][0]}: {x}" for x in B._text_problems("flavour", rw["row"][4])]
            out.append(_made(rw, lv + step, lv))
            continue
        if epic:
            slot, kind, typ, ident = rw["slot"], rw["kind"], rw.get("type"), rw["ident"]
        else:
            slot, kind, typ, ident = rw
        if kind == "weapon":
            slot = WEAPON_SLOT.get(typ, "main_hand")
            nouns = WEAPON_NOUNS[typ]
        else:
            nouns = NOUNS[(typ, slot)]
        if epic:
            # a world chain's last step: a named epic of its own, above the world epics (+2) and under the hidden
            # bosses' (+5 and up), with a plain line of lore (Kyle: epics keep their flavour text)
            name = rw["name"]
            if name in used:
                bad.append(f"{q['id']}: {name} is named twice")
        else:
            name = next((f"{q['prefix']} {n}" for n in nouns if f"{q['prefix']} {n}" not in used), None)
        if name is None:
            bad.append(f"{q['id']}: no free name for a {typ} {slot}")
            continue
        used.add(name)
        o = {"kind": kind, "slot": slot, "item_level": lv + EPIC_STEP if epic else ilvl,
             "rarity": "epic" if epic else "rare", "stat_template": G.IDENTITIES[ident][1]}
        if kind == "weapon":
            o["weapon_type"] = typ
            ident = G.weapon_identity(typ, ident)
        else:
            o["armor_type"] = typ
        rid = "wc_" + re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")
        d = G.author(rid, {"name": name, "output": o}, ident, "")
        r = budget_ratio(d)
        if r is not None and not 0.65 <= r <= 1.45:
            fit_to_curve(d)
        # then onto the line the whole game is held to (tools/curve_pass.py: stats 0.90-1.10, armour and damage exact)
        import curve_pass as CP
        CP.fit_stats(d)
        CP.fix_armour(d)
        bad += G.audit_item("quest", rid, d)
        d.pop("flavor_text", None)
        if epic:
            bad += [f"{q['id']} {name}: {x}" for x in B._text_problems(f"{name} flavour", rw["flavour"])]
            d["flavor_text"] = rw["flavour"]
            d["rarity"] = "epic"
            # ONE ICON PER ITEM (Kyle, 16 Nov 2026): a chain epic names its own art, which no other epic may draw
            # (tools/qa_world_chains.py checks it across data/); older non-epic art is fine (Kyle, 30 Nov 2026)
            d["icon_id"] = rw["icon"]
            if not (ROOT / "assets/icons/gear" / f"{rw['icon']}.png").exists():
                bad.append(f"{q['id']} {name}: icon {rw['icon']} is not on disk")
        d["required_level"] = lv
        out.append(d)
    return out, bad


def build():
    bad = []
    others = _all_other_quests()
    pay = _pay(others)
    other_ids = {q.get("quest_id") for q in others}
    amb = json.loads(AMBIENT.read_text(encoding="utf-8"))
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    creatures = set(json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"])
    # a chain's own monsters, which walk only while its quest wants them (world/creature_manager.quest_hunt)
    hunts, bad_h = _hunts()
    bad += bad_h
    creatures |= set(hunts)
    new_ids = {p[0] for ch in C.CHAINS.values() for p in ch.get("people", [])}
    known = {r["npc_id"] for r in amb["npcs"] if not r.get("world_chain")} | \
        {v.get("npc_id") or v.get("vendor_id") for v in vendors} | new_ids
    givers = collections.Counter(q.get("giver_npc_id") for q in others)
    used_names = set()

    zm, pm = B._world()
    quests, topics, fights, people = [], {}, {}, []
    drops, titles = {}, []
    chain_ids = {q["id"] for ch in C.CHAINS.values() for q in ch["quests"]}

    for cid, ch in C.CHAINS.items():
        chain = ch["quests"]
        if len(chain) < 3:
            bad.append(f"{cid}: a chain needs three quests at least")
        if len({zone_key(q["zone"]) for q in chain} | {zone_key(o.get("zone") or o.get("target") or q["zone"])
                for q in chain for o in q["objectives"] if o["type"] in ("kill", "explore")}) < 2:
            bad.append(f"{cid}: never leaves its zone")
        if not chain[-1].get("rewards"):
            bad.append(f"{cid}: the last step pays no reward")
        for i, q in enumerate(chain):
            qid = q["id"]
            w = f"{cid}/{qid}"
            if qid in other_ids:
                bad.append(f"{w}: the id is taken")
            st = q.get("starter")
            if st:
                # A DROP STARTS IT (Kyle: "monster-drop quest starters"). The quest's gate (requires) is also the
                # drop's: world/quest_manager.still_needs_item only lets a starter fall once the quest is unlocked, so
                # a chain gated on two zones' stories can't begin until both are done (the Linken's Sword shape).
                if i != 0:
                    bad.append(f"{w}: only a chain's first step can start from a drop")
                if q["giver"] != f"item:{st['item']}":
                    bad.append(f"{w}: a drop-started quest's giver is item:{st['item']}")
                if st["item"] not in ch.get("items", {}):
                    bad.append(f"{w}: starter {st['item']} is not in the chain's items")
                for cr, ch_ in st["drops"].items():
                    if cr not in creatures:
                        bad.append(f"{w}: no creature {cr} to drop the starter")
                    if not 0.02 <= ch_ <= 0.25:
                        bad.append(f"{w}: starter chance {ch_} on {cr} is outside 2-25%")
                    nm, ds = ch["items"][st["item"]]
                    drops.setdefault(cr, []).append({"item_id": st["item"], "name": nm, "category": "quest",
                                                     "description": ds, "chance": ch_, "starts_quest": qid,
                                                     "world_chain": cid})
            for npc in (q["giver"], q["turn_in"]):
                if npc not in known and not (st and npc == q["giver"]):
                    bad.append(f"{w}: nobody called {npc}")
            if not st:
                givers[q["giver"]] += 1
            bad += B._text_problems(f"{w} desc", q["desc"], desc=True)
            for k in ("accept", "done"):
                bad += B._text_problems(f"{w} {k}", q[k])
            if st:
                bad += B._text_problems(f"{w} starter", ch["items"][st["item"]][1])
            if any(ord(c) > 127 for c in q["title"]):
                bad.append(f"{w}: title not ASCII")
            for r in q.get("requires", []):
                if r not in other_ids and r not in chain_ids:
                    bad.append(f"{w}: gate on a quest nobody has: {r}")
            dlg = [o for o in q["objectives"] if o["type"] == "dialogue"]
            for o in dlg:
                if len(o["topics"]) < 3:
                    bad.append(f"{w}: a conversation needs three topics")
                for tid in o["topics"]:
                    if tid not in q.get("topics", {}):
                        bad.append(f"{w}: topic {tid} not written")
                    else:
                        lab, resp = q["topics"][tid]
                        bad += B._text_problems(f"{w} topic {tid} label", lab)
                        bad += B._text_problems(f"{w} topic {tid}", resp)
                        if len(B._sentences(resp)) < 4:
                            bad.append(f"{w} topic {tid}: under four sentences")
            if q.get("topics") and not dlg:
                bad.append(f"{w}: topics written but nobody asks them")
            items = ch.get("items", {})
            for o in q["objectives"]:
                if o["type"] in ("kill", "kill_boss"):
                    for t in [o["target"]] + o.get("alt_targets", []):
                        if t not in creatures:
                            bad.append(f"{w}: no creature {t} to kill")
                    if not o.get("zone"):
                        bad.append(f"{w}: a kill must name its zone")
                if o["type"] == "fight" and o["target"] not in ch.get("fights", {}):
                    bad.append(f"{w}: fight {o['target']} not defined")
                if o["type"] == "deliver" and o["target"] not in q.get("grant", []) and \
                        o["target"] != (q.get("starter") or {}).get("item"):
                    bad.append(f"{w}: deliver {o['target']} but the giver never hands it over")
                if not o.get("label"):
                    bad.append(f"{w}: every objective carries a label")
            lv = q["level"]
            exp, gold = pay(lv)
            last = i == len(chain) - 1
            if last:
                exp, gold = int(exp * 1.5), int(gold * 1.5)
            out = dict(quest_id=qid, title=q["title"], giver_npc_id=q["giver"], turn_in_npc_id=q["turn_in"],
                       zone=zone_key(q["zone"]), level_min=lv, level_max=lv, description=q["desc"],
                       objectives=[dict(o) for o in q["objectives"]],
                       accept_text=q["accept"], turn_in_text=q["done"],
                       next_quest_id=chain[i + 1]["id"] if not last else None,
                       reward_exp=exp, reward_gold=gold, world_chain=cid)
            if q.get("requires"):
                out["requires_quests"] = list(q["requires"])
            if q.get("grant"):
                out["grant_items"] = {"on_accept": [{"item_id": it, "name": items[it][0], "description": items[it][1],
                                                     "count": 1} for it in q["grant"]]}
                for it in q["grant"]:
                    bad += B._text_problems(f"{w} item {it}", items[it][1])
            if q.get("rewards"):
                defs, rb = _rewards(q, lv, used_names, ch.get("step", EPIC_STEP))
                out["unique_item_defs"] = defs
                bad += [f"{w}: {x}" for x in rb]
            quests.append(out)
            if q.get("topics"):
                topics[qid] = {tid: {"label": l, "response": r} for tid, (l, r) in q["topics"].items()}

        if ch.get("title"):
            # the chain's title, learned when its last step is handed in (tools/build_collection.py reads these;
            # world/quest_manager.turn_in_quest learns any collectable whose source is quest:<id>)
            fmt, blurb = ch["title"]
            if "{name}" not in fmt:
                bad.append(f"{cid}: a title shows the name")
            bad += B._text_problems(f"{cid} title blurb", blurb)
            titles.append({"id": f"title_wc_{cid}", "format": fmt, "blurb": blurb, "quest": chain[-1]["id"]})
        for fid, f in ch.get("fights", {}).items():
            for wave in f["waves"]:
                for c in wave:
                    if c not in creatures:
                        bad.append(f"{cid} fight {fid}: no creature {c}")
            for k in ("intro", "won", "where"):
                bad += B._text_problems(f"{cid} fight {fid} {k}", f[k])
            for j, b in enumerate(f.get("between", [])):
                bad += B._text_problems(f"{cid} fight {fid} between {j}", b)
            if len(f.get("between", [])) != len(f["waves"]) - 1:
                bad.append(f"{cid} fight {fid}: one line between each pair of waves")
            t = B._tilemap(zm, f["zone"])
            if t is None:
                bad.append(f"{cid} fight {fid}: no zone {f['zone']}")
                continue
            if f.get("near"):
                at = B._near_free(t, f["near"][0], f["near"][1], set(), set())
            else:
                at = B._sub_spot(t, f["sub"])
            if at is None or not t.is_walkable(*at):
                bad.append(f"{cid} fight {fid}: no walkable spot in {f.get('sub') or f.get('near')}")
                continue
            fights[fid] = {"zone": f["zone"], "at": list(at), "radius": 3, "level": f["level"],
                           "scales": bool(f.get("scales")), "waves": f["waves"], "intro": f["intro"],
                           "between": f["between"], "won": f["won"], "objective": fid, "where": f["where"],
                           "chain": cid}
        for p in ch.get("people", []):
            people.append((cid,) + tuple(p))

    for g, n in givers.items():
        if n > MAX_PER_GIVER and any(q["giver_npc_id"] == g for q in quests):
            bad.append(f"{g}: gives {n} quests across the game (the cap is {MAX_PER_GIVER})")

    # the new people: a free tile near where the story puts them, and a surname of their own
    taken = collections.Counter(r["name"].split()[-1] for r in amb["npcs"] if r["npc_id"] not in new_ids)
    have = {r["npc_id"]: r for r in amb["npcs"]}
    placed = []
    for (cid, npc_id, name, zone, x, y, race, gender, variant, greeting) in people:
        bad += B._text_problems(f"{npc_id} greeting", greeting)
        if len(name.split()) > 1 and taken[name.split()[-1]]:
            bad.append(f"{npc_id}: somebody else in the world is already called {name.split()[-1]}")
        t = B._tilemap(zm, zone)
        if t is None:
            bad.append(f"{npc_id}: no zone {zone}")
            continue
        k = zone_key(zone)
        occ = {(r["x"], r["y"]) for r in amb["npcs"] if zone_key(str(r.get("zone", ""))) == k and r["npc_id"] != npc_id}
        occ |= {(v["x"], v["y"]) for v in vendors if zone_key(str(v.get("zone", ""))) == k}
        occ |= {(p["x"], p["y"]) for p in placed if p["zone"] == k}
        portals = {(px, py) for (z, px, py) in pm._lookup if zone_key(z) == k}
        if isinstance(x, str):
            mid = B._sub_spot(t, x)
            if mid is None:
                bad.append(f"{npc_id}: no subzone {x} in {zone}")
                continue
            x, y = mid
        if npc_id in have and not B.free_tile(t, have[npc_id]["x"], have[npc_id]["y"], occ, portals):
            spot = (have[npc_id]["x"], have[npc_id]["y"])
        else:
            spot = B._near_free(t, x, y, occ, portals)
        if spot is None:
            bad.append(f"{npc_id}: no free tile near {zone} ({x},{y})")
            continue
        placed.append({"npc_id": npc_id, "name": name, "zone": k, "x": spot[0], "y": spot[1], "greeting": greeting,
                       "gender": gender, "race": race, "appearance_variant": variant, "facing": "down",
                       "world_chain": cid})

    spot_of = {p["npc_id"]: (p["zone"], p["x"], p["y"]) for p in placed}
    for q in quests:
        for o in q["objectives"]:
            if o["type"] == "explore" and o.get("near_npc"):
                if o["near_npc"] in spot_of:
                    z, x, y = spot_of[o["near_npc"]]
                    o["target_x"], o["target_y"] = x, y
                else:
                    who = next((r for r in amb["npcs"] if r["npc_id"] == o["near_npc"]), None)
                    if who is None:
                        bad.append(f"{q['quest_id']}: explore beside nobody called {o['near_npc']}")
                    else:
                        o["target_x"], o["target_y"] = who["x"], who["y"]
                del o["near_npc"]
            if o["type"] == "explore" and o.get("sub"):
                t = B._tilemap(zm, o["target"])
                mid = B._sub_spot(t, o["sub"]) if t is not None else None
                if mid is None:
                    bad.append(f"{q['quest_id']}: no subzone {o['sub']} in {o['target']}")
                else:
                    o["target_x"], o["target_y"] = mid
                del o["sub"]
            if o["type"] == "explore":
                t = B._tilemap(zm, o["target"])
                if t is None:
                    bad.append(f"{q['quest_id']}: explore in no zone {o['target']}")
                elif o.get("target_x") is not None and not t.is_walkable(o["target_x"], o["target_y"]):
                    near = B._near_free(t, o["target_x"], o["target_y"], set(), set())
                    if near is None:
                        bad.append(f"{q['quest_id']}: explore spot not walkable")
                    else:
                        o["target_x"], o["target_y"] = near
                o["target"] = zone_key(o["target"])
            if o["type"] in ("kill", "kill_boss") and o.get("zone"):
                o["zone"] = zone_key(o["zone"])
    return bad, quests, topics, fights, placed, amb, drops, titles, hunts


def _hunts():
    """The chains' quest-only creatures: CHAINS[cid]["creatures"] = {name: dict(template, level=(lo, hi), kit, sprite,
    zones=[zone names], subs=[subzone keys] or None, chance, boss=False, mult=None)}. They draw a sprite the game
    already has, fight with a kit it already has, and walk at their own level wherever they're put, so a level 50
    horror can be hunted in Durotar (Kyle, 9 Dec 2026)."""
    import creature_sprites as CS
    zm, _pm = B._world()
    templates = json.loads((ROOT / "data/creatures/templates.json").read_text(encoding="utf-8"))["templates"]
    kits = json.loads((ROOT / "data/creatures/ability_kits.json").read_text(encoding="utf-8"))
    kits = kits.get("kits", kits)
    existing = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    out, bad = {}, []
    for cid, ch in C.CHAINS.items():
        for name, c in ch.get("creatures", {}).items():
            w = f"{cid} creature {name}"
            if name in existing and not existing[name].get("world_chain"):
                bad.append(f"{w}: a creature of that name already lives somewhere")
            if c["template"] not in templates:
                bad.append(f"{w}: no template {c['template']}")
            if c["kit"] not in kits:
                bad.append(f"{w}: no ability kit {c['kit']}")
            if not (CS.sprite_path(c["sprite"]).exists() or CS.VARIANTS.get(c["sprite"])):
                bad.append(f"{w}: no sprite {c['sprite']}")
            keys = []
            for z in c["zones"]:
                t = B._tilemap(zm, z)
                if t is None:
                    bad.append(f"{w}: no zone {z}")
                    continue
                for sub in c.get("subs") or []:
                    # the encounter roll knows a subzone by its table key, which isn't always its name
                    hit = next((sz.get("table_key") for sz in getattr(t, "subzones", [])
                                if sub in (sz.get("name"), sz.get("table_key"))), None)
                    if hit is None:
                        if len(c["zones"]) == 1:
                            bad.append(f"{w}: no subzone {sub} in {z}")
                    else:
                        keys.append(hit)
            if not 0.05 <= c.get("chance", 0.3) <= 0.6:
                bad.append(f"{w}: hunt chance outside 5-60%")
            lo, hi = c["level"]
            row = {"template": c["template"], "level_range": [lo, hi], "is_boss": bool(c.get("boss")),
                   "ability_kit": c["kit"], "quest_only": True, "world_chain": cid}
            if c.get("mult"):
                row["boss_multiplier"] = c["mult"]
            out[name] = dict(row=row, sprite=c["sprite"], zones=list(c["zones"]), subs=sorted(set(keys)) or None,
                             chance=c.get("chance", 0.3))
    return out, bad


def main():
    check = "--check" in sys.argv
    bad, quests, topics, fights, placed, amb, drops, titles, hunts = build()
    if len({q["quest_id"] for q in quests}) != len(quests):
        bad.append("duplicate quest ids")
    if bad:
        print(f"FAILED ({len(bad)}) - fix the quests, not the check:")
        for b in bad:
            print(f"  - {b}")
        return 1
    print(f"world chains: {len(C.CHAINS)} chains, {len(quests)} quests, {len(fights)} fights, "
          f"{sum(len(t) for t in topics.values())} topics, {len(placed)} new people")
    if check:
        return 0
    OUT.write_text(json.dumps({
        "_about": "Quest chains that leave their zone and build to something. Built by tools/build_world_chains.py from "
                  "tools/world_chains_content.py; edit the content, not this.",
        "quests": quests, "topics": topics, "titles": titles}, indent=2, ensure_ascii=True) + "\n", encoding="utf-8")
    qd = json.loads(DROPS.read_text(encoding="utf-8"))
    for cr in list(qd["drops"]):
        qd["drops"][cr] = [d for d in qd["drops"][cr] if not d.get("world_chain")]
        if not qd["drops"][cr]:
            del qd["drops"][cr]
    for cr, rows in drops.items():
        qd["drops"].setdefault(cr, []).extend(rows)
    DROPS.write_text(json.dumps(qd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    cr_path = ROOT / "data/creatures/creatures.json"
    crd = json.loads(cr_path.read_text(encoding="utf-8"))
    crd["creatures"] = {k: v for k, v in crd["creatures"].items() if not v.get("world_chain")}
    for name, h in hunts.items():
        crd["creatures"][name] = h["row"]
    cr_path.write_text(json.dumps(crd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    sp_path = ROOT / "data/creatures/quest_spawns.json"
    spd = json.loads(sp_path.read_text(encoding="utf-8"))
    spd["spawns"] = {k: v for k, v in spd.get("spawns", {}).items() if not v.get("world_chain")}
    for name, h in hunts.items():
        spd["spawns"][name] = {"zones": h["zones"], "subzones": h["subs"], "chance": h["chance"],
                               "world_chain": h["row"]["world_chain"]}
    sp_path.write_text(json.dumps(spd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    qs_path = ROOT / "data/creatures/quest_sprites.json"
    # only this builder writes it, so it's the chains' creatures and nothing else
    qsd = {name: h["sprite"] for name, h in hunts.items()}
    qs_path.write_text(json.dumps(dict(sorted(qsd.items())), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    doc = json.loads(FIGHTS.read_text(encoding="utf-8"))
    doc["fights"] = {k: v for k, v in doc["fights"].items() if not v.get("chain")}
    doc["fights"].update(fights)
    FIGHTS.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ids = {p["npc_id"] for p in placed}
    amb["npcs"] = [r for r in amb["npcs"] if not r.get("world_chain") or r["npc_id"] in ids]
    have = {r["npc_id"]: r for r in amb["npcs"]}
    for p in placed:
        if p["npc_id"] in have:
            have[p["npc_id"]].update(p)
        else:
            amb["npcs"].append(p)
    AMBIENT.write_text(json.dumps(amb, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print("written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
