# The level-60 endgame balance pass (29 Nov 2026)

Kyle, 29 Nov 2026:

- "My goal is a game that is a challenge but not frustrating. New content requires buffs and proper skills or
  strategies... like you can't just get lvl 60 and steamroll raids and heroics. So a proper end game."
- "Crafting should matter, consumables should matter. Hell, not being an idiot and using CC should matter. Hard but not
  impossible. Brains and tactics and preparing makes it doable."
- "Once we get end game balanced only then will we do raids. Do consider we have a lot of crafting that can buff
  players. No reason to be shy."
- "are all heroic bosses identical? Or are there ones that are more physical, more magical, different gimmicks? I think
  there should be a bit of a steady ramp in normals too. Lvl 60 Dungeons should still be a bit of a challenge, less
  than heroic but not a loot bag."

Measured with `tools/sim_endgame.py`, a party of five through the real engine against every dungeon boss. Mechanics
held by `tools/qa_endgame.py`.

## What was wrong

| Found | Effect |
|---|---|
| Heroic bosses at x1.3 health, x1.15 damage | A fresh 60 in blues with nothing else cleared **100%** of heroic bosses, 93% without a death, in about four turns a character. |
| One heroic multiplier for every dungeon | Lifted to 60, a 1-30 dungeon's boss had 28k health and hit for 30% of a geared tank an action; a native 51-60 boss had 36k and hit for 57%. |
| No boss mechanic for crowd control | Bosses are immune to stuns (a friend's playtest, 23 Nov), and Kick, Pummel and Counterspell were placeholders: no cast existed to interrupt. |
| Normal dungeons | An at-level party in level-appropriate blues won 99-100% of normal dungeon bosses from 25 to 60, nearly always without a death. |
| Nine tank specs with no taunt | Warrior, Paladin, Druid, Bloodmage (Eternal), Guardian (Vanguard), Knight of Xoroth, Primalist (Mountain King), Reaper, Templar. Damage dealers out-threatened a tank in its x3 posture by the boss's eighth turn. |
| A taunt added a flat 500 threat a level | A long fight's damage dealers outgrew it. |

And in the sims themselves: the tank never went into its posture, party-wide abilities landed on their caster only (the
combat screen aims them at everyone), the consumable picker gave Hunters caster elixirs and tanks the damage flask and
never ate a meal, a Druid buffed itself out of Bear Form, and Recklessness was used as a "defensive".

## What changed

1. **Heroic bosses on one footing**: `tools/calibrate_heroic_bosses.py` writes `data/balance/heroic_bosses.json`, a
   health and damage factor per boss pulling each toward the ordinary bosses' median (keeping a little personality),
   and a run's last boss to 15% above it. Read by `world/difficulty.heroic_norm`.
2. **Heroic rows**: bosses **health x5.75, damage x4.2** (heroic -> boss); trash **health x3, damage x5**.
3. **A trick for every heroic boss, matched to its kit** (`combat/boss_tricks.py`, assignments in
   `data/balance/heroic_tricks.json` from `tools/build_heroic_tricks.py`):

   | Trick | Who | What it asks | Bosses |
   |---|---|---|---|
   | **Wind-up** | the casters | Gathers its hardest spell (announced), lets it go on the whole party for set damage: 0.4 x T(L), where T(L) is a geared same-level tank's health. Normal mitigation applies, so stamina, armour and resistance all help. A stun, silence or kick breaks it, though the boss shrugs off the stun itself. | 116 |
   | **Crush** | the bruisers | Raises its hardest hit over whoever it's fighting, brings it down for 1.0 x T(L) on that one, through normal mitigation. Nothing interrupts it: brace (a defensive), top them up and shield them, or let dodge and block save you. | 85 |
   | **Affliction** | the ones that already lay curses, poisons, diseases or hexes | Marks two of the party with a damage-over-time of its own school, 0.05 x T(L) a turn, growing x1.4 if it lands again. Dispel it, which means bringing someone who can. | 68 |
   | **Two tricks** | a run's last bosses (the T0 token drops) | Its own trick and a second, the second coming round less often. | 9 |

   Party turns always pass before a wind-up or crush can land. Numbers: `monster_difficulty.json` heroic -> windup /
   crush / affliction.
4. **The normal dungeon ramp** (`monster_difficulty.json` dungeon_ramp, `world/difficulty.dungeon_ramp`): a normal
   dungeon's bosses and trash get harder as its level climbs, starting where the 10-25 band fades (28) and reaching
   x3.0 health / x2.7 damage on bosses at 60. From level 45 its bosses carry a gentle wind-up (set damage growing from 0.12 to 0.25 x T(L)), so a heroic isn't the first place a party meets one.
   `tools/calibrate_boss_damage.py` measures with the ramp off, so rerunning it doesn't fit the ramp back out.
5. **A taunt for every tank** (`tools/add_tank_taunts.py`), and **a taunt takes the top of the table**.
6. **Set damage, not percentages** (Kyle, 29 Nov 2026: "heavy hits are better as set damage, not percentages....
   otherwise gear is pointless", and "each tank is different bro. They have to be."). Every heavy hit is
   power x T(L) (`combat/windup.set_damage`, T from `combat/heal_formula.tank`), taken through normal mitigation.
   The armour bypass is gone. A better-geared party takes a smaller share; a plate tank takes less than a cloth healer.
7. **159 more bosses measured** (`tools/calibrate_boss_damage.py --missing`): the Gravity Foundry, the Ascendant Spire,
   the Hanging Deep, the Meridian Athenaeum and the rest that had no damage factor. No old factor changed;
   `heroic_bosses.json` was refitted after.
8. **Scripted encounters** for the pilot dungeons (the Broodspiral, the Meridian Athenaeum, the Gravity Foundry):
   `combat/encounters/`, design and results in `docs/memorable_dungeons_pilot.md`. A scripted boss loses the generic
   tricks above. The other dungeons follow in regional batches once Kyle has played the pilot.

## Where it landed

The tables below were measured before the switch to set damage (item 6) and the 159-boss calibration (item 7); the
pilot dungeons' own results are in `docs/memorable_dungeons_pilot.md`. Rerun before reading them as current.

### Heroic bosses (80 at random, party at 60)

Careless: no crowd control, no dispels, no potions. Plain: stuns whenever one is up, never watches the boss. Smart:
interrupts wind-ups, braces for crushes, dispels afflictions while nobody is dying, taunts back, drinks potions.

| Party | careless | plain | smart |
|---|---|---|---|
| fresh blues (60), nothing else | 12% | 4% | 28% |
| + class buffs | 15% | 11% | 41% |
| + elixirs, flask, food, drink, oil | 38% | 34% | 71% |
| + every slot enchanted | 36% | 36% | 82% |
| heroic gear (66), buffs | 20% | 19% | 56% |
| heroic gear + consumables | 44% | 41% | 88% |
| heroic gear + consumables + enchants | 40% | 45% | 89% |
| T1 (68 epics), everything | 57% | 64% | 98% |

By trick (every heroic boss, fresh or heroic gear with consumables): wind-up careless 4% / smart 85%; curse
affliction 77% / 93%; disease 83% / 100%; magic 47% / 55% (only the priest can cleanse it, so the healer is torn);
poison 67% / 67% (the standard party has no poison cleanse: bring one); crush 71% / 81%; last bosses 6% / 61%.

Heroic trash, three-monster packs: a careful party wins 94-96% (a death now and then), a careless one 90-92% and loses
someone in about a third of packs.

### Normal dungeons (every boss, party at the boss's own level)

| Levels | careful, greens | careful, blues | careless, greens | careless, blues |
|---|---|---|---|---|
| 10-24 | 91% | 95% | 85% | 95% |
| 25-39 | 100% | 100% | 100% | 100% |
| 40-49 | 88% | 94% | 69% | 88% |
| 50-54 | 100% | 100% | 77% | 83% |
| 55-57 | 71% | 79% | 57% | 57% |
| 58-60 | 74% | 77% | 47% | 42% |

Deaths climb with the levels (a careful party gets through 25-39 without one 95% of the time, 58-60 under half the
time). Normal trash stays safe to pull: wins every time, the odd death from 50 up. So: normals ramp, the top ones ask
for attention, and they stay well below heroic (a careful party in blues: 77% normal against 41% heroic).

Boss fights run long: heroics about 15 turns a character, top normals about 10.

## Rerun it

    PYTHONPATH=. python3 tools/sim_endgame.py --content heroic --policies careless,plain,smart --sample 80
    PYTHONPATH=. python3 tools/sim_endgame.py --content normal,normal_trash,heroic_trash --configs green_buffed,fresh_buffed
    PYTHONPATH=. python3 tools/calibrate_heroic_bosses.py        # after a dungeon boss's kit changes
    PYTHONPATH=. python3 tools/build_heroic_tricks.py            # the same
    PYTHONPATH=. python3 tools/qa_endgame.py

`--boss-health`, `--boss-damage`, `--heroic-health`, `--heroic-damage`, `--windup-power`, `--windup-every` and
`--ramp '<json>'` try other numbers without touching the file.

## Not done yet

- The skull zone and frontier zone heroics (68 and 69) aren't built; hidden places are untouched.
- Older QA that was already failing before this pass: `qa_dungeon_boss_turns` (two hidden skull-zone bosses),
  `qa_hidden_zones` (expects the hidden rows from before 27 Nov) and `qa_low_level_difficulty` (expects the band from
  before 26 Nov). Hidden tuning wasn't touched.
- The eight new taunts need icons: sheet TT1, `docs/archive/tank_taunt_icon_prompts.md`.
- Heroic-only spice bosses (Stage 3 of `docs/heroic_design.md`), and the raids, come after Kyle has played this.
