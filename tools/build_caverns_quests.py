#!/usr/bin/env python3
"""
The Caverns of Time's quests (60): the letter, the Long Lodge and the first three ages. Idempotent.

    PYTHONPATH=. python3 tools/build_caverns_quests.py

The text is tools/caverns_quests.py; the rules are the shared zone builder's (tools/build_shattered_reaches_quests.py, the way
tools/build_silithus_quests.py uses it). Writes data/quests/caverns.json, the quest drops, the letter and the reputation. The
chains' last quests pay in things made by hand (FINALES), and the story's end pays an epic (EPIC_FINALE).
"""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_shattered_reaches_quests as B  # noqa: E402
from tools import caverns_quests as SQ  # noqa: E402

OUT = ROOT / "data/quests/caverns.json"
B.SQ, B.OUT = SQ, OUT
B.FACTION_BY_GIVER, B.FACTION_BY_STARTER, B.DEFAULT_FACTION = dict(SQ.FACTIONS), {q: "the_long_hunt" for q in SQ.STARTER_IDS.values()}, "the_long_hunt"
B.ID_PREFIX, B.ITEM_PREFIX = "cv_", "cvg_"
B.XP = lambda lvl: 80 * lvl - 360          # noqa: E731
B.GOLD = lambda lvl: 300 * lvl - 600       # noqa: E731
B.MAX_PER_GIVER = 5
B.MAPS = {
    SQ.LODGE: ("tools.handbuilt_caverns_lodge", "START", None),
    SQ.SHORE: ("tools.handbuilt_caverns_shore", "START", ("The Unnamed Shore",)), SQ.HILLS: ("tools.handbuilt_caverns_hills", "START", ("The Unfinished Hills",)),
    SQ.LANTERN: ("tools.handbuilt_caverns_lantern", "START", ("The Lantern Provinces",)), SQ.ROAD: ("tools.handbuilt_caverns_moonroad", "START", ("The Moon Road",)),
    SQ.QUIET: ("tools.handbuilt_caverns_quiet", "START", ("The Quiet Azeroth",)),
    SQ.LOWER.SEA: ("tools.handbuilt_caverns_stopped", "START", ("The Stopped Sea",)), SQ.LOWER.BURN: ("tools.handbuilt_caverns_burning", "START", ("The Long Burning",)),
    SQ.LOWER.GROWN: ("tools.handbuilt_caverns_grown", "START", ("The Grown-Over City",)), SQ.LOWER.UNDER: ("tools.handbuilt_caverns_under", "START", ("Under the Drag",)),
    SQ.LOWER.COURT: ("tools.handbuilt_caverns_redcourt", "START", ("The Red Court",)),
}
from tools import handbuilt_caverns_deeps as DEEP  # noqa: E402
B.MAPS.update({f.lower().replace(" ", "_"): (None, None, (DEEP.REGION[f], f)) for f in DEEP.FLOORS})        # the five dungeons
B.CAVES = set()                # whoever sends you into one is standing in its age, near its door
B.HUB_SHARE = 0.35        # the ages are places you go and stand in, so the people out in them give more than half
FINALE_ILVL, LOWER_ILVL, EPIC_ILVL = 66, 67, 69
HUES = (0.09, 0.98, 0.62, 0.78, 0.36)

_voice = B.voice_problems
_BROKEN = {t for q in SQ.build() for t in ([q["description"], q["accept_text"]] if q["giver_npc_id"] in SQ.BROKEN else []) + (
    [q["turn_in_text"]] if q.get("turn_in_npc_id", q["giver_npc_id"]) in SQ.BROKEN else [])}
B.voice_problems = lambda text: [] if text in _BROKEN else _voice(text)


def finales():
    """The hand-made prizes, in place of the shared builder's, on the last quest of each chain."""
    import tools.build_gallery_zero_loot as GZ
    from curve_pass import fix_armour
    from tools.build_fallen_bluff_loot import _make
    import tools.build_sea_exalted  # noqa: F401  (its lines for jewellery anybody can wear)
    from tools.reward_icons import own_icon, unclash
    d = json.loads(OUT.read_text(encoding="utf-8"))
    by = {q["quest_id"]: q for q in d["quests"]}
    ta, tw = GZ._templates()
    n = 0
    for qid, rows, ilvl, rarity in [(q, r, FINALE_ILVL, "rare") for q, r in SQ.FINALES.items()] + [
            (q, r, LOWER_ILVL, "rare") for q, r in SQ.LOWER_FINALES.items()] + [
            (q, r, EPIC_ILVL, "rare") for q, r in SQ.DEEPS.FINALES.items()] + [(*e, EPIC_ILVL, "epic") for e in SQ.EPIC_FINALES]:
        items = []
        for i, row in enumerate(rows):
            it = _make((*row, None), ta, tw, ilvl)
            it["rarity"] = rarity
            it["required_level"] = 60
            fix_armour(it)
            if rarity == "epic":
                own_icon(it, "cv_" + it["name"], HUES[i % len(HUES)], 0.6)
            else:
                unclash(it)
            items.append(it)
            n += 1
        q = by[qid]
        q["unique_item_defs"], q["gear_reward_gear_level"], q["gear_reward_rarity"] = items, ilvl, rarity
        q["reward_exp"], q["reward_gold"] = int(q["reward_exp"] * 1.3), int(q["reward_gold"] * 1.5)
    OUT.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return n


def main():
    rc = B.main()
    if rc:
        return rc
    p = ROOT / "data/quests/mail_starters.json"
    raw = p.read_text(encoding="utf-8")
    m = json.loads(raw)
    m["starters"] = [s for s in m["starters"] if s["id"] != SQ.LETTER["id"]] + [SQ.LETTER]
    p.write_text(json.dumps(m, indent=1 if raw[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")
    n = finales()
    for args in (["curve_pass.py"], ["pass_leveling_variety.py", "--only", "data/quests/caverns.json"]):
        subprocess.run([sys.executable, str(ROOT / "tools" / args[0])] + args[1:], check=True, stdout=subprocess.DEVNULL)
    print(f"  and {n} prizes made by hand, and the letter from yourself")
    return 0


if __name__ == "__main__":
    sys.exit(main())
