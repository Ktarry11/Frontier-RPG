#!/usr/bin/env python3
"""The Caverns of Time's hidden caches and hidden people, on its five open maps. Idempotent; replaces its own entries in
data/world/secrets.json (tagged "caverns") and never touches anyone else's. The rules and the choosing are Desolace's
(tools/build_desolace_secrets.py), the way Silithus's builder uses them: a spot the eye goes to, placed blind, clear of every
road and person. This prints counts only. Kyle is never told where.

    PYTHONPATH=. python3 tools/build_caverns_secrets.py
"""
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import build_desolace_secrets as D      # noqa: E402
from tools import build_silithus_secrets as S  # noqa: E402

D.TAG = "caverns"
D.MAPS = {"The Unnamed Shore": ("tools.handbuilt_caverns_shore", 3, 62), "The Unfinished Hills": ("tools.handbuilt_caverns_hills", 3, 62),
          "The Lantern Provinces": ("tools.handbuilt_caverns_lantern", 4, 62), "The Moon Road": ("tools.handbuilt_caverns_moonroad", 3, 62),
          "The Quiet Azeroth": ("tools.handbuilt_caverns_quiet", 3, 62)}
D.ANYWHERE = {"The Unnamed Shore"}
D.FOUND = {
    "glade": ["You're the first person who's ever stood here.", "It's a year ago in here, or it's a year from now.", "Somebody's left this for whoever came next.",
              "The clocks stop at the edge of this, and they start again when you leave."],
    "behind": ["There's a place back here that nobody's got round to.", "Somebody's waited here, for a very long time by the look of it."],
    "island": ["There's solid ground out here."],
}
#: the Easter eggs, by docs/secret_rules.md: a nod never announces itself, and its words are our own
S.EGGS = {
    "The Unnamed Shore": ("egg_cv_islander", dict(
        name="Hammondsworth the Patron", race="human", gender="male", appearance_variant=9,
        greeting=("Come in, come in, welcome! It's all perfectly safe. I've got a fence, or I'll have one by the spring, and I haven't cut a single corner. A clever fellow in "
                  "black asked me whether I ought to, and I told him that we'd worked out how to, and he looked at me for quite a while. Would you like to see a baby one?"),
        sells=["high_table_feast", "drink_starfall_wine", "healing_potion_supreme", "leat_x29_tourniquet_45"])),
    "The Unfinished Hills": ("egg_cv_coastlines", dict(
        name="Old Bartleby Fjordwright", race="dwarf", gender="male", appearance_variant=11,
        greeting=("I do coastlines. It's the crinkly bits that I'm proud of. They gave me a prize for one, up in the north, and it's got all the little inlets. Now they've put me on "
                  "a big hot flat one, and I said I'd like to give it some inlets too. They told me that it wasn't tropical enough. I'd far sooner be happy than right."),
        sells=["parchment", "mana_potion_supreme", "drink_starfall_wine", "engi_x29_barrier_50"])),
    "The Lantern Provinces": ("egg_cv_same_evening", dict(
        name="Phineas the Weather-Reader", race="human", gender="male", appearance_variant=13,
        greeting=("It's tonight again. You get used to it. That man's about to drop a tray, and there he goes. I spent a while being beastly to everybody, and then a while in a ditch, and after that I "
                  "learned the harp. I'm very good now. I catch the boy who falls out of the tree every single evening, and he hasn't said thank you yet."),
        sells=["high_table_feast", "drink_starfall_wine", "healing_potion_supreme", "alch_x29_antivenom_45"])),
    "The Moon Road": ("egg_cv_masks", dict(
        name="The Man Who Smiles at You", race="human", gender="male", appearance_variant=16,
        greeting=("Oh, you've had a dreadful time of it, haven't you? It's all right. I sell faces. I had one stolen, by a scarecrow of a child, and I'd like it back within three days, because the moon does "
                  "seem to be getting larger. Do have some faith. It'll look at you before it lands, they always do."),
        sells=["parchment", "healing_potion_supreme", "mana_potion_supreme", "drink_starfall_wine"])),
    "The Quiet Azeroth": ("egg_cv_bridge", dict(
        name="The Fellow From the Building and Loan", race="human", gender="male", appearance_variant=17,
        greeting=("I only said it the one time. I was up on a bridge, and I'd had a bad week, and I said that they'd all be better off. There was an odd old boy next to me with his clothes wet through, and he said, "
                  "'Would you like to see?' I've seen it. I'd like to go home now, please, I've got rose petals in my pocket. I don't care about the money."),
        sells=["high_table_feast", "drink_starfall_wine", "healing_potion_supreme", "mana_potion_supreme"])),
}


def main():
    _doc, secrets, bad = D.build()
    if bad:
        print("FAILED - fix the maps, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    from tools.build_tempest_quests import voice_problems
    wrong = [f"{e['name']}: {p}" for _v, e in S.EGGS.values() for p in voice_problems(e["greeting"])]
    if wrong:
        print("FAILED - fix the words, not the check:\n  " + "\n  ".join(wrong))
        return 1
    n_eggs = S.eggs(secrets, alone=True)
    for s in secrets:
        s["added"] = "23 Dec 2026 (tools/build_caverns_secrets.py)"
    _doc["secrets"] = [s for s in _doc["secrets"] if not s.get(D.TAG)] + secrets
    D.PATH.write_text(json.dumps(_doc, ensure_ascii=False) + "\n", encoding="utf-8")
    c = Counter(s["zone"] for s in secrets if s.get("cache"))
    print(f"{sum(c.values())} Caverns caches: " + ", ".join(f"{z} {c[z]}" for z in D.MAPS) + f"; {n_eggs} Easter eggs")
    return 0


if __name__ == "__main__":
    sys.exit(main())
