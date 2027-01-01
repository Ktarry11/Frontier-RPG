"""Talents open about when the skill they improve is learned (1 Jan 2027). William, on the Legionnaire: "At level 15 I get a talent for storm temper but at
level 17 I still don't have that temper". Kyle: "Also fix talents that improve skills far before the skill is acquired."

A talent's row opens at 5 + the points the row asks for. This finds every talent whose skills are all learned more than NEAR levels after that, and has it
change places with a talent lower down the same tree that's fine higher up: with the same ranks where there is one, and never so that a row can't be
reached. Nothing about a talent changes but where it sits. A skill a talent teaches counts as learned when that talent's row opens.

    python3 tools/fix_talent_order.py            what's out of order
    python3 tools/fix_talent_order.py --write    put it right, and lay those trees out again
Run it after any tool that rebuilds a tree. tools/qa_talent_order.py fails a tree that could still be better.
"""
import contextlib
import io
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
UP = 3                                     # no talent comes up more rows than this, and the bottom row stays at the bottom: those are the big ones
NEAR = 3                                   # a skill or so away is something to look forward to


def level_req(a):
    return (a.ranks[0]["level_req"] if a.ranks else 1) or 1


def points(node):
    return (node.get("max_points") or 1) * (node.get("cost_per_point") or 1)


def teaches(node):
    return (node.get("effects") or {}).get("unlock_ability")


class Tree:
    def __init__(self, path, book, node_of, character):
        self.path, self.data = path, json.loads(path.read_text(encoding="utf-8"))
        self.nodes = self.data["nodes"]
        self.req = {int(k): v for k, v in self.data["tier_requirements"].items()}
        from combat.talent_text import skills_named
        self.named = {}
        for n in self.nodes:
            live = node_of.get(n["talent_id"])
            self.named[n["talent_id"]] = [a.ability_id for a in skills_named(live, character)] if live is not None and not teaches(n) else []
        self.book = book
        self.taught = {teaches(n): n for n in self.nodes if isinstance(teaches(n), str)}

    def opens(self, tier):
        return self.req.get(tier, 0) + 5

    def need(self, n):
        """The level the first of its skills is learned at; 0 when it isn't about a skill."""
        got = []
        for a in self.named[n["talent_id"]]:
            if a in self.taught:
                got.append(self.opens(self.taught[a]["tier"]))
            elif not self.book[a].requires_talent:
                got.append(level_req(self.book[a]))
        return min(got, default=0)

    def gap(self, n, tier=None):
        """How many levels too soon it opens, past NEAR. Nothing can be moved lower than the last row but one."""
        last = self.opens(max(self.req) - 1)
        late = min(self.need(n), last) - self.opens(n["tier"] if tier is None else tier)
        return late if late > NEAR else 0

    def reachable(self, tiers):
        """Every row can be reached by spending on the rows above it, with at least as much to choose from as now or two points spare."""
        for t, r in self.req.items():
            have = sum(points(n) for n in self.nodes if tiers[n["talent_id"]] < t)
            was = sum(points(n) for n in self.nodes if n["tier"] < t)
            if have < min(was, r + 2):
                return False
        return True

    def fix(self):
        home, bottom = {n["talent_id"]: n["tier"] for n in self.nodes}, max(self.req)
        fixed_in_place = {n["talent_id"] for n in self.nodes if teaches(n) or n["tier"] == bottom}
        while True:
            best = None
            for a in self.nodes:
                ga = self.gap(a)
                if not ga or a["talent_id"] in fixed_in_place:
                    continue
                for b in self.nodes:
                    if b["tier"] <= a["tier"] or b["talent_id"] in fixed_in_place or home[b["talent_id"]] - a["tier"] > UP:
                        continue
                    saved = ga + self.gap(b) - self.gap(a, b["tier"]) - self.gap(b, a["tier"])
                    if saved <= 0:
                        continue
                    tiers = {n["talent_id"]: n["tier"] for n in self.nodes}
                    tiers[a["talent_id"]], tiers[b["talent_id"]] = b["tier"], a["tier"]
                    if not self.reachable(tiers):
                        continue
                    # the most levels saved, then the same ranks, then one that doesn't trigger anything, then the shortest move, then a talent that isn't about a skill at all
                    key = (saved, -abs(points(a) - points(b)), not b.get("proc"), -(b["tier"] - a["tier"]), not self.need(b), a["talent_id"], b["talent_id"])
                    if best is None or key > best[0]:
                        best = (key, a, b)
            if best is None:
                self.settle(home, fixed_in_place)
                return [(n["name"], home[n["talent_id"]] + 1, n["tier"] + 1) for n in self.nodes if n["tier"] != home[n["talent_id"]]]
            _k, a, b = best
            a["tier"], b["tier"] = b["tier"], a["tier"]
            a["hex_x"], b["hex_x"], a["hex_y"], b["hex_y"] = b.get("hex_x", 0), a.get("hex_x", 0), b.get("hex_y", 0), a.get("hex_y", 0)

    def settle(self, home, fixed):
        """Put back as near to where it was as anything can go without opening too soon again: the fewer rows things move, the less a build changes."""
        better = True
        while better:
            better = False
            pairs = [(a, b) for i, a in enumerate(self.nodes) for b in self.nodes[i + 1:] if a["tier"] != b["tier"]
                     and not {a["talent_id"], b["talent_id"]} & fixed]
            for a, b in sorted(pairs, key=lambda p: self.back(p[0], p[1], home)):
                if self.back(a, b, home) >= 0:
                    break
                tiers = {n["talent_id"]: n["tier"] for n in self.nodes}
                tiers[a["talent_id"]], tiers[b["talent_id"]] = b["tier"], a["tier"]
                worse = self.gap(a, b["tier"]) + self.gap(b, a["tier"]) > self.gap(a) + self.gap(b)
                if worse or not self.reachable(tiers) or any(home[n["talent_id"]] - tiers[n["talent_id"]] > UP for n in (a, b)):
                    continue
                a["tier"], b["tier"] = b["tier"], a["tier"]
                a["hex_x"], b["hex_x"] = b.get("hex_x", 0), a.get("hex_x", 0)
                better = True
                break

    @staticmethod
    def back(a, b, home):
        """How many rows further from home the two of them would be if they changed places."""
        ha, hb = home[a["talent_id"]], home[b["talent_id"]]
        return (b["tier"] - ha) ** 2 + (a["tier"] - hb) ** 2 - (a["tier"] - ha) ** 2 - (b["tier"] - hb) ** 2

    def save(self):
        from entities.talent_layout import waterfall
        ids = {n["talent_id"] for n in self.nodes}
        for n in self.nodes:
            n["connected_to"] = [c for c in n.get("connected_to") or [] if c in ids]
        waterfall(self.nodes)
        self.path.write_text(json.dumps(self.data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def every_class():
    """Every class with talents, from the files its skills are in."""
    have = {p.stem for p in (ROOT / "data/abilities").glob("*.json")}
    return sorted(s.replace("_", " ").title().replace(" Of ", " of ") for s in have if list((ROOT / "data/talents").glob(s + "_*.json")))


def trees():
    with contextlib.redirect_stdout(io.StringIO()):
        from entities.character import Character
        from entities.talent_manager import get_talent_manager
        tm = get_talent_manager()
        owner = {}
        for cls in every_class():
            c = Character(name="x", char_class=cls, level=60)
            for tid in tm.get_trees_for_class(cls):
                owner[tid] = c
    for p in sorted((ROOT / "data/talents").glob("*.json")):
        tid = json.loads(p.read_text(encoding="utf-8")).get("tree_id")
        if tid not in owner:
            continue
        c = owner[tid]
        book = {a.ability_id: a for a in c.ability_book.get_all_abilities()}
        yield tid, Tree(p, book, tm.trees[tid].nodes, c)


def main():
    write, left, total, count, was = "--write" in sys.argv, [], 0, 0, 0
    for tid, t in trees():
        was += sum(1 for n in t.nodes if t.gap(n))
        moved = t.fix()
        total += len(moved)
        count += bool(moved)
        left += [(t.gap(n), tid, n["name"], t.opens(n["tier"]), t.need(n)) for n in t.nodes if t.gap(n)]
        if moved and write:
            t.save()
        if "-v" in sys.argv:
            for name, a, b in moved:
                print(f"  {tid}: {name} row {a} to {b}")
    print(f"{was} talents opened more than {NEAR} levels too soon. {total} talents moved in {count} trees leave {len(left)}")
    for g, tid, name, o, need in sorted(left, reverse=True)[:60]:
        print(f"  {g:2} {tid}: {name} opens at {o}, its first skill at {need}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
