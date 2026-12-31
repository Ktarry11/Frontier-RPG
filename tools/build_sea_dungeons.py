#!/usr/bin/env python3
"""The sea's five dungeons: creatures, fighting kits, encounter tables, zone levels, boss loot, the Atlas's lore, and
the factions' dungeon rep. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_dungeons.py

The maps are tools/handbuilt_sea_dungeons.py, the rules each boss plays by combat/encounters/sea_dungeons.py, the roster
and the loot tools/sea_dungeons_data.py. Heroic only (world/heroic.HEROIC_ONLY): everything inside is level 60 and
elite, and the bosses drop item level 69, two of their four a kill.

THE NUMBERS are the Black Ordu's at level 60: boss basic 10L - 200, trash basic 4L - 10, boss health 2.6, and 3.0 for
each dungeon's last. The heroic run makes them elite on top.

LOOT. Four pieces a boss, 152 in all, written through the crafted gear's identities (tools/build_crafted_gear.py) so
every class and spec has something: crit, hit, haste, each spell school, healers' spirit and mp5, tanks' plate and the
bear and beetle tanks' agility, agility two-handers, shields for tanks and casters. Blue at 69, and the last boss of
each dungeon drops epics. Nothing is a trinket (a trinket needs a proc, and these aren't hand-made).

REPUTATION. The Fleet, the Tide-Spire and the Coral Throne pay the Deepcallers; the Black Chimneys and the Drowned
Lantern pay the Oaren (tools/build_sea_factions.py reads DUNGEON_REP).

SPRITES. Kyle's DG1 to DG5 (claude/sea_dungeon_boss_prompts.md); until they arrive each boss stands on a sea sprite.
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from tools.build_return_voyage_content import (  # noqa: E402
    CREATURES, KITS, ENCOUNTERS, kit_slug, merge_json, _detect_format, dmg, dot, debuff, buff)
from tools.build_plaguelands_dungeons_content import opener, stun_hit, shell, heal, hit_with  # noqa: E402
from tools import handbuilt_sea_dungeons as D  # noqa: E402
from tools import sea_dungeons_data as SD  # noqa: E402

LOOT = ROOT / "data/loot/sea_dungeons_boss_loot.json"
LEVELS = ROOT / "data/zones/zone_levels.json"
SPRITES = ROOT / "data/creatures/sea_dungeon_sprites.json"
LORE = ROOT / "data/atlas/lore.json"
LEVEL = 60
ILVL = 69
#: which faction each dungeon's kills pay
DUNGEON_REP = {"deepcallers": [D.FLEET, D.SPIRE, D.THRONE], "oaren": [D.CHIMNEYS, D.LANTERN]}


def B(level=LEVEL):
    return 10 * level - 200


def T(level=LEVEL):
    return 4 * level - 10


def _art(name):
    """The sprite a creature wears now: its DG art if it's landed, else its stand-in."""
    if name in SD.BOSSES:
        _t, stand, art = SD.BOSSES[name][:3]
    else:
        stand = next(t[1] for f in SD.TRASH.values() for n, t in f.items() if n == name)
        art = SD.TRASH_ART.get(name)
    return art if art and (ROOT / "assets/creatures" / f"{art}.png").exists() else stand


def roster():
    """name -> (template, multiplier or None, sprite, dungeon)"""
    out = {}
    for f in D.FLOORS:
        for n, (tmpl, _s) in SD.TRASH[f].items():
            out[n] = (tmpl, None, _art(n), f)
        for n in SD.ORDER[f]:
            b = SD.BOSSES[n]
            out[n] = (b[0], b[6], _art(n), f)
    return out


def summon(name, creature, tmpl):
    return dict(name=name, kind="summon", amount=0, cooldown=5, mana_cost=0,
                summon={"name": creature, "template": tmpl, "kit": kit_slug(creature),
                        "count": 1, "level_offset": -1, "max_alive": 2, "max_casts": 4})


def phase(name, school="physical"):
    return dict(name=name, kind="buff", amount=0, cooldown=99, mana_cost=0, school=school, duration=30,
                self_only=True, hp_below=0.35, stat_mods={"attack_power": int(B() * 0.4)})


def boss_kit(name, ros):
    tmpl, _st, _art_, school, names, aoe, mult = SD.BOSSES[name]
    basic, second, heavy, spread, big_aoe, big_one, ph = names
    b = B()
    kit = [opener(basic, b, school), dmg(second, int(b * 0.88), cooldown=4, school=school),
           dmg(heavy, int(b * 1.3), cooldown=4, school=school)]
    kit.append(dmg(spread, int(b * 0.68), cooldown=5, school=school, is_aoe=True) if aoe
               else dot(spread, int(b * 0.36), 5, 4, school=school))
    if name in SD.SUMMONS:
        ab, creature = SD.SUMMONS[name]
        kit.append(summon(ab, creature, ros[creature][0]))
    elif tmpl.endswith("caster"):
        kit.append(heal(f"{big_one} Mends", int(b * 1.1), cooldown=6, school=school))
    else:
        kit.append(stun_hit(f"{big_one}, Hard", int(b * 0.7), cooldown=6, school=school))
    kit.append(dmg(big_aoe, int(b * (1.3 if mult >= 3 else 1.2)), cooldown=6, school=school, is_aoe=True))
    kit.append(dmg(big_one, int(b * 2.0), cooldown=6, school=school))
    kit.append(phase(ph, school))
    return kit


TRASH_KITS = {
    # name: (basic, school, second (area), extra kind)
    "Drowned Deck-Crewman": ("Belaying Pin", "physical", "Swab the Deck", "debuff"),
    "Barnacled Marine": ("Rusted Cutlass", "physical", "Volley From the Rail", "stun"),
    "Hold Lurker": ("Whispering Bite", "shadow", "Hold-Rot", "dot"),
    "Wreck Moray": ("Lunge", "physical", "Thrash", "bleed"),
    "Spire Myrmidon": ("Coral Blade", "physical", "Cleave", "stun"),
    "Spire Siren": ("Siren Note", "arcane", "Captivating Song", "heal"),
    "Spire Tidehunter": ("Harpoon", "physical", "Net Volley", "debuff"),
    "Coilspawn Broodling": ("Needle Bite", "nature", "Coil Squeeze", "dot"),
    "Spire Ward-Stone": ("Glyph Pulse", "arcane", "Ward Flare", "buff"),
    "Throne Royal Guard": ("Royal Spear", "physical", "Phalanx Sweep", "stun"),
    "Court Tidecaller": ("Tide Bolt", "frost", "Court Chorus", "heal"),
    "Palace Eelmaster": ("Hooked Rod", "physical", "Release the Eels", "debuff"),
    "Pit Eel": ("Snapping Jaws", "physical", "Thrash in the Pit", "bleed"),
    "Older City Sentinel": ("Stone Fist", "arcane", "Script Flare", "stun"),
    "Vent Scuttler": ("Pincer", "physical", "Scalding Scuttle", "dot"),
    "Smoker Spawn": ("Cinder Fist", "fire", "Belch of Smoke", "dot"),
    "Drowned Expeditioner": ("Diving Knife", "physical", "Harpoon Burst", "debuff"),
    "Chimney Gulper": ("Gulp", "physical", "Thrash", "bleed"),
    "Scald Sprite": ("Scald", "fire", "Steam Burst", "dot"),
    "Dimmed Warden": ("Pale Glaive", "physical", "Glaive Sweep", "stun"),
    "Lantern Wisp": ("Wrong Light", "shadow", "Flicker", "dot"),
    "Sealed-City Thrall": ("Drowned Grip", "shadow", "Pull Under", "debuff"),
    "Well Horror": ("Rending Claw", "physical", "Lash", "bleed"),
}


def trash_kit(name):
    basic, school, second, extra = TRASH_KITS[name]
    t = T()
    k = [dmg(basic, t + 2, school=school), dmg(second, int(t * 0.64), cooldown=5, is_aoe=True, school=school)]
    if extra == "debuff":
        k.append(debuff(f"{second} Lingers", 5, 3, {"armor": -150}, school=school))
    elif extra == "stun":
        k.append(stun_hit(f"{basic}, Hard", int(t * 0.6), cooldown=6, school=school))
    elif extra == "dot":
        k.append(dot(f"{second} Burn", int(t * 0.26), 4, 3, school=school, dispel_type="magic"))
    elif extra == "bleed":
        k.append(dot("Torn Open", int(t * 0.26), 3, 3, dispel_type="bleed"))
    elif extra == "heal":
        k.append(heal("Mending Water", int(t * 1.4), school=school))
    elif extra == "buff":
        k.append(buff("Glyph Ward", 6, 3, {"armor": 250}))
    return k


def build_loot(bad):
    import build_crafted_gear as C
    import build_faction_rewards as BFR
    from crafted_icon_palette import Picker
    from tools.reward_icons import unclash
    from entities.item_budget import fit_to_curve
    C.PICKER = Picker()
    out, rows = {}, []
    finals = set(SD.FINALS.values())
    for boss, items in SD.LOOT.items():
        rarity = "epic" if boss in finals else "rare"
        built = []
        for (name, slot, kind, typ, ident) in items:
            from entities.item import seed_name          # its id is still the name it had first
            iid = "sdg_" + kit_slug(seed_name(name))
            d, b = BFR.author_unique(iid, name, slot, kind, typ, ident, ILVL, rarity, "", 0)
            bad += [f"{boss}: {x}" for x in b]
            for k in ("price", "faction", "flavor_text"):
                d.pop(k, None)
            d["item_id"] = iid
            d["sell_price"] = max(d.get("sell_price", 0), ILVL * 60)
            unclash(d)
            fit_to_curve(d)
            built.append(d)
            rows.append((boss, name, slot, kind, typ, ident))
        out[boss] = built
    return out, rows


def _other_item_names():
    import glob
    import re
    names = set()
    for p in glob.glob(str(ROOT / "data/**/*.json"), recursive=True):
        if p.endswith("sea_dungeons_boss_loot.json"):
            continue
        names.update(re.findall(r'"name": "([^"]+)"', Path(p).read_text(encoding="utf-8")))
    return names


def check(ros, kits, loot, rows):
    bad = []
    for f in D.FLOORS:
        n = len(SD.ORDER[f])
        if n < 7:
            bad.append(f"{f} has {n} bosses; Kyle asked for 7 or more")
    if set(SD.LOOT) != set(SD.BOSSES):
        bad.append(f"loot and bosses differ: {sorted(set(SD.LOOT) ^ set(SD.BOSSES))}")
    for b, items in SD.LOOT.items():
        if len(items) != 4:
            bad.append(f"{b} has {len(items)} items, not 4")
    existing = json.loads(CREATURES.read_text(encoding="utf-8"))["creatures"]
    for name in ros:
        prior = existing.get(name)
        if prior and prior.get("level_range") != [LEVEL, LEVEL]:
            bad.append(f"{name} already exists elsewhere at {prior.get('level_range')}; names never repeat")
        if not (ROOT / "assets/creatures" / f"{ros[name][2]}.png").exists():
            bad.append(f"{name}'s sprite {ros[name][2]} is not on disk")
    names = [i["name"] for v in loot.values() for i in v]
    dup = [n for n, c in Counter(names).items() if c > 1]
    if dup:
        bad.append(f"duplicate item names: {dup}")
    clash = sorted(set(names) & _other_item_names())
    if clash:
        bad.append(f"item names already used elsewhere: {clash}")
    # every armour type, every role, in every dungeon
    for f in D.FLOORS:
        mine = [r for r in rows if r[0] in SD.ORDER[f]]
        types = {r[4] for r in mine if r[3] == "armor" and r[4]}
        if types != {"cloth", "leather", "mail", "plate"}:
            bad.append(f"{f}'s loot is missing armour types: {sorted({'cloth', 'leather', 'mail', 'plate'} - types)}")
    idents = Counter(r[5] for r in rows)
    import build_crafted_gear as C
    unknown = sorted(set(idents) - set(C.IDENTITIES))
    if unknown:
        bad.append(f"unknown identities: {unknown}")
    return bad


def _write(path, data, raw):
    indent, newline = _detect_format(json.loads(raw), raw)
    path.write_text(json.dumps(data, indent=indent, ensure_ascii=False) + ("\n" if newline else ""), encoding="utf-8")


def write_lore():
    raw = LORE.read_text(encoding="utf-8")
    d = json.loads(raw)
    d.setdefault("dungeons", {}).update(SD.LORE)
    d.setdefault("bosses", {}).update(SD.BOSS_LORE)
    _write(LORE, d, raw)


def main():
    for f in D.FLOORS:
        D.build_floor(f)
    ros = roster()
    kits = {n: boss_kit(n, ros) for n in SD.BOSSES}
    kits.update({n: trash_kit(n) for f in D.FLOORS for n in SD.TRASH[f]})
    bad = []
    loot, rows = build_loot(bad)
    bad += check(ros, kits, loot, rows)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    creatures = {}
    for name, (tmpl, mult, _s, _f) in ros.items():
        e = {"template": tmpl, "level_range": [LEVEL, LEVEL], "is_boss": bool(mult), "ability_kit": kit_slug(name)}
        if mult:
            e["boss_multiplier"] = mult
        creatures[name] = e
    merge_json(CREATURES, "creatures", creatures, "creatures.json")
    merge_json(KITS, "kits", {kit_slug(n): v for n, v in kits.items()}, "ability_kits.json")
    raw = ENCOUNTERS.read_text(encoding="utf-8")
    enc = json.loads(raw)
    for f in D.FLOORS:
        region = D.OUTSIDE[f][0]
        caves = enc["zones"][region].setdefault("caves", {})
        caves[f] = {"name": f, "creatures": {n: (0 if r[1] else 4) for n, r in ros.items() if r[3] == f}}
    _write(ENCOUNTERS, enc, raw)
    raw = LEVELS.read_text(encoding="utf-8")
    lv = json.loads(raw)
    lv["zones"].update({f: [LEVEL, LEVEL] for f in D.FLOORS})
    _write(LEVELS, lv, raw)
    SPRITES.write_text(json.dumps({n: r[2] for n, r in sorted(ros.items())}, indent=2, ensure_ascii=False) + "\n",
                       encoding="utf-8")
    out = {"_notes": ("Boss loot for the sea's five heroic-only dungeons. TWO items per kill from the boss's four "
                      "(entities/boss_loot.MULTI_DROP); item level 69. Hand-authored in tools/sea_dungeons_data.py, "
                      "built by tools/build_sea_dungeons.py.")}
    out.update(loot)
    LOOT.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    write_lore()
    import subprocess
    subprocess.run([sys.executable, str(ROOT / "tools/curve_pass.py")], check=True, cwd=ROOT, stdout=subprocess.DEVNULL)
    print(f"{len(ros)} creatures ({len(SD.BOSSES)} bosses in {len(D.FLOORS)} dungeons); "
          f"{sum(len(v) for v in loot.values())} boss items at {ILVL}; "
          f"{len(set(r[5] for r in rows))} stat identities")
    return 0


if __name__ == "__main__":
    sys.exit(main())
