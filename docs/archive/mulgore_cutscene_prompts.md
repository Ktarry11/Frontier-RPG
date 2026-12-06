> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# Mulgore cutscene: the Lookout (Act 2)

The Lookout (Keiko Arai, `mq2_the_lookout`) sends you to the ledge that runs furthest out over the chasm, on the Torn
Edge of the Quillboar Ground. The first time you step onto it while the quest is open, this plays
(`world/cutscenes.py`, `mulgore_lookout`). Until these four frames exist, the trigger stays armed and the quest still
completes on the ledge.

Four paintings at 1536x1024, the same size as the Crown's. Paste each prompt as its own image, attaching the earlier
ones from this set as style references from the second on. The frames save to
`assets/ui/cutscenes/mulgore_lookout/` as `ml1_the_ledge.png`, `ml2_the_chasm.png`, `ml3_bloodhoof_fires.png` and
`ml4_the_bluffs.png`.

**The Horn's ceiling holds here too:** nothing in the frames shows Torvah, a horn, a daughter, or anything on the
bluffs beyond their shape and the light on them.

## ml1: the ledge
```
Generate ONE wide painting, 1536x1024. Painterly semi-realistic fantasy art in the style of a World of Warcraft loading screen or in-game cinematic still: rich detail, soft painted edges, dramatic light. No text, no logo, no watermark, no frame, no people or hands in the picture, no pink or magenta anywhere. A narrow tongue of red rock and blood-red grass running out over a vast dark void, seen from behind and a little above, the way a traveller would see it walking out onto it. The grass on the ledge is crimson and wet-looking, with pale thorny growths and small bone-like protrusions pushing up through it. The sky is black and deep red under a total eclipse: a black disc ringed with a thin burning red-gold corona hangs high in the sky, and the only light is that red rim-light and a dull glow rising from somewhere far below. Wisps of dark mist pour over the lip of the ledge into the void. The far side of the void is lost in haze. Mood: lonely, ominous, vast.
```

## ml2: the chasm
```
Generate ONE wide painting, 1536x1024, the same scene, style and eclipse lighting as the attached picture. No people or hands in the picture, no text, no logo, no frame, no pink or magenta anywhere. Now looking straight out and down from the end of the ledge into the chasm itself: an enormous rift torn through grassland plains, its walls sheer red rock that turns into strange layered crystal and twisted rock further down, as if two different lands had been torn and fused together. Shards of pale violet crystal stick out of the walls and glow faintly. Chunks of earth and rock float motionless in the air above the rift, some with red grass still on them. Far, far below, a dim violet-red glow, with no bottom visible. Mood: wrongness, awe.
```

## ml3: Bloodhoof's fires
```
Generate ONE wide painting, 1536x1024, the same style and eclipse lighting as the attached pictures. No people or hands in the picture, no text, no logo, no frame, no pink or magenta anywhere. Looking across the chasm to its far side: on rolling dark plains beyond the rift, a ruined tauren village of large hide tents and wooden longhouses on a low rise, many of them burnt or collapsed, a tall carved wooden totem pole leaning at its centre. Sickly green-orange fires burn among the ruins, and their light throws long shadows. Hulking horned demonic silhouettes stand between the fires, too far away to see clearly, with small glowing eyes. Red mist drifts between the chasm and the village. Mood: a place worth taking back, and held by something terrible.
```

## ml4: the bluffs
```
Generate ONE wide painting, 1536x1024, the same style and eclipse lighting as the attached pictures. No people or hands in the picture, no text, no logo, no frame, no pink or magenta anywhere. The camera tilts up beyond the ruined village to the horizon: four colossal flat-topped mesas rise out of the plains far in the distance, their tops linked by long rope bridges, black against the burning red corona of the eclipse. The mesas look wrong, swollen and heavy, their cliffs partly grown over with dark red flesh-like masses, veins and pale bone ridges instead of clean stone, with faint red light pulsing from cracks in them. The eclipse hangs directly above the tallest mesa. Mood: the goal, impossibly far away and corrupted, final shot of the scene.
```
