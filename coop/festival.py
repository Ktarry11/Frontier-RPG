"""The festival games against your group (co-op #24, claude/coop_design.md).

Kyle, 20 Dec 2026: "Both can play same time, in same town..or different times.no restrictions. No prize other than
bragging. Only group Mates since you can see others scores in their town anyways".

So: the games run as they do solo, in your town or a friend's (world/town/games.py; in a friend's town you're up
against their town's best and there's no prize). Every go you finish is told to your group (fg {game, score, shown,
where, seconds, best}), and each game keeps your group mates' bests for the Festival board (the Leaderboard tab's
"Festival games", ui/coop_panel.py) and says so in chat when a mate beats your best. Your own bests ride on your
profile stats too (coop/profile.py "fest"), so a mate who joins later sees them.
"""

NAMES = {"race": "the footrace", "archery": "the archery", "cooking": "the cooking contest",
         "lanterns": "the lantern hunt"}


def show(game, shown, seconds=None):
    """A score in words for the board and chat."""
    if shown is None:
        return "-"
    if game == "race":
        pace = f"{shown * 100:.0f}% of par"
        return f"{seconds:.1f} s, {pace}" if seconds else pace
    if game == "lanterns":
        return f"{int(shown)} of 10"
    return f"{int(shown)} of 50"


def tell(game, score, shown, where, seconds, best):
    """Tell your group mates about a go you just finished."""
    from coop.group import get_groups
    g = get_groups()
    if not g.co.connected:
        return
    for p in g.mates():
        g.co.send_to(p.id, {"t": "fg", "game": game, "score": score, "shown": shown, "where": where,
                            "seconds": seconds, "best": bool(best)})


class Festival:
    def __init__(self, session, groups=None):
        self.co = session
        self._groups = groups          # injectable for tests (two games in one process)
        self.mates = {}                # {name: {game: {"shown", "seconds", "where"}}} from this session
        session.handlers["fg"] = self._on_score

    def _g(self):
        if self._groups is not None:
            return self._groups
        from coop.group import get_groups
        return get_groups()

    def _on_score(self, peer, msg):
        if peer.id not in {p.id for p in self._g().mates()}:
            return                              # group mates only (Kyle)
        game = str(msg.get("game") or "")
        if game not in NAMES:
            return
        try:
            shown = float(msg.get("shown"))
            secs = float(msg["seconds"]) if msg.get("seconds") is not None else None
        except (TypeError, ValueError):
            return
        from world.town.games import better, bests
        name = peer.name
        mine = self.mates.setdefault(name, {})
        if better(game, shown, (mine.get(game) or {}).get("shown")):
            mine[game] = {"shown": shown, "seconds": secs, "where": msg.get("where")}
        where = msg.get("where")
        own_word = {"male": "his", "female": "her"}.get(str(getattr(peer, "gender", "") or "").lower(), "their")
        place = ("in your town" if where and where.lower() == (self.co._name or "").lower()
                 else f"in {where}'s town" if where else f"in {own_word} own town")
        line = f"{name} finished {NAMES[game]} {place}: {show(game, shown, secs)}."
        own = (bests().get(game) or {}).get("shown")
        if own is not None and better(game, shown, own):
            line += f" That beats your best of {show(game, own, (bests().get(game) or {}).get('seconds'))}."
        elif msg.get("best"):
            line += f" That's {name}'s best yet."
        self.co._system(line)

    def board(self, my_name):
        """[(name, {game: best}, me)]: you and your group mates in the game now."""
        from world.town.games import bests
        rows = [(my_name, {g: r for g, r in bests().items()}, True)]
        stats = {}
        try:
            from coop.profile import get_profiles
            for name, st, _here, me in get_profiles().board():
                if not me:
                    stats[name.lower()] = st.get("fest") or {}
        except Exception:                       # noqa: BLE001
            pass
        for p in self._g().mates():
            got = {g: dict(r) for g, r in (stats.get(p.name.lower()) or {}).items() if g in NAMES}
            for g, r in self.mates.get(p.name, {}).items():
                if better(g, r["shown"], (got.get(g) or {}).get("shown")):
                    got[g] = dict(r)
            rows.append((p.name, got, False))
        return rows


def better(game, a, b):
    from world.town.games import better as _b
    return _b(game, a, b)


_FEST = None


def get_festival():
    global _FEST
    from coop.session import get_session
    co = get_session()
    if _FEST is None or _FEST.co is not co:
        _FEST = Festival(co)
    return _FEST
