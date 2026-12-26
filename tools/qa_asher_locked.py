#!/usr/bin/env python3
"""Asher's player-facing text is FROZEN. This fails if a byte moves.

He's hand-written and nothing generated may touch him. A sweep that rewrites recruit text could catch him by
accident, and a hash is the cheapest thing that notices.

If this check fails and the change was deliberate, update EXPECTED below in the
same commit and say in the message what moved and why.
"""
import sys, os, json, hashlib, pathlib
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

ROOT = pathlib.Path(__file__).resolve().parent.parent

#: Fields a player can actually read. Stats and placement are free to change;
#: the WORDS are what is frozen.
TEXT_FIELDS = ("name", "greeting", "backstory")

#: 15 Nov 2026: one dash in the backstory became ", and" in the [47] recruit-backstory dash pass (afc9e69).
#: Punctuation only - the same words, nothing added or hinted.
#: 26 Dec 2026: Kyle had his Background page and backstory written again (his greeting's the same).
EXPECTED = "acfee4ba14ac6de71efc65a3746ea5d46e8ff482352965433a329e77aa6cda56"


def asher_text():
    doc = json.load(open(ROOT / "data/npcs/recruits.json", encoding="utf-8"))
    rs = doc["recruits"] if isinstance(doc, dict) and "recruits" in doc else doc
    it = rs if isinstance(rs, list) else list(rs.values())
    for r in it:
        if r.get("recruit_id") == "asher":
            parts = [str(r.get(f, "")) for f in TEXT_FIELDS]
            secs = r.get("background_sections") or {}
            for k in sorted(secs):
                parts.append(f"{k}:{secs[k]}")
            return "\n".join(parts)
    return None


def main():
    text = asher_text()
    if text is None:
        print("  FAIL - asher is not in recruits.json at all")
        return 1
    got = hashlib.sha256(text.encode("utf-8")).hexdigest()
    print(f"  asher text sha256: {got}")
    if EXPECTED == "SET_ON_FIRST_RUN":
        print("\n  EXPECTED is unset. Paste the hash above into EXPECTED and re-run.")
        return 1
    if got != EXPECTED:
        print(f"  expected:                  {EXPECTED}")
        print("\n  FAIL - Asher's player-facing text changed.")
        print("  It's hand-written. If this was deliberate, update EXPECTED in this file in the same commit.")
        return 1
    print("\nPASS - unchanged")
    return 0


if __name__ == "__main__":
    sys.exit(main())
