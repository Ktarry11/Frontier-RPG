"""Co-op inspect, compare and leaderboards (ui/coop_inspect.py and the Co-op window's Leaderboard tab draw them).

Kyle's answers (claude/coop_design.md): inspect a friend's gear and recruits; compare achievements and collections
("Fuck yeah compare. People are competitive"); leaderboards. There are no recorded clear times anywhere in the game,
so speed runs wait until runs are timed.

STATS, for the leaderboard: level, achievement points, collection size, gold and deepest Unmapped depth. Everyone
sends theirs when they connect and then whenever they change (looked at every STATS_EVERY seconds). A friend's last
stats are kept on the friends list, so the board still shows them when they're offline.

INSPECT: ask a friend and their game answers with a card: what they and each of their recruits wear, their
achievement ids and points, their collection ids, and their stats. The card also carries their party as save data
("sheet"), so this game can show them on its own Character Sheet and Gear screen, look only (ui/coop_view.py). Nothing on a card can change anyone's game; it's
read and drawn, and checked on the way in (gear must build, ids are cut to what this game knows).
"""
import time

STATS_EVERY = 30.0
ASK_EVERY = 2.0            # one inspect request a friend every few seconds
MAX_IDS = 5000
PREFIX_ACH = "ach:"
MAX_SHEET = 600_000        # characters of save data; a party bigger than this is shown from the gear list alone
MAX_MEMBERS = 10


def _stats_of(sm):
    player = getattr(sm, "player", None)
    if player is None:
        return None
    party = sm.get_party() if hasattr(sm, "get_party") else None
    try:
        from world.achievements import score
        pts = score()[0]
    except Exception:                                        # noqa: BLE001
        pts = 0
    try:
        from entities.account_collection import get_collection
        col = sum(1 for k in get_collection().learned if not str(k).startswith(PREFIX_ACH))
    except Exception:                                        # noqa: BLE001
        col = 0
    try:
        from world.unmapped.curios import deepest
        depth = int(deepest() or 0)
    except Exception:                                        # noqa: BLE001
        depth = 0
    try:                                                     # your festival game bests (coop/festival.py)
        from world.town.games import bests
        fest = {g: {"shown": r.get("shown"), "seconds": r.get("seconds")} for g, r in bests().items()}
    except Exception:                                        # noqa: BLE001
        fest = {}
    try:                                                     # your speed run bests (world/speedruns.py)
        from world.speedruns import bests as _speed
        speed = {k: dict(v) for k, v in _speed().items()}
    except Exception:                                        # noqa: BLE001
        speed = {}
    return {"level": int(getattr(player, "level", 1) or 1), "cls": str(getattr(player, "char_class", "") or ""),
            "ach": int(pts), "col": int(col), "copper": int(getattr(party, "copper", 0) or 0), "depth": depth,
            "fest": fest, "speed": speed}


def _gear_of(member):
    from entities.equipment import EQUIPMENT_SLOTS
    from world.market import goods as G
    eq = getattr(member, "equipment", None)
    out = {}
    if eq is None:
        return out
    for slot in EQUIPMENT_SLOTS:
        if slot.startswith("bag"):
            continue
        it = eq.get_equipped(slot)
        if it is not None:
            try:
                out[slot] = G.pack(it)
            except Exception:                                # noqa: BLE001
                continue
    return out


def _sheet_of(player, members):
    """The party as save data, for the friend's own Character Sheet and Gear screen. None when it won't go."""
    import json
    out = []
    for m in [player] + members:
        try:
            out.append(m.to_dict())
        except Exception:                                    # noqa: BLE001
            if m is player:
                return None
    try:
        if len(json.dumps(out)) > MAX_SHEET:
            return None
    except (TypeError, ValueError):
        return None
    return out[:MAX_MEMBERS]


def card_of(sm):
    """This game's inspect card."""
    player = sm.player
    party = sm.get_party() if hasattr(sm, "get_party") else None
    members = [m for m in (getattr(party, "members", None) or []) if m is not player and
               not getattr(m, "_coop_owner", None)]
    try:
        from entities.account_collection import get_collection
        learned = list(get_collection().learned)
    except Exception:                                        # noqa: BLE001
        learned = []
    return {"name": player.name, "level": player.level, "cls": getattr(player, "char_class", ""),
            "race": getattr(player, "race", ""), "gear": _gear_of(player),
            "recruits": [{"name": getattr(m, "name", "?"), "cls": getattr(m, "char_class", ""),
                          "level": int(getattr(m, "level", 1) or 1), "gear": _gear_of(m)} for m in members[:9]],
            "ach": [k[len(PREFIX_ACH):] for k in learned if str(k).startswith(PREFIX_ACH)][:MAX_IDS],
            "col": [k for k in learned if not str(k).startswith(PREFIX_ACH)][:MAX_IDS],
            "stats": _stats_of(sm) or {}, "sheet": _sheet_of(player, members)}


def _clean_gear(gear):
    from entities.equipment import EQUIPMENT_SLOTS
    from world.market import goods as G
    out = {}
    if not isinstance(gear, dict):
        return out
    for slot, good in gear.items():
        if slot not in EQUIPMENT_SLOTS or not isinstance(good, dict) or not isinstance(good.get("data"), dict):
            continue
        try:
            G.unpack(good)
        except Exception:                                    # noqa: BLE001
            continue
        out[slot] = good
    return out


def _clean_stats(st):
    if not isinstance(st, dict):
        return {}
    out = {}
    for k in ("level", "ach", "col", "copper", "depth"):
        try:
            out[k] = max(0, int(st.get(k) or 0))
        except (TypeError, ValueError):
            out[k] = 0
    out["cls"] = str(st.get("cls") or "")[:30]
    fest = {}
    for g, r in (st.get("fest") or {}).items() if isinstance(st.get("fest"), dict) else ():
        if g in ("race", "archery", "cooking", "lanterns") and isinstance(r, dict):
            try:
                fest[g] = {"shown": float(r.get("shown")),
                           "seconds": float(r["seconds"]) if r.get("seconds") is not None else None}
            except (TypeError, ValueError):
                continue
    out["fest"] = fest
    from coop.speedruns import clean as _speed
    out["speed"] = _speed(st.get("speed"))
    return out


def clean_card(card):
    """A card from a friend, checked."""
    if not isinstance(card, dict):
        return None
    try:
        from world.achievements import get as ach_get
    except Exception:                                        # noqa: BLE001
        ach_get = None
    try:
        from world.collection import get_entry
    except Exception:                                        # noqa: BLE001
        get_entry = None
    ach = [str(a) for a in (card.get("ach") or [])[:MAX_IDS]]
    col = [str(c) for c in (card.get("col") or [])[:MAX_IDS]]
    if ach_get:
        ach = [a for a in ach if ach_get(a)]
    if get_entry:
        col = [c for c in col if get_entry(c)]
    try:
        level = max(1, int(card.get("level") or 1))
    except (TypeError, ValueError):
        level = 1
    recruits = []
    for r in (card.get("recruits") or [])[:9]:
        if isinstance(r, dict):
            try:
                lv = max(1, int(r.get("level") or 1))
            except (TypeError, ValueError):
                lv = 1
            recruits.append({"name": str(r.get("name") or "?")[:40], "cls": str(r.get("cls") or "")[:30],
                             "level": lv, "gear": _clean_gear(r.get("gear"))})
    return {"name": str(card.get("name") or "?")[:40], "level": level, "cls": str(card.get("cls") or "")[:30],
            "race": str(card.get("race") or "")[:30], "gear": _clean_gear(card.get("gear")), "recruits": recruits,
            "ach": ach, "col": col, "stats": _clean_stats(card.get("stats")), "sheet": _clean_sheet(card.get("sheet"))}


def _clean_sheet(sheet):
    """Save data for the look-only screens: a list of character dicts, or None. It's only ever rebuilt into copies
    that are drawn (ui/coop_view.py), and a member that won't rebuild is left out there."""
    if not isinstance(sheet, list) or not sheet:
        return None
    out = [m for m in sheet[:MAX_MEMBERS] if isinstance(m, dict) and isinstance(m.get("name"), str)]
    return out or None


class Profiles:
    def __init__(self, session):
        self.co = session
        self.sm = None
        self.stats = {}             # peer name -> stats, while they're here
        self.cards = {}             # peer name -> their last inspect card
        self.waiting = {}           # peer name -> when we asked
        self._mine = None
        self._at = 0.0
        session.handlers["stats"] = self._on_stats
        session.handlers["inspect_req"] = self._on_req
        session.handlers["inspect"] = self._on_card
        session.on_peer.append(self._on_peer)

    def bind(self, sm):
        self.sm = sm

    # ------------------------------------------------------------------ stats
    def mine(self):
        return self._mine or (_stats_of(self.sm) if self.sm is not None else None) or {}

    def tick(self, force=False):
        if not self.co.connected or self.sm is None:
            return
        now = time.monotonic()
        if not force and now - self._at < STATS_EVERY:
            return
        self._at = now
        st = _stats_of(self.sm)
        if st and (force or st != self._mine):
            self._mine = st
            self.co.send_all({"t": "stats", "s": st})

    def _on_peer(self, p):
        # someone new: they get our stats straight away
        self._at = 0.0
        if self._mine:
            self.co.send_to(p.id, {"t": "stats", "s": self._mine})

    def _on_stats(self, peer, msg):
        st = _clean_stats(msg.get("s"))
        self.stats[peer.name] = st
        try:
            from coop.friends import get_friends
            fr = get_friends()
            if fr.is_friend(peer.name):
                f = fr.friends[peer.name.lower()]
                if f.get("stats") != st:
                    f["stats"] = st
                    fr.save()
        except Exception:                                    # noqa: BLE001
            pass

    def board(self):
        """[(name, stats, here, me)] for everyone here and every friend with known stats."""
        rows = []
        me = self.mine()
        if me:
            rows.append((getattr(getattr(self.sm, "player", None), "name", "You"), me, True, True))
        here = {p.name.lower() for p in self.co.peers.values()}
        for p in self.co.peers.values():
            if p.name in self.stats:
                rows.append((p.name, self.stats[p.name], True, False))
        try:
            from coop.friends import get_friends
            for f in get_friends().listing():
                if f["name"].lower() not in here and f.get("stats"):
                    rows.append((f["name"], _clean_stats(f["stats"]), False, False))
        except Exception:                                    # noqa: BLE001
            pass
        return rows

    # ------------------------------------------------------------------ inspect
    def ask(self, peer):
        """Ask a friend for their card. A line to show, or None."""
        if not self.co.connected:
            return "You can only inspect friends in a co-op game."
        now = time.monotonic()
        if now - self.waiting.get(peer.name, 0) < ASK_EVERY:
            return None
        self.waiting[peer.name] = now
        if not self.co.send_to(peer.id, {"t": "inspect_req"}):
            return f"{peer.name} isn't here any more."
        return None

    def _on_req(self, peer, msg):
        if self.sm is None or getattr(self.sm, "player", None) is None:
            return
        self.co.send_to(peer.id, {"t": "inspect", "card": card_of(self.sm)})

    def _on_card(self, peer, msg):
        card = clean_card(msg.get("card"))
        if card is not None:
            self.cards[peer.name] = card
            self.waiting.pop(peer.name, None)
            if card.get("stats"):
                self._on_stats(peer, {"s": card["stats"]})


_PROFILES = None


def get_profiles():
    global _PROFILES
    from coop.session import get_session
    co = get_session()
    if _PROFILES is None or _PROFILES.co is not co:
        _PROFILES = Profiles(co)
    return _PROFILES


def compare(theirs, mine):
    """(only theirs, both, only mine) of two id lists."""
    a, b = set(theirs), set(mine)
    return sorted(a - b), sorted(a & b), sorted(b - a)
