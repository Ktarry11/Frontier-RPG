# The Unmapped: affixes, curses and loadout blessings (v3, approved by Kyle, 11 Dec 2026)

Status: approved lists, nothing built. Numbers are starting points for tuning.

Picked from Rafa's first draft and Kyle's extra-ideas doc ("We can use what's actually possible but not all"). Affixes now roll per run, so the pool is bigger: **25 affixes in four tiers**. Curses stay at 20 and blessings at 40, plus two milestone systems.

Rules every entry passes:
- It works with the turn meter (combat/turn_meter.py). Nothing assumes a fixed turn order or positioning.
- It has a real answer in the game: CC, interrupts, cleanses, healing reduction, wind-up warnings (combat/windup.py), or kill order.
- It doesn't shut down a class, role or damage school.
- Nothing is named after archives, records or catalogues, because those would hint at Theodoric before prestige.

---

## A. Affixes

### How they work
- **[Kyle]** Affixes are **rolled fresh every run**. No two runs through the same depths have to share them.
- **[Kyle]** A run's affixes **stay for the whole run**. The number of slots grows with depth, **up to 5**.
- **[Kyle]** When a new slot opens at a checkpoint, **each path door offers a different affix for it**. Picking a door picks which affix you add.
- **[Kyle]** **Four tiers**. Deeper slots draw from nastier tiers, and **the 5th slot draws only from a special pool**.
- **[Kyle, confirmed]** Slot depths and tiers on the level-60 track:

  | Slot | Opens at | Draws from |
  |---|---|---|
  | 1 | depth 5 | Mild |
  | 2 | depth 40 | Mild or Nasty |
  | 3 | depth 90 | Nasty or Vicious |
  | 4 | depth 140 | Vicious |
  | 5 | depth 200 | Seam-touched (special pool) |

- **[Kyle, confirmed]** A run started at a checkpoint rolls every slot already open at that depth, and shows them before you go in. Later slots are picked at the doors as usual.
- **[Kyle, confirmed]** The levelling track uses the same slots at half the depths (slot 1 at 5, then 20, 45, 70), and has no 5th slot.
- An affix can't roll twice in one run, and pairs that undo each other never roll together.

### Mild (unlocked from the start)
| Affix | What it does | Answer |
|---|---|---|
| **Fortified** | Trash has +30% health and hits 15% harder. | CC, AoE, interrupts. |
| **Tyrannical** | Bosses, rares and elites have +30% health and hit 15% harder. | Save cooldowns for the end. |
| **Overgrowth** | Every 3 turns, the healthiest enemy regenerates 5% of max health. | Focus fire; healing reduction. |
| **Predator's Instinct** | Enemies deal 20% more to whoever has the most health right now. | Rotate defensives; tanks earn their keep. |
| **Desperate Measures** | Enemies under 30% health deal 25% more and fill their turn meter 15% faster. | Finish them quickly; stuns. |
| **Hollow Chests** | Some end-of-depth chests are mimics: an elite fight that drops double loot. | Inspect a chest (one turn) to reveal it. |

### Nasty
| Affix | What it does | Answer |
|---|---|---|
| **Bursting** | Each trash death puts a stacking Burst on the party: 3% max health a turn for 3 turns. | Spread kills; heals over time. |
| **Sanguine Rot** | Dying trash leaves a rot for 3 turns: enemies heal 5% a turn, allies lose 2%. | Kill the last mob fast; cleanses. |
| **Sea-Pressure** | Each party member's highest-cost ability costs 25% more. | Regen, cheaper rotations, drinks. |
| **Mulgore Dark** | A killed enemy has a 20% chance to stand back up once at 30% health. | Holy or shadow finishers; AoE cleanup. |
| **Mimicry** | One marked enemy per pull copies the last ability used on it, at 50%. | Vary the opener; kill or CC it first. |
| **The Last Laugh** | The last enemy standing in each trash pull deals 50% more. | Save a stun or interrupt for it. |
| **Reprisal** | Each enemy hits back once for 20% of the first ability used on it. | Open with DoTs, pets or defensives. |
| **Blood Price** | Each ability that costs mana or energy also costs 2% max health. | Efficient rotations; healing. |

### Vicious
| Affix | What it does | Answer |
|---|---|---|
| **Parasites** | One party member starts each fight infected. After 3 turns it deals 15% max health and jumps to someone else. | Cleanse it, or end the fight first. |
| **The Collector** | Each enemy death gives every surviving enemy +5% damage, up to 5 stacks. | Kill the dangerous ones first. |
| **Gravebound** | The first enemy killed each fight gives 15% of its remaining health to the strongest survivor. | Kill order; execute effects. |
| **Soulbound** | The two strongest enemies share 25% of the damage they take. | Focus them together. |
| **The Witness** | The first ability each party member uses in a fight is remembered, and an enemy copies it later at 50%. | Lead with something harmless. |
| **Dread** | When a party member dies, every enemy recovers 10% of max health. | Prevent deaths; battle resurrection. |

### Seam-touched (5th slot only)
The strangest ones, only from depth 200.
| Affix | What it does | Answer |
|---|---|---|
| **Phasing** | Each turn, one enemy phases out and can't be targeted or hurt until its next turn. | DoTs tick through it; AoE. |
| **Time Skip** | Every 5th turn, all cooldowns on both sides jump forward 1 turn. | Plan for enemy big cooldowns arriving early. |
| **The Unending** | Every 5 turns, the lowest-health enemy restores 10% of max health. | Commit to kills rather than spreading damage. |
| **Fractured Time** | Every 4th turn, everyone's turn meter is shuffled. | Don't build plans that need a fixed order. |
| **Unstable Magic** | Every 3rd spell cast by either side triggers a random surge: damage, healing or a burst of mana or energy. | Ride it; some surges help. |

Not used:
- **Sandstorm** punishes ranged and casters only.
- **Mana Leak** punishes healing itself.
- **False Resurrection** repeats Mulgore Dark.
- **Unstable Ground** overlaps The Collector.
- **Mislabelled Doors** clashes with doors showing affixes.

## B. Curses (20)

Offered between depths, optional. A curse lasts the rest of the run or until a wipe, and curses stack.

Payouts follow one scale:
- minor: +10 to 15%;
- moderate: +20 to 30%;
- significant: +35 to 45%;
- severe: +50 to 60%, or a unique reward.

| # | Curse | What it does | Pays |
|---|---|---|---|
| 1 | **of the Long Walk** | No rest between depths; health and mana carry over. | +25% Fragments |
| 2 | **of Thin Air** | −10% maximum health. | +15% Fragments, +3% gear |
| 3 | **of the Unwelcome Guest** | An extra elite joins every end encounter. | +30% Fragments, +5% gear |
| 4 | **of Empty Pockets** | No consumables for the rest of the run. | +35% Fragments |
| 5 | **of the Stranger's Face** | Enemies come from the stranger pool at any depth. | +15% Fragments, double rare prop chance |
| 6 | **of Slow Hands** | Every cooldown is 2 turns longer. | +25% Fragments, +3% gear |
| 7 | **of the Broken Compass** | Path doors are hidden; you pick blind. | +10% Fragments, +5% gear |
| 8 | **of Echoes** | Each boss returns as an echo on the next depth at 50% health. | +25% Fragments, double boss loot rolls |
| 9 | **of Fraying** | Each depth, one random loadout blessing is switched off. | +20% Fragments |
| 10 | **of No Quarter** | Healing received −15%. | +30% Fragments, +4% gear |
| 11 | **of the Unbanked** | The next checkpoint doesn't bank; you have to reach the one after. | +45% Fragments, +6% gear |
| 12 | **of the Twin Affix** | Your next affix slot opens now, rolled from the next tier up. | +35% Fragments, +5% gear |
| 13 | **of Mute Steel** | Weapon and trinket procs are off. | +25% Fragments, +4% gear |
| 14 | **of Old Blood** | Every enemy is one level higher. | +25% Fragments, +4% gear |
| 15 | **of the Broken Oath** | Recruit traits are off for the run. | +40% Fragments, +5% gear |
| 16 | **of the Red Thread** | Whoever has dealt the most damage is marked; enemies deal 20% more to them. | +25% Fragments, +4% gear |
| 17 | **of the Empty Throne** | Bosses gain one extra random affix from your unlocked tiers. | +40% Fragments, +5% gear |
| 18 | **of the Hollow Party** | One random party member starts every fight with all abilities on cooldown. | +30% Fragments |
| 19 | **of Withering** | Maximum health −2% after every depth, **capped at −20%**. | +40% Fragments, +5% gear |
| 20 | **of Inheritance** | Each boss inherits one random ability from the boss before it. | +50% Fragments, a guaranteed rare prop at the next checkpoint |

Left out:
- **Silent Shrine, Hungry Ground, Glass Bones and Last Light** are weak or overlap with others.
- **Tithe** is fiddly next to the Unbanked curse.
- **Crowd** repeats Unwelcome Guest, and **Double** repeats Inheritance.
- **Forsaken** has a name clash and is too punishing.
- **Nameless** only hides UI.
- **Blood Oath and Unseen** remove the readable answer.
- **Devourer** could disable a weapon and brick a class.
- **Unfortunate** is a coin flip with no play in it.
- **Repetition** fights class rotations.
- **Unquiet Dead** repeats Mulgore Dark.

---

## C. Loadout blessings (40)

Pick up to 5 before a run. Each is bought once with Fragments, kept, and upgraded from rank 1 to 5 with Fragments plus spoils. They affect the whole party, recruits included. Values are shown as rank 1 → rank 5.

### Party stats (10)
| # | Blessing | Effect |
|---|---|---|
| 1 | **Waymaker's Bread** | +4% → +12% Stamina |
| 2 | **Inkwell Draught** | +3% → +10% spell power and healing |
| 3 | **Whetstone Oil** | +3% → +10% attack power |
| 4 | **Cartographer's Patience** | +2% → +6% hit chance |
| 5 | **Steady Lantern** | +2% → +6% critical chance |
| 6 | **Iron Rations** | +5% → +15% armour |
| 7 | **Spring of the Clearing** | +10% → +30% mana and energy regeneration |
| 8 | **Thick Hide Salve** | −3% → −9% physical damage taken |
| 9 | **Warding Chalk** | −3% → −9% magic damage taken |
| 10 | **Quickstep Tincture** | Every fight starts with +10% → +30% of a turn already on everyone's meter |

### Run economy (9)
| # | Blessing | Effect |
|---|---|---|
| 11 | **Surveyor's Satchel** | +8% → +25% Charted Fragments |
| 12 | **Scavenger's Eye** | +5% → +15% spoil drop chance |
| 13 | **Lucky Pin** | +1% → +4% gear chance (added to normal rates) |
| 14 | **Pathfinder's Knot** | Path doors show their end type 1 → 3 depths ahead |
| 15 | **Trophy Hook** | +5% → +20% rare prop chance from end encounters |
| 16 | **Merchant's Whistle** | A travelling merchant waits at 1 → 3 checkpoints per run |
| 17 | **Curse-Eater** | Curses pay +5% → +20% more |
| 18 | **Hidden Passage** | 5% → 20% chance of an extra path door after a depth |
| 19 | **Preservation** | 5% → 20% chance a consumable isn't used up |

### Combat and mechanics (15)
| # | Blessing | Effect |
|---|---|---|
| 20 | **Second Wind** | The first party member to die is revived at 10% → 40% health. **Once per 5 depths** (resets at each checkpoint). |
| 21 | **Head Start** | Every depth starts with long cooldowns 1 → 2 turns ready |
| 22 | **Opening Volley** | The party's first action each pull deals +10% → +40% |
| 23 | **Last Stand** | Below 20% health, a party member takes 10% → 30% less damage |
| 24 | **Cleansing Bell** | Every 5 → 3 turns, one harmful effect is removed from each party member |
| 25 | **Interrupting Shout** | Once per pull, the first enemy wind-up is interrupted (rank 5: twice) |
| 26 | **Shared Burden** | 5% → 15% of damage to the lowest-health ally is spread across the party |
| 27 | **Echo Strike** | 3% → 10% chance an ability without a cooldown repeats at 50% strength |
| 28 | **Steady Footing** | Immune to the first stun or fear each pull (rank 5: first two) |
| 29 | **Affix Ward** | One affix of your choice in the run is 20% → 60% weaker (chosen when it's added) |
| 30 | **Bloodless Clearing** | Killing a whole pack restores 3% → 10% health and mana |
| 31 | **Executioner's Mark** | +5% → +20% damage to enemies under 25% health |
| 32 | **Arcane Reservoir** | Overhealing becomes an absorb shield, up to 3% → 10% of maximum health |
| 33 | **Rallying Cry** | The first time the party's health drops below 50% in a fight, everyone takes 5% → 15% less damage for two turns |
| 34 | **Deep Reserves** | Once per fight, a party member below 20% mana or energy gets 10% → 30% back |

### Recruits (5)
| # | Blessing | Effect |
|---|---|---|
| 35 | **Campfire Stories** | +10% → +40% bond gained from depths |
| 36 | **Old Friends' Rhythm** | Recruit trait cooldowns are 1 → 3 turns shorter |
| 37 | **Shoulder to Shoulder** | Each recruit in the party gives the others +1% → +3% damage and healing |
| 38 | **Settler's Charm** | Settlers who were in the run get +5% → +20% happiness for a few market days |
| 39 | **Called Back** | A recruit who dies is revived at the end of the pull at 10% → 30% health. **Once per recruit per depth.** |

### Affix counter (1)
| # | Blessing | Effect |
|---|---|---|
| 40 | **Gravekeeper's Seal** | Enemies that stand back up (Mulgore Dark) return with 10% → 50% less health |

Left out:
- **Brave Face:** Unmapped wipes already don't count toward walkouts.
- **Fieldmedic's Kit and Stubborn Roots** are thin stat sticks.
- **Second Look, Shrine-Keeper's Token, Insurer's Seal, Relic Hunter, Collector's Instinct, Fortune's Debt, Merchant's Favour, Forgotten Knowledge and The Old Map** overlap with the economy nine.
- **Chain Reaction** (resetting the shortest cooldown is nothing) and **Calculated Risk** (almost nothing costs 30% of a pool) are too weak.
- **Opener's Advantage, Predator's Mark, Martyr's Resolve, Last Word, Shared Knowledge, Blood Harvest and Grave Robber** are sound and wait for a pool expansion.
- **The other affix-specific counters** answer affixes that aren't in the 12, and Affix Ward covers the general case.

---

## D. Milestone systems

**Nemesis (kept).** At each checkpoint depth (every 5), one enemy you fought earlier in the run can return as a Nemesis:
- it has more health and damage, plus one extra ability;
- it carries a name tag so you recognise it;
- beating it gives extra spoils.

**Convergence (kept).** At depths 50, 100, 150 and every 50 after, two affixes **in that run's set** merge for that one depth into a stronger version. Examples:
- Bursting + Fortified: harder trash whose deaths burst harder.
- Tyrannical + Mulgore Dark: bosses can rise once at 30% health.
- Sanguine Rot + The Collector: deaths heal the survivors and stack their damage.

The merge is a milestone event, not a permanent increase.

**Parked:**
- **Escalation:** punishing clean play feels backwards.
- **The Unfamiliar:** swapping a character's most-used ability can take a healer's only real heal.
