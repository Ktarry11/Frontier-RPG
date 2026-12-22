#!/usr/bin/env python3
"""Every T0 set token's second home. Adds to data/items/set_tokens.json; safe to run again.

    PYTHONPATH=. python3 tools/build_second_token_homes.py

Kyle, 21 Dec 2026: "Let's actually split token drops to other Dungeons? ... We can distribute them between 8 Dungeons
now that we have more". Each slot already had one dungeon (the belt in Khaz Varun, the legs in the Emberdeep, the
shoulders in the Royal Hive, the hands in Jaedenar, the head in Scholomance, the chest in Stratholme, the feet in
Hearthglen, the bracers in the Exclusion Zone). Here each gets a second, in the level 58 to 60 dungeons built since, so
nobody has to run the same eight places for ever. The first homes keep theirs.

The rules are the first homes' own (world/set_tokens.py): any boss on the way has the shared one in five, and the
run's last boss always drops one. Heroic-only bosses don't carry them.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOKENS = ROOT / "data/items/set_tokens.json"

#: slot -> (the dungeon, its bosses in order; the last one always drops)
HOMES = {
    "hands": ("Dire Maul: The Warpwood Quarter", ["Pusillin", "Lethtendris", "Hydrospawn", "Glasskeeper Naevrin",
                                                   "Zevrim Thornhoof", "Alzzin the Wildshaper"]),
    "shoulder": ("Dire Maul: The Capital Gardens", ["Tendris Warpwood", "Illyanna Ravenoak", "Magister Kalendris",
                                                     "Chamberlain Ilveran", "Immol'thar", "Prince Tortheldrin"]),
    "waist": ("Dire Maul: The Gordok Commons", ["Guard Mol'dar", "Stomper Kreeg", "Guard Fengus", "Guard Slip'kik",
                                                 "Captain Kromcrush", "King Gordok"]),
    "legs": ("The Black Ordu", ["Tulga the Black Drum", "Khan Temir of the Tenth Banner",
                                "Smokewing, Keeper of the Bargain", "Pyrestoker Vaegrim", "Ashmaw the Broodguard",
                                "The Remade", "Altani, the Dragon's Voice", "Ghazrath the Patient"]),
    "wrist": ("Mazthoril", ["Frostwarden Ylthas", "The Shardmother", "Arcanist Neltheria", "Hoardkeeper Rimescale",
                            "Azurmaw, Eldest of Mazthoril"]),
    "feet": ("Darkwhisper Gorge", ["Gatewarden Zhaarok", "The Whisperer", "Grothak the Pit-Fed", "The Bound Watcher",
                                   "Lord Ixarath, Breaker of Seals"]),
    "head": ("The Ascendant Spire", ["Drillmaster Kaine Vorr", "Lance-Commander Aris Thane", "The Storm Choir",
                                      "Archivist-Censor Mallen Roe", "High Inquisitor Seren Vash", "The Aegis Engine",
                                      "Warmarshal Dravin Kell", "Exarch Lucan Thessaly"]),
    "chest": ("The Hollow Below", ["Gravemaw", "The Bone Collector", "Kharzul the Unburied", "Spiritcaller Yorga",
                                   "The Deep Tangle", "High Shaman Tharok", "The Crystal Devourer",
                                   "Stonewarden Korgath", "King Tharaz", "The Blackened Oracle",
                                   "The Chained Abomination", "The Heart Below"]),
}
ALL = ["plate", "mail", "leather", "cloth"]
#: what each boss on the way can roll, in turn, as the first homes do it: three of the four
TURNS = [["mail", "leather", "cloth"], ["plate", "leather", "cloth"], ["plate", "mail", "cloth"],
         ["plate", "mail", "leather"]]


def main():
    data = json.loads(TOKENS.read_text(encoding="utf-8"))
    raw = TOKENS.read_text(encoding="utf-8")
    creatures = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    for slot, (_place, bosses) in HOMES.items():
        for t in ALL:
            assert f"t0_token_{slot}_{t}" in data["tokens"], (slot, t)
        for i, boss in enumerate(bosses):
            assert (creatures.get(boss) or {}).get("is_boss"), f"{boss} isn't a boss"
            old = data["bosses"].get(boss)
            assert old is None or old.get("slot") == slot, f"{boss} already carries {old}"
            last = i == len(bosses) - 1
            data["bosses"][boss] = {"slot": slot, "guaranteed": last, "types": ALL if last else TURNS[i % 4],
                                    "second_home": True}
    TOKENS.write_text(json.dumps(data, indent=1 if raw.startswith("{\n ") and not raw.startswith("{\n  ") else 2,
                                 ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(HOMES)} slots given a second home, {sum(len(b) for _p, b in HOMES.values())} bosses")


if __name__ == "__main__":
    main()
