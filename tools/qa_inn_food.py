#!/usr/bin/env python3
"""Every innkeeper in the game sells food and water for the levels of the place they're in, and a capital's sells all of it (world/inn_pantry.py; Kyle, 31 Dec 2026).

    PYTHONPATH=.:tools python3 tools/qa_inn_food.py
"""
import os
import sys

os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
sys.path[:0] = [".", "tools"]
import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((1280, 720))
from entities.character import Character  # noqa: E402
from entities.party import Party  # noqa: E402
from shot_screen import StubSM  # noqa: E402
from ui.screens.quest_dialog_screen import QuestDialogScreen  # noqa: E402
from ui.screens.vendor_screen import VendorScreen  # noqa: E402
from world import inn_pantry as P  # noqa: E402
from world.ambient_npc_manager import get_ambient_npc_manager  # noqa: E402
from world.training_manager import CAPITALS  # noqa: E402
from world.travel_manager import travel_data  # noqa: E402
from world.vendor_manager import get_vendor_manager  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402


def main():
    bad, n, own = [], 0, 0
    vendors, people = get_vendor_manager().vendors, get_ambient_npc_manager()
    folk = next(d for d in (getattr(people, a) for a in dir(people)) if isinstance(d, dict) and "razorhill_innkeep" in d)
    c = Character("Kyle", "Warrior", 20)
    sm = StubSM(c, Party(c))
    for who in (k for k, v in travel_data()["services"].items() if "inn" in v):
        npc = vendors.get(who) or folk.get(who)
        if npc is None:
            bad.append(f"{who} isn't anybody")
            continue
        n += 1
        talk = QuestDialogScreen(sm, npc)
        if not talk.is_vendor or ("Shop", "shop") not in [row for _k, row in talk._work_rows()]:
            bad.append(f"{who} has no Shop button")
            continue
        own += who not in vendors
        shown = {getattr(e, "consumable_id", None) or (e.get("consumable_id") if isinstance(e, dict) else None) for e in _flat(VendorScreen(sm, talk.shop_npc).vendor_inventory)}
        low, high = P.levels(npc)
        sold = {i: P._larder()[i] for i in talk.shop_npc.available_consumables() if i in P._larder()}
        for kind in ("meals", "drinks"):
            mine = sorted(lv for k, lv in sold.values() if k == kind)
            if not mine or mine[0] > max(1, low):
                bad.append(f"{who} ({low}-{high}) has no {kind} that a level {low} can have")
            if mine and mine[-1] > max(high, mine[0]):
                bad.append(f"{who} ({low}-{high}) sells {kind} for level {mine[-1]}")
        if zone_key(npc.zone) in CAPITALS and set(sold) != set(P._larder()):
            bad.append(f"{who} is in a capital, and is missing {sorted(set(P._larder()) - set(sold))}")
        if not set(sold) <= shown:
            bad.append(f"{who}'s shop doesn't show {sorted(set(sold) - shown)[:3]}")
    for b in bad[:40]:
        print("  -", b)
    print(f"{n} innkeepers, {own} of them not shopkeepers before; {len(bad)} problem(s)")
    return bool(bad)


def _flat(stock):
    for e in stock:
        if isinstance(e, (tuple, list)):
            yield from _flat(e)
        else:
            yield getattr(e, "item", None) or getattr(e, "consumable", None) or e
            yield e


if __name__ == "__main__":
    sys.exit(main())
