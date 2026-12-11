"""Faction lore (data/factions/factions.json; Kyle, 11 Dec 2026: "Ensure all the reputation lore is exceptionally
well written ... Unlocks at friendly, then revered, then Exalted").

    PYTHONPATH=. python3 tools/qa_faction_lore.py

Every faction with a quartermaster (the secret one excepted) has a Friendly background of three to five paragraphs and
four to six paragraphs at Revered and at Exalted, and the writing keeps the house rules: no dashes, and no one- or
two-word sentences.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ABBREV = re.compile(r"\b(Dr|St|Mr|Mrs|Ms|Ser)\.$")


def _paras(v):
    if not v:
        return []
    return [v] if isinstance(v, str) else list(v)


def findings():
    bad = []
    facs = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"]
    for fid, f in facs.items():
        if f.get("secret") or not ((f.get("rewards") or {}).get("vendor_stock")):
            continue
        need = {"lore": (3, 5), "lore_revered": (4, 6), "lore_exalted": (4, 6)}
        for tier, (lo, hi) in need.items():
            paras = _paras(f.get(tier))
            if not lo <= len(paras) <= hi:
                bad.append(f"{fid}: {tier} has {len(paras)} paragraphs, wants {lo} to {hi}")
            for p in paras:
                if "—" in p or "–" in p or " - " in p:
                    bad.append(f"{fid}: {tier} uses a dash: {p[:60]}")
                sentences, buf = [], ""
                for piece in re.split(r"(?<=[.!?])\s+", p):
                    buf = f"{buf} {piece}".strip() if buf else piece
                    if not ABBREV.search(buf):
                        sentences.append(buf)
                        buf = ""
                for s in sentences:
                    if 0 < len(s.split()) <= 2 and not re.search(r"\b[A-Z][a-z]+, [A-Z][a-z]+\.$", s):
                        bad.append(f"{fid}: {tier} has a clipped sentence: {s!r}")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join(out) or "faction lore OK")
    sys.exit(1 if out else 0)
