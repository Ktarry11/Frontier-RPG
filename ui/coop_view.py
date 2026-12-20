"""A co-op friend's characters on the game's own Character Sheet and Gear screen, look only.

Kyle, 19 Dec 2026: "same screens, same style...dont reinvent the wheel. co-op should allow solo or group play with no
visible differences." So inspecting a friend isn't a screen of its own: their inspect card carries their party as
save data (coop/profile.py), this builds copies of them, and the game's own CharacterSheetScreen and InventoryScreen
draw those copies exactly as they draw yours. Both screens have a look-only mode: Gear, the tabs, every card on
hover and Close work; nothing that would change a character is offered. The sheet's Compare button opens the
achievements and collection side by side (ui/coop_inspect.py), and its party buttons show each of their recruits.

The copies are throwaway: rebuilt from what the friend's game sent, drawn, and dropped when the view closes. They
never touch this game's party, bags or save.
"""
from core.game_states import GameState


class _Party:
    """Just what the two screens read from a party."""

    def __init__(self, members, copper):
        self.members = members
        self.bench = []
        self.copper = copper


class FriendView:
    """Stands in for the state manager under the two screens: `player` and `get_party()` are the friend's copies,
    the screens' own transitions move between the two (anything else closes the view), and everything else the
    screens reach for comes from the real game."""

    def __init__(self, sm, card):
        from entities.character import Character
        from ui.screens.character_sheet_screen import CharacterSheetScreen
        from ui.screens.inventory_screen import InventoryScreen
        self._sm = sm
        members = []
        for data in card.get("sheet") or []:
            try:
                members.append(Character.from_dict(data))
            except Exception:                                # noqa: BLE001 - a member that won't build is left out
                continue
        if not members:
            raise ValueError("no characters to show")
        self.members = members
        self.shown = members[0]
        self.party = _Party(members, int((card.get("stats") or {}).get("copper") or 0))
        self.owner = card.get("name") or members[0].name
        self.current = GameState.CHARACTER_SHEET
        self.states = {GameState.CHARACTER_SHEET: CharacterSheetScreen(self),
                       GameState.INVENTORY: InventoryScreen(self, icon_ui_helper=getattr(sm, "icon_ui_helper", None))}
        for s in self.states.values():
            s.view_only = True
        self.closed = False
        self.wants_compare = False

    def __getattr__(self, name):
        return getattr(self._sm, name)

    @property
    def player(self):
        """The one on the sheet while it's open; their leader on the Gear screen, whose bags the Gear screen shows
        for anyone in the party, exactly as yours does when you gear a recruit."""
        if self.current == GameState.CHARACTER_SHEET:
            return self.shown
        return self.members[0]

    # ------------------------------------------------------------------ what the screens call
    def get_party(self):
        return self.party

    def transition_to(self, state, *a, **k):
        if state in self.states:
            self.current = state
        else:
            self.closed = True

    def compare(self):
        self.wants_compare = True

    def show(self, member):
        """Their sheet for one of their party."""
        if member in self.members:
            self.shown = member

    def reopen(self):
        self.closed = False
        self.wants_compare = False
        self.shown = self.members[0]
        self.current = GameState.CHARACTER_SHEET

    # ------------------------------------------------------------------ driving it
    def handle_event(self, event):
        self.states[self.current].handle_event(event)

    def render(self, screen, dt=1 / 60):
        s = self.states[self.current]
        s.update(dt)
        s.render(screen)


class TradeView:
    """A friend's linked profession on the game's own Professions screen, look only. Stands in for the state manager
    the same way FriendView does: `player` is a stand-in for the friend who knows exactly the linked recipes at the
    linked skill and carries YOUR materials, so the counts on each recipe say what you have of it."""

    def __init__(self, sm, link, who):
        from entities.character import Character
        from coop.links import tier_for
        from ui.screens.professions_screen import CRAFT_TABS, ProfessionsScreen
        self._sm = sm
        prof = link["prof"]
        me = getattr(sm, "player", None)
        stand = Character(name=str(who or "Friend"), char_class=getattr(me, "char_class", "Warrior") or "Warrior",
                          level=getattr(me, "level", 1) or 1)
        stand.known_professions = [prof]
        stand.known_recipes = set(link.get("recipes") or ())
        stand.profession_skills = {prof: int(link.get("skill") or 0)}
        stand.profession_tiers = {prof: tier_for(link)}
        stand.materials = list(getattr(me, "materials", None) or [])
        self.player = stand
        self.party = _Party([stand], 0)
        screen = ProfessionsScreen(sm)
        screen.state_manager = self
        screen.icon_ui_helper = getattr(sm.states.get(GameState.PROFESSIONS), "icon_ui_helper", None) \
            if hasattr(sm, "states") else None
        screen.view_only = True
        screen.viewer = me
        screen.active_tab = next((k for k, v in CRAFT_TABS.items() if v[0] == prof), "overview")
        self.screen = screen
        self.closed = False

    def __getattr__(self, name):
        return getattr(self._sm, name)

    def get_party(self):
        return self.party

    def transition_to(self, state, *a, **k):
        self.closed = True

    def handle_event(self, event):
        self.screen.handle_event(event)

    def render(self, screen, dt=1 / 60):
        self.screen.update(dt)
        self.screen.render(screen)
