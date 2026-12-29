"""Scripted quest fights: a fixed spot, fixed waves fought back to back, won once.

Kyle, 30 Nov 2026, on Mulgore's Act 1 defence at Eclipsed Taurajo's wall: "Towns never have fights - wait can we ensure
its scripted and not random fights in town? if so we do it in town". A town has no encounter table and never rolls a
fight; a quest fight is the one way a fight starts there, and only while a quest is waiting for it.

HOW IT WORKS
  data/quests/quest_fights.json   fight id -> {zone, at: [x, y], radius, waves: [[creature, ...], ...], level,
                                   intro, between: [line per wave after the first], won}
  "tune": {health, damage} (optional) scales everything in the fight: a creature built to be met alone, with company.
  "trial" names the rule that it's fought by (combat/encounters/trials.py), and "guest" is somebody who's in it and isn't in your party.
  A quest objective of type "fight" with target <fight id> is what arms it: step within `radius` of `at` while that
  objective is unfinished and wave 1 starts. Win it and wave 2 starts straight away, no rest, and so on. Win the last
  and the objective completes (QuestManager.record_fight_won), so it can never fire again. Lose or flee and the fight
  resets to wave 1 and waits for you; nothing it costs you is different from any other wipe.
"""
import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "quest_fights.json"
_FIGHTS = None


def fights():
    global _FIGHTS
    if _FIGHTS is None:
        try:
            _FIGHTS = json.loads(_PATH.read_text(encoding="utf-8")).get("fights") or {}
        except (OSError, ValueError):
            _FIGHTS = {}
    return _FIGHTS


def star_strength():
    """How much harder a prestige quest's fight is for this party ("stars": true). Kyle, 26 Dec 2026: "How do we capture the essence of the fact that
    players will be stronger by then". 120 points spent is about twice the damage and half again the staying power (tools/sim_prestige.py), so
    that's what the enemies get, by what the people who are there have lit between them."""
    from world.constellation import spent
    from world.player_difficulty import _PARTY
    who = [m for m in getattr(_PARTY, "members", None) or () if getattr(m, "stars", None) is not None]
    n = sum(spent(m) for m in who) / len(who) if who else 0
    return {"health": 1 + n / 120, "damage": 1 + n / 240}


class QuestFightRunner:
    """The fight in progress, if any: which one, and which wave is up."""

    def __init__(self):
        self.fight_id = None
        self.wave = 0
        self.tier = "normal"                 # a hunt's difficulty (world/raid_tiers.py)

    @property
    def active(self):
        return self.fight_id is not None

    def _armed(self, fight_id):
        """True while some active quest still needs this fight won (or, for a raid on your town, while it waits)."""
        if fight_id == "town_raid":
            from world.town.raids import armed
            return armed()
        from world.quest import ObjectiveType, QuestStatus
        from world.quest_manager import get_quest_manager
        for q in get_quest_manager().quests.values():
            if q.status != QuestStatus.ACTIVE:
                continue
            for o in q.objectives:
                if o.objective_type == ObjectiveType.FIGHT and o.target == fight_id and not o.is_complete():
                    return True
        return False

    def check(self, zone_name, x, y):
        """A step at (x, y) in zone_name: the fight id it starts, or None."""
        if self.active:
            return None
        from world.zone_keys import zone_key
        here = zone_key(zone_name or "")
        for fid, f in fights().items():
            if zone_key(f.get("zone") or "") != here:
                continue
            ax, ay = f["at"]
            r = float(f.get("radius", 2))
            if (x - ax) ** 2 + (y - ay) ** 2 > r * r:
                if self.lost_one == fid:
                    self.lost_one = None
                continue
            if self.lost_one == fid:                      # you've just lost it: walk away, and come back when you're ready
                continue
            if self._armed(fid):
                return fid
        return None

    def start(self, fight_id, creature_manager, party=None, tier="normal"):
        self.fight_id, self.wave, self.tier = fight_id, 0, tier
        # "scales": true (the recruits' personal quests, world/recruit_quests.py): a recruit becomes a Friend at any
        # level, so their fight meets the party where it is, never below its own level
        self.party_level = None
        if party is not None and fights()[fight_id].get("scales"):
            try:
                from combat.difficulty import party_average_level
                self.party_level = int(party_average_level(party))
            except Exception:
                self.party_level = None
        # "trial" is a fight's own rule (combat/encounters/trials.py), and "guest" is somebody who's in it and isn't in your party
        if party is not None and fights()[fight_id].get("guest"):
            from combat.encounters.trials import guest_for
            self.party = party
            party.join_guest(guest_for(fights()[fight_id], party))
        return self.enemies(creature_manager)

    party = None
    lost_one = None

    def trial(self):
        """The rule of the fight that's on, or None."""
        return fights().get(self.fight_id, {}).get("trial") if self.fight_id else None

    def _guest_leaves(self):
        if self.party is not None:
            self.party.guest_leaves()
            self.party = None

    def enemies(self, creature_manager):
        f = fights()[self.fight_id]
        zone = f.get("zone")
        level = f.get("level")
        if getattr(self, "party_level", None) and level:
            level = max(level, self.party_level)
        if level and self.wave == len(f["waves"]) - 1:
            level += int(f.get("leader_levels", 0))       # a raid's leader comes in a little above the rest
        out = []
        for name in f["waves"][self.wave]:
            m = creature_manager.spawn_creature(name, level=level, zone_name=zone)
            if m is not None and f.get("rescale_kits"):
                # a raid's waves are everyday creatures fought at your level: their kits follow (creature_manager)
                d = creature_manager.creatures.get(name, {}) if hasattr(creature_manager, "creatures") else {}
                if not d.get("kit_level") and d.get("level_range"):
                    from world.creature_manager import rescale_kit
                    rescale_kit(m, sum(d["level_range"]) / 2.0)
            if m is not None:
                # "tune": {health, damage}: a creature built to be met alone, met here with company
                tune = dict(f.get("tune") or {})
                if f.get("stars"):
                    for what, by in star_strength().items():
                        tune[what] = tune.get(what, 1.0) * by
                for what, by in tune.items():
                    setattr(m, f"_fight_{what}", float(by))
                if tune:
                    from world.difficulty import apply_health
                    apply_health(m)
                m.location_type = "open"
                if self.tier != "normal":
                    m._raid_tier = self.tier
                out.append(m)
        return out

    def line(self):
        """What's said as the current wave starts."""
        f = fights()[self.fight_id]
        if self.wave == 0:
            return f.get("intro")
        between = f.get("between") or []
        return between[self.wave - 1] if self.wave - 1 < len(between) else None

    def won_wave(self, creature_manager):
        """After a won fight: the next wave's enemies, or None when the last one is done (and the quest credited)."""
        f = fights()[self.fight_id]
        self.wave += 1
        if self.wave < len(f["waves"]):
            return self.enemies(creature_manager)
        if self.fight_id == "town_raid":
            self.raid_won = True                 # the combat screen pays the spoils (world/town/raids.won)
        else:
            from world.quest_manager import get_quest_manager
            get_quest_manager().record_fight_won(self.fight_id)
            from world.raid_tiers import hunt_of, note_beaten
            hunt = hunt_of(self.fight_id)
            if hunt:
                note_beaten(hunt, self.tier)
        self.fight_id, self.wave = None, 0
        self._guest_leaves()
        return None

    def lost(self, fled=False):
        """Lost or fled: back to wave 1, waiting where it was. A raid on your town that you lose (not flee) is over:
        the raiders take the day's rent and goods (world/town/raids.lost)."""
        if self.fight_id == "town_raid" and not fled:
            from world.town.raids import lost
            from world.town.works import now
            lost(now())
        fid, self.fight_id, self.wave = self.fight_id, None, 0
        self._guest_leaves()
        if fights().get(fid, {}).get("trial"):
            self.lost_one = fid

    def won_text(self, fight_id):
        return fights().get(fight_id, {}).get("won")


_RUNNER = QuestFightRunner()


def runner():
    return _RUNNER
