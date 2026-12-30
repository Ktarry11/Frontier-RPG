"""HOW MUCH MANA GEAR GIVES (30 Dec 2026).

Kyle, 15 Nov: "I don't want to see a caster spam their abilities and have 0 chance to run out of mana. Same with a Healer." It was true in dungeon blues, and gone by the raids: a spell costs the same whatever
you've got on, and Intellect and Spirit grow about 6% an item level, so a healer in tier 1 gear had four times the bar and could cast 50 to 100 of their biggest heal, and in tier 2 most of them never ran out.
Kyle, 30 Dec: "at a certain point int becomes pointless if we get too much mana", and "I still want the feeling of getting stronger. But not to fully punish gear either."

So a spell's cost stays as it is (your heals hit harder for the same mana), and Intellect and Spirit keep all of their power and crit. Only the MANA they give tapers off past what a fresh 60 in dungeon gear has:
    the bar        full up to POOL_KNEE, and after that it grows with the POOL_POWER of what's there
    the regen      Spirit's and MP5's the same way, each with a knee of its own
More is always more. No piece of gear can make anybody's bar smaller. Checked by tools/qa_mana_curve.py; measured by tools/measure_mana.py.
"""
#: everything here is before the world curve (combat/world_curve.py): a fresh 60 in dungeon blues has about 3,600 of mana, 150 Spirit, and a little MP5
POOL_KNEE, POOL_POWER = 3600.0, 0.14
SPIRIT_KNEE, SPIRIT_POWER = 150.0, 0.12
MP5_KNEE, MP5_POWER = 30.0, 0.35


def taper(x, knee, power):
    return float(x) if x <= knee else knee * (x / knee) ** power


def slope(x, knee, power):
    """What one more point is worth here, against a point below the knee."""
    return 1.0 if x <= knee else power * (x / knee) ** (power - 1)


def pool(raw):
    return taper(raw, POOL_KNEE, POOL_POWER)


def regen_spirit(spirit):
    return taper(spirit, SPIRIT_KNEE, SPIRIT_POWER)


def regen_mp5(mp5):
    return taper(mp5, MP5_KNEE, MP5_POWER)
