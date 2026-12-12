# Town goods: icon sheet (TI1)

The town's goods (world/town/economy.py) are on stand-in icons copied from a plank, a whetstone, a cloth bolt, an iron bar and a crystal. This sheet replaces them: slice it into `assets/gathering_nodes/reagents/`, named for each good, and the new files simply take the stand-ins' place (no code change).

Six icons, so they're drawn big and simple: a 3 x 2 grid.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| TI1 | 6 town material icons | 1536x1024 | 3 x 2 (512) | magenta |

**References to attach:**
- `assets/gathering_nodes/planks/plank_softpine.png`
- `assets/gathering_nodes/reagents/frontier_mark.png`

```
Generate ONE sprite sheet image, 1536x1024, a 3 columns x 2 rows grid = 6 separate game icons (each cell 512x512). Flat pure #FF00FF magenta background everywhere. Each icon is ONE single object or small bundle, centred in its own cell with a WIDE empty margin on every side: nothing touches a neighbour or the image edge. Painterly semi-realistic WoW Classic inventory-icon style for crafting materials, matching the attached references: strong readable silhouette, soft dark outline, chunky simple shapes, soft lighting from the top-left, a slight 3/4 view. No hands, no text, no labels, no numbers, no grid lines, no frames, no borders, no ground, no cast shadow. No magenta or pink inside any icon. Each must be instantly different from the others in shape and colour.

Row 1, left to right:
1 TIMBER: three thick rough-sawn wooden beams stacked crosswise and tied with a loop of rope, warm brown wood with visible grain and bark edges.
2 STONE: a small neat pile of squared grey fieldstone blocks, chisel marks on the faces, one block with a little moss.
3 CLOTH: a thick folded bundle of heavy cream canvas tied with twine, a corner of rough brown sacking showing underneath.

Row 2, left to right:
4 IRON FITTINGS: a small heap of dark iron hardware: a door hinge, a curved bracket, a ring and a handful of square nails, a little rust on the edges.
5 CHARTED FRAGMENT: a jagged shard of pale glassy crystal, with faint glowing gold lines on it like a tiny piece of map, a soft violet light at its broken edge.
6 BUILDING PERMIT (spare, for later): a rolled sheet of tan parchment sealed with a plain brown wax seal and tied with red string.
```

Slice order: `town_timber`, `town_stone`, `town_cloth`, `town_iron`, `charted_fragment`, `town_permit` → `assets/gathering_nodes/reagents/`.
