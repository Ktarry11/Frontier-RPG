"""The mythic wings of Thunvald's far north: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by
tools/mythic_wings_data.py, which says how the rows read. The maps are tools/handbuilt_mythic_wings_28.py, the bosses' scripts are combat/encounters/mythic_wings_28.py and the
creatures' pictures are tools/thunvald_wings_art.py."""
from tools import handbuilt_mythic_wings_28 as W
from tools.build_underforge_loot import hot, pct

HW, HC, B, EC, BL, BF = "humanoid_warrior", "humanoid_caster", "elemental_bruiser", "elemental_caster", "beast_large", "beast_fast"
TIN, LOFT = W.FLOORS
BOSSES = {
    "The Label-Painter, Who'd Never Seen Her": (HC, "tw_label_painter", None, "arcane", ("Badger-Hair Brush", "Turpentine", "Holds Up Her Thumb", "Steps Back to Look", "Touches You Up", "A Dab of Pink", "She'd Been Told It Was Happy"), True, 2.8),
    "The Whale on the Label": (BL, "tw_label_whale", None, "physical", ("Flat of the Tail", "Catches You With the Corner", "Winks at You", "Over the Moon Again", "Peels at the Corner", "Squeaky Clean", "It Can't Stop Smiling"), True, 3.2),
    "The Organist, Who Played Her to Sleep": (HC, "tw_organist", None, "arcane", ("Left Hand, Low Down", "Right Hand, High Up", "And the Pedals", "Turns Two Pages at Once", "Taps His Foot", "Plays It Softer", "They Told Him to Stop"), True, 2.8),
    "The Lullaby, Which Nobody Finished": (B, "tw_lullaby", None, "physical", ("First Line", "Same Again, Lower", "Rocks the Floor", "Hums in Your Ribs", "All Three of Them", "Back to the Beginning", "It Only Wants the Last Line"), True, 3.2),
}
TRASH_ROWS = {
    W.T0A: (B, "tw_open_tin", (TIN,), "Sharp All Round the Edge", "physical", "Shuts With You in It", "stun"),
    W.T0B: (EC, "tw_labels", (TIN,), "Paper Cuts", "physical", "Stuck to Your Face", "debuff"),
    W.T0C: (HW, "tw_packer", (TIN,), "Paste-Pot", "physical", "Puts a Label on You", "debuff"),
    W.T1A: (B, "tw_low_note", (LOFT,), "You Feel It in Your Shins", "physical", "Rattles Your Fillings", "stun"),
    W.T1B: (EC, "tw_high_note", (LOFT,), "Right Between the Ears", "arcane", "Goes On a Bit Too Long", "dot"),
    W.T1C: (HW, "tw_bellows_man", (LOFT,), "Swings the Bellows-Pole", "physical", "Has the Wind Out of You", "stun"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Label-Painter, Who'd Never Seen Her": [("Palette Knife of the Tin Room", "main_hand", P, "dagger", "arcane_crit"), ("Smock With Pink on the Cuffs", "chest", A, "cloth", "healer"), ("Turpentine-Stained Gloves", "hands", A, "leather", "agility"), ("Ring of Dried Paint", "ring", A, None, "caster_crit")],
    "The Whale on the Label": [("Key for the Largest Size", "main_hand", P, "mace_2h", "strength_crit"), ("Lid of the Largest Size", "off_hand", P, "shield", "tank"), ("Best-Quality Spaulders", "shoulder", A, "plate", "crusader"), ("Paper-Thin Leggings", "legs", A, "leather", "rogue_crit")],
    "The Organist, Who Played Her to Sleep": [("Organ-Pedal Stompers", "feet", A, "mail", "tide_healer"), ("Music Stand", "main_hand", P, "staff", "holy"), ("Page-Turner's Cuffs", "wrist", A, "cloth", "haste_caster"), ("Tuning-Pipe Pendant", "neck", A, None, "high_healer")],
    "The Lullaby, Which Nobody Finished": [("Longest Pipe but One", "main_hand", P, "polearm", "strength_hit"), ("Hood for Nodding Off In", "head", A, "cloth", "spirit_healer"), ("Rocking-Chain Belt", "waist", A, "mail", "hunter"), ("Greaves of the Second Verse", "legs", A, "plate", "vanguard")],
}
TRINKETS = {
    "The Whale on the Label": ("First Label, the One He Kept Back", "a_crit", "It's the only one with its eyes open.",
        pct("on_crit", 16, 4, "my28_label", "Eyes Open", 3, {"attack_power": 270}, "Your critical strikes have a 16% chance to grant 270 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "The Lullaby, Which Nobody Finished": ("Stop Marked 'Softly'", "w_big", "It's an ivory knob on a stick. If you pull it out then everybody in the room lets go of their shoulders.",
        hot("on_heal_cast", 16, 5, "my28_stop", "Softly", 5, 1.9, "Your heals have a 16% chance to go on under their breath, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
}
LORE = {
    TIN: "Nobody who's bought a tin has ever been in here, and nobody who works in here has ever been north. They do nine hundred a day. The paste goes on, and the label goes round, and somebody smooths it down with a thumb. They've got a picture of her up over the door, so that they'll know what it's for. It's one of the labels.",
    LOFT: "It's from before the hammer. There were some of them, that first winter, who couldn't stand how she cried, and they built her this. They'd play all night, in turns, and she'd go off like a lamb, and nobody needed to hit her with anything. Then there was one night when she slept through, and the light went down. They nailed the door shut in the morning, and somebody went to Glodmark about a hammer.",
}
BOSS_LORE = {
    "The Label-Painter, Who'd Never Seen Her": "They gave her the job when she was sixteen. She asked them what it looked like, and they said that it was a whale, and it was very big, and it was *glad* to do it. So that's what she put. She's done it so many times that she could do it in her sleep. She's never asked to go and see. She's heard one or two things, on the stairs. She's put a bit more pink on it.",
    "The Whale on the Label": "It's been printed nine hundred times a day for six hundred years. If you tell people a thing for long enough then it gets up by itself. It's very jolly. It'll jump over the moon for you, and it'll do it again, and it'll do it again. It's never felt a thing in its life. It doesn't know that there's another one. It'd be the end of it, if it ever met her.",
    "The Organist, Who Played Her to Sleep": "He was good, and he was quick, and he found out that if you leaned on the low ones very softly then she'd stop. He used to talk to her through the pipes. He'd got as far as asking what she'd like to hear. They came up one morning, and they were kind about it, and they said, 'It's too *quiet*, do you see?' They thought that he'd gone home. He's been keeping his hand in.",
    "The Lullaby, Which Nobody Finished": "She'd nearly gone off. There was the one line to go, and that was when they came in and shut the lid. It's been going round and round up there in the pipes ever since, three voices, and it gets to the same place, and it stops, and it's got to start again from the beginning. It isn't angry. It's only that you can't put a thing like that down in the middle.",
}
