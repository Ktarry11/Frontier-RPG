"""Co-op chat links (coop/links.py, ui/coop_links.py, the chat box in ui/coop_overlay.py).

Real sockets on localhost. Checks: gear, recipe and profession links arrive whole and in order; what arrives is
checked (unknown kinds, unknown recipes, junk gear, too many links, a profession's list cut to real recipes in that
profession); a link never puts anything in anyone's bags; a link whose "[name]" was deleted isn't sent; backspace
takes a whole link; the picker's three tabs each give a link; clicking a link in a line opens its card; the cards
say what a recipe makes and its materials, and mark recipes you know too. Nothing is written to data/saves.

Run: python tools/qa_coop_links.py
"""
import os
import sys
import tempfile
import time
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame  # noqa: E402

FAILS = []


def check(ok, what):
    print(("ok   " if ok else "FAIL ") + what)
    if not ok:
        FAILS.append(what)


def pump(sessions, secs=0.6):
    end = time.monotonic() + secs
    while time.monotonic() < end:
        for s in sessions:
            s.tick(1 / 30, {"name": s._name, "level": 20, "cls": "Mage", "race": "human", "gender": "male",
                            "variant": 1, "zone": "Orgrimmar", "x": 50, "y": 40, "f": "down", "busy": None})
        time.sleep(0.01)


def main():
    pygame.init()
    screen = pygame.display.set_mode((1280, 720))
    import coop.friends as FR
    FR.PATH = Path(tempfile.mkdtemp()) / "f.json"
    import coop.session as CS
    from coop import links as L
    from entities.character import Character
    from entities.loot_generator import LootGenerator
    from world.recipe_manager import _load_all_recipes

    A = _load_all_recipes()
    bs = sorted(k for k, (p, _d) in A.items() if p == "blacksmithing")
    tl = sorted(k for k, (p, _d) in A.items() if p == "tailoring")
    kyle = Character(name="Kyle", char_class="Warrior", level=30)
    kyle.known_recipes = set(bs[:30] + tl[:5])
    kyle.profession_skills.update({"blacksmithing": 150, "tailoring": 40})
    lg = LootGenerator()
    axe = lg.generate_item_for_class("Warrior", 30, slot="main_hand")
    kyle.inventory.append(axe)

    # --- making and splitting
    g, r, p = L.gear_link(axe), L.recipe_link(bs[3]), L.prof_link(kyle, "blacksmithing")
    check(g["label"] == axe.name and g["good"]["kind"], "a gear link carries the item and its name")
    check(r and r["label"] == A[bs[3]][1].get("name"), "a recipe link is named for what it makes")
    check(p["recipes"] == sorted(bs[:30]) and p["skill"] == 150, "a profession link lists only that trade's recipes")
    check(L.recipe_link("no_such_recipe") is None, "no link for a recipe that doesn't exist")
    sp = L.spans(f"look [{g['label']}] and [{r['label']}]!", [g, r])
    check([x for x, _l in sp] == ["look ", f"[{g['label']}]", " and ", f"[{r['label']}]", "!"] and sp[1][1] is g,
          "a line splits into text and links")

    # --- checking what arrives
    bad = [{"k": "spell", "label": "x"}, {"k": "recipe", "id": "nope"},
           {"k": "gear", "good": {"kind": "gear", "data": "junk"}}, "junk"]
    check(L.clean(bad) == [], "unknown kinds, unknown recipes and junk gear are dropped")
    check(len(L.clean([r, r, r, r, r])) == L.MAX_LINKS, f"at most {L.MAX_LINKS} links a line")
    pc = L.clean([{"k": "prof", "prof": "blacksmithing", "skill": 99, "recipes": bs[:5] + tl[:3] + ["fake"]}])
    check(pc and pc[0]["recipes"] == bs[:5], "a profession's list keeps only real recipes in that profession")
    check(L.clean([dict(g, label="Something Else Entirely")])[0]["label"] == axe.name,
          "a gear link's name comes from the item, not from what the sender wrote")

    # --- over the wire
    host = CS.get_session()
    host._name = "Kyle"
    check(host.host(port=47431, bind="127.0.0.1") is None, "host starts")
    marco = CS.Session()
    marco._name = "Marco"
    marco.join("127.0.0.1:47431")
    pump([host, marco], 1.2)
    bags_before = len(kyle.inventory)
    check(host.say(f"want [{g['label']}]? I make [{r['label']}], all of it: [{p['label']}]", [g, r, p]),
          "a line with three links goes")
    check(host.say("hello"), "a plain line still goes")
    pump([host, marco], 0.8)
    got = [ln for ln in marco.chat if ln[3] == "say"]
    check(len(got) == 2 and [ln["k"] for ln in got[0].links] == ["gear", "recipe", "prof"],
          "the friend gets all three links, in order")
    check(got[0].links[0]["good"]["data"].get("name") == axe.name, "the gear arrives whole")
    check(not got[1].links, "a plain line has no links")
    w, n, t, k = got[0]
    check(n == "Kyle" and k == "say", "a linked line still reads as an ordinary 4-part line")
    check(len(kyle.inventory) == bags_before, "linking an item never takes it from your bags")
    host.say("lost one", [g])
    pump([host, marco], 0.5)
    check(not [ln for ln in marco.chat if ln[2] == "lost one"][0].links,
          "a link whose [name] isn't in the text isn't sent")

    # --- the chat box
    from ui import coop_overlay as O
    from ui.renderer import Renderer
    rend = Renderer()

    class _SM:
        player = kyle
        icon_ui_helper = None

    box = O.ChatBox()
    box.sm = _SM()
    vp = pygame.Rect(20, 20, 800, 600)
    box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=0, unicode="\r", scancode=0))
    box.handle_event(pygame.event.Event(pygame.TEXTINPUT, text="look"))
    box.draw(screen, rend, vp)
    check(box.link_btn is not None, "the open chat line has a Link button")
    box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=box.link_btn.center))
    check(box.picker is not None, "Link opens the picker")
    box.draw_overlays(screen, rend)
    gear_hit = next((h for h in box.picker.hits if h[1] == "gear"), None)
    check(gear_hit is not None, "the picker shows your gear")
    box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=gear_hit[0].center))
    check(box.picker is None and box.text == f"look [{axe.name}] " and len(box.links) == 1,
          "picking gear puts its [name] in the line")
    for tab, action in (("recipes", None), ("prof", "prof")):
        box.draw(screen, rend, vp)
        box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=box.link_btn.center))
        box.draw_overlays(screen, rend)
        tab_rect = next(h[0] for h in box.picker.hits if h[1] == "tab" and h[2] == tab)
        box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=tab_rect.center))
        box.draw_overlays(screen, rend)
        if action:
            target = next(h[0] for h in box.picker.hits if h[1] == action)
        else:
            target = box.picker.recipes.rects[0][0]
        box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=target.center))
    check([ln["k"] for ln in box.links] == ["gear", "recipe", "prof"], "the Recipes and Professions tabs give links")
    box.draw(screen, rend, vp)
    box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=box.link_btn.center))
    box.draw_overlays(screen, rend)
    box.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1,
                                        pos=next(h[0] for h in box.picker.hits if h[1] == "gear").center))
    check(len(box.links) == 3 and box.note, "a fourth link is refused with a note")
    before = box.text
    box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_BACKSPACE, mod=0, unicode="", scancode=0))
    check(len(box.links) == 2 and "[Blacksmithing]" in before and "[Blacksmithing]" not in box.text,
          "backspace takes the whole last link")
    box.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_RETURN, mod=0, unicode="\r", scancode=0))
    pump([host, marco], 0.6)
    last = [ln for ln in marco.chat if ln[3] == "say"][-1]
    check([ln["k"] for ln in last.links] == ["gear", "recipe"], "Enter sends the line with its links")

    # --- clicking a link in a line, and the cards
    mbox = O.ChatBox()

    class _MSM:
        player = Character(name="Marco", char_class="Shaman", level=31)
        icon_ui_helper = None
        states = {}

        def get_party(self):
            return None

    _MSM.player.known_recipes = {bs[0], min(bs[:30], key=lambda r: A[r][1].get("skill_required", 0))}          # the one that the screen opens on
    mbox.sm = _MSM()
    O_session = CS._SESSION
    CS._SESSION = marco                                   # draw Marco's chat as Marco's game would
    try:
        mbox.draw(screen, rend, vp)
        hits = [(h[1]["k"], h[2]) for h in O.LINK_HITS]
        check(("gear", "Kyle") in hits and ("prof", "Kyle") in hits, "links in lines can be clicked")
        prof_rect = next(h[0] for h in O.LINK_HITS if h[1]["k"] == "prof")
        mbox.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=prof_rect.center))
        card = mbox.card
        check(card is not None and card.view is not None and type(card.view.screen).__name__ == "ProfessionsScreen"
              and card.view.screen.view_only, "a profession link opens the game's own Professions screen, look only")
        drawn = []
        orig = card.view.screen.renderer.draw_text

        def spy(scr, text, *a, **k):
            drawn.append(str(text))
            return orig(scr, text, *a, **k)
        card.view.screen.renderer.draw_text = spy
        from ui import kit                                    # the title and the pills have drawing of their own now
        pills, head = card.view.screen._pill, kit.heading
        card.view.screen._pill = lambda scr, r, t, *a, **k: (drawn.append(str(t)), pills(scr, r, t, *a, **k))[1]
        kit.heading = lambda rr, scr, t, *a, **k: (drawn.append(str(t)), head(rr, scr, t, *a, **k))[1]
        mbox.draw_overlays(screen, rend)
        card.view.screen.renderer.draw_text, card.view.screen._pill, kit.heading = orig, pills, head
        pygame.image.save(screen, "/tmp/shots/view_trade.png")
        ps = card.view.screen
        check(ps.active_tab == "blacksmithing" and "KYLE'S BLACKSMITHING" in [d.upper() for d in drawn],
              "on Kyle's Blacksmithing")
        shown = [rid for rid, _r in ps.craft_recipe_rects]
        check(shown and set(shown) <= set(bs[:30]), f"showing his recipes ({len(shown)} on screen)")
        check("You know it" in drawn, "a recipe Marco knows too says so")
        check(not any("Click to craft" in t or "trainer" in t for t in drawn), "no crafting or trainer notes")
        mats = [(m.material_id, m.quantity) for m in _MSM.player.materials]
        known = set(_MSM.player.known_recipes)
        for _rid, rect in list(ps.craft_recipe_rects):
            mbox.handle_event(pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=1, pos=rect.center))
        check(mbox.card is card and [(m.material_id, m.quantity) for m in _MSM.player.materials] == mats and
              set(_MSM.player.known_recipes) == known, "clicking a recipe crafts nothing and learns nothing")
        mbox.handle_event(pygame.event.Event(pygame.KEYDOWN, key=pygame.K_ESCAPE, mod=0, unicode="", scancode=0))
        check(mbox.card is None, "Esc closes it")
    finally:
        CS._SESSION = O_session
    card = L.recipe_card(bs[0], _MSM.player, "Kyle")
    texts = [t for t, _c in card]
    check(any(t.startswith("Makes: ") for t in texts) and "Materials:" in texts, "a recipe card shows output and mats")
    check("Kyle can make this." in texts and "You can make this too." in texts, "the card says who can make it")
    check(L.card_lines(g, kyle)[0][0] == axe.name, "a gear card leads with the item's name")
    host.stop(quiet=True)
    marco.stop(quiet=True)

    print()
    print("FAILED: " + "; ".join(FAILS) if FAILS else "QA OK")
    return 1 if FAILS else 0


if __name__ == "__main__":
    sys.exit(main())
