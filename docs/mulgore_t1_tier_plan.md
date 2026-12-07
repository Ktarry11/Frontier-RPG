# Mulgore's T1 crafting tier, and the Unbroken Horn's shelf (7 Dec 2026)

Kyle, 7 Dec 2026: "we will do all the stuff except the raid itself for now. I dont want the raid to open up right away.
players still need to reach end game". On the shelf ladder he chose **70 / 72 / 75**; Horn recipes go to **every
crafting trade**; and he said to **build Mulgore's T1 gathering now**, "and gems as well from prospecting....also
enchanting - so if we need new art we can do that too".

The raid stays shut: the lift pad at the foot stays sealed and the horn is a keepsake.

## The T1 tier: final shape (built, tools/build_mulgore_t1.py)

Kyle's three answers settled it: "mulgore's T1 crafting should use the heroic stuff", "no it wont go past 325 in T1",
and "have T1 stuff more unique to mulgore, i liked the old T1M sheet".

* **No new rank.** Master's cap of 325 stands. The earlier Grandmaster / skill 350 idea is dropped.
* **Mulgore gives two things at once**: the heroic two rungs of each ladder (entities/material_tiers.LEVEL60_TOP:
  Dreamsilk/Chronoweave, Manticore/Chimera, Frostforged Silver/Sylvanite, Voidwood/Dreamwillow) and Mulgore's own
  materials on top.
* **Mulgore's own** sit at skill 315 to 325, above the heroic rungs, so LEVEL60_TOP is unchanged:
  Umbrite Ore and Bar; Bloodthistle, Nightcap, Wraithbloom and Voidpetal (rare); Gloamhide; Mournweave Cloth and Bolt;
  Bloodbark Log and Plank; Eclipse Garnet (red), Gloam Sapphire (blue), Sunscar Topaz (yellow) and Bloodmoon Diamond
  (rare, prismatic until meta sockets turn on); Umbral Dust, Eclipse Essence, Eclipse Shard and Eclipse Crystal;
  the Warped Kodo Flank.
* **The staged higher rungs** (Abyssal Velvet, Phoenix and the rest) are untouched, the backup for later raids.

Where it comes from:

| Source | What |
|---|---|
| Nodes (node_pools.json) on the Quillboar Ground, Narache, the Bloodhoof Approach, Western Mulgore, the Fallen Bluff Approach | heroic ores and woods, Umbrite, Bloodbark, the four herbs |
| Cloth, skinning and meat drops at level 60 in Mulgore (material_tiers.MULGORE_POOLS) | heroic cloth and leather plus Mournweave, Gloamhide; Warped Kodo Flank |
| Umbrite veins and prospecting (gem_drops.json, jc_prospect_umbrite) | the three Eclipse gems, the Bloodmoon Diamond |
| Disenchanting item level 66 and up (enchants.json "disenchant_t1", world/enchanting.outcomes) | Umbral Dust, Eclipse Essence, Shard, Crystal |

Trainer recipes: Umbrite smelting, Bolt of Mournweave, Bloodbark Plank, Prospect Umbrite, and 15 gem cuts (a shade
over the level 60 cuts). Art: Kyle's T1M sheet, tools/slice_mulgore_t1_icons.py, WebP.

## Crafting as a road to raid gear (Kyle, 7 Dec 2026, OPEN)

"crafting should be on par with raids and people don't need to raid to get raid gear if they can craft... some kind
of 'crafting only' playstyle should be legitimate" and "we can have entire crafter paths for rep too....rather than
heroic dungeon grinding".

Proposed, waiting on Kyle's three answers before the Horn recipes are built:

1. Crafted epics reach ilvl 75, the raid's. Crafted sets per armour type with 2/4 bonuses; the raid keeps class tier
   sets, proc trinkets, weapons and keepsakes. (Kyle: sets yes/no?)
2. A daily craft makes one rare core (the callboard's day); top pieces need cores plus rare open-world materials, so
   crafters gear at a raider's pace. (Kyle: daily core yes/no?)
3. Rep through supply contracts and crafted-goods orders on faction callboards, with a soft weekly cap, as an equal
   road to dungeon rep. Not only the Horn.
4. The roads feed each other: raiders' disenchanted epics give Eclipse Crystals; crafted epics sell on the AH.
   (Kyle: raid bonus patterns yes/no?) No bind system exists, so everything trades.

## Still to build

* The Horn quartermaster in Bloodhoof after mq6_a_full_town, shelf 70 / 72 / 75 (build_everlook pattern).
* The Horn recipes, 4-5 per trade, once the questions above are answered.
