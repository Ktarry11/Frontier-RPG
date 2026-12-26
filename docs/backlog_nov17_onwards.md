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

Five things, his words in short. Auto-Battle and the dungeon finder are done. The order that he picked: the mail, then Asher, then Prestige.

- **Asher**, more of him from 1 to 60. The plan's in the Project and it stays there.
- **The mail** (about one letter from a friend every 4 levels), "closer to how real humans would act": gifts, drops with cash on delivery, recipes and materials, people asking you to make
  them something and paying for it. Seldom, tasteful, and never a letter with no reason to exist.
- **Prestige**, gated: a letter after your first heroic, Atlas's cave in Winterspring (he's alive, and Helada's with him), and how deep into the constellation you can go depends on what you've cleared, one step at a
  time: heroic, mythic, T1, T1.5, T2 and on. "Very PoE like, so absolutely monstrous in size. For you and recruits." 2,000 stars or more from the first day, everybody starting in their own part of it, 5 points a prestige
  and a few more from big clears. You keep everything but your levels, and quests can be done again, except Mulgore's story. Recruits prestige one at a time, at 60. Levelling's a bit faster every time
  (`docs/prestige_constellation.md`). The biggest build of them all.

## NEXT (Kyle, 24 Dec 2026)

- **The next few zones are WoW originals with a Frontier twist** (Kyle, 25 Dec 2026), and not too tacky: country first, one strange thing. Counted that morning, the thin levels are Kalimdor 13 to 18, the Eastern Kingdoms 49 to 51, and Caelora 22 to 24 and 34 to 36. Darkshore is done. **The order Kyle set at 08:59 on 25 Dec: the hidden zones (done), the Hinterlands (48 to 51), two new zones off the Crystalline Underdark (37 to 41, and 40 to 44), then more mythic wings, with the monkeys going the whole time**
- **Skull zones, frontier zones and their dungeons for the new zones** (Kyle, 25 Dec 2026). The game has 40 skull and 13 frontier now, and eight of them hang off the homebrew zones. The ones without: the Underbed (1 to 6, so none), the Quiet Kingdom, the Open Cage, the Undelivered, the Low Sky, the Slack Tide, the Wishing Well, the Snow Globe. Every new zone from here on gets its own as it is built. Names and counts only, never where
- More levelling zones in Kalimdor, the Eastern Kingdoms and Caelora, homebrew like the Underdark, each with its dungeon (same brief). Twelve are built, from 6 to 50, and Dustwallow Marsh with them (the `docs/*_brief.md` of each)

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

## 6. Found by the full QA sweep (24 Dec 2026: all 361 checks, one at a time)
325 passed and 36 failed. What was fixed is on `docs/backlog_fixed.md`. Still open:
- **Silverpine: 69% of quests come from town**, one point under the floor (`qa_quest_hubs`).
- **The "????" faction has no cloth piece for a spirit tank** (`qa_unnamed_faction`). Its seller isn't in the game yet.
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
