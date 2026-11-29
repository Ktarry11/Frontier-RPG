# -*- coding: utf-8 -*-
"""Sheet 8: the Caelora start route (claude/recruit_art_prompts_sheet8.md), written one at a time as each is placed.

Kyle, 28 Nov 2026: eight new Earthborn companions from the White Expanse to Aurelion, "Woman near the capital, men at
the start", two tanks, two healers, two melee and two ranged, the level 3 healer a Witch Doctor. The art landed the same
day and is sliced. Pedro Alves (the healer) keeps his dispensary in Lumen Reach's Earthborn Lodge and Marcelo Ibanez
(melee) camps below the Fallen Arches. The other six are written when their zones are built.

The recruit-overhaul voice: whole sentences said out loud, no clipped fragments, no "it's not X, it's Y". Recruits are
strangers to each other, so nobody's text names another.
"""

TRAITS = {
    "pedro_witchdoctor": "Warm, unhurried and quietly brave. He hands everyone a cup of something hot, explains what's "
                         "in it whether they asked or not, and gets stubborn with anyone who won't rest.",
    "marcelo_barbarian": "Loud, quick and generous, with a temper that's over in a minute. He's the first one through "
                         "the door and the worst at waiting, and he talks about his daughter more than he means to.",
    'hugo_guardian': "Loud, warm and brave, a natural organiser who shouts instructions like everyone's his back four. Calm under attack, nervous at small talk, and fiercely protective of the youngest in any group.",
    'matthias_necromancer': "Shy, precise and kind, with a dry wit people miss the first time. He's gentle with the dead and careful with the living, and he never raises his voice.",
    'andres_felsworn': "Quiet, formal and deeply decent, with a very dark sense of humour he keeps for people he trusts. He doesn't lie, he doesn't make promises he can't keep, and he can't stand a bully.",
    'nadim_pyromancer': "Fast, sociable and sharp-tongued, a natural nurse who's practical, unshockable and bossy. He teases constantly and comforts seriously, and he knows exactly when to switch.",
    'florian_runemaster': 'Quick, cheeky and charming, bored in seconds and hopeless near anything locked. Sharper than people expect and lonelier than he lets on.',
    'valeria_cultist': "Clever, dry and warm underneath, a born listener who's bad at talking about herself. She doesn't scare easily, and she'll tell anyone to their face when they're being an idiot.",
    'ines_druid': "Gentle, stubborn and quietly funny, a gardener who treats frightened people like seedlings. She's not soft: she knows exactly when something has to be cut back.",
    'lukas_starcaller': "Steady, dry and practical, very hard to rattle, and at his best at three in the morning when everything's gone wrong. He says little about himself and a lot about the weather.",
    'rafael_tinker': "Cheerful, fast-talking and generous, hopelessly curious about every machine he sees, and patient with machines in a way he's never managed with people.",
    'samir_stormbringer': "Methodical, patient and warm, with a dry humour he uses to calm people down. A family man through and through, and very good at sounding like he's never panicked.",
}

BATCH = {
"pedro_witchdoctor": dict(
    greeting="Sit down a minute, my friend, you look like you need it. Here, this one's lemon balm and a little "
             "ginger, and it's good for the nerves.",
    backstory=(
        "Pedro ran his family's herbal remedy stall in the Sao Jose market in Recife, the third generation behind the "
        "same counter. He was pulling the shutter down on a Friday evening when the light came, and he woke on a "
        "hillside of pale gold grass with his two cloth bags over his shoulders and the shutter key in his hand. Now "
        "he keeps a little dispensary in Lumen Reach, where the new Earthborn are brought, and most of them have had a "
        "cup of his tea before anything else. Up here his grandmother's recipes answer him, and something he can't "
        "see sits on his shoulder while he brews."),
    before=(
        "He grew up behind the counter of the stall, sorting dried leaves into paper twists before he could read. His "
        "grandmother knew a remedy for everything and a story to go with each one, and his mother kept the books.\n\n"
        "He tried an office job at an insurance company and lasted eighteen months. He came back the week his "
        "grandmother died and never left."),
    adjustment=(
        "The scholars found him brewing tea over a little fire on his third morning, and they were so taken with what "
        "it did for a burned apprentice that they haven't stopped asking him questions since.\n\n"
        "He lets them watch him work and write it all down, and he charges them in ingredients. What he hasn't got "
        "used to is the warm weight on his shoulder whenever the pot starts to boil."),
    now=(
        "He sees everyone who comes through the Earthborn Lodge: the frightened, the hurt and the ones who just need "
        "someone to talk to.\n\n"
        "He asks every new arrival the same question, whether they've seen a teacher from Recife with two boys. Then "
        "he makes them a cup of tea, and he always makes one more than there are people."),
    forward=(
        "He wants to find his family, or just to know they're all right.\n\n"
        "Before that, he wants to understand whatever sits on his shoulder when he brews. His grandmother always said "
        "she had a spirit that helped her, and he used to think it was one of her stories."),
    look=("Brazilian man, 40, medium build with a slightly round warm face, short curly black hair going grey at the "
          "temples, a short neat beard, warm brown skin, kind dark eyes. Earthy green witch doctor robes with "
          "feathers, beads and bone charms, a gnarled staff hung with herb bundles and vials, two cloth shoulder "
          "bags."),
),
"marcelo_barbarian": dict(
    greeting="Careful there, that whole arch is coming down one of these days, and I'd rather it didn't take you with "
             "it. I'm Marcelo, and I knock things down for a living.",
    backstory=(
        "Marcelo took condemned houses down by hand and by machine on the hills of Valparaiso, in Chile, from the day "
        "he left school at sixteen. He was on a Saturday shift, swinging a sledgehammer at the last wall of a "
        "burned-out house, when the light came. He woke on the White Expanse still holding the hammer, and the wall in "
        "front of him was a marble arch older than his whole country. Now he clears the rubble of the old monuments "
        "that have started cracking and falling, and he fights whatever climbs up out of the cloud with the same "
        "swing he used on walls."),
    before=(
        "He grew up on Cerro Baron in a house that leaned so badly you had to hold your plate at dinner. His father "
        "worked the docks, and Marcelo went straight onto the demolition crews.\n\n"
        "He had a daughter, Isidora, who lived with her mother in Vina del Mar. He saw her every other weekend, and "
        "he missed more of those weekends than he likes to admit."),
    adjustment=(
        "He didn't hit the arch. He sat down in the grass for a long time instead, and he hasn't told anyone what he "
        "did there.\n\n"
        "The Aetherian builders took him on the same week. They want every broken stone written down before it's "
        "moved, and he wants it moved before it falls on someone, so they argue every day and secretly like each "
        "other."),
    now=(
        "He camps in a tent on the slope below the Fallen Arches, because he says a man who knocks things down "
        "shouldn't sleep under a roof he didn't build.\n\n"
        "He knocks on every wall he passes to hear what's inside. Wherever he sits, he draws little stick figures in "
        "the dust without noticing he's doing it."),
    forward=(
        "He wants to see his daughter again and to be there every single weekend.\n\n"
        "Lately he's started wanting to build something, one thing that lasts, and that scares him more than the "
        "cloud does."),
    look=("Chilean man, 34, compact and athletic, short black hair, stubble, light olive skin, dark eyes, a quick grin. "
          "Barbarian leathers and fur over a sleeveless tunic, a heavy two-handed war hammer, a green felt-tip pen "
          "clipped to his collar and stick-figure doodles on one forearm."),
),
'hugo_guardian': dict(
    greeting="Get behind me if anything comes up over that edge, yes? I'm Hugo, and I keep the bridges round here.",
    backstory='Hugo kept goal for a third-division club in Gothenburg for eleven years and carried sofas for a removals firm on his days off. He was in the air, diving for an eighty-ninth-minute penalty, when the light came, and he landed on cold white stone with nothing in his hands. The scholars of one of the houses put a shield in them after a month, because he kept stepping in front of their apprentices. Now he keeps the broken bridges round Anchorhold, where the islands came apart, standing in the gap for people who lost their homes.',
    before='He grew up on Hisingen, across the river from Gothenburg, the son of a crane operator and a school dinner lady. He went in goal at seven because he was the tallest and nobody else wanted to, and he never came out.\n\nHe missed out on two bigger clubs at nineteen and stayed eleven years at a small one. He was going to retire at the end of the season and coach the youth sides.',
    adjustment="He never found out if he saved the penalty, and he thinks about it more than he'd like to admit.\n\nThe scholars found him fascinating and a little vulgar, and he decided to take that as a compliment. When the houses asked for Earthborn to help the people out in the Reaches, he was first to put his hand up.",
    now="He guards the bridges round Anchorhold at night, when things come up out of the cloud chasms. Most of the people behind him are Aetherians who lost everything when the ground fell away.\n\nHe shouts instructions at everyone like they're his defenders, and he apologises for it about half the time.",
    forward='He wants to know whether his little sister Elin made it through, wherever she is.\n\nMore than that, he wants to coach somebody properly, the way he was going to before all this.',
    look='Swedish man, 31, tall and broad-shouldered, short sandy-blond hair, a short beard, blue eyes, a wide grin. Heavy guardian plate with a big round shield, and taped goalkeeper gloves tucked into his belt.',
),
'matthias_necromancer': dict(
    greeting="Please mind the bones on the floor, I haven't numbered them yet. I'm Matthias, and I'm recording the dead.",
    backstory="Matthias spent fifteen years at the natural history museum in Leipzig putting skeletons back together, from a mammoth to a medieval woman with a badly healed leg. He was alone in the back room at night, fitting the last vertebra into a cave bear's spine, when the light came. He woke on a broken island in the Shattered Reaches among the bones of something enormous, and he spent his first morning sorting them. Now he works with the scholars naming the Reaches' dead, and when he asks them, the bones get up and fight for him.",
    before="He grew up above his mother's piano studio, listening to beginners play scales through the floor. His father died suddenly when he was twelve, and he became the boy who collected bird skulls.\n\nHe studied in Jena and gave Sunday talks to school groups at the museum. He met Katrin, a radiographer, over an X-ray of a fossil, and they were together eleven years.",
    adjustment="When the scholars found him, he'd laid out half a skeleton nobody on the islands had ever seen whole.\n\nThe power that came to him up here is the one he's least comfortable with. He has very firm rules about when he asks the dead to rise, and he always asks rather than tells.",
    now="He lives in an old Aetherian watchtower on one of the broken islands of the Reaches, with unidentified bones laid out on every flat surface.\n\nSome of what he finds is older than the houses' records. He's sure it means something, and he can't yet say what.",
    forward="He wants to see Katrin again, and to finally ask her properly.\n\nUntil then, he means to give every one of the Reaches' dead a name before the islands fall into the cloud.",
    look='German man, 38, tall and thin, short light-brown hair, clean-shaven, round wire glasses, ink on his fingers. Dark grey necromancer robes with bone clasps, a staff topped with a small skull, and a measuring tape round his neck.',
),
'andres_felsworn': dict(
    greeting="Stay where I can see you, and don't lean on the railings. I'm Andres, and I keep the walkways up here.",
    backstory="Andres spent twelve years as a prison officer at La Picota in Bogota, on the wing for the men nobody else would take. He was walking the wing on a night shift when the light came, and he woke in a golden forest on a sky island with his keys still on his belt and a voice in his head that hadn't been there before. Something followed him through and settled in him, and he holds it the way he held a wing: firmly, fairly and without looking away. Now he guards the walkways above Loftwood in the Gilded Canopy.",
    before="He grew up in Bosa, on Bogota's south side, the man of the house from six years old. He did his military service and took the prison service exam because it paid steadily.\n\nIn his ninth year a riot broke out on his wing, and a young officer named Julian was killed. Andres held a stairwell for forty minutes, and he never felt he'd earned the commendation.",
    adjustment="He thought he'd gone mad, and the keepers who found him thought he was possessed. A scholar took a month to explain that he was holding something rather than the other way round.\n\nHe doesn't know if it was in him all along, and he's afraid to ask.",
    now="He guards the walkways above Loftwood, where the old trees drop branches and the forest's beasts have turned violent. The keepers trust him because he asked permission before he set foot in their sanctuaries.\n\nHe keeps the demon on a short leash, and when the villages need it, he lets it off just enough.",
    forward="He wants to see his mother and sisters again and know they're safe.\n\nHe wants to be certain he's the one in charge of what's inside him, and he isn't certain yet.",
    look='Colombian man, 36, big and solid, close-cropped black hair, a trimmed beard, light brown skin, dark watchful eyes. Black and green felsworn plate with fel-green runes, a heavy blade held low, and a ring of brass keys on his belt.',
),
'nadim_pyromancer': dict(
    greeting="Sit, sit, you're limping, don't argue with me. I'm Nadim, from the Infirmary, and I'll have that seen to in a minute.",
    backstory="Nadim spent six years as a nurse on the burns unit at a big hospital in Beirut, the ward nobody else wanted. He was changing a dressing on a little boy's arm when the light came, and he woke in a golden forest with gauze in his hands and no boy. The keepers found him trying to treat a wounded sky-beast with cloth and water, and when his hands caught fire and the burns closed under the flame, everybody screamed. Now he runs the Infirmary in Loftwood, healing with the thing he spent his life cleaning up after.",
    before="He grew up above his father's pharmacy in Achrafieh, counting pills into bags by nine and reading labels out to old women who couldn't.\n\nHe worked thirty hours straight the night of the port explosion in 2020, and the scar on his hand is from a trolley that caught fire. He'd just said yes to a job in Paris near his sister when everything changed.",
    adjustment='He finds it either very funny or deeply unfair that fire answers him, depending on the day. He makes jokes about it constantly, because the alternative is thinking about it.\n\nThe scholars want to study his fire, and he lets them, as long as they hold the bandages.',
    now="He works the Infirmary in Loftwood, healing the keepers, the villagers and the Earthborn who come through. The old trees are sickening, and every week there are more injured.\n\nHe checks everyone's hands for burns without asking, and he always knows where the nearest water is.",
    forward='He wants to know the boy on his ward was all right, and to get word to his parents and his sister Rana.\n\nMost of all, he wants to find out whether his fire can heal the trees.',
    look='Lebanese man, 29, slim and quick, short dark hair, light stubble, olive skin, bright dark eyes, a burn scar on the back of one hand. Pyromancer robes of red and gold with the sleeves rolled up, small flames curling round his fingers, and bandage scissors in his tunic pocket.',
),
'florian_runemaster': dict(
    greeting="Servus, is that door locked? Please say it's locked. I'm Florian, and I open things for a living.",
    backstory="Florian was a locksmith in Vienna with his own shop and van, out at all hours letting people back into flats they'd locked themselves out of. He was kneeling at a stranger's door in a stairwell at two in the morning when the light came, and the door opened under his picks onto a white-marble terrace in the Lenswold. The scholars caught him cheerfully breaking into one of their sealed archives two days later, and they were so impressed they gave him a job instead of a cell. Now he opens the sealed vaults of Lowstair, and he goes in first.",
    before="He grew up in Ottakring, the son of a tram driver and a school secretary, and took apart every lock in the flat before he was ten. He bought his old master's shop on Thaliastrasse at twenty-four.\n\nHe met Jonas, a pastry chef, at a friend's birthday, when Florian picked the lock on the host's drinks cabinet and Jonas told him off. They'd been talking about getting a dog.",
    adjustment="He's never been able to shake the feeling that he opened something he shouldn't have.\n\nThe runes on the Aetherians' old doors read like locks to him, and the same power lets him cut through space for half a second at a time. He calls it the best lock pick ever made.",
    now="He works out of a cramped room at the back of Lowstair's reading room, surrounded by the sealed doors he's been asked to open. Some of what's behind them is knowledge, and some of it has teeth.\n\nHe tries every door handle he passes, and he can't sit still in a library to save his life.",
    forward="He wants to get back to Jonas, or just to know he's all right.\n\nIf there's a door home anywhere up here, he means to be the one who finds it.",
    look='Austrian man, 27, lean and wiry, messy dark-brown hair, light stubble, green eyes, a cheeky grin. Dark leathers with glowing blue runes, a short runeblade, and a ring of lock picks on his belt with a little brass apricot charm.',
),
'valeria_cultist': dict(
    greeting="You've got the look of somebody who can't sleep either. I'm Valeria, and I'm very good company at three in the morning.",
    backstory='Valeria hosted a late-night paranormal call-in show on a small Madrid radio station for eight years, from midnight to three, and she never believed a word her callers told her. She was on air, being kind to a woman who said she could hear the sky humming, when the light came and the line went dead. She woke in the Crownlands still wearing her headphones, with the humming in her own ears. Now something old whispers at the edge of her hearing, and the power it gave her has turned out real and ugly. She finds this professionally humiliating.',
    before="She grew up in Lavapies above her mother's hair salon, falling asleep to her abuela's ghost stories. She studied journalism and ended up on the graveyard shift because it was the only slot going.\n\nHer show became a cult hit with insomniacs, taxi drivers and night nurses. Her marriage to Sergio ended because they never saw each other in daylight, and they still have coffee once a month.",
    adjustment="She never found out who her last caller was, and she's been listening for her ever since.\n\nOne of Aurelion's scholar houses took her on as an interpreter of sorts. The houses don't trust her, and they can't stop asking her questions.",
    now="She rents a room above a noble estate's gatehouse in the Crownlands, near Aurelion's north gate, with every surface covered in her notes.\n\nSome of what the whispers tell her lines up with records the houses have kept secret for centuries. She fights by turning them outward, and she hates how easily it comes.",
    forward="She wants to find out what's whispering to her, and what it wants.\n\nShe wants to see her mother and her abuela again, and to find the woman from her last call.",
    look='Spanish woman, 33, long dark hair worn loose, sharp dark eyes, light olive skin, a dry knowing look. A long dark coat over cultist robes with faint purple sigils, and battered studio headphones round her neck.',
),
'ines_druid': dict(
    greeting="Mind where you step, cariño, those were seeds yesterday. I'm Ines, and this is my garden.",
    backstory="Ines was a gardener for the city of Seville, keeping the orange trees in the cathedral courtyard, the oldest in the city. She was watering them at dawn when the light came, and she woke on bare rock in the sky with her apron pocket full of seeds from the oldest tree. She planted one to keep her hands busy, and by the next morning it was waist high. Now she tends a garden she grew on the Gilded Canopy's west side and works with the Bloomwardens, though part of her fears the Canopy's surge has something to do with her.",
    before="She grew up in Triana, across the river, in a house with a courtyard full of pots that she took over from her grandmother at twelve. She studied horticulture and went straight to work for the city.\n\nFor five years she knew every orange tree in the cathedral courtyard by its bark. She let the tourists take photos with her as long as they didn't pick the fruit.",
    adjustment="Within a week she had a garden on the bare rock, and the keepers had come to see who'd made it bloom.\n\nThe Bloomwardens think she's part of the sky healing. The Pruners think she's making the surge worse, and she isn't sure they're wrong.",
    now="She tends the injured trees and the injured people of the Gilded Canopy the same way, and she's good at both.\n\nShe talks to plants out loud and touches the bark of every tree she passes.",
    forward='She wants to see her family again, and to stand in the cathedral courtyard in spring.\n\nBefore that, she wants to grow one thing from home without it turning wild.',
    look='Spanish woman, 27, slim and graceful, long wavy dark-brown hair with a white orange blossom behind one ear, light olive skin, warm brown eyes. Green and bark-brown druid robes with leaves stitched along the hem, a living wooden staff with white blossoms, and pruning shears in a pouch on her belt.',
),
'lukas_starcaller': dict(
    greeting="If you hear rock moving above you, move first and ask me later. I'm Lukas, and I watch these ledges at night.",
    backstory="Lukas was a night-shift ski patroller above Innsbruck for nine years, grooming the runs and fetching people off the mountain in the dark. He and his partner Toni were checking a slope at two in the morning when the light came, and he woke on a crystal ledge in the Shardcut with his avalanche beacon still searching for Toni's signal. It's never found it. Now he watches over the night crews on the cutting ledges, where rockfalls and the things in the quarries come in the dark, and the moon stands between him and whatever's coming.",
    before='He grew up in Hall, outside Innsbruck, and was on skis before he could walk properly. He trained in mountain rescue and took the night shift because he liked the quiet.\n\nHe worked eight years beside Toni, who talked enough for both of them. He met Marlene, a ski instructor, when she skied into his snowcat on her first day.',
    adjustment="The Splitstone crews found him walking the ledges with his beacon in his hand.\n\nThe moon answers him up here, the way it lit the snow on a thousand night shifts. He finds that fitting, and doesn't think about it more than that.",
    now="He keeps a hut on the North Shardcut's cutting ledges with a lamp in the window he never puts out. The crews call him the Moon.\n\nHe looks at the slope above you before he looks at you.",
    forward="He wants to find Toni, and to see Marlene again and finally ask her to marry him.\n\nMost nights he'd settle for a quiet shift under a full moon.",
    look='Austrian man, 33, tall and athletic, short light-brown hair, clean-shaven, blue eyes, a weathered handsome face. Moon-silver plate with crescent moons on the pauldrons, a round silver shield, a short spear, and a red ski-patrol armband on his arm.',
),
'rafael_tinker': dict(
    greeting="Bah, hello there, don't mind me, I'm just looking at how your armour fastens. My name's Rafael Mendes.",
    backstory="Rafael fixed phones in a stall by the bus station in Porto Alegre and built racing drones in his mother's garage at night, good enough to win a regional cup with one made of scrap. He was flying at dusk over an empty football pitch when the light came, and when he pulled off his goggles he was standing on a marble terrace in the Lenswold. The artificers of Lowstair found him two days later inside a broken construct, trying to work out what made it move. Now he mends the college's old constructs, and he's taken three of them apart without asking.",
    before="He grew up with his mother, his grandmother and his sister, and spent his childhood taking apart the radio. He left university because his family needed the money, and he's regretted it ever since.\n\nHis grandmother raised him while his mother worked, and left feijoada on the stove for him when he came home late from racing.",
    adjustment="The scholars find him exhausting and brilliant in equal measure.\n\nEvery drone he ever built crashed, and he rebuilt every one of them. He's patient with the Aetherians' machines in a way he's never managed with people.",
    now="He lives in the attic over the artificers' hall in Lowstair, which he's filled with the parts of three constructs. He studies the ones that have started waking and wandering on their own.\n\nHe always has a screwdriver behind his ear.",
    forward="He wants to see his mother, his grandmother and his sister Bia again.\n\nHe wants to fix something the Aetherians themselves think can't be fixed, and to have his own workshop with his name over the door.",
    look='Brazilian man, 29, lean and quick, black curly hair, a short beard, warm brown skin, a big grin. Brass-trimmed tinker leathers covered in tools, a mechanical gauntlet on one arm, and racing goggles pushed up on his forehead.',
),
'samir_stormbringer': dict(
    greeting="Good to meet you. I'm Samir, and I help the signallers talk the skiffs in through the storm.",
    backstory="Samir spent twelve years as an air-traffic controller in the tower at Amman's main airport, keeping planes apart in the sky. He was talking a flight down onto the runway when the light came, and the frequency went silent mid-sentence. He woke on a storm-swept atoll in the sky with his headset on and the wind in his ears like static. Now he works with the lampkeepers and signallers of Farbeacon on the Coffer Ring, talking the supply skiffs in through the storms, and the wind does what he tells it.",
    before="He grew up in Jabal Amman, the son of a schoolteacher and a taxi driver, and spent his childhood on the roof watching the planes come in.\n\nHe met his wife Dana, a pharmacist, in a pharmacy queue. Their two boys are football mad, and he coached the younger one's team on Fridays, badly.",
    adjustment="He doesn't know what happened to his family, or to that flight, and he still hears its callsign in his sleep.\n\nThe sky up here feels oddly like just another sector to manage, and he finds that comforting.",
    now="Without him, the keepers of Farbeacon say, they'd lose a skiff a month. He hasn't lost one yet.\n\nHe counts the skiffs in and out, and he checks the wind every morning.",
    forward='He wants to see Dana and the boys again.\n\nHe wants to know whether that flight landed, and to hear the end of the transmission.',
    look='Jordanian man, 34, neat and calm, dark wavy hair, a close black beard, olive-brown skin. Pale blue and white stormbringer robes with the wind tugging at them, and an aviation headset round his neck.',
),
}
