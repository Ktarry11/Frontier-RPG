# CoA batch 2 and 3: spell and talent icons (three sheets)

Kyle, 28 Nov 2026: the CoA spec work added 67 spells and 15 talents that have no art yet. Until the art exists,
the spell bar and the talent tree show a plain square for each one. The talent unlock nodes already point at
their spell's icon, so each spell icon also fills its tree node.

Attach two or three existing CoA spell icons as the style reference, for example any of
`assets/icons/abilities/starcaller_*.png` or `sun_cleric_*.png`. These are full-bleed painted ability icons with
one subject, strong light and a dark frame.

Each sheet is cut up by `tools/asset_pipeline/slice_ability_icons.py`; the command is under each block.

## SHEET C1: 36 spell icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no recognisable character from any game or film, and no real person's face; people are shown from behind, in silhouette, or by their hands.

Icons, row by row, left to right:
Row 1: 1 a single skeletal finger pointing, a crimson-black bolt of death leaping from it; 2 a figure rising in a crimson blood trance, a red halo behind; 3 a bitter red tonic in a corked vial, fizzing with speed lines; 4 a chaotic burst of mismatched arcane shards, purple and teal; 5 a glowing hand offering a ribbon of golden timeway light; 6 a cloak crackling with blue storm sparks wrapped round shoulders.
Row 2: 7 a tower shield slamming forward with a dust shockwave; 8 a fortified shield wall glowing steel blue, rivets bright; 9 a sword strike with golden rallying light streaming behind it; 10 a raised shield driving a crushing blow, sparks spraying; 11 a lute with arcane notes swirling into a dragon's skull silhouette; 12 a tall banner snapping in the wind, swift golden streaks round it.
Row 3: 13 a rotting green-black corpse fog seeping out of cracked earth; 14 a bolt of dark violet lich magic with a frost-white core; 15 a bubbling plague bomb flask mid-throw, green smoke trailing; 16 a chain of jagged frost links lashing forward, icy mist; 17 a glacial ward of pale blue ice plates round a raised palm; 18 an explosive sphere of flame bursting, molten fragments.
Row 4: 19 a glowing fire brand seared onto dark stone, embers; 20 a robed caster's silhouette inside a pillar of white-hot flame; 21 wildfire racing across dry ground in a ring; 22 a gout of dragonfire breath, orange and gold, scales at the edge of frame; 23 a burning sigil about to detonate, cracks of fire spreading; 24 a pale ghostly shroud of swirling souls round a hooded figure.
Row 5: 25 a great scythe in a spinning arc, a circle of blurred steel; 26 a shadowy claw flaying a ribbon of soul light; 27 a spear made of howling spirit faces flying forward; 28 a frost rune glowing on the ground under a burst of ice; 29 a cascade of arcane runes falling like a waterfall onto a target; 30 a rune mark on a target cracking and bursting with frost.
Row 6: 31 a calm eye with runes orbiting it in a bright arcane ring; 32 a flurry of glowing blade afterimages striking at once; 33 a sword whose edge splits light into a prism rainbow; 34 a curved blade glowing with moonlight, a crescent trail; 35 a shield covered in a blanket of small bright stars; 36 a glowing white mandate crest with a sharp crit star burst.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=bloodmage_finger_of_death,bloodmage_apotheosis,bloodmage_surging_tonic,chronomancer_discordant_blast,chronomancer_gift_of_the_timeways,chronomancer_stormcloak,guardian_bastion_slam,guardian_fortified_bulwark,guardian_motivating_strike,guardian_press_the_attack,guardian_ballad_of_the_dragonslayer,guardian_banner_of_swiftness,necromancer_noxious_corpserot,necromancer_lich_bolt,necromancer_plaguebomb,necromancer_soulfreeze,necromancer_frigid_ward,pyromancer_firebomb,pyromancer_scalding_brand,pyromancer_flames_of_the_firelord,pyromancer_wildfire,pyromancer_dragonfire,pyromancer_burning_brand,reaper_soulshroud,reaper_cull,reaper_corporeal_flay,reaper_soulspear,runemaster_glacial_rune,runemaster_runed_cascade,runemaster_alteration,runemaster_ley_focus,runemaster_spellblades,runemaster_prismatic_blade,starcaller_moonblade,starcaller_blanket_of_stars,starcaller_shadowsongs_mandate`.

## SHEET C2: 31 spell icons and 5 talent icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no recognisable character from any game or film, and no real person's face; people are shown from behind, in silhouette, or by their hands.

Icons, row by row, left to right:
Row 1: 1 an astral flare falling from a starry sky as a violet comet; 2 a whip of swift blue water lashing forward with frost spray; 3 a shimmering bubble of sea water round a raised hand, coral and foam; 4 a small glowing pool of healing moonwater with ripples; 5 a beam of brilliant sunlight striking down in a flash; 6 warm golden sunrays embracing a circle of silhouettes.
Row 2: 7 a sun disc rising over raised hands, a column of healing light; 8 a figure kneeling in prayer with a sunburst behind; 9 a radiant celestial shield of light petals; 10 a winged spear of holy light striking down into a crowd of shadows; 11 a figure bursting with waves of holy light rings; 12 a mending ward of gold light bound round a wounded arm.
Row 3: 13 a corroding green acid splash eating into armour plate; 14 a bubbling pool of toxic green sludge; 15 a drop of dark red lifeblood glowing inside a spider silhouette; 16 a snake fang dripping glowing violet venom; 17 a web of glowing green silk wrapped round a struggling shape; 18 green and gold light linking several hands in unity.
Row 4: 19 a carved voodoo ward totem spitting fire; 20 a thrown bottle of shimmering arcane brew, violet splash; 21 a soothing juju charm of feathers and beads glowing soft green; 22 a vine of green life spiralling up a forearm; 23 panther claws slashing in shadowy purple streaks; 24 a hexed fist striking, a bat-winged purple sigil on impact.
Row 5: 25 a blood-red contract with a skull wax seal and coins; 26 a cage of crackling blue lightning round a raised staff; 27 a slow, enormous bolt of storm energy rumbling forward; 28 a figure surfing a gust of wind on a glowing air current; 29 a battery cell sliding into a brass socket, sparks of blue mana; 30 two linked hands with electric arcs passing between them.
Row 6: 31 a huge mechanical boot stomping the ground, a crack and dust ring; 32 rippling rings of spirit light spreading across still water; 33 a gentle green-gold healing glow restoring a cracked crystal; 34 a vampiric wraith of shadow rising from a hooded figure; 35 a goblet drinking in swirling dark soul mist; 36 a crusader's blade striking with a decisive golden flash.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=starcaller_astral_flare,starcaller_tide_lash,starcaller_aegis_of_neptulon,starcaller_pond,sun_cleric_flash,sun_cleric_solar_embrace,sun_cleric_solar_invocation_ascension,sun_cleric_solar_prayer,sun_cleric_celestial_protection,sun_cleric_angels_calling,sun_cleric_radiance,templar_mend_ward,venomancer_corrosion,venomancer_toxic_sludge,venomancer_lifeblood,venomancer_venoxis_fang,venomancer_web_wrap,venomancer_unity,witch_doctor_voodoo_ward,witch_doctor_arcane_brew,witch_doctor_soothing_juju,witch_doctor_revitalize,witch_doctor_rage_of_bethekk,witch_doctor_hexing_strike,witch_doctor_strike_a_deal,stormbringer_lightning_cage,stormbringer_megawatt_missile,stormbringer_windsurf,tinker_battery_swap,tinker_combat_symbiosis,tinker_curb_stomp,chronomancer_time_rippling_power,chronomancer_time_empowered_restoration,reaper_soul_shadow_wraith,reaper_domination_mawdrinker,templar_crusader_decisive_strikes`.

## SHEET C3: 10 talent icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no recognisable character from any game or film, and no real person's face; people are shown from behind, in silhouette, or by their hands. Only 10 icons are listed; leave the other 26 squares plain black.

Icons, row by row, left to right:
Row 1: 1 green plague spores drifting from a withered hand; 2 a shard of perfect blue true ice, glowing from within; 3 a bright drop of sunfire splashing into flame; 4 a winged sword blazing gold and orange; 5 a quarterstaff spinning with a ring of holy light; 6 a beetle's chitin shell knitting itself back together in green light.
Row 2: 7 a spider's stinger flashing with a crimson crit spark; 8 a coiled serpent with cunning glowing eyes; 9 a venom vial pouring into a mana orb, green and blue; 10 a creeping shadow swallowing a moon, violet crit sparks.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=necromancer_death_sower_of_sickness,necromancer_rime_shard_of_true_ice,sun_cleric_piety_scalding_light,sun_cleric_valkyrie_blade_of_the_sun,templar_oathkeeper_staffplay,venomancer_fortitude_regenerative_properties,venomancer_fortitude_empowered_sting,venomancer_venom_serpents_cunning,venomancer_venom_venomancy_expert,witch_doctor_voodoo_encroaching_night`.

# Final CoA batch: 37 spell icons and 3 talent icons (two sheets)

Same style reference as above. These cover Barbarian, Cultist, Felsworn, Knight of Xoroth, Primalist, Ranger and Witch Hunter.

## SHEET D1: 36 spell icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no recognisable character from any game or film, and no real person's face; people are shown from behind, in silhouette, or by their hands.

Icons, row by row, left to right:
Row 1: 1 two crude axes smashing down together, sparks and splinters; 2 a huge spiked maul cracking a ship's hull plank in two; 3 a roaring barbarian silhouette wreathed in red rage steam; 4 a foaming wooden ale keg on a rock, warm healing glow; 5 a sloshing tankard swung high, ale and red fury flying; 6 a black curse eye of seething void tendrils, violet glow.
Row 2: 7 a dark abyssal barrier of swirling black water round a figure; 8 creeping abyssal rot spreading across stone, purple and teal; 9 a tentacle latched onto a glowing brain-like orb, draining it; 10 a dark orb orbiting a raised hand, absorbing shadow; 11 a blade dripping with violet despair, faint whispers of smoke; 12 a whirling storm of green fel blades spinning in a circle.
Row 3: 13 two fel-green warglaives crossing in an obliterating strike; 14 a burning fel eye glaring through green flame; 15 a horned silhouette rising in fel fire, arms spread; 16 a horned knight roaring, red demonic aura and claws; 17 a two-handed sword wreathed in roaring hellfire; 18 a meteor of black and red hellfire crashing down.
Row 4: 19 a cracked seal bursting open with shadow pouring out; 20 a primal axe with bone and feathers, a beast's claw marks; 21 a roaring beast head of green primal energy; 22 the earth splitting upward in a wave of stone shards; 23 a shield of rough stone slabs rising from the ground; 24 a shower of glowing rocks falling from green storm clouds.
Row 5: 25 a pulse of green-gold elemental light spreading in rings; 26 gentle earthen hands cradling a glowing seedling; 27 a longbow fully drawn, the arrow glowing white-hot; 28 a leather quiver of arrows with sharp crimson fletching; 29 a dagger dripping bright green venom; 30 a small black cannon firing, smoke and a flash.
Row 6: 31 a javelin in flight trailing a streak of wind; 32 a carved war horn blown with golden sound rings; 33 a crossbow bolt striking a wanted poster nailed to wood; 34 a huge dark arbalest firing a black bolt; 35 a hooded figure absorbing creeping darkness, red eyes glowing; 36 a flintlock blunderbuss firing a blast of silver shot.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=barbarian_savage_strike,barbarian_hullbreaker,barbarian_outrage,barbarian_ancestral_keg,barbarian_drunken_frenzy,cultist_seething_void,cultist_abyssal_ward,cultist_abyssal_decay,cultist_psychic_leech,cultist_abyssal_orb,cultist_instill_despair,felsworn_chaos_storm,felsworn_oblivion,felsworn_felglare,felsworn_reckoning,knight_of_xoroth_demonfury,knight_of_xoroth_flamewrath,knight_of_xoroth_calamity,knight_of_xoroth_unseal,primalist_wildaxe,primalist_savage_frenzy,primalist_mountain_fury,primalist_stoneguard,primalist_rock_shower,primalist_primal_pulse,primalist_earthmothers_binding,ranger_power_shot,ranger_skirmishers_quiver,ranger_venom_blade,ranger_cannon_blast,ranger_javelin_toss,ranger_horn_of_perseverance,witch_hunter_collect_bounty,witch_hunter_grimshade_arbalest,witch_hunter_dark_regeneration,witch_hunter_witchblaster`.

## SHEET D2: 1 spell icon and 3 talent icons (paste this whole block)

```
Generate ONE image, 1024x1024, a grid of 6 columns x 6 rows = 36 separate square game ability icons, each about 160x160, with a thin flat black gutter between them and round the edge. Each icon fills its own square edge to edge, like a World of Warcraft spell icon: painterly, rich colour, dramatic lighting, one clear subject readable at 40 pixels, a subtle dark bevelled frame. Match the attached icons exactly in style. No text, no letters or numbers anywhere, no logos, no UI, no recognisable character from any game or film, and no real person's face; people are shown from behind, in silhouette, or by their hands. Only 4 icons are listed; leave the other 32 squares plain black.

Icons, row by row, left to right:
Row 1: 1 a fiery blade thrusting through a target again and again, blurred strikes; 2 a brawler's fist cracking a tankard, ale and a crit spark flying; 3 a writhing mass of dark tentacles shielding a figure from spells; 4 a heavy chainmail coat glowing with silver witch-hunting runes.
```

Sliced by `PYTHONPATH=. python3 tools/asset_pipeline/slice_ability_icons.py SHEET.png --cols=6 --rows=6 --ids=witch_hunter_impale,barbarian_headhunting_drunken_brawler,cultist_dreadnought_writhing_mass,witch_hunter_inquisition_witchmail`.
