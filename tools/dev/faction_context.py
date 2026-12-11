"""Dump what the game already says about a faction, for writing its lore: record, leader, home NPC lines, quests.

    PYTHONPATH=. python3 tools/dev/faction_context.py <faction_id> [max_npcs]
"""
import glob
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def main(fid, max_npcs=40):
    f = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"][fid]
    print("==", fid, "|", f.get("name"))
    print("desc:", f.get("description"))
    print("home:", f.get("home_name"), "| zone:", f.get("home_zone"))
    print("leader:", json.dumps(f.get("leader"), ensure_ascii=False))
    for k in ("lore", "lore_revered", "lore_exalted"):
        print(f"{k}:", json.dumps(f.get(k), ensure_ascii=False))
    qm = list(((f.get("rewards") or {}).get("vendor_stock") or {}))
    zone = f.get("home_zone")
    lead = (f.get("leader") or {}).get("npc_id") or ""
    pre = lead.split("_")[0] + "_" if "_" in lead else None
    seen = 0
    for path in glob.glob(str(ROOT / "data/npcs/*.json")):
        try:
            d = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            continue

        def walk(x):
            nonlocal seen
            if isinstance(x, dict):
                nid = str(x.get("npc_id") or "")
                if x.get("name") and (x.get("zone") == zone or (pre and nid.startswith(pre)) or nid in qm):
                    line = (x.get("description") or x.get("greeting") or x.get("dialogue") or "")
                    if isinstance(line, (list, dict)):
                        line = json.dumps(line, ensure_ascii=False)
                    if seen < max_npcs:
                        print(f"  npc {nid} | {x.get('name')} | {str(line)[:220]}")
                    seen += 1
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        walk(d)
    qids = set((f.get("quest_rep") or {}).get("also") or [])
    titles = []
    for path in glob.glob(str(ROOT / "data/quests/*.json")):
        try:
            d = json.loads(Path(path).read_text(encoding="utf-8"))
        except Exception:
            continue
        qs = d.get("quests", d) if isinstance(d, dict) else d
        items = qs.items() if isinstance(qs, dict) else [(q.get("quest_id"), q) for q in qs if isinstance(q, dict)]
        for qid, q in items:
            if isinstance(q, dict) and (qid in qids or (q.get("faction") == fid) or (q.get("rep_faction") == fid)):
                titles.append(f"{q.get('title') or q.get('name')}: {(q.get('description') or '')[:160]}")
    print(f"quests ({len(titles)}):")
    for t in titles[:30]:
        print("  -", t)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 40)
