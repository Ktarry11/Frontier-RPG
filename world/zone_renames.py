"""Places that have been given a better name since somebody saved their game in them.

A save knows a place by its name, so one made in the old name's day would drop you at the start of the world. The names are put
right in the save's own dictionaries before anything reads them (core/game_state.py), and only in the parts that are about places.
"""

#: 25 Dec 2026: the joke places got their real names
RENAMED = {
    "The Snow Globe": "The Glass Vale", "The Mantelpiece": "The Giant's Hall", "The Penny": "The Sunken Queen",
    "The Bucket": "The Frog's Well", "The Birthday": "The Birthday Table", "The Cracker": "The Midwinter Chest",
    "The Dropped Crook": "The Lambing Cave", "The Cowbell": "The Bell Cave", "The Big Drum": "The Thunder Hole",
    "The Squeezebox": "The Breathing Cave",
}


def put_right(value):
    """The same data with every old place name replaced, keys too. Anything that isn't one comes back as it was."""
    if isinstance(value, str):
        return RENAMED.get(value, value)
    if isinstance(value, list):
        return [put_right(v) for v in value]
    if isinstance(value, dict):
        return {(RENAMED.get(k, k) if isinstance(k, str) else k): put_right(v) for k, v in value.items()}
    return value
