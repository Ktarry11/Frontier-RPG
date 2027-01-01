"""
TalentScreen - display and interact with talent trees.
Shows hex grid, tier requirements, spendable points, and tooltips.
"""
import re

import pygame
from enum import Enum
from math import sqrt, cos, sin, pi
from ui import kit
from ui import backdrops as _bd

#: every link in a talent's words is this one color (Kyle, 30 Dec 2026: "One uniform colour though")
LINK = (122, 196, 255)
#: marks round a link while its line is being wrapped, and between its words
OPEN, CLOSE, GLUE = "\x02", "\x03", "\x1f"
#: how long somebody has to look at a talent before its box waits for the mouse, and how long it waits, in seconds
SETTLES, HOLD = 0.25, 0.7


def _bare(text):
    return text.replace(OPEN, "").replace(CLOSE, "").replace(GLUE, " ")



_TALENT_ICON_IDS = None


def _talent_icon_id(talent_id):
    """The art a talent names in its data (`icon_id`), else None (the helper then uses talent_id). Read from
    data/talents/*.json rather than the node, because a tree rebuilt from a save doesn't carry icon_id. Kyle,
    29 Nov 2026: "Bro we are missing a shit load of icons": 250 talents across 68 trees had art filed under their
    icon_id, and this screen only ever asked for talent_id, so they drew as blue squares."""
    global _TALENT_ICON_IDS
    if _TALENT_ICON_IDS is None:
        import glob as _glob
        import json as _json
        _TALENT_ICON_IDS = {}
        for path in _glob.glob("data/talents/*.json"):
            try:
                nodes = _json.load(open(path, encoding="utf-8")).get("nodes", [])
            except (OSError, ValueError):
                continue
            for n in (nodes if isinstance(nodes, list) else nodes.values()):
                if n.get("icon_id"):
                    _TALENT_ICON_IDS[n["talent_id"]] = n["icon_id"]
    return _TALENT_ICON_IDS.get(talent_id)

class TalentTreeScreen:
    """Display a talent tree with hex grid rendering and point spending."""
    
    def __init__(self, screen_width, screen_height, character, state_manager=None):
        """
        Args:
            screen_width, screen_height: pygame surface dimensions
            character: Character object with talent_trees dict
        """
        self.screen_width = screen_width
        self.screen_height = screen_height
        self.character = character
        # Needed so ESC / the Back button can transition. Previously this was
        # never passed in, so the ESC handler always found None and did
        # nothing - there was literally no way out of this screen.
        self.state_manager = state_manager
        self.tip_node, self.tip_box, self.tip_links = None, None, []      # the box that's up, and where its links are
        self.dwelt, self.hold = 0.0, 0.0
        # Themed fonts, not pygame's default - this screen builds its own
        # rather than using Renderer, so it would otherwise have been the one
        # screen the font swap missed. Sizes use the theme's width-matched
        # mapping (old default 20/24/28 -> Lora 14/17/20).
        from ui import theme
        self.font_small = pygame.font.Font(theme.FONT_REGULAR, 14)
        self.font_medium = pygame.font.Font(theme.FONT_REGULAR, 17)
        self.font_large = pygame.font.Font(theme.FONT_BOLD, 20)
        
        from ui.renderer import Renderer
        self.renderer = Renderer()
        # UI state
        self.current_tree_id = None  # Which tree we're viewing (e.g., "warrior_arms")
        self.selected_node = None  # Last clicked node
        self.hovered_node = None   # Node under the mouse right now
        self.scroll_offset_y = 0  # For scrolling the tree if needed
        
        # Hex grid rendering.
        # These are RECOMPUTED per-tree by _fit_layout() so the whole tree
        # always fits on screen. The old fixed values (radius 30, spacing 45,
        # center_y 150) placed tier 0 at y = 150 - 234 = -84, i.e. entirely
        # above the top of the window - that is why the tree looked cut off.
        self.hex_radius = 30
        self.hex_spacing = self.hex_radius * 1.5
        self.hex_spacing_x = self.hex_spacing
        self.hex_spacing_y = self.hex_spacing
        self.center_x = screen_width // 2
        self.center_y = 150

        # Layout margins for the fitted tree
        self.top_margin = 150     # room for title, points, tier reqs, tabs
        self.bottom_margin = 40   # room for the footer hint line

        # Spec tabs (one per tree the character owns) and Back button.
        self.tab_rects = []       # [(tree_id, rect), ...] rebuilt each render
        # Where ESC/Back returns to. The party screen overrides this when it
        # opens the screen for a companion.
        self.return_state = None
        # Transient "this tree is locked" notice.
        self.lock_message = None
        self.lock_message_timer = 0.0
        self.back_button = pygame.Rect(screen_width - 124, 12, 104, 36)
        # FREE FOR NOW, deliberately. Kyle: "We can start this as free so it's
        # easy to test combinations." When it stops being free this is where
        # the cost goes - the reset itself is already one call, so pricing it
        # later is a guard in _reset_all_talents and nothing else.
        self.reset_button = pygame.Rect(screen_width - 290, 12, 156, 36)
        
        # Colors
        self.color_bg = (20, 20, 30)
        self.color_hex_available = (70, 120, 180)  # Blue - can spend points
        self.color_hex_maxed = (100, 100, 100)  # Gray - already maxed
        self.color_hex_locked = (40, 40, 60)  # Dark - locked by tier
        self.color_hex_border = (150, 150, 150)
        self.color_connection = (100, 150, 200)
        self.color_text = (255, 255, 255)
        self.color_text_cost = (200, 200, 100)
    
    def set_current_tree(self, tree_id):
        """Switch to a different talent tree."""
        if self.character and tree_id in self.character.talent_trees:
            self.current_tree_id = tree_id
            self.selected_node = None
            self.hovered_node = None
            self._fit_layout()
    
    def is_tree_locked(self, tree_id):
        """
        True if this character may NOT spend points in `tree_id`.

        Companions are spec-locked: class and spec are fixed at recruitment
        and are their identity. Character.locked_spec held the tree_id all
        along, but nothing ever consulted it, so a Holy Priest companion
        could happily be respecced into Shadow. The player has no
        locked_spec and keeps all three trees.

        Asher is locked out of EVERY tree, including his own
        nominal locked_spec ("paladin_retribution") - unlike a normal
        recruit, his kit isn't "one tree's worth of normal Paladin
        talents", it's exactly two fixed, hand-authored abilities that
        never rank up and were never meant to interact with the talent
        system at all (see world/recruit_manager.py's _build_asher_kit).
        Kyle's spec was explicit: "You won't be able to change his
        equipment or his skills" - a spendable Retribution tree would
        still let a player boost his stats/passives even though his two
        abilities themselves can't change, which isn't what "can't
        change his skills" means here.
        """
        if not self.character:
            return False
        if getattr(self.character, "recruit_id", None) == "asher":
            return True
        locked = getattr(self.character, "locked_spec", None)
        if not locked:
            return False
        # A locked_spec naming a tree the character doesn't own would lock
        # them out of everything, so treat that as no lock at all.
        if locked not in getattr(self.character, "talent_trees", {}):
            return False
        return tree_id != locked

    def get_current_tree(self):
        """Get the currently displayed talent tree."""
        if not self.current_tree_id:
            return None
        return self.character.talent_trees.get(self.current_tree_id)
    
    def _fit_layout(self):
        """Scale and centre the hex grid so the entire tree fits on screen.

        Trees are 7 tiers deep and 4 columns wide. Rather than hardcoding a
        radius/spacing that only happens to fit one tree shape, this measures
        the actual hex coordinate extents of the current tree and derives the
        spacing that fills the available area, then centres it.

        This is what fixes the "talent tree is cut off" problem, and it keeps
        working if trees ever grow deeper or wider.
        """
        tree = self.get_current_tree()
        if not tree or not tree.nodes:
            return

        xs = [n.hex_x for n in tree.nodes.values()]
        ys = [n.hex_y for n in tree.nodes.values()]
        span_x = (max(xs) - min(xs)) or 1
        span_y = (max(ys) - min(ys)) or 1

        avail_w = self.screen_width - 120
        avail_h = self.screen_height - self.top_margin - self.bottom_margin

        # Horizontal and vertical spacing are fitted INDEPENDENTLY. Using a
        # single uniform spacing meant the tighter axis (vertical, since trees
        # are 7 tiers deep but only 4 columns wide) clamped both, leaving the
        # tree squeezed into a narrow column with most of the screen width
        # unused. Separate spacings let it fill the available area properly.
        self.hex_spacing_x = max(40, avail_w / (span_x + 1.6))
        self.hex_spacing_y = max(30, avail_h / ((span_y + 1.6) * 0.866))

        # Node radius is bounded by BOTH spacings so hexes never overlap on
        # either axis, with a floor that keeps the rank text legible.
        self.hex_radius = max(18, int(min(self.hex_spacing_x * 0.46,
                                          self.hex_spacing_y * 0.80)))

        # Kept in sync for any older code path still reading hex_spacing.
        self.hex_spacing = self.hex_spacing_x

        # Centre the actual coordinate range rather than assuming it is
        # symmetric around zero.
        mid_x = (max(xs) + min(xs)) / 2
        mid_y = (max(ys) + min(ys)) / 2
        self.center_x = self.screen_width // 2 - int(mid_x * self.hex_spacing_x)
        self.center_y = (self.top_margin + (self.screen_height - self.bottom_margin)) // 2 \
            - int(mid_y * self.hex_spacing_y * 0.866)

    def _hex_to_screen(self, hex_x, hex_y):
        """Convert hex grid coordinates to screen pixels."""
        # Offset-coordinate system for hex grids
        x = self.center_x + hex_x * getattr(self, "hex_spacing_x", self.hex_spacing)
        y = self.center_y + hex_y * getattr(self, "hex_spacing_y", self.hex_spacing) * 0.866
        return int(x), int(y)
    
    def _screen_to_hex(self, screen_x, screen_y):
        """Convert screen pixels to nearest hex grid coordinates (approximate).

        Kept for backward compatibility only. Click hit-testing now uses
        _node_at_pixel() instead - see that method for why.
        """
        x = (screen_x - self.center_x) / self.hex_spacing
        y = (screen_y - self.center_y) / (self.hex_spacing * 0.866)
        return round(x), round(y)

    def _node_at_pixel(self, tree, mouse_x, mouse_y):
        """Return the talent node whose rendered hex contains this pixel, or None.

        Replaces the old approach of rounding the mouse position to integer
        hex coordinates and requiring an exact == match against node.hex_x /
        node.hex_y. That forced every talent onto a tight integer lattice
        (any fractional or widely-spaced coordinate became unclickable),
        which is the real reason the trees had to be authored so cramped.

        Measuring actual pixel distance to each node's rendered centre lifts
        that restriction entirely - hex_x/hex_y can now be any value, so
        trees can be laid out with as much breathing room as the screen
        allows.
        """
        half = self._node_half()
        for node in tree.nodes.values():
            nx, ny = self._hex_to_screen(node.hex_x, node.hex_y)
            if abs(mouse_x - nx) <= half and abs(mouse_y - ny) <= half:
                return node
        return None
    
    def _node_half(self):
        """Half the side of a talent's square (Kyle, 30 Nov 2026: "rather than having odd shaped diamond we can do
        squares"). The hexes were squashed into diamonds by the separate x and y spacings."""
        return max(16, int(self.hex_radius * 0.9))

    def _draw_hex(self, surface, center_x, center_y, radius, color, border_color, border_width=2):
        """Draw a talent's square (the name is kept for every caller)."""
        half = self._node_half()
        rect = pygame.Rect(int(center_x - half), int(center_y - half), half * 2, half * 2)
        kit.slot(surface, rect.inflate(8, 8), "velvet" if color != self.color_hex_locked else "steel")
        if color == self.color_hex_available:
            glow = pygame.Surface(rect.inflate(20, 20).size, pygame.SRCALPHA)
            for i, a in enumerate((26, 44, 70)):
                pygame.draw.rect(glow, (120, 180, 255, a), glow.get_rect().inflate(-4 * i, -4 * i), 3, border_radius=8)
            surface.blit(glow, rect.inflate(20, 20))

    def _get_node_color(self, node, tree, available_points):
        """Determine hex color based on node state."""
        total_spent = tree.total_points_spent()
        can_spend_in_tier = tree.can_spend_in_tier(node.tier, total_spent)
        
        if node.points_spent >= node.max_points:
            # Maxed out
            return self.color_hex_maxed
        elif not can_spend_in_tier:
            # Locked by tier requirement
            return self.color_hex_locked
        elif available_points > 0:
            # Can spend points
            return self.color_hex_available
        else:
            # No points available but not maxed
            return self.color_hex_locked
    
    def handle_click(self, mouse_x, mouse_y):
        """Handle mouse click on hex grid, spec tabs, or the Back button."""
        # Back button first - it sits above everything else.
        if self.back_button.collidepoint(mouse_x, mouse_y):
            self._close()
            return

        if self.character is None:               # opened with nobody chosen: only Back does anything
            return

        if self.reset_button.collidepoint(mouse_x, mouse_y):
            self._reset_all_talents()
            return

        # Spec tabs: switching trees is how a Shaman gets from Elemental to
        # Enhancement/Restoration. Previously the screen opened on whichever
        # tree happened to be first in the dict and there was no way to
        # change it, so every class was locked to one spec's tree.
        for tree_id, rect in self.tab_rects:
            if rect.collidepoint(mouse_x, mouse_y):
                self.set_current_tree(tree_id)
                return

        tree = self.get_current_tree()
        if not tree:
            return
        
        # Find which hex was clicked (pixel-accurate, see _node_at_pixel)
        clicked_node = self._node_at_pixel(tree, mouse_x, mouse_y)
        if clicked_node is not None and self.tip_node is not None and self.hovered_node is self.tip_node is not clicked_node and self.tip_box.collidepoint(mouse_x, mouse_y):
            return                                          # it's under the box that's up, where nobody can see it
        
        if not clicked_node:
            self.selected_node = None
            return
        
        self.selected_node = clicked_node
        
        # Try to spend a point
        total_spent = tree.total_points_spent()
        can_spend_in_tier = tree.can_spend_in_tier(clicked_node.tier, total_spent)
        available_points = self.character.talent_points_available
        
        if self.is_tree_locked(self.current_tree_id):
            self.lock_message = (
                f"{self.character.name} is locked to "
                f"{self._locked_spec_label()} and cannot spend here.")
            self.lock_message_timer = 3.0
            return

        # Character.spend_talent_point owns the rule now - the rank, the point, the stat
        # recalculation and the two talent syncs have to happen together, and when that was
        # written out here it was only true for a human clicking. It re-checks the tier gate and
        # the max rank itself, so the checks above remain only to decide what to print.
        if self.character.spend_talent_point(self.current_tree_id, clicked_node.talent_id):
            print(f"✅ Spent point in {clicked_node.name}. Points available: {available_points - 1}")
        else:
            print(f"❌ Cannot spend point: tier_locked={not can_spend_in_tier}, maxed={not clicked_node.can_spend_point()}, points={available_points}")
    
    def handle_right_click(self, mouse_x, mouse_y):
        """Handle right-click to refund a point."""
        tree = self.get_current_tree()
        if not tree:
            return
        
        if self.is_tree_locked(self.current_tree_id):
            # Refunds are blocked too. Allowing them would let you drain a
            # companion's locked tree into a pool spendable nowhere, which is
            # strictly worse than not touching it.
            return

        clicked_node = self._node_at_pixel(tree, mouse_x, mouse_y)
        if clicked_node is not None and self.tip_node is not None and self.hovered_node is self.tip_node is not clicked_node and self.tip_box.collidepoint(mouse_x, mouse_y):
            return                                          # it's under the box that's up, where nobody can see it

        if clicked_node and clicked_node.points_spent > 0:
            clicked_node.refund_point()
            self.character.talent_points_available += 1
            self.character._recalculate_derived_stats()  # FIX: talent effects not applying without this
            # Refunding may take away a talent-granted ability the player
            # currently has queued on their hotbar - resync immediately,
            # same reasoning as the spend path above.
            self.character._sync_talent_unlocked_abilities()
            self.character._sync_talent_procs()
            print(f"✅ Refunded point from {clicked_node.name}. Points available: {self.character.talent_points_available}")
    
    def _reset_all_talents(self):
        """Refund every point this character has spent, across every tree.

        THIS GOES THROUGH THE SAME refund_point() AND RESYNC THE RIGHT-CLICK
        PATH USES, one node at a time, rather than zeroing points_spent and
        recomputing a total. A talent can grant an ability, place something on
        the hotbar, or register a proc, and a reset that only moved numbers
        would leave all of that behind - the character would keep abilities
        from talents they no longer have. _grant_talent_points is what decides
        the final pool, so the count cannot drift either.

        Locked trees are included ON PURPOSE, unlike a right-click refund. A
        companion's points were spent in their locked tree, so a reset that
        skipped locked trees could not reset a companion at all - which is
        most of what this button is for, now that a caught-up rehire arrives
        with forty of them.
        """
        refunded = 0
        for tree in self.character.talent_trees.values():
            for node in tree.nodes.values():
                while node.points_spent > 0:
                    node.refund_point()
                    refunded += 1
        self.character._grant_talent_points()      # single source of truth for the pool
        self.character._recalculate_derived_stats()
        self.character._sync_talent_unlocked_abilities()
        self.character._sync_talent_procs()
        self.lock_message = (f"Refunded {refunded} talent point{'s' if refunded != 1 else ''}."
                             if refunded else "No talent points spent.")
        self.lock_message_timer = 3.0      # seconds, matching the spend path above
        return refunded

    def handle_event(self, event):
        """Handle user input."""
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1:  # Left click
                self.handle_click(event.pos[0], event.pos[1])
            elif event.button == 3:  # Right click
                self.handle_right_click(event.pos[0], event.pos[1])
        elif event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                self._close()

    def _close(self):
        """
        Return wherever we were opened from - the character sheet for the
        player, the party screen when inspecting a companion. Hardcoding the
        character sheet dumped you onto the PLAYER's sheet after editing a
        companion's talents, which is disorienting.
        """
        from core.game_states import GameState
        destination = getattr(self, "return_state", None) or GameState.CHARACTER_SHEET
        self.return_state = GameState.CHARACTER_SHEET
        if self.state_manager:
            self.state_manager.transition_to(destination)

    def _locked_spec_label(self):
        """Display name of the character's locked spec ('Holy')."""
        locked = getattr(self.character, "locked_spec", None)
        tree = self.character.talent_trees.get(locked) if locked else None
        if tree is not None:
            return tree.spec_label
        return str(locked)
    
    def update(self, dt):
        """Track which talent the mouse is over so render() can tooltip it."""
        if self.lock_message_timer > 0:
            self.lock_message_timer -= dt
            if self.lock_message_timer <= 0:
                self.lock_message = None

        tree = self.get_current_tree()
        if not tree:
            self.hovered_node = None
            return
        mouse_x, mouse_y = pygame.mouse.get_pos()
        self.hovered_node = self._held(self._node_at_pixel(tree, mouse_x, mouse_y), (mouse_x, mouse_y), dt)

    def _held(self, node, mouse, dt):
        """The talent whose box is up. The box stays while the mouse goes over to a link in it, for HOLD seconds or for as long as it's on one, and
        then a talent underneath gets its turn. Only for a talent that somebody stopped at, so sweeping across the tree still flips from one to the next."""
        shown = self.hovered_node
        if node is shown and node is not None:
            self.hold = HOLD if self.dwelt >= SETTLES else 0.0
            self.dwelt += dt
            return node
        if shown is not None and shown is self.tip_node and self.tip_box is not None and self.tip_links:
            sx, sy = self._hex_to_screen(shown.hex_x, shown.hex_y)
            half = self._node_half()
            way = self.tip_box.union(pygame.Rect(sx - half, sy - half, 2 * half, 2 * half))
            if any(r.inflate(6, 4).collidepoint(mouse) for r, _ in self.tip_links):
                self.hold = HOLD
                return shown
            if way.collidepoint(mouse) and self.hold > 0:
                self.hold -= dt
                return shown
            if self.tip_box.collidepoint(mouse) and node is None:
                return shown
        self.dwelt = 0.0
        return node

    def render(self, surface):
        """Draw the talent tree screen."""
        tree = self.get_current_tree()
        if not tree:
            text = self.font_large.render("No talent tree loaded", True, self.color_text)
            surface.blit(text, (50, 50))
            return
        
        # Draw background
        _bd.fill(surface, _bd.class_bg(getattr(self.character, "char_class", "")), self.color_bg)

        # Recompute layout if it has not been fitted for this tree yet
        # (e.g. the tree was set directly rather than via set_current_tree).
        if not getattr(self, "_fitted_for", None) == self.current_tree_id:
            self._fit_layout()
            self._fitted_for = self.current_tree_id

        # Draw title
        # Name the character in the title. When this screen can be opened for
        # any party member, "Priest Holy Talent Tree" alone doesn't tell you
        # whose points you're about to spend.
        title_text = f"{tree.spec_label} Talent Tree"
        if getattr(self.character, "locked_spec", None):
            title_text = f"{self.character.name} - {title_text}"
        PANEL = pygame.Rect(8, 110, self.screen_width - 16, self.screen_height - 118)
        kit.panel(surface, PANEL, "stone", 0.5)
        _bd.through_panel(surface, PANEL, _bd.class_bg(getattr(self.character, "char_class", "")))
        kit.heading(self.renderer, surface, title_text, (22, 8), 25, wide=self.screen_width - 330)

        draw = self.renderer
        draw.draw_button(surface, self.reset_button, "Reset Talents", color=(200, 60, 50))
        draw.draw_button(surface, self.back_button, "Back")

        # Draw available points counter
        points_text = self.font_medium.render(
            f"Points to spend: {self.character.talent_points_available} of {self.character.level - 4}",
            True, self.color_text_cost
        )
        surface.blit(points_text, (24, 45))
        
        # Draw tier requirements
        steps = sorted(tree.tier_requirements.values())
        gaps = {b - a for a, b in zip(steps, steps[1:])}
        # in words (it said "Tier Requirements: T0:0 | T1:5 | T2:10": 26 Dec 2026)
        tier_text = f"Each row down opens with {gaps.pop()} more points in this tree." if len(gaps) == 1 else "Rows open as you put points in this tree."
        tier_surface = self.font_small.render(tier_text, True, (180, 180, 180))
        surface.blit(tier_surface, (points_text.get_width() + 50, 47))

        # Locked-tree notice, and the transient "can't spend here" message.
        if self.is_tree_locked(self.current_tree_id):
            note = self.font_small.render(
                f"Locked to {self._locked_spec_label()}. You can look but not spend.",
                True, (220, 160, 160))
            surface.blit(note, (self.screen_width - 24 - note.get_width(), 84))
        if self.lock_message:
            msg = self.font_medium.render(self.lock_message, True, (230, 120, 120))
            surface.blit(msg, (20, self.screen_height - 40))

        # Spec tabs - one per tree this character owns, showing points spent
        # in each so the player can see their build split at a glance.
        self.tab_rects = []
        tab_x = 34
        tab_y = 70
        tab_h = 48
        for tree_id, t in self.character.talent_trees.items():
            active, locked = tree_id == self.current_tree_id, self.is_tree_locked(tree_id)
            # Locked trees stay VIEWABLE (you should be able to read what a companion gave up) but are visibly greyed, so
            # it's obvious why clicking a talent does nothing.
            label = f"{t.spec_label} (locked)" if locked else f"{t.spec_label} ({t.total_points_spent()})"
            font = self.renderer.bold(14)
            rect = pygame.Rect(tab_x, tab_y, font.size(label)[0] + 64, tab_h)
            kit.tab(surface, rect, "leather", active)
            self.renderer.draw_text_shadow(surface, label, (rect.centerx, rect.y + 28), font, center=True,
                                           color=(150, 146, 146) if locked else (255, 244, 214) if active else kit.CREAM_DIM)
            self.tab_rects.append((tree_id, rect))
            # Advance by the rect's ACTUAL width - the locked label is longer
            # than the one tab_w was measured from, so using tab_w here would
            # overlap the next tab.
            tab_x += rect.width + 8
        
        # Draw connections first (so they appear behind hexes)
        for node in tree.nodes.values():
            screen_x, screen_y = self._hex_to_screen(node.hex_x, node.hex_y)
            for connected_id in node.connected_to:
                connected = tree.get_node(connected_id)
                if connected:
                    conn_x, conn_y = self._hex_to_screen(connected.hex_x, connected.hex_y)
                    lit = node.points_spent > 0 and connected.points_spent > 0
                    pygame.draw.line(surface, (10, 12, 22), (screen_x, screen_y + 1), (conn_x, conn_y + 1), 6)
                    pygame.draw.line(surface, (240, 204, 120) if lit else (126, 112, 80), (screen_x, screen_y), (conn_x, conn_y), 2)
        
        # Draw hexes and talents
        icon_helper = getattr(self.state_manager, "icon_ui_helper", None) if self.state_manager else None
        for node in tree.nodes.values():
            screen_x, screen_y = self._hex_to_screen(node.hex_x, node.hex_y)
            
            # Get color based on state
            hex_color = self._get_node_color(node, tree, self.character.talent_points_available)
            
            # Draw hex
            self._draw_hex(surface, screen_x, screen_y, self.hex_radius, hex_color, self.color_hex_border)

            # Real talent icon, sized to fit inside the hex, replacing the
            # old truncated name label ("Improved Wr." for "Improved
            # Wrath" - Kyle's "text constantly runs off the screen"
            # complaint applies exactly here). Falls back to the name
            # label only when no icon system or no real art is available,
            # so this degrades gracefully rather than going blank.
            icon_drawn = False
            if icon_helper is not None:
                icon_size = max(16, int(self.hex_radius * 1.3))
                icon_surface = icon_helper.get_ability_icon_surface(
                    {"ability_id": node.talent_id, "icon_id": _talent_icon_id(node.talent_id),
                     "effect_type": "buff"},
                    size=icon_size,
                )
                if icon_surface:
                    if hex_color == self.color_hex_locked and not node.points_spent:
                        icon_surface = icon_surface.copy()
                        icon_surface.fill((96, 96, 108, 255), special_flags=pygame.BLEND_RGBA_MULT)
                    icon_rect = icon_surface.get_rect(center=(screen_x, screen_y))
                    surface.blit(icon_surface, icon_rect)
                    icon_drawn = True

            if not icon_drawn:
                # Draw talent name (truncated for space)
                name_short = node.name[:12]
                if len(node.name) > 12:
                    name_short += "."
                name_text = self.font_small.render(name_short, True, self.color_text)
                name_rect = name_text.get_rect(center=(screen_x, screen_y - 5))
                surface.blit(name_text, name_rect)
            
            # Draw rank counter
            words = f"{node.points_spent}/{node.max_points}"
            ink = (255, 214, 110) if node.points_spent >= node.max_points else (150, 230, 140) if node.points_spent else (226, 220, 206)
            font = self.renderer.bold(11)
            chip = pygame.Rect(0, 0, font.size(words)[0] + 10, 16)
            chip.center = (screen_x + self._node_half() - 8, screen_y + self._node_half())
            pygame.draw.rect(surface, (10, 12, 24), chip, border_radius=4)
            pygame.draw.rect(surface, ink if node.points_spent else (104, 90, 62), chip, 1, border_radius=4)
            self.renderer.draw_text_shadow(surface, words, chip.center, font, color=ink, center=True)

        # Draw tooltip for selected node
        # Prefer the node under the cursor, falling back to the last clicked
        # one. Previously the tooltip only appeared after clicking, which
        # meant you had to spend a point to find out what a talent did.
        tooltip_node = self.hovered_node or self.selected_node
        if tooltip_node:
            self._draw_tooltip(surface, tooltip_node, tree)
        
        # Draw footer
        footer = "Left-click adds a point, right-click takes one back. Point at a blue name to see it."
        footer_text = self.font_small.render(footer, True, (150, 150, 150))
        surface.blit(footer_text, (self.screen_width - 24 - footer_text.get_width(), 88))
    
    def _wrap(self, text, max_width):
        """Word-wrap against this screen's own font_small, measured not guessed.

        This screen builds its fonts directly rather than going through Renderer,
        so it cannot use Renderer.wrap_text - measuring with a font you are not
        drawing with is how tooltips end up running off their boxes.
        """
        words = [w for w in (text or "").split(" ") if w]          # a skill's name is held together with GLUE, so it's never cut in two
        lines, cur = [], ""
        for w in words:
            trial = f"{cur} {w}".strip(" ")
            if self.font_small.size(_bare(trial))[0] <= max_width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
        return lines or [""]

    def _glued(self, line, but=()):
        """The line with every link in it (combat/talent_links.py) held together, so that a wrap can't split one."""
        from combat.talent_links import find
        for a, b, name in reversed(find(line, self.character, but)):
            line = line[:a] + OPEN + name.replace(" ", GLUE) + CLOSE + line[b:]
        return line

    def _row_of(self, line, ink, node, links=None):
        """A line of the description. In 5/10/15% the rank you have is gold, and what you'd get next is as bright as the rest. A skill or an effect that
        it names is a link (30 Dec 2026): LINK, underlined, and its place in the row goes in `links`."""
        from combat.talent_text import SLASHED
        out_bits = []
        for part in re.split(f"({OPEN}[^{CLOSE}]+{CLOSE})", line):
            if part.startswith(OPEN):
                out_bits.append((_bare(part), True))
            elif part:
                out_bits.append((part, False))
        if any(l for _, l in out_bits):
            drawn, x = [], 0
            for text, linked in out_bits:
                pic = self.font_small.render(text, True, LINK) if linked else self._row_of(text, ink, node)
                if linked:
                    pygame.draw.line(pic, LINK, (0, pic.get_height() - 2), (pic.get_width(), pic.get_height() - 2))
                    if links is not None:
                        links.append((pygame.Rect(x, 0, pic.get_width(), pic.get_height()), text))
                drawn.append((pic, x))
                x += pic.get_width()
            out = pygame.Surface((x, max(p.get_height() for p, _ in drawn)), pygame.SRCALPHA)
            for pic, at in drawn:
                out.blit(pic, (at, 0))
            return out
        bits, at = [], 0
        for m in SLASHED.finditer(line):
            steps = m[0].rstrip("%").split("/")
            if len(steps) != node.max_points:
                continue
            bits.append((line[at:m.start()], ink))
            for i, one in enumerate(steps):
                bits.append((one, kit.GILT if i == node.points_spent - 1 else (150, 156, 176) if node.points_spent and i < node.points_spent else ink))
                if i < len(steps) - 1:
                    bits.append(("/", (150, 156, 176)))
            at = m.end() - (1 if m[0].endswith("%") else 0)
        bits.append((line[at:], ink))
        drawn = [self.font_small.render(t, True, c) for t, c in bits if t] or [self.font_small.render(" ", True, ink)]
        if len(drawn) == 1:
            return drawn[0]
        out = pygame.Surface((sum(d.get_width() for d in drawn), drawn[0].get_height()), pygame.SRCALPHA)
        x = 0
        for d in drawn:
            out.blit(d, (x, 0))
            x += d.get_width()
        return out

    def _taught_ability(self, node):
        """The skill this node teaches, at the rank this character would have it, or None for an ordinary talent."""
        aid = (node.effects or {}).get("unlock_ability")
        if not aid:
            return None
        from combat.abilities import get_class_abilities
        ability = get_class_abilities(self.character.char_class).abilities.get(aid)
        if ability is not None:
            ability.refresh_rank_for_level(max(self.character.level, ability.ranks[0].get("level_req", 1)))
        return ability

    def _draw_tooltip(self, surface, node, tree):
        """Draw a tooltip for the selected node."""
        TOOLTIP_BODY_W = 360
        ranks = f"Rank {node.points_spent} of {node.max_points}"
        if (node.cost_per_point or 1) > 1:
            ranks += f", {node.cost_per_point} points each"
        tooltip_lines = [node.name, ranks]
        taught = self._taught_ability(node)
        if taught is not None:
            # THE SKILL ITSELF, with its cost, cooldown and numbers for this character (Kyle, 23 Dec 2026: "Also values. Like what % increase?").
            # The authored line on these nodes was a mood ("a wound that will not close") or a stale copy of the skill's own text.
            tooltip_lines.append(f"Teaches {taught.name}:")
            for line in taught.get_tooltip_lines(self.character)[1:]:
                tooltip_lines.extend(self._wrap(self._glued(line, (taught.name,)), TOOLTIP_BODY_W))
            from combat.talent_text import besides
            more = besides(node, self.character)
            if more:
                tooltip_lines.append("The talent also does this:")
                for line in more:
                    tooltip_lines.extend(self._wrap(self._glued(line), TOOLTIP_BODY_W))
        else:
            # said once, with every rank's number in it (combat/talent_text.py; Kyle, 24 Dec 2026, on Blood Craze giving its chance
            # four times: "How can we deal with this redundancy")
            from combat.talent_text import affects, lines as talent_says, not_yet
            for line in [*talent_says(node, self.character), affects(node, self.character), not_yet(node, self.character)]:
                if line:
                    tooltip_lines.extend(self._wrap(self._glued(line), TOOLTIP_BODY_W))
        required, current = tree.tier_requirements.get(node.tier, 0), tree.total_points_spent()
        locked = current < required
        if locked:
            tooltip_lines.append(f"Needs {required} points in {tree.spec_label} ({current} spent)")

        # beside the talent it's about, on whichever side has room, so the tree stays in view (24 Dec 2026: it used to lie across
        # the middle of the tree wherever you pointed)
        title = self.renderer.bold(16)
        texts = [title.render(tooltip_lines[0], True, kit.GILT)]
        rows = tooltip_lines[1:]
        found = [[] for _ in rows]
        texts += [self._row_of(line, kit.WARN if locked and n == len(rows) - 1 else kit.CREAM_DIM if n == 0 else kit.CREAM, node, found[n])
                  for n, line in enumerate(rows)]
        box = pygame.Rect(0, 0, max(t.get_width() for t in texts) + 26, sum(t.get_height() for t in texts) + 22)
        x, y = self._hex_to_screen(node.hex_x, node.hex_y)
        gap = self._node_half() + 14
        box.topleft = (x + gap, y - 30)
        if box.right > self.screen_width - 12:
            box.right = x - gap
        box.clamp_ip(pygame.Rect(12, 12, self.screen_width - 24, self.screen_height - 24))
        kit.tip(self.renderer, surface, box)
        y = box.y + 10
        self.tip_node, self.tip_box, self.tip_links = node, box, []
        for n, text_surface in enumerate(texts):
            surface.blit(text_surface, (box.x + 13, y))
            if n:
                self.tip_links += [(r.move(box.x + 13, y), name) for r, name in found[n - 1]]
            y += text_surface.get_height()
        name = next((name for r, name in self.tip_links if r.inflate(4, 2).collidepoint(pygame.mouse.get_pos())), None)
        if name:
            self._draw_card(surface, name, box)

    def _draw_card(self, surface, name, beside):
        """The card of the skill or effect under the mouse, next to the talent's own box."""
        from combat.talent_links import card
        said = card(name, self.character)
        texts = [self.renderer.bold(16).render(said[0], True, LINK)]
        for line in said[1:]:
            texts += [self.font_small.render(row, True, kit.CREAM) for row in self._wrap(line, 340)]
        box = pygame.Rect(0, 0, max(t.get_width() for t in texts) + 26, sum(t.get_height() for t in texts) + 22)
        box.topleft = (beside.right + 8, beside.y)
        if box.right > self.screen_width - 12:
            box.right = beside.x - 8
        if box.x < 12:                                      # no room on either side: under it, or over it
            box.topleft = (beside.x, beside.bottom + 8 if beside.bottom + 8 + box.h < self.screen_height - 12 else beside.y - box.h - 8)
        box.clamp_ip(pygame.Rect(12, 12, self.screen_width - 24, self.screen_height - 24))
        kit.tip(self.renderer, surface, box)
        y = box.y + 10
        for t in texts:
            surface.blit(t, (box.x + 13, y))
            y += t.get_height()
