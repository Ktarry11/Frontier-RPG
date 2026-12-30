# Thunvald's eleven factions

Kyle, 30 Dec 2026: "Also the new island needs a bunch of new rep factions." They're built, and they're shut with the rest of Thunvald: until it opens, nothing lists them, and neither their mounts nor their titles are in the Collection (`needs_zone` in `data/factions/factions.json`, `Faction.shut` in `world/faction_manager.py`).

| Faction | Countries | Leader | Item levels (Revered, Exalted) | Mount | Title |
|---|---|---|---|---|---|
| The Seaward Bench | Skarhavn, Vidmark | Jarl Hallvard Nine-Oars | 76 and 80 | Skarhavn Fell Ram | You, Who Pulled an Oar |
| The Barley Bench | Sunnavang, Kvernfoss | Mother Aud Butter-Churn | 76 and 80 | Barley Bench Plow Yak | You, Who's Been Fed |
| The Elder Bench | Barskog, Haugland | Teller Yrsa, Who Does the Count | 76 and 80 | Badger From the Crowned Sett | You, With a Chair Out |
| The Small Table | Stenhald | Surveyor Wilhelmina Strake | 78 and 81 | Hatter's Row Hare | You of the Small Table |
| The Hazel Ring | Holmgang, Stenmel | Ring-Caller Gellir | 79 and 83 | Quarry Camel | You, Who Was Right |
| The Struck | Tordenvik, Glodmark | Reaper Sigga Nine-Times | 79 and 83 | Thunder Ram | You, Struck Once |
| The Catchers | Regndal, Myrvann, Dypnatt | Netkeeper Tora Both-Hands | 79 and 83 | Old Drip's Nephew | You, Who Was Caught |
| The One Rope | Isbrodd, Nordglim | Mayor Frode All-the-Knots | 82 and 84 | Glim Elk | You, Tied On |
| The Lamplighters of Lysby | Sotviken | Lamplighter Ebba Lights-the-Way | 84 and 85 | Lamp-Cart Horse | You, Lamplighter |
| The Quiet Camp | Hjarteslag | Mender Saelith Dawnmender | 84 and 85 | Stag Who Lay Down by the Tents | You, Who Came When Asked |
| The Waiting | Kongsfall | Usher Basil Inkwell | 85 and 86 | Owl From Over the Broken Side | You, Next in Line |

**What each one has.** Twelve paragraphs about its people (four from the start, four at Revered, four at Exalted), a tabard, a banner for a hall, and a shelf of its own:
- Friendly: the tabard, and a drink or a dish that only they make.
- Honored: a neck piece, a pattern, and two potions.
- Revered: six blues, a pattern, and four shoulder and leg enchantments.
- Exalted: three epics, two patterns, the four enchantments at their best, the mount and the title.

That's 110 pieces of gear, 44 patterns and 88 scrolls. Each shelf has something for a tank, a healer, a caster and a fighter. The patterns take Thunvald's materials, at 335 and 345 skill, and their pieces are bound to the faction like everybody's, so they never go to the auction house. The scrolls are worth about a third to a half more than the older factions'. An Exalted epic costs 250 to 350 gold, the same as anywhere.

**How you get there.** 250 for a quest in its countries, 75 for a boss in one of their dungeons, and 10 a kill for five kinds of enemy, up to Honored or Revered. A faction with two countries is well into Honored from the quests alone. The raid at Hjarteslag pays the Quiet Camp, and the one at Kongsfall pays the Waiting.

**A mistake it turned up:** every quest in Thunvald had been paying Orgrimmar or the Forsaken, 642 of them. They pay their own people now.

**Pictures** are all off what the game had: the paintings of the countries, the plain banner, and mounts and icons dyed in the faction's two colors.

Data: `tools/thunvald_factions_data.py`. Built by `tools/build_thunvald_factions.py`. Checked by `tools/qa_faction_rewards.py`, `qa_faction_lore.py`, `qa_faction_enchants.py`, `qa_rep_weapon_variety.py`, `qa_factions.py` and `qa_thunvald_gate.py`.
