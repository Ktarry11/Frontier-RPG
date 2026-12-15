# The sea's ways through: entrance art sheet SE1 (copy-paste prompt)

Kyle, 14 Dec 2026: "Same with sea zone, we need this." Every swim between two sea zones (and the dive off
Pearlwatch's platform) was left bare on purpose ("a dive isn't a door", world/exit_frames.UNFRAMED), so 23 links
are a glowing tile in open water. This sheet gives each zone its own way through, matched to its water: the bright
shallows, the kelp, the holdfasts, the reef wall, the brine, the coral and the dark glow.

Attach as references: `ent_exit_coral_arch.png`, `ent_exit_coral_arch_b.png` and `ent_sea_cave.png` (the three sea
pieces drawn so far), for the style.

## SE1: 24 sea passages (6x4, 1536x1024)
```
Generate ONE sprite sheet image, 1536x1024, a 6 columns x 4 rows grid = 24 separate props (each cell 256x256). Flat pure #FF00FF magenta background everywhere. Each prop is centred in its own cell with a clear margin, not touching or overlapping its neighbours or the image edge. Painterly semi-realistic World of Warcraft Classic style matching the attached reference entrances, 3/4 top-down isometric view as used for a top-down RPG map, soft lighting from the top-left, soft dark outline, chunky readable shapes. These are UNDERWATER passages on the sea floor, vibrant and gorgeous, each clearly belonging to its own kind of water. No ground plane, no cast ground shadow, no water drawn around the prop, no bubbles floating off it, no text, no letters, no labels, no grid lines, no frames or borders, no people, no fish, no creatures. Avoid magenta or pink inside any prop (pinks lean coral-red or salmon).

EVERY prop is a way THROUGH something: it has one clear opening in its bottom-centre, facing the viewer (south), wide enough for a swimmer, roughly 3:2 wide. The opening is what the eye should land on, and through it you glimpse the next water (brighter, darker or a new colour). Row by row, left to right:

Row 1, the bright shallows:
1. DIVING PLATFORM DROP: the end of a weathered wooden diving platform seen from above, a rope ladder hanging down into clear turquoise water below it, a red-and-white striped buoy tied to the last post, light rippling on the planks
2. THE ANCHOR LINE UP: a heavy iron anchor half sunk in pale sand with its thick barnacled chain rising straight up into a bright shaft of sunlight, a small cork float tied partway up the chain, the way back to the surface
3. LAGOON MOUTH: a low arch of warm sandstone crusted with pale staghorn coral and sea grass, the gap showing deeper blue open reef beyond
4. REEF GAP BACK TO THE LAGOON: a wave-worn grey rock arch dotted with round brain corals and purple sea fans, the gap showing bright shallow turquoise water and white sand beyond
5. THE DROP-OFF: a cleft splitting a ridge of reef rock where the sea floor falls away, the first tall golden kelp fronds rising out of the darker water in the gap
6. CANOPY ARCH: two giant golden-green kelp stalks bending toward each other and twining at the top into a natural arch, dappled sunlight through the fronds, bright blue water through the gap

Row 2, the kelp and the holdfasts:
7. INTO THE KELP HALLS: a thick tunnel mouth in a wall of dense dark-green kelp, the stalks pressed together like a hedge, the opening dim and green
8. THE BELL POST: an arch of two barnacled timber posts with a crossbeam, a large green-bronze bell hanging from its middle, rope and kelp wound round the posts (the way to the bell-town of Bellmoor)
9. KELP HALL DOOR: towering kelp columns braided together into a tall pointed arch like a cathedral door, deep green and gold, a soft glow of sunlight through the top
10. DOWN TO THE HOLDFASTS: a narrow way between two massive kelp holdfasts, their root-like grips knotted over dark boulders, the gap leading down into shadow
11. HOLDFAST ARCH: an enormous tangled kelp holdfast arching over a gap, its brown root-grips clutching round grey stones, kelp stalks rising from its top, light green water through the gap
12. CLIFF FOOT GATE: a dark opening at the base of a rock cliff, half grown over by the grips of a giant holdfast, the gap showing deep blue open water and a wall of coral beyond

Row 3, the reef wall, the brine and the coral:
13. LEDGE CRACK: a tall crack in a sheer underwater reef cliff, the edges crusted with orange and yellow sponges and tube sponges, kelp swaying at its foot
14. CORAL WINDOW: an opening through the reef wall framed thickly in bright coral of every colour (red, orange, gold, violet, teal), the gap showing a sunlit coral garden beyond
15. INTO THE BRINE: a jagged crevice in dark rock crusted with thick white salt and mineral crystals, a shimmering heavy haze hanging in the gap, the water beyond darker and greenish
16. BRINE GATE: a rock arch caked in white and ochre salt, small mineral chimneys standing beside it, a still mirror-like brine pool edge at its foot, the gap showing blue reef water
17. PILLAR CORALS: tall pillar corals and branching elkhorn corals leaning together to form an arch, cream, gold and lilac, small sea fans at the base
18. LANTERN CORAL ARCH: a coral arch hung with small glass floats and lanterns on knotted lines, each lantern glowing warm amber (the way to the lantern town of Tidelight)

Row 4, the glow and the dark:
19. THE DIMMING GATE: a coral arch whose colours fade from bright on one side to dark on the other, the first glowing blue anemones growing on its dark side, the gap showing deep blue-black water
20. GLOW RING: a ring of bioluminescent tube worms and glowing anemones in cyan, violet and soft green forming an arch on a dark seabed rock, the gap glowing faintly
21. THE VIGIL MARKER: a ring of carved pearl-white stone standing upright, smooth and ancient, a single small lantern of cold white light hung at its top, faint pale runes worn into the stone (the way to the vigil town of Lastglow)
22. TRENCH EDGE: the lip of a deep sea trench, a rough downward ramp of black rock disappearing into darkness, flanked by two stalks topped with glowing angler-like lures of cold blue light
23. LASTGLOW GATE: a tall arch of pale pearl-white carved stone hung with three small cold-glowing lanterns, the stone smooth and old, dark blue water and faint glowing plains through the gap
24. DEEP ROCK ARCH: a plain arch of dark basalt rock with a few strands of black kelp and small pale barnacles, a spare way through for any deep water
```

Cells in order (written to `assets/tiles/cave_entrances/`):
`ent_sea_dive_platform`, `ent_sea_anchor_line`, `ent_sea_lagoon_mouth`, `ent_sea_reef_gap`, `ent_sea_drop_off`,
`ent_sea_canopy_arch`, `ent_sea_kelp_tunnel`, `ent_sea_bell_post`, `ent_sea_kelp_hall_door`, `ent_sea_holdfast_way`,
`ent_sea_holdfast_arch`, `ent_sea_cliff_foot`, `ent_sea_ledge_crack`, `ent_sea_coral_window`, `ent_sea_brine_crevice`,
`ent_sea_brine_gate`, `ent_sea_pillar_corals`, `ent_sea_lantern_coral`, `ent_sea_dimming_gate`, `ent_sea_glow_ring`,
`ent_sea_vigil_marker`, `ent_sea_trench_edge`, `ent_sea_lastglow_gate`, `ent_sea_deep_arch`.

Where each goes (world/exit_frames.PAIRS, once sliced; the swims leave world/exit_frames.UNFRAMED):

| Link | Piece |
|---|---|
| Pearlwatch -> The Pearl Lagoon | dive_platform |
| The Pearl Lagoon -> Pearlwatch | anchor_line |
| The Pearl Lagoon -> The Outer Reef | lagoon_mouth |
| The Outer Reef -> The Pearl Lagoon | reef_gap |
| The Outer Reef -> The Sunlit Canopy | drop_off |
| The Sunlit Canopy -> The Outer Reef | canopy_arch |
| The Sunlit Canopy -> Bellmoor | bell_post |
| The Sunlit Canopy -> The Kelp Halls | kelp_tunnel |
| The Kelp Halls -> The Sunlit Canopy | kelp_hall_door |
| The Kelp Halls -> The Holdfasts | holdfast_way |
| The Holdfasts -> The Kelp Halls | holdfast_arch |
| The Holdfasts -> The Reef Wall | cliff_foot |
| The Reef Wall -> The Holdfasts | ledge_crack |
| The Reef Wall -> The Coral Gardens | coral_window |
| The Reef Wall -> The Brine Marches | brine_crevice |
| The Brine Marches -> The Reef Wall | brine_gate |
| The Coral Gardens -> The Reef Wall | pillar_corals |
| The Coral Gardens -> Tidelight | lantern_coral |
| The Coral Gardens -> The Glow Plains | dimming_gate |
| The Glow Plains -> The Coral Gardens | glow_ring |
| The Glow Plains -> Lastglow | vigil_marker |
| The Glow Plains -> The Lantern Trench | trench_edge |
| Lastglow -> The Glow Plains | lastglow_gate |
| (spare) | deep_arch |
