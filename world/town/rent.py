"""Rent from your settlers (claude/unmapped_town_design.md, 3.7).

Kyle: "taxes or rent give a small gold trickle that grows with the town", capped so it "never beats the open world:
rent tops out around what one level-60 callboard daily pays" (about 1.1 gold at 60, data/quests/callboard.json).

Once per market day: each settler pays PER_SETTLER copper per hero level (less if they're unhappy, see
world/town/happiness.py), and the town's rank adds PER_RANK per level on top, never more than CAP_PER_LEVEL per level (so about 1.14 gold a day at 60, and proportionally less below). It's
paid straight into your purse and noted in the town's news, so you hear about it next time you're home.
"""
from world.town.state import get_town

PER_SETTLER = 12
PER_RANK = 5
CAP_PER_LEVEL = 190


def due(level, state=None):
    """Copper owed for one market day."""
    from world.town.rank import rank
    t = state or get_town()
    if not t.founded or not (t.settlers or t.folk):
        return 0
    from world.town.happiness import town_share
    from world.town.townsfolk import FOLK_RENT
    level = max(1, int(level or 1))
    share = town_share(t) if t.settlers else 0
    owed = int(round(level * (PER_SETTLER * share + PER_RANK * rank(t) * bool(t.settlers) + FOLK_RENT * len(t.folk))))
    return min(owed, level * CAP_PER_LEVEL)


def money(copper):
    g, rest = divmod(int(copper), 10000)
    s = rest // 100
    if g:
        return f"{g}g {s}s" if s else f"{g}g"
    return f"{s}s" if s else f"{rest}c"


def collect(clock, wallet, level, state=None):
    """Pay this market day's rent if it hasn't been paid. Returns the copper paid."""
    t = state or get_town()
    day = int(float(clock) // 24)
    if wallet is None or day <= t.rent_day:
        return 0
    first = t.rent_day < 0
    t.rent_day = day
    if first:
        return 0                     # the day the town starts counting pays nothing
    owed = due(level, t)
    if owed:
        wallet.party.add_currency(owed)
        t.news = (list(t.news) + [f"Your town paid {money(owed)} in rent."])[-8:]
    return owed
