"""What the Frontier Quartermasters ask for a Thunvald piece (30 Dec 2026). They'd have asked the same as for one from down here, so whoever had been saving up could have walked in on opening day and bought the lot.

  * Mythic: what the piece costs anywhere, and what it would cost to raise it to where Thunvald's keys start (world/mythic_raise.COST, six steps). So there's no way round the climb, and no toll for being up there either
  * Heroic: three times the Marks
"""
HEROIC = 3


def in_thunvald(boss):
    from world.atlas import page_of_boss
    from world.zone_gates import ZONE_NEEDS_RAID
    return page_of_boss(boss) in ZONE_NEEDS_RAID


def mythic_price(boss, slot, price):
    from world.mythic_raise import COST, SMALL
    return price + 6 * COST.get(slot, SMALL) if in_thunvald(boss) else price


def heroic_price(boss, price):
    return price * HEROIC if in_thunvald(boss) else price
