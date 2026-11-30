# Encounter rollout: every dungeon memorable (ledger)

Kyle, 29 Nov 2026: "so it'll take me a long time to test....want to split the task and just keep building?", "so if
anything is odd i can test while you work", "just make sure to fully document whats done".

The pilot (`docs/memorable_dungeons_pilot.md`: the Broodspiral, the Meridian Athenaeum, the Gravity Foundry) proved the
system. This ledger tracks rolling it out to the other dungeons while Kyle playtests in parallel. Every dungeon gets an
entry here when it lands: its rule, each boss's mechanic and its answer, where the numbers live, sim results, and what's
open.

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
- To confirm from the portals (treated as floors until checked): Scholomance's Lower Halls, Hearthglen's Mardenholde Keep, the Drowned Palace's Queen's Vault, the Ascendant Spire's
  Command Spire, the Exclusion Zone's Reactor Hall and the Foot, the galleon's three decks, and the Bloodsail Raider with
  the Raider's Hold.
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
| 3 | 34-52 | Scarlet Monastery (four wings), Gurbashi Arena, The Deep Bloom, The Bloodsail Raider and the Raider's Hold, The Lashings, The Mother Vein, the Galleon (three decks), The Cistern | Not started |
| 4 | 51-58 | Khaz Varun, Jaedenar, The Royal Hive, The Emberdeep, The Rotroot Deeps, Scholomance (both halls) | Not started |
| 5 | 57-60 | Stratholme (living and dead), The Exclusion Zone (three parts), Hearthglen (both wings), The Drowned Palace (and the Vault), The Ascendant Spire (and the Command Spire) | Not started |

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
| Sunken Grotto of the Deep | Giant Crab | 4/4, 0.0 | 4/4, 0.0 | 4/4, 0.5 | 4/4, 0.0 |
| Sunken Grotto of the Deep | Undead Pirate Captain | 4/4, 0.0 | 4/4, 0.0 | 3/5, 3.6 | 2/5, 3.4 |
| Sunken Grotto of the Deep | Naga Shrine Guardian | 3/4, 1.5 | 4/4, 0.0 | 0/4, 5.0 | 4/4, 0.2 |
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

## Feedback

(Kyle's playtest notes, and what was changed for each.)
