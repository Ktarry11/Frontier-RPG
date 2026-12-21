"""Co-op exchange QA (coop/exchange.py): what changes hands between players is never lost and never doubled.

  1. mail with items and gold arrives in the friend's mailbox, once, and leaves the sender's ledger when confirmed
  2. a letter sent twice (a resend) is taken in once and still confirmed
  3. a letter to a friend who isn't on waits in the ledger, and goes when they connect
  4. a lost confirmation: the friend has it, the sender tries again, the friend takes it once
  5. the ledger survives a restart (it's on disk)
  6. a trade: both put things up and gold, both accept, everything changes hands exactly once
  7. changing an offer after an accept clears both accepts; nothing finishes on a stale accept
  8. cancelling puts everything back
  9. the line drops the moment the second side finishes: the first side waits, and settles when they meet again
 10. a game that closes with a trade open gets its things back when it starts again
 11. a friend's buyout listing shows in your auction house; buying it pays them by post (less the cut) and posts
     you the item, once
 12. buying a listing that's gone gives your gold back
 13. a lost answer to a buy is retried, and the seller sells and pays once
"""
import os
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FAILS = []


def check(ok, msg):
    if not ok:
        FAILS.append(msg)


class _SM:
    """Just enough of a game: a player and a party."""
    def __init__(self, name):
        from entities.character import Character
        from entities.party import Party
        self.player = Character(name=name, char_class="Warrior", level=30)
        self.party = Party(self.player)

    def get_party(self):
        return self.party


def main():
    import coop.exchange as X
    from coop.session import Session
    from world.market import goods as G
    from world.market.market import market_of
    from entities.loot_generator import LootGenerator
    X.LEDGER_DIR = Path(tempfile.mkdtemp())
    X.RETRY_EVERY = 0.3
    port = 47331
    sA, sB = Session(), Session()
    gA, gB = _SM("Kyle"), _SM("Marco")
    # both markets open before anyone connects: opening one takes seconds, this test runs both games on one thread,
    # and ten silent seconds is a lost link
    market_of(gA.party).ensure_started()
    market_of(gB.party).ensure_started()
    xA, xB = X.Exchange(sA), X.Exchange(sB)
    xA.bind(gA)
    xB.bind(gB)

    def run(sec, sessions=None):
        end = time.monotonic() + sec
        while time.monotonic() < end:
            for s, x, g in sessions or ((sA, xA, gA), (sB, xB, gB)):
                s.tick(0.02, {"name": g.player.name, "level": 30, "cls": "Warrior", "race": "orc",
                              "gender": "male", "variant": 1, "zone": "Orgrimmar", "x": 1, "y": 1, "f": "down",
                              "busy": None})
                x._tick_at = 0.0
                x.tick()
            time.sleep(0.02)

    def letters(g):
        return [x for x in market_of(g.party).mail.letters if x.sender_kind == "player"]

    sA.host(port=port, bind="127.0.0.1")
    sB.join(f"127.0.0.1:{port}")
    run(1.0)
    # 1
    sword = LootGenerator().generate_item_for_class("Warrior", 30, slot="main_hand")
    gA.player.inventory.append(sword)
    goods = [G.take(gA.player, sword)]
    check(sword not in gA.player.inventory, "the item didn't leave the sender's bags")
    xA.send_mail("Marco", "For you", "Hit things with it.", goods, 25000)
    run(1.0)
    got = letters(gB)
    check(len(got) == 1 and got[0].copper == 25000 and len(got[0].goods) == 1 and got[0].sender == "Kyle",
          f"Marco's mailbox: {[(x.sender, x.copper, len(x.goods)) for x in got]}")
    check(not xA.ledger["out"], "the letter stayed in Kyle's ledger after Marco had it")
    if got:
        back = G.unpack(got[0].goods[0])
        check(back.name == sword.name and back.item_level == sword.item_level, "the sword changed on the way")
    # 2
    p = sB.peer_named("Kyle")
    mid = list(xB.ledger["seen"])[-1]
    xB._on_mail(p, {"t": "mail", "id": mid, "sender": "Kyle", "subject": "For you", "goods": goods, "copper": 25000})
    check(len(letters(gB)) == 1, "a resent letter arrived twice")
    # 3
    xA.send_mail("Jess", "Later", "For when you're on.", [], 500)
    run(0.6)
    check(len(xA.pending_for("Jess")) == 1, "a letter to someone offline didn't wait")
    sC, gC = Session(), _SM("Jess")
    xC = X.Exchange(sC)
    xC.bind(gC)
    sC.join(f"127.0.0.1:{port}")
    run(1.5, ((sA, xA, gA), (sB, xB, gB), (sC, xC, gC)))
    check(len(letters(gC)) == 1 and letters(gC)[0].copper == 500, "Jess didn't get the letter that was waiting")
    check(not xA.pending_for("Jess"), "the waiting letter stayed after Jess had it")
    # 4
    real_ack = xA._on_mail_ack
    dropped = []
    xA._on_mail_ack = lambda peer, msg: dropped.append(msg)          # the first confirmation is lost
    sA.handlers["mail_ack"] = xA._on_mail_ack
    xA.send_mail("Marco", "Again", "", [], 100)
    run(0.5)
    xA._on_mail_ack = real_ack
    sA.handlers["mail_ack"] = real_ack
    run(1.5)
    again = [x for x in letters(gB) if x.subject == "Again"]
    check(dropped and len(again) == 1, f"after a lost confirmation Marco has {len(again)} copies")
    check(not xA.pending_for("Marco"), "the letter stayed in the ledger after the retry was confirmed")
    # 5
    xA.send_mail("Nobody", "Kept", "", [], 1)
    xA2 = X.Exchange(Session())
    xA2.bind(gA)
    check(len(xA2.pending_for("Nobody")) == 1, "the ledger didn't survive a restart")

    # 6
    lg = LootGenerator()
    sC.stop(quiet=True)
    run(0.4)
    gA.party.copper, gB.party.copper = 100000, 50000
    axe = lg.generate_item_for_class("Warrior", 30, slot="main_hand")
    helm = lg.generate_item_for_class("Warrior", 30, slot="head")
    gA.player.inventory.append(axe)
    gB.player.inventory.append(helm)
    pB = sA.peer_named("Marco")
    check(xA.ask_trade(pB) is None, "couldn't ask Marco to trade")
    run(0.4)
    check(xB.asked is not None, "Marco never heard the request")
    xB.answer(True)
    run(0.4)
    check(xA.trade and xA.trade["open"], "the trade didn't open for Kyle")
    xA.put_up(axe)
    xA.set_copper(30000)
    xB.put_up(helm)
    run(0.4)
    check(axe not in gA.player.inventory and helm not in gB.player.inventory, "put-up things stayed in the bags")
    check(xA._path().exists() and "open_trade" in xA.ledger, "an open trade isn't held in the ledger")
    xA.accept()
    run(0.3)
    # 7
    gB.player.inventory.append(lg.generate_item_for_class("Warrior", 30, slot="hands"))
    xB.put_up(gB.player.inventory[-1])
    run(0.3)
    check(xA.trade and xA.trade["i_ok"] is None, "Kyle's accept survived Marco changing his offer")
    xB.accept()
    run(0.3)
    check(xA.trade is not None and xB.trade is not None, "a trade finished on a stale accept")
    xA.accept()
    run(0.5)
    names_a = [getattr(i, "name", "") for i in gA.player.inventory]
    names_b = [getattr(i, "name", "") for i in gB.player.inventory]
    check(xA.trade is None and xB.trade is None, "the trade didn't finish on both sides")
    check(helm.name in names_a and axe.name in names_b and axe.name not in names_a and helm.name not in names_b,
          f"things went the wrong way: Kyle {names_a[-3:]}, Marco {names_b[-3:]}")
    check(gA.party.copper == 70000 and gB.party.copper == 80000,
          f"gold: Kyle {gA.party.copper} (want 70000), Marco {gB.party.copper} (want 80000)")
    check("open_trade" not in xA.ledger and "open_trade" not in xB.ledger, "a finished trade stayed held")
    # 8
    ring = lg.generate_item_for_class("Warrior", 30, slot="ring")
    gA.player.inventory.append(ring)
    xA.ask_trade(sA.peer_named("Marco"))
    run(0.3)
    xB.answer(True)
    run(0.3)
    xA.put_up(ring)
    run(0.2)
    xB.cancel()
    run(0.4)
    check(ring in gA.player.inventory or any(i.name == ring.name for i in gA.player.inventory),
          "cancelling didn't give the ring back")
    check(xA.trade is None, "the trade stayed open after Marco cancelled")
    # 9
    cloak = lg.generate_item_for_class("Warrior", 30, slot="back")
    belt = lg.generate_item_for_class("Warrior", 30, slot="waist")
    gA.player.inventory.append(cloak)
    gB.player.inventory.append(belt)
    xA.ask_trade(sA.peer_named("Marco"))
    run(0.3)
    xB.answer(True)
    run(0.3)
    xA.put_up(cloak)
    xB.put_up(belt)
    run(0.3)
    xA.accept()
    run(0.3)
    # Marco accepts and finishes on his side, but his accept never reaches Kyle: the line drops that moment
    sB.handlers_backup = dict(sA.handlers)
    sA.handlers["trade_accept"] = lambda peer, msg: None
    xB.accept()
    run(0.3)
    check(xB.trade is None and any(i.name == cloak.name for i in gB.player.inventory),
          "Marco didn't finish on his own accept")
    sB.stop(quiet=True)
    run(0.5, ((sA, xA, gA),))
    sA.handlers["trade_accept"] = xA._on_trade_accept
    check(any(w["tid"] for w in xA.ledger["waiting"]), "Kyle's half wasn't kept waiting when the line dropped")
    check(not any(i.name == belt.name for i in gA.player.inventory), "Kyle got the belt before it was settled")
    sB2 = Session()
    xB.co = sB2
    sB2.handlers.update(sB.handlers)
    sB2.on_peer, sB2.on_lost = sB.on_peer, sB.on_lost
    sB2.join(f"127.0.0.1:{port}")
    run(1.5, ((sA, xA, gA), (sB2, xB, gB)))
    check(any(i.name == belt.name for i in gA.player.inventory) and not xA.ledger["waiting"],
          "the cut-off trade wasn't settled when Marco came back")
    check(sum(1 for i in gB.player.inventory if i.name == belt.name) == 0, "the belt is on both sides")
    sB = sB2                                     # Marco's game from here on is the one that rejoined
    # 10
    gem = lg.generate_item_for_class("Warrior", 30, slot="neck")
    gA.player.inventory.append(gem)
    xA.ask_trade(sA.peer_named("Marco"))
    run(0.3)
    xB.answer(True)
    run(0.3)
    xA.put_up(gem)
    run(0.2)
    check(not any(i.name == gem.name for i in gA.player.inventory), "the necklace didn't leave the bags")
    gA.player.inventory = [i for i in gA.player.inventory]           # the game closes here; a new one starts
    xA3 = X.Exchange(Session())
    xA3.bind(gA)
    check(any(i.name == gem.name for i in gA.player.inventory), "a trade open at close didn't give its things back")
    xB.cancel(tell=False)

    # 11 (the auction search asks the game's own session and exchange: in this test, Kyle's)
    import coop.session as CS
    CS._SESSION, X._EX = sA, xA
    mB, mA = market_of(gB.party), market_of(gA.party)
    mB.ensure_started()
    mA.ensure_started()
    gB.party.copper += 100000
    gA.party.copper = 200000
    lance = lg.generate_item_for_class("Warrior", 30, slot="main_hand")
    gB.player.inventory.append(lance)
    ok, why = mB.post(gB.party, gB.player, lance, 1, 5000, 12000, 24, "horde")
    check(ok, f"Marco couldn't list: {why}")
    xB._book_sig = None
    run(1.0)
    found = [a for a in mA.search("horde", text=lance.name) if str(a.seller_id).startswith("coop:")]
    check(len(found) == 1 and found[0].seller == "Marco (friend)" and found[0].buyout == 12000,
          f"Kyle's auction house shows {[(a.seller, a.buyout) for a in found]}")
    marco_mail_before = len([x for x in market_of(gB.party).mail.letters if x.kind == "auction_sold"])
    if found:
        ok, why = xA.buy_friend(found[0])
        check(ok and gA.party.copper == 188000, f"buying held the wrong gold: {why} {gA.party.copper}")
        run(1.0)
        won = [x for x in market_of(gA.party).mail.letters if x.kind == "auction_won" and lance.name in x.subject]
        sold = [x for x in market_of(gB.party).mail.letters if x.kind == "auction_sold"]
        check(len(won) == 1 and won[0].goods, "Kyle didn't get the lance by post")
        check(len(sold) == marco_mail_before + 1 and sold[-1].copper > 0, "Marco wasn't paid by post")
        check(not [a for a in mB.my_auctions("horde") if a.name == lance.name], "Marco's listing stayed up")
        check(not xA.ledger["ah_buys"], "the buy stayed in Kyle's ledger")
    # 12
    cap = lg.generate_item_for_class("Warrior", 30, slot="head")
    gB.player.inventory.append(cap)
    mB.post(gB.party, gB.player, cap, 1, 3000, 9000, 24, "horde")
    xB._book_sig = None
    run(1.0)
    seen = [a for a in mA.search("horde", text=cap.name) if str(a.seller_id).startswith("coop:")]
    gone = next((a for a in mB.my_auctions("horde") if a.name == cap.name), None)
    if gone is not None:
        mB.cancel(gB.party, gone.id, "horde")
    before = gA.party.copper
    if seen:
        xA.buy_friend(seen[0])
        run(1.0)
        check(gA.party.copper == before, f"gold not given back for a gone listing: {before} -> {gA.party.copper}")
    else:
        check(False, "the second listing never showed")
    # 13
    boots = lg.generate_item_for_class("Warrior", 30, slot="feet")
    gB.player.inventory.append(boots)
    mB.post(gB.party, gB.player, boots, 1, 2000, 7000, 24, "horde")
    xB._book_sig = None
    run(1.0)
    seen = [a for a in mA.search("horde", text=boots.name) if str(a.seller_id).startswith("coop:")]
    sold_before = len([x for x in market_of(gB.party).mail.letters if x.kind == "auction_sold"])
    lost = []
    sA.handlers["ah_sold"] = lambda peer, msg: lost.append(msg)          # the first answer is lost
    if seen:
        xA.buy_friend(seen[0])
        run(0.5)
        sA.handlers["ah_sold"] = xA._on_ah_sold
        run(1.5)
        won = [x for x in market_of(gA.party).mail.letters if x.kind == "auction_won" and boots.name in x.subject]
        sold = len([x for x in market_of(gB.party).mail.letters if x.kind == "auction_sold"])
        check(lost and len(won) == 1, f"after a lost answer Kyle has {len(won)} boots")
        check(sold == sold_before + 1, f"Marco was paid {sold - sold_before} times")
    else:
        check(False, "the third listing never showed")

    CS._SESSION, X._EX = None, None
    for s in (sB, sA):
        s.stop(quiet=True)
    if FAILS:
        print(f"co-op exchange QA: {len(FAILS)} problem(s)")
        for f in FAILS:
            print("  - " + f)
        return 1
    print("co-op exchange QA OK: mail with items and gold arrives once, resends are taken once, letters wait for "
          "friends who are off, a lost confirmation is retried without doubling, the ledger survives a restart; trades "
          "swap once, stale accepts never finish, cancels give back, a cut-off trade settles, a crash gives back; friends' "
          "listings show and sell once, gone ones refund, a lost answer never sells twice")
    return 0


if __name__ == "__main__":
    sys.exit(main())
