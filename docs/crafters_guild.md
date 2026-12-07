# The Crafters' Guild (7 Dec 2026)

Kyle, 7 Dec 2026: "crafting should be on par with raids and people don't need to raid to get raid gear if they can
craft... some kind of 'crafting only' playstyle should be legitimate"; "we can have entire crafter paths for rep
too....rather than heroic dungeon grinding"; "not JUST for raid, it can be for heroics too etc. ... why not tokens from
crafting. Like crafter commendations"; "Raid only is fine, but we can have some crafter only stuff. We can have a
crafter's guild too."

His answers: halls in **Everlook, Booty Bay, the Undercity, Orgrimmar and Aurelion** ("mostly main hubs and neutral
ones"; he wrote "Aetherion", read as Aurelion, the Aetherian capital); the shelf trades for **full T1 tier tokens** and
**heroic gear and tokens**; the weekly cap is **a heroic week's**; the raid will drop **a few bonus patterns** once it
opens.

## As built (tools/build_crafters_guild.py, tools/qa_crafters_guild.py)

* **Crafter Commendation** (`crafter_commendation`): the guild's currency. Its icon, the desk tab's, the guild tabard's and
  keepsake's and the Horn's twelve raid consumables' come from Kyle's guild sheet (tools/slice_crafters_guild_icons.py).
* **A desk and a quartermaster in each hall.** The desk is a board (`callboard_guild_<town>`) that shows only the
  guild's own tab, Guild Contracts; ordinary callboards never post them (world/callboard.posts_here).
* **Contracts** (data/quests/callboard_guild.json, 77): five orders per crafting trade (level 60 trainer work, made
  only from materials a crafter can get), fifteen gathering orders (level 60 raw goods, no rare finds), and twelve
  commissions (two trades' work plus two raw goods). A day shows **5 orders and 1 commission**, the same at every desk;
  each is taken once a day and handed in at any desk. Orders pay 4, gathering 3, a commission 10.
* **The week's cap**: `WEEK_CAP` = 75 Commendations, about what a week of heroics pays in Frontier Marks. A contract
  that would cross it pays what's left; after that the desks' contracts stay shut until the guild's ledger turns over
  (7 market days).
* **Rep**: wear a faction's tabard and each Commendation sends 75 rep to that faction, what a heroic boss pays a
  tabard. Crafting is a full road to Exalted, alongside heroics.
* **The shelf**: every Frontier Quartermaster Heroic line piece at the same price, every T0 set token at a heroic
  piece's price, every T1 set token at three and a half heroic pieces. T1 is item level 75 since 7 Dec 2026 (Kyle: "Move it to
  75....crafting reward should be hard earned and slow"), so a full six-piece set is about 460 Commendations, about
  six weeks of contracts at the cap. Tokens redeem at an Artifact Keeper as dropped ones do.

## Still open
* **Crafter-only things** (Kyle: "we can have some crafter only stuff"): not on the shelf yet. Ideas: a guild tabard,
  a keepsake, profession tools, a unique pattern line.
* **Raid bonus patterns**: when the raid opens.
* **Horn recipes** (Mulgore T1): 4 to 5 per trade, built next.
