#!/usr/bin/env python3
"""The Collection's catalogue: every account-wide collectable, written to data/collection/collectables.json.

    python3 tools/build_collection.py            # dry run: counts and problems
    python3 tools/build_collection.py --write

docs/collection_design.md is the design and Kyle's answers (18 Nov 2026). Each entry is one thing you can buy on the
auction house, learn from your bags once, and then have on every character: a mount, a form, a travel unlock, a
portable service, a quality-of-life tome or an heirloom.

FIELDS
    id          collection id; the bag item carries it as `collection_id`
    name        the bag item's name, which is also what the Collection tab shows
    kind        mount | form | travel | service | tome | heirloom | keepsake (the tab it's on: tomes sit on Travel)
    price       base price in copper, before the market's own price index moves it. Kyle: "50-750g", then for the
                mass-made kinds "Some are dirt cheap. Some are expensive", so 2g to 750g
    rarity      common | uncommon | rare | epic: how often it turns up on the auction house, and its name colour
    blurb       one line for the tooltip and the tab
    effect      what learning it does (world/collection.py reads it)
    icon_id     the bag icon. Stand-ins from the quest-item set until the Collection's own icon sheet lands
                (docs/archive/collection_art_prompts.md); `art` names what the real icon will be called.
    needs_art   mounts and forms can be learned before their art lands, but not used until it does
"""
import json
import re
import sys
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
OUT = ROOT / "data" / "collection" / "collectables.json"
G = 10000

RARITY_WEIGHT = {"common": 10.0, "uncommon": 5.0, "rare": 2.0, "epic": 0.7}

ITEMS = []


def add(cid, name, kind, gold, rarity, blurb, effect, icon, needs_art=False):
    if needs_art and kind == "mount" and all(
            (ROOT / f"assets/mounts/{cid}_{d}.png").exists() for d in ("down", "left", "right", "up")):
        needs_art = False   # its sheet has landed
    ITEMS.append({"id": cid, "name": name, "kind": kind, "price": int(gold * G), "rarity": rarity, "blurb": blurb,
                  "effect": effect, "icon_id": icon, "art": f"col_{cid}", "needs_art": needs_art})


# ---------------------------------------------------------------- mounts (still need riding; ridden at your speed)
for cid, name, gold, rar, blurb in (
        ("bone_white_kodo", "Bone-White Kodo", 300, "uncommon",
         "An elder's kodo from Thunder Bluff, pale as chalk and older than most towns."),
        ("steamwheedle_runabout", "Steamwheedle Runabout", 350, "uncommon",
         "A goblin's brass strider with a leaky boiler and no brakes worth the name."),
        ("tidecaller_sea_turtle", "Tidecaller Sea Turtle", 450, "rare",
         "A great turtle from the Tempest Isle shallows, slow to look at and quick under you."),
        ("dread_elk_of_felwood", "Dread Elk", 500, "rare",
         "A black elk with green fire in its antlers, from the edge of the corrupted woods."),
        ("sunreach_hawkstrider", "Sunreach Hawkstrider", 600, "epic",
         "A tall gold and white strider bred by the Sunreach Conclave."),
        ("ashen_nightmare", "Ashen Nightmare", 750, "epic",
         "A black horse with an ember mane, ridden out of the Plaguelands' worst night.")):
    add(cid, f"Reins of the {name}", "mount", gold, rar, blurb, {"mount_id": cid, "mount_name": name, "tier": 1},
        "qi_trophy_cord", needs_art=True)

# MOUNT COLOURWAYS (Kyle: "Mount colours", then "don't full colour shift mounts. Hue shift them. And I'll get art"):
# every mount in seven hue-shifted colourways, made from its own art when drawn (world/collection_art.py).
COLOUR_NAMES = {"rose": "Rose", "dawn": "Dawn", "spring": "Spring", "jade": "Jade", "tide": "Tide",
                "dusk": "Dusk", "twilight": "Twilight"}
COLOUR_BAND = {"rose": ("uncommon", (25, 60, 140)), "dawn": ("uncommon", (25, 60, 140)),
               "spring": ("uncommon", (25, 60, 140)), "jade": ("rare", (100, 180, 300)),
               "tide": ("rare", (100, 180, 300)), "dusk": ("rare", (120, 200, 320)),
               "twilight": ("epic", (350, 450, 600))}
COLOUR_LINE = {"rose": "in rose and wine colours", "dawn": "in the colours of first light",
               "spring": "in the colours of new leaves", "jade": "with a jade sheen",
               "tide": "in the blues of a turning tide", "dusk": "in the colours of dusk",
               "twilight": "in the deep colours of twilight"}


def _travel_mounts():
    return json.loads((ROOT / "data/travel/travel_data.json").read_text(encoding="utf-8"))["mounts"]


for m in _travel_mounts():
    for colour, cname in COLOUR_NAMES.items():
        rar, bands = COLOUR_BAND[colour]
        gold = bands[min(2, m["tier"] - 1)]
        mname = f"{cname} {m['name']}"
        add(f"{colour}_{m['id']}", f"Reins of the {mname}", "mount", gold, rar,
            f"A {m['name'].lower()} {COLOUR_LINE[colour]}.",
            {"mount_id": f"{colour}_{m['id']}", "mount_name": mname, "tier": m["tier"]}, "qi_trophy_cord")

# ---------------------------------------------------------------- forms (map only: the party leader walks as it)
# The ten named in the design, each worn with a creature picture the game already has (two tinted by
# tools/build_collection_art.py), then one form for every other creature picture in the open world.
CURATED_FORMS = (
    ("murloc", "Murloc", 15, "common", "Mrglglgl.", "assets/creatures/murloc_1.png"),
    ("kobold_miner", "Kobold Miner", 15, "common", "Candle included. You no take it.",
     "assets/creatures/kobold_1.png"),
    ("gnoll_brute", "Gnoll Brute", 40, "uncommon", "Hunched, hungry and very pleased with itself.",
     "assets/creatures/gnoll_2.png"),
    ("treant_sapling", "Treant", 60, "uncommon", "A walking sprig of Ashenvale.", "assets/creatures/treant_1.png"),
    ("little_ooze", "Ooze", 50, "uncommon", "It squelches. It's happy.", "assets/creatures/ooze_acid_1.png"),
    ("carrion_crow", "Carrion Vulture", 60, "uncommon", "Hops more than it flies.",
     "assets/creatures/pl_carrion_vulture.png"),
    ("furbolg_elder", "Furbolg", 150, "rare", "A grey-muzzled furbolg with a walking stick.",
     "assets/creatures/furbolg.png"),
    ("wandering_skeleton", "Wandering Skeleton", 200, "rare", "The Forsaken find it in poor taste.",
     "assets/creatures/skeleton_warrior_1.png"),
    ("spirit_wolf", "Spirit Wolf", 600, "epic", "A ghostly wolf that leaves no tracks.",
     "assets/collection/forms/spirit_wolf.png"),
    ("shade_of_the_drowned_court", "Shade of the Drowned Court", 700, "epic",
     "A drowned courtier of the old queen, walking in a cold blue light.",
     "assets/collection/forms/shade_of_the_drowned_court.png"))
for cid, name, gold, rar, blurb, sprite in CURATED_FORMS:
    add(cid, f"Charm of the {name}", "form", gold, rar, blurb, {"form_id": cid, "form_name": name, "sprite": sprite},
        "qi_totem")


def _jitter(key, lo, hi):
    """A steady price between lo and hi for this key, so a rebuild never reprices anything."""
    return lo + (zlib.crc32(key.encode("utf-8")) % 1000) / 999.0 * (hi - lo)


def creature_forms():
    """One form per creature picture used in the open world: named for the earliest ordinary creature that wears it
    (a boss's name only when nothing else does), priced and graded by that creature's level. A look only a hidden place's
    creatures wear is found only and secret (see below)."""
    import creature_sprites as CS
    from world.hidden_zones import creature_kinds
    hidden = set(creature_kinds()) | set(CS._hidden_sprites())
    # Kyle, 12 Dec 2026: "Hidden can drop. AH won't sell them though. Some hidden things are cool..and yes this applies to
    # rares and bosses." So a hidden place's creatures have their looks too, found only (the auction house never lists
    # them) and secret (the Collection shows ??? until one's learned, so the tab never says who lives where).
    raw = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))
    creatures = raw.get("creatures", raw)
    used = {sprite.split("/")[-1][:-4] for *_x, sprite in CURATED_FORMS}
    # a look the Unmapped Outpost already sells for Charted Fragments (world/unmapped/curios.py) is that one look; no
    # second charm of it (14 Dec 2026)
    try:
        from world.unmapped.curios import collectables as _outpost
        used |= {(c["effect"].get("sprite") or "").split("/")[-1][:-4] for c in _outpost() if c["kind"] == "form"}
    except Exception:                                             # noqa: BLE001
        pass
    by, wearers = {}, {}
    for name, c in creatures.items():
        if not isinstance(c, dict):
            continue
        lo, hi = (c.get("level_range") or [1, 1])[:2]
        sid = CS.sprite_file(name, c.get("template"))
        if sid in used:
            curated_wearers.setdefault(sid, []).append(name)     # a hand-made charm drops from its creatures too
            continue
        if not CS.sprite_path(sid).exists():
            continue
        # the creature the picture was drawn for comes first (its name is in the sprite's id): a picture lent to a
        # stand-in, like a dungeon's trash before its own art, keeps its owner's name on the charm
        slug = re.sub(r"[^a-z0-9]+", "_", name.lower().replace("the ", "")).strip("_")
        owns = -len(slug) if slug in sid else 0             # the closest match wins: Brine Court Tidecaller over
        by.setdefault(sid, []).append((name in hidden, bool(c.get("is_boss")), owns, lo, len(name), name))   # Court Tidecaller
        wearers.setdefault(sid, []).append(name)
    taken = {e["name"] for e in ITEMS}
    out = []
    for sid in sorted(by):
        rows = sorted(by[sid])               # a creature out in the open names the charm before a hidden one
        secret = all(r[0] for r in rows)
        boss_only = all(r[1] for r in rows)
        for _hid, boss, _lent, lo, _n, name in rows:
            if f"Charm of the {name}" not in taken:
                break
        else:
            continue
        taken.add(f"Charm of the {name}")
        label = f"Charm of {name}" if boss_only or name.startswith("The ") else f"Charm of the {name}"
        if boss_only:
            rar, (a, b) = ("rare", (150, 300)) if lo < 30 else ("epic", (300, 750))
            gold = _jitter(sid, a, a + (b - a) * min(1.0, lo / 60.0))
            lo = min(lo, 60)
            blurb = f"Walk the map as {name}, which most people only ever see at the end of a dungeon."
        else:
            bands = [(10, "common", 2, 8), (20, "common", 8, 25), (30, "uncommon", 25, 60), (40, "uncommon", 60, 120),
                     (50, "rare", 120, 220), (60, "rare", 220, 350), (999, "epic", 350, 600)]
            top, rar, a, b = next(x for x in bands if lo <= x[0])
            gold = _jitter(sid, a, b)
            blurb = f"Walk the map as {'an' if name[0] in 'AEIOU' else 'a'} {name}."
        if secret:
            blurb = f"Walk the map as {name}. Nobody sells this one."
        out.append((f"form_{sid}", name, label, max(2, int(round(gold))), rar, blurb, f"assets/creatures/{sid}.png",
                    sorted(wearers[sid]), secret))
    return out


curated_wearers = {}
# every creature that wears the picture drops its charm, one kill in a thousand (Kyle, 12 Dec 2026: "each enemy has a
# 0.1% chance to drop the collectable that let's you look like them")
for cid, name, label, gold, rar, blurb, sprite, worn_by, secret in creature_forms():
    add(cid, label, "form", gold, rar, blurb, {"form_id": cid, "form_name": name, "sprite": sprite, "worn_by": worn_by},
        "qi_totem")
    if secret:
        ITEMS[-1]["found_only"] = True
        ITEMS[-1]["secret"] = True
    # the Unmapped's own creatures (um_*) drop their looks in the Unmapped, but no trader sells them: the Outpost is
    # where its looks are bought, for Charted Fragments (14 Dec 2026)
    elif sprite.split("/")[-1].startswith("um_"):
        ITEMS[-1]["found_only"] = True
for _i in ITEMS:
    _sp = (_i["effect"].get("sprite") or "").split("/")[-1][:-4]
    if _i["kind"] == "form" and _sp in curated_wearers:
        _i["effect"]["worn_by"] = sorted(curated_wearers[_sp])

# ---------------------------------------------------------------- titles (text with your name)
from collection_titles import COMMON, UNCOMMON, RARE, EPIC  # noqa: E402
for rar, titles, (a, b) in (("common", COMMON, (2, 15)), ("uncommon", UNCOMMON, (20, 80)),
                            ("rare", RARE, (100, 250)), ("epic", EPIC, (300, 750))):
    for t in titles:
        slug = re.sub(r"[^a-z0-9]+", "_", t.replace("{name}", "").lower()).strip("_")
        shown = t.replace("{name}", "...").replace(" ...", "").replace("... ", "").replace("...,", "").strip(" ,")
        add(f"title_{slug}", f"Title: {shown}", "title", int(round(_jitter(slug, a, b))), rar,
            f"Shown with your name: {t.replace('{name}', 'You')}.", {"title": t}, "qi_scroll")

# ---------------------------------------------------------------- travel
add("feather_kalimdor", "Windrider Feather of Kalimdor", "travel", 400, "rare",
    "Every flight path in Kalimdor is open to every character.", {"feather": "kalimdor"}, "qi_pennant")
add("feather_eastern_kingdoms", "Windrider Feather of the Eastern Kingdoms", "travel", 400, "rare",
    "Every flight path in the Eastern Kingdoms is open to every character.", {"feather": "eastern_kingdoms"},
    "qi_pennant")
add("tome_swift_hearth", "Tome of the Swift Hearth", "travel", 300, "uncommon",
    "The hearthstone's cooldown is halved, for every character.", {"hearth_cooldown_mult": 0.5}, "qi_journal")
add("second_hearthstone", "Hearthstone of the Second Home", "travel", 300, "rare",
    "A second hearthstone, with its own bind and its own cooldown.", {"second_hearth": True}, "qi_heart_stone")

# ---------------------------------------------------------------- services (once per market day each)
for cid, name, gold, rar, service, blurb, icon in (
        ("travelling_bank", "Satchel of the Travelling Bank", 250, "uncommon", "bank",
         "Opens your bank anywhere.", "qi_strongbox"),
        ("peddlers_bell", "Peddler's Bell", 150, "common", "peddler",
         "Calls a pack-mule peddler who buys anything you're carrying.", "qi_lantern"),
        ("couriers_horn", "Courier's Horn", 150, "common", "mail",
         "A courier brings your mail and takes your letters out.", "qi_horn"),
        ("book_wandering_master", "Book of the Wandering Master", 200, "uncommon", "class_trainer",
         "Opens your class trainer anywhere.", "qi_ledger"),
        ("book_of_professions", "Book of Professions", 200, "uncommon", "profession_trainer",
         "Opens a profession trainer anywhere, for any profession.", "qi_ledger"),
        ("alchemists_satchel", "Alchemist's Satchel", 200, "uncommon", "reagents",
         "Opens a reagent seller anywhere.", "qi_coin_pouch")):
    add(cid, name, "service", gold, rar, blurb + " Once per market day.", {"service": service}, icon)

# ---------------------------------------------------------------- quality-of-life tomes
add("tome_pack_mule", "Tome of the Pack Mule", "tome", 350, "rare",
    "Every character's backpack holds 12 more.", {"backpack_bonus": 12}, "qi_journal")
add("tome_deep_vault", "Tome of the Deep Vault", "tome", 300, "rare",
    "Every character's bank gets one more tab, free: the Collector's Shelf.", {"bonus_bank_tabs": 1}, "qi_journal")
add("tome_quick_study", "Tome of the Quick Study", "tome", 250, "uncommon",
    "Apprentice Riding costs nothing at the riding trainer, for every character.", {"free_riding_rank": 1}, "qi_journal")
add("book_first_steps", "Book of First Steps", "tome", 100, "common",
    "New characters start with a six-slot bag and 5 gold.", {"new_character": {"copper": 5 * G, "bag": True}},
    "qi_journal")

# ---------------------------------------------------------------- heirlooms
# Kyle, 18 Nov 2026: "We should have the heirlooms as we need cloth, leather, mail, and plate. And all the weapons,
# shields, OH, etc.", "You know how heirlooms work", then the generalist families: "caster cloth, healer cloth, agi
# leather, healer leather, caster leather, dps mail, caster mail, healer mail. Dps plate, tank plate, hybrid plate,
# healer plate." And: "these armor pieces need to level up with the player! So they can be worn at lvl 1 or lvl 60.
# But obviously they will be slightly worse than items of the same level... They also affect the whole party."
# Each heirloom is its own item with a set armour (or weapon) type and family; world/collection.py makes it at the
# wearer's level with the family's fixed stats, a little under a blue. Twelve armour families x four pieces, a cloak
# and a trinket per family, and every weapon a spec actually wields in its family.
# XP (Kyle): a two-hander +20%; a one-hander, shield or off-hand +10%; each armour piece, cloak and trinket +10%;
# +80% at most, read off the leader for the whole party. Ranged-slot pieces scale but give no XP.
FAMILY_NAME = {"caster": ("Dusty", "Archmage"), "healer": ("Faded", "Lightwarden"), "agi": ("Worn", "Nightstalker"),
               "str": ("Bloodied", "Warbringer"), "tank": ("Battle-Worn", "Bulwark"),
               "hybrid": ("Burnished", "Crusader")}
FAMILY_WORDS = {"caster": "intellect and spell power", "healer": "intellect, spirit and healing",
                "agi": "agility", "str": "strength", "tank": "stamina, strength and defense",
                "hybrid": "strength and intellect"}
ARMOUR_WORDS = {"cloth": ("Hood", "Mantle", "Robe", "Leggings"), "leather": ("Cap", "Spaulders", "Tunic", "Breeches"),
                "mail": ("Coif", "Pauldrons", "Hauberk", "Legguards"),
                "plate": ("Helm", "Shoulderguards", "Breastplate", "Legplates")}
ARMOUR_SLOTS = (("head", 0, "col_heirloom_head"), ("shoulder", 1, "col_heirloom_shoulder"),
                ("chest", 2, "col_heirloom_chest"), ("legs", 3, "col_heirloom_chest"))
WEAPON_WORD = {"sword_1h": "Blade", "sword_2h": "Greatsword", "axe_1h": "Axe", "axe_2h": "Greataxe", "mace_1h": "Mace",
               "mace_2h": "Maul", "dagger": "Dagger", "fist_weapon": "Fist", "staff": "Staff", "polearm": "Halberd",
               "bow": "Longbow", "gun": "Rifle", "crossbow": "Crossbow", "wand": "Wand", "thrown": "Throwing Knives",
               "shield": "Shield", "tome": "Tome", "totem": "Totem", "libram": "Libram", "idol": "Idol"}
WEAPON_ICON = {"shield": "col_heirloom_shield", "tome": "col_book_master"}


def _spec_gear():
    return {k: v for k, v in json.loads((ROOT / "data/items/spec_gear.json").read_text(encoding="utf-8")).items()
            if not k.startswith("_")}


def _hands():
    return {k: v.get("hand") for k, v in json.loads((ROOT / "data/items/weapon_types.json").read_text(
        encoding="utf-8"))["weapon_types"].items()}


def heirlooms():
    from world.collection import ARMOUR_FAMILIES, weapon_family
    specs = _spec_gear()
    hands = _hands()
    weapon_fams = sorted({weapon_family(v) for v in specs.values()})
    weapons = sorted({(wt, weapon_family(v)) for v in specs.values() for wt in (v.get("weapons") or {}).values()
                      if wt} | {("shield", "tank")})
    for armour, fams in ARMOUR_FAMILIES.items():
        for fam in fams:
            adj, who = FAMILY_NAME[fam]
            for slot, k, icon in ARMOUR_SLOTS:
                word = ARMOUR_WORDS[armour][k]
                yield (f"heirloom_{armour}_{fam}_{slot}", f"{adj} {who}'s {word}",
                       150 if slot in ("head", "legs") else 180, "uncommon",
                       f"Heirloom {armour} with {FAMILY_WORDS[fam]}. It levels with whoever wears it, from 1 to 60, "
                       f"and gives the whole party +10% experience while the leader wears it.",
                       {"heirloom_slot": slot, "armor_type": armour, "family": fam, "xp_pct": 10}, icon)
    for fam in weapon_fams:
        adj, who = FAMILY_NAME[fam]
        yield (f"heirloom_{fam}_back", f"Inherited Cloak of the {who}", 120, "common",
               f"An heirloom cloak with {FAMILY_WORDS[fam]}. It levels with whoever wears it and gives the whole "
               f"party +10% experience while the leader wears it.",
               {"heirloom_slot": "back", "armor_type": "cloth", "family": fam, "xp_pct": 10}, "col_heirloom_back")
        yield (f"heirloom_{fam}_trinket", f"{who}'s Keepsake", 200, "uncommon",
               f"An heirloom trinket with {FAMILY_WORDS[fam]}. It levels with whoever carries it and gives the whole "
               f"party +10% experience while the leader carries it.",
               {"heirloom_slot": "trinket", "family": fam, "xp_pct": 10}, "col_hearthstone_2")
    for wt, fam in weapons:
        adj, who = FAMILY_NAME[fam]
        hand = hands.get(wt)
        xp = 20 if hand == "two_hand" else (10 if hand in ("main_or_off", "off_hand") else 0)
        slot = {"two_hand": "two_hand", "main_or_off": "one_hand", "off_hand": "off_hand"}.get(hand, "ranged")
        gold = {20: 300, 10: 150, 0: 120}[xp]
        line = (f"gives the whole party +{xp}% experience while the leader wields it" if xp
                else "gives no experience bonus (it's a ranged-slot piece)")
        yield (f"heirloom_{wt}_{fam}", f"{adj} {who}'s {WEAPON_WORD.get(wt, wt.title())}", gold,
               "rare" if xp == 20 else "uncommon",
               f"An heirloom with {FAMILY_WORDS[fam]}. It levels with whoever wields it and {line}.",
               {"heirloom_slot": slot, "weapon_type": wt, "family": fam, "xp_pct": xp},
               WEAPON_ICON.get(wt, "col_heirloom_two_hand"))


for cid, name, gold, rar, blurb, effect, icon in heirlooms():
    add(cid, name, "heirloom", gold, rar, blurb, effect, icon)


# ---------------------------------------------------------------- fishing (docs/harvest_finds_design.md)
# Kyle, 18 Nov 2026, on something unique to fishing: "Collection mounts" and "Titles". Caught or earned, so FOUND
# ONLY: no trader lists them (world/market/market._list_collectable). One you caught is still yours to sell.
import harvest_finds_content as _HFC  # noqa: E402

for cid, name, _pools, blurb in _HFC.MOUNTS:
    add(cid, f"Reins of the {name}", "mount", 500, "epic", blurb, {"mount_id": cid, "mount_name": name, "tier": 1},
        f"col_reins_{cid}", needs_art=True)
    ITEMS[-1].update(found_only=True, source="fishing")
for cid, title, how, _need in _HFC.TITLES:
    add(cid, f"Title: {title}", "title", 60, "rare", f"Shown with your name: You {title}. {how}",
        {"title": "{name} " + title}, "col_title_rare")
    ITEMS[-1].update(found_only=True, source="fishing")

# ---------------------------------------------------------------- auction house exclusives (sheet H4)
# Kyle, 18 Nov 2026: "3 art prompts for mounts that are AH exclusive" (docs/archive/ah_mount_art_prompts.md). Only ever put
# up by the house's traders, like every collectable; these three have no other source at all, and are the dearest.
AH_EXCLUSIVE = (
    ("bazaar_brute", "Bazaar Brute", "A walking marketplace: a great brute with a goblin stall lashed to its back."),
    ("coinscale_raptor", "Coinscale Raptor", "A bronze raptor barded in a few hundred gold coins, and proud of it."),
    ("velvet_saber", "Velvet Saber", "A midnight sabre cat in plum velvet and pearls. Elegant, and very sharp."),
    # sheets H5 to H7, 18 Nov 2026: "4 more mounts please", "more!", "one more"
    ("ledger_tortoise", "Ledger Tortoise", "A gold-leaf tortoise with a padlocked vault on its back. Slow, and rich."),
    ("silkwind_strider", "Silkwind Strider", "A tall plumed strider in teal silk and little gold bells."),
    ("goldtusk_boar", "Goldtusk Boar", "A war boar whose tusks are capped in gold and ringed with rubies."),
    ("platinum_direwolf", "Platinum Direwolf", "A white direwolf in engraved platinum, with sapphires on its brow."),
    ("ruby_scorpid", "Ruby Scorpid", "A scorpid lacquered red and gold, with a ruby set in its golden sting."),
    ("golden_dromedary", "Golden Dromedary", "A haughty camel under a silk canopy, hung with rows of gold coins."),
    ("obsidian_rhino", "Obsidian Rhino", "A rhino plated in obsidian and gold, with a gold-sheathed horn."),
    ("jadehorn_elk", "Jadehorn Elk", "A great elk with antlers of carved jade, hung with little gold charms."),
    ("gilded_bone_steed", "Gilded Bone Steed", "A skeletal warhorse plated in gold, burning with violet ghost-fire."),
    ("gilded_mechanostrider", "Gilded Mechanostrider", "A gold-plated goblin strider. It smokes, and it's very shiny."),
    ("crowned_grizzly", "Crowned Grizzly", "A colossal black bear in a gold crown and an ermine-trimmed robe."),
    ("emerald_basilisk", "Emerald Basilisk", "A long low basilisk whose scales glitter like cut emeralds."),
)
for cid, name, blurb in AH_EXCLUSIVE:
    add(cid, f"Reins of the {name}", "mount", 750, "epic", blurb, {"mount_id": cid, "mount_name": name, "tier": 1},
        f"col_reins_{cid}", needs_art=True)
    ITEMS[-1].update(source="auction_house")

# AUCTION HOUSE FORMS (sheet F2, single pictures, 18 Nov 2026: "more special shape shift forms after to be sold on
# AH!"). Map only, like every form; put up only by the house's traders.
AH_FORMS = (
    ("tycoon_golem", "Tycoon Golem", "A gold clockwork golem with a coin slot for a belly and a hat for a head."),
    ("treasure_mimic", "Treasure Mimic", "A chest of gold on little clawed feet. It bites."),
    ("pearl_murloc_king", "Pearl Murloc King", "A very smug murloc in a crown of clam shell and pearls."),
    ("bronze_drakonid", "Bronze Drakonid", "A winged dragon-man in bronze scales, holding an hourglass of glowing sand."),
    ("gilded_infernal", "Gilded Infernal", "A fel-burning rock giant with gold bands riveted onto its fists."),
    ("spirit_ancestor", "Spirit Ancestor", "A tauren elder walking in pale blue spirit light."),
    ("living_geode", "Living Geode", "A rock elemental split open to show the amethyst inside."),
    ("opulent_furbolg", "Opulent Furbolg", "A cheerful furbolg in gold beads, gems and an embroidered vest."),
    ("goldleaf_treant", "Goldleaf Treant", "An old treant whose leaves have all turned to autumn gold."),
    ("silken_harpy_matriarch", "Silken Harpy Matriarch", "A harpy queen in emerald and gold feathers."),
    ("ember_djinn", "Ember Djinn", "A grinning fire spirit that trails off into smoke below the waist."),
    ("goldtooth_pirate_ghost", "Goldtooth Pirate Ghost", "A ghostly pirate captain with a grin full of gold."),
)
for cid, name, blurb in AH_FORMS:
    _fx = {"form_id": cid, "form_name": name, "sprite": f"assets/collection/forms/{cid}.png"}
    # sheets F6 and F7 (19 Nov 2026) turned each one four ways: walked in its facings once they're on disk
    if all((ROOT / f"assets/forms/{cid}_{d}.png").exists() for d in ("down", "left", "right", "up")):
        _fx["facings"] = f"assets/forms/{cid}"
    add(cid, f"Charm of the {name}", "form", 700, "epic", blurb, _fx, f"col_charm_{cid}")
    ITEMS[-1].update(source="auction_house")

# SHAPESHIFT LOOKS (sheets F3 to F5, 18 Nov 2026: "We need each form - Bears, beetles, cats, tree of life, spiders.
# All 4 angles. Some common and some rare!" and "throw some of these in the collection for alternative forms!").
# A look changes how a class form walks the map (world/collection.class_form_path); it doesn't change the form.
LOOK_PRICE = {"common": 40, "uncommon": 120, "rare": 400}
# stand-ins until sheet I1 (docs/archive/form_art_prompts.md) gives every look its own icon
LOOK_ICON = {"bear": "col_charm_beast", "cat": "col_charm_beast", "moonkin": "col_charm_beast",
             "tree_of_life": "col_charm_plant", "spider": "col_charm_insect", "beetle": "col_charm_insect"}
FORM_LOOKS = (
    ("bear_black", "bear", "Black Bear", "common", "Bear Form in glossy black fur, with a tan muzzle."),
    ("bear_ironhide", "bear", "Ironhide Bear", "uncommon", "Bear Form armoured in bark and moss, mushrooms and all."),
    ("bear_frostmane", "bear", "Frostmane Bear", "rare", "Bear Form as a white bear with ice growing from its back."),
    ("cat_plains_lion", "cat", "Plains Lion", "common", "Cat Form as a tawny mountain lion."),
    ("cat_snow_leopard", "cat", "Snow Leopard", "uncommon", "Cat Form in white fur and dark rosettes."),
    ("cat_starlight", "cat", "Starlight Panther", "rare", "Cat Form in midnight fur full of stars."),
    ("tree_autumn", "tree_of_life", "Autumn Tree", "common", "Tree of Life in red and orange leaves."),
    ("tree_willow", "tree_of_life", "Willow Tree", "uncommon", "Tree of Life as a weeping willow, fireflies included."),
    ("tree_moonwood", "tree_of_life", "Moonwood Tree", "rare", "Tree of Life in silver bark and glowing blue leaves."),
    ("spider_forest", "spider", "Forest Spider", "common", "Spider Form as a big hairy brown spider."),
    ("spider_sand", "spider", "Sand Spider", "uncommon", "Spider Form in pale desert yellow and black bands."),
    ("spider_crystal_widow", "spider", "Crystal Widow", "rare", "Spider Form made of glowing violet crystal."),
    ("beetle_dusk", "beetle", "Dusk Scarab", "common", "Beetle Form in a plain dark brown shell."),
    ("beetle_jade", "beetle", "Jade Scarab", "uncommon", "Beetle Form in shining metallic green."),
    ("beetle_sunfire", "beetle", "Sunfire Scarab", "rare", "Beetle Form in gold with glowing orange runes."),
    ("moonkin_snowy", "moonkin", "Snowy Moonkin", "common", "Moonkin Form in white feathers."),
    ("moonkin_dusk", "moonkin", "Dusk Moonkin", "uncommon", "Moonkin Form in slate and violet."),
    ("moonkin_solar", "moonkin", "Solar Moonkin", "rare", "Moonkin Form in glowing golden feathers."),
    # sheets F8 to F10 (19 Nov 2026)
    ("dire_bear_brown", "dire_bear", "Brown Dire Bear", "common", "Dire Bear Form as a huge brown bear with a torn ear."),
    ("dire_bear_thornhide", "dire_bear", "Thornhide Dire Bear", "uncommon",
     "Dire Bear Form grown over with thorns and briar, red berries and all."),
    ("dire_bear_ancient", "dire_bear", "Ancient Guardian", "rare",
     "Dire Bear Form in moss and stone, green runes glowing on its shoulders."),
    ("void_monstrosity_drowned", "void_monstrosity", "Drowned Horror", "common",
     "The Void Monstrosity slick and grey-green, crusted with barnacles."),
    ("void_monstrosity_ashen", "void_monstrosity", "Ashen Horror", "uncommon",
     "The Void Monstrosity in cracked black stone, red light in the cracks."),
    ("void_monstrosity_starving", "void_monstrosity", "Starving Dark", "rare",
     "The Void Monstrosity made of a starfield, and far too many eyes."),
    ("shadowform_grey", "shadowform", "Grey Shade", "common", "Shadowform as thin grey smoke."),
    ("shadowform_ember", "shadowform", "Ember Shade", "uncommon", "Shadowform in black smoke with embers drifting through it."),
    ("shadowform_eclipse", "shadowform", "Eclipse Shade", "rare", "Shadowform with an eclipse's ring of light behind its hood."),
    ("mechsuit_rustbucket", "mechsuit", "Rustbucket Mechsuit", "common", "The Mechsuit patched with rusty, mismatched plates."),
    ("mechsuit_cobalt", "mechsuit", "Cobalt Mechsuit", "uncommon", "The Mechsuit in clean cobalt enamel with a blue core."),
    ("mechsuit_goldplated", "mechsuit", "Gold-Plated Mechsuit", "rare", "The Mechsuit in polished gold with ruby rivets."),
    ("weaver_dusk", "weaver", "Dusk Weaver", "common", "Weaver Form in dull brown chitin, spinning grey silk."),
    ("weaver_silkmother", "weaver", "Silkmother Weaver", "uncommon", "Weaver Form robed in fine white silk."),
    ("weaver_spectral", "weaver", "Spectral Weaver", "rare", "Weaver Form made of pale blue ghost light."),
    ("vizier_bronze", "vizier_form", "Bronze Vizier", "common", "Vizier Form in bronze chitin and plain brown robes."),
    ("vizier_obsidian", "vizier_form", "Obsidian Vizier", "uncommon", "Vizier Form in black chitin and crimson robes."),
    ("vizier_royal", "vizier_form", "Royal Vizier", "rare", "Vizier Form in royal purple and gold, emeralds in its crown."),
)
LOOK_ICON.update({"dire_bear": "col_charm_beast", "void_monstrosity": "col_charm_drowned", "shadowform": "col_charm_spirit",
                  "mechsuit": "col_charm_beast", "weaver": "col_charm_insect", "vizier_form": "col_charm_insect"})
#: Looks drawn (sheet F9) for something that isn't a form you walk the map in: the Tinker's Mechsuit is a timed buff
#: inside a fight, and the combat screen still draws the person (backlog section 10, "Class forms in combat"). Held
#: off the AH until a fight draws forms, so nobody buys a look that never shows. Their art stays in assets/forms.
HELD_LOOKS = {"mechsuit"}

for cid, base, name, rar, blurb in FORM_LOOKS:
    if base in HELD_LOOKS:
        continue
    # each look's own icon from sheet I1 (19 Nov 2026), the family charm until then
    _icon = f"col_look_{cid}" if (ROOT / f"assets/icons/collection/col_look_{cid}.png").exists() else LOOK_ICON[base]
    add(f"look_{cid}", f"Look: {name}", "form", LOOK_PRICE[rar], rar, blurb,
        {"form_id": f"look_{cid}", "form_name": name, "look_of": base, "facings": f"assets/forms/{cid}"}, _icon)

# BLOODMAGE CURSE LOOKS (Kyle, 27 Nov 2026, with the worgen and bear sheets and the icon sheet: "set one worgen form as
# baseline and then the 6 bear forms and the other 5 worgen forms can be items randomly sold on the AH to change shape
# shift form"). The Bloodied Worgen is every curse's own picture (assets/forms/cursed_*, accursed_*, eternal_*); these
# eleven dress all three curses at once (look_of "cursed", world/collection.look_slot), worgen or bear. Item names and
# icons are Kyle's.
CURSE_LOOK_PRICE = {"common": 60, "uncommon": 180, "rare": 450, "epic": 700}
CURSE_LOOKS = (
    ("curse_sanguine", "Sanguine Sigil", "Sanguine Worgen", "common",
     "A silver medallion carved with crimson runes. Your curse becomes a lean silver worgen with blood magic on its arms."),
    ("curse_bloodforged", "Crimson Shard", "Bloodforged Worgen", "uncommon",
     "A jagged shard of blood crystal. Your curse grows crimson crystal from its shoulders, spine and arms."),
    ("curse_crimson_flame", "Emberheart Charm", "Crimson Flame Worgen", "rare",
     "An iron charm holding a flame that never goes out. Your curse burns rust red, with scarlet fire along its back."),
    ("curse_vampiric", "Mark of the Thirsting", "Vampiric Worgen", "rare",
     "A pale ivory token carved with two long fangs. Your curse turns pale and aristocratic, veins of red across it."),
    ("curse_ascended_bloodlord", "Bloodlord's Seal", "Ascended Bloodlord", "epic",
     "A black and crimson seal around a burning ruby. Your curse becomes the Bloodlord, armoured, a red core in its chest."),
    ("curse_bloodied_bear", "Bloodied Bear Claw", "Bloodied Bear", "common",
     "A bear claw wrapped in bloodstained hide. Your curse takes the shape of a hulking dark grey dire bear."),
    ("curse_sanguine_bear", "Runebound Bear Mark", "Sanguine Bear", "uncommon",
     "A grey stone with glowing crimson runes. Your curse becomes a silver bear carved with blood runes."),
    ("curse_bloodforged_bear", "Heart of the Bloodforged", "Bloodforged Bear", "rare",
     "Black crystal around a pulsing crimson core. Your curse becomes a black bear bristling with blood crystal."),
    ("curse_crimson_flame_bear", "Emberhide Totem", "Crimson Flame Bear", "uncommon",
     "A charred bear totem with glowing cracks. Your curse becomes a rust red bear wreathed in scarlet flame."),
    ("curse_vampiric_bear", "Pale Fang Idol", "Vampiric Bear", "rare",
     "A white stone bear head with long fangs. Your curse becomes a pale bear with red veins across its face."),
    ("curse_ascended_bear", "Bloodlord's Heartstone", "Ascended Bear", "epic",
     "A black and crimson relic around a red heart. Your curse becomes a towering armoured bear with a burning core."),
)
for cid, item_name, form_name, rar, blurb in CURSE_LOOKS:
    add(f"look_{cid}", item_name, "form", CURSE_LOOK_PRICE[rar], rar, blurb,
        {"form_id": f"look_{cid}", "form_name": form_name, "look_of": "cursed", "facings": f"assets/forms/{cid}"},
        f"col_look_{cid}")

# ---------------------------------------------------------------- Exalted titles
# Kyle, 18 Nov 2026: "each faction should get a title for reaching exalted with them." Learned the moment a faction
# reaches Exalted (world/faction_manager.award -> world/collection.grant), never sold: FOUND ONLY. The faction's own
# name is in the blurb; "{name}" is where the character's name goes.
EXALTED_TITLES = {
    "orgrimmar": "{name} of Orgrimmar",
    "darkspear_tribe": "{name} of the Darkspear",
    "the_forsaken": "{name}, Champion of the Forsaken",
    "thunder_bluff": "{name}, Keeper of Thunder Bluff",
    "steamwheedle_cartel": "{name}, Partner of the Cartel",
    "booty_bay_authority": "{name}, Freeman of Booty Bay",
    "crimson_codex": "{name}, Keeper of the Crimson Codex",
    "the_ashclaim": "{name} of the Ashclaim",
    "emerald_reclamation": "{name} the Reclaimer",
    "pale_flame": "{name} of the Pale Flame",
    "argent_dawn": "{name} the Argent Champion",
    "timbermaw_hold": "{name}, Elder-Friend of Timbermaw Hold",
    "sunreach_conclave": "{name} of the Sunreach",
    "the_liquidators": "{name} the Liquidator",
    "cenarion_circle": "{name}, Guardian of Cenarius",
    "the_wakened": "{name} the Wakeful",
    "the_unnamed": "{name} the Unwritten",
    "feathermoon_sentinels": "{name}, Sentinel of Feathermoon",
    # the factions added after the titles went in (14 Dec 2026; Kyle, 18 Nov: "each faction should get a title for
    # reaching exalted with them")
    "highbough_tribes": "{name}, Climber of the High Boughs",
    "aetherians": "{name}, Guest of the Houses",
    "everlook": "{name} of Everlook",
    "unbroken_horn": "{name} of the Unbroken Horn",
    "thorium_brotherhood": "{name}, Brother of Thorium",
    "nine_banners": "{name}, Rider of the Nine Banners",
    "deepcallers": "{name}, Bell-Diver of Pearlwatch",
    "oaren": "{name}, Who Speaks in Light",
    "the_unclaimed": "{name}, Claimed by No Khan",
    "the_unjoined": "{name}, a Different One",
    "the_long_hunt": "{name} of the Long Hunt",
    "the_revantusk": "{name}, Who Came Down",
    "the_long_table": "{name}, Who May Be Excused",
    "the_kept_flame": "{name}, With Inches Left",
    "the_fold": "{name}, Counted In",
}
_FACTIONS = json.loads((ROOT / "data/factions/factions.json").read_text(encoding="utf-8"))["factions"]
# Thunvald's (30 Dec 2026, tools/thunvald_factions_data.py)
sys.path.insert(0, str(ROOT / "tools"))
from thunvald_factions_data import ROWS as _TH  # noqa: E402
EXALTED_TITLES.update({fid: R["title"] for fid, R in _TH.items() if fid in _FACTIONS})
for _fid, _fmt in EXALTED_TITLES.items():
    _shown = _fmt.replace("{name}", "").lstrip(", ").strip()
    add(f"title_exalted_{_fid}", f"Title: {_shown}", "title", 750, "epic",
        f"Shown with your name: {_fmt.replace('{name}', 'You')}. Earned at Exalted with {_FACTIONS[_fid]['name']}.",
        {"title": _fmt}, "col_title_rare")
    ITEMS[-1].update(found_only=True, source=f"exalted:{_fid}")

# ---------------------------------------------------------------- world chain titles
# The long chains that cross the endgame zones (Kyle, 9 Dec 2026: "massive quests that unlock rare items, special
# things") each end in a title, learned when the last step is handed in. tools/build_world_chains.py writes them into
# data/quests/world_chains.json; FOUND ONLY, like every earned title.
for _t in json.loads((ROOT / "data/quests/world_chains.json").read_text(encoding="utf-8")).get("titles", []):
    _shown = _t["format"].replace("{name}", "").lstrip(", ").strip()
    add(_t["id"], f"Title: {_shown}", "title", 750, "epic",
        f"Shown with your name: {_t['format'].replace('{name}', 'You')}. {_t['blurb']}", {"title": _t["format"]},
        "col_title_rare")
    ITEMS[-1].update(found_only=True, source=f"quest:{_t['quest']}")

# ---------------------------------------------------------------- wild mounts (sheets H9 and H10, 19 Nov 2026)
# Kyle, 18 Nov 2026: "Hit me with as much as you can!" Twelve mounts for the wild: each drops, rarely, from one
# open-world rare that fits it (world/collection.rare_drop, RARE_MOUNT_CHANCE a kill). FOUND ONLY: no trader lists
# them. Their reins wear a stand-in icon until sheet I2 (docs/archive/exalted_mount_art_prompts.md).
RARE_MOUNT_CHANCE = 0.05
WILD_MOUNTS = (
    ("stormhide_thunder_lizard", "Stormhide Thunder Lizard", "Stormhide Patriarch",
     "A blue-grey thunder lizard with lightning crackling down the plates of its back."),
    ("plainstrider_matriarch", "Plainstrider Matriarch", "Old Mother Longhorn",
     "A huge plainstrider hen with a red and white crest, and opinions about where you're going."),
    ("ironback_crocolisk", "Ironback Crocolisk", "Mistvale Longjaw",
     "A long, low crocolisk armoured in iron-grey scutes. Slower than it looks, and it looks slow."),
    ("moonfeather_hippogryph", "Moonfeather Hippogryph", "Antilus the Soarer",
     "A white and silver hippogryph with small antlers and a calm gold eye."),
    ("sandreaver_silithid", "Sandreaver Silithid", "Hive Champion Khix'ar",
     "A desert silithid broken to the saddle. Nobody is sure how, least of all the silithid."),
    ("ashmane_hyena", "Ashmane Hyena", "Marrowmaw",
     "A hyena the size of a horse, with an ash-black mane and a grin it never puts away."),
    ("highpeak_ramgoat", "Highpeak Ramgoat", "Old Icehide",
     "A shaggy mountain goat with spiralling horns and a bell that never stops ringing."),
    ("mudback_hydra", "Mudback Hydra", "Old Mire-Maw",
     "A squat swamp hydra with two heads that rarely agree on a direction."),
    ("thunderhorn_bull", "Thunderhorn Bull", "Brontus",
     "A massive plains bull with a hump of dark wool and a tauren saddle of painted hide."),
    ("carrion_strider", "Carrion Strider", "Old Bonepicker",
     "A walking vulture as tall as a horse. It smells exactly as you'd expect."),
    ("emberquill_porcupine", "Emberquill Porcupine", "Old Ashback the Basilisk",
     "A porcupine the size of a kodo whose quills glow at the tips like embers."),
    ("shellback_snail", "Shellback Snail", "Old Mossback",
     "A giant snail with a garden growing on its shell and a lantern hung from a pole."),
)
for cid, name, rare, blurb in WILD_MOUNTS:
    add(cid, f"Reins of the {name}", "mount", 600, "epic", blurb,
        {"mount_id": cid, "mount_name": name, "tier": 1, "drops_from": rare, "drop_chance": RARE_MOUNT_CHANCE},
        f"col_reins_{cid}" if (ROOT / f"assets/icons/collection/col_reins_{cid}.png").exists() else "qi_trophy_cord",
        needs_art=True)
    ITEMS[-1].update(found_only=True, source=f"rare:{rare}")

# ---------------------------------------------------------------- dungeon mounts (claude/ek_zones_art_prompts.md, 8 Dec 2026)
# Kyle: "add on 3 special ones". One from the last boss of each new zone's big instance, 1 in 100, the same roll as the
# rares' (combat/combat_engine.py asks world/collection.rare_drop of every boss it kills). FOUND ONLY.
DUNGEON_MOUNT_CHANCE = 0.01
DUNGEON_MOUNTS = (
    ("petrified_raptor", "Petrified Raptor", "Archaedas",
     "A raptor the keepers only half catalogued: living scales in front, banded sandstone behind."),
    ("seamborn_charger", "Seamborn Charger", "Obsidion",
     "A horse of cooling lava with a mane of slow fire. It leaves embers where it stands."),
    ("unchained_drake", "Unchained Drake", "Kaelthrasa the Unchained",
     "A young red drake out of the Drowned Pens, the broken collar still round its neck."),
)
for cid, name, boss, blurb in DUNGEON_MOUNTS:
    add(cid, f"Reins of the {name}", "mount", 600, "epic", blurb,
        {"mount_id": cid, "mount_name": name, "tier": 1, "drops_from": boss, "drop_chance": DUNGEON_MOUNT_CHANCE,
         "dungeon_boss": True},
        f"col_reins_{cid}" if (ROOT / f"assets/icons/collection/col_reins_{cid}.png").exists() else "qi_trophy_cord",
        needs_art=True)
    ITEMS[-1].update(found_only=True, source=f"boss:{boss}")

# ---------------------------------------------------------------- raid mounts (sheets RM1 and RM2, 24 Dec 2026)
# Kyle: "We should have raid only mounts." One off the last boss of each raid, one that any of the seven leviathans can
# carry, one off Morrigan's Champion, one off the other six under the Lodge, and two off the last boss of a level 60
# dungeon on heroic. FOUND ONLY: no trader lists them. tools/qa_integration.py holds every raid to having one.
_LEVIATHANS = ("Grandmother Coil", "The Pale Shark", "The Lure", "The Trench Ghost", "The Walking Hill",
               "The Bell Mother", "The Boiling Fist")
_UNDER_THE_LODGE = ("The First Animal", "The Last Wave", "Lord Aelthas of the Lanterns", "The Governor of Kalimdor",
                    "The Farseer Who Noticed", "The Last Warchief")
RAID_MOUNTS = (
    # id, name, who drops it, the chance a kill, only on heroic, where it comes from, blurb
    ("unhinged", "Unhinged", ("The Hinge",), 0.05, False, "The Hinge drops it in Gallery Zero, now and then.",
     "The Hinge lost a few of its own when it came apart, and they've folded themselves into a horse."),
    ("shade_of_the_hush", "Shade of the Hush", ("Shadow of Tethys",), 0.05, False,
     "The Shadow of Tethys drops it in the Sunless Call, now and then.",
     "It followed the shadow up out of the dark, and it's decided that it would rather follow you."),
    ("caged_thunder", "Caged Thunder", ("Thrundvar, the Engine That Hungers",), 0.05, False,
     "Thrundvar drops it in the Underforge of the First House, now and then.",
     "The First House built a big cage for the storm, and then a small one for whatever fell off it."),
    ("eclipse_kodo", "Kodo Under the Black Sun", ("Cairne Bloodhoof, Unmade",), 0.05, False,
     "Cairne Bloodhoof drops it on the Fallen Bluff, now and then.",
     "The last of the Bluff's own herd. The light between its horns doesn't warm anything."),
    ("pearl_ray_of_the_lee", "Pearl Ray of the Lee", ("The Heart of Himmelhval",), 0.05, False,
     "The Heart of Himmelhval has it, now and then.",
     "It used to fly along under her fin, out of the wind. It was waiting by the ladder when you came out, and it looked at you, and it looked at its own back."),
    ("marble_destrier", "Marble Destrier", ("The Oath of Eighteen",), 0.05, False,
     "It's standing at the broken edge of the crown, on the Last Throne, now and then.",
     "Vemund had it carved, so that there'd be somebody to hold the door while he slept. It's been wanting to stretch its legs."),
    ("anchor_backed_turtle", "Anchor-Backed Turtle", ("Uthgar, King of the Deep",), 0.05, False,
     "Uthgar has it, at the bottom of Longfall, now and then.",
     "Somebody dropped an anchor on it, about three hundred years ago. It's never complained."),
    ("elk_of_every_window", "Elk of Every Window", ("Himmelhval, the Broken Chain",), 0.05, False,
     "It's standing there at the end of the Three Nights, now and then.",
     "It used to go round with the lamplighter. He'd do one side of the street, and it'd do the other. All of its lamps are still lit."),
    ("least_coil", "Least Coil", _LEVIATHANS, 0.02, False, "Any of the seven leviathans might be carrying it.",
     "Grandmother Coil's youngest by about nine hundred years. It bites, and it's sorry afterwards."),
    ("red_glass_destrier", "Red Glass Destrier", ("Morrigan's Champion",), 0.05, False,
     "Morrigan's Champion drops it, now and then.",
     "The Champion's own horse, from before he signed. It still turns its head when it hears a trumpet."),
    ("wolf_that_fell_upward", "Wolf That Fell Upward", _UNDER_THE_LODGE, 0.02, False,
     "Any of the Seven Under the Lodge might be carrying it, apart from Morrigan's Champion.",
     "It's made of the sand that runs upward in the Caverns, and it runs the same way when you let it."),
    ("festival_fox", "Festival Fox", ("The Guest Who Brought It",), 0.02, True,
     "The Guest Who Brought It drops it in the Festival House on heroic, now and then.",
     "It waited outside the Festival House for a master who went in to dance. The lanterns are still lit."),
    ("moon_drowned_moth", "Moon-Drowned Moth", ("The Other Moon",), 0.02, True,
     "The Other Moon drops it in the Drowned Moon on heroic, now and then.",
     "It flew at the only light that it could see, and the light was at the bottom of the sea."),
)
for cid, name, bosses, chance, heroic, where, blurb in RAID_MOUNTS:
    add(cid, f"Reins of the {name}", "mount", 750, "epic", blurb,
        {"mount_id": cid, "mount_name": name, "tier": 1, "drops_from": list(bosses), "drop_chance": chance,
         "dungeon_boss": True, "where": where, **({"heroic_only": True} if heroic else {})},
        f"col_reins_{cid}", needs_art=False)
    ITEMS[-1].update(found_only=True, source=f"boss:{bosses[0]}")

# ---------------------------------------------------------------- achievement mounts (sheets AM1 and AM2, 12 Dec 2026)
# Kyle: "unique mounts as rewards for the hardest achievements", then "give me art for 1 and 2". Each comes with its
# achievement (world/achievements.MOUNTS) and nowhere else, so it's FOUND ONLY and never on the auction house.
ACHIEVEMENT_MOUNTS = (
    ("frontier_twinskull", "Frontier Twinskull", "found_frontier_10",
     "A gaunt black warhorse wearing two skulls, one for each place it was never meant to come back from."),
    ("bone_crowned_nightmare", "Bone-Crowned Nightmare", "found_skull_32",
     "A ghost-grey steed crowned in bone, trailing cold blue smoke from every hoof."),
    ("deepdelver_burrower", "Deepdelver Burrower", "found_layer_7",
     "A mole-beast the size of a kodo, with amber crystals growing out of its stone shell."),
    ("long_road_elk", "Long Road Elk", "chains_all",
     "A great travelling elk with lanterns in its antlers and maps stuffed in every saddlebag."),
    ("concord_warstrider", "Concord Warstrider", "exalted_25",
     "A tall strider draped in a blanket sewn from every colour of every hall that ever welcomed you."),
    ("unscarred_warhorse", "Unscarred Warhorse", "flawless_runs_10",
     "A white warhorse in silver plate without a single dent, which is the whole point."),
    ("heroic_bonebreaker", "Heroic Bonebreaker", "heroic_bosses_150",
     "A battle rhino scarred by a hundred and fifty fights, its horn capped in dark iron."),
    ("lone_wolf_of_the_wastes", "Lone Wolf of the Wastes", "solo_60",
     "One enormous grey wolf with a torn ear and a single bedroll. It doesn't need a pack."),
    ("thousand_face_chimera", "Thousand-Face Chimera", "col_form_1000",
     "A great cat whose coat can't decide what animal it is, and wears all of them."),
    ("festival_carnival_strider", "Festival Carnival Strider", "perfect_year",
     "A strider in ribbons, bells and paper flowers, still dressed for the last festival."),
    ("inkbound_owlbear", "Inkbound Owlbear", "every_tale_50",
     "A midnight-blue owlbear written all over in silver lines nobody can read, with books strapped to its saddle."),
    ("menagerie_tortoise", "Menagerie Tortoise", "col_mount_150",
     "A stately tortoise carrying a little gilded pavilion, its shell inlaid with every animal you've ever ridden."),
)
# Prestige and the challenges (sheet PM1, 26 Dec 2026), the same way
PRESTIGE_MOUNTS = (
    ("night_sky_courser", "Night-Sky Courser", "prestige_5",
     "Look at its flank long enough and you'll find the star you were born under. It moves when you do."),
    ("cruel_road_ram", "Ram of the Cruel Road", "challenge_cruel",
     "It pulled that chain out of a wall. Nobody's been brave enough to take it off."),
    ("walked_alone_elk", "Elk That Walked Alone", "challenge_alone",
     "One blanket, one cup and one lantern. It carries exactly what you had."),
    ("never_fell_lion", "Lion That Never Fell", "challenge_fall",
     "There isn't a mark on it, and it would like you to notice."),
    ("long_climb_ox", "Ox of the Long Climb", "prestige_20",
     "It adds a stone to its back every time it reaches the top, and then it turns round and walks down."),
    ("last_light_cat", "Cat of the Last Dark", "challenges_8",
     "It's the colour of the sky a few minutes before morning, which is when the hard nights end."),
)
for cid, name, ach, blurb in ACHIEVEMENT_MOUNTS + PRESTIGE_MOUNTS:
    add(cid, f"Reins of the {name}", "mount", 750, "epic", blurb,
        {"mount_id": cid, "mount_name": name, "tier": 1, "achievement": ach}, "qi_trophy_cord", needs_art=True)
    ITEMS[-1].update(found_only=True, source=f"achievement:{ach}")

# ---------------------------------------------------------------- Exalted mounts (sheets H11 to H13, 19 Nov 2026)
# One per faction, sold by its quartermaster once you're Exalted (world/faction_manager.vendor_unlocks puts it on the
# shelf; world/rep_items keeps it off the auction house and out of the mail). FOUND ONLY: no trader lists them.
EXALTED_MOUNTS = (
    ("crimson_codex", "crimson_codex_spellbound_construct", "Spellbound Construct",
     "A steed of carved red sandstone and gold, crimson runes turning round it."),
    ("orgrimmar", "orgrimmar_redstone_warwolf", "Redstone War Wolf",
     "A black war wolf in red-painted iron, a Horde banner rising behind the saddle."),
    ("darkspear_tribe", "darkspear_voodoo_raptor", "Voodoo Raptor",
     "A teal and purple raptor in a carved voodoo mask, hung with fetishes."),
    ("the_forsaken", "forsaken_war_bat", "Forsaken War Bat",
     "A giant bat in dark iron with green plague-glass vials on its harness."),
    ("steamwheedle_cartel", "steamwheedle_trike", "Steamwheedle Trike",
     "A riveted brass three-wheeler with ram-horn handlebars. It smokes. It's meant to."),
    ("thunder_bluff", "thunder_bluff_totem_kodo", "Totem Kodo",
     "A grey kodo in mourning paint, carrying a carved totem pole for a city that isn't there."),
    ("booty_bay_authority", "booty_bay_great_parrot", "Great Harbour Parrot",
     "A parrot as big as a horse, in a little tricorn hat and a gold earring."),
    ("the_ashclaim", "ashclaim_core_hound", "Ashclaim Core Hound",
     "A two-headed lava hound in dark iron plate, smoke rising off its back."),
    ("emerald_reclamation", "emerald_bark_strider", "Bark Strider",
     "A four-legged beast grown from living wood, moss and ferns along its back."),
    ("pale_flame", "pale_flame_lion", "Pale Flame Lion",
     "A white lion whose mane is pale holy fire that burns without smoke."),
    ("argent_dawn", "argent_charger", "Argent Charger",
     "A white warhorse in silver plate and a blue and white caparison."),
    ("timbermaw_hold", "timbermaw_great_badger", "Great Badger",
     "A badger the size of a bear, hung with furbolg totems and wooden beads."),
    ("sunreach_conclave", "sunreach_dragonhawk", "Sunreach Dragonhawk",
     "A flame-red and gold dragonhawk in elven barding and a gold filigree saddle."),
    ("the_liquidators", "liquidators_hazard_mule", "Hazard Mule",
     "A big armoured mule in lead plate and hazard stripes, a gas mask hanging off the saddle."),
    ("cenarion_circle", "cenarion_stormcrow", "Cenarion Stormcrow",
     "A crow as tall as a horse, glossy blue-black, silver moons on its harness."),
    ("the_wakened", "wakened_dream_jackalope", "Dream Jackalope",
     "A sleepy giant rabbit with small antlers and glowing flowers in its fur."),
    # sheet H14 (20 Nov 2026): the factions that came after H11 to H13. The same sheet drew the Aetherians' Lumen Stag,
    # Kyr'vahl's Galestrider and Ul'Kharad's Stoneback Aurochs (assets/mounts); they join this list with their factions.
    ("feathermoon_sentinels", "feathermoon_war_owl", "Feathermoon War Owl",
     "A snowy owl as big as a horse, in violet and silver barding with crescent moons on its chest."),
    ("highbough_tribes", "highbough_cloudtop_wyvern", "Cloudtop Wyvern",
     "A wild wyvern off the Upper Boughs, tamed the way Gu'lok tames them, in teal and red with a heartwood saddle."),
    # Silithus (22 Dec 2026), off sheet SI1
    ("the_unjoined", "unjoined_own_camel", "Somebody's Own Camel",
     "A white-blanketed road camel. One of the Unjoined bought it with its own money, and then found out about presents."),
    # the Unwound Hours (23 Dec 2026): the stag that Aravel followed, the Lumen Stag's figure in smoke
    ("the_long_hunt", "long_hunt_smoke_stag", "Stag the Colour of Smoke",
     "Aravel Nightrunner followed it out of his own supper ten thousand years ago. It's stopped running, and it's standing by the door."),
    # the homebrew towns' own (25 Dec 2026, tools/build_town_factions.py), off sheets FA3 and FA4
    ("the_revantusk", "revantusk_old_boat_back", "Old Boat-Back",
     "A snapping turtle as wide as a rowing boat. Somebody's painted an eye on each side of his shell, so that he can see where he's going."),
    ("the_long_table", "long_table_excused_boar", "Boar Who's Been Excused",
     "He was invited to dinner once, and it was a misunderstanding, and nobody's mentioned it since. He's got the run of the village now."),
    ("the_kept_flame", "kept_flame_candle_badger", "Candle Badger",
     "A digger as big as a pony, with a coat of old wax and a lit candle on the front of the saddle. He'd rather that you hummed."),
    ("the_fold", "fold_bellwether", "Bellwether",
     "A ram the size of a horse, with a bell that you can feel in your boots. He's never looked where he's going, and he's never been wrong."),
    ("the_unclaimed", "freewater_oryx", "Freewater Oryx",
     "A pale desert oryx with two water skins behind the saddle and four clans' colours in its mane. It answers to none of them."),
    ("aetherians", "aetherian_lumen_stag", "Lumen Stag",
     "A tall white stag with crystal antlers that hold the light, in the scholar houses' white and gold."),
    # sheet SG3 (claude/ek_zones_art_prompts.md, 8 Dec 2026): the Brotherhood's, and the two factions that had none
    ("thorium_brotherhood", "thorium_war_ram", "Thorium War Ram",
     "A black-wooled mountain ram with thorium-capped horns and riveted plate, forge-glow in the seams."),
    ("everlook", "everlook_snow_yak", "Everlook Snow Yak",
     "A shaggy yak under a goblin saddle, a lantern swinging off the side and snow in its coat."),
    ("unbroken_horn", "unbroken_war_kodo", "Unbroken War Kodo",
     "A scarred grey kodo with one horn broken off and bound, carrying a torn banner rolled up behind the saddle."),
    ("nine_banners", "nine_banners_steppe_horse", "Nine Banners Steppe Horse",
     "A short, tough dun horse under a red and gold wooden saddle, a blue silk scarf tied at the bridle."),
)
for fid, cid, name, blurb in (*EXALTED_MOUNTS, *((fid, *R["mount"][:3]) for fid, R in _TH.items() if fid in _FACTIONS)):
    add(cid, f"Reins of the {name}", "mount", 100, "epic", f"{blurb} Sold at Exalted with {_FACTIONS[fid]['name']}.",
        {"mount_id": cid, "mount_name": name, "tier": 1, "exalted_mount_of": fid},
        f"col_reins_{cid}" if (ROOT / f"assets/icons/collection/col_reins_{cid}.png").exists() else "qi_trophy_cord",
        needs_art=True)
    ITEMS[-1].update(found_only=True, source=f"exalted:{fid}")

# ---------------------------------------------------------------- the sea's mounts
# Kyle, 9-10 Dec 2026: three to four mounts per sea faction; "Sea only, faster there", "Ground mounts don't work
# underwater", and "Some from initial quests". A sea mount ("sea": true) is summoned only on an underwater map and swims
# faster there (world/travel_manager.SEA_SPEED). One per faction comes from an early quest, so nobody's stuck swimming;
# the other three sit on the quartermaster's shelf at Honored, Revered and Exalted (tools/build_sea_factions.py
# SHELF_MOUNTS). Art: Kyle's SM1 (the Deepcallers') and SM2 (the Oaren's).
#: (faction, id, name, gold, rarity, blurb, how you get it: "quest:<id>" or the standing it's sold at). A quest's mount
#: still carries a price, the collection's rule (2-750g), though it's given and never sold.
SEA_MOUNTS = (
    ("deepcallers", "deepcallers_green_sea_turtle", "Green Sea Turtle", 40, "rare",
     "Nenek's old turtle, olive and amber, with a woven pandanus saddle and a string of cowries at the bridle. "
     "Slow to look at, and the fastest thing in the lagoon.", "quest:pw_down_the_anchor_line"),
    ("deepcallers", "deepcallers_bottlenose_dolphin", "Bottlenose Dolphin", 60, "rare",
     "A grey bottlenose in a turquoise and white sash who laughs at everything, including you.", "honored"),
    ("deepcallers", "deepcallers_salvage_skiff", "Salvage Skiff", 80, "epic",
     "A goblin outrigger patched with brass, a glass bubble over the seat and a propeller that shouldn't work "
     "underwater, but does.", "revered"),
    ("deepcallers", "deepcallers_tame_reef_shark", "Tame Reef Shark", 100, "epic",
     "A black-tipped reef shark raised by Kojo's people, under a troll saddle hung with beads and tusk charms. It "
     "bites everybody but you.", "exalted"),
    ("oaren", "oaren_great_seahorse", "Great Seahorse", 40, "rare",
     "A teal seahorse as tall as a horse, its frills lit at the edges, with a seat of sea silk behind its head. The "
     "Oaren lend one to every guest they trust.", "quest:cw_the_city_of_light"),
    ("oaren", "oaren_lantern_jellyfish", "Lantern Jellyfish", 60, "rare",
     "A great jellyfish lit gold from inside, with a sea-silk saddle netted onto its bell.", "honored"),
    ("oaren", "oaren_whale_calf", "Whale-Calf", 80, "epic",
     "A young humpback with glowing freckles along its flanks. It follows the Oaren's light the way it would follow "
     "its mother.", "revered"),
    ("oaren", "oaren_glowing_manta", "Glowing Manta", 100, "epic",
     "A great manta written over in lines of cyan light, the Oaren's own script. Only their oldest friends ride one.",
     "exalted"),
)
_SEA_NAMES = {"deepcallers": "the Deepcallers", "oaren": "the Oaren"}
for fid, cid, name, gold, rar, blurb, how in SEA_MOUNTS:
    where = (" Given by a quest." if how.startswith("quest:")
             else f" Sold at {how.title()} with {_SEA_NAMES[fid]}.")
    add(cid, f"Reins of the {name}", "mount", gold, rar, f"{blurb} Swims only, and swims fast.{where}",
        {"mount_id": cid, "mount_name": name, "tier": 1, "sea": True},
        f"col_reins_{cid}" if (ROOT / f"assets/icons/collection/col_reins_{cid}.png").exists() else "qi_trophy_cord",
        needs_art=True)
    ITEMS[-1].update(found_only=True, source=how if how.startswith("quest:") else f"rep:{fid}:{how}")

# ---------------------------------------------------------------- keepsakes
# Kyle, 19 Nov 2026: "a new collection tab. Each sworn member will give something that goes there. it's personal to
# them and i have plans for it later." One per recruit, from data/npcs/keepsakes.json (written from each Wave 1
# profile in docs/recruits/). Given the moment they become Sworn (world/bond_manager), never sold: FOUND ONLY.
_KEEP = json.loads((ROOT / "data/npcs/keepsakes.json").read_text(encoding="utf-8"))["keepsakes"]
_RECRUITS = json.loads((ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8"))
_RECRUITS = {r["recruit_id"]: r for r in (_RECRUITS if isinstance(_RECRUITS, list) else _RECRUITS.get("recruits", []))}
for _rid, _k in _KEEP.items():
    add(f"keepsake_{_rid}", _k["name"], "keepsake", 0, "epic", _k["blurb"],
        {"recruit_id": _rid, "from": _RECRUITS[_rid]["name"]},
        _k["icon"] if (ROOT / "assets/icons/collection" / f"{_k['icon']}.png").exists() else _k["stand_in"])
    ITEMS[-1].update(found_only=True, source=f"sworn:{_rid}", art=_k["icon"])
# Kyle, 20 Nov 2026: "can we have a little trigger or item that can be used to view the cutscene again if we want to"
# (docs/crown_cutscene.md). The account learns it the first time any character sees the Crown's cutscene
# (world/cutscenes.KEEPSAKES); using it plays the cutscene again, wherever you are, and moves you nowhere.
add("keepsake_mural_shard", "Mural Shard", "keepsake", 0, "epic",
    "A flake of old painted stone from the mural at the top of the World Tree, with a little of the golden sun still "
    "on it. Hold it up to the light and you're back in that chamber, watching the wall come down.",
    {"from": "the mural at the top of the World Tree", "cutscene": "crown"},
    "col_keepsake_mural_shard" if (ROOT / "assets/icons/collection/col_keepsake_mural_shard.png").exists()
    else "qi_tablet", needs_art=True)
ITEMS[-1].update(found_only=True, source="cutscene:crown")
# Kyle, 5 Dec 2026: "when we finish playing the cutscene, we should get a collectable that lets us rewatch it. Similar
# to the one at the top of the world tree". Mulgore's lookout (Act 2, The Lookout): the account learns it the first time
# any character sees the cutscene. Its icon is cut from Kyle's own first frame (the eclipse over the ledge).
add("keepsake_lookout_map", "Keiko's Map Page", "keepsake", 0, "epic",
    "A page torn from Keiko's map of the plains, the ledge on the Torn Edge drawn in its corner in careful pencil. "
    "Look at it long enough and you're standing out over the chasm again, watching Bloodhoof burn under the black sun.",
    {"from": "the lookout over the chasm, on the Torn Edge", "cutscene": "mulgore_lookout"},
    "col_keepsake_lookout_map" if (ROOT / "assets/icons/collection/col_keepsake_lookout_map.png").exists()
    else "qi_tablet")
ITEMS[-1].update(found_only=True, source="cutscene:mulgore_lookout", art="col_keepsake_lookout_map")
add("keepsake_first_span_bolt", "A Bolt from the First Span", "keepsake", 0, "epic",
    "The first bolt Ottavin drove into the bridge over the gorge, with a chip of his crystal set in the brass. Whoever "
    "crossed first kept it. Hold it and you're on the span again, the drop under you and Bloodhoof ahead.",
    {"from": "the crossing of the gorge, at the end of Narache", "cutscene": "mulgore_across"},
    "col_keepsake_first_span_bolt" if (ROOT / "assets/icons/collection/col_keepsake_first_span_bolt.png").exists()
    else "qi_tablet")
ITEMS[-1].update(found_only=True, source="cutscene:mulgore_across", art="col_keepsake_first_span_bolt")
# THUNVALD'S THREE WAYS IN (docs/thunvald_cutscene_prompts.md, 27 Dec 2026). Their icons are cut out of Kyle's own paintings.
for _kid, _name, _blurb, _from, _cid in (
    ("small_lantern", "Lantern Off the Hook", "They'd tied it on for bait. It's as big as a cottage, or it was, and somebody's made you one that you can carry. Light it, and you're out on the clouds again, and there's something coming down.", "the way that you came up to Skarhavn", "thunvald_hook"),
    ("ear_of_barley", "Beard Off the Barley", "It got stuck in your collar when you came down. It's as long as your arm. Hold it to your ear, and there's a wind, and then a good deal of shouting.", "the field that you fell in", "thunvald_zeppelin"),
    ("pine_scale", "One Scale of a Pine Cone", "You could use it for a tray. You kept it so that somebody'd believe you. Put your hand flat on it, and you're standing at the bottom of the stair.", "the top of the giants' stair", "thunvald_stair"),
):
    add(f"keepsake_{_kid}", _name, "keepsake", 0, "epic", _blurb, {"from": _from, "cutscene": _cid}, f"col_keepsake_{_kid}")
    ITEMS[-1].update(found_only=True, source=f"cutscene:{_cid}", art=f"col_keepsake_{_kid}")
# MULGORE'S DEAD (docs/mulgore_act4_plan.md, Kyle's BK1): each of the five who fall taking Bloodhoof leaves something
# behind, learned when the quest they fell in is turned in (world/quest_manager.turn_in_quest, source quest:<id>).
# Keepsakes, never gear.
for _kid, _name, _blurb, _from, _qid in (
    ("ottavins_spanner", "Ottavin's Spanner",
     "A well-worn brass spanner with a chip of pale-blue crystal in its head, polished bright from use. It was the only "
     "one in camp that fitted the engine's bolts, and he made sure Hakan got it.",
     "Engineer Ottavin Serrane, who blew Bloodhoof's gate", "mq4_the_breach"),
    ("hakans_knife", "Hakan's Carving Knife",
     "A small tauren knife with a bone handle, and the little wooden kodo he never finished, only the head and the front "
     "legs carved. He was making it for somebody, and he never said who.",
     "Brave-Captain Hakan Duskhorn, who held the breach", "mq4_the_breach"),
    ("dannys_letter", "Danny's Letter",
     "Pages and pages to his mom in a careful, comma-heavy hand, wrapped in oilskin and tied with string. The last page "
     "is still folded over twice, and nobody has unfolded it.",
     "Danny Whitlock, who went back into the market", "mq4_the_market"),
    ("bertrands_book", "Bertrand's Prayer Book",
     "A small battered prayer book bound in grey leather, with a silver sun on the cover. The ribbon marks the prayer "
     "for those who keep watch through the night.",
     "Brother Bertrand Ashford, who sat the night with the dying", "mq4_the_long_night"),
    ("sashas_watch", "Sasha's Watch",
     "A plain steel wristwatch with a cracked face and a worn leather strap. It stopped at half past three, Kharkiv "
     "time, and nobody has wound it since.",
     "Oleksandr Moroz, who sealed the rift under Bloodhoof", "mq4_under_bloodhoof"),
):
    add(f"keepsake_{_kid}", _name, "keepsake", 0, "epic", _blurb, {"from": _from},
        f"col_keepsake_{_kid}" if (ROOT / "assets/icons/collection" / f"col_keepsake_{_kid}.png").exists()
        else "qi_tablet")
    ITEMS[-1].update(found_only=True, source=f"quest:{_qid}", art=f"col_keepsake_{_kid}")
# MULGORE ACT 6 (docs/mulgore_act6_plan.md, Kyle's WK1): the kill path's keepsake, from the miners when the ledger's
# settled (mq6_kill_gazzik). The spare path pays with Gazzik's stall instead; both sides pay a pick of four.
add("keepsake_miners_lamp", "Joost's Lamp", "keepsake", 0, "epic",
    "A dented work-helmet lamp with a cracked glass, tied with a loop of orange cloth from a high-visibility vest. It "
    "was Joost Vos's, the geologist, and the miners say he'd have liked you because you asked about the rocks.",
    {"from": "the fourteen Earthborn miners of the Venture Co. Mine"},
    "col_keepsake_miners_lamp" if (ROOT / "assets/icons/collection/col_keepsake_miners_lamp.png").exists()
    else "qi_tablet")
ITEMS[-1].update(found_only=True, source="quest:mq6_kill_gazzik", art="col_keepsake_miners_lamp")
# MULGORE ACT 7 (docs/mulgore_act7_plan.md, Kyle's AK1): Grenna's badge from Thrall, and the horn from Torvah
add("keepsake_grennas_badge", "Grenna's Badge", "keepsake", 0, "epic",
    "War-Captain Grenna Splitjaw's badge of rank, cut from her armour after she held the foot of the bluffs with her "
    "last breath. Thrall gave it to the one who stood next to her.",
    {"from": "Thrall, at the foot of the bluffs"}, "col_keepsake_grennas_badge")
ITEMS[-1].update(found_only=True, source="quest:mq7_thralls_watch", art="col_keepsake_grennas_badge")
add("keepsake_unbroken_horn", "The Unbroken Horn", "keepsake", 0, "epic",
    "A tauren war-horn of carved bone banded in iron, carried up the lifts on the fourth attempt and carried back down, "
    "and never blown. Torvah Gloomwalker gave it to you at the foot of the bluffs. Blow it on the lift pad and the "
    "way up opens.",
    {"from": "Torvah Gloomwalker, at the siege camp"}, "col_keepsake_unbroken_horn")
ITEMS[-1].update(found_only=True, source="quest:mq7_the_horn", art="col_keepsake_unbroken_horn")

# ---------------------------------------------------------------- the icons (Sheet D, delivered 18 Nov 2026)
UNIQUE_REINS = {
                "night_sky_courser": "nightmare", "cruel_road_ram": "caged_thunder", "walked_alone_elk": "jadehorn_elk",
                "never_fell_lion": "dawn", "long_climb_ox": "kodo", "last_light_cat": "velvet_saber",
                # the achievement mounts borrow the nearest reins until they have their own (sheets AM1 and AM2)
                "frontier_twinskull": "gilded_bone_steed", "bone_crowned_nightmare": "nightmare",
                "deepdelver_burrower": "timbermaw_great_badger", "long_road_elk": "jadehorn_elk",
                "concord_warstrider": "silkwind_strider", "unscarred_warhorse": "argent_charger",
                "heroic_bonebreaker": "obsidian_rhino", "lone_wolf_of_the_wastes": "platinum_direwolf",
                "thousand_face_chimera": "velvet_saber", "festival_carnival_strider": "plainstrider_matriarch",
                "inkbound_owlbear": "crowned_grizzly", "menagerie_tortoise": "ledger_tortoise",
                "bone_white_kodo": "kodo", "steamwheedle_runabout": "runabout", "tidecaller_sea_turtle": "turtle",
                "dread_elk_of_felwood": "elk", "sunreach_hawkstrider": "hawkstrider", "ashen_nightmare": "nightmare",
                # the fishing mounts' reins, on the harvest finds sheet H1 (docs/archive/harvest_fishing_art_prompts.md)
                "brine_crab": "brine_crab", "river_otter": "river_otter", "glimmer_frog": "glimmer_frog",
                "rimefin_walrus": "rimefin_walrus", "cinder_salamander": "cinder_salamander",
                "abyssal_lurker": "abyssal_lurker",
                # the wild and Exalted mounts (sheets H9 to H13, 19 Nov 2026): the nearest drawn reins until sheet I2
                # gives each its own (it then wins, above)
                "stormhide_thunder_lizard": "cinder_salamander", "plainstrider_matriarch": "hawkstrider",
                "ironback_crocolisk": "abyssal_lurker", "moonfeather_hippogryph": "dawn",
                "sandreaver_silithid": "ruby_scorpid", "ashmane_hyena": "coinscale_raptor",
                "highpeak_ramgoat": "jadehorn_elk", "mudback_hydra": "glimmer_frog", "thunderhorn_bull": "kodo",
                "carrion_strider": "twilight", "emberquill_porcupine": "goldtusk_boar", "shellback_snail": "spring",
                "crimson_codex_spellbound_construct": "rose", "orgrimmar_redstone_warwolf": "platinum_direwolf",
                "darkspear_voodoo_raptor": "coinscale_raptor", "forsaken_war_bat": "nightmare",
                "steamwheedle_trike": "runabout", "thunder_bluff_totem_kodo": "kodo",
                "booty_bay_great_parrot": "tide", "ashclaim_core_hound": "cinder_salamander",
                "emerald_bark_strider": "jade", "pale_flame_lion": "dawn", "argent_charger": "gilded_bone_steed",
                "timbermaw_great_badger": "crowned_grizzly", "sunreach_dragonhawk": "hawkstrider",
                "liquidators_hazard_mule": "golden_dromedary", "cenarion_stormcrow": "twilight",
                "wakened_dream_jackalope": "spring",
                "thorium_war_ram": "jadehorn_elk", "everlook_snow_yak": "golden_dromedary",
                "unbroken_war_kodo": "kodo", "petrified_raptor": "coinscale_raptor",
                "seamborn_charger": "nightmare", "unchained_drake": "rose",
                "nine_banners_steppe_horse": "golden_dromedary",
                }
SERVICE_ICON = {"bank": "col_satchel_bank", "peddler": "col_peddler_bell", "mail": "col_courier_horn",
                "class_trainer": "col_book_master", "profession_trainer": "col_book_professions",
                "reagents": "col_satchel_reagents"}
CHARM_WORDS = (("murloc", ("murloc",)),
               ("dragonkin", ("dragon", "drake", "whelp", "wyrm", "dragonkin", "drakonid", "dragonspawn")),
               ("insect", ("spider", "scorpid", "silithid", "beetle", "scarab", "crawler", "tick", "roach",
                           "nerubian", "widow", "tarantula", "recluse", "creeper", "skitterer", "mantis", "locust")),
               ("serpent", ("serpent", "snake", "naga", "basilisk", "lizard", "crocolisk", "hydra", "wyrm", "drake",
                            "dragon", "whelp", "scorpid", "slither", "viper", "cobra", "worm")),
               ("bird", ("crow", "vulture", "owl", "harpy", "bat", "bird", "hawk", "raven", "wyvern", "buzzard",
                         "gryphon", "roc", "condor", "moth", "wasp", "stinger")),
               ("spirit", ("spirit", "ghost", "shade", "wraith", "spectre", "specter", "phantom", "banshee", "wisp",
                           "apparition", "echo")),
               ("drowned", ("drowned", "sea", "tide", "coral", "reef", "deep", "siren", "brine", "wave", "kraken")),
               # the nine family charms from sheet H8, which split up the forms that all wore the wolf charm
               ("undead", ("skeleton", "zombie", "ghoul", "abomination", "lich", "bone", "plague", "scourge", "undead",
                           "mummy", "corpse", "rotting", "risen", "cadaver", "necro", "skull", "crypt", "geist")),
               ("demon", ("demon", "imp", "felguard", "fel ", "satyr", "succubus", "infernal", "voidwalker",
                          "doomguard", "felhound", "dreadlord", "hellcaller", "eredar")),
               ("elemental", ("elemental", "golem", "earth", "fire", "flame", "storm", "rock", "stone", "ember",
                              "ooze", "slime", "sludge", "magma", "lava", "cinder", "dust", "sand", "crystal",
                              "construct", "living")),
               ("plant", ("treant", "lasher", "bog", "plant", "flower", "vine", "mushroom", "fungal", "ancient",
                          "sapling", "thorn", "bloom", "moss", "root", "briar")),
               ("giant", ("ogre", "giant", "gronn", "ettin", "yeti", "behemoth", "colossus", "mountain", "brute")),
               ("humanoid", ("bandit", "cultist", "defias", "kobold", "gnoll", "quillboar", "centaur", "pirate",
                             "mage", "warrior", "scout", "guard", "priest", "smuggler", "thug", "dwarf", "human",
                             "elf", "orc", "troll", "tauren", "goblin", "gnome", "footpad", "raider", "poacher",
                             "hunter", "trapper", "sentry", "knight", "soldier", "crusader", "zealot", "witch",
                             "shaman", "mystic", "furbolg", "murk", "acolyte", "outrider", "rogue", "thief",
                             "worker", "miner", "merchant", "captain", "sailor", "deckhand", "marauder", "harvester",
                             "geomancer", "seer", "oracle", "apprentice", "scholar", "magus", "sorcer", "warlock")),
               ("beast", ("bear", "boar", "cat", "lion", "tiger", "panther", "saber", "raptor", "kodo", "hyena",
                          "gorilla", "ape", "crab", "turtle", "tortoise", "stag", "elk", "deer", "ram", "goat",
                          "rhino", "thunder", "plainstrider", "strider", "lynx", "cougar", "leopard", "rat", "bear",
                          "badger", "porcupine", "crocolisk", "hippo", "mammoth", "bison", "tallstrider", "stalker",
                          "prowler", "mauler", "frog", "toad", "spirit beast")))


def icon_for(i):
    k, eff, cid = i["kind"], i["effect"], i["id"]
    if k == "mount":
        if (ROOT / "assets/icons/collection" / f"col_reins_{cid}.png").exists():
            return f"col_reins_{cid}"     # its own reins (sheets H1, H8, I2)
        if cid in UNIQUE_REINS:
            return f"col_reins_{UNIQUE_REINS[cid]}"
        colour = cid.split("_")[0]
        return f"col_reins_{'twilight' if colour == 'dusk' else colour}"
    if k == "form":
        if i["icon_id"].startswith("col_") and (ROOT / "assets/icons/collection" / f"{i['icon_id']}.png").exists():
            return i["icon_id"]          # given its own charm (sheet H8) or a look's stand-in
        name = eff["form_name"].lower()
        if cid == "spirit_wolf":
            return "col_charm_spirit"
        if cid == "shade_of_the_drowned_court":
            return "col_charm_drowned"
        for charm, words in CHARM_WORDS:
            if any(w in name for w in words):
                return f"col_charm_{charm}"
        return "col_charm_wolf"
    if k == "title":
        return "col_title_rare" if i["rarity"] in ("rare", "epic") else "col_title_common"
    if eff.get("feather"):
        return "col_feather_kalimdor" if eff["feather"] == "kalimdor" else "col_feather_eastern"
    if eff.get("second_hearth"):
        return "col_hearthstone_2"
    if k == "service":
        return SERVICE_ICON[eff["service"]]
    if k in ("travel", "tome"):
        return "col_tome_hearth"
    return i["icon_id"]


for _i in ITEMS:
    _i["icon_id"] = icon_for(_i)


def problems():
    out = []
    ids = [i["id"] for i in ITEMS]
    if len(ids) != len(set(ids)):
        out.append("duplicate ids")
    names = [i["name"] for i in ITEMS]
    if len(names) != len(set(names)):
        out.append("duplicate names")
    for i in ITEMS:
        if i["kind"] != "keepsake" and not 2 * G <= i["price"] <= 750 * G:     # a keepsake is given, never priced
            out.append(f"{i['id']}: price {i['price'] // G}g is outside 2-750g (Kyle: \"Some are dirt cheap. Some "
                       f"are expensive\", up to 750g)")
        if i["kind"] == "form" and i["effect"].get("facings"):
            for d in ("down", "left", "right", "up"):
                if not (ROOT / f"{i['effect']['facings']}_{d}.png").exists():
                    out.append(f"{i['id']}: no picture {i['effect']['facings']}_{d}.png")
        elif i["kind"] == "form" and not (ROOT / i["effect"]["sprite"]).exists():
            out.append(f"{i['id']}: no picture {i['effect']['sprite']}")
        if i["rarity"] not in RARITY_WEIGHT:
            out.append(f"{i['id']}: rarity {i['rarity']}")
        if not any((ROOT / "assets/icons" / d / f"{i['icon_id']}.png").exists() for d in ("quest_items", "collection")):
            out.append(f"{i['id']}: no icon {i['icon_id']}")
    # a full kit is +80%: four armour pieces, a cloak and a trinket (60) and a two-hander (20)
    if 4 * 10 + 10 + 10 + 20 != 80 or not any(i["effect"].get("xp_pct") == 20 for i in ITEMS):
        out.append("a full heirloom kit isn't Kyle's +80%")
    from world.collection import armour_family, weapon_family
    have = {i["id"] for i in ITEMS}
    for k, v in _spec_gear().items():
        want = [f"heirloom_{v['armor_type']}_{armour_family(v)}_chest", f"heirloom_{weapon_family(v)}_back"]
        want += [f"heirloom_{wt}_{weapon_family(v)}" for wt in (v.get("weapons") or {}).values() if wt]
        out += [f"{k} has no {w}" for w in want if w not in have]
    return out


def main():
    p = problems()
    kinds = {}
    for i in ITEMS:
        kinds[i["kind"]] = kinds.get(i["kind"], 0) + 1
    print(f"  {len(ITEMS)} collectables: " + ", ".join(f"{n} {k}" for k, n in kinds.items()))
    for x in p:
        print("  PROBLEM " + x)
    if "--write" in sys.argv and not p:
        OUT.parent.mkdir(parents=True, exist_ok=True)
        OUT.write_text(json.dumps({"_about": "Built by tools/build_collection.py; docs/collection_design.md",
                                   "rarity_weight": RARITY_WEIGHT, "collectables": ITEMS},
                                  indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"  written {OUT.relative_to(ROOT)}")
    return 1 if p else 0


if __name__ == "__main__":
    sys.exit(main())
