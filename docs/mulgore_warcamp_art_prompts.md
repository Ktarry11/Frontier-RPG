# Mulgore's war camp: art prompt (sheet MW1)

Kyle, 30 Nov 2026: "if you need props, lets do this right". Eclipsed Taurajo is Camp Taurajo's own layout and buildings
(docs/mulgore_brief.md), so most of it is already drawn, and so is a good part of a war camp: the map table
(`dw_map_table`), the great pyre (`dw_great_pyre`), the infirmary and cots (`dw_infirmary`, `mg_dream_cot`), the siege
workshop (`orc_siege_workshop`), the body cart (`dw_body_cart`), the tauren palisade and gatehouse, and the delegation
tents for Orgrimmar (`command_war_tent`), the Forsaken (`ek_forsaken_field_tent`), the Aetherians
(`ae_field_pavilion`) and the Sunreach Conclave (`be_command_tent`).

This sheet is only what's missing: the other five delegations' tents, the wall pieces the defence needs, the five
allies' own kit, the dead, and the Sunreach portal.

| Sheet | What | Image | Grid (cell) | Key |
|---|---|---|---|---|
| MW1 | 24 war-camp props: 6 tents, 6 wall and gate pieces, 6 allies' kit, 6 for the dead and the portal | 2048x1366 | 6 x 4 (about 341 x 341) | magenta |

Paint everything in plain daylight colours. Eclipsed Taurajo's dark red eclipse grade is baked over the whole town, so
a prop painted already dark would go muddy.

Paste the block below and nothing else.

---

## SHEET MW1: MULGORE'S WAR CAMP (paste this whole block)

Generate ONE sprite sheet image, 2048x1366, a 6 columns x 4 rows grid = 24 separate props (each cell about 341x341).
Flat pure #FF00FF magenta background everywhere. Each prop is centred in its own cell with a wide margin, not touching
or overlapping its neighbours or the image edge. Painterly semi-realistic World of Warcraft Classic style, 3/4 top-down
view as used for a top-down RPG map, consistent soft lighting from the top-left, plain daylight colours, soft dark
outline, chunky readable shapes. No ground plane, no cast ground shadow, no text, no letters, no numbers, no labels, no
grid lines, no frames or borders, no people or creatures. Never use magenta or pink anywhere on a prop.

Setting: a tauren war camp on the dusty red plains of Mulgore, where many peoples have gathered to retake a fallen city.
Tauren build with hide, timber, bone, kodo tusks, painted totems, ochre and red. The camp is grim and makeshift, not
festive: patched cloth, worn rope, scorch marks, mud.

Row 1, delegation tents (each a large field tent you could walk into, door facing the camera):
1. THE LIQUIDATORS, humans from our world who contain a dangerous rupture: a big olive drab canvas field tent of our
   world's military surplus kind, patched with tauren hide, guy ropes staked into the dirt, a hand-painted yellow and
   black warning symbol on a board by the door (a symbol only, no letters), dented metal cases stacked outside
2. THE ORDER OF THE PALE FLAME, a stern order of knights: a tall cream and grey canvas pavilion on stout poles, grey
   stone weights on the ropes, a long cream banner with a single pale golden flame on it, a small iron brazier by the
   door
3. THE WAKENED, people who woke beside an enchanted lake: a timber-framed tent of undyed linen with a thatched peak, a
   blue banner bearing a single open eye, a lantern of soft blue light, wildflowers in a pot by the door
4. THE ARGENT DAWN, crusaders against the undead: a white and pale silver pavilion trimmed in deep blue, a silver
   sunrise emblem on its front, a small rack of polished silver-tipped spears beside it
5. THE EMERALD RECLAMATION, night elf druids who heal a poisoned forest: a tent whose frame is living curved wood still
   in leaf, a canopy of deep green and violet cloth, moss on the frame, a clay pot holding one small healthy green
   sapling by the door
6. THE TAUREN BRAVES, a war-captain's tent: a large tent of dark kodo hide painted with red ochre handprints and a
   bull's head, a war totem with feathers beside the door, a heavy shield and a great axe leaning against it

Row 2, the wall and the roads out:
7. a tauren war gate facing the camera with a clear walkable opening in the middle at ground level: two tall timber
   posts capped with huge curved kodo tusks, a crossbeam hung with red and black war cloth, a brazier burning at each
   foot
8. a tauren waystone gate facing the camera with a clear walkable opening in the middle: two painted standing stones,
   a rope slung between them hung with kodo skulls and red cloth strips, a warning that the road beyond is not safe
9. a straight section of tauren palisade of sharpened logs lashed with rope, with a wooden fighting platform built
   along its back and a short ladder up to it, so defenders can stand on it
10. a square timber corner tower in the same tauren palisade, a little taller, a hide roof, a war horn hanging on a post
11. a section of the same tauren palisade broken through: logs snapped and scorched, some fallen outward, a ragged gap
   in the middle
12. a barricade across a trail made of crossed sharpened logs pointing outward, lashed with rope, with a hide shield
   tied to it

Row 3, the allies' own kit:
13. a half-built Aetherian siege engine on a rough wooden frame: a long bronze arm, crystal-studded bronze fittings
   glowing faintly sky-blue, loose parts and coils of rope, plainly unfinished
14. an Aetherian engineer's workbench: pale wood and bronze, small gears, crystal shards, brass tools, a drawing
   pinned under a stone (lines only, no writing)
15. instruments from our world: a battered metal field case standing open with dial gauges inside, a cable running to a
   tripod holding a long metal probe, a wristwatch hung on the tripod
16. a low curved wall of stacked canvas sandbags of our world's kind, a little torn and dusty
17. a small Argent field altar: a white cloth over a wooden crate, a silver sunrise emblem standing on it, two candles,
   a worn prayer book
18. a soldier's bedroll on the ground beside a wooden footlocker, a candle burning on the locker next to a folded letter
   and a pencil (the letter shows no readable writing)

Row 4, the dead and the portal:
19. a low wooden bier holding a shrouded tauren body under undyed cloth, a small drum and a feather laid on top
20. a tauren totem pole draped in black mourning cloth, red handprints painted on it, burnt-down candles at its foot
21. a tall iron brazier on a tauren tripod of bones and timber, burning a deep red fire with black smoke
22. a smouldering heap of burnt flesh and bone on a ring of stones, the remains of something that should have stayed
   dead, wisps of dark smoke
23. a great ring of crimson and gold stone carved with elven runes, standing upright on a stone base, wrapped in
   wooden scaffolding, NOT lit, the inside of the ring empty and clear
24. the same crimson and gold stone ring finished, scaffolding gone, its inside filled with a swirling portal of gold
   and green light

Keep every prop fully separated in its own cell. Before you finish, check that there are 24 different props, each
standing alone in its own cell on flat magenta.

---

## Slicing map

`python3 tools/slice_building_sheet.py mulgore_warcamp assets/sheets/sheet_MW1_mulgore_warcamp.png` (Kyle's sheet, kept in the repo so it can't be lost again). Everything goes to `assets/buildings/`, except
the two `ent_` road gates, which go to `assets/tiles/cave_entrances/` where `world/exit_frames.py` looks for gate art.

| # | File | Used for |
|---|---|---|
| 1-5 | mw_liquidator_tent, mw_pale_flame_tent, mw_wakened_tent, mw_argent_tent, mw_emerald_tent | the five delegations with no tent yet (Halyna Bondar, Rory Callahan, Ingrid Sandvik, Eligor Dawnbringer, Aelyra Moonbough) |
| 6 | mw_braves_war_tent | Hakan Duskhorn's braves, beside Longtread's roundhouse |
| 7 | ent_gate_mulgore_eclipse | Eclipsed Taurajo's west gate, out to the quillboar ground |
| 8 | ent_gate_mulgore_waystone | Camp Taurajo's west edge, the walk into Mulgore (level 60) |
| 9-10 | mw_palisade_platform, mw_palisade_tower | the west wall, where the Act 1 defence is fought |
| 11 | mw_palisade_breach | the wall after the defence |
| 12 | mw_log_barricade | the old north and south trails, closed |
| 13-14 | mw_siege_engine_frame, mw_engineer_bench | Ottavin Serrane's corner |
| 15-16 | mw_rift_instruments, mw_sandbag_wall | Sasha Moroz's crew, and Liquidator dressing on the quillboar ground |
| 17 | mw_argent_altar | Brother Bertrand Ashford |
| 18 | mw_letter_bedroll | Danny Whitlock and his letter |
| 19-20 | mw_shrouded_bier, mw_mourning_totem | the pyre circle |
| 21 | mw_eclipse_brazier | light through the camp |
| 22 | mw_risen_pyre | where the camp burns the Risen |
| 23-24 | mw_sunreach_portal_unlit, mw_sunreach_portal_lit | Velanthe's portal to Bloodhoof, unlit and then lit (when it lights is still to be decided) |
