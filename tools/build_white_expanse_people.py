#!/usr/bin/env python3
"""The White Expanse's people (claude/white_expanse_brief.md): the scholar and the cadet who find you on the Finding
Terraces, the farmer and the mason out on the main island, the Southspan's bridgewarden, and Lumen Reach: both scholar
houses, the cadets' drillmaster, the artificer, the services. Idempotent; positions come from the maps' NPC_POSITIONS
(a person in one and not the other stops it).

    PYTHONPATH=. python3 tools/build_white_expanse_people.py

THE TWO HOUSES (Kyle, 28 Nov 2026). The House of Open Hands respects the ground and teaches the Earthborn, and wants
them free. The House of the Quiet Lens studies them, politely and clinically, and it's hiding that the wellstone is
failing. Both share Lumen Reach, and quests come from both.

LOOKS. Aetherians wear the AE-M and AE-W sheets (world/race_registry.py): a man's index is 4 + his place on AE-M
(scholar 1, archivist 2, guard 3, engineer 5, crystalsmith 6, merchant 7, healer 9, innkeeper 11, cook 14, gardener 16,
magister 17, sun-temple keeper 22, apprentice 23), a woman's is her place on AE-W less one. The Earthborn wear the
Earth townsfolk looks.

RECRUITS. Pedro Alves (Witch Doctor, 3) keeps his dispensary in Lumen Reach and Marcelo Ibanez (Barbarian, 5) has his
tent below the Fallen Arches (claude/recruit_profile_*.md). They're placed when Sheet 8's art lands; their spots are
held on the maps (RECRUIT_SPOTS).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from world.zone_keys import zone_key  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from tools import handbuilt_caelora_white_expanse as WE  # noqa: E402
from tools import handbuilt_caelora_lumen_reach as LR  # noqa: E402

M, F = "male", "female"

FOOD = ["bread_and_cheese", "roasted_meat", "meal_trailbread", "drink_waterskin", "cook_flour", "cook_honey",
        "cook_spice", "cook_fruit", "cook_water"]
#: a starting area's shop (gear level 4) sells what a new character can eat: trailbread and barley beer want level 10
STARTER_FOOD = [f for f in FOOD if f not in ("meal_trailbread", "drink_barley_beer")]
GOODS = ["healing_potion_minor", "mana_potion_minor", "vial_empty", "parchment", "small_burlap_sack",
         "worn_leather_satchel", "kit_field_repair"]

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # the Horde envoy (Kyle, 29 Nov 2026: "a sprinkle" of other races)
    "lr_envoy": (LR, "Envoy Rokhar Steelbrow", "orc", M, 6, "down",
        "Orgrimmar sent me up here when the houses joined the Horde, to shake hands and learn names. I've shaken a lot of hands. The names are taking longer.", {}),
    # ---- the Finding Terraces
    "we_anselm": (WE, "Scholar Anselm Brightwater", "aetherian", M, 5, "down",
                  "Easy now, you're safe. You're on the White Expanse, at the north edge of Caelora, and you're not the "
                  "first to wake up on these stones. I'm with the House of Open Hands. We'll get you somewhere warm.", {}),
    "we_joryn": (WE, "Cadet Joryn Ash", "aetherian", M, 27, "left",
                 "Scholar Anselm finds them and I carry the bags. You're my fourth this season, and you're the first "
                 "one who didn't try to hit me when you woke up.", {}),
    # ---- the Brightfurrow
    "we_bede": (WE, "Farmer Bede Hollin", "aetherian", M, 20, "down",
                "My family's worked these rows since before the Reach had a wall. The stream's never run this low, not "
                "in my grandmother's time and not in hers.", {}),
    "we_farmhand": (WE, "Tobias Lindqvist", "human", M, 7, "right",
                    "I sold tractors in Uppsala for eleven years and never once drove one. Now I dig potatoes for an "
                    "Aetherian who thinks a spade is cutting-edge, and I'm happier than I've been in ages.", {}),
    # ---- the Fallen Arches
    "we_corin": (WE, "Mason Corin Dask", "aetherian", M, 10, "down",
                 "Every stone that falls gets a number before it gets moved. The Quiet Lens wants it catalogued, and "
                 "I want it done before another one comes down on somebody.", {}),
    # ---- the Southspan
    "we_bridgewarden": (WE, "Bridgewarden Aldous Penn", "aetherian", M, 7, "down",
                        "The Southspan's stood for nine hundred years, and there's a crack up the gatehouse I've been "
                        "watching for three. Nobody crosses south without the houses' word.", {}),
    # ---- Lumen Reach: the houses
    "lr_teodora": (LR, "Elder Teodora Fallowe", "aetherian", F, 7, "down",
                   "Welcome to Lumen Reach. The House of Open Hands takes in everyone the terraces give us, and we "
                   "teach them, and we let them go when they're ready. That last part is the one we argue about.", {}),
    "lr_calla": (LR, "Tutor Calla Wren", "aetherian", F, 0, "down",
                 "I teach the Earthborn to read our script and they teach me words I'm not allowed to write down. It "
                 "seems a fair trade to me, whatever the Lens says about it.", {}),
    "lr_severin": (LR, "Lens-Keeper Severin Hale", "aetherian", M, 21, "down",
                   "The House of the Quiet Lens keeps the Reach's records, its wellstone and its peace. If you have a "
                   "question, ask it once and clearly, and I'll see that it's answered.", {}),
    "lr_pell": (LR, "Observer Pell Varo", "aetherian", M, 6, "left",
                "Please don't mind me writing while you talk. Your hands shook when you came in and they've stopped "
                "now, and that's worth a line in the book.", {}),
    "lr_ilsabet": (LR, "Measurer Ilsabet Coe", "aetherian", F, 12, "down",
                   "I measure the wellstone every morning for the Lens. The numbers go in a ledger, and the ledger goes "
                   "to the Lens-Keeper, and I'm not supposed to talk about either of them.", {}),
    # ---- Lumen Reach: the cadets, the artificer
    "lr_hesper": (LR, "Drillmaster Hesper Kade", "aetherian", F, 2, "right",
                  "Aetherian cadets and Earthborn train in the same yard here, and they all drop their guard the same "
                  "way. Stand up straight and keep your feet under you.", {}),
    "lr_wenna": (LR, "Artificer Wenna Quill", "aetherian", F, 4, "down",
                 "I've kept the Reach's old constructs ticking for forty years, and I know every one of them by the "
                 "sound it makes. Lately they've started making sounds I don't recognise.", {}),
    "lr_gate_cadet": (LR, "Cadet Nell Ardent", "aetherian", F, 22, "down",
                      "Welcome to Lumen Reach. The houses are either side of the green, the inn's up the north road, "
                      "and the market's down to the right. Mind the Lens's instruments, they bite.", {}),
    # ---- Lumen Reach: the services
    "ct_lumen_reach": (LR, "Trainer Orren Valecrest", "aetherian", M, 26, "down",
                       "Every discipline the houses know, I've taught in this yard, to cadets and Earthborn alike. Tell "
                       "me which one is yours, and we'll begin.", {"trains_class": "*"}),
    "lr_innkeeper": (LR, "Innkeeper Mirabel Thorne", "aetherian", F, 10, "down",
                     "The Lantern Inn keeps a bed for anyone the terraces give us, and the lamp in the window never goes "
                     "out. Sleep here and I'll mark you as one of mine, so you'll wake up in the Reach.", {}),
    "mailbox_lr_innkeeper": (LR, "Mailbox", "aetherian", M, 0, "down",
                             "The Lantern Inn's mailbox. Mirabel sorts the letters each morning, and the Earthborn's go "
                             "in the box by the fire, in case anyone ever writes back.",
                             {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "lr_banker": (LR, "MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me, even up here on de sky folk's rocks. Do not ask "
                  "how dat works. Hand me ya things.", {"is_banker": True, "sprite_scale": 2.0, "art_of": "org_banker"}),
    "pt_lumen_forge": (LR, "Crystalsmith Jory Ambrel", "aetherian", F, 5, "down",
                       "Copper and weakstone come up in the island rock everywhere out there. Bring me ore and I'll "
                       "teach you the hammer, or the pick if you'd rather start at the beginning.",
                       {"trains_profession": ["blacksmithing", "mining"]}),
    "pt_lumen_herbs": (LR, "Botanist Linnea Fallowe", "aetherian", F, 15, "down",
                       "Peacebloom on the terraces, silverleaf by the stream, earthroot wherever the farmers have turned "
                       "the ground. Learn the herbs first, then the glass.",
                       {"trains_profession": ["herbalism", "alchemy"]}),
    "pt_lumen_cloth": (LR, "Weaver Saffi Corwen", "aetherian", F, 9, "down",
                       "Blue, ivory and gold, and the Earthborn always ask for something warmer. Sit down and I'll show "
                       "you the needle, and the skinning knife if you're not squeamish.",
                       {"trains_profession": ["tailoring", "leatherworking", "skinning"]}),
    "pt_lumen_hearth": (LR, "Cook Hollis Brand", "aetherian", F, 13, "right",
                        "Half the Reach eats from my kitchen and the other half pretends it doesn't. Fish the stream, "
                        "and I'll teach you what to do with what you catch.",
                        {"trains_profession": ["cooking", "fishing"]}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "lr_provisioner": (LR, "Provisioner Ansel Coombe", "aetherian", M, 18, "down", 4, False, STARTER_FOOD,
                       "Bread from the Brightfurrow's wheat, honey from its hives, and cheese from somewhere the Lens "
                       "won't tell me. Eat something, you look like you need it."),
    "lr_trader": (LR, "Trader Ottilie Marsh", "aetherian", F, 6, "down", 5, True, GOODS,
                  "Bags, bandages and a decent pair of boots, which is what every Earthborn needs first. I'll buy what "
                  "you find out on the islands, if it's clean."),
}

SERVICES = {"lr_innkeeper": ["inn"]}

#: the Lumen Reach and White Expanse quest people, for the quest builder
GIVERS = ["we_anselm", "we_joryn", "we_bede", "we_corin", "we_bridgewarden", "lr_teodora", "lr_calla", "lr_severin",
          "lr_pell", "lr_ilsabet", "lr_hesper", "lr_wenna"]


def _check():
    for mod in (WE, LR):
        mine = {k for k, v in AMBIENT.items() if v[0] is mod} | {k for k, v in VENDORS.items() if v[0] is mod}
        if mine != set(mod.NPC_POSITIONS):
            raise SystemExit(f"{mod.NAME}: roster and layout disagree: {sorted(mine ^ set(mod.NPC_POSITIONS))}")
    from tools.build_tempest_quests import voice_problems
    texts = [(k, v[6]) for k, v in AMBIENT.items()] + [(k, v[9]) for k, v in VENDORS.items()]
    bad = [f"{k}: {p}" for k, t in texts for p in voice_problems(t)]
    bad += [f"{k}: not ASCII" for k, t in texts if not t.isascii()]
    if bad:
        raise SystemExit("FAILED, fix the words:\n  " + "\n  ".join(bad))


def main():
    _check()
    vp, ap = ROOT / "data/npcs/vendors.json", ROOT / "data/npcs/ambient_npcs.json"
    vd, ad = json.loads(vp.read_text(encoding="utf-8")), json.loads(ap.read_text(encoding="utf-8"))
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for vid, (mod, name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        x, y = mod.NPC_POSITIONS[vid]
        z = zone_key(mod.NAME)
        rec = dict(vendor_id=vid, name=name, zone=z, x=x, y=y, tile_sprite="npc", buys_from_player=True,
                   faction="neutral", gear_level=gl, sells_gear=gear, race=race, gender=gender,
                   appearance_variant=var, facing=facing, greeting=greet)
        if vid in vby:
            moved += bool(safe_update(vby[vid], rec))
            vby[vid].update(zone=z, x=x, y=y, greeting=greet, appearance_variant=var)
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    for nid, (mod, name, race, gender, var, facing, greet, extra) in AMBIENT.items():
        x, y = mod.NPC_POSITIONS[nid]
        z = zone_key(mod.NAME)
        rec = dict(npc_id=nid, name=name, zone=z, x=x, y=y, greeting=greet, gender=gender, race=race,
                   appearance_variant=var, facing=facing, **extra)
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            aby[nid].update(zone=z, x=x, y=y, greeting=greet, appearance_variant=var)
        else:
            ad["npcs"].append(rec)
            made += 1
    vp.write_text(json.dumps(vd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    ap.write_text(json.dumps(ad, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    tp = ROOT / "data/travel/travel_data.json"
    td = json.loads(tp.read_text(encoding="utf-8"))
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    tp.write_text(json.dumps(td, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    trp = ROOT / "data/training/trainers.json"
    tr = json.loads(trp.read_text(encoding="utf-8"))
    for nid, v in AMBIENT.items():
        extra = v[7]
        if "trains_class" in extra:
            tr["class_trainers"][nid] = extra["trains_class"]
        if "trains_profession" in extra:
            tr["profession_trainers"][nid] = list(extra["trains_profession"])
    trp.write_text(json.dumps(tr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"White Expanse: {made} created, {moved} moved ({len(AMBIENT) + len(VENDORS)} people)")


if __name__ == "__main__":
    main()
