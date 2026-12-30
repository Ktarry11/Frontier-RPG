# The Nine of Thunvald

Nine bosses who stand out in the open, one or two to a country, the way T1's great beasts do. A raid party walks up and talks its way in. Item level 86 on Normal, then 89, 92 and 95. They've got a page of their own in the Atlas, and it's shut until Thunvald is.

Kyle, 28 Dec 2026, asked for one-offs as well as the raids, and 29 Dec: "proper bosses", with phases, and paintings that change.

| Boss | Where | What the fight's about | The turn in it |
|---|---|---|---|
| Steingrund, the Walking Mountain | Haugland | He's too high up. Break both legs and he's down where you can reach | At 60% it's his arms. Below 25% he doesn't get up |
| Valkra | Tordenvik | She's down, and then she's up, and you're in three skiffs that catch fire | Below 30% there's lightning every turn |
| Azhar | Stenmel | It's an auction, and you're what's for sale. Damage is how you bid | Below 66% a lot's got less armor. Below 33% it's all of you at once |
| Kagemori, the Moonlit Blade | Holmgang | He shows you which of three forms is coming, and each has its own answer | Below 40% it's two forms in a row, and one great cut |
| Amberis, the Hive Queen | Sunnavang | Eggs to break before they hatch, and somebody's always covered in pollen | Below 30% she's angrier for every drone alive |
| Cindrak, the Comet Drake | Kongsfall | Hot at one end and cold at the other, and stars to break before they land | Below 33% they fall two at a time |
| Brannok and Surtrek | Glodmark | Two brothers. Keep them level, and put them down together | Below 60% they clap hands with you in the middle |
| Mahagan and Kesara | Vidmark | Break the howdah, and brace for the row that he's going to run down | At 50% he lies down, and it's her |
| Skagrath the Kraken | Sotviken | The ship's losing boards, one for each arm that's got hold of her | Below 60% the whole ship turns. Below 28% it's three arms at a time |

- **Loot**: 81 pieces, three a kill. There's a weekly quest for each.
- **Where everything is**: `combat/encounters/t2_hunts.py`, `tools/build_t2_hunts.py` (creatures, fights and weeklies), `tools/build_t2_hunts_loot.py`, `tools/t2_hunts_art.py`. The fights are `thf_*` in `data/quests/quest_fights.json`, and the weeklies are `thw_*` in `data/quests/t2_hunts.json`.
- **Numbers**: `tools/fit_raids.py --raid t2_hunts`, then `tools/fit_raid_tiers.py --raid t2_hunts`.
- **Checked by** `tools/qa_t2_hunts.py`.
