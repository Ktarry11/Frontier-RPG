"""Level sync in group fights (Kyle's answers, claude/coop_design.md: "Sync to the leader (higher players scale down
to the content)", and "synced down, you still get full rewards for your real level (grouping never worse than solo)").

Everyone in a group fight who is above the group leader's level fights at the leader's level. That's done with the
game's own Timewalking scaling (world/timewalking.apply and restore), so a synced character is exactly what a
timewalking one is: core stats for the lower level, talents cut back deepest first, every ability at the rank that
level allows (anything learned above it out of reach), and gear above that item level worn as a scaled copy, with
stronger gear still a little stronger. A save taken while synced writes the real character, as a timewalking one does.

Nobody is scaled up: a player under the leader's level fights at their own.

THE REWARDS ARE AT YOUR REAL LEVEL. The sync comes off before any game pays for the fight: on the fight host, first
thing in the victory payout (CombatEngine._resolve_victory); on a friend, the moment the result arrives, before their
own game pays them (coop/payout.settle). Health and mana carry over as the same share of the whole, so a character who
ends a fight at half health is at half their real health afterwards. So the XP, drops and reputation are exactly
what each player's own character would have had for those kills solo.

Only what this module scaled is put back by it (`_coop_synced`): a party already timewalking stays timewalking.
"""


def leader_level(co, leader_pid, host_player=None, joined=None):
    """The group leader's level, or None when it isn't known (no group, or the leader's game hasn't said)."""
    if not leader_pid:
        return None
    if leader_pid == getattr(co, "id", None):
        return int(getattr(host_player, "level", 0) or 0) or None
    if joined and leader_pid in joined and joined[leader_pid]:
        try:
            return int(joined[leader_pid][0].get("level") or 0) or None
        except (AttributeError, TypeError, ValueError):
            pass
    peer = (getattr(co, "peers", None) or {}).get(leader_pid)
    try:
        return int(getattr(peer, "level", 0) or 0) or None
    except (TypeError, ValueError):
        return None


def sync(chars, cap):
    """Bring everyone above `cap` down to it. Returns how many were scaled."""
    if not cap:
        return 0
    from world import timewalking as TW
    n = 0
    for c in chars:
        if c is None or getattr(c, "_coop_synced", False):
            continue
        try:
            if TW.apply(c, int(cap)):
                c._coop_synced = True
                n += 1
        except Exception as exc:                             # noqa: BLE001 - a character that won't scale fights as is
            print(f"co-op level sync: {getattr(c, 'name', '?')}: {exc}")
    return n


def unsync(chars):
    """Put back everyone this module scaled (and nobody else). Safe to call any number of times."""
    from world import timewalking as TW
    for c in chars or []:
        if c is not None and getattr(c, "_coop_synced", False):
            try:
                TW.restore(c)
            except Exception as exc:                         # noqa: BLE001
                print(f"co-op level sync: {getattr(c, 'name', '?')}: {exc}")
            c._coop_synced = False
