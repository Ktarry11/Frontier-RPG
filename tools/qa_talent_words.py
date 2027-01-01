"""Every talent says plainly what it does (Kyle, 30 Dec 2026: "Let's make every talent crystal clear", "don't be weird or clever").

    python3 tools/qa_talent_words.py [--print TREE]

What's checked is what the player reads: no flowery words, a number wherever the talent has one, the numbers of a hand-written line are the ones in its
data, no talent whose cooldown is rounded away to nothing, and every link in every line opens a card.
"""
import contextlib
import io
import os
import re
import sys

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

FLOWERY = re.compile(r"\b(drinks? deep|feeds? (?:your|you|the)|steady your mind|floods? (?:you|your)|spills? (?!over|damage)|mends? (?:your|the|as)|give back|somewhat|a little|sometimes|pull the strings|answers? the call|badly wounded|harder to|"
                     r"part of the|a chance to|neediest|some (?:mana|health|damage)|scrapes?|wreathes?)\b", re.I)
#: skills whose own names have such a word in them
NAMED = re.compile(r"Mend Pet|Mending|Spill")


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        from combat.abilities import get_class_abilities
        from combat.talent_links import card, find
        from combat.talent_text import affects, besides, lines
        from combat.talent_words import say
        from entities.character import Character
        from entities.talent_manager import get_talent_manager
        tm = get_talent_manager()
    only = sys.argv[sys.argv.index("--print") + 1] if "--print" in sys.argv else None
    (who, bad, seen, links, cards) = {}, [], 0, 0, {}
    for tid, tree in tm.trees.items():
        words = tid.split("_")
        name = next(n for n in (" ".join(words[:k]).title().replace(" Of ", " of ") for k in (1, 2, 3)) if tid in tm.get_trees_for_class(n) and n not in ("Witch", "Sun", "Knight", "Knight Of"))
        if name not in who:
            with contextlib.redirect_stdout(io.StringIO()):
                who[name] = Character(name="x", char_class=name, level=60)
        c = who[name]
        book = get_class_abilities(c.char_class).abilities
        for node in tree.nodes.values():
            seen += 1
            effects = node.effects or {}
            said = [x for x in [*lines(node, c), affects(node, c)] if x]
            if effects.get("unlock_ability") in book:                 # it shows the skill's own card, and whatever else the talent does
                rest = {k: v for k, v in effects.items() if k not in ("unlock_ability", "cryo_convert_frostbolt")}      # that one is the skill itself
                if say(rest, node.max_points or 1, book) is None:
                    bad.append(f"{tid} | {node.name}: no words for what it does besides teaching: {rest}")
                said = besides(node, c) or [f"Teaches {book[effects['unlock_ability']].name}."]
                effects = {}
            text = " ".join(said)
            # a rank that changes nothing on the card (31 Dec 2026: 30 talents had them, cooldowns that rounded to the same turn)
            ladders = [x.split("/") for x in re.findall(r"\d+(?:\.\d+)?(?:/\d+(?:\.\d+)?)+", text)]
            ladders = [x for x in ladders if len(x) == (node.max_points or 1)]
            dead = [r + 1 for r in range(node.max_points or 1) if all(x[r] == (x[r - 1] if r else "0") for x in ladders)] if (node.max_points or 1) > 1 else []
            if dead:
                bad.append(f"{tid} | {node.name}: rank {dead} does nothing: {text}")
            where = f"{tid} | {node.name}"
            if only == tid:
                print(f"{node.name} ({node.max_points}): {text}")
            if not text:
                bad.append(f"{where}: says nothing")
            if m := FLOWERY.search(NAMED.sub("", text)):
                bad.append(f"{where}: \"{m[0]}\" in: {text}")
            if re.search(r"\bby 0 turns|\bNone\b|\{|  ", text):
                bad.append(f"{where}: does nothing, or a hole in the line: {text}")
            sized = [v for k, v in effects.items() if isinstance(v, (int, float)) and not isinstance(v, bool) and k != "low_health_threshold_pct"]
            if say(effects, node.max_points or 1, book) is None:
                nums = {float(n) for n in re.findall(r"\d+(?:\.\d+)?", text)}
                for v in sized:
                    ways = {round(abs(v) * r * k, 1) for r in range(1, (node.max_points or 1) + 1) for k in ((100,) if abs(v) < 1 else (1, 100))}
                    if abs(v) != 1 and not any(abs(a - b) <= 1 for a in ways for b in nums) and "without waiting" not in text and "no longer costs" not in text and node.name != "Knows When":
                        bad.append(f"{where}: {v} isn't in: {text}")
            for line in said:
                for a, b, name in find(line, c):
                    links += 1
                    if (c.char_class, name) not in cards:
                        cards[c.char_class, name] = got = card(name, c)
                        if len(got) < 2 or not all(isinstance(x, str) and x.strip() for x in got):
                            bad.append(f"{where}: the card of {name} is empty: {got}")
    for b in bad:
        print("  BAD", b)
    print(f"{seen} talents, {links} links to {len(cards)} skills and effects, {len(bad)} wrong")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
