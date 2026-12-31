"""Everybody's four signature things (tools/build_signatures.py turns them into recipes).

Kyle, 31 Dec 2026: "I'd be fine with signature recipes but maybe around 75, 150, 225, and 300. Nothing for raid level", "The unique craft must reflect the profession. That is critical bro", "Like a unique enchant etc. Can't be an enchanter making a potion",
"they can't be game breaking", "This must be true for all people. Since they're personalities are different as are their classes and specs", "don't make the names weird as shit if possible. Functional not convoluted", "It can have some personality. Like make them recognizable".

recruit | name = code | name = code | name = code | name = code | a line for the last one

WHAT THE CODES MEAN. A slot or a weapon type is a piece of gear, in the armor their trade makes, with stats for their spec unless it says ":identity" (tools/build_crafted_gear.py IDENTITIES).
  trinket:who-does   ring and neck are gear too          gem:color:stats            kit:stats (armor kit)        thread:stats (a leg lining)
  ench:group:stats   ench:weapon:proc-who-does           rune:family+family         x:school (a bomb)            n (a tent)
  b g o  an hour's elixir, guardian elixir, weapon oil or stone      p  a few turns in a fight      m d  a meal, a drink      h:clears or h:gives (a bandage)
A gatherer has nothing to craft in his main trade, so his come out of his second one: Cooking or Survival.
"""
LIST = """
dan_warrior|Steelworker's Gauntlets=hands|Foundry Sword=sword_1h|Steelworker's Breastplate=chest|Foundry Shield=shield|He poured the steel himself, and he'll tell you which furnace.
ivan_warrior|Tram Driver's Gauntlets=hands|Rail Steel Axe=axe_1h|Tram Driver's Winter Boots=feet|Rail Steel Sword=sword_1h|It's cut from a real length of rail. He says that the tram won't miss it.
henrik_mage|Bridge Engineer's Dagger=dagger|Bridge Steel Sword=sword_1h|Cold-Tested Dagger=dagger:frost|Chief Engineer's Sword=sword_1h:precise_caster|He tested it to three times what you'll ever do to it.
junseo_reaper|Press Worker's Gloves=hands|Factory Maul=mace_2h|Press Worker's Hauberk=chest|Night Shift Maul=mace_2h|He's stamped more steel than anybody you'll ever meet, and he can do this half asleep.
osvaldo_warlock|Trumpeter's Dagger=dagger|Brass-Hilted Sword=sword_1h|Bandleader's Dagger=dagger:shadow|Bandleader's Sword=sword_1h:haste_caster|It's got a trumpet's third valve in the hilt. It still clicks.
elias_suncleric|Bike Mechanic's Gauntlets=hands|Bike Mechanic's Hammer=mace_1h|Tin Roof Shield=shield|Chapel Breastplate=chest|There's a nail from his grandmother's pew in the left shoulder.
dale_reaper|Farmhand's Mail Gloves=hands|Fence Post Mace=mace_1h|Farmhand's Mail Leggings=legs|Combine Harvester Mace=mace_1h|The head's a real part off the combine. He's got spares.
enzo_cultist|Fencer's Gauntlets=hands|Fencer's Greatsword=sword_2h|Fencer's Breastplate=chest|Fencing Master's Greatsword=sword_2h|He came fourth twice, and he'd like you to do better.
neil_felsworn|Pipe Fitter's Claws=fist_weapon|Pipe Cutter's Dagger=dagger:wildheart|Pipe Fitter's Knuckles=fist_weapon|Whitehaven Claws=fist_weapon|He took it apart and put it back together nine times before he'd hand it over.
tariq_bloodmage|Weightlifter's Sword=sword_1h|Weightlifter's Dagger=dagger|Weightlifter's Saber=sword_1h:skirmisher|Baghdad Coach's Sword=sword_1h:agility|It's heavier than it looks, and he picks it up with two fingers.
rhodri_knight|Scaffolder's Gauntlets=hands|Scaffolder's Hard Hat=head|Scaffold Shield=shield|Scaffolder's Breastplate=chest|There are four sets of initials inside the collar. Nobody on his crew ever fell.
andres_felsworn|Prison Guard's Greatsword=sword_2h|Prison Guard's Polearm=polearm|Prison Guard's Greataxe=axe_2h|Doorkeeper's Greatsword=sword_2h|He held a door with less than this once, for forty minutes.
edgars_cultist|Hockey Gauntlets=hands|Defenseman's Shield=shield|Defenseman's Shoulder Pads=shoulder|Team Captain's Breastplate=chest|Everybody on the team has a number on the inside.
mantas_witchhunter|Ship Welder's Gloves=hands|Hull Plate Shield=shield|Ship Welder's Hauberk=chest|Ship Welder's Sword=sword_1h|There's a piece of Rasa's amber in the pommel.
adnan_legionnaire|Coppersmith's Gauntlets=hands|Coppersmith's Greathammer=mace_2h|Engraved Copper Breastplate=chest|Coppersmith's Greataxe=axe_2h|The pattern took him longer than the axe did.
ama_priest|Knitted Night Shift Socks=feet|Knitted Ward Cloak=back|Knitted Nurse's Gloves=hands|Ama's Knitted Robe=chest|It's the softest thing you own, and she'll check that you're wearing it.
esteban_bloodmage|Surgeon's Gloves=hands:spirit_healer|Surgeon's Cloak=back|Surgeon's Cap=head:mender|Chief Surgeon's Cloak=back|The stitches are very small and perfectly even.
kiet_rogue|Courier's Cloak=back|Courier's Leg Lining=thread:agi+sta|Courier's Riding Gloves=hands:haste_caster|Bangkok Courier's Cloak=back|It's never been caught in a wheel.
stelios_necromancer|Undertaker's Gloves=hands|Undertaker's Mantle=shoulder|Undertaker's Trousers=legs|Undertaker's Best Coat=chest|There isn't a crease in it, and there had better not be when you're done.
adrian_templar|Referee's Cloak=back|Referee's Leg Lining=thread:agi+crit|Linesman's Sash=waist:caster|Match Referee's Cloak=back|There's a whistle in the pocket. Don't.
rui_cultist|Fisherman's Cloak=back|Fisherman's Mittens=hands|Fisherman's Net Sash=waist|Fisherman's Wool Sweater=chest|His family's knitted this one for three generations.
reka_necromancer|Puppeteer's Gloves=hands|Puppeteer's Hood=head|Puppeteer's Sash=waist|Puppeteer's Robe=chest|The sleeves move a little when you aren't looking.
zofia_cultist|Card Player's Gloves=hands:sturdy_caster|Card Player's Cuffs=wrist:caster|Card Player's Hood=head:caster_crit|Card Shark's Robe=chest:haste_caster|There's a fifth ace in the cuff. Her grandmother says there always has been.
hector_witchdoctor|Luchador's Cape=back|Luchador's Boots=feet:sturdy_caster|Luchador's Leg Lining=thread:agi+sp|Champion Luchador's Cape=back|His wife's pattern and his own stitches. She'd find the mistakes.
connor_shaman|Aran Wool Cloak=back|Aran Wool Mittens=hands:spirit_healer|Aran Wool Leg Lining=thread:agi+sta|Heavy Aran Cloak=back|Every family has a stitch of its own, and this is his.
beau_druid|Shrimper's Cloak=back|Shrimper's Leg Lining=thread:agi+sta|Shrimper's Boots=feet:traveller|Bayou Storm Cloak=back|It smells a bit of shrimp. He says that you'll stop noticing.
djeni_tideweaver|Kite Maker's Sash=waist|Kite Sail Boots=feet|Kite Sail Mantle=shoulder|Kite Silk Robe=chest|She cut up her best kite for it.
mizan_tideweaver|Storm Volunteer's Sash=waist|Storm Volunteer's Hood=head|Storm Volunteer's Gloves=hands|Storm Volunteer's Robe=chest|It's bright red, so that people can find him in the rain.
itzel_legionnaire|Handwoven Cloak=back|Handwoven Belt=waist:caster|Handwoven Leg Lining=thread:str+sta|Volcano Guide's Cloak=back|It's her grandmother's pattern, and there's only one small burn in it.
silas_rogue|Port Guard's Gloves=hands|Port Guard's Belt=waist|Smuggler's Boots=feet|Smuggler's Coat=chest|There are eleven pockets in it. He'll show you nine.
owen_cultist|Trucker's Cloak=back:tank_any|Trucker's Gloves=hands:bear|Trucker's Armor Kit=kit:sta+arm|Long Haul Cloak=back:tank_any|It's done three hundred thousand miles, and it's got a few left in it.
pasang_primalist|Sherpa's Cloak=back:tank_any|Sherpa's Boots=feet:bear|Sherpa's Armor Kit=kit:str+sta|Base Camp Cloak=back:tank_any|It's kept people alive a lot higher up than here.
bakyt_hunter|Eagle Hunter's Glove=hands|Eagle Hunter's Boots=feet|Eagle Hunter's Hat=head|Eagle Hunter's Coat=chest|The left shoulder's double thick. You'll find out why when she lands on it.
imelda_primalist|Boxer's Wraps=wrist|Boxer's Boots=feet|Boxer's Armor Kit=kit:heal+sta|Boxer's Title Belt=waist|Her mother stitched the name on the back, and it's the full one.
pieter_guardian|Harbor Safety Cloak=back|Safety Officer's Armor Kit=kit:str+sta|Safety Officer's Harness=waist:agility|Safety Officer's Cloak=back:vanguard|It has a checklist sewn into it, and you'd better have ticked it.
driss_shaman|Desert Guide's Boots=feet|Desert Guide's Gloves=hands|Desert Guide's Headscarf=head|Desert Guide's Coat=chest|There's a silly little camel stitched inside the collar. It was for Nour.
matias_reaper|Bus Conductor's Gloves=hands|Bus Conductor's Belt=waist|Bus Conductor's Boots=feet|Bus Conductor's Coat=chest|He'd still like to see your ticket.
khalid_hunter|Falconer's Glove=hands|Falconer's Bracers=wrist|Falconer's Boots=feet|Falconer's Hood=head|He made one for you and a much smaller one for the bird.
rhys_ranger|Hawking Glove=hands|Hawking Belt=waist|Hawking Boots=feet|Hawking Jacket=chest|It's survived two hundred weddings and one very bad-tempered owl.
bruno_templar|Heavyweight's Hand Wraps=hands|Heavyweight's Boots=feet|Heavyweight's Shorts=legs|Prizefighter's Vest=chest|Eighteen wins, and he wore one like it for every one of them.
etienne_mage|Skater's Cloak=back|Skater's Armor Kit=kit:sp+sta|Goalie's Mitts=hands:mail_caster|Ice Rink Cloak=back:caster_crit|It's warm enough for six in the morning on the ice.
renata_rogue|Stuntwoman's Gloves=hands|Stuntwoman's Boots=feet|Stuntwoman's Knee Pads=legs|Stuntwoman's Jacket=chest|She's been thrown off a hotel in it, and it's fine.
raul_barbarian|Bull Rider's Gloves=hands|Bull Rider's Boots=feet|Bull Rider's Chaps=legs|Bull Rider's Buckle Belt=waist|The buckle's as big as your hand, and he won it fair and square.
hugo_guardian|Goalkeeper's Gloves=hands:bear|Goalkeeper's Cloak=back:tank_any|Goalkeeper's Armor Kit=kit:sta+def|Clean Sheet Cloak=back:tank_any|He wore it for his last match, and nothing got past him.
ximena_primalist|Mountaineer's Boots=feet:bear|Mountaineer's Armor Kit=kit:str+sta|Mountain Rescue Belt=waist:bear|Mountain Rescue Cloak=back:tank_any|She's carried two people down a mountain in it.
sjoerd_hunter|Dairy Farmer's Gloves=hands|Dairy Farmer's Boots=feet|Speed Skater's Leggings=legs|Speed Skater's Coat=chest|It's good for two hundred kilometers of ice, and he checked.
jogvan_tideweaver|Longliner's Gloves=hands|Longliner's Armor Kit=kit:heal+int|Longliner's Boots=feet|Faroese Storm Cloak=back|It's tarred, it's heavy, and nothing has ever got through it.
brody_legionnaire|Enforcer's Hockey Gloves=hands:bear|Enforcer's Armor Kit=kit:sta+def|Enforcer's Belt=waist:bruiser|Enforcer's Cloak=back:tank_any|You can't pull it over his head in a fight. That's the whole idea.
marco_paladin|Locksmith's Goggles=head|Locksmith's Smoke Canister=p:guard|Locksmith's Tool Belt=waist|Master Locksmith's Key=trinket:tank-ward|It doesn't open anything here. He made it anyway, and it's perfect.
marcus_stormbringer|Weatherman's Goggles=head|Weatherman's Lightning Bomb=x:nature|Pocket Barometer=trinket:int-spark|Storm Chaser's Goggles=head|They fog up about a minute before it rains.
mateo_starcaller|Observatory Goggles=head|Observatory Battery=p:haste|Telescope Eyepiece=trinket:heal-calm|Astronomer's Goggles=head|You can see the rings around things that don't have any.
marta_tinker|Machinist's Goggles=head|Machinist's Shotgun=gun|Bobbin Spring Bomb=x:physical|Marta's Rifle=gun|She holds it to her ear before she'll let you have it.
emre_rogue|Safecracker's Goggles=head|Bazaar Smoke Bomb=p:dodge|Safecracker's Gloves=hands|Clockwork Lockpick=trinket:agi-strike|It clicks when it's listening.
tarek_templar|Waterworks Goggles=head|Pump House Shield Generator=p:shield|Water Engineer's Tool Belt=waist|Cairo Pressure Gauge=trinket:tank-ward|It's steady at full pressure. On his shift, it always was.
diego_tinker|Phone Repairman's Goggles=head|Phone Repairman's Pistol=gun|Tiny Screw Bomb=x:physical|Phone Repairman's Rifle=gun|You can feel it buzz. He says that's one of his sisters calling.
camille_ranger|Bike Courier's Goggles=head|Bike Courier's Gloves=hands|Bicycle Spoke Crossbow=crossbow|Lyon Bicycle Bell=trinket:agi-fury|Ring it, and people really do get out of the way.
gianluca_guardian|Barista's Goggles=head|Espresso Steam Bomb=x:fire|Barista's Belt=waist|Espresso Machine Gauge=trinket:tank-burn|It's off the old machine. She still makes the best cup in the frontier.
emiliano_pyromancer|Fire Eater's Goggles=head|Fire Eater's Bomb=x:fire|Fire Eater's Torch=trinket:int-burn|Street Performer's Goggles=head|He does his best trick in two minutes, before the light goes green.
wes_warrior|Radiation Goggles=head|Safety Barrier=p:shield|Hazard Gloves=hands|Radiation Badge=trinket:tank-ward|He'll want to know the second that it changes color.
florian_runemaster|Viennese Locksmith's Goggles=head|Flash Powder Bomb=x:arcane|Viennese Locksmith's Gloves=hands|Viennese Lockbox=trinket:int-arcane|The keyhole's a heart, and he's embarrassed about it.
lukas_starcaller|Snow Groomer's Goggles=head|Avalanche Bomb=x:frost|Snow Groomer's Gauntlets=hands|Avalanche Beacon=trinket:tank-ward|If you go under, he'll find you. He always has.
rafael_tinker|Drone Racer's Goggles=head|Drone Racer's Pistol=gun|Scrap Rotor Bomb=x:physical|Racing Drone=trinket:agi-strike|It won the regional cup, and it's still showing off.
einar_tinker|Geothermal Goggles=head|Hot Steam Bomb=x:fire|Steam Rifle=gun|Geothermal Gauge=trinket:heal-calm|It kept a whole town warm. You'll be no trouble.
stoyan_warlock|Lineman's Goggles=head|High Voltage Bomb=x:nature|Lineman's Insulated Gloves=hands|Power Line Insulator=trinket:int-spark|It's the one that failed on him. He says they've made it up.
markus_warlock|Quarry Blaster's Goggles=head|Quarry Bomb=x:physical|Quarry Fire Bomb=x:fire|Quarry Detonator=trinket:int-burn|He can't hear you. He's been doing this for twenty years.
kit_tideweaver|Deep Diver's Goggles=head|Deep Sea Bomb=x:frost|Deep Diver's Gloves=hands|Anglerfish Lamp=trinket:heal-bloom|It works four kilometers down, and it looks back at you.
sophia_mage|Translator's Rune of Focus=rune:focus+piercing|Translator's Rune of Fire=rune:precision+overload|Translator's Rune of Thrift=rune:blood_pact+piercing|Translator's Rune of Mastery=rune:devastation+focus|It says the same thing in four languages.
haruto_runemaster|Calligrapher's Rune of Focus=rune:focus+execution|Calligrapher's Rune of Precision=rune:precision+execution|Calligrapher's Rune of Thrift=rune:blood_pact+focus|Calligrapher's Rune of Mastery=rune:devastation+execution|He did it in one stroke. He'd thrown away the other nine hundred.
pavlo_knight|Teacher's Rune of Patience=rune:steadfast+bastion|Teacher's Rune of Authority=rune:menace+ironhide|Teacher's Rune of Shelter=rune:last_stand+warding|Teacher's Rune of Endurance=rune:bastion+bulwark|He kept a classroom calm with less.
kourosh_mage|Actuary's Rune of Odds=rune:precision+fortune|Actuary's Rune of Savings=rune:blood_pact+fortune|Actuary's Rune of Risk=rune:overload+execution|Actuary's Rune of Returns=rune:devastation+overload|He's done the math. You should be fine, probably.
nizar_chronomancer|Math Teacher's Rune of Decay=rune:rot+blood_pact|Math Teacher's Rune of Focus=rune:focus+rot|Math Teacher's Rune of Division=rune:sweeping+rot|Math Teacher's Rune of Proof=rune:execution+rot|He's shown his work on the back.
santiago_runemaster|Tattooist's Rune of Ink=rune:focus+blood_pact|Tattooist's Rune of Needles=rune:precision+sweeping|Tattooist's Rune of Color=rune:overload+sweeping|Tattooist's Rune of Mastery=rune:devastation+sweeping|It stings a bit, and he'll tell you to stop moving.
federico_templar|Notary's Rune of Guarding=rune:bulwark+ironhide|Notary's Rune of Witness=rune:menace+last_stand|Notary's Rune of Sealing=rune:warding+bastion|Notary's Rune of Record=rune:last_stand+bastion|It's signed, stamped and dated. He insisted.
kesten_the_catalogued|Archivist's Insight=ench:bracer:int+sp|Archivist's Focus=ench:gloves:int+crit|Archivist's Memory=ench:chest:int+sta|Archivist's Ink=ench:weapon:proc-int-arcane|It's filed under your name. He made the label himself.
minh_chronomancer|Controller's Calm=ench:bracer:heal+spi|Controller's Focus=ench:gloves:heal+int|Controller's Patience=ench:chest:int+mp5|Controller's Clearance=ench:weapon:proc-heal-calm|He's never raised his voice, and forty planes landed anyway.
astrid_starcaller|Aurora Reflexes=ench:boots:agi+sta|Aurora Grip=ench:gloves:agi+crit|Aurora Warmth=ench:chest:sta+agi|Aurora Strike=ench:weapon:proc-agi-frost|It's green over Kiruna tonight, and a little of it's in this.
lucia_suncleric|Hairdresser's Touch=ench:gloves:heal+spi|Hairdresser's Cape=ench:cloak:spi+sta|Hairdresser's Shine=ench:off_hand:heal+crit|Hairdresser's Kindness=ench:weapon:proc-heal-bloom|You'll feel better about everything, and your hair looks great.
mariana_priest|Steady Hands=ench:gloves:heal+crit|Quiet Footsteps=ench:boots:spi+sta|Shielding Apron=ench:chest:heal+sta|Healing Beam=ench:weapon:proc-heal-holy|It's accurate to the millimeter. She wouldn't have it any other way.
valeria_cultist|Late Night Voice=ench:bracer:sp+spi|Radio Static=ench:gloves:sp+crit|Graveyard Shift=ench:chest:int+sp|Dead Air=ench:weapon:proc-int-shadow|If you hear humming, that's normal. She's apologized to it.
samir_stormbringer|Control Tower Focus=ench:bracer:int+crit|Flight Path=ench:boots:int+sta|Tailwind=ench:cloak:int+spi|Landing Light=ench:weapon:proc-int-spark|He's left it on for you.
amadou_legionnaire|Wrestler's Grip=ench:gloves:str+crit|Wrestler's Footing=ench:boots:str+sta|Wrestler's Heart=ench:chest:str+sta|Wrestler's Throw=ench:2h:proc-str-strike|You'll hear drums. That's how you know that it's working.
ryan_warlock|Salesman's Ring=ring|Salesman's Lucky Citrine=gem:yellow:crit+int|Salesman's Necklace=neck|Boston Signet Ring=ring|He'll knock ten percent off it, but only for you.
fiona_witchhunter|Investigator's Ring=ring:tank_any|North Sea Citrine=gem:yellow:def+sta|Investigator's Necklace=neck:tank_any|Graeme's Ring=ring:tank_any|She checked every facet, then she checked them again.
berat_tinker|Dentist's Silver Ring=ring|Dentist's Polished Citrine=gem:yellow:int+heal|Dentist's Necklace=neck|Dentist's Gold Ring=ring|It's the same gold he used for fillings, and you've been very brave.
valentina_starcaller|Stargazer's Ring=ring|Stargazer's Citrine=gem:yellow:crit+str|Stargazer's Necklace=neck|Southern Cross Ring=ring|There are five small stones in it, and she set the last one twice.
oliver_suncleric|Optician's Ring=ring|Optician's Lens Citrine=gem:yellow:int+spi|Optician's Monocle Chain=neck|Optician's Fine Ring=ring|Which one looks better, the first ring or the second?
isabela_mage|Lagoon Glass Ring=ring|Lagoon Glass Bead=gem:blue:spi+sp|Lagoon Glass Necklace=neck|Little Glass Fish=trinket:int-burn|It swims if you hold it up to the light.
facundo_chronomancer|Watchmaker's Ring=ring|Watch Jewel=gem:yellow:int+spi|Watchmaker's Necklace=neck|Watchmaker's Pocket Watch=trinket:heal-calm|It runs four seconds fast, and he likes it that way.
carolina_shaman|River Pilot's Totem=totem|River Pilot's Staff=staff:agility|Carved River Boat=trinket:agi-strike|Amazon River Totem=totem|You can feel which way the river's going.
hana_shaman|Lifeguard's Totem=totem|Lifeguard's Paddle Shield=shield:plate_healer|Carved Surfboard=trinket:heal-bloom|Maori Carved Totem=totem|There are two names under the base, where only your hand will find them.
tomas_warrior|Rigger's Bow=bow:marksman|Rigger's Polearm=polearm|Rigger's Lucky Block=trinket:str-strike|Circus Rigger's Polearm=polearm|It held up a trapeze for six years. It'll hold up you.
sondre_stormbringer|Sailor's Wand=wand|Sailor's Staff=staff|Carved Sailboat=trinket:int-spark|Norwegian Sailor's Staff=staff|It's made from a real mast, and it still creaks in the wind.
saoirse_starcaller|Hurling Shield=shield|Hurler's Lucky Splinter=trinket:tank-ward|Kilkenny Ash Shield=shield|Hurling Coach's Shield=shield|There are eleven notches round the rim, one for each girl on the team.
ileana_necromancer|Orchestra Wand=wand|Orchestra Staff=staff|Violin Bridge=trinket:int-shadow|First Violinist's Wand=wand|It's a violin bow, and she's stopped pretending that it isn't.
joaquin_suncleric|Teacher's Libram=libram|Teacher's Wooden Shield=shield|Carved Mate Cup=trinket:str-holy|Novelist's Libram=libram|It's nine chapters long. He'd love to know what you thought.
luka_stormbringer|Ferryman's Wand=wand|Ferryman's Staff=staff|Carved Ferry Wheel=trinket:int-spark|Adriatic Ferry Staff=staff|There's a very small water polo ball carved on the end.
iker_guardian|Pelota Player's Bow=bow:marksman|Pelota Coach's Polearm=polearm|Carved Bread Stamp=trinket:str-strike|Basque Baker's Polearm=polearm|You can still get a loaf out of the oven with it.
mauricio_reaper|Undertaker's Staff=staff:bear_weapon|Carved Marigold=trinket:tank-calm|Altar Maker's Staff=staff:bear_weapon|Day of the Dead Staff=staff:bear_weapon|There's room on it for whoever you're missing.
yiannis_paladin|Harbor Libram=libram|Boat Plank Shield=shield:plate_healer|Carved Fishing Boat=trinket:heal-bloom|Cretan Fisherman's Shield=shield:plate_healer|It's painted blue, and it floats. He checked.
rafa_guardian|Busker's Bow=bow:marksman|Musician's Polearm=polearm|Carved Guitar Pick=trinket:str-strike|Wedding Singer's Polearm=polearm|It's played eleven hundred first dances, and he still winks at the groom.
gilberto_paladin|Santero's Libram=libram|Cottonwood Polearm=polearm|Carved Santo=trinket:str-holy|Chimayo Libram=libram|There's a carving on the cover, and it's the only one he ever made that smiles.
nuwan_tideweaver|Beach Guard's Wand=wand|Beach Guard's Songbook=tome|Carved Whistle=trinket:heal-bloom|Sri Lankan Rescue Wand=wand|He carved it out of the old rescue boat.
sione_tideweaver|Paddler's Staff=staff:spirit_healer|Tongan War Paddle=polearm:tide_healer|Carved Whale=trinket:heal-calm|Tongan Voyager's Staff=staff:high_healer|Hum near it, and it hums the harmony.
vikram_legionnaire|Javelin Thrower's Shield=shield:strength|Javelin Polearm=polearm|Carved Javelin Tip=trinket:str-fury|Olympic Trials Polearm=polearm|He threw one eighty-five meters. He'll let you know the exact number.
liam_suncleric|Firefighter's Burn Salve=p:arm|Firefighter's Tonic=g:sta+spi|Bushfire Potion=p:regen|Blue Mountains Elixir=b:heal+spi|It smells of eucalyptus, and it clears your head.
callum_venomancer|Taipan Weapon Poison=o:ap|Snake Handler's Antidote=p:free|Crocodile Oil=g:sta+arm|Aussie Snake Elixir=g:sta+dodge|He says it's mostly safe, and then he asks how much you weigh.
alonso_pyromancer|Potter's Glaze Oil=o:sp|Potter's Clay Tonic=g:sta+arm|Kiln Fire Flask=x:fire|Cobalt Blue Elixir=b:sp+int|It's a beautiful blue. Your teeth will be too, for a day or so.
ziad_felsworn|Paramedic's Healing Potion=p:heal|Paramedic's Tonic=g:sta+hp5|Paramedic's Adrenaline=p:guard|Beirut Rescue Elixir=g:sta+dodge|He's written the time on the label. He always does.
marisol_priest|Night Nurse's Balm=p:arm|Night Nurse's Coffee Tonic=b:sp+spi|Night Nurse's Mana Potion=p:mana|Bogota Night Shift Elixir=b:sp+haste|It'll get you to seven in the morning, and she's proof.
orlando_witchdoctor|Barber's Bay Rum=b:sp|Barber's Pomade=b:crit+sp|Barber's Aftershave=p:haste|Santurce Barber's Elixir=b:sp+int|You look sharp, and you smell incredible.
nicolas_bloodmage|Ambulance Rider's Potion=p:heal|Ambulance Rider's Tonic=g:sta+arm|Ambulance Rider's Adrenaline=p:haste|Lima Siren Elixir=g:sta+hp5|People get out of your way. It isn't clear why.
thiago_paladin|Physio's Muscle Rub=p:arm|Physio's Tonic=g:sta+hp5|Physio's Recovery Potion=p:regen|Physio's Strength Elixir=b:heal+int|Twice a day, and don't skip it. He'll know.
vuk_knight|Homemade Plum Brandy=b:str|Tavern Keeper's Tonic=g:sta+def|Tavern Keeper's Fire Brandy=x:fire|Novi Sad Plum Brandy=g:sta+str|He only gets the good cups out for this one.
yusuf_venomancer|Pharmacist's Eye Drops=b:agi+crit|Pharmacist's Antidote=p:free|Pharmacist's Weapon Poison=o:ap|Basra Pharmacist's Elixir=b:agi+ap|He asked your name and wrote it on the label.
gunnar_barbarian|Shed-Brewed Lager=b:str+sta|Shed-Brewed Stout=g:sta+hp5|Exploding Homebrew=x:physical|Brewmaster's Strong Ale=b:str+ap|There's a tooth mark on the cork. That's from Bruno, who's a dog.
elie_bloodmage|Clinic Numbing Potion=p:guard|Clinic Tonic=g:sta+dodge|Clinic Needle Oil=o:ap|Beirut Clinic Elixir=b:sp+sta|You won't feel a thing. Everybody asks for him by name.
omar_venomancer|Exterminator's Fogger=x:nature|Scorpion Weapon Poison=o:ap|Exterminator's Antidote=p:free|Desert Scorpion Elixir=b:agi+crit|It's only a little bit scorpion.
camila_venomancer|Lab Antidote=p:free|Lab Scorpion Oil=o:ap|Lab Stimulant=p:haste|Durango Scorpion Elixir=b:agi+haste|She's milked ten thousand scorpions, and she's named some of them.
nadim_pyromancer|Burn Nurse's Cream=p:arm|Burn Nurse's Coffee Tonic=b:sp+haste|Burning Oil Vial=x:fire|Beirut Burn Nurse's Elixir=b:sp+crit|One a day with food. He's very serious about the food.
reto_priest|Glacier Cream=p:arm|Mountain Rescue Tonic=g:sta+spi|Mountain Rescue Potion=p:heal|Swiss Mountain Elixir=b:heal+int|It goes down the rope with him every time he goes to get somebody.
andreas_venomancer|Cough Syrup=g:sta+hp5|Village Pharmacist's Oil=o:ap|Village Pharmacist's Antidote=p:free|Cherry Cough Elixir=b:agi+int|It tastes of cherries. He got that part right in the end.
rosa_hunter|Safari Guide's Bandage=h:poison|Safari Guide's Sun Salve=p:arm|Safari Guide's Smelling Salts=p:free|Safari Tent=n|You'll hear lions. She says that's fine, as long as you can hear them.
amber_druid|Marsh Herb Bandage=h:disease|Marsh Mud Salve=p:arm|Marsh Reed Tent=n|Wetland Herb Bandage=h:mana|She grew everything in it, and she can tell you which bank it's from.
eino_barbarian|Lumberjack's Bandage=h:bleed|Lumberjack's Pine Salve=p:arm|Lumberjack's Tent=n|Finnish Lumberjack's Bandage=h:armor|There's birch bark in it. His father did it like that.
karim_felsworn|Surveyor's Bandage=h:bleed|Surveyor's Sun Salve=p:arm|Surveyor's Tent=n|Surveyor's Field Kit=h:party|Everything's in the right place, and he's measured it.
bashir_witchhunter|Stonecutter's Bandage=h:bleed|Stonecutter's Dust Salve=p:arm|Stonecutter's Tent=n|Master Stonecutter's Bandage=h:armor|He's hit his own thumb enough times to be very good at these.
anjali_druid|Curry Leaf Dal=m:int+spi|Fever Tea=d:mp5+spi|Student's Lentil Curry=m:heal+int|Suresh's Good Dal=m:heal+spi|She followed his handwriting exactly, even where it was wrong.
delroy_witchdoctor|Night Bakery Rolls=m:heal+spi|Spanish Town Bun=m:sta+hp5|Strong Bush Tea=d:heal|Jamaican Breakfast=m:int+heal|It's still warm, and he won't tell you how.
giorgi_primalist|Shepherd's Cheese=m:str+sta|Shepherd's Lamb Stew=m:sta+hp5|Mountain Herb Tea=d:hp5+sta|Georgian Shepherd's Feast=m:str+ap|You can't leave until you've had seconds.
ratih_ranger|Ranger's Leaf Bandage=h:poison|Ranger's Leaf Salve=p:arm|Jungle Hammock Tent=n|Rainforest Ranger's Bandage=h:dodge|You have to keep still for a minute. The orangutans were better at it.
isla_witchhunter|Gamekeeper's Bandage=h:bleed|Gamekeeper's Smelling Salts=p:free|Gamekeeper's Tent=n|Highland Gamekeeper's Bandage=h:dodge|It's tweed on the outside. Obviously.
freja_priest|Midwife's Bandage=h:bleed|Midwife's Smelling Salts=p:free|Midwife's Calming Salve=p:guard|Danish Midwife's Bandage=h:mana|Breathe. She's done this about two thousand times.
ramiro_primalist|Silver Miner's Bandage=h:burn|Silver Miner's Salve=p:arm|Silver Miner's Tent=n|Bolivian Miner's Field Kit=h:party|Three generations of his family have carried one of these underground.
graham_warlock|Hospice Nurse's Bandage=h:disease|Lavender Salve=p:guard|Hospice Nurse's Smelling Salts=p:free|Hospice Nurse's Soft Bandage=h:mana|He warms his hands before he puts it on.
skye_pyromancer|Firefighter's Burn Dressing=h:burn|Bushfire Ash Salve=p:arm|Fire Crew Tent=n|Bushfire Crew's Field Kit=h:party|Everybody on the crew has written their name on the tin.
mohammed_chronomancer|Rooftop Mint Tea=d:sp|Hostel Breakfast=m:int+spi|Aqaba Fish Stew=m:sp+sta|Red Sea Mint Tea=d:sp+spi|He's poured one too many again. Somebody always turns up.
cristobal_knight|Forest Ranger's Burn Dressing=h:burn|Firebreak Salve=p:guard|Forest Ranger's Tent=n|Chilean Ranger's Bandage=h:armor|It's got through four days on a burning hill.
tobias_paladin|Stonemason's Bandage=h:bleed|Stonemason's Salve=p:arm|Stonemason's Tent=n|Cathedral Mason's Bandage=h:armor|He says it isn't quite finished. It's perfect.
sebastian_bloodmage|Argentine Steak=m:sta+hp5|Grandmother's Chimichurri=m:agi+sta|Grillmaster's Ribs=m:sta+dodge|Sunday Asado=m:agi+ap|It takes six hours, and you aren't allowed to touch the fire.
taras_witchhunter|Hazard Worker's Bandage=h:disease|Hazard Worker's Salve=p:guard|Hazard Worker's Tent=n|Pripyat Guide's Bandage=h:armor|It only glows a little. He's had it checked, twice.
faris_shaman|Date Syrup Cake=m:int+sp|Desert Well Water=d:mp5+spi|Friday Lamb and Rice=m:heal+spi|Al-Tamimi Family Feast=m:heal+int|You'll have to say that you're full three times before he believes you.
alvaro_venomancer|Truck Stop Honey=m:agi+sta|Honey Tea=d:sta+hp5|Honey Glazed Ham=m:sta+dodge|Beekeeper's Honey Cake=m:agi+ap|There's a bee on it. It's a friendly one.
clara_primalist|Forester's Bandage=h:bleed|Tree Sap Salve=p:arm|Forester's Tent=n|Old Forest Bandage=h:mana|It's four hundred years of bark, and it knows what it's doing.
leif_primalist|Tree Climber's Bandage=h:bleed|Tree Climber's Salve=p:arm|Tree Climber's Hanging Tent=n|Oregon Tree Climber's Bandage=h:dodge|He's gone twenty-five years without a fall, so it's never been used.
pedro_witchdoctor|Herbalist's Paper Bandage=h:poison|Herbalist's Salve=p:arm|Herbalist's Smelling Salts=p:free|Grandfather's Herb Bandage=h:mana|It comes with a story. The story's not optional.
marcelo_barbarian|Demolition Worker's Bandage=h:bleed|Demolition Worker's Salve=p:arm|Demolition Worker's Tent=n|Wrecking Crew's Field Kit=h:party|He packed it for a crew of twelve, just in case.
matthias_necromancer|Bone Setter's Bandage=h:bleed|Bone Setter's Salve=p:arm|Cave Camp Tent=n|Museum Bone Setter's Bandage=h:armor|He says that he's never lost a patient. They were all fossils.
ines_druid|Orange Blossom Bandage=h:burn|Orange Blossom Salve=p:arm|Courtyard Tent=n|Seville Orange Bandage=h:mana|It smells like a courtyard at six in the morning.
wade_barbarian|Trapper's Bandage=h:bleed|Bear Grease Salve=p:arm|Trapper's Tent=n|Yukon Trapper's Bandage=h:armor|It's good to forty below. He's tested it on himself.
ulises_druid|Mangrove Bandage=h:disease|Mangrove Salve=p:arm|Mangrove Tent=n|Veracruz Mangrove Bandage=h:mana|It holds you together the way that the roots hold up a coast.
wyatt_ranger|Rock Climber's Bandage=h:bleed|Rock Climber's Chalk Salve=p:arm|Cliffside Tent=n|Moab Climber's Bandage=h:dodge|You'll be back on the wall by tomorrow, and he'll hold the rope.
mathieu_primalist|Nickel Miner's Bandage=h:bleed|Nickel Miner's Salve=p:arm|Nickel Miner's Tent=n|Sudbury Miner's Field Kit=h:party|There's a hockey card in the lid. It's one of his boys.
jack_warrior|Stockman's Damper=m:str+sta|Billy Tea=d:hp5+sta|Outback Beef Stew=m:str+ap|Jack's Pub Steak=m:str+crit|It's hanging off both sides of the plate.
saif_hunter|Desert Traveler's Bandage=h:burn|Desert Traveler's Sun Salve=p:arm|Desert Camel Tent=n|Desert Wedding Tent=n|It's the good one, from their wedding. Wipe your feet.
doina_starcaller|Cellar Stew=m:heal+int|Vineyard Grape Juice=d:mp5+spi|Winemaker's Roast=m:heal+spi|Moldovan Red Wine=d:heal+spi|The label's in her mother's writing, and it was a very good year.
urska_chronomancer|Cave Rescuer's Bandage=h:bleed|Cave Rescuer's Smelling Salts=p:free|Cave Rescuer's Tent=n|Slovenian Cave Rescue Kit=h:party|She's put a spare light in it. She always does.
tibor_reaper|Old Mine Bandage=h:bleed|Old Mine Salve=p:arm|Old Mine Tent=n|Slovak Silver Miner's Bandage=h:armor|He made it three sizes too big, and Eva laughed at him.
karmenu_runemaster|Boat Fisherman's Bandage=h:burn|Sea Salt Salve=p:arm|Boat Sail Tent=n|Gozo Fisherman's Bandage=h:mana|It's got sea salt in it, so it stings, and he's sorry.
davit_legionnaire|Mine Clearer's Bandage=h:bleed|Mine Clearer's Smelling Salts=p:free|Mine Clearer's Tent=n|Mine Clearer's Field Kit=h:party|Walk where he walked, and you won't need it.
arben_rogue|Strong Bunker Espresso=d:ap|Lakeside Grilled Fish=m:agi+sta|Bunker Cafe Breakfast=m:agi+crit|Albanian Lake Feast=m:agi+ap|He shakes his head when you ask for more. That means yes.
"""
