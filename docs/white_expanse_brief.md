# The White Expanse: the Aetherian start zone, map 1 (levels 1-6)

Kyle, 28 Nov 2026: "Sure zone by zone. You can ask all the questions." First of the five Caelora start maps
(`claude/worldtree_brief.md`, "The run to Aurelion"): the White Expanse (1-6), the Shattered Reaches (6-11), the Gilded
Canopy (10-16), the Lenswold (15-20) and the Crownlands (18-24), which opens on Aurelion's north gate.

## What Kyle chose (28 Nov 2026)

| Question | His answer |
|---|---|
| The zone's thread | **The wellstone is failing.** Lumen Reach's wellstone, the crystal that pulls the settlement's water out of the cloud, is weakening |
| The town | **Lumen Reach** (first called Halcyon Reach; renamed so it doesn't sit beside Halcyon Rest), its own map (town rule) |
| Who runs it | **Two scholar houses sharing it**, and quests come from both |
| Their names | **The House of Open Hands** (respects the ground; teaches the Earthborn and wants them free) and **the House of the Quiet Lens** (studies the Earthborn; polite and clinical) |
| The feud | **A hidden agenda:** the Quiet Lens knows the wellstone is failing and is hiding it, and the player finds out |
| Enemies | **All four:** sky wildlife, crystal creatures waking as the crystal fails, old constructs waking up wrong, and things that climb up out of the cloud at the island edges |
| Caves | **Two:** the **wellstone cistern** under the town (the story's cave) and a **crystal grotto** under the terraces. The cloud things stay at the island edges |
| Map shape | **A main island and 3-4 smaller islands** off wide stone bridges, with plenty of coastline over the cloud |
| Secrets | **5-6 readable caches and a skull zone**. Readable from the map, not walls you bump into (see below). The skull zone moved to the next zone |
| Recruits | **Pedro** (Witch Doctor healer, 3) and **Marcelo** (Barbarian, 5). Sheet 6's **Ines moves to the Gilded Canopy** (about 11) |
| The way out | **A great stone bridge** south to the Shattered Reaches, old and gold-inlaid and starting to crack |
| Who starts here | **Young Aetherians too:** apprentices and cadets train alongside the Earthborn, and the town is about half each |
| The opening | **Found on a terrace:** you wake on cold stone at the island's edge, and a scholar and a young Aetherian cadet find you and walk you to Lumen Reach |
| Art | **New sheets, as many as needed** (`docs/caelora_start_art_prompts.md`) |
| Size | **About 20 quests**, 70% from Lumen Reach and 30% out in the zone, a few chains, a wellstone finale |
| Reputation | **The Aetherians from level 1**, the faction met again at 48 |
| Services | **Inn, class trainers, vendors.** No flight path until the Reaches |

**Kyle, 28 Nov 2026:** "do not slap in the terrible waterfall sprites on the edges of everything please. They look
bad." No waterfall sprites on the island edges. Where a stream reaches the edge it runs off in the ground art.

## Secrets you can read from the map (Kyle, 28 Nov 2026)

"right now we just walk into walls looking. But we should be able to look at a map and be like 'there's probably a
secret there' like, end of a cove or an outcrop into the water", and "just a step up from forcing us to walk into every
wall", "not blatantly obvious".

The places a curious player would look: the end of a cove, an outcrop or spur over the cloud, a lone ruin on a point, a
dead-end path that goes on a little too far, a ledge below a cliff, the far side of a pool. Each cache sits at one of those,
so the map itself is the hint, but the way in still looks like the ground round it. All the other secret rules stand
(`docs/secret_rules.md`): hidden is hidden, Kyle is never told where, and nothing points at a hidden zone except perhaps
one vague rumour.

## The lore it sits in

- **You're Earthborn.** The scholar houses find Earth people on the sky islands and keep them as wards and curiosities.
  Nobody, the Earthborn included, knows what the Integration was, whether home is still there or whether anyone can go back.
- **Aurelion is ancient and you're new.** The houses, the wellstones and the old arches are centuries deep; the player
  is catching up.
- **The sky is slowly dying** (the one mystery: three peoples built the floating world together, and one people can't keep
  it up alone). Here it shows small: one wellstone weakening, and a house that would rather nobody noticed.
- **Nobody up here knows the cause of the Integration**, and nothing hints at it.

## Built (28 Nov 2026)

Pushed to main and open as a start zone. The town is **Lumen Reach** (Kyle: "We can call it Lumen Reach").

| Piece | What went in |
|---|---|
| The map | `tools/handbuilt_caelora_white_expanse.py`, 196x170: the main island and four satellites on short bridges, about 40% walkable ground (Kyle: "having playable land mass is still important"); trees stand apart, never overlapping; sun bloom and drifting petals over the cloud parallax; no waterfall sprites |
| Lumen Reach | `tools/handbuilt_caelora_lumen_reach.py`: both house halls, the wellhouse, the Earthborn Lodge, the Cadet Yard, the market, the Lantern Inn; trainers, vendors, bank, mail; 27 townsfolk over nine districts (`tools/townsfolk/lumen_reach.py`) |
| Caves | `tools/handbuilt_caelora_caves.py`: the Wellstone Cistern (a ladder of built channels) and the Shardlight Grotto (a cluster of crystal bubbles); existing cave ground (Kyle: "a cave is a cave") |
| Creatures and loot | `tools/build_white_expanse_content.py`: 33 creatures over the four families, 4 rares, 2 cave bosses, 24 loot pieces, gathering and fishing |
| People | `tools/build_white_expanse_people.py` |
| Quests | `tools/white_expanse_quests.py` and `tools/build_white_expanse_quests.py`: 22 quests, 16 from Lumen Reach, Aetherian reputation from level 1, the Quiet Lens's secret, the wellstone finale, the three peoples' piece in the heart's stone |
| Secrets | `tools/build_white_expanse_secrets.py`: six caches, readable from the map's shape, placed blind |
| Art | all eleven CS sheets sliced; CS12 written for the nine tiles that came back in perspective |

**The Lowfold** (the skull map drawn for this zone) is parked for the Shattered Reaches (Kyle: "Try not to have skull zone
in 1-6 area bro. Keep the shape and name and move it though", "Keep lowfold for next zone"): `PARKED_SPECS` in
`tools/handbuilt_skull_zones.py`, `PARKED_ZONES` in `tools/build_hidden_content.py`.

**Waiting:** Pedro (Lumen Reach) and Marcelo (below the Fallen Arches) are placed when Sheet 8's art lands; their spots
are held on the maps (`RECRUIT_SPOTS`).
