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

## 1. Next builds (Kyle, 21 Dec 2026)
- **Dire Maul** (Feralas, 58-60). The city is in: the mouth, three wings, the deep floor, 26 bosses, 18 quests, loot and
  the Atlas. The class books, the tribute run, thirteen crafting patterns, its secrets and its achievements are in too. Still to
  come, waiting on art: its own five fight backdrops; the prompts are written (`docs/dire_maul_background_prompts.md`).
- **The Caverns of Time**, the second level-60-only region (Kyle, 22 and 23 Dec 2026). Under Tanaris: a hub run by Oryon's hunters,
  three doors into different ages that each go deeper, five heroic dungeons at item level 69, seven bosses at 75, and crafting 300-325.
  Kyle's answers and the draft are in `docs/caverns_of_time_brief.md`. Nothing's built yet.
- **Asked for on 23 Dec 2026**, in this order:
  1. Exalted gear at item level 76 for the Deepcallers and the Oaren, and a look at how long the climb takes ("It's a rep grind and it
     should be rewarded").
  2. Crafting fleshed out from 1 to 325.
  3. Moonglade's dungeons (below), then the Caverns of Time.
  4. "look over smoke tests, class balance, skills etc."
  5. "a healthy mix of gear for each class, hand crafted", and "smaller 2 or 3 piece set bonuses".
  6. "more massive multi-zone and multi-continant quests too! Like 10+ quest chains for one quest."
  7. One batch of every art prompt that's needed, ready before he drives on 24 Dec.

## 2. Dungeons whose doors are already on the map
- **Moonglade's three dungeons**: the Barrow Dens, the Dreaming Arch and the one under the lake. Their people and
  quest hooks are in (`docs/moonglade_build_log.md`), the dungeons aren't. The Cenarion Circle and the Wakened stop at
  Friendly on quests until these exist.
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
- **The game is about 2.5 GB** (counted 21 Dec 2026), and about half of it is PNG art. Most of that could be saved as
  lossless WebP, the way the baked ground already is, without changing a pixel. It touches every loader, so it's a job of
  its own.
- **The baker darkens a whole map when any tile is sealed.** `tools/bake_ashenvale.py` still lifts the woods field
  to at least 0.4 everywhere once a map has a sealed tile (checked 21 Dec). The fix is one line, but it re-lights
  every zone baked with sealed tiles, so it needs a before-and-after look at each.

## 6. Found by the full QA sweep (21 Dec 2026: all 344 tools, one at a time)
305 passed, 36 failed and 3 ran out of memory. What was fixed is on `docs/backlog_fixed.md`. Still open:
- **Silverpine: 69% of quests come from town**, one point under the floor (`qa_quest_hubs`).
- **The "????" faction has no cloth piece for a spirit tank** (`qa_unnamed_faction`). Its seller isn't in the game yet.
- **The Tideweaver healer gives its party no mana**, unlike every other healing class (`qa_long_party_buffs`). Kyle's
  call: Tidebond gives health per turn, on purpose.
- **About 390 sets of low-level items still share stats under different names**, nearly all under item level 23, where
  there's little room to differ. From item level 23 up there are none (`tools/vary_clones.py`, in the push gate).

## 7. Not re-checked since November (look before working on them)
- **Screen backgrounds**: a faint per-zone underlay in the quest dialog, then the profession and Soul screens.
- **Earth people in the older zones**: transplants with a purpose, more of them the higher the zone.
- **New chains that connect zones and build to something.**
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
- **The prestige constellation** (design only, `docs/prestige_constellation.md`).
- **An hp5 tank.**
