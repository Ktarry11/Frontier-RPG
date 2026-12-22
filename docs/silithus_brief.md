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

**Built:** the maps, 68 creatures (12 rares, 15 bosses and one giant that walks), 52 rare and 60 boss items, the Hold's and the
desert's people, 36 quests, the two dungeons, the Unjoined's reputation, 7 materials and 25 recipes, the Hold's callboard and 45
dailies. Rebuild with `tools/build_silithus_all.py`; the dungeons' floors are `tools/bake_silithus_deeps.py`.

**And part three:** nine caches, three Easter eggs, one hidden zone (**the Old Sky**, four quests and two bosses, names and counts only),
lines from 20 recruits, and achievements with eight landmarks for the player town. Silithus is finished except for the gate, which is
tier 2's. Its ground, props and sprites come to about 35 MB.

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

## Two dungeons (built 22 Dec 2026)
Heroic item level 69 for both, the sea's rung (`world/heroic.HEROIC_PAYS`). Neither goes through the gate.
1. **Tin Tamat** (58-60), the buried town: the Night Watch, Fair Price, the Teacher, the Thing in the Well, Eight O'Clock, the
   Mayor of Tin Tamat, and the Understudy on heroic.
2. **The Hive's Throat** (level 60 only), where the talking comes from, on two floors. Upstairs: Doorkeeper Ikkat, Amberheart,
   Aunt Many-Knees, Clerk Ossik and the Low Note. Down the hole, in the Hundred Mouths: Swallower Uzzit, the Throat, and
   Ninth-of-Many on heroic.

## The Unjoined (tools/build_unjoined_shelf.py)
Quests from Tenth-of-Many, Holds-a-Stone, Broken-Left and Hamadou pay them, the hive pays by the kill, and the dungeons' bosses
by the boss. The quartermaster is Counts-the-Pots, at the Quiet Mounds. Exalted: the title "a Different One" and a camel.

## Crafting, size and art
- Old art first. The game has nine silithid sprites and Tanaris's, the Shimmering Flats' and the Needles' ground to borrow.
- 40 MB at most, ground included.
- New materials with recipes in every trade, shipped with the zone.
