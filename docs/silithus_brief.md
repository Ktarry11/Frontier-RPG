# Silithus: the brief

Kyle, 21 Dec 2026: "After this I suggest silithis too." His answers the same night:

| Question | Kyle's answer |
|---|---|
| Size and levels | **Three maps, 55-60**, straight on from Un'Goro |
| The Integration's mark | **The desert is waking** (the hives are one mind now, and it's started talking to people), **a piece of the Sahara came through** (Tuareg caravans, salt roads, buried towns), and **one hive changed sides** |
| Town | **Both**: Cenarion Hold grown up as the hub, and a caravan that camps out in the sand |
| Ahn'Qiraj | **The gate stays shut** until tier 2 |
| Dungeons | **"Two Dungeons. One is 58-60 and one is 60 only"** (22 Dec 2026), and **"Heroic Ilvl 69 to match water zone"** |
| Reputation | **"Hive will be rep faction too"** (the one that broke away): **the Unjoined** |

He didn't pick the War of the Shifting Sands coming back up out of the sand, so it stays history.

## What the game already says
- Fire Plume Ridge has a pass to Silithus, and it's shut. Quintis Jonespyre watches the hive above the Slithering Scar.
- The pylons and drones of Un'Goro step round the silithids and nobody knows why. The machine that sorts everything treats
  them as if they belong. Un'Goro leaves the question open, and Silithus is where it gets picked up.
- The Zukk'ash Hive in Feralas and the Dry Deep hint at the digging. Feralas has a grandmother's stories of the desert.
- The old god is saved for tier 2 (the sea's brief says the same), so nothing here names what's behind the gate.

Everything below this line is a proposal for Kyle to change.

---

## The three maps (built 22 Dec 2026)
| Map | Levels | What it is | Module |
|---|---|---|---|
| The Salt Road | 55-57 | Down from Un'Goro's pass. The salt road, First Well, the White Pans, the Listening Posts, the Hold's gate | tools/handbuilt_silithus_east.py |
| The Drowned Dunes | 56-58 | The Sahara that came: the Caravan, the Buried Town's roofs, the Glass Field, the Quiet Mounds, and the Landlord walking the Long Dunes | tools/handbuilt_silithus_south.py |
| The Hivelands | 58-60 | The hive's country: the Copied Street, the Crystal Rows, the Practice Wall, the Throat, the Shut Gate | tools/handbuilt_silithus_west.py |
| Cenarion Hold | town | The hub, on the Salt Road's north rim | tools/handbuilt_cenarion_hold.py |

**Built so far:** the maps, 41 creatures (12 rares and one giant that walks), 52 rare items, the Hold's and the desert's
36 people and 19 residents, and 28 quests. Rebuild with `tools/build_silithus_all.py`.

**Still to build:** the two dungeons and their quests, the Unjoined's reputation (standing, quartermaster, rewards), materials
and recipes, the callboard and its dailies, secrets, recruit lines, achievements.

**What the art changed:** the listener and the caller came off the sheet white, so they're the Unjoined's. The Thing in the
Well is wearing the Unjoined's blue rags, so it's one of theirs that got left down there.

## The voice
Kyle, 22 Dec 2026: "Treat silithis as something learning the language. Like a bug trying. Some are smart and some are
dumb." So nothing with six legs talks like a person, and how well one talks tells you what you're dealing with:

- **The small ones** have a word or two, and usually the wrong ones. They say them the way you'd press a button.
- **The middling ones** put words in a row and guess at the order. They get names, numbers and hunger right first.
- **The old ones and the bosses** are close to fluent, and it's the last bit they get wrong: who "you" is, what "sorry" is
  for, why a question goes up at the end.
- **They learn from whoever they've heard**, so one hive has picked up a salt trader's haggling, and another one has only
  ever heard people shouting for help.
- The hives say "we". The breakaway hive is trying to say "I", and it's frightened of the word.

## People
- **Cenarion Hold:** the druids who never left, and everybody who came to help hold the line.
- **The caravan:** Tuareg salt traders who came through with their camels and know how to live on this ground better than
  anyone born on it. It camps on a different map as the story moves on.
- **The breakaway hive:** a reputation faction of its own. The Unjoined. It needs a quartermaster and somebody to speak for it.

## Two dungeons
Heroic item level 69 for both, the sea's rung. Neither goes through the gate.
1. **The hive's throat** (level 60 only), where the talking comes from.
2. **The buried town** (58-60), which came through with people still in it, and the hive found it first.

## Crafting, size and art
- Old art first. The game has nine silithid sprites and Tanaris's, the Shimmering Flats' and the Needles' ground to borrow.
- 40 MB at most, ground included.
- New materials with recipes in every trade, shipped with the zone.
