#!/usr/bin/env python3
"""Words the writing leans on too hard, each with a ceiling.

    PYTHONPATH=. python3 tools/qa_worn_words.py [--list polite]

Kyle, 22 Dec 2026: "why do you always use the tic 'politely'". It was in the game 329 times, nearly always as the punchline:
something rude or frightening, done "very politely". What's left is there for a reason (a father who's polite to his own
daughter because he doesn't know her any more). A new one has to earn its place by taking an old one's.

"Cut never once" (Kyle, the same day): it was in 610 sentences, and nearly all of them only meant "never". What's left is
people answering a question with it.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
#: word -> (what counts, how many sentences the whole game may hold)
WORN = {"polite": (re.compile(r"\b(im)?polite(ly|ness|r|st)?\b", re.I), 32),
        "never once": (re.compile(r"\bnever once\b", re.I), 14)}


def _strings(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, dict):
        for v in x.values():
            yield from _strings(v)
    elif isinstance(x, list):
        for v in x:
            yield from _strings(v)


def sentences():
    """word -> {sentence: the files it's in}"""
    out = {w: {} for w in WORN}
    for p in sorted((ROOT / "data").rglob("*.json")):
        raw = p.read_text(encoding="utf-8")
        for w, (rx, _n) in WORN.items():
            if not rx.search(raw):
                continue
            for s in _strings(json.loads(raw)):
                for t in re.split(r"(?<=[.!?])[\"']?\s+", s):
                    if rx.search(t):
                        out[w].setdefault(t.strip(), set()).add(p.name)
    return out


def findings():
    return [f"'{w}' is in {len(found)} sentences, over its {WORN[w][1]} (tools/qa_worn_words.py --list {w})"
            for w, found in sentences().items() if len(found) > WORN[w][1]]


def main():
    if "--list" in sys.argv:
        for t, files in sentences()[sys.argv[-1]].items():
            print(f"{sorted(files)[0]}: {t}")
        return 0
    bad = findings()
    print("\n".join(bad) or "worn words OK")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
