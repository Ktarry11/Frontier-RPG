# The Low Sky (43-50): The Low Sky, The Dark Quarter

Built 24 Dec 2026, the way `docs/underbed_brief.md` lays out. Homebrew, under Badlands South and the Gorge Rim.

**The one thing you'd tell a friend:** There's a cave under the Badlands with stars on its ceiling, and they're alive. They're moths. They go about their business up there, and people have drawn maps by them and named constellations after them, and somebody has been catching them and pinning them in cases.

**The argument in it.** Osk Lampwarden wants the last cases opened a few at a time. Maja wants every lid off tonight. You pick, and both ends are written.

| | |
|---|---|
| Maps | Two open ones. The Low Sky, 43-46 (228 wide): islands in black water, joined by causeways, laid out as the Heron, the constellation over them. The Dark Quarter, 45-48: a dried lake, a quarter of a circle, with its old shorelines still on it |
| Shared sheet | `tools/lowsky_kit.py`; maps `tools/handbuilt_home_low_sky.py`, `handbuilt_home_dark_quarter.py`; the deeps in `handbuilt_home_low_sky_deeps.py` |
| Ways in | A well in Badlands South, and one on the Gorge Rim |
| Town | Lampblack |
| Dungeon | The Cabinet of Stars, 47-50: a museum the shape of a pinned moth. The Night Porter, Miss Pinn, the Jar That Was Left Open, The One That Wouldn't Keep Still, the Astronomer Royal, and on heroic the First Star |
| Caves | The Flue, 44-46 (Whoever Put the Cork In). The Spinning Room, 46-48 (Auntie) |
| Quests | 39, and 22 of them have something to kill or gather in them. Chains go out to Kargath, Thorium Point and Badlands North |
| Storied items | 24 |
| Hidden caches | 5 |

## What the builder learned from it

- Stars on the ground are decals (`assets/tiles/lowsky/star_*.png`), not glows: a glow is painted small and goes soft up close.
- A glowing floor needs a tile that repeats. The caelora crystal sheets don't, once they're bright, so `lowsky/glow_ground.png` is one of them flattened and laid over itself.
- An item can't share a name with a creature's ability: the content builder stops on its second run.
