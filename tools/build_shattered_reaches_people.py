#!/usr/bin/env python3
"""The Shattered Reaches' people (docs/shattered_reaches_brief.md): the rescue crews out on the islands, and Anchorhold,
the refugee camp round Fort Tamsin: the warden, the Quiet Lens's surveyor, Lowmere's elder, the one soldier who stayed,
the medic, the salvage-master, the services, and the route's first flight point. Idempotent; positions come from the
maps' NPC_POSITIONS (a person in one and not the other stops it).

    PYTHONPATH=. python3 tools/build_shattered_reaches_people.py

THE CAMP (Kyle, 28 Nov 2026: "Rescue crews"). Warden Odile Vance runs it from the keep with crews half Aetherian and
half Earthborn volunteers. The garrison was called back to the capital and left the frontier to fend for itself, all
but Sergeant Fenwick. The Quiet Lens has a surveyor here reading the anchors, and he's the first to say out loud that
something is chewing them.

LOOKS are the White Expanse's rule (tools/build_white_expanse_people.py): an Aetherian man's index is 4 + his place on
AE-M, a woman's her place on AE-W less one; the Earthborn wear the Earth townsfolk looks.

RECRUITS. Hugo Lindqvist (Guardian, 8) in his lean-to against the fort's west wall, and Matthias Kruger (Necromancer, 10)
in the watchtower on the Boneshelf (RECRUIT_SPOTS on the maps); placed by tools/build_sheet8_recruits.py.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from world.zone_keys import zone_key  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from tools import handbuilt_caelora_shattered_reaches as SR  # noqa: E402
from tools import handbuilt_caelora_anchorhold as AH  # noqa: E402

M, F = "male", "female"

FOOD = ["bread_and_cheese", "roasted_meat", "meal_trailbread", "drink_waterskin", "cook_flour", "cook_honey",
        "cook_spice", "cook_fruit", "cook_water"]
GOODS = ["healing_potion_minor", "mana_potion_minor", "vial_empty", "parchment", "small_burlap_sack",
         "worn_leather_satchel", "kit_field_repair"]

#: npc_id -> (zone module, name, race, gender, variant, facing, greeting, extra fields)
AMBIENT = {
    # the Horde envoy (Kyle, 29 Nov 2026: "a sprinkle" of other races)
    "ah_envoy": (AH, "Envoy Zen'tari", "troll", M, 8, "down",
        "The Darkspear sent me up from the Echo Isles to see who the Horde's new friends are, mon. So far they're cold, stubborn and good with tools, and I like them already.", {}),
    # ---- out on the Reaches
    "sr_rescue_post": (SR, "Rescuer Brann Holloway", "aetherian", M, 13, "down",
                       "You came over the Southspan? Then you've seen what's left of it. Mind the second span, half of "
                       "it went into the cloud last month and took the railings with it.", {}),
    "sr_spotter": (SR, "Femi Adeyemi", "human", M, 4, "left",
                   "I spot for the rescue post. When an island starts to go, the birds leave it first, so I watch the "
                   "birds. It's a strange job for a man who used to drive a bus in Lagos.", {}),
    "sr_quarter_crew": (SR, "Salvage-Chief Petra Lunn", "aetherian", F, 10, "down",
                        "Lowmere was my home before it was a ruin. My crew takes out what the families want kept, and "
                        "the looters take everything else, and we keep running into each other.", {}),
    "sr_pylon_wright": (SR, "Pylon-Wright Eamon Sall", "aetherian", M, 9, "down",
                        "These pylons have fed the anchors for longer than the Reach has had a name. Half of them are "
                        "cracked now, and the constructs that tend them have started tending them wrong.", {}),
    "sr_stormwatch": (SR, "Stormwatcher Inez Harrow", "aetherian", F, 16, "right",
                      "The storms used to come in from the east once a season. Now they come every week, and they come "
                      "from below. Stand back from the rods, they're about to take another strike.", {}),
    "sr_tether_keeper": (SR, "Anchor-Keeper Rhoswen Dale", "aetherian", F, 13, "down",
                         "That's Veyl, down there on the chains. Four hundred people lived on it a month ago. The "
                         "anchor's still holding it, just about, and so am I.", {}),
    # ---- Anchorhold: the camp
    "ah_gate_crew": (AH, "Crewman Tobin Ashgrove", "aetherian", M, 7, "down",
                     "Welcome to Anchorhold. The warden's in what's left of the fort, the rescue post's to your left "
                     "and the hall's to your right. Everybody here lost something, so mind how you ask.", {}),
    "ah_odile": (AH, "Warden Odile Vance", "aetherian", F, 2, "down",
                 "I'm the warden of this camp because somebody had to be. Every week another island comes loose and "
                 "another few hundred people come up that ramp, and I need every pair of hands I can find.", {}),
    "ah_lysander": (AH, "Surveyor Lysander Crane", "aetherian", M, 5, "left",
                    "The House of the Quiet Lens sent me to read the anchors. I've read them, and I don't like what "
                    "they say. Anchors don't wear down like this. Something's been at them.", {}),
    "ah_mabryn": (AH, "Elder Mabryn Hollis", "aetherian", F, 21, "down",
                  "I speak for what's left of Lowmere, which is about a third of the people who lived there. We've got "
                  "a roof now, and that's more than we had in the spring.", {}),
    "ah_fenwick": (AH, "Sergeant Ivo Fenwick", "aetherian", M, 7, "right",
                   "The garrison was called back to the capital in a single night. I stayed, because somebody has to "
                   "teach these people which end of a spear to hold. Stand up straight and pay attention.", {}),
    "ah_corra": (AH, "Medic Corra Moss", "human", F, 12, "down",
                 "I was a paramedic in Leeds, and up here I'm the closest thing this camp has to a hospital. Sit on "
                 "the crate if you're bleeding and the bench if you're not. I'll get to you.", {}),
    "ah_dex": (AH, "Salvage-Master Dex Rourke", "human", M, 9, "down",
               "I ran a scrapyard in Dublin, so somebody decided I should run this one. Everything that comes back off "
               "the fallen islands comes through me. Half of it's junk, and the other half's somebody's.", {}),
    # ---- Anchorhold: the services
    "ct_anchorhold": (AH, "Trainer Maren Stoutwell", "aetherian", F, 2, "down",
                      "I trained the garrison's recruits in this yard before the garrison left. Now I train whoever "
                      "walks in, cadet or Earthborn or farmer. Tell me your discipline and we'll begin.",
                      {"trains_class": "*"}),
    "ah_innkeeper": (AH, "Hallkeeper Brannagh Vole", "aetherian", F, 10, "down",
                     "The Lamplit Hall was the garrison's mess, and now it's the camp's inn, its kitchen and its "
                     "argument. There's a bed if you want one, and I'll mark you as one of mine.", {}),
    "mailbox_ah_innkeeper": (AH, "Mailbox", "aetherian", M, 0, "down",
                             "The Lamplit Hall's mailbox. The crews pin the names of the missing above it, and the "
                             "letters go underneath, in case the two ever meet.",
                             {"is_mailbox": True, "prop": "assets/tiles/market/props/mailbox_orc_b.png"}),
    "ah_banker": (AH, "MerchantTusk", "troll", M, 3, "down",
                  "Dere is only one bank, mon, and dere is only one me, even on a rock dat is fallin' to bits. Hand me "
                  "ya things before de floor goes.", {"is_banker": True, "sprite_scale": 2.0, "art_of": "org_banker"}),
    "pt_anchor_forge": (AH, "Smith Garrow Pell", "aetherian", M, 10, "down",
                        "Copper and rough iron out of the broken islands, and plenty of both now the rock's split open. Bring "
                        "me ore and I'll teach you the hammer, or the pick if you'd rather.",
                        {"trains_profession": ["blacksmithing", "mining"]}),
    "pt_anchor_herbs": (AH, "Herbwife Tamsa Reed", "aetherian", F, 15, "down",
                        "Mageroyal grows in the cracks out there, and dewgrass round the fallen houses. Learn to find "
                        "them, and I'll teach you to brew something worth drinking.",
                        {"trains_profession": ["herbalism", "alchemy"]}),
    "pt_anchor_cloth": (AH, "Sailmaker Odo Fenn", "aetherian", M, 7, "down",
                        "I stitched skiff sails before there was nothing left to sail to. Now I stitch tents, and "
                        "jerkins, and anything the crews tear. Sit down and I'll show you how.",
                        {"trains_profession": ["tailoring", "leatherworking", "skinning"]}),
    "pt_anchor_hearth": (AH, "Cook Bettany Rush", "aetherian", F, 13, "right",
                         "Four hundred mouths a night and one kitchen. There's fish in the rain pools, if you know how "
                         "to look, and I'll teach you to cook what you catch.",
                         {"trains_profession": ["cooking", "fishing"]}),
    "ah_skiffmaster": (AH, "Skiffmaster Corvo Lane", "aetherian", M, 7, "left",
                       "The skiffs fly from here back to Lumen Reach and on south as far as it's safe. The sky's full of "
                       "storms now, so hold on and don't look down, it doesn't help.", {}),
}

#: vendor_id -> (zone module, name, race, gender, variant, facing, gear level, sells gear, stock, greeting)
VENDORS = {
    "ah_provisioner": (AH, "Provisioner Haldis Crow", "aetherian", F, 17, "down", 8, False, FOOD,
                       "Rations for the camp come first, and what's over I sell. It's plain and it's filling, and that's "
                       "the most anyone can promise out here."),
    "ah_trader": (AH, "Trader Ned Maddox", "human", M, 6, "down", 9, True, GOODS,
                  "Bags, bandages and boots, and whatever the crews drag back that isn't somebody's. I'll buy what you "
                  "find out there, if it's clean and nobody's looking for it."),
}

SERVICES = {"ah_innkeeper": ["inn"], "ah_skiffmaster": ["flight"]}
FLIGHT_NODE = ("anchorhold", {"name": "Anchorhold", "zone": "Anchorhold", "master": "ah_skiffmaster",
                              "pos": [-26, 110], "continent": "eastern_kingdoms"})

#: the quest people, for the quest builder
GIVERS = ["sr_rescue_post", "sr_quarter_crew", "sr_pylon_wright", "sr_stormwatch", "sr_tether_keeper", "ah_odile",
          "ah_lysander", "ah_mabryn", "ah_fenwick", "ah_corra", "ah_dex"]


def _check():
    for mod in (SR, AH):
        mine = {k for k, v in AMBIENT.items() if v[0] is mod} | {k for k, v in VENDORS.items() if v[0] is mod}
        if mine != set(mod.NPC_POSITIONS):
            raise SystemExit(f"{mod.NAME}: roster and layout disagree: {sorted(mine ^ set(mod.NPC_POSITIONS))}")
    from tools.build_tempest_quests import voice_problems
    texts = [(k, v[6]) for k, v in AMBIENT.items() if k != "ah_banker"] + [(k, v[9]) for k, v in VENDORS.items()]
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
    td["flight_nodes"][FLIGHT_NODE[0]] = dict(FLIGHT_NODE[1])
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
    print(f"Shattered Reaches: {made} created, {moved} moved ({len(AMBIENT) + len(VENDORS)} people)")


if __name__ == "__main__":
    main()
