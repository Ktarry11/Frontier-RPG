> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# Aetherian men 1-5: 8-frame walk prompts

Kyle, 28 Nov 2026: "Can you give me prompts and male 1-5 sprites for our aetherians so i can get walking frames."

Today Aetherians 4 and 5 walk in all four directions with 3 frames. Aetherians 1 to 3 only walk front and back, because
their side row came back cut off at the knees. These sheets replace all of them with the 8-frame cycle
(`claude/walk_cycle_8frame_prompts.md`).

**One character per image. Attach that character's reference strip** (`aetherian_pN_reference.png`). Each strip shows
him standing facing down, up, right and left, on magenta.

## The prompt (the same for all five; swap in his line at the end)

```
Generate ONE sprite sheet image, 2048x2048, a grid of 8 columns x 4 rows = 32 cells, each cell 256 wide and 512 tall. Flat pure #FF00FF magenta background everywhere. Every cell shows the SAME character as the attached reference strip, redrawn EXACTLY: same face, hair, skin, glowing eyes, crystals, build, clothes, colours, proportions and painterly semi-realistic WoW Classic style. Only the pose changes.

Rows: row 1 = walking DOWN, facing the viewer. Row 2 = walking UP, facing away, we see their back. Row 3 = walking RIGHT, side view. Row 4 = walking LEFT, side view, drawn facing left (not a flipped copy), so anything worn on one side stays on that side.

Columns are one 8-frame walk cycle, read left to right:
1. right foot forward, heel just touching the ground, legs at their widest, left arm swung forward, right arm swung back
2. weight dropping onto the right leg, right knee bent, body at its lowest
3. left leg passing under the body with the left foot lifted clearly off the ground and the left knee raised, right leg straight, body rising
4. pushing off the right toes, left leg swinging forward, body at its highest
5. left foot forward, heel just touching, legs at their widest, right arm swung forward, left arm swung back
6. weight dropping onto the left leg, left knee bent, body at its lowest
7. right leg passing under the body with the right foot lifted clearly off the ground and the right knee raised, left leg straight, body rising
8. pushing off the left toes, right leg swinging forward, body at its highest

EXAGGERATE the motion so every frame is clearly different, like classic game sprite animation, not a subtle realistic walk. A confident, upright walking pace, not running; Aetherians are tall, slender and carry themselves proudly.
Front and back views (rows 1 and 2): in the passing frames one foot is visibly lifted off the ground, higher than the planted foot, with the knee bent; the hips tilt toward the planted leg; the shoulders counter-rotate; the arms swing clearly forward and back away from the body in every frame.
Side views (rows 3 and 4): a wide stride on the contact frames (columns 1 and 5) with the legs well apart; a clear knee lift on the passing frames (columns 3 and 7); the arms swing well away from the body, forward and back, opposite to the legs; the body rises and falls visibly.
No two neighbouring frames may look the same. The crystals growing from his head and body never move, change size or swap sides.

THE WHOLE FIGURE, HEAD TO BOOTS, must fit inside every cell, including the side views: nothing cut off at the knees, the feet or the crystal crown. Every figure is the same height when standing upright and the same scale in every cell, centred, feet on the same baseline near the bottom of the cell, with a wide margin so nothing touches the cell edges or a neighbour. Consistent soft lighting from the top-left in every frame. No ground, no shadow, no text, no labels, no numbers, no grid lines, no frames. Never use magenta or pink on the character.

The character: [paste his line from below]
```

## Each man's line

1. **aetherian_p1:** A tall Aetherian man with pale blue-grey skin, short silver-white hair swept back, luminous pale-blue eyes, small blue crystals growing along his brow and cheekbones and a crown of crystal points on his head, a proud, strikingly handsome face; a long-sleeved white and gold tunic to mid-thigh with a high collar, a slim gold belt, fitted grey trousers, soft white boots.
2. **aetherian_p2:** A tall Aetherian man with warm bronze skin, a shaved head, luminous gold eyes, a ridge of small amber crystals along the top of his skull and on the backs of both hands, a strong, very handsome face; a royal blue tunic with gold filigree at the hem, a white sash, dark trousers, bronze-buckled boots.
3. **aetherian_p3:** A tall Aetherian man with pale blue-grey skin, long straight black hair tied low at the neck, luminous violet eyes, a cluster of violet crystals on ONE shoulder only (keep it on the same shoulder as the reference in every view), a calm, beautiful face; a fitted grey-white scholar's coat cut at the hip over a dark shirt, a belt of bronze rings, dark trousers, boots.
4. **aetherian_p4:** A tall Aetherian man with bronze skin, short copper-red hair, luminous sky-blue eyes, thin lines of blue crystal tracing his jaw and neck, an open, very handsome young face; a sleeveless white and sky-blue tunic, a bronze bracer on each forearm, white trousers, sandals.
5. **aetherian_p5:** A tall, older Aetherian man with pale blue-grey skin, a short white beard and white hair to his shoulders, luminous pale-gold eyes, larger crystals crowning his brow like a circlet, a severe, handsome face; a deep blue tunic with a gold-embroidered collar, a short white mantle over the shoulders, grey trousers, boots.

## If it drifts

- **Aetherians 1 to 3 lost their side row last time** (cut off at the knees). If that happens again, split them: down and
  up on one image, right and left on another, each 2048 x 1024, 8 columns x 2 rows. Change the grid line to match.
- **If the left row won't draw properly**, drop it ("8 columns x 3 rows", 2048 x 1536), and the slicer will mirror right
  into left. That's fine for 1, 2, 4 and 5. Aetherian 3's one-shoulder crystals would swap sides in a mirror, so
  he needs a drawn left row.
- **Start with aetherian_p3** as the test: he's the hardest, with the one-sided crystals and the long hair. If he holds
  together, the others will.

## When they come in

They go in the same way as the other 8-frame sheets: slice each into `walk_<dir>_1..8.png` in
`assets/npcs/aetherian/aetherian_pN/`, and keep the standing `down/up/right/left.png` as they are.
