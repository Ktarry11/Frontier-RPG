#!/usr/bin/env python3
"""Write data/world/storied.json from the hand-written rows in tools/storied_rows/*.txt, and find each piece a spot in its own place.

    PYTHONPATH=.:tools python3 tools/build_storied.py [--only "Zone"] [--dry]

A row is one line, its fields between |:
    zone | the subzone or place it's in ('' anywhere) | props it lies beside (a pattern over the drawing's name) | name | slot/type | role |
    g, b or p | what it does | what that's called | the card's line | what you see as you pick it up

    slot/type   hands/leather, two_hand/polearm, main_hand/sword_1h, off_hand/shield, back, neck, ring, trinket, ranged/bow, ranged/wand, ranged/totem ...
    role        brute quick wise kind wall hide oath wild: what its stats are for (MIXES). A second word picks its flavour of it: "quick crit"
    does        entities/item_effects.py: "swing:strike=physical", "kill:stat=haste", "sp_use", "relic_buff=TOTEM_SHOCK,spell_power"

WHERE IT LIES. Green lies near where people walk, blue off to one side, purple where hardly anybody goes: the tile is chosen from every reachable
one in its place that's beside a prop of the right kind, by how far it is from the roads and how shut in it is. A piece already placed stays put while its spot
is still good, so a rebuild moves nothing. Never print a spot.
"""
import argparse
import collections
import contextlib
import io
import json
import os
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.chdir(ROOT)
OUT = ROOT / "data/world/storied.json"
QUALITY = {"g": "uncommon", "b": "rare", "p": "epic"}
#: role -> (the base's identity in tools/build_crafted_gear.py, its mix, what its last share can go to instead)
MIXES = {
    "brute": ("strength", {"strength": .42, "stamina": .24, "attack_power": .34}, {"crit": "crit_chance_physical", "hit": "hit_rating", "haste": "haste", "tough": "stamina"}),
    "quick": ("agility", {"agility": .42, "stamina": .2, "attack_power": .38}, {"crit": "crit_chance_physical", "hit": "hit_rating", "haste": "haste", "tough": "stamina"}),
    "wise": ("caster", {"intellect": .3, "stamina": .2, "spell_power": .5}, {"crit": "crit_chance_spell", "hit": "spell_hit_rating", "haste": "haste", "deep": "spirit"}),
    "kind": ("healer", {"intellect": .25, "spirit": .25, "healing_power": .5}, {"crit": "crit_chance_spell", "haste": "haste", "tough": "stamina", "deep": "mp5"}),
    "wall": ("tank", {"stamina": .5, "strength": .28, "defense_rating": .22}, {"dodge": "dodge_rating", "parry": "parry_rating", "block": "block_rating", "hit": "hit_rating"}),
    "hide": ("bear", {"stamina": .5, "agility": .32, "dodge_rating": .18}, {"crit": "crit_chance_physical", "strong": "strength", "thick": "defense_rating"}),
    "oath": ("strength", {"strength": .36, "intellect": .2, "stamina": .2, "attack_power": .24}, {"crit": "crit_chance_physical", "power": "spell_power"}),
    "wild": ("hunter", {"agility": .36, "intellect": .2, "stamina": .18, "attack_power": .26}, {"crit": "crit_chance_physical", "power": "spell_power"}),
}
RATINGS = ("crit_chance_physical", "crit_chance_spell", "hit_rating", "spell_hit_rating", "haste", "dodge_rating", "parry_rating", "defense_rating", "block_rating")
#: at this level and under, ratings are too dear for a small budget: the share goes to what it was
RATING_FROM = 16


def mix_of(role, level):
    word, _, extra = role.partition(" ")
    ident, mix, swaps = MIXES[word]
    mix = dict(mix)
    last = list(mix)[-1]
    if extra:
        stat = swaps[extra]
        if stat in mix:
            mix[stat] += .14
            mix[last] -= .14
        elif not (stat in RATINGS and level < RATING_FROM):
            mix[stat] = .2
            mix[last] -= .2 if mix[last] > .3 else 0
            t = sum(mix.values())
            mix = {k: v / t for k, v in mix.items()}
    if level < RATING_FROM:
        for k in [k for k in mix if k in RATINGS]:
            mix["stamina"] = mix.get("stamina", 0) + mix.pop(k)
    return ident, {k: round(v, 3) for k, v in mix.items() if v > .02}


#: id -> how many prestiges it takes before it lies anywhere
CLIMB = {}


def rows():
    CLIMB.clear()
    for f in sorted((ROOT / "tools/storied_rows").glob("*.txt")):
        climb = 0
        for n, line in enumerate(f.read_text(encoding="utf-8").splitlines(), 1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("@"):                                 # from here on they're only for somebody who's prestiged this many times
                climb = int(line[1:])
                continue
            cells = [c.strip() for c in line.split("|")]
            if len(cells) != 11:
                raise SystemExit(f"{f.name}:{n}: {len(cells)} fields, not 11: {line[:90]}")
            if climb:
                CLIMB[slug(cells[3])] = climb
            yield f"{f.name}:{n}", cells


def slug(name):
    return re.sub(r"[^a-z0-9]+", "_", name.lower().replace("'", "").replace("’", "")).strip("_")


def does_of(text, name):
    kind, _, arg = text.partition("=")
    if kind.startswith("relic"):
        parts = arg.split(",")
        return [kind, name, parts]
    return [kind, name, arg or None]


def author(name, where, role, quality, level, does, flavour):
    """The piece as it's found: base numbers and drawing from the game's own item author, and our own mix."""
    import build_faction_rewards as BFR
    from tools.reward_icons import unclash
    slot, _, typ = where.partition("/")
    ident, mix = mix_of(role, level)
    weapon = slot in ("main_hand", "off_hand", "two_hand", "ranged") and typ not in ("held",)
    kind = "weapon" if weapon else "armor"
    real = {"two_hand": "main_hand"}.get(slot, slot)
    if not typ:
        typ = {"back": "cloth"}.get(slot, "accessory")
    import build_crafted_gear as C
    if ident not in C.IDENTITIES:
        raise SystemExit(f"no identity {ident}")
    d, _bad = BFR.author_unique("storied_" + slug(name), name, real, kind, typ, ident, level, quality, flavour, 0)
    for k in ("price", "faction", "proc", "use", "set_id"):
        d.pop(k, None)
    d.update(name=name, item_level=level, rarity=quality, flavor_text=flavour, mix=mix, does=does, required_level=max(1, level - 3))
    d["sell_price"] = max(5, int(level * level * {"uncommon": 1.9, "rare": 3.2, "epic": 5.5}[quality]))
    from handbuilt_epic import template
    d["stat_template"] = template(mix)
    unclash(d)
    return d


# ------------------------------------------------------------------------------------------------ where it lies
class Ground:
    def __init__(self):
        with contextlib.redirect_stdout(io.StringIO()):
            from world.zone_manager import ZoneManager
            self.zm = ZoneManager()
        self.kept = {}

    def zone(self, name):
        if name not in self.kept:
            with contextlib.redirect_stdout(io.StringIO()):
                self.zm.transition_to_zone(name, via_portal=False)
            t = self.zm.current_zone
            if t.name != name:
                raise SystemExit(f"no zone called {name}")
            self.kept = {name: (t, self.reach(t), self.props(name, t), self.busy(name, t))}
        return self.kept[name]

    def reach(self, t):
        """Every tile you can walk to from any way in, and how far it is from the nearest road or door."""
        from collections import deque
        start = [(self.zm.player_x, self.zm.player_y)]
        for y, row in enumerate(t.interaction_layer):
            start += [(x, y) for x, v in enumerate(row) if v in ("portal", "boat")]
        seen, q = {}, deque()
        for s in start:
            for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1)):
                p = (s[0] + dx, s[1] + dy)
                if p not in seen and 0 <= p[0] < t.width and 0 <= p[1] < t.height and t.is_walkable(*p):
                    seen[p] = 0
                    q.append(p)
        while q:
            x, y = q.popleft()
            for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if p not in seen and 0 <= p[0] < t.width and 0 <= p[1] < t.height and t.is_walkable(*p):
                    seen[p] = seen[(x, y)] + 1
                    q.append(p)
        return seen

    def props(self, name, t):
        """[(drawing, x, y)] of everything standing in this zone."""
        from tools.storied_props import props_of
        return props_of(name, t)

    def busy(self, name, t):
        """Tiles somebody or something else answers on."""
        out = set()
        for y, row in enumerate(t.interaction_layer):
            out |= {(x, y) for x, v in enumerate(row) if v and v != "none"}
        from world.ambient_npc_manager import get_ambient_npc_manager
        for n in list(get_ambient_npc_manager().get_npcs_in_zone(name)) + list(self.zm.vendor_manager.get_vendors_in_zone(name)):
            out.add((n.x, n.y))
        try:
            from world.recruit_manager import get_recruit_manager
            out |= {(r.x, r.y) for r in get_recruit_manager().get_recruits_in_zone(name)}
        except Exception:                                       # noqa: BLE001
            pass
        out |= {(n["x"], n["y"]) if isinstance(n, dict) else (n.x, n.y) for n in getattr(self.zm, "gathering_nodes", None) or [] if hasattr(n, "x") or isinstance(n, dict)}
        return {(x + dx, y + dy) for x, y in out for dx in (-1, 0, 1) for dy in (-1, 0, 1)}

    def road(self, t):
        pts = set()
        for seg in getattr(t, "road_segments", None) or []:
            for p in (seg.get("points") or seg.get("path") or [] if isinstance(seg, dict) else getattr(seg, "points", []) or []):
                pts.add((int(p[0]), int(p[1])))
        return pts

    def place(self, zone, place, props, quality, sid, taken):
        t, reach, things, busy = self.zone(zone)
        road = self.road(t)
        pat = re.compile(props.replace("~", "|"), re.I) if props else None

        spots = [s for s in t.subzones if s.get("name") == place]

        def inside(x, y):
            if not place:
                return True
            return any(s["x"] <= x < s["x"] + s["w"] and s["y"] <= y < s["y"] + s["h"] for s in spots)
        cand = {}
        for name, x, y in things if pat else ():
            if pat.search(name):
                for dx in range(-2, 3):
                    for dy in range(-1, 3):
                        p = (x + dx, y + dy)
                        if p in reach and p not in busy:
                            cand[p] = max(cand.get(p, 0), 3 - max(abs(dx), abs(dy)))
        near_prop = {p: v for p, v in cand.items() if inside(*p)}
        how = "prop"
        if not near_prop:
            how = "place" if pat else "open"
            near_prop = {p: 0 for p in reach if p not in busy and inside(*p)}
        if not near_prop:
            how, near_prop = "zone", {p: v for p, v in cand.items()} or {p: 0 for p in reach if p not in busy}
        near_prop = {p: v for p, v in near_prop.items() if p not in taken} or near_prop
        far = max(reach.values()) or 1

        def score(p):
            x, y = p
            shut = sum(not t.is_walkable(x + dx, y + dy) if 0 <= x + dx < t.width and 0 <= y + dy < t.height else 1
                       for dx in (-1, 0, 1) for dy in (-1, 0, 1) if dx or dy) / 8
            away = min((max(abs(x - a), abs(y - b)) for a, b in road), default=20) if road else 12
            deep = reach[p] / far
            hidden = .45 * shut + .3 * min(1, away / 22) + .25 * deep
            want = {"uncommon": .3, "rare": .52, "epic": .85}[quality]
            crowd = sum(1 for q in taken if max(abs(q[0] - x), abs(q[1] - y)) < 9)
            return -abs(hidden - want) * 3 + near_prop[p] * .12 - crowd * 2 - (.8 if shut > .95 else 0) + (zlib.crc32(f"{sid}{x},{y}".encode()) % 100) / 900
        return max(near_prop, key=score), how


def things_you_use(ground, out, old, names, hows, only=None):
    """The flasks, horns, bags and toys (tools/storied_rows/uses.rows, world/storied_uses.py): zone | place | props | name | icon | does | charges or slots |
    g b p | card line | scene | a toy's lines, split by ~. An icon is bag:<file> or cons:<file>; none of them needs one of its own."""
    from world.zone_levels import level_text
    bad = []
    for n, line in enumerate((ROOT / "tools/storied_rows/uses.rows").read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        c = [x.strip() for x in line.split("|")]
        if len(c) not in (10, 11):
            raise SystemExit(f"uses.rows:{n}: {len(c)} fields")
        zone, place, props, name, icon, does, count, q, flavour, scene = c[:10]
        sid, quality = slug(name), QUALITY[q]
        names[sid] += 1
        if only and zone != only:
            if sid in old:
                out[sid] = old[sid]
            continue
        folder, _, stem = icon.partition(":")
        if not any((ROOT / "assets/icons" / d / f"{stem}.png").is_file() for d in (("bags",) if folder == "bag" else ("consumables", "quest_items", "vendor_trash"))):
            bad.append(f"uses.rows:{n} {name}: no icon {stem}")
        nums = [int(x) for x in re.findall(r"\d+", level_text(zone) or "")] or [60]
        lo, hi = min(nums), max(nums)
        level = 60 if lo >= 58 else max(2, min(58, round(lo + (hi - lo) * {"uncommon": .3, "rare": .5, "epic": .8}[quality]) + 1))
        t, reach, _p, busy = ground.zone(zone)
        taken = [(d["x"], d["y"]) for d in out.values() if d["zone"] == zone]
        was = old.get(sid)
        if was and was["zone"] == zone and was.get("asked") == [place, props, quality] and (was["x"], was["y"]) in reach and \
                (was["x"], was["y"]) not in busy and (was["x"], was["y"]) not in taken:
            spot, how = (was["x"], was["y"]), was.get("how", "kept")
        else:
            spot, how = ground.place(zone, place, props, quality, sid, taken)
        hows[how] += 1
        d = dict(name=name, slot="bag" if does == "bag" else "use", icon_id=stem, item_level=level, rarity=quality, flavor_text=flavour,
                 sell_price=max(5, int(level * level * {"uncommon": 1.9, "rare": 3.2, "epic": 5.5}[quality])), does=[does.split("=")[0], name, None],
                 zone=zone, place=place, x=spot[0], y=spot[1], scene=scene, asked=[place, props, quality], how=how)
        if does == "bag":
            d["slots"] = int(count)
        else:
            d.update(use=does, charges=int(count))
            if len(c) == 11:
                d["lines"] = [x.strip() for x in c[10].split("~")]
        out[sid] = d
    return bad


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--only")
    a = ap.parse_args()
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    from world.zone_levels import level_text
    old = json.loads(OUT.read_text(encoding="utf-8"))["storied"] if OUT.exists() else {}
    all_rows = list(rows())
    ground, out, bad, hows, names = Ground(), {}, [], collections.Counter(), collections.Counter()
    with contextlib.redirect_stdout(io.StringIO()):
        import build_crafted_gear as C
        from crafted_icon_palette import Picker
        C.PICKER = Picker()
    by_zone = collections.defaultdict(list)
    for where, c in all_rows:
        by_zone[c[0]].append((where, c))
    for zone in sorted(by_zone):
        taken = []
        nums = [int(n) for n in re.findall(r"\d+", level_text(zone) or "")] or [60]
        for i, (where, c) in enumerate(by_zone[zone]):
            _z, place, props, name, slot, role, q, does, called, flavour, scene = c
            sid = slug(name)
            names[sid] += 1
            quality = QUALITY[q]
            lo, hi = min(nums), max(nums)
            level = 60 if lo >= 58 else max(3, min(58, round(lo + (hi - lo) * {"uncommon": .45, "rare": .7, "epic": .95}[quality]) + {"uncommon": 1, "rare": 2, "epic": 3}[quality]))
            if a.only and zone != a.only:
                if sid in old:
                    out[sid] = old[sid]
                continue
            try:
                d = author(name, slot, role, quality, level, does_of(does, called), flavour)
            except (KeyError, SystemExit) as e:
                bad.append(f"{where} {name}: {type(e).__name__} {e}")
                continue
            was = old.get(sid)
            t, reach, _p, busy = ground.zone(zone)
            if was and was.get("how") != "zone" and was["zone"] == zone and was.get("asked") == [place, props, quality] and (was["x"], was["y"]) in reach and (was["x"], was["y"]) not in busy and (was["x"], was["y"]) not in taken:
                spot, how = (was["x"], was["y"]), was.get("how", "kept")
            else:
                spot, how = ground.place(zone, place, props, quality, sid, taken)
            hows[how] += 1
            if how == "zone":
                bad.append(f"{where} {name}: nowhere in {place!r} of {zone}")
            taken.append(spot)
            d.update(zone=zone, place=place, x=spot[0], y=spot[1], scene=scene, asked=[place, props, quality], how=how)
            if sid in CLIMB:
                d["prestige"] = CLIMB[sid]
            out[sid] = d
    bad += things_you_use(ground, out, old, names, hows, a.only)
    bad += [f"{n} is written {k} times" for n, k in names.items() if k > 1]
    print(f"{len(out)} Storied things in {len({d['zone'] for d in out.values()})} zones; "
          f"{dict(collections.Counter(d['rarity'] for d in out.values()))}; placed by {dict(hows)}")
    for b in bad:
        print("  - " + b)
    if not a.dry:
        OUT.write_text(json.dumps({"_doc": "Written by tools/build_storied.py from tools/storied_rows. Where they lie is nobody's business.", "storied": out},
                                  indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
