"""Your town at a glance, opened from build mode (the Town button, or T).

What it shows: the town's name (click Rename to change it), its rank and how far it is to the next, what its working
buildings make and what its settlers pay each market day, and every settler with their home, their job and where they
are right now (or how long until they're back from an errand).

It also holds RE-FOUNDING (design 2, Kyle: "You can re-found the town in another biome at any time for a big Charted
Fragments cost. Everything moves over as it is."): pick a biome you've opened, pay REFOUND_COST Charted Fragments,
and the town's ground, trees, rocks and debris become that biome's. Every building, settler and errand stays exactly
where it is.
"""
import pygame

from config import SCREEN_WIDTH, SCREEN_HEIGHT

REFOUND_COST = 200
NAME_MAX = 28


def item_name(rec):
    from world.town.catalog import get
    return (get(rec["item"]) or {}).get("name", rec["item"])


class TownOverview:
    def __init__(self, renderer, state, wallet, on_refound):
        self.renderer = renderer
        self.state = state
        self.wallet = wallet
        self.on_refound = on_refound          # called after the biome changes, to rebuild the map
        self.renaming = False
        self.draft = ""
        self.picker = None
        self.note = ""
        self.rects = {}
        self.scroll = 0

    # ------------------------------------------------------------------ input
    def handle_event(self, event):
        """None while open, "close" to close."""
        if self.picker is not None:
            got = self.picker.handle_event(event)
            if got == "cancel":
                self.picker = None
            elif got:
                self._refound(got)
                self.picker = None
            return None
        if event.type == pygame.KEYDOWN:
            if self.renaming:
                if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):
                    name = " ".join(self.draft.split())
                    if name:
                        self.state.name = name
                        self.note = f"Your town is now called {name}."
                    self.renaming = False
                elif event.key == pygame.K_ESCAPE:
                    self.renaming = False
                elif event.key == pygame.K_BACKSPACE:
                    self.draft = self.draft[:-1]
                elif event.unicode and event.unicode.isprintable() and len(self.draft) < NAME_MAX:
                    self.draft += event.unicode
                return None
            if event.key in (pygame.K_ESCAPE, pygame.K_t):
                return "close"
        elif event.type == pygame.MOUSEWHEEL:
            self.scroll = max(0, self.scroll - event.y)
        elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            pos = event.pos
            if self.rects.get("close") and self.rects["close"].collidepoint(pos):
                return "close"
            if self.rects.get("rename") and self.rects["rename"].collidepoint(pos):
                self.renaming, self.draft = True, self.state.name
            elif self.rects.get("road_up") and self.rects["road_up"].collidepoint(pos):
                from world.town import roads as Rd
                ups = Rd.upgrades(self.state)
                if ups:
                    a, b, change, _c = ups[0]
                    why = Rd.apply(self.state, change, self.wallet)
                    self.note = (f"Every {Rd.SURFACES[a][0].lower()} road is now {Rd.SURFACES[b][0].lower()}."
                                 if why is None else f"Can't pave them yet: {why}.")
                    if why is None:
                        from world import town as _T
                        from world.market.market import _LIVE
                        _T.install(_LIVE.get("zone_manager"))
            elif self.rects.get("house_up") and self.rects["house_up"].collidepoint(pos):
                from world.town import house as Hs
                ok, self.note = Hs.upgrade(Hs.house(self.state), self.wallet, state=self.state)
                if ok:
                    from world import town as _T
                    from world.market.market import _LIVE
                    _T.install(_LIVE.get("zone_manager"))
            elif self.rects.get("refound") and self.rects["refound"].collidepoint(pos):
                if self.wallet.count("charted_fragment") < REFOUND_COST:
                    self.note = f"Moving the town to another land costs {REFOUND_COST} Charted Fragments."
                else:
                    from ui.town_founding import BiomePicker
                    from world.town.rank import rank
                    from world.unmapped.run import records as _um
                    self.picker = BiomePicker(self.renderer, best_depth_60=int(_um(self.state)["best"].get("60", 0)),
                                              town_rank=rank(self.state),
                                              exclude=self.state.biome)
        return None

    def _refound(self, biome_id):
        from world.town import biomes as B
        if biome_id == self.state.biome:
            return
        if not self.wallet.pay(fragments=REFOUND_COST):
            self.note = f"Moving the town to another land costs {REFOUND_COST} Charted Fragments."
            return
        self.state.biome = biome_id
        self.note = f"Your town now stands in {B.BIOMES[biome_id]['name']}. Everything came with it."
        self.on_refound()

    # ------------------------------------------------------------------ drawing
    # The whole screen, over its own painting (ui/backdrops "menu_town", the desk until Kyle's town art comes): the
    # town's name and rank across the top; on the left your house (its picture, its rooms and the way up) and what the
    # town makes each market day with its latest news; on the right every settler with their portrait; the land's
    # buttons along the bottom.
    def render(self, screen):
        if self.picker is not None:
            self.picker.render(screen)
            return
        from ui import backdrops as _bd
        _bd.fill(screen, "menu_town", (12, 12, 18))
        r = self.renderer
        self.rects = {}
        W, H = SCREEN_WIDTH, SCREEN_HEIGHT
        from world.town import biomes as B, rank as R
        x, y = 36, 22

        # --- the name, rank and land
        if self.renaming:
            box = pygame.Rect(x, y, 420, 40)
            pygame.draw.rect(screen, (30, 30, 40), box)
            pygame.draw.rect(screen, (220, 200, 130), box, 2)
            caret = "|" if (pygame.time.get_ticks() // 450) % 2 == 0 else ""
            r.draw_text(screen, self.draft + caret, (box.x + 10, box.y + 6), color=(240, 225, 180), size="large")
            r.draw_text(screen, "Type a name and press Enter.", (box.right + 14, y + 12), color=(170, 170, 180),
                        size="small")
        else:
            r.draw_text(screen, self.state.name, (x, y), color=(245, 220, 165), size="large")
            w = r.font_large.size(self.state.name)[0]
            self.rects["rename"] = pygame.Rect(x + w + 16, y + 6, 90, 30)
            r.draw_button(screen, self.rects["rename"], "Rename")
        self.rects["close"] = pygame.Rect(W - 136, 22, 100, 34)
        r.draw_button(screen, self.rects["close"], "Close (T)")
        rk, pts = R.rank(self.state), R.points(self.state)
        nxt = R.next_at(rk)
        land = B.BIOMES.get(self.state.biome, {}).get("name", "")
        bar = pygame.Rect(x, 74, 420, 14)
        lo = R.THRESHOLDS[rk - 1] if rk >= 1 else 0
        frac = 1.0 if nxt is None else max(0.0, min(1.0, (pts - (lo or 0)) / max(1, nxt - (lo or 0))))
        pygame.draw.rect(screen, (30, 28, 24), bar, border_radius=7)
        pygame.draw.rect(screen, (196, 160, 82), (bar.x, bar.y, int(bar.w * frac), bar.h), border_radius=7)
        pygame.draw.rect(screen, (150, 125, 75), bar, 1, border_radius=7)
        tail = (f"{nxt - pts} point{'s' if nxt - pts != 1 else ''} to rank {rk + 1}" if nxt is not None
                else "the highest rank there is")
        r.draw_text(screen, f"Rank {rk}, {R.name(rk)}.  {tail}.", (bar.right + 14, 70), color=(215, 230, 180),
                    size="small")
        r.draw_text(screen, f"{land}, {len(self.state.chunks)} stretches of land.", (bar.right + 14, 88),
                    color=(185, 185, 175), size="small")

        top, bottom = 118, H - 78
        left = pygame.Rect(x, top, 470, bottom - top)
        right = pygame.Rect(left.right + 18, top, W - left.right - 18 - x, bottom - top)
        house_card = pygame.Rect(left.x, left.y, left.w, 318)
        day_card = pygame.Rect(left.x, house_card.bottom + 14, left.w, left.bottom - house_card.bottom - 14)
        for card in (house_card, day_card, right):
            _card(screen, card)
        self._house_card(screen, house_card)
        self._day_card(screen, day_card)
        self._settlers_card(screen, right)

        # --- the land's buttons
        fy = H - 62
        from world.town import roads as Rd
        from world.town.economy import GOODS
        ups = Rd.upgrades(self.state)
        self.rects["road_up"] = None
        self.rects["refound"] = pygame.Rect(x, fy, 320, 38)
        r.draw_button(screen, self.rects["refound"], f"Move to another land ({REFOUND_COST} Fragments)")
        if ups:
            a, b, change, c = ups[0]
            price = ", ".join(f"{n} {GOODS[g]['name']}" for g, n in c.items()) or "free"
            self.rects["road_up"] = pygame.Rect(x + 336, fy, 420, 38)
            r.draw_button(screen, self.rects["road_up"],
                          f"Pave {Rd.SURFACES[a][0].lower()} roads as {Rd.SURFACES[b][0].lower()} ({price})")
        if self.note:
            nx = (self.rects["road_up"].right if self.rects["road_up"] else self.rects["refound"].right) + 16
            for i, line in enumerate(_wrap(r, self.note, W - nx - 36, "small")[:2]):
                r.draw_text(screen, line, (nx, fy + 2 + i * 18), color=(245, 220, 150), size="small")

    # ------------------------------------------------------------------ your house
    def _house_card(self, screen, card):
        r = self.renderer
        from world.town import house as Hs
        from world.town.economy import GOODS
        from world.town.works import status
        r.draw_text(screen, "Your house", (card.x + 16, card.y + 10), color=(235, 200, 130))
        hrec = Hs.house(self.state)
        self.rects["house_up"] = None
        if hrec is None:
            for i, line in enumerate(_wrap(r, "You've no house in town. Build a manor and it's yours.", card.w - 32,
                                           "small")):
                r.draw_text(screen, line, (card.x + 16, card.y + 44 + i * 18), color=(180, 180, 185), size="small")
            return
        pic = _picture(_building_sprite(hrec["item"]), 150, 150)
        if pic is not None:
            screen.blit(pic, (card.x + 16 + (150 - pic.get_width()) // 2, card.y + 40 + (150 - pic.get_height())))
        tx = card.x + 182
        state = "being built up" if status(hrec) == "building" else ""
        r.draw_text(screen, item_name(hrec) + (f", {state}" if state else ""), (tx, card.y + 40),
                    color=(240, 225, 190))
        rooms = Hs.rooms(hrec, self.state)
        working = [x for x in rooms if x[2]]
        r.draw_text(screen, f"{len(working)} of {Hs.ROOM_CAP[hrec['item']]} rooms in use", (tx, card.y + 64),
                    color=(190, 200, 170), size="small")
        # the rooms, each with the piece that makes it
        cx, cy = tx, card.y + 90
        for role, p, ok in rooms[:10]:
            if cx + 136 > card.right - 8:
                cx, cy = tx, cy + 36
            if cy + 32 > card.bottom - 56:
                break
            icon = _picture(_prop_sprite(p["prop"]), 28, 28)
            if icon is not None:
                if not ok:
                    icon = icon.copy()
                    icon.fill((90, 90, 90, 255), special_flags=pygame.BLEND_RGBA_MULT)
                screen.blit(icon, (cx + (28 - icon.get_width()) // 2, cy + (28 - icon.get_height())))
            r.draw_text(screen, role.title(), (cx + 32, cy + 6), color=(220, 215, 195) if ok else (120, 120, 125),
                        size="small")
            cx += 140
        if not rooms:
            for i, line in enumerate(_wrap(r, "Set out a bed, a chest or a stove inside and it becomes a room.",
                                           card.right - tx - 16, "small")):
                r.draw_text(screen, line, (tx, card.y + 92 + i * 18), color=(175, 175, 180), size="small")
        # what it holds, under the picture
        hy = card.y + 198
        cellar_tabs = Hs.CELLAR_TABS.get(hrec["item"], 1)
        guests = sum(1 for x in rooms if x[2] and x[0] == "guest room")
        hero = getattr(self.wallet, "hero", None)
        rest = int(getattr(hero, "rested_xp", 0) or 0)
        facts = [f"Cellar: {cellar_tabs} tab{'s' if cellar_tabs > 1 else ''} of storage, reached only at home.",
                 f"Guest rooms: {guests}." + (" Recruits can stay over." if guests else " Another bed makes one."),
                 (f"You're rested: {rest} exp to double." if rest else
                  "Sleep in your bed to wake rested (below 60).")]
        waiting = sum(1 for x in rooms if not x[2])
        if waiting:
            facts.append(f"{waiting} more room{'s' if waiting > 1 else ''} waiting for a bigger house.")
        for line in facts:
            r.draw_text(screen, line, (card.x + 16, hy), color=(200, 170, 120) if "waiting" in line
                        else (185, 188, 180), size="small")
            hy += 19
        nxt = Hs.next_tier(hrec)
        if nxt:
            cost = Hs.upgrade_cost(hrec) or {}
            bits = ([f"{cost['gold']}g"] if cost.get("gold") else []) + \
                   [f"{n} {GOODS[g]['name'].replace(' Fittings', '')}" for g, n in (cost.get("goods") or {}).items()] + \
                   ([f"{cost['fragments']} Fragments"] if cost.get("fragments") else [])
            short = self.wallet.short(cost.get("gold", 0), cost.get("goods"), cost.get("fragments", 0)) \
                if getattr(self, "wallet", None) else None
            self.rects["house_up"] = pygame.Rect(card.x + 16, card.bottom - 42, 230, 32)
            r.draw_button(screen, self.rects["house_up"], f"Grow it into a {item_name({'item': nxt}).lower()}")
            caps = f"{Hs.ROOM_CAP[nxt]} rooms. " + (", ".join(bits) or "free")
            for i, line in enumerate(_wrap(r, caps, card.right - 262 - 16, "small")[:2]):
                r.draw_text(screen, line, (card.x + 262, card.bottom - 44 + i * 17), color=(200, 195, 170),
                            size="small")
            if short:
                # what's missing, said in red (Kyle, 18 Dec 2026: "trying to upgrade but not saying whats lacking")
                short = short.replace(" Fittings", "").replace("Charted ", "")
                r.draw_text(screen, r.truncate(f"Still need {short}", card.width - 32, size="small"),
                            (card.x + 16, card.bottom - 62), color=(235, 110, 90), size="small")
        else:
            r.draw_text(screen, "Your house is as big as it gets.", (card.x + 16, card.bottom - 36),
                        color=(190, 200, 170), size="small")

    # ------------------------------------------------------------------ each market day, and the news
    def _day_card(self, screen, card):
        r = self.renderer
        from world.town import rent as Rn, production as P, raids as Rd
        from world.town.economy import GOODS
        r.draw_text(screen, "Each market day", (card.x + 16, card.y + 10), color=(235, 200, 130))
        hero = getattr(self.wallet, "hero", None)
        made, used = P.made(self.state, self.wallet.count)
        net = [(g, made.get(g, 0) - used.get(g, 0)) for g in made if made.get(g, 0) - used.get(g, 0) > 0]
        gx, gy = card.x + 16, card.y + 40
        if not net:
            r.draw_text(screen, "Nothing's being made yet. Build a woodcutter's yard or a quarry.", (gx, gy),
                        color=(175, 175, 180), size="small")
            gy += 26
        for g, n in net[:6]:
            icon = _picture(f"assets/gathering_nodes/reagents/{g}.png", 24, 24)
            if icon is not None:
                screen.blit(icon, (gx, gy))
            r.draw_text(screen, f"{n} {GOODS[g]['name']}", (gx + 30, gy + 4), color=(220, 215, 195), size="small")
            gx += 145
            if gx + 140 > card.right:
                gx, gy = card.x + 16, gy + 28
        if gx != card.x + 16:
            gy += 30
        rent = Rn.due(getattr(hero, "level", 1), self.state)
        r.draw_text(screen, f"Rent from your settlers: {Rn.money(rent) if rent else 'none yet'}.",
                    (card.x + 16, gy), color=(215, 210, 190), size="small")
        gy += 22
        if self.state.raid:
            kind = Rd.KINDS.get(self.state.raid.get("kind"), {}).get("name", "raiders")
            r.draw_text(screen, f"{kind.capitalize()} are waiting at the southern edge of town.",
                        (card.x + 16, gy), color=(235, 140, 120), size="small")
            gy += 22
        gy += 8
        r.draw_text(screen, "Lately", (card.x + 16, gy), color=(235, 200, 130), size="small")
        gy += 22
        news = list(self.state.news)[-6:][::-1] or ["Nothing much has happened yet."]
        for line in news:
            parts = _wrap(r, line, card.w - 32, "small")
            if gy + 18 * len(parts) > card.bottom - 8:
                return                          # only whole lines of news, never half of one
            for part in parts:
                r.draw_text(screen, part, (card.x + 16, gy), color=(190, 190, 185), size="small")
                gy += 18
            gy += 4

    # ------------------------------------------------------------------ settlers
    def _settlers_card(self, screen, card):
        r = self.renderer
        from world.town import settlers as S, production as P, errands as Er, happiness as Hp
        from world.town.catalog import get as item, kind_of
        from world.town.works import now
        from world.bond_manager import get_bond_manager
        from ui.recruit_portrait import get_recruit_face
        rows = sorted(self.state.settlers, key=lambda rid: self.state.settlers[rid].get("since", 0))
        r.draw_text(screen, f"Settlers ({len(rows)})", (card.x + 16, card.y + 10), color=(235, 200, 130))
        folk = len(self.state.folk)
        if folk:
            r.draw_text(screen, f"and {folk} townsfolk at work", (card.x + 150, card.y + 14), color=(175, 175, 180),
                        size="small")
        bm = get_bond_manager()
        if not rows:
            # nobody yet: who could come, and how
            from world.town.settlers import can_settle, free_home
            could = [rid for rid in sorted(bm.bonds) if can_settle(rid)]
            msg = ("Nobody lives here yet. Recruits who count you as a Friend can be offered a home from their talk "
                   "screen once there's a finished cabin or house free, and the warmest of them will write and ask.")
            yy = card.y + 46
            for line in _wrap(r, msg, card.w - 32, "small"):
                r.draw_text(screen, line, (card.x + 16, yy), color=(195, 195, 190), size="small")
                yy += 19
            yy += 10
            if not free_home(self.state):
                r.draw_text(screen, "There's no cabin or house free for anybody yet. Build one in build mode.",
                            (card.x + 16, yy), color=(200, 170, 120), size="small")
                yy += 26
            if could:
                r.draw_text(screen, "Friends who could move in", (card.x + 16, yy), color=(235, 200, 130),
                            size="small")
                yy += 26
                cw2 = (card.w - 44) // 2
                for i, rid in enumerate(could[: 2 * max(1, (card.bottom - yy - 10) // 58)]):
                    box = pygame.Rect(card.x + 16 + (i % 2) * (cw2 + 12), yy + (i // 2) * 58, cw2, 50)
                    pygame.draw.rect(screen, (24, 22, 28), box, border_radius=6)
                    pygame.draw.rect(screen, (90, 85, 70), box, 1, border_radius=6)
                    face = get_recruit_face(rid, 42)
                    if face is not None:
                        screen.blit(face, (box.x + 4, box.y + 4))
                    r.draw_text(screen, bm.name_of(rid), (box.x + 54, box.y + 6), color=(230, 222, 200), size="small")
                    r.draw_text(screen, "A Friend, and ready to settle.", (box.x + 54, box.y + 26),
                                color=(165, 175, 165), size="small")
            else:
                r.draw_text(screen, "None of your recruits is a Friend yet. Travel with them and they'll get there.",
                            (card.x + 16, yy), color=(175, 175, 180), size="small")
                yy += 26
            self._wants(screen, card, yy + 18)
            return
        jobs = P.jobs(self.state)
        cols = 2
        cw = (card.w - 32 - 12) // cols
        ch = 66
        area_top = card.y + 44
        fit_rows = max(1, (card.bottom - 12 - area_top) // (ch + 8))
        per_page = fit_rows * cols
        self.scroll = min(self.scroll, max(0, (len(rows) - per_page + cols - 1) // cols))
        start = self.scroll * cols
        for i, rid in enumerate(rows[start:start + per_page]):
            c, row = i % cols, i // cols
            box = pygame.Rect(card.x + 16 + c * (cw + 12), area_top + row * (ch + 8), cw, ch)
            pygame.draw.rect(screen, (24, 22, 28), box, border_radius=6)
            mood = Hp.band(rid, self.state)
            pygame.draw.rect(screen, Hp.COLOURS[mood], box, 1, border_radius=6)
            face = get_recruit_face(rid, ch - 10)
            if face is not None:
                screen.blit(face, (box.x + 5, box.y + 5))
            tx = box.x + ch + 4
            r.draw_text(screen, bm.name_of(rid), (tx, box.y + 6), color=(240, 228, 200), size="small")
            r.draw_text(screen, Hp.WORDS[mood], (box.right - 10 - r.font_small.size(Hp.WORDS[mood])[0], box.y + 6),
                        color=Hp.COLOURS[mood], size="small")
            home = S.home_of(rid, self.state)
            job = next((p for p in self.state.placed if p["uid"] == jobs.get(rid)), None)
            if rid in self.state.errands:
                left = max(0.0, float(self.state.errands[rid]["back_at"]) - now())
                kind = Er.KINDS[self.state.errands[rid]["kind"]]["name"].lower()
                where = f"out on an errand ({kind}), back in about {left:.0f} hours" if left >= 1 else \
                    f"due back from an errand ({kind})"
            else:
                _rec, why = S.place_of(rid, None, self.state)
                where = {"home": "at home", "work": "at work", "market": "at the market",
                         "inn": "at the inn", "festival": "at the celebration"}.get(why, "at home")
            line1 = f"{(item(home['item']) or {}).get('name', 'Home') if home else 'No home'}, " + \
                    (f"works at the {kind_of(job['item']).replace('_', ' ')}" if job else "no work in town")
            r.draw_text(screen, _fit(r, line1, box.right - tx - 8), (tx, box.y + 26), color=(185, 185, 190),
                        size="small")
            want = Hp.WANTS.get(Hp.worst(rid, self.state) or "") if mood in ("unhappy", "miserable") else None
            line2 = where[0].upper() + where[1:] + (f", {want}" if want else "") + "."
            r.draw_text(screen, _fit(r, line2, box.right - tx - 8), (tx, box.y + 44),
                        color=(200, 170, 130) if want else (165, 175, 165), size="small")
        if len(rows) > per_page:
            r.draw_text(screen, "Scroll for more", (card.right - 140, card.y + 14), color=(200, 180, 120),
                        size="small")


    def _wants(self, screen, card, yy):
        """What settlers look for in a town, ticked off as it's built (world/town/happiness.py)."""
        r = self.renderer
        from world.town import happiness as Hp
        from world.town.settlers import free_home
        standing = Hp._kinds_standing(self.state)
        r.draw_text(screen, "What settlers look for", (card.x + 16, yy), color=(235, 200, 130), size="small")
        yy += 26
        rows = [("A home of their own, a cabin or a house", free_home(self.state) is not None)]
        names = {"inn": "An inn", "market": "A market stall", "well": "A well"}
        for kind, pts in Hp.PLACES.items():
            rows.append((f"{names.get(kind, kind.title())} (+{pts} happiness)", kind in standing))
        rows.append((f"Comforts like a bakery, bathhouse or shrine (up to +{Hp.COMFORT_CAP})",
                     any(k in standing for k in Hp.COMFORTS)))
        for text, done in rows:
            mark = (120, 200, 120) if done else (110, 105, 95)
            pygame.draw.circle(screen, mark, (card.x + 26, yy + 9), 6, 0 if done else 2)
            r.draw_text(screen, text, (card.x + 42, yy), color=(210, 210, 200) if done else (170, 170, 170),
                        size="small")
            yy += 24


# ---------------------------------------------------------------------- helpers
_PICS = {}


def _picture(path, w, h):
    """An image scaled to fit w by h (kept in proportion), or None."""
    key = (path, w, h)
    if key not in _PICS:
        surf = None
        try:
            import os
            if path and os.path.exists(path):
                img = pygame.image.load(path)
                if pygame.display.get_surface() is not None:
                    img = img.convert_alpha()
                k = min(w / img.get_width(), h / img.get_height())
                surf = pygame.transform.smoothscale(img, (max(1, int(img.get_width() * k)),
                                                          max(1, int(img.get_height() * k))))
        except Exception:                                   # noqa: BLE001
            surf = None
        _PICS[key] = surf
    return _PICS[key]


def _building_sprite(item_id):
    from world.town.catalog import get
    from world.town import art
    path = (get(item_id) or {}).get("sprite") or ""
    import os
    return art(os.path.splitext(os.path.basename(path))[0]) if path else None


def _prop_sprite(pid):
    from world.town.interiors import sprite
    return sprite(pid)


def _card(screen, rect):
    veil = pygame.Surface(rect.size, pygame.SRCALPHA)
    veil.fill((14, 13, 18, 215))
    screen.blit(veil, rect.topleft)
    pygame.draw.rect(screen, (150, 125, 75), rect, 1, border_radius=8)


def _wrap(r, text, width, size):
    font = r.font_small if size == "small" else r.font_normal
    words, lines, cur = str(text).split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if font.size(trial)[0] <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def _fit(r, text, width):
    if r.font_small.size(text)[0] <= width:
        return text
    while text and r.font_small.size(text + "...")[0] > width:
        text = text[:-1]
    return text.rstrip(" ,") + "..."
