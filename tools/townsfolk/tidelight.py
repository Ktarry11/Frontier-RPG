"""Tidelight's people: the Oaren's city, the Deep Coral's town (10 Dec 2026, claude/underwater_zone_brief.md, the
finishing list's step 3).

Kyle, 10 Dec 2026: "underwater towns are mostly all Oaren people. Some surface dwellers are allowed down there but very
few". Tidelight is the Oaren's own city, so it's nearly all Oaren, with three surface folk on the Guest Mat. The Oaren
speak in light, so what they say is what their light says, the way the surface folk have learned to read it. None of
them sells or trains; since the second tide (11 Dec 2026) seven give quests (tools/sea_coral_quests.py), so
five more live here to keep the city full. The Earthborn carry "_earth" in the id.
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Court of Light
    ("td_tf_oaren_court_attendant", "Court Attendant", "oaren", F, "The Court of Light",
     "I trim the First Light's lanterns every morning, slowly, one wick at a time. It's the most important job in "
     "Tidelight, and the dullest, and I wouldn't trade it."),
    ("td_tf_oaren_petitioner", "Patient Petitioner", "oaren", M, "The Court of Light",
     "I've been waiting to speak to the council for eleven days, which is very quick for us. My question's about the "
     "coral-cutters, and I'm afraid the answer will be patience again."),
    ("td_tf_oaren_young_scribe", "Young Scribe", "oaren", F, "The Court of Light",
     "The elders carve everything they decide into shell, and I carry the tablets. Some of them are so old that the "
     "light in the carving has nearly gone out."),
    # ---- the Wardens' Ring
    ("td_tf_oaren_recruit", "Nervous Recruit", "oaren", M, "The Wardens' Ring",
     "My armour's too big, and my spear's too long, and the captain says I'll grow into both. My light flickers when "
     "I'm frightened, so the naga will know exactly how I feel."),
    ("td_tf_oaren_drill_warden", "Drill-Warden", "oaren", F, "The Wardens' Ring",
     "We drill slowly here, a thrust, a turn, a breath, and then again. The surface folk laugh until they spar with "
     "us, and then they stop laughing."),
    ("td_tf_oaren_veteran", "Old Warden", "oaren", M, "The Wardens' Ring",
     "The last time the naga came this far, my light was as bright as that recruit's. That was four hundred years "
     "ago, and they were younger then too."),
    # ---- the Weavers' Terraces
    ("td_tf_oaren_silk_weaver", "Silk-Weaver", "oaren", F, "The Weavers' Terraces",
     "Sea-silk comes from a little shell that spins it, and it takes a year to gather enough for one sash. The naga "
     "steal it, and they weave it badly."),
    ("td_tf_oaren_dyer", "Light-Dyer", "oaren", M, "The Weavers' Terraces",
     "I dye the silk with light, so a sash can say something even when its wearer's asleep. This one says I'm not to "
     "be woken, and it's mine."),
    ("td_tf_oaren_frame_keeper", "Frame-Keeper", "oaren", F, "The Weavers' Terraces",
     "Every fan on these frames was trained by hand over three lifetimes. You can lean on the frames, but please "
     "don't lean on the fans."),
    # ---- the Pearl Beds
    ("td_tf_oaren_pearl_keeper", "Pearl-Keeper", "oaren", M, "The Pearl Beds",
     "These clams have grown pearls for us since before Tidelight had streets. A pearl takes a hundred years, so we "
     "plant them for our grandchildren's grandchildren."),
    ("td_tf_oaren_clam_singer", "Clam-Singer", "oaren", F, "The Pearl Beds",
     "The clams open wider when you glow at them gently, so I glow at them all day. They don't say anything back, "
     "but they're very good listeners."),
    ("td_tf_oaren_bed_tender", "Bed-Tender", "oaren", M, "The Pearl Beds",
     "Something's eating the edges of the deep beds, below the Shelf, and it isn't the crown-of-thorns. The elders "
     "told me not to speak of it, so I'm only telling you."),
    # ---- the Lightwell of Tidelight
    ("td_tf_oaren_well_watcher", "Well-Watcher", "oaren", F, "The Lightwell of Tidelight",
     "When the Lightwell flickered last month, every light in the city flickered with it. We all felt it at once, "
     "and nobody's said a word about it since."),
    ("td_tf_oaren_lamp_lighter", "Lamp-Lighter", "oaren", M, "The Lightwell of Tidelight",
     "Every lamp in Tidelight is lit from the well, and I carry the light out to them. It's a long walk, slowly, and "
     "I know every street by its glow."),
    ("td_tf_oaren_old_singer", "Old Singer", "oaren", F, "The Lightwell of Tidelight",
     "I sing the oldest song we have, the one about the door far below and the light that went behind it. The young "
     "ones think it's only a song, and I let them."),
    # ---- the Grove Path
    ("td_tf_oaren_path_warden", "Path-Warden", "oaren", M, "The Grove Path",
     "Everyone who comes up from the grove passes me, and I glow hello at all of them. The surface folk usually wave, "
     "and the naga never do."),
    ("td_tf_oaren_messenger", "Swift Messenger", "oaren", F, "The Grove Path",
     "They call me swift because I only take a day to cross the city. Your people would do it in an hour, I know, but "
     "you'd miss everything on the way."),
    # ---- the Guest Mat: the few surface folk the Oaren let stay
    ("td_tf_goblin_pearl_broker", "Pearl-Broker Zinny", "goblin", F, "The Guest Mat",
     "The Oaren won't sell me a single pearl, not for any price. They'll give me one if I sit with them for a day, "
     "though, so I've learned to sit."),
    ("td_tf_earth_linguist", "Professor Ama Owusu", "human", F, "The Guest Mat",
     "I taught linguistics in Accra, and now I'm trying to write down a language made of light. Halia's ahead of me, "
     "and I've never been so happy to be beaten."),
    ("td_tf_troll_seer", "Seer Kwame", "troll", M, "The Guest Mat",
     "Da Oaren let me stay because I'm patient, mon, more patient dan most trolls. Da loa are quiet down here, but da "
     "Oaren's light talks enough for everybody."),
    ("td_tf_oaren_guest_tender", "Guest-Tender", "oaren", F, "The Guest Mat",
     "I bring the surface folk food they can't eat and silk they can't wear, because that's how we welcome guests. "
     "They thank me every time, and I think they mean it."),
    # ---- the second tide's five (11 Dec 2026)
    ("td_tf_oaren_drill_partner", "Drill-Partner", "oaren", M, "The Wardens' Ring",
     "Every morning I spar with the recruit, slowly, so she can see what's coming. She's getting quicker, and I'm "
     "pretending not to notice so she keeps trying."),
    ("td_tf_oaren_silk_gatherer", "Silk-Gatherer", "oaren", F, "The Weavers' Terraces",
     "Before dawn, one strand at a time, I gather the silk the little shells spin. A whole season's work fits in my "
     "two hands, and I carry it up to the weavers like it might break."),
    ("td_tf_oaren_pearl_counter", "Pearl-Counter", "oaren", M, "The Pearl Beds",
     "Every pearl in the beds has a name, and I know all of them. The goblin broker asked me to sell her one, and I "
     "told her its name instead, and she looked very confused."),
    ("td_tf_oaren_court_sweeper", "Court-Sweeper", "oaren", F, "The Court of Light",
     "The silt falls on the Court of Light all day, and I sweep it off all day. The council says it's important "
     "work, and I've decided to believe them."),
    ("td_tf_oaren_lamp_child", "Lamp-Child", "oaren", M, "The Lightwell of Tidelight",
     "The smallest lamps are mine to carry, the ones for the doorways. When I'm old I'll carry the big ones, and "
     "when I'm very old I'll sit by the well and tell the lamp-children what to do."),
]
