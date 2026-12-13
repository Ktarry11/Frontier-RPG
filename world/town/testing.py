"""Town test tools for the Testing menu's Town tab (Kyle, 12 Dec 2026: a tab "for building our town and the unknown
runs. So we can QA or troubleshoot it"). TEST ONLY: everything here skips the town's rules on purpose. Each returns
a line saying what it did.
"""
from world.town.state import get_town


def _market(party):
    from world.market.market import market_of
    return market_of(party)


def _install():
    try:
        from world import town
        from world.market.market import _LIVE
        town.install(_LIVE.get("zone_manager"))
    except Exception:          # noqa: BLE001
        pass


def found(biome="forest"):
    t = get_town()
    t.deed = True
    if t.founded:
        return f"{t.name} is already founded, on {t.biome}."
    t.found(biome)
    _install()
    return f"Founded {t.name} on {biome}. Use the waystone in any capital to go there."


def give_goods(party, hero, n=200):
    from world.town.economy import Wallet, GOODS
    w = Wallet(party, hero)
    w.give({g: n for g in GOODS if g != "charted_fragment"})
    w.give({"charted_fragment": 100})
    party.add_currency(1000 * 10000) if hasattr(party, "add_currency") else None
    return f"Added {n} of every town good, 100 Charted Fragments and 1000 gold."


def finish_building(party, hero):
    """Every plan paid for (free) and every building finished now."""
    from world.town import works
    t = get_town()
    n = 0
    for r in t.placed:
        if r.get("plan") or r.get("done_at") is not None:
            r.pop("plan", None)
            r["done_at"] = None
            n += 1
    for k in list(t.clearing):
        cx, cy = (int(v) for v in k.split(","))
        t.chunks.add((cx, cy))
        del t.clearing[k]
        n += 1
    from world.town.rank import settle
    settle(t)
    _install()
    return f"Finished {n} thing{'s' if n != 1 else ''}."


def skip_days(party, days=1):
    m = _market(party)
    m.clock = float(m.clock) + 24.0 * days
    from world import town
    town.tick()
    return f"Skipped {days} market day{'s' if days != 1 else ''}. It's now day {int(m.clock // 24)}."


def set_hour(party, hour):
    m = _market(party)
    day = int(float(m.clock) // 24)
    m.clock = day * 24.0 + hour + (24.0 if hour < float(m.clock) % 24 else 0.0)
    return f"It's now {int(hour):02d}:00."


def open_land(radius=3):
    t = get_town()
    before = len(t.chunks)
    for cy in range(-radius, radius + 1):
        for cx in range(-radius, radius + 1):
            t.chunks.add((cx, cy))
    _install()
    return f"Opened {len(t.chunks) - before} stretches of land."


def move_in(party=None, n=5):
    """Make n recruits Friends and give each a finished cabin, then move them in."""
    from world.town import settlers as S
    from world.bond_manager import get_bond_manager
    t = get_town()
    if not t.founded:
        return "Found the town first."
    bm = get_bond_manager()
    done = 0
    for rid in S.lines():
        if done >= n:
            break
        if rid in t.settlers:
            continue
        b = bm.get(rid)
        if b is None:
            continue
        b.stage = max(b.stage, S.FRIEND)
        if S.free_home(t) is None:
            placed = None
            for y in range(-20, 21, 3):
                for x in range(-20, 21, 4):
                    placed = t.place("cabin", x, y)
                    if placed:
                        break
                if placed:
                    break
            if placed is None:
                break
        ok, _said = S.offer(rid, clock=0.0)
        done += 1 if ok else 0
    _install()
    return f"Moved {done} recruit{'s' if done != 1 else ''} in."


def merchant_now(party):
    from world.town import visitors as V
    m = _market(party)
    week = int(float(m.clock) // 24) // V.WEEK
    m.clock = (week * V.WEEK + V.WEEK - V.STAY) * 24.0 + 10.0
    return "Moved the clock to the merchant's days."


def party_now(party):
    t = get_town()
    m = _market(party)
    from world.town.rank import rank
    t.festival = {"rank": max(2, rank(t)), "day": int(float(m.clock) // 24)}
    m.clock = int(float(m.clock) // 24) * 24.0 + 18.0
    return "There's a party round the waystone tonight."


def townsperson_now(party):
    """A townsperson comes to look round today, ready to move in tomorrow (world/town/townsfolk.py). Needs an empty
    home and a trade building nobody's working."""
    from world.town import townsfolk as F
    from world.town.settlers import free_home
    t = get_town()
    if not t.founded:
        return "Found the town first."
    if free_home(t) is None:
        return "Nobody comes without an empty home to show them. Build one first."
    open_ = F.open_trades(t)
    if not open_:
        return "Nobody comes without a building to work. Build a bakery, a farm or the like first."
    m = _market(party)
    day = int(float(m.clock) // 24)
    fam = F._family(day * 977 + 3, open_[day % len(open_)])
    fam["day"] = day
    t.folk_caller = fam
    t.folk_day = day
    if not F.hour_ok(m.clock):
        m.clock = day * 24.0 + 10.0
    return f"{F.full_name(fam)}, a {F.trades()[fam['trade']]['title']}, is looking round. Skip a day to see them move in."


def um_fragments(party, hero, n=5000):
    from world.town.economy import Wallet
    Wallet(party, hero).give({"charted_fragment": n})
    return f"Added {n:,} Charted Fragments."


def um_all_blessings(rank=5):
    from world.unmapped import loadout as LO
    o = LO.owned()
    for bid in LO.BLESSINGS:
        o[bid] = max(o.get(bid, 0), rank)
    return f"Every Outpost blessing is at rank {rank} or better."


def um_set_depth(depth=100):
    from world.unmapped.run import records
    r = records()
    for k in ("levelling", "60"):
        r["best"][k] = max(r["best"].get(k, 0), depth)
    return f"Your deepest depth is now {depth} on both tracks, so every checkpoint and slot to there is open."


def um_reset():
    t = get_town()
    t.unmapped = {}
    return "The Unmapped records, blessings and loadout are cleared."


def clear_built():
    """Everything built or placed goes, so a force-built town can be wiped quickly (Kyle, 13 Dec 2026). The town stays
    founded on its land, with its waystone and starting tent; its settlers, goods and Unmapped records stay too."""
    t = get_town()
    if not t.founded:
        return "Found the town first."
    keep = {"waystone", "first_tent"}
    gone = [p for p in t.placed if p["item"] not in keep]
    t.placed = [p for p in t.placed if p["item"] in keep]
    for attr in ("interiors", "interior_walls", "roads"):
        if isinstance(getattr(t, attr, None), dict):
            setattr(t, attr, {})
        elif isinstance(getattr(t, attr, None), list):
            setattr(t, attr, [])
    from world.town.rank import settle
    settle(t)
    _install()
    return f"Cleared {len(gone)} thing{'s' if len(gone) != 1 else ''}. The waystone and your tent are still standing."


def reset():
    from world import town
    town.reset_town()
    _install()
    return "Your town is gone. The deed will come again at level 25."


def raid_now(party):
    """Raiders at the edge of town right now (any rank, any gap)."""
    from world.town import raids as R
    t = get_town()
    if not t.founded:
        return "Found the town first."
    m = _market(party)
    always = type("Always", (), {"random": staticmethod(lambda: 0.0),
                                 "choice": staticmethod(lambda xs: __import__("random").choice(xs))})
    t.raid, t.raid_last, t.raid_rolled = None, -100, -1
    import world.town.rank as Rk
    real = Rk.rank
    try:
        Rk.rank = lambda s=None: max(R.RAID_RANK, real(s))
        said = R.roll(m.clock, True, t, always)
    finally:
        Rk.rank = real
    _install()
    return said or "The raiders didn't come."
