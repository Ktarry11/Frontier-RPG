# -*- coding: utf-8 -*-
"""The Caelora route's twelve recruits (project doc claude/recruit_caelora_route.md, 18 Dec 2026).

Kyle: twelve, "all European- healthy spread", ten men and two women, on the Caelora levelling route, the thinnest specs,
two gay men and one bisexual ("Make him gay please", of Stoyan), seven sad endings, and "I'll trust your profiles".
Two to a route zone, at its levels. ASCII names so the group-line guard reads them (Urska, Hudak, Kalnins, Zukauskas).

The recruit-overhaul voice: whole sentences said out loud, contractions, no clipped fragments, no dashes. Every one of
them carries what the Integration cost them.
"""

TRAITS = {
    "sjoerd_hunter": "Quiet, literal and dry, a man who says one true sentence where others say five. He checks the "
                     "ground before he trusts it and the sky before he trusts the ground, and he's kinder than he "
                     "sounds.",
    "doina_starcaller": "Warm, wry and practical, the first to pour a glass and the last to admit she's tired. She "
                        "prunes by the moon the way her grandfather did, and she talks to her mother out loud when "
                        "she thinks nobody's listening.",
    "urska_chronomancer": "Sharp, dry and exact, a guide who's told the same joke forty thousand times and still times it "
                          "perfectly. She counts heads in every room, and the care under the sarcasm runs very deep.",
    "tibor_reaper": "Grave, courteous and patient, a miner of the old school who leaves bread for the mine spirit and won't "
                    "let anybody whistle underground. His humour is so dry you could miss it.",
    "karmenu_runemaster": "Big, warm and loud, a Gozo fisherman who tells every fish story twice, once bigger and once "
                          "true. He crosses himself before he does anything brave, and he can't walk past a fallen "
                          "stone without setting it somewhere better.",
    "stoyan_warlock": "Level, dry and unhurried, a lineman who treats every wire as live and every handsome man as worth "
                      "a smile. He's been hit by lightning once and doesn't intend to let it happen twice, and his "
                      "warmth runs deeper than his jokes.",
    "reto_priest": "Calm, warm and methodical, a mountain rescuer who checks everyone's buckles without asking and never "
                   "raises his voice. He's afraid every time and says so, and his jokes arrive once everyone's safe.",
    "edgars_cultist": "Big, gentle and deadpan, a hockey defenceman who stands in front of whoever looks most frightened "
                      "and apologises after every hit. He talks slowly and grins late, and he keeps the promises he "
                      "makes.",
    "arben_rogue": "Easy, low-voiced and hospitable, a cafe owner who has all afternoon and pours before he asks. He "
                   "moves where nobody's looking, keeps his word as if his life depends on it, and shakes his head when "
                   "he means yes.",
    "markus_warlock": "Loud, warm and cheerful, a quarry blaster who's a little deaf and laughs about it. He shouts "
                      "every warning three times, counts everybody before the all clear, and is never once careless "
                      "with a charge.",
    "mantas_witchhunter": "Gruff, dry and economical, a shipyard welder who's hard on apprentices because he loves them. "
                          "He reads a weld like a signature, says ten words where others say fifty, and is gentler "
                          "underneath than he'd ever admit.",
    "andreas_venomancer": "Warm, quick and fussy, a pharmacist with a dose in every sentence and a joke after it. He "
                          "flirts with anybody out of habit, labels everything, and won't let anyone leave without what "
                          "they need.",
}

BATCH = {
    # =================================================================================================================
    # SJOERD HOEKSTRA (Hunter, Survival, 25). The Leaning Acre, propping Widow Sorrel Ambry's orchard.
    # =================================================================================================================
    "sjoerd_hunter": {
        "greeting": "Stay on the high side of the rows, please. The low side moves when you're not looking, and I've "
                    "only got so many props.",
        "backstory": "Sjoerd Hoekstra milked a hundred and twenty black and white cows on a farm near Grou, in "
                     "Friesland, four metres under the sea, for thirty years. He was at the cattle market in "
                     "Leeuwarden with two heifers the morning the light came, and his wife Anke was home doing the five "
                     "o'clock milking. He came through into the Gatefield's wheat with the trailer and the heifers and "
                     "nothing else. Now he props up Widow Sorrel Ambry's orchard on the Leaning Acre with posts and "
                     "rope the way his family held back the sea, and he looks at the low side of every island he "
                     "passes.",
        "before": "He grew up on the farm his father took over from his grandfather, in a long stelp where the house "
                  "and the barn sit under one roof. He met Anke at a skating club when they were both sixteen, and in "
                  "1997 he skated the Elfstedentocht, two hundred kilometres on the ice in a day, and proposed to her "
                  "that night with no feeling in his feet.\n\n"
                  "They took the farm over together in 1999. They never had children, and Anke used to say the cows "
                  "were the children, and the cows at least never asked for money.",
        "adjustment": "The first month he slept in the trailer with the heifers, because they were frightened and so "
                      "was he. Edda Fernhill at the Gatefield gave him work in her tulip rows and never once asked him "
                      "to talk about it, which he took as the kindest thing anyone had ever done for him.\n\n"
                      "He found the bow the way he finds most things, by needing it. The first Gnawer that came up the "
                      "slide at Edda's goats met a man who'd spent thirty years shooting foxes off a henhouse roof.",
        "now": "He moved down to the Leaning Acre when Widow Sorrel's orchard started to slide, because he couldn't "
               "watch an orchard go over the edge and do nothing. He's sunk forty props under the low side of her "
               "trees and checks every one each morning at half past four, out of habit.\n\n"
               "He carries a yellow cattle ear tag on a cord, the tag from Number One, the first calf he and Anke "
               "raised together.",
        "forward": "He wants to know if the farm came through, and Anke with it. Whole farms have come through onto "
                   "these islands, he's seen them, so he looks for a long roof on the low side of every island he "
                   "sees.\n\n"
                   "Failing that, he wants Sorrel's orchard to still be standing next spring, which is a smaller thing "
                   "to want, and he's decided it's enough to get up for.",
        "look": "Dutch man from Friesland, 47, tall and broad-shouldered, straw-blond hair silvering at the sides, a "
                "short fair beard with grey, ruddy weathered skin, pale blue eyes. Hunter mail in green and brown, a "
                "longbow and a sword, muddy green rubber farm boots, and a yellow cattle ear tag on a cord.",
    },
    # =================================================================================================================
    # DOINA RUSU (Starcaller, Moon Priest, healer, 27). The Millwater Isles, her eleven rows of vines on the mill slope.
    # =================================================================================================================
    "doina_starcaller": {
        "greeting": "Mind the young vines, please, they've only just decided they like the soil up here. I'm Doina, "
                    "and if you'd like a glass, I've got one, and if you wouldn't, I've got water, but it's worse.",
        "backstory": "Doina Rusu ran her family's little winery in the Codru hills of Moldova with her mother, Elena, "
                     "on vines her grandfather planted in 1961. Her mother also worked weekday mornings as a guide in "
                     "the old wine galleries at Cricova, a hundred kilometres of tunnels under the hill with streets "
                     "named after wines, and that morning Doina had dropped her at the gate for the early shift. "
                     "Doina was back in the rows pruning when the light came, and she came through onto the Millwater "
                     "Isles with eleven rows of her own vines. She prunes by the moon the way her grandfather did, "
                     "and up here the moon answered.",
        "before": "Her grandfather Ion planted the vines the year he came back from his army service, and her father "
                  "made the wine in the cellar under the house until his heart gave out in 2015. Doina was working in "
                  "an office in Chisinau then, and she came home for the funeral and never went back.\n\n"
                  "She and her mother made eleven vintages together. They argued about every one of them, and Doina "
                  "would tell you they were right about half each.",
        "adjustment": "The first winter she slept in the mill loft and kept the vines alive with water she carried "
                      "up from the sluices in two buckets, because the Aetherian millers didn't know what vines were "
                      "and thought she was mad. The night of the first frost she sat out in the rows under a full "
                      "moon, the way her grandfather had taught her, and the light came down cold and silver and "
                      "settled on the leaves, and the frost never touched them.\n\n"
                      "The Starcallers of Aurelion have told her that's not how it works. She's told them that it works "
                      "that way now, and they can come up and argue with the moon.",
        "now": "She keeps her eleven rows on the mill slope and makes a rough red the millers have started to like a "
               "great deal more than they admit. She heals anyone who comes to the mills hurt, and she charges them "
               "in labour in the rows.\n\n"
               "She keeps a cork in her pocket, black at one end, from the last bottle of the 1987 vintage, which her "
               "mother opened the night Doina came home to stay.",
        "forward": "She wants to find her mother. Elena was a hundred metres under the hill at Cricova that morning, "
                   "and Doina tells herself that if anywhere came through whole, it was there.\n\n"
                   "Failing that, she wants to make one vintage up here that her mother would have argued with.",
        "look": "Moldovan woman, 38, a thick dark braid over one shoulder, olive skin, dark eyes, strong cheekbones. "
                "Starcaller plate in wine-red and moon-silver with crescent moons, a mace and a silver-bound tome, "
                "grape-stained fingers and a small curved vineyard knife at her belt.",
    },
    # =================================================================================================================
    # URSKA KRANJC (Chronomancer, Infinite, 28). Lanternhang, lighting lanterns with Tamsin Wick.
    # =================================================================================================================
    "urska_chronomancer": {
        "greeting": "Welcome to Lanternhang, please keep your hands inside the basket at all times. I'm Urska, and if "
                    "you're the sort who touches things, I'll know.",
        "backstory": "Urska Kranjc guided tourists through the cave at Postojna, in Slovenia, nine tours a day for eleven "
                     "years, and spent her weekends on the cave rescue team. Her twin brother Jaka drove her to work "
                     "that morning and waited in the car park. She was in the Concert Hall with sixty tourists when the "
                     "light went white, and they walked out of the cave into a basket hanging under a cloud. The "
                     "Hangfolk took to her at once, because she was the only topsider who wasn't frightened of their "
                     "dark. She helps Tamsin Wick light Lanternhang's three hundred and twelve lanterns, and she asks "
                     "every Earthborn she meets about a man with a climbing rope.",
        "before": "She grew up in her mother's guesthouse on the Karst, the twin who read every book about caves and "
                  "the twin who took the engine out of the lawnmower at nine. She guided her first tour at twenty-three "
                  "and forgot to switch the lights back on after the dark bit.\n\n"
                  "On weekends she went down with the rescue team, and once spent thirty-one hours getting a caver with a "
                  "broken leg out from four hundred metres down. She counts heads in every room she walks into, and "
                  "she has ever since.",
        "adjustment": "She counted her sixty tourists out of the cave into the basket, and then she sat on a rope coil "
                      "and shook until morning. Grandmother Aster brought her soup and sat with her and never said a "
                      "word, which Urska says was the best guiding she's ever seen.\n\n"
                      "The time came to her in the dark of the Spore Gallery, the first time she went down with the "
                      "Hangfolk's scouts. A Gnawer came at a boy, and she told it, very calmly, to stay on the path, "
                      "and the moment held still round it like a drop on a stalactite.",
        "now": "She lives on the Collar in Lanternhang and lights lanterns with Tamsin every evening, and she's the one "
               "the Hangfolk send for when somebody's lost below the mats. She still counts heads.\n\n"
               "She wears a small head torch with a cracked lens, a thirtieth birthday present from Jaka so she'd stop "
               "borrowing his.",
        "forward": "She wants to find her brother. He was in daylight when everybody underground came through, and she "
                   "doesn't know what that means, so she asks.\n\n"
                   "Failing that, she wants never to lose anybody in the dark again, which she knows is impossible, and "
                   "means anyway.",
        "look": "Slovenian woman, 34, short practical dark-blonde hair, fair freckled skin, grey-green eyes, a wry face. "
                "Chronomancer robes in slate grey and teal with golden clockwork rings, an hourglass staff, a small "
                "head torch strapped over the hood.",
    },
    # =================================================================================================================
    # TIBOR HUDAK (Reaper, Soul, 30). The mouth of the Warrens, propping tunnels by Scout Ferra Quill.
    # =================================================================================================================
    "tibor_reaper": {
        "greeting": "Zdar Boh, traveller, and please don't whistle here, it's bad luck near a tunnel. I'm Tibor, and I "
                    "keep these galleries standing.",
        "backstory": "Tibor Hudak spent thirty years restoring the medieval silver shafts under Banska Stiavnica, in "
                     "Slovakia, a mining town built inside an old volcano. That morning he was eighty metres down in "
                     "the Glanzenberg adit with Rudo, his partner of thirty years, and young Peter, the apprentice. He "
                     "climbed the ladder for a tape measure, and at the top the light went white, and the ladder went "
                     "down into nothing. He came through onto the Rootmat alone. Now he props the Hangfolk's tunnels at "
                     "the mouth of the Warrens, and he leaves a heel of bread on the first timber every morning for the "
                     "Permonik, the little spirit who keeps the roof up.",
        "before": "His father was a miner and his grandfather was a miner, and when the last mines closed he went to "
                  "work for the museum, timbering the old shafts again so tourists could walk where the old men dug. He "
                  "speaks of those old men as colleagues.\n\n"
                  "He met his wife Eva at the Salamander festival in 1994, in his father's uniform three sizes too big. "
                  "She laughed at him for an hour and then danced with him until three.",
        "adjustment": "The first month he sat at the edge of the Rootmat and listened to the island, because he didn't "
                      "know what else to do with his ears. Scout Ferra Quill found him there and asked him what he was "
                      "listening for, and he told her the rock was tired, and she took him to see the Warrens.\n\n"
                      "The cold came into his hands the first time he dug a scout out of a Gnawer collapse, and the "
                      "mace he picked up after has never once felt heavy.",
        "now": "He props the Warrens with whatever timber the Hangfolk can lower to him, set by set, the old way, and "
               "Ferra says the tunnels haven't stood so well since the wardens fell. He's polite to everyone and lets "
               "no one whistle.\n\n"
               "He carries a brass carbide lamp with a dented reflector. It was Rudo's, and Rudo lent it to him that "
               "morning because his own was out of carbide.",
        "forward": "He wants to find the Glanzenberg. The shaft came through somewhere inside this island, he's sure of "
                   "it, and Rudo and Peter with it.\n\n"
                   "Failing that, he wants to give Rudo his lamp back, which he knows means the same thing.",
        "look": "Slovak man, 51, lean and wiry-strong, iron-grey short hair, a short grey beard, deep lines round blue "
                "eyes. Reaper mail in dark iron with a ragged grey mantle, a great two-handed mace with a cold blue "
                "glow, a brass carbide miner's lamp at his belt.",
    },
    "karmenu_runemaster": {
        "greeting": "Mela, welcome to the Breakwater! Mind the wet stones, and if you're going to stand there, you can "
                    "hand me that big flat one.",
        "backstory": "Karmenu Borg fished out of Marsalforn on Gozo, the small island beside Malta, on a painted wooden "
                     "luzzu called the Marija, and in the afternoons he built rubble walls for the farmers with no "
                     "mortar, the old way. He was in the channel pulling the lampuki nets at first light the morning "
                     "the sea went white, and his wife Marija was on the rocks at her family's salt pans at Xwejni, "
                     "right at the edge of the water. His boat came through in pieces on top of the Stormbelt's old sea "
                     "wall, and he came through in the water beside it. Now he's rebuilding the Breakwater stone by "
                     "stone for Stormwarden Hale Brennick, and painting eyes on Rodhaven's skiffs so they'll find their "
                     "way home.",
        "before": "His father fished and his grandfather fished, and at fourteen an old farmer above Xlendi taught him "
                  "to find the face of a stone, so he had two trades before he had a beard. He met Marija on the salt "
                  "pans when he was nineteen, and she proposed to him there, with salt in her hair, and said she'd push "
                  "him into the sea if he refused.\n\n"
                  "They have two grown boys who live in Malta proper and can't fish to save their lives. He goes to the "
                  "early mass most mornings and swears at his outboard after it, and he sees no contradiction.",
        "adjustment": "The first week he slept under the deck boards of what was left of the Marija, on top of the wall, "
                      "with the storm going over, and prayed the rosary until he ran out of beads to count. Hale "
                      "Brennick found him on the eighth morning setting the first fallen stone back where it belonged, "
                      "and handed him the second.\n\n"
                      "The glyphs came the way stone does, by handling it. He cut the first one into a rock by accident, "
                      "the eye from his boat's bow, and it opened and looked at him, and he crossed himself and cut "
                      "another.",
        "now": "He's put a hundred metres of the Breakwater back up without a spoonful of mortar, and Hale says it's "
               "taken more seas than the old wall ever did. He feeds anyone who helps him lift, and he's painted an eye "
               "on every skiff in Doran Pike's yard.\n\n"
               "He carries a wooden boat eye the size of his palm, painted blue and red and yellow, cut from the bow of "
               "the Marija the day he found her in pieces.",
        "forward": "He wants Marija. He tells everybody she's safe at home on Gozo, because if he says out loud that "
                   "she was standing on the rocks with the sea right there, he'll have to think about it.\n\n"
                   "Failing that, he wants the Breakwater finished before the winter seas, so whatever comes in on the "
                   "storm has somewhere safe to land.",
        "look": "Maltese man from Gozo, 44, broad and sun-dark, a big warm grin, thick black curly hair going grey at "
                "the temples, a short black beard with grey in it. Runemaster robes in deep sea blue trimmed with "
                "gold, glyphs worked into the cloth like waves, a wooden boat eye hanging at his belt.",
    },
    "stoyan_warlock": {
        "greeting": "Stop, please, that rod's not earthed. There, now it is, and now you can lean on it, and I'm Stoyan.",
        "backstory": "Stoyan Kolev climbed high-voltage towers for the grid company on the Thracian plain outside "
                     "Plovdiv for twenty-six years, and in 2009 he was struck by lightning on a tower in the Rhodopes "
                     "and went back up a month later. That morning he was forty metres up a 110 kilovolt tower changing "
                     "insulators, and his son Nikolai was on the ground crew under him, feeding the rope and singing "
                     "along to the radio. The sky went white, and Stoyan came through clipped to the top of a Kharad "
                     "lightning rod in the middle of the Stormbelt. The ground crew didn't come through with him. Now he "
                     "keeps Rodhaven's rods earthed for Rodmaster Elin Harrowgate, and asks for Nikolai at every skiff "
                     "landing he can reach.",
        "before": "He married Vesela at twenty-two because everybody in his street did, and they had Nikolai, and at "
                  "thirty he told her the truth, and she said she'd known for years and was relieved somebody had "
                  "finally said it. They stayed friends, and they raised Nikolai between two flats in the same "
                  "street.\n\n"
                  "He met Plamen, a pastry chef, when Plamen dropped a tray of banitsa on his boots outside a bakery "
                  "in Kapana. They'd been together twelve years. Plamen didn't come through, and Stoyan talks about "
                  "him the way you'd talk about a man you'll see again on Sunday.",
        "adjustment": "He hung off the top of that rod for six hours in the storm before Rodkeeper Ghorvald climbed up "
                      "and unclipped him, and the first thing he did on the ground was ask the giant how the rod was "
                      "earthed. Elin Harrowgate took him in because nobody else in Rodhaven had ever asked her that "
                      "question.\n\n"
                      "The craft came to him through the rods. He put his hand on the great rod during a strike, "
                      "earthed, the way he'd been taught, and something old and patient came down the metal into his "
                      "palm and stayed, and it has a slow hungry feel to it that he doesn't much like.",
        "now": "He's checked every rod in Rodhaven, roof by roof, and rewired the ones the Kharad's old cables had "
               "rotted out of. He asks after Nikolai on every skiff and every landing, and he has never once walked "
               "toward the Press Yards.\n\n"
               "On his wrist he wears a martenitsa, a frayed red and white thread that Nikolai tied on him on the "
               "first of March, for health, to be worn until he saw a stork.",
        "forward": "He wants his son. Something came through from the ground under his tower that morning, he's sure "
                   "of it, and Nikolai was standing on that ground.\n\n"
                   "Failing that, he wants to see a stork, so he can take the thread off and tie it on a blossoming "
                   "tree the way you're supposed to, and he knows there are no storks here.",
        "look": "Bulgarian man, 49, lean and hard from climbing, a strong lined face, grey-shot dark hair cut short, a "
                "short dark beard going grey, steady grey eyes. A red branching fern-shaped lightning scar up the side "
                "of his neck. Warlock robes in deep purple and sickly green, a hood thrown back, a frayed red and white "
                "thread on his left wrist.",
    },
    "reto_priest": {
        "greeting": "Allegra, come in out of the cold. Before you go out past the braziers again, tell me where you're "
                    "going, please, so I know where to look.",
        "backstory": "Reto Brunner spent twenty winters as the winchman and paramedic on the air rescue helicopter at "
                     "Samedan, in the Swiss Alps, going down the cable to people who'd fallen where nothing could land. "
                     "That morning he was forty metres under the helicopter over a crevasse on the Silvretta, with a "
                     "climber clipped to his harness, and the light came and the cable above him simply ended. They "
                     "dropped together into the snow at the top of the Stonefallen's Hollow Stair, and he carried her to "
                     "Kindlewatch on his back. His husband Dominik was in his classroom in Ftan, teaching eleven small "
                     "children to write their names in Romansh. Now Reto works out of Mender Isolde Varrow's infirmary, "
                     "bringing people in out of the cold.",
        "before": "He grew up in Scuol, at the bottom of the Lower Engadine, skiing before he could walk properly. At "
                  "ten he skied off the marked piste to prove he could, the rescue team had to fetch him, and the man who "
                  "came for him taught him the job twelve years later.\n\n"
                  "He met Dominik while winching a tourist off the ridge above Dominik's school, with the whole class "
                  "cheering from the playground. Dominik came up to the hut that night to say the children had voted him "
                  "their hero, and Reto asked him to dinner on the spot. They married eight years later and have an old "
                  "Bernese called Ursina.",
        "adjustment": "The first week he spent in a snow hole and then on the Hollow Stair with a stranger clipped to "
                      "him, a German student called Anja, the two of them telling each other their whole lives to stay "
                      "awake. She went on to Aurelion on a skiff, and she still writes.\n\n"
                      "The Light found him the way rescue always had, in the middle of somebody else's emergency. He "
                      "put his hands on a frostbitten fuel runner in Isolde's infirmary, and the warmth came out of him "
                      "and stayed, and since then he can hold a shield over a person the way he used to hold them on a "
                      "cable.",
        "now": "He runs every search out of Kindlewatch, and Steward Ingrid says nobody goes past the outer braziers now "
               "without telling Reto where. He's brought in a fuel runner, a Kharad mason and half of the outer ring with "
               "frostbite, and he checks everybody's buckles, every night, with a lantern.\n\n"
               "He carries an orange rescue whistle on a cord round his neck, scratched and chewed at one end, the one "
               "he wore on every callout for twenty years.",
        "forward": "He wants Dominik. If a whole helicopter can disappear from over his head, he says, then a whole "
                   "classroom can come through somewhere, and he holds on to that very tightly.\n\n"
                   "Failing that, he wants everybody in Kindlewatch to come back in from the cold every night, which is "
                   "an impossible thing to want, and he wants it anyway.",
        "look": "Swiss man from the Engadine, 42, broad and fit, sandy-brown hair cut short, a short beard, blue eyes "
                "with deep sun lines, a weathered outdoor face. Priest robes in white with red trim, rescue harness "
                "straps across the chest with brass buckles, an orange whistle on a cord.",
    },
    "edgars_cultist": {
        "greeting": "Cau, and stand behind me, please, because the coal thieves throw things at the sledges. I'm Edgars, "
                    "and I'm sorry in advance if I knock you over.",
        "backstory": "Edgars Kalnins played defence for twelve seasons in the Latvian league, semi-pro, and drove a "
                     "forklift at the port of Riga in the daytime because the hockey paid in bruises. That night the "
                     "team bus stopped at a petrol station outside Jelgava on the way home from an away game, and he got "
                     "off to buy coffee for everybody. He was holding twelve coffees in a cardboard tray when the light "
                     "came, and he came through on the Stonefallen's Hollow Stair still holding it, with no bus. Now he "
                     "guards Fuel Runner Matt Delgado's sledges on the span from the coal thieves, and he looks at every "
                     "road on these islands for headlights, and there are no roads.",
        "before": "He grew up in Valmiera, where at eight he flooded his mother's whole yard with the garden hose in "
                  "January to make a rink. It worked, and she didn't speak to him until spring. He moved to Riga at "
                  "eighteen for the hockey and stayed for the port and the team.\n\n"
                  "The team was his life: Martins the captain, who sang on the bus, Karlis in goal, who talked to his "
                  "posts, little Janis, nineteen, who once put his skates on the wrong feet, and Coach Ivars and his "
                  "whiteboard. When Latvia won the bronze in 2023, Edgars drove his forklift round the port with a flag on "
                  "it, and nobody stopped him.",
        "adjustment": "He drank three of the coffees on the Hollow Stair that first night to stay warm, and he still "
                      "feels bad about it. Lookout Daria Quell found him at dawn standing in the tunnel mouth with the "
                      "other nine frozen in the tray, and he asked her very politely if she'd seen a bus.\n\n"
                      "The dark power came to him the way checking always had, by standing in front of something "
                      "bigger than him. A coal thief swung an iron bar at Matt Delgado's head on the span, Edgars "
                      "stepped in front of it, and the bar bent and something cold and heavy settled in his chest and "
                      "never left.",
        "now": "He walks the span beside the fuel sledges, six runs a day, and the coal thieves have stopped trying when "
               "he's there. He sleeps in the outer ring by choice, because that's where the cold comes first.\n\n"
               "He carries an old black hockey puck, scuffed white at the edges, the puck from his first game in the "
               "league, signed on the back by the whole team on the bus home.",
        "forward": "He wants the bus. Something that size doesn't vanish, he says, and it came through somewhere with the "
                   "engine running and everyone on it.\n\n"
                   "Failing that, he wants to buy his team the coffee he owes them, which he knows means the same thing.",
        "look": "Latvian man, 33, very tall and broad, a big jaw, light brown hair cut short at the sides, clean-shaven, "
                "a nose that's been broken more than once, a slow warm grin. Heavy cultist plate in dark iron and deep "
                "purple, a great blade across his back.",
    },
    "arben_rogue": {
        "greeting": "Miredita, and don't worry, everybody jumps the first time. Sit down, the coffee's hot, and I'm Arben.",
        "backstory": "Arben Kola ran a cafe inside one of his grandfather's concrete bunkers on the shore of Lake Shkodra "
                     "in the north of Albania, espresso and raki and the best sunset in the country through a gun slit. "
                     "That morning he was opening the shutters with the lake still grey, and his older brother Dritan "
                     "was taking the first ferry through the fog in the gorge at Lake Koman. Arben came through on the "
                     "road into the Veyrward March's Supply Yards with a coffee cup in his hand. Now he goes over the Veyr "
                     "lines at night for Sergeant Bram Okonkwo in the Trenches, quietly, and asks every Earthborn face on "
                     "the March about a ferry captain.",
        "before": "He and Dritan grew up playing in their grandfather's bunkers on the hill, a hundred and seventy "
                  "thousand of them across the country, built for an invasion that never came. As boys they hid a tin of "
                  "sweets in a gun slit, and thirty years later Arben opened his cafe in that same bunker and found the tin "
                  "still there, empty, with a note from Dritan saying he'd won.\n\n"
                  "As a teenager he ran errands across the lake for an uncle with a boat and few questions, and learned to "
                  "go where people couldn't see him. He's never married, and says the cafe is jealous.",
        "adjustment": "He sat by the Supply Yards road for two days with the cup, waiting for somebody to come and tell "
                      "him where he was. Sergeant Okonkwo came instead, looking for anybody who could walk quietly, and "
                      "Arben said he'd been walking quietly all his life.\n\n"
                      "The shadows came to him the first night he went over the lines. He stepped into the dark under the "
                      "Fallen Bastion's wall, and it closed round him like the inside of a bunker, and the sentry looked "
                      "straight at him and saw nothing.",
        "now": "He goes over the Veyr lines most nights and comes back with what Okonkwo needs to know, and he makes the "
               "Trenches' coffee out of whatever beans the carts bring. The soldiers say it's the only thing on the March "
               "worth staying alive for.\n\n"
               "He carries a small chipped espresso cup, white with a faded blue rim, the first cup he ever served at the "
               "Bunker, to Dritan.",
        "forward": "He wants Dritan. If he came through holding a coffee cup, he says, his brother came through holding a "
                   "ship's wheel, somewhere on this March, and every Earthborn soldier he asks looks at the ground.\n\n"
                   "Failing that, he wants to keep whatever word his brother gave, because a Kola keeps his besa, and he "
                   "suspects his brother gave one.",
        "look": "Albanian man, 37, lean and quiet-moving, long dark hair under a deep hood, a short dark beard, sharp dark "
                "eyes with a sly look. A dark leather rogue's coat with a blood-red lined hood, buckled straps across "
                "the chest.",
    },
    "markus_warlock": {
        "greeting": "Servus, and stand behind the line, please, there's a charge set. I'm Markus, the blaster, and if I "
                    "shout, you run.",
        "backstory": "Markus Leitner was the blaster at a limestone quarry in the hills outside Graz, in Styria, for "
                     "twenty years, and in all that time he never once hurt anyone. That morning he'd shouted fire in the "
                     "hole three times, with the siren going and his thumb on the button, and when he pressed it the world "
                     "went white instead of loud. He came through on the road into the Veyrward March's Supply Yards with "
                     "the detonator still in his hand. His daughter Lena, twenty, was in a lecture hall in Graz, studying "
                     "how machines think. Now he blasts stone for Wardenrise's wall at the yards beside Quartermaster "
                     "Halvard Grieg, and he has never once gone inside the wall.",
        "before": "He set off his first explosion at ten, with his father's fireworks and his mother's compost heap, and "
                  "she found eggshell in the gutters for a year. He went into the quarry at eighteen and never left, and "
                  "his hearing went at about the same rate as his hair.\n\n"
                  "He and Sabine divorced kindly when Lena was eight, and they raised her between them. Lena drew a little "
                  "stick man in ear defenders on his lunchbox every morning, and at twelve she rewired his detonator to "
                  "play the Radetzky March.",
        "adjustment": "He pressed the dead detonator every few minutes for the first two days, as if the next time it "
                      "might take him back. Quartermaster Grieg found him on the road and asked him what he did, and when "
                      "Markus said he blew up hills, Grieg said the wallwarden had been praying for a man like him.\n\n"
                      "The fire came to him with his first charge here. He packed a drill hole with Earthborn powder and "
                      "Veyr resin, and when it went, the flame came back up the hole and into his hands and stayed, and "
                      "now he can put it exactly where he means to.",
        "now": "He's blasted half a hill into wall stone for Wallwarden Soames, and the carts go up to Wardenrise full "
               "every day. He counts the whole yard before every blast, out loud, and the carters have started counting "
               "along.\n\n"
               "He carries an old firing key on a chain, the brass key for his quarry's detonator box, worn smooth by "
               "twenty years of his thumb.",
        "forward": "He wants Lena. A whole lecture hall of clever young people doesn't just vanish, he says, and she's "
                   "somewhere on these islands fixing something.\n\n"
                   "Failing that, he wants the wall to hold, so whoever's behind it stays safe, and he's careful not to "
                   "think about who that might be.",
        "look": "Austrian man, 45, broad and big-armed, grey-blond hair cut short, a short grey beard, a huge warm grin, "
                "laughter lines. Warlock robes in dark brown with glowing orange fire patterns, orange ear defenders "
                "round his neck.",
    },
    "mantas_witchhunter": {
        "greeting": "Labas, and look away from the arc, please, unless you like seeing purple. I'm Mantas, and I weld the "
                    "seams the riveters can't reach.",
        "backstory": "Mantas Zukauskas welded hull blocks for ferries and tankers at the shipyard in Klaipeda, on "
                     "Lithuania's Baltic coast, for twenty years, the last ten as foreman of his own brigade. That morning "
                     "he was under a hull block with his hood down and his apprentice Jonas beside him running the cap "
                     "pass, and he flipped the hood up to check the boy's bead and the world went white. He came through in "
                     "the Drydock Reach's Timberyards with the torch still in his hand and nobody beside him. Now he welds "
                     "the seams the riveters can't reach on the Long Slips for Slipmaster Odette Fairley, for an Admiralty "
                     "he doesn't trust, and checks the end of every weld on every hull for a little hook.",
        "before": "He grew up in Klaipeda's old town with a father on the ferries and an uncle with a stick welder, and at "
                  "twelve he welded his own bicycle wheel to its frame and rode it in circles all summer. He went into the "
                  "shipyard at eighteen and stayed.\n\n"
                  "He married Rasa, who teaches music and finds amber on the beach after every storm, and they have twin "
                  "boys who care about basketball and nothing else. He's trained thirty apprentices, and every one of them "
                  "finishes a bead with a little hook, because he does.",
        "adjustment": "He spent the first night in a pile of windwood logs listening for a grinder that wasn't there. "
                      "Feller-Boss Garth Ingram found him in the morning and asked if he could use the strange torch, and "
                      "Mantas said he could weld anything, and Garth sent him to the slips.\n\n"
                      "The black power came through the arc. He was welding a seam on a hull the Admiralty had built too "
                      "fast, and the arc went dark instead of white, and something heavy and cold came up the torch into "
                      "his arms and settled there like a second set of leathers.",
        "now": "He welds on the Long Slips most days, and Odette says the hulls with his seams are the only ones she'd "
               "sail on herself. He's taught three of Ribhold's young riveters to strike an arc, and he's harder on them "
               "than anyone, and they follow him everywhere.\n\n"
               "He carries a piece of Baltic amber the size of a thumbnail, honey-coloured, the first piece Rasa ever "
               "gave him, found on the beach at Smiltyne after a storm.",
        "forward": "He wants Jonas. The boy was a metre from him, he says, and something that close doesn't stay behind. He "
                   "promised the boy's mother he'd bring him home every night.\n\n"
                   "Failing that, he wants to find the boy's work, a weld with a little hook at the end of it, and he's "
                   "afraid of the day he does.",
        "look": "Lithuanian man, 40, broad and solid, a square weathered face, short light-brown hair under a dark "
                "welder's cap, a reddish short beard, pale blue eyes narrowed from the arc. Dark plate armour scuffed and "
                "spark-scarred, trimmed in dull gold.",
    },
    "andreas_venomancer": {
        "greeting": "Yia sou, and sit down, please, you look terrible. I'm Andreas, a pharmacist, and I'll have something "
                    "for that before you've finished coughing.",
        "backstory": "Andreas Christodoulou ran his family's pharmacy on Anexartisias Street in Limassol, Cyprus, for "
                     "eighteen years, with the grandmothers queueing to tell him about their knees. That morning he was "
                     "behind the counter weighing out a child's antibiotic to the milligram, and the light came, and he "
                     "came through in Ribhold's Midships with the scales in one hand and a little brown bottle in the "
                     "other. His son Stavros, ten, was in Limassol with his mother. Now he compounds medicine for the yard "
                     "crews out of a borrowed cupboard beside Herbalist Linnet Grey, for burns and fevers the Admiralty "
                     "won't pay to treat.",
        "before": "He grew up behind the same counter, labelling shelves for his father, and at eight he mixed every "
                  "bottle in the back room into one jar to make a magic potion and cleared the shop for a day. He studied "
                  "in Athens and came home to take over.\n\n"
                  "He married Eleni at twenty-eight, and they had Stavros, and they parted kindly when the boy was five "
                  "and still eat Sunday lunch together. After her there was Nikos, a chef, for three years, which ended "
                  "badly over a burnt souvla and was mended later over a good one.",
        "adjustment": "The first night he labelled everything in the cupboard by candlelight, because it was the only "
                      "thing he knew how to do. In the morning Bunkmother Rosalind Thatch found him asleep on the sacks "
                      "and brought him a riveter's boy with a fever, and Andreas gave the child his son's antibiotic, and "
                      "the child lived.\n\n"
                      "The poisons came to him through Linnet's herbs. He was distilling a burn salve over her lamp and "
                      "realised he could tell, without testing, exactly what every drop would do to a body, how much would "
                      "heal and how much would kill, and he hasn't been able to stop knowing since.",
        "now": "He treats the yard crews' burns and coughs and crushed fingers out of a cupboard the size of a wardrobe, "
               "for nothing, because the Admiralty's surgeon only sees officers. The crews queue outside it in the "
               "evenings, and Rosalind brings him supper.\n\n"
               "He carries a small brass pestle, worn smooth, from his grandfather's pharmacy, the one he learned to grind "
               "with at six years old.",
        "forward": "He wants Stavros, and he knows the arithmetic. They were in Limassol, and so was he, and only he came, "
                   "and he's done that sum every day.\n\n"
                   "So he wants a proper counter instead, somewhere nobody leaves without their medicine, and he wants to "
                   "sleep through one night without counting.",
        "look": "Greek Cypriot man, 39, warm-faced and handsome, dark curly hair going grey at the temples, a short dark "
                "beard, a ready smile. Venomancer robes in deep green and gold with poison-drop patterns, a white shirt "
                "collar, reading glasses hanging at his chest.",
    },
}
