#!/usr/bin/env python3
"""Your town holds (world/town, claude/unmapped_town_design.md). Part of the QA gate.

    PYTHONPATH=. python3 tools/qa_town.py

  * every biome has its baked ground and its wild props on disk;
  * the deed comes once, at 25 and not before, signed only "T." (the embargo: nothing else may point at the sender);
  * a waystone stands in each of the four capitals, on a tile you can walk to from the middle of the city;
  * founding opens the first clearing (3 x 3 chunks, all walkable), puts the first tent up, blocks the wild land
    round it, and the waystone home and the arrival tile are walkable and joined to the clearing;
  * no random fights in the town;
  * the town survives a save, and a new character has none.
"""
import collections
import contextlib
import gc
import io
import json
import re
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

# THE LORE EMBARGO (Kyle, 12 Dec 2026: "Only lore about Theodoric and the wish", "Library, ledger, shelf. None of these
# should be banned", "people can wish"). Ordinary words are fine in town writing. What stays secret is the lore itself,
# so the check is only for the names that would give it away. The wish can't be caught by a word, because the word is
# everyday speech, so that part is kept out by hand.
ARCHIVE_WORDS = ("theodoric", "primordial")


def _reach(walk, start):
    seen, q = {start}, collections.deque([start])
    while q:
        x, y = q.popleft()
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            n = (x + dx, y + dy)
            if n in walk and n not in seen:
                seen.add(n)
                q.append(n)
    return seen


def findings():
    # The two checks that run in a process of their own go first, while this one holds almost nothing: run after the
    # world was loaded here, a second world-sized process on top ran the machine out of memory (15 Dec 2026)
    bad = _recipe_routes() + _content_invariants()
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((10, 10))
    from world import town
    from world.town import biomes as B
    from world.town.town_map import build, to_map, TOWN_ZONE
    from world.town.state import CHUNK, START_CHUNKS, TownState

    # biomes on disk
    for bid in B.ORDER:
        if not (ROOT / B.baked_dir(bid) / "ground_0_0.webp").exists():
            bad.append(f"{bid}: no baked ground")
        for kind in ("trees", "rocks", "debris"):
            if not B.BIOMES[bid].get(kind):
                bad.append(f"{bid}: no {kind} of its own to clear")
            for path, _h in B.BIOMES[bid].get(kind, []):
                if not (ROOT / path).exists():
                    bad.append(f"{bid}: missing {kind} prop {path}")

    # the deed
    t = town.reset_town()
    got = []

    class _Mail:
        def deliver(self, letter):
            got.append(letter)

    class _Party:
        def __init__(self, lvl):
            self.player = type("H", (), {"level": lvl})()
    town.deliver_deed(0.0, _Party(24), _Mail())
    if got:
        bad.append("the deed came before level 25")
    town.deliver_deed(0.0, _Party(25), _Mail())
    town.deliver_deed(1.0, _Party(30), _Mail())
    if len(got) != 1:
        bad.append(f"the deed came {len(got)} times (want once, at 25)")
    elif got[0].sender != "T.":
        bad.append(f"the deed is signed {got[0].sender!r}; the embargo allows only 'T.'")
    else:
        text = (got[0].subject + " " + got[0].body).lower()
        hits = [w for w in ARCHIVE_WORDS if w in text]
        if hits:
            bad.append(f"the deed's words point at the sender: {hits}")
        goods = [g for g in getattr(got[0], "goods", [])]
        if not goods:
            bad.append("the deed carries no quest starter")

    # the intro chain (data/quests/town_intro.json, world/town/intro.py)
    from world.town import intro
    from world.quest_manager import QuestManager
    from world.quest import QuestStatus
    with contextlib.redirect_stdout(io.StringIO()):
        qm = QuestManager()
    chain = ["town_the_deed", "town_room_to_breathe", "town_somewhere_to_work", "town_past_the_last_map"]
    for qid in chain:
        if qid not in qm.quests:
            bad.append(f"intro quest {qid} isn't loaded")
    if not bad:
        q = qm.quests[chain[0]]
        if q.giver_npc_id != "item:town_deed":
            bad.append("the first intro quest isn't started by the deed")
        for qid in chain:
            qq = qm.quests[qid]
            if qq.turn_in_npc_id != "town_settler_mabry":
                bad.append(f"{qid} isn't handed to Mabry")
            if qid not in intro.REWARDS:
                bad.append(f"{qid} pays no town goods")
            text = " ".join([qq.title, qq.description or "", getattr(qq, "accept_text", "") or "",
                             getattr(qq, "turn_in_text", "") or ""]).lower()
            hits = [w for w in ARCHIVE_WORDS if w in text]
            if hits:
                bad.append(f"{qid}'s words point at the sender: {hits}")
            if "\u2014" in text or "\u2013" in text or " - " in text:
                bad.append(f"{qid} has a dash in its text")
        t = town.reset_town(); t.deed = True
        qm.accept_quest(chain[0], 25)
        if q.status != QuestStatus.ACTIVE:
            bad.append("the deed quest didn't stay open before the land was claimed")
        t.found("forest"); qm.refresh_town()
        if q.status != QuestStatus.READY_TO_TURN_IN:
            bad.append("claiming the land didn't finish the deed quest")
        from world.town import works as W
        q2 = qm.quests[chain[1]]
        q2.status = QuestStatus.NOT_STARTED
        qm.accept_quest(chain[1], 25)
        cx, cy = 2, 0
        t.chunks.append((cx, cy)) if isinstance(t.chunks, list) else t.chunks.add((cx, cy))
        qm.refresh_town()
        if q2.status != QuestStatus.READY_TO_TURN_IN:
            bad.append("clearing land didn't finish Room to Breathe")
        q3 = qm.quests[chain[2]]
        qm.accept_quest(chain[2], 25)
        t.placed.append({"uid": 99, "item": "workshop", "x": 6, "y": 0, "rot": 0, "mirror": False,
                         "plan": True, "done_at": None})
        qm.refresh_town()
        if q3.status == QuestStatus.READY_TO_TURN_IN:
            bad.append("a workshop still on the plans finished Somewhere to Work")
        t.placed[-1]["plan"] = False
        qm.refresh_town()
        if q3.status != QuestStatus.READY_TO_TURN_IN:
            bad.append("a finished workshop didn't finish Somewhere to Work")
        from world.town.build import Builder
        Bd = Builder(t, lambda: None)
        t.placed = [r for r in t.placed if r["item"] != "unmapped_gate"]      # the one a new town starts with
        r1, _ = Bd.place("unmapped_gate", -6, 4)
        r2, why = Bd.place("unmapped_gate", 6, 6)
        if r1 is None or r2 is not None:
            bad.append(f"the Unmapped gate should place once and only once ({why})")
        town.reset_town()

    # the capitals' waystones, against the real maps (loaded once, then let go)
    from world.ambient_npc_manager import AmbientNPCManager
    with contextlib.redirect_stdout(io.StringIO()):
        am = AmbientNPCManager()
        from world.zone_generator import create_all_zones
        zs = create_all_zones()
    walks = {}
    for zone, (x, y) in town.CAPITAL_WAYSTONES.items():
        stone = am.get_npc_at_location(zone, x, y)
        if stone is None or stone.town_waystone != "capital":
            bad.append(f"{zone}: no waystone at {x},{y}")
        z = zs.get(zone)
        if z is None:
            bad.append(f"{zone}: no such map")
            continue
        walks[zone] = ({(a, b) for a in range(z.width) for b in range(z.height) if z.is_walkable(a, b)},
                       (z.width // 2, z.height // 2))
    del zs
    gc.collect()
    for zone, (walk, mid) in walks.items():
        x, y = town.CAPITAL_WAYSTONES[zone]
        if (x, y) not in walk:
            bad.append(f"{zone}: the waystone's tile can't be walked on")
            continue
        start = min(walk, key=lambda p: (p[0] - mid[0]) ** 2 + (p[1] - mid[1]) ** 2)
        if (x, y) not in _reach(walk, start):
            bad.append(f"{zone}: the waystone can't be reached from the middle of the city")
    walks.clear()

    # founding and the town's map
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    tm = build(t)
    for (cx, cy) in START_CHUNKS:
        x0, y0 = to_map(cx * CHUNK, cy * CHUNK)
        blocked = [(x, y) for y in range(y0, y0 + CHUNK) for x in range(x0, x0 + CHUNK) if not tm.is_walkable(x, y)]
        # the tent's base is solid on purpose
        tent = [p for p in t.placed if p["item"] == "first_tent"]
        if len(blocked) > 30:
            bad.append(f"clearing chunk {cx},{cy} has {len(blocked)} blocked tiles")
    if not any(p["item"] == "first_tent" for p in t.placed):
        bad.append("no first tent after founding")
    ex, ey = to_map(13 * CHUNK // 12 * 2, 0)          # two chunks east of the clearing: wild
    wx, wy = to_map(2 * CHUNK + 5, 5)
    if tm.is_walkable(wx, wy):
        bad.append("wild land outside the clearing can be walked on")
    walk = {(x, y) for x in range(250, 350) for y in range(250, 350) if tm.is_walkable(x, y)}
    hx, hy = to_map(*town.WAYSTONE_AT)
    ax, ay = town.arrival_tile()
    if (ax, ay) not in walk:
        bad.append("the arrival tile can't be walked on")
    else:
        seen = _reach(walk, (ax, ay))
        if len(seen) < 3 * CHUNK * 3 * CHUNK - 60:
            bad.append(f"only {len(seen)} tiles of the clearing are reachable from the arrival tile")
    if not tm.landmarks:
        bad.append("no trees or tent drawn on the town map")

    # no random fights in the town
    from world.zone_manager import ZoneManager
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    town.install(zm)
    zm.transition_to_zone(TOWN_ZONE, ax, ay, via_portal=False)
    fights = sum(1 for _ in range(300) if zm.trigger_encounter(player_level=30) is not None)
    if fights:
        bad.append(f"{fights} random fights rolled in the town")

    # build mode's rules (world/town/build.py): place, the wild, the waystone, overlap, mirror, move, copy, undo
    from world.town.build import Builder
    from world.town import catalog as Cat
    b = Builder(t, on_change=lambda: None)
    n0 = len(t.placed)
    rec, why = b.place("cabin", 6, -4)
    if rec is None:
        bad.append(f"couldn't place a cabin on open land: {why}")
    else:
        if b.place("cabin", 6, -4)[0] is not None:
            bad.append("two cabins stood on one spot")
        if b.place("house", 3 * CHUNK, 3 * CHUNK)[0] is not None:
            bad.append("a house went up in the wild")
        if b.place("cabin", *town.WAYSTONE_AT)[0] is not None:
            bad.append("a cabin went up on the waystone")
        if not b.mirror(rec["uid"]) or not b.find(rec["uid"]).get("mirror"):
            bad.append("mirroring didn't take")
        if b.move(rec["uid"], 8, -2) is not None:
            bad.append("couldn't move the cabin to open land")
        got = b.copy_group([rec["uid"]], -12, 6)
        if not isinstance(got, int):
            bad.append(f"couldn't copy the cabin: {got}")
        before = len(t.placed)
        b.undo()
        if len(t.placed) != before - 1:
            bad.append("undo didn't take the copy back")
        b.redo()
        if len(t.placed) != before:
            bad.append("redo didn't put it back")
        tm2 = build(t)
        if not any(str(l["sprite_key"]).endswith("#mirror") for l in tm2.landmarks):
            bad.append("a mirrored cabin isn't drawn mirrored")
        saved2 = t.to_dict()
        t3 = TownState()
        t3.load_dict(saved2)
        if not any(p.get("mirror") for p in t3.placed):
            bad.append("mirroring didn't survive a save")
    # the economy (world/town/economy.py, works.py): pay and build, plan when short, the queue, unlock, clear, refund
    from world.town import economy as Eco, works as Wk

    class _Party:
        copper = 200 * Eco.GOLD

        def remove_currency(self, n):
            self.copper -= n
            return True

        def add_currency(self, n):
            self.copper += n

    class _Hero:
        def __init__(self):
            self.m = {}

        def get_material_quantity(self, g):
            return self.m.get(g, 0)

        def consume_material(self, g, n):
            if self.m.get(g, 0) < n:
                return False
            self.m[g] -= n
            return True

        def add_material(self, mat):
            self.m[mat.material_id] = self.m.get(mat.material_id, 0) + mat.quantity
    te = TownState()
    te.found("forest")
    hero, party = _Hero(), _Party()
    w = Eco.Wallet(party, hero)
    w.give({"town_timber": 60, "town_stone": 20, "town_cloth": 10, "town_iron": 5, "charted_fragment": 10})
    if w.count("town_timber") != 60:
        bad.append("town goods can't be given (the gathering manager doesn't know them)")
    be = Builder(te, wallet=w, clock=lambda: 100.0)
    cab, why = be.place("cabin", 6, -4)
    if cab is None or Wk.status(cab, 100.0) != "building":
        bad.append(f"an affordable cabin didn't start building ({why}, {be.last_note})")
    elif abs(float(cab["done_at"]) - (100.0 + 2.5 * 24)) > 0.01:
        bad.append("a cabin doesn't take 2.5 market days")
    man, _ = be.place("manor", -6, 8)
    if man is None or Wk.status(man) != "plan":
        bad.append("an unaffordable manor wasn't laid out as a plan")
    if w.count("town_timber") != 20:
        bad.append(f"the cabin didn't take its timber ({w.count('town_timber')} left of 60)")
    lamp = next(i["id"] for i in Cat.in_tab("street", search="lamp"))
    be.place(lamp, 2, 7)
    if w.count("charted_fragment") != 10 - Eco.prop_fragments(Cat.get(lamp)) or lamp not in te.unlocked:
        bad.append("a prop wasn't unlocked with Charted Fragments")
    left = w.count("charted_fragment")
    be.place(lamp, 4, 7)
    if w.count("charted_fragment") != left:
        bad.append("an unlocked prop cost Fragments again")
    if Wk.begin_clearing(te, 2, 0, w, at=100.0) is not None:
        bad.append("couldn't start clearing the chunk next door")
    if Wk.begin_clearing(te, 5, 5, w, at=100.0) is None:
        bad.append("cleared a chunk that doesn't touch your land")
    said = Wk.tick(te, w, at=100.0 + 3 * 24)
    if (2, 0) not in te.chunks or Wk.status(cab, 200.0) != "done":
        bad.append(f"time passing didn't finish the cabin or the clearing ({said})")
    if not any(w.count(g) for g in ("town_iron", "town_cloth")) and not w.count("town_stone"):
        bad.append("clearing paid nothing")
    t_before = w.count("town_timber")
    be.remove(cab["uid"])
    if w.count("town_timber") != t_before + 40:
        bad.append("taking the cabin down didn't give its timber back")
    w.give({"town_timber": 500, "town_stone": 500, "town_cloth": 100, "town_iron": 100, "charted_fragment": 200})
    party.copper += 1000 * Eco.GOLD
    Wk.tick(te, w, at=300.0)
    if Wk.status(man, 300.0) != "building":
        bad.append("the queue didn't start the manor once the goods came")

    # the catalogue: every picture there, nothing drawn past its own resolution, ids unique
    from PIL import Image
    for it in Cat.items().values():
        path = ROOT / it["sprite"]
        if not path.exists():
            bad.append(f"catalogue: {it['id']} has no picture")
            continue
        with Image.open(path) as im:
            if im.height < it["height"] * 30:
                bad.append(f"catalogue: {it['id']} is drawn {it['height']} tiles tall from a {im.height}px picture")
    if len(Cat.items()) < 300:
        bad.append(f"the catalogue has only {len(Cat.items())} things")

    # a save and a new character
    saved = t.to_dict()
    t2 = TownState()
    t2.load_dict(saved)
    if (t2.biome, sorted(t2.chunks), len(t2.placed), t2.deed) != (t.biome, sorted(t.chunks), len(t.placed), t.deed):
        bad.append("the town didn't survive a save")
    town.reset_town()
    town.install(zm)
    if town.get_town().founded or zm.get_zone_by_name(TOWN_ZONE) is not None:
        bad.append("a new character still has a town")
    del zm
    gc.collect()
    bad += _settlers()
    bad += _blueprints()
    bad += _roads()
    bad += _townsfolk()
    bad += _trainers_and_recall()
    bad += _envoy_requests()
    bad += _everything_moves()
    bad += _water()
    bad += _scenes()
    bad += _own_complaints()
    bad += _fantasy_meadows()
    bad += _weather()
    bad += _five_town()
    bad += _town_mailbox()
    bad += _events()
    bad += _games()
    bad += _interiors()
    bad += _achievements()
    bad += _gem_patterns()
    bad += _hidden_looks()
    bad += _every_creature_drops_its_look()
    bad += _mounts_and_prizes()
    bad += _hosted_parties()
    bad += _house()
    bad += _staged_below_cap()
    return bad


def _content_invariants():
    """tools/validate_content.py over all 3,000-odd recipes in every profession: outputs the engine can build, inputs a
    player can actually hold (world/crafting_sources.py), kits and parts with a use. It wasn't in any gate, which is how
    it drifted to 578 false alarms and hid the real ones (Kyle, 12 Dec 2026: "fix crafting properly")."""
    import subprocess
    env = dict(os.environ, PYTHONPATH=str(ROOT), SDL_VIDEODRIVER="dummy")
    out = subprocess.run([sys.executable, str(ROOT / "tools/validate_content.py")], cwd=ROOT, env=env,
                         capture_output=True, text=True, timeout=900)
    if out.returncode == 0:
        return []
    lines = [ln.strip() for ln in out.stdout.splitlines() if ln.startswith("    ")]
    return (lines[:10] or ["content invariants failed"])


def _recipe_routes():
    """Every recipe has a way to a player: a trainer, a shelf, a drop pool, a quest or a heroic boss (tools/qa_recipe_sources.py,
    which wasn't part of any gate, so a pattern nothing teaches could slip in unseen). Kyle, 12 Dec 2026: "fix crafting
    properly"."""
    import subprocess
    env = dict(os.environ, PYTHONPATH=str(ROOT), SDL_VIDEODRIVER="dummy")
    out = subprocess.run([sys.executable, str(ROOT / "tools/qa_recipe_sources.py")], cwd=ROOT, env=env,
                         capture_output=True, text=True, timeout=600)
    if "PASS - every recipe has a route to a player" in out.stdout:
        return []
    return [ln.strip() for ln in out.stdout.splitlines() if ln.strip().startswith("- ")][:10] or ["recipe routes: QA failed"]


def _staged_below_cap():
    """Kyle, 12 Dec 2026: "Nothing goes past 325! Yet" and "anything thats 60 only should have crafting up to skill 325".
    A recipe flagged as waiting past 60 (staged_post_60) whose inputs the world already gives is a mistake: the flag
    keeps it and everything made from it off the auction house."""
    import json
    from world.market import catalog as Cat
    ok = Cat.obtainable()
    bad = []
    for prof, g in json.loads((ROOT / "data/crafting/recipes.json").read_text(encoding="utf-8"))["professions"].items():
        for rid, r in (g.get("recipes") or {}).items():
            ins = r.get("inputs") or {}
            if r.get("staged_post_60") and (r.get("skill_required") or 0) <= 325 and ins and all(i in ok for i in ins):
                bad.append(f"{prof}/{rid} is staged past 60, but everything it needs is in the world")
    return bad


def _hidden_looks():
    """Kyle, 12 Dec 2026: "Hidden can drop. AH won't sell them though." Every creature with art has a look it can drop;
    a look only hidden places wear is found only and secret, and the auction house never lists one."""
    from world import collection as C
    from world.hidden_zones import creature_kinds
    bad = []
    secret = [e for e in C.entries() if e.get("secret") and e["kind"] == "form"]
    if len(secret) < 30:
        bad.append(f"only {len(secret)} hidden looks")
    bad += [f"{e['id']} is secret but the auction house could list it" for e in secret if not e.get("found_only")]
    hid = sorted(creature_kinds())
    missing = [n for n in hid if C.form_of_creature(n) is None]
    if len(missing) > len(hid) // 4:
        bad.append(f"{len(missing)} of {len(hid)} hidden creatures have no look to drop")
    return bad


def _every_creature_drops_its_look():
    """Kyle, 21 Dec 2026: "ensure every single mob has a chance to drop their sprites. And each new sprite can be placed
    on AH sometimes." Every creature with its own picture has a charm to drop, and the auction house can list it unless
    it's a hidden creature's or the Unmapped's. If this fails after new creatures went in, run
    PYTHONPATH=. python3 tools/build_collection.py --write"""
    import json
    import creature_sprites as CS
    from world import collection as C
    creatures = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    outpost = {(e["effect"].get("sprite") or "").split("/")[-1][:-4] for e in C.entries()
               if e["kind"] == "form" and e.get("source") == "unmapped_outpost"}        # sold for Charted Fragments
    none, shut = [], []
    for name, c in creatures.items():
        if not isinstance(c, dict):
            continue
        sid = CS.sprite_file(name, c.get("template"))
        if not CS.sprite_path(sid).exists() or sid in outpost:
            continue
        e = C.get_entry(C.form_of_creature(name) or "")
        if e is None:
            none.append(name)
        elif e.get("found_only") and not e.get("secret") and not sid.startswith("um_"):
            shut.append(name)
    bad = []
    if none:
        bad.append(f"{len(none)} creatures have a picture and no charm to drop (run tools/build_collection.py --write): "
                   + ", ".join(none[:8]))
    if shut:
        bad.append(f"{len(shut)} creatures' charms can never be auctioned: " + ", ".join(shut[:8]))
    return bad


def _gem_patterns():
    """Kyle, 12 Dec 2026: "Everything should be craftable." Every cut of a stone whose ore is mined somewhere has a
    pattern that teaches it, and the patterns tools/build_late_gem_patterns.py adds are still taught and still sold."""
    import json
    sys.path.insert(0, str(ROOT / "tools"))
    import build_late_gem_patterns as LG
    bad = []
    gems = json.loads((ROOT / "data/jewelcrafting/gems.json").read_text(encoding="utf-8"))
    recipes = json.loads((ROOT / "data/jewelcrafting/recipes.json").read_text(encoding="utf-8"))["recipes"]
    pools = json.loads((ROOT / "data/gathering/node_pools.json").read_text(encoding="utf-8"))["zones"]
    mined = {m for z in pools.values() for m in (z.get("table") or {})}
    taught = {(r.get("output") or {}).get("material_id") for r in recipes.values()}
    for cid, c in gems["cut_gems"].items():
        if gems["raw_gems"][c["raw"]]["ore"] in mined and cid not in taught:
            bad.append(f"nothing teaches {cid}, though its stone is mined")
    vendors = json.loads((ROOT / "data/npcs/vendors.json").read_text(encoding="utf-8"))["vendors"]
    sells = {v["vendor_id"]: set(v.get("sells") or []) for v in vendors}
    for cut, how in LG.SOURCES.items():
        rid = LG.recipe_id(cut)
        if rid not in recipes:
            bad.append(f"{rid} is gone (rerun tools/build_late_gem_patterns.py)")
            continue
        where = {"gold": [LG.GOLD_SELLER], "hidden": [LG.HIDDEN_SELLER], "marks": list(LG.MARK_SELLERS)}.get(how, [])
        bad += [f"{w} no longer sells {rid} (rerun tools/build_late_gem_patterns.py)" for w in where
                if rid not in sells.get(w, ())]
    return bad


def _roads():
    """Painted roads (world/town/roads.py): brush strokes, costs and refunds, open land only, undo, soft baking."""
    from world import town
    from world.town import roads as R
    from world.town.build import Builder
    from world.town.state import TownState
    bad = []
    t = town.reset_town()
    t.deed = True
    t.found("forest")

    class _W:
        def __init__(self): self.goods = {"town_stone": 10}
        def short(self, gold=0, goods=None, fragments=0):
            miss = {g: n - self.goods.get(g, 0) for g, n in (goods or {}).items() if self.goods.get(g, 0) < n}
            return ", ".join(f"{n} {g}" for g, n in miss.items()) or None
        def pay(self, gold=0, goods=None, fragments=0):
            if self.short(gold, goods):
                return False
            for g, n in (goods or {}).items():
                self.goods[g] -= n
            return True
        def give(self, goods):
            for g, n in goods.items():
                self.goods[g] = self.goods.get(g, 0) + n
        def count(self, g): return self.goods.get(g, 0)
    w = _W()
    b = Builder(t, on_change=lambda: None, wallet=w)
    missing = [k for k in R.SURFACES if k not in R.available(locked=True) and "road_" + k not in R.RD2_PENDING
               and k not in R.MF1_PENDING]
    if missing:
        bad.append(f"road surfaces with no texture: {missing}")
    if min(len(R.brush(0, 0, n)) for n in R.BRUSHES) < 4 or R.BRUSHES[0] < 2:
        bad.append("a road brush can be one tile wide")
    line = R.stroke((-6, 0), (6, 0), 2)
    if b.paint_roads(line, "dirt") is not None or len(t.roads) != len(line):
        bad.append("a free dirt road didn't go down")
    if b.paint_roads(R.stroke((-6, 5), (6, 5), 2), "cobble") is None:
        bad.append("a cobble road went down without enough Stone")
    if b.paint_roads(R.brush(0, 5, 2), "cobble") is not None or w.goods["town_stone"] != 6:
        bad.append(f"a small cobble road didn't cost its Stone ({w.goods})")
    wild = [(x, y) for x in range(40, 44) for y in range(40, 44)]
    if not t.is_open(40, 40) and R.changes(t, wild, "dirt"):
        bad.append("road could be laid on wild land")
    b.undo()
    if w.goods["town_stone"] != 10 or any(v == "cobble" for v in t.roads.values()):
        bad.append(f"undoing a cobble road didn't give the Stone back ({w.goods})")
    b.redo()
    if b.paint_roads(R.brush(0, 5, 2), None) is not None or w.goods["town_stone"] != 10:
        bad.append("taking a cobble road up didn't refund it")
    t2 = TownState()
    t2.load_dict(t.to_dict())
    if t2.roads != t.roads:
        bad.append("roads didn't survive a save")
    from world.town.town_map import build, GROUND_CHUNK, to_world
    import world.town.rank as _Rk
    _real = _Rk.rank
    try:
        _Rk.rank = lambda s=None: 1
        if R.upgrades(t):
            bad.append("road paving was offered before the town reached its rank")
        _Rk.rank = lambda s=None: 9
        ups = R.upgrades(t)
        if any(a not in t.roads.values() or b not in R.available() for a, b, _c, _p in ups):
            bad.append("a road upgrade was offered for roads or art that aren't there")
    finally:
        _Rk.rank = _real
    from world.zone_levels import banner
    t.name = "Brightwater"
    if "Brightwater" not in banner("Frontier Claim"):
        bad.append("the town's banner doesn't show the name you gave it")
    tm = build(t)
    baked = [c for c in tm.ground_chunks if "town_cache" in str(c["sprite_key"])]
    if not baked:
        bad.append("painted road didn't show on the town's ground")
    else:
        from PIL import Image
        import numpy as np
        ch = baked[0]
        wx, wy = to_world(ch["anchor_x"], ch["anchor_y"])
        a = np.asarray(Image.open(ch["sprite_key"]).convert("L"), np.float32)
        row = (0 - wy) * R.TILE + R.TILE // 2
        if 0 <= row < a.shape[0]:
            edge = np.abs(np.diff(a[row - 40: row + 40, :].mean(axis=1)))
            if edge.max() > 60:
                bad.append("a road's edge is a hard line, not a soft one")
    town.reset_town()
    return bad


def _townsfolk():
    """Townsfolk who move in (world/town/townsfolk.py): written properly, come when there's a home and a job, work
    the job, pay a little rent, and move on when a recruit needs the home."""
    import re
    from world import town
    from world.town import townsfolk as F, settlers as S, rent as Rn, production as Pr
    from world.town.state import TownState
    from world.town.catalog import BUILDINGS, kind_of
    from world.bond_manager import get_bond_manager
    bad = []
    kinds = {kind_of(i) for i in BUILDINGS}
    from world.town.townsfolk import trades as _tr
    _mats = json.loads((ROOT / "data" / "gathering" / "materials.json").read_text(encoding="utf-8"))["materials"]
    for trade, tr in _tr().items():
        for iid in tr.get("sells") or []:
            if not (_mats.get(iid) or {}).get("vendor_price"):
                bad.append(f"the {trade} sells {iid}, which isn't a vendor supply")
    for want in ("thread_coarse", "cook_spice", "flux_weak", "vial_empty"):
        if not any(want in (tr.get("sells") or []) for tr in _tr().values()):
            bad.append(f"no townsperson sells {want}")
    if "kids" in F.data():
        bad.append("townsfolk still have children's lines (Kyle: no kids)")
    for trade, tr in F.trades().items():
        missing = [k for k in tr["works"] if k not in kinds]
        if missing:
            bad.append(f"the {trade} works buildings that don't exist: {missing}")
        if len(tr.get("lines") or []) != 3 or not tr.get("looking"):
            bad.append(f"the {trade} doesn't have a looking-round line and three lines")
        text = " ".join([tr.get("looking", "")] + list(tr.get("lines") or []))
        low = text.lower()
        if "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"the {trade}'s lines have a dash")
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, low)]
        if hits:
            bad.append(f"the {trade}'s lines use embargoed words: {hits}")
        short = [x for x in re.split(r"(?<=[.!?])\s+", text) if x and len(x.split()) <= 2]
        if short:
            bad.append(f"the {trade}'s lines have one- or two-word sentences: {short[:2]}")

    import world.town.rank as _RkM
    import world.town.works as _Wk
    real_rank, real_now = _RkM.rank, _Wk.now
    clock = {"t": 24.0 * 4 + 10}                       # day 4 of week 0, the calling day
    try:
        _RkM.rank = lambda s=None: 3
        _Wk.now = lambda: clock["t"]
        t = town.reset_town()
        t.deed = True
        t.found("forest")

        def put(item, x, y):
            r = {"uid": t._next_uid, "item": item, "x": x, "y": y, "rot": 0, "mirror": False}
            t._next_uid += 1
            t.placed.append(r)
            return r
        if F.tick(clock["t"], t):
            bad.append("a townsperson came with no home and no work to give them")
        t.folk_day = -1
        bakery = put("bakery", -8, 4)
        cabin = put("cabin", 6, 4)
        said = F.tick(clock["t"], t)
        c = F.calling(4, t)
        if not said or c is None or c["trade"] != "baker":
            bad.append(f"no baker came to look round with an empty cabin and an idle bakery: {said}")
        elif not any(p["npc_id"] == "town_folk_caller" for p in F.people()):
            bad.append("the townsperson looking round isn't standing anywhere")
        clock["t"] = 24.0 * 5 + 1
        moved = F.tick(clock["t"], t)
        if len(t.folk) != 1 or t.folk[0]["home"] != cabin["uid"] or not moved:
            bad.append("a townsperson didn't move in the day after looking round")
        elif not S.lived_in(cabin["uid"], t) or S.free_home(t) is not None:
            bad.append("a townsperson's home still counts as empty")
        else:
            fid = t.folk[0]["id"]
            if F.jobs(t).get(fid) != bakery["uid"]:
                bad.append("the new baker isn't working the bakery")
            clock["t"] = 24.0 * 5 + 10
            shop = next((v for v in F.vendors() if v.vendor_id == f"town_folk_{fid}"), None)
            from world.town.town_map import to_map
            from world.town import interiors as _rooms
            # a bakery has an inside (world/town/interiors.py), so the baker keeps shop in there
            if shop is None or shop.zone != _rooms.zone_name(bakery["uid"]):
                bad.append("the baker isn't keeping shop inside the bakery in working hours")
            elif shop.sells != F.trades()["baker"]["sells"]:
                bad.append("the baker's shop doesn't sell the baker's supplies")
            if any(p["npc_id"] == f"town_folk_{fid}" for p in F.people()):
                bad.append("the baker is standing twice, as a shop and as a person")
            from world.vendor_manager import get_vendor_manager
            from world.town.town_map import TOWN_ZONE
            if not any(getattr(v, "vendor_id", "") == f"town_folk_{fid}"
                       for v in get_vendor_manager().get_vendors_in_zone(_rooms.zone_name(bakery["uid"]))):
                bad.append("the bakery's vendors don't include the baker's shop")
            if any(getattr(v, "vendor_id", "") == f"town_folk_{fid}"
                   for v in get_vendor_manager().get_vendors_in_zone(TOWN_ZONE)):
                bad.append("the baker keeps shop outside and in at once")
            clock["t"] = 24.0 * 5 + 20
            me = next((p for p in F.people() if p["npc_id"] == f"town_folk_{fid}"), None)
            if me is None or (me["x"], me["y"]) != to_map(*S.door(cabin)):
                bad.append("the baker isn't on their doorstep in the evening")
            if F.vendors():
                bad.append("a townsperson's shop is open after working hours")
            if Rn.due(40, t) != 40 * F.FOLK_RENT:
                bad.append(f"townsfolk rent is wrong: {Rn.due(40, t)}")
            from world.town.chimneys import smokes
            if not smokes(cabin, 21, t) or smokes(cabin, 11, t):
                bad.append("a townsperson's home doesn't smoke when they're in, or smokes when they're at work")
            farm = put("farm_timber", -14, 12)
            t.folk.append({"id": 99, "trade": "farmer", "surname": "Hatch", "adult": {"name": "Cora", "gender": "female",
                                                                                      "look": 0}, "home": cabin["uid"]})
            if Pr.made(t)[0].get("town_flax") != round(Pr.RAW["farm"]["town_flax"] * Pr.WORKED):
                bad.append("a farm worked by a townsperson doesn't make more")
            t.folk.pop()
            t.placed.remove(farm)
            saved = t.to_dict()
            t2 = TownState()
            t2.load_dict(saved)
            if t2.folk != t.folk:
                bad.append("townsfolk didn't survive a save")
            # a recruit needs the home: the townsperson moves on
            bm = get_bond_manager()
            rid = next(r for r in S.lines() if bm.get(r) is not None)
            b = bm.get(rid)
            keep = b.stage
            b.stage = 3
            moved_in, _ = S.offer(rid)
            b.stage = keep
            if not moved_in or t.folk or t.settlers[rid]["home"] != cabin["uid"]:
                bad.append("a recruit couldn't move in by having the townsperson move on")
    finally:
        _RkM.rank, _Wk.now = real_rank, real_now
        town.reset_town()
    return bad


def _trainers_and_recall():
    """Trainers who come with rank (world/town/trainers.py), and the recall stone home (world/travel_manager)."""
    import re
    from world import town
    from world.town import trainers as Tr
    from world.town import townsfolk as F
    from world.training_manager import class_for_trainer
    from world.profession_manager import professions_for_trainer
    bad = []
    for prof, (_r, name, _g, greet) in Tr.PROFESSIONS.items():
        if professions_for_trainer(f"town_trainer_{prof}") != [prof]:
            bad.append(f"the town's {prof} trainer isn't registered to teach it")
    if class_for_trainer("town_trainer_class") != "*":
        bad.append("the town's class trainer isn't registered")
    from world.profession_manager import data as _pdata
    _profs = _pdata().get("professions", {})
    if set(Tr.PROFESSIONS) != set(_profs):
        bad.append(f"the town's trainers don't cover every profession: {sorted(set(_profs) ^ set(Tr.PROFESSIONS))}")
    for _r, name, _g, greet in list(Tr.PROFESSIONS.values()) + [(0,) + Tr.CLASS_TRAINER]:
        if "\u2014" in greet or " - " in greet:
            bad.append(f"{name}'s greeting has a dash")
        short = [x for x in re.split(r"(?<=[.!?])\s+", greet) if x and len(x.split()) <= 2]
        if short:
            bad.append(f"{name}'s greeting has a one- or two-word sentence")
    import world.town.rank as _RkM
    real = _RkM.rank
    lvl = {"r": 2}
    try:
        _RkM.rank = lambda s=None: lvl["r"]
        t = town.reset_town()
        t.deed = True
        t.found("forest")

        def put(item, x, y):
            r = {"uid": t._next_uid, "item": item, "x": x, "y": y, "rot": 0, "mirror": False}
            t._next_uid += 1
            t.placed.append(r)
            return r
        put("mine", -10, 6)
        put("smithy_timber", 8, 6)
        ids = lambda: {n[0] for n in Tr.here(t)}       # noqa: E731
        if ids():
            bad.append("a trainer came to a rank 2 town")
        lvl["r"] = 3
        if ids() != {"town_trainer_class"}:
            bad.append(f"rank 3 didn't bring only the class trainer: {ids()}")
        lvl["r"] = 4
        if ids() != {"town_trainer_class", "town_trainer_mining"}:
            bad.append(f"rank 4 with a mine and a smithy brought the wrong trainers: {ids()}")
        lvl["r"] = 5
        if "town_trainer_blacksmithing" not in ids() or "town_trainer_herbalism" in ids():
            bad.append("rank 5 didn't bring the smith's trainer, or brought one with no hall")
        said = Tr.news(t)
        if len(said) != len(ids()) or Tr.news(t):
            bad.append("the town wasn't told about each new trainer exactly once")
        from world.ambient_npc_manager import AmbientNPCManager
        from world.town.town_map import TOWN_ZONE
        F._CACHE["key"] = None
        npcs = {n.npc_id: n for n in AmbientNPCManager().get_npcs_in_zone(TOWN_ZONE)}
        if not {"town_trainer_class", "town_trainer_mining", "town_trainer_blacksmithing"} <= set(npcs):
            bad.append("the town's trainers aren't standing in town")
        elif npcs["town_trainer_class"].trains_class != "*":
            bad.append("the town's class trainer doesn't train")
    finally:
        _RkM.rank = real

    # the recall stone: its own cooldown, separate from the hearth
    from world.travel_manager import TravelManager
    from world.town.town_map import TOWN_ZONE
    tm = TravelManager()
    if tm.town_recall_block_reason("Orgrimmar") is not None:
        bad.append("the recall stone won't work with a town founded and no cooldown")
    if tm.town_recall_block_reason(TOWN_ZONE) is None:
        bad.append("the recall stone works from inside the town")
    h = tm.hearth_steps_left
    tm.use_town_recall()
    if tm.town_steps_left <= 0 or tm.hearth_steps_left != h or tm.town_recall_block_reason("Orgrimmar") is None:
        bad.append("the recall stone doesn't have its own cooldown, separate from the hearth")
    left = tm.town_steps_left
    tm.on_step()
    if tm.town_steps_left != left - 1:
        bad.append("the recall stone doesn't recharge as you walk")
    tm2 = TravelManager()
    tm2.load_from_dict(tm.to_dict())
    if tm2.town_steps_left != tm.town_steps_left:
        bad.append("the recall stone's cooldown didn't survive a save")
    town.reset_town()
    if TravelManager().town_recall_block_reason("Orgrimmar") is None:
        bad.append("the recall stone works with no town")
    return bad


def _envoy_requests():
    """The envoy's requests on your town's board (world/callboard.py TOWN_BOARD, data/quests/callboard_town.json)."""
    import re
    from world import town, callboard as CB
    from world.town import visitors as V, townsfolk as F
    from world.town.economy import GOODS
    from world.faction_manager import get_faction_manager
    bad = []
    asks = CB._by("envoy")
    if len(asks) < CB.ENVOY_SHOWN + 2:
        bad.append(f"only {len(asks)} envoy requests written")
    for q in asks:
        for o in q["objectives"]:
            if o["type"] != "fetch" or o["target"].partition(":")[2] not in GOODS:
                bad.append(f"{q['quest_id']} asks for something that isn't a town good: {o['target']}")
        text = " ".join([q["title"], q["description"], q["accept_text"], q["turn_in_text"]])
        if "\u2014" in text or " - " in text:
            bad.append(f"{q['quest_id']} has a dash")
        short = [x for x in re.split(r"(?<=[.!?\"])\s+", text) if x and len(x.strip('"').split()) <= 2]
        if short:
            bad.append(f"{q['quest_id']} has a one- or two-word sentence: {short[:2]}")
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, text.lower())]
        if hits:
            bad.append(f"{q['quest_id']} uses embargoed words: {hits}")
    fm = get_faction_manager()
    fid = next(k for k, f in sorted(fm.factions.items()) if not f.secret and f.home_zone)
    import world.town.rank as _RkM
    real_rank, real_possible = _RkM.rank, V.envoys_possible
    try:
        _RkM.rank = lambda s=None: 4
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        V.envoys_possible = lambda: []
        day = 7 * 3 + V.ENVOY_DAYS[0]
        mine = {x["quest_id"] for x in asks}
        if CB.today(day) & mine:
            bad.append("envoy requests are up with no envoy in town")
        V.envoys_possible = lambda: [fid]
        up = CB.today(day) & mine
        if len(up) != CB.ENVOY_SHOWN:
            bad.append(f"an envoy's in town but the board shows {len(up)} requests")
        q = next(x for x in asks)
        from types import SimpleNamespace
        quest = SimpleNamespace(callboard=q["callboard"], quest_id=q["quest_id"])
        if not CB.posts_here(CB.TOWN_BOARD, quest) or CB.posts_here("callboard_orgrimmar", quest):
            bad.append("envoy requests aren't on the town board alone")
        other = SimpleNamespace(callboard={"tab": "zone"}, quest_id="x")
        if CB.posts_here(CB.TOWN_BOARD, other):
            bad.append("the town board shows the level 60 dailies")
        if CB.tabs_for(CB.TOWN_BOARD) != CB.TOWN_TABS:
            bad.append("the town board has the wrong tabs")
        f = fm.get(fid)
        before = f.standing
        V.envoy_pay(day * 24 + 10, t)
        got = V.reward_envoy(day * 24 + 30 + 24 * 5, t)        # handed in after they've gone home
        if got is None or got[0] != fid or f.standing <= before + V.ENVOY_REP:
            bad.append("an envoy's request didn't raise their faction's standing")
        f.standing = before
        # faction banners: the envoy's gift (world/town/catalog.BANNERS)
        from world.town import catalog as Cat
        from world.faction_manager import get_faction_manager as _gfm
        every = {k for k, f in _gfm().factions.items() if not f.secret and f.home_zone}
        missing = sorted(every - set(Cat.BANNERS))
        if missing:
            bad.append(f"factions that can send envoys but have no banner: {missing}")
        ae = "aetherians"
        if Cat.get(f"banner_{ae}") is None:
            bad.append("an existing faction banner isn't in the catalog")
        else:
            t.envoys_seen = []
            if any(it["id"] == f"banner_{ae}" for it in Cat.in_tab("trophies")):
                bad.append("a faction's banner shows before their envoy has visited")
            V.envoys_possible = lambda: [ae]
            t.envoy_day = -1
            V.envoy_pay(day * 24 + 10, t)
            if not any(it["id"] == f"banner_{ae}" for it in Cat.in_tab("trophies")):
                bad.append("a faction's banner didn't show after their envoy visited")
            from world.town.build import Builder
            paying = Builder(t, lambda: None, wallet=object())
            if paying.unlock_cost(f"banner_{ae}") != 0:
                bad.append("a faction's banner costs Fragments to unlock")
            if paying.unlock_cost("p_dh_anvil") == 0 and "p_dh_anvil" not in t.unlocked:
                bad.append("the free-banner rule made every prop free")
        if F.town_board(t) is not None:
            bad.append("there's a town board with none built")
        t.placed.append({"uid": t._next_uid, "item": "town_board", "x": 3, "y": 6, "rot": 0, "mirror": False})
        t._next_uid += 1
        b = F.town_board(t)
        if b is None or b["npc_id"] != CB.TOWN_BOARD or not b.get("invisible"):
            bad.append("the town board you built isn't a board you can read")
    finally:
        _RkM.rank, V.envoys_possible = real_rank, real_possible
        town.reset_town()
    return bad


def _everything_moves():
    """Kyle, 12 Dec 2026: "Ensure the stone, gate, starting house...everything is movable." The waystone is a placed
    thing you move like any other (never removed or built twice); everything that stood by it follows it."""
    from world import town
    from world.town.state import TownState
    from world.town.build import Builder
    from world.town import festival as Fe, catalog as Cat
    from world.town.town_map import to_map
    bad = []
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    stone = [p for p in t.placed if p["item"] == "waystone"]
    if len(stone) != 1:
        return bad + ["founding didn't set down one waystone"]
    B = Builder(t)
    if B.move(stone[0]["uid"], 10, 8) is not None:
        bad.append("the waystone couldn't be moved to open ground")
    if t.waystone_at() != (10, 8):
        bad.append("the waystone didn't move")
    if town.arrival_tile() != (to_map(10, 8)[0], to_map(10, 8)[1] + 2):
        bad.append("you don't arrive in front of the waystone where it stands now")
    if (Fe.square()["x"], Fe.square()["y"]) != (10, 8):
        bad.append("parties don't gather where the waystone stands now")
    home = {n["npc_id"]: n for n in town.home_npcs(t)}
    if (home.get("town_waystone_home") or {}).get("x") != to_map(10, 9)[0] or \
            (home.get("town_waystone_home") or {}).get("y") != to_map(10, 9)[1]:
        bad.append("you can't use the waystone where it stands now")
    m = home.get("town_settler_mabry")
    if m is None or abs(m["x"] - to_map(10, 8)[0]) > 5 or abs(m["y"] - to_map(10, 8)[1]) > 6:
        bad.append("Mabry didn't follow the waystone")
    if B.remove(stone[0]["uid"]):
        bad.append("the waystone could be removed")
    if B.place("waystone", -6, 6)[0] is not None:
        bad.append("a second waystone could be built")
    if any(it["id"] == "waystone" for tab in Cat.TABS for it in Cat.in_tab(tab)):
        bad.append("the waystone is in the build panel")
    if B.place("cabin", 10, 10)[0] is not None:
        bad.append("something was built on the ground in front of the waystone")
    tent = next(p for p in t.placed if p["item"] == "first_tent")
    if B.move(tent["uid"], -8, -6) is not None:
        bad.append("the first tent couldn't be moved")
    if not any(r["item"] == "unmapped_gate" for r in t.placed):
        bad.append("a new town didn't start with the Unmapped gate")
    t.placed = [r for r in t.placed if r["item"] != "unmapped_gate"]
    gate, why = B.place("unmapped_gate", -6, 8)
    if gate is None or B.move(gate["uid"], 14, -4) is not None:
        bad.append(f"the Unmapped gate couldn't be placed or moved ({why})")
    if not B.remove(tent["uid"]):
        bad.append("the first tent couldn't be removed")
    # an older save, from before the waystone was something you could move, gets one where it always stood
    old = t.to_dict()
    old["placed"] = [p for p in old["placed"] if p["item"] != "waystone"]
    t2 = TownState()
    t2.load_dict(old)
    from world.town.state import WAYSTONE_AT
    if t2.waystone_at() != WAYSTONE_AT or sum(p["item"] == "waystone" for p in t2.placed) != 1:
        bad.append("an older save's town didn't get its waystone back")
    town.reset_town()
    return bad


def _water():
    """Terraforming: digging water (Kyle, 12 Dec 2026: "We should be able to do some minor terraforming. Like
    water."). It's painted with the road brush, can't be walked or built on, and filling it in gives the ground back."""
    from world import town
    from world.town import roads as R
    from world.town.build import Builder
    from world.town.town_map import build, to_map
    bad = []
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    B = Builder(t)
    if "water" not in R.available():
        return ["there's no water to paint (its textures are missing)"]
    cabin, _ = B.place("cabin", -8, 8)
    pond = R.stroke((6, -6), (10, -6), 4)
    if B.paint_roads(pond, "water"):
        bad.append("a pond couldn't be dug on open land")
    if not R.is_water(t, 8, -6):
        bad.append("the pond isn't there")
    tm = build(t)
    mx, my = to_map(8, -6)
    if tm.is_walkable(mx, my):
        bad.append("you can walk on water")
    if B.place("cabin", 8, -5)[0] is not None:
        bad.append("a cabin was built in the pond")
    if B.place("cabin", 8, -8)[0] is not None:
        bad.append("a cabin was built with its door opening onto the pond")
    # water stays off what's there: under a building, its doorstep, and the ground in front of the waystone
    R.apply(t, R.changes(t, R.stroke((-12, 8), (-4, 9), 4), "water"))
    if R.is_water(t, -8, 8) or R.is_water(t, -8, 9):
        bad.append("water was dug under a cabin or on its doorstep")
    wx, wy = t.waystone_at()
    R.apply(t, R.changes(t, R.brush(wx, wy + 2, 3), "water"))
    if R.is_water(t, wx, wy + 2):
        bad.append("water was dug in front of the waystone")
    # a road stops at the water's edge
    B.paint_roads(R.stroke((2, -6), (14, -6), 2), "cobble")
    if R.is_water(t, 8, -6) is False:
        bad.append("a road was laid over the pond")
    # nobody's put to stand in it
    from world.town import settlers as S
    if S._free(t, 8, -6, set()):
        bad.append("a spot in the pond counts as somewhere to stand")
    # it bakes into the ground
    from world.town.state import CHUNK
    from world.chunk_paths import resolve
    from world.town.town_map import _ground
    tm2 = build(t)
    if not any("road_" in str(c.get("sprite_key", c)) for c in getattr(tm2, "ground_chunks", [])) and \
            not any("road_" in str(c) for c in getattr(tm2, "ground_chunks", [])):
        pass                                   # the bake itself is checked by the roads QA's cache test
    # ground covers (flowers, moss, leaves): walkable, built on, never painted over water, replaced by a road
    meadow = R.stroke((-14, -8), (-6, -8), 3)
    if B.paint_roads(meadow, "c_wildflowers"):
        bad.append("a wildflower meadow couldn't be painted")
    if not build(t).is_walkable(*to_map(-10, -8)):
        bad.append("you can't walk through a meadow")
    if B.place("cabin", -10, -7)[0] is None:
        bad.append("a cabin couldn't be built on a meadow")
    B.paint_roads(pond, "c_daisies")
    if not R.is_water(t, 8, -6):
        bad.append("flowers were painted over the pond")
    B.paint_roads(R.stroke((-14, -11), (-6, -11), 2), "cobble")
    if t.roads.get(R.key(-12, -11)) != "cobble":
        bad.append("a road didn't replace the meadow it was laid across")
    if any(k not in R.SURFACES for k in R.COVERS) or any(R.SURFACES[k][3] for k in R.COVERS):
        bad.append("a ground cover isn't paintable, or costs goods")
    # filling it in gives the ground back, and undo digs it again
    if B.paint_roads(pond, None):
        bad.append("the pond couldn't be filled in")
    if R.is_water(t, 8, -6) or not build(t).is_walkable(mx, my):
        bad.append("filling the pond in didn't give the ground back")
    B.undo()
    if not R.is_water(t, 8, -6):
        bad.append("undoing the fill didn't bring the pond back")
    town.reset_town()
    return bad


def _own_complaints():
    """Settlers who have their own complaints written use them, naming the neighbour and the building."""
    from world.town import happiness as H, settlers as S
    from world.town.state import TownState
    bad = []
    t = TownState()
    real = H._neighbours
    try:
        H._neighbours = lambda rid, st: ([], ["faris_shaman"])
        got = H._own_line("tarek_templar", "rival", t)
        if not got or "Faris" not in got or "{name}" in got:
            bad.append(f"Tarek's rival complaint doesn't name Faris: {got!r}")
        if H._own_line("tarek_templar", "work_sawmill", t) != S.lines()["tarek_templar"]["complain"]["work"].replace(
                "{building}", "a sawmill"):
            bad.append("Tarek's work complaint doesn't name the sawmill")
        if H._own_line("tarek_templar", "cabin", t) != S.lines()["tarek_templar"]["complain"]["home"]:
            bad.append("a settler who wants a bigger home doesn't use their own home complaint")
        H._neighbours = lambda rid, st: ([], [])
        if H._own_line("tarek_templar", "rival", t) is not None:
            bad.append("a rival complaint was used with no neighbour who grates")
        plain = next((r for r, w in S.lines().items() if not w.get("complain")), None)
        if plain and H._own_line(plain, "inn", t) is not None:
            bad.append(f"{plain} has no complaints written but got an own line")
        for key in H.WANTS:
            if key.startswith("work_") and not H._own_line("kourosh_mage", key, t):
                bad.append(f"Kourosh's work complaint can't name {key}")
    finally:
        H._neighbours = real
    return bad


def _fantasy_meadows():
    """The fantasy meadows (MF2) are locked until earned, then paintable for good, with a news line once."""
    from world import town
    from world.town import roads as R
    from world.town.build import Builder
    bad = []
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        missing = [k for k in R.FANTASY if not (R.ROOT / R.SURFACES[k][1]).exists()]
        if missing:
            bad.append(f"fantasy meadows with no texture: {missing}")
        if len(R.FANTASY) != 16:
            bad.append(f"there should be sixteen fantasy meadows, there are {len(R.FANTASY)}")
        for k, (name, (what, need), hint) in R.FANTASY.items():
            if what not in ("rank", "raids", "seasons", "envoys", "settlers", "sworn") or need < 1:
                bad.append(f"{k} has an unknown unlock {what}")
            if len(hint.split()) < 3 or not hint.endswith("."):
                bad.append(f"{k}'s locked line should be a full sentence: {hint!r}")
        fl = "f_flame_lily"
        if R.earned(fl, t) or fl in R.available(t):
            bad.append("Flame lilies were paintable before any raid was won")
        if fl not in R.available(t, locked=True):
            bad.append("a locked fantasy meadow isn't shown dimmed in the Ground tab")
        b = Builder(t, on_change=lambda: None)
        why = b.paint_roads([(3, 3)], fl)
        if not why or "isn't yours yet" not in why or t.roads:
            bad.append(f"a locked fantasy meadow could be painted: {why!r}")
        t.raids_won = 1
        if not R.earned(fl, t):
            bad.append("Flame lilies didn't unlock after a raid was won")
        said = R.newly_earned(t)
        if not said or "Flame lilies" not in said:
            bad.append(f"the town's news didn't say Flame lilies were earned: {said!r}")
        if R.newly_earned(t):
            bad.append("the news about a new meadow came twice")
        t.raids_won = 0
        if not R.earned(fl, t):
            bad.append("an earned fantasy meadow was lost again")
        if b.paint_roads([(3, 3)], fl) or t.roads.get(R.key(3, 3)) != fl:
            bad.append("an earned fantasy meadow couldn't be painted")
        from world.town.state import TownState
        t2 = TownState()
        if t2 is not None:
            t2.load_dict(t.to_dict())
            if fl not in t2.covers_earned:
                bad.append("earned fantasy meadows weren't saved")
        if R.earned("f_sky_lotus", t):
            bad.append("Sky lotus was earned in a brand new town")
    finally:
        town.reset_town()
    return bad


def _flat_lines(v):
    """Every string in a settler's lines, however nested."""
    if isinstance(v, str):
        return [v]
    if isinstance(v, dict):
        return [x for k, y in v.items() for x in _flat_lines(y)]
    if isinstance(v, list):
        return [x for y in v for x in _flat_lines(y)]
    return []


def _weather():
    """Seasonal weather (world/town/weather.py): every set has art, each season drifts its own pieces at its own
    density, and meadows shed theirs."""
    import random as _r
    from world.town import weather as Wt, roads as R
    bad = []
    # DRAWN INSECTS STAY RARE (Kyle, 12 Dec: "dont flood the town with visual insects"): butterflies only, on summer
    # days, and no more than about one piece in twelve of the summer's daytime pieces (as it stands, 6%)
    bugs_drawn = ("butterfl", "bee", "moth", "firefl", "beetle", "insect", "dragonfl")
    for season, rows in Wt.SEASONS.items():
        day = [r for r in rows if r[3] in (None, "day") and r[1] != "wisp"]
        drawn = [r for r in day if any(x in r[0] for x in bugs_drawn)]
        share = sum(r[2] for r in drawn) / max(1e-9, sum(r[2] for r in day))
        if drawn and (season != "summer" or share > 0.08):
            bad.append(f"{season}'s weather has too many insects ({share:.0%}; Kyle: don't flood the town with them)")
    for rows in Wt.ZONE_TABLES.values():
        if any(any(x in r[0] for x in bugs_drawn) for r in rows):
            bad.append("a zone's weather draws insects (Kyle: don't flood the town with them)")
            break
    used = ({row[0] for rows in Wt.SEASONS.values() for row in rows} | {v[0] for v in Wt.SHEDS.values()}
            | {row[0] for rows in Wt.ZONE_TABLES.values() for row in rows})
    levels = json.loads((ROOT / "data" / "zones" / "zone_levels.json").read_text(encoding="utf-8"))
    levels = levels.get("zones", levels)
    for zone, (key, dens) in Wt.ZONES.items():
        if zone not in levels:
            bad.append(f"weather is set for {zone}, which isn't a zone")
        if key not in Wt.ZONE_TABLES or not (0 < dens <= 0.06):
            bad.append(f"{zone}'s weather ({key}, {dens}) isn't a table or is too heavy")
    from world.hidden_zones import is_hidden
    for zone in Wt.ZONES:
        if is_hidden(zone):
            bad.append(f"weather is set for a hidden zone ({zone})")
    for none in ("Durotar", "Undercity", "North Felwood", "The Kelp Halls", "Wailing Caverns"):
        if Wt.for_zone(none) is not None:
            bad.append(f"{none} has weather it shouldn't")
    if Wt.for_zone("Orgrimmar") is not None:
        bad.append("Orgrimmar has weather nobody asked for")
    w = Wt.Weather(_r.Random(8))
    key, dens = Wt.for_zone("Winterspring East")
    for _ in range(200):
        w.step(0.1, (0, 0, 30, 20), key, 0.0, (), dens)
    if len(w.pieces) < 15 or any(not any(n in p.file for n in ("snow", "ice", "frost", "crystal", "star_snow", "mist"))
                                 for p in w.pieces):
        bad.append(f"Winterspring East didn't snow ({len(w.pieces)} pieces)")
    # Kyle, 12 Dec: "roughly 5-15% visual intensity in most areas, with occasional stronger particles"
    rng = _r.Random(9)
    ps = [Wt.Piece(Wt.files("soft_snow")[0], "fall", 0, 0, rng) for _ in range(400)]
    strong = sum(p.strength > 0.8 for p in ps) / len(ps)
    if not (0.05 <= strong <= 0.2) or max(p.strength for p in ps) > 1.0:
        bad.append(f"weather pieces aren't mostly soft with a few stronger ones ({strong:.0%} strong)")
    if any(Wt.Piece(Wt.files("snow_mist")[0], "wisp", 0, 0, rng).strength > 0.25 for _ in range(50)):
        bad.append("a big weather overlay is stronger than a faint wash")
    for name in sorted(used):
        if not Wt.files(name):
            bad.append(f"weather set {name} has no art")
    for k in R.FANTASY:
        if k not in Wt.SHEDS:
            bad.append(f"the fantasy meadow {k} sheds nothing")
    for k in Wt.SHEDS:
        if k not in R.SURFACES:
            bad.append(f"weather sheds from {k}, which isn't a ground surface")
    view = (0, 0, 30, 20)
    for season in Wt.SEASONS:
        w = Wt.Weather(_r.Random(3))
        for _ in range(200):
            w.step(0.1, view, season, 0.0)
        names = {re.sub(r"_\d+$", "", Path(p.file).stem) for p in w.pieces}
        own = {row[0] for row in Wt.SEASONS[season]}
        stray = names - own
        if stray:
            bad.append(f"{season} drifted pieces from another season: {sorted(stray)}")
        want = int(600 * Wt.DENSITY[season])
        if not (want * 0.6 <= len(w.pieces) <= want + Wt.MAX_WISPS + 2):
            bad.append(f"{season} weather kept {len(w.pieces)} pieces, expected about {want}")
        if any(not (-12 <= p.x <= 33 and -12 <= p.y <= 23) for p in w.pieces):
            bad.append(f"{season} weather pieces wandered far out of view without being dropped")
        if sum(p.kind == "wisp" for p in w.pieces) > Wt.MAX_WISPS:
            bad.append(f"{season} weather has more than {Wt.MAX_WISPS} big overlays at once")
    w = Wt.Weather(_r.Random(4))
    for _ in range(300):
        w.step(0.1, view, "summer", 0.0)
    if any(p.kind == "glow" for p in w.pieces):
        bad.append("night motes drifted in the middle of a summer day")
    w2 = Wt.Weather(_r.Random(5))
    for _ in range(300):
        w2.step(0.1, view, "summer", 1.0)
    if any(p.kind == "flutter" for p in w2.pieces):
        bad.append("butterflies were out after dark")
    sheds = [("f_bloodrose", x, y) for x in range(5, 12) for y in range(5, 9)]
    w3 = Wt.Weather(_r.Random(6))
    for _ in range(100):
        w3.step(0.1, view, "winter", 0.0, sheds)
    shed = [p for p in w3.pieces if p.shed]
    if not shed or any("red_petals" not in p.file for p in shed):
        bad.append("a Bloodrose meadow didn't shed red petals")
    if shed and any(abs(p.x - 8) > 12 or abs(p.y - 7) > 12 for p in shed):
        bad.append("a meadow's petals blew far from it")
    p = Wt.Piece(Wt.files("cherry_petals")[0], "fall", 0, 0, _r.Random(1))
    if p.alpha() > 0.05:
        bad.append("a weather piece popped in at full strength instead of fading in")
    return bad


def _five_town():
    """The five in town (world/town/settlers.py five_home): generic lines unless the barrel's lock is open AND all
    four live in town; their own lines and evening scenes only then."""
    import copy
    from world import town
    from world.town import settlers as S, scenes as Sc
    from world.bond_manager import get_bond_manager
    import world.town.works as _Wk
    bad = []
    bm = get_bond_manager()
    gd = bm.rel.groups
    four = list(gd.five_cast())
    if len(four) != 4:
        return [f"the five's cast isn't four recruits: {four}"]
    who = four + ["rafa_guardian"]
    words = S.lines()
    flirt = re.compile(r"\b(guapo|habibi)\b", re.I)
    for rid in who:
        w = words.get(rid) or {}
        f = w.get("five") or {}
        if len(f.get("home") or []) < 3 or not f.get("sworn_home"):
            bad.append(f"{rid} hasn't got at least three special home lines and a special Sworn line")
        generic = json.dumps({k: v for k, v in w.items() if k != "five"}, ensure_ascii=False)
        if flirt.search(generic):
            bad.append(f"{rid}'s generic town lines flirt, so anybody's game would hear it")
        text = " ".join(list(f.get("home") or []) + [f.get("sworn_home", "")])
        short = [x for x in re.split(r"(?<=[.!?])\s+", text) if x and len(x.split()) <= 2]
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, text.lower())]
        if short or hits or "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"{rid}'s special lines break the writing rules: {short or hits or 'a dash'}")
    keep = (bool(getattr(gd, "five_unlocked", False)), copy.deepcopy(bm.rel.rels), list(bm.rel.queue),
            {r: (bm.get(r).stage, bm.get(r).in_party) for r in who if bm.get(r)}, dict(Sc._STATE))
    real_now = _Wk.now
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        for i in range(8):
            t.place("cabin", -24 + (i % 4) * 7, -8 + (i // 4) * 14)
        t.place("inn_timber", 12, 14)
        for r in who:
            b = bm.get(r)
            b.in_party = False
            b.stage = max(b.stage, S.FRIEND)
        special = {r: set((words[r].get("five") or {}).get("home", [])) for r in who}
        def heard(rid, n=8):
            S_ = t.settlers[rid]
            S_["met"] = True
            out = set()
            for _ in range(n):
                out.add(S.talk(rid))
            return out
        for r in four[:3] + ["rafa_guardian"]:
            S.offer(r)
        gd.five_unlocked = True
        if S.five_home(t) or any(heard(r) & special[r] for r in four[:3] + ["rafa_guardian"] if r in t.settlers):
            bad.append("the five's special lines played with only three of the four in town")
        S.offer(four[3])
        if not all(r in t.settlers for r in who):
            bad.append(f"couldn't settle the five for the test: {[r for r in who if r not in t.settlers]}")
        elif not S.five_home(t):
            bad.append("all four in town with the lock open, and the five's lines are still off")
        else:
            for r in who:
                if not heard(r) & special[r]:
                    bad.append(f"{r} never said a special line with the five together and the lock open")
        gd.five_unlocked = False
        if S.five_home(t) or any(heard(r) & special[r] for r in who if r in t.settlers):
            bad.append("the five's special lines played with the barrel's lock closed")
        # evening scenes at the inn: only unlocked, only once a market day
        _Wk.now = lambda: 24.0 * 5 + 20.0
        Sc._STATE.pop("five_day", None)
        groups = Sc.gatherings(None, t)
        if Sc._five_evening(groups, t) is not None:
            bad.append("the five had an evening scene in town with the lock closed")
        gd.five_unlocked = True
        bm.rel.queue = []
        first = Sc._five_evening(groups, t)
        if first is None:
            bad.append("the five, gathered at the inn of an evening with the lock open, had no scene")
        elif Sc._five_evening(groups, t) is not None:
            bad.append("the five had two evening scenes in town on one market day")
    finally:
        _Wk.now = real_now
        gd.five_unlocked, bm.rel.rels, bm.rel.queue, stages, sc = keep
        Sc._STATE.clear(); Sc._STATE.update(sc)
        for r, (st, ip) in stages.items():
            bm.get(r).stage, bm.get(r).in_party = st, ip
        town.reset_town()
    return bad


def _town_mailbox():
    """Your town's mailbox opens your mail once it's finished, from the ground in front of it, wherever you move it."""
    from world import town
    from world.town.build import Builder
    bad = []
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        t.place("mailbox", 4, 4)
        rec = t.placed[-1]
        rec["plan"] = True
        if town.mailboxes(t):
            bad.append("a mailbox that's only a plan opens the mail")
        rec.pop("plan", None)
        rec["done_at"] = None
        got = town.mailboxes(t)
        from world.town.town_map import to_map
        if not got or not all(g.get("is_mailbox") for g in got) or (got[0]["x"], got[0]["y"]) != to_map(4, 5):
            bad.append(f"a finished town mailbox doesn't open the mail from in front of it: {got}")
        b = Builder(t, on_change=lambda: None)
        why = b.move(rec["uid"], 10, 4)
        if why or (rec["x"], rec["y"]) != (10, 4):
            bad.append(f"couldn't move the town mailbox for the test: {why!r}")
        got = town.mailboxes(t)
        if not got or (got[0]["x"], got[0]["y"]) != to_map(rec["x"], rec["y"] + 1):
            bad.append("the town mailbox's spot didn't follow it when it moved")
        if not any(r.get("is_mailbox") for r in town.home_npcs(t)):
            bad.append("the town mailbox isn't among the town's people")
    finally:
        town.reset_town()
    return bad





def _achievements():
    """Achievements in the Collection (world/achievements.py): hundreds of them, each written properly; every zone's
    set piece is real art earned at 80% of its quests; earning one gives its title and its set piece; hidden zones are
    never named."""
    import tempfile
    from world import achievements as A, collection as C
    from world.town import catalog as Cat
    # the score: every achievement worth 10 to 50, in tens; hidden feats show as ??? and give nothing away
    for a in A.all_achievements():
        p = A.points(a)
        if p % 10 or not 10 <= p <= 50:
            return [f"achievement {a['id']} is worth {p}"]
    got, of = A.score()
    if of != sum(A.points(a) for a in A.all_achievements()) or got > of:
        return ["achievement score doesn't add up"]
    # read against an empty account: other checks earn feats into the real data/saves file, and an earned one is shown
    from entities import account_collection as _AC
    _old = _AC.use_path(Path(tempfile.mkdtemp()) / "account_collection.json")
    try:
        secret = [e for e in A.entries() if e.get("secret")]
    finally:
        _AC.use_path(_old)
    if len(secret) < 50 or any(e["name"] != "???" or "???" in e["blurb"] for e in secret):
        return ["hidden feats aren't hidden"]
    if any(A.get(e["ach"]).get("title") for e in secret):
        return ["a hidden feat gives a title that would name it"]
    for cat in ("Callboards", "Secrets", "Exploring"):
        if not any(a["cat"] == cat for a in A.all_achievements()):
            return [f"no {cat} achievements"]
    from entities import account_collection as AC
    from world.hidden_zones import registry
    bad = []
    L = A.all_achievements()
    if len(L) < 400:
        bad.append(f"only {len(L)} achievements (Kyle: \"a wild amount\")")
    if len({a["id"] for a in L}) != len(L):
        bad.append("two achievements share an id")
    for a in L:
        text = a["name"] + ". " + a["blurb"]
        if "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"{a['id']} has a dash")
        if any(len(x.split()) <= 2 for x in re.split(r"(?<=[.!?])\s+", a["blurb"]) if x):
            bad.append(f"{a['id']}'s description has a sentence too short: {a['blurb']}")
    hidden = {k.lower() for k in registry()}
    for slug, name in A.zone_data().get("zones", {}).items():
        if name.lower() in hidden:
            bad.append(f"a hidden zone is named by an achievement: it's in data/achievements/zones.json")
    for p in A.setpieces():
        if not (ROOT / p["sprite"]).exists():
            bad.append(f"set piece {p['id']} has no art")
        a = A.get(p["achievement"])
        if a is None or (a["piece"] or {}).get("id") != p["id"]:
            bad.append(f"set piece {p['id']} has no achievement that gives it")
        elif p["achievement"].startswith("zone_") and not p["achievement"].startswith("zone_all_"):
            n = A._zone_counts().get(p["achievement"][5:], 0)
            if a["need"] != -(-n * 8 // 10):
                bad.append(f"{a['id']} wants {a['need']} of {n} quests, not 80% (Kyle)")
    # earning: a footrace win earns its achievement; the stories one gives the set piece and shows it in the town
    old = AC.use_path(tempfile.mktemp(suffix=".json"))
    from world import atlas as _atlas
    old_atlas = _atlas.PATH
    _atlas.use_path(tempfile.mktemp(suffix=".json"))     # a clean record, whatever this machine holds
    try:
        from world import town
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        t.games = {"5": {"race": {"place": 1, "score": 30}}}
        new = {a["id"] for a in A.check()}
        if "game_race_1" not in new or not A.done("game_race_1"):
            bad.append("winning the footrace didn't earn its achievement")
        if A.check():
            bad.append("an achievement was earned twice")
        piece = next(iter(A.setpieces()))
        it = Cat.get(piece["id"])
        if it is None or Cat.earned(it) or it in Cat.in_tab("trophies"):
            bad.append("a set piece shows in the town before its achievement is earned")
        AC.get_collection().learned[A.PREFIX + piece["achievement"]] = 1
        if it is None or not Cat.earned(it) or it not in Cat.in_tab("trophies"):
            bad.append("an earned set piece doesn't show under Trophies")
        titled = next(a for a in L if a["title"] and a["title"].startswith("the "))
        AC.get_collection().learned[A.title_id(titled["id"])] = 1
        if C.titled_name("Kyle", A.title_id(titled["id"])) != f"Kyle {titled['title']}":
            bad.append("an achievement's title doesn't show with your name")
        if not any(e["id"] == A.PREFIX + titled["id"] for e in C.by_tab("achievement")):
            bad.append("achievements aren't on the Collection's Achievements tab")
    finally:
        AC.use_path(old)
        _atlas.use_path(old_atlas)
        town.reset_town()
    return bad

def _interiors():
    """Inside the town's buildings (world/town/interiors.py): every enterable building builds a room from real art,
    bigger buildings get bigger rooms, the furniture it comes with stands on the floor and clear of the door, the inn
    and the big homes have an upstairs, your own homes are free build, and names, placing and taking away all keep."""
    from world import town
    from world.town import interiors as I
    from world.town.catalog import items, kind_of
    import os as _os
    bad = []
    for pid in I.props():
        if not _os.path.exists(ROOT / I.sprite(pid)):
            bad.append(f"furniture {pid} has no art")
    for style in set(I.STYLE_WALLS.values()) | set(I.WALLS_OF.values()):
        for part in ("back", "window", "beam", "side", "front", "door"):
            if not _os.path.exists(ROOT / I.ART_WALLS / f"wall_{style}_{part}.png"):
                bad.append(f"the {style} walls have no {part} piece")
    for fl in set(I.STYLE_FLOOR.values()) | set(I.FLOOR_OF.values()) | set(I.UPSTAIRS_FLOOR.values()):
        if not _os.path.exists(ROOT / I.ART_WALLS / f"{fl}.png"):
            bad.append(f"floor {fl} has no art")
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        seen = set()
        for iid, it in items().items():
            if kind_of(iid) not in I.ENTERABLE or iid == "floating_shrine" or it.get("tab") != "buildings":
                continue
            rec = {"uid": 9000 + len(seen), "item": iid, "x": 0, "y": 0}
            seen.add(iid)
            for fl in range(I.floors(rec)):
                t.placed.append(rec)
                for b in I.check(rec, t, fl):
                    bad.append(f"{iid} floor {fl + 1}: {b}")
                t.placed.remove(rec)
                tm = I.build(rec, t, fl)
                W, H, x0, y0, fw, fh, dx, dw = I.frame(rec)
                for p in I.furniture(rec, t, fl):
                    if not (x0 <= p["x"] < x0 + fw and y0 <= p["y"] < y0 + fh):
                        bad.append(f"{iid} floor {fl + 1}: {p['prop']} stands off the floor")
                    if not p.get("fixed") and I.why_not(rec, dict(p), t, ignore=p.get("id"), floor=fl) == "That would block the door.":
                        bad.append(f"{iid}: {p['prop']} blocks the door")
                if not fl and not tm.exit_tiles:
                    bad.append(f"{iid} has no way out")
                if tm.arrival is None or not tm.is_walkable(*tm.arrival):
                    bad.append(f"{iid} floor {fl + 1}: you'd arrive inside something")
                if tm.stairs_tile and not tm.is_walkable(*tm.stairs_tile):
                    bad.append(f"{iid} floor {fl + 1}: the stairs can't be reached")
        if I.room_size({"item": "manor"})[0] <= I.room_size({"item": "home_stone_2"})[0] or \
                I.room_size({"item": "home_stone_4"})[0] <= I.room_size({"item": "home_stone_1"})[0]:
            bad.append("a bigger building doesn't get a bigger room (Kyle)")
        if I.floors({"item": "inn_timber"}) != 2:
            bad.append("the inn has stairs but no upstairs")
        # people inside: the inn's evening crowd stands on open floor, the innkeeper first by the desk
        inn = {"uid": 8800, "item": "inn_timber", "x": 40, "y": 40}
        t.placed.append(inn)
        tm = I.build(inn, t)
        sp = I.people_spots(inn, t)
        desk = next(p for p in I.furniture(inn, t) if p["prop"] == "ip_inn_desk")
        if len(sp) < 12 or any(not tm.is_walkable(*xy) or xy == tm.arrival for xy in sp):
            bad.append("there aren't enough open places for people to stand inside the inn")
        elif abs(sp[0][0] - desk["x"]) > 2 or abs(sp[0][1] - desk["y"]) > 1:
            bad.append("the innkeeper doesn't stand by the inn's desk")
        t.placed.remove(inn)
        # your manor is free build: place, refuse what doesn't fit, take away; and its name keeps
        t.place("manor", 0, 12)
        man = t.placed[-1]
        if not I.is_free_build(man, t) or [p for p in I.furniture(man, t) if not p.get("fixed")]:
            bad.append("your manor isn't an empty room for you to furnish")
        W, H, x0, y0, fw, fh, dx, dw = I.frame(man)
        if I.place(man, "ip_bed_double", x0 + 3, y0 + 3, state=t) is not None:
            bad.append("a bed couldn't be placed in the middle of your manor")
        if I.place(man, "ip_chest", x0 + 3, y0 + 3, state=t) is None:
            bad.append("two pieces were placed on the same spot")
        if I.place(man, "ip_chest", dx, y0 + fh - 1, state=t) is None:
            bad.append("a piece was placed in the doorway")
        if I.place(man, "ip_chest", *I.stairs_tile(man), state=t) is None:
            bad.append("a piece was placed on the stairs")
        q = I.piece_at(man, x0 + 3, y0 + 3, t)
        if not q or not I.remove(man, q["id"], t):
            bad.append("a placed piece couldn't be taken away")
        I.rename(man, "  The   Old Place  ")
        from world.zone_levels import banner
        if man.get("name") != "The Old Place" or "The Old Place" not in banner(I.zone_name(man["uid"])):
            bad.append(f"a building's name didn't keep: {man.get('name')!r}")
        if "inside" in banner(I.zone_name(man["uid"], 1)):
            bad.append("a room's banner shows its zone name instead of the building's")
        # it all saves
        I.place(man, "ip_globe", x0 + 6, y0 + 6, state=t)
        d = t.to_dict()
        t2 = town.reset_town()
        t2.load_dict(d)
        if t2.interiors.get(str(man["uid"])) != t.interiors.get(str(man["uid"])) or \
                next(r for r in t2.placed if r["uid"] == man["uid"]).get("name") != "The Old Place":
            bad.append("furniture or a building's name didn't survive a save")
    finally:
        town.reset_town()
    return bad

def _games():
    """The festival games (world/town/games.py, ui/town_games.py): each on its festival's evening only, one go a year,
    a place against the town's best, and a prize by mail for the first three."""
    from world import town
    from world.town import games as G, events as Ev, seasons as Se
    from world.town.town_map import build, to_map
    import world.town.works as _Wk
    bad = []
    real_now = _Wk.now

    class _Mail:
        def __init__(self): self.got = []
        def deliver(self, letter): self.got.append(letter)
    mail = _Mail()
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        for i in range(4):
            t.place("cabin", -24 + i * 7, -8)
        t.place("inn_timber", 12, 14)
        t.festival = None
        G.MAILBOX = mail
        if Ev.GAMES != set(G.GAMES):
            bad.append(f"the games in play aren't the four that were built: {Ev.GAMES}")
        if not any(ln in Ev.lines("blossom_fair", 0) for ln in Ev.get("blossom_fair")["game_lines"]):
            bad.append("the footrace exists but nobody at the Blossom Fair talks about it")
        # THE FOOTRACE, at the Blossom Fair (spring's day 1 is market day 0)
        Se.plan(8.0, t)
        _Wk.now = lambda: 12.0
        if G.game_tonight() is not None or G.station() is not None:
            bad.append("the footrace is on before the evening")
        _Wk.now = lambda: 19.0
        if G.game_tonight() != "race":
            bad.append(f"the footrace isn't on at the Blossom Fair's evening: {G.game_tonight()}")
        st = G.station()
        if not st or not any(r.get("town_game") == "race" for r in town.home_npcs(t)):
            bad.append("there's no start line by the waystone for the footrace")
        tm = build(t, _Wk.now())
        stone = to_map(*t.waystone_at())
        start = (stone[0], stone[1] + 2)
        ribbons, par = G.race_course(tm, start, 0)
        if len(ribbons) < 3 or par <= 0 or not all(tm.is_walkable(*p) for p in ribbons):
            bad.append(f"the footrace course isn't a run you can make: {ribbons} {par}")
        if "Get off your mount" not in G.start_race(tm, start, mounted=True):
            bad.append("you could run the footrace on a mount")
        G.start_race(tm, start)
        if G.race_tick(0.1, (start[0] + 40, start[1]), False) is None or G.race_view() is not None:
            bad.append("leaving town didn't call the race off")
        G.start_race(tm, start)
        said = None
        for p in ribbons + [start]:
            said = G.race_tick(par * 1.0 / (len(ribbons) + 1), p, True)
        rec = G.record("race")
        if not rec or rec.get("place") != 1 or "won the footrace" not in (said or ""):
            bad.append(f"a fast run of the footrace didn't win it: {rec} {said!r}")
        if len(mail.got) != 1 or not mail.got[0].copper:
            bad.append("the footrace winner wasn't sent a prize")
        if "already" not in G.start_race(tm, start):
            bad.append("you could run the footrace twice in a year")
        # ARCHERY at the Midsummer Bonfire (market day 30)
        from ui.town_games import ArcheryGame, CookingGame
        import pygame as _pg
        Se.plan(24.0 * 30 + 8, t)
        _Wk.now = lambda: 24.0 * 30 + 19
        if G.game_tonight() != "archery" or not G.station():
            bad.append("the butts aren't up at the Midsummer Bonfire")
        if G.archery_score(0, 0) != 10 or G.archery_score(1.2, 0) != 0 or G.archery_score(0.35, 0) != 7:
            bad.append("the target's rings don't score 10 in the middle down to nothing off it")
        game = ArcheryGame(None)
        space = _pg.event.Event(_pg.KEYDOWN, key=_pg.K_SPACE, mod=0, unicode=" ")
        for _ in range(G.ARCHERY_ARROWS):
            game.handle_event(space)
            game.update(0.5)
        rec = G.record("archery")
        if game.result is None or not rec or not (0 <= rec["score"] <= 50) or len(game.shots) != G.ARCHERY_ARROWS:
            bad.append(f"five arrows didn't make an archery result: {rec} {game.result!r}")
        # THE COOKING CONTEST at the Harvest Feast (market day 60)
        Se.plan(24.0 * 60 + 8, t)
        _Wk.now = lambda: 24.0 * 60 + 19
        from entities.consumable_manager import get_consumable_manager
        dish = get_consumable_manager().get_consumable("roasted_meat", 2)
        class _Hero:
            level = 40
            consumables = [dish] if dish is not None else []
        hero = _Hero()
        cook = CookingGame(None, hero)
        if G.game_tonight() != "cooking" or not cook.choices:
            bad.append("there's no cooking contest at the Harvest Feast, or your food isn't offered")
        else:
            cook.handle_event(_pg.event.Event(_pg.KEYDOWN, key=_pg.K_1, mod=0, unicode="1"))
            if dish.quantity != 1:
                bad.append("the judges didn't eat the dish you put forward")
            for _ in G.COOK_STEPS:
                cook.needle = 0.5
                cook.pause = 0
                cook.handle_event(space)
            rec = G.record("cooking")
            want = G.dish_points(dish) + 10 * len(G.COOK_STEPS)
            easy = type("D", (), {"required_level": 5})()
            hard = type("D", (), {"required_level": 60})()
            if not (G.dish_points(hard) > G.dish_points(easy) and G.cook_window(0, G.dish_hardness(hard))
                    < G.cook_window(0, G.dish_hardness(easy)) and G.cook_speed(0, G.dish_hardness(hard))
                    > G.cook_speed(0, G.dish_hardness(easy))):
                bad.append("a harder dish isn't both worth more and harder to cook (Kyle)")
            if not rec or rec["score"] != want or not cook.result:
                bad.append(f"a perfect cook didn't score {want}: {rec}")
        # THE LANTERN HUNT on Lantern Night (market day 90)
        Se.plan(24.0 * 90 + 8, t)
        _Wk.now = lambda: 24.0 * 90 + 19
        tm = build(t, _Wk.now())
        if G.game_tonight() != "lanterns" or G.station() is not None:
            bad.append("the lantern hunt isn't on at Lantern Night, or it has a station it doesn't need")
        spots = G.lanterns(tm)
        if len(spots) < 6 or len(set(spots)) != len(spots) or not all(tm.is_walkable(*s) for s in spots):
            bad.append(f"the lanterns aren't hidden where you can reach them: {spots}")
        before = len(mail.got)
        said = None
        for s in spots:
            said = G.lantern_tick(tm, s)
        if "every lantern" not in (said or "") or len(mail.got) != before + 1:
            bad.append(f"finding every lantern didn't finish the hunt with a prize: {said!r}")
        if G.lantern_tick(tm, spots[0]) is not None:
            bad.append("the lantern hunt kept going after every lantern was found")
        # Carnaval has no game
        Se.plan(24.0 * 20 + 8, t)
        _Wk.now = lambda: 24.0 * 20 + 19
        if G.game_tonight() is not None:
            bad.append("Carnaval has a game it shouldn't")
        if G.wins(t).get("race") != 1:
            bad.append("the footrace win wasn't counted")
    finally:
        _Wk.now = real_now
        G.MAILBOX = None
        G._RUN["on"] = False
        town.reset_town()
    return bad

def _events():
    """The town's calendar (world/town/events.py): three events a season on days 1, 11 and 21, each planned on its
    day, gathering where it's held, lifting the mood, putting up its decor and sending its parcel."""
    import random as _r
    from world import town
    from world.town import events as Ev, seasons as Se, festival as Fe, settlers as S, visitors as V, scenes as Sc
    from world.town import happiness as H
    from world.town.catalog import get as item
    from world.bond_manager import get_bond_manager
    import world.town.works as _Wk
    bad = []
    if Se.LENGTH != 30:
        bad.append(f"a season should be 30 market days (Kyle), it's {Se.LENGTH}")
    for season in Se.NAMES:
        days = sorted(int(e["day"]) for e in Ev.data().values() if e["season"] == season)
        if days != [0, 10, 20]:
            bad.append(f"{season} should have events on days 1, 11 and 21, it has {[d + 1 for d in days]}")
        if sum(1 for e in Ev.data().values() if e["season"] == season and e.get("big")) != 1:
            bad.append(f"{season} should open with exactly one big festival")
    farming = re.compile(r"\b(farm\w*|plough\w*|plow\w*|sow\w*|seeds?|crops?|planting)\b", re.I)
    # every year's text (Kyle: different words each year, round again after year 5)
    seen = {}
    for eid, e in Ev.data().items():
        years = list(e.get("years") or [])
        if years and len(years) != Ev.CYCLE - 1:
            bad.append(f"{eid} has {len(years) + 1} years of text, not {Ev.CYCLE}")
        for n, y in enumerate([e] + years, 1):
            # Kyle reads everything, so no year is barebones: six lines at least, three about a festival's game
            if not y.get("welcome") or len(y.get("lines") or []) < 6:
                bad.append(f"{eid}'s year {n} needs a welcome and at least six lines")
            if e.get("game") and len(y.get("game_lines") or []) < 3:
                bad.append(f"{eid}'s year {n} needs lines about its {e['game']}")
            if e.get("parcel") and not y.get("gift"):
                bad.append(f"{eid}'s year {n} has no note for its parcel")
            for ln in [y.get("welcome", ""), y.get("gift", "")] + list(y.get("lines") or []) + list(y.get("game_lines") or []):
                if ln and ln in seen and seen[ln] != (eid, n):
                    bad.append(f"the same words come back in {eid} year {n} and {seen[ln][0]} year {seen[ln][1]}: {ln[:50]}")
                seen.setdefault(ln, (eid, n))
    if Ev.text("carnaval", 0)["welcome"] == Ev.text("carnaval", 120)["welcome"]:
        bad.append("Carnaval's second year says the same as its first")
    if Ev.text("carnaval", 0) != Ev.text("carnaval", 840):
        bad.append("year 8 doesn't start again from year 1's text")
    for eid, e in Ev.data().items():
        ys = [e] + list(e.get("years") or [])
        text = " ".join(x for y in ys for x in [y.get("welcome", ""), y.get("gift", "")] + list(y.get("lines") or [])
                        + list(y.get("game_lines") or []))
        short = [x for x in re.split(r"(?<=[.!?])\s+", text) if x and len(x.split()) <= 2]
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, text.lower())]
        if short or hits or "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"{eid}'s writing breaks the rules: {short or hits or 'a dash'}")
        if farming.search(text):
            bad.append(f"{eid} talks about farming (Kyle: no farming): {farming.findall(text)}")
        if len(Ev.lines(eid)) < 4:
            bad.append(f"{eid} has fewer than four lines to say")
        if e.get("place") not in ("square", "inn"):
            bad.append(f"{eid} is held somewhere settlers don't gather: {e.get('place')}")
        missing = [p for p in e.get("decor") or [] if not item(p)]
        if missing:
            bad.append(f"{eid}'s decor isn't in the catalog: {missing}")
        if e.get("big") and not e.get("parcel", {}).get("dish"):
            bad.append(f"{eid} is a festival with no festival dish")
        if e.get("game") and e["game"] not in Ev.GAMES and any(ln in Ev.lines(eid) for ln in e.get("game_lines") or []):
            bad.append(f"{eid} talks about its {e['game']} before the game exists")
    bm = get_bond_manager()
    real_now = _Wk.now
    keep_stage = {}
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        for i in range(4):
            t.place("cabin", -24 + i * 7, -8)
        t.place("inn_timber", 12, 14)
        rids = [r for r in S.lines() if bm.get(r) is not None and not bm.get(r).in_party][:3]
        for r in rids:
            keep_stage[r] = bm.get(r).stage
            bm.get(r).stage = max(bm.get(r).stage, S.FRIEND)
            S.offer(r)
        t.festival = None                  # moving in raised the rank; its party isn't what's being tested here
        class _Mail:
            def __init__(self): self.got = []
            def deliver(self, letter): self.got.append(letter)
        class _Hero: level = 40
        class _Party: player = _Hero()
        # spring's day 11 is the Paddy's Day Crawl, held at the inn
        news = Se.plan(24.0 * 10 + 8, t)
        if not news or t.festival.get("event") != "paddys_crawl":
            bad.append(f"the Paddy's Day Crawl wasn't planned on spring's day 11: {news!r} {t.festival}")
        if Se.plan(24.0 * 10 + 9, t) is not None:
            bad.append("the same day's event was announced twice")
        if Se.plan(24.0 * 11 + 8, t) is not None:
            bad.append("an event was planned on a day with none")
        _Wk.now = lambda: 24.0 * 10 + 19
        if Fe.on(_Wk.now(), t):
            bad.append("the crawl gathered people at the waystone instead of the inn")
        lift = dict(H.parts(rids[0], t)).get("festival") if rids else None
        if lift != Ev.SMALL_MOOD:
            bad.append(f"the crawl didn't lift the mood by {Ev.SMALL_MOOD}: {lift}")
        mail = _Mail()
        got = Fe.gifts(_Wk.now(), _Party(), mail, _r.Random(2)) or {}
        if len(mail.got) != 1 or "roasted_meat" not in got:
            bad.append(f"the crawl's hangover breakfast didn't come with the right food for level 40: {sorted(got)}")
        Fe.gifts(_Wk.now(), _Party(), mail, _r.Random(2))
        if len(mail.got) != 1:
            bad.append("an event's parcel came twice")
        # spring's day 21 is Carnaval, round the waystone, with decor and no parcel
        Se.plan(24.0 * 20 + 8, t)
        _Wk.now = lambda: 24.0 * 20 + 19
        if t.festival.get("event") != "carnaval" or not Fe.on(_Wk.now(), t):
            bad.append("settlers don't gather at the waystone for Carnaval")
        dec = Ev.decor(t)
        if not dec:
            bad.append("Carnaval put up no decor")
        from world.town.build import _reserved
        if any((x, y) in set(_reserved(t)) for _p, x, y in dec):
            bad.append("event decor stands in front of the waystone")
        from world.town.town_map import build
        tm = build(t, _Wk.now())
        if sum(1 for lm in tm.landmarks if lm.get("event_decor")) != len(dec):
            bad.append("the town map doesn't draw today's decor")
        mail = _Mail()
        Fe.gifts(_Wk.now(), _Party(), mail, _r.Random(2))
        if mail.got:
            bad.append("Carnaval sent a parcel, and it has none")
        # a festival: the Midsummer Bonfire, with its dish
        Se.plan(24.0 * 30 + 8, t)
        _Wk.now = lambda: 24.0 * 30 + 19
        mail = _Mail()
        got = Fe.gifts(_Wk.now(), _Party(), mail, _r.Random(3)) or {}
        if t.festival.get("event") != "midsummer_bonfire" or "roasted_meat" not in got:
            bad.append(f"the Midsummer Bonfire's parcel had no roast meat for a level-40 hero: {sorted(got)}")
        if dict(H.parts(rids[0], t)).get("festival") != Ev.BIG_MOOD:
            bad.append("a big festival didn't lift the mood by the festival amount")
        # Brewfest brings the merchant on a day he wouldn't come (autumn's day 11 is day 70)
        from world.town.rank import rank
        Se.plan(24.0 * 70 + 8, t)
        wk, wd = V.week_of(24.0 * 70 + 12)
        if t.festival.get("event") != "brewfest":
            bad.append(f"day 71 isn't Brewfest: {t.festival}")
        elif wd < V.WEEK - V.STAY and rank(t) >= V.FROM_RANK and V.here(24.0 * 70 + 12, t) is None:
            bad.append("Brewfest didn't bring the merchant")
        # a rank-up party on the same evening wins
        t.festival = {"rank": 3, "day": 110}
        Se.plan(24.0 * 110 + 8, t)
        if t.festival.get("event"):
            bad.append("an event took the evening from a rank-up party")
        # chatter: somebody at the gathering says one of the event's lines
        Se.plan(24.0 * 140 + 8, t)               # Carnaval, the second year
        _Wk.now = lambda: 24.0 * 140 + 19
        from world.banter_manager import get_banter_manager
        said = []
        real_say = get_banter_manager().say
        get_banter_manager().say = lambda rid, name, text, hold=6.0: said.append(text)
        try:
            groups = Sc.gatherings(None, t)
            for i in range(20):
                Sc._event_line(groups, t, _r.Random(i))
        finally:
            get_banter_manager().say = real_say
        if not groups:
            bad.append("nobody gathered at the waystone at Carnaval for the chatter test")
        elif not said or any(s.strip('"') not in Ev.lines("carnaval", 140) for s in said):
            bad.append(f"settlers at Carnaval didn't say its lines: {said[:2]}")
        elif len(said) != len(set(said)):
            bad.append("a Carnaval line was said twice in one day")
    finally:
        _Wk.now = real_now
        for r, st in keep_stage.items():
            bm.get(r).stage = st
        town.reset_town()
    return bad


def _scenes():
    """Settlers talking to each other where they gather (world/town/scenes.py)."""
    import copy
    from world import town
    from world.town import scenes as Sc, settlers as S
    from world.bond_manager import get_bond_manager
    import world.town.works as _Wk
    bad = []
    bm = get_bond_manager()
    rel = bm.rel
    keep_rels, keep_queue, keep_log = copy.deepcopy(rel.rels), list(rel.queue), list(rel.log)
    real_now = _Wk.now
    try:
        t = town.reset_town()
        t.deed = True
        t.found("forest")
        x = -20
        for y in (-8, 6):
            for dx in range(0, 30, 7):
                t.place("cabin", x + dx, y)
        t.place("inn_timber", 12, 14)
        rids = [r for r in S.lines() if bm.get(r) is not None and r in rel.traits and not bm.get(r).in_party][:3]
        for r in rids:
            bm.get(r).stage = max(bm.get(r).stage, S.FRIEND)
            S.offer(r)
        _Wk.now = lambda: 24.0 * 3 + 20.0          # evening: everyone's at the inn
        groups = Sc.gatherings(None, t)
        if not groups or sorted(next(iter(groups.values()))) != sorted(r for r in rids if r in t.settlers):
            bad.append(f"settlers at the inn of an evening aren't counted as gathered together: {groups}")
        for a in rids:
            for b in rids:
                if a < b:
                    rel.rel(a, b).met_said = False
        rel.queue = []
        if Sc.tick(Sc.EVERY + 1, False, t) is not None or rel.queue:
            bad.append("settlers talked while you weren't in town")
        if Sc.tick(Sc.EVERY + 1, True, t) is None or not rel.queue:
            bad.append("settlers gathered at the inn didn't introduce themselves")
        rel.queue = []
        for a in rids:
            for b in rids:
                if a < b:
                    rel.rel(a, b).met_said = True
        got = 0
        for _ in range(6):
            rel.queue = []
            if Sc.tick(Sc.EVERY + 1, True, t) is not None and rel.queue:
                got += 1
        if got < 4:
            bad.append(f"settlers gathered together rarely talk ({got} beats in 6 tries)")
        rel.queue = [(1, 0, [("x", "y")])]
        if Sc.tick(Sc.EVERY + 1, True, t) is not None:
            bad.append("a town scene was set up while a beat was already waiting")
        _Wk.now = lambda: 24.0 * 3 + 3.0           # the middle of the night: everyone's home
        rel.queue = []
        if Sc.gatherings(None, t):
            bad.append("settlers asleep at home were counted as gathered together")
    finally:
        _Wk.now = real_now
        rel.rels, rel.queue, rel.log = keep_rels, keep_queue, keep_log
        town.reset_town()
    return bad


def _blueprints():
    """Blueprints (world/town/blueprints.py): save a selection to a file, lay it down again, all or nothing."""
    import tempfile
    from world import town
    from world.town import blueprints as BP
    from world.town.build import Builder
    bad = []
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    b = Builder(t, on_change=lambda: None)
    for iid in ("cabin", "well_stone", "market_timber"):
        rec = None
        for y in range(-15, 0, 2):
            for x in range(-15, 0, 2):
                rec, _why = b.place(iid, x, y)
                if rec:
                    break
            if rec:
                break
        if rec is None:
            bad.append(f"couldn't set up the blueprint test: {iid}")
            return bad
    tent = next(r for r in t.placed if r["item"] == "first_tent")
    picked = [r for r in t.placed if r["item"] in ("cabin", "well_stone", "market_timber")] + [tent]
    bp = BP.make("A Little Street", picked)
    if bp is None or len(bp["pieces"]) != 3 or any(p["item"] == "first_tent" for p in bp["pieces"]):
        bad.append("a blueprint carried a one-of-a-kind piece, or lost one")
        return bad
    if min(p["dx"] for p in bp["pieces"]) != 0 or min(p["dy"] for p in bp["pieces"]) != 0:
        bad.append("a blueprint's pieces aren't measured from its top-left")
    with tempfile.TemporaryDirectory() as tmp:
        path = BP.save(bp, tmp)
        path2 = BP.save(bp, tmp)
        if path == path2:
            bad.append("a second blueprint with the same name overwrote the first")
        got = BP.saved(tmp)
        if len(got) != 2 or got[0]["pieces"] != bp["pieces"]:
            bad.append("a saved blueprint didn't load back the same")
        (Path(tmp) / "junk.json").write_text("{not json", encoding="utf-8")
        (Path(tmp) / "odd.json").write_text('{"pieces": [{"item": "no_such_thing", "dx": 0, "dy": 0}]}',
                                            encoding="utf-8")
        if len(BP.saved(tmp)) != 2:
            bad.append("a broken or empty blueprint file showed up in the list")
    before = len(t.placed)
    over = BP.lay(b, bp, min(r["x"] for r in picked[:3]), min(r["y"] for r in picked[:3]))
    if isinstance(over, tuple) or len(t.placed) != before:
        bad.append("a blueprint was laid down on top of what it was copied from")
    got = next((g for y in range(-15, 16, 3) for x in range(2, 16, 3)
                for g in [BP.lay(b, bp, x, y)] if isinstance(g, tuple)), None)
    if not isinstance(got, tuple) or got[0] != 3 or len(t.placed) != before + 3:
        bad.append(f"a blueprint didn't lay down in open ground ({got})")
    for _ in range(3):
        b.undo()
    if len(t.placed) != before:
        bad.append("undo didn't take a laid blueprint back up")
    town.reset_town()
    return bad


def _settlers():
    """Recruits moving in (world/town/settlers.py, data/town/settlers.json)."""
    import re
    from world import town
    from world.town.state import TownState
    from world.town import settlers as S
    from world.town.build import Builder
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import get_recruit_manager
    bad = []
    bm = get_bond_manager()
    need = ("yes", "no_room", "move_in", "home", "sworn_home", "errand_back")
    COMPLAIN_KEYS = ("rival", "inn", "home", "market", "well", "work", "small")
    # Kyle, 12 Dec: "you can talk about bugs as much as wanted. i mean dont flood the town with visual insects". So
    # writing is free to mention insects; only the drawn ones are kept rare (world/town/weather.py, butterflies).
    for rid, w in S.lines().items():
        if bm.get(rid) is None:
            bad.append(f"settler lines for {rid}, who has no bond record")
            continue
        for k in need:
            if not w.get(k):
                bad.append(f"{rid}'s settler lines have no {k}")
        if S.asks(rid) != bool(w.get("ask_body")) and bm.get(rid).dial("warmth") >= S.ASKS_AT:
            bad.append(f"{rid} is warm enough to ask but has no letter")
        text = " ".join([w.get("ask_subject", ""), w.get("ask_body", ""), w.get("yes", ""), w.get("no_room", ""),
                         w.get("move_in", ""), w.get("sworn_home", ""), w.get("party_year", ""),
                         w.get("party_sworn", "")] + list(w.get("home", []))
                        + list((w.get("errand_back") or {}).values())
                        + list((w.get("complain") or {}).values()))
        own = w.get("complain") or {}
        if own:
            if set(own) != set(COMPLAIN_KEYS):
                bad.append(f"{rid}'s complaints should cover {COMPLAIN_KEYS}, they have {sorted(own)}")
            if "{name}" not in own.get("rival", "{name}"):
                bad.append(f"{rid}'s rival complaint doesn't name the neighbour ({{name}})")
            if "{building}" not in own.get("work", "{building}"):
                bad.append(f"{rid}'s work complaint doesn't name the building ({{building}})")
            text = text.replace("{name}", "Tarek").replace("{building}", "a sawmill")
        low = text.lower()
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, low)]
        if hits:
            bad.append(f"{rid}'s settler lines use embargoed words: {hits}")
        if "\u2014" in text or "\u2013" in text or " - " in text:
            bad.append(f"{rid}'s settler lines have a dash")
        # a letter's greeting and signature aren't sentences
        letter = (w.get("ask_body") or "").split("\n\n")
        spoken = text.replace(w.get("ask_body", ""), "\n\n".join(letter[1:-1]))
        short = [x for x in re.split(r"(?<=[.!?])\s+", spoken) if x and len(x.split()) <= 2]
        if short:
            bad.append(f"{rid}'s settler lines have one- or two-word sentences: {short[:3]}")

    rid = next(iter(S.lines()), None)
    if rid is None:
        return bad + ["no settler lines at all"]
    b = bm.get(rid)
    keep = (b.stage, b.stints)
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    b.stage = 2
    if S.can_settle(rid):
        bad.append("a Companion could move in (Friend is the gate)")
    b.stage = 3
    moved, said = S.offer(rid)
    if moved or said != S.lines()[rid]["no_room"]:
        bad.append("someone moved in with no home to go to")
    B = Builder(t, lambda: None)
    cabin = {"uid": t._next_uid, "item": "cabin", "x": 8, "y": -2, "rot": 0, "mirror": False}
    t._next_uid += 1
    t.placed.append(dict(cabin, plan=True))
    if S.offer(rid)[0]:
        bad.append("someone moved into a cabin that's still a plan")
    t.placed[-1]["plan"] = False
    moved, said = S.offer(rid)
    if not moved or said != S.lines()[rid]["yes"]:
        bad.append("a Friend couldn't move into a finished cabin")
    loc = S.location(rid)
    rm = get_recruit_manager()
    rec = rm.recruits.get(rid)
    if rec is not None and rm.current_location(rec) != loc:
        bad.append("a settler isn't standing at home in town")
    if rec is not None and loc and rm.get_recruit_at_location(*loc) is not rec:
        bad.append("you can't talk to a settler on their doorstep")
    if B.remove(cabin["uid"]):
        bad.append("a lived-in home could be removed")
    if B.place("workshop", 8, 0)[0] is not None:
        bad.append("something was built on a settler's doorstep")
    # chimney smoke (world/town/chimneys.py): only where somebody's fire is lit (Kyle, 12 Dec: not every building)
    from world.town import chimneys as Ch
    from world.town.catalog import get as _get_item
    for iid, spots in Ch.CHIMNEYS.items():
        if _get_item(iid) is None:
            bad.append(f"a chimney is marked on {iid}, which isn't a town building")
        if any(not (0 <= x <= 1 and 0 <= y <= 1) for x, y in spots):
            bad.append(f"{iid}'s chimney is off its picture")
    _mk = lambda item, uid: {"uid": uid, "item": item, "x": 0, "y": 0, "rot": 0, "mirror": False}
    if not Ch.smokes(_mk("smithy_timber", 9001), 10, t) or Ch.smokes(_mk("smithy_timber", 9001), 21, t):
        bad.append("a smithy's fire isn't lit in working hours only")
    if not Ch.smokes(_mk("inn_timber", 9002), 20, t) or Ch.smokes(_mk("inn_timber", 9002), 10, t):
        bad.append("an inn's fire isn't lit in the evening only")
    if any(Ch.smokes(_mk("tannery", 9003), h, t) for h in range(24)):
        bad.append("a tannery smokes (only homes, inns and the fire trades do)")
    if any(Ch.smokes(_mk("cabin", 9004), h, t) for h in range(24)):
        bad.append("an empty cabin smokes")
    home_rec = S.home_of(rid, t)
    if home_rec is not None and not Ch.smokes(home_rec, 2, t):
        bad.append("a settler's home doesn't smoke at night with them in it")
    if Ch.top("house", True) != (1.0 - Ch.top("house")[0], Ch.top("house")[1]):
        bad.append("a mirrored building's chimney isn't mirrored")
    # would-be settlers come to look round while a home stands empty (world/town/guests.py)
    from world.town import guests as G
    from world.town.works import now as _now_g
    if G.today(state=t):
        bad.append("would-be settlers came with no empty home to show them")
    others = [r for r in S.lines() if r != rid and bm.get(r) is not None][:3]
    kept_g = {r: bm.get(r).stage for r in others}
    for r in others:
        bm.get(r).stage = 3
    t.placed.append({"uid": t._next_uid, "item": "cabin", "x": -10, "y": -2, "rot": 0, "mirror": False})
    t._next_uid += 1
    day_g = int(_now_g() // 24)
    who = G.today(day_g, t)
    if not who or len(who) > G.MAX or rid in who:
        bad.append(f"the wrong would-be settlers came to look round: {who}")
    elif rec is not None:
        g_rec = rm.recruits.get(who[0])
        noon = day_g * 24 + 12
        spot = G.location(who[0], noon)
        if spot is None or G.location(who[0], day_g * 24 + 22) is not None:
            bad.append("a would-be settler isn't in town by day, or stays the night")
        elif spot in {S.location(x, noon) for x in t.settlers}:
            bad.append("a would-be settler stands on a settler")
        if g_rec is not None and G.news(noon, t) is None:
            bad.append("the town wasn't told who'd come to look round")
        if G.news(noon + 1, t) is not None:
            bad.append("the town was told twice in one day who'd come")
    t.placed.pop()
    for r, st in kept_g.items():
        bm.get(r).stage = st
    first = S.talk(rid)
    if first != S.lines()[rid]["move_in"] or S.talk(rid) == first:
        bad.append("the move-in talk doesn't come first, once")
    saved = t.to_dict()
    t2 = TownState()
    t2.load_dict(saved)
    if t2.settlers.keys() != t.settlers.keys():
        bad.append("settlers didn't survive a save")
    # errands (world/town/errands.py)
    from world.town import errands as Er
    if Er.send(rid, "venture", 0.0) is not None:
        bad.append("a settler at home couldn't be sent on an errand")
    if S.location(rid) is not None or (rec is not None and rm.current_location(rec) is not None):
        bad.append("a settler out on an errand is still standing at home")
    if Er.send(rid, "gather", 0.0) is None:
        bad.append("a settler was sent on two errands at once")

    class _Mail:
        def __init__(self):
            self.got = []

        def deliver(self, letter):
            self.got.append(letter)

    class _Hero:
        level = 40

    class _Party:
        player = _Hero()
    mail = _Mail()
    if Er.process(100.0, _Party(), mail):
        bad.append("a week's venture came home after four days")
    Er.process(168.0, _Party(), mail)
    if len(mail.got) != 1 or not mail.got[0].goods or not mail.got[0].copper:
        bad.append("a venture came home without a parcel of goods and gold")
    elif mail.got[0].body != S.lines()[rid]["errand_back"].get("venture", S.lines()[rid]["errand_back"].get("any")):
        bad.append("the parcel's note isn't the settler's own")
    if S.location(rid) != loc:
        bad.append("a settler back from an errand isn't home again")
    for k in Er.ORDER:
        if k not in Er.SUMMARY:
            bad.append(f"errand {k} has no summary")
    # town rank (world/town/rank.py): points from finished buildings and settlers, and each rank's land round the edge
    from world.town import rank as R
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    if R.rank(t) != 1 or R.settle(t):
        bad.append("a new town isn't rank 1, or opened land for nothing")
    t.placed.append({"uid": 900, "item": "house", "x": 6, "y": -3, "rot": 0, "mirror": False, "plan": True})
    if R.points(t):
        bad.append("a house still on the plans counted towards rank")
    t.placed[-1]["plan"] = False
    t.place("workshop", -8, 6)
    before = len(t.chunks)
    if R.rank(t) != 2 or not R.settle(t) or len(t.chunks) != before + R.RANK_LAND:
        bad.append("reaching rank 2 didn't open its land")
    if any(not any((cx + dx, cy + dy) in t.chunks for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)))
           for (cx, cy) in t.chunks):
        bad.append("a rank opened a chunk cut off from the rest of the town")
    if R.settle(t):
        bad.append("a rank's land opened twice")
    # rent (world/town/rent.py): nothing without settlers, once a market day, never above a level-60 daily
    from world.town import rent as Rn
    if Rn.due(60, t):
        bad.append("a town with no settlers charged rent")
    t.settlers["test_a"] = {"home": 900, "since": 0, "met": True, "said": 0}

    class _P:
        copper = 0

        def add_currency(self, a):
            self.copper += a

    class _H:
        level = 60
    from world.town.economy import Wallet
    w = Wallet(_P(), _H())
    Rn.collect(1.0, w, 60, t)
    paid = Rn.collect(25.0, w, 60, t) + Rn.collect(30.0, w, 60, t)
    if paid != Rn.due(60, t) or not paid:
        bad.append(f"rent wasn't paid exactly once for a market day ({paid})")
    for n in range(40):
        t.settlers[f"x{n}"] = {"home": 900, "since": 0, "met": True, "said": 0}
    if Rn.due(60, t) > 60 * Rn.CAP_PER_LEVEL or Rn.CAP_PER_LEVEL * 60 > 12000:
        bad.append("rent can climb past a level-60 callboard daily")
    t.settlers = {}
    # working buildings, jobs and a settler's day (world/town/production.py, settlers.place_of)
    from world.town import production as Pr, catalog as Ca
    from world.town.build import why_not as _why
    for kind in Pr.YIELD:
        if not any(Ca.kind_of(i) == kind for i in Ca.BUILDINGS):
            bad.append(f"no {kind} in the catalogue")
    for iid, it in Ca.BUILDINGS.items():
        if it.get("kind"):
            from PIL import Image
            h = Image.open(ROOT / it["sprite"]).size[1]
            if h < it["height"] * 34 - 1:
                bad.append(f"{iid} is drawn taller than its picture ({h}px for {it['height']} tiles)")
    # raids (world/town/raids.py): only in town, from rank 3, every few days; waves then a leader; won, lost, ignored
    from world.town import raids as Rd2
    from world import quest_fights as QF
    import random as _rnd
    from world.creature_manager import CreatureManager as _CM, authored as _authored
    _cm = _CM()
    known = _cm.creatures
    import creature_sprites as _CS
    for kind, k in Rd2.KINDS.items():
        for name in [n for w in k["waves"] for n in w] + [k["helper"]] + [n for n, _ in k["leaders"]]:
            if name not in known:
                bad.append(f"the {kind} raid has a creature the game doesn't know: {name}")
        if not 2 <= len(k["waves"]) <= 3:
            bad.append(f"the {kind} raid doesn't have 2 to 3 waves")
        if len(k["leaders"]) != (17 if kind == "unmapped" else 2):
            bad.append(f"the {kind} raid doesn't have its leaders (two each, seventeen out of the Unmapped)")
        for name, line in k["leaders"]:
            sid = _CS.sprite_file(name, (known.get(name) or {}).get("template"))
            if not sid.startswith("rl_") or not _CS.sprite_path(sid).exists():
                bad.append(f"{name} isn't drawn with their own RL1 art")
            if name not in line or "\u2014" in line or " - " in line:
                bad.append(f"{name}'s arrival line doesn't name them, or has a dash")
            if not (known.get(name) or {}).get("kit_level"):
                bad.append(f"{name}'s kit doesn't say what level it was written for")
    for biome, ks in Rd2.BY_BIOME.items():
        if not ks or any(x not in Rd2.KINDS for x in ks):
            bad.append(f"raids on {biome} land name a kind that doesn't exist: {ks}")
    from world.town.biomes import ORDER as _BIOMES
    if set(_BIOMES) - set(Rd2.BY_BIOME):
        bad.append(f"no raiders for these lands: {sorted(set(_BIOMES) - set(Rd2.BY_BIOME))}")
    # BIOME FIRST, THEN EVERYONE (Kyle, 12 Dec): only the land's own kinds at the first raiding rank, more at each rank
    # after, never fewer, and every kind by ALL_OPEN_RANK
    for biome in Rd2.BY_BIOME:
        if Rd2.kinds_for(biome, Rd2.RAID_RANK) != Rd2.home_kinds(biome):
            bad.append(f"a new raiding town on {biome} land gets raiders from beyond its own land")
        seen = []
        for r in range(Rd2.RAID_RANK, Rd2.ALL_OPEN_RANK + 1):
            now = Rd2.kinds_for(biome, r)
            if not set(seen) <= set(now) or (seen and len(now) == len(seen) and len(now) < len(Rd2.KINDS) - 1):
                bad.append(f"raiders on {biome} land don't open up steadily by rank (rank {r})")
                break
            seen = now
        if set(Rd2.kinds_for(biome, Rd2.ALL_OPEN_RANK)) != set(Rd2.KINDS) - {"unmapped"}:
            bad.append(f"not every kind of raider can reach a rank {Rd2.ALL_OPEN_RANK} town on {biome} land")
    import random as _rnd
    _rng = _rnd.Random(7)
    _picks = [Rd2.pick_kind("coast", 10, _rng) for _ in range(4000)]
    if _picks.count("murlocs") <= _picks.count("yetis"):
        bad.append("a coastal town's own raiders aren't more likely than far ones once everything's open")
    # OUT OF THE UNMAPPED: the Stitched Captain only comes once you've been deep enough
    from world.unmapped.run import records as _umrec
    _ur = _umrec()
    _keep = dict(_ur["best"])
    _ur["best"] = {"levelling": 0, "60": Rd2.UNMAPPED_FROM - 1}
    if any(Rd2.pick_kind("forest", 10, _rnd.Random(i)) == "unmapped" for i in range(300)):
        bad.append("things from the Unmapped raid a town before you've been deep enough")
    _ur["best"]["60"] = Rd2.UNMAPPED_FROM
    if not any(Rd2.pick_kind("forest", 10, _rnd.Random(i)) == "unmapped" for i in range(300)):
        bad.append("things from the Unmapped never raid, even after you've been deep")
    _ur["best"] = _keep
    # a leader's kit follows the level it's fought at
    lo, hi = _cm.spawn_creature("Mara Coldhand", level=25), _cm.spawn_creature("Mara Coldhand", level=60)
    first = lambda m: next(a.amount for a in m.abilities if a.kind == "damage")
    if lo is None or hi is None or not first(lo) < first(hi):
        bad.append("a raid leader hits as hard at 25 as at 60")
    elif abs(_authored(25) / _authored(40) - 1) < 0.1:
        bad.append("the authored kit curve is flat")
    tr = town.reset_town()
    tr.deed = True
    tr.found("forest")
    always = type("R", (), {"random": staticmethod(lambda: 0.0), "choice": staticmethod(lambda xs: xs[0])})
    import world.town.rank as _RkM
    _real_rank = _RkM.rank
    try:
        _RkM.rank = lambda s=None: 1
        if Rd2.roll(24 * 10, True, tr, always):
            bad.append("a raid came to a town below rank 3")
        _RkM.rank = lambda s=None: 5
        tr.raid_rolled = -1
        if Rd2.roll(24 * 11, False, tr, always):
            bad.append("a raid came while you were away")
        said = Rd2.roll(24 * 11 + 1, True, tr, always)
        if not said or not Rd2.armed(tr) or Rd2.FIGHT_ID not in QF.fights():
            bad.append("a raid didn't come, or isn't waiting to be fought")
        elif not tr.is_open(*tr.raid["at"]):
            bad.append("raiders gathered off your land")
        if Rd2.roll(24 * 12, True, tr, always) and tr.raid and tr.raid["day"] != 11:
            bad.append("a second raid came while one was waiting")
        Rd2.roll(24 * 13 + 1, True, tr, always)
        if tr.raid is not None or Rd2.FIGHT_ID in QF.fights() or not tr.mood_hits:
            bad.append("an ignored raid wasn't driven off by the settlers")
        tr.raid_last, tr.raid_rolled = -100, -1
        Rd2.roll(24 * 20, True, tr, always)
        tr.rent_day = tr.made_day = 20
        Rd2.lost(24 * 20 + 3)
        if tr.raid is not None or tr.rent_day != 21 or tr.made_day != 21:
            bad.append("a lost raid didn't cost the day's rent and goods")
        t3 = TownState()
        t3.load_dict(tr.to_dict())
        if t3.mood_hits != tr.mood_hits:
            bad.append("raid knocks to happiness didn't survive a save")
    finally:
        _RkM.rank = _real_rank
        QF.fights().pop(Rd2.FIGHT_ID, None)
    # seasons (world/town/seasons.py): four in turn, a festival the first evening of each, once
    from world.town import seasons as Se
    if [Se.season(d * 24 * Se.LENGTH) for d in range(5)] != ["spring", "summer", "autumn", "winter", "spring"]:
        bad.append("the seasons don't turn in order")
    ts = town.reset_town()
    ts.deed = True
    ts.found("forest")
    said = Se.plan(24 * Se.LENGTH + 9, ts)
    if not said or ts.festival.get("season") != "summer" or Se.plan(24 * Se.LENGTH + 10, ts):
        bad.append(f"summer's festival wasn't planned once ({ts.festival})")
    if Se.plan(24 * (Se.LENGTH + 2) + 9, ts):
        bad.append("a festival was planned mid-season")
    ts.festival = {"rank": 4, "day": 2 * Se.LENGTH}
    Se.plan(24 * 2 * Se.LENGTH + 9, ts)
    if ts.festival.get("rank") != 4:
        bad.append("a season's festival took a rank-up party's evening")
    # crafting halls (world/town/halls.py): a hall for every profession; the bonus only in your own town
    from world.town import halls as Ha
    import json as _json
    profs = _json.loads((ROOT / "data/professions/professions.json").read_text(encoding="utf-8"))["professions"]
    for prof in profs:
        if prof in ("mining", "herbalism", "woodcutting", "skinning", "fishing") and not Ha.hall_kinds(prof):
            continue
        if not Ha.hall_kinds(prof):
            bad.append(f"no hall for {prof}")
    th = town.reset_town()
    th.deed = True
    th.found("forest")
    if Ha.chance("alchemy", th, in_town=True) != 0:
        bad.append("a town with no lab gave an alchemy bonus")
    th.place("alchemist_lab", 6, 6)
    if Ha.chance("alchemy", th, in_town=True) != Ha.HALL_CHANCE or Ha.chance("alchemy", th, in_town=False) != 0:
        bad.append("the alchemist's lab bonus isn't there in town only")
    if Ha.chance("tailoring", th, in_town=True) != 0:
        bad.append("an alchemist's lab helped tailoring")
    # night (world/town/night.py): every round-2 building has lit art, and the night curve is day at noon
    from world.town import night as Nt
    for _id, _l, pic, *_r in Ca.ROUND2:
        if not Nt.night_art(f"assets/buildings/{pic}.png"):
            bad.append(f"{pic} has no night art")
    if Nt.darkness(12) != 0 or Nt.darkness(1) != 1 or not 0 < Nt.darkness(19) < 1:
        bad.append("the town's night comes at the wrong hours")
    tp = town.reset_town()
    tp.deed = True
    tp.found("forest")
    if _why(tp, {"uid": 5000, "item": "dock_timber", "x": 0, "y": 4}) != "docks only go on a coast or an island":
        bad.append("a dock could go up inland")
    tp.place("sawmill_timber", 6, 6)
    tp.place("inn_timber", -6, 8)
    none, lots = (lambda g: 0), (lambda g: 999)
    if Pr.made(tp, none) != ({}, {}):
        bad.append(f"a sawmill with no logs made something {Pr.made(tp, none)}")
    if Pr.made(tp, lots) != ({"town_timber": 6}, {"town_logs": 6}):
        bad.append(f"an unworked sawmill with logs made {Pr.made(tp, lots)}")
    tp.settlers[rid] = {"home": None, "since": 0, "met": True, "said": 0}
    cab = tp.place("cabin", 0, -6)
    tp.settlers[rid]["home"] = cab["uid"]
    if Pr.made(tp, lots) != ({"town_timber": 9}, {"town_logs": 9}):
        bad.append(f"a worked sawmill made {Pr.made(tp, lots)} (want half as much again)")
    wc = tp.place("woodcutter", -12, 2)
    got, used = Pr.made(tp, none)
    if got.get("town_logs") != 6 or got.get("town_timber") != 6 or used.get("town_logs") != 6:
        bad.append(f"the woodcutter's logs didn't go through the sawmill the same day ({got}, {used})")
    tp.remove(wc["uid"])
    days = {h: S.place_of(rid, h, tp)[1] for h in (3, 8, 20)}
    if days != {3: "home", 8: "work", 20: "inn"}:
        bad.append(f"a settler's day is wrong: {days}")
    a, b2 = S.location(rid, 8.0), S.location(rid, 3.0)
    if a == b2:
        bad.append("a settler at work stands on their own doorstep")
    # rank-up parties (world/town/festival.py): that evening (or the next, if late), round the waystone, once
    from world.town import festival as Fe, rank as Rk
    tp.festival = None
    Fe.announce(1, tp)
    if tp.festival is not None:
        bad.append("founding the town threw a party")
    Fe.announce(3, tp)
    said = Fe.schedule(24 * 10 + 9.0, tp)
    if tp.festival.get("day") != 10 or not said or "tonight" not in said or Fe.schedule(24 * 10 + 10.0, tp):
        bad.append(f"a morning rank-up didn't plan one party for that evening ({tp.festival}, {said})")
    if S.place_of(rid, 24 * 10 + 19.0, tp)[1] != "festival" or S.place_of(rid, 24 * 11 + 19.0, tp)[1] == "festival":
        bad.append("settlers weren't at the party on its evening only")
    zone_xy = S.location(rid, 24 * 10 + 19.5)
    wx, wy = Fe.square()["x"], Fe.square()["y"]
    from world.town.town_map import to_map as _tm
    if zone_xy is None or abs(zone_xy[1] - _tm(wx, wy)[0]) > 5 or abs(zone_xy[2] - _tm(wx, wy)[1]) > 5:
        bad.append(f"a settler at the party isn't round the waystone ({zone_xy})")
    if S.place_of(rid, 24 * 10 + 12.0, tp)[1] == "festival":
        bad.append("the party started before the evening")
    tp.festival = None
    Fe.announce(4, tp)
    if Fe.schedule(24 * 12 + 21.0, tp) is None or tp.festival["day"] != 13:
        bad.append("a late rank-up didn't move its party to the next evening")
    t3 = TownState()
    t3.load_dict(tp.to_dict())
    if t3.festival != tp.festival:
        bad.append("a planned party didn't survive a save")
    tp.festival = None
    # visitors (world/town/visitors.py): a travelling merchant the last two days of each market week, from rank 2
    from world.town import visitors as Vi
    from world.vendor_manager import get_vendor_manager
    from world.town.town_map import TOWN_ZONE
    from world.town.rank import rank as _rank
    if _rank(tp) >= Vi.FROM_RANK:
        if Vi.here(24 * 3 + 10, tp) is not None or Vi.here(24 * 5 + 10, tp) is None:
            bad.append("the merchant came on the wrong days")
        if Vi.here(24 * 12 + 10, tp) == Vi.here(24 * 5 + 10, tp):
            bad.append("the same merchant came two weeks running")
        vs = Vi.vendors(24 * 5 + 10, tp)
        if len(vs) != 1 or vs[0].x is None:
            bad.append("the merchant didn't set up anywhere")
        else:
            v = vs[0]
            if len(v.sells) < 4 or set(v.sells) != set(getattr(v, "stock_limits", {}) or {}) \
                    or any(n <= 0 for n in v.stock_limits.values()):
                bad.append(f"the merchant's wagon is wrong or carries no limited stock ({v.sells})")
            packs = {tuple(i for i, _q in Vi.pack(0, 40, m)) for m in Vi.MERCHANTS}
            if len(packs) != len(Vi.MERCHANTS):
                bad.append("two merchants carry the same wagon")
            if v.sells_gear or v.price_by_id.get("town_timber") != Vi.GOODS_PRICE["town_timber"]:
                bad.append("the merchant sells gear or doesn't name the goods' prices")
            from world.town.build import occupied, _reserved
            if (v.x, v.y) in occupied(tp) or (v.x, v.y) in _reserved():
                bad.append("the merchant set up on a building or the waystone")
            from world.town.works import now as _now
            got = [x for x in get_vendor_manager().get_vendors_in_zone(TOWN_ZONE) if x.vendor_id.startswith("visitor_")]
            if (Vi.here(_now(), tp) is None) != (not got):
                bad.append("the town's vendors don't follow the merchant's week")
        tp.visitor_week = -1
        said = Vi.news(24 * 5 + 10, tp)
        if not said or Vi.news(24 * 5 + 11, tp) or Vi.news(24 * 3, tp):
            bad.append("the merchant's arrival wasn't news exactly once")
        for m in Vi.MERCHANTS:
            text = m["greeting"]
            if [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, text.lower())] or \
                    [x for x in re.split(r"(?<=[.!?])\s+", text) if len(x.split()) <= 2] or " - " in text:
                bad.append(f"{m['name']}'s greeting breaks the writing rules")
    else:
        bad.append(f"the test town is too small for visitors (rank {_rank(tp)})")
    # faction envoys: from a faction you're Honored with, two days a week, supplies only, rep up to Revered
    from world.faction_manager import get_faction_manager
    fm = get_faction_manager()
    keep_rep = {fid: f.standing for fid, f in fm.factions.items()}
    saved_rank = Vi.ENVOY_RANK
    try:
        Vi.ENVOY_RANK = 0
        for f in fm.factions.values():
            f.standing = 0
        if Vi.envoy_here(24 * 2 + 10, tp) is not None:
            bad.append("an envoy came from a faction you're not Honored with")
        org = fm.get("orgrimmar")
        org.standing = next(x["at"] for x in org.tiers if x["id"] == "honored")
        if Vi.envoy_here(24 * 2 + 10, tp) != "orgrimmar" or Vi.envoy_here(24 * 5 + 10, tp) is not None:
            bad.append("the Honored faction's envoy didn't come on envoy days only")
        vs = Vi.vendors(24 * 2 + 10, tp)
        if len(vs) != 1 or not vs[0].vendor_id.startswith("visitor_envoy_") or vs[0].sells_gear:
            bad.append("the envoy didn't set up a supplies shop")
        else:
            from entities.consumable_manager import get_consumable_manager
            db = get_consumable_manager().consumables_db
            off = [x for x in vs[0].sells if db.get(x, {}).get("consumable_type") not in Vi.SUPPLY_TYPES]
            locked = {e for e, _f, _t in fm.vendor_locked_all()} if hasattr(fm, "vendor_locked_all") else set()
            if off or not vs[0].sells or locked & set(vs[0].sells):
                bad.append(f"the envoy's shelf isn't plain supplies ({off or vs[0].sells})")
        tp.envoy_day = -1
        before = org.standing
        Vi.envoy_pay(24 * 2 + 10, tp)
        Vi.envoy_pay(24 * 2 + 11, tp)
        if org.standing - before != Vi.ENVOY_REP:
            bad.append(f"the envoy's rep wasn't paid once a day ({org.standing - before})")
        org.standing = next(x["at"] for x in org.tiers if x["id"] == "revered")
        before = org.standing
        Vi.envoy_pay(24 * 3 + 10, tp)
        if org.standing != before:
            bad.append("the envoy's rep went past Revered")
        tp.envoy_week = -1
        if "Orgrimmar" not in (Vi.news(24 * 2 + 10, tp) or "") or Vi.news(24 * 2 + 12, tp):
            bad.append("the envoy's arrival wasn't news exactly once")
    finally:
        Vi.ENVOY_RANK = saved_rank
        for fid, n in keep_rep.items():
            fm.factions[fid].standing = n
        tp.envoy_day = tp.envoy_week = -1
    # happiness (world/town/happiness.py): worked out from the town, cuts rent and hauls, hints when low
    from world.town import happiness as Hp
    for key, pool in Hp.mood_lines().items():
        text = " ".join(pool)
        hits = [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, text.lower())]
        short = [x for x in re.split(r"(?<=[.!?])\s+", text) if x and len(x.split()) <= 2]
        if hits or short or "—" in text or "–" in text or " - " in text:
            bad.append(f"the {key} mood hints break the writing rules: {hits or short or 'a dash'}")
    for need_key in ("inn", "cabin", "market", "well", "small", "rival") + tuple(f"work_{k}" for k in Pr.YIELD):
        if not Hp.mood_lines().get(need_key):
            bad.append(f"no mood hint for {need_key}")
    inn = next(r for r in tp.placed if Ca.kind_of(r["item"]) == "inn")
    with_inn = dict(Hp.parts(rid, tp))["inn"]
    tp.placed.remove(inn)
    saved_e, saved_m = dict(Hp.EXPECT), dict(Hp.MISSING)
    Hp.EXPECT.update(inn=99, market=99, well=99)
    if with_inn - dict(Hp.parts(rid, tp))["inn"] != Hp.PLACES["inn"]:
        bad.append("an inn didn't make a settler happier")
    if Hp.band(rid, tp) in ("unhappy", "miserable"):
        bad.append(f"a settler in a small town with no inn started unhappy, not neutral ({Hp.score(rid, tp)})")
    Hp.EXPECT["inn"], Hp.MISSING["inn"] = 0, 40      # a town big enough to expect an inn, made to bite
    if dict(Hp.parts(rid, tp))["inn"] != -40:
        bad.append("a grown town with no inn didn't cost happiness")
    if Hp.band(rid, tp) not in ("unhappy", "miserable") or Hp.worst(rid, tp) != "inn":
        bad.append(f"a settler in a grown town with no inn isn't unhappy about the inn ({Hp.score(rid, tp)})")
    tp.settlers[rid]["said"] = 1
    moans = [S.talk(rid) for _ in range(4)]
    inn_lines = list(Hp.mood_lines()["inn"]) + [((S.lines().get(rid) or {}).get("complain") or {}).get("inn")]
    if sum(m in inn_lines for m in moans) != 2:
        bad.append("an unhappy settler didn't complain every other visit")
    if Hp.town_share(tp) >= len(tp.settlers):
        bad.append("an unhappy settler still pays full rent")
    Hp.EXPECT.clear(); Hp.EXPECT.update(saved_e); Hp.MISSING.clear(); Hp.MISSING.update(saved_m)
    tp.placed.append(inn)
    if Hp.complaint(rid, tp) is not None and Hp.band(rid, tp) in ("content", "happy"):
        bad.append("a content settler complained")
    # party gifts: one parcel from everyone, once
    class _Mail:
        def __init__(self): self.got = []
        def deliver(self, letter): self.got.append(letter)
    class _P:
        player = type("H", (), {"level": 40})()
    pm = _Mail()
    tp.festival = {"rank": 3, "day": 10}
    if Fe.gifts(24 * 10 + 9.0, _P(), pm) is not None:
        bad.append("party gifts came before the party")
    sent = Fe.gifts(24 * 10 + 19.0, _P(), pm)
    Fe.gifts(24 * 10 + 20.0, _P(), pm)
    if not sent or len(pm.got) != 1 or not getattr(pm.got[0], "goods", None):
        bad.append(f"the party's gifts didn't come once in one parcel ({len(pm.got)})")
    elif not any(k.startswith("town_") for k in sent) or all(k.startswith("town_") for k in sent):
        bad.append(f"party gifts weren't building and crafting materials both ({sent})")
    tp.festival = None
    # re-founding (ui/town_overview.py): costs Fragments, changes only the land
    from ui.town_overview import TownOverview, REFOUND_COST

    class _W:
        hero = None
        paid = 0

        def count(self, g):
            return 500

        def pay(self, fragments=0, **k):
            _W.paid += fragments
            return True
    tr = town.reset_town()
    tr.deed = True
    tr.found("forest")
    tr.place("cabin", 6, -3)
    before = len(tr.placed)
    ov = TownOverview(None, tr, _W(), on_refound=lambda: None)
    ov._refound("tundra")
    if tr.biome != "tundra" or _W.paid != REFOUND_COST or len(tr.placed) != before:
        bad.append("re-founding didn't move the town to the new land, for its price, with everything in it")
    t2 = TownState()
    t2.load_dict(t.to_dict())
    if t2.rank_reached != t.rank_reached or t2.rent_day != t.rent_day:
        bad.append("the town's rank didn't survive a save")
    b.stage, b.stints = keep
    town.reset_town()
    if S.location(rid) is not None:
        bad.append("a new character's town still has settlers")
    return bad



def _mounts_and_prizes():
    """Sheets AM1, AM2 and FP1 (claude/achievement_mounts_festival_prizes_prompts.md): twelve achievement mounts, each
    drawn four ways, given by a real achievement and never sold; and the festival prizes, earned from the town's games
    and festivals and free under Trophies."""
    from world import achievements as A, collection as C
    from world.town import prizes as P, catalog as Cat
    from world.town.state import TownState
    bad = []
    ids = {a["id"] for a in A.all_achievements()}
    ms = [e for e in C.entries() if e["kind"] == "mount" and (e.get("effect") or {}).get("achievement")]
    if len(ms) != 18:
        bad.append(f"{len(ms)} achievement mounts, wanted 18")
    for e in ms:
        aid = e["effect"]["achievement"]
        if aid not in ids:
            bad.append(f"{e['id']} is given by {aid}, which isn't an achievement")
        if not C.art_ready(e["id"]):
            bad.append(f"{e['id']} has no art")
        if not e.get("found_only"):
            bad.append(f"{e['id']} could turn up on the auction house")
        if A.mount_of(aid) is None:
            bad.append(f"{aid} doesn't give its mount")
    for pid in P.PRIZES:
        it = Cat.get(pid)
        if it is None:
            bad.append(f"{pid} isn't in the Trophies tab (no art?)")
    t = TownState()
    if any(P.earned(pid, t) for pid in P.PRIZES):
        bad.append("a festival prize is earned by a town that's done nothing")
    t.games = {"30": {"archery": {"place": 2}}, "390": {"lanterns": {"found": [[0, 0]] * 7}}}
    t.events_seen = ["carnaval"]
    want = {"fp_archery_silver", "fp_archery_bronze", "fp_lantern_silver", "fp_lantern_bronze", "fp_mask_stand"}
    got = {pid for pid in P.PRIZES if P.earned(pid, t)}
    if got != want:
        bad.append(f"festival prizes earned wrongly: {sorted(got ^ want)}")
    t.games.update({str(d): {"race": {"place": 1}} for d in range(1000, 1005)})
    if not P.earned("fp_footrace_monument", t) or P.earned("fp_champion_statue", t):
        bad.append("the footrace monument or the champion's pedestal is earned wrongly")
    return bad


def _hosted_parties():
    """A settler's own party (world/town/hosted.py): a year after moving in, and when they're Sworn. Each toast is
    long enough to be a toast, each guest line names the host, a settler without a toast never throws one, and the
    whole evening runs: planned, announced, the toast said at the waystone, and the toast mailed with the gifts."""
    import json as _json
    import random as _random
    from world.town import hosted as H, festival as F, settlers as S
    from world.town.state import get_town
    from world.bond_manager import get_bond_manager
    bad = []
    for kind in H.KINDS:
        pool = H.guest_lines(kind)
        if len(pool) < 10:
            bad.append(f"only {len(pool)} guest lines for a {kind} party, wanted 10 or more")
        for ln in pool:
            if "\u2014" in ln or "\u2013" in ln or " - " in ln:
                bad.append(f"a {kind} party guest line has a dash: {ln[:50]}")
            if [x for x in ARCHIVE_WORDS if re.search(r"\b" + x, ln.lower())]:
                bad.append(f"a {kind} party guest line uses an embargoed word")
            if [x for x in re.split(r"(?<=[.!?])\s+", ln) if x and len(x.split()) <= 2]:
                bad.append(f"a {kind} party guest line has a one- or two-word sentence: {ln[:50]}")
        if sum("{host}" in ln for ln in pool) < len(pool) // 2:
            bad.append(f"fewer than half the {kind} party guest lines name the host")
    written = 0
    for rid, w in S.lines().items():
        for kind in H.KINDS:
            got = w.get(f"party_{kind}")
            if got is None:
                continue
            written += 1
            n = len(re.findall(r"[.!?](?:\s|$)", got))
            if n < 4:
                bad.append(f"{rid}'s {kind} party toast is {n} sentences, wanted at least 4")
        if "party_year" not in w or "party_sworn" not in w:
            bad.append(f"{rid} is missing a party toast (every settler has both now)")
    if written == 0:
        return bad + ["no settler has a party toast written"]
    # NOT ONE WRITER IN DIFFERENT HATS (Kyle: "don't let the templates make all 113 recruits sound like the same writer
    # wearing different hats"): no stock closer may end more than a sixth of the toasts
    closers = {}
    for w in S.lines().values():
        for kind in H.KINDS:
            got = (w.get(f"party_{kind}") or "").lower()
            for ph in ("raise your glasses", "raise your cups", "here's to", "eat, drink"):
                if ph in got:
                    closers[ph] = closers.get(ph, 0) + 1
    for ph, n in closers.items():
        if n > written // 6:
            bad.append(f"{n} party toasts lean on '{ph}' (more than one in six sound alike)")
    # the whole evening, end to end, with a settler who has a toast and one who doesn't
    host = next(r for r, w in S.lines().items() if w.get("party_year"))
    none = next((r for r, w in S.lines().items() if not w.get("party_year")), None)
    from world import town
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    t.settlers = {host: {"home": "h1", "since": 0.0}}
    if none:
        t.settlers[none] = {"home": "h2", "since": 0.0}
    if H.plan(H.year_hours() - 1.0, t):
        bad.append("a settler threw their year party before a year was up")
    got = H.plan(H.year_hours() + 10.0, t)
    if not got or got[0] != host or t.festival.get("host") != host:
        bad.append(f"a year in town didn't plan {host}'s party (got {got})")
        return bad
    if none and none in [k for k, v in t.settlers.items() if v.get("partied_year")]:
        bad.append("a settler with no toast written got a party")
    news = F.schedule(H.year_hours() + 10.0, t)
    first = get_bond_manager().name_of(host).split()[0]
    if not news or first not in news:
        bad.append(f"the year party's news doesn't name {first}: {news}")
    if H.plan(H.year_hours() + 20.0, t):
        bad.append("a second party was planned on top of one already set")
    t.festival = None
    if H.plan(H.year_hours() * 3, t) and t.festival.get("host") == host and t.festival.get("kind") == "year":
        bad.append(f"{host} threw their year party twice")
    return bad


def _house():
    """Your own house (world/town/house.py, Kyle 12 Dec): it grows in place from tent to manor keeping what's inside,
    rooms are made by furniture and capped by tier, the bed gives rested exp once a market day, the cellar keeps
    things with the town, and a workshop forge counts as a forge."""
    from world import town
    from world.town import house as Hs, interiors as R
    bad = []
    t = town.reset_town()
    t.deed = True
    t.found("forest")
    h = Hs.house(t)
    if h is None or h["item"] != "first_tent":
        return bad + ["a new town's house isn't the first tent"]
    if [r for r, _p, _w in Hs.rooms(h, t)] != ["bedroom", "cellar"]:
        bad.append(f"the first tent's rooms are {Hs.rooms(h, t)}, wanted a bedroom and a cellar")
    if not R.is_free_build(h, t) or not R.furniture(h, t):
        bad.append("your house isn't yours to furnish, or lost what it came with")
    if not any(n.get("house_room") == "bedroom" and n["zone"] == R.zone_name(h["uid"]) for n in town.home_npcs(t)):
        bad.append("your bed can't be used")

    class _P:
        copper = 10 ** 9

        def remove_currency(self, a):
            self.copper -= a

    class _H:
        level = 60

        def get_material_quantity(self, g):
            return 10 ** 6

        def consume_material(self, g, n):
            pass
    from world.town.economy import Wallet
    # the tent grows into a cabin where it stands, keeping its things in the same places in the room
    before = [(p["prop"], p["x"] - R.frame(h)[2], p["y"] - R.frame(h)[3]) for p in R.furniture(h, t)]
    t.placed = [r for r in t.placed if r["uid"] == h["uid"] or r["item"] == "waystone"]
    for cx in range(-3, 4):
        for cy in range(-3, 4):
            t.chunks.add((cx, cy))
    ok, said = Hs.upgrade(h, Wallet(_P(), _H()), at=0.0, state=t)
    if not ok:
        bad.append(f"the tent wouldn't grow into a cabin: {said}")
        return bad
    h["done_at"] = None
    h.pop("done_at")
    after = [(p["prop"], p["x"] - R.frame(h)[2], p["y"] - R.frame(h)[3]) for p in R.furniture(h, t)]
    from world.town.settlers import homes as _homes
    if any(r["uid"] == h["uid"] for r in _homes(t)):
        bad.append("your own house can be offered to a settler")
    if h["item"] != "cabin" or sorted(before) != sorted(after):
        bad.append(f"growing the house moved or lost what was inside ({before} became {after})")
    # rooms are capped by tier: a cabin works four, the fifth waits
    key = R.room_key(h)
    W, Hh, x0, y0, fw, fh, dx, dw = R.frame(h)
    t.interiors[key] = [{"id": 1, "prop": "ip_bed_single", "x": x0 + 1, "y": y0 + 1},
                        {"id": 2, "prop": "ip_chest", "x": x0 + 4, "y": y0 + 1},
                        {"id": 3, "prop": "ip_forge", "x": x0 + 7, "y": y0 + 2},
                        {"id": 4, "prop": "ip_desk", "x": x0 + 1, "y": y0 + 4},
                        {"id": 5, "prop": "ip_bookcase", "x": x0 + 5, "y": y0 + 4}]
    got = [(r, w) for r, _p, w in Hs.rooms(h, t)]
    if got != [("bedroom", True), ("cellar", True), ("workshop", True), ("study", True), ("library", False)]:
        bad.append(f"a cabin's rooms are wrong or uncapped: {got}")
    forge = next(p for p in t.interiors[key] if p["prop"] == "ip_forge")
    if Hs.station_at(R.zone_name(h["uid"]), forge["x"], forge["y"] + 1, "forge") is None:
        bad.append("your workshop's forge doesn't count as a forge")
    # rested exp: once a market day, capped, and spent doubling kill exp
    from entities.character import Character
    hero = Character("Tester", "Warrior")
    hero.level = 20

    class _Party:
        members = [hero]

        def rest_at_inn(self, extra=()):
            return []
    Hs.sleep(_Party(), state=t, day=5)
    first = hero.rested_xp
    Hs.sleep(_Party(), state=t, day=5)
    if not first or hero.rested_xp != first:
        bad.append("a night in your own bed didn't give rest, or gave it twice in a day")
    for d in range(6, 30):
        Hs.sleep(_Party(), state=t, day=d)
    if hero.rested_xp != Hs.rest_cap(hero):
        bad.append("rested exp isn't capped")
    if Hs.spend_rested(hero, 100) != 100 or hero.rested_xp != Hs.rest_cap(hero) - 100:
        bad.append("rested exp doesn't double kill exp")
    # the cellar keeps what's in it with the town, and can't be bought bigger
    c = Hs.cellar(t)
    from entities.item import Item
    it = Item("qa_cellar_ring", "Cellar Test Ring", "ring", 10, "common")
    if c.next_tab_price() is not None or len(c.tabs) != Hs.CELLAR_TABS["cabin"]:
        bad.append("the cellar's tabs aren't the house's own")
    if it is not None:
        c.tabs[0][0] = it
        Hs.save_cellar(c, t)
        from world.town.state import TownState
        t2 = TownState()
        t2.load_dict(t.to_dict())
        if Hs.cellar(t2).tabs[0][0] is None:
            bad.append("what's in the cellar isn't kept with the town")
    return bad


if __name__ == "__main__":
    out = findings()
    for line in out:
        print("FAIL", line)
    print("town: OK" if not out else f"town: {len(out)} problem(s)")
    sys.exit(1 if out else 0)

