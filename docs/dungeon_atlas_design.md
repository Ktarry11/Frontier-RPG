# The Dungeon Atlas (design, agreed 30 Nov 2026)

Kyle, 30 Nov 2026: "an Atlas of sorts since we have so many Dungeons. It'll be a tab that shows dungeon name and level,
as well as where it is (parent zone only) when you click on the dungeon it opens up and has a paragraph of lore on the
dungeon itself. This will have all the bosses in it too. Each boss can be clicked on and it has some lore on them, but
also has a spot for drops and abilities (normal and heroic). These are all blank until you fight the boss or get the
drop." Then: "For drops they're boss based. This way a player could see if there are missing items per boss",
"abilities need to be exact damage. Look at WoWhead, it's not like 'hits for roughly' like no, 'curse that deals x
shadow damage per turn. Lasts y turns'", "hidden Dungeons only show after you've discovered them and they'll say parent
dungeon. Bosses can be kept hidden until fought", "Drops count when they drop only", "Atlas is saved across account".

## What the player sees

**The list.** Every dungeon, by level: name, level range, parent zone. Open from the start (lore and location too), so
a player can plan. Floors sit inside their dungeon (one entrance, one entry); wings are their own entries (each Scarlet
Monastery wing). A hidden dungeon is not listed at all until the player has been inside it; then it appears under the
dungeon it hangs off ("beneath ..."), never before.

**A dungeon page.** Its lore (a paragraph), its location, its level range, its rule once seen, its bosses in order, a
drops-found counter, and normal / heroic cleared marks.

**A boss.** Shown as "???" until fought. Once fought: name, a decent chunk of lore (some bosses carry big stories the
world doesn't tell elsewhere: Plague Depths, for one, holds the full Undercity betrayal), and two tabs, Normal and
Heroic:

- **Abilities.** Each fills in the first time the player sees it used, on that difficulty. Exact numbers, WoWhead
  style, never advice: "Curse. Deals 412 Shadow damage every turn for 5 turns. Jumps to another party member each
  turn." Numbers come from the game's own scaling for that boss's level and difficulty, so a page can't drift from the
  fight. A heroic-only ability only appears on the Heroic tab, once seen there.
- **Drops.** Every possible drop from that boss gets a slot: "?" until it has dropped (in the loot window; it doesn't
  need to be taken), then the item itself. "4 of 7 found" per boss and per dungeon. Heroic has its own slots (the
  heroic versions and the heroic-only rolls).

**Saved across the account**, not per character: every character fills in the same book.

## Building it

1. **The record** (account file): dungeons discovered (hidden ones), bosses fought (per difficulty), abilities seen
   (per boss, per difficulty), drops seen (per boss, per difficulty), rules seen.
2. **The hooks**: a boss fight starting, a boss using a kit ability, a script mechanic or dungeon rule firing, an item
   dropping, a hidden dungeon entered.
3. **The ability text**: kit abilities from their data (kind, amount, school, duration, area) through the live scaling;
   script mechanics from their numbers. The pattern-built bosses (batches 4-5) describe themselves from their M lines;
   the hand-written ones (pilot, batches 1-3) get a short description template each.
4. **The screen**: borrows the collection screen's tabbed list.
5. **The lore**: about 55 dungeon paragraphs and about 260 bosses, written in batches for Kyle to check, with the voice
   rules and the lore embargoes (the Gnawers stay a question; what looks up through the Downward Lens is never named;
   the Undercroft's secret is never revealed). Hidden dungeons' entries only readable once found.

## Never

- List, name or hint a hidden dungeon, door, seller or zone before the player has found it.
- Touch the ???? seller, Hearthglen's hidden chain or Azshara's hidden content.
- Say how to counter anything.
