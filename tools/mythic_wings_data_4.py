"""The fourth eight mythic wings: who's in them, what they do, what they drop and what the Atlas says (docs/mythic_design.md). Read by tools/mythic_wings_data.py, which says how
the rows read. The maps are tools/handbuilt_mythic_wings_4.py and the bosses' scripts combat/encounters/mythic_wings_4.py."""
from tools import handbuilt_mythic_wings_4 as W
from tools.build_underforge_loot import hot, pct, proc

H, C, HR, B, BL, BF = "humanoid_warrior", "humanoid_caster", "humanoid_rogue", "elemental_bruiser", "beast_large", "beast_fast"
UW, UC = "undead_warrior", "undead_caster"
GEM, POST, ACORN, LAMP, SHELF, WORD, SWAN, CRADLE = W.FLOORS
BOSSES = {
    "The Apprentice's First Cut": (B, "ae_crystal_golem", None, "physical", ("Blunt Edge", "Slips", "Measures Once", "Cuts Twice", "Throws the Chisel", "Tries Again on You", "It Was Going So Well"), True, 2.8),
    "The Flaw, Which Spread": (B, "dw_shard_wraith", None, "physical", ("Hairline", "Straight Down the Grain", "You Can Hear It", "Every Facet at Once", "Finds Your Weak Place", "Comes Apart in Your Hands", "It Was There All Along"), True, 3.2),
    "The Man Who Licks the Stamps": (HR, "cv_courtier", None, "physical", ("Damp Slap", "Presses Down Hard", "Second Class", "Sticks You to the Desk", "Two More, for Luck", "Can't Feel His Tongue", "Six Million, So Far"), True, 2.6),
    "The Letter You Didn't Send": (BL, "cs_inkwyrm", None, "physical", ("Dear", "What I Meant to Say", "Crosses It Out", "Crosses You Out", "Four Pages, Both Sides", "Reads It Aloud", "You Kept It in a Drawer"), True, 3.0),
    "The Hollow's Owl": ("beast_fast", "cs_canopy_owl", None, "physical", ("Out of the Dark", "Both Feet", "Doesn't Make a Sound", "Turns Her Head Right Round", "Beats You Back", "Hooks an Eye", "She's Kept It for Four Hundred Years"), True, 2.8),
    "The Tree It Would've Been": (B, "md_dreamt_treant", None, "physical", ("First Branch", "Second Branch", "Four Hundred Rings", "Puts Its Roots Through You", "Blots Out the Sky", "Drops Something Heavy", "It Never Got Its Turn"), True, 3.2),
    "The Keeper of the Other Light": (H, "cv_drowned_keeper", None, "physical", ("Boathook in the Dark", "Oil Can", "Mind the Step, It's Up", "Trims the Wick", "Swings the Lantern", "Turns It on You", "Somebody's Got to Watch This Side"), True, 2.8),
    "What It Was a Signal For": (BL, "lev_abyssal_angler", None, "physical", ("Comes to the Light", "All of Its Teeth", "One Flash, Then Two", "Takes the Bottom Off the World", "Goes Dark on Purpose", "Swallows the Beam", "It's Been Answering for Years"), True, 3.2),
    "The Censor": (C, "sc_judicator", None, "physical", ("Black Ink", "Strikes You Out", "Not in Front of the Congregation", "Tears Out the Middle", "Burns the Rest", "Has Read All of Them", "Twice, Some of Them"), True, 2.8),
    "The Book That Reads You": (C, "dw_book_flock", None, "physical", ("Paper Cut", "Turns You Over", "Folds Your Corner Down", "Skips to the End", "Knows How You Finish", "Shuts on You", "It Couldn't Put You Down"), True, 3.0),
    "The One Whose Name They Took": (UC, "cs_mirror_shade", None, "physical", ("Puts Out His Hand", "Begins to Say It", "Waits for You to Say It", "Walks Beside You", "Says Yours Perfectly", "Stops Smiling", "You Were at His Wedding"), True, 2.8),
    "What Kept the Names": (C, "rd_hollow_echo", None, "physical", ("Asks What You're Called", "Asks Again", "Takes the First Letter", "Wears Somebody's Voice", "Reads From the Shelf", "Was a Baker, Once", "It Hasn't Got One of Its Own"), True, 3.0),
    "The Gardener, Who Kept Clipping": (H, "fw_deadwood_gardener", None, "physical", ("Long Shears", "Short Shears", "Cuts You Back", "Takes the Leader Out", "Ties You In", "Burns the Clippings", "He Can't Turn His Back on It"), True, 2.8),
    "What the Garden Wanted to Be": (B, "cs_overgrown_topiary", None, "physical", ("Comes Over the Wall", "Puts Down a Root", "Ten Thousand Springs at Once", "Lets Itself Go", "Grows Over You", "Thorns It Wasn't Allowed", "It Remembers Being a Forest"), True, 3.2),
    "The Lullaby, Third Verse": (C, "uf_choir_singer", None, "frost", ("Hush", "And Hush Again", "The Bit About the Wolf", "Hums It in Your Bones", "Loses the Tune", "Back to the First Line", "Nobody's Ever Stayed Awake for the Fourth"), True, 2.8),
    "What They Were Singing To": (B, "cv_chained_fire", None, "physical", ("Turns Over", "Kicks the Blanket Off", "One Eye Open", "It's Too Hot in Here", "Reaches for Somebody", "Takes a Very Big Breath", "It Was Only Ever Resting"), True, 3.2),
}
TRASH_ROWS = {
    W.LS: (B, "crystal_shardling_2", (GEM,), "Jagged Bit", "physical", "Gets In Your Boot", "bleed"),
    W.FC: (C, "wt_crystal_sentinel", (GEM,), "Glint", "holy", "Does Whatever You Do", "debuff"),
    W.GD: (B, "cs_shard_elemental_dim", (GEM,), "Handful of Grit", "arcane", "All in Your Eyes", "stun"),
    W.PS: (BF, "cs_quillwing", (POST,), "Perforated Edge", "physical", "Sticks to Your Face", "stun"),
    W.SO: (C, "cs_ink_thrall", (POST,), "Didn't Mean It", "shadow", "Says It Again, Smaller", "debuff"),
    W.IB: (B, "cs_page_golem", (POST,), "Splotch", "arcane", "Spreads", "dot"),
    W.NT: (B, "sapling_thorn", (ACORN,), "Feels for You", "physical", "Takes Root in You", "stun"),
    W.WV: (BF, "st_bark_beetle", (ACORN,), "Chews In", "nature", "Chews Out Again", "dot"),
    W.LF: (C, "cs_gold_sapling", (ACORN,), "Papery Slap", "nature", "Drops Its Gold", "buff"),
    W.FA: (BF, "abyss_abyssal_lanternfish", (LAMP,), "Small Cold Bite", "frost", "Blinks", "debuff"),
    W.DO: (UW, "abyss_drowned_thrall", (LAMP,), "Oil Drum", "physical", "Keeps the Flame Up", "buff"),
    W.MO: (BF, "cs_lantern_moth", (LAMP,), "Bumps the Glass, and You", "physical", "Dust Off the Dark Side", "dot"),
    W.CB: (B, "cs_animated_ledger", (SHELF,), "End of Its Chain", "physical", "Reads a Bit Out", "debuff"),
    W.PG: (BF, "cs_bookswarm", (SHELF,), "Torn Edge", "physical", "The Good Bit", "buff"),
    W.FN: (C, "cs_arcane_echo", (SHELF,), "Points at You", "holy", "See Under 'Sin'", "stun"),
    W.WD: (UC, "cs_drop_shade", (WORD,), "Whispers", "shadow", "Takes the Word Out of Your Mouth", "debuff"),
    W.TH: (B, "cs_wandering_orrery", (WORD,), "Files You", "arcane", "Strikes You Out", "stun"),
    W.SM: (UW, "md_drowned_novice", (WORD,), "Grabs Your Sleeve", "physical", "Do You Know Me", "heal"),
    W.CY: (B, "cs_topiary_sentinel", (SWAN,), "Leafy Shove", "physical", "Thorns in the Dark", "debuff"),
    W.SH_: (HR, "cs_sawblade_construct", (SWAN,), "Snip", "physical", "Snip, Snip", "bleed"),
    W.TW: (B, "treant_1", (SWAN,), "Whips Back", "nature", "Grows Where You Cut It", "heal"),
    W.NU: (H, "kh_elder", (CRADLE,), "Enormous Pat", "physical", "There, There, There", "heal"),
    W.RT: (B, "kh_sentinel_construct", (CRADLE,), "Shakes at You", "physical", "Is Dropped From a Height", "stun"),
    W.CO: (B, "hb_firstborn_ember", (CRADLE,), "Spits", "fire", "Rolls Out of the Grate", "dot"),
}
A, P = "armor", "weapon"
LOOT = {
    "The Apprentice's First Cut": [("Chisel, Slipped", "main_hand", P, "dagger", "rogue_crit"), ("Apron With One Pocket Left", "chest", A, "mail", "mail_caster"), ("Safety Gauntlets, Never Worn", "hands", A, "plate", "strength_crit"), ("Ring With the Stone Out", "ring", A, None, "agility")],
    "The Flaw, Which Spread": [("Half of the Biggest Diamond", "off_hand", P, "shield", "tank"), ("Hairline Hood", "head", A, "leather", "rogue_crit"), ("Robe of the Eleventh Facet", "chest", A, "cloth", "arcane_crit"), ("Splinter Longbow", "ranged", P, "bow", "marksman")],
    "The Man Who Licks the Stamps": [("Gummed Gloves", "hands", A, "cloth", "nature"), ("Desk-Bound Trousers", "legs", A, "leather", "healer"), ("Hand Stamp of the Last Collection", "main_hand", P, "mace_1h", "high_healer"), ("Commemorative Issue", "neck", A, None, "strength_hit")],
    "The Letter You Didn't Send": [("Pen That You Put Down", "ranged", P, "wand", "shadow"), ("Cloak of All the Things You Said Instead", "back", A, None, "caster"), ("Blotted Greaves", "legs", A, "plate", "crusader"), ("Sash of the Second Draft", "waist", A, "mail", "tide_healer")],
    "The Hollow's Owl": [("Ruff of Grey Down", "back", A, None, "agility"), ("Belt of Small Bones", "waist", A, "leather", "skirmisher"), ("Owl-Foot Claws", "main_hand", P, "fist_weapon", "feral"), ("Hollow-Bark Bracers", "wrist", A, "mail", "hunter")],
    "The Tree It Would've Been": [("Bough of Four Hundred Summers", "main_hand", P, "staff", "nature"), ("Breastplate of the Unlived Rings", "chest", A, "plate", "warden"), ("Crown of Leaves That Never Fell", "head", A, "mail", "tide_healer"), ("Rootbound Treads", "feet", A, "leather", "bear")],
    "The Keeper of the Other Light": [("Boathook for the Undersides of Boats", "main_hand", P, "polearm", "strength_haste"), ("Oilskin Hat, Worn Upside Down", "head", A, "cloth", "spirit_healer"), ("Wick-Trimmer's Cuffs", "wrist", A, "plate", "tank_any"), ("Lamp-Oil Boots", "feet", A, "mail", "storm")],
    "What It Was a Signal For": [("Lure, Still Lit", "off_hand", P, "tome", "haste_caster"), ("Tooth as Long as Your Arm", "main_hand", P, "sword_1h", "warblade"), ("Deep-Hide Mantle", "shoulder", A, "leather", "rogue_crit"), ("Barbel-Hung Leggings", "legs", A, "mail", "hunter_precise")],
    "The Censor": [("Bottle of Black Ink", "off_hand", P, "tome", "holy"), ("Vestments With Bits Cut Out", "chest", A, "cloth", "shadow"), ("Paperweight in the Shape of a Fist", "main_hand", P, "mace_1h", "tank"), ("Spectacles That Only See the Rude Bits", "head", A, "leather", "healer")],
    "The Book That Reads You": [("Spine of the Last Reader", "main_hand", P, "sword_2h", "crusader_crit"), ("Bookmark, With Teeth", "neck", A, None, "caster_crit"), ("Leather-Bound Gloves", "hands", A, "leather", "agility"), ("Gilt-Edged Pauldrons", "shoulder", A, "plate", "strength_hit")],
    "The One Whose Name They Took": [("Card From the Cell Door", "ring", A, None, "healer"), ("Coat You Lent Them", "back", A, None, "strength_haste"), ("Gauntlets of a Forgotten House", "hands", A, "mail", "hunter_precise"), ("Familiar Slippers", "feet", A, "cloth", "haste_caster")],
    "What Kept the Names": [("Blade With the Maker's Mark Filed Off", "main_hand", P, "axe_1h", "warblade"), ("Blank Signet Pauldrons", "off_hand", P, "shield", "mail_caster"), ("Hood They Took Him Away In", "head", A, "cloth", "battlemage"), ("Greaves of Prisoner Unknown", "waist", A, "plate", "bulwark")],
    "The Gardener, Who Kept Clipping": [("Shears of the Ten Thousandth Morning", "main_hand", P, "axe_2h", "strength_crit"), ("Kneeling Pads", "legs", A, "mail", "storm"), ("Twine Bracers", "wrist", A, "leather", "bear"), ("Helm Left in the Potting Shed", "head", A, "plate", "vanguard")],
    "What the Garden Wanted to Be": [("Bough It Was Never Allowed", "main_hand", P, "polearm", "bear"), ("Mantle of Letting Go", "shoulder", A, "cloth", "nature"), ("Leaf-Lined Hauberk", "chest", A, "mail", "tide_healer"), ("Cloak of the First Forest", "back", A, None, "tank_any")],
    "The Lullaby, Third Verse": [("Bell From the End of the Tune", "off_hand", P, "tome", "spirit_healer"), ("Slippers for a Stone Floor", "feet", A, "plate", "crusader"), ("Shawl of the Night Shift", "shoulder", A, "cloth", "holy"), ("Hummed Chain", "neck", A, None, "tank_any")],
    "What They Were Singing To": [("Poker for a Very Large Fire", "main_hand", P, "sword_2h", "strength_haste"), ("Blanket It Kicked Off", "back", A, None, "caster"), ("Ember-Eyed Helm", "head", A, "plate", "tank"), ("Belt of Banked Coals", "waist", A, "cloth", "fire")],
}
TRINKETS = {
    "The Flaw, Which Spread": ("Hairline Crack", "a_crit", "You can't feel it with your thumb. You can hear it, if you hold it up to your ear.",
                               pct("on_crit", 16, 4, "my4_crack", "Along the Grain", 3, {"attack_power": 265}, "Your critical strikes have a 16% chance to find the grain: 265 Attack Power for 3 turns. Can't happen again for 4 turns.")),
    "The Letter You Didn't Send": ("Envelope With Nothing On It", "c_nafi", "You know who it's for.",
                                   proc("on_damage_cast", 13, 5, "Your damaging spells have a 13% chance to send it: up to 2 other enemies take 42% as much Shadow damage. Can't happen again for 5 turns.", splash_damage={"pct": 0.42, "school": "shadow", "max_targets": 2})),
    "The Tree It Would've Been": ("Seed of the Eldest", "w_crit", "There's a bit of green showing.",
                                  hot("on_heal_cast", 16, 5, "my4_acorn", "Taking Root", 5, 1.85, "Your heals have a 16% chance to Take Root, healing the ally again over 5 turns. Can't happen again for 5 turns.")),
    "What It Was a Signal For": ("Lens From the Wrong End", "c_hit", "You look through it, and there's something looking back, and it blinks first.",
                                 pct("on_damage_cast", 14, 5, "my4_lens", "One Flash, Then Two", 4, {"spell_power": 125}, "Your damaging spells have a 14% chance to get an answer: 125 Spell Power for 4 turns. Can't happen again for 5 turns.")),
    "The Book That Reads You": ("Library Card, Permanently Revoked", "c_crit", "They let you keep the card.",
                                pct("on_crit", 16, 4, "my4_card", "Couldn't Put You Down", 3, {"spell_power": 150}, "Your critical strikes have a 16% chance to turn the page: 150 Spell Power for 3 turns. Can't happen again for 4 turns.")),
    "What Kept the Names": ("Name in a Bottle", "a_ap", "You could let it out. You don't know whose it is.",
                        pct("on_weapon_swing", 12, 5, "my4_word", "That's It", 4, {"attack_power": 235}, "Your attacks have a 12% chance to bring it back to you: 235 Attack Power for 4 turns. Can't happen again for 5 turns.")),
    "What the Garden Wanted to Be": ("Cutting From the Hedge", "t_block", "It's put out a root since you picked it up.",
                                               pct("on_damage_taken", 12, 5, "my4_hedge", "Lets Itself Go", 4, {"armor_pct": 13}, "When you're struck you have a 12% chance to be grown over: 13% more armour for 4 turns. Can't happen again for 5 turns.")),
    "What They Were Singing To": ("One Star Off the Mobile", "s_big", "It's iron, and it's as big as your head, and it still turns if you breathe on it.",
                                  pct("on_crit", 16, 4, "my4_mobile", "Wide Awake", 3, {"attack_power": 150, "haste": 60}, "Your critical strikes have a 16% chance to wake you right up: 150 Attack Power and 6% more haste for 3 turns. Can't happen again for 4 turns.")),
}
LORE = {
    GEM: "The biggest stone that the Lapidary ever found is still down here. They looked at it for a year before anybody dared to touch it. Then they gave it to the apprentice for five minutes while they had their tea, and that's why there's "
         "a door.",
    POST: "Every letter has got to go somewhere, and that means the ones that you never sent. They come here. They're kept very neatly, and they're never opened, and nobody's ever come to ask for one back.",
    ACORN: "The Eldest dropped one seed when it was four hundred years old, and it fell down the inside of its own trunk. There wasn't any light, and there wasn't any soil but what had rotted. It's been waiting there ever since. The Venture Co.'s drill went by it, a hand's breadth off, and let in a crack of day.",
    LAMP: "Everybody in Theramore could tell you about the lighthouse. There were only ever two people who knew about the other one. It was built at the same time, and it hangs underneath, and it points straight down. It's in the harbor accounts "
          "every year, under 'Sundries'.",
    SHELF: "The Crusade doesn't burn the really bad ones. It's tried. It chains them up behind a lock, and it sends one man in with a pot of ink, and he's been in there for so long that he's started to enjoy them.",
    WORD: "When a house wanted somebody forgotten, it wasn't enough to lock him up. There's a room down here where they'd take the name off him first. After that his wife couldn't have told you who it was that she missed. They wrote the names down, because the houses are careful, and they put them on a shelf. Something's been reading them.",
    SWAN: "Before there was a city there was a forest, and it didn't want to go. The prince had it cut, and what was left he had clipped. It's been kept to the height of a man's knee for ten thousand years. There's been one old elf with a pair of shears between that and Eldre'Thalas, and he's very tired.",
    CRADLE: "The giants of Khaz Varun didn't dig this hollow for the iron. They dug it because there was something down here that wouldn't settle, and it kept the whole mountain awake. They built it a cradle, and they sang to it in shifts. The last shift "
            "didn't get relieved.",
}
BOSS_LORE = {
    "The Apprentice's First Cut": "He only wanted to show them that he could. It's all made out of the bits that came off, and it's still got the chisel, and it's sure that it can put it right if everybody would only stand back.",
    "The Flaw, Which Spread": "It was no longer than an eyelash. It would've been all right if nobody had touched it. It's gone through the stone, and then it's gone through the wall, and it's started on the air.",
    "The Man Who Licks the Stamps": "It was a machine's job, and the machine quit. He's done six million, and he can't taste anything now but the one flavor, and he hates it, and he dreams about it.",
    "The Letter You Didn't Send": "You wrote it all in one go, and it was the truest thing that you'd ever put down, and you read it back, and you put it in a drawer. It's had a long time in there to think about what it'd say to you.",
    "The Hollow's Owl": "She found the way in when she was young, and she's never needed to leave. She's kept the beetles off it, and she's kept the squirrels off it, and she's done it for longer than owls live. The tree's had something to do with that. She's blind, and it doesn't make any difference.",
    "The Tree It Would've Been": "This is all that it's got: how tall it was going to be, and the birds, and what the wind was going to sound like. It's worked the whole thing out in the dark. It'd like to have a go at it now, please.",
    "The Keeper of the Other Light": "He was given a lamp and a bag of oil, and he was told to keep it burning and to never ask what for. He's never asked. He's noticed that it always flashes twice, though, and he only turns it once.",
    "What It Was a Signal For": "Somebody made a bargain, when the harbor was built. As long as the light's burning, it stays where it is. The town's gone, and the money for the oil has stopped, and it's come up to see why the lamp's so dim.",
    "The Censor": "He's read every wicked word that's ever been written, so that nobody else would have to. He's only going to take out the worst of it. He gets to the end, and he finds that he'd better read it again, to be on the safe side.",
    "The Book That Reads You": "People used to open it, and then they'd go very quiet, and nobody ever saw them again. It's a wonderful reader. It gets to the bottom of you in about an hour. It's always so sorry when you're finished.",
    "The One Whose Name They Took": "He stands up when you come in, and he puts out his hand, and he's about to tell you. You can see it go. He's been about to tell somebody for sixty years. He was a friend of yours, or of somebody's, and he can't bear it that you don't know him.",
    "What Kept the Names": "There are nine hundred names on that shelf, and it's been all of them. It's been a baker, and it's been somebody's mother. It hasn't got one of its own. It's asked you twice now what you're called, and you've started to find it hard to remember.",
    "The Gardener, Who Kept Clipping": "He was given the terrace when he was a boy, and he was told that he mustn't ever miss a morning, and he wasn't told why. He missed one, once. He's never spoken about it. He thinks that you've come to take the shears off him.",
    "What the Garden Wanted to Be": "It's got no quarrel with him. He's the only one of them who ever talked to it. It's only that it's been ten thousand years, and it can smell Feralas from here, and it knows just how high it was supposed to be.",
    "The Lullaby, Third Verse": "There's nobody singing it now. They sang it for so long that it learned how to go by itself. It always gets to the end of the third verse, and it can't remember how the next one starts, and so it goes back.",
    "What They Were Singing To": "It's the fire at the bottom of the mountain. It isn't wicked. It's only that when it's awake, it wants to be everywhere, and when it reaches for you it doesn't know how hot its hands are.",
}
