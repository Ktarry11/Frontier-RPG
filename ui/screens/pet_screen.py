"""
Pet summon screen. Shared by Hunter (taming) and Warlock (summoning) - both
just show a different filtered list from combat/pet_templates.py, per
entities/pet.py's design note that acquisition flavor differs but the
underlying mechanic (Character.summon_pet) is identical either way.

Real WoW treats pet summon/tame as an out-of-combat action, so this is a
standalone screen (like Talents or the Character Sheet) rather than a
combat-panel widget - there's no need to fight for hotbar/combat-screen
space for something you do between fights, not mid-turn.
"""
import pygame
from ui.renderer import Renderer
from ui.screens.base_screen import BaseScreen
from config import SCREEN_WIDTH, SCREEN_HEIGHT, COLOR_WHITE, COLOR_GOLD, COLOR_GREEN, COLOR_RED, COLOR_DARK_GRAY
from ui import kit
from ui import backdrops as _bd


class PetScreen(BaseScreen):
    def __init__(self, state_manager):
        super().__init__(state_manager)
        self.character = None  # set by whatever transitions here (party screen, overworld)
        self._row_rects = []

    def _pet_type_for_class(self, char_class):
        # Compared against the DISPLAY name while char_class holds the id, so every
        # branch fell through to None and this screen offered nobody a pet at all.
        # Seventh instance of the same mismatch - see core/class_names.py.
        from core.class_names import class_key
        from combat.pet_templates import PET_TEMPLATES
        key = class_key(char_class)
        # pet_type in combat/pet_templates.py IS the class id - "necromancer",
        # "witch_hunter", "knight_of_xoroth" - so the roster answers this itself
        # and a hand-written branch per class can only fall behind it. It had:
        # three classes listed out of the THIRTEEN that have templates, so
        # Necromancer, Tinker, Witch Hunter, Reaper, Cultist, Felsworn, Knight
        # of Xoroth, Stormbringer, Barbarian and Ranger each had pets authored
        # and no way to reach them from here.
        #
        # (Primalist earns its own pet_type rather than sharing Hunter's Wolf:
        # Wildwalker's Spirit Beast Master "tames beasts like hunter, not
        # elementals" - Kyle, Oct 2026 - same flow, its own roster.)
        if any(t.get("pet_type") == key for t in PET_TEMPLATES.values()):
            return key
        return None

    def handle_event(self, event):
        if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            self._back()
            return

        if event.type == pygame.MOUSEBUTTONDOWN:
            for rect, callback in self._row_rects:
                if rect.collidepoint(event.pos):
                    callback()
                    return

    def _back(self):
        """Back to wherever this was opened from: the character sheet's button, or the overworld's G key."""
        from core.game_states import GameState
        back = getattr(self, "return_state", None) or GameState.OVERWORLD
        self.return_state = None
        self.state_manager.transition_to(back)

    def _pick(self, template_id):
        if self.character is None:
            return
        success, result = self.character.summon_pet(template_id)
        if success:
            self._back()
        # On failure, result is an error string - stay on this screen so
        # the (should-be-impossible-via-UI, but now actually enforced)
        # rejection is visible rather than silently doing nothing.

    @staticmethod
    def own_summons(char):
        """The character's own summon abilities from their kit (personal_*), learned ones only."""
        book = getattr(char, "ability_book", None)
        if book is None:
            return []
        return [a for a in book.get_all_abilities()
                if a.effect_type == "summon_pet" and str(a.ability_id).startswith("personal_")
                and getattr(a, "is_learned", True) and getattr(a, "summon_pet_template", None)]

    def _draw_fielded(self, screen, char, y):
        """Every pet this character has out right now, the primary and any extra ones."""
        pets = [p for p in (getattr(char, "all_pets", None) or []) if p is not None]
        if not pets:
            self.renderer.draw_text(screen, f"{char.name} has no pet out.", (40, y),
                                    color=kit.CREAM_DIM, font_size=16)
            return y + 24
        for p in pets:
            hp = f"  {int(p.current_health)}/{int(p.health)} health" if hasattr(p, "health") else ""
            self.renderer.draw_text(screen, f"Out now: {p.name}, level {p.level}{hp}", (40, y),
                                    color=COLOR_GREEN, font_size=16)
            y += 22
            if hasattr(p, "stat_card"):
                # its stats (Kyle, 1 Dec 2026: "Pets should have stats"), two lines under its name
                card = [(k, v) for k, v in p.stat_card() if k not in ("Health", "Hit")]
                half = (len(card) + 1) // 2
                for part in (card[:half], card[half:]):
                    self.renderer.draw_text(screen, "   ".join(f"{k} {v}" for k, v in part), (60, y),
                                            color=(185, 185, 195), font_size=13)
                    y += 18
                y += 4
        return y

    def _draw_own(self, screen, char, own, y):
        self.renderer.draw_text(screen, f"{char.name}'s own", (40, y), color=COLOR_GOLD, font_size=16)
        y += 24
        for a in own:
            rect = pygame.Rect(40, y, SCREEN_WIDTH - 80, 52)
            name = getattr(a, "pet_name", None) or a.name
            out = any(p is not None and p.name == name for p in (getattr(char, "all_pets", None) or []))
            kit.plate(screen, rect, (60, 50, 20) if out else (28, 28, 36), COLOR_GOLD if out else COLOR_WHITE, 2 if out else 1)
            self.renderer.draw_text(screen, name, (rect.x + 15, rect.y + 6), color=COLOR_WHITE, font_size=18)
            self.renderer.draw_text(screen, a._tooltip_description() if hasattr(a, "_tooltip_description") else a.description or "", (rect.x + 15, rect.y + 30),
                                    color=(185, 185, 195), font_size=13)
            if out:
                self.renderer.draw_text(screen, "Out", (rect.right - 100, rect.y + 8), color=COLOR_GOLD, font_size=14)
            else:
                self.renderer.draw_text(screen, "Summon", (rect.right - 110, rect.y + 8),
                                        color=COLOR_GREEN, font_size=14)
                self._row_rects.append((rect, lambda ab=a: self._pick_own(ab)))
            y += 60
        return y

    def _pick_own(self, ability):
        """Out of a fight it costs nothing, like a class pet picked from this screen."""
        if self.character is None:
            return
        name = getattr(ability, "pet_name", None) or None
        success, result = self.character.summon_pet(ability.summon_pet_template, name=name,
                                                    additional=getattr(ability, "additional_pet", False))
        if success:
            self._back()

    def render(self, screen):
        _bd.fill(screen, "wilds", (15, 15, 20))
        kit.panel(screen, pygame.Rect(8, 8, SCREEN_WIDTH - 16, SCREEN_HEIGHT - 16), "case", 0.5, clasp=False, sheer=60)
        char = self.character or getattr(self.state_manager, "player", None)

        kit.heading(self.renderer, screen, "Summon a Pet", (40, 28))
        self.renderer.draw_text(screen, "ESC to go back", (40, 65), font_size=14, color=kit.CREAM_DIM)

        if char is None:
            self.renderer.draw_text(screen, "No character selected.", (40, 100), color=COLOR_RED)
            return

        pet_type = self._pet_type_for_class(char.char_class)
        own = self.own_summons(char)
        self._row_rects = []
        y = self._draw_fielded(screen, char, 95)
        if own:
            # A RECRUIT'S OWN ANIMAL (Kyle, 1 Dec 2026: "we cant see pets for our party members ... Im trying to summon
            # Kashtan for Taras, cant see him"). Kashtan is Taras's kit ability, not a Witch Hunter template, so this
            # screen never offered him. Listed first, by the ability's own name and description.
            y = self._draw_own(screen, char, own, y + 10)
        if pet_type is None:
            if not own:
                self.renderer.draw_text(
                    screen, f"{char.char_class}s cannot summon pets.", (40, 100), color=COLOR_RED)
            return

        from combat.pet_templates import pets_for_class, PET_TEMPLATES
        available = pets_for_class(pet_type, char.level)
        available_ids = {tid for tid, _ in available}

        y = max(y + 15, 140)
        row_h = 60
        all_for_class = [(tid, t) for tid, t in PET_TEMPLATES.items() if t["pet_type"] == pet_type]
        all_for_class.sort(key=lambda pair: pair[1].get("level_req", 1))
        seen = set()                                    # a spell that calls three of the same thing is one line here (26 Dec 2026)
        all_for_class = [p for p in all_for_class if (p[1]["display_name"], p[1].get("level_req", 1)) not in seen and not seen.add((p[1]["display_name"], p[1].get("level_req", 1)))]

        for tid, template in all_for_class:
            unlocked = tid in available_ids
            rect = pygame.Rect(40, y, SCREEN_WIDTH - 80, row_h - 8)
            is_current = char.active_pet is not None and char.active_pet.template_id == tid

            if is_current:
                bg, border = (60, 50, 20), COLOR_GOLD
            elif unlocked:
                bg, border = (28, 28, 36), COLOR_WHITE
            else:
                bg, border = (18, 18, 18), (50, 50, 50)

            kit.plate(screen, rect, bg, border, 2 if is_current else 1)

            name_color = COLOR_WHITE if unlocked else (100, 100, 100)
            self.renderer.draw_text(screen, template["display_name"],
                                    (rect.x + 15, rect.y + 8), color=name_color, font_size=18)

            ability_names = ", ".join(a["name"] for a in template.get("abilities", []))
            self.renderer.draw_text(screen, ability_names,
                                    (rect.x + 15, rect.y + 32), color=kit.CREAM_DIM, font_size=13)

            if not unlocked:
                lvl = template.get("level_req", 1)
                self.renderer.draw_text(screen, f"Requires level {lvl}",
                                        (rect.right - 180, rect.y + 8), color=COLOR_RED, font_size=14)
            elif is_current:
                self.renderer.draw_text(screen, "Active", (rect.right - 100, rect.y + 8),
                                        color=COLOR_GOLD, font_size=14)
            else:
                self.renderer.draw_text(screen, "Summon", (rect.right - 110, rect.y + 8),
                                        color=COLOR_GREEN, font_size=14)
                self._row_rects.append((rect, lambda t=tid: self._pick(t)))

            y += row_h
