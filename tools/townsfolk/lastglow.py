"""Lastglow's people: the Oaren's vigil at the edge of the Glow Plains, the Darklight Abyss's town (10 Dec 2026,
claude/underwater_zone_brief.md, the finishing list's step 3).

Kyle, 10 Dec 2026: "underwater towns are mostly all Oaren people. Some surface dwellers are allowed down there but very
few". Lastglow is a vigil, not a home, so its Oaren are the ones who keep watch, the ones who mourn and the ones who
can't stay away, with two surface folk on the Guest Stones. The Oaren speak in light, so what they say is what their
light says. None of them sells or trains; since the second tide (11 Dec 2026) six give
quests (tools/sea_abyss_quests.py), so five more live here to keep the vigil full. The Earthborn carry "_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Watchfire
    ("lg_tf_oaren_fire_tender", "Watchfire-Tender", "oaren", F, "The Watchfire",
     "The watch-light has burned here since before Tidelight had its first street. If it ever goes out, the whole "
     "city will feel it, so I don't sleep much."),
    ("lg_tf_oaren_lamp_bearer", "Lamp-Bearer", "oaren", M, "The Watchfire",
     "I carry the watch-light's flame down to the trench's lip every night, and back up every morning. It's a long "
     "walk in the dark, and I sing the whole way."),
    ("lg_tf_oaren_young_watcher", "Young Watcher", "oaren", F, "The Watchfire",
     "This is my first year on the vigil, and my light still jumps every time the dark moves. The old ones say it "
     "stops jumping after a century or two."),
    # ---- the Wardens' Hall
    ("lg_tf_oaren_spear_warden", "Spear-Warden", "oaren", M, "The Wardens' Hall",
     "We hold the vigil in shifts, a month at a time, and then we go home to Tidelight to remember what light looks "
     "like. My month's nearly over, and I'm counting the days."),
    ("lg_tf_oaren_shield_warden", "Shield-Warden", "oaren", F, "The Wardens' Hall",
     "My shield's a single shell from the deep beds, and it's turned a horror's claw three times. I polish it every "
     "evening and thank it, because it's earned that."),
    ("lg_tf_oaren_wounded_warden", "Wounded Warden", "oaren", M, "The Wardens' Hall",
     "Something came up the trench last month and took my arm's light with it. The menders say it'll come back. I'm "
     "not sure they believe it either."),
    # ---- the Mourners' Steps
    ("lg_tf_oaren_grieving_one", "Grieving One", "oaren", F, "The Mourners' Steps",
     "My brother went down the trench to look at the door, a hundred years ago, and he never came up. I come here "
     "every week and dim my light for him."),
    ("lg_tf_oaren_old_mourner", "Old Mourner", "oaren", M, "The Mourners' Steps",
     "We've mourned the ones behind the door for so long that nobody remembers their names, only that they had them. "
     "That's the saddest thing I know."),
    ("lg_tf_oaren_veil_keeper", "Veil-Keeper", "oaren", F, "The Mourners' Steps",
     "The dead veils drift up out of the trench and settle on the Steps. We don't move them, because they came a "
     "long way to be here."),
    # ---- the Old Stones
    ("lg_tf_oaren_stone_reader", "Stone-Reader", "oaren", M, "The Old Stones",
     "These stones were laid before the vigil, by Oaren who lived down here once. The carvings say they were happy. "
     "They don't say what happened next."),
    ("lg_tf_oaren_ruin_sweeper", "Ruin-Sweeper", "oaren", F, "The Old Stones",
     "I sweep the silt off the old stones so the carvings can breathe. It comes back every night, and I sweep it "
     "again every morning, and that's how we remember."),
    # ---- the Trench Window
    ("lg_tf_oaren_lip_watcher", "Lip-Watcher", "oaren", M, "The Trench Window",
     "From the Window you can see the trench go down and down, and on a still night a light at the very bottom. "
     "It's not ours, and it's not the angler's either."),
    ("lg_tf_oaren_counter", "Counter of Lights", "oaren", F, "The Trench Window",
     "I count the lights that move in the trench, every night, and I carve the count on a shell. The count's gone "
     "up every year for nine years."),
    # ---- the Shelf Stair
    ("lg_tf_oaren_stair_warden", "Stair-Warden", "oaren", M, "The Shelf Stair",
     "Everyone who comes down the Stair gets one warning, and this is yours. The Abyss doesn't care how brave you "
     "are, so be careful as well."),
    # ---- the Guest Stones
    ("lg_tf_earth_photographer", "Kenji Morimoto", "human", M, "The Guest Stones",
     "I photographed the deep sea for a museum in Tokyo, and none of my cameras work here. I draw everything I see "
     "instead, and the Oaren glow at the drawings."),
    ("lg_tf_goblin_listener", "Listener Vex", "goblin", F, "The Guest Stones",
     "Fizzik's mother sent me to listen for leaks in the Last Bell, and now I listen to the trench instead. It "
     "hums, all night, and I'm the only goblin who'll admit it."),
    ("lg_tf_oaren_guest_watcher", "Guest-Watcher", "oaren", M, "The Guest Stones",
     "The two surface folk on these stones keep the vigil with us, and they don't have to. We gave them a stone each "
     "to sit on, and that's a great honour."),
    # ---- the second tide's five (11 Dec 2026)
    ("lg_tf_oaren_flame_keeper", "Flame-Keeper", "oaren", F, "The Watchfire",
     "Every night I hand the flame to the lamp-bearer and take it back every morning. In between I worry, which is "
     "the main part of the job."),
    ("lg_tf_oaren_new_warden", "New Warden", "oaren", M, "The Wardens' Hall",
     "They sent me down from Tidelight last week, and I haven't stopped shaking yet. The old wardens say the shaking "
     "is how you know you're paying attention."),
    ("lg_tf_oaren_step_sitter", "Step-Sitter", "oaren", F, "The Mourners' Steps",
     "Nobody in particular is mine to mourn. I sit on the Steps so the ones who do don't have to sit alone, and that "
     "seems to help them."),
    ("lg_tf_oaren_silt_brusher", "Silt-Brusher", "oaren", M, "The Old Stones",
     "The sweeper misses some of the silt, so I brush it off the stones with a brush made of my own shed fins. The carvings are "
     "softer every century, and I like to think the brushing slows it."),
    ("lg_tf_oaren_window_child", "Window-Child", "oaren", F, "The Trench Window",
     "The Window's off limits to me, but I can see the trench go all the way down from here. Don't tell the "
     "Lip-Watcher, because she'll glow at me."),
]
