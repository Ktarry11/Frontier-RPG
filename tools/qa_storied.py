#!/usr/bin/env python3
"""The Storied: every piece can be found, is worth finding, grows through every chapter, and comes back when it's sold (world/storied.py).

    PYTHONPATH=.:tools python3 tools/qa_storied.py [--places]

--places also loads every zone and walks to each piece (slow, about four minutes); tools/build_storied.py does that whenever it writes them.
Never prints where one lies.
"""
import collections
import os
import re
import statistics
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

#: about how much of a fight an effect that gives a stat is up for, by what sets it off
UP = dict(swing=.28, crit=.17, spell=.24, heal=.25, hit=.3, block=.25, dodge=.3, parry=.25, cast=.25)
#: words the game never says, and the writing leans on
NEVER = re.compile(r"—|–|\bpolite|never once|primordial|theodoric|\baggro\b|\bdps\b|\bproc\b", re.I)


def findings(places=False):
    from entities.character import Character
    from entities.item import Item
    from world import storied as S
    from world.jewelcrafting import stat_costs
    from world.market.goods import can_trade
    bad, worth, costs = [], [], {"spell_hit_rating": 1.0, **stat_costs()}
    all_of = S.everything()
    names = collections.Counter(d["name"] for d in all_of.values())
    bad += [f"{n}: {k} of them" for n, k in names.items() if k > 1]
    others = {d.get("name") for d in _uniques()}
    says = collections.Counter(d["flavor_text"] for d in all_of.values()) + collections.Counter(d["scene"] for d in all_of.values())
    bad += [f"said twice: {t}" for t, k in says.items() if k > 1]
    spots = collections.Counter((d["zone"], d["x"], d["y"]) for d in all_of.values())
    bad += [f"two in one spot in {z}" for (z, _x, _y), k in spots.items() if k > 1]
    for sid, d in all_of.items():
        who = d["name"]
        if who in others:
            bad.append(f"{who}: something else has that name")
        if not (d.get("icon_id") or d.get("icon")):
            bad.append(f"{who}: no icon")
        for t in (who, d["flavor_text"], d["scene"], str(d["does"][1])):
            if NEVER.search(t):
                bad.append(f"{who}: \"{NEVER.search(t).group(0)}\"")
        last = None
        if d.get("use") or d.get("slots"):
            bad += _used(S, sid, d)
            continue
        for ch in range(1, 2 + len(S.CHAPTERS)):
            i = S.make(sid, ch)
            stats = {**(i.primary_stats or {}), **(i.secondary_stats or {})}
            if not stats or any(float(v) != int(v) or v < 1 for v in stats.values()):
                bad.append(f"{who} chapter {ch}: stats {stats}")
            tells = (i.proc or i.use or {}).get("describe", "")
            if len(tells) < 20 or re.search(r"\d\.\d", tells):
                bad.append(f"{who} chapter {ch}: it says {tells!r}")
            if S.RANK.index(i.rarity) < S.RANK.index(next((r for lv, r in S.LEAST if i.item_level >= lv), "common")):
                bad.append(f"{who} chapter {ch}: {i.rarity} at {i.item_level}")
            if last and (i.item_level < last.item_level or sum(stats.values()) < sum({**last.primary_stats, **last.secondary_stats}.values())):
                bad.append(f"{who} chapter {ch}: weaker than the one before")
            last = i
            kind = d["does"][0]
            if kind.endswith(":stat") and d["slot"] != "trinket" and kind.split(":")[0] in UP:
                gives = i.proc["apply_effect"]["stat_mods"]
                got = sum(v * costs[k] for k, v in gives.items() if k in costs) * UP[kind.split(":")[0]]
                if got:
                    worth.append(got / sum(v * costs.get(k, 0) for k, v in stats.items()))
        back = Item.from_dict(last.to_dict())
        if S.of(back) != S.of(last) or back.primary_stats != last.primary_stats:
            bad.append(f"{who}: doesn't survive a save")
        if can_trade(last)[0]:
            bad.append(f"{who}: can be sold on the auction house or sent")
    # Kyle, 24 Dec 2026: "10-15% or so stronger than regulars. Nothing too crazy"
    mid = statistics.median(worth) if worth else 0
    if not .09 <= mid <= .16:
        bad.append(f"what they do is worth {mid:.0%} on top of an ordinary piece, not 10 to 15%")
    bad += _a_life(S, Character)
    # Kyle: "Make the storykeeper identical across zones. Like a MerchantTusk style"
    from world.ambient_npc_manager import get_ambient_npc_manager
    from world.travel_manager import services_for_npc
    from world.zone_keys import zone_key
    folk = get_ambient_npc_manager().npcs.values()
    keepers = {zone_key(n.zone): n for n in folk if n.npc_id.startswith("storykeeper_")}
    if set(keepers) != {"orgrimmar", "undercity", "aurelion"}:      # Kyle: "he will only ever be in capital cities... Never small towns"
        bad.append(f"the Storykeeper is in {sorted(keepers)}, not the three capitals")
    bad += [f"the Storykeeper in {n.zone} isn't the same man" for n in keepers.values()
            if n.name != "The Storykeeper" or (n.art_of or n.npc_id) != "storykeeper_org" or "stories" not in services_for_npc(n)]
    if places:
        bad += _walk(S)
    return bad, len(all_of), mid


def _used(S, sid, d):
    """A flask, a horn, a bag, a toy: whole at every chapter, no weaker than the one before, and it does what it says."""
    from entities.character import Character
    from entities.consumable import Consumable
    from entities.item import Item
    from world.market.goods import can_trade
    from world.storied_uses import refill
    bad, last = [], None
    for ch in range(1, 2 + len(S.CHAPTERS)):
        i = S.make(sid, ch)
        size = i.bag_capacity if d.get("slots") else i.most
        if S.RANK.index(i.rarity) < S.RANK.index(next((r for lv, r in S.LEAST if i.item_level >= lv), "common")):
            bad.append(f"{d['name']} chapter {ch}: {i.rarity} at {i.item_level}")
        if last is not None and size < last:
            bad.append(f"{d['name']} chapter {ch}: smaller than the one before")
        last = size
    if can_trade(i)[0]:
        bad.append(f"{d['name']}: can be sold or sent")
    if d.get("slots"):
        if i.bag_capacity > 20 or S.of(Item.from_dict(i.to_dict())) != S.of(i):
            bad.append(f"{d['name']}: over 20 slots, or doesn't survive a save")
        return bad
    if re.search(r"\d\.\d|%%", i.says()) or len(i.says()) < 15:
        bad.append(f"{d['name']} says {i.says()!r}")
    p, friend = Character("Ada", "Priest", 60), Character("Bo", "Warrior", 60)
    foe = Character("Foe", "Warrior", 60)
    p.add_consumable(i)
    for m in (p, friend):
        m.current_health, m.current_mana = max(1, m.health // 4), 0
    if "revive" in i.does:
        friend.current_health = 0
    if "cure=" in i.does:                                   # with nothing to cure it says so and keeps its charge (1 Jan 2027)
        from combat.status_effects import EffectType, StatusEffect
        school = i.does.split("cure=")[1].split(",")[0].split("+")[0]
        p.apply_status_effect(StatusEffect("qa_ill", "Something Nasty", EffectType.DEBUFF, 5, real_time_seconds=None, dispel_type=school))
    log = []
    if not i.use(p, log, enemies=[foe], party=[p, friend]) or not log:
        bad.append(f"{d['name']}: nothing happens")
    if not i.toy:
        if i.charges != i.most - 1 or i not in p.consumables:
            bad.append(f"{d['name']}: a charge didn't go, or it did and took the thing with it")
        back = Consumable.from_dict(i.to_dict())
        if S.of(back) != S.of(i) or back.charges != i.charges:
            bad.append(f"{d['name']}: doesn't survive a save")
        i.charges = 0
        if i.can_use(p) or not refill(p) or i.charges != i.most:
            bad.append(f"{d['name']}: works when it's empty, or an inn doesn't fill it")
        if any(k in i.does for k in ("heal=", "party_heal")) and p.current_health <= p.health // 4:
            bad.append(f"{d['name']}: healed nobody")
    return bad


def _uniques():
    try:
        from entities.boss_loot import all_defs
        return list(all_defs())
    except Exception:                                           # noqa: BLE001
        import json
        out = []
        for f in (ROOT / "data").rglob("*.json"):
            if "loot" in f.name and f.stat().st_size < 9_000_000:
                try:
                    todo = [json.loads(f.read_text(encoding="utf-8"))]
                except ValueError:
                    continue
                while todo:
                    x = todo.pop()
                    if isinstance(x, dict):
                        if "name" in x and "item_level" in x:
                            out.append(x)
                        todo += x.values()
                    elif isinstance(x, list):
                        todo += x
        return out


def _a_life(S, Character):
    """One found, sold, bought back, and taken through every chapter."""
    from entities.party import Party
    from world.enchanting import can_disenchant
    from world.gathering_manager import get_gathering_node_manager
    from world.rework import trade_for
    bad = []
    p = Character("Ada", "Warrior")
    party = Party(p)
    sid = next(iter(S.everything()))
    item, words = S.pick_up(p, sid)
    if item is None or not words:
        return ["it can't be picked up"]
    d = S.everything()[sid]
    if S.at(d["zone"], d["x"], d["y"], p) == sid or S.pick_up(p, sid)[0] is not None:
        bad.append("one can be found twice")
    if can_disenchant(p, item)[0] or trade_for(item):
        bad.append("one can be broken down or reworked, and bought back after")
    p.inventory.remove(item)
    party.copper = item.sell_price - 1
    if S.buy_back(p, party, sid)[0] is not None:
        bad.append("one can be bought back for less than it sold for")
    party.copper = item.sell_price
    again, _w = S.buy_back(p, party, sid)
    if again is None or party.copper != 0:
        bad.append("one can't be bought back for what it sold for")
        return bad
    if S.buy_back(p, party, sid)[0] is not None:
        bad.append("a second one can be bought while the first is in the bags")
    marks = get_gathering_node_manager().make_material_instance(S.WAYMARK)
    marks.quantity = sum(c[3] for c in S.CHAPTERS)
    p.add_material(marks)
    p.level = 59
    if S.write_chapter(p, again)[0]:
        bad.append("chapter 2 before level 60")
    p.level = 60
    for il, deed, _words, _cost in S.CHAPTERS:
        if deed:
            if S.write_chapter(p, again)[0]:
                bad.append(f"item level {il} without its clear")
            S.did(p, deed)
        ok, why = S.write_chapter(p, again)
        if not ok or again.item_level != il:
            bad.append(f"item level {il}: {why}")
    if p.get_material_quantity(S.WAYMARK):
        bad.append("the chapters don't cost what they say")
    # Kyle: "chapter 1 to chapter 3 is 120. But chapter 2 to 3 is 40", "Ch1 to ch5 is 200, but ch4 to ch5 is 40"
    for a, b, cost in ((1, 3, 120), (2, 3, 40), (1, 5, 200), (4, 5, 40)):
        ask = S.chapter_to(p, S.make(sid, a), b)
        if ask["cost"] != cost:
            bad.append(f"chapter {a} to {b} costs {ask['cost']}, not {cost}")
    q = Character.from_dict(p.to_dict())
    if q.storied != p.storied or q.storied_deeds != p.storied_deeds:
        bad.append("what's been found isn't saved on the character")
    return bad


def _walk(S):
    from build_storied import Ground
    g, bad = Ground(), []
    for zone in sorted({d["zone"] for d in S.everything().values()}):
        _t, reach, _p, busy = g.zone(zone)
        for d in S.everything().values():
            if d["zone"] == zone and ((d["x"], d["y"]) not in reach or (d["x"], d["y"]) in busy):
                bad.append(f"{d['name']}: nobody can get to it in {zone}, or something else answers there")
    return bad


def climbs():
    """The ones that are only there once you've prestiged: never lying about, counted or picked up before their time."""
    class Who:
        storied, prestige_level = None, 0
    from world import storied as S
    bad, late = [], {k: d for k, d in S.everything().items() if d.get("prestige")}
    if len(late) < 30:
        bad.append(f"only {len(late)} for people who've prestiged")
    for sid, d in late.items():
        who = Who()
        who.storied = {}
        for n, there in ((0, False), (d["prestige"] - 1, False), (d["prestige"], True), (50, True)):
            who.prestige_level = n
            if (sid in {i for i, _x, _y in S.lying(d["zone"], who)}) != there or (S.at(d["zone"], d["x"], d["y"], who, 0) == sid) != there:
                bad.append(f"{d['name']}: {'missing' if there else 'there'} at prestige {n}")
    return bad


def one_of_each():
    """You can buy one back as often as you lose it, and never while you've still got it anywhere (Kyle, 27 Dec 2026)."""
    from entities.character import Character
    from entities.party import Party
    from world import storied as S
    from world.mail import Letter, Mailbox
    from world.market.goods import pack
    from world.recruit_manager import get_recruit_manager
    from world.town.house import cellar
    from world.town.state import own_town
    bad = []
    p = Character("Hero", "Warrior", 60)
    party = Party(p)
    party.copper = 10 ** 9
    r = get_recruit_manager().recruits["dan_warrior"].build_character(60)
    party.add_member(r)
    sid = next(k for k, d in S.everything().items() if d.get("slot") == "back")
    S.found(p)[sid] = 1

    def back(where, want):
        got, words = S.buy_back(p, party, sid, party.bank)
        if (got is not None) != want:
            bad.append(f"buying one back {where}: {words}")
        row = next(x for x in S.page(p, party, party.bank) if x["id"] == sid)
        if not (row["have"] or row["away"]):
            bad.append(f"the page thinks that it's lost {where}")
        return got

    item = back("the first time", True)
    back("with it in your bags", False)
    p.equip_item(item)
    if item in p.inventory:
        bad.append("the cloak wouldn't go on")
    back("with it on your back", False)
    p.unequip_item("back")
    p.inventory.remove(item)
    r.equipment.slots["back"] = item
    back("with it on a recruit", False)
    party.members.remove(r)
    get_recruit_manager().dismissed_characters["dan_warrior"] = r.to_dict()
    back("with it on a recruit who's gone home", False)
    get_recruit_manager().dismissed_characters.clear()
    party.bank.tabs[0][0] = item
    back("with it in the bank", False)
    party.bank.tabs[0][0] = None
    c = cellar()
    c.tabs[0][0] = item
    own_town().cellar = c.to_dict()
    back("with it in the cellar", False)
    own_town().cellar = None
    party.mail = Mailbox()
    party.mail.deliver(Letter("Dan", "Yours", goods=[pack(item)]))
    back("with it in a letter", False)
    party.mail.letters.clear()
    for n in ("second", "third"):
        p.inventory.remove(back(f"a {n} time", True))
    return bad


if __name__ == "__main__":
    b, n, mid = findings("--places" in sys.argv)
    b += climbs() + one_of_each()
    for x in b:
        print("FAIL", x)
    print(f"storied: {n} pieces, worth {mid:.0%} more than an ordinary one in the middle; {len(b)} problems")
    sys.exit(1 if b else 0)
