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
}
