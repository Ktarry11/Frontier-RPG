# Mulgore: the reclamation (first pure 60 zone, home of the Fallen Bluff raid)

Kyle, 30 Nov 2026: "So i think we should build mulgore... we need to very very carefully plan", then "Do not just
assume, we will talk....especially with this". **Everything below is a decision Kyle made in that conversation**, in
his words where he gave them. Proposals not yet agreed are under Open, at the bottom.

**Built so far:** the Quillboar Ground (its map, art and 25 creatures), Eclipsed Taurajo (30 Nov 2026: `tools/handbuilt_eclipsed_taurajo.py`, art sheet MW1 in
`docs/archive/mulgore_warcamp_art_prompts.md`), Camp Taurajo's west gate into it, and the level 60 gate (`world/zone_gates.py`).

## The premise
- The overall story is **reclaiming Thunder Bluff to save the chieftain** ("lmao"). Everyone fights to save Cairne;
  the one man who knows there is nothing left to save leads the faction.
- **What forces the push now:** the Aetherians joining the Horde, and the Earthborn growing more powerful.
- **Tone:** epic, story driven, dark, people die. Final Fantasy pacing ("this is technically like an off-line
  turn-based game, so why the hell not make it like Final Fantasy story"). Everything is warped.
- **No way can the bluffs be rushed.**
- **Pure 60** (the first pure 60 zone and the raid zone). **No flat multiplier:** every mob in the open world and the
  raid is hand crafted.
- **Designed for item level 66+** (Kyle: "i want this zone to be designed for ilvl 66+ people"): the heroic and
  Revered tier of the level-60 ladder (`docs/heroic_design.md`). Level 60 opens the way; the tuning expects heroic
  blues, and normal-dungeon gear (60-63) will struggle.

## The maps, in order
1. **Camp Taurajo** (Barrens, as it is). Canonically you just walk west; on the map, a **zone transition on the west
   side of Camp T**, level 60 required.
2. **Eclipsed Taurajo** (town). First built as a copy of Camp T's layout; **rebuilt 5 Dec 2026 at 96x80** (Kyle: "too
   clumped up... we don't have faction camps"): ten faction camps round the council fire (leader, general or ally, two
   guards), a crafters' row, the services by the east gate, the wall and its pyres in the west. Dark, red, the
   eclipse. **The war council** is here. Every service (inn and hearth, bank and mail, repair and supplies,
   trainers). No flight path in Mulgore. **Towns never have random fights**: the Act 1 defence on its west wall is
   scripted.
3. **The quillboar ground** (map, **large, about 220x160**), out through the west gate. The "disgusting quillboar
   area".
   - **The quillboar are warped by the eclipse** (Kyle, 30 Nov 2026): still quillboar, grown into flesh-and-thorn
     horrors, their own thing and not serving the demons.
   - **Old landmarks kept, warped:** **Brambleblade Ravine**, **Red Rocks** and **Palemane Rock**.
   - Act 1's fights out of the camp (Hakan's totem, Sasha's readings) are here.
   - **Its creatures** (Kyle, 1 Dec 2026: "Warped and mutilated, likely about 24 unique creatures"): 25 in
     `tools/build_mulgore_creatures.py`, each with its own kit and its own tune (no zone multiplier), fitted with
     `tools/tune_mulgore.py` so an item level 66 party loses someone in about a third of its pulls and wins rares
     about 85% of the time. Chieftain Hesk Thornmaw, the ravine's boss, waits for his quest fight.
4. **Narache and the gorge** (one map). **Narache is a demon spawning ground.** The gorge separates Narache from
   Bloodhoof; **the chasm is where the worlds ripped into each other**, and it cuts the direct road from the camp to
   Bloodhoof, so the way is south through the quillboar and Narache.
   - **The survivors' cave**, in southern Narache near the mountains, little more than a cave: **five Earth humans** who
     landed in Mulgore in the Integration and spent three years there unknown to everyone, **murdered over and over and
     coming back as themselves each time** (Kyle, 5 Dec 2026), which is what broke them. Insane. You can talk to
     them; they're not dangerous; **they serve nothing** (no respawn, no services: "not everything needs to be a safe
     spot or reward"). **They change with the storyline**: someone vanishes, a body appears.
5. **Bloodhoof** (town map, changes with the story). **Held by demons when you arrive; NOT a full town.** Carved out
   as quests are done, **3 or 4 stages**, never safe. The stages are driven by supply runs and rescuing pockets of
   people still trapped (**mostly tauren, some Earthborn**; not the five in the cave).
   - **The Sunreach portal links Eclipsed Taurajo and Bloodhoof only.**
6. **North of Bloodhoof** (one large map), **Thunder Bluff at the top**.

- **World changes allowed here**, as an exception to the no-quest-world-changes rule: Bloodhoof grows as it's carved
  out, and the cave changes. **Prestige doesn't reset Mulgore's quests** (prestige restarts you at 1 and refreshes
  every quest "except here").
- **The rises stand**, but heavily broken and **remade mostly in flesh and blood** rather than stone and dirt.
- **Stonetalon stays as it is** (a low-level zone).

## The war council at Eclipsed Taurajo (10 leaders)
Not set pieces: each has real plans and gives quests. **They are second copies**: Thrall stays in Orgrimmar, and a
separate Thrall stands in Eclipsed Taurajo. **No faction leader dies.** Natives never say Earth; the leaders say "your
planet". Earthborn characters say Earth freely.

| Faction | Leader |
|---|---|
| Thunder Bluff | Longtread, acting for Cairne |
| Orgrimmar | Thrall |
| The Forsaken | Sylvanas |
| The Aetherians | Aldren Sorvaine (the Caelora leader comes down) |
| The Sunreach Conclave | Velanthe Sunreach (the blood elves open the portal) |
| The Liquidators | Halyna Bondar |
| The Order of the Pale Flame | Rory Callahan ("100% will be there") |
| The Wakened | Ingrid Sandvik |
| The Argent Dawn | Eligor Dawnbringer |
| The Emerald Reclamation | Aelyra Moonbough (from Felwood) |

Each leader sends you to a second in command or ally. **Those allies can die**, with real conversations and dialogue
choices before they're killed off. **Five allies come in Act 1 and five in Act 2** (Grenna Splitjaw, Merrit Vossel, Caelith Duskwane, Keiko Arai, Sylvorin
Mossmantle: none of them dies). Torvah arrives in Act 2.

## Who dies (fixed deaths, during the capture of Bloodhoof)
Five, the same every time, all met in Act 1:
- **Hakan Duskhorn**, Longtread's brave-captain (tauren).
- **Brother Bertrand Ashford**, the Argent chaplain.
- **Oleksandr "Sasha" Moroz**, the Liquidator crew chief (Earthborn, from Kharkiv; his watch is set to Kharkiv time;
  dies sealing the rift inside Bloodhoof).
- **Danny Whitlock**, Rory's Scarlet defector (Earthborn, a youth group leader from outside Tulsa; writing a letter to
  his mom).
- **Ottavin Serrane**, Aldren's engineer (Aetherian; Hakan's friend; overloads his engine; the apprentices name the
  first siege engine after him).

Kyle: "Lets have some real people dying as well as azerothians", and "Lets have a Caelorian die as well". **Never a
player or a recruit.**

## The Unbroken Horn (the new faction, in Bloodhoof)
- **Pure raid faction**, like WoW's: **quests take you a quarter of the way into Honored and no further** (Kyle, 5 Dec
  2026: "unbroken horn lore never goes past honored. Like quarter way through honored max. This forces raids"; standing
  12,000, `quest_rep.cap_standing` in factions.json), and no quest carries Revered or Exalted lore. The rest comes
  from raiding.
  Its quests start in Act 2. **Act 1's quests pay each leader's own faction.**
- **Rewards up to item level 75**, and **4 or 5 end-game crafting recipes per profession** locked behind its rep.
  On the ladder: heroics and Revered rep 66, Exalted rep and T1 68, Cairne Unmade 71, the Unbroken Horn up to 75.
- **Leader: Torvah Gloomwalker.** On the surface an odd mix of fury, rage and regret, and nobody knows why.
  - **Revered** (raid-only, so it can carry real lore): the fourth attempt happened, he led it, his daughter went
    with him and never came back.
  - **Exalted:** on the fourth attempt they found Cairne. What Cairne had become toyed with Torvah and gave him the
    choice: his daughter or himself. **He killed his daughter, Neyani, an aspiring druid**, escaped and ran. He knows
    Cairne's fate and won't tell anyone.
- **Neyani Gloomwalker, the Unbloomed**, is in the raid: the Rootflesh Elder sprite (`fb_rootflesh_elder`), Elder Rise.

## The raid and its unlock
- **The Fallen Bluff**, 14 bosses (Hunter, Spirit, Elder 3 each; Central 5, Cairne Unmade last). Boss names are not
  set in stone. Sprites sliced and committed 30 Nov 2026 (`assets/creatures/fb_*`).
- **The horn is the raid unlock**: Torvah gives you the horn he carried on the fourth attempt.
- **After the first Cairne kill the camp reacts**, but **they keep rising** ("so its never over. thats why we can farm
  their ass for loot"): under the eclipse, everything that dies on the bluffs stands back up, Cairne included.
- **T1 is four raids**: the Fallen Bluff (14), the Caelora raid (7), the Tempest raid (4) and the Underdark raid (3).

## The open world
- **Risen:** something that dies can come back as an abomination (about 1 in 10).
- **Frontier gatherables start here.** **Four herbs for T1**: Bloodthistle, Wraithbloom, Nightcap, Voidpetal (the
  sprites already exist in `assets/gathering_nodes/herbs/`). There is no post-60 herb in the data yet.

## Story shape (seven acts)
1. **Act 1**, revised: crossing the line; Eclipsed Taurajo; the war council (Torvah absent); jobs for the five allies
   who will die; the **scripted defence at the town wall**; the turn to the offensive, which leads into Act 2.
2. **Act 2 (built 5 Dec 2026, docs/mulgore_act2_plan.md):** the other five allies (war-captain, apothecary, magister, scout, druid), Torvah's entrance and the
   Unbroken Horn's first quests, the view of the chasm, and the apothecary-versus-defector choice.
3. **Act 3 (built 5 Dec 2026, docs/mulgore_act3_plan.md):** the Spawning Ground. Narache and the
   gorge, the survivors' cave, Ottavin's engine across the gorge, two choices (Joel; use or seal the rift). A campaign,
   not a hub: **every earlier attempt failed because nobody took a forward base** (Kyle: they marched through
   Mulgore without rest to Thunder Bluff and were slaughtered, or worse), so this one takes Narache, then Bloodhoof.
   Eclipsed Taurajo is the only town until Bloodhoof is liberated.
4. to 7. (Kyle, 5 Dec 2026: "blood hoof reclimation is done in act 4 (reclaim town) , 5, and 6 (Gather / save people
   in mulgore) Then Act 7 opens the access to fallen bluffs".)
   - **Act 4:** reclaim Bloodhoof, the town itself (the capture, and the five deaths).
   - **Acts 5 and 6:** gather and save people across Mulgore. Bloodhoof grows in its stages as they come in.
   - **Act 7:** opens the way up to the Fallen Bluff (the raid).

## Guards
- **The wish embargo:** nothing any leader, survivor or ally says may hint that the player caused the Integration.
  The five survivors talk about their own confusion and what they saw in Mulgore, never why it happened.
- Hidden zones in Mulgore follow the secrets rule (counts only).

## Open (to talk through with Kyle)
- The beat-by-beat for each act past Act 1, and Narache's and the north's landmarks.
- Bloodhoof's 3 or 4 stages in detail.
- The leaders' plans past Act 2. (Act 2's allies are named and built: docs/mulgore_act2_plan.md.)
- The creature rosters for the other maps.
- The Unbroken Horn's rewards and recipes.
- Where the four herbs and the other first post-60 materials grow.
- Whether the eclipse is ever ended (proposed: a later tier's story).
