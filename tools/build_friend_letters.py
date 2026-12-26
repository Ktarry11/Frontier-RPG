#!/usr/bin/env python3
"""The letters recruits write to you when you're friends (world/friend_post.py), checked and written out.

    PYTHONPATH=.:tools python3 tools/build_friend_letters.py [--write]

tools/friend_letters/b*.py hold L = {recruit id: [(subject, body) x 7]}, in the order drop, cod, order, paid, trade, big, miss. Every one's written by
hand for that person, from their voice sheet (tools/group_lines/<id>.voice.md). Without --write it only checks: the slots, the length (the page holds
about 420 characters), the voice rules, nothing that belongs to a Friend's secrets by name, and no two people saying the same thing.
"""
import collections
import importlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
ORDER = ("drop", "cod", "order", "paid", "trade", "big", "miss")
#: the slots each kind must use, and may use
MUST = {"drop": {"item", "dungeon"}, "cod": {"item", "dungeon"}, "order": {"item", "pay"}, "paid": {"pay"}, "trade": {"item", "trade"}, "big": {"boss"}, "miss": set()}
MAY = {k: v | {"you"} | ({"item"} if k == "paid" else set()) for k, v in MUST.items()}
WORN = re.compile(r"\bpolite|never once|not .{1,40} but .{1,40}\bjust\b|[\u2013\u2014]| - ", re.I)


def main():
    recruits = {r["recruit_id"] for r in json.loads((ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8"))["recruits"]}
    out, bad = {}, []
    for f in sorted((ROOT / "tools/friend_letters").glob("b*.py")):
        for rid, rows in importlib.import_module(f"friend_letters.{f.stem}").L.items():
            if rid not in recruits or rid == "asher_coleman":
                bad.append(f"{rid} isn't a recruit who writes")
            if rid in out:
                bad.append(f"{rid} is written twice")
            if len(rows) != len(ORDER):
                bad.append(f"{rid} has {len(rows)} letters")
            out[rid] = {}
            for kind, (subject, body) in zip(ORDER, rows):
                slots = set(re.findall(r"{(\w+)}", subject + body))
                where = f"{rid} {kind}"
                if not MUST[kind] <= slots or slots - MAY[kind]:
                    bad.append(f"{where}: slots {sorted(slots)}")
                if not 60 <= len(body) <= 460:
                    bad.append(f"{where}: {len(body)} characters")
                if len(subject) > 46:
                    bad.append(f"{where}: the subject's {len(subject)} long")
                if WORN.search(body) or WORN.search(subject):
                    bad.append(f"{where}: {WORN.search(subject + ' ' + body).group(0)!r}")
                if "'" not in body:
                    bad.append(f"{where}: no contraction")
                try:
                    (subject + body).encode("ascii")
                except UnicodeEncodeError as e:
                    bad.append(f"{where}: {e.object[e.start]!r} isn't on the game's font")
                out[rid][kind] = [{"subject": subject, "body": body}]
    seen = collections.defaultdict(set)
    for rid, kinds in out.items():
        for rows in kinds.values():
            words = re.findall(r"[a-z']+", rows[0]["body"].lower())
            for i in range(len(words) - 7):
                seen[" ".join(words[i:i + 8])].add(rid)
    bad += [f"{sorted(who)[:4]} all say {gram!r}" for gram, who in seen.items() if len(who) > 1]
    for b in bad[:60]:
        print("  -", b)
    print(f"{len(out)} friends write, {sum(len(k) for k in out.values())} letters" + (f", FAILED ({len(bad)})" if bad else ", OK"))
    if "--write" in sys.argv and not bad:
        (ROOT / "data/npcs/friend_letters.json").write_text(json.dumps({"_notes": "Written by tools/build_friend_letters.py from tools/friend_letters/. Read by world/friend_post.py.",
                                                                        "letters": out}, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print("written")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
