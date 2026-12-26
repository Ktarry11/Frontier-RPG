"""MYTHIC (docs/mythic_design.md): the step above heroic. Kyle, 24 Dec 2026: "Mythic 1 are ilvl 73. For Dungeons a mix of affixes, new
abilities, obviously some numbers etc....but new dungeon wings....so...a door opens, a rockslide clears, a hole opens up", and "we need a
mythic currency similar to the heroic ones that let's people buy mythic gear".

A mythic run IS a heroic run with more on top, so everything that asks world/heroic.active() is right without knowing about it: level 60,
elite, the heroic-only bosses, the last boss's own drop. On top of that a mythic has:
  * stronger creatures (data/balance/monster_difficulty.json "mythic", world/difficulty.factor)
  * three affixes, the same three everywhere until the next market day (affixes_of; the Unmapped's own rule runs them)
  * one new ability on every boss (combat/encounters/mythic_twists.py)
  * a wing that isn't open on any other difficulty, with two bosses of its own (WINGS; tools/handbuilt_mythic_wings.py)
  * item level 73, all of it epic, and five Frontier Crowns a boss (tools/build_mythic.py has their shelf)
It opens for a dungeon once the account has beaten that dungeon's last boss on heroic, and it's once a market day, apart from the heroic.
"""
import random

ITEM_LEVEL, TRASH_ITEM_LEVEL = 73, 70
CROWNS_PER_BOSS = 5
CROWN = "frontier_crown"
SEASON = "Mythic 1"

#: run -> its wing: the map, the door to it (map, x, y), where you stand on each side, what shuts it and what's said
WINGS = {
    "Ragefire Chasm": dict(zone="Ragefire Chasm: The Drained Lake", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_volcanic_fissure"), how="rockslide",
                           shut="The passage is full of fallen rock. It's warm, and there's air coming through the gaps.",
                           opened="The rockslide's gone. Somebody pushed it out from the other side."),
    "Wailing Caverns": dict(zone="Wailing Caverns: The Dreamers' Meadow", art=("dungeon_props/fr_root_wall", "cave_entrances/ent_root_cave"), how="hole",
                            shut="There's a skin of roots over the floor here. It gives a little when you stand on it, and it sounds hollow.",
                            opened="The roots have let go, and there's a hole. There's daylight coming up out of it."),
    "Shadowfang Keep": dict(zone="Shadowfang Keep: The Howling Cellar", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                            shut="The cellar door's locked. Behind it, something stops what it was doing and listens.",
                            opened="The cellar door's open, and somebody's lit the candles on the way down."),
    "Blackfathom Deeps": dict(zone="Blackfathom Deeps: The Dry Side", art=("dungeon_props/vz_flooded_stair", "cave_entrances/ent_door_stairs_down_b"), how="hole",
                              shut="There's a stair under the water here. You can see about nine steps of it.",
                              opened="The water's gone out of the stair. You can see all the way down."),
    "The Meridian Athenaeum": dict(zone="The Meridian Athenaeum: Late Returns", art=("dire_maul/props/dm_bookcase", "cave_entrances/ent_door_ae_stair_down"), how="door",
                                   shut="This bookcase is on hinges. It doesn't move. There's a small brass slot in it, marked Returns.",
                                   opened="The bookcase has swung open. A card on it says, 'The Late Desk is now being staffed.'"),
    "Scarlet Monastery: Cathedral": dict(zone="Scarlet Monastery: The Confessional", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                                         shut="There's a narrow door behind the altar. It's been painted over the same red as the wall, more than once.",
                                         opened="The paint's cracked all the way round the little door, and it's standing open."),
    "Uldaman": dict(zone="Uldaman: The Empty Cell", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_kharad_vault"), how="door",
                    shut="It's a Titan door with no handle on this side. On most doors you'd call that a mistake.",
                    opened="The door with no handle is open. All the lights inside are pointing inwards."),
    "The Gravity Foundry": dict(zone="The Gravity Foundry: The Upside Floor", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_engine_hatch"), how="hole",
                                shut="There's a hatch in the ceiling with a sign on it. It says, 'Mind Your Head, Then Your Feet.'",
                                opened="The hatch in the ceiling's open, and your hair's standing up."),
    # ---------------------------------------------------------------- the second eight (tools/handbuilt_mythic_wings_2.py, 24 Dec 2026)
    "Razorfen Kraul": dict(zone="Razorfen Kraul: The God's Hollow", art=("deadwind/props/dw_thornbush", "cave_entrances/ent_exit_bramble"), how="hole",
                           shut="The thorns have grown shut here, and there are small stones piled up in front of them, hundreds of them. Somebody's whispering on the other side.",
                           opened="The thorns have opened, and they're in flower. The whispering's stopped. It feels as if something's drawn a breath."),
    "Durnholde Keep": dict(zone="Durnholde Keep: The Fighting Pit", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                           shut="It's a stair that's been bricked up, and the bricks don't match the wall. If you put your hand on them, you can feel a crowd.",
                           opened="The bricks are down. There's sand on the steps, and somebody's raked it."),
    "The Thunderwell": dict(zone="The Thunderwell: The Breaking Cages", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_engine_hatch"), how="door",
                            shut="There's an iron door, and it's got a list of rules on it. The first one says that you mustn't talk to them. It hums when you touch it.",
                            opened="The door's been thrown open, and the frame's still smoking. There's a length of chain on the floor."),
    "Thunder Axe Fortress": dict(zone="Thunder Axe Fortress: The Axe Barrow", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_volcanic_fissure"), how="rockslide",
                                 shut="There's a wall of fallen stone here, and there are handprints on it, one on top of another. The orcs all walk round this end of the hall.",
                                 opened="The stone's been cut in half. It's a very clean cut, and it's been made from the inside."),
    "Scholomance": dict(zone="Scholomance: The Examination Hall", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down_b"), how="door",
                        shut="The brass plate says, 'QUIET PLEASE. EXAMINATION IN PROGRESS.' It's been up for eleven years. Somebody's scratched a tally in the wood under it.",
                        opened="The door's open, and there's a draft, and a lot of paper's moving about on the floor."),
    "The Eighth Ring": dict(zone="The Eighth Ring: The Ninth Ring", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_ae_stair_down"), how="door",
                            shut="It's a drawing of a door, on the wall, in white ink. The handle's very well done.",
                            opened="The drawing of the door is standing open."),
    "The King's Second Funeral": dict(zone="The King's Second Funeral: The Waiting Crypt", art=("deadwind/props/dw_open_grave", "cave_entrances/ent_sinkhole_stairs"), how="hole",
                                      shut="There's a fresh grave behind the throne. It's empty, and it's about your size.",
                                      opened="There's a stair in the grave now, and there's candlelight at the bottom of it. Somebody down there says your name."),
    "The Pumphouse": dict(zone="The Pumphouse: The Ninth Tank", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_engine_hatch"), how="hole",
                          shut="There's a hatch marked '9'. It's been welded, and then it's been welded again by somebody else.",
                          opened="The welds on number nine have gone, and they went from the inside."),
    # ---------------------------------------------------------------- the third eight (tools/handbuilt_mythic_wings_3.py, 24 Dec 2026)
    "Stromgarde Keep": dict(zone="Stromgarde Keep: The Held Gate", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                            shut="There's a barred gate. Somebody on the other side says, 'Halt.' He says it again about once a minute.",
                            opened="The gate's been unbarred. 'Advance,' says somebody, 'and be recognized.'"),
    "Widow's Lair": dict(zone="Widow's Lair: The Husbands' Gallery", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_cave_daylight"), how="hole",
                         shut="There's a curtain of white silk here, and it's been sewn shut, very neatly, with small stitches. There's something heavy hanging against the back of it.",
                         opened="The stitches have been cut. There's a man's glove on the ground, and it's new."),
    "The Plume's Throat": dict(zone="The Plume's Throat: The Rising Chamber", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_volcanic_fissure"), how="rockslide",
                               shut="The rock's bulging here, and it's too hot to touch. You put your hand near it, and it's moving, very slowly, in and out.",
                               opened="It's split. There's a hot wind coming up out of it, and it stops, and it starts again."),
    "The Black Ordu": dict(zone="The Black Ordu: The Burned Herd", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_side_charred_a"), how="rockslide",
                           shut="There's a burnt gate with a rockfall behind it. If you put your ear to the stone then you can hear hooves.",
                           opened="The gate's been kicked down from the inside, and there are hoofprints all over it, and they're smoking."),
    "Stratholme": dict(zone="Stratholme: The Toymaker's Workshop", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down_b"), how="door",
                       shut="It's a shop door with the blind down, and there's a card in the window. Something small taps on the glass, and then it's gone.",
                       opened="The blind's up, and the door's on the latch. There's a light on in the back."),
    "Ambermill Tower": dict(zone="Ambermill Tower: The Sealed Study", art=("dire_maul/props/dm_bookcase", "cave_entrances/ent_door_ae_stair_down"), how="door",
                            shut="There's a bookcase here that's never been pulled out from the wall. There's a white feather sticking out from under it.",
                            opened="The bookcase has swung open. There's a stair behind it, and there's dust on the stair, and there's something's little footprints in the dust."),
    "Vorgrun Hall: The Frozen Deep": dict(zone="Vorgrun Hall: Where Winter Started", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_ice_steps_b"), how="door",
                                          shut="It's a very small door, for giants. It's been wedged shut from the other side, and there's frost all round the edge of it.",
                                          opened="The door's open. It's snowing on this side of it as well now."),
    "Maraudon: Earth Song Falls": dict(zone="Maraudon: Zaetar's Grave", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_exit_bramble"), how="rockslide",
                                       shut="There's a slab here with a hand-print on it, as wide as you are. She leaned on it, for a long time.",
                                       opened="The slab's cracked right across, and there's a flower growing out of the crack."),
    # ---------------------------------------------------------------- the fourth eight (tools/handbuilt_mythic_wings_4.py, 24 Dec 2026)
    "The Lapidary": dict(zone="The Lapidary: The Eleventh Hall", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_exit_crystal"), how="rockslide",
                         shut="They've bricked this up, and they've done it in a hurry. There's light coming through the mortar. If you put your ear to it, there's one high note, and it doesn't stop.",
                         opened="The bricks have split, all of them, right down the middle. There's a great deal of light coming through."),
    "The Dead Letter Office": dict(zone="The Dead Letter Office: The Unsent Room", art=("dire_maul/props/dm_bookcase", "cave_entrances/ent_door_ae_stair_down"), how="door",
                                   shut="There's a pigeonhole with your name on it. It's locked. There's something in it.",
                                   opened="Your pigeonhole's open, and it goes back a good deal further than you'd think. There's a lamp on in there."),
    "The Eldest Sequoia": dict(zone="The Eldest Sequoia: The Heartwood Hollow", art=("dungeon_props/web_curtain", "cave_entrances/ent_root_cave"), how="hole",
                               shut="There's a crack in the heartwood here, where the drill went by. You couldn't get a hand in. There's an owl's feather stuck in it.",
                               opened="The crack's opened. It isn't the drill that's done it. It's opened from the inside, the way that a bud does."),
    "The Foundations": dict(zone="The Foundations: The Other Light", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_sinkhole_stairs"), how="hole",
                            shut="There's a grate in the floor, and every so often there's a light underneath it. It flashes once. You count to ten, and it flashes twice.",
                            opened="The grate's been lifted off, and there's a stair going down. It's a lighthouse stair, and it's the wrong way up."),
    "Scarlet Monastery: Library": dict(zone="Scarlet Monastery: The Sealed Stacks", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                                       shut="It's an iron gate with nine locks on it. There's a list of names on the wall next to it, and there's a line through eight of them.",
                                       opened="All nine of the locks are open. They've been opened from the inside, and there's black ink on the keys."),
    "The Oubliette": dict(zone="The Oubliette: The Unnamed Cells", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_stairs_down_b"), how="door",
                          shut="There's a door here, and your eye keeps sliding off it. You've walked past it twice. You can't think why you didn't say anything.",
                          opened="You can see the door now. It's open, and there's a blank card on the floor in front of it."),
    "Dire Maul: The Capital Gardens": dict(zone="Dire Maul: The Overgrown Terrace", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_bramble"), how="door",
                                           shut="There's a garden gate here, and it won't open. You can hear shears on the other side, going very fast.",
                                           opened="The gate's been pushed open from the other side, by a branch. The shears have stopped."),
    "Khaz Varun, the Black Hollow": dict(zone="Khaz Varun: The Singers' Hollow", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_kharad_vault"), how="door",
                                         shut="It's a giant's door, and it's warm. There's a rune cut into it, forty feet across, and it only means 'QUIET'.",
                                         opened="The door's open a crack, and there's a red light in it. Whoever was singing has gone on to the second verse, and they're rushing it."),
    # ---------------------------------------------------------------- the fifth eight (tools/handbuilt_mythic_wings_5.py, 25 Dec 2026)
    "The Drover's Rest": dict(zone="The Drover's Rest: The Blind Canyon", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_ship_hatch"), how="hole",
                              shut="There's a gap at the back of the cave here, and it's been blocked up with stones. They're big ones. A giant's hand would've done it, but he'd gone by then. It must have been the dogs.",
                              opened="The stones have been pushed out from the other side. It's dark through there, and there's a calf crying."),
    "Scarlet Monastery: Armory": dict(zone="Scarlet Monastery: The Relic Vault", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_stairs_down"), how="door",
                                      shut="It's an iron door with eleven seals on it. Each one's got a commander's mark, and a date, and the dates aren't very far apart.",
                                      opened="The seals are all broken, and the door's open. There's a red carpet, and at the end of it something's turned its head."),
    "The Admiralty Yards: The Slipways": dict(zone="The Admiralty Yards: The Condemned Slip", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_engine_hatch"), how="hole",
                                              shut="It's a brick wall across the end of the shed, and it's newer than the shed. There's a notice on it, with a seal. It's the date that's been scratched out.",
                                              opened="There's a hole in the bricks, as if something's leaned on it from the other side. There's bunting on the floor."),
    "Maraudon: The Wicked Grotto": dict(zone="Maraudon: The Satyr Cellars", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                                        shut="There's a low iron-bound door here, and it's sweating. It smells sweet. You find that you've started to tell it about something.",
                                        opened="The door's open. There's a cup on the step, and it's full, and somebody's set it down where you'd see it."),
    "The Cabinet of Stars": dict(zone="The Cabinet of Stars: The Dark Room", art=("dire_maul/props/dm_bookcase", "cave_entrances/ent_door_crystal_rift"), how="door",
                                 shut="There's a drawer here that's as tall as you are, and there's no number on it. It's been painted over, more than once, and the paint keeps going black.",
                                 opened="The drawer's open. The lamps nearest to it have all gone out."),
    "The Mother Vein": dict(zone="The Mother Vein: The Far Workings", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                            shut="They've bricked this up, and they've put up a sign that says 'DON'T KNOCK'. You'd like to. You can hear that somebody else would as well.",
                            opened="The bricks are all on this side of the hole. Whoever it was came from the other one."),
    "The Exclusion Zone": dict(zone="The Exclusion Zone: The Fourth Reactor", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_foundry"), how="door",
                               shut="There's a steel door that isn't on any of the plans. It's warm. There's a light over it, and it's green.",
                               opened="The door's open. The light over it's still green, and the plastic's run down the wall."),
    "Hearthglen": dict(zone="Hearthglen: The Vigil", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                       shut="It's a chapel gate, and it's shut, and there's a light in the window over it. There's a mat, and it says 'WELCOME HOME'.",
                       opened="Somebody's left the gate on the latch. It's what you do, if you think that they'll be late."),
    # ---------------------------------------------------------------- the sixth eight (tools/handbuilt_mythic_wings_6.py, 25 Dec 2026)
    "The House That Stayed": dict(zone="The House That Stayed: The Root Cellar", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_foundry"), how="door",
                                  shut="It's the door to the cellar, and it's stuck. It's warm to the touch. There's something heavy moving about on the other side, and then it stops.",
                                  opened="The door's been pushed open from below, and the top step's cracked right across. It's warm down there, and it smells of earth."),
    "The Weather House": dict(zone="The Weather House: The Storm Vault", art=("dire_maul/props/dm_bookcase", "cave_entrances/ent_door_crystal_rift"), how="door",
                              shut="It's an iron door, and it's been painted over to look like the wall. There's a wet patch under it. The notice says 'Do Not Open. Everything Is Fine.'",
                              opened="The paint's cracked all the way round, and the door's come off its bar. You can hear it raining in there."),
    "The Clutch": dict(zone="The Clutch: Where They Fell", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                       shut="There's a hole in the floor of the nest here, and somebody's woven it shut. They've done it in a hurry. There's a long scratch on the edge of it, from the inside.",
                       opened="The weaving's been pulled out. You can see right down through it to the ground, and it's a very long way."),
    "Jaedenar": dict(zone="Jaedenar: The One They Got Wrong", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                     shut="There's a gate, and it's got four padlocks on it, and they're all on this side. There's a note, and it's been signed by everybody. It says, 'We'll sort it out on Monday.'",
                     opened="The padlocks are in a neat pile on the floor. They've been opened very carefully, from the inside, by somebody who didn't have a key."),
    "The Marrow Shaft": dict(zone="The Marrow Shaft: The Old Bones", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                             shut="They've piled rubble up against this, and it's been done from the other side. There's a warm light round the edge. Something growls.",
                             opened="The rubble's been dug away, and there's blood on the stones. The light's a good deal brighter."),
    "Stratholme: Service Entrance": dict(zone="Stratholme: The Carters' Rest", art=("dungeon_props/gothic_gate", "cave_entrances/ent_door_stairs_down"), how="door",
                                         shut="It's a front door with a brass number on it, and it's locked. The windows are boarded up. The nails have all been driven in from the other side.",
                                         opened="It's on the latch. There's a lamp burning at the top of the stairs, and somebody's started to count."),
    "Grom's Rest": dict(zone="Grom's Rest: The Deep Cut", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                        shut="The ground's cracked here, and it's cracked in a dead straight line. You put your hand on it, and it's shaking. It hasn't stopped since the day.",
                        opened="The crack's opened up, wide enough for two. There's a red light in it, and there's a sound like somebody drawing in a breath."),
    "The First Spring": dict(zone="The First Spring: The Dry Font", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_crystal_rift"), how="hole",
                             shut="There's a stone slab in the floor here, and there's a cup carved in it, upside down. You put your ear to it. There's no water down there at all.",
                             opened="The slab's been slid to one side. The water's running across the floor and in at the hole, and you can't hear it land."),
    # ---------------------------------------------------------------- the seventh eight (tools/handbuilt_mythic_wings_7.py, 25 Dec 2026)
    "The Great Cat's Den": dict(zone="The Great Cat's Den: Behind the Wall", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                                shut="There's a hole here in the bottom of the wall, and somebody's stuffed it with a sack. It's been chewed from the inside. You can hear breathing.",
                                opened="The sack's gone. The hole's a good deal bigger than it was, and there's a cold smell coming out of it."),
    "The Unanswered": dict(zone="The Unanswered: The First Lamp", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                           shut="There's a trap door here with a lamp standing on it. The card says, 'This one was here when we came.' There's nothing else on it.",
                           opened="The lamp's been moved to one side, and the trap's open. There's a stair. It goes down for a great deal longer than you'd like."),
    "The Big One": dict(zone="The Big One: The Drowned Fleet", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_crystal_rift"), how="hole",
                        shut="There's a patch here where the water's gone dark. You put your face up close, and there's a light in it, a long way down, and it's swinging from side to side.",
                        opened="The dark's opened up, and there's a way through it. The lamp's still swinging. It looks as though somebody's telling you to come in."),
    "Gurbashi Arena": dict(zone="Gurbashi Arena: The Champions' Vault", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                           shut="It's the stair that they carry the losers down. There's a chain across it, and the step's worn in the middle.",
                           opened="The chain's down. The crowd's gone quiet, and they're all looking at the stair."),
    "The Bloodsail Raider": dict(zone="The Bloodsail Raider: The Flooded Hold", art=("sky/props/ab_vault_door", "cave_entrances/ent_door_foundry"), how="door",
                                 shut="There's a hatch here, nailed down with a good many more nails than it needs. You can hear a pump working, somewhere underneath.",
                                 opened="The nails have all come up out of the wood by themselves. The pump's stopped."),
    "Mazthoril": dict(zone="Mazthoril: The Buried Court", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                      shut="There's gold heaped up against the wall here, higher than your head. None of the whelps will go near that end of it.",
                      opened="The whole heap's slid. There's black marble under it, and there's a hole that somebody's cut, and a cold light coming up."),
    "Darkwhisper Gorge": dict(zone="Darkwhisper Gorge: The Far Side", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                              shut="It's a door with a hundred years of seals on it. There's a gap at the bottom, no wider than a man, and it's dark, as if somebody's standing in the light.",
                              opened="All of the seals are still on it, and not one of them's been broken. It's only that the gap's empty now."),
    "Scarlet Monastery: Graveyard": dict(zone="Scarlet Graveyard: The Fever Pit", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_exit_tower_door"), how="hole",
                                         shut="There's a gate at the back of the yard, and there's a cross been painted on it, in white. Somebody's digging on the other side.",
                                         opened="The gate's open, and the digging's stopped. You can hear something else now, that it had been covering up."),
    # ---------------------------------------------------------------- the eighth eight (tools/handbuilt_mythic_wings_8.py, 25 Dec 2026)
    "Jintha'Alor": dict(zone="Jintha'Alor: Above the Last Step", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                        shut="There's a gap in the rock here, going up. It's howling like a chimney, and there's ice coming out of it. You couldn't stand up in that.",
                        opened="The wind's dropped. There's a pair of handprints in the frost, a little way up, and then there's another."),
    "The Stair Under the Stair": dict(zone="The Stair Under the Stair: The White Roost", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                                      shut="There's a crack here with white feathers blowing out of it. You can't get your shoulders in. There's something big on the other side, breathing.",
                                      opened="The crack's been pulled wider, by something with claws. The feathers are up to your ankles."),
    "The Dipping House": dict(zone="The Dipping House: The Chapel of Stubs", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                              shut="It's a small plain door, and there's a line of light under it. Somebody's reading a list of names on the other side. You oughtn't to interrupt.",
                              opened="The door's open, and the light's a good deal lower than it was. Nobody's reading."),
    "The Last Lamp": dict(zone="The Last Lamp: The Lower Store", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                          shut="It's a heap of broken glass, as high as the wall, and there's a hatch under it. You can hear somebody moving boxes.",
                          opened="The glass has slid off, and the hatch is open. There's a ladder, and there's a light going to and fro at the bottom."),
    "The Hall of Sorting": dict(zone="The Hall of Sorting: The Struck Gallery", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_door_crystal_rift"), how="hole",
                                shut="There's a spot of ink on the floor, no bigger than a penny. It's wet. The hall's been cleaned every night for ten thousand years, and it's gone round it.",
                                opened="It isn't the size of a penny now. It's the size of a well, and there's a stair in it, and a long row of alcoves."),
    "The Royal Hive": dict(zone="The Royal Hive: The Nursery", art=("dungeon_props/web_curtain", "cave_entrances/ent_exit_bramble"), how="hole",
                           shut="There's a round plug of wax in the wall, and it's warm. There's something behind it, tapping, very patiently.",
                           opened="The wax has been pushed out from the inside, all in one piece, and it's been set down tidily by the wall."),
    "The Founders' Deep": dict(zone="The Founders' Deep: The Eighth Tomb", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
                               shut="There are seven niches with a founder in each, and then there's this. It's been bricked up, and somebody's plastered over the bricks, and the plaster's been painted to look like the wall.",
                               opened="The plaster's come away in one piece. There's red light behind it."),
    "Tin Tamat": dict(zone="Tin Tamat: The Caravanserai", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
                      shut="The sand's banked up to the ceiling at this end. If you put your ear to it, there's a bell, very faint, a long way in.",
                      opened="The sand's run out across the floor like water, and there's the top of an arch behind it, and a lamp."),
    # ---------------------------------------------------------------- the ninth (tools/handbuilt_mythic_wings_9.py, 25 Dec 2026)
    "Sunken Grotto of the Deep": dict(zone="Sunken Grotto of the Deep: The Low-Tide Stair", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_sinkhole_stairs"), how="hole",
        shut="There's a step behind the shrine, and there's black water over it. You can see another one, further down, and another under that.",
        opened="The water's gone out of the stair. It's dripping, and it's very dark, and there's a wind coming up it that smells of the bottom of the sea."),
    "The Hanging Deep": dict(zone="The Hanging Deep: The Granary of Veyl", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
        shut="There's a thick oak door here, right on its side. It won't move. You put your shoulder to it, and somebody on the other side puts their shoulder to it as well.",
        opened="The door's open, about a foot. There are nine bars on the floor inside it, and it's very quiet."),
    "The Lamplit House": dict(zone="The Lamplit House: The Empty Chair", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
        shut="There's a green door at the back of the hall, and it's meant for the servants. It's been locked with a key, and the key's been snapped off in it.",
        opened="The green door's open, and there's a smell of goose. A bell's ringing down there, over and over."),
    "The Broodspiral": dict(zone="The Broodspiral: The Bottom of the Dig", art=("undercity/props/uc_floor_grate", "cave_entrances/ent_sinkhole_stairs"), how="hole",
        shut="The wall of this cell's been sealed with resin, and it's a foot thick. If you put your ear to it, you can hear digging. It's a long way down.",
        opened="The resin's been cut out in one clean circle. The digging's stopped."),
    "Shadowpine Altar": dict(zone="Shadowpine Altar: The Asking Room", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
        shut="There's a door behind the altar with thirteen bolts on it. Twelve of them have been clawed off. The last one's been shot home from this side, and it's as good as new.",
        opened="The thirteenth bolt's been drawn. There's moonlight on the stair, and it's coming from below."),
    "Plague Depths": dict(zone="Plague Depths: The Volunteers' Ward", art=("dungeon_props/gothic_gate", "cave_entrances/ent_exit_tower_door"), how="door",
        shut="It's a clean white door with a round window in it. There's a sign on a hook that says 'Quiet Please, Patients Sleeping'. There's no handle on this side.",
        opened="The sign's been turned round. It says 'Visitors Welcome'."),
    "Vorgrun Hall: The Upper Hall": dict(zone="Vorgrun Hall: The Kings' Row", art=("dungeon_props/bbc_rubble", "cave_entrances/ent_collapsed_mine"), how="rockslide",
        shut="There's a wall of ice behind the throne, and it's as clear as a window. There are chairs on the other side of it, a long way back, and there's somebody in all of them.",
        opened="The ice has come down in one sheet. It's very quiet in there, and it's so cold that your eyes hurt."),
    "The Deep Bloom": dict(zone="The Deep Bloom: The Room It Got Right", art=("dungeon_props/fr_root_wall", "cave_entrances/ent_root_cave"), how="hole",
        shut="This shelf's got real books on it. You take one down, and the pages are all blank but the first. It says, 'It was a very quiet room.' The shelf won't move.",
        opened="The shelf's folded itself back against the wall like a hand. There's lamplight, and somebody's reading out loud."),
}
WING_ZONES = {w["zone"]: run for run, w in WINGS.items()}


def doors():
    """{(map, x, y): run} of the wings' doors, and where each leads (tools/handbuilt_mythic_wings.py holds the spots)."""
    global _DOORS
    if _DOORS is None:
        from tools.handbuilt_mythic_wings import OUTSIDE
        _DOORS = {(m, x, y): run for run, (m, (x, y), _back) in OUTSIDE.items()}
    return _DOORS


_DOORS = None


def _tm(tm=None):
    if tm is not None:
        return tm
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def has_mythic(run):
    return run in WINGS


def final_boss(run):
    """The boss whose heroic kill opens a dungeon's mythic: the one who carries its heroic-only item (data/items/heroic_rewards.json)."""
    from world import atlas
    from world.heroic import rewards
    d = next((r for r in atlas.catalogue() if r["run"] == run), None)
    names = atlas.bosses_for(d, "normal") if d else []
    only = rewards().get("heroic_only") or {}
    return next((b for b in names if b in only), names[-1] if names else None)


def unlocked(run):
    from world import atlas
    b = final_boss(run)
    return bool(b) and atlas.record().has_killed(b, "heroic")


def locked_today(run, clock, tm=None):
    from world.heroic import day_of
    return (getattr(_tm(tm), "mythic_locks", None) or {}).get(run) == day_of(clock)


def why_not(run, clock, tm=None):
    """Why a mythic run can't start now, in the words the door shows, or None."""
    if not has_mythic(run):
        return "There's no mythic here."
    if not unlocked(run):
        return f"Mythic opens here once you've beaten {final_boss(run)} on heroic."
    if locked_today(run, clock, tm):
        return "You've run its mythic today. It opens again at the next market day."
    return None


def start(run, clock, tm=None):
    """Begin a mythic run. -> (ok, message)."""
    from world.heroic import day_of
    tm = _tm(tm)
    no = why_not(run, clock, tm)
    if no:
        return False, no
    if getattr(tm, "mythic_locks", None) is None:
        tm.mythic_locks = {}
    tm.mythic_locks[run] = day_of(clock)
    tm.heroic_run = tm.mythic_run = run
    tm.mythic_affixes = affixes_of(day_of(clock))
    return True, f"Mythic {run}: {names_of(tm.mythic_affixes)}. {WINGS[run]['opened']}"


def active(zone_name=None):
    """True on a mythic run, standing where it counts."""
    try:
        tm = _tm()
    except Exception:                                   # noqa: BLE001
        return False
    run = getattr(tm, "mythic_run", None)
    if not run or run != getattr(tm, "heroic_run", None):
        return False
    from world.heroic import active as _heroic
    return _heroic(zone_name)


# ------------------------------------------------------------------------------------------- the affixes
#: three a day: one from each list, all of them the Unmapped's own (world/unmapped/affixes.py), so there's one set of words to learn.
#: Hollow Chests and Mulgore Dark belong to the Unmapped and stay there.
POOLS = (("fortified", "tyrannical", "overgrowth", "predators_instinct", "desperate_measures"),
         ("bursting", "sanguine_rot", "sea_pressure", "mimicry", "last_laugh", "reprisal", "blood_price"),
         ("parasites", "collector", "gravebound", "soulbound", "witness", "dread"))


def affixes_of(day):
    """The three affixes of a market day: the same for everybody, and never a pair that repeats each other."""
    from world.unmapped.affixes import CLASHES
    rng = random.Random(f"mythic {int(day)}")
    for _ in range(40):
        pick = [rng.choice(p) for p in POOLS]
        if not any(frozenset((a, b)) in CLASHES for a in pick for b in pick if a != b):
            return pick
    return [p[0] for p in POOLS]


def todays(clock):
    from world.heroic import day_of
    return affixes_of(day_of(clock))


def running():
    """The affixes of the run you're on, or []."""
    if not active():
        return []
    return list(getattr(_tm(), "mythic_affixes", None) or [])


def names_of(affixes):
    from world.unmapped.affixes import AFFIXES
    return ", ".join(AFFIXES[a][0] for a in affixes if a in AFFIXES)


def words_of(affix):
    """(name, what it does)."""
    from world.unmapped.affixes import AFFIXES
    n, _tier, text = AFFIXES[affix][:3]
    return n, text


_NORM = None


def norm(name):
    """An ordinary boss's own damage dial on mythic (data/balance/mythic_bosses.json, tools/sim_mythic.py --old), so no one of them is a wall."""
    global _NORM
    if _NORM is None:
        import json
        from pathlib import Path
        try:
            _NORM = json.loads((Path(__file__).resolve().parent.parent / "data/balance/mythic_bosses.json").read_text(encoding="utf-8"))["bosses"]
        except (OSError, ValueError):
            _NORM = {}
    return float(_NORM.get(name, 1.0))


def factor(monster, what):
    """What a mythic run multiplies one creature by, on top of its heroic numbers (world/difficulty.factor)."""
    from world.difficulty import table
    row = table().get("mythic") or {}
    boss = bool(getattr(monster, "is_boss", False))
    f = float((row.get("boss" if boss else "trash") or {}).get(what, 1.0))
    if boss and what == "damage":
        f *= norm(getattr(monster, "name", None))
    today = getattr(monster, "_mythic", None) or ()
    if ("tyrannical" if boss else "fortified") in today:
        f *= 1.30 if what == "health" else 1.15
    return f


# ------------------------------------------------------------------------------------------- the doors
def install_doors(zones):
    """{name: tilemap}: every wing's door on its old map, with the picture of what shuts it (ui/tilemap_renderer swaps it for the open one on a
    mythic run, and only then does the door glow). Runs on every launch, after the maps are ready."""
    for (m, x, y), run in doors().items():
        tm = zones.get(m)
        if tm is None or any(lm.get("mythic") for lm in tm.landmarks):
            continue
        tm.set_tile(x, y, "portal", "interaction")
        tm.collision_layer[y][x] = None
        shut, opened = (f"assets/tiles/{p}.png" for p in WINGS[run]["art"])
        tm.landmarks.append({"sprite_key": shut, "open_sprite": opened, "mythic": run, "anchor_x": x - 2, "anchor_y": max(0, y - 4),
                             "width_tiles": 5, "height_tiles": min(5, y + 1), "rotation": 0})


def links():
    """[(zone, x, y, to, tx, ty)] both ways, for world/portal_manager.py."""
    from tools.handbuilt_mythic_wings import DOOR, OUTSIDE, START
    out = []
    for run, (m, door, back) in OUTSIDE.items():
        w = WINGS[run]["zone"]
        out += [(m, *door, w, *START[w]), (w, *DOOR[w], m, *back)]
    return out


def door_run(zone_name, x, y):
    return doors().get((zone_name, x, y))


def door_refusal(zone_name, x, y):
    """The words at a wing's door when it isn't open, or None (an open one, or no wing's door)."""
    run = door_run(zone_name, x, y)
    if run is None or active(zone_name):
        return None
    return WINGS[run]["shut"]


# ------------------------------------------------------------------------------------------- what it pays
def crowns(count=CROWNS_PER_BOSS):
    from world.gathering_manager import get_gathering_node_manager
    mat = get_gathering_node_manager().make_material_instance(CROWN)
    if mat is not None:
        mat.quantity = count
    return mat


def mythic_def(item_def, item_level=ITEM_LEVEL):
    """A mythic boss's drop: the same piece at 73, and always epic."""
    import copy
    from world.heroic import heroic_def
    d = copy.deepcopy(item_def)
    d.pop("heroic", None)
    d["rarity"] = "epic"
    out = heroic_def(d, item_level)
    out["heroic"] = "mythic"
    return out
