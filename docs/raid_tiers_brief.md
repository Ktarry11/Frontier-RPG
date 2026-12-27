# The four raid difficulties

Kyle, 26 Dec 2026: "why not give raids either of these.... Normal → Uncharted → Untamed → Unbound", "To expand out T1 content". "Then you just use the same ass gear and just make it higher ilvl. Same with farshore raids and the raids in caelora, Tempest Isle, and underdark as well as the bluffs." "This means the T1 sets can also be higher ilvl and the set bonuses will be better too. Like a T1 normal to T1 max set will have better 2, 4, and 6 piece bonuses."
He said yes to the names, to three item levels a step, and to building this before the rest of the prestige zones: "Just adjust numbers, new skills and test them thoroughly".

| | Bosses drop | The biggest last boss | What changes |
|---|---|---|---|
| Normal | 75 | 78 | As it was |
| Uncharted | 78 | 81 | Hits harder, more health |
| Untamed | 81 | 84 | And one new ability a boss |
| Unbound | 84 | 87 | And a new last phase on the end bosses |

- **Raids**: all of `data/raids/raids.json`.
- **Items** (`world/raid_tiers.py`, done): the same item, higher. Its card is drawn in its difficulty's finish (`ui/tier_card.py`, done): "different colours to inflate the ego. Unbound should look the most visually appealing and even Uncharted should look sexy".
- **Sets**: each bonus gets better at each difficulty. A bonus is as strong as the lowest of the pieces it counts, taking the best ones first, so four Untamed pieces give the Untamed four-piece bonus and mixing never breaks a set.
- **Unlocking**: beat a raid's last boss to open its next difficulty.
- **Crafting** ("we also need to have the options to upgrade crafting to match"): skill stays at 325 and the material carries the level. Every boss on Uncharted, Untamed and Unbound drops that difficulty's raid material. Whoever has the trade at 325 raises a crafted epic one step with it, 75 to 78 to 81 to 84, in order. Sockets, enchants, kits and reworks stay on. Crafted sets' bonuses go up with it. The materials can be traded and sold: "I don't like bound stuff".
- **Reworking** (`world/rework.py`) already carries over: a piece is learned by its name, so one lot of research covers all four.

## Percentages past item level 75
Kyle: "I'm not sure if we are going to hit 100% dodge rate if we keep inflating numbers", "Or 100% crit etc", "How will we plan for this for higher tiers", "As I don't want an artifical cap".
- Every rating, and what Agility, Strength and Intellect give in dodge, parry, crit, haste and block, takes more points to the percent as gear grows (`Character._gear_bend`, `entities/power_scale.py` rating_steady). Past 75 it keeps up completely, so the same build has the same percentages in every tier, with no cap. A bear with Agility, Stamina and dodge on everything has 58% dodge in 75s and 57% in 108s, and one with no Stamina at all has 72% and 71%. Before, they'd have had 70% and 91%, and an all-Agility bear 98% crit. Nothing at 75 or under changed.
- An item's card says what its rating's really worth (`rating_percent`). It used to say the paper figure, which on a level 84 staff was 7.2% dodge for what's worth 2.2%.
- Armor. Kyle: "I'm more concerned about the armor. It'd be nice if a fully geared tank in T1 had about 55-60% armor..gives room to grow." Unbuffed, in a full average set, a plate tank is at 53% at 60, 61% at 66 and over the 75% cap at 75. **To build**: armor on gear past 60 counts for less as gear grows, by `gear_level / 60`, and past 75 it's allowed to creep up 1.7% an item level (not for a form tank, who stays at about 74%). That's plate at 53% (60), 52% (66), 58% (75), 62% (84), 66% (96), 70% (108). The raids', heroics' and mythics' damage has to be fitted again under it, in the same change, or they turn into walls.
- Tiers overlap: Tier 2 starts at 81, not 84, so that somebody who only did the easier raids can step into it, and the numbers stay readable by Tier 5.
