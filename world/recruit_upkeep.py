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

#: Their own words for it, for recruits who have them (Kyle: "Show some of my husband's complaint about no water etc").
#: The five's four, in their voices (docs/recruits/*.md voice notes). Anyone not here uses the lines above.
VOICED = {
    "tarek_templar": {      # civil engineer, fourteen years of it water: pumps, pressure, pipes
        "drinking": ("Give me a minute. When a pump runs dry, you stop and prime it.",
                     "Sit down a moment. Drink something yourself too. Have you eaten?",
                     "Pressure's low. Two minutes and I'm back to working order."),
        "dry": ("Fourteen years keeping water running for a city, and I didn't pack one flask. The casters are running "
                "dry, and it's my fault. Don't tell anyone.",
                "We're out of water. No water, no spells. Next town, I'm buying enough for all of us, and counting it.",
                "No water left, and the healer's pressure is dropping. I'll check the bags before we leave next time."),
    },
    "faris_shaman": {       # gentle, slow, talks to water as if it's a person
        "drinking": ("A moment. Water first, then we go.",
                     "Sit with me a little. The next ones will wait for us.",
                     "Shh. Let me drink. The water's been patient with me, so I'll be patient too."),
        "dry": ("The bags are dry, habibi, and so am I. My healing won't last. Next river we pass, I'll ask it nicely.",
                "We forgot the water. It's alright. Inshallah the next town has a good well, before my spirits run out.",
                "Nothing left to drink, and the spirits answer slower when I'm thirsty. Yalla, let's not take long."),
    },
    "kourosh_mage": {       # actuary: odds on everything, cheerfully
        "drinking": ("Give me a minute. My odds improve considerably after a drink.",
                     "Drinking. Each sip moves the next pull about four percent in our favour.",
                     "One moment, jan. I'd rather not cast on credit."),
        "dry": ("No water, and my mana's at a figure I'd rather not say. I'd put the next pull at sixty percent.",
                "We've forgotten the water. Someone always does, statistically. My spellbook is taking it personally.",
                "The bags are empty, jan. I'll be casting on hope, which has a poor track record."),
    },
    "kesten_the_catalogued": {   # exact numbers, slightly formal, never "about"
        "drinking": ("One moment. I'm at thirty-one percent, and I'd like to be at a hundred.",
                     "I'll be twenty seconds. Please don't pull anything.",
                     "Drinking. I'll tell you when I'm ready, not before."),
        "dry": ("There's no water in the bags. I counted twice. My runes will last nine more casts, perhaps ten.",
                "We have no drink left. None. I've noted it for the next town, beside my mana, which is also low.",
                "No water. I'd write it down, but I'd rather someone simply bought some before my glyphs go dark."),
    },
}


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
