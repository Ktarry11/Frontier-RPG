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
                    self.picker = BiomePicker(self.renderer, best_depth_60=0, town_rank=rank(self.state),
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
    def render(self, screen):
        if self.picker is not None:
            self.picker.render(screen)
            return
        r = self.renderer
        veil = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT), pygame.SRCALPHA)
        veil.fill((6, 6, 10, 200))
        screen.blit(veil, (0, 0))
        panel = pygame.Rect(120, 40, SCREEN_WIDTH - 240, SCREEN_HEIGHT - 80)
        pygame.draw.rect(screen, (20, 21, 30), panel, border_radius=8)
        pygame.draw.rect(screen, (150, 125, 75), panel, 2, border_radius=8)
        self.rects = {}
        x, y = panel.x + 24, panel.y + 18

        # name
        if self.renaming:
            box = pygame.Rect(x, y, 420, 40)
            pygame.draw.rect(screen, (30, 30, 40), box)
            pygame.draw.rect(screen, (220, 200, 130), box, 2)
            caret = "|" if (pygame.time.get_ticks() // 450) % 2 == 0 else ""
            r.draw_text(screen, self.draft + caret, (box.x + 10, box.y + 6), color=(240, 225, 180), size="large")
            r.draw_text(screen, "Type a name and press Enter.", (box.right + 14, y + 12), color=(160, 160, 170),
                        size="small")
        else:
            r.draw_text(screen, self.state.name, (x, y), color=(240, 215, 160), size="large")
            w = r.font_large.size(self.state.name)[0]
            self.rects["rename"] = pygame.Rect(x + w + 16, y + 6, 90, 30)
            r.draw_button(screen, self.rects["rename"], "Rename")
        self.rects["close"] = pygame.Rect(panel.right - 120, panel.y + 16, 100, 34)
        r.draw_button(screen, self.rects["close"], "Close (T)")
        y += 52

        from world.town import biomes as B, rank as R, rent as Rn, production as P, settlers as S, errands as Er
        from world.town.economy import GOODS
        from world.town.works import now
        rk, pts = R.rank(self.state), R.points(self.state)
        nxt = R.next_at(rk)
        land = B.BIOMES.get(self.state.biome, {}).get("name", "")
        line = f"Rank {rk}, {R.name(rk)}.  {land}, {len(self.state.chunks)} stretches of land."
        if nxt is not None:
            line += f"  {nxt - pts} more points to rank {rk + 1}."
        r.draw_text(screen, line, (x, y), color=(200, 225, 170))
        y += 30
        hero = getattr(self.wallet, "hero", None)
        made, used = P.made(self.state, self.wallet.count)
        net = {g: made.get(g, 0) - used.get(g, 0) for g in made}
        made_txt = ", ".join(f"{n} {GOODS[g]['name']}" for g, n in net.items() if n > 0) or "nothing yet"
        idle = [P.PROCESS[k][0] for k in P.PROCESS
                if any(P._kind(r) == k for r in P.workplaces(self.state)) and not made.get(P.PROCESS[k][1])]
        if idle:
            made_txt += " (" + ", ".join(sorted({f"waiting on {GOODS[g]['name']}" for g in idle})) + ")"
        rent = Rn.due(getattr(hero, "level", 1), self.state)
        r.draw_text(screen, f"Each market day your town makes {made_txt}, and your settlers pay "
                            f"{Rn.money(rent) if rent else 'no'} rent.", (x, y), color=(215, 210, 190))
        y += 30
        # YOUR HOUSE (world/town/house.py): its tier, its rooms, and the way up
        from world.town import house as Hs
        hrec = Hs.house(self.state)
        self.rects["house_up"] = None
        if hrec is not None:
            working = [rm for rm, _p, ok in Hs.rooms(hrec, self.state) if ok]
            waiting = sum(1 for _r, _p, ok in Hs.rooms(hrec, self.state) if not ok)
            names = ", ".join(working) if working else "no rooms yet"
            txt = (f"Your house: {(item_name(hrec))}, {len(working)} of {Hs.ROOM_CAP[hrec['item']]} rooms "
                   f"({names})")
            if waiting:
                txt += f", and {waiting} more waiting for a bigger house"
            r.draw_text(screen, txt + ".", (x, y), color=(215, 205, 175), size="small")
            nxt = Hs.next_tier(hrec)
            if nxt:
                cost = Hs.upgrade_cost(hrec) or {}
                bits = ([f"{cost['gold']}g"] if cost.get("gold") else []) + \
                       [f"{n} {GOODS[g]['name']}" for g, n in (cost.get("goods") or {}).items()]
                label = f"Grow it into a {item_name({'item': nxt}).lower()} ({', '.join(bits) or 'free'})"
                self.rects["house_up"] = pygame.Rect(panel.right - 24 - 520, y - 4, 520, 30)
                r.draw_button(screen, self.rects["house_up"], label)
        y += 36

        # settlers
        r.draw_text(screen, f"Settlers ({len(self.state.settlers)})", (x, y), color=(220, 195, 130))
        y += 30
        rows = sorted(self.state.settlers)
        if not rows:
            r.draw_text(screen, "Nobody lives here yet. Recruits who count you as a Friend can be offered a home, "
                                "once there's a finished cabin or house for them.", (x, y), color=(160, 160, 170),
                        size="small")
        from world.bond_manager import get_bond_manager
        from world.town.catalog import get as item, kind_of
        bm = get_bond_manager()
        jobs = P.jobs(self.state)
        list_top, list_bottom = y, panel.bottom - 90
        per = 26
        fit = max(1, (list_bottom - list_top) // per)
        self.scroll = min(self.scroll, max(0, len(rows) - fit))
        for rid in rows[self.scroll:self.scroll + fit]:
            name = bm.name_of(rid)
            home = S.home_of(rid, self.state)
            home_txt = (item(home["item"]) or {}).get("name", "home") if home else "no home"
            job = next((p for p in self.state.placed if p["uid"] == jobs.get(rid)), None)
            job_txt = f"works at the {kind_of(job['item'])}" if job else "no work in town"
            if rid in self.state.errands:
                left = max(0.0, float(self.state.errands[rid]["back_at"]) - now())
                kind = Er.KINDS[self.state.errands[rid]["kind"]]["name"].lower()
                art = "an" if kind[0] in "aeiou" else "a"
                where = (f"out on {art} {kind}, back in about {left:.0f} hours" if left >= 1
                         else f"due back from {art} {kind}")
            else:
                _rec, why = S.place_of(rid, None, self.state)
                where = {"home": "at home", "work": "at work", "market": "at the market",
                         "inn": "at the inn", "festival": "at the celebration"}.get(why, "at home")
            from world.town import happiness as Hp
            mood = Hp.band(rid, self.state)
            r.draw_text(screen, name, (x, y), color=(235, 225, 200))
            r.draw_text(screen, Hp.WORDS[mood], (x + 230, y + 2), color=Hp.COLOURS[mood], size="small")
            want = Hp.WANTS.get(Hp.worst(rid, self.state) or "") if mood in ("unhappy", "miserable") else None
            tail = f", {want}" if want else ""
            r.draw_text(screen, f"{home_txt}, {job_txt}, {where}{tail}.", (x + 320, y), color=(175, 175, 185),
                        size="small")
            y += per
        if len(rows) > fit:
            r.draw_text(screen, "Scroll for more", (panel.right - 160, list_bottom), color=(200, 180, 120),
                        size="small")

        # re-founding
        fy = panel.bottom - 56
        from world.town import roads as Rd
        ups = Rd.upgrades(self.state)
        self.rects["road_up"] = None
        if ups:
            a, b, change, c = ups[0]
            price = ", ".join(f"{n} {GOODS[g]['name']}" for g, n in c.items()) or "free"
            self.rects["road_up"] = pygame.Rect(x + 316, fy, 380, 36)
            r.draw_button(screen, self.rects["road_up"],
                          f"Pave {Rd.SURFACES[a][0].lower()} roads as {Rd.SURFACES[b][0].lower()} ({price})")
        self.rects["refound"] = pygame.Rect(x, fy, 300, 36)
        r.draw_button(screen, self.rects["refound"], f"Move to another land ({REFOUND_COST} Fragments)")
        if self.note:
            r.draw_text(screen, self.note, (x + 320, fy + 8), color=(240, 215, 150), size="small")
