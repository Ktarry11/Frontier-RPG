#!/usr/bin/env python3
"""Reworking found gear (world/rework.py) works the way Kyle set it, 2 Dec 2026.

    PYTHONPATH=. python3 tools/qa_rework.py [shot.png]

"2 upgrades per item, 2ilvl then 2ilvl. Anything can be added within cost....rerolls are fine. 1 item per research,
not whole family." Played through on a level 60 leatherworker:
  1. research takes RESEARCH_COPIES spare copies, destroys them, and teaches that one piece (not another of its kind);
  2. a rework spends the band's kits and gold and adds one stat; two at most; each puts the piece two item levels on;
  3. a boosted stat and a new stat both work, and the piece's place on the item curve holds;
  4. a reroll takes every rework off and returns the piece to how it dropped;
  5. crafted gear, white gear and anything without a trade are never eligible; the trade's skill gates it;
  6. a reworked piece survives a save; the Rework tab renders with a piece selected.
"""
import contextlib
import copy
import io
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "tools"))


class Purse:
    def __init__(self, copper):
        self.copper = copper

    def remove_currency(self, n):
        if self.copper >= n:
            self.copper -= n
            return True
        return False


def findings(shot=None):
    from world import rework as RW
    from entities.loot_generator import LootGenerator
    from entities.item import Item
    from entities.item_budget import budget_ratio
    from world.gathering_manager import get_gathering_node_manager
    from shot_screen import build
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        player, party = build("Warrior", 60)
        gm = get_gathering_node_manager()
    gen = LootGenerator()
    it = gen.generate_armor_piece(slot="chest", armor_type="leather", stat_template="agi_physical", item_level=66,
                                  rarity="rare")
    while "spirit" in it.primary_stats:              # a suffix with spirit on it ("of the Wolf") makes it a healer's piece too, and fairly so
        it = gen.generate_armor_piece(slot="chest", armor_type="leather", stat_template="agi_physical", item_level=66, rarity="rare")
    other = gen.generate_armor_piece(slot="legs", armor_type="leather", stat_template="agi_physical", item_level=66,
                                     rarity="rare")
    player.known_professions = ["leatherworking"]
    player.profession_skills = {"leatherworking": 300}
    player.inventory = [it, copy.deepcopy(it), copy.deepcopy(it), other]

    def d(i):
        return {"primary_stats": i.primary_stats, "secondary_stats": i.secondary_stats, "item_level": i.item_level,
                "rarity": i.rarity, "slot": i.slot}

    # 1 research
    if RW.trade_for(it) != "leatherworking" or not RW.eligible(it):
        bad.append("a found leather chest isn't leatherworking's to rework")
    ok1, _m = RW.research(player, it)
    ok2, _m = RW.research(player, it)
    if not (ok1 and ok2 and RW.known(player, it)) or len(player.inventory) != 2:
        bad.append(f"research didn't take two spares and teach the piece (bag now {len(player.inventory)})")
    if RW.known(player, other):
        bad.append("researching one piece taught another")
    ok, _m = RW.research(player, it)
    if ok:
        bad.append("research ran again on a learned piece")
    # 2 rework, paid
    kit, n, cu = RW.cost(it)
    if kit is None or n != 2:
        bad.append(f"a level 66 piece's rework costs {n} x {kit}, not two kits")
    m = gm.make_material_instance(kit)
    m.quantity = 2 * n + n
    player.materials = [m]
    purse = Purse(cu * 10)
    before = budget_ratio(d(it))
    lvl0 = it.item_level
    # ONLY ITS KIND'S STATS (Kyle, 12 Dec 2026): an agility leather chest takes hit or crit, never intellect
    offered = {s for s, _a, _h in RW.choices(it)}
    caster_only = offered & {"intellect", "spell_power", "healing_power", "spirit", "mp5"}
    if caster_only:
        bad.append(f"an agility leather chest is offered caster stats: {sorted(caster_only)}")
    if not offered & {"hit_rating", "crit_chance_physical", "agility"}:
        bad.append("an agility leather chest isn't offered hit, crit or agility")
    # AT YOUR TOWN'S HALL (Kyle, 12 Dec 2026): away from it, nothing happens
    ok0, why0 = RW.can_rework(player, it)
    if ok0 or not ("hall" in why0.lower() or "town" in why0.lower()):
        bad.append(f"a rework was allowed away from a town hall ({why0!r})")
    RW.at_hall = lambda trade: (True, "")                     # the rest is tested as if standing in the Tannery
    own = next((s for s, a, has in RW.choices(it) if has), None)
    new = next((s for s, a, has in RW.choices(it) if not has), None)
    if own is None or new is None:
        bad.append("no stat to boost, or none to add")
    else:
        ok, msg = RW.rework(player, it, own, purse)
        ok2, msg2 = RW.rework(player, it, new, purse)
        ok3, _m = RW.rework(player, it, own, purse)
        if not (ok and ok2) or ok3:
            bad.append(f"two reworks didn't land, or a third did ({msg} / {msg2})")
        if it.item_level != lvl0 + 2 * RW.ILVL_PER_REWORK:
            bad.append(f"two reworks took the piece from {lvl0} to {it.item_level}, not +4")
        after = budget_ratio(d(it))
        if before and after and abs(after - before) > 0.08:
            bad.append(f"the piece fell off its place on the curve ({before:.2f} -> {after:.2f})")
        if player.get_material_quantity(kit) != n or purse.copper != cu * 8:
            bad.append("the reworks didn't take their kits and gold")
        # 6 a save keeps it
        back = Item.from_dict(it.to_dict())
        if getattr(back, "rework_count", 0) != 2 or back.primary_stats != it.primary_stats:
            bad.append("a save loses the reworks")
        # 4 reroll
        ok, msg = RW.reroll(player, it, purse)
        if not ok or it.item_level != lvl0 or getattr(it, "rework_count", 0):
            bad.append(f"the reroll didn't put the piece back ({msg})")
        if new in (it.primary_stats or {}) or new in (it.secondary_stats or {}):
            bad.append("the reroll left the added stat on")
    # 5 not eligible
    crafted = copy.deepcopy(other)
    crafted.is_crafted = True
    white = gen.generate_armor_piece(slot="chest", armor_type="leather", stat_template="agi_physical", item_level=30,
                                     rarity="common")
    if RW.eligible(crafted) or RW.eligible(white):
        bad.append("crafted or white gear counts as reworkable")
    player.profession_skills = {"leatherworking": 200}
    if RW.can_rework(player, it)[0]:
        bad.append("a leatherworker at 200 can rework a level 66 piece")
    player.profession_skills = {"leatherworking": 300}
    # 6 the tab
    try:
        import pygame
        pygame.init()
        screen = pygame.display.set_mode((1280, 720))
        from shot_screen import StubSM
        from ui.screens.professions_screen import ProfessionsScreen
        scr = ProfessionsScreen(StubSM(player, party))
        if "rework" not in {k for k, _ in scr._tab_list()}:
            bad.append("a leatherworker has no Rework tab")
        scr.active_tab = "rework"
        scr.selected_rework_item = it
        screen.fill((0, 0, 0))
        scr.render(screen)
        if not scr.rework_action_rects:
            bad.append("the Rework tab drew no buttons for a learned piece")
        if shot:
            pygame.image.save(screen, shot)
    except Exception as e:                                     # noqa: BLE001
        bad.append(f"the Rework tab crashes: {e!r}")
    return bad


def main():
    shot = sys.argv[1] if len(sys.argv) > 1 else None
    with contextlib.redirect_stdout(io.StringIO()):
        bad = findings(shot)
    if bad:
        print(f"FAIL ({len(bad)})")
        for b in bad:
            print("  -", b)
        return 1
    print("rework OK: research, two reworks, the reroll, the gates and the tab")
    return 0


if __name__ == "__main__":
    sys.exit(main())
