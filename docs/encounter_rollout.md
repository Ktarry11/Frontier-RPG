# Encounter rollout: every dungeon memorable (ledger)

Kyle, 29 Nov 2026: "so it'll take me a long time to test....want to split the task and just keep building?", "so if
anything is odd i can test while you work", "just make sure to fully document whats done".

The pilot (`docs/memorable_dungeons_pilot.md`: the Broodspiral, the Meridian Athenaeum, the Gravity Foundry) proved the
system. This ledger tracks rolling it out to the other dungeons while Kyle playtests in parallel. Every dungeon gets an
entry here when it lands: its rule, each boss's mechanic and its answer, where the numbers live, sim results, and what's
open.

## NEEDS FIXING: the open list (kept current during the 17-18 Dec 2026 audit)

Kyle: "make note of anything we might need to fix". One place for everything the dungeon audit left open; each
dungeon's own section below has the numbers. Strike an item off here when it's fixed.

**Design: the answer doesn't pay in play, so tuning can't fix it**
- Tank answers careless tanks half give anyway (a taunt in the rotation, a defensive as a panic): Houndmaster Sable,
  Master-at-Arms Pike, Herod, Quartermaster Ellison, Mograine, Ghamoo-ra's trample, Ashenmaw, the Satyr Warlord,
  the Felguard Overseer, the Doomguard Sentinel (shields and heals on a row), Grevan the Gatekeeper, Lord
  Falconcrest (top up the lowest).
- Answers that cost careful parties more time than they save: Thornjaw (holding melee through Thorn-Hide stretches
  careful fights to 250 turns), Earthcaller Halmgar (killing the totem), Baron Perenolde (bracing at the end), Alpha
  Fenris (decursing costs turns his curse never repays), Brunn Halloway (the levies), Loksey, Mercer and Brennan in
  Scarlet Monastery.
- "Hurt it to free them" removals and burst-checks, which careless parties do by simply attacking: Old Hissfang,
  Gnash, the Breach-Queen, Gelihast, Halbrecht's glass, Ghamoo-ra's shell, the Void Handmaiden's normal Veil,
  Tunnelmaster Krrik's bore, Rakjan the Ribcracker's hold, the Scriptor's Strike It Through.
- Verdan the Everliving: his answer is keeping a DoT on him, which every rotation does.
- Tank-only pressure, which a healer cancels whatever the party does: the Heartrot Queen (a disease stack on the
  tank) and Topper Kezzik (a saw that speeds up), trivial on heroic even at +160% damage; Vek'tar, Zul'gar and
  Jen'shala in Gurbashi Arena likewise (Jen'shala at triple kit damage), and the Second Copy. Their answers need to
  land on the party.
- Cost a careless party a member, not the fight (left as they are, rather than inflated until careful parties suffer):
  Kresh, Bonewarden Aldric, the Keeper of the Index, Rethilgore, Twilight Lord Kelris.
- No separation found yet: the Mason Who Stayed (heroic only), First Mate Oskar Vane and Chirurgeon Maeve Ostrowski on heroic since the scheduler queue, Grulgash (partly better now), the Fallen Champion, High Inquisitor Aldric (Cathedral),
  Ironspine, the Blind Hunter, Ermina Vael (a race, which careless and careful parties run alike), Warden-Captain
  Vale, Elder Skrrath, Ulvgrim (adds), Yard Bosun Quaile, Plagueweaver Vex, Zul'keth, the First Trial; Sarth and
  Morrow a little soft.

**Coming up**
- docs/boss_mechanics_playbook.md (18 Dec 2026): WoW and FFXIV mechanic families tailored to Frontier, with every
  open-list fight above mapped to the family that fixes it, and the engine work each needs. Build the first four
  (spilling tankbuster, vulnerability stacks, break gauge, towers) before refitting the open list.
- Kyle, 18 Dec 2026: underwater dungeons (the sea's five: the Drowned Fleet, the Tide-Spire, the Coral Throne, the
  Black Chimneys, the Drowned Lantern) are harder than heroic, the bridge to raiding. Tune them above the heroic bar
  when the audit reaches them, not to it.

**Systems**
- The sim's careless party still keeps DoTs up and taunts in its rotation; a "careless" that drops those would read
  the fights above better, but it would no longer be a fair picture of a careless real player. Kyle's call.
- Scripts without OWNS (the Meridian Athenaeum) let kit moves named after a mechanic fire as ordinary hits as well.
  Deliberate in that showcase, but worth a look.
- A key missing from a script's HEROIC row falls back to NORMAL, so a normal-only easing (kit_health, kit_damage)
  quietly applies on heroic too. Known cases pinned (Solenne, the Proctor, Venn); Mograine's and Whitemane's NORMAL
  kit weights still leak into heroic as they were tuned.
- Builders that rewrite loot when rerun: build_meridian_athenaeum_content.py (reverted by hand on 17 Dec). Don't rerun
  blind; check others before rerunning.
- The heroic refit undoes hand-tuning when kits haven't changed (Scarlet Monastery, 18 Dec, restored). Refit only
  after a kit changes.
- Route bosses (caelora_route.py RouteBoss) default to KIT = (2.0, 1.0); any KIT line added to one must keep 2.0 as
  its normal weight unless the normal is meant to change.
- 15 rules without Atlas text (from before the audit).

**Content**
- Bosses whose kit summons share a mechanic's name in a script with no OWNS can double-summon (the Broodspiral Queen's
  Guardians were one; fixed). Check as each dungeon comes up.

- **Timer bug, fixed 18 Dec 2026.** The `timer` kind counted the boss's turns twice, so timer bosses enraged at half
  their written `after`, and an odd `first` on their other mechanics never fired. Re-simmed the six audited timer
  bosses (Cinderfang, Sporeback, Ermina Vael, the Coldhearth, Quell, Shrike): all normals hold. Sporeback and
  Shrike heroic are near-trivial (careless 12/12), and pulling their enrage earlier changed nothing, so they join the
  older-heroic tuning list. The unaudited timer bosses (about 38, mostly batch 5, the sea and old heroics) get
  checked as the audit reaches them.
- **Sim healer triage, 18 Dec 2026.** The careful healer now heals anyone under 40% before answering a mechanic's
  dispel hint. Smart-party numbers measured before that (the audits up to the Mother Vein) may read a little low.
- **Careful parties fall behind under heavy damage in long, add-heavy fights** (Ahn'thera, Mossjaw, the Molten
  Serpent, the Brood Nurse). Checked 18 Dec 2026 on Mossjaw's heroic: switching off any one hint (focus, save,
  dispel), the tank's taunt-back, or letting the smart tank brace sooner changed nothing. The smart party runs 10 to
  15 turns longer either way. Unsolved; those bosses sit at numbers where both policies are sane.
- **Walls test nothing in the sim**: the smart party has no "hold your burst" behaviour, and in a turn-based fight
  holding only matters for big cooldowns, which the sim doesn't value. Needs a design decision.
- **Playbook mechanics built** (slow, doom, vuln, absorb, spill, punish): docs/boss_mechanics_playbook.md section 5.
  Kyle, 18 Dec 2026: "Build as you add mechanics", so the rest (towers, tether, bomb, rows, Frenzy, council) get
  built when an audited boss needs one.

## Ground rules (same as the pilot)

- Three layers: a dungeon **rule** from its story, a **signature** per boss from its name and kit, a **set piece** for
  the last boss.
- Every answer is a class tool: defensive cooldowns, shields, dispels, interrupts, stuns, taunts, crowd control, focus.
  Never the generic Defend.
- Every mechanic is announced: in the log, on the warning line, and with the "! n" tag on whoever it targets.
- Normal: ignoring mechanics is punishing but not instantly fatal. Heroic: ignoring them is almost always fatal.
- **Heroic sits a touch harder** (Kyle, 29 Nov 2026: "we can have heroics a touch harder as prestige will be a thing
  eventually. so this will power people up a bit too as well"). Target: a smart party in heroic gear with consumables and
  enchants wins about 75% (Kyle, 29 Nov 2026: "smart as 75% is good"); prestige power will close the rest.
- Heavy hits are set damage (power x a geared same-level tank's health), never a share of the victim's health.
- Early dungeons teach one clean mechanic per boss; later ones stack them.
- **Phases by level** (Kyle, 29 Nov 2026: "i wouldnt even have phases before lvl 20 to be honest unless theyre minor"):
  normal bosses under level 20 get no phases, at most a minor late twist (harder hits under 30%, say). From 20 to 25 a
  last boss gets two light phases at most. Three-phase finales start above that.
- **Heroic changes the fight, not just the numbers** (Kyle: "unless its heroic, then we can certainly have phases. not
  every heroic is just 'normal + hits harder' they can change a bit"). Every heroic is level 60, so a low dungeon's
  heroic boss keeps its normal mechanic and adds a heroic-only twist: a second mechanic, a phase, or a harder version of
  the answer. Each ledger entry lists the twist per boss.
- Hidden places, the ???? seller, Hearthglen's hidden chain and Azshara's hidden content are not touched. Hearthglen's
  two dungeon wings get boss scripts only: no quests, items, doors or chain content.

## Floors and wings

Kyle, 29 Nov 2026: "Floors on a dungeon are one dungeon, wings are seperate. Cathedral vs Armory for example. Floors
are just there to let us build bigger dungeons without them being a blob." And the test: "depends on how many entrances
they have bro. 1 entrance = 1 dungeon." So a part with its own entrance from the world is a wing; a part you only reach
from inside is a floor. Settle the open ones below from the portal data. A floor shares its dungeon's rule and run,
and the run has one finale. A wing is its own dungeon with its own last boss.

- Wings: Scarlet Monastery (Graveyard, Library, Armory, Cathedral).
- Floors: the Gravity Foundry's Keelworks, the Meridian Athenaeum's Sealed Wing (as the pilot built them).
- Stratholme is two dungeons (Kyle confirmed, and the portals agree): living Stratholme through the Main Gate
  (finale Dathrohan), and dead Stratholme through the service gate, the Service Entrance with Slaughter Square as its
  floor (finale Rivendare).
- Checked in the portals (batch 4): Scholomance's Lower Halls is a floor (only reached down the Laboratory stair; the
  way out past Gandling only goes home). One rule, one finale (Gandling).
- Checked in the portals (batch 5): Hearthglen's Mardenholde Keep, the Drowned Palace's Queen's Vault, the Ascendant
  Spire's Command Spire, and the Exclusion Zone's Reactor Hall and the Foot are all floors (each only reached from
  inside its dungeon). Every dungeon's parts are now settled.
- Checked in the portals (batch 3): the Bloodsail Raider and the Raider's Hold are one dungeon (in by the north plank
  off the Crossing; the Hold is down the bow hatch), and the galleon is one dungeon (in up the Anchorage ramp; the Hold
  is down the forward hatch, the Captain's Cabin aft). The doors past their last bosses only take you home.
- The Eldest's Crown is a floor of the Eldest Sequoia (only reached from inside; checked in the portals).

## Applying Kyle's playtest feedback everywhere

Tuning that applies across dungeons lives in shared places, so a note from the pilot doesn't mean editing 50 scripts:

- `combat/encounters/base.py`: `set_damage`, removal, summons, casts, warnings.
- Per-boss NORMAL/HEROIC dicts in each dungeon file for that boss's own numbers.
- `data/balance/monster_difficulty.json` for the heroic rows and the normal ramp.

Playtest notes go in the "Feedback" section at the bottom, with what was changed and where.

## Batches

| Batch | Levels | Dungeons | Status |
|---|---|---|---|
| Pilot | 18-24, 56-58 | The Broodspiral, The Meridian Athenaeum, The Gravity Foundry | Done 29 Nov, awaiting playtest; re-sim after batch 1's set-damage armour fix (its physical mechanics now land at full size) and add OWNS where its kits share names |
| 1 | 7-25 | Sunken Grotto of the Deep, The Hanging Deep, Ragefire Chasm, Wailing Caverns, Widow's Lair, Shadowpine Altar, Shadowfang Keep, Ambermill Tower | Done 29 Nov; normal and heroic on target |
| 2 | 24-34 | Blackfathom Deeps, Razorfen Kraul, Durnholde Keep, Grom's Rest, Plague Depths, The Eldest Sequoia (and the Crown), Stromgarde Keep | Done 29 Nov; normal and heroic on target, outliers noted |
| 3 | 30-53 | Scarlet Monastery (four wings), Gurbashi Arena, The Deep Bloom, The Bloodsail Raider and the Raider's Hold, The Lashings, The Mother Vein, the Galleon (three decks), The Cistern | Done 29 Nov; normal and heroic on target, outliers noted |
| 4 | 52-60 | Khaz Varun, Jaedenar, The Royal Hive, The Emberdeep, The Rotroot Deeps, Scholomance (and the Lower Halls) | Done 29 Nov; normal and heroic on target, outliers noted |
| 5 | 57-60 | Stratholme (living and dead), The Exclusion Zone (three parts), Hearthglen (and Mardenholde Keep), The Drowned Palace (and the Vault), The Ascendant Spire (and the Command Spire) | Done 30 Nov; every dungeon boss in the game is now scripted |

Each batch: design, build, `qa_endgame` coverage, sim (careless vs smart, normal and heroic), this ledger, commit, push.

## Done

### Batch 1 (levels 7-25): 8 dungeons, 40 bosses, landed 29 Nov 2026

Files: `combat/encounters/sunken_grotto.py`, `hanging_deep.py`, `ragefire.py`, `wailing_caverns.py`, `widows_lair.py`,
`shadowpine_altar.py`, `shadowfang_keep.py`, `ambermill_tower.py`. Each file's docstring lists every boss's normal
mechanic, its answer, and its heroic twist; the numbers are the NORMAL/HEROIC dicts on each class.

| Dungeon | Rule (whole run, boss fights) | What it teaches |
|---|---|---|
| Sunken Grotto of the Deep (7-12) | The Tide: high tide every few turns, the drowned hit harder | timing |
| The Hanging Deep (10-12) | The Sway: one row at a time is swung out and takes more damage | rows |
| Ragefire Chasm (13-16) | The Searing Blade: a chanting Invoker empowers the boss until it dies | kill order |
| Wailing Caverns (16-24) | The Dreaming: someone falls asleep; a magic dispel wakes them | dispelling magic |
| Widow's Lair (17-19) | Lair Venom: a stacking poison on whoever the boss is fighting | curing poison |
| Shadowpine Altar (21-24) | Curse of Fenris: a stacking curse; at three the wolf takes them for a turn | removing curses |
| Shadowfang Keep (21-25) | The Keep Remembers: a ghost haunts someone, who takes more damage until it dies | watching the room |
| Ambermill Tower (21-23) | Unstable Magic: Arcane Overload bursts on a row unless dispelled in time | dispelling on a clock |

Phases follow Kyle's rule: no normal phases under 20 (the Underjaw and Velaxis get a minor late twist), two light phases
for the 20-25 last bosses (Mutanus, Alpha Fenris, Arugal, Atiesh). Every heroic adds a twist (listed per boss).

Sim (`tools/sim_endgame.py`): normal at the boss's own level in buffed greens; heroic at 60 in heroic gear with
consumables and enchants (h66_full). Wins / fights, then deaths per fight.

| Dungeon | Boss | Normal careless | Normal smart | Heroic careless | Heroic smart |
|---|---|---|---|---|---|
| Sunken Grotto of the Deep | Old Ironshell | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 | 4/4, 0.0 |
| Sunken Grotto of the Deep | Captain Silas Blackwake | 4/4, 0.0 | 4/4, 0.0 | 3/5, 3.6 | 2/5, 3.4 |
| Sunken Grotto of the Deep | Ves'thalla the Shrinekeeper | 3/4, 1.5 | 4/4, 0.0 | 0/4, 5.0 | 4/4, 0.2 |
| The Hanging Deep | Foreman Corvin Ash | 4/4, 1.8 | 3/4, 2.0 | 4/4, 1.2 | 4/4, 0.8 |
| The Hanging Deep | Old Galewing | 4/4, 2.2 | 4/4, 0.2 | 3/4, 2.5 | 4/4, 0.0 |
| The Hanging Deep | The Anchor-Warden | 4/4, 1.2 | 4/4, 0.8 | 3/4, 1.5 | 4/4, 0.0 |
| The Hanging Deep | Brood-Mother Skarn | 4/4, 0.0 | 4/4, 0.0 | 3/4, 1.8 | 4/4, 0.0 |
| The Hanging Deep | The Underjaw | 4/4, 1.0 | 4/4, 0.5 | 1/4, 4.8 | 3/4, 2.2 |
| Ragefire Chasm | Oggleflint | 4/4, 0.2 | 4/4, 0.0 | 3/4, 1.5 | 2/4, 2.5 |
| Ragefire Chasm | Grulgash the Pitbreaker | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.8 | 4/4, 0.0 |
| Ragefire Chasm | Taragaman the Hungerer | 4/4, 0.0 | 4/4, 0.0 | 2/4, 4.2 | 4/4, 0.0 |
| Ragefire Chasm | Jergosh the Invoker | 4/4, 0.2 | 4/4, 0.0 | 2/4, 2.8 | 4/4, 1.2 |
| Ragefire Chasm | Acolyte Zhurra Bloodhex | 4/4, 1.8 | 3/4, 1.5 | 0/5, 5.0 | 0/5, 5.0 |
| Ragefire Chasm | Bazzalan | 4/4, 1.5 | 4/4, 0.0 | 0/4, 5.0 | 0/4, 5.0 |
| Ragefire Chasm | Cinderfang | 4/4, 1.0 | 4/4, 0.2 | 4/4, 1.5 | 4/4, 0.0 |
| Wailing Caverns | Lady Anacondra | 3/4, 2.5 | 4/4, 0.2 | 0/4, 5.0 | 4/4, 1.2 |
| Wailing Caverns | Old Hissfang | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.2 |
| Wailing Caverns | Lord Cobrahn | 4/4, 1.0 | 4/4, 0.5 | 5/5, 1.8 | 4/5, 2.0 |
| Wailing Caverns | Kresh | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Wailing Caverns | Lord Pythas | 3/4, 3.0 | 4/4, 1.0 | 2/5, 3.8 | 0/5, 5.0 |
| Wailing Caverns | Skum | 4/4, 0.0 | 4/4, 0.0 | 2/4, 2.5 | 2/4, 3.0 |
| Wailing Caverns | Lord Serpentis | 4/4, 0.8 | 4/4, 0.2 | 0/5, 5.0 | 3/5, 2.4 |
| Wailing Caverns | Drowsyroot the Dreamer | 2/4, 3.8 | 4/4, 0.2 | 0/5, 5.0 | 1/5, 4.4 |
| Wailing Caverns | Verdan the Everliving | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 | 4/4, 0.2 |
| Wailing Caverns | Sporeback the Bloated | 4/4, 0.0 | 4/4, 0.0 | 0/4, 5.0 | 4/4, 1.5 |
| Wailing Caverns | Mutanus the Devourer | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Widow's Lair | Broodmother Silka | 4/4, 0.5 | 4/4, 0.0 | 4/4, 0.8 | 4/4, 0.0 |
| Widow's Lair | Weaver Skitter | 4/4, 0.0 | 4/4, 0.0 | 3/4, 1.5 | 4/4, 0.5 |
| Widow's Lair | Matriarch Velaxis | 4/4, 0.2 | 4/4, 0.0 | 1/4, 4.5 | 4/4, 0.2 |
| Shadowpine Altar | Bonewarden Aldric | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 | 4/4, 0.8 |
| Shadowpine Altar | Curse Keeper Tael | 3/4, 1.5 | 4/4, 0.0 | 1/5, 4.4 | 4/5, 1.8 |
| Shadowpine Altar | Alpha Fenris | 4/4, 0.0 | 4/4, 0.0 | 1/5, 4.4 | 0/5, 5.0 |
| Shadowfang Keep | Rethilgore | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.0 |
| Shadowfang Keep | Razorclaw the Butcher | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 4/4, 0.5 |
| Shadowfang Keep | Baron Silverlaine | 4/4, 0.0 | 4/4, 0.2 | 3/4, 2.5 | 4/4, 0.0 |
| Shadowfang Keep | Fenrus the Devourer | 4/4, 0.0 | 4/4, 0.0 | 5/5, 1.4 | 1/5, 4.0 |
| Shadowfang Keep | Archmage Arugal | 4/4, 0.0 | 4/4, 0.0 | 4/5, 1.8 | 2/5, 3.0 |
| Ambermill Tower | Magister Hawren | 4/4, 0.0 | 4/4, 0.0 | 2/4, 3.8 | 3/4, 1.5 |
| Ambermill Tower | Apothecary Helbrim | 4/4, 0.5 | 4/4, 0.0 | 2/5, 3.6 | 4/5, 2.4 |
| Ambermill Tower | Archmage Atiesh | 4/4, 0.5 | 4/4, 0.0 | 1/4, 4.0 | 4/4, 0.5 |

Normal careless: 154/160 = 96%
Normal smart: 158/160 = 99%
Heroic careless: 100/171 = 58%
Heroic smart: 127/171 = 74%

**Normal is where it should be:** careless 96% (wins, but loses people along the way), smart 99%.

**Heroic is on target:** smart 74% (Kyle: "smart as 75% is good"). Careless 58% is still higher than "ignoring it is
almost always fatal" wants; that, and the per-boss outliers below, are the open items:
- The sim's smart party over-reacts to some hints (a priest spends every turn shielding a "brace" target instead of
  healing; the party kicks away a weak rage at 3 stacks), so on Pythas, Fenrus, Alpha Fenris and the Pirate Captain it
  does worse than careless. Fix the policy, then look again at those bosses and at careless survival.
- Small samples (4-5 fights a boss) swing a boss by 40 points between runs.
- Known outlier: heroic Bazzalan was a wall before the script (his own kit's curse and 6k hits); kit damage is cut to
  0.6 and he's still a gear check (T1 wins 5 of 6, heroic gear rarely).

**Fixed along the way (game-wide, not just these dungeons):**
- Kit summons inherit their summoner's heroic run, zone and difficulty (`entities/monster.py`). They were built bare:
  a heroic Bazzalan's shamans hit for 49 beside a boss hitting for 4,000 (Kyle spotted it). The same gap left every
  normal dungeon's summons outside the dungeon ramp.
- Set-damage physical hits were cut 75% by armour for everyone (`Character.take_damage` read a missing attacker level
  as level 1). Only the encounter scripts, the heroic wind-up release and the crush were affected; they now land at
  their real size.
- Scripts OWN the kit abilities they're named after (`Encounter.OWNS`): the kit's plain version is taken out of the
  rotation so a mechanic happens once, warned, not twice.
- A script hangs its mechanic on adds the boss's own kit calls (`kit_adds`) instead of summoning a second set.
- `damage_taken_pct` is a fraction (0.15 = +15%); `damage_dealt_pct`, `healing_taken_pct`, `healing_done_pct` and the
  physical/magic `_damage_taken_pct` keys are percents. The first Hanging Deep sway used 15 and wiped every party.

New building blocks in `combat/encounters/base.py`: `BossRule` (a rule that runs only in boss fights), `telegraph` /
`tele_due` (a mark that counts down and lands), `healer_of`, `kit_adds`, `OWNS`. New sim hints: `hold_for` (allies who
mustn't attack now) and `dot` (keep a damage-over-time on this enemy). `tools/qa_endgame.py` 8f fights every scripted
boss eight turns, normal and heroic, so a script can't crash a real fight.

### Batch 2 (levels 24-34): 7 dungeons, 43 bosses, landed 29 Nov 2026

Files: `combat/encounters/blackfathom_deeps.py`, `razorfen_kraul.py`, `durnholde_keep.py`, `groms_rest.py`,
`plague_depths.py`, `eldest_sequoia.py` (the Eldest's Crown is its floor: one entrance), `stromgarde_keep.py`. Each
file's docstring lists every boss's mechanic, its answer and its heroic twist.

| Dungeon | Rule (boss fights) | What it teaches |
|---|---|---|
| Blackfathom Deeps (24-27) | Things in the Water: a hydra surfaces and goes for the healer | peeling (taunt it off) |
| Razorfen Kraul (25-34) | The Totems: a Totemic keeps refilling the boss's Spirit Ward | kill the support first |
| Durnholde Keep (26-30) | The Watch: a Watchman in the back row makes the boss hit harder | back-row targets |
| Grom's Rest (26-32) | The Corruption Spreads: fel corruption jumps to another member (up to three) | dispel early |
| Plague Depths (30-34) | The Plague: stacking disease; several bosses feed on it | curing disease |
| The Eldest Sequoia (30-33) | Falling Timber: a branch comes down on a row, a turn's warning | bracing the right row |
| Stromgarde Keep (31-34) | The Old Wards: a flare burns anyone casting at the enemy that turn | holding on the warning |

Normal last bosses here get three phases (above level 25): Aku'mai, Charlga, Perenolde, Lord Nightmare, Zul'keth, the
Eldest and the Vault-Thing. New sim hint: `taunt` (Sable's pack, the Satyr Warlord's rampage, Grevan's shove); new base
helpers `hit_all`, `stack_on`, `fixate`.

| Dungeon | Boss | Normal careless | Normal smart | Heroic careless | Heroic smart |
|---|---|---|---|---|---|
| Blackfathom Deeps | Ghamoo-ra | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Blackfathom Deeps | Lady Sarevess | 4/4, 1.2 | 4/4, 0.0 | 2/4, 3.0 | 4/4, 0.0 |
| Blackfathom Deeps | Gelihast | 4/4, 0.0 | 4/4, 0.0 | 2/4, 3.2 | 2/4, 3.0 |
| Blackfathom Deeps | Lorgus Jett | 4/4, 0.0 | 4/4, 0.0 | 3/4, 2.5 | 2/4, 3.0 |
| Blackfathom Deeps | Old Serra'kis | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.0 | 4/4, 0.2 |
| Blackfathom Deeps | Twilight Lord Kelris | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 4/4, 1.0 |
| Blackfathom Deeps | Aku'mai | 4/4, 0.5 | 4/4, 0.2 | 4/4, 0.2 | 4/4, 0.2 |
| Razorfen Kraul | Roogug | 4/4, 1.0 | 4/4, 0.5 | 3/4, 1.8 | 4/4, 0.0 |
| Razorfen Kraul | Blind Hunter | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Razorfen Kraul | Aggem Thorncurse | 4/4, 0.0 | 4/4, 0.0 | 2/4, 3.8 | 2/4, 3.8 |
| Razorfen Kraul | Death Speaker Jargba | 4/4, 0.0 | 4/4, 0.0 | 1/4, 4.2 | 4/4, 1.0 |
| Razorfen Kraul | Earthcaller Halmgar | 4/4, 0.2 | 4/4, 0.0 | 0/4, 5.0 | 2/4, 2.8 |
| Razorfen Kraul | Thornjaw the Gorger | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Razorfen Kraul | Overlord Ramtusk | 4/4, 1.5 | 4/4, 1.0 | 2/4, 3.0 | 2/4, 3.5 |
| Razorfen Kraul | Agathelos the Raging | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.0 |
| Razorfen Kraul | Charlga Razorflank | 2/4, 3.2 | 4/4, 0.2 | 1/4, 3.8 | 0/4, 5.0 |
| Durnholde Keep | Warden Stillwater | 4/4, 0.8 | 4/4, 0.2 | 4/4, 0.2 | 4/4, 0.2 |
| Durnholde Keep | Sergeant-at-Arms Varth | 4/4, 2.8 | 4/4, 0.0 | 3/4, 2.0 | 4/4, 0.0 |
| Durnholde Keep | Houndmaster Sable | 4/4, 0.2 | 4/4, 0.0 | 0/4, 5.0 | 0/4, 5.0 |
| Durnholde Keep | Magister Yvaine | 4/4, 0.0 | 4/4, 0.0 | 3/4, 1.5 | 4/4, 0.2 |
| Durnholde Keep | The Turnkey | 4/4, 0.2 | 4/4, 0.0 | 3/4, 2.0 | 4/4, 0.0 |
| Durnholde Keep | Baron Aliden Perenolde | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 4/4, 0.0 |
| Grom's Rest | Satyr Warlord | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.0 |
| Grom's Rest | Void Handmaiden | 4/4, 0.0 | 4/4, 0.0 | 3/4, 2.0 | 2/4, 3.2 |
| Grom's Rest | Doomguard Sentinel | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Grom's Rest | Corrupted Ancient | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 4/4, 1.0 |
| Grom's Rest | Felguard Overseer | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 0/4, 5.0 |
| Grom's Rest | Lord Nightmare | 4/4, 1.0 | 3/4, 1.8 | 1/4, 4.2 | 1/4, 4.0 |
| Plague Depths | Plagueweaver Vex | 4/4, 0.0 | 4/4, 0.0 | 1/4, 4.2 | 0/4, 5.0 |
| Plague Depths | The Infected Noble | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.8 | 4/4, 0.2 |
| Plague Depths | Plague Keeper Voss | 4/4, 0.2 | 4/4, 0.0 | 1/4, 4.0 | 3/4, 2.5 |
| Plague Depths | Vile Plague Abomination | 4/4, 3.2 | 2/4, 4.0 | 4/4, 0.5 | 3/4, 2.8 |
| Plague Depths | Dark Sorcerer Zul'keth | 4/4, 0.0 | 4/4, 0.2 | 3/4, 2.2 | 2/4, 3.0 |
| The Eldest Sequoia | Rigboss Gazzle | 4/4, 0.0 | 4/4, 0.0 | 4/4, 1.0 | 4/4, 0.2 |
| The Eldest Sequoia | The Heartrot Queen | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 |
| The Eldest Sequoia | Ambermaw | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.8 | 4/4, 0.0 |
| The Eldest Sequoia | Old Talonwing | 3/4, 2.5 | 4/4, 1.0 | 1/4, 4.2 | 2/4, 3.2 |
| The Eldest Sequoia | Topper Kezzik | 4/4, 0.2 | 4/4, 0.0 | 4/4, 0.2 | 4/4, 0.2 |
| The Eldest Sequoia | The Eldest | 1/4, 4.8 | 4/4, 1.5 | 1/4, 4.0 | 2/4, 3.2 |
| Stromgarde Keep | Grevan the Gatekeeper | 4/4, 0.2 | 4/4, 0.0 | 3/4, 2.2 | 4/4, 0.0 |
| Stromgarde Keep | Sister Mollis | 4/4, 1.8 | 3/4, 1.8 | 0/4, 5.0 | 0/4, 5.0 |
| Stromgarde Keep | Lord Falconcrest | 4/4, 2.2 | 4/4, 0.5 | 2/4, 3.8 | 3/4, 1.8 |
| Stromgarde Keep | The Vault-Thing | 4/4, 0.0 | 4/4, 0.0 | 0/4, 5.0 | 2/4, 2.8 |


**Totals:** normal careless 97% (0.7 deaths a fight), smart 98%; heroic careless 68%, smart 73% (target about 75%).

**Tuning notes:**
- First pass: normal was too soft (careless 98%, 0.3 deaths) because fights at this level are short and a 5-6 turn
  mechanic fired once or twice. Normal powers went up about 80% in two steps and normal timers came round a turn sooner.
- First-pass heroic walls were mine: Grom's Rest's corruption spread every turn with no cap (now every other turn, three
  carriers at most), plague stacked too fast (cap 3), the Corrupted Ancient rooted the healer who was the only dispeller
  (now a random non-tank), and Stromgarde's wards burned the healer for healing (now only spells cast at the enemy).
- Known outliers: heroic Houndmaster Sable (his kit's bandits, at heroic strength since the summon fix, were already
  hard before the script: smart 2 of 4; now about 1 of 5 with kit damage cut to 0.75), and Plagueweaver Vex, Charlga
  and the Felguard Overseer (smart does worse than careless on the Overseer: the sim policy issue noted in batch 1).
- A group without a given cleanse: answered by the 29 Nov crafting expansion (`docs/crafting_ah_expansion.md`). Each
  trade makes the paid backup for one kind of answer (Anti-Venom, Poultices, Hexbreaker Runes, Unbinding Dust,
  Tourniquets, Barrier Generators, Battle Braces, Waking Stones, Warding Charms and dishes), and the auction house
  stocks far more of them. Kyle: "we cant just have alchemy fix everything too...thats a copout".

### Batch 3 (levels 30-53): 11 dungeons, 52 bosses, landed 29 Nov 2026

Files: `combat/encounters/scarlet_monastery.py` (all four wings, each its own dungeon with its own rule and finale),
`batch3_south.py` (Gurbashi Arena, the Deep Bloom, the Bloodsail Raider and its Hold), `batch3_north.py` (the Lashings,
the Mother Vein, the Cistern, the galleon's three decks). Each file's docstring lists every boss's mechanic, its answer
and its heroic twist.

| Dungeon | Rule (boss fights) | What it teaches |
|---|---|---|
| SM Graveyard (30-32) | The Unquiet Graves: an Anguished Dead claws up; left three turns, it feeds the boss | kill the add on a clock |
| SM Library (33-36) | Heresy: someone is branded and the room hits them harder until a magic dispel | dispelling the right person |
| SM Armory (36-39) | The Drill: the boss swaps between an announced Offensive and Defensive stance | defensives vs holding burst |
| SM Cathedral (39-42) | The Faithful: a Scarlet Chaplain heals the boss every turn (not Whitemane, who's the healer) | kill the healer first |
| Gurbashi Arena (36-38) | Blood for the Crowd: the crowd picks whoever's lowest; if they fall, the boss feeds on the roar | keep the marked one up |
| The Deep Bloom (36-40) | Spores: a poison breathed over one row | curing poison on a row |
| The Bloodsail Raider (40-42) | Powder Kegs: a swab runs in with a lit keg; kill him in two turns or it goes off on a row | kill order on a clock |
| The Lashings (46-49) | Rotten Planks: a plank creaks under someone, a turn's warning; unbraced, they drop into the bilge | shielding the marked one |
| The Mother Vein (50-51) | Firedamp: while the gas hangs, any fire spell sets it off on the whole party | holding one school |
| The Cistern (52-53) | The Draw: a cast at the boss; if it lands every caster loses a share of their mana | interrupting a rule's cast |
| The Galleon (49-52) | Broadsides: the guns run out, two turns' warning; everyone not braced takes it | bracing together |

Last bosses above level 25 get three phases on normal: Thalnos, Doan, Herod, Whitemane (Arise, My Champion: Mograine
gets back up beside her, or comes in if you skipped him), Jen'shala, the Deep Bloom, Scuttler, Ardessa Rake, Glassmaw,
the Thirst and Admiral Crane.

**Engine changes this batch (shared, `combat/encounters/base.py`):**
- A gathered cast belongs to the script that started it (`owner`). A rule and a boss both gathering (the Cistern's Draw
  and the Siphon's Running Dry) no longer land each other's casts. `casting()` stays shared, so the boss never holds two.
- `kit_adds()` skips adds a script summoned. The Bloodsail rule's keg swab is the same creature as Greave's kit swabs
  and was counting toward his Rally the Watch.
- `_some(enc, n)` in `scarlet_monastery.py`: picks who a hold lands on (a fear, roots, a freeze, the plank). On normal it
  never picks the healer: a held healer at these levels is a wipe, and normal should hurt, not wipe.
- Sim: new hint `hold: "fire"` (the firedamp). `--only` takes `;` as the separator when a name has a comma in it.
  Jen'shala was the only boss with one, and the comma split had silently dropped her from the first runs.

| Dungeon | Boss | Normal careless | Normal smart | Heroic careless | Heroic smart |
|---|---|---|---|---|---|
| SM Graveyard | Interrogator Maelis | 5/5, 0.2 | 5/5, 0.2 | 1/5, 4.0 | 1/5, 4.0 |
| SM Graveyard | Ironspine | 5/5, 0.4 | 5/5, 0.0 | 4/5, 2.2 | 3/5, 2.4 |
| SM Graveyard | Azshir the Sleepless | 5/5, 0.0 | 5/5, 0.2 | 1/5, 4.0 | 1/5, 4.0 |
| SM Graveyard | The Fallen Champion | 5/5, 0.2 | 5/5, 0.0 | 5/5, 1.6 | 5/5, 0.0 |
| SM Graveyard | Bloodmage Thalnos | 5/5, 0.8 | 5/5, 0.2 | 0/5, 5.0 | 4/5, 3.6 |
| SM Library | Inquisitor Vellan Rook | 5/5, 0.0 | 5/5, 0.2 | 4/5, 1.0 | 5/5, 1.8 |
| SM Library | Houndmaster Loksey | 5/5, 0.0 | 5/5, 0.4 | 5/5, 1.4 | 4/5, 1.4 |
| SM Library | Archivist Dana Mercer | 5/5, 0.0 | 5/5, 0.2 | 5/5, 0.0 | 5/5, 0.0 |
| SM Library | Curator Halbrecht | 5/5, 0.8 | 5/5, 0.6 | 3/5, 2.0 | 3/5, 3.2 |
| SM Library | Arcanist Doan | 5/5, 0.4 | 5/5, 0.4 | 0/5, 5.0 | 4/5, 2.0 |
| SM Armory | Sergeant Major Cole Brennan | 4/5, 1.8 | 5/5, 0.0 | 2/5, 4.0 | 5/5, 0.2 |
| SM Armory | Quartermaster Bram Ellison | 5/5, 0.4 | 5/5, 0.0 | 4/5, 1.0 | 5/5, 0.6 |
| SM Armory | Smithmaster Corra Bellweather | 5/5, 0.2 | 5/5, 0.4 | 2/5, 3.8 | 3/5, 2.8 |
| SM Armory | Master-at-Arms Dorran Pike | 5/5, 0.6 | 5/5, 0.6 | 5/5, 1.2 | 5/5, 0.8 |
| SM Armory | Herod | 5/5, 0.6 | 5/5, 0.0 | 5/5, 0.8 | 5/5, 0.4 |
| SM Cathedral | Brother Garrick Thorne | 5/5, 0.2 | 5/5, 0.0 | 0/5, 5.0 | 0/5, 5.0 |
| SM Cathedral | Captain Elric Stane | 5/5, 0.4 | 5/5, 1.0 | 0/5, 5.0 | 4/5, 1.4 |
| SM Cathedral | High Inquisitor Aldric | 5/5, 0.4 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.2 |
| SM Cathedral | Brother Corwin Ashe | 5/5, 1.8 | 5/5, 0.2 | 0/5, 5.0 | 4/5, 1.4 |
| SM Cathedral | High Inquisitor Whitemane | 3/5, 2.2 | 5/5, 0.0 | 0/5, 5.0 | 5/5, 0.2 |
| SM Cathedral | Scarlet Commander Mograine | 5/5, 0.6 | 5/5, 0.2 | 4/5, 1.8 | 5/5, 0.4 |
| Gurbashi Arena | Vek'tar the Unbeaten | 5/5, 0.0 | 5/5, 0.0 | 5/5, 1.0 | 5/5, 0.2 |
| Gurbashi Arena | Grateward Mok'tal | 5/5, 0.2 | 5/5, 0.0 | 1/5, 4.6 | 5/5, 1.0 |
| Gurbashi Arena | Rakjan the Ribcracker | 5/5, 0.0 | 5/5, 0.0 | 5/5, 0.4 | 5/5, 0.0 |
| Gurbashi Arena | Zul'gar Hammerfall | 5/5, 0.2 | 5/5, 0.0 | 2/5, 3.6 | 3/5, 2.6 |
| Gurbashi Arena | Jen'shala, the House Favourite | 6/6, 0.8 | 6/6, 0.2 | 6/6, 0.8 | 5/6, 1.5 |
| The Deep Bloom | The Index | 5/5, 0.0 | 5/5, 0.0 | 0/5, 5.0 | 5/5, 0.4 |
| The Deep Bloom | The Second Copy | 5/5, 0.0 | 5/5, 0.0 | 5/5, 0.4 | 5/5, 0.0 |
| The Deep Bloom | The Scriptor | 5/5, 0.0 | 5/5, 0.0 | 4/5, 1.6 | 5/5, 0.2 |
| The Deep Bloom | Errata | 5/5, 0.4 | 5/5, 0.0 | 0/5, 5.0 | 5/5, 1.2 |
| The Deep Bloom | The Deep Bloom | 5/5, 0.0 | 5/5, 0.0 | 3/5, 2.6 | 5/5, 0.0 |
| The Bloodsail Raider | Bosun Harl Greave | 4/5, 2.2 | 4/5, 1.2 | 0/5, 5.0 | 2/5, 3.2 |
| The Bloodsail Raider | Topman Yanni Sear | 5/5, 0.4 | 5/5, 0.4 | 1/5, 4.4 | 4/5, 1.2 |
| The Bloodsail Raider (Hold) | First Mate Oskar Vane | 5/5, 0.8 | 5/5, 0.0 | 4/5, 3.0 | 5/5, 0.6 |
| The Bloodsail Raider (Hold) | Captain Ruel Scuttler | 5/5, 0.8 | 5/5, 0.0 | 4/5, 2.4 | 5/5, 0.0 |
| The Lashings | Bosun Grell Tarpot | 2/5, 3.4 | 5/5, 0.4 | 1/5, 4.4 | 2/5, 3.4 |
| The Lashings | Sailmaker Oona Flay | 4/5, 1.8 | 5/5, 1.0 | 0/5, 5.0 | 0/5, 5.0 |
| The Lashings | Powder-Master Juss Wick | 2/5, 3.6 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.6 |
| The Lashings | Quartermaster Nadd Kell | 5/5, 0.2 | 5/5, 0.0 | 2/5, 3.0 | 5/5, 0.6 |
| The Lashings | Captain Ardessa Rake | 2/5, 3.2 | 3/5, 2.0 | 1/5, 4.2 | 4/5, 1.4 |
| The Mother Vein | Pitboss Grebble Vask | 5/5, 2.0 | 5/5, 0.6 | 4/5, 2.8 | 5/5, 0.8 |
| The Mother Vein | The Sump | 4/5, 2.0 | 5/5, 0.4 | 0/5, 5.0 | 3/5, 2.4 |
| The Mother Vein | Glassmaw | 5/5, 0.2 | 5/5, 0.0 | 1/5, 4.4 | 5/5, 0.0 |
| The Cistern | Resonance | 5/5, 0.8 | 5/5, 1.2 | 2/5, 3.6 | 4/5, 2.2 |
| The Cistern | The Siphon | 5/5, 0.6 | 5/5, 0.6 | 5/5, 1.6 | 4/5, 1.0 |
| The Cistern | The Standing Wave | 5/5, 0.0 | 5/5, 0.8 | 4/5, 1.6 | 2/5, 3.8 |
| The Cistern | The Thirst | 5/5, 0.8 | 5/5, 0.8 | 5/5, 2.6 | 4/5, 2.4 |
| The Galleon (Weather Deck) | Mastmaster Corbin Ake | 4/5, 1.6 | 5/5, 1.4 | 1/5, 4.2 | 2/5, 3.6 |
| The Galleon (Hold) | Powdermaster Juno Felk | 5/5, 0.8 | 5/5, 0.2 | 0/5, 5.0 | 4/5, 2.2 |
| The Galleon (Hold) | Keelwarden Orso Brann | 5/5, 0.8 | 5/5, 1.0 | 3/5, 2.6 | 4/5, 2.2 |
| The Galleon (Cabin) | Admiral Hedessa Crane | 5/5, 0.6 | 5/5, 0.4 | 0/5, 5.0 | 2/5, 4.0 |
| The Galleon (Cabin) | Fleet-Captain Orin Dace | 5/5, 0.0 | 5/5, 0.4 | 5/5, 0.4 | 5/5, 0.0 |

**Totals:** normal careless 94% (0.8 deaths a fight), smart 99%; heroic careless 48%, smart 78% (target about 75%).

**Tuning notes:**
- First pass was too hard (heroic smart 52-58%, normal careless at 40-49 about 70%). A scripts-off run split the walls
  into two kinds. Kit walls lose even with no script: Maelis, Mok'tal, the Index, Garrick Thorne, Aldric, Whitemane,
  Grell Tarpot and Juss Wick (their kits got `kit_damage` 0.6-0.8 on heroic). Script walls were mine: two-person
  two-turn holds, ramps with no cap (Crane's cold, Ardessa's anchor, Thalnos's boil, now capped at five or six), and
  rules layered on already-heavy kits (the broadside 0.45 to 0.3, the Armory's stances, heresy).
- Holds are one person for one turn on normal and never the healer; two at a time on heroic.
- Jen'shala's kit is light for a finale: even after the script she went 6 of 6 on heroic with no deaths. Her kit damage
  is now 1.25x on normal and 2.1x on heroic (smart 5 of 6, 1.5 deaths). Her heroic data row is worth a look.
- Known outliers: heroic Garrick Thorne and Maelis (kit walls, 0-1 of 5 even at 0.6-0.65 kit damage; like Sable in
  batch 2), heroic Azshir and Oona Flay (0-1 of 5, fine with scripts off: next to look at), Ake and Crane (2 of 5), and
  normal careless in the Lashings (Grell, Wick, Ardessa about 2 of 5: their kits at 46-49 are heavy for a careless
  party even with scripts off; smart wins 5 of 5).

### Batch 4 (levels 52-60): 7 dungeons (6 runs), 53 bosses, landed 29 Nov 2026

File: `combat/encounters/batch4.py`. The rules are written out in full; the bosses are built from
`combat/encounters/patterns.py` (new). Batch 3's 52 hand-written bosses were nearly all one of ten shapes (a warned
heavy blow, a cast to interrupt, a stacking debuff to cleanse, a removal, a hold, a row hit, adds that drive the boss, a
damage window, a ramp, a phase summon), so each shape lives in one place with the batch 3 lessons built in: holds spare
the healer on normal, every ramp has a cap, a cast belongs to its owner, and an "adds" mechanic never claims the kit
ability that summons them. A boss is a few `M(...)` lines with (normal, heroic) numbers; `heroic=True` is the twist,
`phase=2/3` starts at 60%/25%. Tuning a boss means editing its line or its `KIT` pair.

| Dungeon | Rule (boss fights) | What it teaches |
|---|---|---|
| Khaz Varun (52-54) | Forge-Quench: a ward on the boss every few turns; unbroken after two turns it bursts as fire | bursting on time |
| Jaedenar (53-55) | Doom: a curse; three turns later it lands as a heavy hit (heroic: an imp comes through) | curse removal on a clock |
| The Royal Hive (54-56) | The Swarm Rises: swarmers nibble the whole party each boss turn (never more than four alive) | area damage |
| The Emberdeep (55-58) | Living Flame: a magma elemental drives the boss; it bursts on the front row when it dies | kill it, then brace |
| The Rotroot Deeps (55-58) | The Rot Spreads: stacking disease that cuts the healing its carrier takes | curing disease |
| Scholomance (57-60) | Taking Notes: a student takes notes; two turns later the boss has learned the lesson (stacks) | interrupting or killing an add |

Finales with three phases: Thane Morrun, Zar'gothrax, Hive-Mother Ahn'thera (her consort guards her, so he comes before),
the Caldera, Xavras and Darkmaster Gandling.

| Dungeon | Boss | Normal careless | Normal smart | Heroic careless | Heroic smart |
|---|---|---|---|---|---|
| Khaz Varun | Gatewarden Hrun | 5/5, 0.0 | 5/5, 0.0 | 5/5, 0.8 | 5/5, 0.0 |
| Khaz Varun | The Crusher | 5/5, 0.4 | 5/5, 0.0 | 5/5, 0.6 | 5/5, 0.2 |
| Khaz Varun | Smelter-Master Vaud | 5/5, 1.2 | 4/5, 1.6 | 0/5, 5.0 | 2/5, 3.6 |
| Khaz Varun | Powderkeg Nix | 5/5, 0.4 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.2 |
| Khaz Varun | Overseer Grall | 5/5, 0.2 | 5/5, 0.0 | 5/5, 0.6 | 5/5, 0.2 |
| Khaz Varun | Forge-Lord Darrok | 5/5, 0.6 | 5/5, 0.0 | 2/5, 3.4 | 1/5, 4.4 |
| Khaz Varun | The Iron Mask | 5/5, 0.0 | 5/5, 0.4 | 5/5, 0.2 | 5/5, 0.2 |
| Khaz Varun | The Ashwretch Brood | 5/5, 0.2 | 5/5, 0.0 | 1/5, 4.6 | 3/5, 2.6 |
| Khaz Varun | The Rock-Borer Queen | 5/5, 0.0 | 5/5, 0.0 | 2/5, 3.2 | 4/5, 1.4 |
| Khaz Varun | Flamespeaker Maud | 4/5, 1.6 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.6 |
| Khaz Varun | The Shadow of the Forge | 5/5, 0.2 | 5/5, 0.6 | 0/5, 5.0 | 0/5, 5.0 |
| Khaz Varun | Thane Morrun the Unmade | 5/5, 0.0 | 5/5, 0.0 | 2/5, 3.6 | 5/5, 0.0 |
| Jaedenar | Vor'alith the Turncloak | 5/5, 0.4 | 5/5, 0.0 | 5/5, 0.6 | 5/5, 0.4 |
| Jaedenar | Hold-Warden Gorvash | 4/5, 1.8 | 5/5, 0.0 | 0/5, 5.0 | 5/5, 0.0 |
| Jaedenar | Inquisitor Xel'thas | 5/5, 0.2 | 5/5, 0.0 | 3/5, 3.6 | 4/5, 1.4 |
| Jaedenar | The Duskwhisper Sisters | 5/5, 0.8 | 5/5, 0.2 | 0/5, 5.0 | 3/5, 2.6 |
| Jaedenar | Zeth'rak the Pactbound | 5/5, 1.2 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.6 |
| Jaedenar | Master Summoner Kaz'reth | 3/6, 3.7 | 5/6, 1.7 | 0/5, 5.0 | 0/5, 5.0 |
| Jaedenar | The Entropic Horror | 5/5, 0.0 | 5/5, 0.0 | 5/5, 1.2 | 5/5, 0.4 |
| Jaedenar | Doomlord Kazrak | 4/5, 1.6 | 5/5, 0.0 | 0/5, 5.0 | 2/5, 3.2 |
| Jaedenar | Grimbark the Chained | 5/5, 0.2 | 5/5, 0.0 | 4/5, 1.6 | 5/5, 0.0 |
| Jaedenar | Zar'gothrax the Unbound | 1/6, 4.7 | 6/6, 0.0 | 0/5, 5.0 | 3/5, 2.0 |
| The Royal Hive | Hive-Warden Kasz'ar | 5/5, 0.4 | 5/5, 0.6 | 5/5, 0.6 | 4/5, 1.2 |
| The Royal Hive | The Brood Nurse | 5/6, 1.8 | 2/6, 3.7 | 1/5, 4.2 | 0/5, 5.0 |
| The Royal Hive | Resin-Mother Vex'ith | 5/5, 0.4 | 5/5, 0.0 | 0/5, 5.0 | 1/5, 4.0 |
| The Royal Hive | Tunnel-King Ruzzak | 5/5, 0.6 | 5/5, 0.0 | 5/5, 0.6 | 5/5, 0.0 |
| The Royal Hive | Hive-Mother Ahn'thera | 5/5, 0.0 | 4/5, 1.4 | 5/5, 0.6 | 5/5, 1.2 |
| The Royal Hive | Royal Consort Zhir'ak | 5/5, 1.0 | 5/5, 0.0 | 4/5, 1.4 | 5/5, 0.0 |
| The Emberdeep | Pack-Alpha Cinderhound | 5/5, 0.8 | 5/5, 1.4 | 0/5, 5.0 | 3/5, 3.2 |
| The Emberdeep | Thrass, the Geyser Spirit | 5/5, 0.8 | 4/5, 2.2 | 1/5, 4.0 | 5/5, 1.4 |
| The Emberdeep | Basalt Guardian Vok | 5/5, 0.0 | 5/5, 0.0 | 4/5, 1.2 | 5/5, 0.0 |
| The Emberdeep | The Molten Serpent | 4/5, 1.4 | 5/5, 0.0 | 0/5, 5.0 | 3/5, 2.0 |
| The Emberdeep | Flame Oracle Ysmel | 5/5, 1.0 | 5/5, 0.4 | 0/5, 5.0 | 5/5, 1.2 |
| The Emberdeep | The Mountain's Heart | 5/5, 0.2 | 5/5, 0.0 | 2/5, 3.8 | 5/5, 0.0 |
| The Emberdeep | The Caldera | 5/5, 0.2 | 5/5, 0.0 | 0/5, 5.0 | 5/5, 0.2 |
| The Rotroot Deeps | Old Mossjaw | 5/5, 0.6 | 5/5, 0.4 | 4/5, 1.2 | 5/5, 0.0 |
| The Rotroot Deeps | Mother Sporeheart | 5/5, 0.6 | 5/5, 0.2 | 0/5, 5.0 | 3/5, 3.0 |
| The Rotroot Deeps | Rotwarden Kaz'thul | 5/5, 0.2 | 5/5, 0.4 | 3/5, 2.6 | 0/5, 5.0 |
| The Rotroot Deeps | Thornblight | 5/5, 0.0 | 5/5, 0.0 | 5/5, 0.4 | 3/5, 2.6 |
| The Rotroot Deeps | Xavras the Gloomtender | 4/5, 1.8 | 5/5, 0.6 | 0/5, 5.0 | 3/5, 3.0 |
| Scholomance | Kirtonos the Herald | 5/5, 0.4 | 5/5, 0.2 | 2/5, 3.6 | 4/5, 1.2 |
| Scholomance | Jandice Barov | 3/5, 2.8 | 5/5, 0.2 | 0/5, 5.0 | 2/5, 3.4 |
| Scholomance | Rattlegore | 5/5, 0.6 | 5/5, 0.0 | 5/5, 1.2 | 5/5, 0.4 |
| Scholomance | Marduk Blackpool | 5/5, 0.2 | 5/5, 0.0 | 2/5, 3.6 | 5/5, 0.0 |
| Scholomance | Vectus | 5/5, 0.2 | 5/5, 0.6 | 0/5, 5.0 | 4/5, 2.2 |
| Scholomance | Ras Frostwhisper | 5/5, 0.2 | 5/5, 0.2 | 0/5, 5.0 | 1/5, 4.0 |
| Scholomance: Lower Halls | Instructor Malicia | 5/5, 1.4 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.0 |
| Scholomance: Lower Halls | Doctor Theolen Krastinov | 5/5, 0.2 | 5/5, 0.0 | 5/5, 1.2 | 5/5, 0.2 |
| Scholomance: Lower Halls | Lorekeeper Polkelt | 5/5, 0.0 | 5/5, 0.0 | 1/5, 4.8 | 5/5, 0.6 |
| Scholomance: Lower Halls | The Ravenian | 5/5, 0.6 | 5/5, 0.2 | 5/5, 0.2 | 5/5, 0.0 |
| Scholomance: Lower Halls | Lord Alexei Barov | 5/5, 0.4 | 5/5, 0.0 | 1/5, 4.4 | 5/5, 0.0 |
| Scholomance: Lower Halls | Lady Illucia Barov | 5/5, 0.0 | 5/5, 0.2 | 1/5, 4.2 | 0/5, 5.0 |
| Scholomance: Lower Halls | Darkmaster Gandling | 5/5, 1.2 | 5/5, 0.0 | 0/5, 5.0 | 4/5, 1.0 |

**Totals:** normal careless 94% (0.8 deaths a fight), smart 97%; heroic careless 40%, smart 73% (target about 75%).

**Tuning notes:**
- At 52-60 the kits already carry the difficulty. With every script off, a careless party won 63% on normal and a
  smart one 74% on heroic. So each script takes its share out of the kit: a batch baseline of 0.75 kit damage on normal
  and 1.0 on heroic (class `B4`), deeper cuts for kit walls (Zar'gothrax 0.5 on normal, Xavras 0.55 and the Shadow of
  the Forge 0.5 on heroic), and 1.4x heroic for the eight bosses no one ever died to (Hrun, the Crusher, the Iron Mask,
  Kasz'ar, Mossjaw, Ruzzak, Zhir'ak, the Ravenian).
- First pass: normal smart 76%, heroic smart 58%. The swarm had no cap, so a party without area damage piled up
  swarmers forever (the uncapped-ramp mistake from batch 3); now four at most.
- Known outliers: normal careless Zar'gothrax (1 of 6, a kit wall even at 0.5) and Kaz'reth (3 of 6); normal smart the
  Brood Nurse (2 of 6 while careless wins 5: the sim's smart party, not the fight; it doesn't chase her larvae any more
  and still loses, so her fight is worth a playtest look); heroic the Shadow of the Forge, Kaz'reth, the Brood Nurse,
  Lady Illucia, Rotwarden Kaz'thul, Resin-Mother, Ras Frostwhisper and Darrok (0-1 of 5; the first three are kit walls
  with scripts off).
- `qa_endgame`'s gentle wind-up check now picks an unscripted level-58 boss (the scripted ones replace the generic tricks).

### Batch 5 (levels 57-60): six runs, 46 bosses, landed 30 Nov 2026

File: `combat/encounters/batch5.py`. Kyle, 30 Nov 2026: "At higher level Dungeons we don't need a single trick either.
Not every boss needs to be identical", "No longer teaching", "Can do that from 40+". So these fights test
combinations: two mechanics a boss on normal, a third on heroic, finales with four or more over three phases, and a mix
of shapes. `patterns.py` gained five: **reflect** (spells cast at the boss come back for a window), **soak** (one big
hit shared by the party; every defensive used shrinks it), **fixate** (the kit's adds lock on the healer until
taunted), **spread** (a debuff that jumps to someone new each boss turn until cleansed), **timer** (a soft enrage).

| Run | Rule (boss fights) |
|---|---|
| Stratholme (living, Main Gate; finale Dathrohan) | The Crimson Watch: a rifleman on the wall shoots whoever's lowest every boss turn until he's dead |
| Stratholme (dead: Service Entrance and Slaughter Square; finale Rivendare) | The Plague of the City: a disease spreading to one more person every boss turn (three at most) until cured |
| Hearthglen and Mardenholde Keep (finale Victor Hale; boss scripts only) | Brand of the Heretic: they take more; still branded three turns later, their whole row goes to the pyre |
| The Drowned Palace and the Queen's Vault (finale the Echo of the Queen) | The Tide: high tide, two turns: the naga hit harder and healing is weaker (heroic: someone pulled under) |
| The Ascendant Spire and the Command Spire (finale Exarch Lucan Thessaly) | Lattice Wards: spells cast at the warded boss come back |
| The Exclusion Zone, the Reactor Hall and the Foot (finale the Wound's Heart) | Exposure: a stack on everyone each boss turn (five at most); a magic dispel clears one person (heroic: at five, a lost turn) |

Every dungeon boss in the game is now scripted, so `qa_endgame` borrows bosses (takes their script off for sections
1-7, puts it back for 8) to keep checking the generic tricks any unscripted boss falls back to.

| Dungeon | Boss | Normal careless | Normal smart | Heroic careless | Heroic smart |
|---|---|---|---|---|---|
| Stratholme | Skul | 4/4, 0.5 | 4/4, 0.0 | 0/4, 5.0 | 0/4, 5.0 |
| Stratholme | Hearthsinger Forresten | 4/4, 0.2 | 4/4, 0.0 | 1/4, 4.2 | 4/4, 0.0 |
| Stratholme | The Unforgiven | 0/4, 5.0 | 4/4, 0.0 | 0/4, 5.0 | 0/4, 5.0 |
| Stratholme | Timmy the Cruel | 4/4, 0.5 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Stratholme | Cannon Master Willey | 0/4, 5.0 | 2/4, 3.2 | 0/4, 5.0 | 0/4, 5.0 |
| Stratholme | Archivist Galford | 2/4, 3.8 | 4/4, 0.2 | 0/4, 5.0 | 4/4, 0.0 |
| Stratholme | Grand Crusader Dathrohan | 3/4, 2.0 | 4/4, 0.5 | 1/4, 3.8 | 4/4, 0.2 |
| Stratholme: Service Entrance | Magistrate Barthilas | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.8 | 4/4, 0.2 |
| Stratholme: Service Entrance | Stonespine | 4/4, 0.2 | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.0 |
| Stratholme: Service Entrance | Nerub'enkan | 3/4, 1.2 | 3/4, 2.0 | 1/4, 4.5 | 2/4, 2.5 |
| Stratholme: Service Entrance | Baroness Anastari | 4/4, 0.2 | 4/4, 0.0 | 1/4, 4.0 | 3/4, 1.5 |
| Stratholme: Service Entrance | Maleki the Pallid | 4/4, 0.2 | 4/4, 0.2 | 3/4, 2.2 | 4/4, 0.0 |
| Stratholme: Slaughter Square | Ramstein the Gorger | 3/4, 2.5 | 3/4, 1.2 | 2/4, 3.8 | 4/4, 0.5 |
| Stratholme: Slaughter Square | Baron Rivendare | 1/4, 3.8 | 0/4, 5.0 | 0/4, 5.0 | 2/4, 2.5 |
| Hearthglen | High Protector Tarsen | 3/4, 2.2 | 4/4, 1.2 | 3/4, 1.5 | 2/4, 2.5 |
| Hearthglen | Huntsman Radley | 4/4, 0.0 | 4/4, 0.0 | 3/4, 1.5 | 4/4, 0.2 |
| Hearthglen | Chirurgeon Maeve Ostrowski | 3/4, 1.5 | 4/4, 0.8 | 1/4, 3.8 | 3/4, 2.8 |
| Hearthglen | High Clerist Hendrick | 4/4, 0.5 | 4/4, 0.2 | 4/4, 0.0 | 4/4, 0.0 |
| Hearthglen | High Protector Lorik | 3/4, 2.0 | 2/4, 2.5 | 1/4, 4.0 | 2/4, 3.2 |
| Hearthglen: Mardenholde Keep | Scarlet Commander Marjhan | 3/4, 3.2 | 3/4, 2.5 | 0/4, 5.0 | 3/4, 1.5 |
| Hearthglen: Mardenholde Keep | Armsmaster Grell | 4/4, 0.8 | 4/4, 0.5 | 4/4, 0.2 | 4/4, 0.2 |
| Hearthglen: Mardenholde Keep | Drillmaster Osric Pell | 4/4, 0.8 | 4/4, 0.2 | 4/4, 0.8 | 3/4, 1.5 |
| Hearthglen: Mardenholde Keep | High General Abbendis | 4/4, 0.5 | 4/4, 0.2 | 0/4, 5.0 | 3/4, 1.5 |
| Hearthglen: Mardenholde Keep | Grand Crusader Victor Hale | 0/4, 5.0 | 1/4, 4.5 | 0/4, 5.0 | 3/4, 2.5 |
| The Drowned Palace | Lady Ssiriss | 2/4, 3.5 | 4/4, 0.2 | 0/4, 5.0 | 3/4, 2.2 |
| The Drowned Palace | The Drowned Chamberlain | 4/4, 0.0 | 4/4, 0.5 | 0/4, 5.0 | 0/4, 5.0 |
| The Drowned Palace | Tidelord Vashj'ren | 1/4, 3.8 | 0/4, 5.0 | 1/4, 4.2 | 0/4, 5.0 |
| The Drowned Palace: The Queen's Vault | The Moonguard Revenant | 4/4, 0.5 | 4/4, 0.5 | 4/4, 0.0 | 4/4, 0.0 |
| The Drowned Palace: The Queen's Vault | Magistrix Elaria the Undying | 4/4, 0.5 | 4/4, 0.0 | 2/4, 3.2 | 2/4, 2.8 |
| The Drowned Palace: The Queen's Vault | Echo of the Queen | 2/4, 4.0 | 3/4, 1.8 | 0/4, 5.0 | 2/4, 2.5 |
| The Ascendant Spire | Drillmaster Kaine Vorr | 2/4, 2.8 | 4/4, 0.2 | 1/4, 4.0 | 4/4, 0.0 |
| The Ascendant Spire | Lance-Commander Aris Thane | 0/4, 5.0 | 0/4, 5.0 | 0/4, 5.0 | 2/4, 2.5 |
| The Ascendant Spire | The Storm Choir | 4/4, 2.8 | 4/4, 1.0 | 0/4, 5.0 | 2/4, 3.0 |
| The Ascendant Spire | Archivist-Censor Mallen Roe | 3/4, 2.5 | 4/4, 0.5 | 0/4, 5.0 | 2/4, 3.8 |
| The Ascendant Spire | High Inquisitor Seren Vash | 4/4, 2.0 | 4/4, 0.0 | 2/4, 3.5 | 4/4, 0.0 |
| The Ascendant Spire: The Command Spire | The Aegis Engine | 0/4, 5.0 | 4/4, 0.2 | 0/4, 5.0 | 3/4, 2.0 |
| The Ascendant Spire: The Command Spire | Warmarshal Dravin Kell | 0/4, 5.0 | 1/4, 4.5 | 1/4, 4.8 | 2/4, 3.5 |
| The Ascendant Spire: The Command Spire | Ascendant Guard Corvo | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 | 4/4, 0.0 |
| The Ascendant Spire: The Command Spire | Ascendant Guard Lysse | 4/4, 0.2 | 4/4, 0.0 | 3/4, 3.0 | 4/4, 0.2 |
| The Ascendant Spire: The Command Spire | Exarch Lucan Thessaly | 1/4, 4.0 | 3/4, 2.0 | 0/4, 5.0 | 3/4, 1.2 |
| The Exclusion Zone | Gristlemaw | 2/4, 3.2 | 1/4, 4.8 | 1/4, 4.5 | 4/4, 0.5 |
| The Exclusion Zone | Broodmother Vexis | 2/4, 3.5 | 1/4, 4.0 | 0/4, 5.0 | 0/4, 5.0 |
| The Exclusion Zone | Archivist Nine | 4/4, 1.5 | 4/4, 0.0 | 1/4, 4.8 | 3/4, 2.0 |
| The Exclusion Zone: The Reactor Hall | The Glow-Eater | 4/4, 0.0 | 4/4, 0.0 | 1/4, 4.2 | 4/4, 0.5 |
| The Exclusion Zone: The Reactor Hall | The Stopped Man | 4/4, 2.0 | 0/4, 5.0 | 0/4, 5.0 | 0/4, 5.0 |
| The Exclusion Zone: The Foot | The Wound's Heart | 0/4, 5.0 | 0/4, 5.0 | 0/4, 5.0 | 0/4, 5.0 |

**Totals:** normal careless 69%, smart 78% (after the normal retune below); heroic careless 34%, smart 66%. Heroic
first pass was 57%: the soaks at 2.2-2.4 and uncapped heroic timers were the walls (soaks now 30% lighter on heroic,
timers five stacks of 8%). Kyle, 30 Nov: "We don't need to change heroics. Just normals." So heroic here stays a little
under batches 3-4 (73-78%); the heroic outliers are the Unforgiven, Vexis, the Chamberlain, the Stopped Man, Victor
Hale, Elaria, the Storm Choir and the Wound's Heart.

## Normal retune (30 Nov 2026)

Kyle: "keep heroic as it is but swap up normal careless so it's around 80% after lvl 20...then 70% if careless for 40+
and 60-70% at 50+", "We don't need to change heroics. Just normals."

- **The lever:** `data/balance/encounter_normal.json`, read by `Encounter.set_damage` (`combat/encounters/base.py`).
  On normal, every set-damage hit a script deals (warned blows, row hits, casts that land, soaks, and the damage over
  time it applies) is multiplied by the band for the boss's level: under 20 x1.0, 20-39 x1.8, 40-49 x1.3, 50+ x1.55.
  A party that answers the mechanic mostly doesn't feel it; a careless one does. Heroic never reads it.
- **40+ variety (Kyle: "Can do that from 40+"):** batch 4's heroic twists now run on normal too, at their normal
  numbers (two mechanics a boss), and batch 3's 40+ bosses (the Bloodsail Raider, the Lashings, the Mother Vein, the
  Cistern, the galleon) got normal values for theirs. That's why 40-49 needs a lower multiplier than 20-39.
- **Result (every scripted boss, normal, 4 fights each a policy):**

| Level | Careless | Target | Smart |
|---|---|---|---|
| Under 20 | 90% | unchanged | 97% |
| 20-39 | 82% | about 80% | 90% |
| 40-49 | 69% | about 70% | 95% |
| 50+ | 67% | 60-70% | 82% |

  The per-boss tables in the batch sections above were measured before this retune; their normal columns now read
  harder by about these margins.

## New dungeons, 17 Dec 2026: no one-note themes, and heroic-only bosses

Kyle, 17 Dec 2026: "Make the Dungeons fun, memorable, not boring tank and spanks. Use ideas from current Dungeons
etc. But don't make them monotone... Currently Dungeons are 'themes' which feels like every boss is the same. If the
theme is disease, every boss drops a disease." Then: "Then after that I feel we should audit old Dungeons + heroics",
and "Generally heroics continue mechanisms of regular dungeon but an extra boss or two in Dungeons and old bosses have
stronger + new mechanics."

So every new dungeon from here holds to these:

- **The theme is the place and the story, never the mechanic.** No two bosses in a dungeon share a mechanic or an
  answer, and none of them repeats the rule. Across a run the answers cover different class tools: defensives, an
  interrupt or stun, a dispel, kill priority, a taunt.
- **Lean boss kits.** The generic boss kit (tools/build_gilded_canopy_content.kit's "boss" shape) gives every boss the
  same heavy hit, area hit, stun, lingering damage and last stand. New bosses get a basic attack, one heavier hit with
  its own name, and one signature danger, and the script makes the fight.
- **Heroic: an extra boss or two, and the old ones stronger with something new.** A map lists its heroic-only bosses
  in `heroic_boss_positions`; `world/zone_manager.heroic_boss_positions` adds them to the boss list only when the party
  walks in on a heroic run (checked in tools/qa_heroic.py, section 9, with a negative control). Each normal boss keeps
  its mechanic on heroic, harder, and gains a new one.
- **Measured, not guessed.** Each dungeon gets its own sim (careless against smart, normal at the boss's level and
  heroic at 60 after the heroic rows are calibrated), and the content builder spawns every creature so a bad template
  fails the build, not the fight.

### The Lapidary (13-16), under the South Shardcut

File: `combat/encounters/lapidary.py`; map `tools/handbuilt_lapidary.py`; sim `tools/sim_lapidary.py`.

**The rule: Ringing Stone.** The halls are cut crystal: when an enemy dies, every other enemy in the fight takes a share
of its health (25% normal, 15% heroic). Every trash pack becomes a question of kill order, and adds chip their boss.

| Boss | Normal | Answer | Heroic: stronger, plus |
|---|---|---|---|
| Shotfirer Ness Callow (13) | Fire in the Hole: a blast on the fuller row, 2 turns' warning | brace the row | Powder Monkeys lobbing charges at the back row |
| The Old Faceter (14) | Polishing Wheel: hits harder every turn; at full speed, grit on everyone | stun or interrupt | Change of Blade on the tank from half health |
| The Slurry (15) | Settling: silt crawls back and heals it | kill the silt | every silt it takes back makes it grow for good |
| Glass-Singer Ilsa Moor (15) | Glass Voice: a resonance that shatters its target and their row at 3 | magic dispel | her Echo sings a second resonance |
| Crew-Boss Maud Varrow (16, last) | Got Your Healer: a hostage who takes a share of every blow on her; late twist, Blow the Seam at 30% | taunt or stun | the hostage bleeds, the seam at 50%, her crew comes |
| The Lens-Warden (heroic only) | | | Mirror Facets (spells reflected) and Seal Strike on the tank |
| Tunnel-Mother Krick (heroic only) | | | Cave-In (a shared soak, braced shrinks it) and a festering bite |

**Measured (17 Dec 2026, 8 fights a policy).** Normal, careless against smart, wins and average deaths: Ness 8/8 (0.9)
against 8/8 (0.6), the Faceter 8/8 (1.1) against 8/8 (0.0), the Slurry 7/8 (1.8) against 8/8 (0.2), Ilsa 8/8 (1.8)
against 8/8 (1.1), Maud 5/8 (3.2) against 8/8 (0.0). Heroic in heroic gear with consumables: careless wins 0-2 of 8 on
every boss but the Slurry and Krick at 1-2 of 6-8; smart wins 6-8 of 8 (Ness 6/8, the Lens-Warden 7/8, Krick 6/8).

### The Founders' Deep (21-25), under the Crownlands' Founders' Isles

File: `combat/encounters/founders_deep.py`; map `tools/handbuilt_founders_deep.py` (a cross: nave, transept, a chapel
at each arm, the apse); sim `tools/sim_founders_deep.py`.

**The rule: Restless Dead.** A Founders' Guard, Restless Shade or Marble Sentinel that falls rises again once, at 30%
of its health (40% heroic), while any of its company stands, unless fire or holy brought it down. It rises as a fresh
summon through the engine's reinforcement path, never by raising the dead monster.

| Boss | Normal | Answer | Heroic: stronger, plus |
|---|---|---|---|
| Excavation-Master Dorran Teague (21) | Set the Hounds: his hounds fix on the healer and savage them every turn | taunt them off | Blast the Seal across a row |
| The Bound Herald (22) | The Charge Laid: a curse that jumps to someone new every turn | curse removal (mages and druids from 18) | Hear Ye, a proclamation to interrupt |
| The Pallbearers (23) | Shared Weight: damage on one bearer is shared by all four; the procession moves through the party | area attacks | the Bearers' Dirge, a heal to interrupt |
| Lady Ermina Vael (24) | The Vigil Ends: harder every turn after a while | a race | sooner, and Held in Grief (magic dispel) |
| Founder Casimir Ardenne (25, last) | Founder's Judgement on the tank; from half health, shades who shield him | brace, then kill the shades | the Charter's Weight, a shared soak |
| The Sexton (heroic only) | | | Buried Alive, the Sexton's Spade, Last Rites (a heal to interrupt) |

**Measured (17 Dec 2026).** Normal, 8 fights a policy, careless against smart: Teague 8/8 (1.6 deaths) against 8/8
(0.6), the Herald 8/8 (1.6) against 8/8 (1.1), the Pallbearers 8/8 (0.8) against 8/8 (0.2), Ermina 8/8 (1.5) against
8/8 (1.2), Casimir 6/8 (2.1) against 8/8 (1.0). Heroic, 6 fights a policy: careless wins 0-2 of 6 and smart 4-6 of 6 on
every boss but **the Sexton**, who comes out the same careless or smart (6/8 against 7/8 at his settled numbers): his
mechanics don't separate careful play from careless in the sim. He's a gear check as he stands, and he's first on the
list for the heroic audit.

**Two bugs the sim caught while tuning.** `damage_taken_pct` is a FRACTION: Casimir's shield was first written as 25
(meaning 25%), which made him take no damage at all while his shades stood. And a hand-written script has to declare
its threat (`DANGERS`), or tools/qa_dungeon_boss_turns.py judges the boss on its lean kit alone.

### The Caelora route's six wings (26-47), scripted 17 Dec 2026

File: `combat/encounters/caelora_route.py`; lean kits `tools/lean_boss_kits.py` (the four builders call it after
their curve pass); sim `tools/sim_dungeon_bosses.py "<dungeon>" ...` (any dungeon, careless against smart, normal and
heroic, the general form of sim_lapidary). The Marrow Shaft, the Thunderwell, Vorgrun Hall's Upper Hall and Frozen Deep,
and the Admiralty Yards' Slipways and Flagship were built 14-17 Dec with no scripts, so their 28 bosses all fought
from the generic boss kit. Each now has a lean kit and a script, and the table at the top of the file lists every
boss's signature, answer and heroic twist.

**The rules.** The Marrow Shaft: *the Heart Pulses*, a warned two-turn window where everyone in the fight, both sides,
hits harder. The Thunderwell: *Lightning Rod*, a warned bolt on whoever has the most health (shield them). Vorgrun
Hall, both wings: *the Cold Deepens*, a slowing chill that a heal or a shield clears. The Admiralty Yards, both wings:
*Overtime*, a deadline after which everything the party takes grows every turn. 40+ bosses carry two mechanics on
normal.

**Four things the sims taught (worth keeping for the next dungeons).**
- A script mechanic that shares a name with a kit ability silences that ability. Eighteen of these bosses had their
  only heavier hit silenced that way, so on normal they swung a basic attack and nothing else. The kit heavies were
  renamed (`RENAME` in lean_boss_kits) and six more clashes on the script side were renamed too.
- Damage into the tank alone never kills anyone, however large: the healer keeps up. Deaths come from spikes on the
  rest of the party. `soak` splits its power across the party (2.0 there is about 40% of a health bar each), and a
  grab (`remove`) on heroic needs its damage near a level-60 health pool to matter.
- A `hold` (a stun a magic dispel clears) costs a careless party almost nothing, so the smart party that spends healer
  turns dispelling comes out worse. Ash's became a jumping mark and Dask's heroic one a shackle line to brace.
- Adds that shield the boss and respawn when killed punish the party that kills them: a careless party leaves two up
  and never sees the third cast. Ash and Coyle now get two constructs a fight (`SUMMON_CASTS`), with a stronger shield.

**Measured (17 Dec 2026), 6-12 fights a policy.** Normal: careless parties win almost every fight and lose 0.3 to 2.5
people; smart parties lose fewer, usually finish faster, and the interrupt and kill fights separate most (Quist, the
Tomb-Choir, the Anchor Heart, Vantry). Heroic: most bosses sit at careless 0-3 of 8 and smart 5-8 of 8. Three are
softer or flatter than the target and go on the heroic audit list with the Sexton: **Tunnelmaster Krrik** (careless
8/8 with 1.4 deaths against smart 8/8 with none: it separates, but the wing's opener is forgiving), **Hallwarden
Bjarnok** and **Gantry-Captain Sefton Morrow** (5-6 of 8 either way). **Queen Asvra** is the hardest heroic boss on the
route (careless 1/8, smart 3/8).

**Heroic-only bosses, one a wing** (`tools/build_route_heroic_bosses.py`; the four route builders call it last, after
lean_boss_kits, so a builder rerun can't drop them from its encounter rows). Each stands in a room that had no boss, and
asks for two things no normal boss in its wing does. On stand-in art until RH1 lands (project doc
`claude/route_heroic_bosses_art_prompt.md`).

| Boss | Wing, room | Mechanics | Heroic, 8-10 fights: careless / smart |
|---|---|---|---|
| Elder Skrrath, Half-Moulted (30) | the Marrow Shaft, the Shed Hall | Shed the Shell (brace a row), Hard New Shell (reflect) | 4/8 / 6/8 |
| Railmaster Odo Pryce (34) | the Thunderwell, the Charging Rail | Lock the Couplings (hold burst), Overcharged (tank stack, magic) | 2/8 / 6/8 |
| The Coldhearth (37) | Vorgrun's Upper Hall, the Long Hall | Banked Embers (hold burst), The Hearth Goes Out (a race) | 2/10 / 9/10 |
| The Titan's Breath (39) | Vorgrun's Frozen Deep, the Breath's Throat | Mirror of Rime (reflect), Frostbite (a stack, magic) | 0/8 / 8/8 |
| Shipwright Dorcas Fenn (45) | the Slipways, the West Slip | Pinned Under the Frame (burst), Launch the Hull (interrupt) | 0/8 / 4/8 |
| Master-at-Arms Brannoc Teale (47) | the Flagship, the Waist | Muster the Watch (taunt), Close Ranks (hold burst) | 3/10 / 7/10 |

A fifth lesson: a **drain** (the boss heals off whoever's lowest) gives the party nothing to act on, so it doesn't
separate careful play from careless any more than a hold does. Skrrath and the Coldhearth were first written with one
and came out the same either way; both were rewritten. tools/qa_heroic.py section 9 now checks every map that lists a
heroic-only boss (eight), not just the Lapidary.

### Heroic-only bosses in eighteen older dungeons, 17 Dec 2026

docs/heroic_design.md's stage 3 always meant "now and then a heroic-only boss", and none of the older dungeons got one.
One each now, in eighteen dungeons outside Caelora (`tools/build_old_heroic_bosses.py`,
`combat/encounters/old_heroic_bosses.py`). Their maps are generated or baked, so the positions live in
`data/dungeons/heroic_only_bosses.json`, which `world/zone_manager.heroic_boss_positions` reads for a zone with no list
of its own; `tools/qa_heroic_only_spots.py` loads the world and checks each spot. Every older boss already carries a
heroic trick from `combat/boss_tricks.py` (interrupt, brace or dispel), so these lean on the other answers.

| Boss | Dungeon | Asks for | Heroic: careless / smart |
|---|---|---|---|
| Grokk the Pit-Drummer | Ragefire Chasm | kill the troggs, a shared soak | 2/6 / 6/6 |
| The Dreamed Serpent | Wailing Caverns | interrupt, a race | 0/8 / 8/8 |
| Ashenmaw, Mother of the Pack | Shadowfang Keep | taunt the pups, burst to free | 5/10 / 8/10 |
| The Deep Mandible | the Broodspiral | brace a row, kill the guards | 2/6 / 4/6 |
| Tidecaller Nessara | Blackfathom Deeps | remove a jumping curse, hold spells | 0/6 / 4/6 |
| The Ridge Thorn | Razorfen Kraul | hold burst, cure the tank's poison | 0/6 / 6/6 |
| The First Trial | the Plague Depths | cure a jumping disease, kill the zombies | 2/6 / 5/6 |
| Ambrose Vell, the Writ-Forger | Stromgarde Keep | interrupt, burst to free | 1/8 / 3/8 |
| Pyre-Abbess Margarethe Strand | Scarlet Monastery: Cathedral | interrupt, taunt the zealots | 0/6 / 4/6 |
| The Appendix | the Deep Bloom | kill the scribes, hold spells | 0/6 / 6/6 |
| Custodian Tabulus | Uldaman | dispel a stack, a shared soak | 1/8 / 5/8 |
| Bilge-Mother Hettie Crane | the Lashings | cure a jumping disease, a race | 1/10 / 4/10 |
| The Mason Who Stayed | Khaz Varun | burst to free, a race | 2/8 / 4/8 |
| Mor'vash the Gatekeeper | Jaedenar | hold burst, kill the acolytes | 2/6 / 6/6 |
| The Firstborn Ember | the Emberdeep | a shared soak, hold spells | 1/6 / 5/6 |
| Smokewing, Keeper of the Bargain | the Black Ordu | brace a row, dispel the tank's brand | 2/6 / 5/6 |
| Lecturer Morlaine Vosk | Scholomance | kill the corpses, interrupt | 0/6 / 6/6 |
| Bellringer Aldous | Stratholme | dispel a jumping toll, kill the ghosts | 1/8 / 3/8 |

**What tuning them taught.**
- A melee boss's attacks must be physical. Hettie's knife, the Mason's maul, Smokewing's talons and Mor'vash's glaive
  were written in their spell schools and went straight through armour.
- tools/calibrate_heroic_bosses.py (and its hits_on) reuses one measuring tank for every boss. Once a boss kills it,
  every boss measured after reads low or not at all. A fit run here showed it; the full heroic table may carry the
  same skew. **First on the heroic audit.**
- Refitting a boss's heroic row cancels any kit-weight change made before it (the fit normalises measured damage,
  kit weight included). Fit once, then tune KIT.
- Hettie (and Fenrok on the route) measure far lighter on a lone tank than they hit a party, so their rows over-fit.
- Soft or hard, on the audit list: Ashenmaw (careless parties still win half), Vell and Bellringer (smart parties win
  three in eight).

**Fixed on the way.** "Cleared" achievements asked for heroic-only bosses on a normal run (the Lapidary's "all 7" could
never be done): they're flagged `heroic_only` now and a normal clear counts the rest. And the Atlas: 55 dungeons and
bosses had lore it couldn't show, rules on the plain Encounter base were filed as boss abilities, wings' rules
overwrote each other, and the dungeon page now has Normal and Heroic tabs (Kyle: "for atlas we likely need a basic and
heroic tab for each dungeon as they drop different stuff"). Fifteen older dungeon rules still have no Atlas text
written; they're on the audit too.

### The Eighth Ring (49-52), Aurelion's first dungeon, 17 Dec 2026

The last arc of the fallen Eighth Ring, caught in the cloud on the anchor-roots under the city
(tools/handbuilt_eighth_ring.py, tools/build_eighth_ring_content.py, combat/encounters/eighth_ring.py). Entered down
the old hoist line off the tip of the Eighth's stub past the Rest (Aurelion (35,38)); one floor, a broken crescent
with walkable cloud between its pieces. No dungeon rule; two mechanics a boss on normal, no answer repeated except in
the last boss's three phases. Four elite quests lead in from the Rest and the Skydocks (Garret, Ysolde, Corrin).

| Boss | Normal | Heroic adds | Normal careless / smart | Heroic careless / smart |
|---|---|---|---|---|
| Salvage-Captain Ottilie Brand | kill the rigs, brace the grapple's row | someone hauled off (burst) | 6/8 / 7/8 | 0/8 / 6/8 |
| The Old Bellwether | taunt the rams off the healer, brace the shared stampede | a race | 5/8 / 8/8 | 2/8 / 5/8 |
| The Last Ringwarden | hold burst through the seal, interrupt the Bell | a tank stack (magic) | 7/8 / 8/8 | 1/8 / 8/8 |
| Magistrate Odile Ashlane | dispel a jumping writ, hold spells in court | a row | 6/8 / 7/8 | 0/8 / 5/8 |
| The Eighth Anchor (last) | brace the tank blow, kill the Splinters, a race at the end | a shared soak | 6/8 / 8/8 | 2/8 / 6/8 |
| Sorrowgill, the Cloud Eel | heroic only: burst to free, cure the poison | | | 0/8 / 5/8 |

The Eighth Anchor drops the Crest-Staff of the Eighth (caster) or the Legguards of the Last Socket (strength) at 5%.

**What tuning it taught.**
- A soak's damage is split across the party and then armoured, so its power has to be big to matter: the Bellwether's
  heroic Stampede went 3.0 to 9.0 before careless parties stopped winning every run. A KIT change barely moved it.
- A caster boss's kit lands on anyone, past armour: Odile at KIT 1.5 wiped every party in 13 turns. 0.8 now.
- The Anchor's kit was arcane and named its basic after its own script mechanic: physical now, and renamed.
- The Ringwarden's danger is an interruptible cast, which the boss audit doesn't count, so the script names it.

**Fixed on the way.**
- The callboard's dungeon daily took the Atlas's last boss, which is the heroic-only one where a dungeon has one: 24
  dungeons would have sent people after a boss that isn't there on the daily's own run. It takes the last one every
  run has now; five dungeons that had no heroic daily at all have one.
- The callboard rebuild deleted the Horn's Bounty Board in Bloodhoof (it's a board too). It's left alone now.
- Rebuilding the epic table dropped four final bosses other builders had written in, and rolled ten hand-fixed world
  epics back (the 14 Dec sweep's drip and icons). The table holds the four now; existing world epics keep their
  numbers and icons.
- A dungeon's fast exit and its way in both lead to the parent map, so only one of them ever got a frame: every cave
  and dungeon with two doors has a frame on each now (24 more).
- The Atlas said "Summons 3 Splinter of the Eighth": it says Splinters now, everywhere (71 lines).

### The Oubliette (52-56), Aurelion's second dungeon, two floors, 17 Dec 2026

The High Houses' hidden gaol under the Council Ring (tools/handbuilt_oubliette.py, tools/build_oubliette_content.py,
combat/encounters/oubliette.py), entered by the stair beside the Council Hall (Aurelion (115,62)). Kyle: "make bigger
dungeons multi-floor". **The Gaol** (52-54) is cell galleries round the open shaft, two cell combs, the Ascendancy's
breach and the scholars' Study; the Chain Lift goes down to **the Forgetting** (54-56), the shaft's bottom, where the
Gnawers have chewed in. Twelve mechanics on normal and twelve different answers. Five quests from Hamid, Tavia,
Leandro, Ilaren and Idrel, started by a note in Persian sewn into the embassy's laundry.

| Boss | Normal | Heroic adds | Normal careless / smart | Heroic careless / smart |
|---|---|---|---|---|
| Head Turnkey Jory Crask | burst the cell door, brace the keys' row | a warned blow on the tank | 7/8 / 8/8 | 3/8 / 7/8 |
| Breaker-Captain Isolf Marrak | kill the cutthroats, interrupt the signal | a row | 7/8 / 8/8 | 1/8 / 7/8 |
| Proctor Aldine Sere | cure the healer's poison, hold spells | loosed specimens | 6/8 / 7/8 | 0/8 / 6/8 |
| The Hollow Warden | hold burst through the seal, remove the jumping curse | a race | 6/8 / 8/8 | 1/8 / 8/8 |
| The Bone-Sow | taunt the brood off the healer, cure the tank's disease | burst to free | 6/8 / 7/8 | 2/8 / 8/8 |
| Lord-Keeper Aubrec Thrane (last) | dispel the back row's magic, a race from 30% | a shared soak | 6/8 / 8/8 | 0/8 / 6/8 |
| Lieutenant Kessa Marrak | heroic only: brace the maul, a race | | | 4/8 / 7/8 |

The Lord-Keeper drops the Lord-Keeper's Chain of Office (healer) or the Harness of the Last Silence (agility) at 5%.

**What tuning it taught.** The Eighth Ring's lesson held: a KIT change barely moves a heroic fight, and the mechanics
careless parties skip are what separate them. Kessa is still a little soft on careless parties (four in eight win);
she's on the heroic audit.

**Fixed on the way.** A floored dungeon's encounter rows must name the bosses in map order, because the Atlas lists a
run's bosses that way and the callboard's daily asks for the last one: alphabetical order sent the daily after the
Hollow Warden. The Ponaturi Matriarch's plain debuff became a hit that carries it, the shape the boss-turn fixer uses,
so she stops sitting on the 30% passive line.

### The Spire's Root (60), Aurelion's pure-60 dungeon, three floors, 17 Dec 2026

The anchor that holds Aurelion in the sky, and the Ascendancy's last push to take it (tools/handbuilt_spires_root.py,
tools/build_spires_root_content.py, combat/encounters/spires_root.py). In by a crystal rift on the palace isle
(Aurelion (114,113)). **The Undervaults**: a vaulted nave with vaults off both sides. **The Brace Halls**: a rotunda
round the anchor's shaft, with the three braces' halls off it; the Veyr hall ends in the cut, and nothing is in it.
**The Anchor Heart**: a long bridge over the drop to a diamond of crystal round the anchor. Three quests from the Keeper
of the Spire, Councillor Thalos and the First Speaker; none of them speaks about the braces.

| Boss | Normal | Heroic adds | Normal careless / smart | Heroic careless / smart |
|---|---|---|---|---|
| Siege-Marshal Helmund Bramm | kill the second wave, brace the volley | a warned blow on the tank | 6/8 / 7/8 | 1/8 / 6/8 |
| The Root Sentinel | hold burst through the ward, interrupt the sounding | a race | 5/8 / 8/8 | 0/8 / 8/8 |
| The Stone Hand | taunt the fists off the healer, burst to free | a shared soak | 5/8 / 6/8 | 0/8 / 5/8 |
| Grand Artificer Isembard Tolle | cure the tank's poison, hold spells | lens constructs | 7/8 / 8/8 | 0/8 / 5/8 |
| Cutter-General Odalys Vantren | remove the jumping curse, cure the back row's disease | a row | 6/8 / 6/8 | 0/8 / 5/8 |
| Hierarch Cassius Morvaine (last) | dispel the healer's binding, kill the shards from 50%, a race from 20% | a shared soak | 5/8 / 6/8 | 0/8 / 5/8 |
| Halverd, the Last Spireguard | heroic only: brace the glaive, interrupt the call, a race | | | 0/8 / 7/8 |

The Hierarch drops the Vestments of the Bound Hierarch (caster) or the Breastplate of the Anchor-Bearer (strength) at 5%.
Vantren and the Hierarch separate careful from careless play only a little on normal; both are on the audit list.

### The Sundered Bastion (39-43), the Veyrward March's dungeon, two wings, 17 Dec 2026

Caelora had no dungeon between Vorgrun Hall (35-39) and the Admiralty Yards (43-47). Kyle: "Gap first", "The fallen
bastion", "Two wings". The March's story already retakes the south bastion through its Undercroft, so this picks up
after it: the keep's own garrison was sealed inside when the bastion broke away and has held it against everyone all
season, and under it, in the footings, the Ascendancy sawed the piers through to drop it and told nobody. The Keep
(39-41) and the Footings (41-43) are separate runs, each with its own door on the Fallen Bastion, final boss, two
epics, heroic-only boss, callboard daily and Atlas page (tools/handbuilt_sundered_bastion.py,
tools/build_sundered_bastion_content.py, combat/encounters/sundered_bastion.py). No dungeon-wide rule. Every boss has
a full kit of its own on top of its mechanics (Kyle: "dont make bosses boring").

| Boss | Wing | Normal asks for | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|---|---|
| Sergeant-at-Arms Brunn Halloway | Keep | kill the levies, the tank's defensive | 6/8 / 7/8 | 7/12 / 9/12 (soft) |
| Quartermaster Wynne Harrow | Keep | cure the poison, taunt the hounds | 5/8 / 8/8 | 0/8 / 8/8 |
| Skyreaver Talvesh | Keep | remove a jumping curse, hold burst | 7/8 / 8/8 | 0/8 / 6/8 |
| Castellan Odo Brevard | Keep | dispel the magic, then a race | 5/12 / 12/12 | 0/8 / 8/8 |
| Brother Anselm Croy (heroic) | Keep | cure the disease, hold spells | | 1/8 / 8/8 |
| Chief Sapper Maudie Renn | Footings | brace a row, burst to free | 6/12 / 9/12 | 0/8 / 5/8 |
| The Cistern Keeper | Footings | dispel the magic, hold burst | 5/8 / 8/8 | 0/8 / 7/8 |
| The Cracked Keystone | Footings | the tank's defensive, hold spells | 3/12 / 9/12 | 3/8 / 8/8 |
| Engineer-Commander Lysander Quell | Footings | kill the crews, interrupt | 3/8 / 7/8 | 0/8 / 8/8 |
| The Wind in the Crack (heroic) | Footings | taunt the hounds, keep everyone topped up | | 2/12 / 7/12 |

**What tuning them taught.**
- A shared soak is a cliff in the sim, not a skill check: Brevard's Last Order at 2.2 killed nobody and at 2.8 killed
  both parties alike, because bracing shrinks it for careless and smart the same way. On normal it can't tell them
  apart, so both soaks here are heroic twists and the normal fights lean on answers the smart party actually takes.
- `hold` in patterns.py is a stun that a magic dispel clears, not "stop attacking". Counting it as its own answer
  would repeat a dispel in the same wing.
- Full kits add damage the lean kits never had: the first pass killed smart parties more than careless ones (Brunn,
  Brevard). The kit weight comes down and the danger moves into the mechanics a smart party answers.
- Brunn's heroic stays soft: his levies cost the smart party as much time as they save. On the audit list.

## The old-dungeon audit: Kyle's answers, 17 Dec 2026

Nothing scripted in batches 1-5 (29-30 Nov) has been audited yet: 23 encounter files, about 290 bosses. Each boss
there has its own mechanic, but almost every dungeon has a rule that touches every fight (Ragefire's Invoker chants at
all seven bosses), some answers repeat inside a dungeon (Bazzalan and Zhurra are both "kill the adds"), every boss
carries the same generic kit, and the old bosses' heroic sides were never reworked. Kyle's answers:

- **Dungeon rules:** "for teaching maybe about 25-30% of the fights max? I do want variety". A rule may reach at
  most a quarter to a third of a dungeon's fights; everything else is the bosses' own.
- **Kits:** "No bro, dont make bosses boring. Each dungeon should be memorable! Dont make things boring". Don't
  strip kits to the lean shape. Replace the copy-paste generic kit with kits written for each boss, as rich as the
  fight wants.
- **Order:** low to high, Ragefire first.
- **The 17 Dec dungeons too:** the thirteen Caelora dungeons built with lean kits get richer kits in the audit as
  well (Kyle, "Yes, richer kits").
- **First:** a dungeon for Caelora's 40-42 gap (none between Vorgrun Hall at 39 and the Admiralty Yards at 43).
- Also on it: the calibrator's shared-tank bug (first on the heroic side), the soft or hard heroics already listed
  (Sexton, Krrik, Bjarnok, Morrow, Asvra, Ashenmaw, Vell, Bellringer, Kessa, Vantren, Morvaine, Grulgash, Corvin Ash), and fifteen rules
  with no Atlas text.

### Audited: Ragefire Chasm (13-17), 17 Dec 2026

- **The rule** (the Searing Blade's chanting Invoker) used to run in all seven fights and Grokk's; it runs in two of
  eight now, Jergosh's and Grulgash's (`BossRule.ONLY`, new in combat/encounters/base.py).
- **Seven bosses, seven answers.** Three fights asked for kill priority on top of the rule, and two asked the tank to
  brace. Now: Oggleflint's troggs go for the healer (taunt), Taragaman's Molten Hide (hold melee), Jergosh's Dark
  Mending (interrupt), Bazzalan's Venom on the tank (cure the poison), Grulgash's Pit-Hammer (the tank's defensive),
  Zhurra's Blood Hex jumping person to person (remove the curse), Cinderfang's Cinder Spray on a row (brace).
  Oggleflint, Bazzalan, Zhurra and Cinderfang are on the pattern library now; the heroic twists are a shared roar,
  Fire Nova, Searing Chains, a Garrote, the quake, Hex of Weakness and Pyroclasm.
- **Kits** (tools/audit_dungeon_bosses.py): each boss's own, with the shared generic moves gone (Crushing Blow and
  Enrage on three bosses, Shadow Rend and Wave of Dread on two, Searing Blast and Inferno Surge on two). Grulgash's and
  Taragaman's basic attacks shared a name with their own mechanics, so the script had been silencing them.
- **Heroic rows** refitted with a fresh tank for each boss (the calibrator's shared-tank skew, first on the heroic
  list, is gone for Ragefire).
- **Lore**: Bazzalan's shamans, Zhurra's blood mending and Cinderfang's frenzy rewritten to the new fights.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Oggleflint | 8/8 / 8/8 | 6/12 / 9/12 |
| Taragaman the Hungerer | 8/8 / 8/8 | 0/8 / 8/8 |
| Jergosh the Invoker | 8/8 / 8/8 | 0/8 / 7/8 |
| Bazzalan | 8/8 / 8/8 | 3/8 / 8/8 |
| Grulgash the Pitbreaker | 8/8 / 8/8 | 10/12 / 12/12 (soft) |
| Acolyte Zhurra Bloodhex | 8/8 / 8/8 | 2/8 / 8/8 |
| Cinderfang | 12/12 / 12/12 | 1/8 / 6/8 |

Under 20 the normal target is careless about 90%, smart nearly always (the 30 Nov retune), so these are on it.

**Checked, and not a bug: heroic set damage.** A misread fight log (target health after the whole turn, not the
hammer's own hit) suggested old dungeons' heroic hits were sized at the boss's normal level. They aren't: a heroic
boss is level 60 inside `set_damage` (Grulgash's 4.5 hammer is about 20,000 against a level-60 tank's 4,500 health
scale). Grulgash's heroic still doesn't separate, for a reason not yet found; on the audit list.

### Audited: Sunken Grotto of the Deep (7-12), 17 Dec 2026

- **The rule** (the tide) ran in all three fights; it runs only in Captain Blackwake's now, in the flooded wreck.
- **The fights** already asked for three different answers (hold burst through Old Ironshell's shell, a defensive on
  whoever carries Blackwake's Black Spot, kill Ves'thalla's Coralspeaker), so they stay. Ironshell's defend hint now
  goes up the moment he shells, not on the shell's last turn.
- **Kits** (tools/audit_dungeon_bosses.py): all three shared Crushing Blow and Enrage, and Ironshell's and Blackwake's
  carried moves their own scripts silence. Each boss has its own kit now. Lore already matched the fights.
- **Heroic** twists were small for level 60 (Ironshell's crush 1.4, Blackwake's cut 1.0, Ves'thalla's curse 0.5);
  raised, and the rows refitted one boss at a time.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Old Ironshell | 8/8 / 8/8 | 8/12 / 11/12 |
| Captain Silas Blackwake | 8/8 / 8/8 | 5/12 / 10/12 |
| Ves'thalla the Shrinekeeper | 8/8 / 8/8 | 0/8 / 8/8 |

**Warned tank-busters, found and fixed (17 Dec 2026).** Ironshell, Grulgash and Brunn all hinge on a warned blow the
tank should brace for, and careful play barely paid on any of them. Kyle: "since we dont have just ONE tank in the
game...". Three causes:
- **A game bug: most tank classes couldn't brace.** `braced()` (combat/encounters/base.py) only knew cuts to damage
  taken, dodge and absorb shields. Holy Shield, Brace, Stoneguard and Blanket of Stars raise block, Divine Shield and
  Bolstered Form raise armour, Last Stand raises health, and the scripts ignored them all, so a paladin, guardian,
  mountain king, starcaller, reaper or sun cleric tank could press its defensive and the warned blow still landed in
  full. A short buff (six turns or less) with real block, parry, armour, magic resistance or extra health braces now.
- **A game bug the other way: some buffs braced forever.** Long buffs that cut damage taken (the warrior's Vigilance,
  Shrouded Stars, Boon of the Turtle) braced whoever carried them for the whole fight. Nothing that starts longer
  than six turns braces now. Every bracing consumable and item proc in the game lasts four turns or less.
- **The sim only ever sent a warrior to tank.** `tools/sim_dungeon_bosses.py` now rotates every fight through all
  twelve tank specs (`--tanks all`, the default; `--tanks warrior` gives the old runs). There's no Defend button
  (Kyle: "we dont have a defend button"), so bracing is a cooldown, a shield or a potion; the sim's smart tank keeps
  its cooldown for the warning in a boss fight and only panics under 30%.

After: Old Ironshell heroic careless 9/12, smart 12/12; Brunn heroic careless 7/12, smart 12/12. Grulgash still
doesn't separate (careless 10/12 at any hammer size up to 12): a careless party loses the tank once and still wins,
so his health and kit need retuning together. On the audit list. Results measured before this change used the
warrior every fight, so they read a little differently now.

### Audited: The Hanging Deep (10-12), 17 Dec 2026

- **The rule** (the sway) ran in all five fights; it runs only in the Underjaw's now, out over the drop.
- **Five bosses, five answers.** Galewing and Skarn both asked for an interrupt or stun, and the Anchor-Warden ("burst
  the shield off") and the Underjaw ("burst them free") both asked for a damage race. Now: kill Ash's lads, interrupt
  Galewing, hold burst while the Anchor-Warden's Warding Plates hold, cure Skarn's Eaten Alive poison on the tank,
  burst the Underjaw's victim free. Heroic: Ash's Clear the Site on the front row, Galewing's fledglings, the
  Anchor-Warden's tenders guarding it, Skarn's drones driving her, the Underjaw's frozen fog.
- **Kits** were already the pilot's own (no shared generic moves), so they stay.
- **Ash calls his lads himself on heroic.** His kit's summon hardly ever fired (a boss throws its biggest ready attack
  first), so the lads that make his fight were mostly never there.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Foreman Corvin Ash | 12/12 / 12/12 | 10/12 / 10/12 (soft) |
| Old Galewing | 12/12 / 12/12 | 0/12 / 12/12 |
| The Anchor-Warden | 12/12 / 12/12 | 8/12 / 11/12 |
| Brood-Mother Skarn | 12/12 / 12/12 | 5/12 / 12/12 |
| The Underjaw | 12/12 / 12/12 | 5/12 / 9/12 |

Ash's heroic doesn't separate at any setting tried: the smart party's time on the lads costs as much as the lads cost
a careless one. Kill-the-adds fights may be the next pattern like the tank-busters were; on the audit list.

### Audited: The Lapidary (13-16), 17 Dec 2026

- **The rule** (Ringing Stone) stays on every trash pull, where it's the dungeon's identity, but of the boss fights only
  Callow's and the Slurry's ring now, the two where enemies dying is part of the fight. It used to ring in all seven.
- **Kits**: built lean on 17 Dec (a basic, a heavier hit, one danger); each boss now has its own full kit in
  tools/build_lapidary_content.py: a move that's theirs (Burning Fuse, Grit in the Eyes, Clinging Silt, Shattering
  Chorus and Lingering Note, Crew Swing, Blinding Flare, Thrash) and a desperation move late in the fight. In the
  builder, not the audit tool, because builders are rerun when art lands.
- The fights already asked for seven different answers; heroic rows refitted, heroic kit weights eased to match.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Shotfirer Ness Callow | 12/12 / 12/12 | 0/12 / 9/12 |
| The Old Faceter | 11/12 / 12/12 | 0/12 / 12/12 |
| The Slurry | 10/12 / 12/12 | 0/12 / 11/12 |
| Glass-Singer Ilsa Moor | 11/12 / 12/12 | 1/12 / 11/12 |
| Crew-Boss Maud Varrow | 9/12 / 12/12 | 0/12 / 12/12 |
| The Lens-Warden (heroic) | | 7/12 / 12/12 |
| Tunnel-Mother Krick (heroic) | | 4/12 / 11/12 |

### Audited: Wailing Caverns (19-24), 17 Dec 2026

- **The rule** (the dreaming, a magic dispel) ran in all twelve fights; it runs in Anacondra's, Cobrahn's and Kresh's
  now. It was going to be Verdan's, but his vines already ask for a magic dispel.
- **Repeats fixed**: four fights asked for an interrupt and three for a brace. Mutanus keeps Nightmare Sleep only on
  heroic (his normal fight is the Thundercrack race), Drowsyroot's pollen is cured (a disease stack on the healer),
  Sporeback's spores are cured (a poison stack on the tank, with Swell as his heroic race), and Skum's roar became
  Static Hide (spells come straight back for two turns, casters hold) with Lightning Nova as his heroic interrupt.
- **Kits**: the bosses shared Thorned Lash, Wild Surge, Lightning Bolt, Crushing Blow, Enrage and Thorn Burst. Each
  has its own now in tools/audit_dungeon_bosses.py (WAILING), with a desperation move late in most fights. Lore
  rewritten for Skum, Drowsyroot and Sporeback, whose fights changed.
- Heroic rows refitted, then Kresh, Pythas, Skum, Verdan, Mutanus, Hissfang and Sporeback hardened and Cobrahn eased.
- **Sim-blind, on the audit list**: Kresh (top up the target), Verdan (keep a dot on him, dispel the healer) and Old
  Hissfang (hurt him to free someone) ask for things the careless party already does (it heals, dispels and keeps its
  dots rolling), so the sim can't tell careful from careless there. Not padded with raw damage.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Lady Anacondra | 12/12 / 12/12 | 0/12 / 12/12 |
| Lord Cobrahn | 12/12 / 12/12 | 7/12 / 10/12 |
| Kresh | 12/12 / 12/12 | 11/12 / 11/12 |
| Lord Pythas | 12/12 / 12/12 | 5/12 / 10/12 |
| Skum | 12/12 / 12/12 | 2/12 / 12/12 |
| Lord Serpentis | 12/12 / 12/12 | 5/12 / 12/12 |
| Verdan the Everliving | 12/12 / 12/12 | 12/12 / 12/12 |
| Mutanus the Devourer | 12/12 / 12/12 | 8/12 / 12/12 |
| Old Hissfang (rare) | 12/12 / 12/12 | 10/12 / 11/12 |
| Drowsyroot the Dreamer (rare) | 12/12 / 12/12 | 0/12 / 12/12 |
| Sporeback the Bloated (rare) | 12/12 / 12/12 | 5/12 / 12/12 |
| The Dreamed Serpent (heroic) | | 0/12 / 12/12 |

### Audited: Widow's Lair (17-19), 17 Dec 2026

- **The rule** (lair venom, cure the poison) ran in all three fights; it runs in Silka's now. One fight in three is the
  closest a three-boss dungeon gets to Kyle's 25 to 30%.
- **Repeat fixed**: Velaxis's Widow's Kiss asked for the same poison cure as the rule. Her fight is Brood Call now:
  hatchlings drop in and go for the healer (the tank taunts them off), which no other fight here asks for. The kiss
  stays in her kit as a plain dot. Her heroic is a Silk Cocoon from 60% (hold your burst) and Necrotic Venom from 25%,
  harder every turn (a race); the old Brood Wardens and the venom on everyone are gone with the rewrite. Checked in a
  fight log: the hatchlings lock on the healer, the cocoon goes up, and both phase lines fire.
- **Kits**: the three shared Crushing Blow, Enrage and two cleaves; each spider has her own in
  tools/audit_dungeon_bosses.py (WIDOW). Velaxis's lore no longer promises the kiss and the wall.
- Heroic rows refitted; Silka's brood drives her harder, Skitter's silk comes more often and binds for three turns,
  and Velaxis's cocoon and venom are stronger. Silka's Web Wrap is sim-blind like Old Hissfang's coil.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Broodmother Silka | 12/12 / 12/12 | 4/12 / 10/12 |
| Weaver Skitter | 12/12 / 12/12 | 6/12 / 9/12 |
| Matriarch Velaxis | 12/12 / 12/12 | 5/12 / 9/12 |

### Audited: The Meridian Athenaeum and the Sealed Wing (18-23), 17 Dec 2026

- **No rule to trim**: Graduation is a reward, not a mechanic, and every fight was built around its own signature.
  The fights already overlap less than their adds suggest (kill the star before it burns, choose which assistant to
  break, kill the cases before it feeds), so the mechanics stand.
- **Kits**: already each boss's own, except the desperation move every one of them called Last Stand. Each has its
  own name now (No Extensions, The Last Clear Night, Closing Time, Out of Spec, Emeritus, Specimen Rage, Queen at
  Bay, Aperture Wide Open, Founder's Resolve), set in tools/build_meridian_athenaeum_content.py. Rerunning that
  builder also rewrites the boss loot file and undoes later loot passes, so it was run for the kits and the loot
  change was thrown away. Don't rerun it blind.
- **Stalling**: careless parties beat the Masterwork, the Dean and the Founding Specimen on heroic by stretching the
  fight to nearly twice the careful party's length. Each now has a heroic soft enrage (Past Tolerance, The Hour Is
  Late, Grows Restless) a little past where a careful party finishes. The sim's turn count includes every actor;
  these bosses only get 12 to 14 turns of their own in a careful fight, which is what the thresholds are set to.
- **Solenne's normal was too hard** before the audit touched it (careless 0/12, careful 8/12, likely since the
  bracing fix and the tank rotation): the Seal's crush, the weight at the end and her kit are lighter on normal now.
  Her heroic keeps its own full weights (a key missing from HEROIC falls back to NORMAL, so they're pinned).
- Heroic: the Keeper's Overdue hits harder and files people more often; the Breach-Queen, the Lens and Solenne are
  harder. **Sim-blind, on the audit list**: the Keeper (interrupt or lose someone, and careless parties win two
  down), the Breach-Queen (hurt her to free someone) and the Lens (defend the target, which careless parties half do
  anyway).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| The Proctor | unchanged | 8/12 / 12/12 |
| Astronomer Venn's Echo | unchanged | 6/12 / 12/12 |
| The Keeper of the Index | unchanged | 11/12 / 12/12 |
| The Masterwork | unchanged | 8/12 / 12/12 |
| Dean Aurelian Vey | unchanged | 0/12 / 10/12 |
| The Founding Specimen | 12/12 / 12/12 | 5/12 / 12/12 |
| The Breach-Queen | 11/12 / 12/12 | 12/12 / 12/12 |
| The Downward Lens | 12/12 / 12/12 | 12/12 / 12/12 |
| Archmagister Solenne | 8/12 / 12/12 | 2/12 / 12/12 |

### Audited: The Broodspiral (18-24), 17 Dec 2026

- **The rule** (the hive clock: larvae that drive the boss, kill them) ran in every fight but the Broodguard's; it
  runs in the Carapace Warden's and Mother Amberwing's now, two fights of eight. It shares its answer with the
  Broodguard's larval screen on purpose: the rule teaches the brood and the Broodguard examines it.
- **Repeats cut**: the Broodkeeper's Tenders and the Queen's Royal Guardians were two more "kill the adds" fights
  beside the screen; both are heroic only now. The Queen's kit also summoned the Guardians by itself, which would
  have brought them back on normal, so that summon is gone. Two interrupts remain (the Broodkeeper's Mending and
  Skrix's swarm), kept because the swarm is the whole of an optional rare's fight and no other answer fits it in the
  sim.
- **Kits**: the bosses shared Crushing Blow, Enrage, Sweeping Cleave, Thorned Lash, Thrashing Storm and Wild Surge;
  each has its own in tools/audit_dungeon_bosses.py (BROOD). The Broodkeeper's kit heal had her mechanic's name and
  is Resin Salve now. The Queen's lore no longer promises the Guardians.
- **Heroic**: rows refitted. The Broodkeeper's mending and Tenders heal more (careless parties stalled her out), the
  Broodguard and Queen came down (careful parties lost half), and the Deep Mandible has a soft enrage, The Hive
  Stirs. **Sim-blind, on the audit list**: Gnash (hurt him to free someone).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Carapace Warden | 12/12 / 12/12 | 5/12 / 9/12 |
| The Broodkeeper | 12/12 / 12/12 | 3/12 / 12/12 |
| Larval Broodguard | 12/12 / 12/12 | 2/12 / 11/12 |
| Broodspiral Queen | 12/12 / 12/12 | 4/12 / 11/12 |
| Mother Amberwing (rare) | 12/12 / 12/12 | 5/12 / 10/12 |
| Gnash the Hollow-Maw (rare) | 12/12 / 12/12 | 12/12 / 12/12 |
| Chitterlord Skrix (rare) | 10/12 / 12/12 | 4/12 / 12/12 |
| The Deep Mandible (heroic) | | 5/12 / 9/12 |

### Audited: Shadowpine Altar (21-24), 17 Dec 2026

- **The rule** (the Curse of Fenris, decurse) ran in all three fights; it runs in Alpha Fenris's now, where his howl
  deepens it. Tael's Moonbane still lays it, but his answer is the interrupt. The three fights now ask for a disease
  cure (Aldric), an interrupt (Tael) and decursing with a brace (Fenris).
- **Kits**: the three shared Crushing Blow and Enrage, and Tael's kit had a plain curse DoT named after the rule. Each
  has their own now in tools/audit_dungeon_bosses.py (SHADOWPINE); Tael's DoT is Moonstone Ache, with no curse to
  remove. Lore already matched the fights.
- **Heroic**: rows refitted; Aldric's Marrow Shatter and Grave Rot are heavier, and Fenris came down (careful parties
  lost three in four). **Sim-blind, on the audit list**: Aldric and Fenris. Their answers (cure the disease, decurse,
  brace) are things the careless party already does, so no tuning separates the two; both are left at a moderate
  difficulty rather than padded.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Bonewarden Aldric | 12/12 / 12/12 | 11/12 / 11/12 |
| Curse Keeper Tael | 12/12 / 12/12 | 1/12 / 11/12 |
| Alpha Fenris | 12/12 / 12/12 | 8/12 / 7/12 |

### Audited: Shadowfang Keep (21-25), 17 Dec 2026

- **The rule** (the keep remembers: a Tormented Officer haunts someone, kill it) ran in all five fights; it runs in
  Baron Silverlaine's now, one in five. His keep, his officers.
- **Answers** were already all different on normal (brace, heal through or shield, magic dispel, poison cure,
  interrupt and decurse), so the mechanics stand.
- **Kits**: already mostly their own; the generic Crushing Blow, Enrage, Shadow Rend and Dark Frenzy are renamed per
  boss and nothing else changed (a new RENAMES pass in tools/audit_dungeon_bosses.py, tagged like the authored kits).
- **Heroic**: rows refitted. Rethilgore's crack, Silverlaine's wail, Fenrus's rage and Arugal's void bolt hit harder;
  three of those are interrupt or stun answers, which the careless party never gives. **Sim-blind, on the audit
  list**: Rethilgore (brace, which careless parties half do anyway), Razorclaw (heal through or shield) and Ashenmaw
  (careless parties still taunt and burst).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Rethilgore | 12/12 / 12/12 | 10/12 / 10/12 |
| Razorclaw the Butcher | 12/12 / 12/12 | 12/12 / 12/12 |
| Baron Silverlaine | 12/12 / 12/12 | 1/12 / 10/12 |
| Fenrus the Devourer | 12/12 / 12/12 | 4/12 / 11/12 |
| Archmage Arugal | 12/12 / 12/12 | 5/12 / 11/12 |
| Ashenmaw, Mother of the Pack (heroic) | | 11/12 / 12/12 |

### Audited: Ambermill Tower (21-23), 17 Dec 2026

- **The rule** (unstable magic, dispel the overload before it bursts) ran in all three fights; it runs in Magister
  Hawren's now, the first fight, where the lesson belongs. The answers were already distinct (casters hold, brace,
  interrupt and a race), so the mechanics stand.
- **Kits**: Hawren's and Atiesh's each carried a move called Arcane Overload, the rule's name, and Helbrim had the
  generic Thorned Lash and Wild Surge. Renamed (Ward Spark, Orrery Overload, Caustic Lash, Second Bottle).
- **Heroic**: rows refitted. Hawren came down (careful parties lost two in three), Helbrim's elixir hits much harder
  and longer if no one braces, and Atiesh banishes for longer with a heavier collapse.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Magister Hawren | 12/12 / 12/12 | 1/12 / 10/12 |
| Apothecary Helbrim | 12/12 / 12/12 | 9/12 / 12/12 |
| Archmage Atiesh | 12/12 / 12/12 | 6/12 / 12/12 |

### The careless party changed, and a correction, 17 Dec 2026

Several audit sections above call fights "sim-blind" because "the careless party already dispels, cures or
interrupts". That was wrong: tools/sim_viability's careless party never cleansed, cured or interrupted. What it did do
was press a defensive at 60% health, which left careless tanks braced by accident for warned tank-busters, and keep its
DoTs up and keep hitting the boss as part of an ordinary rotation. Kyle: "change the careless". Careless parties now
reach for a defensive only under 35%. The fights whose answer is a cleanse, a cure or an interrupt (Aldric, Fenris,
Verdan's vines, the Keeper, Kresh) were under-tuned, not sim-blind, and are retuned in the smoketest below. Truly
sim-blind are only the fights answered by keeping a DoT up (Verdan's bark) or by hitting the boss (the "hurt it to
free them" removals), because careless players do those anyway.

### Smoketest with the new careless party, 17 Dec 2026

Every audited dungeon plus the Sundered Bastion, careless parties only (smart parties didn't change), six fights a boss,
then twelve for anything flagged (tools/sim_dungeon_bosses.py --policies careless). Normal targets are Kyle's: careless
around 80% from level 20 and around 70% at 40+ (data/balance/encounter_normal.json).

- **Normal, too hard, eased**: the Proctor (5/12 to 11/12), Venn (7 to 10), the Dean (5 to 11) in the Athenaeum, by
  normal kit weight (each pinned at 1.0 on heroic, since a missing HEROIC key falls back to NORMAL); in the Sundered
  Bastion, Brevard (6 to 9), Renn (4 to 9), the Cistern Keeper (5 to 12), Quell (4 to 9) by normal kit weight, and the
  Cracked Keystone (2 to 10), whose killer was careless casters casting into Crystal Facets, by a lighter reflect and
  blow on normal. Solenne sits at 9/12. The heroic-only bosses' normal rows don't count.
- **Heroic, still too soft for careless parties** (twelve fights): Kresh 10, Aldric 11, Fenris 9, the Keeper 11, the
  Masterwork 9, Helbrim 10, Ash 10, Grulgash 10, Rethilgore 9. Retuned in the next section.

### Heroic retune after the smoketest, 17 Dec 2026

Twelve fights each, both parties:

| Boss | Change | Heroic: careless / smart |
|---|---|---|
| The Masterwork | Past Tolerance +25% a turn | 8/12 / 12/12 |
| Apothecary Helbrim | Elixir of Fury +130% | 7/12 / 12/12 |
| Grulgash the Pitbreaker | Quake Slam 0.9 | 7/12 / 10/12 |
| Foreman Corvin Ash | Clear the Site 2.4, bossing +80% | 9/12 / 10/12 |
| Kresh | Snapping Jaws 2.6 | 10/12 / 12/12 |
| Bonewarden Aldric | Marrow Shatter 3.6 | 11/12 / 11/12 |
| The Keeper of the Index | Overdue 4.2 | 11/12 / 12/12 |
| Rethilgore | Skull Crack 2.0, +50% wind | 11/12 / 10/12 |
| Alpha Fenris | reverted (2/12 and 1/12 at a heavier curse) | 9/12 / 7/12 |

Kresh, Aldric, the Keeper and Rethilgore: checked in a fight log, the careless party really does take the warned hit
unbraced (twelve of seventeen times on Rethilgore) and loses a member to it most fights, but the other four finish the
boss. The cost of careless play there is a death, not a wipe; raising the hit further only starts costing careful
parties too, which is what happened to Fenris. Left as they are. Fenris is a design problem rather than a number:
decursing costs careful parties turns that his curse never repays, so careful play scores worse. On the audit list.

### Audited: The Founders' Deep (21-25), 17 Dec 2026

- **Already built to the audit's rules** the same day: every boss asks for something different (taunt, decurse, area
  damage, a race, a brace with adds at the end; the Sexton heroic only) and the Restless Dead rule lives in the trash.
- **Kits**: built lean, now richer per Kyle's "Yes, richer kits", in tools/build_founders_deep_content.py: each boss
  gains moves that are only theirs (Pick to the Shin, Blasting Powder, Writ of Attainder, Read Aloud, The Bier Sweeps,
  Dead Weight, Widow's Veil, Kept Vigil, Founder's Rebuke, Charter-Burn, Grave Damp) and a desperation move late in the
  fight. Rerunning the builder changed only the kits.
- **Tuning** (measured with the new careless party): Teague's normal was far too hard with the richer kit (careless
  3/12, careful 5/12) and comes down; heroic rows refitted, then Teague, Casimir and Ermina eased on heroic.
  Ermina's fight is a race, which careless and careful parties run alike.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Excavation-Master Dorran Teague | 10/12 / 12/12 | 1/12 / 8/12 |
| The Bound Herald | 10/12 / 12/12 | 0/12 / 12/12 |
| The Pallbearers | 9/12 / 12/12 | 5/12 / 9/12 |
| Lady Ermina Vael | 12/12 / 12/12 | 8/12 / 8/12 |
| Founder Casimir Ardenne | 10/12 / 11/12 | 5/12 / 8/12 |
| The Sexton (heroic) | | 5/12 / 11/12 |

### Audited: Blackfathom Deeps (24-27), 17 Dec 2026

- **The rule** (things in the water: a hydra for the healer, taunt it off) ran in all eight fights; it runs in
  Ghamoo-ra's and Gelihast's now, two of seven bosses.
- **Repeats fixed**: Sarevess and Kelris both asked for an interrupt, and Lorgus and Aku'mai both for a poison cure.
  Kelris's Mind Sleep lands straight away on normal (a magic dispel wakes them) and is only gathered on heroic.
  Aku'mai's Poison Cloud is heroic only, so his normal fight is the two light phases a last boss at this level gets
  (the rage, brace; the slams, a race); his lore no longer leads with the poison.
- **Kits**: the generic Crushing Blow, Sweeping Cleave, Enrage, Thorned Lash and Wild Surge renamed per boss.
- **Tuning**, with the new careless party: Sarevess's normal was too hard (careless 3/12) and her fork comes down on
  normal; heroic rows refitted, then Ghamoo-ra, Lorgus, Serra'kis, Kelris and Aku'mai hardened. **On the audit
  list**: Ghamoo-ra (breaking the shell is burst the careless party deals anyway), Gelihast (hurt him to free
  someone) and Kelris (a healer asleep for three turns costs careless parties a member, not the fight).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Ghamoo-ra | 12/12 / 12/12 | 11/12 / 11/12 |
| Lady Sarevess | 12/12 / 12/12 | 7/12 / 12/12 |
| Gelihast | 12/12 / 12/12 | 10/12 / 9/12 |
| Lorgus Jett | 12/12 / 12/12 | 8/12 / 12/12 |
| Old Serra'kis | 12/12 / 11/12 | 9/12 / 11/12 |
| Twilight Lord Kelris | 12/12 / 12/12 | 12/12 / 12/12 |
| Aku'mai | 12/12 / 12/12 | 8/12 / 12/12 |
| Tidecaller Nessara (heroic) | | 3/12 / 10/12 |

### Audited: Scarlet Monastery, all four wings (30-42), 18 Dec 2026

- **Each wing's rule now runs in the fight it belongs to**: the unquiet graves in the Fallen Champion's (the tomb is
  his), heresy in Inquisitor Rook's (his brand, which his heroic feeds on), the drill in Sergeant Major Brennan's (he
  runs it), and the chaplain in the two brothers' (Thorne and Ashe), one or two fights a wing.
- **Repeats fixed**: the Graveyard and the Library each had two interrupts. Thalnos's Flame Nova is heroic only (his
  normal fight is the curse, then the boiling, a race), and Doan's Polymorph lands straight away on normal (a magic
  dispel) with Detonation heroic only (his normal finale is breaking the page shield).
- **Kits** were already each boss's own; Ashe's Holy Fire, a second one beside Whitemane's, is Censer Fire.
- **A refit mistake, undone**: I refitted the heroic rows here as for the other dungeons, but these kits hadn't changed,
  so the refit only threw away earlier hand-tuning (Whitemane wiped both parties in six turns). The committed values
  were restored before tuning. Refit only after a kit changes.
- **Heroic tuning**: Azshir, the Fallen Champion and Thorne came down (they beat careful parties); Thalnos's nova,
  Rook's floor and burn, Loksey's pack, Mercer's hush and shelf, Doan's detonation, and the Armory's crates, slag,
  riposte and Herod's whole fight went up, with heavier heroic kits on Loksey, Mercer, Brennan, Ellison, Pike, Herod
  and Mograine. **On the audit list**: the Armory's brace fights (Ellison, Pike, Herod) and Mograine now cost careless
  parties members, not fights; Loksey, Mercer and Brennan don't separate; the Fallen Champion and Aldric don't either,
  and Halbrecht's glass is broken by damage careless parties deal anyway.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Interrogator Maelis | 12/12 / 12/12 | 9/12 / 12/12 |
| Ironspine | 12/12 / 12/12 | 8/12 / 9/12 |
| Azshir the Sleepless | 12/12 / 12/12 | 6/12 / 11/12 |
| The Fallen Champion | 12/12 / 12/12 | 5/12 / 5/12 |
| Bloodmage Thalnos | 12/12 / 12/12 | 5/12 / 11/12 |
| Inquisitor Vellan Rook | 12/12 / 12/12 | 10/12 / 11/12 |
| Houndmaster Loksey | 12/12 / 12/12 | 11/12 / 10/12 |
| Archivist Dana Mercer | 12/12 / 12/12 | 12/12 / 12/12 |
| Curator Halbrecht | 12/12 / 12/12 | 10/12 / 10/12 |
| Arcanist Doan | 12/12 / 12/12 | 6/12 / 12/12 |
| Sergeant Major Cole Brennan | 12/12 / 12/12 | 10/12 / 9/12 |
| Quartermaster Bram Ellison | 12/12 / 12/12 | 11/12 / 12/12 |
| Smithmaster Corra Bellweather | 12/12 / 12/12 | 10/12 / 12/12 |
| Master-at-Arms Dorran Pike | 12/12 / 12/12 | 12/12 / 12/12 |
| Herod | 12/12 / 12/12 | 12/12 / 12/12 |
| Brother Garrick Thorne | 12/12 / 12/12 | 0/12 / 9/12 |
| Captain Elric Stane | 12/12 / 12/12 | 8/12 / 10/12 |
| High Inquisitor Aldric | 12/12 / 12/12 | 7/12 / 8/12 |
| Brother Corwin Ashe | 11/12 / 12/12 | 0/12 / 10/12 |
| Scarlet Commander Mograine | 12/12 / 12/12 | 12/12 / 12/12 |
| High Inquisitor Whitemane | 12/12 / 12/12 | 2/12 / 11/12 |
| Pyre-Abbess Margarethe Strand (heroic) | | 0/12 / 10/12 |

### Audited: Razorfen Kraul (25-34), 18 Dec 2026

- **The rule** (the totems: kill the totemic or the boss's ward keeps refilling) ran in all nine fights; it runs in
  Roogug's (the first fight teaches it) and Charlga's (the chieftain's tests it, and her heroic brings the totemic back).
- **Repeats fixed**: three interrupts (Roogug, Jargba, Charlga) and two decurses (Aggem, Charlga). Charlga's Mending
  and Mighty Cursing are heroic only; her normal fight is the totemic, her spearhides from 60% and Thornwrack from 25%
  (a race). Her lore matches. Ramtusk and Agathelos both ask for a shield, but on different targets (the back row, one
  picked person), so both stay.
- **Kits**: seven shared generic moves renamed per boss; Aggem's kit Spirit Ward, which read as the rule's, is the
  Boar-Spirit Ward.
- **Heroic** was trivial almost everywhere (careless 10 to 12 of 12). Two passes with heavier kits and mechanics.
  **On the audit list**: the Blind Hunter (careful parties don't do better), Thornjaw (holding melee through Thorn-Hide
  stretches careful fights to 250 turns, so careful play pays nothing), Halmgar (careful parties lose turns on the
  totem) and Charlga, both left at a moderate middle.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Roogug | 12/12 / 12/12 | 2/12 / 12/12 |
| Blind Hunter | 12/12 / 12/12 | 9/12 / 10/12 |
| Aggem Thorncurse | 12/12 / 12/12 | 4/12 / 11/12 |
| Death Speaker Jargba | 12/12 / 12/12 | 5/12 / 12/12 |
| Earthcaller Halmgar | 12/12 / 12/12 | 7/12 / 8/12 |
| Thornjaw the Gorger | 12/12 / 12/12 | 12/12 / 11/12 |
| Overlord Ramtusk | 10/12 / 11/12 | 9/12 / 11/12 |
| Agathelos the Raging | 12/12 / 12/12 | 10/12 / 12/12 |
| Charlga Razorflank | 11/12 / 12/12 | 7/12 / 9/12 |
| The Ridge Thorn (heroic) | | 10/12 / 12/12 |

### Audited: Durnholde Keep (26-30), 18 Dec 2026

- **The rule** (the watch: a watchman in the back row makes the boss hit harder; ranged and spells reach him) ran in
  all six fights; it runs in Warden Stillwater's (the first fight teaches it) and Baron Perenolde's (his heroic
  doubles it).
- **Repeats fixed**: two interrupts (Yvaine, the Turnkey) and two "kill the adds" (Varth's spellbinders, Perenolde's
  Syndicate). Yvaine's Hex on the healer (magic dispel) is her normal mechanic now and Leech Arcana is heroic; the
  Turnkey keeps the lock, which is the whole of him. Perenolde's Syndicate is heroic only, so his normal fight is the
  two light phases (the bleed, heal through it; the fury, brace). Both lores match.
- **Kits**: the shared Crushing Blow, Enrage and Brutal Cleave renamed per boss.
- **Heroic** was trivial (no deaths anywhere). Heavier kits and mechanics throughout, and Varth gets a soft enrage,
  Hold Until Relieved, since careless parties stalled behind the barred gate. **On the audit list**: Sable (the
  answer is a taunt, which careless tanks throw anyway) and Perenolde (bracing at the end costs careful parties
  more than it saves).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Warden Stillwater | 12/12 / 12/12 | 10/12 / 12/12 |
| Sergeant-at-Arms Varth | 12/12 / 12/12 | 3/12 / 12/12 |
| Houndmaster Sable | 12/12 / 12/12 | 11/12 / 11/12 |
| Magister Yvaine | 12/12 / 12/12 | 8/12 / 12/12 |
| The Turnkey | 12/12 / 12/12 | 7/12 / 12/12 |
| Baron Aliden Perenolde | 12/12 / 12/12 | 12/12 / 10/12 |

### Audited: Grom's Rest (26-32), 18 Dec 2026

- **The rule** (the corruption spreads, dispel the magic) ran in all six fights, and the Corrupted Ancient's roots and
  Lord Nightmare's Eldritch Horror asked for the same dispel. The rule runs in the Satyr Warlord's fight now (the
  first teaches it, the Ancient's roots test it), and Eldritch Horror is heroic only.
- **Repeat fixed**: two interrupts (the Handmaiden's Siphon Hope, Nightmare's Consuming Dread). The Handmaiden's
  normal fight is the Veil of the Void now: a shield, and while it holds she drains the party a little each turn and
  heals for it (break it). Siphon Hope is her heroic. Lord Nightmare's normal fight is two light phases, the void with
  his revenants and then the dread (interrupt). His lore no longer leads with the freezing gaze.
- **Kits**: Shadow Rend and Dark Frenzy, shared three ways, renamed.
- **Heroic** was trivial; heavier kits and mechanics, then the Ancient, the Overseer and Nightmare eased back.
  **On the open list**: the Satyr Warlord (a taunt), the Doomguard Sentinel (shields and heals on the burning row),
  the Felguard Overseer (a brace), and the Handmaiden's normal Veil, a burst check the sim reads poorly.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Satyr Warlord | 12/12 / 12/12 | 10/12 / 11/12 |
| Void Handmaiden | 12/12 / 12/12 | 1/12 / 8/12 |
| Doomguard Sentinel | 12/12 / 12/12 | 11/12 / 11/12 |
| Corrupted Ancient | 12/12 / 12/12 | 5/12 / 8/12 |
| Felguard Overseer | 12/12 / 12/12 | 11/12 / 11/12 |
| Lord Nightmare | 12/12 / 12/12 | 6/12 / 12/12 |

### Audited: the Caelora route's six wings (26-47), 18 Dec 2026

- **Already scripted to the audit's rules** on 17 Dec (distinct answers inside each wing, rules that never repeat a
  boss's answer), so no mechanics changed.
- **Kits**: richer, per Kyle's "Yes, richer kits". tools/lean_boss_kits.py now gives each of the 28 route bosses three
  moves that are only theirs (an area hit, a lingering hurt nobody has to cure, so no new answer joins a wing whose
  answers are all taken, and a desperation move under 35%), sized off its basic attack. Every name was checked against
  every kit in the game and the route scripts. The four route builders call the tool last, so a rerun keeps them. The
  first cut was too heavy (Keeper Saldrun's careless normal went from 11/12 to 2/12) and was cut to about half.
- **Normal**: four fights eased by normal kit weight: Quist (careless 2/12 even before the richer kits, now 12/12),
  the Tomb-Choir (to 10/12), Saldrun (to 10/12) and the Anchor Heart (7/12 before, 4/12 after, now 10/12). Every other
  route normal sits at 9 to 12 of 12 for careless parties.
- **Heroic**: rows refitted (the kits changed), then heroic kit weights scaled on sixteen outliers. Note: a route
  boss with no KIT line defaults to (2.0, 1.0), not (1.0, 1.0); one inserted line briefly halved a normal and was
  fixed before measuring.
- **On the open list**: Tunnelmaster Krrik (into the bore, broken by burst: careless parties burst anyway),
  Ulvgrim (adds), Quaile (a taunt and a brace), Vale and Elder Skrrath (no real separation), Sarth and Morrow (a little
  soft).

| Wing | Boss | Heroic: careless / smart |
|---|---|---|
| Marrow Shaft | Krrik / Grindstone / Ssiv / Vale / Marrowmaw / Skrrath (heroic) | 12/12, 8/12, 7/10, 4/6, 7/11, 5/6 |
| Thunderwell | Dask / Bottled Tempest / Coyle / Quist / the Heart / Pryce (heroic) | 2/8, 3/8, 0/12, 0/11, 5/11, 4/11 |
| Vorgrun: Upper Hall | Bjarnok / Tomb-Choir / Saldrun / Asvra / Coldhearth (heroic) | 6/8, 0/8, 1/10, 3/9, 6/9 |
| Vorgrun: Frozen Deep | Skaldi / Fenrok / Shiver-Wyrm / Ulvgrim / Hrimthal / Titan's Breath (heroic) | 0/10, 6/12, 2/10, 9/9, 4/9, 1/10 |
| Admiralty: Slipways | Quaile / Riveting Engine / Severin Ash / Sarth / Fenn (heroic) | 7/8, 7/9, 6/11, 9/10, 0/10 |
| Admiralty: Flagship | Morrow / Vantry / Shrike / Anchor Heart / Sallow / Teale (heroic) | 9/11, 0/8, 5/9, 0/12, 3/8, 6/8 |

### Audited: Plague Depths (30-34), 18 Dec 2026

- **The rule** (the plague, cure the disease) ran in all five fights; it runs in Plague Keeper Voss's (his
  Transmission needs the plague to burst) and Zul'keth's (his power grows with every stack). Two of five, a little
  over Kyle's 25-30%, because those two fights are built on it.
- **Answers** were already distinct (interrupt, decurse, cure, shields ahead, magic dispel and a race).
- **Kits**: Shadow Rend and Dark Frenzy renamed per boss.
- **Heroic** was trivial; heavier kits and mechanics. **On the open list**: Plagueweaver Vex, Zul'keth and the First
  Trial (heroic only) sit at a moderate difficulty with no separation.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Plagueweaver Vex | 12/12 / 12/12 | 7/12 / 7/12 |
| The Infected Noble | 12/12 / 12/12 | 5/12 / 12/12 |
| Plague Keeper Voss | 12/12 / 12/12 | 3/12 / 11/12 |
| Vile Plague Abomination | 11/12 / 12/12 | 7/12 / 12/12 |
| Dark Sorcerer Zul'keth | 12/12 / 12/12 | 8/12 / 8/12 |
| The First Trial (heroic) | | 7/12 / 8/12 |

### Audited: The Eldest Sequoia and the Eldest's Crown (30-33), 18 Dec 2026

- **The rule** (falling timber, brace the warned row) ran in all six fights; it runs in Rigboss Gazzle's (the first
  teaches the warning) and the Eldest's (its heroic doubles it).
- **Repeat fixed**: Gazzle's riggers and the Eldest's wardens both asked the party to kill adds. The wardens are heroic
  only; on normal the Eldest's script also takes the wardens' summon out of its kit, so they don't step out anyway.
  Its normal fight is the two light phases (Rooted, a magic dispel; the Weight, a race), and its lore matches.
- **Kits** were already each boss's own.
- **Normal**: Old Talonwing's dive and the Eldest's Weight eased (careless 8/12 each, now 12/12 and 9/12).
- **Heroic** was trivial. **On the open list, a new kind**: the Heartrot Queen and Topper Kezzik put all their
  pressure on the tank (a disease stack, a saw that speeds up), and a healer keeps one target up whatever the rest of
  the party does, so even at +160% damage careless parties never lose anyone. Their answers need to land on the party.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Rigboss Gazzle | 12/12 / 12/12 | 9/12 / 12/12 |
| The Heartrot Queen | 12/12 / 12/12 | 12/12 / 12/12 |
| Ambermaw | 12/12 / 12/12 | 2/12 / 8/12 |
| Old Talonwing (Crown) | 12/12 / 12/12 | 10/12 / 12/12 |
| Topper Kezzik (Crown) | 12/12 / 12/12 | 12/12 / 12/12 |
| The Eldest | 9/12 / 11/12 | 4/12 / 12/12 |

### Audited: Stromgarde Keep (31-34), 18 Dec 2026

- **The rule** (the old wards: casters hold through the flare) ran in all four fights; it runs in the Vault-Thing's
  (the wards are the vault's, and its heroic doubles them).
- **Repeat fixed**: Sister Mollis and the Vault-Thing both asked for an interrupt. The Vault-Thing's Arcane Storm is
  heroic only; its normal fight is the two light phases, the grasp and the reclaiming.
- **Bug fixed**: Sister Mollis's heroic Silence the Choir, promised in the dungeon's notes since batch 2, was switched
  off in her heroic row from the day it was written. It's on.
- **Kits**: Enrage and Crushing Blow renamed; Mollis's summon was "Call the Watchmans", from
  tools/author_boss_mechanics.py adding an s to every name. Renamed to Call the Watchmen, and the tool now makes
  -man into -men and -y into -ies.
- **Heroic**: Mollis's uninterrupted heal is much bigger and the others heavier. **On the open list**: Grevan (a
  taunt; careless parties stall to 156 turns but still win) and Falconcrest (top up the lowest, which a healer does
  anyway).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Grevan the Gatekeeper | 12/12 / 12/12 | 11/12 / 11/12 |
| Sister Mollis | 12/12 / 12/12 | 5/12 / 9/12 |
| Lord Falconcrest | 12/12 / 12/12 | 12/12 / 12/12 |
| The Vault-Thing | 9/12 / 12/12 | 7/12 / 11/12 |
| Ambrose Vell, the Writ-Forger (heroic) | | 1/12 / 10/12 |

### Audited: Gurbashi Arena (36-38), 18 Dec 2026

- **The rule** (blood for the crowd: keep everyone up) ran in all five fights; it runs in Jen'shala's, the house
  favourite the crowd came to see.
- **Repeats fixed**: three fights asked the tank to brace (Vek'tar, Zul'gar, Jen'shala). Zul'gar's hammer picks
  someone other than the tank on normal (shield them) and the tank on heroic; Jen'shala's Breaks the Guard is heroic
  only, so her normal fight is the pit fighters and the race.
- **Kits**: Enrage renamed on Rakjan and Zul'gar.
- **Heroic** was trivial (almost no deaths). Mok'tal's vents now cost careless parties the fight. **On the open
  list**: Vek'tar, Zul'gar and Jen'shala keep their pressure on the tank (no deaths even with Jen'shala's kit tripled)
  and Rakjan's hold breaks to damage careless parties deal anyway.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Vek'tar the Unbeaten | 12/12 / 12/12 | 12/12 / 12/12 |
| Grateward Mok'tal | 12/12 / 12/12 | 1/12 / 11/12 |
| Rakjan the Ribcracker | 12/12 / 12/12 | 12/12 / 12/12 |
| Zul'gar Hammerfall | 12/12 / 12/12 | 12/12 / 12/12 |
| Jen'shala, the House Favourite | 12/12 / 12/12 | 12/12 / 12/12 |

### Audited: The Deep Bloom (36-40), 18 Dec 2026

- **The rule** (spores, cure the poison) ran in all five fights; it runs in the Deep Bloom's own (the spores are its
  breath).
- **Answers**: already distinct but for two that answer to an interrupt, kept on purpose: the Index's See Also: Pain is
  a cast, Errata's Compounding Error a ramp any stun or interrupt resets (as with Roogug in Razorfen Kraul).
- **Kits**: Arcane Burst, Arcane Overload, Wild Surge and two generic hits renamed.
- **Heroic**: four of five were trivial; the Index, Errata and the Deep Bloom now cost careless parties the fight.
  **On the open list**: the Second Copy (tank-only pressure) and the Scriptor (a removal broken by damage).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| The Index | 12/12 / 12/12 | 3/12 / 11/12 |
| The Second Copy | 12/12 / 12/12 | 11/12 / 11/12 |
| The Scriptor | 12/12 / 12/12 | 12/12 / 12/12 |
| Errata | 12/12 / 12/12 | 2/12 / 8/12 |
| The Deep Bloom | 12/12 / 12/12 | 0/12 / 8/12 |
| The Appendix (heroic) | | 1/12 / 9/12 |

### Audited: The Bloodsail Raider and the Raider's Hold (40-42), 18 Dec 2026

- **The rule** (powder kegs, kill the swab) ran in all four fights; it runs in Greave's only now.
- **Answers**: three fights asked the party to kill swabs, and the captain's pistol (keep the lowest up) and Vane's
  shove (taunt) were answers the rotation gives anyway. All four are rebuilt on the new playbook mechanics, and no
  answer repeats, heroic included: cover the tank (Greave's Rope's End, vuln), brace the marked and decurse or brace
  (Sear's Drop and Topman's Curse, a doom), brace the row and heal a captive free (Vane's Hatchway and Press-Ganged,
  a healing absorb), interrupt and cure (Scuttler's Pistol at the Belt, a cast, and Rusted Blade, a disease that
  jumps). Heroic adds: Lay About You (everyone braces), Back Up the Mast (hold burst), No One Passes (a slow on the
  healer, dispel it), The Devil's Own Luck (casters hold).
- **Built for it**: `punish=` now works on casts (a cast that lands is a missed interrupt). The Atlas reads doom and
  absorb damage as Shadow by default, as the code deals it.
- **Kits**: written for each boss (tools/audit_dungeon_bosses.py BLOODSAIL); the swab summons, the two generic curses,
  Bone-Breaker and Skull Crack are gone. Lore rewritten for all four to match the fights.
- **Heroic**: refitted (kits changed), then hand-tuned; Greave, Sear and Scuttler's damage raised in
  data/balance/heroic_bosses.json. Sear's careful parties lose a third of the time; worth a look later.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Bosun Harl Greave | 9/12 / 11/12 | 5/12 / 11/12 |
| Topman Yanni Sear | 10/12 / 11/12 | 5/12 / 8/12 |
| First Mate Oskar Vane | 9/12 / 11/12 | 4/12 / 12/12 |
| Captain Ruel Scuttler | 9/12 / 12/12 | 7/12 / 11/12 |

### Audited: Uldaman and the Hall of Records (40-45), 18 Dec 2026

- **The rule** (Catalogued, dispel the magic) ran in all seven fights; it runs in Ironaya's only now (the vault's
  keeper, one fight in seven).
- **Normals were never re-measured** after the kits got their weight: Revelosh and the Archivist wiped careless
  parties outright, at HEAD as well as after the changes (checked by stashing). Every boss has its own KIT now.
- **Answers**, no repeats on either floor, heroic included. The Excavation: interrupt and kill the brutes (Revelosh;
  heroic Lightning Rod, casters hold), cover the tank and brace the row (Galgann's Branded, from his lore, is a vuln
  now; heroic Forged Plate, hold the burst), brace the tank, the rule, heal a captive free and a race (Ironaya; heroic
  The Stair's Judgement, a doom). The Hall: hold the burst and cleanse (the Sentinel; heroic reflect), heal a captive
  free and interrupt (the Archivist: Pressed Between Pages was a removal broken by damage and is a healing absorb now,
  off the open list; heroic Written Down, a slow on the healer), brace the tank, kill the warders, everyone braces for
  Read the Other Record and a race (Archaedas; heroic The Maker's Weight, a vuln).
- **Kits**: the handbuilt ones stay. Ironaya's custodians and Archaedas's stewards are dropped (tools/audit_dungeon_bosses.py
  DROPS, new) so each floor asks for kill priority once. Ironaya's lore rewritten for her fight.
- **Heroic**: Ironaya and Archaedas refitted (kits changed); the rest hand-tuned in data/balance/heroic_bosses.json.
  Ironaya's careful parties still lose a quarter of the time, and the careless tank braces for her Verdict as often as
  a careful one; worth a look later. Custodian Tabulus (heroic only, old_heroic_bosses.py) still dispels a magic stack
  and shares a soak, which now repeat the rule and Archaedas; it gets its own pass with the old heroics.
- **Atlas**: the punish line reads "the Archivist", not "The Archivist", mid-sentence.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Revelosh | 10/12 / 12/12 | 2/12 / 12/12 |
| Galgann Firehammer | 9/12 / 11/12 | 3/12 / 12/12 |
| Ironaya | 10/12 / 12/12 | 6/12 / 9/12 |
| The Obsidian Sentinel | 9/12 / 11/12 | 6/12 / 12/12 |
| The Archivist | 8/12 / 12/12 | 3/12 / 8/12 |
| Archaedas | 8/12 / 10/12 | 5/12 / 11/12 |

### Audited: The Lashings (46-49), 18 Dec 2026

- **The rule** (rotten planks, brace the marked) ran in all five fights; it runs in Grell's only now (he holds the
  gangway).
- **Answers**: Grell, Nadd (heroic) and Rake all asked for a brace on someone marked, on top of the rule, and Rake's
  rats came down to a taunt. No normal answer repeats now: the planks and kill the swabbies (Grell); a magic dispel and
  brace the row (Oona's Boarding Net, from her lore); interrupt and cover the tank (Juss's Linstock, a vuln); hold the
  burst and heal a captive free (Nadd's Held for Court); decurse, cure a jumping disease and a race (Rake's Ardessa's
  Curse, a doom, and Bilge Rot). Heroic adds Grell's Curse (a doom; its decurse matches Rake's, the one overlap),
  Weighted Hem and Short Measure (slows on the healer, magic and poison), Live Powder (reflect) and Broadside (soak).
- **Built for it**: `punish=` works on `row` (anyone left unbraced in the row is a miss). The Atlas shows a patterned
  boss's hand-written rows too (Nadd's ledger had dropped out).
- **Nadd's ledger was failure shape 3 on heroic**: careful parties held their attacks three turns in five and lost the
  race. Heroic logs for two turns now and pays back 70%, so holding is worth it.
- **Oona's heroic** stitched two at once, healer included, while slowing the healer, so the one who dispels was often
  the one held; one at a time now, for two turns. Still the weakest here (careful parties win 8 of 12).
- **Kits**: Crushing Blow and Enrage (four kits each), Searing Blast, Fire Nova, Inferno Surge, Whirlwind and Cleaving
  Sweep renamed; Rake's rats dropped. Rake refitted on heroic, the rest hand-tuned. Bilge-Mother Hettie Crane (heroic
  only) gets her pass with the old heroics.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Bosun Grell Tarpot | 9/12 / 12/12 | 4/12 / 12/12 |
| Sailmaker Oona Flay | 7/12 / 10/12 | 6/12 / 8/12 |
| Powder-Master Juss Wick | 9/12 / 12/12 | 3/12 / 12/12 |
| Quartermaster Nadd Kell | 8/12 / 10/12 | 6/12 / 12/12 |
| Captain Ardessa Rake | 8/12 / 12/12 | 4/12 / 12/12 |

### Audited: The Mother Vein (50-51), 18 Dec 2026

- **The rule** (firedamp, hold fire) ran in all three fights; it runs in Vask's only now (his gallery).
- **Answers**, none repeat on normal: hold fire and cover the tank (Vask's Eleven Months of This, a vuln; heroic THE
  WAGE BILL, everyone braces); a magic dispel and heal a captive free (the Sump's silt and Held Under, from Sanna's
  single breath; heroic: the pumps, interrupt); casters hold, brace the marked, kill the hounds and interrupt (Glassmaw:
  Every Face a Mirror and Glass Lunge; the hounds and Swallow the Light from 60%; Every Edge from 25%; heroic Glass Rain
  on a row). Glassmaw's stacking bleed on the tank is gone (no class cleanses a bleed, so careless and careful parties
  answered it alike).
- **Kits**: Crushing Blow, Enrage, Brutal Cleave, Sweeping Cleave, Frost Lance and Frost Nova renamed. Heroic
  hand-tuned (no kit numbers changed).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Pitboss Grebble Vask | 8/12 / 12/12 | 5/12 / 11/12 |
| The Sump | 9/12 / 11/12 | 5/12 / 12/12 |
| Glassmaw | 7/12 / 12/12 | 6/12 / 12/12 |

### Audited: The Eighth Ring (49-52), 18 Dec 2026

- Built yesterday to the 40+ rules, so most of it stands. Fixed: the Bellwether's rams went for the healer until
  taunted (the rotation's answer), and are now The Herd Turns, the healer marked and run down a turn later (brace or
  shield them, spilling to their row); Brand's Haul Away and Sorrowgill's Swallowed by the Cloud were removals broken
  by damage (now a slow on the healer, decurse, and a healing absorb); the Ringwarden's Ward-Lamps and Ashlane's Struck
  Off repeated normal answers on heroic (now a healing absorb and a vuln). Sorrowgill (heroic only, in the Nest) shares
  its answer with the Ringwarden's heroic.
- The Bellwether's heroic Stampede was a 9.0 soak; 7.5 now. Lore for the Bellwether and Sorrowgill rewritten.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Salvage-Captain Ottilie Brand | 8/12 / 12/12 | 4/12 / 9/12 |
| The Old Bellwether | 7/12 / 11/12 | 2/12 / 8/12 |
| The Last Ringwarden | 8/12 / 12/12 | 1/12 / 12/12 |
| Magistrate Odile Ashlane | 6/12 / 9/12 | 1/12 / 7/12 |
| The Eighth Anchor | 9/12 / 11/12 | 6/12 / 10/12 |
| Sorrowgill (heroic) | | 1/12 / 8/12 |

### Audited: The Galleon (49-52, three floors), 18 Dec 2026

- **The rule** (broadsides, everyone braces) ran in all five fights; it runs in Felk's only now (her guns).
- **Answers**, none repeat: brace the row and heal a captive free (Ake: Tangled in the Sheets was a magic hold, which
  repeated Crane's, and is a healing absorb now; heroic Down the Backstay, brace the marked); the broadsides and
  interrupt (Felk; heroic deckmasters, kill them); cover the tank and hold the burst (Brann: Against the Bulkhead is a
  vuln, and Set Against the Door, a removal broken by damage, is a wall, as his lore has it; heroic Keelwarden's Curse,
  a doom); brace the lowest and cure a poison that jumps (Dace: Run Him Through with Blackwater Edge); Crane keeps her
  magic freeze and her two late phases.
- **Kits**: a few generic names renamed (Crushing Blow, Skull Crack, Savage Rend; Dace's Opened Up is Blackwater Cut).
  Heroic hand-tuned. Dace's heroic took the most work (his kit is light, so raw damage swung him from trivial to
  unwinnable for everyone); careful parties win 8 of 12, worth a look later.
- **Process note**: the Eighth Ring's gate was stopped mid-run to keep it from committing unfinished galleon work, so
  both go out in one commit.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Mastmaster Corbin Ake | 6/12 / 9/12 | 6/12 / 10/12 |
| Powdermaster Juno Felk | 7/12 / 12/12 | 6/12 / 12/12 |
| Keelwarden Orso Brann | 9/12 / 11/12 | 5/12 / 12/12 |
| Fleet-Captain Orin Dace | 9/12 / 11/12 | 6/12 / 8/12 |
| Admiral Hedessa Crane | 7/12 / 9/12 | 5/12 / 8/12 |

### Audited: The Cistern (52-53), 18 Dec 2026

- **The rule** (the draw, interrupt it) ran in all four fights and the Siphon's own Running Dry was a second
  interrupt; the draw runs in Resonance's fight only now (it plays the seam).
- **Answers**, none repeat on normal: the draw and brace the row (Resonance; heroic Resonance's Hex, a doom); hold the
  burst and a magic dispel (the Siphon: Running Dry is a slow on the healer now; heroic Lift the Water, a vuln); heal a
  captive free and everyone braces (the Standing Wave: Held Upright was a removal broken by damage and is a healing
  absorb; heroic Held Like Glass, a reflect); shield the weakest, cure a jumping poison, a race (the Thirst: its drink
  at the lowest was the rotation's answer and is a marked strike now; heroic Drink the Room, interrupt).
- **Kits**: Arcane Burst, Overload, Storm and Wave were in all four; renamed, with Frost Lance, Blizzard and Mana
  Lance. The kit weights here are steep (Resonance went from 11 careless wins to 2 between 1.0 and 1.5).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Resonance | 8/12 / 11/12 | 2/12 / 11/12 |
| The Siphon | 9/12 / 11/12 | 2/12 / 10/12 |
| The Standing Wave | 9/12 / 12/12 | 2/12 / 9/12 |
| The Thirst | 8/12 / 10/12 | 4/12 / 11/12 |

### Audited: Khaz Varun, the Black Hollow (52-54), 18 Dec 2026

- **The rule** (Forge-Quench, burst the ward on time) ran in all twelve fights; it runs at the smelter, the forge and
  the fire-rites only (Vaud, Darrok, Maud: a quarter).
- **Twelve bosses** can't each have a unique answer, so the bar here is that no answer comes up more than twice, and
  never in neighbouring fights. Six bosses asked for an interrupt; two do now (Nix, the Iron Mask), plus the Thane.
  Changes: Hrun's tank blow is a vuln; Grall's Make an Example is Chained to the Line, a healing absorb, and Docked
  Pay bites harder (-25%); Darrok's White Heat and Forge Breath cast became one shared Forge Breath (everyone braces);
  the Iron Mask's Visor Down is a reflect; the Brood's Pile On is Ash Lung, a jumping disease; the Rock-Borer Queen's
  Cave-In was a removal broken by damage and is a healing absorb; Maud's The Fire Answers is a doom (magic); the
  Shadow's Soot in the Eyes is a slow (decurse) and its Choking Smoke cast is Smothering, a vuln.
- **Sim fix**: the careful healer cleansed while someone was dying (the healer-first check covered afflictions but not
  the mechanics' dispel hints); it triages first now, for every dungeon. Grall and the Brood went from careful parties
  losing more often than careless ones to the other way round.
- **Batch 4's November kit cut** ("punishing but not fatal") left most of these trivial at today's targets; every boss
  has its own normal KIT now.
- **On the open list**: the Crusher is tank-only (a careless tank braces for Piston Fall about half the time anyway,
  so careful and careless come out alike). The Iron Mask separates weakly on normal; Hrun, Vaud, Grall and the Queen
  weakly on heroic. Nothing here adds a heroic family yet; the heroics are numbers and punish= only.
- **Kits**: Whirlwind (twice), Brutal Cleave, Flame Wave, Flame Lance (twice), Savage Rend, Cleaving Sweep and Shadow
  Burst renamed. The Mason Who Stayed (heroic only) goes with the old heroics.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Gatewarden Hrun | 9/12 / 12/12 | 6/12 / 8/12 |
| The Crusher | 9/12 / 8/12 | 9/12 / 11/12 |
| Smelter-Master Vaud | 8/12 / 10/12 | 6/12 / 8/12 |
| Powderkeg Nix | 8/12 / 12/12 | 1/12 / 12/12 |
| Overseer Grall | 6/12 / 9/12 | 6/12 / 8/12 |
| Forge-Lord Darrok | 8/12 / 11/12 | 4/12 / 12/12 |
| The Iron Mask | 6/12 / 7/12 | 8/12 / 10/12 |
| The Ashwretch Brood | 8/12 / 9/12 | 2/12 / 8/12 |
| The Rock-Borer Queen | 8/12 / 10/12 | 5/12 / 8/12 |
| Flamespeaker Maud | 5/12 / 12/12 | 4/12 / 11/12 |
| The Shadow of the Forge | 6/12 / 11/12 | 2/12 / 11/12 |
| Thane Morrun the Unmade | 8/12 / 12/12 | 10/12 / 12/12 |

### Audited: Jaedenar (53-55), 18 Dec 2026

- **The rule** (Doom, remove the curse) ran in all nine fights; it runs in the Doomlord's and the Duskwhisper
  Sisters' only now. Six bosses asked for an interrupt; two do (Xel'thas, Grimbark), plus Zar'gothrax's phases. No
  answer comes up more than twice, and never in neighbouring fights.
- **Changes**: Gorvash's Sentence at the Gate is a vuln; the Sisters' curse stack and cast became the rule and Rain of
  Shadow, shared by everyone; Zeth'rak's Seize was a removal broken by damage and is a healing absorb, with Fel Nova on
  a row instead of a cast; Kaz'reth's cast is a reflect (The Gate Stands Open); the Doomlord's Execution at the
  lowest (the rotation's answer) is gone, leaving the rule and Fel Firestorm.
- **Kits**: Shadow Burst (twice), Curse of Agony, Drain Life, Searing Blast, Wave of Dread, Flame Wave and Corrosive
  Spit renamed. Every boss has its own normal KIT. Heroic is numbers and punish= only. Vor'alith the Turncloak (the
  outer Jaedenar) and Mor'vash (heroic only) aren't part of this pass.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Hold-Warden Gorvash | 8/12 / 12/12 | 3/12 / 12/12 |
| Inquisitor Xel'thas | 7/12 / 10/12 | 6/12 / 11/12 |
| The Duskwhisper Sisters | 8/12 / 12/12 | 5/12 / 12/12 |
| Zeth'rak the Pactbound | 6/12 / 10/12 | 3/12 / 11/12 |
| Master Summoner Kaz'reth | 9/12 / 12/12 | 4/12 / 11/12 |
| The Entropic Horror | 6/12 / 12/12 | 6/12 / 11/12 |
| Doomlord Kazrak | 7/12 / 12/12 | 4/12 / 12/12 |
| Grimbark the Chained | 9/12 / 12/12 | 7/12 / 11/12 |
| Zar'gothrax the Unbound | 8/12 / 12/12 | 3/12 / 12/12 |

### Audited: The Oubliette and the Forgetting (52-56), 18 Dec 2026

- Built yesterday to the 40+ rules. Fixed: Crask's Lock Them In and the Bone-Sow's heroic Dragged into the Brood were
  removals broken by damage (now a healing absorb, and Gnawing, a vuln); the Bone-Sow's brood went for the healer
  until taunted (now a marked charge at the healer, brace or shield them).
- The timer fix (earlier today) moved the Hollow Warden's and Kessa's heroic enrage back to where it's written; both
  re-measured. Sere's heroic poison eased (0.2 to 0.12), Thrane's heroic Verdict 4.5 to 3.0.
- **Weak on normal** (careless and careful parties alike): Sere, Thrane and the Bone-Sow. Their heroics separate.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Head Turnkey Jory Crask | 6/12 / 10/12 | 4/12 / 8/12 |
| Breaker-Captain Isolf Marrak | 10/12 / 12/12 | 1/12 / 11/12 |
| Proctor Aldine Sere | 10/12 / 10/12 | 0/12 / 10/12 |
| The Hollow Warden | 8/12 / 11/12 | 4/12 / 10/12 |
| The Bone-Sow | 9/12 / 9/12 | 8/12 / 11/12 |
| Lord-Keeper Aubrec Thrane | 9/12 / 10/12 | 0/12 / 11/12 |
| Lieutenant Kessa Marrak (heroic) | | 5/12 / 7/12 |

### Audited: The Royal Hive (54-56), 18 Dec 2026

- **The rule** (the swarm rises, clear it) ran in all six fights; it runs in the Brood Nurse's only now (her larva,
  a second kill-the-adds, are dropped). Its normal nibble rose (0.015 to 0.025 a swarmer) so clearing it is worth
  the time.
- **Answers**, none repeat on normal: hold the burst and cover the tank (Kasz'ar: Sentence of the Hive is a vuln); the
  swarm and interrupt (the Nurse); heal a captive free and brace the row (Vex'ith: Seal in Amber was a removal broken
  by damage); brace the marked and everyone braces (Ruzzak); brace the tank and cure a poison (the Consort: his Living
  Wall, a second wall, is Consort's Venom); interrupt, the guard, a race and a magic doom (Ahn'thera: The Queen's
  Judgement at the lowest, the rotation's answer, is a doom).
- **Open**: Ahn'thera's and the Nurse's careful parties play slower (clearing adds, interrupting) and her last phase
  is a race, so pushing her damage up made careful parties lose more than careless ones, on both modes. That's a
  sim limit as much as a fight problem: her numbers sit where both are sane (close to trivial). The Consort's fight is
  short (about 30 turns) and doesn't separate on either mode. Kasz'ar's heroic separates weakly.
- **Kits**: Brutal Cleave, Thorn Burst, Whirlwind and Crushing Blow renamed.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Hive-Warden Kasz'ar | 9/12 / 12/12 | 6/12 / 8/12 |
| The Brood Nurse | 7/12 / 5/12 | 1/12 / 7/12 |
| Resin-Mother Vex'ith | 7/12 / 11/12 | 1/12 / 10/12 |
| Tunnel-King Ruzzak | 5/12 / 9/12 | 7/12 / 9/12 |
| Royal Consort Zhir'ak | 9/12 / 8/12 | 9/12 / 8/12 |
| Hive-Mother Ahn'thera | 12/12 / 11/12 | 11/12 / 12/12 |

### Audited: The Black Ordu and the Kiln Below (55-58), 18 Dec 2026

- **The rule** (the Bargain's Brand, a magic dispel) ran in all eleven fights; it runs in Arslan's (the camp) and
  Altani's (the kiln) only now.
- **Answers**, none repeat on normal within a floor. The camp: kill the steeds and brace the row (Ongar; heroic
  Branded, a vuln); heal a captive free and interrupt (Saran: Wrapped in Felt was a removal broken by damage; heroic a
  slow on the healer); the brand and brace the marked (Arslan: Through the Throat was the third tank blow on the floor;
  heroic Barbed, a jumping poison); hold the burst and everyone braces (Burnfeather's Stoop was the second tank blow);
  casters hold and decurse (Tulga: The Drum Splits moved to normal, Drummed Out is a doom; heroic the interrupt);
  Temir unchanged. The kiln: Vaegrim unchanged but for heroic Branding (a vuln); Ashmaw's breath is shared by
  everyone (heroic: a row); the Remade's Scale Rot is a jumping disease; Altani's smoke is a slow on the healer.
- **Open**: Arslan's heroic separates weakly (6/12 against 7/12).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Ongar the Herd-Burner | 7/12 / 12/12 | 3/12 / 12/12 |
| Mother Saran | 5/12 / 12/12 | 2/12 / 9/12 |
| Arslan the Black Bow | 9/12 / 12/12 | 6/12 / 7/12 |
| Burnfeather | 8/12 / 10/12 | 4/12 / 12/12 |
| Tulga the Black Drum | 9/12 / 12/12 | 4/12 / 12/12 |
| Khan Temir | 8/12 / 11/12 | 8/12 / 11/12 |
| Pyrestoker Vaegrim | 8/12 / 12/12 | 5/12 / 11/12 |
| Ashmaw the Broodguard | 8/12 / 12/12 | 5/12 / 12/12 |
| The Remade | 7/12 / 12/12 | 2/12 / 12/12 |
| Altani | 8/12 / 11/12 | 5/12 / 10/12 |
| Ghazrath the Patient | 6/12 / 10/12 | 6/12 / 9/12 |

### Audited: The Emberdeep (55-58), 18 Dec 2026

- **The rule** (Living Flame, kill the elemental and brace the front row) ran in all seven fights; it runs in the
  Molten Serpent's and the Mountain's Heart's only now. Four bosses asked for an interrupt; Ysmel does, and the
  Caldera's phases.
- **Answers**, none repeat on normal: cover the tank and brace the marked (the Cinderhound: Tear Out was a bleed only
  healing answered); brace the row and everyone braces (Thrass: Full Pressure was a cast); hold the burst and a magic
  dispel (Vok); the rule and heal a captive free (the Serpent: Coil and Crush was a removal broken by damage);
  interrupt and decurse (Ysmel: Read to the Weakest at the lowest is a cast, The Last Prophecy a doom); the rule and
  brace the tank (the Heart).
- **Sim gap found**: the smart party has no handling for "hold your burst" (out["hold"] == "burst"), so walls have
  never separated careful from careless play anywhere. Needs a sim change, not a fight change.
- **Open**: Vok (careful parties lose more on normal, alike on heroic); the Serpent's careful parties run long (128
  turns) clearing the elemental and healing captives free. The Firstborn Ember (heroic only) goes with the old heroics.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Pack-Alpha Cinderhound | 9/12 / 12/12 | 8/12 / 12/12 |
| Thrass, the Geyser Spirit | 7/12 / 12/12 | 6/12 / 12/12 |
| Basalt Guardian Vok | 12/12 / 8/12 | 11/12 / 12/12 |
| The Molten Serpent | 10/12 / 9/12 | 8/12 / 11/12 |
| Flame Oracle Ysmel | 5/12 / 12/12 | 1/12 / 11/12 |
| The Mountain's Heart | 10/12 / 10/12 | 7/12 / 12/12 |
| The Caldera | 9/12 / 12/12 | 6/12 / 12/12 |

### Audited: The Rotroot Deeps (55-58), 18 Dec 2026

- **The rule** (the Rot, cure the disease) ran in all five fights; it runs in Mother Sporeheart's only now.
- **Answers**, none repeat on normal: kill the clan and cover the tank (Mossjaw: Bier-Breaker is a vuln); the rule and
  everyone braces (Sporeheart's Sporestorm; her sporeclouds, a second kill-the-adds, are dropped); heal a captive free
  and decurse (Kaz'thul: Caged was a removal broken by damage, Fel Brand is a doom, his cage horrors are dropped); a
  magic dispel and brace the row (Thornblight); Xavras's Seed of Rot is a poison now, so the disease is the rule's.
- **Open**: Mossjaw's heroic. As with Ahn'thera, raising his damage made careful parties lose more than careless ones
  (they kill the clan and cover the tank, and run longer), so his numbers sit where both are sane, near trivial.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Old Mossjaw | 8/12 / 11/12 | 10/12 / 10/12 |
| Mother Sporeheart | 9/12 / 12/12 | 3/12 / 12/12 |
| Rotwarden Kaz'thul | 9/12 / 11/12 | 3/12 / 11/12 |
| Thornblight | 7/12 / 11/12 | 4/12 / 8/12 |
| Xavras the Gloomtender | 8/12 / 12/12 | 3/12 / 12/12 |

### Audited: Scholomance and the Lower Halls (57-60), 18 Dec 2026

- **The rule** (Taking Notes, kill or interrupt the student) ran in all thirteen fights; it runs in Vectus's and
  Malicia's only now (one a floor; Malicia's own students, a second kill-the-adds, are dropped). Eight bosses asked for
  an interrupt; two do (Marduk, Malicia), plus Gandling's phases. No normal answer repeats on a floor.
- **Changes**: Vectus is the rule and Firestorm, shared; Ras's Frozen Tomb is a healing absorb and Winter's Grip a vuln
  (Freeze and the tomb cast repeated Kirtonos and Marduk); Krastinov's Rend Flesh, a bleed only healing answered, is a
  vuln; Polkelt's Catalyst is shared by everyone; Alexei's Unholy Aura is a reflect and Barov Rot a jumping poison;
  Illucia's Silence is a slow on the healer; Gandling's Shadow Portal was a removal broken by damage and is a healing
  absorb. The kits are Classic Scholomance's and stay.
- **Open**: Rattlegore and the Ravenian are tank-only (a careless tank braces for their blows as often as a careful
  one); Kirtonos and Illucia separate weakly; Illucia's fight is short (about 25 turns). Lecturer Morlaine Vosk has no
  script yet.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Kirtonos the Herald | 9/12 / 10/12 | 9/12 / 9/12 |
| Jandice Barov | 10/12 / 11/12 | 6/12 / 12/12 |
| Rattlegore | 7/12 / 7/12 | 9/12 / 9/12 |
| Marduk Blackpool | 6/12 / 11/12 | 8/12 / 11/12 |
| Vectus | 7/12 / 11/12 | 4/12 / 11/12 |
| Ras Frostwhisper | 10/12 / 12/12 | 4/12 / 10/12 |
| Instructor Malicia | 9/12 / 12/12 | 2/12 / 12/12 |
| Doctor Theolen Krastinov | 10/12 / 11/12 | 8/12 / 12/12 |
| Lorekeeper Polkelt | 8/12 / 10/12 | 6/12 / 11/12 |
| The Ravenian | 8/12 / 9/12 | 10/12 / 8/12 |
| Lord Alexei Barov | 10/12 / 12/12 | 7/12 / 12/12 |
| Lady Illucia Barov | 11/12 / 9/12 | 10/12 / 12/12 |
| Darkmaster Gandling | 6/12 / 12/12 | 3/12 / 12/12 |

### Audited: The Gravity Foundry and the Keelworks (56-58), 18 Dec 2026

- The hand-built pilot (docs/memorable_dungeons_pilot.md): its rule is the gravity cycle (no answer to repeat) and
  every fight is written by hand, so no mechanics changed. Iselle Varr's pin is broken by damage but a shield also
  takes the fall, so it keeps two answers.
- **Numbers**: most fights were walkovers. Normal kit_damage raised where they were. **The HEROIC-falls-back-to-NORMAL
  trap bit here**: a normal kit_damage leaked into heroic and doubled it; every heroic table is pinned to 1.0 now.
  Heroic raised on Colossus and the Warheart.
- **Open**: Teal, Prototype Nine, Cassor Vane and Iselle don't separate on heroic. Raising their damage killed careful
  and careless parties alike (Teal's careful party worse: it chases the hound), so they sit at their earlier numbers.
  The Pourmasters are a pair; the sim runs them alone, so their numbers mean little.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Intake-Warden Brannoc Teal | 9/12 / 8/12 | 8/12 / 9/12 |
| The Slag Colossus | 9/12 / 12/12 | 2/12 / 8/12 |
| Prototype Nine | 7/12 / 12/12 | 12/12 / 12/12 |
| Foundry-Master Cassor Vane | 5/12 / 10/12 | 11/12 / 10/12 |
| Gravity-Wright Iselle Varr | 12/12 / 12/12 | 9/12 / 10/12 |
| The Coreless | 10/12 / 11/12 | 6/12 / 11/12 |
| The Warheart | 9/12 / 12/12 | 5/12 / 10/12 |

### Audited: Stratholme, living and dead (57-60), 18 Dec 2026

- **The rules**: the Crimson Watch (kill the rifleman) ran in all seven living fights and Willey called his own
  riflemen as well; it runs in Willey's only (his gun crews), and his adds are gone. The Plague of the City runs in
  Barthilas's (the Service Entrance) and Ramstein's (Slaughter Square) only.
- **Changes**: Forresten's Demoralising Shout (the third magic dispel on the floor) is Dirge for the Living, a slow on
  the healer; the Unforgiven's Unforgiving moved to normal and his Psychic Scream to heroic; Timmy's, Stonespine's and
  (by name) Rend bleeds, only healing answered, are vulns; Galford's Burn the Records cast is Filed Away, a healing
  absorb; Barthilas's Draining Blow at the lowest is gone; Nerub'enkan's scarabs were a taunt and are a marked charge at
  the healer, his webs a healing absorb (they were a removal broken by damage); Maleki's Ice Tomb, another, is gone,
  leaving Drain Mana and the barrage, with Frostbite, a jumping chill, on heroic.
- **Open**: Timmy, Galford, Stonespine and Ramstein separate weakly on heroic; Maleki's careful party does a little
  worse on normal. Bellringer Aldous and Gatekeeper Vorthas aren't part of this pass.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Skul | 8/12 / 10/12 | 7/12 / 11/12 |
| Hearthsinger Forresten | 9/12 / 12/12 | 2/12 / 11/12 |
| The Unforgiven | 5/12 / 12/12 | 2/12 / 11/12 |
| Timmy the Cruel | 8/12 / 9/12 | 8/12 / 10/12 |
| Cannon Master Willey | 7/12 / 11/12 | 1/12 / 9/12 |
| Archivist Galford | 5/12 / 8/12 | 9/12 / 10/12 |
| Grand Crusader Dathrohan | 9/12 / 12/12 | 6/12 / 11/12 |
| Magistrate Barthilas | 7/12 / 8/12 | 4/12 / 11/12 |
| Stonespine | 7/12 / 9/12 | 7/12 / 9/12 |
| Nerub'enkan | 6/12 / 9/12 | 3/12 / 7/12 |
| Baroness Anastari | 7/12 / 10/12 | 7/12 / 10/12 |
| Maleki the Pallid | 12/12 / 10/12 | 10/12 / 12/12 |
| Ramstein the Gorger | 7/12 / 10/12 | 9/12 / 10/12 |
| Baron Rivendare | 8/12 / 9/12 | 1/12 / 12/12 |

### Audited: Hearthglen and Mardenholde Keep (57-60), 18 Dec 2026

- **The rule** (Brand of the Heretic, a magic dispel) ran in all ten fights; it runs in Tarsen's and Marjhan's only now
  (one a floor). No normal answer repeats on a floor.
- **Changes**: Tarsen's hounds were a taunt (dropped); Radley's Freezing Trap was a removal broken by damage (a healing
  absorb now); Maeve's and Grell's bleeds, only healing answered, are a vuln and Envenomed Daggers (a jumping poison);
  Hendrick's Greater Heal cast is Holy Ward, a reflect; Lorik's Intimidating Shout is a slow on the healer (decurse);
  Marjhan's knights, a second kill-the-adds, are dropped; Abbendis's Divine Storm moved to normal, shared by everyone,
  and Hammer of Justice to heroic.
- **Open**: Tarsen doesn't separate (his wall tests nothing in the sim, and the rule alone carries the fight); Maeve
  and Pell weakly on normal. High Inquisitor Faulk (Hearthglen Fields) isn't part of this pass.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| High Protector Tarsen | 8/12 / 8/12 | 11/12 / 9/12 |
| Huntsman Radley | 7/12 / 12/12 | 7/12 / 12/12 |
| Chirurgeon Maeve Ostrowski | 11/12 / 9/12 | 5/12 / 11/12 |
| High Clerist Hendrick | 8/12 / 12/12 | 3/12 / 10/12 |
| High Protector Lorik | 7/12 / 10/12 | 4/12 / 8/12 |
| Scarlet Commander Marjhan | 8/12 / 11/12 | 5/12 / 11/12 |
| Armsmaster Grell | 8/12 / 10/12 | 9/12 / 11/12 |
| Drillmaster Osric Pell | 11/12 / 10/12 | 6/12 / 10/12 |
| High General Abbendis | 6/12 / 11/12 | 1/12 / 12/12 |
| Grand Crusader Victor Hale | 7/12 / 11/12 | 5/12 / 12/12 |

### Audited: The Drowned Palace and the Queen's Vault (57-60), 18 Dec 2026

- **The rule** (the tide) has no answer on normal, like the Foundry's gravity, so it stays in every fight.
- **Changes**: the Chamberlain's Locked In and Ssiriss's heroic Drown were removals broken by damage (a healing absorb,
  and a doom); Vashj'ren's guard went for the healer until taunted (now a marked charge at the healer).
- **Open**: the Moonguard Revenant doesn't separate on heroic (his wall tests nothing in the sim); Vashj'ren weakly on
  normal.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Lady Ssiriss | 7/12 / 12/12 | 0/12 / 12/12 |
| The Drowned Chamberlain | 8/12 / 9/12 | 8/12 / 11/12 |
| Tidelord Vashj'ren | 9/12 / 9/12 | 3/12 / 12/12 |
| The Moonguard Revenant | 8/12 / 9/12 | 7/12 / 7/12 |
| Magistrix Elaria the Undying | 9/12 / 12/12 | 4/12 / 11/12 |
| Echo of the Queen | 6/12 / 12/12 | 6/12 / 12/12 |

### Audited: The Ascendant Spire and the Command Spire (57-60), 18 Dec 2026

- **The rule** (Lattice Wards, casters hold) ran in all ten fights, and the Aegis Engine had its own reflect besides;
  it runs in Vash's and the Aegis Engine's only now (one a floor; the Engine's own Aegis is gone).
- **Changes**: Roe's Redacted and Vash's To the Cell were removals broken by damage (a healing absorb, and a doom);
  Vash's Confession, the floor's second interrupt, is gone; Roe's heroic reflect (the rule's answer) is Struck From
  the Record, a vuln; Lysse's Deep Cuts bleed is a vuln and her Through the Gap at the lowest a jumping poison.
- **Open**: Vorr and Corvo (a wall and a tank blow each) separate weakly in both modes; the Storm Choir's careful
  party does a little worse on normal.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Drillmaster Kaine Vorr | 10/12 / 10/12 | 9/12 / 10/12 |
| Lance-Commander Aris Thane | 8/12 / 11/12 | 7/12 / 11/12 |
| The Storm Choir | 12/12 / 10/12 | 6/12 / 10/12 |
| Archivist-Censor Mallen Roe | 7/12 / 10/12 | 2/12 / 10/12 |
| High Inquisitor Seren Vash | 7/12 / 11/12 | 4/12 / 12/12 |
| The Aegis Engine | 6/12 / 11/12 | 1/12 / 11/12 |
| Warmarshal Dravin Kell | 7/12 / 11/12 | 6/12 / 11/12 |
| Ascendant Guard Corvo | 10/12 / 10/12 | 9/12 / 11/12 |
| Ascendant Guard Lysse | 10/12 / 12/12 | 6/12 / 9/12 |
| Exarch Lucan Thessaly | 8/12 / 12/12 | 5/12 / 12/12 |

### Audited: The Exclusion Zone, the Reactor Hall and the Foot (58-60), 18 Dec 2026

- **The rule** (Exposure, cleanse the burn) ran in all six fights; it runs in the Reactor Hall's two only now.
- **Changes**: three removals of a captive (Webbed to the Wall, Filed Under Never, Swallow Whole) were the same
  answer three times; they're healing absorbs now, broken by healing, and only Nine and the Glow-Eater keep one on
  normal (Vexis's is heroic). Vexis's hatchling fixate is a blow on the healer that spills (Every Egg Opens); the
  Stopped Man's hold is a slow on the healer (curse), and the Glow-Eater's pool drink emboldens him if it lands.
- **Open**: Gristlemaw (adds and a soak) barely moves in either mode however hard he hits, and the Glow-Eater
  separates weakly; Vexis heroic is hard even for a careful party (7/12).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Gristlemaw | 9/12 / 11/12 | 12/12 / 11/12 |
| Broodmother Vexis | 7/12 / 12/12 | 2/12 / 7/12 |
| Archivist Nine | 6/12 / 12/12 | 9/12 / 11/12 |
| The Glow-Eater | 11/12 / 11/12 | 11/12 / 10/12 |
| The Stopped Man | 9/12 / 12/12 | 1/12 / 9/12 |
| The Wound's Heart | 9/12 / 11/12 | 7/12 / 12/12 |

### Audited: Mazthoril and the Deep Lair (58-60), 18 Dec 2026

- **The rule** (Hoarfrost) ran in all five fights; it runs in the Shardmother's only now.
- **Changes**: the Shardmother's Reform wall (which tests nothing in the sim) is Shard Lodged, a tank vuln;
  Neltheria's Drink the Ley drain is a healing absorb and her Spell Shackle emboldens her if it lands; Rimescale's
  whelps are gone for Frozen into the Gold (an absorb) and his Tail Sweep spills; Ylthas's heroic hold is a curse
  doom.
- **Open**: the Shardmother separates in neither mode (the careful party's fight runs a third longer), and
  Neltheria's careful party did worse than the careless one on normal until she was eased (the open "careful
  parties fall behind" item).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Frostwarden Ylthas | 10/12 / 12/12 | 3/12 / 10/12 |
| The Shardmother | 7/12 / 10/12 | 7/12 / 7/12 |
| Arcanist Neltheria | 9/12 / 11/12 | 7/12 / 12/12 |
| Hoardkeeper Rimescale | 10/12 / 12/12 | 4/12 / 10/12 |
| Azurmaw, Eldest of Mazthoril | 8/12 / 12/12 | 2/12 / 12/12 |

### Audited: Darkwhisper Gorge and the Rift (60), 18 Dec 2026

- **The rule** (the Whispers, a curse that cuts damage) ran in all five fights; it runs in the Whisperer's only now.
- **Changes**: Zhaarok's wall is Seal-Stone Weight (a tank vuln) and his blow lands on the healer and spills;
  the Whisperer's magic spread is a row (Whispers in the Dark) and her heroic hold a healing absorb; her silence
  emboldens her if it lands; the Watcher's chain is a healing absorb; Grothak's heroic Fel Belch is a poison slow
  on the healer (the row went to the Whisperer).
- **Finding**: a curse that only cuts damage isn't worth a healer's turn. With the rule and a magic spread both on
  the Whisperer, the careful healer cleansed while the party died (smart 2/12, careless 7/12); dropping either
  restored it. Damage-only debuffs want a non-healer answer.
- **Open**: the Whisperer still separates the wrong way on heroic (careless 14/16, smart 10/16, a cliff either
  side); Zhaarok and the Whisperer separate weakly on normal.

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Gatewarden Zhaarok | 6/12 / 10/12 | 5/12 / 11/12 |
| The Whisperer | 15/20 / 17/20 | 14/16 / 10/16 |
| Grothak the Pit-Fed | 9/12 / 12/12 | 6/12 / 11/12 |
| The Bound Watcher | 10/12 / 12/12 | 8/12 / 10/12 |
| Lord Ixarath, Breaker of Seals | 6/12 / 11/12 | 8/16 / 16/16 |

### Audited: The Spire's Root, the Brace Halls and the Anchor Heart (60), 18 Dec 2026

- No dungeon rule (Kyle, 11 Dec). Built on the answer rule already, so the top floor was the only one with repeats:
  the Sentinel's race and Halverd's race, Bramm's heroic tank blow and Halverd's, the Sentinel's interrupt and
  Halverd's.
- **Changes**: the Sentinel's Foundation Ward wall is Sealed in the Stone (a healing absorb) and his heroic race a
  curse slow on the healer; Halverd's Glaive is a tank vuln and Call the Spireguard a magic doom. Tolle's heroic
  eased, Vantren's normal eased a little, Halverd's heroic raised.
- **Open**: Morvaine's normal doesn't separate (7/12 each; a stack on the healer is the answer), the Stone Hand's
  normal barely does (7 / 8).

| Boss | Normal: careless / smart | Heroic: careless / smart |
|---|---|---|
| Siege-Marshal Helmund Bramm | 9/12 / 11/12 | 6/12 / 9/12 |
| The Root Sentinel | 8/12 / 11/12 | 0/12 / 12/12 |
| Halverd, the Last Spireguard | heroic only | 6/12 / 12/12 |
| The Stone Hand | 7/12 / 8/12 | 5/12 / 9/12 |
| Grand Artificer Isembard Tolle | 9/12 / 9/12 | 0/12 / 8/12 |
| Cutter-General Odalys Vantren | 6/12 / 9/12 | 0/12 / 10/12 |
| Hierarch Cassius Morvaine | 7/12 / 7/12 | 1/12 / 9/12 |

### Audited: The Drowned Fleet (sea, heroic only), 18 Dec 2026

Kyle's calls for the sea five (18 Dec): no answer more than twice in a dungeon and never in neighbouring fights (file
order stands in for fight order); difficulty the same as heroic (careless mostly loses, smart mostly wins); and teach
the sim walls (the `thorns=` wall, see the playbook).

- **Engine**: the scheduler queue (166 mechanic slots on 94 bosses never fired); the thorns wall.
- **Changes**: the Figurehead's hold is an absorb and her tears a curse; Grindtooth's blow a tank vuln and his wall
  bites back; Nine's row a soak, his clock the Bends (a disease doom) and his claw an absorb; the Chaplain's silence a
  curse slow and his water a poison; Vane's haul a disease doom (Whale-Rot) and his row a soak; the Tallyman a thorns
  wall, a reflect, a tank vuln and a poison; Grey loses his soak (his phases carry him) and his blow and Broadside
  embolden him when missed; Corrigan's adds are a fixate (Boarding Party).
- **Open**: Corrigan doesn't separate (careless 8/16, smart 6/16). His fixate fires but changes nothing, and his
  blow/row/stack are the weak shapes.

| Boss | Heroic: careless / smart (16 fights) |
|---|---|
| Bosun Corrigan, the Barnacle-Bound | 8 / 6 |
| The Weeping Figurehead | 6 / 14 |
| Old Grindtooth | 3 / 12 |
| Number Nine | 10 / 14 |
| The Drowned Chaplain | 0 / 14 |
| Ezra Vane, the Whaler's Ghost | 3 / 11 |
| The Tallyman | 3 / 14 |
| Admiral Halloway Grey | 9 / 14 |

**Re-checked, 18 Dec 2026**: the scheduler queue changed every Patterned fight's timing, so all 77 audited runs (380
bosses) were swept again at 8 fights, and every boss that looked moved was re-run at 16. Normal held everywhere; the
low normals in the sweep (Grokk, the First Trial, the Firstborn Ember, Bellringer Aldous) are heroic-only bosses, which
never run on normal. Heroic is where the queue bit: more twists fire now, so careful parties lost ground. Retuned:

| Boss (heroic) | Before the sweep fix: careless / smart (16) | After |
|---|---|---|
| The Archivist | 3 / 8 | 3 / 10 |
| Magistrate Odile Ashlane | 1 / 7 | 3 / 14 |
| The Siphon | 2 / 7 | 6 / 11 |
| Breaker-Captain Isolf Marrak | 0 / 8 | 0 / 10 |
| The Tomb-Choir | 0 / 2 | 0 / 10 |
| The Bottled Tempest | 1 / 5 | 4 / 12 |
| The Stone Hand (soak 9 every 5 to 7 every 6) | 2 / 6 | 5 / 13 |
| Sporeback the Bloated (damage up, careless won every fight) | 16 / 16 | 8 / 15 |

Left as they are, holding at 10/16 careful: Silas Blackwake, Skul, Hoardkeeper Rimescale, Cutter-General Vantren.
Added to the open list: First Mate Oskar Vane (8 / 10, no real separation now) and Chirurgeon Maeve Ostrowski (6 / 7).
The Whisperer is still inverted (normal 13 / 9, heroic 12 / 6), the damage-only curse finding already on the list.

### Audited: the eighteen old heroic-only bosses, 18 Dec 2026

- **Answers**: each checked against its own dungeon's answers, heroic twists included. Nine repeated one and took an
  answer the dungeon doesn't use: Grokk's Vents Roar a doom (Oggleflint's heroic roar is the soak), the Dreamed
  Serpent a healing absorb and a tank stack (Wailing Caverns already had two interrupts and two races), the Deep
  Mandible's guardians a healing absorb (the Broodspiral's rule and the Broodguard are the adds), Hettie Crane a thorned
  wall and a removal (Ardessa Rake has the disease and the race), Mor'vash a thorned shield and a doom (Jaedenar had
  three add fights), Smokewing's breath a removal (two rows in the Ordu), Vosk a taunt and a doom (Jandice's adds,
  Marduk's interrupt), the First Trial a healing absorb (the plague is the rule), Ambrose Vell's writ a doom (Mollis and
  the Vault-Thing interrupt). The two summons nobody answers any more (Silithid Guardians, Shadow Council Acolytes) left
  their kits and tools/build_old_heroic_bosses.py; lore rewritten in the tool and the Atlas.
- **Heroic tuning**: most were soft (careless won 12 to 16 of 16); Hettie and Smokewing were too hard. Damage factors
  moved, and Grokk's and Ambrose's dooms got heavier with a mistake stack.
- **On the open list**: Grokk, the Dreamed Serpent, the First Trial and Smokewing separate by about four wins only;
  the Mason Who Stayed doesn't separate (a burst and a race, both things careless parties do).

| Boss (heroic, 16 fights) | Careless / smart before | After |
|---|---|---|
| Grokk the Pit-Drummer | 16 / 16 | 9 / 13 |
| The Dreamed Serpent | 13 / 16 | 8 / 12 |
| Ashenmaw, Mother of the Pack | 14 / 16 | 8 / 13 |
| The Deep Mandible | 13 / 14 | 6 / 10 |
| Tidecaller Nessara | 4 / 13 | 4 / 13 |
| The Ridge Thorn | 9 / 16 | 3 / 14 |
| The First Trial | 12 / 15 | 6 / 9 |
| Ambrose Vell, the Writ-Forger | 14 / 15 | 5 / 14 |
| Pyre-Abbess Margarethe Strand | 0 / 15 | 0 / 15 |
| The Appendix | 1 / 12 | 1 / 12 |
| Custodian Tabulus | 7 / 15 | 4 / 13 |
| Bilge-Mother Hettie Crane | 0 / 2 | 1 / 10 |
| The Mason Who Stayed | 9 / 8 | 9 / 8 |
| Mor'vash the Gatekeeper | 8 / 16 | 2 / 16 |
| The Firstborn Ember | 0 / 15 | 0 / 15 |
| Smokewing, Keeper of the Bargain | 1 / 2 | 6 / 10 |
| Lecturer Morlaine Vosk | 16 / 16 | 6 / 10 |
| Bellringer Aldous | 9 / 15 | 3 / 10 |

### Audited: The Tide-Spire (sea, heroic only), 18 Dec 2026

- **Changes**: Hisska's adds are a fixate, her cast an absorb (Wrapped in Egg-Silk), her heroic a disease doom; the
  Colossus's wall bites back (every 7); Lyssara's removal is a curse slow on the healer, her heroic silence a drain;
  Vashaal's net an absorb, his harpoon a tank vuln, his drain a timer; the Column-Warden's stack a curse, his heroic
  timer a thorned wall (every 8); punish on Nethiss's blow, the Colossus's and Warden's rows and Lyssara's song.
- **Open**: Lyssara separates weakly (careless 9/16); the Colossus's careful fight runs long (112 turns).

| Boss | Heroic: careless / smart (16 fights) |
|---|---|
| Spire-Captain Nethiss | 7 / 11 |
| Hisska the Brood-Tender | 1 / 11 |
| The Holdfast Colossus | 0 / 12 |
| Siren Lyssara | 9 / 15 |
| Tidehunter Vashaal | 5 / 10 |
| The Column-Warden | 7 / 16 |
| Lady Iskarra, the Queen's Hand | 2 / 15 |

### Audited: The Coral Throne (sea, heroic only), 18 Dec 2026

- **Changes**: Zhaal's and the Sentinel's walls bite back (every 7); Ssorvek's eels are a fixate, his rod a poison
  stack, his heroic a disease doom (Eel-Rot), his drag an absorb; Nyssa's and Ilvaree's healer silences are curse
  slows; the Executioner's swing a tank vuln, his chain a soak; Ilvaree's pearl an absorb; the Sentinel's script a
  disease doom; Thalassar's hold a soak, his heroic wall a drain, his riposte a tank vuln. Three tank blows, three
  walls and three rows were the repeats.
- **Open**: Ssorvek separates weakly (8 / 10); Zhaal's careful fight runs long (119 turns at 12 fights).

| Boss | Heroic: careless / smart |
|---|---|
| Gate-Captain Zhaal | 0/12 / 8/12 |
| Eelmaster Ssorvek | 8/16 / 10/16 |
| Tidecaller Nyssa | 1/12 / 10/12 |
| The Coral Executioner | 7/16 / 12/16 |
| Court Sorceress Ilvaree | 1/12 / 11/12 |
| The First Sentinel | 1/12 / 9/12 |
| Prince Thalassar | 7/12 / 11/12 |
| Queen Sythara | 4/12 / 9/12 |

### Audited: The Black Chimneys (sea, heroic only), 18 Dec 2026

- **Changes**: the Mother's eggs are a fixate and her shell bites back; Smoulderheart's smoke an absorb; Sefa's
  harpoon a tank vuln, her heroic hold a curse slow, her volley an interrupt; the Gulper's swallow an absorb; the
  Long Chain's sting a disease doom and his coil bites back; the Warden's blade a tank vuln and his storm a soak.
  Five tank blows and five rows were the repeats.
- **Sim**: Sefa's careful party chased her adds and lost (4/12); `focus=False` on them took it to 11/16.
- **Open**: the Deepglass Warden separates the wrong way (careless 14/16, smart 11/16); no single mechanic causes it
  (each knocked out in turn), so it's the open "careful parties fall behind" item. The Gulper separates weakly.

| Boss | Heroic: careless / smart |
|---|---|
| Chimney-Mother | 3/12 / 9/12 |
| Smoulderheart | 4/12 / 12/12 |
| Expedition Leader Sefa Tuilagi | 5/16 / 11/16 |
| The Gulper King | 10/16 / 13/16 |
| The Long Chain | 1/12 / 11/12 |
| The Deepglass Warden | 14/16 / 11/16 |
| Kettleheart, the Vent's Core | 6/12 / 11/12 |

### Audited: The Drowned Lantern (sea, heroic only), 18 Dec 2026

- **Changes**: the Door-Warden's glaive a tank vuln and her stillness bites back; the Lamplighter's light a poison and
  her wisps unfocused for the sim; the Chorister's song a curse doom and her hush an absorb; the Archivist's filing a
  disease slow on the healer and his stone a tank vuln; the Keeper's swelling bites back; the Thrall-Mother's arms an
  absorb and her pull a fixate; the Elder's council a poison doom, his stack a curse, his silence a timer and his
  unlighting a soak. The interrupt ran in four fights and the magic cleanse in five.
- **Open**: the Elder separates weakly (9/16, 13/16).

| Boss | Heroic: careless / smart |
|---|---|
| The Door-Warden Who Waited | 3/12 / 11/12 |
| The Last Lamplighter | 0/12 / 11/12 |
| The Dimmed Chorister | 4/12 / 11/12 |
| The Hollow Archivist | 3/12 / 10/12 |
| The Keeper Who Stayed | 1/12 / 11/12 |
| The Thrall-Mother | 7/16 / 12/16 |
| The Elder of the Unlit Light | 9/16 / 13/16 |
| The First Lantern | 6/12 / 11/12 |

## Feedback

(Kyle's playtest notes, and what was changed for each.)
