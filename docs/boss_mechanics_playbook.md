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

**Add priority / kill order** (WoW add fights, Octopath). Several adds with different jobs; the order you kill them in
decides the fight.
Frontier: mixed adds in one wave (a healer that mends the boss, a shielder, a bruiser), with the hint naming the right
order. Careless rotations hit the boss; careful parties clear the healer first. *Have `adds`; needs mixed waves.*

**Council** (WoW). Two or three bosses that empower each other; killing one buffs the others.
Frontier: kill them evenly, or in a set order, or the survivors enrage. A natural fit for twins and trios.
*Needs a council base.*

**Break gauge** (Octopath Traveler). A boss shield that only specific damage types wear down; break it and the boss
loses a turn and takes more damage.
Frontier: the shield shows the schools it's weak to (fire and frost, say); each hit of those schools takes a point
off, other damage does nothing to it. Rewards party composition and switching to the right spells. A careless party
only breaks it if its rotation happens to carry the school. *Needs a `break` kind; schools already exist on every
ability.* This is the strongest fix for the "hurt it to free them" removals.

**Charge-up, break to cancel** (Octopath). The boss charges a big attack over two turns; break its shield before it
lands and the attack is cancelled.
Frontier: pairs `cast` with `break`. Gives the burst windows the audit kept asking for a purpose.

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
| Old Hissfang, Gnash, Breach-Queen, Gelihast, Halbrecht, Krrik, Rakjan, the Scriptor, Ghamoo-ra's shell (hurt to free) | Break gauge: the hold breaks to specific schools only |
| Verdan (keep a DoT up) | Dispel timing or bomb: his bark is something the party must time, not maintain |
| Thornjaw, Halmgar, Perenolde, Fenris (answer costs more than it saves) | Shorter windows and a party-wide skip cost; Fenris's curse becomes a bomb |
| Kresh, Rethilgore, Aldric, the Keeper, Kelris (costs a member) | Spilling tankbuster (Kresh, Rethilgore, Aldric), interrupt with a cost (the Keeper), dispel timing (Kelris) |
| Ermina Vael, Fallen Champion, Ironspine, Blind Hunter and others with no separation | Looked at one by one; most fit tower or stack/spread rows |

## 5. What it takes to build

**Engine** (combat/encounters/patterns.py and base.py):

- New `M` kinds: `tower`, `tether`, `bomb`, `stack_row`, `spread_row`, `vuln`, `break`, `shove`.
- New options on existing kinds: `spill` on `blow`, `aftermath` on `soak`, `dispel_timed` on `stack` and `spread`.
- A small `council` base for multi-boss fights.

**Player-facing:**

- **A Step Forward / Step Back action.** Checked 18 Dec 2026: rows are fixed per class (entities/party.py
  DEFAULT_ROW_BY_CLASS), and only two recruits' personal abilities ever move anyone (Shift Change and Bringing the
  Herd Down, through the forced_front / forced_back effects in combat/rows.py). Every row family above (stack, spread, bomb, tether,
  spilling tankbuster, shove) needs a general one-action row change. It can reuse those same two effects.
- An "Answer the Tower" action, and towers as targetable objects in the combat UI.
- A break-gauge readout on the boss frame.
- Tether lines drawn between allies.

**Sim** (tools/sim_viability.py): a smart-party hint for each new family (`hold_tower`, `swap_row`, `save_tank`,
`break_with`); the careless party ignores all of them. That keeps the sim honest, the way the careless-party change on
17 Dec did.

**Order:**

1. Engine and sim support for `spill`, `vuln`, `break` and `tower`. Those four cover most of the open list and need
   no row action. Then the row action and the row families.
2. Refit the open-list fights.
3. Use the full set on the level 40+ dungeons the audit still has ahead.
4. Then the sea's five.
5. Then raids, which deserve the stacked versions (several families at once).
