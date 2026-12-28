"""
Party banter - companions saying things when something happens.

Kyle, 2026-10-28: "let's try to actually start the ability for party banter in towns if possible. We
have character portraits so it'll be fine... Players are real and need distinct personalities. We will
only have 24 now but eventually 50+ and each character has unique personality. Party banter maybe after
Dungeons, or if something goes on."

THE N-SQUARED TRAP, AND WHY THIS IS NOT PAIRWISE
------------------------------------------------
The obvious way to write banter is per PAIR: a line for Dan-and-Ama, another for Dan-and-Silas. That is
how most games do it and it is why most games ship banter for six companions and then stop. Twenty-four
characters is 276 pairs. Fifty is 1,225. Kyle has said 50+, so pairwise was dead before it started.

So lines are authored PER CHARACTER PER TRIGGER, which is linear. A beat is: something happens, one
companion says their own line about it, and sometimes a second companion answers with a line from their
OWN pool. Nobody's line is written for a specific partner.

THAT IS ALSO WHAT KEEPS THE LORE HONEST. Kyle, the same morning: "These people are all independent and
don't know each other." A line that says "Dan was right about the scaffolding" assumes Dan is here, that
they have met, and that there is a shared history. None of that is true. These are strangers who happen
to have been picked up by the same person, and the player is the only thing they have in common.

So the hard rule, enforced by tools/qa_banter.py rather than by good intentions:
    A LINE MAY NEVER NAME ANOTHER COMPANION, and may never imply a shared past with one.
(Wave 3, Nov 2026: once two recruits have actually travelled together they get to know each other,
in world/relationship_manager.py, with its own lines and its own rules. Those beats come through the
same panel. The lines in THIS file still never name anybody, because they're said in front of
whoever happens to be there.)
A line talks about the EVENT, about the speaker's own life, or to the player. Two strangers reacting to
the same dungeon is a real conversation and a more interesting one than two old friends performing a
rapport they were handed.

WHAT IT COSTS TO ADD A CHARACTER: one block of lines in data/banter/lines.json. No pair tables, no
matrix to backfill, nothing to touch in here.
"""
import json
import random
from pathlib import Path

DATA = Path(__file__).parent.parent / "data" / "banter" / "lines.json"

#: What can start a beat. Kyle named towns and dungeons; the rest are the moments that already exist in
#: the engine and are worth a reaction. Adding one is a key here plus lines in the data file.
TRIGGERS = (
    "town_arrive",      # walked into a town or city
    "dungeon_clear",    # left a dungeon after its boss went down
    "boss_down",        # a boss died
    "close_call",       # somebody survived a fight on almost nothing
    "zone_arrive",      # first time in a zone
)

#: A beat needs breathing room or it becomes wallpaper. Measured in seconds of play, not in events -
#: a player who clears three bosses in four minutes should not get three beats.
#: 150 was right when every eligible trigger fired; with TRIGGER_CHANCE gating on top of it the two
#: compounded and a measured 45-minute session produced five beats with a 28-minute silence in the
#: middle. That is not restraint, that is an empty party. 75 lets the chance table do the shaping.
BEAT_COOLDOWN = 120.0   # 75 until 26 Nov 2026: Kyle, "Talking should be something that should feel special"

#: And the same person should not be the voice of the party. Once someone speaks they go to the back
#: of the queue; this is how many OTHER speakers have to go before they come up again.
SPEAKER_COOLDOWN = 3

#: Chance a second companion answers. Not every beat is a conversation - a line that lands and then
#: silence is better than a guaranteed call-and-response, which is how banter starts sounding like a
#: sitcom.
REPLY_CHANCE = 0.45

#: How often a trigger actually gets a remark, once the cooldown has passed. Kyle, 30 Oct 2026:
#: "the characters don't always need to chat 24/7. But I don't want life to be boring."
#:
#: Without this the feature is CLOCKWORK: the cooldown elapses and then the very next event, always,
#: produces a line. Walk into four towns and you get four comments, evenly spaced, forever. That
#: reads as a system rather than as people.
#:
#: So the big moments nearly always land and the routine ones often pass in silence. You cleared a
#: dungeon or somebody nearly died - somebody says something. You walked into another town - maybe
#: not, and the silence is what makes the next remark worth hearing.
TRIGGER_CHANCE = {
    "dungeon_clear": 0.85,
    "close_call": 0.75,
    "boss_down": 0.50,
    "town_arrive": 0.55,
    "zone_arrive": 0.40,
    # one of the giants that walk has seen you, or given up on you (world/roaming.py)
    "giant_seen": 0.9,
    "giant_lost": 0.9,
}

#: Lines the player has heard lately, by text. A four-person party only has two or three lines for a
#: given trigger, so without this you hear the same sentence on your third town and the party stops
#: feeling alive - repetition is a far worse kind of boring than silence. Keeping the recent texts
#: out of the running makes a small pool feel several times larger.
LINE_MEMORY = 80


class BanterLine:
    """One authored line: who says it, what sets it off, and whether it answers or opens."""

    def __init__(self, recruit_id, trigger, text, kind="open", zone=None, topic=None):
        self.recruit_id = recruit_id
        self.trigger = trigger
        self.text = text
        self.kind = kind          # "open" starts a beat, "reply" answers one
        self.zone = zone          # optional: only in this zone
        #: Optional shared EARTH subject - "cities", "night_work", "the_cold". A reply carrying the
        #: same topic as the opener answers what was actually said instead of changing the subject.
        #: Kyle, 29 Oct 2026: "it'd be cool if Tarek mentions back home and kouroush mentions his
        #: time in egypt. Players are integrated from earth, all players are."
        #:
        #: This is how two strangers can have a real exchange without breaking the independence
        #: rule. They did not meet before and they have no history HERE - what they share is a
        #: planet. So a topical reply answers the SUBJECT and never names or addresses the speaker,
        #: which keeps qa_banter's no-naming check intact while making the beat feel pairwise.
        #:
        #: It stays linear, too. Topics are authored per character, not per pair: 44 companions is
        #: 946 pairs and Kyle has said 50+, so anything quadratic was dead before it started.
        self.topic = topic


class BanterBeat:
    """What the UI draws: lines with portraits, revealed one at a time, and how long it has left.

    Wave 3 conversations run to four, five or six lines, so each line waits for the one before it
    to be read: a short line gives the reply about two and a half seconds, a long one as long as it needs.
    The last line stays up long enough to read it too. One line on its own keeps the hold it was
    given, which is what every older caller expects."""

    def __init__(self, lines, hold=6.0):
        self.lines = lines        # [(recruit_id, speaker_name, text)]
        self.starts = [0.0]
        for _, _, text in lines[:-1]:
            self.starts.append(self.starts[-1] + read_time(text))
        if len(lines) <= 1:
            tail = max(hold, 1.5 + read_time(lines[0][2])) if lines else hold
        else:
            tail = max(4.0, 1.5 + read_time(lines[-1][2]))
        self.remaining = self.starts[-1] + tail
        self.elapsed = 0.0
        self.revealed = 1         # each reply appears once the line before it has been read

    def update(self, dt):
        self.remaining -= dt
        self.elapsed += dt
        self.revealed = max(self.revealed, sum(1 for s in self.starts if s <= self.elapsed))
        return self.remaining > 0


def read_time(text):
    """Seconds before the next line appears: long enough to read this one, never a wait."""
    return min(20.0, max(2.5, 1.5 + len(text) / 14))         # it was a 30th, and at most 6 seconds. Kyle, 27 Dec 2026: "i read fast and i missed half of what was said"


class BanterManager:
    def __init__(self):
        self.by_trigger = {}      # trigger -> [BanterLine]
        self.recent_speakers = []
        self.recent_lines = []
        self.current = None
        self.since_last_beat = BEAT_COOLDOWN   # so the first real event can speak
        # Seconds since the last PARTY SCENE (two recruits talking, world/relationship_manager.py), kept apart from
        # since_last_beat. Kyle, 4 Dec 2026: "text isnt appearing in overworld as my guys talk ... only when i give them
        # equipment". Scenes wait GAP (150 s) after the last one, but every gear thank-you, arrival line and ambient
        # remark reset that shared clock to zero, and two fights later the waiting scene was thrown out as stale. In
        # real play a scene almost never got its turn. Now only a scene restarts the scene clock.
        self.since_scene = 1e9
        self._load()

    def _load(self):
        try:
            raw = json.loads(DATA.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return
        for recruit_id, blocks in (raw.get("lines") or {}).items():
            for trigger, entries in blocks.items():
                for e in entries:
                    if isinstance(e, str):
                        e = {"text": e}
                    line = BanterLine(recruit_id, trigger, e["text"],
                                      e.get("kind", "open"), e.get("zone"), e.get("topic"))
                    self.by_trigger.setdefault(trigger, []).append(line)

    # ---------------------------------------------------------------- firing
    def update(self, dt):
        self.since_last_beat += dt
        self.since_scene += dt
        if self.current and not self.current.update(dt):
            ask = getattr(self.current, "ask", None)
            if ask and not getattr(self.current, "ask_taken", False):
                # they turned to the player and got nothing: they settle it themselves (world/conversations.py)
                try:
                    from world.conversations import get_conversations
                    cv = get_conversations()
                    if cv.pending_ask is ask:
                        cv.wallflower(ask)
                except Exception:
                    pass
            self.current = None
        if self.current is None:
            self._relationship_beat()

    def _relationship_beat(self):
        """Wave 3 (world/relationship_manager.py): when the panel is free, show the next thing two
        recruits said to each other. Those beats are queued by events, not rolled for here."""
        try:
            from world.bond_manager import get_bond_manager
            bm = get_bond_manager()
            lines = bm.rel.pop_beat(self.since_scene)
        except Exception:
            return
        if lines:
            # {player} in an argument that pulls the player in ("{player}, pray or patch?") is the hero's name, filled
            # the way the conversations fill it; it was shown raw
            try:
                pname = bm.rel.groups._player_name()
            except Exception:                      # noqa: BLE001
                pname = "friend"
            self.current = BanterBeat([(rid, bm.name_of(rid), "\"" + str(t).replace("{player}", pname) + "\"")
                                       for rid, t in lines], hold=6.0)
            self.since_last_beat = 0.0
            self.since_scene = 0.0
            ask = getattr(bm.rel, "last_ask", None)
            if ask:
                # an argument that pulls the player in (Kyle, 25 Nov 2026: "Diego says 'NAME - What do you think'
                # Then you can talk to diego and make a decision"): the beat stays up a while longer for the answer
                self.current.ask = ask
                self.current.remaining += 12.0
                from world.conversations import get_conversations
                get_conversations().pending_ask = ask

    #: the giants' lines with no map of their own were written for Un'Goro's two animals (tools/ungoro_banter.py)
    BEAST_MAPS = {"The Lakkari Basin", "The Terror Run", "Fire Plume Ridge"}

    #: maps where somebody in the party always speaks, and somebody always answers
    ALWAYS_SPEAK = {"The Quiet Azeroth"}

    def _elsewhere(self, line, zone):
        """A line that belongs to another map. A giant's line with no map belongs to Un'Goro's."""
        if not zone:
            return False
        if line.zone:
            return line.zone != zone
        return line.trigger in ("giant_seen", "giant_lost") and zone not in self.BEAST_MAPS

    def _eligible(self, trigger, party_ids, kind, zone=None, exclude=(), topic=None):
        out = []
        for line in self.by_trigger.get(trigger, []):
            if line.kind != kind or line.recruit_id not in party_ids:
                continue
            if line.recruit_id in exclude:
                continue
            if self._elsewhere(line, zone):
                continue
            if topic is not None and line.topic != topic:
                continue
            out.append(line)
        return out

    def _unheard(self, lines):
        """Drop lines the player has heard lately, unless that leaves nothing."""
        fresh = [x for x in lines if x.text not in self.recent_lines]
        return fresh or [x for x in lines if x.text not in self.recent_lines[-25:]]      # nothing new to say is a reason to say nothing

    def _pick_speaker(self, lines):
        """Prefer whoever has not spoken lately, so the party does not get a narrator.

        Falls back to the full pool when everyone is on cooldown, because with a small party that is
        the normal case and silence would read as the feature being broken. The ONE case it will not
        fall back on is repeating whoever just spoke - caught in testing, where a party in which only
        one member had a zone_arrive line heard that same person say that same sentence twice in a
        row. Returns None there and the beat is dropped; a companion who talks to themselves is worse
        than a quiet walk.
        """
        fresh = [x for x in lines if x.recruit_id not in self.recent_speakers[-SPEAKER_COOLDOWN:]]
        if fresh:
            return random.choice(fresh)
        last = self.recent_speakers[-1] if self.recent_speakers else None
        pool = [x for x in lines if x.recruit_id != last]
        return random.choice(pool) if pool else None

    def fire(self, trigger, party, zone=None, force=False):
        """Try to start a beat. Returns the BanterBeat, or None if nothing was said.

        Most calls return None and that is the design - this is wired to events that happen constantly
        and it has to stay quiet most of the time.
        """
        if self.current is not None:
            return None
        if not force and self.since_last_beat < BEAT_COOLDOWN:
            return None
        # the Quiet Azeroth: every recruit has something to say there, and somebody always says it (Kyle, 23 Dec 2026)
        always = trigger == "zone_arrive" and zone in self.ALWAYS_SPEAK
        if not force and not always and random.random() > TRIGGER_CHANCE.get(trigger, 0.5):
            # Stay quiet AND keep the cooldown running, so a skipped moment does not bank up into a
            # burst of three remarks the moment the dice finally land.
            return None
        # your own companions open; a co-op friend's characters standing in a group fight are theirs, not yours
        members = [m for m in (party.members if party else []) if getattr(m, "recruit_id", None)
                   and not getattr(m, "_coop_owner", None)]
        if not members:
            return None
        by_id = {m.recruit_id: m for m in members}
        # CO-OP (coop/banter.py): a group mate's companions in the same place can answer (Kyle, 19 Dec 2026: "Like
        # solo party. Sometimes but not spam")
        try:
            from coop.banter import crew_near
            friends = {rid: name for rid, name, _pid in crew_near(zone, party) if rid not in by_id}
        except Exception:                          # noqa: BLE001
            friends = {}
        answer_ids = set(by_id) | set(friends)

        def name_of(rid):
            return by_id[rid].name if rid in by_id else friends.get(rid, rid)

        openers = self._unheard(self._eligible(trigger, set(by_id), "open", zone))
        if not openers:
            return None
        # a line written for this very place comes before one that would do anywhere, while it's still fresh
        here = [x for x in openers if x.zone and x.text not in self.recent_lines]
        first = self._pick_speaker(here or openers)
        if first is None:
            return None
        beat = [(first.recruit_id, by_id[first.recruit_id].name, first.text)]

        if len(answer_ids) > 1:
            # A TOPICAL answer is the good case and is not left to the generic coin flip. When the
            # opener raised a shared Earth subject and somebody else in the party has a line on that
            # same subject, take it - that is the exchange Kyle asked for, and it is rare enough
            # already without a 45% gate on top of needing two matching lines in one party.
            second = None
            if first.topic:
                same = self._eligible(trigger, answer_ids, "reply", zone,
                                      exclude=(first.recruit_id,), topic=first.topic)
                if same:
                    second = self._pick_speaker(self._unheard(same))
            if second is None and (always or random.random() < REPLY_CHANCE):
                replies = self._eligible(trigger, answer_ids, "reply", zone,
                                         exclude=(first.recruit_id,))
                # An untopiced opener should not be answered by a line written to follow a specific
                # subject - that is how you get a reply about Cairo after a remark about the weather.
                replies = [r for r in replies if r.topic is None]
                # an answer written for this very place comes before one that would do anywhere
                replies = [r for r in replies if r.zone and r.text not in self.recent_lines] or replies
                if replies:
                    second = self._pick_speaker(self._unheard(replies))
            if second is not None:
                beat.append((second.recruit_id, name_of(second.recruit_id), second.text))

        for rid, _, txt in beat:
            self.recent_speakers.append(rid)
            self.recent_lines.append(txt)
        self.recent_speakers = self.recent_speakers[-12:]
        self.recent_lines = self.recent_lines[-LINE_MEMORY:]
        self.since_last_beat = 0.0
        self.current = BanterBeat(beat)
        if any(rid in friends for rid, _n, _t in beat):
            try:                                   # a friend's companion answered: their game shows it too
                from coop.banter import share
                share(beat, zone)
            except Exception:                      # noqa: BLE001
                pass
        return self.current

    def say(self, recruit_id, speaker_name, text, hold=6.0):
        """Put ONE scripted line in the banter panel, bypassing every gate above.

        fire() is deliberately a lottery - cooldown, per-trigger chance, "has this
        been heard" - because ambient chatter has to stay quiet most of the time.
        A scripted beat is the opposite: it is a specific character saying a
        specific thing at a specific moment (Asher refusing to leave the Coven),
        and a 45% coin flip deciding whether the player is told why their
        companion just vanished is not ambience, it is a bug. Does not touch
        recent_lines/recent_speakers either, so a scripted line never uses up a
        slot in the "don't repeat yourself" memory that ambient banter needs.
        """
        self.current = BanterBeat([(recruit_id, speaker_name, text)], hold=hold)
        self.since_last_beat = 0.0
        return self.current

    # ---------------------------------------------------------------- coverage
    def coverage(self):
        """{trigger: {recruit_id: (opens, replies)}} - what tools/qa_banter.py reports on."""
        out = {}
        for trigger, lines in self.by_trigger.items():
            per = {}
            for line in lines:
                o, r = per.get(line.recruit_id, (0, 0))
                per[line.recruit_id] = (o + (line.kind == "open"), r + (line.kind == "reply"))
            out[trigger] = per
        return out


_manager = None


def get_banter_manager():
    global _manager
    if _manager is None:
        _manager = BanterManager()
    return _manager


def reset_banter_manager():
    """Fresh state for a new character, same as the other per-run managers."""
    global _manager
    _manager = BanterManager()
    return _manager
