# The Long Shadow (25-31): The Long Shadow, The Old Herd

Built 25 Dec 2026, the way `docs/underbed_brief.md` lays out. Homebrew, in dry red country between the Central Barrens and Desolace.

**The one thing you'd tell a friend:** There's the shadow of a man lying on the ground, and he's two hundred paces long, and there's no man. They've built a town in his hat.

**Why.** He was a drover, and he was as big as the weather. He sat down to get a stone out of his boot, and he heard a calf in trouble, and he said to his shadow, "Wait here, I won't be a minute." It's waited. It's kept the grass
cool and it's minded the herd. A month ago it lifted up its head to see if he was coming. Nobody's wicked, and it can't be let go without taking the shade off everybody who lives there.

**The choice at the end.** Tell it "that'll do" and let it go home (That'll Do, with Tohanu), or give it somebody to be the shadow of (Somebody to Follow, with Ayasha, who's lost hers). Both ends are written.

| | |
|---|---|
| Maps | Two open ones. The Long Shadow, 25-28 (226x150): a red basin with a man's shadow on it, hat, arm, crook and boots. It's green in the shade and it's bare in the sun. The Old Herd, 28-31 (232x152): red canyon country round a table, with two box canyons and a pair of springs, with the shadows of a herd grazing in it |
| Shared sheet | `tools/longshadow_kit.py`; maps `tools/handbuilt_home_long_shadow.py`, `handbuilt_home_old_herd.py`; the deeps in `handbuilt_home_long_shadow_deeps.py` |
| Ways in | A sandstone gate in the Central Barrens, and a tusk gate in Desolace North |
| Town | Brim, in the crown of the hat, and a camp at Spur |
| Dungeon | The Drover's Rest, 29-31: his left boot, from the side. Cobb, the Stone in the Shoe, the Tongue, the Long Shadow, and on heroic the Road |
| Caves | The Lambing Cave, 25-27, a shepherd's crook (the Wolf He Never Caught). The Bell Cave, 28-30, a bell (the Bellwether) |
| Quests | 35, and 19 of them have something to kill or gather in them. The last one goes to Kele Plainstrider at the Crossroads |
| Storied items | 20 |
| Hidden caches | 8 |

## What the builder learned from it

- `dress_module(shades=[(Shape, (r, g, b), feather)])` lays a shadow on everything inside a shape.
- `assets/tiles/long_shadow/leather*.png` is a leather grain made in code, and it tiles.
- The `ls_shadow_*` creatures are old sprites made dark, so a shadow of anything costs nothing to make.
