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

## The whole ladder, with the keys
Kyle, 26 Dec 2026: "So maybe +2 is ilvl 78 and +3 is ilvl 80, and +4 is ilvl82. So then mythics will fall just short of end game raids." Mythic 73, +1 76, +2 78, +3 80, +4 82; raids 75, 78, 81, 84, and Cairne three over each. The order he set: finish dungeons, raids and the balance, then the prestige 1 and 5 zones, then prestige 10 zones and the keys up to +4 (with raising mythic gear for Crowns, `docs/mythic_design.md`).
He wants the harder raids fitted to people who've prestiged: "balance higher raid with the assumption of prestige. Players will grind out prestige before raiding." Normal expects none, Uncharted about 1 to 2, Untamed 3 to 5, Unbound 7 to 10, with the stars spent.

## Percentages past item level 75 (done, in the code on this branch)
Kyle, 26 Dec 2026: "I'm not sure if we are going to hit 100% dodge rate if we keep inflating numbers", "Or 100% crit etc", "As I don't want an artifical cap", "make it a bit more distinct. I'd be fine with a well balanced tank getting to about 50-55% avoidance by end of T1", and "It'd be nice if a fully geared tank in T1 had about 55-60% armor..gives room to grow".
- What stats and ratings give in dodge, parry, crit, haste, hit and block takes more points to the percent as gear grows (`Character._gear_bend`). From 75 to 84 a build still gains an eighth more from its gear, and after that the same build has the same percentages in every tier. There's no cap (`entities/power_scale.py`: rating_steady, avoid_creep).
- A balanced tank in full epics at 84, dodge and parry together: a bear 58%, the leather and mail tanks 45 to 52%, the plate ones with a shield 33 to 40% and a block chance of up to 50% on top.
- Armor (`armor_bend`): a plate tank stops 53% at 60, about 59% at 75, 63% at 84 and 71% at 108. A bear stays at about 75%.
- **Everything at 60 was measured again with the new armor** (27 Dec). Heroics came out where they were (a careless party in 66s wins about one in ten, a careful one with food and potions about eight in ten), so they stay. All 683 ordinary mythic bosses and 206 wing bosses were fitted again, most of them about a tenth softer, and so were the raids.
- **Cards say only the number**, "+72 Dodge Rating". "All the math is on the character sheet": hovering over a number there says where it comes from, one line a source (`ui/stat_tooltips.py` comes_from).
- Tiers overlap: Tier 2 starts at 81, not 84, so that somebody who only did the easier raids can step into it, and the numbers stay readable by Tier 5.
- **Sockets** ("It should be a bit of an incentive to go for them... But I don't want them crippling to NOT go for"): a gem is worth the same in anything. The socket bonus is 1.5 times what it was on everything, half as much again for each socket after the first, and past item level 60 it climbs as the gear does. An Unbound piece that has sockets gets one more (`one_more()` in `world/jewelcrafting.py`), at the boss or at the bench.
