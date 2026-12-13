"""Game jargon has no place in the Unmapped's own words (Kyle, 13 Dec 2026, on a map legend that said "Pull": "You're
not writting it as "pull" ? Bro let's....really?", and "Do we not check writting abilities anymore"). The writing
checker catches contractions, short sentences and dashes; this catches the words players use about games rather
than the words people in the world would use.

jargon(text) lists the jargon in a string. scan() reads every string a player can see in the Unmapped's code (string
literals in the modules below, docstrings and comments left out) and the recruits' Unmapped lines.
"""
import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

#: words about the game, not the world. "pull" as a verb with something to pull ("pull out", "pulls his pipe") is
#: fine; "a pull", "the pulls", "last pull" are not.
JARGON = [
    (r"\b(?:a|the|each|every|last|next|first|its|their|of)\s+pulls?\b", "pull"),
    (r"\bpulls\b(?!\s+(?:out|back|up|free|loose|away|at|on|his|her|its|their|it|them|you))", "pull"),
    (r"\bmobs?\b", "mob"), (r"\baggro\b", "aggro"), (r"\btrash\b(?!\s+(?:heap|pile|can))", "trash"),
    (r"\brespawns?\b", "respawn"), (r"\bdps\b", "dps"), (r"\bnerf(?:ed|s)?\b", "nerf"), (r"\bbuffed\b", "buffed"),
    (r"\bdebuffs?\b", "debuff"), (r"\bproc(?:s|ced)?\b", "proc"), (r"\bloot table\b", "loot table"),
    (r"\bRNG\b", "RNG"), (r"\bspawns?\b", "spawn"), (r"\bthe way on\b", "the way on"),
]

FILES = ["ui/unmapped_panel.py", "world/unmapped/affixes.py", "world/unmapped/blessings.py",
         "world/unmapped/curios.py", "world/unmapped/curses.py", "world/unmapped/events.py",
         "world/unmapped/loadout.py", "world/unmapped/originals.py", "world/unmapped/plots.py",
         "world/unmapped/run.py", "world/unmapped/voices.py", "world/unmapped/weird.py",
         "combat/encounters/unmapped.py", "combat/encounters/unmapped_originals.py"]


def jargon(text):
    return [name for pat, name in JARGON if re.search(pat, text, re.IGNORECASE)]


def _strings(path):
    """The string literals in a module that aren't docstrings, with their line numbers. Dict keys and ids (no
    spaces) are left out: only text with a space in it can be something a player reads."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    docs = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef, ast.AsyncFunctionDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(getattr(first, "value", None), ast.Constant):
                docs.add(id(first.value))
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and id(node) not in docs \
                and " " in node.value:
            yield node.lineno, node.value


def scan():
    """[(where, text, [jargon])] for every player-facing string in the Unmapped that uses jargon."""
    out = []
    for rel in FILES:
        p = ROOT / rel
        if not p.exists():
            continue
        for line, text in _strings(p):
            j = jargon(text)
            if j:
                out.append((f"{rel}:{line}", text, j))
    lines = ROOT / "data" / "npcs" / "unmapped_lines.json"
    if lines.exists():
        data = json.loads(lines.read_text(encoding="utf-8"))
        for rid, ls in (data.get("lines", data) if isinstance(data, dict) else {}).items():
            for key, text in (ls.items() if isinstance(ls, dict) else ()):
                if isinstance(text, str) and jargon(text):
                    out.append((f"unmapped_lines {rid}.{key}", text, jargon(text)))
    return out


if __name__ == "__main__":
    for where, text, j in scan():
        print(where, j, text[:100])
