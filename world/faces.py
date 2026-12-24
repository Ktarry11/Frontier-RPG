"""Who looks like what, worked out once over everybody in the world.

An NPC's look is a number into the looks its race and gender have, written by whoever wrote the NPC, and three things went
wrong with that (found by tools/qa_npc_appearance.py, 24 Dec 2026):
  - a number past the end of the list was clamped to the last look, so every night elf in the Lantern Provinces was the same
    man with two glowing blades;
  - night elves, dwarves, gnomes and goblins have one list between the men and the women, and so do the first looks of the
    orcs, Forsaken, tauren, trolls and blood elves, so plenty of women had beards;
  - a town could hand one face to eight people.
So a look that's out of range or somebody else's gender is swapped for one that fits, and so is the third of the same face in
one place (two is a pair of guards). Everything else keeps the look it was given. The swap goes by the NPC's id, so the same
person always looks the same.
"""
import collections
import json
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

#: the looks at the front of each shared list, by who's drawn in them (looked at one by one, 24 Dec 2026)
MEN = {"night_elf": {0, 2, 3, 6, 8, 10}, "blood_elf": {1, 3, 6, 8, 10}, "orc": set(range(0, 10)), "forsaken": set(range(0, 8)),
       "tauren": set(range(0, 10)), "troll": set(range(0, 10)), "dwarf": set(range(0, 6)), "gnome": set(range(0, 6)),
       "goblin": set(range(0, 12))}
WOMEN = {"night_elf": {1, 4, 5, 7, 9}, "blood_elf": {0, 2, 4, 5, 7, 9}, "orc": set(range(10, 22)), "forsaken": set(range(8, 16)),
         "tauren": set(range(10, 20)), "troll": set(range(10, 20)), "dwarf": set(range(6, 12)), "gnome": set(range(6, 12)),
         "goblin": set(range(12, 24))}
#: this many of one face in one place before the next gets another
PAIR = 2

_TABLE = None


def looks(race, gender):
    """Every look that's right for this race and gender, as numbers into its list."""
    from world import race_registry as R
    race = R.race_key(race)
    g = R.get_gender(race, gender)
    if g is None:
        return []
    wrong = (WOMEN if gender == "male" else MEN if gender == "female" else {}).get(race, set())
    return [i for i in range(len(g.variants)) if i not in wrong]


def spread(people):
    """{id: look} for (id, zone, race, gender, look, counts) rows. `counts` is False for people who share a tile and are
    never seen together (the class trainers): they get a look that fits and don't use one up."""
    used = collections.defaultdict(collections.Counter)
    out = {}
    for pid, zone, race, gender, look, counts in people:
        fits = looks(race, gender)
        if not fits:
            out[pid] = look
            continue
        seen = used[(zone, race, gender)]
        if look not in fits or (counts and seen[look] >= PAIR and min(seen[i] for i in fits) < seen[look]):
            look = min(fits, key=lambda i: (seen[i], zlib.crc32(f"{pid}:{i}".encode("utf-8"))))
        if counts:
            seen[look] += 1
        out[pid] = look
    return out


def _load():
    from world.race_registry import get_zone_default_race, race_key
    from world.zone_keys import zone_key
    people = []
    for path, key, idk in (("data/npcs/vendors.json", "vendors", "vendor_id"), ("data/npcs/ambient_npcs.json", "npcs", "npc_id")):
        for r in json.loads((ROOT / path).read_text(encoding="utf-8"))[key]:
            if r.get("prop") or r.get("invisible"):
                continue
            zone = zone_key(str(r.get("zone", "")))
            race = race_key(r.get("race") or get_zone_default_race(r.get("zone")))
            people.append((r[idk], zone, race, r.get("gender", "male"), r.get("appearance_variant", 0) or 0, not r.get("trains_class")))
    return spread(people)


def look_of(pid, given=0):
    """The look somebody in the data files wears; anybody else keeps the one they came with."""
    global _TABLE
    if _TABLE is None:
        try:
            _TABLE = _load()
        except Exception as exc:                            # noqa: BLE001 - nobody's face is worth a crash
            print(f"[faces] {exc}")
            _TABLE = {}
    return _TABLE.get(pid, given)
