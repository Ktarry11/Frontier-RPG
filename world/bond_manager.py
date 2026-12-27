"""Recruit friendship: trust that grows over time, and a mood that decides whether they stay.

Design: claude/recruit_bonds_DESIGN_ONLY.md (Kyle's fifteen answers, 13 Nov 2026). Text:
data/npcs/bonds.json, written by tools/build_recruit_bonds.py. Pilot: Kesten, Adrián and Tarek.
Anyone without a record in bonds.json is untouched by all of this and behaves as before.

TWO THINGS PER RECRUIT
  trust   slow and long-term. Moves through five named stages and never drops a stage (decision 6):
          bad treatment stalls it, a Friend is never an Acquaintance again.
  mood    this trip only. Starts each stint at 70. Below WARN they say what is wrong, once, naming
          the cause; below LEAVE, or when the stint is over, they go home at the next safe point.

OUTINGS. Time is counted in things done, not minutes (decision 2): a quest handed in or a dungeon
finished is one outing. A stint is so many outings with you; a break is so many outings you do
without them. Idling brings nobody back.

SAFE POINTS. Nobody leaves in a dungeon, a cave, a fight or on the way to one. Departures queued
during a trip happen when the party arrives in a town or hands in a quest outside a dungeon. The
one exception is decision 1: a nervy recruit can walk out at the dungeon door after one wipe too
many, and only after a warning.
"""
import json
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data" / "npcs" / "bonds.json"

STAGES = ["stranger", "acquaintance", "companion", "friend", "sworn"]
STAGE_NAMES = {"stranger": "Stranger", "acquaintance": "Acquaintance", "companion": "Companion",
               "friend": "Friend", "sworn": "Sworn"}
#: trust needed for each stage. Sworn also needs their personal quest done (flag goal_done).
#: STRETCHED, AND GAIN HALVED (Kyle, 27 Nov 2026: "everyone is sworn by lvl 10 it feels like lol. We can drop relationship
#: gain and expand out relationship levels so sworn isn't reached at 220 points"). It was [0, 20, 60, 130, 220] at full
#: gain: a starting zone alone has over two hundred quests at 3 trust each, so Sworn was within reach by the low teens.
#: Now every gain is halved (TRUST_RATE) and Sworn needs 400, so a recruit met around 15 is a Friend around 30 and
#: ready to swear around 45. A save already past a stage keeps it: stages never drop.
THRESHOLDS = [0, 40, 110, 230, 400]
#: every positive trust gain is multiplied by this (quests, dungeons, bosses, gifts, rests, talk choices)
TRUST_RATE = 0.5
#: outings with you before they want to go home, by stage. Kyle, 21 Nov 2026 (a tester's whole party left at once after
#: three quests and a death): it was [3, 5, 8, 12, 16], ten minutes of a starting zone, and he said "Yes" to longer.
STINT = [6, 8, 11, 14, 18]
#: THREE MORE OUTINGS AT EVERY STAGE, for everyone (Kyle, 27 Nov 2026: "raise minimum number of activities each recruit
#: can do per relationship level. So if someone starts at 7 tasks as strangers and ends at 18 on sworn. That'd change to
#: 10 as strangers and 21 at sworn"). Added after the restless dial, so it's exactly +3 whoever it is.
STINT_BONUS = 3
#: outings you do without them before they're back, by stage
BREAK = [4, 4, 3, 3, 2]
#: A BREAK IS ONE COUNTER EVERYTHING TICKS (Kyle, 23 Nov 2026: "we dont have our main healer to DO the dungeon lol.
#: Rather than 'whichever comes first' --- we have a counter that everything ticks towards?"). BREAK is still counted
#: in jobs, and a job is still a quest handed in or a dungeon finished, but the rest of the game chips at it too:
#: time on the market clock (play time on any screen, and flights, which move the clock by their length), fights won
#: and hearthing home. Four market hours, ten minutes of play, are worth a job.
BREAK_TICK = {"job": 1.0, "fight": 0.1, "hearth": 0.5}
BREAK_MARKET_HOURS_PER_JOB = 4.0
#: trust for each kind of thing done together
GAIN = {"quest": 3, "dungeon": 8, "boss": 1, "upgrade": 2, "rest": 2}
#: GIFTS ARE A NICE GESTURE, NOT A LADDER (Kyle, 23 Nov 2026: "giving blues to party members is way too easy to get
#: friendship with them...its crazy how fast it climbs. We need to reduce it down"). An upgrade was worth 5 trust,
#: more than a quest, as often as you could hand them gear, and the same item could be taken back and given again
#: for 3 a go. Now: 2 trust, at most one gift per outing counts, and an item only ever counts once.
MOOD_START, WARN, LEAVE = 70, 35, 20
GRIND_KILLS = 60            # open-world kills with no outing in between = one dose of boredom (was 30, 21 Nov 2026)
LEVEL_UP_MOOD = 6           # the player gaining a level is progress, and the party feels it
#: at most this many leave at one safe point unless they're angry, so a party thins out instead of vanishing
DEPARTURES_PER_SAFE_POINT = 1
ZONE_GAP = 3                # a zone this many levels above them is too high
NEGLECT_OUTINGS = 25        # this many outings without them earns a tease when they rejoin
PAIR_OUTINGS = 8            # outings two of them share before pair banter appears
STAY_EXTRA_MIN = 3          # asking someone to stay adds at least this many outings (half a trip for their stage)


class Bond:
    def __init__(self, rid, data):
        self.rid = rid
        self.data = data
        self.trust = 0.0
        self.stage = 0
        self.mood = MOOD_START
        self.outings = 0
        self.stint_len = 0
        self.stints = 0
        self.away = False
        self.break_left = 0
        self.angry = False
        self.needs_talk = False         # an angry walkout: they say their piece before rejoining
        self.warned = None              # the cause they've already warned about this stint
        self.leave_cause = None         # set when they'll go at the next safe point
        self.asked_this_stint = False
        self.wipes = 0
        self.kills = 0
        self.high_zones = 0
        self.short = []                 # slots you took and never refilled
        self.flags = []
        self.moments_done = []
        self.blocked_until = -1         # an answer that made them say "come back another day"
        self.last_with_you = 0
        self.pending = None             # a moment waiting to be shown (id)
        self.in_party = False
        self.invite = None              # a letter asking them to meet you (world/recruit_mail.py)
        self.gift_outing = -1           # the outing (BondManager.deeds) whose gift already counted
        self.gifted = []                # item ids they've already been thanked for

    # -- reading
    @property
    def dials(self):
        return self.data.get("dials", {})

    def dial(self, k):
        return float(self.dials.get(k, 1.0))

    @property
    def stage_key(self):
        return STAGES[self.stage]

    def to_dict(self):
        return {k: v for k, v in self.__dict__.items() if k not in ("rid", "data")}

    def load(self, d):
        for k, v in d.items():
            if k in self.__dict__ and k not in ("rid", "data"):
                setattr(self, k, v)


class BondManager:
    def __init__(self):
        self.bonds = {}
        self.pairs = []
        self.deeds = 0
        self.pair_time = {}
        #: recruits the Testing menu took DOWN a level (world/testing.set_member_level): rid -> the level they now count
        #: as their own, so they can be hired back by mail at it instead of springing back to their authored level
        self.test_levels = {}
        self.pairs_heard = []
        self.log = []                   # [(rid, text)] for the test panel and the party screen
        self.party = None
        self.towns = {}                 # zone key -> name: towns with a mailbox you've walked into (recruit_mail)
        self._last_taken = None         # (rid, slot, deeds): the last piece taken off somebody
        self._load()
        # Wave 3: how the recruits get on with each other (world/relationship_manager.py)
        from world.relationship_manager import RelationshipManager
        self.rel = RelationshipManager(self)

    def _load(self):
        try:
            raw = json.loads(DATA.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return
        for rid, d in (raw.get("bonds") or {}).items():
            self.bonds[rid] = Bond(rid, d)
        self.pairs = raw.get("pairs") or []

    # ------------------------------------------------------------ helpers
    def has(self, rid):
        return rid in self.bonds

    def get(self, rid):
        return self.bonds.get(rid)

    def name_of(self, rid):
        try:
            from world.recruit_manager import get_recruit_manager
            r = get_recruit_manager().recruits.get(rid)
            return r.name if r else rid
        except Exception:
            return rid

    def say(self, rid, text, hold=7.0):
        if not text:
            return
        self.log.append((rid, text))
        self.log = self.log[-40:]
        try:
            from world.banter_manager import get_banter_manager
            get_banter_manager().say(rid, self.name_of(rid), f"\"{text}\"", hold=hold)
        except Exception:
            pass

    def line(self, rid, key):
        b = self.bonds.get(rid)
        return (b.data.get("lines") or {}).get(key, "") if b else ""

    def _members(self, party):
        if party is None:
            return []
        # never a co-op friend's character standing in a group fight (coop/mirror.py): a friend's Ama is theirs, and
        # what she does in the fight is no part of your own Ama's story
        return [m for m in getattr(party, "members", []) if getattr(m, "recruit_id", None) in self.bonds
                and not getattr(m, "_coop_owner", None)]

    def _in(self, party):
        if party is not None:
            self._seen_party = party      # where a Sworn skill goes, if they swear mid-deed
        out = []
        for m in self._members(party):
            b = self.bonds[m.recruit_id]
            if not b.in_party:
                # already with you when this system arrived (an older save), or added some way
                # that didn't go through the recruit screen: start a trip quietly
                b.in_party = True
                b.away = False
                b.stint_len = self._stint_length(b)
                b.stints += 1
                b.mood = MOOD_START
            out.append(b)
        return out

    def _trust(self, b, amount):
        """Trust moves; the stage only ever moves up. A dip can't take them below their stage."""
        if amount > 0:
            amount *= b.dial("warmth") * TRUST_RATE
        b.trust = max(THRESHOLDS[b.stage], b.trust + amount)
        top = len(STAGES) - 1 if "goal_done" in b.flags else len(STAGES) - 2
        while b.stage < top and b.trust >= THRESHOLDS[b.stage + 1]:
            b.stage += 1
            st = STAGE_NAMES[b.stage_key]
            self.log.append((b.rid, f"[{self.name_of(b.rid)} is now {'an' if st[0] in 'AEIOU' else 'a'} {st}.]"))
            try:
                from world.conversations import get_conversations
                get_conversations().on_stage(b.rid, b.stage_key)
            except Exception:
                pass
            try:
                from world import recruit_quests
                recruit_quests.on_stage(b.rid, b.stage_key)
            except Exception:
                pass
            if b.stage_key == "sworn":
                self._give_keepsake(b)
                self._give_sworn_skill(b)

    def _give_sworn_skill(self, b):
        """Wave 4: swearing unlocks their Sworn skill (data/npcs/sworn_skills.json). It goes into
        their book now, if they're with you, and grant() puts it back on every load after."""
        try:
            from world import personal_kits as PK
            entry = PK.get_sworn(b.rid, sworn=True)
            if entry is None:
                return
            name = (entry.get("ability") or {}).get("name") or (entry.get("passives") or {}).get("_name")
            for char in self._characters(b.rid):
                PK.grant(char)
                char._recalculate_derived_stats()
            if name:
                self.log.append((b.rid, f"[{self.name_of(b.rid)} has a new Sworn skill: {name}.]"))
        except Exception:
            pass

    def _characters(self, rid):
        """The live character for this recruit, if they're in the party or on its bench."""
        party = self.party or getattr(self, "_seen_party", None)
        out = []
        for m in list(getattr(party, "members", []) or []) + list(getattr(party, "bench", []) or []):
            if getattr(m, "recruit_id", None) == rid:
                out.append(m)
        return out

    def _prune_short(self, b):
        """Forget any "you took my gear" slot that is full again, however it got filled (a save from before the
        23 Nov 2026 fix kept a refilled ring or trinket on the list for good, and the mood kept dropping for it)."""
        if not b.short:
            return
        for ch in self._characters(b.rid):
            eq = getattr(ch, "equipment", None)
            if eq is None:
                continue
            filled = {k for k, v in eq.slots.items() if v is not None}
            pairs = {k.rstrip("12") for k in filled if k[-1:] in "12"}
            b.short = [s for s in b.short if s not in filled and s.rstrip("12") not in pairs]

    def regrant_sworn(self, party):
        """After a save loads: the party was rebuilt before the bonds were, so every grant() then
        saw nobody Sworn. Put each member's Sworn skill back (or take a stale one off)."""
        try:
            from world import personal_kits as PK
            for m in list(getattr(party, "members", []) or []) + list(getattr(party, "bench", []) or []):
                if getattr(m, "recruit_id", None) and hasattr(m, "ability_book"):
                    PK.grant(m)
                    m._recalculate_derived_stats()
        except Exception:
            pass

    def _give_keepsake(self, b):
        """Kyle, 19 Nov 2026: each Sworn member gives something personal, and it goes on the Collection's Keepsakes
        tab (data/npcs/keepsakes.json)."""
        try:
            from world import collection as C
            cid = C.keepsake_of(b.rid)
            e = C.get_entry(cid)
            if e is not None and C.grant(cid):
                self.log.append((b.rid, f"[{self.name_of(b.rid)} gives you {e['name']}. It's on the Keepsakes "
                                        f"tab of your Collection.]"))
        except Exception:
            pass

    def _mood(self, b, amount):
        b.mood = max(0, min(100, b.mood + amount))
        if b.mood < WARN and not b.warned:
            self._warn(b, "bored")

    def _warn(self, b, cause):
        b.warned = cause
        key = {"bored": "bored_warning", "wipe": "wipe_warning", "zone": "zone_warning"}[cause]
        self.say(b.rid, self.line(b.rid, key))
        # a warning only as banter was easy to miss (21 Nov 2026): say it on screen too, with what to do about it
        self._toast(f"{self.name_of(b.rid)} is unhappy: {self.mood_line(b.rid)} Talk to them to ask them to stay.")

    def _toast(self, text):
        """An on-screen notice, if the overworld has given us one (OverworldScreen sets notifier)."""
        fn = getattr(self, "notifier", None)
        if fn:
            try:
                fn(text)
            except Exception:
                pass

    def on_level_up(self, party=None, levels=1):
        """The player gained a level: progress, and everyone along feels it a little."""
        for b in self._in(party or self.party):
            self._mood(b, LEVEL_UP_MOOD * levels)

    def _stint_length(self, b):
        n = STINT[b.stage]
        if b.data.get("first_stint_short") and b.stints == 0:
            n = 2
        elif "asked_to_stay" in b.flags:
            n = round(n * 1.5)
        # restless people go sooner; 1.0 is ordinary
        return max(2, round(n / max(0.4, b.dial("restless")))) + STINT_BONUS

    # ------------------------------------------------------------ joining and leaving
    def can_hire(self, rid):
        """(ok, text). False while they're away, or when an answer sent you off for today."""
        b = self.bonds.get(rid)
        if b is None:
            return True, ""
        if b.away:
            return False, self.line(rid, "on_break")
        if b.blocked_until > self.deeds:
            return False, ""
        return True, ""

    def hire_moment(self, rid):
        """The first-meeting reply moment, if it's still to be answered."""
        b = self.bonds.get(rid)
        if b is None:
            return None
        for m in b.data.get("moments", []):
            if m["when"] == "hire" and m["id"] not in b.moments_done:
                return m
        return None

    def on_joined(self, rid):
        b = self.bonds.get(rid)
        if b is None:
            return
        returning = b.stints > 0
        b.in_party = True
        b.invite = None                 # however they joined, no letter is still waiting on them
        b.mood = MOOD_START
        b.outings = 0
        b.stint_len = self._stint_length(b)
        b.warned = b.leave_cause = None
        b.asked_this_stint = False
        b.wipes = b.kills = b.high_zones = 0
        b.angry = False
        if returning:
            if self.deeds - b.last_with_you >= NEGLECT_OUTINGS:
                self.say(rid, self.line(rid, "neglect"))
            else:
                self.say(rid, self.line(rid, "back"))
            self.rel.on_back(rid, [m.recruit_id for m in self._members(self.party)])
        b.stints += 1

    def depart(self, b, cause, angry=False, quiet=False):
        """Send them home now. The caller has already checked it's a safe point."""
        key = {"stint": "leaving_good", "bored": "leaving_bored", "wipe": "wipe_leave",
               "zone": "zone_leave"}.get(cause, "leaving_good")
        # (a short first stint with no goodbye question, like Tomas's, is just a short first stint)
        if cause == "stint" and b.stage == 0 and b.data.get("first_stint_short") \
                and "first_goodbye" not in b.moments_done \
                and any(x["id"] == "first_goodbye" for x in b.data.get("moments", [])):
            # Adrián's first goodbye is a question, not a departure: the party screen asks it
            if b.pending != "first_goodbye":
                b.pending = "first_goodbye"
                m = next(x for x in b.data["moments"] if x["id"] == "first_goodbye")
                self.say(b.rid, m.get("line", ""))
            b.leave_cause = None
            return False
        if not quiet:
            self.say(b.rid, self.line(b.rid, key))
            self._toast(f"{self.name_of(b.rid)} has gone home for a while.")
        # only friends who are staying can say they'll miss him: two who leave together don't
        self.rel.on_left(b.rid, [m.recruit_id for m in self._members(self.party)
                                 if m.recruit_id != b.rid and self.bonds[m.recruit_id].in_party])
        b.in_party = False
        b.away = True
        b.angry = angry
        b.needs_talk = angry
        b.break_left = BREAK[b.stage] * (2 if angry else 1)
        b.last_with_you = self.deeds
        b.leave_cause = None
        member = next((m for m in self._members(self.party) if m.recruit_id == b.rid), None)
        if member is not None:
            try:
                from world.recruit_manager import get_recruit_manager
                get_recruit_manager().dismiss(member)
                self.party.remove_member(member)
            except Exception:
                pass
        return True

    def ask_to_stay(self, rid):
        """The player asks them to stay. Once a stint, never after an angry walkout.

        ASKING BUYS REAL TIME (Kyle, 25 Nov 2026: "when you ask a member to stay, they still sit at the same amount of
        actions left. Like if they had 8/14 and you ask them to stay, they say yes, then nothing changes?"). It used to
        set the trip to one past what they'd done, max(14, 9) = 14 at 8 of 14, so it only did anything for someone at
        the very end of their trip; for a restless or frightened one partway through it cleared the warning and the
        counter sat still. Now a yes adds half a trip for their stage (at least STAY_EXTRA_MIN) on top of whatever is
        left, wherever they are in it."""
        b = self.bonds.get(rid)
        if b is None or not b.in_party or b.asked_this_stint or b.angry:
            return False
        if not (b.warned or b.leave_cause):
            return False
        b.asked_this_stint = True
        b.stint_len = max(b.stint_len, b.outings) + self.stay_extra(b)
        if b.leave_cause in ("stint", "bored"):
            b.leave_cause = None
        b.mood = max(b.mood, WARN + 5)
        b.warned = None
        self.say(rid, self.line(rid, "asked_to_stay"))
        return True

    def stay_extra(self, b):
        """How many outings a yes to "stay" adds: half a trip for their stage, never fewer than STAY_EXTRA_MIN."""
        return max(STAY_EXTRA_MIN, round(STINT[b.stage] / 2))

    def safe_point(self, party=None):
        """A town, or a quest handed in outside a dungeon. Anyone due to go goes now, but only one at a time unless
        they're angry (Kyle, 21 Nov 2026: "some people leave at different thresholds"): the rest stay queued for the
        next safe point, so a party thins out instead of vanishing in one go."""
        party = party or self.party
        gone, calm = [], 0
        due = []
        for b in self._in(party):
            cause = b.leave_cause
            if cause is None and b.mood < LEAVE and b.warned:
                cause = b.warned
            if cause is None and b.outings >= b.stint_len:
                cause = "stint"
            if cause:
                due.append((b, cause))
        # the angriest and the unhappiest go first; the one whose stint simply ran out goes last
        due.sort(key=lambda bc: (bc[1] != "wipe", bc[1] == "stint", bc[0].mood))
        for b, cause in due:
            angry = cause in ("wipe",)
            if not angry and calm >= DEPARTURES_PER_SAFE_POINT:
                b.leave_cause = cause           # next safe point
                continue
            if self.depart(b, cause, angry=angry):
                gone.append(b.rid)
                calm += 0 if angry else 1
        return gone

    # ------------------------------------------------------------ what happens on the road
    def on_deed(self, kind, party=None, zone=None):
        """A quest handed in ("quest") or a dungeon finished ("dungeon")."""
        party = party or self.party
        self.deeds += 1
        here = self._in(party)
        self.ease_breaks(BREAK_TICK["job"])
        for b in here:
            self._prune_short(b)
            b.outings += 1
            b.kills = 0
            b.last_with_you = self.deeds
            self._trust(b, GAIN.get(kind, 3))
            if kind in b.data.get("likes", []):
                self._mood(b, 6)
            if len(getattr(party, "members", [])) >= 5 and "full_party" in b.data.get("likes", []):
                self._mood(b, 3)
            if b.short:
                self._mood(b, -4 * b.dial("pride"))
        self._pairs(here)
        for rid, v in self.rel.on_outing([b.rid for b in here], kind).items():
            if v:
                self._mood(self.bonds[rid], v)
        try:
            from world.conversations import get_conversations
            get_conversations().on_outing([b.rid for b in here])
        except Exception:
            pass
        if zone is None or not self._is_dungeon(zone):
            self.safe_point(party)

    def ease_breaks(self, amount):
        """Count `amount` jobs off every break (see BREAK_TICK). Anyone whose break runs out is home and can be hired,
        and a Friend or better sends word."""
        if amount <= 0:
            return
        for b in self.bonds.values():
            if not b.away:
                continue
            b.break_left -= amount
            if b.break_left <= 1e-9:
                b.break_left = 0
                b.away = False
                if b.stage >= STAGES.index("friend"):
                    self.log.append((b.rid, self.line(b.rid, "send_word")))
                    self._notify(self.line(b.rid, "send_word"))

    def on_market_hours(self, hours):
        """The market clock moved (world/market/market.Market.advance): play time on any screen, or a flight."""
        self.ease_breaks(float(hours) / BREAK_MARKET_HOURS_PER_JOB)

    def on_hearth(self):
        self.ease_breaks(BREAK_TICK["hearth"])

    def on_kills(self, enemies, party=None, zone=None):
        party = party or self.party
        self.ease_breaks(BREAK_TICK["fight"])           # any fight won, with them along or not
        here = self._in(party)
        if not here:
            return
        bosses = [e for e in enemies if getattr(e, "is_boss", False)]
        kinds = {self._creature_kind(e) for e in enemies}
        for b in here:
            for k in kinds:
                if k in b.data.get("likes", []):
                    self._mood(b, 2)
                if k in b.data.get("dislikes", []):
                    self._mood(b, -3)
            if bosses:
                # a boss is worth a single point of trust (Kyle, 21 Nov 2026: it was 4, "It'd be too easy to grind to
                # sworn in rfc", then "Drop it to 1"); the dungeon finished is what counts
                self._trust(b, GAIN["boss"])
                self._mood(b, 5 + (5 if "boss" in b.data.get("likes", []) else 0))
                continue
            if zone is not None and self._is_dungeon(zone):
                continue
            before = b.kills // GRIND_KILLS
            b.kills += len(enemies)
            if b.kills // GRIND_KILLS > before:
                hit = 10 * (1.6 if "grinding" in b.data.get("dislikes", []) else 1.0)
                self._mood(b, -hit)

    def on_wipe(self, party=None, at_dungeon_door=False, unmapped=False):
        """The whole party died. Returns the ids of anyone who walked out on the spot. unmapped: it happened in the
        Unmapped, where runs are expected to end in death (Kyle: walkouts are gentler there), so it stings a little
        and never counts toward walking out."""
        party = party or self.party
        gone = []
        if unmapped:
            for b in self._in(party):
                self._mood(b, -3)
            self.last_first_down = None
            try:
                from world.unmapped import voices
                voices.on_wipe(party)
            except Exception:
                pass
            return gone
        self.rel.on_wipe([b.rid for b in self._in(party)], first_down=getattr(self, "last_first_down", None))
        try:
            from world.conversations import get_conversations
            get_conversations().on_wipe([b.rid for b in self._in(party)], getattr(self, "last_first_down", None))
        except Exception:
            pass
        self.last_first_down = None
        ids = [x.rid for x in self._in(party)]
        for b in self._in(party):
            # a found family takes a wipe together: it counts half toward walking out (world/group_dynamics.py)
            b.wipes += 0.5 if self.rel.groups.family_softens_wipes(b.rid, ids) else 1
            nerve = b.dial("nerve")
            self._mood(b, -12 * (1.5 - nerve))
            limit = 2 + round(nerve * 3)
            moment = next((m for m in b.data.get("moments", [])
                           if m["when"] == "wipe" and m["id"] not in b.moments_done), None)
            if moment and b.wipes < limit:
                b.pending = moment["id"]
                continue
            if b.wipes == limit - 1:
                if b.warned != "wipe":
                    self._warn(b, "wipe")
            elif b.wipes >= limit:
                if nerve < 0.7 and at_dungeon_door:
                    if self.depart(b, "wipe", angry=True):
                        gone.append(b.rid)
                else:
                    b.leave_cause = "wipe"      # finishes the run, then goes
            else:
                self.say(b.rid, self.line(b.rid, "after_wipe"))
        return gone

    def on_zone(self, zone, party=None, left_cleared_dungeon=False):
        """Arriving somewhere. A dungeon left with its boss down is an outing; a town is a safe
        point; a zone well above someone's level wears on them."""
        party = party or self.party
        if left_cleared_dungeon:
            self.on_deed("dungeon", party, zone)
        self.rel.zone = getattr(zone, "name", zone)      # a crew is named after where it formed
        try:
            from world.zone_classification import is_dungeon_any
            if is_dungeon_any(self.rel.zone):
                self.rel.groups.on_dungeon([m.recruit_id for m in self._members(party)])
        except Exception:
            pass
        lo = self._zone_level(zone)
        for m in self._members(party):
            b = self.bonds[m.recruit_id]
            if lo and lo >= getattr(m, "level", 1) + ZONE_GAP and not self._is_town(zone):
                b.high_zones += 1
                self._mood(b, -8 * (1.4 - b.dial("nerve")))
                if b.warned != "zone":
                    self._warn(b, "zone")
                elif b.high_zones >= 3:
                    b.leave_cause = "zone"
            else:
                b.high_zones = 0
                # SOMEWHERE SAFE AGAIN, SO THE FEAR GOES (Kyle, 24 Nov 2026: "'thinks this place is too dangerous'
                # won't drop. I stepped foot in SM and now people stay scared everywhere"). The warning was only ever
                # cleared by asking them to stay or by a new stint, so one step into a high zone hung over the rest
                # of the stint wherever the party went.
                # Only the WARNING clears. Someone who already decided to go (three high zones running) still goes
                # at the next town; that decision is real and the party line says so plainly.
                if b.warned == "zone":
                    b.warned = None
            if b.short and b.mood > LEAVE:
                self._mood(b, -3 * b.dial("pride"))
        if self._is_town(zone):
            self.rel.on_rest([m.recruit_id for m in self._members(party)])
            self.safe_point(party)

    def on_fight_won(self, party, first_down=None, standing=None, saves=None, boss=False, cleared=False):
        """Wave 4 (world/group_dynamics.py): call-outs, rivals' respect, saves turned into fondness."""
        ids = [m.recruit_id for m in self._members(party or self.party)]
        try:
            self.rel.groups.on_fight_won(ids, first_down=first_down, standing=standing, saves=saves, boss=boss)
            from world.conversations import get_conversations
            get_conversations().on_fight_won(ids, first_down=first_down, cleared=cleared)
        except Exception:
            pass

    def on_close_call(self, party, hurt):
        """Members who ended a fight on almost nothing (combat_engine)."""
        ids = [m.recruit_id for m in self._members(party or self.party)]
        hurt_ids = [getattr(m, "recruit_id", None) for m in hurt]
        self.rel.on_close_call(ids, hurt_ids)
        try:
            from world.conversations import get_conversations
            get_conversations().on_close_call(ids, hurt_ids)
        except Exception:
            pass

    # ------------------------------------------------------------ gear
    def may_take(self, rid):
        """(allowed, line). A Stranger refuses; so does a proud one who isn't a Friend yet."""
        b = self.bonds.get(rid)
        if b is None:
            return True, ""
        if b.stage == 0 or (b.dial("pride") >= 0.7 and b.stage < STAGES.index("friend")):
            return False, self.line(rid, "gear_refuse")
        return True, ""

    def on_gear_taken(self, rid, slot, refilled=False):
        b = self.bonds.get(rid)
        if b is None:
            return
        if refilled:
            return
        self._last_taken = (rid, slot, self.deeds)
        if slot not in b.short:
            b.short.append(slot)
        self._mood(b, -6 * b.dial("pride"))
        self._trust(b, -2)
        self.say(rid, self.line(rid, "gear_taken"))

    def on_gear_given(self, rid, slot, better, item_id=None):
        b = self.bonds.get(rid)
        if b is None:
            return
        if slot in b.short:
            b.short.remove(slot)
        else:
            # a pair counts as one place: a ring given back fills the ring you took, whichever finger it lands on
            # (and an old caller's generic "ring" or "trinket" still fills one of the pair)
            base = str(slot or "").rstrip("12")
            for k in (f"{base}1", f"{base}2"):
                if k in b.short:
                    b.short.remove(k)
                    break
        lt, self._last_taken = self._last_taken, None
        if lt and lt[0] != rid and lt[1] == slot and self.deeds - lt[2] <= 1:
            self.rel.on_gear_moved(lt[0], rid, better)       # handed from one of them to another
            try:
                from world.conversations import get_conversations
                get_conversations().on_gear_taken(lt[0], given_to=rid)
            except Exception:
                pass
        if better:
            # one gift an outing counts, and never the same item twice (see GAIN): handing someone five blues in a
            # row, or the same blue five times, is one gift
            fresh = item_id is None or item_id not in b.gifted
            if fresh and b.gift_outing != self.deeds:
                b.gift_outing = self.deeds
                self._trust(b, GAIN["upgrade"])
                self._mood(b, 5)
            if item_id is not None and fresh:
                b.gifted = (b.gifted + [item_id])[-300:]
            self.say(rid, self.line(rid, "gear_upgrade"))

    def on_quest_abandoned(self, party=None):
        for b in self._in(party or self.party):
            if "quest_abandoned" in b.data.get("dislikes", []):
                self._mood(b, -8)
                self.say(b.rid, self.line(b.rid, "quest_abandoned"))

    # ------------------------------------------------------------ talking
    def learned(self, rid):
        """Everything they've told you so far, stage by stage: [(stage name, text)]."""
        b = self.bonds.get(rid)
        if b is None:
            return []
        out = []
        st = b.data.get("stages", {})
        for i in range(b.stage + 1):
            key = STAGES[i]
            if key == "sworn" and key not in st:
                key = f"sworn_{b.data.get('ending', 'bad')}"
            if key in st:
                out.append((STAGE_NAMES[STAGES[i]], st[key]))
        return out

    def talk_moment(self, rid):
        """A reply moment that's due now: a pending one (a goodbye, a wipe) or this stage's talk."""
        b = self.bonds.get(rid)
        if b is None:
            return None
        moments = {m["id"]: m for m in b.data.get("moments", [])}
        if b.pending and b.pending in moments:
            return moments[b.pending]
        for m in b.data.get("moments", []):
            if m["when"] == "talk" and m["id"] not in b.moments_done \
                    and STAGES.index(m["stage"]) <= b.stage:
                return m
        return None

    def answer(self, rid, moment_id, index):
        """Choose a reply. Returns (their reply, joins, stays)."""
        b = self.bonds.get(rid)
        if b is None:
            return "", False, False
        m = next((x for x in b.data.get("moments", []) if x["id"] == moment_id), None)
        if m is None or not 0 <= index < len(m["options"]):
            return "", False, False
        o = m["options"][index]
        joins = bool(o.get("joins", m["when"] != "hire"))
        b.moments_done.append(moment_id)
        if m["when"] == "hire" and not o.get("joins"):
            # "come back another day": they'll ask again after your next outing
            b.moments_done.remove(moment_id)
            b.blocked_until = self.deeds + 1
        self._trust(b, o.get("trust", 0))
        if o.get("mood"):
            self._mood(b, o["mood"])
        if o.get("flag") and o["flag"] not in b.flags:
            b.flags.append(o["flag"])
        if b.pending == moment_id:
            b.pending = None
        stays = bool(o.get("stays"))
        if m["when"] == "first_stint_end":
            if stays:
                b.stint_len = self._stint_length(b) + b.outings
            else:
                self.depart(b, "stint", quiet=True)      # the reply is his goodbye
        return o.get("reply", ""), joins, stays

    def walkout_talk(self, rid):
        """What they say before rejoining after an angry walkout, then the slate is clean."""
        b = self.bonds.get(rid)
        if b is None or not b.needs_talk:
            return None
        return self.line(rid, "walkout_talk")

    def heard_walkout_talk(self, rid):
        b = self.bonds.get(rid)
        if b is not None:
            b.needs_talk = False

    def outings_left(self, rid):
        """How many more quests or dungeons they'll do with you before they go home for a while."""
        b = self.bonds.get(rid)
        return max(0, b.stint_len - b.outings) if b is not None else None

    def mood_word(self, rid):
        """(a word for how they feel, 0 to 1)"""
        b = self.bonds.get(rid)
        if b is None:
            return "", 0.0
        for least, word in ((85, "Happy"), (65, "Content"), (50, "All right"), (WARN, "Tired"), (LEAVE, "Fed up")):
            if b.mood >= least:
                return word, b.mood / 100
        return "Wants to go", b.mood / 100

    def mood_line(self, rid):
        """One line for the party screen. Words, no numbers (decision 3)."""
        b = self.bonds.get(rid)
        if b is None:
            return ""
        if b.leave_cause == "wipe":
            return "Will finish this run, then go home."
        if b.leave_cause == "zone":
            return "Had enough of the danger. Going home at the next town."
        if b.warned == "zone":
            return "Thinks this place is too dangerous."
        if b.warned == "wipe":
            return "Shaken by the wipes."
        self._prune_short(b)              # never say it about a slot that's full again
        if b.short:
            return "Wants the gear you took replaced."
        if b.warned == "bored" or b.mood < WARN:
            return "Restless. Wants to do something else."
        if b.outings >= b.stint_len - 1:
            return "Will head home soon."
        if b.mood >= 75:
            return "Glad to be along."
        return "Doing fine."

    # ------------------------------------------------------------ pairs
    def _pairs(self, here):
        ids = {b.rid for b in here}
        for p in self.pairs:
            key = f"{p['a']}|{p['b']}"
            if p["a"] in ids and p["b"] in ids:
                n = self.pair_time.get(key, 0) + 1
                self.pair_time[key] = n
                if p.get("feel") == "grate_then_like":
                    delta = -2 if n < PAIR_OUTINGS else 2
                    self._mood(self.bonds[p["a"]], delta)
                    self._mood(self.bonds[p["b"]], delta)
                elif p.get("feel") == "like":
                    self._mood(self.bonds[p["a"]], 2)
                    self._mood(self.bonds[p["b"]], 2)
                if n >= PAIR_OUTINGS and key not in self.pairs_heard:
                    self.pairs_heard.append(key)
                    self._pair_banter(p)

    def _pair_banter(self, p):
        lines = [(rid, self.name_of(rid), f"\"{t}\"") for rid, t in p["lines"]]
        for rid, _n, t in lines:
            self.log.append((rid, t.strip('"')))
        try:
            from world.banter_manager import get_banter_manager, BanterBeat
            get_banter_manager().current = BanterBeat(lines, hold=6.0)
        except Exception:
            pass

    # ------------------------------------------------------------ the world
    @staticmethod
    def _creature_kind(e):
        t = (getattr(e, "creature_type", None) or getattr(e, "template", None)
             or getattr(e, "monster_type", "") or "").lower()
        for k in ("undead", "demon", "beast"):
            if k in t:
                return k
        return t

    @staticmethod
    def _zone_name(zone):
        return zone if isinstance(zone, str) else getattr(zone, "name", "") or ""

    def _is_dungeon(self, zone):
        try:
            from world.zone_classification import is_dungeon
            return bool(is_dungeon(self._zone_name(zone)))
        except Exception:
            return False

    def _is_town(self, zone):
        if not isinstance(zone, str) and getattr(zone, "is_town", False):
            return True
        return False

    def _zone_level(self, zone):
        try:
            from world.zone_levels import band
            r = band(self._zone_name(zone))
            return int(r[0]) if r else 0
        except Exception:
            return 0

    def _notify(self, text):
        self.log.append(("", text))

    # ------------------------------------------------------------ save
    def to_dict(self):
        return {"deeds": self.deeds, "pair_time": self.pair_time, "pairs_heard": self.pairs_heard,
                "towns": dict(self.towns), "test_levels": dict(getattr(self, "test_levels", {}) or {}),
                "bonds": {rid: b.to_dict() for rid, b in self.bonds.items()},
                "relationships": self.rel.to_dict(),
                "conversations": __import__("world.conversations", fromlist=["x"]).get_conversations().to_dict()}

    def load_state(self, d):
        d = d or {}
        self.deeds = int(d.get("deeds", 0))
        self.pair_time = dict(d.get("pair_time", {}))
        self.pairs_heard = list(d.get("pairs_heard", []))
        self.towns = dict(d.get("towns", {}))
        self.test_levels = {k: int(v) for k, v in (d.get("test_levels") or {}).items() if isinstance(v, (int, float))}
        apply_test_levels(self.test_levels)
        for rid, bd in (d.get("bonds") or {}).items():
            if rid in self.bonds:
                self.bonds[rid].load(bd)
        self.rel.load_state(d.get("relationships"))
        from world.conversations import get_conversations
        get_conversations().load_state(d.get("conversations"))


def apply_test_levels(levels):
    """A recruit the Testing menu brought down counts that level as their own (BondManager.test_levels)."""
    try:
        from world.recruit_manager import get_recruit_manager
        recruits = get_recruit_manager().recruits
    except Exception:                                   # noqa: BLE001
        return
    for rid, lvl in (levels or {}).items():
        r = recruits.get(rid)
        if r is not None and rid != "asher":
            r.level = int(lvl)


_bond_manager = None


def get_bond_manager():
    global _bond_manager
    if _bond_manager is None:
        _bond_manager = BondManager()
    return _bond_manager


def reset_bond_manager():
    global _bond_manager
    _bond_manager = None
    from world.conversations import reset_conversations
    reset_conversations()
