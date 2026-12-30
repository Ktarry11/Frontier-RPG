#!/usr/bin/env python3
"""Thunvald's eleven factions (tools/thunvald_factions_data.py): their pages, quartermasters' shelves, patterns, scrolls, tabards, banners and mounts. Idempotent.

    PYTHONPATH=.:tools python3 tools/build_thunvald_factions.py

The shelf is the one every town's faction has (tools/build_town_factions.py), only at Thunvald's item levels: a supply at Friendly, a neck piece and a pattern at Honored, six blues and a pattern at Revered, and three epics, two
recipes and a mount at Exalted. The patterns take Thunvald's own materials. All of it carries needs_zone, so nobody hears of them until Thunvald's open (world/faction_manager.Faction.shut).
"""
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

import build_faction_rewards as BFR  # noqa: E402
import build_moonglade as BM  # noqa: E402
import build_thunvald_crafting as TC  # noqa: E402
from thunvald_factions_data import ROWS  # noqa: E402

GATE = "Skarhavn"
TC_JEWELS = "jewelcrafting"
#: whose dungeons pay whom: a boss is 75, the way it is everywhere, and the raids' are 250
DUNGEONS = {"seaward_bench": ("The Upturned Keel", "The Hollow Reeve"), "barley_bench": ("The Tithe Barn", "The Ninth Mill"), "elder_bench": ("The Night Hall", "The Long Barrow"), "small_table": ("The Long Feast",),
            "hazel_ring": ("The Losers' Hall", "Behind the Face"), "the_struck": ("The Jar House", "The Linkworks"), "the_catchers": ("The Rain-Wives' Hall", "The Sunk Muster", "Under the Dropped Stitch"),
            "the_one_rope": ("The Last Hut", "The Unlit"), "the_lamplighters": ("The Long Store",), "the_quiet_camp": ("The Drumhold", "Himmelhval"), "the_waiting": ("The Long Audience", "The Eighteen Thrones")}
PAINTING = {"skarhavn": "keel", "sunnavang": "farm", "haugland": "mounds", "stenhald": "longfire", "holmgang": "duelisle", "tordenvik": "stormcoast", "regndal": "ropetown", "isbrodd": "snowline", "sotviken": "skyquay", "hjarteslag": "paledowns", "kongsfall": "crownband"}
BASE_MOUNT = {"WOLFLIKE": "wakened_dream_jackalope", "OWL": "feathermoon_war_owl"}


def turned(im, hue, sat, blend=.62):
    """One of the game's pictures in another color, with its own light and dark kept."""
    import numpy as np
    from PIL import Image
    im = im.convert("RGBA")
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    hsv[..., 0] = hue / 360 * 255
    hsv[..., 1] = np.clip(np.maximum(hsv[..., 1], 45) * sat, 0, 255)
    new = Image.blend(im.convert("RGB"), Image.fromarray(hsv.astype("uint8"), "HSV").convert("RGB"), blend).convert("RGBA")
    new.putalpha(im.getchannel("A"))
    return new


#: the picture an item starts from, where the first one that came up wasn't a picture of it
START = {"sml_thimble_helm": "gear_inv_helmet_03", "hzl_hazel_rod": "gear_inv_staff_21", "rop_light_ahead": "gear_inv_staff_23", "lmp_soft_shoes": "gear_inv_boots_05", "qui_bare_foot_wraps": "gear_inv_boots_wolf", "cat_plank_road_boots": "gear_inv_boots_03", "qui_chainguards_apology": "gear_inv_gauntlets_10", "rop_ledge_goats_boots": "gear_inv_boots_07", "sml_needle_menders_gloves": "gear_inv_gauntlets_16", "rep_rop_glim_moth_silk": "gear_inv_boots_fabric_01", "rep_stk_coal_goat_boots": "gear_inv_boots_06", "cat_hundred_and_twelve": "gear_inv_staff_22", "eld_snow_walkers_boots": "gear_inv_boots_08", "rop_herders_mitts": "gear_inv_gauntlets_15", "rep_qui_shepherds_boots": "gear_inv_boots_09"}


def picture(it, iid, R):
    """A picture nothing else has: one of the game's for that kind of thing, dyed in the faction's two colors with its own light, dark and bare metal kept."""
    import colorsys
    import re
    import zlib

    import numpy as np
    from PIL import Image
    from reward_icons import _DRAWN, _FAMILY
    G = ROOT / "assets/icons/gear"
    own = ("gear_epic_faction_" if it["rarity"] == "epic" else "gear_craft_faction_") + re.sub(r"^rep_", "", iid)
    it["icon_id"] = own
    if (G / f"{own}.png").exists():
        return own
    if iid in START:
        src = G / f"{START[iid]}.png"
    else:
        want = _FAMILY.get(it.get("weapon_type") or it["slot"]) or _FAMILY.get((it["slot"], it.get("armor_type"))) or ()
        pool = [p for p in sorted(G.glob("*.png")) if any(re.match(w + r"(_|\d|\.)", p.name) for w in want)]
        if not pool:
            from entities.boss_loot import resolve_icon
            pool = [G / f"{resolve_icon(slot=it['slot'], armor_type=it.get('armor_type'), weapon_type=it.get('weapon_type'), rarity='rare', seed=iid + str(k), explicit=None)}.png" for k in range(12)]
            pool = [p for p in pool if p.exists()]
        fresh = [p for p in pool if p.name not in _DRAWN] or pool
        src = fresh[zlib.crc32(iid.encode()) % len(fresh)]
    _DRAWN.add(src.name)
    im = Image.open(src).convert("RGBA")
    hsv = np.asarray(im.convert("RGB").convert("HSV")).astype(float)
    h, s = hsv[..., 0] / 255, hsv[..., 1] / 255
    cols = [colorsys.rgb_to_hsv(*(c / 255 for c in col)) for col in R["colours"]]
    strong = s > .3
    main = (np.angle(np.mean(np.exp(2j * np.pi * h[strong]))) / (2 * np.pi)) % 1 if strong.any() else 0
    far = np.abs((h - main + .5) % 1 - .5) > .14                 # the trim, wherever the picture has another color
    for mask, (ch, cs, _v) in ((~far, cols[0]), (far, cols[1])):
        hsv[..., 0][mask] = ch * 255
        hsv[..., 1][mask] = np.clip(s[mask] * (.25 + .75 * cs), 0, .8) * 255
    new = Image.fromarray(hsv.astype("uint8"), "HSV").convert("RGBA")
    new.putalpha(im.getchannel("A"))
    new.save(G / f"{own}.png")
    return own


def art(fid, R):
    import colorsys

    from PIL import Image
    A = ROOT / "assets"
    bg = A / f"ui/factions/bg_{fid}.png"
    if not bg.exists():
        name = f"th_{PAINTING[R['bg']]}"
        im = Image.open(next((A / "backgrounds" / name).glob(f"{name}.*"))).convert("RGB")
        w, h = im.size
        k = min(w, h * 4 / 3)
        im.crop((round((w - k) / 2), 0, round((w + k) / 2), round(k * 3 / 4))).resize((1024, 768), Image.LANCZOS).quantize(256, dither=Image.FLOYDSTEINBERG).save(bg)
    flag = A / f"buildings/fb_{fid}.png"
    if not flag.exists():
        r, g, b = (c / 255 for c in R["colours"][0])
        h, s, _v = colorsys.rgb_to_hsv(r, g, b)
        turned(Image.open(A / "buildings/fb_the_unclaimed.png"), h * 360, .7 + s, .8).save(flag)
    mid, _name, _blurb, src, hue, sat = R["mount"]
    src = BASE_MOUNT.get(src, src)
    for d in ("down", "left", "right", "up"):
        out = A / f"mounts/{mid}_{d}.png"
        if not out.exists():
            turned(Image.open(A / f"mounts/{src}_{d}.png"), hue, sat).save(out)
    rein = A / f"icons/collection/col_reins_{mid}.png"
    if not rein.exists():
        have = A / f"icons/collection/col_reins_{src}.png"
        if have.exists():
            turned(Image.open(have), hue, sat).save(rein)
        else:                                   # it never had a picture of its own: the animal's head, on another one's frame
            face = Image.open(A / f"mounts/{mid}_left.png").convert("RGBA")
            face = face.crop(face.getbbox())
            face.thumbnail((78, 78), Image.LANCZOS)
            card = turned(Image.open(A / "icons/collection/col_reins_fold_bellwether.png"), hue, sat)
            ground = Image.new("RGBA", card.size, (*(c // 3 for c in R["colours"][0]), 255))
            ground.putalpha(card.getchannel("A"))
            ground.alpha_composite(face, ((96 - face.width) // 2, (96 - face.height) // 2))
            ground.save(rein)


def record(fid, R):
    from world.zone_gates import ZONE_NEEDS_RAID
    title, name, npc, where, line = R["leader"]
    places = sorted(z for z in ZONE_NEEDS_RAID if any(z == d or z.startswith(d + ":") for d in DUNGEONS[fid]))
    missing = [d for d in DUNGEONS[fid] if d not in ZONE_NEEDS_RAID]
    if missing:
        raise SystemExit(f"{fid}: no such dungeon: {missing}")
    return dict(name=R["name"], description=R["desc"], home_zone=R["home"], home_name=R["home_name"], needs_zone=GATE, leader=dict(title=title, name=name, npc_id=npc, location=where, line=line),
                _lore_note="Kyle, 30 Dec 2026: 'Also the new island needs a bunch of new rep factions.' tools/thunvald_factions_data.py", lore=R["lore"], lore_revered=R["revered"], lore_exalted=R["exalted"],
                quest_rep=dict(default=250, boss=250, capstones={}, zones=R["zones"], _comment="Every quest in its countries."),
                dungeon_rep=dict(per_boss=75, dungeons=places, _comment="A boss in one of its countries' dungeons."),
                kill_rep=dict(_comment=["10 a kill, to the standing named."], creatures={k: [10, v] for k, v in R["kills"].items()}))


def patterns(R):
    """Its four patterns, made of what grows up there. The trade's own steps (tools/build_thunvald_crafting.py)."""
    import build_sea_patterns as SP
    n = 0
    for rid, trade, _name, slot, _kind, _typ, _ident, _flav, *tier in R["recipes"] + R["patterns"]:
        path = ROOT / "data" / BFR.TRADE_FILE[trade] / "recipes.json"
        d = json.loads(path.read_text(encoding="utf-8"))
        book = d["professions"][trade]["recipes"] if "professions" in d else d["recipes"]
        r = book[rid]
        top = not tier
        base = TC.INPUTS[trade][2 if top else 1]
        skill = 345 if top else 335
        r.update(inputs={m: max(1, round(k * SP.SHARE.get(slot, .8))) for m, k in base.items()}, skill_required=skill, skill_range=[skill, skill + 5, skill + 10, skill + 15], needs_zone=GATE)
        r.pop("_rare_ingredients_todo", None)
        if trade == TC_JEWELS:
            r["tool"] = "jewelers_kit"
        r["output"]["material_tier"] = {"leatherworking": "chimera", "tailoring": "chronoweave", "woodworking": "dreamwillow"}.get(trade, "sylvanite")          # it has an upgrade kit (tools/qa_upgrade_kits.py)
        path.write_text(json.dumps(d, indent=1 if path.read_text(encoding="utf-8")[2:4] != "  " else 2, ensure_ascii=False) + "\n", encoding="utf-8")
        n += 1
    return n


def main():
    import build_caverns_crafting as CV
    CV.ICONS, CV.BOTTLES = {}, {R["supply"][0]: R["supply"][5] for R in ROWS.values()}
    CV.paint()
    keep = BFR.BLUE_ILVL, BFR.EPIC_ILVL
    for fid, R in ROWS.items():
        BFR.BLUE_ILVL, BFR.EPIC_ILVL = R["ilvl"]
        cid, cname, cdesc, ccat, cstats, _b = R["supply"]
        supply = ("elixirs", {"consumable_id": cid, "name": cname, "consumable_type": "elixir", "description": cdesc, "effect_value": 0, "effect_duration": 1800, "level_multiplier": 0.0, "required_level": 60, "cooldown_seconds": 5, "stack_limit": 20,
                              "vendor_price": 11100, "sell_price": 120, "buff_category": ccat, "stat_bonuses": cstats})
        art(fid, R)
        fd = BM.load("data/factions/factions.json")
        rec = record(fid, R)
        icon = "gear_epic_chest_mail_1"                  # a stand-in: each pattern gets a picture of its own below
        BM.FACTIONS = {fid: rec}
        BM.HONORED, BM.REVERED, BM.EXALTED = {fid: [R["honored"]]}, {fid: R["blues"]}, {fid: R["epics"]}
        BM.EXALTED_RECIPES = {fid: [(*r, icon) for r in R["recipes"]]}
        BM.SHELF_PATTERNS = {fid: [(*r[:-1], icon, r[-1]) for r in R["patterns"]]}
        BM.CONSUMABLES, BM.HONORED_SUPPLIES = {fid: supply}, {fid: ["thc_potion_big_swig", "thc_potion_clear_night"]}
        BM.QM, BM.EPIC_ICONS, BM.OLD_NAMES = {fid: R["qm"]}, {}, []
        bad = []
        cd, fr, picks, docs = BM.shelves(bad)
        if bad:
            print(f"FAILED at {fid} - fix the data, not the check:\n  - " + "\n  - ".join(map(str, bad)))
            return 1
        for iid, _n, slot, *_r in [R["honored"]] + R["blues"] + R["epics"]:        # nothing on a shelf up there looks like anything else
            it = fr["items"][iid]
            picture(it, iid, R)
        for d in docs.values():
            for book in ([p["recipes"] for p in d["professions"].values()] if "professions" in d else [d["recipes"]]):
                for rid in {r[0] for r in R["recipes"] + R["patterns"]} & set(book):
                    it = book[rid]["output"]["item"]
                    picks["icons"][it["name"]] = picture(it, rid, R)
        BM.write_factions(fd)
        fd["factions"][fid]["rewards"]["_comment"] = ["Gates, not a displayed ladder (the faction panel stays information only).", "The usual shelf, at Thunvald's item levels (tools/build_thunvald_factions.py, 30 Dec 2026)."]
        BM.save("data/factions/factions.json", fd)
        BM.save("data/items/faction_rewards.json", fr)
        BM.save("data/items/crafted_icons.json", picks)
        BM.save("data/consumables/consumable_types.json", cd)
        for path, d in docs.items():
            path.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        n = patterns(R)
        print(f"{rec['name']}: item level {R['ilvl'][0]} and {R['ilvl'][1]}, {n} patterns, {len(rec['dungeon_rep']['dungeons'])} dungeon maps")
    BFR.BLUE_ILVL, BFR.EPIC_ILVL = keep
    # until they had factions of their own, every quest up there paid Orgrimmar or the Forsaken
    fd = BM.load("data/factions/factions.json")
    owner = {z: fid for fid, R in ROWS.items() for z in R["zones"]}
    theirs = {q["quest_id"]: owner[q["zone"]] for z in owner for q in json.loads((ROOT / f"data/quests/{z}.json").read_text(encoding="utf-8"))["quests"] if q["zone"] in owner}
    extra = {q["quest_id"]: owner[z] for z in owner for q in json.loads((ROOT / f"data/quests/{z}.json").read_text(encoding="utf-8"))["quests"] if q["zone"] not in owner}
    for fid, f in fd["factions"].items():
        qr = f.get("quest_rep") or {}
        if "also" in qr:
            qr["also"] = [q for q in qr["also"] if q not in theirs and q not in extra]
        if fid in ROWS:
            qr["also"] = sorted(q for q, who in extra.items() if who == fid)      # the ones handed in inside of a dungeon
    BM.save("data/factions/factions.json", fd)
    for t in (["tools/build_tabards.py", "--write"], ["tools/faction_enchants.py", "--write"], ["tools/curve_pass.py"], ["tools/build_collection.py", "--write"]):
        r = subprocess.run([sys.executable, str(ROOT / t[0]), *t[1:]], capture_output=True, text=True)
        if r.returncode:
            print(t[0], r.stdout[-1500:], r.stderr[-1500:])
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
