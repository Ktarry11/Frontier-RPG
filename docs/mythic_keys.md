# Mythic keys, +1 to +10

Kyle, 26 Dec 2026: +2 is item level 78, +3 is 80 and +4 is 82, so the best mythic gear stops just short of an Unbound raid's 84.

**Past +4 (28 Dec 2026).** Beat the Fallen Bluff on Unbound and every dungeon goes up to +10: item level 84, 86, 88, 90, 92 and 94. Thunvald's dungeons start at +6. A key number means the same item level everywhere.

- **Opening a key.** Beat the last boss of a dungeon's mythic wing at one key level and the next one opens in that dungeon. Any key you've beaten anywhere is open everywhere, so nobody climbs the ladder twice. Dungeons behind a prestige start at +1, Thunvald's start at +6, and the rest start at Mythic. A clear from before there were keys counts as the lowest.
- **The door.** The Mythic button has a minus and a plus beside it once there's more than one key to pick from (the arrow keys work too). The player picks, and it starts on the one you ran last (Kyle: "Let plays pick their m+. Don't keep forcing them higher and higher"). It's still one mythic a market day in each dungeon, whatever the key.
- **What it pays.** Item level 73, 76, 78, 80, 82, then 84 to 94, and 5 Frontier Crowns a boss plus one for each key level.
- **Raising gear.** Crowns raise a mythic piece one step at a time on the Upgrade tab (Professions), as high as the highest key you've beaten anywhere (`world/mythic_raise.py`). Gems, enchantments and reworks stay on it.
- **Co-op.** The leader's key goes with the run, so a friend can join a key that they haven't opened, and beating it counts for them too.
- **Numbers.** `data/balance/monster_difficulty.json`, "mythic_plus", fitted by `tools/fit_mythic_keys.py` to about seven wins in ten (measured: 79%, 75%, 70%): each key is fought in the gear of the key below it, with 25, 35 and 44 points in stars for +2 to +4. +5 to +10 were fitted the same way, at 67% to 72%.
- **A boss's warned hits keep up with the key** (30 Dec 2026). They were a fixed size, set for level 60 gear, so on a high key you could stand in all of them. They grow with the key now ("hits", `world/mythic.py`), and all ten were fitted again. A party that gets out of the way wins 64% to 73% of the time from +2 to +10, and one that doesn't wins 25% to 41%. It used to be 50% to 58% for not bothering.
- **Checked by** `tools/qa_mythic_keys.py`.
