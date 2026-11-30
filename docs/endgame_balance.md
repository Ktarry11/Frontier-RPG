# The level-60 endgame balance pass (29 Nov 2026)

Kyle, 29 Nov 2026:

- "My goal is a game that is a challenge but not frustrating. New content requires buffs and proper skills or
  strategies... like you can't just get lvl 60 and steamroll raids and heroics. So a proper end game."
- "Crafting should matter, consumables should matter. Hell, not being an idiot and using CC should matter. Hard but not
  impossible. Brains and tactics and preparing makes it doable."
- "Once we get end game balanced only then will we do raids. Do consider we have a lot of crafting that can buff
  players. No reason to be shy."

Measured with `tools/sim_endgame.py`, a party of five at 60 through the real engine against every heroic boss. Mechanics
held by `tools/qa_endgame.py`.

## What was wrong

| Found | Effect |
|---|---|
| Heroic bosses at x1.3 health, x1.15 damage | A fresh 60 in blues with nothing else cleared **100%** of heroic bosses, 93% without a death, in about four turns a character. Nothing had time to matter. |
| One heroic multiplier for every dungeon | Lifted to 60, a 1-30 dungeon's boss had 28k health and hit for 30% of a geared tank an action; a native 51-60 boss had 36k and hit for 57%. The low dungeons' heroics were pushovers and the high ones walls. |
| No boss mechanic for crowd control | Bosses are immune to stuns (a friend's playtest, 23 Nov), a silence held one a turn, and Kick, Pummel and Counterspell were placeholders: no cast existed to interrupt. |
| Nine tank specs with no taunt | Warrior, Paladin, Druid, Bloodmage (Eternal), Guardian (Vanguard: Shield Challenge was built as a threat buff), Knight of Xoroth, Primalist (Mountain King), Reaper, Templar. Sticky aggro moves a boss once someone passes 110% of its target's threat, and a Rogue or Hunter out-threatened a tank in its x3 posture by the boss's eighth turn. |
| A taunt added a flat 500 threat a level | A long fight's damage dealers outgrew it, so a taunt didn't bring the boss back. |

And in the sims themselves (they had been measuring the wrong party): the tank never went into its posture (Defensive
Stance, Bear, Righteous Fury), party-wide abilities landed on their caster only (Fortitude buffed the priest; the combat
screen aims them at everyone), the consumable picker gave Hunters caster elixirs and tanks the damage flask and never ate
a meal, and a Druid buffed itself out of Bear Form.

## What changed

1. **Heroic bosses on one footing**: `tools/calibrate_heroic_bosses.py` writes `data/balance/heroic_bosses.json`, a
   health and damage factor per boss pulling each toward the median of its group (a run's last bosses against each
   other, everyone else against each other), keeping a little personality (keep 0.3, spread 0.85 to 1.2). Read by
   `world/difficulty.heroic_norm`.
2. **Heroic bosses have their own row**: `monster_difficulty.json` heroic -> boss, **health x5.75, damage x4.2**. Trash
   keeps the top-level row, **health x3, damage x5**: packs stay quick (5-6 turns a character) but hit hard.
3. **The wind-up** (`combat/windup.py`, Stage 3's first trick, on every heroic boss): every three of its turns a heroic
   boss spends one gathering its hardest hit, announced by name in the log and in foresight. Two party turns always
   pass before it can let go; then it hits the whole party for **half of each member's own health**, through armour
   (dodge and block can still save someone). Any stun, silence or kick breaks it, even though the boss shrugs off the
   stun itself, and Kick, Pummel, Gouge, Hammer of Justice and the rest are no longer refused on a winding boss.
4. **A taunt for every tank** (`tools/add_tank_taunts.py`), and **a taunt takes the top of the table**: the taunter's
   threat goes to 110% of the leader's and the enemy turns.

## Where it landed

Every heroic boss in a sample of 80, at 60. Careless: no crowd control, no potions. Plain: stuns whenever one is up,
never watches the boss. Smart: interrupts every wind-up it can, taunts back, saves its stuns on a boss for the wind-up,
drinks potions.

| Party | careless | plain | smart |
|---|---|---|---|
| fresh blues (60), nothing else | 2% | 5% | 36% |
| + class buffs | 2% | 8% | 45% |
| + elixirs, flask, food, drink, oil | 11% | 20% | 79% |
| + every slot enchanted | 18% | 25% | 86% |
| heroic gear (66), buffs | 4% | 8% | 68% |
| heroic gear + consumables | 16% | 30% | 89% |
| heroic gear + consumables + enchants | 26% | 39% | 92% |
| T1 (68 epics), everything | 40% | 44% | 96% |

So: playing well is worth thirty to sixty points, preparing is worth forty, heroic gear another twenty, and T1 makes
heroics easy (the raids are the next wall). A party that doesn't watch the boss can't buy its way through.

Heroic trash, three-monster packs: smart parties win 96-100% (a death in a pack now and then), careless ones lose
someone in about a third of packs and wipe now and then. Normal level-60 dungeons are unchanged and stay the gearing
step (a fresh 60 party clears them).

Boss fights run long: about 15-18 turns a character for a party in fresh blues, 12 in T1.

## Rerun it

    PYTHONPATH=. python3 tools/sim_endgame.py --content heroic --policies careless,plain,smart --sample 80
    PYTHONPATH=. python3 tools/sim_endgame.py --content heroic_trash,normal60 --configs fresh_buffed,fresh_prepared
    PYTHONPATH=. python3 tools/calibrate_heroic_bosses.py        # after a dungeon boss's kit changes
    PYTHONPATH=. python3 tools/qa_endgame.py

`--boss-health`, `--boss-damage`, `--heroic-health`, `--heroic-damage`, `--windup-power` and `--windup-every` try
other numbers without touching the file.

## Not done yet

- The skull zone and frontier zone heroics (68 and 69) aren't built; hidden places are untouched.
- Two hidden skull-zone bosses fail `tools/qa_dungeon_boss_turns.py` (passive 38-40%); they did before this pass.
- The eight new taunts need icons: sheet TT1, `docs/tank_taunt_icon_prompts.md`.
- More heroic tricks beyond the wind-up (Stage 3 of `docs/heroic_design.md`), and the raids, come after Kyle has played
  this.
