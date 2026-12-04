# Winterspring: the brief

**Not built yet.** Draft for Kyle to review before any map work starts. Everything under "Decided" came from Kyle's
answers on 4 Dec 2026. Everything under "Proposed" is a draft layout for him to approve or move.

## Decided (Kyle, 4 Dec 2026)

- **Band 55-60, Classic.** Winterspring is Kalimdor's last levelling stretch, beside the Plaguelands and Deadwind.
- **Four zones and one town.** Winterspring West, from the Timbermaw Tunnel, then Winterspring East. **Everlook** sits
  between them, with an entrance on each side. Winterspring North and Winterspring South open off the **outer edges of
  West and East**, not from town. "Only one town for all 4 zones bro. Town should be massive."
- **Levels:** West 55-57, East 56-58, North and South 58-60.
- **The Earth hook is the Yukon and Alaska. Land only, no man-made objects.** Boreal spruce, braided glacial rivers,
  muskeg, kettle lakes, permafrost slumps, tundra, jagged black peaks and the aurora. Earth references stay heavy in
  the quests, as they should at this level, but nothing built by people came through.
- **The ground is mostly snow and boreal forest, with some variety.** This zone is the exception to the
  sparing-snow rule, but not one flat white sheet: frozen lakes, dark spruce, hot springs, and rock and tundra
  showing through.
- **Everlook has its own new reputation** (Kyle: "Everlook is new rep"), with its own leader on the faction panel.
- **Everlook is intact and booming.** It's Steamwheedle goblins cashing in on new land and new customers, and blaming
  the newcomers for everything. It's the only town in the four zones, so it's massive.
- **Classic pieces coming back:** Mazthoril and Darkwhisper Gorge, both as **5-player dungeons**. The Winterfall
  furbolgs, built on the **Timbermaw Hold** faction that already exists (the Timbermaw want their cousins back).
  The **Hyjal border** as a raid hook for later.
- **Layout follows WoW's map closely.**
- **The threats are separate** (Kyle): the Winterfall corruption, the blue dragonflight at Mazthoril and the demons in
  Darkwhisper Gorge have nothing to do with each other.
- **Use the art we have before adding more** (Kyle): new sheets only for what nothing in the game can stand in for.
- **Dungeons:** Mazthoril is 58-60 and Darkwhisper Gorge is 60, and both get heroic modes (Kyle: "58-60 and 60 - both
  with heroics too"). They join the heroic catalogue, so each heroic boss drops Frontier Marks and their drops go on the
  quartermasters' Heroic shelf like every other heroic.
- **Recruits:** Wade Lindgren (Whitehorse, Barbarian Headhunting) and Ximena Huamán (Huaraz, Primalist Mountain King
  tank). No more. Both were brought down to 58 by the recruit level cap (`tools/qa_recruit_placement.py`), and
  `tools/build_sheet5_recruits.py --write` places them once the maps exist.

## The doors that already exist

- **The Timbermaw Tunnel's Winterspring end** (`tools/handbuilt_timbermaw_tunnel.py` LATER_DOORS,
  `world/portal_manager.py` "goes in when Winterspring exists"). This is the main way in, into the south-west of
  Winterspring West, the way WoW has it.
- **Moonglade's north-east pass**, shut by snow and rockfall (`docs/moonglade_brief.md`). It opens into the north-west
  of Winterspring West.
- Felwood's quests already promise the tunnel "goes all the way to Winterspring".

## Layout (Kyle, 4 Dec 2026: four zones in a ring round Everlook)

"So we can have a path from the eastern part of WS west and the western part of WS east into the north and the
south... East and West both have a way into Everlook, But East and West both have a way into north and south."

```
                    WINTERSPRING NORTH (58-60)
            Frostsaber Rock, the high glacier, the Winterfall dens
              /                                     \
     (path from West's east side)        (path from East's west side)
            /                                         \
 WINTERSPRING WEST (55-57) ==[W gate]== EVERLOOK ==[E gate]== WINTERSPRING EAST (56-58)
 Timbermaw Tunnel arrival (SW)                                Winterfall Village, Ice Thistle Hills,
 Moonglade pass (NW), Lake Kel'Theril,                        Owl Wing Thicket, Frostwhisper Gorge
 Starfall Village, Frostfire Hot Springs, Timbermaw Post
            \                                         /
     (path from West's east side)        (path from East's west side)
              \                                     /
                    WINTERSPRING SOUTH (58-60)
       Mazthoril (dungeon), Darkwhisper Gorge (dungeon, far south), the Hyjal border (sealed)
```

- **Everlook sits in the middle**, with a gate west into Winterspring West and a gate east into Winterspring East.
  It has no door to North or South.
- **North and South sit above and below Everlook.** Each has two ways in: one from the eastern side of West, one from
  the western side of East. That makes a ring, so a player can go West, North, East, South and back to West without
  passing through town, and Everlook is never far from anywhere.
- **The North cave system's two entrances** can sit near the two paths in, so the cave doubles as a shortcut under the
  glacier.
- Everything else (the subzones, the caves, the dungeon doors) stays where it was in the first draft.

## Caves (Kyle, 4 Dec 2026)

"About 1 cave per east, west, and 2 in the north as we have 2 Dungeons and 0 caves in the south", then "Have the
northern cave have 2 entrances to one large cave system". So:

- **West: one cave.** Proposed: the steam caves under Frostfire Hot Springs, warm and dripping in the middle of the
  snow, with the first Winterfall furbolgs gone bad holed up inside.
- **East: one cave.** Proposed: the Ice Thistle yeti caves.
- **North: one large cave system with two entrances,** a long way apart on the map, so you can come in one door and out
  the other. Proposed: the Winterfall deep dens, where the rot started, running under the glacier to an ice cavern
  under Frostsaber Rock. It's shaped into sections, not one open space.
- **South: no caves.** It has the two dungeons.

## Art

The art audit (what existing art covers, and the short list of real gaps) is in `docs/winterspring_art_audit.md`. Kyle, 4 Dec 2026: "48 tiles and up to 30 props. 9 max for set pieces.
We did less for Mulgore as it's a raid zone, WS isn't". The creatures come once the roster is agreed.

## Scale

About 30 quests a zone, so around 120, with roughly 30% Earth tension, leaning high at this level. One chain leaves
the region (to Moonglade, Felwood or Azshara). Each zone gets the usual drop-started quests, rares in subzone tables,
chests, gathering at the 55-60 tier (no new materials), and secrets that a player can read from the map.

## Approved (Kyle, 4 Dec 2026: "Yup, that works for both")

- Wade stands at a trapper's camp in North, and Ximena at the foot of the glacier in South.
- "Same as always": Everlook gets a reputation vendor, and its reputation is tied to the dungeons (Mazthoril and
  Darkwhisper bosses pay Everlook reputation, the way the Liquidators are paid in Deadwind). Proper quests, and any art
  that's needed.
