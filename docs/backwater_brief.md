# The Backwater (18-24): The Backwater, The Headwaters

Built 24 Dec 2026, the way `docs/underbed_brief.md` lays out. Homebrew, in the hills between Silverpine South and Western Hillsbrad.

**The one thing you'd tell a friend:** There's a river that runs up the hill. It turned round a year ago, and it's brought the sea with it, and there's a ship at the top of a mountain.

**Why.** There's a spring up there, Old Mother Tarn, who gave the water out for nine thousand years. Once a year the whole valley carried a cup of it back up to her and said thank you. Sixty years ago somebody kind put in a pump, so that the old people wouldn't have to climb, and nobody told her that they'd stopped coming. She'd like it back. Nobody in the zone is a villain, and that's on purpose.

**The choice at the end.** Carry a cup round from everybody and give it to her (Aldith), or let her keep the river and stand off the people who'd pump it (Ifeoma). Both ends are written.

| | |
|---|---|
| Maps | Two open ones. The Backwater, 18-21 (232x216): a green valley with a river tied in a knot, once round the town and once round the orchards. The Headwaters, 20-24 (224x208): the same river as a tree, with a spring at the end of every branch |
| Shared sheet | `tools/backwater_kit.py`; maps `tools/handbuilt_home_backwater.py`, `handbuilt_home_headwaters.py`; the deeps in `handbuilt_home_backwater_deeps.py` |
| Ways in | A toll gate in Silverpine South, and a log gate in Western Hillsbrad |
| Town | Millward, and a camp at Cup's Rest |
| Dungeon | The First Spring, 22-24: a painted jug, and you're in it. Mags Rustbucket, the Shoal, Captain Oakes, Old Mother Tarn, and on heroic the First Drop |
| Caves | The Old Mouth, 18-20, the shape of a crab (the Landlord of the Low Tide). The Millward Waterworks, 21-23 (the Convenience) |
| Quests | 39, and 22 of them have something to kill or gather in them. Chains go out to Tarren Mill, the Sepulcher and Purgation Shore |
| Storied items | 24 |
| Hidden caches | 8 |

## What the builder learned from it

- People who stand outside the town go in ELSEWHERE only. `NPC_POSITIONS` in the town's map is for the town.
- TOPICS are keyed by the quest's id, not by a name of their own.
- Any repeating sheet that shows its edges can be flattened and laid over itself (`assets/tiles/backwater/*_even.png`).
