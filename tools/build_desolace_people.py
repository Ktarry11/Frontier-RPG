#!/usr/bin/env python3
"""The people out on Desolace's open maps (not Shadowprey Village's). Idempotent.

    PYTHONPATH=. python3 tools/build_desolace_people.py

Each stands where its map's NPC_POSITIONS says (tools/handbuilt_desolace_*.py); a person in one and not the other stops
the script. Most of the zone's quests come from Shadowprey (claude/desolace_brief.md). Desolace North's are the
Ghost Walkers' camp on the Burning Road, and a grunt on the Stonetalon gate. Desolace Middle's are the Unclaimed at
Freewater, centaur drawn as themselves from Kyle's DS3 figures (copied to assets/npcs/leaders/<id>/ here, the way the
Stonefallen's Kharad are).
"""
import json
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from tools import handbuilt_desolace_north as DN  # noqa: E402
from tools import handbuilt_desolace_middle as DM  # noqa: E402
from tools import handbuilt_desolace_south as DSo  # noqa: E402
from tools.npc_data_guard import safe_update  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
MAPS = (DN, DM, DSo)
#: npc_id -> (map module, name, race, gender, variant, facing, greeting)
PEOPLE = {
    # ---- Desolace North: Ghost Walker Post
    "dn_ghostwalker_elder": (DN, "Elder Mahkoh Stillwind", "tauren", M, 7, "down",
                             "We're Ghost Walkers. We walk the dead kodo home to the Graveyard, or we did before the "
                             "land moved under them. Sun Rock sent me to keep this road open, and the fortress on the "
                             "ridge has other ideas."),
    "dn_ghostwalker_scout": (DN, "Scout Hanoqa Swiftmane", "tauren", F, 4, "left",
                             "The fires on Thunder Axe went out when the Horde drove the Burning Blade off, years ago. "
                             "They came back the week the world changed. I count the summoners every night, and every "
                             "night there are more."),
    "dn_ghostwalker_healer": (DN, "Kehala Earthsong", "tauren", F, 9, "down",
                              "Sit down before you fall down. Most of the people who come in off this road have a "
                              "Kolkar arrow in them somewhere, and you look like you'd be next."),
    "dn_road_warden": (DN, "Grunt Dakrath", "orc", M, 2, "right",
                       "Stonetalon's back that way and Desolace is this way, and my orders are to keep it like that. "
                       "Stay on the road. The centaur don't, and they like it when you don't either."),
    # ---- Desolace Middle: Freewater, the Unclaimed's camp on the spring. Centaur who walked away from all four clans,
    # drawn as themselves (Kyle's DS3, copied to assets/npcs/leaders/<id>/ by _centaur_figures)
    "dm_unclaimed_elder": (DM, "Elder Varekh", "tauren", M, 0, "down",
                           "I was a Gelkis for sixty years and I'm nobody's now. Everyone who drinks at this spring left "
                           "a clan to get here. We don't ask which one, and you won't either."),
    "dm_unclaimed_scout": (DM, "Scout Tihra", "tauren", F, 0, "down",
                           "I rode for the Magram until the day they told me to burn a Gelkis camp with the foals "
                           "still in it. I watch the trail for both of them now. They'd each like my head back."),
    "dm_unclaimed_herbalist": (DM, "Oshana", "tauren", F, 0, "down",
                               "Those flowers out in the grey shouldn't be there. Nothing's bloomed in Desolace in my "
                               "lifetime, and now there's a whole field of gold. I pick what I can and I don't trust "
                               "any of it."),
    "dm_unclaimed_smith": (DM, "Brakhun", "tauren", M, 0, "down",
                           "The Maraudine taught me stone. I taught myself iron when I left, and I'm still bad at it. "
                           "Bring me anything with an edge and I'll see what I can do."),
    "dm_unclaimed_water_keeper": (DM, "Mother Ehrene", "tauren", F, 0, "down",
                                  "This spring is the only reason any of us are alive. The clans want it, the salt "
                                  "wants it, and I carry it to whoever's thirsty. That's the only law "
                                  "at Freewater."),
    "dm_unclaimed_guard": (DM, "Kadesh", "tauren", F, 0, "down",
                           "Keep your weapon down in camp and we'll get along. I've killed for a khan before. I'd "
                           "rather not start again on your account."),
    # ---- Desolace South: Badwater Camp, the Earthborn's aid camp on the coast
    "dsth_aid_keeper": (DSo, "Mender Asha'ki", "troll", F, 3, "down",
                        "Shadowprey sent me down here with a pack of bandages and told me to come back when they ran "
                        "out. They ran out the first week. Whoever crawls up out of that pit, we patch them, and we "
                        "don't ask which side of it they were on."),
    "dsth_geologist": (DSo, "Dr. Priyanka Bose", "human", F, 5, "down",
                       "I spent nine summers in Death Valley testing rover instruments, because it was the closest "
                       "thing to Mars we had. Now it's sitting in Desolace with a demon pit in the middle of it. "
                       "The salt out on those flats is growing a crystal I've never seen, and I can't stop measuring it."),
    "dsth_ghost_walker": (DSo, "Ohiyo Saltmane", "tauren", M, 6, "left",
                          "The herd walks the trail as far as the salt and then it stops, and some of them walk on "
                          "down here into the green light. I follow them as far as I dare. Something in that pit is "
                          "calling the dead."),
    "dsth_coven_scout": (DSo, "Scout Grashk", "orc", M, 3, "right",
                         "Orgrimmar wants a count of every demon in that pit, and the count keeps going up. I've "
                         "seen satyrs, hounds, a doomguard and something on fire that walks. Stay up here on the "
                         "rim unless you've got friends."),
}


def load(p):
    return json.loads((ROOT / p).read_text(encoding="utf-8"))


#: the Unclaimed's own figures (assets/creatures/dc_unclaimed_*.png, Kyle's DS3)
CENTAUR = {k: "dc_" + k[3:] for k in PEOPLE if k.startswith("dm_unclaimed_")}


def _centaur_figures():
    """Each of the Unclaimed stands as their DS3 figure. The figures face front, so it serves for down and up, and
    turns for left and right."""
    for nid, art in CENTAUR.items():
        im = Image.open(ROOT / "assets/creatures" / f"{art}.png").convert("RGBA")
        im = im.crop(im.getbbox())
        out = ROOT / "assets/npcs/leaders" / nid
        out.mkdir(parents=True, exist_ok=True)
        for side in ("down", "up", "left"):
            im.save(out / f"{side}.png")
        im.transpose(Image.FLIP_LEFT_RIGHT).save(out / "right.png")


def main():
    from tools.build_tempest_quests import voice_problems
    bad = []
    for mod in MAPS:
        want = set(mod.NPC_POSITIONS)
        have = {k for k, v in PEOPLE.items() if v[0] is mod}
        if want != have:
            bad.append(f"{mod.NAME}: roster and layout disagree: {sorted(want ^ have)}")
    for k, v in PEOPLE.items():
        bad += [f"{k}: {p}" for p in voice_problems(v[-1])]
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    ad = load("data/npcs/ambient_npcs.json")
    aby = {r["npc_id"]: r for r in ad["npcs"]}
    made = moved = 0
    for nid, (mod, name, race, gender, var, facing, greet) in PEOPLE.items():
        x, y = mod.NPC_POSITIONS[nid]
        rec = dict(npc_id=nid, name=name, zone=zone_key(mod.NAME), x=x, y=y, greeting=greet, gender=gender,
                   race=race, appearance_variant=var, facing=facing)
        if nid in CENTAUR:
            rec["sprite_scale"] = 1.3          # a centaur stands taller than a person
        if nid in aby:
            moved += bool(safe_update(aby[nid], rec))
            if "sprite_scale" in rec:
                aby[nid]["sprite_scale"] = rec["sprite_scale"]
        else:
            ad["npcs"].append(rec)
            made += 1
    (ROOT / "data/npcs/ambient_npcs.json").write_text(json.dumps(ad, indent=2, ensure_ascii=False) + "\n",
                                                     encoding="utf-8")
    _centaur_figures()
    print(f"Desolace's people: {made} created, {moved} moved, {len(CENTAUR)} drawn as centaur")
    return 0


if __name__ == "__main__":
    sys.exit(main())
