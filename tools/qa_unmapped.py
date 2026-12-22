"""QA for THE UNMAPPED (world/unmapped): the clips, a depth's map, its pulls and boss, loot, banking, wipes,
records, and the gate in town. Prints "unmapped: OK" when everything holds.

    SDL_VIDEODRIVER=dummy python3 tools/qa_unmapped.py
"""
import contextlib
import io
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

FAILS = []


def check(ok, what):
    if not ok:
        FAILS.append(what)
        print("FAIL", what)


def A_tier(aid):
    from world.unmapped import affixes as A
    return A.tier(aid)


def _run():
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((1280, 720))
    from world.zone_manager import ZoneManager
    from world import town
    from world.town.town_map import TOWN_ZONE
    from world.unmapped import UNMAPPED_ZONE, clips as C, bosses as B, run as R
    from entities.character import Character
    from entities.item import Item

    # ---- the clips and the boss pool
    cl = C.clips()
    check(len(cl) >= 800, f"only {len(cl)} clips")
    check(all(c.get("trash") for c in cl), "a clip with no trash")
    hidden = [c for c in cl if c.get("hidden")]
    check(hidden, "no hidden clips recorded (the filter would never be tested)")
    usable = C.usable()
    check(not any(c.get("hidden") and not C.found(c["zone"]) and not C.found(c.get("table_zone")) for c in usable), "an undiscovered hidden place is usable")
    pool = B.pool()
    check(len(pool) >= 300, f"only {len(pool)} bosses in the pool")
    cands = B.candidates()
    check(any(h for _, h, _ in cands), "no hidden bosses recorded (the filter would never be tested)")
    in_pool = {n for n, _ in pool}
    check(not any(h and n in in_pool and not B.beaten(n) for n, h, _ in cands),
          "a hidden boss you haven't killed can turn up")

    t = town.reset_town()
    t.deed = True
    t.found("forest")
    zm = ZoneManager()
    town.install(zm)
    hero = Character("Tester", "Warrior")
    hero.level = 60

    # ---- the gate in town
    rec = t.place("unmapped_gate", 290, 300)
    from world.town import works
    if works.status(rec) == "done":
        check([n for n in town.home_npcs(t) if n.get("unmapped_gate")], "no way into the Unmapped beside a built gate")

    # ---- a depth
    run = R.start(zm, hero, 1, rng=random.Random(3))
    check(run is not None, "the run didn't start")
    if run is None:
        return
    check(zm.current_zone.name == UNMAPPED_ZONE, "start didn't take you into the Unmapped")
    tm = zm.current_zone
    check(tm.is_walkable(zm.player_x, zm.player_y), "you start on an unwalkable tile")
    sp = zm.cave_spawns.spawns
    bosses = [s for s in sp if s.is_boss]
    check(len(bosses) == 1, f"a depth has {len(bosses)} bosses, not one")
    check(R.GROUPS_MIN <= len(sp) - len(bosses) <= R.GROUPS_MAX, f"a depth has {len(sp) - len(bosses)} pulls")
    check(all(tm.is_walkable(s.x, s.y) for s in sp), "a pull stands on an unwalkable tile")
    m = zm.cave_spawns.build_monsters(sp[0])[0]
    # the first pull can roll an elite when the game's list of creatures grows, and an elite hits harder on purpose
    want = R.ELITE_POWER if getattr(m, "unmapped_elite", False) else 1.0
    check(getattr(m, "_unmapped", None) == want, "depth 1's monsters aren't at the base power")
    check(m.level == 60, f"a 60 track trash mob is level {m.level}")
    from world.difficulty import factor, kind_of
    b = zm.cave_spawns.build_monsters(bosses[0])[0]
    check(kind_of(b) == "boss", "the depth's boss isn't scaled as a boss")
    way = R.way_on_npc(UNMAPPED_ZONE)
    check(way and way[0].get("unmapped_way"), "no way on at the end of the depth")
    check(zm.respawn_point()[0] == TOWN_ZONE, "dying in the Unmapped doesn't send you home")

    # ---- the boss holds the gate shut, and clearing opens the doors
    check(run.boss_alive(zm), "the boss counts as dead before it's fought")
    for s in sp:
        zm.cave_spawns.consume(s)
    check(not run.boss_alive(zm), "the boss counts as alive after it's down")
    run.clear()
    check(R.records()["best"].get("60") == 1, "the deepest depth wasn't recorded")
    run.roll_doors(random.Random(1))
    check(2 <= len(run.doors) <= 3, f"{len(run.doors)} doors")
    check(len({d["clip"]["zone"] + str(d["clip"].get("x")) for d in run.doors}) == len(run.doors), "two doors go to the same place")
    check(all(d.get("boss") for d in run.doors), "a door doesn't show its boss")

    # ---- deeper is stronger, and carried gear isn't yours until a checkpoint
    check(R.go_on(zm, 0, random.Random(2)) and run.depth == 2, "a door didn't take you to depth 2")
    m2 = zm.cave_spawns.build_monsters(zm.cave_spawns.spawns[0])[0]
    check(abs(m2._unmapped - (1 + R.POWER_PER_DEPTH)) < 1e-6 or getattr(m2, "unmapped_elite", False),
          "depth 2 isn't 1% stronger")
    it = Item("um_test_blade", "Test Blade", "main_hand", 70, "rare")
    run.add_item(it)
    run.add_fragments(5)
    check(run.carried_count() == 2, "carried things aren't counted")
    before = len([x for x in hero.inventory if x])
    zm.transition_to_zone(TOWN_ZONE, *town.arrival_tile(), via_portal=False)      # a wipe
    check(R.current() is None, "leaving the Unmapped by a wipe didn't end the run")
    check(len([x for x in hero.inventory if x]) == before, "a wipe kept what was carried")
    said = R.pop_notice() or ""
    check("stayed behind" in said, "a wipe didn't say what was lost")

    # ---- a boss kill leaves Fragments, goods and (here, forced) gear on the ladder, all carried
    from entities.loot_generator import LootGenerator

    class _Eng:
        loot_generator = LootGenerator()
        player = hero

    class _Lucky(random.Random):
        def random(self):
            return 0.0
    run = R.start(zm, hero, 1, rng=random.Random(9))
    boss = zm.cave_spawns.build_monsters([s for s in zm.cave_spawns.spawns if s.is_boss][0])[0]
    said = R.loot(boss, _Eng(), rng=_Lucky(4))
    c = run.carried
    check(c["fragments"] >= R.FRAGMENTS["boss"], "a boss left no Fragments")
    check(c["goods"], "a boss left no goods for the town")
    check(c["items"] and c["items"][0].item_level == R.ilvl_at(1), "a boss's gear isn't on the item level ladder")
    check(said and "checkpoint" in said[0], "the loot line doesn't say it's only yours at a checkpoint")
    R.leave(zm)
    R.pop_notice()

    # ---- a checkpoint banks
    run = R.start(zm, hero, 1, rng=random.Random(5))
    run.depth = R.CHECKPOINT
    run.add_item(Item("um_test_ring", "Test Ring", "finger", 70, "rare"))
    for s in zm.cave_spawns.spawns:
        zm.cave_spawns.consume(s)
    run.clear()
    check(any(getattr(x, "name", "") == "Test Ring" for x in hero.inventory if x), "a checkpoint didn't bank the gear")
    check(run.carried_count() == 0, "banked things are still counted as carried")
    check(R.CHECKPOINT in R.starts("60"), "a reached checkpoint isn't offered as a start")
    R.leave(zm)
    check(zm.current_zone.name == TOWN_ZONE, "leaving didn't bring you home")

    # ---- the chest at the end of a depth, and Hollow Chests' mimics
    run = R.start(zm, hero, 1, rng=random.Random(11), affixes=["hollow_chests"])
    c = run.chest
    check(c is not None, "a depth has no chest")
    if c:
        tm = zm.current_zone
        check(tm.is_walkable(*run.chest_spot()), "you can't stand where the chest is used from")
        check(any(n.get("unmapped_chest") for n in R.way_on_npc(UNMAPPED_ZONE)), "the chest can't be used")
        c["mimic"] = False
        from world.unmapped.run import CHEST_LOOKS
        check(run.look_at_chest() in CHEST_LOOKS, "looking over a chest said something of its own")
        what, said = run.open_chest(zm, random.Random(1))
        check(what == "loot" and run.carried["fragments"] > 0 and said, "an ordinary chest gave nothing")
        check(not any(n.get("unmapped_chest") for n in R.way_on_npc(UNMAPPED_ZONE)), "an opened chest can still "
                                                                                       "be opened")
        check(not any(lm.get("sprite_key") == R.CHEST_ART for lm in tm.landmarks), "an opened chest is still drawn")
        run.chest.update({"opened": False, "mimic": True, "looked": False, "look": None})
        check(run.look_at_chest() in CHEST_LOOKS, "looking over a mimic gave it away")
        what, got = run.open_chest(zm, random.Random(1))
        m = got[0] if got else None
        check(what == "mimic" and m is not None and m.name == R.MIMIC, "opening a mimic didn't start a fight")
        if m is not None:
            check(getattr(m, "unmapped_elite", False) and getattr(m, "_unmapped_mimic", False),
                  "the mimic isn't an elite")
            before = run.carried["fragments"]
            R.loot(m, _Eng(), rng=random.Random(2))
            check(run.carried["fragments"] - before >= 2 * R.FRAGMENTS["elite"], "a mimic didn't pay double")
    R.leave(zm)
    R.pop_notice()
    run = R.start(zm, hero, 1, rng=random.Random(11), affixes=[])
    for _ in range(40):
        if run.chest:
            check(not run.chest["mimic"], "a chest was a mimic without Hollow Chests")
        run.chest = run._place_chest(zm.current_zone, *run.clip["arena"], random.Random(_))
    R.leave(zm)
    R.pop_notice()

    # ---- the gate stands inside the arena, on the map, with the boss in front of it
    from world.unmapped import clips as C
    gate_top_ok = 0
    for clip in C.clips()[:200]:
        ax, ay = clip["arena"]
        from world.town.town_map import footprint
        w, h = footprint(C.GATE_ART, 3.4)
        gate_top_ok += (ay - h + 1) >= 0
    check(gate_top_ok == 200, f"{200 - gate_top_ok} of 200 gates would stand partly off the top of their map")

    # ---- U3: curses on the run
    from world.unmapped import curses as K, events as EV, blessings as BL
    check(len(K.CURSES) == 20, f"{len(K.CURSES)} curses, not 20")
    check(K.offer_due(3, 5) and not K.offer_due(5, 5) and not K.offer_due(4, 5) and not K.offer_due(15, 5),
          "curses are offered on the wrong depths")
    import re as _re
    for table, what in ((K.CURSES, "curse"), (BL.BLESSINGS, "blessing")):
        for key, row in table.items():
            for sent in _re.split(r"(?<=[.!?])\s+", row[1]):
                check(len(sent.split()) >= 3, f"{what} {key}: a short sentence, '{sent}'")
    run = R.start(zm, hero, 1, rng=random.Random(21), affixes=[])
    run.take_curse("old_blood")
    run.take_curse("unwelcome_guest")
    run.take_curse("strangers_face")
    run.enter(zm, {"clip": run.clip, "boss": run.boss}, random.Random(3))
    sps = zm.cave_spawns.spawns
    check(all(m[3] == hero.level + 1 for s in sps for m in s.members), "Old Blood didn't raise every enemy a level")
    bsp = [s for s in sps if s.is_boss][0]
    check(len(bsp.members) >= 2, "the Unwelcome Guest didn't join the boss")
    bm = zm.cave_spawns.build_monsters(bsp)
    check(any(getattr(m, "unmapped_elite", False) and not getattr(m, "is_boss", False) for m in bm),
          "the Unwelcome Guest isn't an elite")
    trash_names = {m[2] for s in sps if not s.is_boss for m in s.members}
    check(not trash_names <= set(run.clip["trash"]), "the Stranger's Face pulls came from the depth's own place")
    got = run.add_fragments(100)
    check(got == round(100 * (1 + K.fragment_bonus(run.curses))), f"curses paid {got} of 100 Fragments")
    # Echoes: the last boss stands beside the next at half health, and pays nothing of its own
    run.take_curse("echoes")
    run.prev_boss = run.boss
    door = {"clip": run.clip, "boss": [d for d in [run.boss] if d][0]}
    old = run.boss
    from world.unmapped import bosses as Bo
    other = Bo.pick(random.Random(5), avoid=[old])
    run.enter(zm, {"clip": run.clip, "boss": other}, random.Random(4))
    bsp = [s for s in zm.cave_spawns.spawns if s.is_boss][0]
    ms = zm.cave_spawns.build_monsters(bsp)
    echo = [m for m in ms if getattr(m, "_unmapped_echo", False)]
    check(len(echo) == 1 and echo[0].name == old, "the Curse of Echoes didn't bring the last boss back")
    if echo:
        from world.difficulty import factor
        check(abs(getattr(echo[0], "_unmapped_health", 1) - 0.5) < 1e-6, "the echo isn't at half health")
        before = run.carried["fragments"]
        R.loot(echo[0], _Eng(), rng=random.Random(1))
        check(run.carried["fragments"] == before, "an echo paid out like a boss")
    # Twin Affix, the Unbanked and Inheritance
    run.affixes = []
    run.take_curse("twin_affix")
    check(len(run.affixes) == 1 and A_tier(run.affixes[0]) in ("mild", "nasty"), "the Twin Affix didn't open a slot")
    run.take_curse("unbanked")
    run.take_curse("inheritance")
    run.add_item(Item("um_test_unbanked", "Unbanked Ring", "finger", 70, "rare"))
    run.depth, run.cleared = 5, False
    for s in zm.cave_spawns.spawns:
        zm.cave_spawns.consume(s)
    said = run.clear()
    check(run.carried_count() > 0 and any("doesn't bank" in x for x in said), "the Unbanked didn't stop a bank")
    run.depth, run.cleared = 10, False
    said = run.clear()
    check(run.carried_count() == 0, "the checkpoint after the Unbanked didn't bank")
    check(any("Inheritance pays out" in x for x in said), "Inheritance didn't pay its piece of gear")
    # Withering grows with depth, to its cap
    run.curses, run.taken_at = ["withering"], {"withering": 10}
    run.depth = 14
    check(abs(run.health_cut() - 0.08) < 1e-9, "Withering didn't take 2% a depth")
    run.depth = 100
    check(abs(run.health_cut() - 0.20) < 1e-9, "Withering went past 20%")
    run.curses = []
    # the curse offer comes after depth 3
    run.depth, run.cleared = 3, False
    run.clear()
    check(run.curse_offer and len(run.curse_offer) == 2, "no curse was offered after depth 3")
    # cooldowns come back each depth
    ab = next(iter(hero.ability_book.abilities.values()))
    ab.turns_remaining = 4
    run.enter(zm, {"clip": run.clip, "boss": run.boss}, random.Random(6))
    check(ab.turns_remaining == 0, "cooldowns didn't come back at the start of a depth")
    R.leave(zm)
    R.pop_notice()

    # ---- U3: shrines and events
    check(len(EV.EVENTS) >= 10, "fewer than ten shrines and events")
    for eid, ev in EV.EVENTS.items():
        for sent in _re.split(r"(?<=[.!?])\s+", ev["text"]):
            check(len(sent.split()) >= 3, f"{eid}: a short sentence, '{sent}'")
        check(" - " not in ev["text"] and "\u2014" not in ev["text"], f"{eid}: a dash in its writing")
        check(any(c == "leave" for c, _ in ev["choices"]), f"{eid}: no way to walk on by")
        import os as _os
        check(_os.path.exists(ev["art"]), f"{eid}: its art is missing")
    run = R.start(zm, hero, 1, rng=random.Random(30), affixes=[], party=None)
    placed = 0
    for seed in range(60):
        run.event = None
        # a fresh stretch each time: sixty events on the one map soon filled it up
        from world.unmapped import clips as _clips
        spot = random.Random(seed + 900).choice(_clips.usable())
        fresh = _clips.build(spot, zm, 2, rng=random.Random(seed))
        ev = run._place_event(fresh, fresh.clip_used, random.Random(seed))
        if ev:
            placed += 1
            check(fresh.is_walkable(ev["sx"], ev["sy"]), f"{ev['id']}: you can't stand where it's used")
    check(10 <= placed <= 40, f"an event turned up on {placed} of 60 depths")

    def try_event(eid, choice, seed=1):
        run.event = {"id": eid, "x": 0, "y": 0, "sx": 0, "sy": 0, "done": False}
        return run.resolve_event(choice, random.Random(seed))
    hero.current_health = 10
    try_event("moon_well", "drink")
    check(hero.current_health == hero.health, "the Moonwell didn't heal")
    run.carried["fragments"] = 5
    lines, _f = try_event("black_well", "throw")
    check(not run.event["done"] and "aren't carrying" in lines[0], "the Bottomless Well took Fragments you don't have")
    run.carried["fragments"] = 40
    n_bless = len(run.blessings)
    try_event("black_well", "throw")
    check(run.carried["fragments"] == 20 and len(run.blessings) == n_bless + 1, "the Bottomless Well didn't trade")
    n_curse = len(run.curses)
    try_event("echo_wagon", "sell")
    check(len(run.curses) == n_curse + 1, "the Echo Wagon didn't give a curse for its Fragments")
    lines, fight = try_event("skull_totem", "smash")
    check(fight and all(getattr(m, "unmapped_elite", False) for m in fight), "knocking down the totem didn't "
                                                                             "start an elite fight")
    try_event("antlered_altar", "pray")
    check(len(run.curses) == n_curse, "the Antlered Altar didn't lift the last curse")
    run.affixes = ["fortified"]
    lines, _f = try_event("hungry_brazier", "feed")
    check(not run.event["done"], "the Hungry Brazier fed on nothing")
    run.add_item(Item("um_test_fuel", "Fuel", "finger", 70, "rare"))
    try_event("hungry_brazier", "feed")
    check(run.affixes == [] and not run.carried["items"], "the Hungry Brazier didn't trade gear for an affix")
    try_event("green_spire", "touch")
    check(len(run.affixes) == 1 and run.extra_frag == 0.25, "the Green Spire didn't add an affix and its pay")
    try_event("runed_block", "strike")
    n = len(run.roll_doors(random.Random(1)))
    check(n >= 3, "the Runed Block's extra door didn't appear")
    for eid, ev in EV.EVENTS.items():
        for cid, _label in ev["choices"]:
            run.carried["fragments"] = 100
            run.add_item(Item("um_test_any", "Any", "finger", 70, "rare"))
            run.affixes = run.affixes or ["fortified"]
            try:
                try_event(eid, cid, seed=7)
            except Exception as e:      # noqa: BLE001
                check(False, f"{eid} / {cid} crashed: {e}")
    R.leave(zm)
    R.pop_notice()

    # ---- U4: the Outpost (world/unmapped/loadout.py)
    from world.unmapped import loadout as LO
    from world.town.economy import Wallet
    from entities.party import Party
    party = Party(hero)
    wallet = Wallet(party, hero)
    R.records()["best"] = {"levelling": 0, "60": 0}
    check(LO.slots() == 4, f"{LO.slots()} slots at the start, not 4")
    R.records()["best"]["levelling"] = 45
    check(LO.slots() == 6, "slots don't open at depths 20 and 40 on the levelling track")
    R.records()["best"]["60"] = 100
    check(LO.slots() == 8, "you don't reach 8 slots at depth 100")
    check(LO.upgrade_cost(10) == 800 and sum(LO.upgrade_cost(n) for n in range(2, 11)) == 3072,
          "upgrading doesn't cost 8 x rank squared")
    if wallet.count("charted_fragment"):
        hero.consume_material("charted_fragment", wallet.count("charted_fragment"))
    have = 0
    line = LO.buy("whetstone_oil", wallet)
    check("costs" in line and "whetstone_oil" not in LO.owned(), "a blessing was bought without the Fragments")
    wallet.give({"charted_fragment": 4000})
    LO.buy("whetstone_oil", wallet)
    check(LO.owned().get("whetstone_oil") == 1 and wallet.count("charted_fragment") == have + 4000 - 80,
          "buying Whetstone Oil didn't cost 80")
    LO.upgrade("whetstone_oil", wallet)
    check(LO.owned()["whetstone_oil"] == 2 and wallet.count("charted_fragment") == have + 4000 - 80 - 32,
          "rank 2 didn't cost 32")
    for bid in ("surveyors_satchel", "hidden_passage", "pathfinders_knot", "treasure_nose", "lucky_pin",
                "merchants_whistle", "campfire_stories", "scavengers_eye", "fat_purse"):
        LO.owned()[bid] = 10
    for bid in ["whetstone_oil", "surveyors_satchel", "hidden_passage", "pathfinders_knot", "treasure_nose",
                "lucky_pin", "merchants_whistle", "campfire_stories", "fat_purse"]:
        LO.load(bid)
    check(len(LO.loaded()) == 8 and "full" in LO.load("scavengers_eye"), "more than 8 blessings would load")
    run = R.start(zm, hero, 1, rng=random.Random(40), affixes=["fortified"], party=party)
    check(run.loadout.get("surveyors_satchel") == 10 and len(run.loadout) == 8, "the loadout didn't go in with the "
                                                                                 "run")
    LO.unload("lucky_pin")
    check("lucky_pin" in run.loadout, "the loadout changed inside a run")
    got = run.add_fragments(100)
    check(got == 140, f"Surveyor's Satchel at rank 10 paid {got} of 100")
    n = run.add_goods("town_timber", 10)
    check(n == 10, "Scavenger's Eye counted while it wasn't loaded")
    # Hidden Passage: a gilded door, and what's behind it
    gilded = None
    for seed in range(200):
        run.cleared = True
        doors = run.roll_doors(random.Random(seed))
        g = [d for d in doors if d.get("gilded")]
        if g:
            gilded = g[0]
            break
    check(gilded is not None, "Hidden Passage at rank 10 never opened a gilded door in 200 tries")
    if gilded:
        check(all(gilded["plan"]["elites"]), "a gilded door's pulls aren't all elite")
        R.go_on(zm, run.doors.index(gilded), random.Random(1))
        check(run.gilded, "going through a gilded door didn't make a gilded depth")
        check(all(s.unmapped.get("elite") for s in zm.cave_spawns.spawns if not s.is_boss),
              "a gilded depth has a pull that isn't elite")
        check(run.add_fragments(10) == 28, "a gilded depth didn't pay double Fragments")
    # Pathfinder's Knot: the door's plan is what you get
    run.cleared = True
    doors = run.roll_doors(random.Random(77))
    d0 = doors[0]
    planned = d0["plan"]["event"]
    R.go_on(zm, 0, random.Random(5))
    check((run.event["id"] if run.event else None) == planned or (planned and run.event is None),
          "the depth didn't keep the shrine its door promised")
    # Merchant's Whistle: a merchant at the first checkpoints
    run.depth = 4
    run.cleared = True
    run.merchants = 0
    doors = run.roll_doors(random.Random(3))
    check(all(d["plan"]["event"] == "merchant" for d in doors), "no merchant waits at the next checkpoint")
    run.event = {"id": "merchant", "x": 0, "y": 0, "sx": 0, "sy": 0, "done": False}
    run.carried["fragments"] = 50
    run.resolve_event("patch", random.Random(1))
    check(run.carried["fragments"] == 35, "the merchant's patch-up didn't cost 15 Fragments")
    # depth exp, while levelling only
    low = Character("Lowbie", "Warrior")
    low.level = 40
    lp = Party(low)
    run2 = R.Run("levelling", 3, 40, low)
    run2.party = lp
    run2.clip = run.clip
    before = low.experience
    said = run2._depth_exp()
    check(low.experience > before and said and "experience" in said[0], "a cleared depth paid no exp while levelling")
    run.level = 60
    check(run._depth_exp() == [], "a cleared depth paid exp at 60")
    R.leave(zm)
    R.pop_notice()
    # the pace against questing (tools/measure_unmapped_pace.py)
    try:
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
        import io
        import contextlib
        import measure_unmapped_pace as MP
        with contextlib.redirect_stdout(io.StringIO()):
            rows = MP.main()
        for lo, hi, open_rate, dungeon_rate, um_rate, _need in rows:
            ratio = um_rate / max(1, open_rate)
            check(0.75 <= ratio <= 0.95, f"levels {lo} to {hi}: the Unmapped levels at {ratio:.0%} of questing")
            check(um_rate < dungeon_rate, f"levels {lo} to {hi}: the Unmapped levels faster than dungeons")
    except Exception as e:                  # noqa: BLE001
        check(False, f"the pace measure crashed: {e}")
    R.records().pop("loadout", None)

    # ---- U4: the Outpost's curios (world/unmapped/curios.py)
    from world.unmapped import curios as CU
    from world import collection as COL
    ids = [c["id"] for c in CU.shelf()]
    check(len(ids) == len(set(ids)), "two curios share an id")
    check(not any(c["kind"] in ("gear", "item") for c in CU.shelf()), "the Outpost sells gear")
    for c in CU.shelf():
        check(c["kind"] == "seal" or c["kind"] != "title" or 500 <= c["price"] <= 2000, f"{c['id']}: title price")
        check(c["kind"] != "mount" or 5000 <= c["price"] <= 10000, f"{c['id']}: mount price")
        check(c["kind"] not in ("title", "form", "mount") or COL.get_entry(c["id"]) is not None,
              f"{c['id']} isn't in the Collection")
        for bit in (c["name"], c["blurb"]):
            check(not any(w in bit for w in ("Theodoric", "Primordial")), f"{c['id']}: a banned word")
    check(any(c["depth"] >= 100 for c in CU.shelf()), "nothing on the curio shelf is gated deep")
    for c in CU.shelf():
        if not CU.art_ready(c):
            check(c not in CU.on_sale(), f"{c['id']} is on sale without its art")
    rec = R.records()
    keep = (dict(rec["best"]), rec.get("seals", 0), list(rec.get("curios", [])))

    class _W:
        def __init__(self, n):
            self.n = n

        def pay(self, fragments=0):
            if self.n < fragments:
                return False
            self.n -= fragments
            return True

        def count(self, _):
            return self.n
    rec["best"] = {"levelling": 0, "60": 0}
    rec["seals"] = 0
    deep = next(c for c in CU.on_sale() if c["depth"] >= 100)
    w = _W(10 ** 6)
    check("depth" in CU.buy(deep["id"], w) and w.n == 10 ** 6, "a depth-gated curio sold too shallow")
    w = _W(10)
    check("costs" in CU.buy(CU.SEAL_ID, _W(10)) or CU.seals() == 0, "the seal sold without the Fragments")
    rec["best"]["60"] = 20
    w = _W(10 ** 6)
    CU.buy(CU.SEAL_ID, w)
    check(CU.seals() == 1 and "one seal" in CU.buy(CU.SEAL_ID, w), "you can carry two Waymaker's Seals")
    # the seal saves the best carried piece on a run that ends without banking it
    run = R.start(zm, hero, 1, rng=random.Random(5))
    from entities.item import Item
    run.carried["items"] = [Item("qa_r1", "Plain Ring", "finger1", 10, "common"), Item("qa_r2", "Fine Ring", "finger1", 20, "rare")]
    before = len(rec["waiting"])
    run.end("wiped")
    check(len(rec["waiting"]) == before + 1 and CU.seals() == 0, "the Waymaker's Seal didn't save a piece")
    check("Fine Ring" in str(rec["waiting"][-1]), "the seal saved the worse piece")
    rec["waiting"] = rec["waiting"][:before]
    rec["best"], rec["seals"], rec["curios"] = keep
    R._RUN = None

    # ---- the Unmapped's achievements (world/achievements.py, "The Unmapped")
    from world import achievements as ACH
    um = [a for a in ACH.all_achievements() if a["cat"] == "The Unmapped"]
    check(len(um) >= 100, f"only {len(um)} Unmapped achievements")
    check("The Unmapped" in ACH.CATS, "the Unmapped has no achievement tab")
    ours = [a["title"] for a in um if a["title"]] + \
        [c["name"].replace("Title: ", "") for c in CU.shelf() if c["kind"] == "title"]
    others = {a["title"] for a in ACH.all_achievements() if a["title"] and a["cat"] != "The Unmapped"}
    check(len(ours) == len(set(ours)) and not set(ours) & others, "an Unmapped title shares a name with another")
    every_title = [a["title"] for a in ACH.all_achievements() if a["title"]]
    dup = sorted({t for t in every_title if every_title.count(t) > 1})
    check(not dup, f"two achievements give the same title: {dup}")
    check(any(a["title"] == "the Unmapped" and a["need"] == 100 and a["measure"] == ("um_best", "60") for a in um),
          "'the Unmapped' isn't the depth 100 title")
    check(all(a.get("hidden") for a in um if a["measure"] == ("um_stat", "mimics")),
          "the Hollow Chest achievements aren't hidden")
    for a in um:
        for w in ("Theodoric", "Primordial"):
            check(w not in a["name"] + a["blurb"], f"{a['id']}: a banned word")
    st = R.stats()
    keep = {k: (list(v) if isinstance(v, list) else v) for k, v in st.items()}
    run = R.start(zm, hero, 1, rng=random.Random(9), affixes=["fortified"])
    run.take_curse("thin_air")
    d0 = st["depths"]
    run.clear()
    check(st["depths"] == d0 + 1 and "fortified" in st["affixes"] and "thin_air" in st["curses"],
          "a cleared depth isn't counted for the achievements")
    check(ACH.progress(next(a for a in um if a["id"] == "um_affixes_at_once_1")) >= 1,
          "achievement progress doesn't read the Unmapped's counts")
    run.end("left")
    R._RUN = None
    st.clear()
    st.update(keep)

    # ---- U5: the twenty originals (world/unmapped/originals.py, combat/encounters/unmapped_originals.py)
    from world.unmapped import originals as OR
    from world.unmapped import bosses as UB
    from combat import encounters as ENC
    ENC._load()
    import json as _json
    cr = _json.loads(open("data/creatures/creatures.json", encoding="utf-8").read())["creatures"]
    kits = _json.loads(open("data/creatures/ability_kits.json", encoding="utf-8").read())["kits"]
    check(len(OR.NAMES) == 20, f"{len(OR.NAMES)} originals, not 20")
    for name in OR.NAMES:
        c = cr.get(name) or {}
        check(c.get("unmapped_original") and c.get("is_boss") and c.get("quest_only"),
              f"{name} isn't an Unmapped-only boss in the creature data (run tools/build_unmapped_originals.py)")
        check(c.get("ability_kit") in kits, f"{name} has no kit")
        check(name in ENC.BOSSES, f"{name} has no script")
        check(os.path.exists(f"assets/creatures/{OR.SPRITES[name]}.png"), f"{name} has no art")
        for w in ("Theodoric", "Primordial", "archive", "Archive", "catalogue", "wish"):
            check(w not in OR.BLURBS[name], f"{name}'s blurb hints at what it mustn't")
    check(sum(1 for _n, _h, o in UB.candidates() if o) == 20, "the originals aren't all in the boss pool")
    # every original can be beaten, and its script doesn't stall the fight (the standard five, fresh blues, depth 1)
    try:
        sys.path.insert(0, "tools")
        import sim_unmapped_originals as SO
        from world.creature_manager import CreatureManager
        from entities.loot_generator import LootGenerator
        with contextlib.redirect_stdout(io.StringIO()):
            cm_, gen_ = CreatureManager(), LootGenerator()
            res = {n: SO.one(cm_, gen_, n, 1, "fresh_buffed", 0) for n in OR.NAMES}
        for n, (won, _d, turns) in res.items():
            check(won and turns < 120, f"{n}: {'won' if won else 'lost'} in {turns} turns at depth 1")
    except Exception as e:                  # noqa: BLE001
        import traceback
        traceback.print_exc()
        check(False, f"the originals' fights crashed: {e}")

    # ---- stranger enemies deeper down: deep pulls carry creatures from other places
    keep_best = dict(R.records()["best"])
    R.records()["best"]["60"] = max(keep_best.get("60", 0), 120)
    mixed = total = 0
    for seed in range(4):
        run = R.start(zm, hero, 120, rng=random.Random(seed))
        tm_ = zm.zones[R.UNMAPPED_ZONE]["tilemap"]
        trash = set(run.clip["trash"])
        for sp in tm_.unmapped_spawns[:-1]:
            total += 1
            mixed += any(m[2] not in trash for m in sp.members)
        R.leave(zm)
    R.records()["best"] = keep_best
    check(R.strange_chance(10) == 0 and 0 < mixed < total, f"{mixed} of {total} deep pulls carry a stranger")

    # ---- U6: the Unmapped and the rest of the game
    from world.unmapped import plots as PL, voices as VO
    from world.town.state import get_town as _gt
    t6 = _gt()
    rec6 = R.records()
    keep6 = {k: (dict(v) if isinstance(v, dict) else list(v) if isinstance(v, list) else v) for k, v in rec6.items()}
    # strange plots (Kyle: "wouldn't that ruin someone's town?"): depth earns CLAIMS, nothing opens by itself, you open
    # a plot where you choose, free and empty, and its pieces are yours to place under Trophies
    if t6.founded:
        chunks0 = set(t6.chunks)
        placed0 = len(t6.placed)
        rec6["best"]["60"] = 47
        said = PL.settle(t6)
        check(PL.claims(t6) == 3 and len(said) == 3 and set(t6.chunks) == chunks0 and len(t6.placed) == placed0,
              "depth 47 didn't give 3 claims, or opened land or placed things on its own")
        check(PL.settle(t6) == [], "the claims were announced twice")
        check(PL.use_claim(t6, 40, 40) is not None, "a claim opened land that doesn't touch the town")
        spot = next((cx + 1, cy) for cx, cy in sorted(chunks0) if (cx + 1, cy) not in chunks0)
        check(PL.use_claim(t6, *spot) is None and spot in t6.chunks and PL.claims(t6) == 2,
              "a claim didn't open the chunk chosen")
        from world.town import catalog as CAT
        CAT._ITEMS = None
        mine = [i for i in CAT.items().values() if i.get("strange_plot")]
        check(len(mine) == 6 and all(os.path.exists(i["sprite"]) for i in mine), "the plots' pieces aren't in the catalog")
        check(sum(1 for i in mine if CAT.earned(i, t6)) == 6, "earned plot pieces don't show")
        from world.town.build import Builder
        from world.town.economy import Wallet
        bld = Builder(t6, Wallet(None, hero))
        check(all(bld.unlock_cost(i["id"]) == 0 for i in mine), "a strange plot's pieces cost Fragments to place")
        from world.unmapped import curios as _CU
        check(all(bld.unlock_cost(i) == 0 for i in _CU.decor_items()), "a bought curio costs Fragments again to place")
        rec6["best"]["60"] = 14
        check(not any(CAT.earned(i, t6) for i in mine) or PL.earned(t6) > 0, "plot pieces given before any claim")
        t6.chunks = chunks0
        rec6["plots"], rec6["claims_told"] = {}, 0
    # the depth-locked biomes read the real record
    from world.town import biomes as BI
    check(not BI.open_to("glowcap", 24) and BI.open_to("glowcap", 25), "Glowcap Hollow doesn't open at depth 25")
    import inspect
    import ui.town_overview as _TO
    check("best_depth_60=0" not in inspect.getsource(_TO), "the town's re-founding picker ignores the Unmapped record")
    # gentler walkouts: a wipe in the Unmapped never counts toward walking out
    from world.bond_manager import get_bond_manager
    bm = get_bond_manager()
    from entities.party import Party
    from entities.character import Character
    rid = next(iter(bm.bonds))
    pc = Character("Hero", "Warrior", level=60)
    party6 = Party(pc)
    mate = Character("Mate", "Priest", level=60)
    mate.recruit_id = rid
    party6.add_member(mate)
    b = bm.bonds[rid]
    was_in, was_w = b.in_party, b.wipes
    b.in_party = True
    bm.on_wipe(party6, unmapped=True)
    check(b.wipes == was_w, "a wipe in the Unmapped counted toward walking out")
    bm.on_wipe(party6, unmapped=False)
    check(b.wipes > was_w, "an ordinary wipe stopped counting")
    b.wipes, b.in_party = was_w, was_in
    # recruits speak: first time through, then remembering a deep run
    check(len(VO.lines()) >= len(bm.bonds), "some recruits have nothing to say about the Unmapped")
    r6 = {"best": {"60": 0, "levelling": 0}}
    got = VO.on_start(party6, r6, random.Random(1))
    check(got == (rid, "first") and rid in r6["heard_first"], f"no first line on a first run ({got})")
    r6["with"] = {rid: {"name": "Mate", "reached": 30, "track": "60"}}
    rem = [VO.on_start(party6, r6, random.Random(i)) for i in range(10)]
    check((rid, "remember") in rem, "nobody ever remembers a deep run")
    check("{depth}" not in VO.line(rid, "remember", depth=30) and "30" in VO.line(rid, "remember", depth=30),
          "the remember line doesn't say the depth")
    # the Wall of Runs: deepest runs per track, who came, and the screen draws
    rec6.update({"deepest": [], "recent": [], "with": {}})
    run6 = R.start(zm, hero, 1, rng=random.Random(4), party=party6)
    run6.cleared = True
    run6.end("left")
    R._RUN = None
    check(rec6["recent"] and rec6["recent"][-1]["with"] == ["Mate"] and rid in rec6["with"],
          "the Wall of Runs doesn't record who came")
    check(rec6["deepest"] and rec6["deepest"][0]["track"] == run6.track, "the Wall of Runs has no deepest run")
    try:
        from ui.unmapped_panel import WallPanel
        from ui.renderer import Renderer
        WallPanel(Renderer(), hero, None).render(pygame.display.get_surface())
    except Exception as e:                  # noqa: BLE001
        check(False, f"the Wall of Runs didn't draw: {e}")
    from world.town import gates as _gates
    rec6.clear()
    rec6.update(keep6)

    # ---- the ladder
    check(R.ilvl_at(1) == R.LADDER_FROM and R.ilvl_at(10000) == 75, "the item level ladder is off")

    # ---- the screens draw
    from ui.unmapped_panel import GatePanel, DoorsPanel
    from ui.renderer import Renderer
    screen = pygame.display.get_surface()
    r = Renderer()
    try:
        GatePanel(r, hero, None).render(screen)
        run = R.start(zm, hero, 1, rng=random.Random(7))
        run.roll_doors(random.Random(3))
        DoorsPanel(r, run, ["A line."]).render(screen)
        from ui.unmapped_panel import ChestPanel
        if run.chest:
            ChestPanel(r, run).render(screen)
        R.leave(zm)
    except Exception as e:                  # noqa: BLE001
        import traceback
        traceback.print_exc()
        check(False, f"an Unmapped screen didn't draw: {e}")

    _weird_checks(zm)
    _jargon_checks()
    _standing_checks(zm)
    _found_gear_checks()


def _found_gear_checks():
    """The Unmapped's gear is the game's own (Kyle, 13 Dec 2026: "drops stuff that is found in game, nothing new"):
    real hand-made items, rebuilt at the depth's item level, never from a hidden place, never a set piece."""
    import random
    from world.unmapped import gear as G
    from world.unmapped.run import ilvl_at
    p = G.pool()
    check(len(p) >= 1000, f"found gear: only {len(p)} items in the Unmapped's pool")
    hidden = G._hidden_bosses()
    check(not any(b in hidden for b, _d in p), "found gear: a hidden place's item can drop in the Unmapped")
    check(not any(d.get("set_id") for _b, d in p), "found gear: a set piece can drop in the Unmapped")
    rng = random.Random(4)
    names = set()
    for i in range(120):
        cls = rng.choice(["Warrior", "Mage", "Shaman", "Rogue", "Priest", "Druid", "Hunter", "Paladin"])
        depth = rng.choice([1, 40, 120, 200])
        it = G.pick(cls, ilvl_at(depth), rng.choice(["rare", "epic"]), rng=rng)
        if it is None:
            check(False, f"found gear: nothing for a {cls} at depth {depth}")
            continue
        names.add(it.name)
        if it.item_level != ilvl_at(depth):
            check(False, f"found gear: {it.name} came at {it.item_level}, not depth {depth}'s {ilvl_at(depth)}")
        if (it.required_level or 0) > 60:
            check(False, f"found gear: {it.name} needs level {it.required_level}")
    check(len(names) >= 90, f"found gear: only {len(names)} different pieces in 120 drops")
    for lv in (25, 40, 59):
        it = G.pick("Mage", lv, "rare", levelling=True, rng=rng)
        check(it is not None and abs(it.item_level - lv) <= 4, f"found gear: levelling at {lv} gave {it and it.item_level}")


def _standing_checks(zm):
    """The boss is stronger for each of its depth's groups of enemies still standing: 10% each, 15% an elite group."""
    import random
    from entities.character import Character
    from world.unmapped import run as R
    hero = Character("Tester", "Warrior")
    run = R.start(zm, hero, 1, rng=random.Random(21))
    if run is None:
        check(False, "standing: no run to test")
        return
    try:
        groups = run.groups
        n, el, bonus = run.standing()
        want = sum(R.STANDING_ELITE if g.unmapped.get("elite") else R.STANDING_GROUP for g in groups)
        check(n == len(groups) and abs(bonus - want) < 1e-6, f"standing: counted {n} groups at {bonus}, "
              f"expected {len(groups)} at {want}")
        bsp = [sp for sp in zm.cave_spawns.spawns if sp.is_boss][0]
        boss = [m for m in zm.cave_spawns.build_monsters(bsp) if m.is_boss][0]
        full = getattr(boss, "_unmapped_health", 1.0)
        check(getattr(boss, "_um_standing", None) == (n, el, bonus), "standing: the boss didn't take the bonus")
        for g in groups:
            zm.cave_spawns.consume(g)
        check(run.standing() == (0, 0, 0), "standing: beaten groups still count")
        boss2 = [m for m in zm.cave_spawns.build_monsters(bsp) if m.is_boss][0]
        bare = getattr(boss2, "_unmapped_health", 1.0)
        check(not getattr(boss2, "_um_standing", None) and abs(full / bare - (1 + bonus)) < 1e-6,
              f"standing: the bonus isn't {bonus:.0%} of the boss's health ({full} against {bare})")
        # a group fought and run from still counts
        groups[0].defeated = False
        check(run.standing()[0] == 1, "standing: a group fought and run from stopped counting")
    finally:
        R.leave(zm)


def _jargon_checks():
    """No game jargon in anything a player reads in the Unmapped (tools/unmapped_jargon.py)."""
    from tools.unmapped_jargon import scan
    for where, text, words in scan():
        check(False, f"jargon ({', '.join(words)}) at {where}: {text[:80]}")


def _weird_checks(zm):
    """THE DEEPER, THE WEIRDER (world/unmapped/weird.py): the ladder's steps come where they should, and a strange
    depth is never harder to walk through than the clean clip it was made from."""
    import random
    from world.unmapped import weird as W, clips as C, bosses as B
    from tools.build_tempest_quests import voice_problems
    rng = random.Random(11)
    C.ZM = zm
    for depth, banned in ((1, ("stitch", "light_from", "strays", "mirror", "unsure", "cast", "broken")),
                          (49, ("stitch", "light_from", "strays", "mirror", "unsure", "cast", "broken")),
                          (74, ("light_from", "strays", "mirror", "unsure", "cast", "broken")),
                          (99, ("strays", "mirror", "unsure", "broken")), (149, ("unsure", "broken")),
                          (199, ("unsure",))):
        for _ in range(40):
            got = W.plan(rng.choice(C.usable()), depth, rng)
            bad = [k for k in banned if k in got]
            if bad:
                check(False, f"weird: depth {depth} got {bad} too early")
                break
    if not W.art_ready("seam"):
        check(not any("seams" in W.plan(rng.choice(C.usable()), 150, rng) for _ in range(20)),
              "weird: seams planned without their art")
    if not W.art_ready("void"):
        check(not any("broken" in W.plan(rng.choice(C.usable()), 190, rng) for _ in range(30)),
              "weird: broken ground planned without its art")
    deep = [W.plan(rng.choice(C.usable()), 200, rng) for _ in range(60)]
    check(sum(1 for p in deep if p.get("stitch")) >= 20, "weird: depth 200 is hardly ever stitched")
    check(sum(1 for p in deep if p.get("unsure")) >= 10, "weird: depth 200 never loses track of where it was")
    # the deep's originals outnumber the world's bosses
    p200, p100 = B.pool(200), B.pool(100)
    share = lambda p: sum(w for n, w in p if n.startswith("um_") or w > 1) / float(sum(w for _n, w in p))  # noqa: E731
    check(share(p200) >= 0.5, f"weird: originals are only {share(p200):.0%} of the ends at depth 200")
    check(share(p100) < 0.15, f"weird: originals are already {share(p100):.0%} of the ends at depth 100")
    # build strange depths with every step forced on, and walk them
    built = stitched = mirrored = strays = 0
    for i in range(14):
        clip = rng.choice(C.usable())
        clean = C.build(clip, zm, 200)
        if clean is None:
            continue
        need = W.reached(clean, clip)
        other = C.pick(1, rng, avoid=[clip["zone"]])[0]
        weird = {"stitch": other, "stitch_side": rng.choice(("left", "right", "top", "bottom")),
                 "light_from": other["zone"], "cast": 1.0, "strays": {"zone": other["zone"], "n": 5},
                 "mirror": i % 2 == 0, "unsure": True}
        tm = C.build(clip, zm, 200, weird=weird, rng=rng)
        built += 1
        cu = tm.clip_used
        if weird["mirror"]:
            mirrored += 1
            w = tm.width
            need = {(w - 1 - x, y) for x, y in need}
            check(cu["start"] == [w - 1 - clip["start"][0], clip["start"][1]], "weird: a mirrored depth's start "
                  "wasn't flipped")
        check(need <= W.reached(tm, cu), f"weird: a strange cut of {clip['zone']} can't be walked through like "
              "the clean one")
        stitched += 1 if getattr(tm, "stitch", None) else 0
        if getattr(tm, "stitch", None):
            o = C._cut(other, zm, 200)
            check(not getattr(o, "sky", None) and C._painted(o), "weird: a sky map or an unpainted one was sewn in "
                  "as the other half")
        strays += sum(1 for lm in tm.landmarks if lm.get("stray"))
        check(getattr(tm, "tint", None) is not None, "weird: no violet cast at full strength")
        for lm in tm.landmarks:
            if lm.get("stray"):
                fy = lm["anchor_y"] + lm["height_tiles"] - 1
                check(tm.collision_layer[fy][lm["anchor_x"]] == "landmark", "weird: a stray prop you can walk "
                      "through")
                break
        if C._painted(tm):
            from ui.screens.map_screen import MapScreen
            pic = MapScreen._unmapped_picture(MapScreen.__new__(MapScreen), tm)
            check(pic is not None and pic.get_size() == (tm.width * MapScreen.UM_TILE, tm.height * MapScreen.UM_TILE),
                  "weird: the map can't paint a strange depth")
        v = voice_problems(tm.description)
        check(not v, f"weird: depth line reads badly: {tm.description} ({v})")
    check(built >= 10 and stitched >= built // 3, f"weird: only {stitched} of {built} forced stitches held")
    check(mirrored >= 5, "weird: the mirror was never tried")
    check(strays >= built, f"weird: only {strays} strays stood in {built} depths")
    for line in W.UNSURE:
        v = voice_problems(line.format(p="Feralas"))
        check(not v, f"weird: an unsure line reads badly: {line} ({v})")
    notes = W.door_notes({"stitch": other, "light_from": "Feralas", "mirror": True, "strays": {}, "broken": True},
                         C.place_name)
    for n in notes:
        check(not voice_problems(n), f"weird: a door note reads badly: {n}")



def findings():
    """For the full gate (tools/qa_quest_overhaul.py): what's wrong, as lines. Runs in its own process, because a
    run loads the whole world and the gate already holds a lot in memory."""
    import subprocess
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    env = dict(os.environ, SDL_VIDEODRIVER="dummy", PYTHONPATH=root)
    try:
        out = subprocess.run([sys.executable, os.path.abspath(__file__)], cwd=root, env=env, capture_output=True,
                             text=True, timeout=900).stdout
    except subprocess.TimeoutExpired:
        return ["the Unmapped QA took longer than 15 minutes"]
    bad = [ln[5:] for ln in out.splitlines() if ln.startswith("FAIL ")]
    if "unmapped: OK" not in out and not bad:
        bad.append("the Unmapped QA didn't finish: " + (out.strip().splitlines() or ["no output"])[-1][:200])
    return bad


def _findings_here():
    """The checks, in this process."""
    FAILS.clear()
    try:
        _run()
    except Exception as e:                  # noqa: BLE001
        import traceback
        traceback.print_exc()
        check(False, f"the Unmapped QA crashed: {e}")
    finally:
        # let the world go: the full gate holds a lot in memory already
        try:
            from world.town import reset_town
            from world.unmapped import clips as _C, run as _R
            reset_town()
            _C.ZM = None
            _R._RUN = None
        except Exception:                   # noqa: BLE001
            pass
        import gc
        gc.collect()
    return list(FAILS)


if __name__ == "__main__":
    bad = _findings_here()
    print("unmapped: OK" if not bad else f"unmapped: {len(bad)} FAILED")
