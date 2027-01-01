#!/usr/bin/env python3
"""Would a soft fleshy human say this? (31 Dec 2026, docs/naming_standard.md)

Every name a player reads in the game, against the ways that ours went wrong before:
  * gear, food and set names that are a sentence, or a noun with a second thought ("Boot, Nearly Dry")
  * creatures called what they did ("Ganger Brakk, Paid by the Ton", "The Turnip That Got Up", "What the City Sat On")
  * attacks with a tail on ("Peck, Again", "Bite Lingers"), or a whole sentence that nobody could say or do
  * things you eat, drink and throw with no number in what they say they do
  * "one hand after another" words in skills and talents: pays back, builds more by what's in his hand
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from combat.enemy_words import is_deed, is_speech                 # noqa: E402

J = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8"))  # noqa: E731
bad = []


def fault(kind, name, why):
    bad.append(f"{kind}: {name!r}: {why}")


# ------------------------------------------------------------------ creatures
WHO = re.compile(r", (Who|Which|That|Still|Now|Not|Nearly|Always|Mostly|Coming|Going|Looking|Wearing|Waiting)\b|\b(That|Who|Which)('s|'d|'ve)? [A-Z]|^(What|Whatever|Whoever|Something|Somebody|Everything|Everybody)\b.* [a-zA-Z]+(s|ed|ing|t)\b")
CREATURES_OK = {"The Stone That Woke", "The Salt That Remembers", "The Door-Warden Who Waited", "The Keeper Who Stayed", "The Mason Who Stayed", "The One That Listens", "The One Who Counts Them", "The Farseer Who Noticed",
                "The One That Got Away", "The Pilgrim Who Stayed", "The Rain That Cut the Valley", "The Man Who Turned Back", "Something Rich and Strange"}
creatures = J("data/creatures/creatures.json")["creatures"]
for n in creatures:
    if n not in CREATURES_OK and WHO.search(n):
        fault("creature", n, "say what it is, not what it did")
    if len(n.split()) > 7:
        fault("creature", n, "too long for a name")

# ------------------------------------------------------------------ their attacks
SENT = re.compile(r"^(It|It's|It'll|He|He's|He'd|She|She's|They|They've|They're|There|There's|That's|This|That|These|And|But|So|Because|If|When)\b")
seen = set()
for kit in J("data/creatures/ability_kits.json")["kits"].values():
    for a in kit:
        n = a["name"]
        if n in seen:
            continue
        seen.add(n)
        if re.search(r"(, (Again|Hard|Deep|Lingering)| (Lingers|Mends|Lingering))$", n):
            fault("attack", n, "a tail on another attack's name; call it Heavy X, or a name of its own")
        elif len(n.split()) >= 6 and " of a " not in n and not is_deed(n) and not is_speech(n):
            fault("attack", n, "nobody could shout that")
        elif SENT.match(n) and len(n.split()) >= 4 and not is_speech(n):
            fault("attack", n, "a sentence, not an attack")

# ------------------------------------------------------------------ gear, sets and what you eat
GEAR = re.compile(r"\b(That|Who|Which|What|Whatever)('s|'d|'ve)? [A-Z]\w+|, (Still|Nearly|Not|Slightly|Mostly|Again|Never|Half|Quite)\b|^(Something|Somebody|Everything|Nobody|It|He|She|They|You|I)('s|'ll|'ve)? ")
GEAR_OK = {"Something Borrowed"}
from entities.item import _renamed                                # noqa: E402
old = set(_renamed()) - set(_renamed().values())


def names(o, out):
    if isinstance(o, dict):
        n = o.get("name")
        if isinstance(n, str) and ("slot" in o or "item_level" in o):
            out.add(n)
        for v in o.values():
            names(v, out)
    elif isinstance(o, list):
        for v in o:
            names(v, out)
    return out


gear = set()
for p in list((ROOT / "data/loot").glob("*.json")) + list((ROOT / "data/items").glob("*.json")):
    if p.name in ("renamed.json", "secret_uniques.json"):
        continue
    names(json.loads(p.read_text(encoding="utf-8")), gear)
for n in gear:
    if n in old:
        fault("gear", n, "the old name's come back (a builder still has it)")
    elif n not in GEAR_OK and GEAR.search(n):
        fault("gear", n, "say what it is first")
for f in ("small_sets.json", "gear_sets.json"):
    d = J(f"data/items/{f}")
    for v in (d.get("sets", d).values() if isinstance(d.get("sets", d), dict) else d["sets"]):
        n = v.get("name") if isinstance(v, dict) else None
        if n and (GEAR.search(n) or n[-1] in "!?"):
            fault("set", n, "a sentence")

from entities.consumable_manager import get_consumable_manager    # noqa: E402
man = get_consumable_manager()
for cid in man.get_all_consumable_ids():
    c = man.get_consumable(cid)
    if c is not None and not re.search(r"\d|\b[Rr]emoves every|\bStops every|\bone\b|\btwo\b|\bfour\b|\bone and a half\b|right away|stay up talking|tells you how many", c.description or ""):
        fault("consumable", c.name, f"says nothing about how much: {c.description!r}")

# ------------------------------------------------------------------ skills and talents
WORDS = re.compile(r"\bpays? (you )?back\b|what it pays|by what's in|by force of|Strengthens you;|\bhits more\b|\bhits? harder\b(?![^.]*\d)|recovers? (some )?(hp|health) when", re.I)
for p in list((ROOT / "data/talents").glob("*.json")) + list((ROOT / "data/abilities").glob("**/*.json")) + [ROOT / "data/npcs/personal_kits.json", ROOT / "data/npcs/sworn_skills.json"]:
    if not p.exists():
        continue
    text = p.read_text(encoding="utf-8")
    if p.parent.name == "talents":                               # what a whole tree says about itself is never shown
        text = text[text.find('"talent_id"'):]
    for m in re.finditer(r'"(?:description|desc|text)": "((?:[^"\\]|\\.)*)"', text):
        w = WORDS.search(m[1])
        if w:
            fault("skill text", m[1][:110], f"{w[0]!r}: say what it does and how much")

# every talent, the way its card reads it, says a number, a cooldown, or what the skill it names does differently
import contextlib                                                 # noqa: E402
import io                                                         # noqa: E402
from combat.talent_text import lines                              # noqa: E402
from entities.character import Character                          # noqa: E402
TALENTS_OK = {"Firm Footing", "Quick Throw", "Lingering Ground", "Who's Next?", "Fists of Power", "Spring Eternal", "Golden Pulse", "Bloodied Waters", "Sinking Fast", "Spring Tides"}
talents = 0
for cls in sorted({v["class"] for v in J("data/items/spec_gear.json").values()} | {"Legionnaire"}):
    with contextlib.redirect_stdout(io.StringIO()):
        c = Character("Hero", cls, 60)
    for tree in c.talent_trees.values():
        for t in (tree.nodes.values() if hasattr(tree.nodes, "values") else tree.nodes):
            if "unlock_ability" in (t.effects or {}):
                continue
            talents += 1
            says = " ".join(lines(t, c))
            if not re.search(r"\d|a turn|resets?\b", says) and t.name not in TALENTS_OK:
                fault("talent", f"{cls} {t.name}", f"no numbers: {says!r}")

# two places nobody could tell apart (1 Jan 2027: a cave called The Pump House and a dungeon called The Pumphouse)
places = {}
for name in J("data/zones/zone_levels.json").get("zones", {}):
    places.setdefault(re.sub(r"[^a-z]", "", re.sub(r"^the ", "", name.lower())), []).append(name)
for names in places.values():
    if len(names) > 1:
        fault("place", " / ".join(names), "the same name, near enough")

for b in bad[:60 if "--all" not in sys.argv else None]:
    print("  BAD", b)
print(f"human names: {len(creatures)} creatures, {len(seen)} attacks, {len(gear)} pieces of gear, {talents} talents; {len(bad)} problem(s)")
sys.exit(bool(bad))
