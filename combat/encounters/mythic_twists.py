"""
What every boss in a mythic dungeon learns (docs/mythic_design.md; Kyle, 24 Dec 2026: "For Dungeons a mix of affixes, new abilities"). One new ability each,
written for who they are, and asking for something that their own fight doesn't already ask. It runs beside the boss's own script and never instead of it.

A dungeon that isn't here has no mythic yet (world/mythic.WINGS). The bosses in the wings themselves have full scripts of their own
(combat/encounters/mythic_wings.py).
"""
from combat.encounters.caverns_deeps import _drain, _hold, _row
from combat.encounters.moonglade_deeps import _absorb, _blow, _cast, _doom, _reflect, _remove, _slow, _soak, _spread, _stack, _steal, _vuln, _wall
from combat.encounters.patterns import Patterned

_F = dict(school="fire")
TWISTS = {
    # ---------------------------------------------------------------- Ragefire Chasm
    "Oggleflint": _steal("Trips You Up"),
    "Taragaman the Hungerer": _absorb("Swallowed Whole", first=4, **_F),
    "Jergosh the Invoker": _doom("Signed in Your Blood", first=4),
    "Bazzalan": _remove("Behind You", first=4),
    "Grulgash the Pitbreaker": _vuln("Breaks Your Guard"),
    "Acolyte Zhurra Bloodhex": _hold("Pins in the Doll", first=5),
    "Cinderfang": _row("Runs Along the Wall", first=4, **_F),
    "Grokk the Pit-Drummer": _slow("Off the Beat", dispel="curse", school="shadow"),
    # ---------------------------------------------------------------- Wailing Caverns
    "Lady Anacondra": _doom("Seed in the Heart", first=4, school="nature"),
    "Lord Cobrahn": _steal("Struck While You Blinked"),
    "Kresh": _row("Rolls Downhill", first=4),
    "Lord Pythas": _absorb("Nightmare Growth", school="nature", first=4),
    "Skum": _stack("Wet Through", school="nature", first=4),
    "Lord Serpentis": _reflect("Shed Skin", first=5),
    "Verdan the Everliving": _absorb("Overgrown", school="nature", first=5),
    "Mutanus the Devourer": _slow("Gill Rot", dispel="disease", school="nature", first=4),
    "Old Hissfang": _spread("Venom in the Water", dispel="poison"),
    "Drowsyroot the Dreamer": _row("Root Through the Floor", school="nature", first=4),
    "Sporeback the Bloated": _soak("Bursts", school="nature", first=5),
    "The Dreamed Serpent": _wall("Scales Up", first=5),
    # ---------------------------------------------------------------- the Meridian Athenaeum
    "The Proctor": _stack("Marks Deducted", first=4),
    "Astronomer Venn's Echo": _steal("Lost the Light", first=5),
    "The Keeper of the Index": _slow("Please Wait Quietly", dispel="curse", school="arcane", first=4),
    "The Masterwork": _vuln("Measured for Parts", first=4),
    "Dean Aurelian Vey": _reflect("See Me Afterwards", first=5),
    "The Founding Specimen": _spread("Something in the Jar", first=4),
    "The Breach-Queen": _stack("Acid in the Seams", school="nature", dispel="poison", answer="cure it (poison)", first=4),
    "The Downward Lens": _soak("The Whole Beam", school="holy", first=5),
    "Archmagister Solenne": _doom("The Four Hundred and First Year", school="arcane", first=5),
    # ---------------------------------------------------------------- Shadowfang Keep
    "Rethilgore": _remove("Into the Kennel", first=4),
    "Razorclaw the Butcher": _drain("Best Cut", school="physical", first=4),
    "Baron Silverlaine": _doom("Named in the Will", first=4),
    "Fenrus the Devourer": _steal("Out of the Dark", first=4),
    "Archmage Arugal": _reflect("Read Your Next Move", first=5),
    "Ashenmaw, Mother of the Pack": _wall("Hackles Up", first=5),
    # ---------------------------------------------------------------- Blackfathom Deeps
    "Ghamoo-ra": _soak("Slides Down the Steps", first=5),
    "Lady Sarevess": _slow("Salt on the Tongue", first=4),
    "Gelihast": _stack("Bilge in Your Boots", dispel="disease", answer="cure it (disease)", school="nature", first=4),
    "Lorgus Jett": _steal("Current Takes You", first=4),
    "Old Serra'kis": _drain("Smells Blood", school="physical", first=4),
    "Twilight Lord Kelris": _absorb("Somebody Else's Nightmare", first=5),
    "Aku'mai": _row("Three Heads at Once", first=5),
    "Tidecaller Nessara": _hold("Held Below", school="frost", first=5),
    # ---------------------------------------------------------------- the Scarlet Cathedral
    "Brother Garrick Thorne": _spread("Greenfly", first=4),
    "Captain Elric Stane": _cast("Orders of the Day", school="physical", first=5),
    "High Inquisitor Aldric": _absorb("Under the Slab", first=4),
    "Brother Corwin Ashe": _doom("Preached At", school="holy", dispel="magic", first=4),
    "High Inquisitor Whitemane": _slow("Vow of Silence", dispel="magic", school="holy", first=5),
    "Scarlet Commander Mograine": _vuln("Every Blow Counted", first=4),
    "Pyre-Abbess Margarethe Strand": _soak("The Whole Bonfire", first=5, **_F),
    # ---------------------------------------------------------------- Uldaman
    "Revelosh": _steal("Tunnel Under You", first=4),
    "Galgann Firehammer": _absorb("Cast in Iron", first=5, **_F),
    "Ironaya": _cast("Awaken the Stair", school="arcane", first=5),
    "Custodian Tabulus": _doom("Entered in Error", school="arcane", first=4),
    "The Obsidian Sentinel": _reflect("Black Mirror", first=5),
    "The Archivist": _spread("Ink in the Blood", school="arcane", dispel="magic", first=4),
    "Archaedas": _soak("The Ceiling, Then", first=5),
    # ---------------------------------------------------------------- the Gravity Foundry
    "Intake-Warden Brannoc Teal": _vuln("Papers, Then the Shield", first=4),
    "The Slag Colossus": _drain("Drinks the Heat", first=4, **_F),
    "Pourmaster Ilka": _stack("Hot Glass", first=4, **_F),
    "Pourmaster Dov": _row("Tips the Trough", school="frost", first=5),
    "Prototype Nine": _doom("Marked for Testing", school="arcane", first=5),
    "Foundry-Master Cassor Vane": _absorb("Poured Into a Mould", first=5, **_F),
    "Gantry-Chief Dessa Marn": _steal("Mind the Edge", first=5),
    "Gravity-Wright Iselle Varr": _slow("Heavy Tongue", dispel="magic", school="arcane", first=4),
    "The Coreless": _spread("Leak", school="arcane", dispel="magic", first=4),
    "The Warheart": _soak("Point Blank", first=5),
    # ================================================================ the second eight (24 Dec 2026)
    # ---------------------------------------------------------------- Razorfen Kraul
    "Roogug": _wall("Digs His Heels In", first=5),
    "Aggem Thorncurse": _remove("Dragged Into the Briar", first=4),
    "Death Speaker Jargba": _doom("Knows When You'll Go", first=4),
    "Overlord Ramtusk": _vuln("Tusk Under the Shield"),
    "Agathelos the Raging": _soak("Through the Lot of You", first=5),
    "Charlga Razorflank": _spread("Bramble Pox", first=4),
    "Blind Hunter": _steal("Heard You Breathe In"),
    "Earthcaller Halmgar": _row("The Ground Gets Up", school="nature", first=4),
    "Thornjaw the Gorger": _absorb("Half Swallowed", school="nature", first=5),
    "The Ridge Thorn": _drain("Drinks Through the Root", school="nature", first=4),
    # ---------------------------------------------------------------- Durnholde Keep
    "Warden Stillwater": _hold("Clapped in Irons", first=5),
    "Sergeant-at-Arms Varth": _blow("Drops the Portcullis", first=5),
    "Houndmaster Sable": _spread("Kennel Cough", first=4),
    "Magister Yvaine": _reflect("Finds Your Spell Amusing", first=5),
    "The Turnkey": _remove("Wrong Cell", first=4),
    "Baron Aliden Perenolde": _doom("Signs the Warrant", school="shadow", first=5),
    # ---------------------------------------------------------------- the Thunderwell
    "Press-Captain Orrel Dask": _hold("Pressed Into Service", first=5),
    "The Bottled Tempest": _soak("Uncorked All at Once", school="nature", first=5),
    "Chief Artificer Maren Coyle": _stack("Live Wire", school="nature", first=4),
    "Stormwright Ilsabeth Quist": _doom("Drawn to You", school="nature", first=4),
    "The Thunderwell's Heart": _slow("Every Hair on End", dispel="magic", school="nature", first=4),
    "Railmaster Odo Pryce": _steal("Off the Rails", first=5),
    # ---------------------------------------------------------------- Thunder Axe Fortress
    "Gate-Burner Urzog": _absorb("Tarred", first=5, **_F),
    "Houndmaster Skarra": _vuln("Whistles Them Onto You", first=4),
    "Felweaver Ishkara": _remove("Sewn Into the Weave", school="shadow", first=5),
    "Blademaster Torvash": _steal("Already Behind You", first=5),
    "Warlord Kazhrok": _slow("Shouted Down", dispel="curse", school="shadow", first=4),
    "Archivist Sael'thera": _reflect("Reads It Back to You", first=5),
    # ---------------------------------------------------------------- Scholomance
    "Kirtonos the Herald": _spread("Moulting", dispel="disease", school="shadow", first=4),
    "Jandice Barov": _steal("Which One Was That", first=5),
    "Rattlegore": _remove("Built Into Him", first=4),
    "Marduk Blackpool": _vuln("Blackened Edge", first=4),
    "Vectus": _reflect("Glass Between You", first=5),
    "Ras Frostwhisper": _doom("Last Breath You'll See", school="frost", first=4),
    "Lecturer Morlaine Vosk": _hold("Come Up to the Front", first=5),
    "Instructor Malicia": _row("Whip Down the Line", first=4),
    "Doctor Theolen Krastinov": _drain("Takes a Sample", school="physical", first=4),
    "Lorekeeper Polkelt": _slow("Smells of the Laboratory", dispel="disease", school="nature", first=4),
    "The Ravenian": _wall("Waits for You to Try", first=5),
    "Lord Alexei Barov": _cast("Reads You the Deed", first=5),
    "Lady Illucia Barov": _doom("Leaves You Out of the Will", first=5),
    "Darkmaster Gandling": _steal("Sit Back Down", first=5),
    # ---------------------------------------------------------------- the Eighth Ring
    "Salvage-Captain Ottilie Brand": _remove("Winched Up", first=5),
    "The Old Bellwether": _slow("Bell in Your Head", dispel="magic", school="arcane", first=4),
    "The Last Ringwarden": _vuln("Closes the Gate on You", first=4),
    "Magistrate Odile Ashlane": _hold("In Contempt", first=5),
    "The Eighth Anchor": _doom("Going Down With It", school="arcane", first=5),
    "Sorrowgill, the Cloud Eel": _row("Tail Through the Cloud", school="frost", first=4),
    # ---------------------------------------------------------------- the King's Second Funeral
    "The Herald of Nobody in Particular": _doom("Announces Your Departure", first=4),
    "Mother Suet, Who Does the Ham": _absorb("Force-Fed", school="physical", first=4),
    "Old Bell-Rope": _remove("Tangled in the Rope", first=4),
    "The Weeping Committee": _soak("One Big Sob", school="frost", first=5),
    "The Stand-In": _steal("Upstages You", first=5),
    "The First Funeral": _row("Wreaths, Thrown", school="shadow", first=4),
    # ---------------------------------------------------------------- the Pumphouse
    "Shift-Boss Nettie Clamp": _steal("Docks You a Turn", first=5),
    "Number Four": _stack("Oiled", school="nature", first=4),
    "The Blockage": _soak("Lets Go All at Once", school="nature", first=5),
    "Fizwick Drams, Who Tastes It": _row("Shakes the Bottle First", first=4, **_F),
    "Chief Engineer Grix Fullbore": _remove("Caught in the Works", first=5),
    "What's in the Tank": _drain("Takes It Out of You Slowly", first=4),
    # ================================================================ the third eight (24 Dec 2026)
    # ---------------------------------------------------------------- Stromgarde Keep
    "Grevan the Gatekeeper": _blow("Drops the Bar on You", first=5),
    "Sister Mollis": _absorb("Bandaged Too Tight", first=4),
    "Lord Falconcrest": _doom("Named in the Claim", first=4),
    "The Vault-Thing": _remove("Locked In With It", first=5),
    "Ambrose Vell, the Writ-Forger": _reflect("Signs It in Your Name", first=5),
    # ---------------------------------------------------------------- the Widow's Lair
    "Broodmother Silka": _spread("Eggs Under the Skin", dispel="disease", school="nature", first=4),
    "Weaver Skitter": _slow("Sewn Shut", dispel="magic", school="nature", first=4),
    "Matriarch Velaxis": _drain("Kisses You Goodnight", school="physical", first=4),
    # ---------------------------------------------------------------- the Plume's Throat
    "Cindershriek": _slow("Ears Ringing", dispel="magic", first=4, **_F),
    "Blazerunner": _steal("Laps You", first=4),
    "Magmaplate": _wall("Cools and Sets", first=5),
    "Smotherpitch": _absorb("Up to Your Chin in It", first=5, **_F),
    "Hivebreaker Kryzz": _vuln("Finds the Joint", first=4),
    "The Plume": _soak("Clears Its Throat", first=5, **_F),
    "The Last Eruption": _doom("One More for the Road", first=4, **_F),
    # ---------------------------------------------------------------- the Black Ordu
    "Ongar the Herd-Burner": _row("Fire Down the Line", first=4, **_F),
    "Mother Saran, the Felt-Presser": _absorb("Rolled in Wet Felt", school="physical", first=4),
    "Arslan the Black Bow": _doom("The Arrow He's Saving", school="physical", first=5),
    "Burnfeather": _steal("Out of the Sun", first=4),
    "Tulga the Black Drum": _soak("The Big Drum", first=5),
    "Khan Temir of the Tenth Banner": _vuln("Rides You Round", first=4),
    "Smokewing, Keeper of the Bargain": _reflect("Reads You the Terms", first=5),
    "Pyrestoker Vaegrim": _stack("Coal Dust", first=4, **_F),
    "Ashmaw the Broodguard": _remove("Carried to the Nest", first=5),
    "The Remade": _drain("Needs a Part", school="physical", first=4),
    "Altani, the Dragon's Voice": _hold("Speaks With Its Tongue", first=5),
    "Ghazrath the Patient": _doom("He Can Wait", first=5),
    # ---------------------------------------------------------------- Stratholme
    "Skul": _spread("Marrow Chill", school="frost", dispel="magic", first=4),
    "Hearthsinger Forresten": _slow("Stuck in Your Head", dispel="curse", first=4),
    "The Unforgiven": _doom("Won't Hear You Say Sorry", first=4),
    "Timmy the Cruel": _steal("Pulls Your Chair Out", first=4),
    "Cannon Master Willey": _soak("Loads the Lot", first=5, **_F),
    "Archivist Galford": _stack("Hot Ash", first=4, **_F),
    "Grand Crusader Dathrohan": _absorb("Somebody Else Under the Skin", first=5),
    "Bellringer Aldous": _row("Swings the Clapper", first=4),
    # ---------------------------------------------------------------- Ambermill Tower
    "Magister Hawren": _reflect("Marked Return to Sender", first=5),
    "Apothecary Helbrim": _stack("Tries It on You", school="nature", dispel="poison", answer="cure it (poison)", first=4),
    "Archmage Atiesh": _remove("Put Up on the Shelf", school="arcane", first=5),
    # ---------------------------------------------------------------- Vorgrun Hall's Frozen Deep
    "Skaldi the Unthawed": _hold("Stands You in the Ice", school="frost", first=5),
    "Fenrok": _vuln("Worries at the Shield", first=4),
    "The Shiver-Wyrm": _row("Comes Up Under the Floor", school="frost", first=4),
    "Ulvgrim the First Thrall": _doom("Shares His Chain", first=5),
    "Hrimthal, the Bound Winter": _soak("Pulls at the Chains", school="frost", first=5),
    "The Titan's Breath": _slow("Frost in the Lungs", dispel="magic", school="frost", first=4),
    # ---------------------------------------------------------------- Maraudon's Earth Song Falls
    "Tinkerer Gizlock": _row("Steps on His Own Mine", first=4, **_F),
    "Glimmerback": _wall("Pulls His Head In", first=5),
    "Landslide": _soak("The Rest of the Hill", first=5),
    "Meliora, Daughter of the Falls": _spread("Water on the Chest", school="frost", dispel="magic", first=4),
    "Rotgrip": _remove("Takes You to the Bottom", first=5),
    "Princess Theradras": _absorb("Turns You to Stone, Slowly", school="nature", first=5),
    "The Echo of Zaetar": _drain("Needs It More Than You", school="nature", first=4),
    # ---------------------------------------------------------------- the Lapidary
    "Shotfirer Ness Callow": _slow("Ears Ringing", dispel="magic", first=4),
    "The Old Faceter": _row("Throws the Offcuts", first=4),
    "The Slurry": _stack("Set Like Cement", school="nature", dispel="magic", first=4),
    "Glass-Singer Ilsa Moor": _reflect("Sings It Back", first=5),
    "Crew-Boss Maud Varrow": _soak("Everybody Down", first=5),
    "The Lens-Warden": _doom("Caught in the Beam", school="holy", dispel="magic", first=4),
    "Tunnel-Mother Krick": _spread("Rock Mites", dispel="disease", school="nature", first=4),
    # ---------------------------------------------------------------- the Dead Letter Office
    "Something for You to Sign For": _slow("In Triplicate", dispel="curse", first=5),
    "The Franking Machine": _steal("Jammed Your Sleeve", first=5),
    "A Strongly Worded Letter": _vuln("Underlined Twice", first=4),
    "The Poison Pen": _reflect("I Know You Are", first=5),
    "The Postmaster General": _spread("Junk Mail", dispel="magic", first=5),
    "The Chain Letter": _soak("Or Else", first=5),
    # ---------------------------------------------------------------- the Eldest Sequoia
    "Rigboss Gazzle": _row("Mind Your Heads", first=4),
    "The Heartrot Queen": _drain("Feeds the Young", school="nature", first=4),
    "Ambermaw": _absorb("Coated in It", school="nature", first=4),
    "Old Talonwing": _steal("Out of the Sun", first=5),
    "Topper Kezzik": _soak("Timber", first=5),
    "The Eldest": _wall("Bark Two Feet Thick", first=6),
    # ---------------------------------------------------------------- the Foundations
    "Cooper Hask, Who Drinks With His Work": _soak("Whole Rack Comes Down", first=5),
    "Madam Speaker, Who Has the Floor": _reflect("Withdraw That Remark", first=5),
    "Good Dog": _slow("Slobber in Your Eyes", dispel="disease", first=5),
    "Prisoner Eleven": _hold("Round Your Neck With the Chain", first=5),
    "What Came Up the Chain": _doom("Marked by a Sucker", dispel="magic", first=4),
    "The Harbormaster, Still Signing Them In": _spread("Damp", school="frost", dispel="disease", first=5),
    "The Bell Under the Harbor": _vuln("Every Stroke Counted", first=4),
    # ---------------------------------------------------------------- the Scarlet Library
    "Inquisitor Vellan Rook": _doom("Your Name on the List", dispel="curse", first=4),
    "Houndmaster Loksey": _vuln("Goes for the Same Place", first=4),
    "Archivist Dana Mercer": _spread("Bookworm", school="nature", dispel="disease", first=4),
    "Curator Halbrecht": _wall("Behind the Rope", first=5),
    "Arcanist Doan": _soak("Everything He's Got Left", school="arcane", first=5),
    # ---------------------------------------------------------------- the Oubliette
    "Head Turnkey Jory Crask": _slow("Keeps You Waiting", dispel="curse", first=5),
    "Proctor Aldine Sere": _doom("A Second Dose", school="nature", dispel="poison", first=4),
    "Breaker-Captain Isolf Marrak": _row("Kicks the Door In", first=5),
    "Lieutenant Kessa Marrak": _steal("Knee Behind Yours", first=5),
    "The Hollow Warden": _soak("Empties the Block", school="shadow", first=5),
    "The Bone-Sow": _vuln("Gnaws at the Strap", first=4),
    "Lord-Keeper Aubrec Thrane": _hold("Your Cell's Ready", first=5),
    # ---------------------------------------------------------------- Dire Maul: the Capital Gardens
    "Tendris Warpwood": _row("Root Along the Path", school="nature", first=4),
    "Illyanna Ravenoak": _remove("Snare in the Long Grass", first=4),
    "Magister Kalendris": _absorb("Doesn't Let You Feel It", first=5),
    "Chamberlain Ilveran": _doom("Struck Off the Guest List", dispel="curse", first=4),
    "Immol'thar": _stack("Something He Sweats", school="fire", dispel="magic", first=4),
    "Prince Tortheldrin": _steal("Bows, and Doesn't Mean It", first=5),
    "Revanchion": _row("Runs Along the Ley-Line", school="arcane", first=4),
    # ---------------------------------------------------------------- Khaz Varun
    "Gatewarden Hrun": _wall("Lowers the Portcullis", first=5),
    "The Crusher": _soak("Drops Its Whole Weight", first=5),
    "Smelter-Master Vaud": _stack("Slag in Your Collar", school="fire", dispel="magic", first=4),
    "Powderkeg Nix": _row("Rolls One Down the Middle", school="fire", first=4),
    "Overseer Grall": _steal("Docks You a Turn", first=5),
    "Forge-Lord Darrok": _vuln("Hammers the Same Spot", first=4),
    "The Iron Mask": _reflect("Nothing Behind It", first=5),
    "The Ashwretch Brood": _spread("Ash Cough", school="fire", dispel="disease", first=4),
    "The Rock-Borer Queen": _remove("Bores In Under You", first=4),
    "Flamespeaker Maud": _doom("Said Your Name to the Fire", school="fire", dispel="magic", first=4),
    "The Shadow of the Forge": _drain("Takes the Warmth Out", first=4),
    "Thane Morrun the Unmade": _absorb("Pours Himself On You", school="fire", first=5),
    "The Mason Who Stayed": _slow("Mortar in Your Mouth", dispel="disease", first=5),
}


class Twist(Patterned):
    """One mechanic for one boss, beside whatever the boss runs already. It never touches the boss's kit or its size."""

    def __init__(self, engine, monster):
        self.MECHS = [TWISTS[monster.name]]
        super().__init__(engine, monster)

    def scale_kit(self):
        pass


def twist_for(engine, monster):
    return Twist(engine, monster) if getattr(monster, "name", None) in TWISTS and not getattr(monster, "is_summoned", False) else None
