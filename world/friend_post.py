"""Letters from your friends.

Kyle, 25 Dec 2026: "The mailbox is underutilized for our game and the recruits should behave closer to real humans." "I run Dungeons with Rafa, we
are friends, he sends me a resto druid staff like 'hey this dropped in a dungeon, not sure if you want it?' And if it's really valuable have a COD on
it." "You started enchanting and just got to enchanting 100 and a friend sends you a recipe you don't have, or some enchanting mats." "Hey can you make
x or y for me? I'll pay." And: "this needs to be infrequent so you're not just spammed with free shit", "closer to how real humans would act",
"tastefully and not random spam". About one every 4 levels, all friends together.

WHO WRITES. Somebody you've been out with who's at least a Companion, who isn't with you now, and who has letters of their own in
data/npcs/friend_letters.json. Nobody's given somebody else's words: a friend with none written never writes.

WHEN. One letter for about every four levels, and at 60 one for about every dozen outings (`due_at`). When it comes round, whoever would've
bothered writes the one that fits, first one that does:
  trade   you took up a trade, or got to 100 in it: materials for it, or a recipe that you don't know
  big     your party beat something big for the first time: no present, only a letter
  drop    something turned up in a dungeon near your level, and it's better than what you're wearing: a green's a present, a blue is
          sometimes, and otherwise it's cash on delivery at a friend's price, as an epic always is
  order   they want something that you know how to make, and they'll pay. The letter waits until you send it or throw it away
  miss    they haven't seen you for a while, and they're writing about that and nothing else
Nobody writes twice running, and nobody writes the same letter twice.

What's sent is never a reputation reward, a secret or a set token (world/market/goods.can_trade).
"""
import json
import random
import re
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "npcs" / "friend_letters.json"
KINDS = ("trade", "big", "drop", "order", "paid", "miss")
#: levels between letters, and how many outings at 60 stand for one level
GAP, OUTINGS = (3.0, 5.0), 3.0
MIN_STAGE = 2
MARKS = (1, 100)
#: a friend's price for something good, as a share of what the auction house would ask
FRIENDS_PRICE = {"rare": 0.55, "epic": 0.7}
#: how often something blue is just a present
FREE = 0.35
TRADE_NAMES = {"first_aid": "first aid"}
_LETTERS = None


def letters():
    global _LETTERS
    if _LETTERS is None:
        try:
            _LETTERS = json.loads(PATH.read_text(encoding="utf-8")).get("letters", {})
        except (OSError, ValueError):
            _LETTERS = {}
    return _LETTERS


def state(mailbox):
    """The mailbox's own memory of all this, saved with it (Mailbox.friends)."""
    st = mailbox.friends
    for k, v in (("due", None), ("last", None), ("sent", {}), ("trades", None), ("news", []), ("bosses", []), ("deeds60", None)):
        st.setdefault(k, v)
    return st


def _bonds():
    from world.bond_manager import get_bond_manager
    return get_bond_manager()


def progress(party, st):
    """How far along you are, in levels, and past 60 in outings."""
    lv = party.player.level
    if lv < 60:
        st["deeds60"] = None
        return float(lv)
    if st["deeds60"] is None:
        st["deeds60"] = _bonds().deeds
    return 60.0 + max(0, _bonds().deeds - st["deeds60"]) / (OUTINGS * 1.0)


def writers(party, st):
    """[(recruit id, bond, recruit)] for everybody who might sit down and write to you today."""
    from world.recruit_manager import get_recruit_manager
    bm, rm, out = _bonds(), get_recruit_manager(), []
    here = {getattr(m, "recruit_id", None) for m in list(party.members) + list(party.bench)}
    for rid in letters():
        b, r = bm.get(rid), rm.recruits.get(rid)
        if b is None or r is None or not b.stints or b.stage < MIN_STAGE or b.angry or rid in here:
            continue
        out.append((rid, b, r))
    fresh = [w for w in out if w[0] != st["last"]]
    return fresh or out


# ------------------------------------------------------------------------------------------------ what's happened
def note_boss(party, boss):
    """A boss went down (combat/combat_engine.py). The last one in a dungeon, or anything in a raid, is news the first time."""
    box = getattr(party, "mail", None)
    if box is None:
        return
    st = state(box)
    if boss in st["bosses"]:
        return
    from world import atlas
    from world.raid import raid_of_boss
    d = next((x for x in atlas.catalogue() if x["run"] == atlas.run_of_boss(boss)), None)
    if raid_of_boss(boss) is None and (d is None or d["hidden"] or boss not in (d["bosses"][-1], *(d.get("mythic") or ())[-1:])):
        return
    st["bosses"].append(boss)
    st["news"].append({"kind": "big", "boss": boss, "at": progress(party, st)})
    del st["news"][:-3]


def _trade_news(party, st):
    """The trades that have got somewhere since the last look."""
    who = party.player
    now = {p: max([m for m in MARKS if who.profession_skills.get(p, 0) >= m] or [0]) for p in who.known_professions}
    if st["trades"] is None:                        # the first look at a game that's already going: nothing's news
        st["trades"] = now
        return
    for p, mark in now.items():
        if mark > st["trades"].get(p, 0):
            st["news"] = [n for n in st["news"] if n.get("trade") != p] + [{"kind": "trade", "trade": p, "mark": mark, "at": progress(party, st)}]
    st["trades"] = now


# ------------------------------------------------------------------------------------------------ what they'd send
def _material(mid, n):
    from world.gathering_manager import get_gathering_node_manager
    m = get_gathering_node_manager().make_material_instance(mid)
    if m is not None:
        m.quantity = n
    return m


def _all_recipes():
    from world.market import catalog
    return catalog.recipes()


def _trade_goods(party, trade, rng):
    """(goods, the words for them): a recipe they don't know yet, or else what the trade's made of at their skill."""
    from world.market import goods as G
    from world.recipe_manager import get_recipe_info, make_recipe_scroll
    who = party.player
    skill = max(1, who.profession_skills.get(trade, 0))
    near = []
    for rid in _ids_of(trade):
        _p, r = get_recipe_info(rid)
        if r and max(1, skill - 60) <= r.get("skill_required", 0) <= skill:
            near.append((rid, r))
    new = [rid for rid, r in near if r.get("source") in ("drop", "vendor") and not who.knows_recipe(rid)]
    rng.shuffle(new)
    if new and rng.random() < 0.6:
        for rid in new[:6]:
            scroll = make_recipe_scroll(rid)
            if scroll is not None and G.can_trade(scroll)[0] and getattr(scroll, "rarity", "common") not in ("rare", "epic", "legendary"):
                return [G.pack(scroll)], "a recipe for " + re.sub(r"^(Recipe|Formula|Pattern|Plans|Design|Schematic|Technique): ", "", scroll.name)
    count = {}
    for rid, r in near:
        if who.knows_recipe(rid):
            for mid, n in (r.get("inputs") or {}).items():
                count[mid] = count.get(mid, 0) + n
    for mid in sorted(count, key=lambda m: -count[m])[:4]:
        m = _material(mid, rng.randint(6, 12))
        if m is not None and G.can_trade(m)[0]:
            return [G.pack(m)], "some " + m.name
    return None


_BY_TRADE = {}


def _ids_of(trade):
    if not _BY_TRADE:
        from world.recipe_manager import get_recipe_info
        for trade, rid, _r in _all_recipes():
            if get_recipe_info(rid)[1]:
                _BY_TRADE.setdefault(trade, []).append(rid)
    return _BY_TRADE.get(trade, [])


def _drop(party, rng):
    """(item, price, dungeon): something out of a dungeon near your level that's better than what you've got on."""
    from ui.gear_fit import who_wants
    from world import atlas
    from world.market import catalog, goods as G
    lv = party.player.level
    from world.zone_gates import sealed
    runs = [d for d in atlas.catalogue() if not d["hidden"] and not sealed(d["run"]) and d.get("kind") != "raid" and d["levels"][0] <= lv + 1 and d["levels"][1] >= lv - 6]
    rng.shuffle(runs)
    for d in runs[:5]:
        bosses = list(atlas.bosses_for(d, "normal"))
        rng.shuffle(bosses)
        for boss in bosses[:4]:
            info = atlas.drop_info(boss, "normal")
            names = [n for n, r in info.items() if r in ("uncommon", "rare") or (r == "epic" and rng.random() < 0.05)]
            rng.shuffle(names)
            for n in names[:5]:
                item = atlas.drop_item(boss, "normal", n)
                if item is None or not G.can_trade(item)[0] or (getattr(item, "required_level", 0) or 0) > lv:
                    continue
                if not who_wants(item, [party.player])[1]:
                    continue
                share = FRIENDS_PRICE.get(item.rarity, 0)
                if item.rarity == "rare" and rng.random() < FREE:
                    share = 0
                price = int(catalog.gear_value(item) * share)
                return item, _round(price), d
    return None


def _round(copper):
    """Nobody asks a friend for 3 gold, 17 silver and 42 copper."""
    if copper <= 0:
        return 0
    step = 5000 if copper >= 50000 else 1000 if copper >= 10000 else 100
    return max(step, int(round(copper / step)) * step)


def _order(party, rng):
    """Something you can make, that a friend might want: {"id", "name", "n", "pay", "kind"}."""
    from world.crafting_manager import get_crafting_manager
    from world.market import catalog
    from world.recipe_manager import get_recipe_info
    who, able = party.player, []
    for trade in who.known_professions:
        skill = who.profession_skills.get(trade, 0)
        for rid in _ids_of(trade):
            _p, r = get_recipe_info(rid)
            if not r or not who.knows_recipe(rid) or r.get("skill_required", 0) > skill or r.get("skill_required", 0) < skill - 80:
                continue
            out = r.get("output") or {}
            if out.get("kind") in ("consumable", "armor", "weapon", "fixed", "bag"):
                able.append((rid, r, out["kind"]))
    rng.shuffle(able)
    for rid, r, kind in able[:12]:
        made = get_crafting_manager()._make_output(r)
        name = getattr(made, "name", None)
        if made is None or not name:
            continue
        n = rng.choice((3, 4, 5)) if kind == "consumable" else 1
        cost = sum(catalog.value(m, "material") * q for m, q in (r.get("inputs") or {}).items()) / max(1, r.get("count", 1) or 1)
        worth = max(cost * 1.35, (getattr(made, "sell_price", 0) or 0) * 2.0)
        return {"name": name, "n": n, "pay": _round(int(worth * n) + 50 * who.level), "kind": "consumable" if kind == "consumable" else "gear"}
    return None


def _place(run):
    name = run.split(": ")[-1]
    return "the " + name[4:] if name.startswith("The ") else name


def _asked(o):
    if o["n"] > 1:
        return several(o["n"], o["name"])
    name = o["name"]
    if re.search(r"(s|dust|oil)$", name, re.I) or name.startswith(("The ", "A ", "An ")):
        return "the " + name[4:] if name.startswith("The ") else "some " + name if not name.startswith("A") else name
    return ("an " if name[0] in "AEIOU" else "a ") + name


# ------------------------------------------------------------------------------------------------ writing it
def _pick(rid, kind, st, rng, **words):
    """One of this friend's own letters of this kind that they haven't sent you before, filled in. None if they've nothing left to say."""
    sent = st["sent"].setdefault(rid, [])
    left = [(i, x) for i, x in enumerate(letters().get(rid, {}).get(kind) or []) if f"{kind}{i}" not in sent]
    if not left:
        return None
    i, x = rng.choice(left)
    sent.append(f"{kind}{i}")
    return {"subject": fill(x["subject"], words), "body": fill(x["body"], words)}


def fill(text, words):
    """The words put in the way that somebody'd write them: "this Port Battery Mantle", but "I found the Port Battery Mantle"; a capital at the
    start of a sentence, wherever that turns out to be."""
    item = words.get("item")
    if item:
        text = re.sub(r"\b(this|one) \{item\}", lambda m: f"{m.group(1)} {bare(item)}", text, flags=re.I)
    text = text.format(**words)
    return re.sub(r"(^|[.!?]\s+)([a-z])", lambda m: m.group(1) + m.group(2).upper(), text)


def bare(item):
    return re.sub(r"^(the|a|an|some) ", "", item)


def called(name):
    """A piece of gear or a place in the middle of a sentence."""
    return "the " + name[4:] if name.startswith("The ") else name if name.startswith(("A ", "An ")) else "the " + name


def several(n, name):
    """3 Lesser Tonics of Fury."""
    head, of, tail = name.partition(" of ")
    if not re.search(r"(dust|oil|water|powder|s|ink|meat|stew|soup|bread)$", head, re.I):
        head += "es" if re.search(r"(x|ch|sh)$", head, re.I) else "s"
    return f"{n} {head}{of}{tail}"


def _them(text):
    """An order for several: "could you make them", where the letter was written for one."""
    text = re.sub(r"\b(ma(?:ke|de|king)|do|done|doing|try|tried) (it|one)\b(?! right| again| in your)", r"\1 them", text)
    return text.replace("do me one", "do me a few")


def _write(party, st, rng):
    """The letter that somebody'd have written by now: a world/mail.Letter, or None when nobody'd have bothered."""
    from entities.coins import coins
    from world.mail import Letter
    from world.market import goods as G
    folk = writers(party, st)
    if not folk:
        return None
    now = progress(party, st)
    st["news"] = [n for n in st["news"] if now - n["at"] <= 3.0]
    hero = party.player
    rng.shuffle(folk)
    folk.sort(key=lambda w: -w[1].stage * rng.uniform(0.6, 1.0))          # the closest are likeliest
    news = sorted(st["news"], key=lambda n: n["kind"] != "trade")
    plans = [(n["kind"], n) for n in news]
    rest = [("drop", None), ("order", None), ("miss", None)]
    rng.shuffle(rest)
    away = _bonds().deeds
    for kind, n in plans + rest:
        for rid, b, r in folk[:8]:
            if kind == "miss" and away - b.last_with_you < 4:
                continue
            words, goods, cod, order = {"you": hero.name}, [], 0, None
            if kind == "trade":
                got = _trade_goods(party, n["trade"], rng)
                if got is None:
                    break
                goods, words["item"] = got
                words["trade"] = TRADE_NAMES.get(n["trade"], n["trade"].replace("_", " "))
            elif kind == "big":
                words["boss"] = n["boss"]
            elif kind == "drop":
                got = _drop(party, rng)
                if got is None:
                    break
                item, cod, d = got
                goods, words["item"], words["dungeon"] = [G.pack(item)], called(item.name), _place(d["run"])
            elif kind == "order":
                order = _order(party, rng)
                if order is None:
                    break
                words["item"], words["pay"] = _asked(order), coins(order["pay"])
            key = "cod" if kind == "drop" and cod else kind
            text = _pick(rid, key, st, rng, **words)
            if text is None:
                continue
            if order and order["n"] > 1:
                text["body"] = _them(text["body"])
            if n is not None:
                st["news"].remove(n)
            st["last"] = rid
            letter = Letter(r.name, text["subject"], body=text["body"], goods=goods, cod=cod, sender_kind="recruit",
                            kind="cod" if cod else "parcel" if goods else "letter")
            if order:
                letter.order = dict(order, rid=rid)
            return letter
    return None


def process(now, party, mailbox, rng=None):
    """Run by the market clock beside the rest of the post (world/market/market.py). Returns the letter it posted, or None."""
    rng = rng or random
    if party is None or mailbox is None or not letters():
        return None
    st = state(mailbox)
    _trade_news(party, st)
    at = progress(party, st)
    if st["due"] is None:
        st["due"] = at + rng.uniform(*GAP)
        return None
    if at < st["due"]:
        return None
    letter = _write(party, st, rng)
    if letter is None:
        st["due"] = at + 0.5                            # nobody had anything to say: think about it again in a while
        return None
    letter.sent_at = letter.arrives_at = float(now)
    mailbox.deliver(letter)
    st["due"] = at + rng.uniform(*GAP)
    return letter


# ------------------------------------------------------------------------------------------------ an order
def have(letter, character):
    """How many of what they asked for you've got on you."""
    o = letter.order or {}
    return sum(_n(x) for x in _stock(o, character))


def _n(obj):
    return int(getattr(obj, "quantity", 1) or 1)


def _stock(o, character):
    from world.market import goods as G
    pouch = character.consumables if o.get("kind") == "consumable" else character.inventory
    return [x for x in pouch if getattr(x, "name", None) == o.get("name") and G.can_trade(x)[0]]


def send_order(letter, party, mailbox, now, rng=None):
    """(ok, line). Hand it over: the goods go, the money comes back by the next post with a word from them, and they think better of you."""
    from world.mail import Letter
    from world.market import goods as G
    o, who = letter.order, party.player
    if not o:
        return False, "They haven't asked for anything."
    if have(letter, who) < o["n"]:
        return False, f"You need {o['n']} {o['name']} on you."
    left = o["n"]
    for x in list(_stock(o, who)):
        if left <= 0:
            break
        n = min(left, _n(x))
        if G.take(who, x, None if o["kind"] == "gear" else n) is None:
            continue
        left -= n
    st = state(mailbox)
    from entities.coins import coins
    words = {"you": who.name, "item": called(o["name"]) if o["n"] == 1 else several(o["n"], o["name"]), "pay": coins(o["pay"])}
    text = _pick(o["rid"], "paid", st, rng or random, **words) or {"subject": "What I owe you", "body": f"It got here, and it's just what I wanted. Here's your money, {who.name}."}
    mailbox.deliver(Letter(letter.sender, text["subject"], body=text["body"], copper=o["pay"], kind="parcel", sent_at=now, arrives_at=now + 1.0, sender_kind="recruit"))
    letter.order = None
    bm = _bonds()
    b = bm.get(o["rid"])
    if b is not None:
        bm._trust(b, 2)
    return True, f"Sent. {letter.sender}'s money will be here within the hour."
