#!/usr/bin/env python3
"""The achievements keep up with the game, and say nothing about what's shut or hidden.

  1. every zone with ten quests or more has its stories (tools/build_zone_stories.py --write puts in the ones that are missing);
  2. no two share an id, a name or a title;
  3. nothing names a country that hasn't opened, or a hidden place;
  4. every one of them can be measured on a new character without an error;
  5. opened up, Thunvald's countries all have their own.

    PYTHONPATH=.:tools python3 tools/qa_achievements.py
"""
import collections
import contextlib
import io
import re
import sys


def main():
    bad = []
    with contextlib.redirect_stdout(io.StringIO()):
        from build_zone_stories import missing
        from entities.character import Character
        from entities.party import Party
        from world import achievements as A
        from world import raid_tiers
        from world import zone_gates as G
        from world.hidden_zones import registry
        from world.zone_keys import zone_key
        gone = missing()
        L = list(A.all_achievements())
        me = Character("Hero", "Warrior", 1)
        party = Party(me)
    bad += [f"{n} has quests and no achievement" for n in gone.values()]
    for what in ("id", "name", "title"):
        bad += [f"two achievements have the {what} {v}" for v, c in collections.Counter(a[what] for a in L if a.get(what)).items() if c > 1]
    shut = {n for n in A.zone_data()["zones"].values() if G.sealed(n)}
    if not shut:
        bad.append("nothing is shut, so this can't tell whether anything leaks")
    named = re.compile("|".join(rf"\b{re.escape(n)}\b" for n in sorted(shut, key=len, reverse=True))) if shut else None
    hidden = {n for n in registry() if len(n) > 6 and " " in n}
    for a in L:
        text = f"{a['name']} {a['blurb']} {a.get('title') or ''}"
        if named and named.search(text):
            bad.append(f"{a['name']} names a country that hasn't opened")
        if not a.get("hidden") and any(n in text for n in hidden):          # a hidden feat is shown as ??? until it's done
            bad.append(f"an achievement names a hidden place ({a['id']})")
        try:
            float(A.progress(a, me, party))
        except Exception as e:          # noqa: BLE001
            bad.append(f"{a['id']} can't be measured: {e!r}")
    was = raid_tiers.beaten
    raid_tiers.beaten = lambda r, t: True if (r, t) == G._THUNVALD else was(r, t)
    try:
        from world import atlas
        with contextlib.redirect_stdout(io.StringIO()):
            A._LIST = A._BY_ID = None
            atlas.reset_caches()
            new = {a["id"] for a in A.all_achievements()} - {a["id"] for a in L}
        slugs = {zone_key(i[len("zone_all_"):]) for i in new if i.startswith("zone_all_")}
        bad += [f"{n} has no story achievement once it's open" for n in shut if A._zone_counts().get(zone_key(n), 0) >= A.ZONE_MIN and zone_key(n) not in slugs]
    finally:
        raid_tiers.beaten = was
        A._LIST = A._BY_ID = None
    for b in bad[:40]:
        print("  -", b)
    print(f"{len(L)} achievements, {len(new)} more when Thunvald opens: {'OK' if not bad else f'FAIL ({len(bad)})'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
