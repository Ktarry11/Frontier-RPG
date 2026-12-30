#!/usr/bin/env python3
"""Thunvald's shut until you've beaten the Fallen Bluff on Unbound (world/zone_gates.ZONE_NEEDS_RAID; Kyle, 27 Dec 2026: "Just so people don't go there").

Checks that every map in one of its zones is behind the gate, that every way in says so and says it in plain words, that nothing mentions it before then, and that all of it opens together.

    PYTHONPATH=. python3 tools/qa_thunvald_gate.py
"""
import os
import sys

os.environ.update(SDL_VIDEODRIVER="dummy", SDL_AUDIODRIVER="dummy")
sys.path.insert(0, ".")
from types import SimpleNamespace  # noqa: E402

from world.mythic import WINGS  # noqa: E402
from world import achievements, atlas, homebrew_zones as H, raid_tiers, storied, zone_gates as G  # noqa: E402


def main():
    bad = []
    who = SimpleNamespace(level=60, prestige_level=20)
    home = [n for n, z in H.ZONES.items() if any(o in G.ZONE_NEEDS_RAID for o in z["open"])]
    maps = {m for n in home for m in list(H.ZONES[n]["open"]) + list(H.deeps(H.ZONES[n]).FLOORS)}
    maps |= {w["zone"] for run, w in WINGS.items() if run in maps}
    from world import raid                                      # and the raids whose way in is on one of them (docs/himmelhval_raid.md)
    ours_r = {rid: r for rid, r in raid.raids().items() if r.get("tier") == 2}
    maps |= {m for r in ours_r.values() for m in r["maps"]}
    bad += [f"{m} isn't behind the gate" for m in sorted(maps - set(G.ZONE_NEEDS_RAID))] + [f"{m} is behind the gate, and it isn't a map" for m in sorted(set(G.ZONE_NEEDS_RAID) - maps - {"The Nine of Thunvald"})]          # (the nine have a page in the Atlas, and no map)
    bad += [f"{m} has nowhere to put somebody who shouldn't be there" for m in maps if not G.fallback_for(m)]
    beaten, opened = raid_tiers.beaten, {"yes": False}
    raid_tiers.beaten = lambda rid, tier: opened["yes"] if (rid, tier) == G._THUNVALD else beaten(rid, tier)
    try:
        for m in sorted(maps):
            r = G.refusal(m, who)
            if not r or "Fallen Bluff on Unbound" not in r:
                bad.append(f"{m} lets you in, or it doesn't say why not: {r}")
        for (n, z) in ((n, H.ZONES[n]) for n in home):
            bad += [f"the way into {d[5]} from {d[0]} has no words of its own" for d in z["doors"] if d[0] not in maps and d[5] not in G._RAID_REFUSALS]

        def said():
            achievements._LIST = None
            return ([a for a in achievements.all_achievements() if any(m in str(a).replace("The Unlit Priestess", "") for m in maps)]        # she's somebody else, and she was here first
                    , [d["run"] for d in atlas.visible() if d["run"] in maps], [s for s, d in storied.everything().items() if d["zone"] in maps and storied.yours(s, who)])
        for what, got in zip(("an achievement", "a page of the Atlas", "a Storied piece"), said()):
            if got:
                bad.append(f"{what} mentions it before it's open: {str(got[0])[:120]}")
        # nor does any shop have it, for marks, crowns or anything else (28 Dec 2026)
        import json
        from world.vendor_stock import not_yet
        ours = {b for slug in {h.lower().replace(" ", "_") for h in home} for b in json.load(open(f"data/loot/{slug}_loot.json", encoding="utf-8"))}
        hr = json.load(open("data/items/heroic_rewards.json", encoding="utf-8"))["heroic_only"]
        ours |= {b for b in hr if (atlas.run_of_boss(b) or "") in maps}
        only = {f"unique:{hr[b]}" for b in ours if b in hr}
        shelf = {i for v in json.load(open("data/npcs/vendors.json", encoding="utf-8"))["vendors"] for i in v.get("sells") or []
                 if isinstance(i, str) and (i in only or i.partition(":")[2].partition("|")[0] in ours)}
        if len(shelf) < 50:
            bad.append("this check can't read the shops' shelves any more")
        bad += [f"a shop has {i}" for i in sorted(shelf) if not not_yet(i, who)][:10]
        # and no callboard's got a notice about it, any day of the year
        from world import callboard as CB
        ours_cb = {q["quest_id"] for q in CB.data()["quests"] if (q["callboard"].get("dungeon") or CB.zone_name(q["callboard"].get("zone"))) in maps}
        if len(ours_cb) < 200:
            bad.append(f"only {len(ours_cb)} callboard notices are Thunvald's")
        seen = set().union(*(CB.today(d) for d in range(365)))
        bad += [f"a callboard has {i}" for i in sorted(seen & ours_cb)][:10]
        opened["yes"] = True
        late = set().union(*(CB.today(d) for d in range(365)))
        bad += [f"it's open, and no callboard ever has {i}" for i in sorted(ours_cb - late) if not i.startswith("cbd_")][:10]
        bad += [f"it's open, and the shop still won't show you {i}" for i in sorted(shelf) if not_yet(i, who)][:10]
        bad += [f"{m} still won't let you in: {G.refusal(m, who)}" for m in sorted(maps) if G.refusal(m, who) and raid.raid_of_zone(m) not in ours_r]       # a raid wants its quest done as well
        for what, got in zip(("achievement", "page of the Atlas", "Storied piece"), said()):
            if not got:
                bad.append(f"it's open, and there's no {what} for it")
        # and nothing that drops there turns up at the auction house, either way
        from world.market import catalog
        names = set()
        for slug in {h.lower().replace(" ", "_") for h in home} | {f"raid_{r}" for r in ours_r}:
            for boss, rows in json.load(open(f"data/loot/{slug}_loot.json", encoding="utf-8")).items():
                names |= {r["name"] for r in rows if isinstance(r, dict) and r.get("name")} if isinstance(rows, list) else set()
        sold = {str(getattr(e, "name", "") or getattr(getattr(e, "item", None), "name", "")) for e in catalog.entries().values()}
        if len(sold) < 1000:
            bad.append("this check can't read the auction house's names any more")
        bad += [f"the auction house sells {n}" for n in sorted(names & sold)]
        # what the Frontier Quartermasters want for a piece from up there (world/shelf_prices.py): never what they'd ask for one from down here
        from world.shelf_prices import in_thunvald
        fq = next(v for v in json.load(open("data/npcs/vendors.json", encoding="utf-8"))["vendors"] if v["vendor_id"] == "fq_orgrimmar")["barter"]
        for label, prices, least in (("Crowns", fq["by_line"]["mythic"]["prices"], 90), ("Marks", fq["prices"], 36)):
            up = {k: n for k, n in prices.items() if k.startswith(("mythicdrop:", "heroicdrop:")) and in_thunvald(k.split(":", 1)[1].split("|")[0])}
            cheap = [k for k, n in up.items() if n < least]
            if not up or cheap:
                bad.append(f"{len(cheap)} of {len(up)} of Thunvald's pieces go for under {least} {label}: {cheap[:3]}")
    finally:
        raid_tiers.beaten = beaten
        achievements._LIST = None
    print("\n".join("  " + b for b in bad) or f"PASS: {len(maps)} maps in {len(home)} zones, shut together and opened together")
    return bool(bad)


if __name__ == "__main__":
    sys.exit(main())
