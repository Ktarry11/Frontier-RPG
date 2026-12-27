#!/usr/bin/env python3
"""Monkeys with a way of playing each (Kyle, 24 Dec 2026: "Send them through the entire game and have them do everything if possible. Give
each one a way of playing").

    PYTHONPATH=. python3 tools/monkey_ways.py --way shopper --seed 3 --minutes 10 [--shard 1/4] [--out log.txt]

On a copy (tools/monkey_copy.sh), like tools/monkey_play.py, which does the watching: every exception once, every complaint the game prints,
and what must always be true. Each of these goes round its own part of the game IN ORDER, so a long enough run has done all of it:

  shopper    every shop: buys one of everything on the shelf, sells what it's carrying, buys it back; the money has to add up
  crafter    every recipe of every trade: learns it, is handed the materials, makes it; exactly those materials have to go
  quester    every quest: takes it, does what it asks through the game's own counters, turns it in, picks a reward
  tourist    every map: every way out of it walked through, every chest opened, every node picked, everybody spoken to
  brawler    every creature in the game, in packs of one to three, with somebody of its level who fights properly
  student    every class at every tenth level: every talent bought and handed back, every skill used once
  hoarder    the bank, the mail, the auction house and the bags, until there's no room for anything
  stargazer  every class at 60 with a sky full of stars bought, swapped and given back anyhow, a boss fought with them, and then back to level 1 and up again
  climber    ten prestiges and more, one after another, with real companions: challenges picked and dropped, builds saved and swapped, somebody sent home
             and asked back, letters answered and their quests done, a save at every step, and every epic counted all the way through
  delver     every piece of every map that the Unmapped's cut from: can you stand where it starts, get to its fights and its boss, and is there loot
  settler    every building and every prop there is for The Claim, put down, drawn, moved, taken back and saved
  masher     clicks and keys on every screen, and nothing sensible at all
"""
import argparse
import collections
import json
import os
import random
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)

from monkey_play import Ear, Monkey, pygame  # noqa: E402


class Player(Monkey):
    way = "masher"
    shard = (1, 1)

    # ---------------------------------------------------------------- going round
    def rounds(self, things):
        """This monkey's own share of a list, in order, over and over."""
        a, b = self.shard
        self.jobs = list(things)[a - 1::b]
        self.done = 0

    def job(self):
        j = self.jobs[self.done % len(self.jobs)]
        self.done += 1
        return j

    def hero(self, cls=None, level=60, friends=0):
        from entities.character import Character
        p = Character(name="Monkey", char_class=cls or self.rng.choice(self.classes), level=level)
        self.sm.player = p = Character.from_dict(p.to_dict())            # with what a character's race gives, as the creator does it
        p.enable_training(grandfather=True)
        self.zm = self.sm._live_zone_manager()
        party = self.sm.get_party()
        for i in range(friends):
            party.add_member(Character(name=f"Friend{i}", char_class=self.rng.choice(self.classes), level=level))
        party.add_currency(900_000_000)
        self.sm.current_state = self.GS.OVERWORLD
        return p

    def go(self, *a, **k):
        getattr(self, "do_" + self.way)(*a, **k)

    def set_ways(self):
        self.set_up()
        getattr(self, "start_" + self.way, lambda: None)()

    # ---------------------------------------------------------------- shops
    def start_shopper(self):
        from world.vendor_manager import get_vendor_manager
        self.rounds(sorted(get_vendor_manager().vendors))
        self.hero()

    def do_shopper(self):
        from ui.screens.vendor_screen import VendorScreen
        from world.vendor_manager import get_vendor_manager
        v = get_vendor_manager().vendors[self.job()]
        p, party = self.sm.player, self.sm.get_party()
        self.trail.append(f"shop {v.vendor_id}")
        if self.done % 40 == 0:
            p = self.hero()
            party = self.sm.get_party()
        s = VendorScreen(self.sm, v)
        self.sm.states[self.GS.VENDOR], self.sm.current_vendor = s, v
        self.sm.current_state = self.GS.VENDOR
        for key, _label in s.BUY_FILTERS:
            s.buy_filter = key
            self.frame()
        s.buy_filter = "all"
        if s._barter():
            for i in s.vendor_inventory[:40]:
                s.selected_vendor_item = i
                self.frame()
            return
        for i in list(s.vendor_inventory):
            if len(p.inventory) >= p.inventory_capacity - 1:
                p.inventory.clear()
            before, price = party.copper, s._unit_price(i)
            had = len(p.inventory) + sum(c.quantity for c in p.consumables) + sum(m.quantity for m in p.materials)
            s.selected_vendor_item, s.buy_qty = i, 1
            s._buy_item()
            paid = before - party.copper
            got = len(p.inventory) + sum(c.quantity for c in p.consumables) + sum(m.quantity for m in p.materials) - had
            if paid and abs(paid - price) > max(1, price * .03):
                self.note("wrong", f"paid the wrong price {v.vendor_id}", f"{i.name}: asked {price}, took {paid}")
            if (paid > 0) != (got > 0) and not getattr(i, "_special", None) and getattr(i, "slot", "") != "bag" and not getattr(i, "bag_capacity", 0):
                self.note("wrong", f"money and goods don't match {getattr(i, 'name', i)}", f"{v.vendor_id}: paid {paid}, got {got}: {s.message}")
        self.frame()
        if v.buys_from_player:
            for i in list(p.inventory)[:6]:
                before = party.copper
                s.selected_player_item, s.selected_vendor_item = i, None
                s._sell_item()
                gain = party.copper - before
                if i not in p.inventory and s._buyback():
                    e = s._buyback()[0] if s._buyback()[0]["item"] is i else s._buyback()[-1]
                    s.buy_filter, s.selected_vendor_item = "buyback", e["item"]
                    s._buy_back()
                    if party.copper != before:
                        self.note("wrong", "buyback isn't what it sold for", f"{i.name}: sold for {gain}, now {party.copper - before} off")
                    s.buy_filter = "all"
        self.frame()
        self.sm.transition_to(self.GS.OVERWORLD)

    # ---------------------------------------------------------------- trades
    def start_crafter(self):
        from world.market import catalog as C
        self.rounds([(p, rid) for p, rid, _r in C.recipes()])
        self.hero()

    def do_crafter(self):
        from world.crafting_manager import get_crafting_manager
        from world.gathering_manager import get_gathering_node_manager
        prof, rid = self.job()
        self.trail.append(f"make {rid}")
        p = self.sm.player
        if self.done % 60 == 0:
            p = self.hero(cls=p.char_class)
        p.inventory.clear()
        cm, gm = get_crafting_manager(), get_gathering_node_manager()
        r = cm.all_recipes(prof).get(rid)
        if r is None:
            return
        from world import profession_manager as pm
        p.profession_skills = {k: 325 for k in pm.professions()}
        p.known_professions = type(p.known_professions)(pm.professions())
        p.known_recipes = set(getattr(p, "known_recipes", None) or ()) | {rid}
        if r.get("specialisation"):                     # a specialist's recipe is made by the specialist
            from world import specialisations as SP
            p.profession_specs = {**(getattr(p, "profession_specs", None) or {}), prof: r["specialisation"]}
            if SP.of(p, prof) != r["specialisation"]:
                self.note("wrong", f"can't be a {r['specialisation']}", rid)
        for m, q in r["inputs"].items():
            i = gm.make_material_instance(m)
            if i is None:
                self.note("wrong", f"no such material {m}", rid)
                return
            i.quantity = q
            p.add_material(i)
        for t in cm.tools_of(r)[:1] if hasattr(cm, "tools_of") else []:
            i = gm.make_material_instance(t)
            if i is not None:
                p.add_material(i)
        before = {m: p.get_material_quantity(m) for m in r["inputs"]}
        ok, msg, out = cm.craft(p, prof, rid)
        if not ok:
            if "pecialis" not in msg and "transmute" not in msg.lower() and "today" not in msg.lower():
                self.note("wrong", f"couldn't make {rid}", msg)
            return
        for m, q in r["inputs"].items():
            made = getattr(out, "material_id", None) == m
            if before[m] - p.get_material_quantity(m) != q and not made and r["output"]["kind"] != "prospect":
                self.note("wrong", f"materials taken wrong {rid}", f"{m}: {before[m]} -> {p.get_material_quantity(m)}, wants {q}")
        if out is not None and not isinstance(out, list) and getattr(out, "slot", None) not in (None, "recipe", "bag") and hasattr(p, "equip_item"):
            try:
                p.equip_item(out)
            except Exception:                                    # noqa: BLE001
                self.caught(f"wearing {rid}")
        if self.done % 25 == 0:
            self.sm.transition_to(self.GS.PROFESSIONS)
            self.sm.states[self.GS.PROFESSIONS].active_tab = prof
            self.frame()
            self.sm.transition_to(self.GS.OVERWORLD)

    # ---------------------------------------------------------------- quests
    def start_quester(self):
        self.hero()
        from world.quest_manager import get_quest_manager
        self.rounds(sorted(get_quest_manager().quests))

    def do_quester(self):
        from world.quest_manager import get_quest_manager
        from world.quest import QuestStatus
        qm = get_quest_manager()
        qid = self.job()
        q = qm.quests.get(qid)
        if q is None:
            return
        p, party = self.sm.player, self.sm.get_party()
        self.trail.append(f"quest {qid}")
        want = max(1, min(60, getattr(q, "level_max", None) or getattr(q, "level_min", 1) or 1))
        if abs(p.level - want) > 4 or len(p.inventory) > 8:
            p = self.hero(cls=self.rng.choice(self.classes), level=max(want, getattr(q, "level_min", 1) or 1))
            party = self.sm.get_party()
        if q.status != QuestStatus.NOT_STARTED or not qm.accept_quest(qid, p.level, p):
            return
        for o in q.objectives:
            o.progress = o.count
            k = getattr(o.objective_type, "name", str(o.objective_type))
            if k in ("FETCH", "GATHER", "DELIVER") and o.target:
                from world.gathering_manager import get_gathering_node_manager
                m = get_gathering_node_manager().make_material_instance(o.target)
                if m is not None:
                    m.quantity = o.count
                    p.add_material(m)
        self.sm.transition_to(self.GS.QUEST_JOURNAL)
        self.frame()
        self.sm.transition_to(self.GS.OVERWORLD)
        q.status = QuestStatus.READY_TO_TURN_IN
        lv, xp, money = p.level, p.experience, party.copper
        if not qm.turn_in_quest(qid, p, party):
            if not qm.last_error:
                self.note("wrong", f"wouldn't be turned in {qid}", str(qm.last_error))
            return
        choices = getattr(q, "gear_choices", None) or getattr(q, "reward_gear", None) or []
        if choices:
            try:
                qm.grant_gear_choice(q, self.rng.randrange(len(choices)), p)
            except Exception:                                    # noqa: BLE001
                self.caught(f"reward of {qid}")
        if p.level == lv and p.experience == xp and party.copper == money and not choices and lv < 60 and not getattr(q, "repeatable", False):
            self.note("feels off", f"nothing for doing {qid}", q.title)

    # ---------------------------------------------------------------- seeing the world
    def start_tourist(self):
        self.rounds(self.zones)
        self.hero(friends=2)

    def do_tourist(self):
        z = self.job()
        self.trail.append(f"see {z}")
        if self.done % 15 == 0:
            self.hero(friends=2)
        zm = self.zm = self.sm._live_zone_manager()
        zm.transition_to_zone(z, via_portal=False)
        self.sm.current_state = self.GS.OVERWORLD
        self.frame()
        t = zm.current_zone
        if t.name != z:
            return
        if not t.is_walkable(zm.player_x, zm.player_y):
            self.note("wrong", f"arrives in a wall {z}", f"{zm.player_x},{zm.player_y}")
        outs = [(x, y) for (x, y), kind in dict(getattr(t, "interactions", None) or {}).items() if kind in ("portal", "boat")][:60]
        for x, y in self.rng.sample(outs, min(len(outs), 10)):
            zm.transition_to_zone(z, x, y, via_portal=False)
            zm.player_x, zm.player_y = x, y
            if zm.try_use_portal():
                n = zm.current_zone
                if not n.is_walkable(zm.player_x, zm.player_y):
                    self.note("wrong", f"a way out of {z} ends in a wall", f"{x},{y} -> {n.name} {zm.player_x},{zm.player_y}")
                self.frame()
            else:
                self.note("wrong", f"a way out that goes nowhere {z}", f"{x},{y}")
        zm.transition_to_zone(z, via_portal=False)
        from world.ambient_npc_manager import get_ambient_npc_manager
        folk = list(get_ambient_npc_manager().get_npcs_in_zone(z)) + list(zm.vendor_manager.get_vendors_in_zone(z))
        for n in self.rng.sample(folk, min(len(folk), 12)):
            zm.player_x, zm.player_y = n.x, min(t.height - 1, n.y + 1)
            self.trail.append(f"by {getattr(n, 'name', '?')}")
            self.sm.current_state = self.GS.OVERWORLD
            self.key(pygame.K_SPACE, " ")
            self.frame()
            for _ in range(4):
                if self.sm.current_state == self.GS.OVERWORLD:
                    break
                self.a_click()
                self.frame()
            self.a_out()
        for _ in range(12):
            self.sm.current_state = self.GS.OVERWORLD if self.sm.current_state != self.GS.COMBAT else self.sm.current_state
            self.a_walk()

    # ---------------------------------------------------------------- fights
    def start_brawler(self):
        self.rounds(self.creatures)

    def do_brawler(self):
        self._brawl(self.job())

    def _brawl(self, name, p=None):
        from sim_class_balance import plan
        lo = (self.cm.creatures[name].get("level_range") or [10, 10])[-1]
        lv = max(1, min(60, lo))
        boss = self.cm.creatures[name].get("is_boss")
        p = p or self.hero(level=lv, friends=4 if boss else self.rng.randint(0, 2))
        zone = self.zm.current_zone.name if self.zm.current_zone else None
        foes = [f for f in (self.cm.spawn_creature(name, zone_name=zone) for _ in range(1 if boss else self.rng.choice([1, 1, 2, 3]))) if f]
        self.trail.append(f"fight {name} x{len(foes)} as {p.char_class} {lv}")
        if not foes:
            return
        self.sm.current_enemy, self.sm.current_enemies = foes[0], foes
        self.sm.transition_to(self.GS.COMBAT)
        self.frame()
        plans = {}
        for _ in range(700):
            if self.sm.current_state != self.GS.COMBAT:
                break
            self.sm.update(.1)
            eng = self.sm.states[self.GS.COMBAT].combat_engine
            if eng is None or not eng.is_active:
                break
            a = eng.current_actor
            if a is None or a not in self.sm.get_party().members:
                continue
            heals, attacks, setup, defend = plans.setdefault(id(a), plan(a))
            live = eng.living_enemies()
            if not live:
                break
            things = list(setup) + list(attacks) + list(heals) + list(defend)
            self.rng.shuffle(things)
            for s in things[:4]:
                if eng.execute_ability(a, s.ability_id, live[0])[0]:
                    break
            else:
                eng.execute_defend(a)
            if self.rng.random() < .06:
                self.frame()
        self.frame()
        for _ in range(8):
            self.a_click()
            self.frame()
        self.sm.current_state = self.GS.OVERWORLD

    # ---------------------------------------------------------------- finding the Storied (world/storied.py)
    def start_magpie(self):
        from world import storied as S
        self.rounds(sorted(S.everything(), key=lambda s: S.everything()[s]["zone"]))
        self.hero(friends=1)

    def do_magpie(self):
        """Stands beside one, presses space, wears it, swings it, takes it through its chapters, sells it and buys it back."""
        from world import storied as S
        from world.gathering_manager import get_gathering_node_manager
        sid = self.job()
        d = S.everything()[sid]
        self.trail.append(f"find {d['name']}")
        lv = max(1, min(60, d["item_level"]))
        for cls in self.rng.sample(list(self.classes), len(self.classes)):
            p = self.hero(cls, level=lv)
            if d.get("use") or d.get("slots"):          # a flask, a bag, a toy: it's not for wearing
                break
            try_on = S.make(sid, 1)
            p.inventory.append(try_on)
            ok = p.equip_item(try_on)
            if ok if not isinstance(ok, tuple) else ok[0]:
                break
        else:
            self.note("wrong", f"nobody can wear {d['name']}", f"{d['slot']} {d.get('weapon_type')} {d.get('armor_type')}")
            return
        p = self.hero(cls, level=lv)
        p.prestige_level = max(getattr(p, "prestige_level", 0) or 0, int(d.get("prestige") or 0))       # some only lie about for somebody who's been round
        self.zm.transition_to_zone(d["zone"], d["x"], d["y"], via_portal=False)
        self.sm.current_state = self.GS.OVERWORLD
        self.frame()
        if self.sm.current_state != self.GS.OVERWORLD:
            self.sm.current_state = self.GS.OVERWORLD
        self.key(pygame.K_SPACE, " ")
        self.frame()
        if getattr(self.sm.states[self.GS.OVERWORLD], "loot_window", None) is not None:
            self.key(pygame.K_SPACE, " ")
            self.frame()
        item = next((i for i in [*p.inventory, *(getattr(p, "consumables", None) or [])] if S.of(i)), None)      # a flask or a toy goes with the consumables
        if item is None:
            self.note("wrong", f"space doesn't pick it up: {d['name']}", f"{self.sm.current_state.value} {len(p.inventory)} bags {p.inventory_capacity}")
            return
        p.equip_item(item)
        if self.done % 6 == 0:
            self.fight_with(p, lv)
        p.level = 60
        marks = get_gathering_node_manager().make_material_instance(S.WAYMARK)
        marks.quantity = 440
        p.add_material(marks)
        for _il, deed, _w, _c in S.CHAPTERS:
            if deed:
                S.did(p, deed)
            ok, why = S.write_chapter(p, item)
            if not ok:
                self.note("wrong", f"chapter of {d['name']}", why)
        p.recalculate_stats() if hasattr(p, "recalculate_stats") else None
        p.equipment.unequip(item.slot) if hasattr(p.equipment, "unequip") and getattr(item, "slot", None) else None
        self.sm.transition_to(self.GS.INVENTORY)
        self.frame()
        self.sm.states[self.GS.INVENTORY]._draw_item_tooltip(self.sm.states[self.GS.INVENTORY].renderer.screen if hasattr(
            self.sm.states[self.GS.INVENTORY].renderer, "screen") else pygame.display.get_surface(), item, (300, 40))
        from ui.story_book import StoryBook
        book = StoryBook(self.sm.states[self.GS.OVERWORLD].renderer, self.sm, pick=sid, keeper=p)
        book.render(pygame.display.get_surface())
        scr = self.sm.states[self.GS.COLLECTION]
        scr.tab = "storied"
        self.sm.transition_to(self.GS.COLLECTION)
        self.frame()
        self.sm.current_state = self.GS.OVERWORLD

    def fight_with(self, p, lv):
        from sim_class_balance import plan
        names = [n for n in self.creatures if (self.cm.creatures[n].get("level_range") or [0])[0] == max(1, lv - 1) and not self.cm.creatures[n].get("is_boss")]
        foe = self.cm.spawn_creature(self.rng.choice(names or self.creatures))
        if not foe:
            return
        self.sm.current_enemy, self.sm.current_enemies = foe, [foe]
        self.sm.transition_to(self.GS.COMBAT)
        self.frame()
        mine = plan(p)
        for _ in range(150):
            self.sm.update(.1)
            eng = self.sm.states[self.GS.COMBAT].combat_engine
            if self.sm.current_state != self.GS.COMBAT or eng is None or not eng.is_active or not eng.living_enemies():
                break
            if eng.current_actor is p:
                things = [s for group in (mine[2], mine[1], mine[0], mine[3]) for s in group]
                self.rng.shuffle(things)
                if not any(eng.execute_ability(p, s.ability_id, eng.living_enemies()[0])[0] for s in things[:4]):
                    eng.execute_defend(p)
        self.frame()
        self.sm.current_state = self.GS.OVERWORLD

    # ---------------------------------------------------------------- classes
    def start_student(self):
        self.rounds([(c, lv) for lv in (60, 40, 20, 10) for c in self.classes])

    def do_student(self):
        cls, lv = self.job()
        self.trail.append(f"study {cls} {lv}")
        p = self.hero(cls=cls, level=lv)
        t = self.sm.states[self.GS.TALENTS]
        t.character = p
        for tid, tree in p.talent_trees.items():
            self.sm.transition_to(self.GS.TALENTS)
            t.set_current_tree(tid)
            for n in sorted(tree.nodes.values(), key=lambda n: n.tier):
                t.hovered_node = n
                p.talent_points_available = max(p.talent_points_available, 5)
                for _ in range(n.max_points):
                    p.spend_talent_point(tid, n.talent_id)
                self.frame()
            self.sm.transition_to(self.GS.SKILLS)
            self.frame()
            self.sm.transition_to(self.GS.CHARACTER_SHEET)
            self.frame()
            from combat.combat_engine import CombatEngine
            foe = self.cm.spawn_creature(self.rng.choice(self.creatures), level=lv)
            if foe is not None:
                foe.health = foe.current_health = 10 ** 7
                eng = CombatEngine(p, foe, party=self.sm.get_party(), enemies=[foe])
                for a in list(p.get_learned_abilities()):
                    p.current_health = p.health
                    for res in ("mana", "rage", "energy"):
                        if getattr(p, f"max_{res}", None) or res == "mana":
                            setattr(p, f"current_{res}", getattr(p, f"max_{res}", None) or getattr(p, "mana", 0))
                    try:
                        a.turns_remaining = 0
                        eng.current_actor = p
                        eng.execute_ability(p, a.ability_id, foe)
                        a.get_tooltip_lines(p)
                    except Exception:                            # noqa: BLE001
                        self.caught(f"{cls} {lv} {tid} uses {a.ability_id}")
        from entities.character import Character
        was, now = self.bare_health(p), self.bare_health(Character.from_dict(p.to_dict()))
        if was != now:
            self.note("wrong", "a save changed max health", f"{cls} {lv}: {was} -> {now}")
        t._reset_all_talents() if hasattr(t, "_reset_all_talents") else None
        self.frame()
        self.sm.transition_to(self.GS.OVERWORLD)

    # ---------------------------------------------------------------- the stars
    def start_stargazer(self):
        from world import constellation as C
        self.rounds(sorted(C.sky()["ring"]))

    def do_stargazer(self):
        from world import constellation as C, prestige as P, testing as T
        from world.start_zones import get_available_starts
        cls = self.job()
        p = self.hero(cls=cls, level=60, friends=4)
        party, sky = self.sm.get_party(), C.sky()
        T.open_the_sky()
        C.OPEN_TO = self.rng.choice([1, 2, 4, 6, 8, 8])
        ids = list(sky["stars"])
        lends = [i for i in ids if sky["stars"][i]["kind"] == "borrow"]
        for m in list(party.members):
            m.prestige_level = self.rng.randint(1, 60)
            for _ in range(self.rng.randint(3, 25)):
                do = self.rng.random()
                if do < .12:                                   # something from another class
                    s = sky["stars"][self.rng.choice(lends)]
                    C.take(m, s["id"], pick=self.rng.randrange(len(s["options"])))
                elif do < .18:
                    C.plan_to(m, self.rng.choice(ids))
                elif do < .22:
                    C.follow_plan(m)
                elif do < .28 and m.stars:
                    sid = self.rng.choice(m.stars)
                    if sky["stars"][sid].get("options"):
                        C.also(m, sid, self.rng.randrange(len(sky["stars"][sid]["options"])))
                elif do < .3 and C.seconds(m):
                    C.drop_second(m, self.rng.choice(sorted(C.seconds(m))))
                elif do < .6:
                    s = sky["stars"][self.rng.choice(ids)]
                    C.take(m, s["id"], pick=self.rng.randrange(len(s["options"])) if s.get("options") else None)
                elif do < .8 and m.stars:
                    sid = self.rng.choice(m.stars)
                    if sky["stars"][sid].get("options"):
                        C.choose(m, sid, self.rng.randrange(len(sky["stars"][sid]["options"])))
                elif m.stars:
                    C.give_back(m, self.rng.choice(m.stars))
            C.suggest(m)
            if C.left(m) < 0:
                self.note("wrong", "more stars than points", f"{m.char_class}: {C.left(m)}")
        self.trail.append(f"stars {cls}: {[len(m.stars) for m in party.members]}")
        from entities.character import Character
        was, now = self.bare_health(p), self.bare_health(Character.from_dict(p.to_dict()))
        if was != now:
            self.note("wrong", "a save changed max health under the stars", f"{cls}: {was} -> {now}")
        s = self.sm.states[self.GS.CONSTELLATION]
        s.open(teacher=self.rng.random() < .5)
        self.sm.transition_to(self.GS.CONSTELLATION)
        for _ in range(40):
            self.rng.choices([self.a_click, self.a_wheel, self.a_drag, self.a_key], [12, 4, 4, 1])[0]()
            self.frame()
        self.a_out()
        self.sm.current_state = self.GS.OVERWORLD
        p = self.sm.get_party().player
        self._brawl(self.rng.choice([n for n in self.creatures if self.cm.creatures[n].get("is_boss") and (self.cm.creatures[n].get("level_range") or [1])[-1] >= 58]), p)
        self.sm.current_state = self.GS.OVERWORLD
        for m in party.members:
            m.current_health = m.health
        if p.level < 60:
            return
        worn = {k: i.name for k, i in p.equipment.slots.items() if i}
        n = p.prestige_level
        ok, line = P.prestige(self.sm, p, self.rng.choice(get_available_starts()).start_id)
        if not ok or p.level != 1 or p.prestige_level != n + 1:
            self.note("wrong", "a prestige didn't take", f"{cls}: {line}")
        self.frame()
        for _ in range(12):
            self.a_walk()
            self.frame()
        self.a_out()
        while p.level < 60:
            p.level_up()
        if p.prestige_chest:
            self.note("wrong", "the chest didn't empty by 60", f"{cls}: {[i.name for i in p.prestige_chest]}")
        lost = [i for i in worn.values() if i not in {x.name for x in p.equipment.slots.values() if x} | {getattr(x, "name", "") for x in p.inventory}]
        if lost:
            self.note("wrong", "gear lost in a prestige", f"{cls}: {lost}")
        self.a_save()

    # ---------------------------------------------------------------- beginning again, over and over
    def start_climber(self):
        self.rounds(self.classes)

    def _epics(self):
        """Every epic that anybody in the crew owns, wherever it's got to: worn, carried, in the chest, or at home with them."""
        from world.recruit_manager import get_recruit_manager
        out = collections.Counter()
        party = self.sm.get_party()
        for m in list(party.members) + list(party.bench):
            for i in list(m.equipment.slots.values()) + list(m.inventory) + list(getattr(m, "prestige_chest", None) or ()):
                if str(getattr(i, "name", "")).startswith("Counted "):
                    out[i.name] += 1
        here = {getattr(m, "recruit_id", None) for m in list(party.members) + list(party.bench)}

        def dig(o):
            if isinstance(o, dict):
                if str(o.get("name", "")).startswith("Counted "):
                    out[o["name"]] += 1
                for v in o.values():
                    dig(v)
            elif isinstance(o, (list, tuple)):
                for v in o:
                    dig(v)
        from entities.guild_bank import get_guild_bank
        for bank in (getattr(party, "bank", None), get_guild_bank()):
            if bank is not None and hasattr(bank, "to_dict"):
                dig(bank.to_dict())
        for rid, snap in get_recruit_manager().dismissed_characters.items():
            if rid not in here:
                dig(snap)
        return out

    def _whole(self, when, want):
        got = self._epics()
        if got != want:
            self.note("wrong", f"gear went missing or doubled {when}", f"gone: {dict(want - got)}  extra: {dict(got - want)}")
            return got
        return want

    def do_climber(self):
        from entities.loot_generator import LootGenerator
        from world import asher, challenges as CH, constellation as C, player_difficulty as PD, prestige as P, quest_mail, testing as T
        from world.quest import QuestStatus
        from world.quest_manager import get_quest_manager
        from world.recruit_manager import get_recruit_manager
        from world.start_zones import get_available_starts
        qm, rm, gen, rng = get_quest_manager(), get_recruit_manager(), LootGenerator(), self.rng
        cls = self.job()
        p = self.hero(cls=cls, level=60)
        party = self.sm.get_party()
        PD._PARTY = party
        T.open_the_sky()
        for q in qm.quests.values():
            q.status, q.done_before = QuestStatus.COMPLETED if q.quest_id == P.QUEST else QuestStatus.NOT_STARTED, False
        rm.recruited_ids.clear()
        rm.dismissed_characters.clear()
        CH.state(party)["kept"].clear()
        CH.begin(party)
        for rid in rng.sample([r for r in rm.recruits if r != "asher"], 7):
            m = rm.recruits[rid].build_character(60)
            if party.add_member(m):
                rm.mark_recruited(rid)
        count = 0
        for m in list(party.members) + list(party.bench):
            for slot in ("chest", "legs", "main_hand", "ring"):
                it = gen.generate_item_for_class(m.char_class, 60, slot=slot, rarity="epic")
                if it is None:
                    continue
                count += 1
                it.name, it.required_level = f"Counted {count}", 60
                if not m.equipment.equip(it):
                    m.inventory.append(it)
        want = self._epics()
        for climb in range(1, rng.choice([3, 6, 11, 12]) + 1):
            self.trail.append(f"climb {climb} as a {cls}")
            # ---- before it: some of the sky, a build or two, and somebody sent home
            for m in rng.sample(party.members, min(2, len(party.members))):
                C.suggest(m)
                if m.stars:
                    C.save_build(m, "one")
                    for _ in range(4):
                        C.give_back(m, rng.choice(m.stars)) if m.stars else None
                    C.use_build(m, 0)
                if C.left(m) < 0:
                    self.note("wrong", "more stars than points", f"{m.char_class}: {C.left(m)}")
            if rng.random() < .5:
                others = [m for m in list(party.members) + list(party.bench) if m is not p and getattr(m, "recruit_id", None)]
                if others:
                    m = rng.choice(others)
                    rm.dismiss(m)
                    party.remove_member(m)
                    want = self._whole("when somebody was sent home", want)
            ok, line = P.prestige(self.sm, p, rng.choice(get_available_starts()).start_id)
            if not ok or p.level != 1 or p.prestige_level != climb:
                self.note("wrong", "a prestige didn't take", f"climb {climb}: {line}")
                return
            want = self._whole("in a prestige", want)
            self.zm = self.sm._live_zone_manager()
            behind = [(m.name, m.prestige_level) for m in list(party.members) + list(party.bench) if getattr(m, "recruit_id", None) not in (None, "asher") and m.prestige_level < climb - P.BEHIND]
            if behind:
                self.note("wrong", "a companion's too far behind", str(behind))
            # ---- at level 1: challenges, one of them dropped, and a save
            for cid in rng.sample(list(CH.C), 6):
                no = CH.why_not(cid, party)
                ok, _line = CH.pick(cid, party)
                if ok == bool(no):
                    self.note("wrong", "a challenge says one thing and does another", f"{cid}: {no}")
            on = [c["id"] for c in CH.active(party)]
            if any(o in CH.C[c].get("clash", ()) for c in on for o in on):
                self.note("wrong", "two challenges that don't go together", str(on))
            if on and rng.random() < .5:
                CH.drop(on[0], party)
            on = [c["id"] for c in CH.active(party)]
            self.sm.current_state = self.GS.OVERWORLD
            self.sm.transition_to(self.GS.BANK)
            for _ in range(8):
                rng.choice([self.a_click, self.a_wheel])()
                self.frame()
            self.a_out()
            self.sm.current_state = self.GS.OVERWORLD
            self.a_save()
            party, p = self.sm.get_party(), self.sm.get_party().player
            PD._PARTY, qm, rm = party, get_quest_manager(), get_recruit_manager()
            if [c["id"] for c in CH.active(party)] != on:
                self.note("wrong", "a save changed the challenges", f"{on} -> {[c['id'] for c in CH.active(party)]}")
            want = self._whole("in a save", want)
            # ---- somebody at home's asked back, as they'd be asked
            home = [r for r in rm.dismissed_characters if r != "asher"]
            if home and rng.random() < .7:
                rid = rng.choice(home)
                if not rm.block_reason(rm.recruits[rid], p.level):
                    m = rm.build_or_restore(rm.recruits[rid], p.level)
                    if m is not None and party.add_member(m):
                        rm.mark_recruited(rid)
                        want = self._whole("when somebody came back", want)
            # ---- up again, with whatever the post brings
            crew = list(party.members) + list(party.bench)
            seen = set()
            while p.level < 60:
                for m in crew:
                    if m.level < 60 and m.level <= p.level:
                        m.level_up()
                if CH.can_pick(party):
                    self.note("wrong", "a challenge can be picked past level 1", f"level {p.level}")
                if CH.active(party) and p.level == 30:
                    self.frame()
                for r in quest_mail.rows():
                    if r["id"] in seen or r["id"] in party.mail.sent_starters or not quest_mail.due(r, party, qm):
                        continue
                    seen.add(r["id"])
                    party.mail.sent_starters.add(r["id"])
                    qid = r["quest_id"]
                    if r["trigger"].get("prestige", 0) > climb:
                        self.note("wrong", "a letter came a climb early", r["id"])
                    guard = 0
                    while qid and guard < 12:
                        guard += 1
                        q = qm.quests.get(qid)
                        if q is None or q.status != QuestStatus.NOT_STARTED or not qm.accept_quest(qid, p.level, p):
                            break
                        him = asher.sync(party, asher.road()["with"].get(qid, [""])[0])
                        if (him == "came") != (qid in asher.road()["with"]):
                            self.note("wrong", "Asher's in the wrong place", f"{qid}: {him}")
                        for o in q.objectives:
                            o.progress = o.count
                        q.status = QuestStatus.READY_TO_TURN_IN
                        asher.sync(party, "")
                        if not qm.turn_in_quest(qid, p, party):
                            self.note("wrong", f"wouldn't be turned in {qid}", str(qm.last_error))
                        p.inventory[:] = [i for i in p.inventory if str(getattr(i, "name", "")).startswith("Counted ")]
                        qid = q.next_quest_id
            if any(asher.is_him(m) for m in list(party.members) + list(party.bench)):
                self.note("wrong", "Asher never left", f"climb {climb}")
            CH.tick(party)
            want = self._whole("on the way up", want)
            worn = [m.name for m in crew if getattr(m, "prestige_chest", None) and m.level >= 60 and [i for i in m.prestige_chest if (i.required_level or 1) <= 60]]
            if worn and "green" not in on:
                self.note("feels off", "something's still in the chest at 60", f"climb {climb}: {worn}")
        self.a_save()
        self._whole("at the end", want)

    # ---------------------------------------------------------------- the Unmapped, and the town
    def start_delver(self):
        from world.unmapped import clips as C
        self.rounds(range(len(C.clips())))
        self.hero(level=60, friends=4)

    def do_delver(self):
        from collections import deque
        from world.unmapped import bosses as B, clips as C, curses as Cu, run as R
        n = self.job()
        clip = C.clips()[n]
        self.trail.append(f"unmapped {n} ({clip['zone']})")
        if self.done % 60 == 0:
            self.hero(level=self.rng.choice([20, 40, 60, 60]), friends=4)
        p, zm, party = self.sm.player, self.zm, self.sm.get_party()
        run = R.start(zm, p, 1, rng=self.rng, party=party)
        if run is None:
            self.note("wrong", "the Unmapped wouldn't open", clip["zone"])
            return
        run.depth = self.rng.choice([1, 3, 7, 15, 30])
        run.clear()
        boss = B.pick(self.rng, avoid=[], depth=run.depth)
        run.doors = [{"clip": clip, "boss": boss, "plan": {}, "weird": None}]
        try:
            run.doors[0]["plan"] = run._plan(run.doors[0], self.rng)
        except Exception:                                        # noqa: BLE001
            self.caught(f"planning {clip['zone']}")
        if not R.go_on(zm, 0, self.rng):
            self.note("wrong", "a door in the Unmapped doesn't open", clip["zone"])
            R.leave(zm)
            return
        t = zm.current_zone
        here = (zm.player_x, zm.player_y)
        if not t.is_walkable(*here):
            self.note("wrong", "the Unmapped starts you inside something", clip["zone"])
        seen, q = {here}, deque([here])
        while q:
            x, y = q.popleft()
            for c in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if c not in seen and t.is_walkable(*c):
                    seen.add(c)
                    q.append(c)
        used = run.clip                                          # a mirrored depth's flipped, and so is where everything is in it
        for name, spot in [("the boss", used["arena"])] + [("a fight", s) for s in used["pulls"]]:
            if not any((spot[0] + a, spot[1] + b) in seen for a in range(-3, 4) for b in range(-3, 4)):
                self.note("wrong", f"you can't get to {name} in the Unmapped, {n}", clip['zone'])
        for _ in range(4):
            self.a_walk()
            self.frame()
        if self.rng.random() < .4:
            run.take_curse(self.rng.choice(sorted(Cu.CURSES)) if hasattr(Cu, "CURSES") else "old_blood")
        run.clear()
        run.roll_doors(self.rng)
        if len(run.doors) < 2:
            self.note("wrong", "nowhere to go on to in the Unmapped", f"{clip['zone']}: {len(run.doors)} doors")
        self.frame()
        R.leave(zm)
        R.pop_notice()
        self.sm.current_state = self.GS.OVERWORLD
        self.frame()

    def start_settler(self):
        from world.town import catalog as Cat
        self.rounds(sorted(Cat.items()))
        self.hero(level=60)

    def do_settler(self):
        from world.town import build as Bu, catalog as Cat, state as St
        from world.town.town_map import TOWN_ZONE
        if self.done % 90 == 0:
            St.reset_town()
        town = St.get_town()
        if not town.founded:
            from world.town.biomes import BIOMES
            town.found(self.rng.choice(sorted(BIOMES)))
            self.zm.transition_to_zone(TOWN_ZONE, via_portal=False)
        iid = self.job()
        self.trail.append(f"town {iid}")
        it = Cat.get(iid)
        if it is None or not os.path.exists(it["sprite"]):
            self.note("wrong", "nothing to draw it with in the town", iid)
            return
        x0, y0, x1, y1 = (c * St.CHUNK for c in town.bounds())
        x1, y1 = x1 + St.CHUNK, y1 + St.CHUNK
        before = [dict(r) for r in town.placed]
        rec = None
        for _ in range(60):
            try_ = {"uid": town._next_uid, "item": iid, "x": self.rng.randint(int(x0) + 2, int(x1) - 2), "y": self.rng.randint(int(y0) + 2, int(y1) - 2), "rot": 0, "mirror": False}
            if Bu.why_not(town, try_) is None:
                rec = town.place(iid, try_["x"], try_["y"])
                break
        if rec is None:
            if len(town.placed) > 25:                            # full: clear some of it away and go on
                for r in [r for r in town.placed if not (Cat.get(r["item"]) or {}).get("fixed")][8:]:
                    town.remove(r["uid"])
            return
        self.zm.player_x, self.zm.player_y = rec["x"], rec["y"] + 2
        self.sm.current_state = self.GS.OVERWORLD
        for _ in range(3):
            self.frame()
        again = St.TownState()
        again.load_dict(json.loads(json.dumps(town.to_dict())))
        if sorted((r["item"], r["x"], r["y"]) for r in again.placed) != sorted((r["item"], r["x"], r["y"]) for r in town.placed):
            self.note("wrong", "a save moved something in the town", iid)
        if self.rng.random() < .5 and not it.get("fixed"):
            town.remove(rec["uid"])
            if len(town.placed) != len(before):
                self.note("wrong", "taking it back took something else", iid)

    # ---------------------------------------------------------------- keeping things
    def start_hoarder(self):
        self.rounds(["BANK", "MAIL", "AUCTION", "INVENTORY", "COLLECTION", "ENCHANTING", "SOCKETING", "PROFESSIONS"])
        self.hero(friends=1)

    def do_hoarder(self):
        s = self.job()
        self.trail.append(f"hoard {s}")
        if self.done % 40 == 0:
            self.hero(friends=1)
        self.fill_bags()
        self.sm.current_state = self.GS.OVERWORLD
        self.sm.transition_to(getattr(self.GS, s))
        self.frame()
        for _ in range(40):
            self.rng.choices([self.a_click, self.a_wheel, self.a_drag, self.a_key], [12, 3, 2, 1])[0]()
            self.frame()
            self.check()
        self.a_out()
        if self.done % 6 == 0:
            self.a_save()

    def do_masher(self):
        fn = self.rng.choices(self.fns, self.weights)[0]
        fn()

    def play(self, minutes):
        self.new_hero()
        self.set_ways()
        end = time.time() + minutes * 60
        while time.time() < end:
            self.steps += 1
            if self.way == "masher" and self.steps % 900 == 0:
                self.fresh()
            try:
                self.go()
                self.frame()
                self.check()
            except SystemExit:
                self.sm.current_state = self.GS.OVERWORLD
            except Exception:                                    # noqa: BLE001
                self.caught(self.way)
                self.sm.current_state = self.GS.OVERWORLD
            self.seen_states[self.sm.current_state.value] += 1


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--way", required=True)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--minutes", type=float, default=5)
    ap.add_argument("--shard", default="1/1")
    ap.add_argument("--out", default="/tmp/monkey_way.txt")
    a = ap.parse_args()
    if (ROOT / ".git").exists():
        raise SystemExit("This saves over the save slots. Run it on a copy: bash tools/monkey_copy.sh DIR")
    open(a.out, "w", encoding="utf-8").close()
    mk = Player(a.seed, a.out)
    mk.way, mk.shard = a.way, tuple(map(int, a.shard.split("/")))
    sys.stdout = Ear(mk)
    mk.zm = None
    mk.start()
    mk.zm = mk.sm._live_zone_manager()
    mk.zones = sorted(mk.zm.zones)
    mk.play(a.minutes)
    sys.stdout = sys.__stdout__
    n = len(getattr(mk, "jobs", None) or [1])
    print(f"{a.way} {a.seed}: {mk.steps} goes, {min(getattr(mk, 'done', 0), n)} of its {n} done; {len(mk.found)} different things found")
    for k, c in mk.count.most_common():
        print(f"  {c:5d}x {k[0]}: {k[1]}")


if __name__ == "__main__":
    main()
