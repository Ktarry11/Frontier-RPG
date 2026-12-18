# Boss mechanics playbook: WoW and FFXIV mechanics, tailored to Frontier

Kyle, 18 Dec 2026: "Why not at some point do a deep dive in wow or FF style boss mechanics and then tailor to our
game". Written during the dungeon audit, before the level 40+ dungeons, because the audit's open list
(docs/encounter_rollout.md, NEEDS FIXING) keeps landing on the same problem: a fight whose answer is something the
party does anyway.

## 1. What the audit found is wrong with the fights that don't work

Four failure shapes cover nearly the whole open list.

1. **The answer is already in the rotation.** A taunt (tanks throw it anyway), keeping a DoT up, hitting the boss to
   free a captive, healing the tank. Careless play gives the answer by accident, so the mechanic tests nothing.
2. **Tank-only pressure.** All the danger lands on one person, and a healer keeps one target up indefinitely. The
   Heartrot Queen and Topper Kezzik stayed trivial on heroic at +160% damage.
3. **The answer costs more than it saves.** Holding melee through Thornjaw's Thorn-Hide doubles the fight's length;
   decursing Fenris costs turns his curse never repays. Careful play scores worse than careless.
4. **The skip costs a member, not the fight.** Kresh, Rethilgore, Aldric: careless parties lose one person to the warned
   hit and the other four finish the boss.

The fix in every case is the same principle, and it's the one WoW and FFXIV design around:

> **A real answer costs something (an action, a cooldown, a position), and skipping it costs the whole party.**

## 2. The families

**No breaks or staggers** (Kyle, 18 Dec 2026). Nothing here gives a boss a shield gauge that knocks it out of its
turn when broken.

Each family: where it comes from, what it actually tests, how it works in Frontier's turns and two rows, which class
tools answer it, and whether the engine has it (`M(kind)` in combat/encounters/patterns.py) or needs it.

### Damage you prepare for

**Tankbuster** (both games). A huge, warned hit on the tank; tests cooldown timing.
Frontier: `blow` at the tank. Answer: a tank defensive, or a healer's shield on the tank. *Have it.*
Its weakness is failure shape 2. Use it as one part of a fight, never the whole fight.

**Shared / spilling tankbuster** (FFXIV's tank stack, WoW's cleaving tank hits). The hit is too big for the tank alone,
or it spills onto whoever stands near.
Frontier: the warned blow hits the tank, and if the tank isn't braced the excess carries through to the rest of the
front row. Answer: the tank braces, or the front row's melee step back for the turn. *Needs a `spill` option on
`blow`.* This is the cure for tank-only pressure: an unanswered tank hit becomes party damage.

**Vulnerability stacks / tank swap** (WoW's classic swap debuff). Each hit leaves the tank taking more; at N stacks
the next hit is lethal unless the stacks are dropped.
Frontier has one tank, so the swap becomes an *external save*: at N stacks, the healer or a support (a paladin's
blessing, a priest's shield, a druid's bark) has to spend a turn on the tank, or a second plate wearer taunts for one
turn. Answer: a specific support action at the right moment. *Needs a `vuln` kind.*

**Raid-wide burst** (both games). A warned blast on everyone; tests the party's defensives and healer cooldowns.
Frontier: `soak` already shrinks for everyone braced. Make the careless cost real: unbraced, it leaves a healing
debuff so the next turns are lethal. *Have it (soak); add an aftermath option.*

**Stack marker** (FFXIV). One marked player takes a hit split among everyone standing with them.
Frontier: rows are our positions. A marked ally takes the hit divided among everyone in their row; alone, it's lethal.
Answer: the row stays together (nobody swaps away), or the marked one swaps into the crowded row. *Needs `stack_row`.*

**Spread marker** (FFXIV). Several marked players; anyone sharing a row with another marked player takes double.
Answer: marked players split across the two rows (a row swap). Careless parties never move. *Needs `spread_row`
and the Step Forward / Step Back action (section 5).*

### Things you must do with an action

**Tower / body check** (FFXIV towers, WoW soak circles). A tower appears; someone must stand in it, or it explodes on
everyone.
Frontier: a tower is a turn-long object one party member *holds* by spending their action on it (an "Answer the
Tower" button, or any defensive used while targeting it). Unheld, it detonates on the party. It costs a careful party a
real action, which is exactly the trade the audit was missing. *Needs a `tower` kind and a target-able object.*

**Interrupt priority** (WoW Mythic+). Several casters cast at once; the party has to choose which to stop.
Frontier: two or three adds begin casts on the same turn, each a different threat (a heal on the boss, a party nuke, a
fear). There aren't enough interrupts for all of them. *Can build from `cast` on adds; needs per-add casts.*

**Interrupt with a cost** (WoW). Interrupting spawns an add, or empowers the next cast.
Frontier: the party chooses between the cast landing and an add to kill. Makes "spam interrupt" a decision.

**Dispel timing** (WoW's Unstable Affliction). Dispelling too early backfires on the dispeller or splashes the row.
Frontier: a debuff that must be dispelled, but only once it has ticked twice (warned), or only after its carrier swaps
to the empty row. Careless parties never dispel; careful ones must dispel *well*. *Needs a `dispel_timed` option on
`stack`/`spread`.*

**Bomb / timed debuff** (both games). A debuff that explodes on its carrier's row when it expires.
Frontier: the carrier moves to the other row before it pops, or a dispel defuses it early at a cost. *Needs `bomb`.*

**Tether** (FFXIV, WoW Mythic). Two players linked; damage to one copies to the other, or the link grows until
broken.
Frontier: a tether between two allies; it breaks if they're in different rows, or with a magic dispel on either.
Unbroken, each boss turn hurts both harder. *Needs `tether`.*

### Who you hit, and when

**Add priority / kill order** (WoW add fights). Several adds with different jobs; the order you kill them in
decides the fight.
Frontier: mixed adds in one wave (a healer that mends the boss, a shielder, a bruiser), with the hint naming the right
order. Careless rotations hit the boss; careful parties clear the healer first. *Have `adds`; needs mixed waves.*

**Council** (WoW). Two or three bosses that empower each other; killing one buffs the others.
Frontier: kill them evenly, or in a set order, or the survivors enrage. A natural fit for twins and trios.
*Needs a council base.*

### Pressure on the clock

**DPS check / soft enrage** (WoW). Harder every turn past a point. *Have it (`timer`).* Works; careless parties
lose to it only when they stall, so pair it with something that makes careless parties stall.

**Healing check** (WoW healer encounters). A stretch of heavy, rising party-wide damage that only a well-run healer
with consumables survives. Frontier: an intermission of several turns where the boss is untargetable and the party
only has to live. Makes potions, healer cooldowns and support buffs the whole answer.

**Positional cleave** (both games). Frontal cones and tail swipes. Frontier: the front row is the cone. A warned
"turns to face the back row" moves the danger. *Have `row`.*

**Knockback** (both games). Frontier: the front row is shoved into the back row for a turn; melee can't attack until
they step back in. Answer: the tank braces (anchors) or the party accepts losing melee turns. *Needs `shove`.*

**Gaze / look away** (FFXIV). Acting at the boss during the gaze turns hurts you. Frontier: `reflect` and `hold`
already do this. *Have it.*

## 3. Rules for making an answer real in Frontier

1. **The answer must not be in the rotation.** If the class AI would do it without being told, it isn't an answer.
   Interrupts, dispels, row swaps, held actions, tower holds and external saves qualify. Taunts, DoTs, single-target
   heals and hitting the boss don't, on their own.
2. **Skipping it hits the party, not one person.** A missed answer spills, splashes, empowers or explodes on the group.
3. **Answering it costs a real action, but less than skipping it.** If careful play is slower than careless play,
   the numbers are wrong.
4. **One family per boss per dungeon.** The audit's rule stands: no answer repeats inside a dungeon. The families
   above give enough room for that through level 60.
5. **Warnings stay subtle** (Kyle, 11 Dec 2026). The warning bar says what's coming; the Atlas says what to do.
6. **Heroic adds a family, not only numbers.** Kyle wants heroic to keep the normal mechanic and add one.
7. **The sea's five sit above heroic** (Kyle, 18 Dec 2026): two or three families at once, and less room for error.

## 4. The open list, mapped

| Fight (open-list reason) | Family that fixes it |
|---|---|
| Heartrot Queen, Topper Kezzik, Vek'tar, Zul'gar, Jen'shala, the Second Copy (tank-only) | Spilling tankbuster or vulnerability stacks with an external save |
| Sable, Satyr Warlord, Grevan, Quaile (a taunt) | Tether (the hounds tether the healer; a row swap or dispel breaks it) or interrupt priority on the pack |
| Old Hissfang, Gnash, Breach-Queen, Gelihast, Halbrecht, Krrik, Rakjan, the Scriptor, Ghamoo-ra's shell (hurt to free) | The hold becomes a channel to interrupt, or a healing absorb on the captive that the healer fills to pull them out |
| Verdan (keep a DoT up) | Dispel timing or bomb: his bark is something the party must time, not maintain |
| Thornjaw, Halmgar, Perenolde, Fenris (answer costs more than it saves) | Shorter windows and a party-wide skip cost; Fenris's curse becomes a bomb |
| Kresh, Rethilgore, Aldric, the Keeper, Kelris (costs a member) | Spilling tankbuster (Kresh, Rethilgore, Aldric), interrupt with a cost (the Keeper), dispel timing (Kelris) |
| Ermina Vael, Fallen Champion, Ironspine, Blind Hunter and others with no separation | Looked at one by one; most fit tower or stack/spread rows |

## 5. What it takes to build

**Engine** (combat/encounters/patterns.py and base.py):

- New `M` kinds: `tower`, `tether`, `bomb`, `stack_row`, `spread_row`, `vuln`, `shove`, `absorb_heal`.
- New options on existing kinds: `spill` on `blow`, `aftermath` on `soak`, `dispel_timed` on `stack` and `spread`.
- A small `council` base for multi-boss fights.

**Player-facing:**

- **A Step Forward / Step Back action.** Checked 18 Dec 2026: rows are fixed per class (entities/party.py
  DEFAULT_ROW_BY_CLASS), and only two recruits' personal abilities ever move anyone (Shift Change and Bringing the
  Herd Down, through the forced_front / forced_back effects in combat/rows.py). Every row family above (stack, spread, bomb, tether,
  spilling tankbuster, shove) needs a general one-action row change. It can reuse those same two effects.
- An "Answer the Tower" action, and towers as targetable objects in the combat UI.
- Tether lines drawn between allies.

**Sim** (tools/sim_viability.py): a smart-party hint for each new family (`hold_tower`, `swap_row`, `save_tank`,
`heal_out`); the careless party ignores all of them. That keeps the sim honest, the way the careless-party change on
17 Dec did.

**Order:**

1. Engine and sim support for `spill`, `vuln`, `tower` and `absorb_heal`. Those four cover most of the open list and
   need no row action. Then the row action and the row families.
2. Refit the open-list fights.
3. Use the full set on the level 40+ dungeons the audit still has ahead.
4. Then the sea's five.
5. Then raids, which deserve the stacked versions (several families at once).

### Built, 18 Dec 2026

Kyle: "If we have some good mechanics, let's build them so we can slowly introduce some". In
combat/encounters/patterns.py, the sim (tools/sim_viability.py smart party) and the Atlas text
(tools/build_atlas_abilities.py):

| Kind / option | Write it as | Answer the smart party gives |
|---|---|---|
| `slow` | `M("slow", "Grave Lull", power=(40, 50), turns=(4, 5), dispel="curse", at="healer")` | dispel it |
| `doom` | `M("doom", "Last Rites", turns=(3, 3), power=(0.8, 1.0), spill=(0.4, 0.5))` | dispel it, or brace on the last turn |
| `vuln` | `M("vuln", "Weight of Years", every=(2, 2), per=(0.1, 0.15), cap=(4, 4), power=(1.0, 1.4), spill=(0.5, 0.6))` | someone else shields or guards the tank at one short of the cap |
| `absorb` | `M("absorb", "Shrouded in Grief", fill=(0.25, 0.3), turns=(4, 4), burst=(0.6, 0.7))` | the healer heals the captive free |
| `spill=` on `blow` | `M("blow", ..., spill=(0.5, 0.6))` | the target braces |
| `punish=` on blow, doom, vuln, absorb | `punish=(10, 15)` (percent points per miss) | answer it; every miss is a permanent boss stack |

Units: `per` on vuln is a fraction (damage_taken_pct), `punish` is percent points (damage_dealt_pct), `power` on slow
is Haste points. Engine pieces that came with it: healing absorbs in Character.heal (`heal_absorb` on any effect), and
a floor on turn speed (a quarter of normal) so no slow can freeze anyone.

Tested on Lady Ermina Vael (level 30s, normal, 8 to 12 fights each), each mechanic alone on top of her own timer.
These are the mechanics working, not tuned numbers:

| Mechanic | Careless | Smart | What happened |
|---|---|---|---|
| none (baseline) | 12/12 | 12/12 | |
| slow | 7/12 | 11/12 | |
| doom | 4/8 | 7/8 | careless: 15 of 17 dooms landed; smart: 8 of 18 |
| vuln | 10/12 | 11/12 | careless crushed 13 times; smart covered the tank 14 times, crushed 0 |
| absorb | 3/8 | 6/8 | smart heals some captives free; one healer can't always keep up |
| spill blow | 4/12 | 6/12 | power 1.6 was too high to be fair; tune per boss |

Found on the way: the `timer` kind counted the boss's turns a second time, so every timer boss enraged at half its
`after` and its other mechanics only saw even turns (an odd `first` never fired at all). Fixed; the timer has its own
count now.

Added later on 18 Dec (Kyle: "teach the sim walls"):

| Kind / option | Write it as | Answer the smart party gives |
|---|---|---|
| `thorns=` on `wall` | `M("wall", "Ledger Closed", power=(-0.6, -0.7), turns=2, thorns=(0.25, 0.3))` | stop hitting the boss: hit adds if any, else heal |

A plain wall only slows the kill, and the smart party had no rule for it, so walls tested nothing. With `thorns=`, every
attack that lands on the walled boss hits the attacker back (arcane by default; physical spikes vanished into plate,
0 a hit). Opt in: the 46 walls already in the game are unchanged. First use: the Tallyman went from 12/12 both ways to
careless 3/16, smart 14/16.

Also found: the scheduler started one new mechanic a boss turn and DROPPED anything else due that turn (or any turn a
telegraph landed or a held cast went off), so a mechanic whose cycle met an earlier one's never ran. A static count
found 166 of 1,571 mechanic slots on 94 bosses that never fired (many heroic twists). Due mechanics now queue and start
in order. Re-simming Mazthoril and Darkwhisper under the queue moved most bosses by a fight or so.

Not built yet: towers (need a targetable object in the combat UI), tether, bomb, stack/spread rows and shove (need the
Step Forward / Step Back action), Stop, boss Frenzy that Purge strips (needs the sim to purge), council base, energy
bar, turn manipulation.

## 6. Ideas from Kyle's audit doc, sorted for Frontier

Kyle sent "Turn-Based Encounter Mechanics Audit" (FF, Dragon Quest and WoW translated for five characters, 18 Dec
2026) and asked for the ideas that fit, with breaks and staggers left out. He also said, the same morning: "We can add
new systems too bro". Checked against the engine the same day: purges exist (shaman, priest), so do Intercept and
Vigilance (redirects), Pain Suppression and Guardian Spirit (external saves), in-combat revives, and a turn timeline on
the combat screen (combat/turn_meter.py timeline()).

**Ready now (the engine has the pieces):**
- *Status bait combos* (Seymour Flux's Zombie then Full-Life): a harmless mark, then a follow-up that punishes it,
  such as a "Grave-Touched" mark followed by a holy nova that kills anyone still marked. The puzzle is the sequence.
- *Marked execution*: the boss marks the lowest-health or highest-damage member and strikes a turn later. Answers:
  heal them above someone else, shield, Intercept or Vigilance, stun.
- *Buff purge timing* (Disruptive Wave): a visible purge on a fixed cadence. Buff right after it, not before.
- *Boss self-buffs you purge*: an enrage or a ward that a shaman's Purge or a priest's dispel strips, or the party
  survives through mitigation instead.
- *Healer adds, commander auras, death effects, enrage-on-ally-death*: proper kill-order puzzles in one wave.
- *Interrupt priority across several casters, and uninterruptible casts weakened another way.*
- *Last-attacker counters and "Soul Ledger" marks* (the top damage dealer gets marked): spread damage or protect them.
- *Damage reflection cycles*: physical, then magic, then whatever was used last.
- *Clone ambiguity*: one real body among copies, told apart by behaviour.
- *Sapper countdown and bomb soak*: a mark that explodes unless cleansed, shielded or intercepted.
- *Mistake-driven enrage*: every missed interrupt or unkilled add is a permanent boss stack. Clean play keeps it
  flat. Fixes failure shape 4 neatly.

**New systems worth building:**
- *Healing absorb* (`absorb_heal`, section 5): a debuff that eats healing before health returns. Fixes the "hurt to
  free" captives.
- *Turn manipulation*: delay a boss's next turn, pull an ally's earlier, and bosses that steal or reverse turns
  ("The Borrowed Turn", "The Hourglass Beast"). The timeline already shows the order, so the player can read it.
- *Energy bar*: the boss fills a meter per action and fires a major attack at 100. Adds feed it; killing them or a
  drain slows it.
- *Council base*: shared health, simultaneous defeat, dead members leaving an aura, the last one inheriting the rest
  (the Bone Parliament).
- *Encounter devices*: a valve, a cannon, a ward rune the party spends an action on. Towers are one of these.
- *Boss memory*: resists the damage category used most, or counters the repeated action ("Memory Tax"). Rewards
  mixed play.
- *Links* ("The Shared Name", "Oathbound Pair"): buffs, heals or damage on one copied to another.
- *Debuff transfer*: move a dangerous mark onto an add or a sturdier member with an action.
- *Combination abilities* (Dragon Quest's Pep Powers): two party members spend turns together on one effect. A big
  system; it would suit raids and recruit bonds.

**Leave out:**
- Breaks, staggers, shield gauges, "heavy hit cracks the armour" and stun-only-after-a-break (Kyle).
- Ideas that hinge on movement or arena positions. Rows cover what's worth keeping, once the row action exists.
- Random multi-status clouds and long action locks: the doc's own cautions, and they read as luck.
- Long invulnerable intermissions with nothing to do.

## 7. Lift the classics straight across

Kyle, 18 Dec 2026: "Curse of tongues or slow... like we have so much existing ff, DQ, wow content of raid bosses".
The point: don't invent from scratch when thirty years of raid bosses already worked these out. Most classic debuffs
map onto Frontier once you ask what they did to the player's *time*.

Checked 18 Dec 2026: Haste changes turn speed live (combat/turn_meter.py `_refresh_turn_speed`) and the timeline shows
it, so negative Haste is a working Slow today, and our own Haste buffs are its answer.

| Classic | What it did | Frontier version |
|---|---|---|
| Slow (FF), Curse of Tongues (WoW), Lag | You act less often | Negative Haste on a target: they slide back on the timeline. Answer: dispel/decurse, or a Haste buff to cancel it |
| Haste on the boss (FF), Frenzy (WoW) | The boss acts more often | Boss Haste stack; the party sees extra boss turns coming. Answer: purge, or a tranquilize |
| Stop (FF) | Frozen in time | A short timeline freeze on one ally. Answer: dispel, or accept the lost turn |
| Doom (FF) | Countdown to death | A countdown on a member. Answer: dispel, or a save cooldown on the last tick |
| Silence (FF), Spell Lock (WoW) | No spells | A skill seal on the spell category. Answer: decurse, or physical actions |
| Curse of Weakness / Recklessness | Weaker or reckless hits | Damage down, or armour down with damage up |
| Mortal Strike, Necrotic Strike | Less healing | A healing reduction on the tank. Answer: shields and mitigation over heals |
| Mind Control (Lady Vashj, Kel'Thuzad) | An ally fights for the boss | A charmed member attacks the party. Answer: CC them, dispel, or burst the boss |
| Berserk, Confuse (FF, DQ) | Random targets | A confused member hits whatever. Answer: cleanse |
| Reflect (FF) | Spells bounce | The boss reflects magic for a stretch. Answer: physical damage, or purge |
| Mana Burn, Drain Mana | Casters run dry | MP drain on casters. Answer: interrupt the drainer, or pace mana |
| Disruptive Wave (DQ) | Every buff stripped | A warned purge of all party buffs. Answer: buff after it |
| Kasumi, Psyche Up (DQ) | Boss charges a double-strength hit | A warned charge. Answer: interrupt, or brace |
| Double action (DQ), multiple heads | The boss moves twice | Two boss actions per turn, or several boss parts on the timeline |
| Living Bomb, Burning Adrenaline (WoW) | Carrier explodes | The `bomb` family |
| Fatal Attraction, Shadow Prison (WoW) | Linked players | The `tether` family |

Rules still apply: the answer can't be in the rotation, a skipped answer hurts the party, and the hint stays subtle.
Slow and its kin are the best fit we have, since turn speed is the thing our combat is built on.
