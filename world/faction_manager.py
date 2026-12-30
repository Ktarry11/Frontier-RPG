"""
Faction reputation.

Frontier's first faction is the Crimson Codex (Kyle, 2026-10-27: "factions are to start being introduced").
This module is the whole engine: standing per faction, tiers, the two earn hooks, and the gates other
systems ask it about. Everything the Codex specifically is lives in data/factions/factions.json, so a
second faction is a block of data and no code at all.

ONE LADDER FOR EVERY FACTION (Kyle, 2026-10-27: "keep the wow tiers of rep... there will be a lot"). The
eight WoW-standard tiers - Hated through Exalted - are defined once in the data file and shared by every
faction. A faction never carries its own scale. That is what lets one UI tab list fifty factions on the
same bar, and it means adding a faction is a block of data and no code.

WHERE REPUTATION COMES FROM, AND WHY IT IS NOT "DUNGEON MOBS"

Kyle asked for quests and maybe dungeon kills. Quests, yes - all 48 in the cluster, and together they land
you comfortably past Bound, which is the second-highest tier. That is the real path and it is the one that
tells the story.

Kills are deliberately NARROWER than "anything in a dungeon". A flat dungeon rule makes the optimal play
farming the easiest trash in the easiest room, which is the WoW rep grind and is mindless; it also pays you
Codex standing for killing a mushroom. So kill rep comes only from enemies the faction has an actual stake
in. The wildlife pays nothing however deep the cave it lives in.

DUNGEON BOSSES ARE THE THIRD SOURCE, AND THE ONLY ONE THAT REPEATS (Kyle, 2026-10-28: "A dungeon boss kill
should be 75 each in the Dungeons linked to that faction"). A faction lists the dungeons it cares about in
`dungeon_rep.dungeons`, and every BOSS killed in one of them pays `dungeon_rep.per_boss`. Trash in the same
room pays nothing, which is the point - the unit of progress is a boss, so the optimal play is to run the
dungeon rather than to farm a corridor.

THE THREE SOURCES DO DIFFERENT JOBS, and the quest band is what sets the pace. Kyle, 2026-10-28: "reaching
max rep should take time too. Most quests should give 150-250 rep. Even with the codex." So every quest in
the game now pays inside that band - boss quests at the top of it, ordinary ones below - and no faction
reaches Exalted on quests alone unless it genuinely owns hundreds of them. Everything else finishes in the
dungeons, repeatedly, with a party, which is what dungeons are for in this game.

NEGATIVE STANDING IS DEFINED BUT UNUSED. Unfriendly, Hostile and Hated exist on the ladder because the
first faction that can be angered should not have to rewrite the scale. Nothing currently drives standing
down, and award() refuses negative amounts until something is designed to.

PERSISTENCE. Standing round-trips through the save's "factions" block (SAVE_VERSION 9). Like every other
block it is optional, so a v8 save loads with everybody Unlisted - which is the correct starting state
anyway, so there is no migration to write.
"""
import json
from pathlib import Path

DATA = Path(__file__).parent.parent / "data" / "factions" / "factions.json"


def _zkey(zone):
    """The normalization every zone-keyed lookup in this codebase uses - lowercase, spaces to
    underscores, apostrophes dropped. Used here so "The Deep Bloom", "the_deep_bloom" and
    "Grom's Rest" / "groms_rest" all resolve to the same dungeon."""
    return str(zone).lower().replace(" ", "_").replace("'", "")


class Faction:
    """One faction's authored definition plus the player's standing in it."""

    def __init__(self, faction_id, d, tiers):
        self.faction_id = faction_id
        self.name = d["name"]
        self.description = d.get("description", "")
        self.home_zone = d.get("home_zone")
        #: THE SHARED LADDER, ascending. Every faction gets the same list object - a faction does not own
        #: a scale, which is the whole point of the restructure.
        self.tiers = tiers
        self.home_name = d.get("home_name", "")
        #: Shown on the detail panel. Paragraphs, authored, never generated from the mechanical data.
        self.lore = d.get("lore", [])
        #: What a faction tells its trusted friends (backlog task 8): one paragraph that opens at Revered and one at
        #: Exalted. Shown on the faction page under the Background; a locked one shows only where it opens.
        # what the faction tells its trusted friends: a paragraph or a list of them (Kyle, 11 Dec 2026: deeper at
        # each step, four to six paragraphs at Revered and at Exalted)
        self.lore_revered = d.get("lore_revered", "")
        self.lore_exalted = d.get("lore_exalted", "")
        #: {title, name, npc_id, location, line} - who runs this faction. Shown on the detail panel.
        self.leader = d.get("leader", {})
        self.quest_rep = d.get("quest_rep", {})
        #: creature -> amount, or [amount, cap tier]. A capped kill stops paying once the faction reaches that
        #: tier (classic dungeon caps; Kyle, 16 Nov 2026: SM kills cap at Honored, open-world Scarlets pay "Little
        #: until honored").
        self.kill_rep = {}
        self.kill_caps = {}
        for name, v in d.get("kill_rep", {}).get("creatures", {}).items():
            if isinstance(v, (list, tuple)):
                self.kill_rep[name], self.kill_caps[name] = int(v[0]), v[1]
            else:
                self.kill_rep[name] = v
        #: {"per_boss": int, "dungeons": [...]}. Dungeon names are stored BOTH as authored and normalized,
        #: because combat passes whatever zone key it was constructed with and the data file is written in
        #: display names ("The Deep Bloom"). Matching only one spelling is a silent no-pay.
        dr = d.get("dungeon_rep", {})
        self.dungeon_per_boss = int(dr.get("per_boss", 0))
        self.dungeons = {_zkey(z) for z in dr.get("dungeons", [])}
        #: dungeon -> cap tier: a boss there stops paying once the faction reaches it
        self.dungeon_caps = {_zkey(z): t for z, t in dr.get("caps", {}).items()}
        self.rewards = d.get("rewards", {})
        #: A SECRET FACTION ("????", tools/build_unnamed_faction.py). The journal shows only its standing's name,
        #: combat never announces its gains, and nothing says where they come from.
        self._secret = bool(d.get("secret"))
        #: the country it belongs to, when that isn't open yet: until it is, nothing lists this faction or says its name
        self.needs_zone = d.get("needs_zone")
        #: Standing for ANY boss killed inside a frontier zone (world/hidden_zones.kind == "frontier").
        self.frontier_boss_rep = int(d.get("frontier_boss_rep", 0))
        self.standing = 0

    @property
    def shut(self):
        """Its country hasn't opened (Thunvald, world/zone_gates.sealed)."""
        if not self.needs_zone:
            return False
        from world.zone_gates import sealed
        return sealed(self.needs_zone)

    @property
    def secret(self):
        return self._secret or self.shut

    # ---------------------------------------------------------------- tiers
    @property
    def tier(self):
        """The highest tier whose threshold the player has reached.

        Starts at the FLOOR of the ladder rather than at Neutral, so that if negative standing is ever
        driven, Hostile and Hated resolve correctly instead of clamping to the bottom entry by accident.
        """
        out = self.tiers[0]
        for t in self.tiers:
            if self.standing >= t["at"]:
                out = t
        return out

    @property
    def tier_id(self):
        return self.tier["id"]

    def tier_index(self, tier_id=None):
        tid = tier_id if tier_id is not None else self.tier_id
        for i, t in enumerate(self.tiers):
            if t["id"] == tid:
                return i
        return -1

    def at_least(self, tier_id):
        """True if standing has reached `tier_id`. The question every gate asks."""
        want = self.tier_index(tier_id)
        return want >= 0 and self.tier_index() >= want

    @property
    def next_tier(self):
        i = self.tier_index()
        return self.tiers[i + 1] if 0 <= i < len(self.tiers) - 1 else None

    def progress(self):
        """(into, span) through the CURRENT tier, for a progress bar.

        At Exalted this returns (span, span) so a bar renders full rather than empty - the natural
        (standing - at, next - at) returns (0, 0) there and a renderer dividing by span would blow up.
        """
        nxt = self.next_tier
        if nxt is None:
            i = self.tier_index()
            span = max(1, self.tier["at"] - (self.tiers[i - 1]["at"] if i > 0 else 0))
            return span, span
        base = self.tier["at"]
        return self.standing - base, max(1, nxt["at"] - base)

    def __repr__(self):
        return f"<Faction {self.faction_id} {self.standing} ({self.tier['name']})>"


#: The most standing one quest can give. Kyle, 21 Nov 2026: "quests should only be giving around 200-250 rep max per
#: quest...none of this 325 shit". Default rates sit at or under 225, a boss or capstone quest at 250, and this
#: cap holds even if a faction file or a builder asks for more.
QUEST_REP_CAP = 250


class FactionManager:
    """Singleton-ish holder: see get_faction_manager()."""

    def __init__(self):
        self.factions = {}
        self.tiers = []
        #: Set by award() so the UI can say "+250 The Crimson Codex" and announce a tier change.
        #: Callers read and clear it; it is never persisted.
        self.last_gain = None
        self.last_tier_up = None
        self._load()

    def _load(self):
        if not DATA.exists():
            return
        d = json.loads(DATA.read_text(encoding="utf-8"))
        #: One ladder, shared. Sorted here so the data file can list tiers in any order.
        self.tiers = sorted(d.get("tiers", []), key=lambda t: t["at"])
        for fid, fd in d.get("factions", {}).items():
            self.factions[fid] = Faction(fid, fd, self.tiers)

    # ---------------------------------------------------------------- queries
    def get(self, faction_id):
        return self.factions.get(faction_id)

    def standing(self, faction_id):
        f = self.factions.get(faction_id)
        return f.standing if f else 0

    def at_least(self, faction_id, tier_id):
        f = self.factions.get(faction_id)
        return bool(f and f.at_least(tier_id))

    def all_factions(self):
        """Every faction the UI should list, best standing first then alphabetical.

        Right now that is all of them - there is one - but the single reputation tab is going to hold a
        lot of factions, so the ordering the player reads lives here rather than in the screen.
        """
        return sorted((f for f in self.factions.values() if not f.shut), key=lambda f: (-f.standing, f.name))

    # ---------------------------------------------------------------- earning
    def award(self, faction_id, amount, reason=""):
        """Add standing. Returns (gained, tier_up_or_None)."""
        f = self.factions.get(faction_id)
        #: Negative awards are refused rather than silently applied: the ladder supports Hostile and Hated,
        #: but nothing in the game is designed to drive standing down yet, and a stray negative would be a
        #: very hard bug to notice.
        if f is None or amount <= 0:
            return 0, None
        before = f.tier_id
        f.standing += int(amount)
        tier_up = f.tier if f.tier_id != before else None
        if tier_up and f.tier_id == "exalted":
            self._grant_exalted_title(faction_id)
        self.last_gain = (faction_id, int(amount), reason)
        self.last_tier_up = (faction_id, tier_up) if tier_up else None
        return int(amount), tier_up

    def quest_reward(self, quest):
        """(faction_id, amount), never more than QUEST_REP_CAP. See _quest_reward for how it's found."""
        fid, amt = self._quest_reward(quest)
        amt = min(int(amt or 0), QUEST_REP_CAP)
        # A faction whose quests stop paying at a standing (quest_rep.cap_standing): the Unbroken Horn's quests take you
        # a quarter of the way into Honored and no further (Kyle, 5 Dec 2026: "This forces raids").
        f = self.factions.get(fid) if fid else None
        cap = (f.quest_rep or {}).get("cap_standing") if f is not None else None
        if cap is not None:
            amt = max(0, min(amt, int(cap) - f.standing))
        return fid, amt

    def _quest_reward(self, quest):
        """How much standing a quest is worth, and to whom. Returns (faction_id, amount) or (None, 0).

        Reads the quest's ZONE rather than carrying a per-quest field, so the 48 quests already written
        did not need touching and a new quest in the cluster earns Codex standing by existing. The named
        capstones and the boss rate are the only per-quest knobs.
        """
        # callboard dailies pay gold and marks, never standing (Kyle, 3 Dec 2026: "no faction rep")
        if getattr(quest, "callboard", None) or (isinstance(quest, dict) and quest.get("callboard")):
            return None, 0
        qid = getattr(quest, "quest_id", None) or (quest.get("quest_id") if isinstance(quest, dict) else None)
        zone = getattr(quest, "zone", None) or (quest.get("zone") if isinstance(quest, dict) else None)

        # PRECEDENCE MATTERS AND USED TO BE ACCIDENTAL. A quest named explicitly - in `capstones` or in
        # `also` - beats a faction that merely owns the zone, and that has to be resolved across ALL
        # factions before any zone match is considered. Otherwise the answer depends on dict insertion
        # order: the two Hillsbrad quests that send a player down the fissure are listed by name under
        # the Crimson Codex, while the Hillsbrad ZONES belong to the Forsaken, and whichever faction
        # happened to be earlier in the file would have won.
        for fid, f in self.factions.items():
            if qid in f.quest_rep.get("capstones", {}):
                return fid, f.quest_rep["capstones"][qid]
        for fid, f in self.factions.items():
            if qid in f.quest_rep.get("also", []):
                return fid, self._shape_rate(f, quest)

        for fid, f in self.factions.items():
            qr = f.quest_rep
            if not qr:
                continue
            if zone in qr.get("zones", []):
                return fid, self._shape_rate(f, quest)
        return None, 0

    @staticmethod
    def _shape_rate(f, quest):
        """A quest's base rate: the boss rate if it kills a boss, otherwise the default.

        The rates are PER FACTION and they have to be, because factions own wildly different amounts of
        content. The Crimson Codex owns 53 quests; Orgrimmar owns the whole orc heartland and the Barrens,
        which is five times that. Paying the same per quest would take a player to Exalted with their own
        capital before leaving the starting zones.
        """
        objs = getattr(quest, "objectives", None)
        if objs is None and isinstance(quest, dict):
            objs = quest.get("objectives", [])
        is_boss = any(
            (getattr(o, "objective_type", None)
             and str(getattr(o, "objective_type")).lower().endswith("kill_boss"))
            or (isinstance(o, dict) and o.get("type") == "kill_boss")
            for o in (objs or []))
        return f.quest_rep.get("boss" if is_boss else "default", 0)

    def award_for_quest(self, quest):
        fid, amt = self.quest_reward(quest)
        if not fid or amt <= 0:
            return None, 0, None
        gained, tier_up = self.award(fid, amt, reason="quest")
        return fid, gained, tier_up

    def counts_as_dungeon(self, zone):
        """True for any place whose kills a dungeon's Revered cap governs: a real dungeon (or a floor or hidden level of
        one, world/zone_classification.is_dungeon_any), a boss map that's a dungeon in all but name (the Bloodsail
        ships, the Eldest Sequoia: world/dungeon_packs.ALSO_DUNGEONS), and anywhere a faction lists in its
        dungeon_rep, since paying boss rep there is what makes it a dungeon for reputation (Drywhisker Deeps is the
        kobolds' mine, kept off the dungeon list for its ore, and its bosses pay the Forsaken). Only the first kind has
        a heroic, so the rest stop at Revered for good."""
        if not zone:
            return False
        try:
            # combat passes its zone key ("wailing_caverns"), not the display name
            from world.zone_classification import is_dungeon_any
            if is_dungeon_any(zone):
                return True
        except Exception:
            pass
        zk = _zkey(zone)
        try:
            from world.dungeon_packs import ALSO_DUNGEONS
            if zk in {_zkey(z) for z in ALSO_DUNGEONS}:
                return True
        except Exception:
            pass
        return any(zk in f.dungeons for f in self.factions.values())

    def award_for_kill(self, creature_name, zone=None, is_boss=False, heroic=False, tabard=None):
        """Called once per defeated enemy. Most calls are a dict miss and return immediately - this runs
        inside the combat victory loop, so it stays cheap on the overwhelmingly common no-match path.

        Two sources, and a creature can qualify under both: its own entry in a faction's kill_rep, and
        the flat per-boss rate for a BOSS in a dungeon that faction is linked to. When both apply the
        LARGER wins and is paid once - a boss that a faction already named individually should not pay
        twice for being in the room it was always in.

        EVERY MATCHING FACTION IS PAID, not just the first. This used to return on the first hit, which
        quietly made a dungeon the property of whichever faction happened to be earlier in the dict - and
        that is wrong on the ground the game actually has. The Barrens is orc AND tauren country; the
        quilboar in Razorfen raid both. Wailing Caverns paying Orgrimmar and nothing to Thunder Bluff was
        an artefact of iteration order, not a design decision anybody made.

        DUNGEONS STOP AT REVERED unless the dungeon is heroic. Kyle, 18 Nov 2026: "drop rep gain from Dungeons that
        are not heroic beyond revered. This will force players to do heroics to get to exalted!", and 21 Nov: "Ensure
        that all non heroic dungeon rep caps at revered". Every kill inside a dungeon (counts_as_dungeon) pays nothing
        to a faction already at Revered.

        A TABARD (world/tabards.py) moves a heroic dungeon's kill rep to the faction it champions: the kill pays
        the most any faction would have had for it, all of it to the tabard's faction and none to the others.
        Kyle's answers: dungeon kills only, heroics only. Outside a heroic the tabard does nothing.

        Returns a list of (faction_id, gained, tier_up).
        """
        zk = _zkey(zone) if zone else None
        in_dungeon = self.counts_as_dungeon(zone)
        frontier = False
        if is_boss and zone:
            from world.hidden_zones import kind as hidden_kind
            frontier = hidden_kind(zone) == "frontier"
        out, owed = [], []
        for fid, f in self.factions.items():
            amt = f.kill_rep.get(creature_name, 0)
            cap = f.kill_caps.get(creature_name)
            if is_boss and zk and zk in f.dungeons:
                if f.dungeon_per_boss > amt:
                    amt, cap = f.dungeon_per_boss, f.dungeon_caps.get(zk)
            if amt and cap and f.at_least(cap):
                continue                     # this source has given all it gives (a capped kill)
            if frontier and f.frontier_boss_rep:
                amt = max(amt, f.frontier_boss_rep)
            if amt and in_dungeon and not heroic and f.at_least(DUNGEON_CAP):
                continue                     # a normal dungeon gives nothing past Revered
            if amt:
                owed.append((fid, amt))
        champion = self.factions.get(tabard) if tabard else None
        if champion is not None:
            from world.tabards import guild_only
            if guild_only(tabard):
                champion = None              # the Horn's tabard is for the Crafters' Guild's contracts, not heroics
        if heroic and in_dungeon and champion is not None and not champion.secret:
            # the tabard's faction takes the kill: the most any faction would have had, and nobody else gets any.
            # A secret faction's rep never moves: it isn't advertised, so no tabard can point at it or take it.
            moved = [(fid, a) for fid, a in owed if not self.factions[fid].secret]
            owed = [(fid, a) for fid, a in owed if self.factions[fid].secret]
            if moved:
                gained, tier_up = self.award(tabard, max(a for _f, a in moved), reason="kill")
                out.append((tabard, gained, tier_up))
        for fid, amt in owed:
            gained, tier_up = self.award(fid, amt, reason="kill")
            out.append((fid, gained, tier_up))
        return out

    # ---------------------------------------------------------------- gates
    def vendor_unlocks(self, vendor_id):
        """Extra stock this vendor offers at the player's current standing."""
        extra = []
        for f in self.factions.values():
            stock = f.rewards.get("vendor_stock", {})
            table = stock.get(vendor_id, {})
            for tier_id, items in table.items():
                if f.at_least(tier_id):
                    extra.extend(items)
            # THE FACTION'S MOUNT, at Exalted, from its (first) quartermaster (sheets H11 to H13, 19 Nov 2026)
            if table and vendor_id == next(iter(stock)) and f.at_least("exalted"):
                from world.collection import exalted_mount_of
                fid = next((k for k, v in self.factions.items() if v is f), None)
                cid = exalted_mount_of(fid) if fid else None
                if cid:
                    extra.append(f"collection:{cid}")
        return extra

    def vendor_locked(self, vendor_id):
        """[(entry, faction_id, tier_id)] this vendor sells at standings the party hasn't reached yet.

        Kyle, 21 Nov 2026: "how would i know i even want to grind this rep if i cant see what they sell". The
        shelf used to show only what you'd already earned, so a quartermaster at Neutral looked empty. Now the
        whole list shows and these entries carry a lock (ui/screens/vendor_screen.py): visible, not buyable
        until the standing is there. The Exalted mount is listed the same way."""
        out, have = [], set(self.vendor_unlocks(vendor_id))
        for fid, f in self.factions.items():
            stock = f.rewards.get("vendor_stock", {})
            table = stock.get(vendor_id, {})
            for tier_id, items in table.items():
                if not f.at_least(tier_id):
                    out += [(e, fid, tier_id) for e in items if isinstance(e, str) and e not in have]
            if table and vendor_id == next(iter(stock)) and not f.at_least("exalted"):
                from world.collection import exalted_mount_of
                cid = exalted_mount_of(fid)
                if cid:
                    out.append((f"collection:{cid}", fid, "exalted"))
        seen, uniq = set(), []
        for row in out:
            if row[0] not in seen:
                seen.add(row[0])
                uniq.append(row)
        return uniq

    def tier_name(self, faction_id, tier_id):
        f = self.factions.get(faction_id)
        for t in (f.tiers if f else []):
            if t.get("id") == tier_id:
                return t.get("name", tier_id.title())
        return tier_id.replace("_", " ").title()

    def quest_requirement_met(self, quest_id):
        """False only when a quest is explicitly standing-gated and the player is short."""
        # asked for every quest a giver might offer: the gates are indexed once, standing is read live
        gates = getattr(self, "_quest_gates", None)
        if gates is None:
            gates = {}
            for f in self.factions.values():
                for qid, need in (f.rewards.get("quests") or {}).items():
                    if need:
                        gates.setdefault(qid, []).append((f, need))
            self._quest_gates = gates
        return all(f.at_least(need) for f, need in gates.get(quest_id, ()))

    def recruit_requirement_met(self, recruit_id):
        # asked for every recruit on screen every frame: the gates are worked out once, standing is read live
        gates = getattr(self, "_recruit_gates", None)
        if gates is None:
            gates = {}
            for f in self.factions.values():
                r = f.rewards.get("recruit", {})
                if r.get("recruit_id"):
                    gates.setdefault(r["recruit_id"], []).append((f, r.get("standing", "")))
            self._recruit_gates = gates
        return all(f.at_least(need) for f, need in gates.get(recruit_id, ()))

    # ---------------------------------------------------------------- persistence
    def to_dict(self):
        return {"standing": {fid: f.standing for fid, f in self.factions.items() if f.standing}}

    def load_from_dict(self, data):
        for fid, v in (data or {}).get("standing", {}).items():
            f = self.factions.get(fid)
            if f:
                f.standing = int(v)
        # a save that reached Exalted before the titles existed gets them now
        for fid, f in self.factions.items():
            if f.tier_id == "exalted":
                self._grant_exalted_title(fid, commit=False)

    @staticmethod
    def _grant_exalted_title(faction_id, commit=True):
        """Every faction's Exalted title (world/collection.exalted_title), learned the moment you reach it."""
        try:
            from world.collection import grant, exalted_title
            return grant(exalted_title(faction_id), commit=commit)
        except Exception as exc:
            print(f"WARNING: exalted title for {faction_id} failed: {exc}")
            return False

    def reset(self):
        for f in self.factions.values():
            f.standing = 0
        self.last_gain = self.last_tier_up = None


_faction_manager = None


def reward_stock():
    """{item_id: (faction_id, vendor_id, standing)} for everything any faction's standing puts on a shelf,
    read straight from data/factions/factions.json (no player state). A recipe sold only for standing is
    still a vendor recipe: tools/qa_recipe_sources.py counts this as its route, and
    tools/build_recipe_vendors.py leaves it on the faction's shelf instead of adding it to a town's."""
    doc = json.loads((Path(__file__).resolve().parent.parent / "data/factions/factions.json")
                     .read_text(encoding="utf-8"))
    out = {}
    for fid, f in (doc.get("factions") or {}).items():
        for vid, tiers in ((f.get("rewards") or {}).get("vendor_stock") or {}).items():
            for tier, items in tiers.items():
                for item in items:
                    out.setdefault(item, (fid, vid, tier))
    return out


def quartermaster_ids():
    """{vendor_id: faction_id}: every NPC who sells for standing, for the map's reputation icon (Kyle, 17 Nov 2026:
    "Let's have a map icon for Rep Vendors? So they're easy to find."). A SECRET faction's seller is never listed:
    nothing is allowed to point at it."""
    doc = json.loads((Path(__file__).resolve().parent.parent / "data/factions/factions.json")
                     .read_text(encoding="utf-8"))
    out = {}
    for fid, f in (doc.get("factions") or {}).items():
        if f.get("secret"):
            continue
        for vid in ((f.get("rewards") or {}).get("vendor_stock") or {}):
            out.setdefault(vid, fid)
    return out


# ---------------------------------------------------------------------------------------------------------------
# REPUTATION DISCOUNT. Kyle, 18 Nov 2026: "should we deal with the 5%, 10%, 15%, and 20% cheaper things for rep. For
# learning professions, skills, mounts, buying etc. Everything except auction house of course."
# WoW's ladder: Friendly 5%, Honored 10%, Revered 15%, Exalted 20% off whatever a town's people charge you. The
# town is the zone you're standing in; the factions that claim it are the ones whose home it is or whose quest zones
# include it, and the best standing among them sets the price (Moonglade is the Circle's and the Wakened's both).
# Applied inside every gold price an NPC quotes, so the price shown is the price paid: vendors (not barter, not
# buyback), class and profession training, recipes, riding and mounts, flights, bank tabs and the Craftsman's Codex.
# Never the auction house, and never what an NPC pays you.
# ---------------------------------------------------------------------------------------------------------------
#: a normal (not heroic) dungeon pays no faction past this tier (FactionManager.award_for_kill)
DUNGEON_CAP = "revered"

REP_DISCOUNT = {"friendly": 5, "honored": 10, "revered": 15, "exalted": 20}


def _here():
    try:
        from world import zone_manager as ZM
        zm = getattr(ZM, "LIVE", None)
        z = getattr(zm, "current_zone", None) if zm is not None else None
        return getattr(z, "name", None)
    except Exception:
        return None


def factions_for_zone(zone):
    """The factions that call this zone theirs."""
    zk = _zkey(zone) if zone else None
    if not zk:
        return []
    fm = get_faction_manager()
    out = []
    for f in fm.factions.values():
        zones = {_zkey(z) for z in (f.quest_rep or {}).get("zones", [])}
        if f.home_zone:
            zones.add(_zkey(f.home_zone))
        if zk in zones:
            out.append(f)
    return out


def discount(zone=None):
    """(percent, faction) for buying here: the best rep discount any faction that owns the zone gives. (0, None) if
    none does. zone defaults to wherever the player is standing."""
    best = (0, None)
    for f in factions_for_zone(zone or _here()):
        pct = REP_DISCOUNT.get(f.tier_id, 0)
        if pct > best[0]:
            best = (pct, f)
    return best


def rep_price(copper, zone=None):
    """A gold price an NPC quotes, after the reputation discount. Never below 1 copper for something that cost."""
    if not copper or copper <= 0:
        return copper
    pct, _f = discount(zone)
    if not pct:
        return copper
    return max(1, int(round(copper * (1.0 - pct / 100.0))))


def discount_note(zone=None):
    """'Honored with Orgrimmar: 10% off' for a shop's header, or ''."""
    pct, f = discount(zone)
    if not pct:
        return ""
    return f"{f.tier['name']} with {f.name}: {pct}% off"


def get_faction_manager():
    """Module-level singleton, same access pattern as world.quest_manager.get_quest_manager()."""
    global _faction_manager
    if _faction_manager is None:
        _faction_manager = FactionManager()
    return _faction_manager


def reset_faction_manager():
    """Fresh reputation for a new character / before applying a loaded save.

    Same process-lifetime singleton hazard as the recruit manager, and it
    reaches the same place: `rewards.recruit` in factions.json reserves
    companions behind a standing, and `RecruitNPC._faction_gate_met` asks
    this manager. One character's reputation deciding another character's
    gates is wrong on its own; silently unlocking or hiding a companion is
    how it would actually be noticed.
    """
    global _faction_manager
    _faction_manager = FactionManager()
    return _faction_manager
