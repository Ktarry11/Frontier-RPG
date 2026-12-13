"""Shrines and events in the Unmapped: one-off rooms along a depth, each a choice with a plain cost and a plain prize,
and a few that are a gamble on purpose (Kyle, 13 Dec 2026: "variety spice and a touch of chaos").

About two depths in five have one, set down partway along the walk from the start to the boss. You use it once, or
walk on by. The text of a choice says exactly what it does; the flavour is in the description above it.

id -> {"art", "title", "text", "choices": [(choice id, label)]}. What each choice does is Run.resolve_event in
world/unmapped/run.py.
"""
import random

EVENT_CHANCE = 0.40
ART_HEIGHT = 3.0

EVENTS = {
    "black_well": {
        "art": "assets/tiles/deadwind/props/dw_black_well.png",
        "title": "The Bottomless Well",
        "text": "A stone well stands where no well should be, its rope cut and its bucket long gone. You drop a pebble "
                "in and never hear it land. Somewhere far below, something is humming the same three notes over and "
                "over.",
        "choices": [("throw", "Throw in 20 of the Charted Fragments you're carrying. You get a random blessing."),
                    ("drink", "Drink from it. Even odds: your party is fully healed and gets a blessing, or each of "
                              "you loses 20% health and you take a random curse."),
                    ("leave", "Leave it.")],
    },
    "moon_well": {
        "art": "assets/tiles/ashenvale/props/ash_moon_well.png",
        "title": "A Moonwell, Torn Loose",
        "text": "Someone carried a piece of Ashenvale here, well and all, and set it down crooked. The water is still "
                "clear and still cold, and the moon painted on its roof shines with no moon for it to copy.",
        "choices": [("drink", "Drink. Your party is fully healed and its mana restored."),
                    ("flask", "Fill a flask. You get Quiet Mending: your party receives 15% more healing for the "
                              "rest of the run."),
                    ("leave", "Leave it.")],
    },
    "echo_wagon": {
        "art": "assets/tiles/deadwind/props/dw_echo_wagon.png",
        "title": "The Echo Wagon",
        "text": "A merchant's wagon sits here with no merchant and no horse, and it isn't quite solid. You can see the "
                "ground through its wheels. A sign hangs from the side in careful letters: take what you like, leave "
                "what you owe.",
        "choices": [("buy", "Pay 25 of the Charted Fragments you're carrying for a random blessing."),
                    ("sell", "Take 30 Charted Fragments and a random curse."),
                    ("leave", "Leave it.")],
    },
    "skull_totem": {
        "art": "assets/tiles/deadwind/props/dw_skull_totem.png",
        "title": "The Skull Totem",
        "text": "Someone stacked these skulls with care, biggest at the bottom, and the top one is still wearing a "
                "helmet. The horns at the top are wet. It wants something from you, and you've a fair idea what.",
        "choices": [("bleed", "Give blood. Each of you loses 15% of your health now, and you get Borrowed Edge: your "
                              "party deals 8% more damage for the rest of the run."),
                    ("smash", "Knock it down. Its keepers come for you: an elite fight that drops double Charted "
                              "Fragments."),
                    ("leave", "Leave it.")],
    },
    "green_cauldron": {
        "art": "assets/tiles/deadwind/props/dw_ooze_cauldron.png",
        "title": "The Green Cauldron",
        "text": "The cauldron is bubbling with nothing under it to keep it hot. Bones float to the top, turn over once "
                "and sink again. It smells like a swamp, a forge and something sweeter underneath.",
        "choices": [("ladle", "Drink a ladle. One of four things happens, at random: a blessing, a full heal, a "
                              "random curse, or nothing at all."),
                    ("leave", "Leave it.")],
    },
    "antlered_altar": {
        "art": "assets/tiles/ashenvale/props/ash_druid_altar.png",
        "title": "The Antlered Altar",
        "text": "A druid's altar stands here, antlers and all, with candles that are still burning and wax that never "
                "runs. Fresh flowers lie on the cloth, though nothing has grown for a long way in any direction.",
        "choices": [("pray", "Pray. The last curse you took is lifted. If you have none, you get a random blessing "
                              "instead."),
                    ("leave", "Leave it.")],
    },
    "hungry_brazier": {
        "art": "assets/tiles/skull_rock/props/ritual_brazier.png",
        "title": "The Hungry Brazier",
        "text": "Fire burns in a cage of bones and red cloth, and it leans toward you when you come close, the way a "
                "dog leans toward a hand. It would take something you're carrying, and it would take something else "
                "away in trade.",
        "choices": [("feed", "Feed it a piece of gear you haven't banked yet. One random affix is removed for the "
                             "rest of the run."),
                    ("leave", "Leave it.")],
    },
    "green_spire": {
        "art": "assets/tiles/felwood/props/fw_fel_obelisk.png",
        "title": "The Green Spire",
        "text": "A spire of black stone and green crystal hums in a key that makes your teeth ache. The air around it "
                "tastes of copper. Whatever it is, it isn't from any place you've walked through.",
        "choices": [("touch", "Touch it. A random affix from the next tier up is added to your run now, and the run "
                              "pays 25% more Charted Fragments."),
                    ("leave", "Leave it.")],
    },
    "grinning_idol": {
        "art": "assets/tiles/echo_isles/props/jungle_idol.png",
        "title": "The Grinning Idol",
        "text": "A wooden idol grins out of a nest of vines, its mouth stuffed with old coins and teeth. Somebody "
                "tried to pry the coins out before you, and the marks on the wood look like they were made by "
                "fingernails.",
        "choices": [("reach", "Reach into its mouth. Three times in five you pull out 10 to 20 Charted Fragments. The "
                              "other two, it bites, and someone in your party drops to half health."),
                    ("leave", "Leave it.")],
    },
    "runed_block": {
        "art": "assets/props/interiors/ip_rune_altar.png",
        "title": "The Runed Block",
        "text": "A block of carved stone sits here with a hammer left on top, its runes glowing the same blue as the "
                "gate. When you lay a hand on it, you can feel the doors ahead of you shifting in their frames.",
        "choices": [("strike", "Strike the runes. The next set of doors has one more door."),
                    ("leave", "Leave it.")],
    },
    "travellers_pot": {
        "art": "assets/props/interiors/ip_cauldron.png",
        "title": "A Traveller's Pot",
        "text": "Someone left a pot on a cookfire with the stew still going and a ladle hooked on the rim. Their "
                "bedroll's still here, and so is their pack. They aren't, and there are no tracks leading away.",
        "choices": [("eat", "Eat. Your party is fully healed."),
                    ("rummage", "Go through the pack. You find 8 to 15 Charted Fragments, but one time in three its "
                                "owner wants it back: an elite fight."),
                    ("leave", "Leave it.")],
    },
    "painted_totem": {
        "art": "assets/tiles/aspen/props/tau_totem_carved.png",
        "title": "The Painted Totem",
        "text": "A tauren totem stands here alone, painted with red circles and crowned with horns. The paint is "
                "still wet. Whoever looks after it can't be far away.",
        "choices": [("offer", "Leave 10 of the Charted Fragments you're carrying. You get Running Start: every fight "
                              "starts with your party a quarter of a turn ahead."),
                    ("leave", "Leave it.")],
    },
}


#: only through Merchant's Whistle (world/unmapped/loadout.py), at a checkpoint depth, never rolled
SPECIAL = {"merchant"}

EVENTS["merchant"] = {
    "art": "assets/tiles/goblin_shared/props/gob_payroll_cart.png",
    "title": "A Travelling Merchant",
    "text": "A covered wagon has pulled up beside the path as if this were any road in the world. The merchant is a "
            "short woman in three coats who doesn't ask how you got here, and you get the feeling she's stopped "
            "asking anyone. She's selling, and she's buying, and she isn't in a hurry.",
    "choices": [("blessing", "Buy a random blessing for 30 of the Charted Fragments you're carrying."),
                ("patch", "Pay 15 of the Charted Fragments you're carrying to have your party fully healed and its "
                          "mana restored."),
                ("sell", "Sell her one piece of gear you haven't banked yet for 40 Charted Fragments."),
                ("leave", "Leave her to it.")],
}


def pick(rng=random, avoid=()):
    pool = [e for e in EVENTS if e not in avoid and e not in SPECIAL]
    return rng.choice(pool) if pool else None
