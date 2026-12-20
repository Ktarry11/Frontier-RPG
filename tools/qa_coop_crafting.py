"""Crafting for a friend (coop/crafting.py, the friend's profession screen, the request banner).

Real sockets on localhost, each game with its own character, party, ledger and mailbox. Checks: asking takes your
materials and puts the request on your ledger; it reaches the crafter once (a resend is taken once) and leaves your
ledger when it's there; Make crafts it at the crafter's skill from YOUR materials (the crafter's own stock is the same
before and after) and the potion comes back to you by mail; Send back posts your materials home untouched; a craft
the crafter can't do leaves the request waiting and their bags as they were; a request survives the crafter's game
restarting. Then, in one real game: the friend's profession screen shows "Ask Marco" on a recipe you have the
materials for, and the banner sits under a group invite, not on it. Screenshots in /tmp/shots.

Run: python tools/qa_coop_crafting.py   (heavy for its last part: not alongside another game harness)
"""
import contextlib
import io
import os
import sys
import tempfile
import time
import types
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []
RECIPE = "alch_minor_healing"
INPUTS = {"herb_peacebloom": 1, "herb_silverleaf": 1, "vial_empty": 1}


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def give_mats(ch, n=1, gm=None):
    for mid, q in INPUTS.items():
        for _ in range(q * n):
            ch.add_material(gm.make_material_instance(mid))


def counts(ch):
    return {m: ch.get_material_quantity(m) for m in INPUTS}


def potions(ch):
    return sum(int(c.quantity) for c in ch.consumables if c.consumable_id == "healing_potion_minor")


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    import coop.exchange as EX
    EX.LEDGER_DIR = Path(tempfile.mkdtemp())
    from coop.session import Session, get_session
    from coop.crafting import Crafts
    from entities.character import Character
    from entities.party import Party
    with contextlib.redirect_stdout(io.StringIO()):
        from world.gathering_manager import GatheringNodeManager
        gm = GatheringNodeManager()
    from world.market.market import market_of

    kyle = Character(name="Kyle", char_class="Druid", level=20)
    marco = Character(name="Marco", char_class="Shaman", level=20)
    kp, mp = Party(kyle), Party(marco)
    marco.learn_profession("alchemy")
    marco.learn_recipe(RECIPE, "alchemy", 0)
    give_mats(kyle, 2, gm)
    give_mats(marco, 3, gm)                 # his own stock, which must never be used
    marco_before = counts(marco)

    co = get_session()
    co._name = "Kyle"
    check(co.host(port=47701, bind="127.0.0.1") is None, "host starts")
    ms = Session()
    ms._name = "Marco"
    kex, mex = EX.get_exchange(), EX.Exchange(ms)
    for ex, ch, party in ((kex, kyle, kp), (mex, marco, mp)):
        ex.sm = types.SimpleNamespace(player=ch, get_party=lambda party=party: party)
        ex.me = ch.name
        ex._load()
    kc, mc = Crafts(co, kex), Crafts(ms, mex)
    ms.join("127.0.0.1:47701")

    def pump(secs=0.5):
        end = time.monotonic() + secs
        while time.monotonic() < end:
            for s, nm in ((co, "Kyle"), (ms, "Marco")):
                s.tick(1 / 30, {"name": nm, "level": 20, "cls": "x", "race": "orc", "gender": "male", "variant": 1,
                                "zone": "Durotar", "x": 50, "y": 50, "f": "down", "busy": None})
            kex._tick_at = mex._tick_at = 0.0
            kex.tick()
            mex.tick()
            time.sleep(0.01)

    pump(1.2)
    check(kc.can_ask("Marco"), "Marco is in the game, so Kyle can ask him")
    k_before = counts(kyle)
    ok, line = kc.ask(kyle, "Marco", "alchemy", RECIPE)
    check(ok and all(counts(kyle)[m] == k_before[m] - q for m, q in INPUTS.items()),
          f"asking takes the materials out of Kyle's bags ({line})")
    check(any(o["kind"] == "craft" for o in kex.ledger["out"]), "and puts the request on his ledger")
    pump(1.0)
    waiting = mc.waiting()
    check(len(waiting) == 1 and waiting[0]["from"] == "Kyle" and waiting[0]["recipe"] == RECIPE,
          "the request reaches Marco's game")
    check(not any(o["kind"] == "craft" for o in kex.ledger["out"]), "and leaves Kyle's ledger once it's there")
    # a resend after a lost answer is taken once
    peer_k = next(p for p in ms.peers.values() if p.name == "Kyle")
    mc._on_req(peer_k, {"id": waiting[0]["id"], "sender": "Kyle", "prof": "alchemy", "recipe": RECIPE,
                        "name": "x", "goods": waiting[0]["goods"]})
    check(len(mc.waiting()) == 1, "a request sent twice is kept once")

    # the request survives Marco's game restarting
    mex._load()
    check(len(mc.waiting()) == 1, "it survives the crafter's game restarting")

    # make it
    p_before = potions(kyle)
    said = mc.make(waiting[0]["id"], marco)
    check(counts(marco) == marco_before, f"Marco's own materials are the same before and after ({said})")
    check(not mc.waiting(), "the request is done")
    pump(1.2)
    box, _now = market_of(kp).mail, 0
    letters = [l for l in getattr(box, "letters", getattr(box, "inbox", [])) if "Made for you" in str(getattr(l, "subject", ""))]
    got = sum(int(g["data"].get("quantity", 1)) for l in letters for g in (getattr(l, "goods", None) or [])
              if g["data"].get("consumable_id") == "healing_potion_minor")
    check(letters and got >= 1, f"the potion comes back to Kyle by mail ({got} in {len(letters)} letter)")
    check(any(s.get("alchemy", 0) >= 1 for s in [getattr(marco, "profession_skills", {})]),
          "Marco's skill is the one used (and may rise)")

    # send back
    ok, _line = kc.ask(kyle, "Marco", "alchemy", RECIPE)
    pump(1.0)
    rid = mc.waiting()[0]["id"]
    mc.send_back(rid)
    pump(1.2)
    back = [l for l in getattr(box, "letters", getattr(box, "inbox", [])) if "Not made" in str(getattr(l, "subject", ""))]
    returned = {}
    for l in back:
        for g in getattr(l, "goods", None) or []:
            mid = g["data"].get("material_id")
            returned[mid] = returned.get(mid, 0) + int(g["data"].get("quantity", 1))
    check(returned == INPUTS, f"Send back posts Kyle's materials home untouched ({returned})")

    # a craft Marco can't do waits, and his bags stay as they were
    give_mats(kyle, 1, gm)
    ok, _line = kc.ask(kyle, "Marco", "alchemy", RECIPE)
    pump(1.0)
    rid = mc.waiting()[0]["id"]
    marco.known_recipes.discard(RECIPE) if isinstance(marco.known_recipes, set) else marco.known_recipes.remove(RECIPE)
    mid_before = counts(marco)
    said = mc.make(rid, marco)
    check(len(mc.waiting()) == 1 and counts(marco) == mid_before, f"a craft he can't do waits, his bags untouched ({said})")
    mc.send_back(rid)
    pump(0.8)
    check(not kc.sent(), "an answered request leaves Kyle's list of sent requests")

    # PULLING BACK (Kyle, 20 Dec 2026: "make a pullback button")
    import coop.crafting as CR
    CR._CRAFTS = kc                                      # the Co-op window's own Crafts is Kyle's here

    def letters_with(word):
        return [l for l in getattr(box, "letters", getattr(box, "inbox", [])) if word in str(getattr(l, "subject", ""))]
    # 1. delivered, still waiting with Marco
    give_mats(kyle, 3, gm)
    k_full = counts(kyle)
    kc.ask(kyle, "Marco", "alchemy", RECIPE)
    pump(1.0)
    sent = kc.sent()
    check(len(sent) == 1 and sent[0]["delivered"] and sent[0]["to"] == "Marco", "a delivered request is on Kyle's list")
    chat_before = len(ms.chat)
    said = kc.pull_back(sent[0]["id"])
    check(counts(kyle) == k_full and not kc.sent(), f"Pull back puts the materials straight back in his bags ({said})")
    pump(1.2)
    lines = [str(c[2]) if isinstance(c, (list, tuple)) and len(c) > 2 else str(c) for c in list(ms.chat)[chat_before:]]
    check(not mc.waiting() and any("took back the request" in ln for ln in lines),
          f"Marco's game drops it and says so ({lines[-1:]})")
    check(not any(o["kind"] == "pull" for o in kex.ledger["out"]), "and the pull-back leaves Kyle's ledger once heard")
    # 2. Marco made it before the pull-back reached him: the answer is turned away, nothing doubled
    kc.ask(kyle, "Marco", "alchemy", RECIPE)
    pump(1.0)
    marco.learn_recipe(RECIPE, "alchemy", 0)
    rid = mc.waiting()[0]["id"]
    made_before = len(letters_with("Made for you"))
    p_before = potions(kyle)
    real_tick = mex.tick
    mex.tick = lambda: None                              # Marco's answer hasn't gone yet
    mc.make(rid, marco)
    kc.pull_back(rid)
    mex.tick = real_tick
    pump(1.5)
    check(counts(kyle) == k_full and len(letters_with("Made for you")) == made_before and potions(kyle) == p_before,
          "made before the pull-back arrived: Kyle has his materials and the potion is turned away")
    check(not [o for o in mex.ledger["out"] if o.get("craft") == rid] and not kex.ledger["out"],
          "and both ledgers are settled")
    # 3. never delivered: pulled before it left
    kc.ask(kyle, "Marco", "alchemy", RECIPE)
    sent = kc.sent()
    check(len(sent) == 1 and not sent[0]["delivered"], "an undelivered request is on the list too")
    kc.pull_back(sent[0]["id"])
    pump(1.2)
    check(counts(kyle) == k_full and not mc.waiting() and mex._seen(sent[0]["id"]),
          "pulled before it left: materials back, Marco never gets it, and a late copy would be ignored")
    check(kc.pull_back("nonsense") is None, "pulling back something unknown does nothing")

    # the list on the Co-op window's Friends tab
    for _ in range(4):
        give_mats(kyle, 1, gm)
        kc.ask(kyle, "Marco", "alchemy", RECIPE)
    from ui.coop_panel import CoopPanel
    from ui.renderer import Renderer
    rend = Renderer()
    panel = CoopPanel(rend, types.SimpleNamespace(player=kyle, get_party=lambda: kp))
    panel.tab = "friends"
    from coop.friends import get_friends
    get_friends().add("Marco")
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_craft_pullback.png")
    pulls = [(rr, g) for rr, a, g in panel.hits if a == "pullback"]
    check(len(pulls) == 3, f"three requests show with Pull back, the rest counted ({len(pulls)})")
    sbox = panel.sent_layout
    f = rend._get_font("small")
    widest = max(f.size(f"Asked Marco 59 minutes ago. It goes to Marco once you're both in the game.")[0],
                 f.size("Asked Marco 59 minutes ago. Waiting for Marco to make it.")[0])
    check(12 + 10 + widest < sbox.width - 20 - 120 - 8, f"each line stays clear of its button ({widest} px)")
    check(sbox.bottom <= panel.add_name.rect.y - 10 and all(rr.bottom <= sbox.bottom for rr, _g in pulls),
          "the list sits above Add a friend")
    first = pulls[0][1]
    panel.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=pulls[0][0].center))
    check(first not in {c["id"] for c in kc.sent()} and "took back" in (panel.note or ""),
          f"clicking Pull back takes it back ({panel.note})")
    screen.fill((10, 12, 26))
    panel.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_craft_pullback_after.png")
    for c in kc.sent():
        kc.pull_back(c["id"])
    pump(1.0)
    CR._CRAFTS = None

    co.stop(quiet=True)
    ms.stop(quiet=True)

    # --- one real game: the friend's profession screen and the banner
    import ui.screens.overworld_screen  # noqa: F401
    from core.game_state import GameStateManager
    from core.game_states import GameState
    from world.zone_keys import zone_key
    from ui.coop_view import TradeView
    with contextlib.redirect_stdout(io.StringIO()):
        g = GameStateManager(screen)
        g.player = Character(name="Kyle", char_class="Druid", level=20)
        zm = g._live_zone_manager()
        org = next(n for n in zm.zones if zone_key(n) == "orgrimmar")
        zm.transition_to_zone(org, via_portal=False)
    g.current_state = GameState.OVERWORLD
    give_mats(g.player, 1, gm)
    import coop.crafting as CC
    real_can = CC.Crafts.can_ask
    CC.Crafts.can_ask = lambda self, who: True
    tv = TradeView(g, {"prof": "alchemy", "recipes": [RECIPE, "alch_elixir_of_strength"], "skill": 75}, "Marco")
    for _ in range(2):
        screen.fill((10, 12, 26))
        tv.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_craft_ask.png")
    asks = getattr(tv.screen, "ask_rects", [])
    check([r for r, _p, _x in asks] == [RECIPE], f"\"Ask Marco\" shows on the recipe you have materials for, only ({[r for r, _p, _x in asks]})")
    if asks:
        rect = asks[0][2]
        row = next(r for rid, r in tv.screen.craft_recipe_rects if rid == RECIPE)
        check(row.contains(rect), "and sits inside its row")
    CC.Crafts.can_ask = real_can

    # the banner under a group invite
    from coop.crafting import get_crafts
    from coop.group import get_groups
    cr = get_crafts()
    EX.get_exchange().ledger.setdefault("craft_in", []).append(
        {"id": "r1", "from": "Marco", "prof": "alchemy", "recipe": RECIPE, "name": "Minor Healing Potion",
         "goods": [], "at": time.time()})
    gr = get_groups()
    gr.asked = ("p9", "Marco")
    ow = g.states[GameState.OVERWORLD]
    screen.fill((10, 12, 26))
    g.render(screen)
    pygame.image.save(screen, "/tmp/shots/coop_craft_banner.png")
    from ui.coop_group import GroupAsk
    gbox = GroupAsk().place(ow.viewport_rect, 0)
    cbox = ow._coop_craft_ask().place(ow.viewport_rect, ow._coop_craft_below())
    check(not gbox.colliderect(cbox) and ow.viewport_rect.contains(cbox),
          f"the crafting banner sits under the group invite, inside the map ({gbox} / {cbox})")
    gr.asked = None
    EX.get_exchange().ledger["craft_in"] = []
    del cr

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
