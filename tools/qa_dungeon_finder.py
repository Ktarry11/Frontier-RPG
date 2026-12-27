#!/usr/bin/env python3
"""The dungeon finder (world/dungeon_finder.py): who comes, there and back, and nobody left behind.

    PYTHONPATH=.:tools python3 tools/qa_dungeon_finder.py
"""
import contextlib
import io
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
    from combat.party_role import role_of
    from entities.character import Character
    from entities.party import Party
    from world import dungeon_finder as F
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import get_recruit_manager
    from world.spec_gear_needs import SPEC_GEAR
    from world.travel_manager import get_travel_manager
    from world.zone_classification import is_dungeon
    from world.zone_manager import ZoneManager
    bad = []

    def check(ok, what):
        if not ok:
            bad.append(what)
    # ---- the strangers
    people = list(F.strangers().values())
    recruits = {r.name for r in get_recruit_manager().recruits.values()}
    npcs = {n.get("name") for n in json.load(open("data/npcs/ambient_npcs.json", encoding="utf-8"))["npcs"]}
    npcs |= {v.get("name") for v in json.load(open("data/npcs/vendors.json", encoding="utf-8"))["vendors"]}
    names = [s["name"] for s in people]
    check(len(set(names)) == len(names), "two strangers share a name")
    for s in people:
        check(s["name"] not in recruits | npcs, f"{s['name']} is somebody else's name already")
        check(s["spec"] in SPEC_GEAR, f"{s['name']}: no spec {s['spec']}")
        for k in ("hello", "won", "wipe", "bye"):
            check(len(s.get(k, "").split()) >= 5, f"{s['name']} has no {k}")
        for lv in (18, 60):
            c = F.stranger_character(s, lv)
            check(c.char_class == s["class"] and role_of(c) == s["role"], f"{s['name']} isn't a {s['role']}")
            check(len(c.get_learned_abilities()) >= 6, f"{s['name']} knows only {len(c.get_learned_abilities())} things at {lv}")
            worn = [i for i in c.equipment.slots.values() if i]
            check(len(worn) >= 8, f"{s['name']} came in {len(worn)} pieces of gear at {lv}")
            check(not c.equip_item(worn[0]) and not c.unequip_item(worn[0].slot), f"{s['name']}'s gear can be taken")
            back = Character.from_dict(c.to_dict())
            check(back.finder_guest == s["id"], f"{s['name']} is forgotten by a save")
    for role, n in (("tank", 5), ("healer", 5), ("dps", 9)):
        check(sum(s["role"] == role for s in people) >= n, f"too few strangers to {role}")

    # ---- there and back, from every dungeon that has a front door
    class Game:
        pass
    hero = Character("Hero", "Mage", 60)
    hero.party_role = "dps"
    hero.prestige_level = 25                             # some of the doors want somebody who's been round before
    from world import raid_tiers
    raid_tiers.beaten = lambda *_a: True                 # and Thunvald's want the Fallen Bluff beaten on Unbound (tools/qa_thunvald_gate.py checks that)
    party = Party(hero)
    with contextlib.redirect_stdout(io.StringIO()):
        zm = ZoneManager()
    zm._banter_party = party
    get_bond_manager().party = party
    sm = Game()
    sm.player, sm.get_party, sm._live_zone_manager = hero, (lambda: party), (lambda: zm)
    home = ("Razor Hill", 30, 30)
    zm.transition_to_zone(*home, via_portal=False)
    home = (zm.current_zone.name, zm.player_x, zm.player_y)
    runs = [d for d in atlas.catalogue() if d.get("kind") != "raid" and not d["hidden"]]
    check(not any(F.offered(d, "normal") for d in runs), "a dungeon you've never cleared is offered")
    rec = atlas.record()
    gone = 0
    for d in runs:
        for diff in ("normal", "heroic"):
            for b in atlas.bosses_for(d, diff):
                rec.note_killed(b, heroic=diff == "heroic")
    for d in runs:
        diff = "normal" if F.cleared(d, "normal") else "heroic"
        if F.door(d) is None:
            bad.append(f"{d['run']} has no front door")
            continue
        check(F.offered(d, diff), f"{d['run']} isn't offered once it's cleared")
        found = F.pick(party)
        check(sorted(f["role"] for f in found) == ["dps", "dps", "healer", "tank"], f"{d['run']}: the wrong people came: {[f['role'] for f in found]}")
        ok, line = F.go(sm, d, diff, found)
        check(ok, f"{d['run']}: {line}")
        if not ok:
            continue
        gone += 1
        check(len(party.members) == 5 and is_dungeon(zm.current_zone.name), f"{d['run']}: {len(party.members)} in the party, in {zm.current_zone.name}")
        check(F.why_not(d, diff, sm) is not None, "you can start a second run inside the first")
        tm = get_travel_manager()
        tm.finder = json.loads(json.dumps(tm.finder))              # as a save would hand it back
        out = next((to for to in atlas._links().get(zm.current_zone.name, {}).values() if not is_dungeon(to[0])), None)
        check(out is not None, f"{d['run']}: no way out of its front room")
        out = out or ("Durotar", 5, 5)
        zm.transition_to_zone(out[0], out[1], out[2])
        check((zm.current_zone.name, zm.player_x, zm.player_y) == home, f"{d['run']}: came out at {zm.current_zone.name} {zm.player_x},{zm.player_y}")
        check(len(party.members) == 1 and not party.bench and F.state() is None, f"{d['run']}: somebody never went home")
        zm.transition_to_zone(*home, via_portal=False)

    # ---- the random ones: nothing on mythic until one's cleared, then that one, and never twice in a day
    check(F.any_of("mythic", sm)[0] is None, "a random mythic without a mythic cleared")
    seen = {F.any_of("normal", sm)[0]["run"] for _ in range(60)}
    check(len(seen) > 8, f"a random dungeon is always one of {len(seen)}")
    check(all(x["levels"][1] >= 52 for x in runs if x["run"] in seen), "a random dungeon at 60 is for children")
    m = next(x for x in runs if x.get("mythic") and F.door(x))
    for b in atlas.bosses_for(m, "mythic"):
        rec.killed.setdefault(b, {})["mythic"] = 1
    got, no = F.any_of("mythic", sm)
    check(got is m, f"the one mythic that's cleared isn't offered: {no}")
    if got:
        from world import mythic
        ok, line = F.go(sm, got, "mythic", F.pick(party))
        check(ok and mythic.active(zm.current_zone.name), f"a random mythic isn't a mythic: {line}")
        zm.transition_to_zone(*home, via_portal=False)
        check(len(party.members) == 1, "somebody never went home from the mythic")
        check(F.any_of("mythic", sm)[0] is None, "the same mythic twice in a day")

    # ---- friends come before strangers, and go home friends
    bm, rm = get_bond_manager(), get_recruit_manager()
    pal = next(r for r in rm.recruits.values() if bm.get(r.recruit_id) and F._role_of_spec(r.spec, r.gear_theme) == "healer" and r.is_available())
    b = bm.get(pal.recruit_id)
    b.stints, b.stage = 2, 3
    found = F.pick(party)
    check(any(f["kind"] == "friend" and f["name"] == pal.name for f in found), "a friend who heals was passed over for a stranger")
    check(not any(f["name"] == pal.name for f in F.pick(party, but={pal.recruit_id})), "somebody you said no to came anyway")
    d = next(x for x in runs if F.cleared(x, "normal") and F.door(x))
    F.go(sm, d, "normal", found)
    check(rm.is_recruited(pal.recruit_id) and b.in_party, "a friend came without being in the party")
    zm.transition_to_zone("Razor Hill", 30, 30, via_portal=False)  # hearthing out
    check(not rm.is_recruited(pal.recruit_id) and not b.in_party and not b.away and b.stage == 3, "a friend didn't go home a friend")
    check(len(party.members) == 1 and F.state() is None, "hearthing out leaves the run going")
    for x in bad[:40]:
        print("  -", x)
    print("dungeon finder: " + (f"FAILED ({len(bad)})" if bad else f"OK ({len(people)} strangers, {gone} dungeons there and back)"))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
