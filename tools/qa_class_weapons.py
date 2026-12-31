#!/usr/bin/env python3
"""The class weapons work from the first drop to the last rank (world/class_weapons.py), for you and for a recruit.

    PYTHONPATH=. python3 tools/qa_class_weapons.py
"""
import contextlib
import io
import random
import sys


def quiet():
    return contextlib.redirect_stdout(io.StringIO())


def hero(cls, name="Hero"):
    from entities.character import Character
    return Character(name, cls, 60)


def main():
    from entities.item import Item
    from entities.party import Party
    from entities.proficiency import can_equip
    from world import class_weapons as CW
    from world import quest_manager as QM
    from world.quest import ObjectiveType, QuestStatus
    from world.quest_fights import fights
    bad = []

    def check(ok, words):
        if not ok:
            bad.append(words)
    for cid, row in CW.everything().items():
        cls = row["class"]
        for lead, friend in ((cls, None), ("Rogue" if cls != "Rogue" else "Mage", cls)):
            who = f"{cls} ({'yours' if friend is None else 'a recruit'})"
            random.seed(4)
            with quiet():
                p = hero(lead)
                party = Party(p)
                mate = hero(friend, "Friend") if friend else None
                if mate:
                    party.add_member(mate)
                QM._MANAGER = None if hasattr(QM, "_MANAGER") else None
                qm = QM.QuestManager()
                qm.load_all_quests() if hasattr(qm, "load_all_quests") else None
            old = QM.get_quest_manager
            QM.get_quest_manager = lambda q=qm: q
            try:
                qm.viewer = p
                first = qm.quests.get(row["first"])
                if friend and CW.for_class(lead):                        # your own comes first, so yours is done with
                    qm.quests[CW.for_class(lead)["first"]].status = QuestStatus.COMPLETED
                check(first is not None, f"{who}: the first quest isn't there")
                if first is None:
                    continue
                # ------------------------------------------------------ the drop
                got = None
                check(CW.roll_start(p, "Overseer Sannoreth", False, party) is None or True, "")
                p.class_weapon_tries = 0
                for n in range(CW.TRIES):
                    got = CW.roll_start(p, "Overseer Sannoreth", False, party)
                    if got:
                        break
                check(got and got["item_id"] == row["start"]["item_id"], f"{who}: nothing dropped in {CW.TRIES} raid bosses")
                check(CW.roll_start(p, "Ragged Wolf", True, party) is None, f"{who}: anything at all can drop it")
                from entities.loot_item import add_loot_item
                s = row["start"]
                add_loot_item(p, s["item_id"], s["name"], category="quest", description=s["description"], starts_quest_id=row["first"])
                check(CW.roll_start(p, "Overseer Sannoreth", False, party) is None, f"{who}: it drops again when you're carrying one")
                # ------------------------------------------------------ the chain
                qid, seen = row["first"], []
                while qid:
                    q = qm.quests[qid]
                    seen.append(qid)
                    check(qm._is_unlocked(qid), f"{who}: {q.title} never opens")
                    with quiet():
                        check(qm.accept_quest(qid, 60, p), f"{who}: {q.title} can't be taken")
                    for o in q.objectives:
                        if o.objective_type == ObjectiveType.FIGHT:
                            check(o.target in fights(), f"{who}: {q.title}'s fight isn't there")
                            qm.record_fight_won(o.target)
                        elif o.objective_type in (ObjectiveType.FETCH, ObjectiveType.DELIVER):
                            from entities.loot_item import count_loot_items
                            if not count_loot_items(p, o.target):
                                add_loot_item(p, o.target, o.target, category="quest", description="")
                        o.current = o.count
                    q.status = QuestStatus.READY_TO_TURN_IN
                    with quiet():
                        check(qm.turn_in_quest(qid, p, party), f"{who}: {q.title} can't be handed in")
                    qid = q.next_quest_id
                check(seen[-1] == row["last"], f"{who}: the chain stops at {seen[-1]}")
                mine = [i for i in p.inventory if CW.of(i)]
                check(len(mine) == 1, f"{who}: {len(mine)} weapons at the end of it")
                if not mine:
                    continue
                item, w = mine[0], mate or p
                # ------------------------------------------------------ who can wear it
                check(can_equip(w, item)[0], f"{who}: can't use their own weapon: {can_equip(w, item)[1]}")
                other = hero("Mage" if cls != "Mage" else "Rogue")
                check(not can_equip(other, item)[0], f"{who}: somebody else can use it")
                # ------------------------------------------------------ changing it
                w.inventory.append(item) if item not in w.inventory else None
                p.inventory.remove(item) if w is not p and item in p.inventory else None
                item.enchant_id = "qa_first"
                check(w.equip_item(item), f"{who}: it won't go on")
                for f in row["forms"][1:] + row["forms"][:1]:
                    ok, words = CW.turn(w, item, f["key"], p)
                    check(ok and item.name == f["ranks"][0]["name"], f"{who}: {f['label']}: {words}")
                    check(any(i is item for i in w.equipment.slots.values()), f"{who}: it came off when it changed to {f['label']}")
                    check(can_equip(w, item)[0], f"{who}: can't hold it as {f['label']}: {can_equip(w, item)[1]}")
                    check((item.enchant_id == "qa_first") == (f is row["forms"][0]), f"{who}: the enchantment went along to {f['label']}")
                one = next((f for f in row["forms"] if f["ranks"][0]["slot"] == "main_hand" and f["ranks"][0]["weapon_type"].endswith("_1h")), None)
                two = next((f for f in row["forms"] if f["ranks"][0]["slot"] == "two_hand"), None)
                if one and two:
                    CW.turn(w, item, one["key"], p)
                    w.equipment.slots["off_hand"] = Item(item_id="qa_shield", name="QA Shield", slot="off_hand", item_level=1, rarity="common", weapon_type="shield")
                    ok, words = CW.turn(w, item, two["key"], p)
                    check(ok and w.equipment.slots["off_hand"] is None and any(i.name == "QA Shield" for i in p.inventory), f"{who}: a shield's still up behind a two-hander ({words})")
                arm = next((f for f in row["forms"] if f["ranks"][0]["weapon_type"] == "shield"), None)
                if arm:                                    # a shield goes on the other arm, comes back to the hand, and a save from when it was a sword is put right
                    CW.turn(w, item, arm["key"], p)
                    check(w.equipment.slots["off_hand"] is item and item.block_value and item.armor_value, f"{who}: {arm['label']} isn't on the arm")
                    CW.turn(w, item, one["key"], p)
                    check(w.equipment.slots["main_hand"] is item or w.equipment.slots["off_hand"] is item, f"{who}: it isn't in the hand again")
                    CW.turn(w, item, arm["key"], p)
                    w.equipment.slots["off_hand"], w.equipment.slots["main_hand"], item.slot, item.weapon_type = None, item, "main_hand", "sword_1h"
                    CW.mend(w)
                    check(item.weapon_type == "shield" and item in w.inventory and w.equipment.slots["main_hand"] is None, f"{who}: an old save's sword stays a sword")
                    check(w.equip_item(item), f"{who}: the shield won't go on")
                # ------------------------------------------------------ making it stronger
                check(not CW.strengthen(p, item, w)[0], f"{who}: it got stronger for nothing")
                p.storied_deeds = ["uncharted", "untamed", "unbound", "t2_normal", "t2_uncharted", "t2_untamed", "t2_unbound"]
                have = {"n": 200}
                p.get_material_quantity = lambda m, h=have: h["n"] if m == CW.PAYS[0] else 0
                p.consume_material = lambda m, n, h=have: h.update(n=h["n"] - n)
                for il, _d, _w, _c in CW.ranks()[1:]:
                    ok, words = CW.strengthen(p, item, w)
                    check(ok and item.item_level == il, f"{who}: rank {il}: {words}")
                check(have["n"] == 200 - sum(r[3] for r in CW.ranks()), f"{who}: paid {200 - have['n']}")
                check(CW.next_rank(p, item) is None, f"{who}: there's a rank past the last")
                # ------------------------------------------------------ saving it, and another one
                back = Item.from_dict(item.to_dict())
                check(back.class_weapon == item.class_weapon and back.name == item.name and back.proc == item.proc, f"{who}: it doesn't come back from a save")
                before = len([i for i in p.inventory if CW.of(i)])
                ok, words = CW.another(p, item)
                check(ok and len([i for i in p.inventory if CW.of(i)]) == before + 1, f"{who}: another one: {words}")
                check(getattr(item, "waymark_bound", False), f"{who}: it can be sold on the auction house")
            finally:
                QM.get_quest_manager = old
    for b in bad:
        print("FAIL", b)
    print(f"class weapons: {len(CW.everything())} classes, {'OK' if not bad else str(len(bad)) + ' wrong'}")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
