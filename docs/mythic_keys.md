# Mythic keys, +1 to +4

Kyle, 26 Dec 2026: +2 is item level 78, +3 is 80 and +4 is 82, so the best mythic gear stops just short of an Unbound raid's 84. Anything past +4 waits for Tier 1.5.

- **Opening a key.** Beat the last boss of a dungeon's mythic wing at one key level and the next one opens in that dungeon. Dungeons behind a prestige start at +1, the rest start at Mythic. A clear from before there were keys counts as the lowest.
- **The door.** The Mythic button has a minus and a plus beside it once there's more than one key to pick from (the arrow keys work too). It starts on the highest that's open. It's still one mythic a market day in each dungeon, whatever the key.
- **What it pays.** Item level 73, 76, 78, 80, 82, and 5 Frontier Crowns a boss plus one for each key level.
- **Raising gear.** Crowns raise a mythic piece one step at a time on the Upgrade tab (Professions), as high as the highest key you've beaten anywhere (`world/mythic_raise.py`). Gems, enchantments and reworks stay on it.
- **Co-op.** The leader's key goes with the run, so a friend can join a key that they haven't opened, and beating it counts for them too.
- **Numbers.** `data/balance/monster_difficulty.json`, "mythic_plus", fitted by `tools/fit_mythic_keys.py` to about seven wins in ten (measured: 79%, 75%, 70%): each key is fought in the gear of the key below it, with 25, 35 and 44 points in stars.
- **Checked by** `tools/qa_mythic_keys.py`.
