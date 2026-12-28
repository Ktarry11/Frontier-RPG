"""The Collection: everything this player has learned, for every character (docs/collection_design.md).

Kyle, 18 Nov 2026: "This will need a new system tab that's account-wide", and "We should be able to see our stuff
from character. So anywhere. Not bank. Otherwise it defeats the purpose." So it opens from the overworld's tab column
(and U), wherever you are.

Tabs: Mounts, Forms, Titles, Travel (feathers, hearths and the tomes), Services, Heirlooms, Keepsakes, and Achievements
(world/achievements.py, Kyle 12 Dec 2026: "Achievement can be under collection tab"). There are hundreds
(Kyle: "I'd want 100s to 1000s of fun collection stuff"), so each tab has a filter (all, learned, missing) and a
search you type into. A card for every
collectable: learned ones in their rarity colour with what you can do with them, the rest greyed with their name, so
you can see what's still out there. The buttons do the thing: ride a mount, wear a form, take the second hearth,
call a portable service (once per market day), or take an heirloom copy for this character.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD
from core.game_states import GameState
from ui.screens.base_screen import BaseScreen
from ui.scrollbar import ScrollBar, GUTTER
from ui import backdrops as _bd
from ui import kit

TOP = 192
CARD_W, CARD_H, CARD_GAP = 586, 80, 7
COLS = 2
FILTERS = (("all", "All"), ("learned", "Learned"), ("missing", "Missing"))
LEFT = 42
#: every character shares the rest; the first page is each character's own (Kyle, 24 Dec 2026: "a solo collection tab (so per character)")
from world.collection import TABS as _SHARED  # noqa: E402
TABS = (("storied", "Storied"),) + tuple(_SHARED)
#: the case it's all kept in
CASE = pygame.Rect(6, 122, SCREEN_WIDTH - 12, SCREEN_HEIGHT - 128)
GREY, DIM, GREEN, RED, GOLD = (214, 198, 172), (150, 134, 116), (140, 220, 160), (240, 160, 140), (230, 200, 120)
RARITY = {"legendary": (255, 128, 0), "common": (235, 235, 235), "uncommon": (30, 255, 0), "rare": (80, 160, 255), "epic": (198, 110, 255)}


def _hours(h):
    h = max(0, int(round(h)))
    return f"{h} market hour{'s' if h != 1 else ''}"


#: the class forms a look can dress, as players know them (combat/forms.py)
_FORM_NAME = {"bear": "Bear Form", "dire_bear": "Dire Bear Form", "cat": "Cat Form", "moonkin": "Moonkin Form",
              "tree_of_life": "Tree of Life", "spider": "Spider Form", "beetle": "Beetle Form",
              "cursed": "Bloodmage curse forms"}


class CollectionScreen(BaseScreen):
    def __init__(self, state_manager, icon_ui_helper=None):
        super().__init__(state_manager)
        self.icon_ui_helper = icon_ui_helper or getattr(state_manager, "icon_ui_helper", None)
        self.tab = "mount"
        self.scroll = 0
        self.bar = ScrollBar()
        self.message, self.message_ok = "", True
        self.close_rect = pygame.Rect(SCREEN_WIDTH - 60, 10, 46, 48)
        self._plates = {}
        self.tab_rects = []
        self.filter_rects = []
        self.filter = "all"
        self.search = ""
        self.buttons = []           # (rect, cid, action)
        self.cards = []             # (rect, entry)
        self._pics = {}
        self.cat = "All"            # the Achievements tab's category (world/achievements.CATS)
        self.cat_rects = []
        # what render needs from 2,544 collectables and 1,248 achievements, worked out again only on a click, a key
        # or a reopen: every frame it cost up to ~35 ms (Kyle, 19 Dec 2026: "Ensure no massive lag spikes")
        self._memo, self._memo_at, self._memo_key = {}, 0.0, None

    # ------------------------------------------------------------ helpers
    def _travel(self):
        from world.travel_manager import get_travel_manager
        return get_travel_manager()

    def _clock(self):
        from world.market.market import market_of
        try:
            return market_of(self.state_manager.get_party()).clock
        except Exception:
            return 0.0

    def _in_cave(self):
        try:
            zm = self.state_manager._live_zone_manager()
            return bool(getattr(zm.current_zone, "is_cave", False))
        except Exception:
            return False

    def _say(self, ok, msg):
        self.message, self.message_ok = msg, ok

    # ------------------------------------------------------------ the Storied pages: this character's own (world/storied.py)
    def _bank(self):
        return getattr(self.state_manager.get_party(), "bank", None)

    def _storied_rows(self):
        from world import storied as S
        sm = self.state_manager
        rows = [dict(id="storied:" + r["id"], kind="storied", name=r["name"], blurb=S.everything()[r["id"]]["flavor_text"], rarity=r["item"].rarity,
                     icon_id=r["item"].icon_id, effect={}, item=r["item"], row=r)
                for r in S.page(sm.player, sm.get_party(), self._bank())]
        if self.filter != "all":
            rows = [e for e in rows if e["row"]["have"] == (self.filter == "learned")]
        if self.search:
            rows = [e for e in rows if self.search.lower() in (e["name"] + e["blurb"] + e["row"]["zone"]).lower()]
        return rows

    def _storied_status(self, e):
        from entities.coins import coins
        from world import storied as S
        r, sm = e["row"], self.state_manager
        if r["away"]:
            return f"Chapter {r['chapter']}, from {r['zone']}. {r['away']}", GREY, []
        if not r["have"]:
            return f"Chapter {r['chapter']}, from {r['zone']}. You let it go.", GOLD, [(f"Buy back {coins(r['price'])}", "storied_back")]
        ask = S.next_chapter(sm.player, r["item"])
        here = f"Chapter {r['chapter']} of {1 + len(S.CHAPTERS)}, item level {r['item'].item_level}."
        if ask is None:
            return f"{here} That's all of its story so far.", GREEN, []
        if ask["met"] and ask["have"] >= ask["cost"]:
            return f"{here} The Storykeeper can awaken Chapter {ask['chapter']}.", GOLD, []
        return f"{here} Click to read its chapters.", GREY, []

    def _rows(self):
        from world import collection as C
        if self.tab == "storied":
            return self._storied_rows()
        rows = C.by_tab(self.tab)
        if self.filter == "learned":
            rows = [e for e in rows if C.learned(e["id"])]
        elif self.filter == "missing":
            rows = [e for e in rows if not C.learned(e["id"])]
        if self.search:
            q = self.search.lower()
            rows = [e for e in rows if (q in e["name"].lower() or q in e["blurb"].lower())
                    and not (e["kind"] == "keepsake" and not C.learned(e["id"]))     # an ungiven keepsake stays hidden
                    and not (e.get("secret") and e["kind"] != "achievement" and not C.learned(e["id"]))]
        if self.tab == "achievement":
            # earned first, newest at the top; then the rest, nearest to done first
            from world import achievements as A
            if self.cat != "All":
                rows = [e for e in rows if e["cat"] == self.cat]
            player, party = self.state_manager.player, self.state_manager.get_party()

            def key(e):
                a = A.get(e["ach"])
                if A.done(a["id"]):
                    return (0, -(A.done_at(a["id"]) or 0), e["name"])
                return (1, -min(1.0, A.progress(a, player, party) / max(1, a["need"])), e["name"])
            return sorted(rows, key=key)
        # learned first, then by rarity (the rarest last), then by name
        order = {"common": 0, "uncommon": 1, "rare": 2, "epic": 3}
        return sorted(rows, key=lambda e: (not C.learned(e["id"]), order.get(e["rarity"], 0), e["name"]))

    # ------------------------------------------------------------ what each card can do
    def _status(self, e):
        """(line, colour, [(label, action)]) for one card."""
        from world import collection as C
        cid, kind = e["id"], e["kind"]
        if kind == "storied":
            return self._storied_status(e)
        if kind == "achievement":
            return self._ach_status(e)
        if kind == "keepsake" and e["effect"].get("cutscene"):
            if not C.learned(cid):
                return C.how_to_get(e), DIM, []
            return "Watch it again, wherever you are. It won't move you.", GREEN, [("Watch", "cutscene")]
        if kind == "keepsake":
            if not C.learned(cid):
                return C.how_to_get(e), DIM, []
            # the giver's name, without the line about them (that's on the keepsake itself)
            return f"Given to you by {e['effect']['from'].split(', who')[0]}.", GREEN, []
        if e["effect"].get("raid"):
            # a raid's key (world/raid.py): its final boss drops it, and learning it opens the raid for everyone
            if not C.learned(cid):
                return (f"{e['effect']['from']} drops it in {e['effect']['raid_name']}."
                        if len(e['effect']['from']) + len(e['effect']['raid_name']) < 52
                        else f"{e['effect']['from']} drops it.", DIM, [])
            return f"{e['effect']['raid_name']} is open to all your characters.", GREEN, []
        if not C.learned(cid):
            return C.how_to_get(e), DIM, []
        tm = self._travel()
        if kind in ("mount", "form") and not C.art_ready(cid):
            return "Its art isn't in yet, so you can use it once it lands.", GOLD, []
        if kind == "mount":
            if tm.riding_rank < 1:
                return "Any character can ride it once they've learned to ride.", GREEN, []
            if cid in (tm.active_mount, getattr(tm, "active_sea_mount", None)):
                where = " in the sea" if cid == getattr(tm, "active_sea_mount", None) else ""
                return f"It's the mount R summons{where}.", GREEN, []
            return "It's yours to ride.", GREEN, [("Ride", "ride")]
        if kind == "form" and C.look_of(cid):
            base = C.look_of(cid)
            what = _FORM_NAME.get(base, base.replace("_", " ").title())
            if tm.form_looks.get(base) == cid:
                return f"It's how your {what} looks.", GREEN, [("Plain look", "look_off")]
            return f"A look for {what}.", GREEN, [("Use", "look_on")]
        if kind == "form":
            if tm.active_form == cid:
                return "You're wearing it on the map.", GREEN, [("Take off", "form_off")]
            return "It's yours to wear.", GREEN, [("Wear", "form_on")]
        if kind == "title":
            shown = C.titled_name(self.state_manager.player.name, cid)
            if getattr(tm, "active_title", None) == cid:
                return f"You're {shown}.", GREEN, [("Remove", "title_off")]
            return f"You'd be {shown}.", GREEN, [("Use", "title_on")]
        eff = e["effect"]
        if eff.get("feather"):
            from world.travel_manager import travel_data
            n = sum(1 for v in travel_data()["flight_nodes"].values()
                    if v.get("continent", "kalimdor") == eff["feather"])
            return f"All {n} flight paths there are open.", GREEN, []
        if eff.get("second_hearth"):
            reason = tm.second_hearth_block_reason()
            where = tm.bind2["name"] if tm.bind2 else "nowhere yet (ask any innkeeper)"
            return f"It's bound to {where}." + (f" {reason}" if reason and tm.bind2 else ""), GREEN, \
                ([("Hearth", "hearth2")] if not reason else [])
        if kind == "service":
            ready, left = C.service_ready(tm, cid, self._clock())
            if ready:
                return "It's ready to use.", GREEN, [(C.SERVICE_LABEL.get(eff["service"], "Use"), "service")]
            return f"It's ready again in {_hours(left)}.", GOLD, []
        if kind == "heirloom":
            ok, why = C.can_take_heirloom(cid, self.state_manager.player, self.state_manager.get_party())
            return ("You can take a copy." if ok else why), GREEN, ([("Take a copy", "heirloom")] if ok else [])
        return "It works on every character.", GREEN, []

    def _ach_status(self, e):
        """An achievement's line: what it gives, and how far along you are or when it was earned."""
        from world import achievements as A
        a = A.get(e["ach"])
        gives = []
        if a.get("piece"):
            gives.append(f"{a['piece']['name']} for your town")
        if a.get("title"):
            from world import collection as C
            gives.append("you'd be " + C.titled_name(self.state_manager.player.name, None).strip() +
                         (" " if a["title"].startswith("the ") else ", ") + a["title"])
        m = A.mount_of(a["id"])
        if m is not None:
            gives.append(f"the {m['effect']['mount_name']}")
        reward = (" Reward: " + " and ".join(gives) + ".") if gives else ""
        if A.done(a["id"]):
            import time as _t
            when = A.done_at(a["id"])
            day = _t.strftime("%d %b %Y", _t.localtime(when)) if when else ""
            return f"Earned{(' on ' + day) if day else ''}.{reward}", GREEN, []
        if e.get("secret"):
            return "Not found yet.", DIM, []
        have = min(a["need"], A.progress(a, self.state_manager.player, self.state_manager.get_party()))
        return f"{have} of {a['need']}.{reward}", GOLD if have else DIM, []

    def _do(self, cid, action):
        from world import collection as C
        if action.startswith("storied_"):
            from world import storied as S
            sm, sid = self.state_manager, cid.split(":", 1)[1]
            if action == "storied_back":
                item, words = S.buy_back(sm.player, sm.get_party(), sid, self._bank())
                return self._say(item is not None, words)
        e = C.get_entry(cid)
        tm = self._travel()
        sm = self.state_manager
        if action == "cutscene":
            return sm.transition_to(GameState.CUTSCENE, current_cutscene=e["effect"]["cutscene"], cutscene_replay=True)
        if action == "ride":
            ok, msg = tm.choose_mount(cid, self._in_cave())
            return self._say(True, msg)
        if action == "form_on":
            tm.active_form = cid
            tm.mounted = False
            return self._say(True, f"You're walking as a {e['effect'].get('form_name', e['name'])}. "
                                   f"Only the map sees it.")
        if action == "look_on":
            base = C.look_of(cid)
            tm.form_looks[base] = cid
            what = _FORM_NAME.get(base, base.replace("_", " ").title())
            return self._say(True, f"Your {what} looks like a {e['effect'].get('form_name', e['name'])} now.")
        if action == "look_off":
            tm.form_looks.pop(C.look_of(cid), None)
            return self._say(True, "Back to the plain look.")
        if action == "form_off":
            tm.active_form = None
            return self._say(True, "You're yourself again.")
        if action == "title_on":
            tm.active_title = cid
            return self._say(True, f"You're {C.titled_name(sm.player.name, cid)} now, on every screen with your name.")
        if action == "title_off":
            tm.active_title = None
            return self._say(True, "Just your name again.")
        if action == "hearth2":
            ow = sm.states.get(GameState.OVERWORLD)
            if ow is None or not hasattr(ow, "use_second_hearth"):
                return self._say(False, "You can't do that from here.")
            ok, msg = ow.use_second_hearth()
            if ok:
                return sm.transition_to(GameState.OVERWORLD)
            return self._say(False, msg)
        if action == "heirloom":
            player, party = sm.player, sm.get_party()
            ok, why = C.can_take_heirloom(cid, player, party)
            if not ok:
                return self._say(False, why)
            if len(player.inventory) >= player.inventory_capacity:
                return self._say(False, "Your bags are full.")
            item = C.make_heirloom(cid, player)
            if item is None:
                return self._say(False, f"A {player.char_class} can't use that.")
            player.inventory.append(item)
            return self._say(True, f"{item.name} is in your bags, made for a level {player.level} {player.char_class}.")
        if action == "service":
            ready, left = C.service_ready(tm, cid, self._clock())
            if not ready:
                return self._say(False, f"Ready again in {_hours(left)}.")
            return self._open_service(cid, e["effect"]["service"])

    def _open_service(self, cid, service):
        from world import collection as C
        sm = self.state_manager
        tm = self._travel()
        player = sm.player
        if service == "bank":
            sm.transition_to(GameState.BANK, current_banker=None)
        elif service == "peddler":
            sm.transition_to(GameState.VENDOR, current_vendor=C.peddler_vendor())
        elif service == "reagents":
            sm.transition_to(GameState.VENDOR, current_vendor=C.reagent_vendor())
        elif service == "mail":
            sm.transition_to(GameState.MAIL)
        elif service == "class_trainer":
            screen = sm.states.get(GameState.TRAVEL)
            screen.open_service("train_class", C.PortableTrainer("Book of the Wandering Master",
                                                                  portable_class=player.char_class))
            sm.transition_to(GameState.TRAVEL)
        elif service == "profession_trainer":
            # Kyle, 18 Nov 2026: "train professions or learn them. Basically a mobile class trainer or every
            # profession trainer": every profession, the ones you know first, so you can learn a new one too
            profs = sorted(C.all_professions(), key=lambda p: not player.knows_profession(p))
            screen = sm.states.get(GameState.TRAVEL)
            screen.open_service("train_prof", C.PortableTrainer("Book of Professions", portable_professions=profs))
            sm.transition_to(GameState.TRAVEL)
        else:
            return self._say(False, "That doesn't do anything yet.")
        C.mark_service_used(tm, cid, self._clock())

    # ------------------------------------------------------------ input
    def handle_event(self, event):
        if getattr(self, "book", None) is not None:               # a Storied thing's chapters, open over the page (ui/story_book.py)
            if self.book.handle_event(event) == "close":
                self.book, self._memo_key = None, None
            return
        if event.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN, pygame.MOUSEWHEEL):
            self._memo_key = None
        new = self.bar.handle_event(event, self.scroll)
        if new is not None:
            self.scroll = new
            return
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                if self.search:
                    self.search, self.scroll = "", 0
                else:
                    self.state_manager.transition_to(GameState.OVERWORLD)
                return
            if event.key == pygame.K_BACKSPACE:
                self.search, self.scroll = self.search[:-1], 0
                return
            ch = getattr(event, "unicode", "") or ""
            if ch and (ch.isalnum() or ch in " '-") and len(self.search) < 24:
                self.search, self.scroll = self.search + ch, 0
                return
            if event.key == pygame.K_u and not self.search:
                self.state_manager.transition_to(GameState.OVERWORLD)
            return
        if event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll - event.y)
            return
        if event.type != pygame.MOUSEBUTTONDOWN or getattr(event, "button", 1) != 1:
            return
        if self.close_rect.collidepoint(event.pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return
        for rect, tab in self.tab_rects:
            if rect.collidepoint(event.pos):
                self.tab, self.scroll, self.message = tab, 0, ""
                return
        for rect, key in self.filter_rects:
            if rect.collidepoint(event.pos):
                self.filter, self.scroll = key, 0
                return
        for rect, cat in self.cat_rects:
            if rect.collidepoint(event.pos):
                self.cat, self.scroll = cat, 0
                return
        for rect, cid, action in self.buttons:
            if rect.collidepoint(event.pos):
                self._do(cid, action)
                return
        for rect, e in self.cards:
            if e["kind"] == "storied" and rect.collidepoint(event.pos):
                from ui.story_book import StoryBook
                self.book = StoryBook(self.renderer, self.state_manager, pick=e["row"]["id"])
                return

    # ------------------------------------------------------------ drawing
    def _icon(self, e, size):
        """A form shows its creature, a mount its own side view; everything else its bag icon."""
        from world import collection as C
        hush = e.get("secret") and e["kind"] != "achievement" and not C.learned(e["id"])
        key = (e["id"], size, hush)
        if key in self._pics:
            return self._pics[key]
        pic = None
        try:
            if e["kind"] == "achievement":
                # an achievement shows what it gives: its set piece, else a trophy from the town's art
                from world import achievements as A
                a = A.get(e["ach"])
                path = "assets/props/interiors/ip_chest_small.png" if e.get("secret") else A.art_of(a)
                src = pygame.image.load(path).convert_alpha()
            elif hush:
                src = None                     # a hidden place's look shows nothing until it's yours
            elif e["kind"] == "form" and e["effect"].get("sprite"):
                src = pygame.image.load(e["effect"]["sprite"]).convert_alpha()
            elif e["kind"] == "mount":
                from ui.sprite_loader import _mount_sheet
                src = _mount_sheet(e["effect"]["mount_id"], "right")
            else:
                src = None
            if src is not None:
                w, h = src.get_size()
                k = size / max(w, h)
                pic = pygame.transform.smoothscale(src, (max(1, int(w * k)), max(1, int(h * k))))
        except Exception:
            pic = None
        if pic is None:
            pic = self._bag_icon(e, size)
        self._pics[key] = pic
        return pic

    def _bag_icon(self, e, size):
        if not self.icon_ui_helper:
            return None
        try:
            return self.icon_ui_helper.get_item_icon_surface({"name": e["name"], "icon_id": e["icon_id"]},
                                                             size=size)
        except Exception:
            return None

    def _summary(self):
        """(rows, {tab: (learned, total)}, have, everything, score): cached for a second, or until a click or key."""
        import time as _t
        from world import collection as C
        key = (self.tab, self.filter, self.search, self.cat)
        now = _t.monotonic()
        # nothing in here moves while the screen is open except through a click or a key, which clear the key; a
        # gap in rendering means the screen was shut and opened again, so that rebuilds it too
        reopened = now - getattr(self, "_last_render", 0.0) > 0.5
        self._last_render = now
        if key != self._memo_key or reopened:
            counts = {}
            for tab, _label in C.TABS:
                rows = C.by_tab(tab)
                counts[tab] = (sum(1 for e in rows if C.learned(e["id"])), len(rows))
            from world import storied as S
            counts["storied"] = (len(S.found(self.state_manager.player)), S.how_many(self.state_manager.player))
            everything = C.entries()
            score = None
            if self.tab == "achievement":
                from world import achievements as A
                score = A.score()
            self._memo = {"rows": self._rows(), "counts": counts, "everything": len(everything),
                          "have": sum(1 for e in everything if C.learned(e["id"])), "score": score}
            self._memo_key, self._memo_at = key, now
        return self._memo

    def render(self, screen):
        from world import collection as C
        _bd.fill(screen, "menu_archive", (10, 10, 16))
        memo = self._summary()
        have, n_all = memo["have"], memo["everything"]
        kit.panel(screen, CASE, "case")
        r = kit.heading(self.renderer, screen, "Collection", (22, 18))
        if self.tab == "achievement":
            from world import achievements as A
            got, of = memo["score"] or A.score()
            said, ink = f"Shared by every character on this install.  Achievement score: {got:,} of {of:,}.", kit.GILT
        elif self.tab == "storied":
            from world import storied as S
            sm = self.state_manager
            zm = sm._live_zone_manager() if hasattr(sm, "_live_zone_manager") else None
            here = getattr(getattr(zm, "current_zone", None), "name", None)
            a, b = S.counts(sm.player).get(here, (0, 0))
            said, ink = (f"{sm.player.name}'s own. Things with a story, found lying in the world. " + (f"{here}: {a} of {b} found." if b else "")), kit.GILT
        else:
            said, ink = f"Shared by every character on this install.  {have} of {n_all} learned.", kit.CREAM_DIM
        self.renderer.draw_text(screen, said, (r.right + 24, 29), color=ink)
        mouse, font = pygame.mouse.get_pos(), self.renderer.bold(13)
        self.filter_rects = []
        fx = LEFT
        for key, label in (FILTERS if self.tab != "storied" else (("all", "All"), ("learned", "With you"), ("missing", "Let go"))):
            r = pygame.Rect(fx, 152, 92, 28)
            on = key == self.filter
            kit.button(screen, r, "lea_on" if on else "lea_hot" if r.collidepoint(mouse) else "lea")
            self.renderer.draw_text_shadow(screen, label, (r.centerx, r.centery - 1), font, color=(255, 246, 220) if on else kit.CREAM, center=True)
            self.filter_rects.append((r, key))
            fx += 98
        box = pygame.Rect(fx + 12, 152, 360, 28)
        pygame.draw.rect(screen, (22, 13, 12), box, border_radius=4)
        pygame.draw.rect(screen, (150, 112, 62), box, 1, border_radius=4)
        self.renderer.draw_text(screen, (self.search + "_") if self.search else "Type to search...",
                                (box.x + 10, box.y + 4), color=COLOR_WHITE if self.search else kit.CREAM_DIM)
        if not kit.seal(screen, self.close_rect):
            self.renderer.draw_button(screen, self.close_rect, "X")

        self.tab_rects = []
        x = 20
        tab_w = (SCREEN_WIDTH - 40) // len(TABS) - 4
        for tab, label in TABS:
            n, total = memo["counts"][tab]
            on = tab == self.tab
            rect = pygame.Rect(x, 74, tab_w, 56)
            kit.tab(screen, rect, "leather", on)
            text = f"{label} {n}/{total}"
            if font.size(text)[0] > tab_w - 20:
                text = f"{label} {n}"       # "Achievements 274/1248" ran past its tab; the header has the score
            f = next((q for q in (font, self.renderer.bold(12), self.renderer.bold(11)) if q.size(text)[0] <= tab_w - 26), self.renderer.bold(10))
            # below the arch and between the stitches, not across them (Kyle, 27 Dec 2026: "these should be dropped a bit")
            self.renderer.draw_text_shadow(screen, text, (rect.centerx, rect.y + 34), f,
                                           color=(255, 244, 214) if on or rect.collidepoint(mouse) else kit.CREAM_DIM, center=True)
            self.tab_rects.append((rect, tab))
            x += tab_w + 4

        top = TOP
        self.cat_rects = []
        if self.tab == "achievement":
            # the categories, a row of small buttons under the tabs
            from world import achievements as A
            # two rows when they don't fit on one, so no category runs off the screen
            cx, cy = LEFT, TOP - 2
            for cat in ["All"] + A.CATS:
                w = self.renderer.bold(12).size(cat)[0] + 22
                if cx + w > SCREEN_WIDTH - LEFT:
                    cx, cy = LEFT, cy + 28
                r = pygame.Rect(cx, cy, w, 26)
                kit.button(screen, r, "lea_on" if cat == self.cat else "lea_hot" if r.collidepoint(mouse) else "lea")
                self.renderer.draw_text_shadow(screen, cat, (r.centerx, r.centery - 1), self.renderer.bold(12),
                                               color=(255, 246, 220) if cat == self.cat else kit.CREAM, center=True)
                self.cat_rects.append((r, cat))
                cx += w + 3
            top = cy + 31
        rows = memo["rows"]
        per_page = ((SCREEN_HEIGHT - 44 - top) // (CARD_H + CARD_GAP)) * COLS
        lines = (len(rows) + COLS - 1) // COLS
        visible_lines = per_page // COLS
        self.scroll = max(0, min(self.scroll, max(0, lines - visible_lines)))
        self.bar.draw(screen, ScrollBar.track_for(pygame.Rect(LEFT, top, COLS * (CARD_W + CARD_GAP),
                                                               visible_lines * (CARD_H + CARD_GAP) - CARD_GAP)),
                      self.scroll, max(0, lines - visible_lines), visible_lines)
        self.buttons, self.cards = [], []
        start = self.scroll * COLS
        for k, e in enumerate(rows[start:start + per_page]):
            c, r = k % COLS, k // COLS
            rect = pygame.Rect(LEFT + c * (CARD_W + CARD_GAP), top + r * (CARD_H + CARD_GAP), CARD_W - GUTTER // 2,
                               CARD_H)
            self._card(screen, rect, e)
        if self.tab == "storied" and not rows:
            for i, text in enumerate(("Nothing here yet. Some things in the world are lying where somebody left them, and now and then one catches the light.",
                                      "Whatever you find is written down on this page. If you sell it or lose it, you can buy it back here for what it sold for.")):
                self.renderer.draw_text(screen, text, (SCREEN_WIDTH // 2, top + 110 + 30 * i), color=GREY, center=True)
        if getattr(self, "book", None) is not None:
            self.book.render(screen)
            return
        self._hover_text(screen)

        if self.message:
            for i, line in enumerate(self.renderer.wrap_text(self.message, SCREEN_WIDTH - 60)[:1]):
                self.renderer.draw_text(screen, line, (LEFT + 20, 52 + i * 20),
                                        color=GREEN if self.message_ok else RED)

    def _hover_text(self, screen):
        """The whole description of the card under the mouse, wrapped, when the card had to cut it short. Kyle, 21 Nov
        2026: "for keepsakes we cant read more as they get cut off" (Omar's Red Pen ran out at "the one he mark..")."""
        from world import collection as C
        pos = pygame.mouse.get_pos()
        for rect, e in self.cards:
            if not rect.collidepoint(pos):
                continue
            if e["kind"] == "storied":
                inv = self.state_manager.states.get(GameState.INVENTORY)
                if inv is not None and not any(b.collidepoint(pos) for b, _c, _a in self.buttons):          # the whole card
                    inv._draw_item_tooltip(screen, e["item"], pos)
                return
            if e["kind"] == "keepsake" and not C.learned(e["id"]):
                return
            text = e.get("blurb") or ""
            if self.renderer._get_font(font_size=14).size(text)[0] <= rect.width - 120:
                return
            w = 420
            lines = self.renderer.wrap_text(text, w - 20, font_size=15)
            h = 16 + 20 * len(lines)
            x = min(pos[0] + 14, SCREEN_WIDTH - w - 8)
            y = min(pos[1] + 14, SCREEN_HEIGHT - h - 8)
            box = pygame.Rect(x, y, w, h)
            self.renderer.draw_rect(screen, box, (24, 24, 32))
            self.renderer.draw_rect(screen, box, RARITY.get(e["rarity"], COLOR_WHITE), fill=False)
            for i, ln in enumerate(lines):
                self.renderer.draw_text(screen, ln, (x + 10, y + 8 + 20 * i), font_size=15, color=COLOR_WHITE)
            return

    def _card(self, screen, rect, e):
        from world import collection as C
        known = e["kind"] == "storied" or C.learned(e["id"])
        line, colour, actions = self._status(e)
        plate = self._plates.get((rect.size, known))
        if plate is None:
            plate = self._plates[(rect.size, known)] = pygame.Surface(rect.size, pygame.SRCALPHA)
            pygame.draw.rect(plate, (16, 21, 40, 220) if known else (8, 10, 20, 170), plate.get_rect(), border_radius=6)
            pygame.draw.rect(plate, (172, 138, 76, 255) if known else (84, 76, 60, 150), plate.get_rect(), 1, border_radius=6)
        screen.blit(plate, rect.topleft)
        if known:
            pygame.draw.rect(screen, RARITY.get(e["rarity"], COLOR_WHITE), rect.inflate(-6, -6), 1, border_radius=4)
        icon = self._icon(e, 64)
        tx = rect.x + 12
        if icon is not None:
            if not known:
                icon = icon.copy()
                icon.fill((120, 112, 108, 255), special_flags=pygame.BLEND_RGBA_MULT)
            screen.blit(icon, (rect.x + 12 + (64 - icon.get_width()) // 2, rect.y + (rect.height - icon.get_height()) // 2))
            tx = rect.x + 88
        bw = 0
        for label, action in reversed(actions):
            w = max(110, self.renderer._get_font(font_size=16).size(label)[0] + 24)
            b = pygame.Rect(rect.right - 12 - w - bw, rect.y + (rect.height - 36) // 2, w, 36)
            self.renderer.draw_button(screen, b, label, color=(60, 100, 70))
            self.buttons.append((b, e["id"], action))
            bw += w + 8
        width = rect.right - tx - 16 - bw
        name, blurb = e["name"], e["blurb"]
        if e["kind"] == "keepsake" and not known:
            name, blurb = f"A keepsake from {e['effect']['from']}", "You'll find out what it is when it's yours."
        elif e.get("secret") and e["kind"] != "achievement" and not known:
            name, blurb = "???", "A look from somewhere hidden. Nobody sells it."
        self.renderer.draw_text(screen, self.renderer.truncate(name, width), (tx, rect.y + 6),
                                color=RARITY.get(e["rarity"], COLOR_WHITE) if known else DIM)
        self.renderer.draw_text(screen, self.renderer.truncate(blurb, width, font_size=14), (tx, rect.y + 31),
                                font_size=14, color=GREY if known else DIM)
        self.renderer.draw_text(screen, self.renderer.truncate(line, width, font_size=14), (tx, rect.y + 53),
                                font_size=14, color=colour)
        if e["kind"] == "achievement":
            # its points, top right (Kyle: "Slap an achievement score on each achievement")
            from world import achievements as A
            pts = str(A.points(A.get(e["ach"])))
            w = self.renderer._get_font(font_size=16).size(pts)[0] + 16
            badge = pygame.Rect(rect.right - w - 10, rect.y + 8, w, 24)
            self.renderer.draw_rect(screen, badge, (60, 48, 22) if known else (30, 30, 36))
            self.renderer.draw_rect(screen, badge, GOLD if known else (70, 70, 80), fill=False)
            self.renderer.draw_text(screen, pts, (badge.x + 8, badge.y + 3), font_size=16, color=GOLD if known else DIM)
        self.cards.append((rect, e))
