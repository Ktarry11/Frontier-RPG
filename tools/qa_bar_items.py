"""Everything usable works, off the skills bar in a fight and out of the bags (1 Jan 2027). William clicked the Trogg's Throwing Stone on his bar and the game closed: the fight
hands an item who's in the party, and Storied items didn't take it. Kyle:
"Fix other on use items that'd follow similar paths." So this uses every Storied usable and every consumable in the game: from the number keys, from the
click-only slots, and from the bags with no fight on. A thing that's used up has to have done something, and a thing that won't work has to say so.

    SDL_VIDEODRIVER=dummy python3 tools/qa_bar_items.py
"""
import copy
import inspect
import json
import os
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
import pygame  # noqa: E402

pygame.init()
pygame.display.set_mode((1280, 720))
from shot_screen import StubSM  # noqa: E402
from entities.character import Character  # noqa: E402
from entities.consumable import Consumable  # noqa: E402
from entities.consumable_manager import get_consumable_manager  # noqa: E402
from entities.monster import Monster  # noqa: E402
from entities.party import Party  # noqa: E402
from ui.screens.combat_screen import CombatScreen  # noqa: E402
from ui.screens.inventory_screen import InventoryScreen  # noqa: E402
from world import storied  # noqa: E402
from world.creature_manager import CreatureManager  # noqa: E402
import world.storied_uses  # noqa: E402,F401

#: full energy is the one bar nobody here is short of
QUIET = {"horn_of_the_second_wind"}


def kinds(cls=Consumable):
    for sub in cls.__subclasses__():
        yield sub
        yield from kinds(sub)


def signatures():
    for sub in kinds():
        for name in ("can_use", "use"):
            want, got = (list(inspect.signature(getattr(c, name)).parameters) for c in (Consumable, sub))
            if [w for w in want if w not in got]:
                yield f"{sub.__name__}.{name} doesn't take {[w for w in want if w not in got]}"


def usables():
    for sid in storied.everything():
        it = storied.make(sid, 1)
        if isinstance(it, Consumable):
            yield sid, it
    m = get_consumable_manager()
    for cid in m.get_all_consumable_ids():
        it = m.get_consumable(cid)
        it.quantity = 2
        yield cid, it


def people():
    me, friend = (Character(name=n, char_class=c, level=60) for n, c in (("Kyle", "Priest"), ("Odd", "Paladin")))
    party = Party(me)
    party.members.append(friend)
    for m in (me, friend):
        m.current_health, m.current_mana, m.consumable_cooldown = m.health // 2, m.mana // 3, 0
    return me, friend, party


def state(party, foes=()):
    """Everything a used item could change."""
    out = [(f.current_health, len(f.active_effects or [])) for f in foes]
    for m in party.members:
        out += [m.current_health, m.current_mana, getattr(m, "current_energy", 0), sorted(str(getattr(e, "effect_id", e)) for e in m.active_effects or []),
                [str(getattr(m, b, None)) for b in ("guardian_buff", "battle_buff", "food_buff", "drink_buff", "ammo_buff", "oil_buff", "gadget_buff")],
                getattr(m, "beast_lure_seconds", 0), str(m.consumable_regen_active())]
    return out


def left(item):
    return item.charges if getattr(item, "storied", None) else item.quantity


def fight(item, where, cm):
    me, _friend, party = people()
    (me.hotbar if where == "bar" else me.extra_slots)[0] = item
    foe = cm.spawn_creature(FOE, level=60)
    sm = StubSM(me, party)
    sm.current_enemy, sm.current_enemies = foe, [foe]
    scr = CombatScreen(sm)
    scr._init_combat()
    surface = pygame.display.get_surface()
    scr.render(surface)
    for m in party.members:
        m.current_health, m.consumable_cooldown = m.health // 2, 0
    scr._acting_member = lambda: me
    scr.message_log.clear()
    was, had = state(party, [foe]), left(item)
    (scr._use_hotbar_slot if where == "bar" else scr._use_extra_slot)(0)
    if scr.targeting_mode:                                  # a bandage: put it on the first person offered
        scr._put_bandage_on((("hotbar" if where == "bar" else "extra"), 0), me, scr.targeting_valid_targets[0])
    scr.render(surface)
    return had - left(item), state(party, [foe]) != was, list(scr.message_log)


def bags(item):
    me, _friend, party = people()
    me.consumables.append(item)
    scr = InventoryScreen(StubSM(me, party))
    was, had = state(party), left(item)
    scr._use_consumable(me, item)
    return had - left(item), state(party) != was, [scr.equip_error] if scr.equip_error else []


def main():
    global FOE
    bad, seen = list(signatures()), {}
    cm = CreatureManager()
    Monster._creature_manager = cm
    FOE = sorted(cm.creatures)[0]
    things = list(usables())
    for name, item in things:
        for where in ("bar", "extra", "bags"):
            try:
                it = copy.deepcopy(item)
                spent, changed, said = bags(it) if where == "bags" else fight(it, where, cm)
            except Exception as e:                          # noqa: BLE001 - the whole point is that nothing gets out
                bad.append(f"{name} from the {where}: {type(e).__name__}: {e}")
                continue
            kind = item.consumable_type
            seen.setdefault((kind, where, spent, changed), []).append((name, (said or [""])[-1]))
            if spent and not changed and name not in QUIET:
                bad.append(f"{name} ({kind}) from the {where}: used up and nothing happened. It said {said}")
            if not spent and not said:
                bad.append(f"{name} ({kind}) from the {where}: nothing happened and nothing was said")
    if "-v" in sys.argv:
        for k, v in sorted(seen.items(), key=str):
            print(" ", *k, len(v), v[0])
    print(f"{len(things)} usable things, each tried three ways, {len(bad)} problems")
    print("\n".join("  " + b for b in bad[:40]))
    return 1 if bad or not things else 0


if __name__ == "__main__":
    sys.exit(main())
