"""
Bank Screen - MerchantTusk's vault.

Two grids facing each other: the bank's current tab on the left, the player's backpack on the right.
Click a slot on either side to move that item to the other. That is the whole interaction, and it is
deliberately the whole interaction - a bank is a place you dump things quickly on the way past, and any
design that needs a confirm dialog per item is a design you stop using by level 30.

TAB STRIP along the top: owned tabs are buttons, the next unowned one is a price. Beyond that, nothing -
a row of six greyed-out padlocks tells the player nothing except that they are poor.

WHY THE GRID IS 8x6. SLOTS_PER_TAB is 48 and is owned by entities/bank.py, not by this file; the columns
here are chosen so 48 divides evenly and the two grids plus the strip between them fit 1280x720 with the
tab row above. If SLOTS_PER_TAB ever changes, _build_rects derives the row count from it rather than
assuming - a UI that believes in a different grid size than its storage is how slots go missing.
"""
import pygame

from config import (SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD, COLOR_GREEN,
                    COLOR_RED, COLOR_DARK_GRAY)
from core.game_states import GameState
from entities.bank import SLOTS_PER_TAB, TAB_NAMES, MAX_TABS, MAX_BONUS_TABS, gold_str
from entities.guild_bank import SLOTS as GUILD_SLOTS, get_guild_bank

#: The guild bank rides on the end of the tab strip as one extra tab. It is a different STORE -
#: account-wide, its own file, 24 slots, never bought - but it is the same gesture, so putting it
#: anywhere else would mean a second screen that does what this one already does.
#: active_tab is a bank tab's index, or this for the guild bank; GUILD_RECT is where its button sits on the strip,
#: and the Collection's free tabs (Tome of the Deep Vault) come after it.
GUILD_TAB = "guild"
GUILD_RECT = MAX_TABS
#: Atlas's Chest (world/atlas_chest.py): what prestiges have taken off you and your companions
CHEST_TAB = "chest"


class _GuildAsTab:
    """The guild bank wearing the Bank's (tab, index) shape.

    Every click path in this screen already speaks get(tab, i) / deposit(item, tab) /
    withdraw(tab, i). Rather than branch all of them on which store is active - five places that
    would each have to stay in step - the guild bank is adapted to that shape once, here, and the
    existing code runs unchanged over it. The tab argument is ignored because there is only one.
    """

    def __init__(self, guild):
        self.guild = guild
        self.tabs_owned = 1

    def get(self, _tab, i):
        return self.guild.get(i)

    def deposit(self, item, _tab=None):
        return self.guild.deposit(item)

    def withdraw(self, _tab, i):
        return self.guild.withdraw(i)
from ui.renderer import Renderer
from ui.screens.base_screen import BaseScreen
from ui.screens.inventory_screen import GEAR_SUBTABS, gear_subtab
from ui import backdrops as _bd
from ui import kit

# SORTING (Kyle, 14 Nov 2026: "Lets make sorting tabs for almost everything bro"). A bank tab is 48 fixed
# cells, so a filter that HID items would slide every cell along and a click would land on the wrong one.
# Instead the filter dims what doesn't match, on both grids, and positions never move. "Sort" is the
# deliberate tidy: it packs the strongbox you're looking at by kind, then slot, best first.
FILTER_GAP = 5
_RARITY = ["poor", "common", "uncommon", "rare", "epic", "legendary"]
_KIND = [k for k, _ in GEAR_SUBTABS if k != "all"]
_SLOT = ["head", "neck", "shoulder", "back", "chest", "wrist", "hands", "waist", "legs", "feet",
         "ring", "trinket", "main_hand", "off_hand", "ranged"]


def sort_key(item):
    """Kind, then slot, then rarity and item level (best first), then name."""
    kind = gear_subtab(item)
    slot = str(getattr(item, "slot", "") or "")
    slot_rank = next((n for n, s in enumerate(_SLOT) if slot.startswith(s)), len(_SLOT))
    rarity = str(getattr(item, "rarity", "common") or "common").lower()
    return (_KIND.index(kind) if kind in _KIND else len(_KIND), slot_rank,
            -(_RARITY.index(rarity) if rarity in _RARITY else 1),
            -int(getattr(item, "item_level", 0) or 0), str(getattr(item, "name", "")))


def sorted_slots(slots):
    """The same items, packed to the front in sort order, with the same number of cells."""
    items = sorted((x for x in slots if x is not None), key=sort_key)
    return items + [None] * (len(slots) - len(items))

GRID_COLS = 8
CELL = 56
GAP = 5
# 232, not 190: the tab strip is two rows now and the bank's own "Strongbox 0/48"
# header sits at BANK_Y-30, which has to clear the second row's bottom edge (194).
BANK_X, BANK_Y = 56, 232
PLAYER_X, PLAYER_Y = 744, 232
#: the vault's door and your satchel (Kyle's UI1, 24 Dec 2026)
VAULT, SATCHEL = pygame.Rect(10, 66, 690, 646), pygame.Rect(706, 66, 566, 646)
TAB_Y = 120
# THE TAB STRIP BELONGS TO THE BANK SIDE ONLY. Kyle, 2026-10-31: "bank looks good, but there is
# overlap with our inventory." Eight tabs (7 strongboxes + the guild bank) on ONE row at 128px
# ran from x=40 to x=1106, straight through the "Backpack 0/24" header and the "Deposit
# everything" button at x=760. Two rows of four, sized to the bank grid's own width, so the strip
# sits over the vault it belongs to and the backpack column is never underneath it.
TAB_COLS = 4
TAB_W, TAB_H = 116, 34
TAB_ROW_GAP = 6


class BankScreen(BaseScreen):
    """The bank's current tab beside the player's backpack. Click to move."""

    def __init__(self, state_manager, banker=None, icon_ui_helper=None):
        super().__init__(state_manager)
        self.banker = banker
        self.renderer = Renderer()
        self.icon_ui_helper = icon_ui_helper or getattr(state_manager, "icon_ui_helper", None)
        self.active_tab = 0
        self._chest = None
        self.message = ""
        self.hover = None          # ("bank"|"player", index) for the tooltip
        self.filter = "all"        # a GEAR_SUBTABS key: what stays lit on both grids
        self.filter_rects = {}
        self._build_rects()

    # ------------------------------------------------------------------ data
    def _bank(self):
        """The store the click paths act on - the party bank, or the guild bank on its tab."""
        party = self.state_manager.get_party() if hasattr(self.state_manager, "get_party") \
            else getattr(self.state_manager, "party", None)
        if self._cellar():
            return (self._cellar(), party)
        if self.active_tab == CHEST_TAB:
            if self._chest is None or self._chest.party is not party:
                from world.atlas_chest import Chest
                self._chest = Chest(party)
            return (self._chest, party)
        if self.active_tab == GUILD_TAB:
            return (_GuildAsTab(get_guild_bank()), party)
        return (getattr(party, "bank", None), party)

    def _real_bank(self):
        """The party bank itself, for the tab strip and its prices (your cellar's tabs, at home)."""
        if self._cellar():
            return self._cellar()
        party = self.state_manager.get_party() if hasattr(self.state_manager, "get_party") \
            else getattr(self.state_manager, "party", None)
        return getattr(party, "bank", None)

    def _cellar(self):
        """Your house's cellar (world/town/house.py), when the bank screen was opened from it; else None. It's loaded
        once per visit and written back to the town after every move."""
        if not getattr(self.banker, "cellar", False):
            return None
        if getattr(self, "_cellar_bank", None) is None:
            from world.town.house import cellar
            self._cellar_bank = cellar()
            if self.active_tab == GUILD_TAB:
                self.active_tab = 0
        return self._cellar_bank

    def _chest_shown(self, party):
        """The chest's tab is there once anybody's prestiged, or as soon as there's something in it."""
        if self._cellar() is not None or party is None:
            return False
        from world.atlas_chest import count
        return bool(getattr(party.player, "prestige_level", 0) or count(party))

    def _save_cellar(self):
        if getattr(self, "_cellar_bank", None) is not None:
            from world.town.house import save_cellar
            save_cellar(self._cellar_bank)

    def _slots_shown(self):
        """24 on the guild tab, 48 on a bank tab - so nothing draws or clicks a cell that is not there."""
        return GUILD_SLOTS if self.active_tab == GUILD_TAB else SLOTS_PER_TAB

    def _build_rects(self):
        rows = (SLOTS_PER_TAB + GRID_COLS - 1) // GRID_COLS
        self.bank_rects, self.player_rects = [], []
        for i in range(SLOTS_PER_TAB):
            c, r = i % GRID_COLS, i // GRID_COLS
            self.bank_rects.append(pygame.Rect(BANK_X + c * (CELL + GAP),
                                               BANK_Y + r * (CELL + GAP), CELL, CELL))
        # The backpack side is sized to the player's real capacity, not to SLOTS_PER_TAB - drawing 48
        # backpack cells when the player has 16 would invite clicks on slots that cannot exist.
        for i in range(SLOTS_PER_TAB):
            c, r = i % GRID_COLS, i // GRID_COLS
            self.player_rects.append(pygame.Rect(PLAYER_X + c * (CELL + GAP),
                                                 PLAYER_Y + r * (CELL + GAP), CELL, CELL))
        # +1: the guild bank. Wrapped to TAB_COLS per row - see the note on TAB_W.
        self.tab_rects = [pygame.Rect(BANK_X + (i % TAB_COLS) * (TAB_W + 6),
                                      TAB_Y + (i // TAB_COLS) * (TAB_H + TAB_ROW_GAP),
                                      TAB_W, TAB_H)
                          for i in range(MAX_TABS + 1)]
        # the Collection's free tabs stand to the right of the strip, in the gap before the backpack, so the
        # strip keeps its two rows and the vault's header stays clear
        self.tab_rects += [pygame.Rect(BANK_X + TAB_COLS * (TAB_W + 6), TAB_Y + k * (TAB_H + TAB_ROW_GAP),
                                       TAB_W - 10, TAB_H) for k in range(MAX_BONUS_TABS)]
        self.close_rect = pygame.Rect(SCREEN_WIDTH - 60, 10, 46, 48)
        self.deposit_all_rect = pygame.Rect(PLAYER_X, PLAYER_Y - 44, 190, 34)
        # Kyle, 16 Nov 2026: Tusk sells the Craftsman Codex (world/craftsman_codex.py), one more profession slot
        self.chest_rect = pygame.Rect(BANK_X + 4 * (TAB_W + 6) - 6, BANK_Y - 34, 138, 28)
        self.codex_rect = pygame.Rect(PLAYER_X + 198, PLAYER_Y - 44, 286, 34)
        # the filter row sits under the bank grid; render measures each button to its label
        self.filter_y = BANK_Y + rows * (CELL + GAP) + 4
        self.sort_rect = pygame.Rect(BANK_X, self.filter_y, 60, 24)

    def _lit(self, item):
        """Whether this item matches the filter (empty cells are never dimmed - there's nothing to dim)."""
        return item is None or self.filter == "all" or gear_subtab(item) == self.filter

    def _sort_tab(self, bank):
        """Tidy the strongbox in view. The guild bank goes through its own transact so the vault file
        and this character are saved together, as every other guild move is."""
        if self.active_tab == CHEST_TAB:
            return
        if self.active_tab == GUILD_TAB:
            g = bank.guild
            before = list(g.slots)

            def tidy():
                g.slots = sorted_slots(g.slots)
                return True
            ok = g.transact(tidy)
            changed = ok and g.slots != before
        else:
            before = list(bank.tabs[self.active_tab])
            bank.tabs[self.active_tab] = sorted_slots(before)
            changed = bank.tabs[self.active_tab] != before
        self.message = "Sorted." if changed else "Already tidy."

    # ------------------------------------------------------------------ input
    def handle_event(self, event):
        self._handle(event)
        if event.type == pygame.MOUSEBUTTONDOWN and self._cellar() is not None:
            self._save_cellar()                 # your cellar lives with the town (world/town/house.py)

    def _handle(self, event):
        bank, party = self._bank()
        player = self.state_manager.player
        if bank is None or player is None:
            return

        if event.type == pygame.MOUSEMOTION:
            self.hover = None
            for i, r in enumerate(self.bank_rects[:self._slots_shown()]):
                if r.collidepoint(event.pos) and bank.get(self.active_tab, i):
                    self.hover = ("bank", i)
            for i, r in enumerate(self.player_rects):
                if r.collidepoint(event.pos) and i < len(player.inventory):
                    self.hover = ("player", i)
            return

        if event.type == pygame.MOUSEWHEEL and self.active_tab == CHEST_TAB:
            bank.page = max(0, min(bank.pages - 1, bank.page - event.y))
            return

        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        if event.type != pygame.MOUSEBUTTONDOWN or event.button != 1:
            return
        pos = event.pos

        if self.close_rect.collidepoint(pos):
            self.state_manager.transition_to(GameState.OVERWORLD)
            return

        if self.codex_rect.collidepoint(pos):
            from world import craftsman_codex
            ok, self.message = craftsman_codex.buy(player, party)
            return

        if self.chest_rect.collidepoint(pos) and self._chest_shown(party):
            self.active_tab, self._chest, self.message = CHEST_TAB, None, ""
            return

        # --- tabs: owned ones switch, the next one is for sale
        real = self._real_bank()
        for i, r in enumerate(self.tab_rects):
            if not r.collidepoint(pos):
                continue
            if self._cellar() is not None and (i == GUILD_RECT or i >= self._cellar().tabs_owned):
                return                          # at home it's only your cellar's own tabs
            if i == GUILD_RECT:
                # Always available and never bought - it is not the bank's to sell.
                self.active_tab = GUILD_TAB
                self.message = ""
                return
            if real is None:
                return
            bank = real
            if i > GUILD_RECT:
                k = i - GUILD_RECT - 1
                if k < getattr(bank, "bonus_tabs", 0):
                    self.active_tab = bank.tabs_owned + k
                    self.message = ""
                return
            if i < bank.tabs_owned:
                self.active_tab = i
                self.message = ""
            elif i == bank.tabs_owned:
                ok, msg = bank.buy_tab(party)
                self.message = msg
                if ok:
                    self.active_tab = i
            return

        # --- the filter row and Sort
        for key, r in self.filter_rects.items():
            if r.collidepoint(pos):
                self.filter = key
                return
        if self.sort_rect.collidepoint(pos):
            self._sort_tab(bank)
            return

        # --- deposit everything that fits, which is what the button is for
        if self.active_tab == CHEST_TAB and (self.deposit_all_rect.collidepoint(pos) or any(r.collidepoint(pos) and i < len(player.inventory) for i, r in enumerate(self.player_rects))):
            self.message = "Nothing goes in here by hand. Pick another tab to store things."
            return
        if self.deposit_all_rect.collidepoint(pos):
            moved = 0
            for item in list(player.inventory):
                if bank.deposit(item) is None:
                    break
                player.inventory.remove(item)
                moved += 1
            self.message = (f"Stored {moved} item{'s' if moved != 1 else ''}."
                            if moved else "Nothing fit, because the vault is full.")
            return

        # --- bank slot -> backpack
        for i, r in enumerate(self.bank_rects[:self._slots_shown()]):
            if not r.collidepoint(pos):
                continue
            item = bank.get(self.active_tab, i)
            if item is None:
                return
            if len(player.inventory) >= getattr(player, "inventory_capacity", 16):
                self.message = "Your bags are full."
                return
            player.inventory.append(bank.withdraw(self.active_tab, i))
            self.message = f"Took {getattr(item, 'name', 'it')}."
            return

        # --- backpack -> bank. Prefer the tab being looked at, then anywhere.
        for i, r in enumerate(self.player_rects):
            if not r.collidepoint(pos) or i >= len(player.inventory):
                continue
            item = player.inventory[i]
            spot = bank.deposit(item, self.active_tab)
            if spot is None:
                spot = bank.deposit(item)
            if spot is None:
                self.message = ("The guild bank is full." if self.active_tab == GUILD_TAB
                            else "The vault is full. Buy another tab.")
                return
            player.inventory.remove(item)
            self.message = f"Stored {getattr(item, 'name', 'it')}."
            return

    # ------------------------------------------------------------------ draw
    def _icon(self, screen, item, rect):
        if not self.icon_ui_helper or not getattr(item, "icon_id", None):
            return False
        size = min(rect.width, rect.height) - 12
        try:
            surf = self.icon_ui_helper.get_item_icon_surface(
                {"name": item.name, "icon_id": item.icon_id,
                 "rarity": getattr(item, "rarity", "common"),
                 "starts_quest_id": getattr(item, "starts_quest_id", None)}, size=size)
            if surf:
                screen.blit(surf, (rect.x + (rect.width - size) // 2,
                                   rect.y + (rect.height - size) // 2))
                return True
        except Exception:
            pass
        return False

    def _cell(self, screen, rect, item, look="steel"):
        kit.slot(screen, rect, look, item is not None and rect.collidepoint(pygame.mouse.get_pos()))
        if item is None:
            return
        colour = item.get_rarity_color() if hasattr(item, "get_rarity_color") else COLOR_WHITE
        if not self._icon(screen, item, rect):
            # No art for this item - the first letters of its name beat an empty box.
            self.renderer.draw_text(screen, getattr(item, "name", "?")[:6],
                                    (rect.x + 8, rect.centery - 8), color=colour, size="small")
        kit.rarity_edge(screen, rect, colour)
        if not self._lit(item):
            shade = pygame.Surface(rect.size, pygame.SRCALPHA)
            shade.fill((10, 10, 14, 175))
            screen.blit(shade, rect.topleft)

    def _draw_filters(self, screen, bank, player):
        """All, Armour, Weapons... with a count of what's in this strongbox and the backpack, then Sort."""
        here = [bank.get(self.active_tab, i) for i in range(self._slots_shown())]
        counts = {}
        for it in [x for x in here if x is not None] + list(player.inventory):
            k = gear_subtab(it)
            counts[k] = counts.get(k, 0) + 1
        counts["all"] = sum(counts.values())
        self.filter_rects = kit.subtabs(self.renderer, screen, GEAR_SUBTABS, counts, self.filter, BANK_X, self.filter_y)
        self.sort_rect = pygame.Rect(max(r.right for r in self.filter_rects.values()) + 8, self.filter_y, 58, 26)
        self.renderer.draw_button(screen, self.sort_rect, "Sort", color=(60, 100, 60))

    def render(self, screen):
        _bd.fill(screen, "menu_house" if self._cellar() is not None else "menu_shop", (16, 16, 20))
        bank, party = self._bank()
        player = self.state_manager.player
        if bank is None or player is None:
            self.renderer.draw_text(screen, "No vault here.", (40, 40), color=COLOR_RED)
            return

        name = getattr(self.banker, "name", None) or "MerchantTusk"
        kit.panel(screen, VAULT, "vault")
        kit.panel(screen, SATCHEL, "satchel")
        r = kit.heading(self.renderer, screen, name, (22, 20))
        greet = getattr(self.banker, "greeting", "")
        if greet:
            self.renderer.draw_text(screen, self.renderer.truncate(f'"{greet}"', 660), (r.right + 24, 32), color=kit.CREAM_DIM)
        purse = party.get_currency_string() if party and hasattr(party, "get_currency_string") else ""
        pic = kit.piece("purse", (24, 27))
        if pic is not None:
            screen.blit(pic, (PLAYER_X + 272, PLAYER_Y - 80))
        self.renderer.draw_text_shadow(screen, purse, (PLAYER_X + 304, PLAYER_Y - 76), self.renderer.bold(16), color=kit.GILT)

        # --- tab strip
        real = self._real_bank()
        for i, r in enumerate(self.tab_rects):
            if self._cellar() is not None:
                if i < real.tabs_owned:
                    col = (70, 90, 130) if i == self.active_tab else COLOR_DARK_GRAY
                    self.renderer.draw_button(screen, r, real.tab_name(i), color=col)
                continue
            if i == GUILD_RECT:
                # Always there, never for sale - it is not the bank's to sell.
                col = (70, 90, 130) if self.active_tab == GUILD_TAB else COLOR_DARK_GRAY
                self.renderer.draw_button(screen, r, "Guild Bank", color=col)
                continue
            if real is None:
                continue
            if i > GUILD_RECT:
                k = i - GUILD_RECT - 1
                if k < getattr(real, "bonus_tabs", 0):
                    idx = real.tabs_owned + k
                    col = (70, 90, 130) if idx == self.active_tab else COLOR_DARK_GRAY
                    self.renderer.draw_button(screen, r, real.tab_name(idx), color=col)
                continue
            if i < real.tabs_owned:
                col = (70, 90, 130) if i == self.active_tab else COLOR_DARK_GRAY
                self.renderer.draw_button(screen, r, TAB_NAMES[i], color=col)
            elif i == real.tabs_owned:
                price = real.next_tab_price()
                self.renderer.draw_button(screen, r, f"Buy {gold_str(price)}", color=(110, 90, 40))
            else:
                # Locked tabs beyond the next one are drawn flat and unlabelled on purpose: a row of
                # padlocks with prices on them is a shop window, and this is a vault.
                kit.button(screen, r, "btn_off", 90)

        if self._chest_shown(party):
            self.renderer.draw_button(screen, self.chest_rect, "Atlas's Chest", color=(70, 90, 130) if self.active_tab == CHEST_TAB else COLOR_DARK_GRAY)
        elif self.active_tab == CHEST_TAB:
            self.active_tab = 0
            bank, party = self._bank()

        # --- the two grids
        shown = self._slots_shown()
        if self.active_tab not in (GUILD_TAB, CHEST_TAB) and self.active_tab >= len(bank.tabs):
            self.active_tab = 0                 # another save was loaded, with fewer tabs bought (a monkey, 24 Dec 2026)
        if self.active_tab == GUILD_TAB:
            g = get_guild_bank()
            header, sub = (f"Guild Bank  {g.used}/{g.capacity}",
                           "Shared by every character on this install.")
        elif self.active_tab == CHEST_TAB:
            header = f"Atlas's Chest  {len(bank.rows)}"
            sub = f"Page {bank.page + 1} of {bank.pages}. The wheel turns it." if bank.pages > 1 else "Gear goes back on by itself."
        else:
            used = sum(1 for s in bank.tabs[self.active_tab] if s is not None)
            header, sub = f"{bank.tab_name(self.active_tab)}  {used}/{SLOTS_PER_TAB}", None
        self.renderer.draw_text_shadow(screen, header, (BANK_X, BANK_Y - 31), self.renderer.bold(16), color=kit.GILT)
        if sub:
            self.renderer.draw_text(screen, sub, (BANK_X + 210, BANK_Y - 27),
                                    color=(140, 160, 200), size="small")
        for i, r in enumerate(self.bank_rects[:shown]):
            self._cell(screen, r, bank.get(self.active_tab, i))
        self._draw_filters(screen, bank, player)

        cap = getattr(player, "inventory_capacity", 16)
        self.renderer.draw_text(screen, f"Backpack  {len(player.inventory)}/{cap}",
                                (PLAYER_X, PLAYER_Y - 76), color=kit.CREAM, font_size=16)
        self.renderer.draw_button(screen, self.deposit_all_rect, "Deposit everything")
        from world import craftsman_codex, profession_manager
        codex = craftsman_codex.price(player)
        if codex is None:
            self.renderer.draw_button(screen, self.codex_rect, "Codex: every trade has room",
                                      color=(90, 90, 90))
        else:
            self.renderer.draw_button(screen, self.codex_rect,
                                      f"Craftsman Codex  {gold_str(codex)}", )
            if self.codex_rect.collidepoint(pygame.mouse.get_pos()):
                self.renderer.draw_text(screen, f"{craftsman_codex.BLURB} You have room for "
                                        f"{profession_manager.max_primary(player)}.",
                                        (self.codex_rect.x, self.codex_rect.y - 22), color=(200, 190, 150),
                                        size="small")
        for i, r in enumerate(self.player_rects):
            if i >= cap:
                break
            self._cell(screen, r, player.inventory[i] if i < len(player.inventory) else None, "leather")

        if not kit.seal(screen, self.close_rect):
            self.renderer.draw_button(screen, self.close_rect, "X")
        if self.message:
            self.renderer.draw_text_shadow(screen, self.message, (PLAYER_X, 640), self.renderer._get_font(None, 14), color=(170, 230, 150))

        self._tooltip(screen, bank, player)

    def _tooltip(self, screen, bank, player):
        if not self.hover:
            return
        side, i = self.hover
        if side == "bank" and self.active_tab == CHEST_TAB and bank.get(None, i) is not None:
            self.renderer.draw_text_shadow(screen, bank.waits(i), (BANK_X, self.filter_y + 34), self.renderer.bold(14), color=kit.GILT)
        item = bank.get(self.active_tab, i) if side == "bank" else (
            player.inventory[i] if i < len(player.inventory) else None)
        if item is None:
            return
        # the same card as in the bags: a vault that only gave a name and a level hid what a piece does (24 Dec 2026)
        cards = self.state_manager.states.get(GameState.INVENTORY)
        pos = pygame.mouse.get_pos()
        if getattr(item, "material_id", None):
            cards._draw_material_tooltip(screen, item, pos)
        elif getattr(item, "consumable_id", None):
            cards._draw_consumable_tooltip(screen, item, pos, player)
        else:
            cards._draw_item_tooltip(screen, item, pos, show_sell_price=True)

    def update(self, dt):
        pass
