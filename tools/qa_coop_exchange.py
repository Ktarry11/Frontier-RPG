"""Co-op exchange QA (coop/exchange.py): what changes hands between players is never lost and never doubled.

  1. mail with items and gold arrives in the friend's mailbox, once, and leaves the sender's ledger when confirmed
  2. a letter sent twice (a resend) is taken in once and still confirmed
  3. a letter to a friend who isn't on waits in the ledger, and goes when they connect
  4. a lost confirmation: the friend has it, the sender tries again, the friend takes it once
  5. the ledger survives a restart (it's on disk)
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

    for s in (sC, sB, sA):
        s.stop(quiet=True)
    if FAILS:
        print(f"co-op exchange QA: {len(FAILS)} problem(s)")
        for f in FAILS:
            print("  - " + f)
        return 1
    print("co-op exchange QA OK: mail with items and gold arrives once, resends are taken once, letters wait for "
          "friends who are off, a lost confirmation is retried without doubling, the ledger survives a restart")
    return 0


if __name__ == "__main__":
    sys.exit(main())
