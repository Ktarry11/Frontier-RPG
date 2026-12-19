"""Shops QA (world/shops.py, claude/shop_revamp_design.md).

  1. every vendor has a shop type, and quartermasters, hidden sellers and barter shelves are left alone
  2. a gear shop sells its trade: weapons at a weaponsmith, mail, plate and shields at an armourer, the ranged slot at
     a bowyer, cloth at an outfitter, leather at a leatherworker, rings, necks and trinkets at a jeweller
  3. the shelf is the same all day and turns over from day to day
  4. a vendor's unique is in about one day in four, the same piece every time, blue, a name of its own, dearer
  5. limited stock: a piece of gear is one, gone when bought, back the next day; the party's save keeps today's
  6. prices drift within their band, never under what the vendor pays back, and the last one is dearer
  7. the screen: a gear shop's Weapons/Armour/Jewellery/Other tabs, "party can use" drops what nobody can wear,
     sorting by price orders the gear, and a right-click buys the row
  8. the market rows (tools/build_market_rows.py): every new trade has a label and a painting to show, the rare
     dealers' and food shops' turning shelves hold all day and turn over, a moving seller stands in exactly one
     town a day, and every new shopkeeper sells something
"""
import os
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FAILS = []


def check(ok, msg):
    if not ok:
        FAILS.append(msg)


def main():
    from world import shops as S
    from world.vendor_manager import get_vendor_manager
    from entities.loot_generator import LootGenerator
    vm = get_vendor_manager()
    lg = LootGenerator()

    # 1
    for vid, v in vm.vendors.items():
        t = S.shop_type(v)
        check(t in S.TYPES, f"{vid}: type {t} isn't a shop type")
        if getattr(v, "hidden", False):
            check(t == "hidden", f"{vid}: a hidden seller typed {t}")

    # 2 and 3
    want = {"weaponsmith": lambda it: it.slot == "main_hand",
            "armourer": lambda it: getattr(it, "armor_type", None) in ("mail", "plate") or it.slot == "off_hand",
            "bowyer": lambda it: it.slot == "ranged",
            "outfitter": lambda it: getattr(it, "armor_type", None) == "cloth" or it.slot == "back",
            "leatherworker": lambda it: getattr(it, "armor_type", None) == "leather" or it.slot == "back",
            "jeweller": lambda it: it.slot in ("neck", "ring", "trinket")}
    gear_shops = [v for v in vm.vendors.values() if S.is_gear_shop(v)]
    check(len(gear_shops) >= 30, f"only {len(gear_shops)} gear shops")
    for v in gear_shops:
        t = S.shop_type(v)
        a = S.gear_stock(v, lg, on_day=100)
        v._typed_gear = None
        a2 = S.gear_stock(v, lg, on_day=100)
        check([x.name for x in a] == [x.name for x in a2], f"{v.vendor_id}: the shelf changed within a day")
        v._typed_gear = None
        b = S.gear_stock(v, lg, on_day=101)
        check([x.name for x in a] != [x.name for x in b], f"{v.vendor_id}: the shelf didn't turn over")
        v._typed_gear = None
        plain = [x for x in a if not getattr(x, "_shop_unique", False)]
        check(len(plain) >= (2 if t in ("black_market", "pedlar") else 5), f"{v.vendor_id}: {len(plain)} pieces")
        if t == "black_market":
            check(all(x.rarity == "rare" for x in plain), f"{v.vendor_id}: the black market sells something not blue")
        if t in want:
            wrong = [f"{x.name} ({x.slot}, {getattr(x, 'armor_type', '')})" for x in plain if not want[t](x)]
            check(not wrong, f"{v.vendor_id} ({t}) sells {wrong[:3]}")

    # 4
    names = set()
    for v in gear_shops:
        specs = S.uniques_of(v)
        if S.shop_type(v) in ("black_market", "pedlar"):
            check(not specs, f"{v.vendor_id}: a {S.shop_type(v)} with uniques")
            continue
        check(1 <= len(specs) <= 2, f"{v.vendor_id}: {len(specs)} uniques")
        for spec in specs:
            check(spec["name"] not in names, f"{spec['name']} is on two shops")
            names.add(spec["name"])
            days = sum(S.unique_in(v, spec, d) for d in range(400))
            check(60 <= days <= 140, f"{spec['id']}: in {days} of 400 days, wanted about 100")
            p1, p2 = S.make_unique_piece(lg, spec), S.make_unique_piece(lg, spec)
            check(p1 is not None and (p1.primary_stats, p1.secondary_stats, p1.armor_value) == (p2.primary_stats, p2.secondary_stats, p2.armor_value), f"{spec['id']}: not the same piece twice")
            check(p1 is not None and p1.rarity == "rare", f"{spec['id']}: not blue")
        d = next((d for d in range(400) if specs and S.unique_in(v, specs[0], d)), None)
        if d is not None:
            u = [x for x in S.uniques_today(v, lg, d) if x._sells_id.endswith(specs[0]["id"])]
            check(u and u[0].name == specs[0]["name"] and u[0].flavor_text, f"{v.vendor_id}: the unique has no name or line")

    # 5 and 6
    from entities.party import Party
    from entities.character import Character
    party = Party(Character(name="Q", char_class="Warrior", level=30))
    v = vm.vendors["gromgol_weaponsmith"]
    S.day = lambda: 7                                   # a fixed day for the rest
    v._typed_gear = None
    shelf = S.gear_stock(v, lg)
    it = shelf[-1]
    check(S.left(party, v, it) == 1, "a piece of gear isn't one of a kind")
    base = max(1000, int(getattr(it, "sell_price", 0) or 0) * 4)
    p_before = S.price(v, it, base, party)
    check(int(base * 0.93) - 1 <= p_before <= int(base * 1.08) + 1, f"price {p_before} outside the drift")
    S.take(party, v, it)
    check(S.left(party, v, it) == 0, "bought, and still on the shelf")
    saved = party.to_dict()
    p2 = Party.from_dict(saved, party.player)
    check(S.left(p2, v, it) == 0, "the save forgot today's sale")
    S.day = lambda: 8
    check(S.left(p2, v, it) == 1, "the next day it wasn't back")
    # the last of two is dearer; never under the buy-back price
    class Scroll:
        recipe_id = "x"
        _sells_id = "scroll_x"
        sell_price = 5000
        name = "Scroll"
    sc = Scroll()
    full = S.price(v, sc, 6000, p2)
    S.take(p2, v, sc)
    last = S.price(v, sc, 6000, p2)
    check(last > full, f"the last one isn't dearer ({full} -> {last})")
    check(S.price(v, sc, 4000, p2) > sc.sell_price, "sold under what the vendor pays back")

    # 8
    import pygame
    pygame.init()
    pygame.display.set_mode((1280, 720))
    from ui import backdrops as _bd
    new = [v for v in vm.vendors.values() if v.vendor_id.startswith("mk_")]
    check(len(new) >= 60, f"only {len(new)} market-row sellers")
    for t in ("butcher", "baker", "brewer", "draper", "tinker", "curio", "menagerie", "cartographer", "black_market"):
        check(S.TYPES.get(t, (None, None))[0], f"{t} has no label")
        check(_bd._painting(S.TYPES[t][1]) is not None, f"{t} has no painting to show")
        check(any(S.shop_type(v) == t for v in vm.vendors.values()), f"no {t} anywhere")
    for v in new:
        t = S.shop_type(v)
        stock = S.todays_sells(v, list(v.sells), on_day=9)
        check(stock or S.is_gear_shop(v), f"{v.vendor_id} ({t}) sells nothing")
    for v in vm.vendors.values():
        if S.shop_type(v) not in S.ROTATION:
            continue
        v._rotating = None
        a1 = S.rotating(v, on_day=9)
        v._rotating = None
        a2 = S.rotating(v, on_day=9)
        v._rotating = None
        b1 = S.rotating(v, on_day=10)
        v._rotating = None
        check(a1 and a1 == a2, f"{v.vendor_id}: today's turn changed within the day or is empty")
        check(a1 != b1 or len(set(a1)) <= 2, f"{v.vendor_id}: the shelf didn't turn over")
    movers = [v for v in vm.vendors.values() if getattr(v, "route", None)]
    check(len(movers) >= 6, f"only {len(movers)} moving sellers")
    for v in movers:
        for d in (3, 4, 5):
            S_day = S.day
            S.day = lambda d=d: d
            where = [z for z in {r[0] for r in v.route} if v in vm.get_vendors_in_zone(z)]
            S.day = S_day
            check(len(where) == 1, f"{v.vendor_id} on day {d} stands in {where}")

    # 7
    screen = pygame.display.get_surface()
    import contextlib
    import io
    from core.game_state import GameStateManager
    with contextlib.redirect_stdout(io.StringIO()):
        sm = GameStateManager(screen)
        sm.player = Character(name="Q", char_class="Priest", level=35)
    from ui.screens.vendor_screen import VendorScreen
    S.day = lambda: 4
    v = vm.vendors["gromgol_weaponsmith"]
    v._typed_gear = None
    scr = VendorScreen(sm, v)
    check([k for k, _l in scr.BUY_FILTERS] == ["all", "weapons", "armour", "jewellery", "other", "buyback"],
          f"weaponsmith tabs are {scr.BUY_FILTERS}")
    scr.buy_filter = "weapons"
    every = scr._vendor_list()
    check(every and all(scr._vendor_category(i) == "weapons" for i in every), "the Weapons tab holds something else")
    scr.usable_only = True
    mine = scr._vendor_list()
    check(0 < len(mine) < len(every), f"party can use: {len(mine)} of {len(every)} for a priest")
    scr.sort_by = "price"
    plain = [i for i in mine if not getattr(i, "_shop_unique", False)]
    prices = [scr._unit_price(i) for i in plain]
    check(prices == sorted(prices), "sort by price isn't in price order")
    scr.render(screen)
    sm.get_party().copper = 10 ** 7
    bag = len(sm.player.inventory)
    target = mine[0]
    scr.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=3,
                                        pos=scr._row_rect(scr.VENDOR_PANEL_X, 0).center))
    check(len(sm.player.inventory) == bag + 1, "a right-click didn't buy the row")
    check(scr._stock_left(target) == 0, "bought by right-click and still on the shelf")

    if FAILS:
        print(f"shops QA: {len(FAILS)} problem(s)")
        for f in FAILS[:40]:
            print("  - " + f)
        return 1
    print(f"shops QA OK: {len(vm.vendors)} vendors typed, {len(gear_shops)} gear shops sell their trade and turn over "
          f"daily, {len(names)} uniques about one day in four, limited stock keeps and restocks, prices drift, the screen's tabs, filter, sort and right-click work; "
          f"{len(new)} market-row sellers, {len(movers)} on the move, every trade painted")
    return 0


if __name__ == "__main__":
    sys.exit(main())
