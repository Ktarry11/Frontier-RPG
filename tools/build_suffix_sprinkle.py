"""
Named pieces for the 26 suffixes added on 21 Dec 2026 (Kyle: "maybe sprinkle in some of these new items throughout
leveling and Dungeons. Then update Atlas and heroics appropriately").

Every new suffix gets two hand-named rares: one on a dungeon boss and one on an open-world rare elite, spread from
level 21 to 59. Numbers are solved against the same budget formula as every other authored piece
(tools/build_arathi_boss_loot._solve), so nothing here is hand-tuned. The Atlas reads boss pools directly and heroic
rebuilds the same pieces at heroic quality, so both pick these up without any table of their own.

Placement rules:
  * never a hidden place's creature (hidden zones, skull zones, frontier zones)
  * one piece per dungeon run and one per open-world zone, so they're scattered rather than clumped
  * the pool must not lean to one role after the piece goes in (tools/spread_boss_loot.leans)
  * at most two school-flavoured pieces in any pool

Run: python3 tools/build_suffix_sprinkle.py [--write]
Idempotent: pieces it placed before are removed by name and placed again.
"""
import copy
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_arathi_boss_loot as A  # noqa: E402
import spread_boss_loot as S  # noqa: E402
import curve_pass as C  # noqa: E402

LOOT = ROOT / "data" / "loot"
SUFFIXES = json.loads((ROOT / "data/items/gear_suffixes.json").read_text(encoding="utf-8"))["suffixes"]

# (suffix, where, target level, base name, slot, kind, identity, stat_template, flavour)
PIECES = [
    ("of Power", "dungeon", 24, "Cutpurse Grips", "hands", "leather", "physical", "agi_physical",
     "Whoever wore these punched first and asked questions much later. The knuckles are worn right through."),
    ("of Power", "rare", 38, "Brawler's Girdle", "waist", "mail", "physical", "str_physical",
     "It's been let out three times by someone who clearly loved a second helping. It still sits snug where it counts."),
    ("of Healing", "dungeon", 29, "Almoner's Gloves", "hands", "cloth", "healer", "spi_healer",
     "The cuffs are stained with salve that never quite washed out. They smell faintly of lavender and old bandages."),
    ("of Healing", "rare", 44, "Pilgrim's Cord", "waist", "cloth", "healer", "spi_healer",
     "Every knot along it was tied at a different shrine. Nobody ever counted how many roads it walked."),
    ("of Concentration", "dungeon", 31, "Lamplit Circlet", "head", "cloth", "caster", "int_caster",
     "A reader wore this through more long nights than anyone should. It hums softly when the room goes quiet."),
    ("of Concentration", "rare", 47, "Unblinking Band", "ring", "accessory", "caster", "int_caster",
     "It's cool to the touch even in a desert. Your thoughts seem to line up a little straighter while you wear it."),
    ("of Regeneration", "dungeon", 35, "Wellspring Mantle", "shoulder", "leather", "spirit_healer", "spi_healer",
     "Moss grows along the seams and nobody has managed to kill it. It seems happier that way."),
    ("of Regeneration", "rare", 26, "Dewdrop Pendant", "neck", "accessory", "spirit_healer", "spi_healer",
     "A single bead of water sits inside the glass and never dries. It catches the light every morning."),
    ("of Defense", "dungeon", 39, "Gatehouse Pauldrons", "shoulder", "plate", "tank", "str_physical",
     "These were bolted on for a long night at a gate that held. The dents are all on the outside."),
    ("of Defense", "rare", 30, "Shieldwall Girdle", "waist", "plate", "tank", "str_physical",
     "It's fastened with a clasp that was clearly made for a much bigger man. It's done its job anyway."),
    ("of Restoration", "dungeon", 43, "Hospitaler's Robe", "chest", "cloth", "healer", "spi_healer",
     "Someone stitched a pocket inside for spare thread and another for sweets. Both are still half full."),
    ("of Restoration", "rare", 52, "Bonesetter's Treads", "feet", "leather", "healer", "spi_healer",
     "They're built for running toward trouble instead of away from it. The soles say they did that often."),
    ("of Swiftness", "dungeon", 22, "Courier's Boots", "feet", "leather", "agility", "agi_physical",
     "The courier who owned these never once delivered a letter late. The heels are nearly gone."),
    ("of Swiftness", "rare", 49, "Galloper's Cloak", "back", "accessory", "agility", "agi_physical",
     "It's cut short so it won't catch on anything at a sprint. It snaps out behind you like a flag."),
    ("of the Sage", "dungeon", 47, "Inkwell Wand", "ranged", "wand", "caster", "int_caster",
     "There's ink dried into every groove of the grip. It writes sparks instead of letters now."),
    ("of the Sage", "rare", 33, "Annotator's Gloves", "hands", "cloth", "caster", "int_caster",
     "The fingertips are stained from years of scribbled notes. You'll catch yourself reaching for a quill."),
    ("of the Templar", "dungeon", 37, "Vowcarved Greathammer", "main_hand", "mace_2h", "crusader", "str_int_hybrid",
     "Its head is engraved with a vow nobody can read anymore. It still feels like it means it."),
    ("of the Templar", "rare", 55, "Battered Visor", "head", "plate", "crusader", "str_int_hybrid",
     "The visor's been beaten flat and hammered back out more than once. Whoever wore it kept getting up."),
    ("of the Zealot", "dungeon", 51, "Fervent Gauntlets", "hands", "plate", "crusader", "str_int_hybrid",
     "The knuckles are scorched from a fight that went on far too long. They're still warm."),
    ("of the Zealot", "rare", 27, "Firebrand Bracers", "wrist", "mail", "crusader", "str_int_hybrid",
     "Somebody preached in these until they were hoarse. The lining still smells of smoke."),
    ("of the Thunderhead", "dungeon", 41, "Squallborn Hauberk", "chest", "mail", "storm", "agi_int_hybrid",
     "The rings click against each other like rain on a roof. It crackles whenever a storm is close."),
    ("of the Thunderhead", "rare", 57, "Rumbling Mace", "main_hand", "mace_1h", "storm", "agi_int_hybrid",
     "The head rattles a little with every swing, like it's grumbling. It hits like a thunderclap anyway."),
    ("of the Hexblade", "dungeon", 53, "Cursebitten Sabre", "main_hand", "sword_1h", "hex", "agi_int_hybrid",
     "There's a curse worked into the steel that never quite went off. It seems to be waiting for the right person."),
    ("of the Hexblade", "rare", 36, "Spellscar Leggings", "legs", "mail", "hex", "agi_int_hybrid",
     "The runes stitched along the thighs have burned themselves half away. What's left still tingles."),
    ("of the Maelstrom", "dungeon", 45, "Whirlpool Mantle", "shoulder", "cloth", "haste_caster", "int_caster",
     "The hem never hangs still, even when there's no wind. It drifts in slow circles around your arms."),
    ("of the Maelstrom", "rare", 58, "Churning Tome", "off_hand", "tome", "haste_caster", "int_caster",
     "Its pages turn by themselves whenever you open it. You'll learn to wait for the right one."),
    ("of the Grove", "dungeon", 33, "Barkwoven Vest", "chest", "leather", "healer", "spi_healer",
     "Living bark is still growing along the shoulders. It creaks gently when you breathe."),
    ("of the Grove", "rare", 50, "Saplingcrown Staff", "main_hand", "staff", "healer", "spi_healer",
     "A sapling is grafted to the top and it's still budding. It leans toward the sun when you set it down."),
    ("of the Phoenix", "dungeon", 55, "Emberfeather Cowl", "head", "cloth", "sturdy_caster", "int_caster",
     "A single red feather is sewn above the brow and it's warm to the touch. People say it burned and came back twice."),
    ("of the Phoenix", "rare", 23, "Ashen Sash", "waist", "cloth", "sturdy_caster", "int_caster",
     "It went through a fire and came out cleaner than it went in. Nobody has ever explained that."),
    ("of the Warlord", "dungeon", 57, "Conqueror's Greaves", "legs", "plate", "strength_haste", "str_physical",
     "These marched in front of an army that didn't stop for anything. The knees are scraped to bare metal."),
    ("of the Warlord", "rare", 42, "Warbanner Axe", "main_hand", "axe_2h", "strength_haste", "str_physical",
     "Its haft is wrapped in the faded colours of a war band long gone. It still swings like it's leading the charge."),
    ("of the Reaver", "dungeon", 26, "Harrowing Cleaver", "main_hand", "axe_1h", "strength_crit", "str_physical",
     "It's notched along the edge from every fight it didn't lose. Somebody kept it very sharp."),
    ("of the Reaver", "rare", 46, "Raider's Jerkin", "chest", "leather", "physical", "agi_physical",
     "It's patched with pieces cut from other people's armour. That says a lot about the last owner."),
    ("of the Skirmisher", "dungeon", 30, "Fleetfoot Dirk", "main_hand", "dagger", "assassin", "agi_physical",
     "It's light enough to forget you're carrying it. The last owner never got caught, as far as anyone knows."),
    ("of the Skirmisher", "rare", 54, "Outrider's Bracers", "wrist", "leather", "agility", "agi_physical",
     "The leather's been oiled against every kind of weather. They've seen a great many miles."),
    ("of the Leviathan", "dungeon", 49, "Barnacled Breastplate", "chest", "mail", "tank_any", "spi_healer",
     "Barnacles have grown over the plates in a pattern that almost looks deliberate. It's heavy, cold and very hard to hurt."),
    ("of the Leviathan", "rare", 59, "Whalebone Girdle", "waist", "mail", "tank_any", "spi_healer",
     "It's carved from a rib longer than a man's arm. The sea still hasn't forgiven whoever took it."),
    ("of the Deep", "dungeon", 59, "Fathomless Robe", "chest", "cloth", "caster", "spi_healer",
     "The hem stays damp no matter how long it hangs by the fire. It smells of salt and black water."),
    ("of the Deep", "rare", 40, "Netcaught Signet", "ring", "accessory", "caster", "spi_healer",
     "It came up in a net with nothing else in it. The fisherman who found it never went back out."),
    ("of the Tidecaller", "dungeon", 44, "Saltworn Cudgel", "main_hand", "mace_1h", "storm", "spi_healer",
     "It's carved from driftwood that washed up during a storm. You can hear the tide in it if you hold it close."),
    ("of the Tidecaller", "rare", 56, "Reefknit Gloves", "hands", "mail", "storm", "spi_healer",
     "Tiny coral polyps are still alive in the weave. They close up shyly whenever you make a fist."),
    ("of the Spring Tide", "dungeon", 48, "Highwater Leggings", "legs", "mail", "tide_healer", "spi_healer",
     "A ring of salt marks how high the water once rose on them. It was higher than you'd think."),
    ("of the Spring Tide", "rare", 34, "Tidepool Choker", "neck", "accessory", "tide_healer", "spi_healer",
     "A tiny shell hangs from it and it's always full of seawater. Shake it dry and it fills right back up."),
    ("of the Trench", "dungeon", 56, "Abyssal Helm", "head", "mail", "caster", "spi_healer",
     "It was forged to take the weight of the deep sea. Up here it feels almost light."),
    ("of the Trench", "rare", 45, "Lightless Cord", "waist", "cloth", "caster", "spi_healer",
     "It's woven from something that never saw the sun. It drinks in the lamplight around it."),
    ("of the Undertow", "dungeon", 32, "Riptide Wraps", "wrist", "cloth", "caster", "spi_healer",
     "They tug at your wrists like a current you can't see. It's oddly comforting."),
    ("of the Undertow", "rare", 51, "Pullwater Cloak", "back", "accessory", "caster", "spi_healer",
     "It drags behind you even on dry land. People swear it once pulled someone back from a cliff edge."),
    ("of the Stalwart", "dungeon", 28, "Steadfast Sabatons", "feet", "plate", "tank", "str_physical",
     "They've stood in so many doorways that the soles have worn into a stance. You'll find yourself planting your feet."),
    ("of the Stalwart", "rare", 48, "Ironroot Legplates", "legs", "plate", "tank", "str_physical",
     "There are scratches all over the front and not one scuff on the heels. Whoever wore these never backed up."),
    ("of the Gale", "dungeon", 21, "Windcut Longbow", "ranged", "bow", "hunter", "agi_physical",
     "The string sings when you draw it in any kind of breeze. Arrows fly a hair faster than they should."),
    ("of the Gale", "rare", 43, "Gustrider's Gloves", "hands", "mail", "hunter_precise", "agi_physical",
     "They're lined with feathers that ruffle when the wind turns. You'll feel the weather change before anyone else."),
]

NAMES = {f"{base} {suf}" for (suf, _w, _l, base, *_r) in PIECES}
SCHOOL = ("frost_spell_power", "shadow_spell_power", "nature_spell_power", "fire_spell_power",
          "arcane_spell_power", "holy_spell_power")


def _school(item):
    s = {**(item.get("primary_stats") or {}), **(item.get("secondary_stats") or {})}
    return any(s.get(k) for k in SCHOOL)


def _hidden_set():
    from world import hidden_zones as H
    ck = H.creature_kinds()
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    out = set(n for n, v in ck.items() if v)
    for n, c in cre.items():
        z = c.get("zone")
        if z and H.is_hidden(z):
            out.add(n)
    return out, cre


def _candidates():
    """(dungeon candidates, rare candidates): lists of (level, creature, file, group)."""
    from world import atlas
    from entities.boss_loot import shares_hoard
    hidden, cre = _hidden_set()
    file_of = {}
    for p in sorted(LOOT.glob("*.json")):
        if p.name == "epic_drops.json":
            continue
        for k, v in json.loads(p.read_text(encoding="utf-8")).items():
            if not k.startswith("_") and isinstance(v, list):
                file_of[k] = p

    dun = []
    for run in atlas.catalogue():
        if run.get("hidden"):
            continue
        for b in run.get("bosses") or []:
            if b in hidden or shares_hoard(b) or b not in file_of or not file_of[b].name.endswith("_boss_loot.json"):
                continue
            c = cre.get(b) or {}
            if not (c.get("is_boss") or c.get("is_rare")):
                continue
            lv = int((c.get("level_range") or [0, 0])[-1])
            dun.append((lv, b, file_of[b], "run:" + "/".join(run.get("parts") or [b])))

    rare = []
    for b, p in file_of.items():
        if not p.name.endswith("_rare_loot.json") or b in hidden:
            continue
        zone = p.name[:-len("_rare_loot.json")]
        if zone.startswith("sea_") or zone == "azshara":
            continue
        c = cre.get(b) or {}
        lv = int((c.get("level_range") or [0, 0])[-1])
        rare.append((lv, b, p, "zone:" + zone))
    return dun, rare


def make(piece, level):
    suf, _w, _t, base, slot, kind, ident, tmpl, flavour = piece
    # bonus armour isn't a stat line on an authored piece (Kyle, 10 Nov), and its armour value is the formula's
    A.BLENDS["_sprinkle"] = {k: v for k, v in SUFFIXES[suf]["stats"].items() if k != "armor"}
    item = {
        "name": f"{base} {suf}",
        "slot": slot,
        "item_level": level + 3,
        "rarity": "rare",
        "required_level": level,
        "flavor_text": flavour,
    }
    if kind in A._WEAPONS:
        item["weapon_type"] = kind
    elif kind != "accessory":
        item["armor_type"] = kind
    A._solve(item, "_sprinkle")
    item["identity"] = ident
    item["stat_template"] = tmpl
    # The game's own line (entities/item_budget, through tools/curve_pass) is the gate, not the build formula:
    # whole ratings of at least 5, no drips, inside 0.90 to 1.10. Fit to it the same way every other piece was.
    for _ in range(2):
        for block in ("primary_stats", "secondary_stats"):
            for k, v in item[block].items():
                item[block][k] = max(C.MIN_RATING if k in C.RATING_KEYS else 1, int(round(v)))
        C.fit_stats(item)
    C.fix_armour(item)
    item = {"item_id": "sfx_" + "".join(c if c.isalnum() else "_" for c in item["name"].lower()), **item}
    return item


def plan():
    dun, rare = _candidates()
    files = {}
    # every file that holds one of our pieces is rebuilt, so a piece that moves never leaves a copy behind
    for path in sorted(LOOT.glob("*_loot.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        kept = {k: ([i for i in v if i.get("name") not in NAMES] if not k.startswith("_") and isinstance(v, list)
                    else v) for k, v in data.items()}
        if kept != data:
            files[path] = kept

    def pool(path, boss):
        if path not in files:
            data = json.loads(path.read_text(encoding="utf-8"))
            for k, v in data.items():
                if not k.startswith("_") and isinstance(v, list):
                    data[k] = [i for i in v if i.get("name") not in NAMES]
            files[path] = data
        return files[path][boss]

    used_groups, placed = set(), []
    for piece in sorted(PIECES, key=lambda p: (p[1], p[2])):
        where, target = piece[1], piece[2]
        cands = dun if where == "dungeon" else rare
        order = sorted(cands, key=lambda c: (abs(c[0] - target), c[1]))
        for lv, boss, path, group in order:
            if group in used_groups or abs(lv - target) > 4:
                continue
            items = pool(path, boss)
            item = make(piece, lv)
            trial = items + [item]
            if path.name == "underdark_boss_loot.json":
                continue        # four to a pool, held there by qa_underdark_content
            if where == "dungeon" and len(items) != 4:
                continue        # pools of three, five and nine are that size on purpose, and their checks hold them there
            if S.leans(trial) and not S.leans(items):
                continue
            if _school(item) and sum(_school(i) for i in items) >= 2:
                continue
            items.append(item)
            used_groups.add(group)
            placed.append((piece[0], where, lv, boss, path.name, item["name"]))
            break
        else:
            raise SystemExit(f"FAIL: nowhere to put {piece[3]} {piece[0]} ({where} ~{target})")
    return files, placed


def _indent(path):
    second = path.read_text(encoding="utf-8").split("\n", 2)[1]
    return len(second) - len(second.lstrip(" ")) or 2


def main():
    write = "--write" in sys.argv
    files, placed = plan()
    for p in placed:
        print(f"  {p[1]:7} L{p[2]:<2} {p[5]:44} -> {p[3]} ({p[4]})")
    print(f"{len(placed)} pieces placed")
    if write:
        for path, data in files.items():
            path.write_text(json.dumps(data, indent=_indent(path), ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {len(files)} loot files")


if __name__ == "__main__":
    main()
