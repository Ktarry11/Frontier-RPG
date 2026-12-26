#!/usr/bin/env python3
"""Crafting specialisations, end to end (world/specialisations.py).

    PYTHONPATH=. python3 tools/qa_specialisations.py

Kyle, 2 Dec 2026: "these work. can switch for gold + quest. some exclusive recipies. unlock at 225, yes".
Checks:
  1  the data: every specialisation names a real trade and a perk with a stated text; every trade with
     specialisations has two or three
  2  choosing: not before skill 225 or level 40, free the first time, a switch costs gold and keeps skill and recipes
  3  an exclusive recipe can't be learned or crafted without its specialisation, and can with it
  4  perks: an Armorsmith's plate has 5% more armour, a Weaponsmith's weapon more damage, a Potion Master
     sometimes makes two, Goblin bombs hit 10% harder, Gnomish gadgets last a turn longer
  5  a save keeps the specialisation
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")


def findings():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
    from world import specialisations as S

    # 1
    trades = {}
    for sid, s in S.all_specs().items():
        trades.setdefault(s["trade"], []).append(sid)
        if not s.get("perk_text") or not s.get("perk", {}).get("kind"):
            bad.append(f"{sid}: no perk or no perk text")
    for t, ids in trades.items():
        if not 2 <= len(ids) <= 3:
            bad.append(f"{t}: {len(ids)} specialisations")

    def smith(level=40, skill=225):
        with contextlib.redirect_stdout(io.StringIO()):
            c = Character("QA", "Warrior")
            for _ in range(level - 1):
                c.level_up()
        for t in ("blacksmithing", "alchemy", "engineering"):
            c.known_professions = list(set(getattr(c, "known_professions", []) or []) | {t})
            c.profession_skills[t] = skill
        return c

    class Purse:                           # the party's shared purse (entities/party.py)
        def __init__(self, copper):
            self.copper = copper

        def remove_currency(self, n):
            if self.copper >= n:
                self.copper -= n
                return True
            return False

        def add_currency(self, n):
            self.copper += n

        def award_experience(self, n, **_kw):
            pass

    # 2
    c = smith(skill=224)
    if S.choose(c, "blacksmithing", "armorsmith")[0]:
        bad.append("a smith at 224 became an Armorsmith")
    c = smith(level=39)
    if S.choose(c, "blacksmithing", "armorsmith")[0]:
        bad.append("a level 39 became an Armorsmith")
    c = smith()
    purse = Purse(10 ** 7)
    g0 = purse.copper
    if not S.choose(c, "blacksmithing", "armorsmith", purse)[0] or purse.copper != g0:
        bad.append("the first choice failed or cost gold")
    if S.choose(c, "blacksmithing", "weaponsmith", Purse(5))[0]:
        bad.append("a switch went through on an empty purse")
    ok, _ = S.choose(c, "blacksmithing", "weaponsmith", purse)
    if not ok or purse.copper != g0 - S.switch_cost(c) or c.profession_skills["blacksmithing"] != 225:
        bad.append("a switch didn't charge its cost or lost skill")

    # 3
    from world.blacksmithing_manager import BlacksmithingManager
    bm = BlacksmithingManager()
    rid = next(r for r, rec in bm.recipes.items() if rec["output"].get("kind") == "armor"
               and rec["output"].get("armor_type") == "plate" and rec.get("skill_required", 0) <= 225)
    rec = bm.recipes[rid]
    rec["specialisation"] = "armorsmith"              # in memory only: a stand-in exclusive
    import world.recipe_manager as RM
    real = RM.get_recipe_info
    RM.get_recipe_info = lambda r, _real=real: ("blacksmithing", rec) if r == rid else _real(r)
    c = smith()
    S.choose(c, "blacksmithing", "weaponsmith", Purse(10 ** 7))
    if c.learn_recipe(rid, "blacksmithing", 0)[0]:
        bad.append("a Weaponsmith learned an Armorsmith's recipe")
    c.known_recipes.add(rid)
    for mid, n in rec["inputs"].items():
        c.add_material_by_id(mid, n * 3) if hasattr(c, "add_material_by_id") else None
    if bm.can_craft(c, rid):
        bad.append("a Weaponsmith can craft an Armorsmith's recipe")
    S.choose(c, "blacksmithing", "armorsmith", Purse(10 ** 7))
    c.known_recipes.discard(rid)
    if not c.learn_recipe(rid, "blacksmithing", 0)[0]:
        bad.append("an Armorsmith couldn't learn an Armorsmith's recipe")
    RM.get_recipe_info = real
    rec.pop("specialisation")

    # 4
    plain = smith()
    arm = smith()
    S.choose(arm, "blacksmithing", "armorsmith")
    random.seed(3)
    a = bm._generate_output(rid, rec)
    random.seed(3)
    b = bm._generate_output(rid, rec)
    S.finish(plain, "blacksmithing", rec, a)
    S.finish(arm, "blacksmithing", rec, b)
    if not b.armor_value > a.armor_value:
        bad.append(f"an Armorsmith's plate has no more armour ({a.armor_value} vs {b.armor_value})")
    wid = next(r for r, x in bm.recipes.items() if x["output"].get("kind") == "weapon"
               and x["output"].get("weapon_type") not in ("shield", None))
    w1 = bm._generate_output(wid, bm.recipes[wid])
    hi = w1.weapon_damage_max
    ws = smith()
    S.choose(ws, "blacksmithing", "weaponsmith")
    S.finish(ws, "blacksmithing", bm.recipes[wid], w1)
    if not w1.weapon_damage_max > hi:
        bad.append("a Weaponsmith's weapon has no more damage")
    from world.crafting_manager import get_crafting_manager
    cm = get_crafting_manager()
    pot = next(r for r, x in cm.all_recipes("alchemy").items() if x["output"].get("kind") == "consumable"
               and "healing_potion" in x["output"].get("consumable_id", ""))
    pm = smith()
    S.choose(pm, "alchemy", "potion_master")
    product = cm._make_output(cm.all_recipes("alchemy")[pot])
    extras = sum(S.finish(pm, "alchemy", cm.all_recipes("alchemy")[pot], product, rng=random.Random(i))
                 for i in range(200))
    if not 20 <= extras <= 70:
        bad.append(f"a Potion Master made {extras} extra potions in 200 (want about 40)")
    gob, gno = smith(), smith()
    S.choose(gob, "engineering", "goblin")
    S.choose(gno, "engineering", "gnomish")
    if abs(S.bomb_multiplier(gob) - 1.10) > 1e-9 or S.bomb_multiplier(gno) != 1.0:
        bad.append("Goblin bombs aren't 10% harder, or a Gnome's are")
    if S.gadget_extra_turns(gno) != 1 or S.gadget_extra_turns(gob) != 0:
        bad.append("Gnomish gadgets don't last a turn longer, or a Goblin's do")

    # 5
    data = arm.to_dict()
    with contextlib.redirect_stdout(io.StringIO()):
        back = Character.from_dict(data)
    if S.of(back, "blacksmithing") != "armorsmith":
        bad.append("a save loses the specialisation")

    # 6 the masters' quests (tools/build_specialisation_quests.py): who's offered what, and a whole chain played
    from world.quest_manager import QuestManager, QuestStatus
    with contextlib.redirect_stdout(io.StringIO()):
        qm = QuestManager()
    need = [f"spq_{sid}_{k}" for sid in S.all_specs() for k in ("test", "errand", "choice", "switch")]
    missing = [q for q in need if q not in qm.quests]
    if missing:
        return bad + [f"masters' quests missing: {missing[:4]}"]
    fresh = smith()
    qm.viewer = fresh
    if not qm._is_unlocked("spq_armorsmith_test") or qm._is_unlocked("spq_armorsmith_switch"):
        bad.append("an unspecialised smith isn't offered the chain, or is offered the switch")
    qm.viewer = smith(skill=224)
    if qm._is_unlocked("spq_armorsmith_test"):
        bad.append("a smith at 224 is offered the chain")
    qm.viewer = fresh
    qm.quests["spq_armorsmith_test"].status = QuestStatus.ACTIVE
    if qm._is_unlocked("spq_weaponsmith_test"):
        bad.append("taking one blacksmithing chain leaves another open")
    choice = qm.quests["spq_armorsmith_choice"]
    choice.status = QuestStatus.READY_TO_TURN_IN
    for o in choice.objectives:
        o.progress = getattr(o, "count", 1)
        if hasattr(o, "topics_asked"):
            o.topics_asked = list(o.topics)
    with contextlib.redirect_stdout(io.StringIO()):
        wrong = smith()
        wrong.profession_skills["blacksmithing"] = 100
        if qm.turn_in_quest("spq_armorsmith_choice", wrong, Purse(10 ** 7)):
            bad.append("the choosing was spent on a character who can't take it")
        qm.turn_in_quest("spq_armorsmith_choice", fresh, Purse(10 ** 7))
    if S.of(fresh, "blacksmithing") != "armorsmith":
        bad.append("turning in the choosing doesn't make you an Armorsmith")
    qm.viewer = fresh
    if not qm._is_unlocked("spq_weaponsmith_switch") or qm._is_unlocked("spq_armorsmith_switch"):
        bad.append("an Armorsmith isn't offered the way to Weaponsmith, or is offered Armorsmith again")
    qm.viewer = smith()
    if not qm._is_unlocked("spq_weaponsmith_switch"):
        bad.append("a second smith can't choose once the party's chain is spent")

    # 7 the trainers' profession quests (tools/build_profession_quests.py): any crafter of the trade at the skill
    pq = "pq_blacksmithing_3"
    if pq not in qm.quests:
        return bad + [f"{pq} is missing"]
    qm.viewer = fresh                          # an Armorsmith by now
    if not qm._is_unlocked(pq):
        bad.append("a specialised smith isn't offered the trainers' blacksmithing quest")
    qm.viewer = smith()
    if not qm._is_unlocked(pq):
        bad.append("an unspecialised smith isn't offered the trainers' blacksmithing quest")
    qm.viewer = smith(skill=100)
    if qm._is_unlocked(pq):
        bad.append("a smith below the quest's skill is offered it")
    with contextlib.redirect_stdout(io.StringIO()):
        nobody = Character("QA", "Warrior")
        for _ in range(39):
            nobody.level_up()
    qm.viewer = nobody
    if qm._is_unlocked(pq):
        bad.append("somebody with no blacksmithing is offered a blacksmithing quest")
    # 8 nothing shows more than five levels above the party (Kyle: "a lvl 5 party cant see past lvl 10 quests")
    hi = qm.quests["pq_blacksmithing_6"]                     # level 52
    qm.viewer = smith(skill=300)
    shown = lambda lvl: hi in qm.get_offerable_quests(hi.giver_npc_id, lvl)      # noqa: E731
    if shown(46) or not shown(47):
        bad.append("a level 52 quest shows at 46 or hides at 47")
    if qm.get_indicator_for_npc(hi.giver_npc_id, 40) not in (None, "gold_exclaim") \
            and not any(q.level_min <= 45 for q in qm.get_offerable_quests(hi.giver_npc_id, 40)):
        bad.append("a giver whose quests are all far above the party still shows a marker")
    qm.viewer = None
    return bad


def main():
    bad = findings()
    if bad:
        print("FAIL")
        for b in bad:
            print("  -", b)
        return 1
    print("specialisations OK: unlock at 225 and 40, switch for gold, exclusives gated, perks work, saves keep it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
