"""
Recruits look after their own mana between fights: under 40% they drink from the party's bags, and now and then they
say so.

Kyle, 5 Dec 2026, after the dungeon screen (tools/sim_dungeon_runs.py) showed a party that never pressed Q wiping
about nine pulls in with the healer on ~10% mana - the playtest wipe on Mutanus: "Recruits drink when under 40% and
complain sometimes when low". Before this a recruit only ever drank when the player pressed Q for everyone.

Only recruits: the player's own character is the player's call. Drinks come from the player's bags, best first, the
same stock and order Q uses (OverworldScreen._rest_stock). Drinking ends the moment a fight starts, as it always has.

Talk, kept rare (Kyle: "They can sometimes comment that they forgot drinks etc if we are out. Don't make it obnoxious
though or spammy"): a line some of the times a recruit sits down to drink, and ONE line when the bags run dry - said
once per dry spell, not again until there's been water in the bags since. One line at a time through the banter
panel, never more often than GRUMBLE_GAP.
"""
import random

DRINK_BELOW = 0.40
#: seconds between checks: often enough to catch the end of a fight, cheap enough for every frame's update
CHECK_EVERY = 1.0
#: a recruit talks about it at most this often (any recruit, any of these lines)
GRUMBLE_GAP = 180.0
#: and only some of the times they sit down to drink
GRUMBLE_CHANCE = 0.25

DRINKING = (
    "Give me a moment. I'm running on fumes.",
    "Hold up, I need a drink before the next one.",
    "Nearly dry. Let me get something back first.",
    "Another pull like that and I'll be swinging a stick at them. Drinking.",
    "Wait for me. My mana's almost gone.",
    "Sit tight a second, I'm topping up.",
    "That one cost me. Drinking now.",
)
#: every one of these says, without saying "mana", what the water was for (Kyle: "Indicate that it's a mana issue too,
#: subtly...since water/drinks are for mana")
NOTHING_TO_DRINK = (
    "I'm nearly out of mana, and there's nothing in the bags to drink.",
    "We're out of water. My spells won't keep this up for long.",
    "No water left? Then don't expect much magic from me next pull.",
    "Somebody buy water next time we're in town. I'm casting on empty.",
    "I could've sworn I packed water. My mana could've sworn it too.",
    "Who was meant to bring the drinks? Because it wasn't me. ...Fine, it might've been me. Either way, I'm running dry.",
    "We forgot the water, didn't we. Hope nobody needs a big spell soon.",
)

#: Their own words for it, for recruits who have them: data/npcs/recruit_upkeep_lines.json (every mana user, from their
#: voice notes; Kyle: "Write for mana users"). Anyone not there uses the lines above.
def _load_voiced():
    import json
    import os
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "data", "npcs", "recruit_upkeep_lines.json")
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f).get("lines", {})
    except (OSError, ValueError):
        return {}


VOICED = _load_voiced()


def _line(member, kind):
    own = VOICED.get(getattr(member, "recruit_id", None) or "", {}).get(kind)
    return random.choice(own or (DRINKING if kind == "drinking" else NOTHING_TO_DRINK))


class RecruitUpkeep:
    def __init__(self):
        self._clock = 0.0
        self._since_said = GRUMBLE_GAP       # free to speak at the start
        self._dry_said = False               # the bags-are-dry line is said once until there's water again

    def tick(self, dt, player, party, stock_of, in_combat=False):
        """Call every overworld frame. stock_of(kind) -> the bags' drinks, best first (OverworldScreen._rest_stock).
        Returns [(member, text)] lines to show (at most one)."""
        self._since_said += dt
        self._clock += dt
        if self._clock < CHECK_EVERY or in_combat:
            return []
        self._clock = 0.0
        recruits = [m for m in (getattr(party, "members", None) or [])
                    if m is not None and m is not player and getattr(m, "current_health", 0) > 0
                    and getattr(m, "mana", 0) > 0]
        low = [m for m in recruits if m.current_mana < DRINK_BELOW * m.mana
               and not any(k == "drink" for k, _n, _left in m.consumable_regen_active())]
        if not low:
            return []
        stock = None
        drank, dry = [], []
        for m in low:
            if stock is None:
                stock = list(stock_of("drink") or [])
            choice = next((c for c in stock if c.quantity > 0 and c.can_use(m)), None)
            if choice is not None and choice.use(m):
                drank.append(m)
            else:
                dry.append(m)
        if drank:
            self._dry_said = False
        talk = []
        if dry and not self._dry_said:
            if self._since_said >= GRUMBLE_GAP / 3:          # waits out a line just said, then says it once
                self._dry_said = True
                # anyone with words of their own for it can be the one to say so, thirsty or not: Tarek has no mana
                # bar, but he spent fourteen years keeping a city's water running and he'll notice the bags are dry
                voiced = [m for m in (getattr(party, "members", None) or [])
                          if m is not player and getattr(m, "current_health", 0) > 0
                          and getattr(m, "recruit_id", None) in VOICED]
                who = random.choice(list(dict.fromkeys(dry + voiced)))
                talk = [(who, _line(who, "dry"))]
                self._since_said = 0.0
        elif drank and self._since_said >= GRUMBLE_GAP and random.random() < GRUMBLE_CHANCE:
            who = random.choice(drank)
            talk = [(who, _line(who, "drinking"))]
            self._since_said = 0.0
        return talk


_UPKEEP = None


def get_upkeep():
    global _UPKEEP
    if _UPKEEP is None:
        _UPKEEP = RecruitUpkeep()
    return _UPKEEP
