# What a raid is held to

Kyle, 23 Dec 2026: "100/10 peak raid design bro! No half ass boring shit". For players in item level 69 to 75 gear.

## A fight
- **A proper fight first.** Everybody plays their class the whole way through. "Gimmicks are fun in small phases. Like a phase
  where we must do x or y, not a whole fight like that."
- **One signature** that no other boss has, on top of the shared shapes in `combat/encounters/patterns.py`.
- **One short phase**, at 66% and 33% health, 2 to 6 of the boss's turns long (`RaidBoss.SHORT`, `combat/encounters/raid.py`). The
  boss stops, the party has one job, and there's a payoff for doing it and a price for not. No two bosses in a raid ask for
  the same job. A council (Corvane) or a gatekeeper (the Colossus, Kaedris) can go without.
- **Every ability has a point**: its damage, who it hits, how often, and what stops it. The Atlas text is written from the
  fight's own numbers (`ATLAS` on the class). No percentages of someone's health for heavy hits.
- Answers are things classes have: interrupts, dispels, defensives, heals, swapping targets. Nothing punishes one kind of
  magic with no way round it.

## The numbers (`tools/fit_raids.py`, saved in `data/raids/scale.json`)
- About **17 actions a member** at item level 69, 11 to 16 at 75. Ordinary packs take about 5.
- A careful party at 69 wins about 75% of tries at a raid's first boss and 35% at its last. At 72 it wins most of them, and
  at 75 nearly all. A careless party loses to nearly everything.
- **It swings every turn**, whatever else it does, at whoever it's fighting. Armor, dodging and blocking all count.
- **A warned hit goes through armor.** It can still be dodged, blocked, shielded or braced for.
- `HITS_CAP`: one missed interrupt hurts a lot. It doesn't kill everyone on its own. A boss that has to be harder than
  that gets there on its ordinary attacks.
- **Look at the numbers, not only the win rate.** The first fit won the right share of its fights with a swing that read
  123,136. Print the Atlas text and read it.

## A place
A raid map is held to `docs/place_standard.md`, and it has to be bigger and stranger than a dungeon: "They shouldn't look
identical to Dungeons". Its props are its own.
