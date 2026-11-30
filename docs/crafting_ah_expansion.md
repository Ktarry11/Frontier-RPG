# Crafting and auction house expansion (29 Nov 2026)

Kyle, 29 Nov 2026, on how a group without a given cleanse handles the new dungeon mechanics
(`docs/encounter_rollout.md`): "if we ramp up crafting it could work?", "if we have a massively expanded auction house
too that sells more consumeables and also crafting materials", "sure, you can massively expand both crafting and
auction house. We have the foundation, dont worry too much about holding back bro." Then: "We also have enchants,
crafting, runesmithing....", and "we cant just have alchemy fix everything too...thats a copout. Enchanting,
blacksmithing, engineering, woodworking etc. we have so many options".

## The idea

Every encounter mechanic is answered by a class tool, and every one tags its effect with a dispel school. A group
missing that class can cover the gap by preparing: each trade makes the paid backup for one kind of answer. Having the
right class stays the cheap answer; the crafted one costs materials or gold.

## What each trade makes (60 recipes, `tools/build_crafting_expansion_nov29.py`)

| Trade | Makes | Answers | Levels |
|---|---|---|---|
| Alchemy | Anti-Venom | poison | 15, 30, 45, 58 |
| Tailoring | Poultices (named for their cloth: Cotton, Silk, Dusk Velvet, Frostweave) | disease | 15, 30, 45, 58 |
| Runecrafting | Hexbreaker Runes | curses | 15, 30, 45, 58 |
| Enchanting | Unbinding Dust | hostile magic | 15, 30, 45, 58 |
| Leatherworking | Tourniquets | bleeds (physical damage over time, which no class cleanses) | 15, 30, 45, 58 |
| Engineering | Barrier Generators: a 3-turn damage shield (260 to 1,750) | "shield them" | 20, 35, 50, 60 |
| Engineering (already there) | Stagger bombs: stun every enemy, which breaks a wind-up | interrupts | 12 to 54 |
| Blacksmithing | Battle Braces: 25-40% less damage taken for 2 turns | "brace" | 25, 40, 55 |
| Jewelcrafting | Waking Stones: can't be slept, rooted or stunned for 2-4 turns (use on the warning; a sleeper can't reach their bags) | sleeps, roots, stuns | 20, 40, 58 |
| Woodworking | Warding Charms, five schools: +30/+50 resistance for 10 turns | a boss's school | 30, 50 |
| Cooking | Warding dishes, five schools: +15/+25 resistance and stamina in the food slot | a boss's school | 35, 55 |
| Alchemy | Minor and Lesser Protection Potions (five schools) below the old 40 and 55 ones | a boss's school | 20, 30 |

Cures come two to a craft. Half the recipes are taught by trainers, half drop in the world, the same split as every
trade. Skill is level x 5 less 5.

## How they work

- **Cure** is a new consumable type (`entities/consumable.py`): every effect of its school(s) comes off the user.
  "bleed" means a physical damage-over-time with no dispel school. It works on every encounter mechanic without
  knowing any of them, because each one already tags its school.
- The rest are turn-based statuses (`status_potion`), read from the data file when used.
- Each party member carries and uses their own; the player runs every member's turn. The log says "Drank" for a potion
  and "Used" for a rune, dust, charm, brace or gadget.
- The auction house files them under two new Consumables subcategories: **Cures**, and **Field Gear** (the barriers,
  braces, stones and charms).

## The auction house

`world/market/market.py`:
- Both books went up about 45%: Horde 13,750 to 20,000 listings, Steamwheedle 9,000 to 13,000.
- The listing mix leans into preparation: consumables 12% to 20%, materials 44% to 46%, random gear 20% to 12%.

Measured on a fresh book (seed 7):

| | Before | After |
|---|---|---|
| Listings (Horde / Steamwheedle) | 13,759 / 9,008 | 19,995 / 13,001 |
| Consumables | 2,644 | 6,701 |
| Trade goods | 5,211 | 7,613 |
| Item enhancements | 5,388 | 7,782 |
| Filling both books | 2.7 s | 3.0 s |
| Working out a market day | 2.2 s | 2.8 s |
| Save size | 2.6 MB | 3.6 MB |

## The sim

`tools/sim_viability._prepared_move`: with consumables on, the smart party uses a cure when something on a member is
of a school nobody in the party can cleanse (a tourniquet on any bleed), a barrier or brace when a mechanic says that
member must brace, and a stagger bomb when a cast must be broken and that member has no interrupt.

Cleanse-heavy heroic bosses from batches 1 and 2, smart party in heroic gear with consumables: 70% before, 73% with
the kit. It matters most where the standard sim party (warrior, priest, mage, rogue, hunter) has no cleanser: Lorgus
Jett (poison) 2/4 to 5/5, the Vile Plague Abomination 3/4 to 5/5. The walls that stay (Plagueweaver Vex, Alpha Fenris,
Lord Nightmare) aren't cleanse problems; the party already carries those cleanses.

## Open

- Icons are copies of the nearest existing art until Kyle's sheet lands: `docs/crafting_nov29_icon_prompts.md` (CX1,
  18 icons; Kyle: "just merge CX1 and CX2").
- **Next crafting pass (after the dungeons; Kyle: "i think we need to expand crafting in a bit...but finish dungeons
  first")**: new ingredients for the warding dishes and the other kits, from monster drops ("We have monster drops
  anyways"), instead of the generic spice, stock and bread they use now. Their icons go on that pass's sheet ("why
  not bundle icons for the new ingredients too").
- `tools/qa_auction_house.py` has five failures that predate this (checked on the previous commit): a trader whose
  home is a hidden place, and no mailbox by four innkeepers.
