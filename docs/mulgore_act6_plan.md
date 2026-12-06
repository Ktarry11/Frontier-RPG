# Mulgore, Act 6: the West (approved and built 6 Dec 2026)

Kyle's answers (6 Dec 2026):
- The person tied to Torvah is **Neyani's mother**.
- Act 6 has **two choices**: spare or kill a holdout, and what to do with Bael'dun.
- The **Venture goblins** (mercenary) and **Earthborn miners** are holding out in the mine.
- Two bosses, with new art for each: the **Windfury harpy matriarch** and **the thing under Bael'dun**.

The act is level 60, for item level 66+ players, with about 14 quests from Bloodhoof. One new map, **Western Mulgore**, joins
the Bloodhoof Approach's west edge. Ahead of Act 7 it opens the way north.

## The map: Western Mulgore (about 200x170)

Classic western Mulgore's shape, under the eclipse:
- **The Golden Plains, red now:** the open middle, where the kodo herds and the dead roam.
- **Wildmane Water Well** (south-west). A tauren camp has survived down the well and around it, and Neyani's mother is there.
- **The Venture Co. Mine** (west, in the mountains). Goblins hold it, with Earthborn miners sheltering inside. The mine
  has a small interior (a "cave map", like the Gullet).
- **Bael'dun Digsite** (north-west). Dead ground: the dwarves dug up something eclipse-touched, and it ate them.
  The shaft is sunk into the land (`elevation()`, like Narache's pits), never a prop (Kyle, 6 Dec 2026).
- **Windfury Ridge** (north). The harpy aeries.
- **The Ravaged Caravan and Kodo Rock:** dressing and quest beats.
- **Exits:** east to the Bloodhoof Approach. The north edge (toward Thunder Bluff) is shut until Act 7.

Props are reused: the BH1 set, Narache's and the quillboar ground's. **New art is only:** the harpy matriarch, the Bael'dun
thing, a mine entrance and interior set, a dig-site set and a well camp.

## The people

- **Sinaya Gloomwalker, Torvah's wife (Neyani's mother).** She kept the Wildmane camp alive. She believes Neyani died a hero
  on the fourth attempt, because that's what Torvah's letter said. Torvah won't go to her, so he sends you. When she
  reaches Bloodhoof, he avoids her, and the town notices. **The secret stays shut**: she asks, he deflects, and nothing
  goes past a quarter of Honored.
- **The Venture goblins:** Foreman Gazzik Sparkvein's crew, 31 of them.
- **The Earthborn miners:** 14 left (engineers, smiths, a welder), sheltering deep in the mine under Gazzik's
  "protection". Their geologist was the last name in the ledger. They're the skills that fill Bloodhoof's crafters' row (stage 4).

## The two choices

1. **Gazzik (spare or kill).** Kyle, 6 Dec 2026: "that ledger is great". In the first week the demons came to the mine,
   and Gazzik made a deal: one person every new moon, and they'd leave the mine alone. He kept 31 goblins and 14
   Earthborn alive for three years, the only pocket in the west that never lost anyone to a raid. He picked who went,
   and he wrote every name down, with the date and the reason ("coughing", "argued", "slow on the cart"). Every name is
   Earthborn, and not one is a goblin. He'll swear that's chance. **Gazzik's ledger** is how you find out (the miners
   tell you, then you find the book). Shown through the ledger, the empty bunks and what the miners say: never on
   screen, the cave survivors' rule. Sparing him isn't mad (every other pocket died, the goblins back him, and one
   miner quietly agrees), and killing him isn't either (the ledger). Both sides are said up front, and both pay an item
   level 68 pick of four.
   - **Spare him:** the goblins come home, and Gazzik opens a **barter shelf** in Bloodhoof (the existing barter system,
     like Squeak's): item level 68 uniques and a few engineering recipes, paid in **Eclipse Scrap**, which drops across
     Western Mulgore. His coin goods carry goblin prices (price_mult). The miners don't forgive you, but they still come.
   - **Kill him:** the goblin crew scatters, and the miners' smith opens the barter shelf instead: the same scrap, a
     different set of uniques, and blacksmithing recipes, at fair prices. The miners give you a keepsake.
   - Either way, Scrap keeps the west farmable.
2. **Bael'dun's heart (hand over or bury).** Killing the thing under Bael'dun leaves its heart. Both sides pay an item
   level 68 pick, and each leaves a hook for Act 7.
   - **Caelith and the Conclave** want it for Velanthe's door: a Conclave quartermaster in Eclipsed T, selling
     enchanting materials and recipes. The door's landmark swaps to a brighter sprite (after_sprite).
   - **Halyna and the Liquidators** want it buried and sealed: a seal-crew vendor in Bloodhoof, selling consumables and
     Liquidator recipes. A ring of seal stakes goes up round the pit's rim (rim landmarks with after_quest swaps); the pit itself stays land.
   - Every payoff uses existing systems: vendors (sells, barter, price_mult), appears_after, and landmark swaps.

## The two bosses

- **The Windfury matriarch** on Windfury Ridge: the harpies are warped, and the queen is half carrion. It's a quest
  boss and also a farmable rare (bounty board).
- **The thing under Bael'dun** in the dig pit: **Dr. Joost Vos, the geologist**, the last name in Gazzik's ledger,
  remade by the demons into a twisted miner demon (Kyle: "we can have a twisted miner demon"). The dig is where the
  demons took everyone Gazzik paid them. It's the act's big fight, with summons (the other names, remade smaller), and
  it lingers as a bounty elite. Killing it is killing one of Gazzik's payments, so the two choices meet here.

## Quest outline (about 14)

1. **West of the lake** (Thrall or Grenna): cross to Western Mulgore, and Keiko's fires out west.
2. **Kodo Rock** (Sylvorin): the herds, warped. Kill and collect.
3. **The Ravaged Caravan** (Merrit): what the caravan carried, and who's still in it.
4. **Wildmane Well** (Torvah): "go to my wife." Clear the well.
5. **Sinaya** (Sinaya): bring the camp home (the stage 4 trigger, part 1).
6. **Neyani's room** (Sinaya, in Bloodhoof): a dialogue. She asks about her daughter, and Torvah isn't there.
7. **The Venture Mine** (Grenna): talk your way in past Gazzik.
8. **Deep in the mine** (miner contact): find the Earthborn, and learn what Gazzik did.
9. **CHOICE 1:** spare Gazzik or kill him.
10. **The miners come home** (stage 4 trigger, part 2: the crafters' row, trainers and bank).
11. **The Ridge** (Keiko): the harpies have been taking scouts. Kill the matriarch.
12. **Bael'dun** (Caelith and Halyna): go down into the dig.
13. **The thing under Bael'dun:** the boss.
14. **CHOICE 2:** hand the heart to the Conclave or bury it.
15. **A full town** (Torvah and Thrall): the capstone. Bloodhoof's palisade is repaired, and Torvah looks north.

## Bloodhoof and Eclipsed T

- **Bloodhoof, stage 4:** trainers, the crafters' row (miners), a bank, the palisade repaired, and the town full.
- **Eclipsed T:** the market row fills (refugees and traders). The Conclave vendor arrives if you chose the hand-over.

## Settled
- Sinaya Gloomwalker and Gazzik Sparkvein keep their names (Kyle, 6 Dec 2026: "names are fine too").
- Gazzik's crime is the ledger.
- The Bael'dun boss is a twisted miner demon (the geologist, Joost).
- Act 7's opening reads the heart choice; that's for later.

Art: `docs/mulgore_act6_art_prompts.md`.

## As built (6 Dec 2026)

- **Maps:** `tools/handbuilt_mulgore_west.py` (Western Mulgore, 200x170, baked to `baked_west`) and
  `tools/handbuilt_mulgore_venture_mine.py` (the mine, 84x70, `tools/bake_mulgore_venture_mine.py`). Bael'dun's pit is
  carved into the land through `elevation()`, the way Narache's pits are. The Bloodhoof Approach's west road now runs
  out to (2,86), gated on `mq5_a_town_standing` (`world/zone_gates.PORTAL_NEEDS_QUEST`).
- **Creatures:** `tools/build_west_mulgore_creatures.py`. The plains reuse the Quillboar Ground's and Narache's
  creatures; new entries are the Windfury harpies (on existing harpy sprites), the Matriarch (WM3, a rare and Keiko's
  quest boss), the Thing Under Bael'dun (WM4, Joost Vos) with One of the Paid, and Gazzik with his enforcers (the kill
  path's fight only).
- **Eclipse Scrap:** a material that drops from every creature that walks Western Mulgore, so those creatures drop it
  wherever they walk. Both barter stalls take it.
- **The barter stall, in Bloodhoof's market** (`tools/mulgore_act6_shelves.py`):
  - **Spare Gazzik:** his shelf, six item level 68 uniques at 40 scrap each, plus bombs. A barter shelf can't take a
    gold markup, so his markup is in scrap.
  - **Kill Gazzik:** Ines's shelf, six different uniques at 30 scrap each, plus whetstones and flux.
  - There were no unclaimed engineering or blacksmithing recipes at this tier, so neither shelf sells recipes.
- **The heart:**
  - **Hand over:** the Conclave's quartermaster in Eclipsed Taurajo sells seven enchanting recipes nobody else sells,
    and Velanthe's door swaps to the burning sprite (a landmark's new `later` list).
  - **Bury:** the seal crew in Bloodhoof sells the protection potions, a chromatic flask and six enchanting recipes,
    and the dig's spoil heaps swap to seal stakes.
- **Quests:** `tools/mulgore_act6_quests.py`, 17 of them. Every side of both choices pays an item level 68 pick of
  four. The kill path also gives Joost's Lamp (a keepsake), and the ledger is a quest item.
  - The miners and the capstone wait on either side of a choice through a new `requires_any_quests`.
  - Two new bounty elites (the Ridge Mother, and the Thing Under Bael'dun, Risen) and the Matriarch's loot are in
    `tools/build_mulgore_bounties.py`. The west's notices wait for the west road.
- **Bloodhoof, stage 4:**
  - On `mq6_a_full_town`: the palisade is patched (tau_palisade), there's a bank, and the market row in Eclipsed
    Taurajo fills.
  - The crafters' row and its trainers arrive when the miners come home.
- **Fits** (sim_quest_fight, 6 Dec 2026):
  - The Thing Under Bael'dun: 94% for an item level 66 party, 44% fresh.
  - Gazzik: 100% and 90%.
  - The Matriarch and the Ridge Mother are eased to about the rares' 82%.
