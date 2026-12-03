#!/usr/bin/env python3
"""Mulgore's people for Act 1: Eclipsed Taurajo's war council, the five allies, the gate sergeant and the camp's
services, and Sasha's post on the Quillboar Ground. Idempotent.

    PYTHONPATH=. python3 tools/build_mulgore_people.py

docs/mulgore_brief.md and docs/mulgore_act1_plan.md. Kyle, 30 Nov 2026:
  - the ten leaders are SECOND COPIES ("Thrall is STILL in org....but something like 'Thrall_2' will be in Eclipsed
    Taurajo"): each copy here is its own NPC drawing the original's own art (art_of), and they give quests;
  - the camp has every service: inn and hearth, bank and mail, repair and supplies, trainers. No flight path in
    Mulgore;
  - Torvah Gloomwalker isn't here yet (Act 2).
The leaders never say Earth (they say "your planet"); the Earthborn say it freely.

Every person stands where their map's NPC_POSITIONS says; a person in one and not the other stops the script.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_eclipsed_taurajo as ET  # noqa: E402
from tools import handbuilt_mulgore_quillboar_ground as QG  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
MAPS = {"camp": ET, "ground": QG}

SERVICES = {"et_innkeeper": ["inn"]}
#: No class trainer (Kyle, 1 Dec 2026: "we dont need class trainer since people must be lvl 60"). The profession
#: trainers stand together round the herb hut, in the pairs the rest of the game uses.
CLASS_TRAINERS = ()
TRAINERS = {
    "pt_et_herbs": ["herbalism", "alchemy"],
    "pt_et_smith": ["mining", "blacksmithing", "jewelcrafting"],
    "pt_et_wood": ["woodcutting", "woodworking"],
    "pt_et_hide": ["skinning", "leatherworking", "tailoring"],
    "pt_et_engineer": ["engineering"],
    "pt_et_enchant": ["enchanting", "runecrafting"],
    "pt_et_cook": ["cooking", "fishing"],
}
#: people this script once made and has since taken out (removed from the data on every run)
REMOVED = ("ct_eclipsed",)

#: npc_id -> the original whose art the copy draws (assets/npcs/leaders/<id>/)
ART_OF = {
    "et_longtread": "taurajo_elder", "et_thrall": "org_thrall", "et_sylvanas": "uc_sylvanas",
    "et_aldren": "au_first_speaker", "et_velanthe": "tl_sunreach_magister", "et_halyna": "dw_halyna",
    "et_rory": "wpl_pf_flamekeeper", "et_ingrid": "mg_sandvik", "et_eligor": "epl_lh_commander",
    "et_aelyra": "es_arch_druid", "et_banker": "org_banker",
}

#: SOME OF THE CAMP CAME WITH IT (Kyle, 2 Dec 2026: "Ensure camp T and eclipsed T have same named vendors when
#: applicable - they are technically 'same'... dont do a perfect overlap though"). The innkeeper and the quartermaster
#: are Camp Taurajo's own, Innkeeper Mahkra and Hela Windhoof; everybody else here is their own person.
#: vendor_id -> (map, name, race, gender, variant, facing, gear_level, sells_gear, stock, greeting)
VENDORS = {
    "et_quartermaster": ("camp", "Hela Windhoof", "tauren", F, 9, "down", 60, True,
                         ["healing_potion_sovereign", "mana_potion_sovereign", "kit_field_repair", "whetstone",
                          "flux_strong", "high_table_feast", "meal_ember_glazed_ribs", "drink_starfall_wine",
                          "beast_lure_greater"],
                         "Every leader in this camp sends me a list, and I fill all of them. Potions, repairs and "
                         "food that keeps in the dark are on the shelf. If it isn't there, the line out west ate it."),
}

#: npc_id -> (map, name, race, gender, variant, facing, greeting)
AMBIENT = {
    # ---------------------------------------------------------------- the war council (copies of the leaders)
    "et_longtread": ("camp", "Elder Longtread", "tauren", M, 7, "down",
                     "Cairne's seat is up on that bluff, and so is whatever sits in it now. I've waited three years "
                     "to walk back up there. I can wait a little longer if it means we arrive."),
    "et_thrall": ("camp", "Thrall", "orc", M, 0, "down",
                  "Every leader in this camp brought a plan, and most of them are good ones. The trouble is that "
                  "they need different things from the same ground. Hear the council out before you choose a job."),
    "et_sylvanas": ("camp", "Lady Sylvanas Windrunner", "forsaken", F, 1, "down",
                    "The dead here get up again. My people know something about that, and this isn't it. I'd like to "
                    "learn the cause before anyone else does."),
    "et_aldren": ("camp", "First Speaker Aldren Sorvaine", "aetherian", M, 12, "down",
                  "The houses sent me down to prove the ground is worth an alliance. Ottavin is proving it for me, one "
                  "bolt at a time, and you'll find him beside his engine."),
    "et_velanthe": ("camp", "Grand Magister Velanthe Sunreach", "blood_elf", F, 4, "down",
                    "The chasm cuts this camp off from Bloodhoof, and the only way over is a door I haven't "
                    "finished. Help me finish it, and we stop walking the long way round."),
    "et_halyna": ("camp", "Chief Liquidator Halyna Bondar", "human", F, 4, "down",
                  "That chasm is a rupture, and I've stood next to one before. You measure it first, you contain it "
                  "second, and you never take a piece of it home. Sasha's out on the lip with the instruments."),
    "et_rory": ("camp", "Flamekeeper Rory Callahan", "human", M, 8, "down",
                "The Order kills what doesn't think, and Red Rocks is full of things that don't. I sent Danny out "
                "ahead of you. He's a good kid, so bring him back in one piece."),
    "et_ingrid": ("camp", "Dr. Ingrid Sandvik", "human", F, 5, "down",
                  "Nobody in this camp has slept properly since we arrived, and that includes me. The dreams are the "
                  "same in every tent. I studied sleep for twenty years, so I'm writing them down."),
    "et_eligor": ("camp", "Commander Eligor Dawnbringer", "human", M, 7, "down",
                  "The Dawn holds walls and burns the dead, and here we do both every night. Brother Bertrand keeps the "
                  "pyres, and he'll tell you what they need."),
    "et_aelyra": ("camp", "Arch Druid Aelyra Moonbough", "night_elf", F, 6, "down",
                  "I've spent three years fighting corruption in Felwood, and I know how it smells. This growth isn't "
                  "fel. Whatever is coming up out of this ground is something I've never met."),
    # ---------------------------------------------------------------- the five allies, and the gate
    "et_hakan": ("camp", "Brave-Captain Hakan Duskhorn", "tauren", M, 8, "down",
                 "My braves held the line at Taurajo for three years, and now we hold this one. The quillboar took our "
                 "war totem out past the gate. I want it back before the eclipse makes something else of it."),
    "et_ottavin": ("camp", "Engineer Ottavin Serrane", "aetherian", M, 6, "left",
                   "Mind the arm, it swings. This is the first siege engine an Aetherian has ever built for the ground, "
                   "and Hakan says it'll be the first one a tauren ever trusted. We'll see which of us is right."),
    "et_bertrand": ("camp", "Brother Bertrand Ashford", "human", M, 3, "down",
                    "I bless the pyres twice a night, and twice a night something on them tries to sit up. The Light "
                    "hasn't left this place. It's only very busy here."),
    "et_danny": ("camp", "Danny Whitlock", "human", M, 2, "down",
                 "Hey, you're the one Rory said was coming. I'm Danny, and I used to run a youth group outside Tulsa, "
                 "which was honestly harder than this some days. Don't tell Rory I said that."),
    "qg_sasha": ("ground", "Oleksandr Moroz", "human", M, 9, "left",
                 "Stay behind the sandbags while the needles settle. I'm Sasha, the crew chief, and I've been reading "
                 "this rip since we got here. My watch still keeps Kharkiv time, and it's the only clock out here I "
                 "trust."),
    "et_gate_sergeant": ("camp", "Sergeant Mato Ironhide", "tauren", M, 5, "right",
                         "You walked in from Taurajo, so you've seen the sky go dark already. That's the eclipse, and "
                         "it doesn't lift. Report to Elder Longtread at the roundhouse, and keep your weapon close "
                         "inside the wall."),
    # ---------------------------------------------------------------- the camp's services
    "et_innkeeper": ("camp", "Innkeeper Mahkra", "tauren", F, 5, "down",
                     "There's a fire and a bedroll, and that's the whole inn. Nobody sleeps well under the eclipse, "
                     "but you'll sleep. I'll bind your hearth here if you're staying."),
    "et_banker": ("camp", "MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me. Do not ask how dat works. Hand me ya things "
                  "and go be a hero."),
    "pt_et_herbs": ("camp", "Herbalist Kanti Bloodroot", "tauren", F, 11, "down",
                    "Herbs and alchemy. The plains out there grow things that weren't there before the eclipse, and a "
                    "few of them will save your life if you know which ones to boil."),
    "pt_et_smith": ("camp", "Smith Hosa Anvilhoof", "tauren", M, 4, "down",
                    "Mining, smithing and the setting of stones. I rebuilt this forge from what we carried out of "
                    "Taurajo, and it still rings true. Bring me ore and I'll show you what to make of it."),
    "pt_et_wood": ("camp", "Woodwright Takoda Ashbark", "tauren", M, 3, "down",
                   "Woodcutting and woodworking. Every stake in that wall came through my hands, and the trees out "
                   "there bleed when you cut them now. I'll teach you to cut them anyway."),
    "pt_et_hide": ("camp", "Hidewright Ayasha Greymane", "tauren", F, 7, "down",
                   "Skinning, leather and cloth. Half the camp is wearing something I stitched, and the other half "
                   "will be soon. What comes off the plains needs cleaning twice before it's fit to wear."),
    "pt_et_engineer": ("camp", "Grizzle Sparkwhistle", "goblin", M, 4, "down",
                       "I teach engineering. The Aetherians build siege engines and I build everything they forget, like "
                       "the bits that stop it shaking itself apart. Pull up a crate and I'll teach you."),
    "pt_et_enchant": ("camp", "Enchanter Lirael Dawnmere", "blood_elf", F, 5, "down",
                      "I teach enchanting and runecrafting. The Conclave lent me to the camp while the Grand "
                      "Magister builds her door. Magic behaves strangely under the eclipse, which makes this the most "
                      "interesting place I've worked."),
    "pt_et_cook": ("camp", "Cook Bear-Eats-Twice", "tauren", M, 9, "down",
                   "Cooking and fishing. Nothing out on the plains is safe to eat until I've had a go at it, and "
                   "even then I'd taste it first. The stream west of here still has fish in it, mostly."),
}
MAILBOX = ("mailbox_et_innkeeper", "camp", "Innkeeper Mahkra")


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


def save(p, d):
    (ROOT / p).write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def check():
    from tools.build_tempest_quests import voice_problems
    bad = []
    for key, mod in MAPS.items():
        mine = {k for k, v in list(VENDORS.items()) + list(AMBIENT.items()) if v[0] == key}
        if MAILBOX[1] == key:
            mine.add(MAILBOX[0])
        if mine != set(mod.NPC_POSITIONS):
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(mine ^ set(mod.NPC_POSITIONS))}")
    for k, v in list(VENDORS.items()) + list(AMBIENT.items()):
        if k != "et_banker":         # MerchantTusk speaks as he does everywhere
            bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    for k in ART_OF:
        if not (ROOT / "assets/npcs/leaders" / ART_OF[k]).is_dir():
            bad.append(f"{k}: no art at assets/npcs/leaders/{ART_OF[k]}")
    return bad


def main():
    bad = check()
    if bad:
        raise SystemExit("FAILED:\n  " + "\n  ".join(bad))
    vd, ad = load("data/npcs/vendors.json"), load("data/npcs/ambient_npcs.json")
    vby = {r["vendor_id"]: r for r in vd["vendors"]}
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = 0
    for vid, (key, name, race, gender, var, facing, gl, gear, stock, greet) in VENDORS.items():
        mod = MAPS[key]
        x, y = mod.NPC_POSITIONS[vid]
        rec = dict(vendor_id=vid, name=name, zone=zone_key(mod.NAME), x=x, y=y, tile_sprite="npc",
                   buys_from_player=True, faction="neutral", gear_level=gl, sells_gear=gear, race=race,
                   gender=gender, appearance_variant=var, facing=facing, greeting=greet)
        if vid in vby:
            safe_update(vby[vid], rec)
        else:
            rec["sells"] = list(stock)
            vd["vendors"].append(rec)
            made += 1
    for nid, (key, name, race, gender, var, facing, greet) in AMBIENT.items():
        mod = MAPS[key]
        x, y = mod.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender,
                   race=race, appearance_variant=var, facing=facing)
        if nid in ART_OF:
            rec["art_of"] = ART_OF[nid]
        if nid in CLASS_TRAINERS:
            rec["trains_class"] = "*"
        if nid == "et_banker":
            rec.update(is_banker=True, sprite_scale=2.0)
        if nid in aby:
            safe_update(aby[nid], rec)
        else:
            ad["npcs"].append(rec)
            made += 1
    box_id, key, keeper = MAILBOX
    x, y = MAPS[key].NPC_POSITIONS[box_id]
    box = dict(npc_id=box_id, name="Mailbox", zone=zone_key(MAPS[key].NAME), x=x, y=y,
               greeting=f"The camp's mailbox, under a tarp against the ash. {keeper} still sorts it, the same as "
                        "she did back at Taurajo.", facing="down", race="tauren", appearance_variant=0,
               is_mailbox=True, prop="assets/tiles/market/props/mailbox_tauren.png")
    if box_id in aby:
        safe_update(aby[box_id], box)
    else:
        ad["npcs"].append(box)
        made += 1
    ad["npcs"] = [r for r in ad["npcs"] if r.get("npc_id") not in REMOVED]
    save("data/npcs/vendors.json", vd)
    save("data/npcs/ambient_npcs.json", ad)

    td = load("data/travel/travel_data.json")
    for k, v in SERVICES.items():
        td["services"][k] = sorted(set(td["services"].get(k, [])) | set(v))
    save("data/travel/travel_data.json", td)
    tr = load("data/training/trainers.json")
    for ct in CLASS_TRAINERS:
        tr["class_trainers"].setdefault(ct, "*")
    for gone in REMOVED:
        tr["class_trainers"].pop(gone, None)
        tr["profession_trainers"].pop(gone, None)
    for k, v in TRAINERS.items():
        tr["profession_trainers"][k] = list(v)
    (ROOT / "data/training/trainers.json").write_text(json.dumps(tr, indent=2) + "\n", encoding="utf-8")
    print(f"Mulgore's people: {made} new, {len(AMBIENT) + len(VENDORS) + 1} in all")


if __name__ == "__main__":
    sys.exit(main())
