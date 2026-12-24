#!/usr/bin/env python3
"""What the Deepcallers, the Oaren and the Long Hunt sell you at Exalted: twelve epics each at item level 76. Idempotent.

    PYTHONPATH=. python3 tools/build_sea_exalted.py

Kyle, 23 Dec 2026: "It's a rep grind and it should be rewarded", and "Okay 76 then". The sea's own dungeons are 69 and its big
bosses 75, so this is the best the sea has, and Cairne's 78 stays the best there is. The climb is about two weeks: 42,000
standing, of which the quests pay about 11,000, a day's dailies about 750 and a heroic 525.

The three each shelf already had (tools/build_sea_factions.py) are refitted to 76 here, and nine more join them, made by hand
for every kind of player: a tank, a healer, a caster and both sorts of fighter can all finish a grind here and go home with
something. Each faction has two small sets, two or three pieces of neck, ring and cloak that anybody can wear (Kyle, the
same night: "smaller 2 or 3 piece set bonuses"). The sets are data/items/small_sets.json (world/gear_sets.py reads it).

A new epic's picture is one of ours in the faction's colours (`_paint`), so no two epics share an icon.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

import tools.build_gallery_zero_loot as GZ  # noqa: E402
from tools.build_fallen_bluff_loot import AGI, AP, CP, CS, DE, DO, HA, HP, HYB, I, INT, LINES, MP, P, PA, SP, SPI, T, _make  # noqa: E402
from curve_pass import fix_armour  # noqa: E402
from tools.reward_icons import own_icon  # noqa: E402
from tools.build_underforge_loot import dot, hot, pct, proc  # noqa: E402

ILVL, GOLD = 76, 10000
SETS_FILE = ROOT / "data/items/small_sets.json"
N = None
#: jewellery any fighter, any caster and any healer can wear: the power leads and nothing in it is one class's
LINES.update({
    "any_ap": (AGI, {T: 2}, {AP: 4, CP: 1}), "any_aphaste": (AGI, {T: 2}, {AP: 4, HA: 1}), "any_apcrit": (AGI, {T: 1}, {AP: 3, CP: 2}),
    "any_tank": (HYB, {T: 4}, {DE: 1, DO: 1}), "any_tank2": (HYB, {T: 4}, {DE: 1, PA: 1}),
    "any_sp": (INT, {I: 2, T: 1}, {SP: 3}), "any_spcrit": (INT, {I: 2, T: 1}, {SP: 2, CS: 1}), "any_sphaste": (INT, {I: 2, T: 1}, {SP: 2, HA: 1}),
    "any_heal": (SPI, {I: 1, P: 1}, {HP: 3}), "any_healmp": (SPI, {I: 2, P: 2}, {HP: 8, MP: 1}), "any_healhaste": (SPI, {I: 1, P: 1}, {HP: 2, HA: 1}),
})

#: faction -> [(id, set, price in gold, (name, slot, made of or kind of weapon, stat line, flavour, proc))]
NEW = {
    "deepcallers": [
        ("dcx_long_line", "dc_long_line", 260, ("Nenek's Long Line", "neck", "accessory", "any_ap",
            "Forty metres of braided cord, wound small. She's let it out for every diver she ever taught, and she's pulled every one of them back.", N)),
        ("dcx_boatmans_knot", "dc_long_line", 260, ("Boatman's Knot", "ring", "accessory", "any_aphaste",
            "A ring tied out of tarred rope. Rizzle says it only comes undone when you're home.", N)),
        ("dcx_storm_cloak", "dc_long_line", 270, ("Leeward Star Storm-Cloak", "back", "cloth", "any_apcrit",
            "Cut from the ship's last good sail. It cracks like one, too.", N)),
        ("dcx_wall_bell_ring", "dc_bell_watch", 260, ("Ring of the Wall-Bell", "ring", "accessory", "any_tank",
            "A sliver of the bell that hangs off the Reef Wall. It hums when something big swims past.", N)),
        ("dcx_bellkeepers_chain", "dc_bell_watch", 260, ("Bellkeeper's Chain", "neck", "accessory", "any_tank2",
            "Totes tested it by hanging Noz off it. It held, and Noz isn't speaking to him.", N)),
        ("dcx_leeward_hatch", N, 330, ("Hatch of the Leeward Star", "off_hand", "shield", "t_block",
            "The forward hatch, handle and all. There are eleven names scratched on the inside, and all eleven of them got out.", N)),
        ("dcx_leeward_anchor", N, 350, ("The Leeward Star's Anchor", "main_hand", "mace_2h", "s_big",
            "It stopped a ship once. You only have to swing it.", N)),
        ("dcx_harpoon_gun", N, 330, ("Harpoon Gun, Hardly Used", "ranged", "gun", "a_pen",
            "Grindla swears it's had one careful owner. She won't say what happened to him.", N)),
        ("dcx_spare_breath", N, 340, ("A Spare Breath", "trinket", "accessory", "w_mp5",
            "A pearl with one lungful in it. Every diver carries a spare, and the good ones always give it away.",
            proc("on_heal_cast", 14, 5, "Your heals have a 14% chance to give the ally a Spare Breath: it absorbs 9% of their maximum health for 3 "
                 "turns. Can't happen again for 5 turns.",
                 apply_effect={"effect_id": "dcx_breath", "name": "Spare Breath", "effect_type": "buff", "duration": 3, "stat_mods": {},
                               "absorb_pct_max_health": 0.09, "on_target": False, "on_healed": True}))),
    ],
    "oaren": [
        ("oax_word_for_morning", "oa_first_words", 260, ("The Word for Morning", "neck", "accessory", "any_sp",
            "It's a colour. You've seen it hundreds of times, and you never knew it was a word.", N)),
        ("oax_word_for_home", "oa_first_words", 260, ("The Word for Home", "ring", "accessory", "any_spcrit",
            "The same carving that's under the Brine Court's eel. They'd like it back one day, and they're not in a hurry.", N)),
        ("oax_word_for_welcome", "oa_first_words", 270, ("The Word for Welcome", "back", "cloth", "any_sphaste",
            "Sea silk with one line of light down the middle. The Oaren glow gold when they see you in it.", N)),
        ("oax_lightwell_drop", "oa_slow_tide", 260, ("Lightwell Drop", "neck", "accessory", "any_heal",
            "One drop out of the Lightwell. It hasn't fallen yet.", N)),
        ("oax_long_breath", "oa_slow_tide", 260, ("Ring of the Long Breath", "ring", "accessory", "any_healmp",
            "The Oaren breathe four times an hour. Wear it for a while and you'll stop hurrying as well.", N)),
        ("oax_guest_mat_shawl", "oa_slow_tide", 270, ("Shawl of the Guest Mat", "back", "cloth", "any_healhaste",
            "They wrap it round anybody who comes down frightened. It was round you once.", N)),
        ("oax_kept_light", N, 350, ("Staff of the Kept Light", "main_hand", "staff", "w_big",
            "The light in it was somebody. They asked to be kept, and they still like the company.", N)),
        ("oax_trench_watch_hide", N, 330, ("Hide of the Trench Watch", "chest", "leather", "bear_def",
            "Ray skin, grown and not cut. The ray's fine. It visits.", N)),
        ("oax_little_light", N, 340, ("Little Light", "trinket", "accessory", "c_crit",
            "It followed you out of the Lantern Grove and it won't go back. The Oaren think that's very funny.",
            dot("on_damage_cast", 16, 4, "oax_followed", "Followed", 4, "arcane", 2.0,
                "Your damaging spells have a 16% chance to send the Little Light after the enemy for 4 turns of Arcane damage. Can't happen again for "
                "4 turns."))),
    ],
    # the Caverns of Time (23 Dec 2026): everything here belonged to a hunter out of some year or other
    "the_long_hunt": [
        ("lhx_wrong_year_choker", "lh_late_camp", 260, ("Choker From the Wrong Year", "neck", "accessory", "any_apcrit",
            "Rekka traded it for a spoon. She says that everybody'll be wearing them.", N)),
        ("lhx_ring_of_the_bent_nail", "lh_late_camp", 260, ("Ring of the Bent Nail", "ring", "accessory", "any_ap",
            "It came off the last door in Orgrimmar. There wasn't any other metal to be had that winter.", N)),
        ("lhx_two_hundred_winters", "lh_late_camp", 270, ("Cloak of Two Hundred Winters", "back", "cloth", "any_aphaste",
            "It's been mended so often that none of it's the cloak.", N)),
        ("lhx_supper_ring", "lh_silver_camp", 260, ("Ring of the Kept Place", "ring", "accessory", "any_healhaste",
            "Somebody at the captain's table put it on his empty plate, so that nobody'd take his seat.", N)),
        ("lhx_moon_cake_locket", "lh_silver_camp", 260, ("Lanternmaker's Locket", "neck", "accessory", "any_healmp",
            "There's a scrap of lamp silk in it, and it still lights up when you breathe on it.", N)),
        ("lhx_horned_door", N, 330, ("The Door That Wouldn't", "off_hand", "shield", "t_parry",
            "It's a real door. Something was on the other side of it for eleven days, and it isn't now.", N)),
        ("lhx_first_spear", N, 350, ("The Second Spear Ever Made", "main_hand", "polearm", "a_big",
            "Unn's kept the first one. She says that this one's better, because she'd had some practice.", N)),
        ("lhx_seven_centuries_hauberk", N, 340, ("Hauberk of Seven Centuries", "chest", "mail", "h_both",
            "Every row of links was made by a different smith, and not one of them ever met.", N)),
        ("lhx_dropped_hourglass", N, 340, ("An Hourglass, Dropped", "trinket", "accessory", "c_haste",
            "There's a crack in it, and the sand goes up the outside.",
            proc("on_damage_cast", 12, 6, "Your damaging spells have a 12% chance to crack the glass: 14% more haste for 3 turns. Can't happen again for 6 turns.",
                 apply_effect={"effect_id": "lhx_cracked_glass", "name": "Cracked Glass", "effect_type": "buff", "duration": 3, "stat_mods": {"haste": 140},
                               "on_target": False}))),
    ],
}
SETS = {
    "dc_long_line": {"name": "The Long Line", "pieces": {"neck": "Nenek's Long Line", "ring1": "Boatman's Knot", "back": "Leeward Star Storm-Cloak"},
                     "bonuses": {"2": {"stats": {AP: 48}},
                                 "3": {"proc": pct("on_crit", 16, 5, "dc_hauled_in", "Hauled In", 3, {"haste": 80, "damage_dealt_pct": 4},
                                                   "Your critical strikes have a 16% chance to haul you in: 8% more haste and 4% more damage for 3 turns. "
                                                   "Can't happen again for 5 turns.")}}},
    "dc_bell_watch": {"name": "The Bell Watch", "pieces": {"neck": "Bellkeeper's Chain", "ring1": "Ring of the Wall-Bell"},
                      "bonuses": {"2": {"stats": {T: 20},
                                        "proc": proc("on_damage_taken", 12, 6, "When you're struck you have a 12% chance to ring the bell: it absorbs 7% of "
                                                     "your maximum health for 3 turns. Can't happen again for 6 turns.",
                                                     apply_effect={"effect_id": "dc_bell_rung", "name": "The Bell Rung", "effect_type": "buff", "duration": 3,
                                                                   "stat_mods": {}, "absorb_pct_max_health": 0.07, "on_target": False})}}},
    "oa_first_words": {"name": "First Words", "pieces": {"neck": "The Word for Morning", "ring1": "The Word for Home", "back": "The Word for Welcome"},
                       "bonuses": {"2": {"stats": {SP: 38}},
                                   "3": {"proc": proc("on_damage_cast", 14, 4, "Your damaging spells have a 14% chance to be answered: a light strikes up to 2 "
                                                      "other enemies for 40% as much Arcane damage. Can't happen again for 4 turns.",
                                                      splash_damage={"pct": 0.4, "school": "arcane", "max_targets": 2})}}},
    "oa_slow_tide": {"name": "The Slow Tide", "pieces": {"neck": "Lightwell Drop", "ring1": "Ring of the Long Breath", "back": "Shawl of the Guest Mat"},
                     "bonuses": {"2": {"stats": {HP: 60}},
                                 "3": {"proc": hot("on_heal_cast", 18, 4, "oa_tide_in", "The Tide Coming In", 4, 1.8,
                                                   "Your heals have an 18% chance to bring the tide in, healing the ally again over 4 turns. Can't happen "
                                                   "again for 4 turns.")}}},
    "lh_late_camp": {"name": "The Late Camp", "pieces": {"neck": "Choker From the Wrong Year", "ring1": "Ring of the Bent Nail", "back": "Cloak of Two Hundred Winters"},
                     "bonuses": {"2": {"stats": {CP: 12}},
                                 "3": {"proc": dot("on_weapon_swing", 15, 4, "lh_borrowed_day", "Borrowed From Tomorrow", 4, "physical", 2.0,
                                                   "Your weapon strikes have a 15% chance to land again tomorrow: 4 turns of Physical damage. Can't happen "
                                                   "again for 4 turns.")}}},
    "lh_silver_camp": {"name": "The Silver Camp", "pieces": {"neck": "Lanternmaker's Locket", "ring1": "Ring of the Kept Place"},
                       "bonuses": {"2": {"stats": {HP: 40},
                                         "proc": pct("on_heal_cast", 14, 6, "lh_one_more_evening", "One More Evening", 3, {"haste": 100},
                                                     "Your heals have a 14% chance to give you one more evening: 10% more haste for 3 turns. Can't happen again "
                                                     "for 6 turns.")}}},
}
SEA = {"deepcallers": (0.55, 0.85), "oaren": (0.47, 0.7), "the_long_hunt": (0.08, 0.5)}          # the hue each faction's things lean to, and how far


def _paint(uid, d, faction):
    hue, pull = SEA[faction]
    start = {"dcx_spare_breath": "gear_inv_jewelry_talisman_02", "oax_little_light": "gear_inv_jewelry_talisman_08",
             "lhx_dropped_hourglass": "gear_inv_jewelry_talisman_05"}.get(uid)
    own_icon(d, uid, hue, 0.0 if uid == "oax_little_light" else pull, start=start)          # the little light stays gold


def _raise(d):
    """An old Exalted piece at the new level: the same thing, more of it."""
    from entities.item_budget import fit_to_curve
    k = ILVL / d["item_level"]
    ta, tw = GZ._templates()
    d["item_level"] = ILVL
    if d.get("weapon_type"):
        was, GZ.ILVL = GZ.ILVL, ILVL
        d.update(GZ._weapon(d["weapon_type"], tw))
        GZ.ILVL = was
    else:
        d["armor_value"] = int(d.get("armor_value", 0) * k)
    for g in ("primary_stats", "secondary_stats"):
        d[g] = {s: v * 20 for s, v in d[g].items()}
    fit_to_curve(d, target=1.0)
    for g in ("primary_stats", "secondary_stats"):
        d[g] = {s: int(round(v)) for s, v in d[g].items() if v}


def main():
    ta, tw = GZ._templates()
    fp, sp = ROOT / "data/items/faction_rewards.json", ROOT / "data/factions/factions.json"
    fr, fac = json.loads(fp.read_text(encoding="utf-8")), json.loads(sp.read_text(encoding="utf-8"))
    out = json.loads(SETS_FILE.read_text(encoding="utf-8")) if SETS_FILE.exists() else {
        "_doc": "Sets of two or three pieces anybody can wear. Each builder writes its own (tools/build_sea_exalted.py).", "sets": {}}
    out["sets"].update(SETS)
    n = 0
    for fid, rows in NEW.items():
        for stock in fac["factions"][fid]["rewards"]["vendor_stock"].values():
            for e in stock["exalted"]:
                uid = e[len("unique:"):] if e.startswith("unique:") else None
                if uid in fr["items"] and fr["items"][uid]["item_level"] < ILVL and fr["items"][uid]["rarity"] == "epic":
                    _raise(fr["items"][uid])
            old = [e for e in stock["exalted"] if not (e.startswith("unique:") and e.split(":")[1] in {r[0] for r in rows})]
            k = sum(1 for e in old if e.startswith("unique:"))
            stock["exalted"] = old[:k] + [f"unique:{r[0]}" for r in rows] + old[k:]
        for uid, sid, gold, row in rows:
            d = _make(row, ta, tw, ILVL)
            fix_armour(d)
            d.update({"price": gold * GOLD, "sell_price": gold * GOLD // 8, "faction": fid})
            if sid:
                d["set_id"] = sid
            _paint(uid, d, fid)
            fr["items"][uid] = d
            n += 1
    for path, data in ((fp, fr), (sp, fac), (SETS_FILE, out)):
        path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"the sea's Exalted shelves: {n} new epics at {ILVL}, {len(SETS)} small sets")


if __name__ == "__main__":
    main()
