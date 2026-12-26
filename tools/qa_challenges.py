#!/usr/bin/env python3
"""The challenges (world/challenges.py): picked at level 1 only, dropped any time, each one's rule holds, and what's kept at 60 pays.

    PYTHONPATH=.:tools python3 tools/qa_challenges.py
"""
import json
import os
import sys
import tempfile

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def main():
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from world import atlas
    atlas.use_path(os.path.join(tempfile.mkdtemp(), "atlas.json"))
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    from entities.party import Party
    from entities.proficiency import can_equip
    from world import achievements as A, challenges as CH, constellation as S, player_difficulty as PD
    from world.recruit_manager import get_recruit_manager
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)

    def start(level=1, *ids):
        p = Party(Character("Me", "Warrior", level))
        PD.bind(p)
        for i in ids:
            ok, line = CH.pick(i, p)
            check(ok, f"{i}: {line}")
        return p
    # ---- only at level 1, and out at any time
    p = start(2)
    check(not CH.pick("hard", p)[0], "one can be picked at level 2")
    p = start(1, "hard")
    check(not CH.pick("cruel", p)[0], "two harder worlds at once")
    check(CH.drop("hard", p)[0] and CH.pick("hard", p)[0], "it can't be put back at level 1")
    p.player.level_up()
    check(CH.drop("hard", p)[0] and not CH.active(p) and not CH.pick("hard", p)[0], "dropping it at level 2, or getting it back")
    # ---- the world
    p = start(1, "hard")
    check((PD.get("open", "health"), PD.get("dungeon", "damage"), PD.get("skull", "health")) == (1.5, 1.25, 1.0), "the Hard Road's no harder")
    PD.set_step(p, "open", "health", 0.5)
    check(PD.get("open", "health") == 1.5, "the Difficulty window makes the Hard Road easy")
    p.xp_rate = 2.0
    from world import xp_rate
    check(xp_rate.current() == 1.0, "experience can be turned up during a challenge")
    PD.set_step(p, "skull", "damage", 0.5)
    check(PD.get("skull", "damage") == 1.0, "a hidden place can be made easy during a challenge")
    CH.drop("hard", p)
    check(PD.get("open", "health") == 0.5 and PD.get("skull", "damage") == 0.5 and xp_rate.current() == 2.0, "your own settings don't come back afterward")
    p = start(1, "grows")
    base = PD.get("dungeon", "health")
    p.player.stars = [s for s in S.sky()["stars"]][:200]
    check(base == 1.0 and PD.get("dungeon", "health") > 1.5 and PD.get("open", "damage") > 1.2 and PD.get("skull", "health") == 1.0, "The World Grows With You doesn't")
    p.player.stars = []
    # ---- experience
    from world.quest_manager import get_quest_manager
    qs = [q for q in get_quest_manager().quests.values() if q.reward_exp]
    far, near = next(q for q in qs if 5 <= q.quest_level <= 8), min(qs, key=lambda q: q.quest_level)
    for cid, quest, kill, craft in (("story", 150, 0, 0), ("kill", 0, 100, 0), ("craft", 0, 0, 300)):
        p = start(1, cid)
        got = (CH.xp(p, 100, "quest", near), CH.xp(p, 100, "kill"), CH.craft_xp(p.player, 100))
        check(got == (quest, kill, craft), f"{cid}: {got}")
        check(CH.xp(p, 100, "other") == 0, f"{cid}: something else gives experience")
    p = start(1, "orange")
    check(CH.xp(p, 100, "quest", far) == 200 and CH.xp(p, 100, "quest", near) == 0 and CH.xp(p, 100, "kill") == 0, "Orange or Nothing")
    was = p.player.experience
    p.award_experience(50, kill=True)
    check(p.player.experience == was, "a fight teaches somebody who only learns from orange quests")
    # ---- company
    rm = get_recruit_manager()
    r = rm.recruits["dan_warrior"]
    other = next(x for x in rm.recruits.values() if x.char_class != "Warrior" and x.recruit_id != "asher")
    for ids, first, second in ((("alone",), False, False), (("pair",), True, False), (("kin",), True, True)):
        p = start(1, *ids)
        check((rm.block_reason(r, 60) is None) == first, f"{ids}: the first companion")
        c = Character("Dan", "Warrior", 1)
        c.recruit_id = "dan_warrior"
        if first:
            p.add_member(c)
            check((CH.no_company(p, "Warrior") is None) == second, f"{ids}: the second companion")
    check(rm.block_reason(other, 60) is not None and "Feather" in rm.block_reason(other, 60), "another class can come with Birds of a Feather")
    p = start(1, "alone")
    c = Character("X", "Mage", 1)
    c.recruit_id = other.recruit_id
    p.add_member(c)
    CH.tick(p)
    check("alone" in CH.state(p)["lost"], "Alone, with somebody there")
    # ---- things
    gen = LootGenerator()
    p = start(1, "green", "foot", "dry", "thrift")
    p.player.level = 60
    blue, green = (gen.generate_item_for_class("Warrior", 60, slot="head", rarity=q) for q in ("rare", "uncommon"))
    check(not can_equip(p.player, blue)[0] and can_equip(p.player, green)[0], "Nothing Fancy")
    from world.travel_manager import get_travel_manager
    check("On Foot" in (get_travel_manager().mount_block_reason(False) or ""), "On Foot")
    check(CH.no_potion("potion") and not CH.no_potion("meal"), "Dry Throat")
    check(CH.no_buy(gear=True) and CH.no_buy(auction=True) and not CH.no_buy(), "Earned, Not Bought")
    # ---- losing by falling
    p = start(1, "wipe", "fall")
    CH.after_fight(p, True)
    check(len(CH.active(p)) == 2, "winning loses it")
    CH.note_fall(p, p.player)
    check([c["id"] for c in CH.active(p)] == ["wipe"], "falling doesn't lose Never Fall")
    CH.after_fight(p, False)
    check(not CH.active(p) and len(CH.tick(p)) == 2, "a beaten party doesn't lose No Second Chances, or says nothing")
    # ---- the clock
    from world import mythic
    check(all(CH._last_boss(d) for d in CH.CLOCK), f"no last boss for {[d for d in CH.CLOCK if not CH._last_boss(d)]}")
    first, by = next(iter(CH.CLOCK.items()))
    for beat in (True, False):
        p = start(1, "clock")
        p.player.level = by
        if beat:
            CH.note_boss(p, CH._last_boss(first))
        CH.tick(p)
        check(CH.on("clock", p), "the clock's lost early")
        p.player.level = by + 1
        CH.tick(p)
        check(CH.on("clock", p) == beat, f"the clock, {'beaten' if beat else 'missed'}")
    del mythic
    # ---- kept, saved, paid
    p = start(1, "hard", "thrift")
    c = Character("Dan", "Warrior", 1)
    c.recruit_id = "dan_warrior"
    p.add_member(c)
    p = Party.from_dict(json.loads(json.dumps(p.to_dict())), Character.from_dict(json.loads(json.dumps(p.player.to_dict()))))
    PD.bind(p)
    check([x["id"] for x in CH.active(p)] == ["hard", "thrift"], "a save forgets them")
    for m in p.members:
        while m.level < 60:
            m.level_up()
    said = CH.tick(p)
    check(said and not CH.active(p) and all(m.challenge_points == 4 for m in p.members), f"what's kept doesn't pay: {[m.challenge_points for m in p.members]}")
    S.is_open = lambda _c: True
    before = S.points(p.player)
    p.player.challenge_points += 3
    check(S.points(p.player) == before + 3, "the sky doesn't count them")
    done = {a["id"]: A.progress(a, p.player, p) >= a["need"] for a in A.all_achievements() if a["cat"] == "Challenges" and a["id"].startswith("challenge_")}
    check(done["challenge_hard"] and done["challenge_thrift"] and not done["challenge_alone"], "the achievements don't see it")
    back = Character.from_dict(json.loads(json.dumps(p.player.to_dict())))
    check(back.challenge_points == p.player.challenge_points, "a save loses the points")
    for x in bad:
        print("  -", x)
    print("challenges: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(CH.C)})"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
