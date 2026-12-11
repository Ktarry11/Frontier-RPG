"""plaguelands_south story pass (22 Nov 2026), to docs/quest_writing_standard.md. Where the giver's speech sat in the accept
line and the journal showed a summary or narration, the speech is now the description and the accept line a new short
beat; the rest were written fresh. Turn-ins untouched."""

STORY = {
    'pls_the_line_holds': (
        "So you're the one who walked through my gate without being asked twice, which I like. I'm High Executor Marla Venn, and this wall is mine.\n\nThe Dark Lady gave me the Bulwark when there was nothing here but a ditch and a rumour. Everything east of it wants to come west, and none of it has. The Wandering Skeletons walk the King's Road at night as if they still had somewhere to be, and the Plague-Ridden Wolves run the grass on either side of them.\n\nGo out the east gate and thin them. Stay this side of the crossroads. I don't send people past it until I know they'll come back.",
        "Stay this side of the crossroads, and come back when the road's quiet.",
    ),
    'pls_andorhals_gate': (
        "Andorhal was a city when I was alive. I bought bread there. Now it's the Scourge's, right in the middle of the south, and its dead march out to the crossroads every night and come looking for my wall.\n\nThe Andorhal Skeletons hold what's left of its gate, and the Andorhal Skeletal Archers stand on the broken walls and shoot anything that comes close. My patrols can't see past them.\n\nTake the road south from the crossroads toward the lake. You'll know Andorhal by the smoke. Come at the archers from the side, because they're watching the road.",
        'Come at the archers from the side. They only ever watch the road.',
    ),
    'pls_the_necromancers': (
        "The skeletons don't get up on their own. Somebody stands in the ruins and keeps them on their feet, and that somebody is the Andorhal Necromancers.\n\nEach of them carries a focus, a bone rod wound with black wire, and the rod does most of the work. The Royal Apothecary Society would very much like to know how. I would very much like them to stop.\n\nThey keep to the middle of Andorhal, among the burned houses. Kill them and bring me the rods. Don't hold one any longer than you have to. You'll see why.",
        "Don't hold one of those rods longer than you must.",
    ),
    'pls_the_magistrate': (
        "I served in Lordaeron's army before I died. The man who signed my commission was Andorhal's magistrate, and he's still there. He died with his city and got up again, and he sits in what's left of the town hall giving orders as if he'd never stopped.\n\nMagistrate Andor, they call him now. The Andorhal Abominations stand guard over him.\n\nHe isn't always in the hall, so kill the abominations while you wait. He's stronger than he looks, so bring friends. And I'd rather it was you than me, which is the closest I'll come to admitting anything today.",
        "Bring friends, because he's stronger than he looks.",
    ),
    'pls_a_dispatch_for_sorrow_hill': (
        "The High Executor's written to the Order of the Pale Flame, and she's asked me to find somebody to carry it, because she won't walk across the street herself. Those banners over there are theirs. They kept a fort on Sorrow Hill until the hill got too dead even for them, and now they're inside our wall.\n\nThey wear what used to be Scarlet armour, and some of them used to burn our kind. They also kill the mindless dead and leave my patrols alone, and my patrols need every friend they can get.\n\nTake it to their Flamekeeper, Rory Callahan. He stands at the keep's door on the south side of the Bulwark. Don't let him keep you talking.",
        "Hand it over and come straight back. He'll try to keep you talking.",
    ),
    'pls_felstone_field': (
        "Apothecary Dorian Vesk. Don't touch anything on the bench.\n\nThe Scourge brews its plague in cauldrons out in the fields, and I want to know what's in them. The nearest is on the Felstone farm, north of the King's Road. The Felstone Cultists tend it, and the Felstone Ghouls who used to work that field stand round it like they're still waiting for the harvest.\n\nTurn north at the crossroads and go past the dead orchard. The cauldron's in the middle of the field. Clear the ghouls and the cultists, and leave the cauldron alone. I want it whole.",
        'Leave the cauldron standing. I want it whole.',
    ),
    'pls_a_sample_from_felstone': (
        "A sample out of the cauldron itself is no good to me. The cultists add whatever's lying around. The clean stuff, the batch they started from, is in a flask on the belt of the thing that keeps the cauldron.\n\nIt's a Felstone Cauldron Lord, one of the Scourge's stitched brutes. It's big and slow and it hits like a falling barn.\n\nIt stands at the Felstone cauldron, north-east of here in Felstone Field. Put it down and bring me the flask. Keep it upright and keep it out of the sun.",
        'Keep the flask upright and out of the sun.',
    ),
    'pls_dalsons_tears': (
        "The Dalson farm has its own cauldron, and I want to set its brew beside the Felstone one. If they're the same, the Scourge has a recipe. If they're not, it's experimenting, and that's worse.\n\nThe Cauldron Necrolytes who stir it carry flasks of the brew. Dalson's Ghouls work the yard round them.\n\nIt's north and a little east of Felstone, the farm with the big red barn. Leave the barn alone. I mean that. People go in there and don't come out, and I've only got one of you.",
        'Stay out of the barn, whatever you hear inside it.',
    ),
    'pls_the_writhing_haunt': (
        "The last cauldron in the south is at the Writhing Haunt, east of Dalson's. The Haunt Cult Tenders keep it stirred, and the banshees keep everyone else away. I sent an apothecary there last month. He came back without his voice.\n\nI want a sample, and I want the tenders thinned so the next one of us who goes comes back talking.\n\nGo east along the north road until the ground goes soft and the trees die. The tenders carry flasks. The banshees will come when you start fighting, so pick your ground and don't stand in the open.",
        "Pick your ground before the banshees come, and don't stand in the open.",
    ),
    'pls_what_the_plague_is_made_of': (
        "Dorian's packed your samples into a case, and he's asked me to send it on, because he won't leave his bench while the Haunt's sample is still moving. He studied under Apothecary Merrow Vane. She's at Sun Rock Retreat in Stonetalon now, watching the dead get up on the Mulgore side of the mountain with nobody calling them.\n\nHe thinks it's the same sickness as the cauldrons. I've stitched up enough of what comes out of those fields to think he's right, and I'd like us both to be wrong.\n\nTake the zeppelin from Tirisfal to Orgrimmar and a wind rider to Sun Rock. Merrow will be the only Forsaken there. Keep the case upright, and don't let the tauren open it, however politely they ask.",
        "Keep the case upright, and don't let anyone open it, however politely they ask.",
    ),
    'pls_cult_couriers': (
        "Keep your voice down. I'm Rook, and I watch the Cult of the Damned for the Undercity.\n\nThe Cult writes letters. The Haunt Cult Tenders out at the Writhing Haunt carry them off to somebody, folded small enough to hide in a boot, and I'd very much like to know who's reading them.\n\nOnly some of the tenders carry one. Bring me what you find, and don't try to read them. The cipher's a nasty one, and the last person who puzzled over it too long started dreaming in it.",
        "Don't try to read them. The cipher's a nasty one.",
    ),
    'pls_a_report_for_the_undercity': (
        "The letters name somebody in the Undercity. Somebody who's been passing the Cult our patrol routes, the Bulwark's included.\n\nI won't trust the bats with this, and I won't trust a courier I haven't met. I've met you.\n\nGo out the west gate, back through Tirisfal and down into the Undercity. Deathstalker Rhyne is in the Royal Quarter. Put it in his hand and nobody else's, and don't stop for a drink on the way. Whoever that name belongs to drinks in the same places you would.",
        "Into Rhyne's hand, and nobody else's.",
    ),
    'pls_the_mother_of_the_haunt': (
        "The banshees at the Writhing Haunt answer to something. I call her the Mother of the Haunt. She's old enough to remember the farm before the plague, and she keeps the Haunt Banshees, and the banshees keep the Cult's tenders safe.\n\nWhile she's there, nobody gets near that cauldron without losing their voice. I want her silenced.\n\nShe drifts through the Haunt and she isn't always there. Thin the banshees while you wait for her. When she wails, back off and let it pass. You'll know it when you hear it.",
        'When she wails, back off and let it pass.',
    ),
    'pls_farmer_felstone': (
        "I'm Captain Vance, and I run the patrols between here and Andorhal, for what that's worth these days.\n\nThe man who owned Felstone Field still walks it. He was stubborn alive, they tell me, and he's worse dead. My patrols cut across his field to save an hour, and he's had three of them with a rusted scythe.\n\nThey call him Farmer Felstone. Put him in the ground he wouldn't leave, and his Felstone Ghouls with him. Felstone Field's north of the crossroads. Look for the one with the scythe, and bring somebody, because he's tougher than his hands.",
        'Look for the one with the scythe. Bring somebody with you.',
    ),
    'pls_the_ghost_in_the_barn': (
        "Nobody goes into the Dalson barn. I lost a patrol in there. The one who came out said it was the father, Joseph Dalson, still looking for his family. He said it wasn't angry, it was looking, and it killed them anyway.\n\nThe Dalson Ghost keeps the barn and Dalson's Skeletons keep the yard. I want it ended, and I'd like it ended gently, if there's a gentle way.\n\nIt's the red barn on the Dalson farm, north-east of here at Dalson's Tears. The skeletons walk the yard. The ghost won't come out, so you'll have to go in.",
        "It won't come out, so you'll have to go in. Gently, if you can.",
    ),
    'pls_snapjaw_shell': (
        "I'm Surgeon Grey. Mind the bucket.\n\nWhen the fields take a leg off one of the Deathguard, I put it back, and I brace the break with turtle shell. It's hard as iron and it doesn't rot, which is more than I can say for anything else out here. The best shell in the Plaguelands is on the Darrowmere Snapjaws at the lake.\n\nThey sun themselves on the shore of Darrowmere Lake, a long walk east of the Bulwark. Go for the legs, because you won't cut through the shell, and that's exactly why I want it. Bring me plates, and the bigger the better.",
        "Go for the legs. You won't cut the shell, and that's why I want it.",
    ),
    'pls_old_darrowjaw': (
        "The oldest snapjaw in Darrowmere Lake has a name. Old Darrowjaw's been in that water since before the plague, and his shell would brace a wall, never mind a leg. I've wanted it for years.\n\nHe's a big turtle and a very bad-tempered one, and the Darrowmere Snapjaws keep close to him.\n\nHe keeps to the deep end and comes up when he likes. Thin the young ones while you wait. When he pulls you under, fight your way back to the shore and don't panic. Panicking is how I get most of my patients.",
        "If he pulls you under, fight back to the shore and don't panic.",
    ),
    'pls_what_we_kill': (
        "I'm Rory Callahan. Before you wear our flame, you need to know the one rule, so here it is. We kill the mindless dead and the fanatics who burn people, and nobody else.\n\nI wore the red for a year. When the world ended the Crusade were the only ones killing what was killing us, and I joined them. Then I saw who else they were burning, people like me, for the crime of being born on Earth. I scraped the red off and walked out, and some good people walked out with me.\n\nThe Scarlet Outriders and the Scarlet Field Chaplains patrol Andorhal now, south-east of the Bulwark. That's who we kill. Don't touch the Forsaken. They're rude, and they're not mindless.",
        'The red ones only. Leave the Forsaken be.',
    ),
    'pls_red_on_the_road': (
        "The Crusade doesn't send chaplains this far south unless it's planning something. The Scarlet Field Chaplains in Andorhal carry their orders from Hearthglen, and I want to read them.\n\nBring me a set with the seal unbroken. I want to know whose seal is on them before I see what it says. I know most of the hands in Hearthglen. I used to take orders from them.\n\nThe chaplains work the north side of Andorhal and keep their orders in a satchel. Don't open it.",
        'Keep the seals unbroken. I want to see whose they are.',
    ),
    'pls_hearthglens_road': (
        "These orders say the Crusade's moving more patrols down the road from Hearthglen. We keep a town on that road. The Pale Watch, under Watch Captain Lena Fischer. It's close enough to Hearthglen that they can see each other's fires.\n\nI want this in Lena's hands before Hale's patrols are on her doorstep.\n\nGo out the east gate and north up the King's Road, through the gate at the top of the fields, and keep on toward Hearthglen. The Pale Watch's gate is off the road where it starts to climb. Lena will be the one shouting.",
        "Follow the King's Road north. Lena will be the one shouting.",
    ),
    'pls_the_groundskeeper': (
        "Across Darrowmere Lake there's an island, Caer Darrow, and Scholomance lies under it. The Cult teaches necromancy there to anyone who asks, and plenty ask.\n\nI want eyes on that island. Right now the Groundskeeper keeps it, a dead man with a spade, and the Caer Darrow Ghouls dig wherever he points.\n\nCaer Darrow's in the east of the lake. Cross the causeway. He walks the grounds and the ghouls dig for him, and he's strong, so take friends. When he's gone, the Order can sit on Scholomance's doorstep and watch who goes in.",
        "Take friends across the causeway, because he's strong.",
    ),
    'pls_steel_for_sorrow_hill': (
        "I'm Kofi Mensah. I train the recruits, the ones who walked out of the Crusade and the ones who came through with nothing, and the recruits keep breaking their swords.\n\nThe Andorhal Skeletons carry the old Lordaeron infantry's blades. Rory says the steel under the rust is better than anything we can buy, and Rory knows steel. I'd rather my people swung a dead man's good sword than a live man's bad one.\n\nThe skeletons are all over Andorhal and most still carry a blade. Don't clean them. Bring them back rusted and Rory will make them good again.",
        'Bring them rusted. Rory will make them good again.',
    ),
    'pls_archers_on_the_wall': (
        "I take the recruits into Andorhal to learn. It's the best classroom in the Plaguelands, and the worst. The Andorhal Skeletal Archers on the broken walls keep putting arrows into my students, and half of those students came through in the Integration and had never seen a bow before last spring.\n\nClear the walls before the next lesson. Close the distance fast, because they won't. When you're done, I'll bring the recruits and they can learn from somebody who isn't shooting at them.",
        "Close the distance fast. They won't come to you.",
    ),
    'pls_the_abominations': (
        "The Andorhal Abominations are the Scourge's stitched brutes, sewn together from whatever was lying around. My recruits see one and forget everything I've taught them.\n\nI want them dead, and I want their stitching. The thread that holds them together is tougher than wire, and our armourers can use it to bind plate.\n\nThey lumber round the middle of Andorhal. They're slow and they hit like a cart. Cut the thread out afterward, and wash your hands before you eat. Lakshmi will check.",
        'Cut the thread out afterwards, and wash your hands before you eat.',
    ),
    'pls_shades_of_caer_darrow': (
        "When Rory sent scouts toward Caer Darrow, the Caer Darrow Shades came off the island and over the water after them. I lost a recruit that night, a girl called Teodora. She was nineteen.\n\nI'd like them destroyed. I won't pretend it's for the Order.\n\nThe shades drift on the island in the east of the lake and on the water round it. They're cold to the touch, so wrap up warm, and don't let them get behind you.",
        "Wrap up warm, and don't let them get behind you.",
    ),
    'pls_uthers_rest': (
        "I'm Odile Marchand. I keep the Order's chapel, and before that I kept Uther's Tomb.\n\nWe built our fort on Sorrow Hill because of the tomb. The Lightbringer is buried there. When the hill got too dead to hold, we came here, but the tomb didn't come with us, and somebody has to remember it.\n\nGo and stand at it before you do anything else for the Order. Take the road south from the crossroads, past the graves on the hill. The tomb's at the foot of the hill, with the statue. It's still the quietest place in the Plaguelands, and I think it's the only one.",
        "Stand there a while. There's no hurry at the tomb.",
    ),
    'pls_laid_to_rest': (
        "The Dalsons' farmhands never got a burial. They got up instead, and now Dalson's Ghouls and Dalson's Skeletons work that farm for the Scourge.\n\nI'd like them put down. And I'd like you to say a word for each of them, if you can manage it. It doesn't have to be a prayer. It doesn't have to be in any language they'd know.\n\nThe Dalson farm's north of the road, with the red barn. The ghouls work the yard and the skeletons walk the fields. Say whatever you like over them. It's the saying that matters.",
        "Say whatever you like over them. It's the saying that matters.",
    ),
    'pls_the_haunts_banshees': (
        "On still nights on Sorrow Hill I could hear the Writhing Haunt. I can't hear it from here, behind the wall, and I'm ashamed of how glad I am.\n\nThe Haunt Banshees wail over that farm, and the Writhing Crypt Fiends dig under it. The sound gets into the stones, and into the people who live near them.\n\nIt's east of Dalson's, where the trees die. The banshees drift and the fiends come up out of the ground. Cover your ears if it helps. I want it quiet.",
        'Cover your ears if it helps. I want it quiet.',
    ),
    'pls_darrowmeres_drowned': (
        "I used to walk down to Darrowmere Lake in the evenings, and the Drowned Lakewalkers walked up out of it to meet me. They're the people of Caer Darrow, I think. They went into the water when the plague crossed the lake and they never came out.\n\nI'd like them laid to rest, and I'd like the shore safe for the Order's scouts.\n\nGo south and east, past the tomb to the lake. They come out of the shallows. Stay on the shore if you can, because they're stronger in the water.",
        "Stay on the shore if you can. They're stronger in the water.",
    ),
    'pls_bear_stew': (
        "I'm Lakshmi, and I cook for the Order, and the Order's eaten the last of the meat.\n\nThe Diseased Black Bears out there are sick, but not all the way through. I've found that a cut from the back of the leg comes out clean, if you're careful and you're quick. It's not the worst thing I've cooked here. It's not even the worst thing I've cooked this week.\n\nThe bears keep to the trees along the King's Road, east of the gate. Cut from the back of the leg, where it's still red. If it's grey, leave it.",
        "Cut from the back of the leg. If it's grey, leave it.",
    ),
    'pls_letters_home': (
        "Nobody knows where anybody ended up after the Integration. We write letters anyway. Half of them are addressed to a name and a guess.\n\nI keep the Order's bundle. There's a geologist at Sun Rock Retreat in Stonetalon, Dr. Hannah Lindqvist, who keeps a list of every name she's heard from Kalimdor's camps. If anyone's going to match a letter to a person, it's her.\n\nGo back through Tirisfal, take the zeppelin to Orgrimmar and a wind rider to Sun Rock. Hannah's the one with the maps of the volcano. Please don't lose any of them. Some of them took people a month to write.",
        "Please don't lose any of them. Some took a month to write.",
    ),
    'pls_clear_skies': (
        "I'm Anders, and these are the Order's hawks. They carry our letters now that we've given up flying people.\n\nThe Plaguewing Vultures have started going after them in the air. I've lost two birds this week, and one of them was carrying a letter I'd rather the Crusade didn't read.\n\nThe vultures circle over everything dead, which out here is most of the map. They're thickest east of here, out toward Darrowmere Lake. Shoot them down if you can. Don't let them settle anywhere near the wall.",
        "Don't let them settle anywhere near the wall.",
    ),
    'pls_jesses_for_the_hawks': (
        "I tie the hawks with jesses, leather straps on their legs, and the plague rots leather in a week. Sinew doesn't rot the way leather does.\n\nThe Plague-Ridden Wolves in the fields carry good sinew under the rot, if you cut carefully. Not every wolf will have any worth taking.\n\nThey run the grass either side of the King's Road. Cut from the back legs, where the plague's slowest. Bring me enough to rig every bird I have.",
        "Cut from the back legs, where the plague's slowest.",
    ),
    'pls_eyes_on_andorhal': (
        "I'm Agata Wrobel. I'm back on my feet after a week in a cell under the Scarlet Monastery, and I want to work. Rory says not alone yet, so you can be my eyes.\n\nRory wants to know where the Crusade's patrols cross the Scourge's in Andorhal. I want you to walk into the middle of the city, by the old town hall, and look round. Count the red and count the dead. Then get out.\n\nAndorhal's south of the crossroads. Don't stop to fight anything you don't have to. The point is to come back.",
        "Don't stop to fight anything you don't have to, and come back.",
    ),
    'pls_the_survey_map': (
        "The Crusade's Scarlet Outriders carry a surveyor's map of Andorhal. One of the guards at the Monastery bragged about it while I was in the cell, so I know it's real. Every Scourge strong point is on it, and every Forsaken one too.\n\nIf the Crusade knows where everyone is, so should we.\n\nThe outriders patrol Andorhal, south-east of the Bulwark. One of them carries it rolled in a leather tube. Bring it back dry, and don't let them burn it. They burn things when they're losing.",
        "Bring it back dry. They burn things when they're losing.",
    ),
    'pls_the_fallen_of_andorhal': (
        "Ser Aldren Holt. I held Andorhal for the King, and then I held it for the Crusade, and I walked out of both.\n\nWhen the plague came, my company held the city. My men are the Andorhal Skeletons now. Some of them still wear the company's iron rings.\n\nI'd like the rings back. I can't bury the men, so I'll bury those by Uther's Tomb. Not all of them will still have one. Bring me what you find, and forgive me for asking. I don't ask lightly.",
        'Not all of them will have a ring. Bring what you find.',
    ),
    'pls_the_necrolytes': (
        "I buried my company's rings by the tomb, and then I asked who raised my men in the first place. The answer's the Cauldron Necrolytes at the Dalson farm. They learned their trade in Andorhal, on my people.\n\nI want them dead. I won't dress it up, because it's personal.\n\nThey stir the cauldron in the Dalson yard, north of the road. They'll raise anything that falls near them, so draw them away from the ghouls before you start.",
        'Draw them away from the ghouls before you start.',
    ),
    'pls_under_the_haunt': (
        "I've been watching the Writhing Haunt for the Order. There's a hole behind it the crypt fiends keep crawling in and out of. I went down far enough to know it doesn't stop.\n\nIt's a web of tunnels, and they all lead back to the middle. The Writhing Burrowers come up out of the floor and the Brood Guardians stand over the passages like they're guarding a nursery, which I think they are.\n\nThe cave mouth is behind the Haunt, east of the road. Thin them out so we can see what's at the bottom, and keep your back to a wall.",
        'Keep your back to a wall down there.',
    ),
    'pls_the_broodlord': (
        "In the middle of the Writhing Deep, where every tunnel meets, Broodlord Szarak sits on the brood. Off the north rim there's a pocket of web I won't go near, and something lives in it the fiends call The Silken Bride.\n\nI want them both dead before the brood hatches. If that nest opens, the Haunt will be the least of anyone's problems.\n\nThe broodlord's in the chamber in the middle. The bride's up in the north-east, at the end of a tunnel off the outer ring. Bring something for poison, because she bites and it doesn't wear off.",
        "Bring something for poison. The bride's bite doesn't wear off.",
    ),
    'pls_samples_for_the_bulwark': (
        "I've read every report the Bulwark's sent back to the Undercity, and I don't believe half of them. Dorian Vesk says the plague in the western fields has changed. Dorian has said a great many things.\n\nSo I've packed him a case of clean reagents, enough for every test he'll need, and if he's right, he can prove it.\n\nGo up through the Ruins and east across Tirisfal to the wall at the end of the road. That's the Bulwark. He keeps the vats by the east gate. Don't open the case. I've counted every vial, and I'll know.",
        "Don't open the case. I've counted every vial.",
    ),
    'pls_hands_for_sorrow_hill': (
        "You look like you can swing something heavy, which is what I need. I've a notice to send on, and I've been crying it twice a day for a month.\n\nThe Order of the Pale Flame wants fighters. They're camped inside the Bulwark now, at the end of the road east, and they don't care where anyone was born. I don't know much about them, and the Deathguard say less, but they pay and they feed you.\n\nTake this to their drillmaster, Kofi Mensah. Go east through Tirisfal to the wall. Their banners are on the south side of the street, and Kofi will be in the yard shouting at somebody.",
        "Kofi will be in the yard shouting at somebody. You'll find him.",
    ),
    'pls_a_chaplains_letter': (
        "I still pray in Tarren Mill, most days to an empty chapel. I've heard there's another chaplain who still prays, a woman called Odile Marchand who kept Uther's Tomb for the Order of the Pale Flame.\n\nI've written her a letter. I've never met her, and I think that's the best reason to write.\n\nThe road north is shut, so go round through Tirisfal and east to the Bulwark. The Order keeps a chapel inside the wall, on the south side. I'd take it myself, but somebody's got to keep this door open.",
        'Go round through Tirisfal. The road north is shut.',
    ),
    'pls_the_school_under_the_island': (
        "You've seen the island in Darrowmere, the one with the dead trees and the lit windows. That's Caer Darrow. I knew the Barovs when they owned it. They sold it to the Cult of the Damned for a promise, and now it's a school. The Scourge teach necromancy there the way the Kirin Tor teach fire.\n\nThe headmaster is Darkmaster Gandling. Every necromancer who's put a skeleton back on its feet in Andorhal learned it in his halls. I held that town against his students for a year, and he kept making more.\n\nHe keeps his study at the bottom of the school, below everything else. You won't get there alone, so don't try. Head north-east out of the Bulwark and down to the lake, take your whole company, and come back and tell me the school's closed.",
        "Take your whole company. You won't get there alone.",
    ),
    'pls_the_barovs': (
        "I'm Aldren Holt, knight of the Pale Flame, for whatever that's worth to you. I want to tell you about a family.\n\nThe Barovs owned Caer Darrow, and when the plague came they sold it to the Cult for eternal life. They got it. Lord Alexei Barov and Lady Illucia Barov still walk their own vault under the school on Caer Darrow, north-east of here, dead and proud of it, and they still think the island's theirs.\n\nI've read their family's letters. They sold their tenants along with the land, and the tenants are in the ossuary now. Put the Barovs in the ground with them. They're always together, so plan for both.",
        "They're always together, so plan for both.",
    ),
    'pls_the_cults_classroom': (
        "It's Rook again. The Cult's letters I've been breaking all season come from one place, and it's a classroom.\n\nInstructor Malicia teaches the Scholomance Necromancers how to raise the dead and how to write in cipher, and she's better at the second than the first. Every courier you killed in the south carried her lessons.\n\nGo down into the lower halls and end the lesson. Kill her students on the way. I'd like the Cult to find its next letter much harder to write, and I'd like to read it anyway.",
        "Kill her students on the way down. They're the next lesson.",
    ),
    'pls_frostwhispers_laboratory': (
        "I'm Surgeon Grey. I put the Deathguard back together, and I can tell you whose work it's been when a dead thing won't stay dead.\n\nRas Frostwhisper keeps a laboratory in the upper halls of the school. He was a wizard once, and now he's a lich, and he's teaching the Cult how to keep a corpse cold and fresh and walking. I've pulled his ice out of three abominations this month.\n\nGo into his laboratory in Scholomance, a long way east of here, and break him. Liches don't like to stay broken, so make a thorough job of it, and then break his bench too.",
        'Make a thorough job of him, and then break his bench too.',
    ),
}
