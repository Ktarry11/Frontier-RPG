> **ARCHIVED 5 Dec 2026:** every sheet in it is delivered and in the game (docs/art_status.md). Kept as a record; not current.

# Trait icons: sheet T5 (the twelve newest recruits)

Kyle, 29 Nov 2026: "bro none of the new characters have character trait icons??" Twelve recruits from the last two
recruit batches got their personal kits without an icon pass: Pedro Alves, Marcelo Ibanez, Hugo Lindqvist, Matthias
Kruger, Andres Villalobos, Nadim Saab, Florian Weber, Valeria Sanz, Ines Calderon, Lukas Brenner, Rafael Mendes and
Samir Haddadin. That's 36 traits, three each, and every other kit in `data/npcs/personal_kits.json` has its full set.
Each icon comes from the line in the recruit's profile the trait was built from, as in T1-T4
(`docs/archive/trait_and_sworn_icon_prompts.md`).

Attach two or three existing trait icons as the style reference (any of `assets/icons/abilities/personal_adrian_*.png`
or `personal_alonso_*.png`). These are traits, not Sworn skills, so no gold ring.

## SHEET T5: 36 icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, and no real or recognisable person's face; people are shown from behind, in silhouette, or by their hands.

Icons, row by row, left to right:
Row 1: 1 one extra steaming coffee cup set down at the end of a row of cups on a worn cafe counter, green healing steam; 2 a battered wooden stool pulled out from a counter, a soft green glow on its seat; 3 a clay teapot pouring into a cup, slow spirals of healing steam rising; 4 a big knuckle rapping on cracked plaster, glowing rings showing the hollow behind it; 5 a sledgehammer smashing through a brick wall in a burst of dust and rubble; 6 a sweat-soaked work glove gripping a hammer handle, a red rage aura.
Row 2: 7 a goalkeeper's gloved hands catching a glowing ball, a ring of force bursting out; 8 four shields locking into a line in front of a goal net, steady blue light; 9 broad armoured shoulders seen from behind rolling back, the plate glinting; 10 a gloved hand resting on dark earth as a skeletal hand rises beside it, pale green light; 11 a skeleton on a museum stand, glowing lines tracing how it walked; 12 a bolt of pale grave-cold light that turns warm gold where it lands.
Row 3: 13 a calm raised open palm wreathed in fel-green fire, a snarling shape halting before it; 14 a dark stairwell lit by red emergency light, a lone figure braced at the top step; 15 a chain leash slipping loose from an armoured gauntlet, fel-green fire licking out; 16 a medic's hand pressing a glowing tag onto a stretcher, quick orange light; 17 a small flame cupped in two hands turning into soft green healing light; 18 hands tying off a bandage dressing on a forearm, a bright glow at the final knot.
Row 4: 19 a lockpick in a keyhole, one tumbler pin glowing with a rune; 20 a figure stepping through a thin rift of blue starry space, half here and half there; 21 an old brass padlock with a glowing rune on every tumbler, the shackle springing; 22 an old desk telephone beside a lamp at night, calm violet light; 23 whispering violet shadow tendrils spilling from a silhouette's lips into the dark; 24 a telephone handset glowing with warm gold light breaking through violet shadow.
Row 5: 25 green shoots sprouting from cracked flagstones in a sunlit cathedral courtyard, healing glow; 26 garden shears snipping a withered thorny vine away, green light; 27 white orange blossom on a branch in golden spring light, petals drifting; 28 a lone figure planted on a snowy slope before a rolling avalanche, a silver starlit shield; 29 bright moonlight glittering across a snowfield at night under stars; 30 a rescue sled pulled down a dark mountain by the beam of a headlamp.
Row 6: 31 a small racing drone built from mismatched scrap parts, propellers glowing; 32 a drone banking hard through a glowing race gate, light trails looping behind it; 33 drone propellers spinning in a blur, orange streaks of speed; 34 storm winds holding a ring of small cloud shapes circling in a stack, crackling stormlight; 35 a sideways gust of storm wind slamming across a field, grass flattened and lightning behind; 36 a line of runway lights cutting a clear path through a storm.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=personal_pedro_one_more_cup,personal_pedro_sit_down_when_you_re_hurt,personal_pedro_rest_and_a_good_tea,personal_marcelo_knocks_to_hear_what_s_inside,personal_marcelo_that_one_s_coming_down,personal_marcelo_too_tired_to_think,personal_hugo_mine,personal_hugo_organising_the_back_four,personal_hugo_rolls_his_shoulders,personal_matthias_asks_first,personal_matthias_a_skeleton_is_a_story,personal_matthias_speaks_up_for_the_living,personal_andres_not_up_for_debate,personal_andres_held_the_stairwell,personal_andres_off_the_leash_just_enough,personal_nadim_triage,personal_nadim_mends_instead_of_burns,personal_nadim_finishing_the_dressing,personal_florian_finds_the_weak_pin,personal_florian_half_a_second_through_space,personal_florian_narrating_the_lock,personal_valeria_keeping_them_company,personal_valeria_the_whispers_turned_outward,personal_valeria_until_the_caller_laughs,personal_ines_something_grows_out_of_every_one,personal_ines_cutting_back,personal_ines_orange_blossom_in_april,personal_lukas_closed_slope,personal_lukas_moonlight_on_the_snow,personal_lukas_fetching_people_off_the_mountain,personal_rafael_made_of_scrap,personal_rafael_lap_after_lap,personal_rafael_full_throttle,personal_samir_holding_pattern,personal_samir_crosswind,personal_samir_cleared_for_approach`.

The order follows the kit file: Pedro (1-3), Marcelo (4-6), Hugo (7-9), Matthias (10-12), Andres (13-15), Nadim (16-18),
Florian (19-21), Valeria (22-24), Ines (25-27), Lukas (28-30), Rafael (31-33), Samir (34-36).
