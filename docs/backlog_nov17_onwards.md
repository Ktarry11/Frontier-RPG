# Backlog: open items only

Kyle, 17 Nov 2026: "make a new backlog file that only has open stuff... anything that is not done so it's easier to
see what still is on there and what still needs to be completed." Kyle, 21 Dec 2026: "keep better records of what's
done and not and clean up old stuff that's still 'to do' even though it's done."

How this file works:
- **Only open work lives here.** The moment something's finished, it comes off this list in the same commit and goes
  on `docs/backlog_fixed.md` with what did it.
- **Sections 1 to 5 were checked against the code on 21 Dec 2026.** Section 7 was not: it's carried over from the
  November list and needs a look before anyone works on it.
- **Secrets are counts and names only, never where.**
- **Check it's still open before starting it** (Kyle, 18 Nov: "Update fixed things so they don't get fixed 50 times").

---


## THE LAST BUILD OF T1 (Kyle, 25 Dec 2026)

Five things, his words in short. Auto-Battle, the dungeon finder, the mail, Prestige and Asher are done.

- **Asher**: built 26 Dec. Five meetings from 15 to 57, each one starting with a letter, and he's at the foot of the Bluffs after that (`world/asher.py`, `tools/build_asher_road.py`).
- **The mail**: built, and all 154 friends have letters of their own.
- **Prestige**: built 26 Dec, and the sky rebuilt the same day (`docs/prestige_built.md`). The gates past the Fallen Bluffs open when Tiers 2 to 5 are built. Still to build:
  - Quests that only appear once you've prestiged: "about 10-15% more quests for prestige", which is 550 to 800, in batches, zone by zone. 497 are in, over twenty batches (`tools/build_climb_story.py` lists them), from level 1 to 60 and from prestige 1 to 20: the story across climbs, Asher's, every continent, the sea, the Unwound Hours, the homebrew zones and 18 dungeons. The six newest batches (27 Dec) are Wide Roads, Salt Roads, By the Wayside, Up Country, Second Ends (27 more dungeons) and Round Again, 220 between them. Next: the rest of the dungeons, the towns that haven't got one, and more at prestige 3, 5, 10 and 20.
  - "As the world grows. Eventually I'll want prestige only zones etc."
  - **Prestige-only zones** (Kyle, 26 Dec 2026: "Try to have about 4-5 maps per prestige band. P1, p5, p10, p25"). Counted in open maps, the way the Barrens is three; dungeons and caves come on top. Then, the same day: "we will only do P1 and P5 for now. As anything over P10 will start to need full T1 and lead into T2 eventually." So 8 to 10 maps now. The gate's `ZONE_MIN_PRESTIGE` in world/zone_gates.py. Pull from docs/zone_ideas_kyle.md first.
    - Prestige 1: done, 4 maps. A fifth if Kyle wants one.
    - Prestige 5: 4 maps are in (Erythra was the Crimson Snowfields). Room for 1 more. The Forgotten Kingdom wants Kyle's word first (docs/zone_ideas_kyle.md); the Wyrm's Grave and the Melted Kingdom don't.
    - Prestige 10 and 25: parked until T2.
    - Art: Kyle, 26 Dec 2026: "we don't need that many more props or tiles or sprites except main bosses". Build from what's there.
  - A prestige gate for doors and zones.

## NEXT (Kyle, 24 Dec 2026)

- **The next few zones are WoW originals with a Frontier twist** (Kyle, 25 Dec 2026), and not too tacky: country first, one strange thing. Counted that morning, the thin levels are Kalimdor 13 to 18 and the Eastern Kingdoms 49 to 51 (Caelora's 22 to 24 is Arrebol now). Darkshore is done, and so is Caelora 34 to 36 (the Old Light, 26 Dec). **The order Kyle set at 08:59 on 25 Dec: the hidden zones (done), the Hinterlands (48 to 51), two new zones off the Crystalline Underdark (37 to 41, and 40 to 44), then more mythic wings, with the monkeys going the whole time**
- **Hidden levels under the homebrew dungeons.** The skull zones and frontier zones that Kyle asked for on 25 Dec 2026 are in: every homebrew zone over level 6 has one now, and the game has 48 skull and 16 frontier. What's left of that is a hidden level for some of the new dungeons (there are 9 in the game, and the first of the homebrew ones is done). Every new zone from here on gets its own as it is built. Names and counts only, never where
- More levelling zones in Kalimdor, the Eastern Kingdoms and Caelora, homebrew like the Underdark, each with its dungeon (same brief). Thirteen are built, from 6 to 50, and Dustwallow Marsh with them (the `docs/*_brief.md` of each)

## CLASS WEAPONS (Kyle, 29 Dec 2026; an idea, and not started)
"What I think would be cool in the T1 or end game Dungeons....are actual dungeon chains or open world chains for players.... Quests that give class specific gear or
changing weapons". He sent the Priest's staff and the Hunter's bow from Classic. Checked that day: there isn't a quest in the game that's only for one class.
Claude's sketch, for him to change:
- One chain for each of the 32 classes, at level 60. Something drops for you in a T1 raid or a heroic, and it isn't finished. Five or six quests through dungeons and the open world finish it.
- The last step's on your own, with your party looking on, and it tests what your class is for: a healer keeps somebody alive, a tank holds a door, a hunter kites.
- The weapon's bound to you, about item level 78, with an effect of its own, and it **changes**: use it out of a fight and it turns into its other self, so one weapon does two of the class's specs.
- Our own weapons, names and stories. Nothing copied.
- Start with three (Priest, Hunter, Warrior), let people play them, and then do the rest in batches.
- Needs: a quest that only one class can take, a fight that your party sits out, and an item with two forms.

## 1. Next builds (Kyle, 21 Dec 2026)
- **Asked for on 24 Dec 2026** (Kyle): "the whole multi-player aspected", tested with a host and friends in separate games: grouping, quests,
  dungeons, raids, loot, trading, and dropping out in the middle of a fight, with everything that's been built since.
- **Asked for on 23 Dec 2026:** "look over smoke tests, class balance, skills etc." Done on 23 and 24 Dec, and one thing's left to watch:
  the Tideweaver healer reads about 30% high at level 40 only. Worth a look once Kyle has healed with one.

## 2. Dungeons whose doors are already on the map

- **The Heartwood Hollow**, the World Tree's dungeon, sealed behind Heartwatch until Kyle calls it
  (`docs/worldtree_build_log.md`).

## 3. Secrets (names and counts only)
- **The Gilded Vale** (a skull zone) leading to **the Emberwild** (its frontier). Neither name is in the game yet.

## 4. Waiting on Kyle's call
- **Azshara's quest count** sits at 81; the plan floated a few Silvermoon and Undercity chains to reach about 90.
- **Pack Mule** is +12 backpack spaces, not a fifth bag slot.
- **Primalist talents**: 18 talents point at abilities from another tree. Kyle: "hold off on for now."
- **Runemaster**: whether the 39-ability kit plays smoothly or the sigils and glyphs need their own overhaul.
- **XP pacing**: kill XP is about twice quest XP from the 30s on.
- **Class forms in combat**: shifters walk the map in form but fight as the person; the Tinker's Mechsuit looks are
  held off the AH (`HELD_LOOKS`) until this is decided.
- **Gear sets**: 6- and 8-piece bonuses, T0.5, and 3- and 5-piece sets (parked).
- **Tier 1 attunement's account-wide AH item**: its price.
- **The forward base** idea from 19 Nov is now the Unmapped and the player town; anything further there goes in
  `claude/unmapped_build_plan.md`.

## 5. Tools
- **GitHub's copy of the history is 9.2 GB**, and GitHub suggests staying under 10. Clearing the old pictures out of it means rewriting the
  history, so there's a full backup first. Kyle said yes on 24 Dec 2026: "Only clear whats no longer needed."
- **The baker darkens a whole map when any tile is sealed.** `tools/bake_ashenvale.py` still lifts the woods field
  to at least 0.4 everywhere once a map has a sealed tile (checked 21 Dec). The fix is one line, but it re-lights
  every zone baked with sealed tiles, so it needs a before-and-after look at each.

- **The mechanics on high Mythic keys** (found 28 Dec 2026): a boss's warned hits are a fixed size, set for level 60 gear, so on the high keys, in item level 80 and up, they hardly hurt and only the plain hits do. Thunvald's normals and heroics are fixed ("hits" in `data/balance/monster_difficulty.json`'s "expansion"; `tools/fit_expansion.py`). The keys need the same, and then fitting again (`tools/fit_mythic_keys.py`).

## 6. Found by the full QA sweep (24 Dec 2026: all 361 checks, one at a time)
325 passed and 36 failed. What was fixed is on `docs/backlog_fixed.md`. Still open:
- **The Tideweaver healer gives its party no mana**, unlike every other healing class (`qa_long_party_buffs`). Kyle's
  call: Tidebond gives health per turn, on purpose.
- **About 390 sets of low-level items still share stats under different names**, nearly all under item level 23, where
  there's little room to differ. From item level 23 up there are none (`tools/vary_clones.py`, in the push gate).

## 7. Not re-checked since November (look before working on them)
- **Screen backgrounds**: a faint per-zone underlay in the quest dialog, then the profession and Soul screens.
- **Earth people in the older zones**: transplants with a purpose, more of them the higher the zone.
- **The Crossing**: a visual pass on the Booty Bay to Ratchet boat.
- **Fourth Peg** and **Glittervein**: Kyle to look at the old camp ground and the empty sand ring.
- **Isle epics** sit in the global pool; fire resistance gear waits on the player-side resistance rescale.
- **Recipe sources rebalanced** so the best crafted pieces are found rather than trained; higher-end frontier dusts,
  essences and shards.
- **The professions screen's own art**: tab art, frames and station art.
- **The recoloured T0 set versions** are plain hue turns (some gold sets come out lime). Kyle's eye.
- **Two keepsakes drawn as the wrong object**: Esteban's radiation badge and Emre's first lock pick.
- **Tanks on the armour curve**: block, dodge and parry re-tuned to carry more once Kyle has played a tank (the
  caster and tank shield split itself is built).

## 8. Parked by Kyle (not anytime soon)
- **An hp5 tank.**
- **A Trade channel** (Kyle, 28 Dec 2026: "Imagine if we could have an entire chat system with NPCs buying and selling shit", then "Add it as a potential later date. Not now. We have a lot of shit and the AH is robust"). The auction house's own traders talk: real listings that you can click, haggling, rivals who undercut each other out loud, and people who react to what's happened. It doesn't need AI. AI chatter could be an optional extra (a small model on the player's own computer, or an online service with the player's own key), and the game would still decide every price and sale.
- **Cutting a two-hander down to a one-hander** (a friend's idea; Kyle, 29 Dec 2026: "put this as a potential thing later"). Claude's sketch, not decided: a blacksmith recipe, one way. The weapon loses a few item levels and hits like a one-hander, it's bound to you afterwards, and it doesn't work on raid or Storied weapons. It would fit in with crafting 325 to 350.
