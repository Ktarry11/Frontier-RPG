# Redrawing the open zones

Kyle, 22 Dec 2026: "Feel free to redesign zones to your need as every dungeon you've redone is incredible. Each zone should be memorable!
That'll be the bar to clear. Right now a lot of zones are almost similar shape. You have full creative liberty to adjust, durotar is
durotar....but frontier durotar isn't wow durotar".

## How it's done
The bar is in `docs/place_standard.md`, "Zones, subzones and towns".
- **What was wrong.** The survey on 22 Dec laid all 137 open maps side by side. The sky, the sea, the World Tree and most towns already
  have outlines of their own. About 45 of the ground zones were a square with ovals and trees sprinkled on it.
- **The pins don't move.** Every road out, quest spot, fight, person, recruit and door stays on its own tile and the land's drawn round
  them, so the quests' directions stay true. `tools/zone_pins.py "Zone"` lists them, `--check` proves each can still be reached.
- **The shapes** are `tools/zone_shapes.py`: land, chasms, water, hedges, banks and ground of any outline, for the same painter as before.
- **Secrets** are the same ones, cut into the new land by `tools/zone_pins.py --rehome <module>`. Counts only, never where.
- **Taking one back:** each zone is its own commit (its builder and its painted ground).

## Done
| Zone | What you'd tell a friend |
|---|---|
| **Eastern Plaguelands West** | The land has veins. The plague runs through it in glowing cracks from one sunken heart, and Stratholme's wall is burning along the whole top |
| **Eastern Plaguelands East** | A gash goes right through from the mountains to the sea, with a giant lying in it, ribs up over the edges |
| **Western Plaguelands North** | Three lines of trenches to walk through before you get to Hearthglen's hill, and nobody's in the middle one |
| **Western Plaguelands South** | A patchwork of hedged fields with a perfect dead circle burned round every cauldron |

## Next
The Badlands, the Searing Gorge and the Burning Steppes, then Mulgore, Desolace, Winterspring, the forests (Ashenvale, Azshara, Feralas,
Felwood, Stonetalon, Stranglethorn), Deadwind, the Wetlands, Silverpine, Hillsbrad, Arathi, Un'Goro, Silithus and the Barrens. The
starting zones go last.
