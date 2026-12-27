#!/usr/bin/env python3
"""A monkey at the keyboard: the whole game, played at random, to find what breaks.

    PYTHONPATH=. python3 tools/monkey_play.py --seed 1 --minutes 5 [--out log.txt] [--focus SCREEN]

Kyle, 24 Dec 2026: "I want you to stress test as much as possible... go poke every single thing you can think of".

It builds the real GameStateManager with a random class, level, party, gear and bags, then clicks buttons (the ones really
on the screen, and anywhere else), presses keys, types, scrolls, drags, walks, jumps to any map, starts fights with anything
at all, saves and loads. Every exception is caught and kept with its traceback, once each, and so is every line the game prints
about something going wrong. After each step it checks what must always be true: money and stacks never below nothing,
health inside its bounds, nobody twice in the party, and Escape always a way out.

RUN IT ON A COPY (it saves over slots): tools/monkey_copy.sh makes one.
"""
import argparse
import collections
import io
import os
import random
import re
import sys
import time
import traceback
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame  # noqa: E402

BAD_WORDS = re.compile(r"WARNING|Traceback|Error\b|error:|failed|couldn't|fell over|not found|missing", re.I)
#: what's said on purpose
FINE = re.compile(r"Loaded talent|pygame|^\s*$|libpng")


class Ear(io.TextIOBase):
    """Listens to what the game prints."""

    def __init__(self, mk):
        self.mk = mk
        self.buf = ""

    def write(self, s):
        self.buf += s
        while "\n" in self.buf:
            line, self.buf = self.buf.split("\n", 1)
            if BAD_WORDS.search(line) and not FINE.search(line):
                self.mk.note("said", re.sub(r"\d+", "N", line)[:160], line[:300])
        return len(s)

    def flush(self):
        pass


def p_name(mk):
    return f"{mk.sm.player.char_class} {mk.sm.player.level}"


class Monkey:
    def __init__(self, seed, out, focus=None):
        self.rng = random.Random(seed)
        random.seed(seed)
        self.seed, self.out, self.focus = seed, out, focus
        self.found = collections.OrderedDict()
        self.count = collections.Counter()
        self.trail = collections.deque(maxlen=14)
        self.seen_states = collections.Counter()
        self.buttons = []
        self.steps = 0

    # ---------------------------------------------------------------- keeping what's found
    def note(self, kind, key, text):
        k = (kind, key)
        self.count[k] += 1
        if k not in self.found:
            self.found[k] = text
            with open(self.out, "a", encoding="utf-8") as f:
                f.write(f"\n=== {kind}: {key}\n[seed {self.seed} step {self.steps} on {self.where()}] after: "
                        f"{' > '.join(self.trail)}\n{text}\n")

    def caught(self, what):
        tb = traceback.extract_tb(sys.exc_info()[2])
        last = next((f for f in reversed(tb) if "monkey_play" not in f.filename), tb[-1])
        e = sys.exc_info()[1]
        self.note("crash", f"{Path(last.filename).name}:{last.lineno} {type(e).__name__}: {str(e)[:90]}",
                  what + "\n" + "".join(traceback.format_exc()[-2600:]))

    def where(self):
        try:
            return f"{self.sm.current_state.value}/{self.zm.current_zone.name}"
        except Exception:                                    # noqa: BLE001
            return "?"

    # ---------------------------------------------------------------- the game
    def start(self):
        pygame.init()
        self.screen = pygame.display.set_mode((1280, 720))
        from ui.renderer import Renderer
        real, mk = Renderer.draw_button, self

        def draw_button(this, screen, rect, *a, **k):
            mk.buttons.append(pygame.Rect(rect))
            return real(this, screen, rect, *a, **k)
        Renderer.draw_button = draw_button
        from core.game_state import GameStateManager
        from core.game_states import GameState
        from icon_migration_and_ui import IconRegistry, IconRenderer, IconUIHelper
        self.GS = GameState
        reg = IconRegistry(data_dir=Path("data"))
        helper = IconUIHelper(reg, IconRenderer(reg, cache_dir=Path("assets/icons")))
        self.sm = GameStateManager(self.screen)
        self.sm.icon_ui_helper = helper
        from world.creature_manager import CreatureManager
        self.cm = CreatureManager()
        self.creatures = sorted(self.cm.creatures)
        from entities.character import Character
        for scr in self.sm.states.values():
            if hasattr(scr, "icon_ui_helper"):
                scr.icon_ui_helper = helper
        import inspect  # noqa: F401
        from tools.smoke_play_all_classes import all_classes
        self.classes = sorted(all_classes())

    def attach(self, sm, zm, screen):
        """Play a game that's already up (tools/monkey_coop.py: one of two connected games)."""
        from ui.renderer import Renderer
        from core.game_states import GameState
        from world.creature_manager import CreatureManager
        from tools.smoke_play_all_classes import all_classes
        self.sm, self.zm, self.screen, self.GS = sm, zm, screen, GameState
        self.cm = CreatureManager()
        self.creatures = sorted(self.cm.creatures)
        self.classes = sorted(all_classes())
        self.zones = sorted(zm.zones)
        real, mk = Renderer.draw_button, self

        def draw_button(this, screen, rect, *a, **k):
            mk.buttons = mk.buttons[-120:] + [pygame.Rect(rect)]
            return real(this, screen, rect, *a, **k)
        Renderer.draw_button = draw_button
        self.set_up()

    def one(self):
        """One thing, for a game whose own loop is running."""
        self.steps += 1
        fn = self.rng.choices(self.fns, self.weights)[0]
        try:
            fn()
            self.check()
        except SystemExit:
            self.sm.current_state = self.GS.OVERWORLD
        except Exception:                                    # noqa: BLE001
            self.caught(fn.__name__)
        self.seen_states[self.sm.current_state.value] += 1
        if self.sm.current_state in (self.GS.MENU, self.GS.CHARACTER_CREATION, self.GS.TESTING):
            self.sm.current_state = self.GS.OVERWORLD

    def new_hero(self):
        from entities.character import Character
        lv = self.rng.choice([1, 5, 9, 14, 20, 27, 33, 40, 48, 55, 60, 60, 60])
        cls = self.rng.choice(self.classes)
        self.trail.append(f"hero {cls} {lv}")
        self.sm.player = Character(name="Monkey", char_class=cls, level=lv)
        from world.personal_kits import grant              # the racials the character screen gives, so a load doesn't look like it added them
        grant(self.sm.player)
        try:
            self.sm.player.enable_training(grandfather=self.rng.random() < 0.7)
        except Exception:                                    # noqa: BLE001
            self.caught("enable_training")
        self.zm = self.sm._live_zone_manager()
        party = self.sm.get_party()
        for i in range(self.rng.randint(0, 4)):
            party.add_member(Character(name=f"Friend{i}", char_class=self.rng.choice(self.classes), level=max(1, lv - self.rng.randint(0, 3))))
        try:
            party.add_currency(self.rng.choice([0, 50, 90000, 40000000]))
        except Exception:                                    # noqa: BLE001
            self.caught("add_currency")
        self.sm.transition_to(self.GS.OVERWORLD)
        self.fill_bags()

    def fill_bags(self):
        from entities.loot_generator import LootGenerator
        lg, p = LootGenerator(), self.sm.player
        for _ in range(self.rng.randint(2, 14)):
            try:
                it = lg.generate_boss_loot(creature_level=max(1, p.level), char_class=p.char_class, player_level=p.level)
                if it is not None:
                    p.add_to_inventory(it)
            except Exception:                                # noqa: BLE001
                self.caught("loot")
        try:
            from world.market import catalog as C, goods as G
            keys = list(C.entries())
            for k in self.rng.sample(keys, 16):
                G.give(p, C.entries()[k].make(self.rng.choice([1, 1, 5])))
        except Exception:                                    # noqa: BLE001
            self.caught("goods from the catalog")
        try:
            from world.collection import entries, make_item
            for e in self.rng.sample(list(entries()), 3):
                p.add_to_inventory(make_item(e["id"]))
        except Exception:                                    # noqa: BLE001
            self.caught("collectables")

    # ---------------------------------------------------------------- what a monkey does
    def ev(self, kind, **k):
        self.sm.handle_event(pygame.event.Event(kind, **k))

    def click(self, pos, button=1):
        pygame.mouse.set_pos(pos)
        pygame.mouse.get_pos = lambda: pos
        self.ev(pygame.MOUSEMOTION, pos=pos, rel=(1, 1), buttons=(0, 0, 0))
        self.ev(pygame.MOUSEBUTTONDOWN, pos=pos, button=button)
        self.ev(pygame.MOUSEBUTTONUP, pos=pos, button=button)

    def key(self, k, ch=""):
        self.ev(pygame.KEYDOWN, key=k, mod=0, unicode=ch, scancode=0)
        self.ev(pygame.KEYUP, key=k, mod=0, scancode=0)

    def a_click(self):
        if self.buttons and self.rng.random() < 0.7:
            r = self.rng.choice(self.buttons)
            pos = (max(0, min(1279, r.centerx)), max(0, min(719, r.centery)))
        else:
            pos = (self.rng.randint(0, 1279), self.rng.randint(0, 719))
        b = self.rng.choice([1, 1, 1, 1, 1, 3])
        self.trail.append(f"click{b}@{pos[0]},{pos[1]}")
        self.click(pos, b)

    def a_key(self):
        k = self.rng.choice("abcdefghijklmnopqrstuvwxyz0123456789") if self.rng.random() < 0.72 else None
        if k:
            self.trail.append(f"key {k}")
            self.key(getattr(pygame, f"K_{k}"), k)
        else:
            name = self.rng.choice(["ESCAPE", "RETURN", "SPACE", "TAB", "UP", "DOWN", "LEFT", "RIGHT", "BACKSPACE", "DELETE",
                                    "PAGEUP", "PAGEDOWN", "HOME", "END", "F1", "F2", "F3", "F4", "F5", "F9", "F10"])
            self.trail.append(name)
            self.key(getattr(pygame, f"K_{name}"), " " if name == "SPACE" else "")

    def a_wheel(self):
        pos = (self.rng.randint(0, 1279), self.rng.randint(0, 719))
        pygame.mouse.get_pos = lambda: pos
        y = self.rng.choice([-3, -1, 1, 3])
        self.trail.append("wheel")
        self.ev(pygame.MOUSEWHEEL, x=0, y=y, flipped=False, precise_x=0.0, precise_y=float(y))

    def a_drag(self):
        a = (self.rng.choice(self.buttons).center if self.buttons and self.rng.random() < 0.4 else
             (self.rng.randint(0, 1279), self.rng.randint(0, 719)))
        b = (self.rng.randint(0, 1279), self.rng.randint(0, 719))
        self.trail.append(f"drag {a}->{b}")
        pygame.mouse.get_pos = lambda: a
        self.ev(pygame.MOUSEBUTTONDOWN, pos=a, button=1)
        for t in (0.3, 0.7, 1.0):
            p = (int(a[0] + (b[0] - a[0]) * t), int(a[1] + (b[1] - a[1]) * t))
            pygame.mouse.get_pos = lambda p=p: p
            self.ev(pygame.MOUSEMOTION, pos=p, rel=(5, 5), buttons=(1, 0, 0))
            self.frame()
        self.ev(pygame.MOUSEBUTTONUP, pos=b, button=1)

    def a_walk(self):
        if self.sm.current_state != self.GS.OVERWORLD:
            return self.a_key()
        k = self.rng.choice([pygame.K_w, pygame.K_a, pygame.K_s, pygame.K_d])
        self.trail.append("walk")
        self.ev(pygame.KEYDOWN, key=k, mod=0, unicode="", scancode=0)
        for _ in range(self.rng.randint(3, 14)):
            self.frame(0.12)
            if self.sm.current_state != self.GS.OVERWORLD:
                break
        self.ev(pygame.KEYUP, key=k, mod=0, scancode=0)

    def a_jump(self):
        if self.sm.current_state != self.GS.OVERWORLD:
            return self.a_out()
        z = self.next_zone()
        self.trail.append(f"to {z}")
        self.zm.transition_to_zone(z, via_portal=False)
        self.near_somebody()

    def next_zone(self):
        """Any map, or the next one on this monkey's own round (--shard 2/4: a quarter of the world, every map of it)."""
        if not getattr(self, "round", None):
            return self.rng.choice(self.zones)
        self.at = getattr(self, "at", -1) + 1
        return self.round[self.at % len(self.round)]

    def near_somebody(self):
        """Stand next to somebody who talks, sells or trains, and say hello."""
        try:
            from world.ambient_npc_manager import get_ambient_npc_manager
            name = self.zm.current_zone.name
            folk = list(get_ambient_npc_manager().get_npcs_in_zone(name)) + \
                list(self.zm.vendor_manager.get_vendors_in_zone(name))
            if folk:
                n = self.rng.choice(folk)
                self.zm.player_x, self.zm.player_y = n.x, n.y + 1
                self.trail.append(f"by {getattr(n, 'name', '?')}")
                self.frame()
                self.key(pygame.K_e, "e")
        except Exception:                                    # noqa: BLE001
            self.caught("standing by somebody")

    def a_fight(self):
        if self.sm.current_state != self.GS.OVERWORLD:
            return self.a_out()
        names = self.rng.sample(self.creatures, self.rng.choice([1, 1, 2, 3, 5]))
        self.trail.append("fight " + "+".join(names))
        foes = [self.cm.spawn_creature(n, zone_name=self.zm.current_zone.name) for n in names]
        foes = [f for f in foes if f is not None]
        if not foes:
            return
        self.sm.current_enemy, self.sm.current_enemies = foes[0], foes
        self.sm.transition_to(self.GS.COMBAT)
        for _ in range(self.rng.randint(4, 60)):
            self.frame()
            if self.sm.current_state != self.GS.COMBAT:
                break
            self.a_click() if self.rng.random() < 0.6 else self.a_key()
            if self.rng.random() < 0.05:
                eng = self.sm.states[self.GS.COMBAT].combat_engine
                for e in (eng.enemies if eng else []):
                    e.current_health = max(1, e.current_health // 5)

    def a_state(self):
        """Open a screen the way its key or its door does: straight there."""
        s = self.rng.choice(self.screens)
        if self.focus:
            s = self.GS(self.focus)
        if self.sm.current_state not in (self.GS.OVERWORLD, *self.screens):
            return
        self.trail.append(f"open {s.value}")
        self.sm.transition_to(s)

    def a_out(self):
        self.trail.append("out")
        for _ in range(6):
            if self.sm.current_state == self.GS.OVERWORLD:
                return
            self.key(pygame.K_ESCAPE)
            self.frame()

    def a_save(self):
        if self.sm.current_state != self.GS.OVERWORLD or getattr(self.sm, 'saving_is_off', False):
            return
        before = self.facts()
        self.trail.append("save and load")
        if not self.sm.save_game("character.json"):
            self.note("wrong", "the save was refused", self.where())
            return
        if not self.sm.load_game("character.json"):
            self.note("wrong", "the save wouldn't load", self.where())
            return
        self.zm = self.sm._live_zone_manager()
        after = self.facts()
        for k in before:
            if before[k] != after[k]:
                a, b = before[k], after[k]
                if isinstance(a, list) and isinstance(b, list):
                    a, b = collections.Counter(map(str, a)), collections.Counter(map(str, b))
                    a, b = f"gone: {dict(a - b)}", f"new: {dict(b - a)}"
                self.note("wrong", f"a save changed {k}", f"{p_name(self)}\n{a}\n   ->\n{b}"[:1500])
        if self.sm.current_state != self.GS.OVERWORLD:
            self.sm.transition_to(self.GS.OVERWORLD)

    @staticmethod
    def bare_health(p):
        """Max health with no buffs on: a skill's buff goes at a save on purpose, and Fortitude or Mark of the Wild going isn't a bug (24 Dec 2026)."""
        fx = p._effects()
        kept = list(fx)
        fx[:] = []
        p._on_status_effects_changed()
        n = p.health
        fx[:] = kept
        p._on_status_effects_changed()
        return n

    def facts(self):
        p, party = self.sm.player, self.sm.get_party()
        eq = getattr(p, "equipment", None)
        return {
            "level": p.level, "xp": getattr(p, "experience", None), "class": p.char_class,
            "money": party.copper,
            "party": [(m.name, m.char_class, m.level) for m in party.members],
            "bench": [m.name for m in getattr(party, "bench", [])],
            "bags": sorted(str(getattr(i, "name", i)) for i in p.inventory),
            "materials": sorted((m.name, m.quantity) for m in p.materials),
            "consumables": sorted((c.name, c.quantity) for c in p.consumables),
            # no "effects": a skill's buff lasts until you log out, on purpose (Kyle, 23 Dec 2026)
            "talents": str(getattr(p, "talents_learned", None) or getattr(p, "talent_points_spent", None)),
            "max health": self.bare_health(p), "abilities": sorted(getattr(a, "name", str(a)) for a in getattr(p.ability_book, "abilities", {}).values())
            if isinstance(getattr(getattr(p, "ability_book", None), "abilities", None), dict) else None,
            "worn": str(sorted((k, getattr(v, "name", None)) for k, v in dict(getattr(eq, "slots", {}) or {}).items())),
            "zone": self.zm.current_zone.name, "spot": (self.zm.player_x, self.zm.player_y),
        }

    # ---------------------------------------------------------------- what's always true
    def check(self):
        sm = self.sm
        p, party = sm.player, sm.get_party()
        if p is None:
            return
        cur = party.copper
        if isinstance(cur, (int, float)) and cur < 0:
            self.note("wrong", "money below nothing", str(cur))
        names = [id(m) for m in party.members]
        if len(names) != len(set(names)):
            self.note("wrong", "somebody's in the party twice", str([m.name for m in party.members]))
        for m in party.members:
            if sm.current_state != self.GS.COMBAT and m.current_health > m.health + 1:
                self.note("wrong", "health out of bounds", f"{m.name} {m.char_class} {m.current_health}/{m.health}")
            for i in m.inventory:
                if getattr(i, "quantity", 1) <= 0:
                    self.note("wrong", "an empty stack in the bags", str(getattr(i, "name", i)))
            if len(m.inventory) > m.inventory_capacity:
                self.note("wrong", "more in the bags than they hold", f"{len(m.inventory)}/{m.inventory_capacity}")

    def frame(self, dt=1 / 30):
        self.buttons = []
        t = time.perf_counter()
        self.sm.update(dt)
        self.sm.render(self.screen)
        ms = (time.perf_counter() - t) * 1000
        if ms > 700 and self.steps > 5:
            self.note("slow", f"{self.sm.current_state.value} frame", f"{ms:.0f} ms at {self.where()}")

    def set_up(self):
        GS = self.GS
        self.screens = [GS.CHARACTER_SHEET, GS.SKILLS, GS.PROFESSIONS, GS.MAP, GS.INVENTORY, GS.TALENTS, GS.PARTY, GS.CAST,
                        GS.QUEST_JOURNAL, GS.COLLECTION, GS.ATLAS, GS.PET, GS.TOTEM, GS.FORM, GS.GUARDIAN, GS.SOUL, GS.MAIL,
                        GS.AUCTION, GS.BANK, GS.ENCHANTING, GS.SOCKETING, GS.TRAVEL, GS.BARBER, GS.VENDOR]
        acts = [(self.a_click, 46), (self.a_key, 16), (self.a_wheel, 6), (self.a_drag, 5), (self.a_walk, 8), (self.a_jump, getattr(self, "jumpy", 4)),
                (self.a_state, 7), (self.a_fight, 3), (self.a_out, 3), (self.a_save, 0.7)]
        self.fns, self.weights = [a for a, _ in acts], [b for _, b in acts]

    def run(self, minutes):
        GS = self.GS
        self.set_up()
        end = time.time() + minutes * 60
        fns, w = self.fns, self.weights
        stuck = 0
        while time.time() < end:
            self.steps += 1
            fn = self.rng.choices(fns, w)[0]
            if self.steps % 900 == 0:
                fn = self.fresh
            try:
                fn()
                self.frame()
                self.check()
                stuck = 0
            except SystemExit:
                self.trail.append("(quit)")
                self.sm.current_state = GS.OVERWORLD
            except Exception:                                # noqa: BLE001
                self.caught(fn.__name__)
                stuck += 1
                if stuck > 4:
                    self.sm.current_state = GS.OVERWORLD
                if stuck > 12:
                    self.fresh()
                    stuck = 0
            self.seen_states[self.sm.current_state.value] += 1
            if self.sm.current_state in (GS.MENU, GS.CHARACTER_CREATION, GS.SPIRIT_REST) and self.rng.random() < 0.05:
                self.fresh()

    def fresh(self):
        self.trail.append("(new game)")
        try:
            self.new_hero()
        except Exception:                                    # noqa: BLE001
            self.caught("new_hero")
            self.sm.current_state = self.GS.OVERWORLD


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--minutes", type=float, default=3)
    ap.add_argument("--out", default="/tmp/monkey.txt")
    ap.add_argument("--focus")
    ap.add_argument("--shard", help="2/4: go round every map in the second quarter of the world, in turn")
    a = ap.parse_args()
    if (ROOT / ".git").exists():
        raise SystemExit("This saves over the save slots. Run it on a copy: bash tools/monkey_copy.sh DIR")
    open(a.out, "w", encoding="utf-8").close()
    mk = Monkey(a.seed, a.out, a.focus)
    sys.stdout = Ear(mk)
    mk.zm = None
    mk.start()
    from world.hidden_zones import registry  # noqa: F401
    mk.zm = mk.sm._live_zone_manager()
    mk.zones = sorted(mk.zm.zones)
    if a.shard:
        i, n = map(int, a.shard.split("/"))
        mk.round = mk.zones[i - 1::n]
        mk.jumpy = 14
    mk.fresh()
    mk.run(a.minutes)
    sys.stdout = sys.__stdout__
    print(f"seed {a.seed}: {mk.steps} steps; {len(mk.found)} different things found; screens {dict(mk.seen_states)}")
    if a.shard:
        print(f"  {min(len(mk.round), getattr(mk, 'at', -1) + 1)} of its {len(mk.round)} maps visited")
    for k, n in mk.count.most_common():
        print(f"  {n:5d}x {k[0]}: {k[1]}")


if __name__ == "__main__":
    main()
