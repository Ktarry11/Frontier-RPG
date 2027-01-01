"""Places that have been given a better name since somebody saved their game in them.

A save knows a place by its name, so one made in the old name's day would drop you at the start of the world. The names are put
right in the save's own dictionaries before anything reads them (core/game_state.py), and only in the parts that are about places.
"""
import json
from functools import lru_cache
from pathlib import Path

#: 25 Dec 2026: the joke places got their real names
RENAMED = {
    "The Snow Globe": "The Glass Vale", "The Mantelpiece": "The Giant's Hall", "The Penny": "The Sunken Queen",
    "The Bucket": "The Frog's Well", "The Birthday": "The Birthday Table", "The Cracker": "The Midwinter Chest",
    "The Dropped Crook": "The Lambing Cave", "The Cowbell": "The Bell Cave", "The Big Drum": "The Thunder Hole",
    "The Squeezebox": "The Breathing Cave",
    # 1 Jan 2027: a level 21-23 cave, and "The Pumphouse" is a level 11-14 dungeon on the other continent. Kyle took one for the other
    "The Pump House": "The Millward Waterworks",
}


@lru_cache(maxsize=1)
def _creatures():
    """31 Dec 2026: 870 creatures and 2,800 attacks got plainer names. {"creatures": {old: new}, "abilities": {old: new}}"""
    try:
        return json.loads((Path(__file__).resolve().parent.parent / "data/creatures/renamed.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}


def creature(name):
    return _creatures().get("creatures", {}).get(name, name)


def attack(name):
    return _creatures().get("abilities", {}).get(name, name)


def _now(name):
    return RENAMED.get(name) or creature(name)


def put_right(value):
    """The same data with every old place or creature name replaced, keys too. Anything that isn't one comes back as it was."""
    if isinstance(value, str):
        return _now(value)
    if isinstance(value, list):
        return [put_right(v) for v in value]
    if isinstance(value, dict):
        return {(_now(k) if isinstance(k, str) else k): put_right(v) for k, v in value.items()}
    return value
