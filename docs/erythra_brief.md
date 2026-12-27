# Erythra (27-30), prestige 5

Kyle's idea (25 Dec 2026, `docs/zone_ideas_kyle.md`): snow that's red.

**The one thing you'd tell a friend:** it snows there, and the snow's red, and it's warm, and it comes down in a slow beat that everybody tells the time by.

It's been falling for forty years, in a mountain valley where Alterac would be. It lies in rings round the one place where it falls the thickest. There's a pine wood under all of it, and a village up to its chimneys, and nobody there has been cold since. Along the north it stops, and there's a line that you can stand across, and on the other side it's winter.

| | |
|---|---|
| Map | Erythra, 214x180 (`tools/handbuilt_home_erythra.py`) |
| Subzones | Emberley (the town), the Thickfall, the Sunk Wood, the Link, the Treetops, Old Harrow, the White Edge, the Takings |
| Way in | The Undelivered, prestige 5 |
| Dungeon | The Warmworks, 29-30 |
| Bosses | Foreman Nix Brisk, Paid by the Ton; the Big Shovel; the White That Got In; Madam Merrick, Who Owns the Warm; What They Pressed; on heroic, the Knock |
| Caves | The Long Flue, 27-28; the Cold Cellar, 28-29 |
| Mythic wing | The Warmworks: the Hold, on a Mythic +1: the Flake That Didn't Land; the Quiet Before the Knock |
| Rares | 3 |
| Quests | 24, and 14 of them have something to kill or gather in them |
| Loot | Heroic 74, Mythic +1 76 |

**The trouble.** Sometimes it stops. They call it a Hold. The snow hangs in the air, and the cold comes in from the edge, and everybody stands in the nearest doorway and counts. Then there's one crack of dry thunder out of a clear sky, that they call the Knock, and it starts again. The Holds are getting longer. A company's come, as well, to cut the snow out and press the warm from it and sell it in blue tins, and where they've cut, the white's come up.
**What makes it hard.** The tins work. There's a baby in Postmark who's alive because of one. The woman who owns the company lost her sister in the last white winter.
**The end of it.** The works are stopped, and nobody can say if that was ever the reason. Then there's the longest Hold there's been, four hundred and thirty-one, and the whole town sits through it in one another's kitchens, with a tin in every window where there's room.
**What nobody knows:** why it snows. They call it weather, and nothing in the zone says any more than that.

**The snow falls like that on the screen too:** `world/zone_effects.py` ERYTHRA has a "beat" and a "hold", which `ui/tilemap_renderer.py` reads.
**Kept apart from:** Winterspring and the Winter Ground (ordinary snow), the Glass Vale (a toy).
**Tone:** plain and warm. The jokes are the people's own.
**Art:** the game's own snow, trees and animals in warm reds (`tools/erythra_art.py`, `tools/erythra_backgrounds.py`).
