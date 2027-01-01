"""A friend's own game paying itself for a group fight it took part in (coop/fight.py).

The fight ran in someone else's game. Here, in ours, the characters we sent come back as the fight left them (their
health, who went down). On a win, our game runs the same victory payout a solo fight runs (CombatEngine.
_resolve_victory), for our characters who fought, against the enemies that died: our quest kills and quest drops,
our reputation, coin, cloth and meat and leather, and XP worked out at our own party's level. Nothing about it is
shared or split, so a group never earns less than each of its players would alone (Kyle: "NEVER punish group
questing. Hard rule.").

Gear is the one thing held back: it comes from the fight host's drops by Need/Greed, so our own roll's gear is
taken out again. Recruits who stayed home while the others fought earn nothing, the same as on the fight host.
"""


def _gear(obj):
    """True for something you'd wear (Need/Greed's business), as opposed to a quest item, recipe, material or
    anything else a payout gives."""
    if getattr(obj, "recipe_id", None) or getattr(obj, "is_quest_item", False) or getattr(obj, "quest_id", None):
        return False
    try:
        from world.market import goods as G
        return G.kind_of(obj) == G.GEAR and bool(getattr(obj, "slot", None)) and \
            not getattr(obj, "bag_capacity", 0)
    except Exception:                                        # noqa: BLE001
        return False


def _spend(sm, ch, used):
    """The potions, food and bombs this character used in the fight (on the host's copy): our own stacks go down by
    the same, and an empty one leaves the bar and the bags."""
    for entry in used:
        try:
            where, index, n = str(entry[0]), int(entry[1]), int(entry[2])
        except (TypeError, ValueError, IndexError):
            continue
        bar = getattr(ch, "extra_slots" if where == "extra" else "hotbar", None)
        if not isinstance(bar, list) or not 0 <= index < len(bar) or n <= 0:
            continue
        item = bar[index]
        if item is None or not hasattr(item, "quantity"):
            continue
        if getattr(item, "storied", None):
            item.charges = max(0, int(item.charges) - n)
            continue
        item.quantity = max(0, int(item.quantity) - n)
        if item.quantity <= 0:
            bar[index] = None
            for holder in (ch, getattr(sm, "player", None)):
                for kept in (getattr(holder, "consumables", None), getattr(holder, "inventory", None)):
                    if isinstance(kept, list) and item in kept:
                        kept.remove(item)


def _monsters(sm, foes):
    from core.game_states import GameState
    zm = getattr(sm.states.get(GameState.OVERWORLD), "zone_manager", None)
    cm = getattr(zm, "creature_manager", None)
    out = []
    if cm is None:
        return out
    for f in foes:
        try:
            m = cm.spawn_creature(str(f.get("name")), level=int(f.get("lvl") or 1), zone_name=f.get("zone"))
        except Exception:                                    # noqa: BLE001
            m = None
        if m is None:
            continue
        m.is_boss = bool(f.get("boss")) or bool(getattr(m, "is_boss", False))
        m.location_type = f.get("where") or "open_zone"
        if f.get("summoned"):
            m.is_summoned = True
        # an Unmapped kill, dressed as the depth dressed it, so our own run pays it as theirs did (world/unmapped/run.loot)
        from coop.fight import UNMAPPED_MARKS
        for k, v in (f.get("um") or {}).items():
            if k in UNMAPPED_MARKS:
                setattr(m, k, v)
        out.append(m)
    return out


def settle(sm, guest, msg):
    """Apply the fight host's result to our own characters and pay ourselves. Returns [(text, colour)] to show."""
    WHITE, DIM, GOOD, BAD = (235, 235, 240), (170, 170, 185), (150, 225, 150), (235, 150, 120)
    lines = []
    result = msg.get("result")
    fought = []
    for c in msg.get("chars") or []:
        try:
            slot = int(c.get("slot"))
        except (TypeError, ValueError):
            continue
        if not 0 <= slot < len(guest.mine):
            continue
        ch = guest.mine[slot]
        _spend(sm, ch, c.get("used") or [])
        hp = max(0, int(c.get("hp") or 0))
        if c.get("alive") and c.get("f") is not None and getattr(ch, "health", 0):
            # level sync (coop/levelsync.py): the same share of our real health as they ended the fight with
            try:
                hp = max(1, int(round(ch.health * max(0.0, min(1.0, float(c["f"]))))))
            except (TypeError, ValueError):
                pass
        ch.current_health = min(int(getattr(ch, "health", hp) or hp), hp) if c.get("alive") else 0
        fought.append(ch)
    downed = [ch.name for ch in fought if not ch.is_alive()]
    if result == "won":
        lines.append(("You won the fight.", GOOD))
    elif result == "fled":
        lines.append((f"{guest.host_name}'s party got away.", WHITE))
    else:
        lines.append(("The group was defeated.", BAD))
        lines.append(("Everyone in the fight went down. Your party wakes at the spirit healer, and the defeat costs "
                      "the usual share of experience.", WHITE))
    if downed and result == "won":
        lines.append((f"Down: {', '.join(downed)}. They'll need a resurrection.", BAD))
    guest.wiped = result == "lost"
    if result != "won" or not fought:
        return lines

    party = sm.get_party()
    player = sm.player
    foes = _monsters(sm, msg.get("foes") or [])
    # A RAID'S KILL is on our own week too (world/raid.py). Beaten already this week: we helped, and there's nothing more in it
    spot = msg.get("raid") if isinstance(msg.get("raid"), dict) else None
    if spot:
        from world.raid import killed_this_week, raid_of_zone, record_key
        zone, key = str(spot.get("zone") or ""), str(spot.get("key") or "")
        rid = raid_of_zone(zone)
        if rid is not None and key:
            if key in killed_this_week(rid):
                lines.append(("You've already beaten this one this week, so there's nothing more in it for you.", DIM))
                from world.quest_manager import get_quest_manager
                for m in foes:                               # a quest still counts it ("NEVER punish group questing")
                    get_quest_manager().record_kill(m.name, msg.get("zone"), is_boss=bool(m.is_boss))
                party.restore_after_combat()
                sm.save_game()
                return lines
            for _kind, item in record_key(zone, key):
                if _kind == "part":
                    from world.raid import give_part
                    said = give_part(player, item)
                    if said:
                        lines.append((said, GOOD))
                elif item is not None and player.add_to_inventory(item):
                    lines.append((f"{item.name} drops for you. Learn it from your bags and the raid opens for all your "
                                  "characters.", GOOD))
    if not foes:
        lines.append(("No enemies here to be paid for.", DIM))
        return lines
    from combat.combat_engine import CombatEngine
    home = list(party.members)
    own = list(getattr(party, "_coop_home", None) or home)
    had_home = hasattr(party, "_coop_home")
    party._coop_home = own              # who sat the fight out still earns its experience (CombatEngine._resolve_victory)
    party.members = [ch for ch in fought if ch in own] or [player]
    try:
        eng = CombatEngine(player, foes[0], party=party, enemies=foes, zone=msg.get("zone"))
        for m in foes:
            m.current_health = 0
        eng._coop_guest = True
        eng._coop_side = msg.get("side") if isinstance(msg.get("side"), dict) else None
        before_log = len(eng.combat_log)
        before_bags = {id(i) for i in player.inventory}
        eng._resolve_victory()
        guest.paid_engine = eng
        held = [i for i in player.inventory if id(i) not in before_bags and _gear(i)]
        for it in held:
            player.inventory.remove(it)
        held_ids = {id(i) for i in held}
        for text in eng.combat_log[before_log:]:
            t = str(text)
            if any(getattr(i, "name", None) and i.name in t for i in held):
                continue                                     # our own gear roll: gear comes by Need/Greed
            lines.append((t, WHITE))
        eng.loot_gained = [i for i in eng.loot_gained if id(i) not in held_ids]
    finally:
        party.members = home
        if not had_home:
            del party._coop_home
    try:
        party.restore_after_combat()
    except Exception:                                        # noqa: BLE001
        pass
    try:
        sm.save_game()
    except Exception as exc:                                 # noqa: BLE001
        print(f"co-op payout save: {exc}")
    return lines
