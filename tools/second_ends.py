"""Second ends: twenty-six more dungeons gone back into. The nineteenth batch of the quests that only open with a prestige, and the other half of tools/deep_ends.py. Read by tools/build_climb_story.py.

WHAT THEY'RE ABOUT. Whatever's in there has got up again, and the person at the door knows it a great deal better than they did.
"""
A, S, I, H = "agi_physical", "str_physical", "int_caster", "spi_healer"
PRE, FILE, HEAD = "se_", "climb_second_ends", "SECOND ENDS"


def q(qid, title, giver, zone, lv, prestige, text, goals, accept, done, nxt=None, to=None, **kw):
    return {"quest_id": PRE + qid, "title": title, "giver_npc_id": giver, "zone": zone, "level_min": lv, "level_max": min(60, lv + 4), "prestige": prestige, "description": text, "objectives": goals,
            "accept_text": accept, "turn_in_text": done, "next_quest_id": PRE + nxt if nxt else None, **({"turn_in_npc_id": to} if to else {}), **kw}


def bosses(zone, *names):
    return [{"type": "kill_boss", "target": n, "count": 1, "zone": zone} for n in names]


LETTERS, NPCS, ITEMS = [], [], {}

QUESTS = [
    q("underjaw", "It's Got Hold Again", "ah_fenwick", "anchorhold", 12, 1,
      "The chains have gone tight. I noticed because my cup slid. It slid four inches, all by itself, toward the edge, and I put it back, and it slid again.\n\n"
      "That thing's got its teeth in the anchor again. I watched you go down after it the last time, and I couldn't look, and I've felt badly about that ever since. I'm going to look this time. I'll be standing on the lip with a lamp, and I'll hold it out as far as my arm goes. There's a brood down there as well, off Skarn, and they've got no more sense than she had.",
      bosses("hanging_deep", "Brood-Mother Skarn", "The Underjaw"),
      "I've tied the cup down. It's a nice cup.",
      "I looked the whole way through! I saw it let go, and I saw it drop, and I shouted something, and I couldn't tell you what.\n\nPut your hand on that table. That's as flat as a pond. I'll make us both some tea.", None, POOL="cup"),
    q("lamplit", "Laying the Table Again", "dsh_anaya", "darkshore_south", 17, 2,
      "The lamps are lit up at the house. I can see the window from here. It's very kind of somebody, and I know just who it is, and I wish that she wouldn't.\n\n"
      "Ysille has set the places. She'll have put mine by the door, since I was always late. She's got no idea that the party finished. The choir's tuning up, and that breath they've all been holding is up in the rafters again, and it's getting tighter, and I can feel it from down here under my own ribs. I'd go myself, but if I sat down at that table then I don't think that I'd get up from it.",
      bosses("lamplit_house", "Housekeeper Ysille", "The Held Breath"),
      "Tell her that it was a lovely evening. It's quite true.",
      "Oh, there it goes. It's like when a stitch comes out.\n\nThey've left the one lamp on, in the porch. That's what you do, isn't it, when there's somebody who's still out? I'm not going to go in. I'm only going to sit where I can see it.", None, POOL="porchlamp"),
    q("last_lecture", "The Last Lecture", "ls_dean", "lowstair", 21, 2,
      "I had a brave thought, and I went and acted on it. I handed in my resignation. They wouldn't take it. I've been a dean for twenty-one years, then, and my predecessor's been one for four hundred, and he's just begun the term again.\n\n"
      "I went and stood at the back. He's very good. It's a full hall, they're all dead, and he was explaining why you mustn't open a door merely because you've got the key to it. He looked straight at me. I believe that he was lecturing for my benefit. The Proctor asked me for my slip, and I ran. I'd like you to thank him, and to dismiss the class, and I'd like to have my hat back.",
      bosses("meridian_athenaeum", "The Proctor", "Dean Aurelian Vey"),
      "It's a gray one. I left it on the end of the third row.",
      "He'd put something in it. It's his own notes, the whole term, in the neatest hand that I ever saw, and it says on the front, 'For whoever is next.'\n\nI'm giving the first one on Monday. It's about keys. I'm so nervous that I've eaten a piece of chalk.", None, POOL="lecture"),
    q("downward", "What They Already Know", "ls_provost", "lowstair", 23, 5,
      "I went to the capital. I asked them what they already knew. It took me nine weeks to get into the room, and when I did there was a very old man at a very long table, and he said, 'Provost, we'd hoped that nobody would ask.' Then they gave me lunch.\n\n"
      "So I came home, and the Sealed Wing was humming. The Lens has turned itself round to point at the floor. Solenne's back at her post, and I understand her a great deal better than I did. She wasn't guarding it from us. She's a woman who had asked the question, and been given lunch. I'd like her to be able to put it down. And I want that lens stopped before it finds what it's looking for.",
      bosses("meridian_athenaeum:_the_sealed_wing", "The Downward Lens", "Archmagister Solenne"),
      "Ask her for me, if there's time. She never had anybody to tell it to.",
      "She gave you *that*? It's a key. I've got a dean who'd have a good deal to say about it.\n\nI won't use it. I'm going to hang it on the wall behind my desk, where anyone who comes in can see it, and ask. I think that's the part that they all got wrong.", None, POOL="lunchkey"),
    q("shoal", "They Only Stuck Together", "bkw_scout", "headwaters", 23, 1,
      "I've checked my levels four times, and they were right, and I've had a whole month of being right, and it was the best month of my working life. On Tuesday the First Spring came up nine inches overnight.\n\n"
      "It's the fish. They've bunched up again at the bottom, the whole shoal, all jammed in the hole with their eyes shut. And behind them there's old Mother Tarn, and she's leaning. I don't believe she's angry. I think that she's got used to having a river, and she doesn't care to share. But there's eleven villages on my chart, and I've drawn little houses on it, and I can't be doing with nine inches.",
      bosses("first_spring", "Old Mother Tarn, Who Wants It Back", "The Shoal, All Together"),
      "Go gently with the fish. They're not a monster, they're a committee.",
      "Down nine inches, and holding. I'd like to frame that.\n\nI've put in a little gate for her. It's only a foot wide, it goes into a pool at the side, and it's all hers. She came and looked at it. Then she got in, and she lay there with her hair floating, and she's been no trouble since.", None, POOL="ninegauge"),
    q("no_penny", "The One Without a Penny", "wsh_keeper", "falling_star", 24, 2,
      "There's a new one. I don't often say that. They come down with a splash, as a rule, there's a coin and then there's a wish. This one didn't make a splash, because she hadn't got a penny. She'd only leaned over, and she'd said it very quietly, in case it was cheating.\n\n"
      "The old one heard. The Wish With No Penny, over in the Unanswered, he's got up, and he thinks that it's his. He's been waiting so long for somebody to be sorry about him. He'll have her little wish inside of that great gold coat, and it'll never get out. I've got a penny here. It's my own. I'd like to pay for them both.",
      bosses("unanswered", "The Small Print", "The Wish With No Penny"),
      "Put it in his hand. You'll have to be quick, and you'll have to mean it.",
      "He looked at it? He turned it over? Oh, my dear old thing.\n\nI've got hers here. It's only about as big as a bean. She'd wished that her brother would come to her birthday. I've had a word with Femi, he does the post, and he knows the brother. It turned out that nobody'd told him what day it was.", None, POOL="herbean"),
    q("korrin", "The Noise Is the Wind", "hbe_mill_magistrate", "tarren_mill", 28, 1,
      "They buried him deeper, as I said that they would. Then they had a new garrison in, and they told them that the noise was the wind. I had a letter from a rifle-sergeant's mother, last week. She'd like to know what kind of wind knows her boy's name.\n\n"
      "I've got no jurisdiction in Dun Garok. I looked it up, and I've got eleven yards of the ditch. But I've written back to her, and I said that somebody would see to it, and I find that I'd like that to be so. Put the Thane down, and this time bring me out his seal. I mean to post it to Ironforge, with a covering note, and I mean to go on posting things to them until somebody over there says it out loud.",
      bosses("dun_garok", "Shrine-Keeper Morgrin", "Thane Korrin Stonewatch"),
      "Watch out for the sergeant. His name's Dunmar, and he likes jam. She told me.",
      "I've put it in a box, and I've addressed it to 'Whoever Decided'.\n\nThere's been a reply to the last one. It isn't signed. It says, 'He was a good Thane. We were ashamed, and we ought to have been, and it wasn't of him.' I've sent that on to a lady in Loch Modan, and to nobody else.", None, POOL="whoeverdecided"),
    q("mould", "Works Started", "ery_undead", "erythra", 30, 5,
      "I'd written 'Works stopped', and I'd left a line under it. I was looking at it this morning, and it came to me that I could hear it. I can't feel a thing, you know that. I can't feel the snow. But there's the thump, and it was in the floor, and it was in my pen.\n\n"
      "It'll be Madam Merrick. She'll have found the money somewhere. The foreman's back at the hatch with his tally, and there's something down in the presses that's been squeezed so hard, for such a long time, that it's got up. I'd like to use that line for something else. I'd been going to put the date of the fair.",
      bosses("warmworks", "Foreman Nix Brisk, Paid by the Ton", "What They Pressed"),
      "They tell me that it's hot in there. I'll have to take their word for it.",
      "It's stopped, then. I put my ear on the desk, and it's only a desk.\n\nI've written it in. 'The fair will be on the ninth. There'll be a pie.' Somebody's going to have to tell me about the pie. I've asked Nell. She says that she'll do it a bite at a time.", None, POOL="aboutthepie"),
    q("thalnos", "Always Clockwise", "uc_alchemist", "undercity", 32, 1,
      "That stone's started beating faster. I told you not to mention it in the tavern, and I put it in a jar, and I put the jar in a box, and I sat on the box.\n\n"
      "It's calling to him. Thalnos is up and about again in that graveyard, poor devil, he's got one eye and half his wits, and he's shuffling round and round the tombs looking for what I've got under my trousers. I could give it back. It's a proper bit of research, that stone, and it could make my name. And I could be sitting here in forty years with a heart that isn't mine in a jar. I've stirred it both ways. Put him down, and I'll put it down with him.",
      bosses("scarlet_monastery:_graveyard", "Azshir the Sleepless", "Bloodmage Thalnos"),
      "I had an assistant who said I'd no conscience. I'd like you to tell him, only he's in the other jar.",
      "I went up there with a trowel. I put it in the ground next to his hand, and it slowed down, and it slowed down, and it went out, just like somebody nodding off.\n\nI've lost eleven months of work. I feel *extraordinary*. I think I'll have a lie-down, before it wears off.", None, POOL="bothways"),
    q("nightmare_map", "The Map on the Table", "splintertree_war_mage", "splintertree_post", 32, 2,
      "I had a map on this table for a year, and then you came back and there wasn't any need for it. I put a cloth on the table. I put a bowl on the cloth. Gorada came in, and he laughed at me until he had to sit down.\n\n"
      "I've had to move the bowl. There's a light on at Grom's Rest, and it's the wrong color. The Nightmare's got in where the grass was thin. That's a grave, do you understand me? There's a warrior there who's owed some quiet, and they're using him for a *doorway*. I won't get the map out. I'm going to stand here with my hand on this bowl until you tell me that I can put it back.",
      bosses("groms_rest", "Doomguard Sentinel", "Lord Nightmare"),
      "Strike as hard as you can. He'd have liked that.",
      "[She sets the bowl down, a little to the left of the middle, and she looks at it.]\n\nThere. It had some plums in it. I ate them, I was nervous.\n\nI walked out there after you'd gone by. The grass is standing up straight. I left him an axe, and I told him the news.", None, POOL="bowl"),
    q("captain_pruitt", "One More Sector", "oll_purser", "salt_mirror", 36, 3,
      "He's not in his chair. I got up to do the coffee, and there were a hundred and eleven of them, and the end one was empty, and his hat was gone off the hook.\n\n"
      "I know where he'll be. There's nights when he wakes up and he's still flying it. He'll be down there under the salt with his hands on the yoke, telling an empty cabin that we'll be on the ground shortly. It's got him again, that thing. It likes a man who's looking down. I've made this announcement before, and I'll make it again as many times as it takes. We've *landed*, Lowell. Would you go and tell him that we've landed?",
      bosses("cut:_under_the_salt", "Captain Lowell Pruitt", "What Looks Up"),
      "He takes his coffee black. I'll have it poured.",
      "He's back in the last chair in the row. He's got the cup in both hands.\n\nHe said, 'Kwame, did I do it again?' I said that he'd only stepped out. I went down the row and I counted, with my finger, out loud, so he could hear it. It comes to a hundred and twelve. It always does, if you count the crew.", None, POOL="landed"),
    q("big_one", "It Wants to Hear the Second Half", "wav_salvor", "standing_sea", 39, 2,
      "It's stood up again. The Big One. I had the washing out on deck, and it went dark, and I thought, hello. It's got its hand up behind its ear.\n\n"
      "It's my own fault! I've been playing Elspeth's new one on the squeezebox, the slow one, and I only know the first half. I play it up to the middle and I stop. I've been doing that every night for a *month*. You'd stand up too. But it can't stand like that for long, with all of that weight in it, and Tull's out in front of it again, daft beggar, with his arm in the air. Knock it back down, would you, before it falls down? I'm going to go and learn the rest.",
      bosses("big_one", "Captain Tull, One Arm Up", "The Big One, Listening"),
      "Hum it, if you get stuck. It'll take the first half off anybody.",
      "I did the whole thing tonight, right through to the end. I got one wrong note and I left it in for Barnaby.\n\nIt didn't get up. It only sort of *leaned*, all the way along the horizon, and there was one great long breath, and all of the little boats went up and down.", None, POOL="secondhalf"),
    q("ruk_post", "Still at His Post", "wbw_runner", "nadir", 40, 3,
      "I take him the news. Sergeant Ruk, I mean, down at the Well of Embers. I've been doing it since the last time. He never says much. I tell him who's had a baby, and I tell him what's for dinner at the Crossroads, and he nods, and I run home.\n\n"
      "Last night he didn't nod. He was stood there with his spear across, and he said, 'Halt,' and he didn't know me. It's all gone cold again behind him, and the khan's got his hand over the fire. The sergeant said to me once that if he ever didn't know me, I was to go and fetch somebody. He made me say it back to him. So I'm fetching you.",
      bosses("well_of_embers", "Sergeant Ruk, Still at His Post", "The Khan Underfoot"),
      "You've got to tell him that he's relieved. He won't sit down unless it's an order.",
      "He's sitting down! He's got his helmet off. I'd never seen the top of his head.\n\nI said, 'It's stew, at the Crossroads.' He thought about it. He said, 'With barley?' I said that I'd find out.\n\nI've got to go. It's a long way, and he'll want to know by tonight.", None, POOL="barley"),
    q("hesper_barrels", "Nine Hundred Barrels, and One", "hsh_elder", "white_fold", 43, 3,
      "I'm a hundred and two. I can tell you who's at the door, and I could tell that it was you before you'd got to the wall, you've a stone in your left boot.\n\n"
      "Orrin's lit it again. I can hear the oil. He's gone back down to the Last Lamp, and I expect that he's told himself it'll be only the once, just to look. And I can hear the other thing, too, that learned its name, and it's coming up out of the black after it as it did before. I'm not angry with him. I had a sister who used to talk about the color of things until the day she died, and not one of us ever thought to ask her what it was that she missed. You see to that thing. Then bring him home, and I'll ask him.",
      bosses("last_lamp:_under_the_oil", "The Mouth", "What Learned Its Name"),
      "Shut the gate after you. It sings if you leave it.",
      "He's by the fire. He's got my good blanket on.\n\nI asked him. He talked until the milk was in. He said that there's a thing called *orange*, and that it's what a fire'd be if you could hear it from across a valley. I said, 'Oh, that!' I've known it all my life. We've been calling it 'supper'.", None, POOL="orange"),
    q("isaure", "She's Lit the Fires", "clr_daughter", "madderfell", 46, 2,
      "She was doing so well. She'd learned how to make toast. She'd sit at my table with her sleeves rolled up, and I'd see her looking at the jam, and I'd turn the pot round, so that she couldn't see it so easily.\n\n"
      "This morning her bed was made. There's steam over the Vat House. My mother's gone back up there, and she's lit the fires, and the Cloth's got her by the hand again. She'll be telling it that it only wants one more. I've got four gray dresses, and I've got a blue bowl that she bought me at the market, with her own money, from working. I'd like you to take the bowl in with you. Put it down where she can see it.",
      bosses("vat_house", "Blue-Handed Orrin", "The Cloth of Every Color"),
      "Don't be cross with her. I think that it's something you've got to stop doing more than once.",
      "She carried it home herself. She'd got it inside of her coat.\n\nShe put it on the shelf, and she stood there, and she said, 'It isn't as blue as I could've made it.' I waited, and she said, 'I like it, though.' She's asked me if there's any toast.", None, POOL="bluebowl2"),
    q("still_closing", "It's Still Closing", "bnc_mayor", "ossara", 50, 3,
      "Mr. Grange fell down in the end. He's all right, he'd only had a shock. We'd got everybody unpacked, and I was up a ladder with some bunting, and I heard it. It's in the walls. It's like somebody cracking their knuckles in the next room.\n\n"
      "It's the Doctor. He's got the splints on again, and he's setting that leg. I don't suppose that he can help it! He's had the one patient for three thousand years, and there's nobody ever told him the patient's comfortable. But he'll have Himself standing up if he isn't stopped, and we're in the *jaw*, and I've just done the curtains.",
      bosses("long_bone", "Doctor Achterberg, Who Set the Leg", "What's Making Him Better"),
      "You might mention that somebody's holding his hand. He'd want that on the chart.",
      "It's stopped, and I've waited a whole hour before saying so.\n\nWe found this on his desk. It's a chart, and it goes all round the wall. It's got 'no change', 'no change', 'no change', thousands of them, and then the very last line's in fresh ink. It says, 'Resting. Has visitors.'", None, POOL="visitors"),
    q("four_inches", "Nine Hundred and Forty-Three", "gv_tally_clerk", "glittervein", 53, 2,
      "Nine hundred and forty-one days it went up. On the nine hundred and forty-second it went down four inches. I haven't slept since. I was so *happy*. I kept getting up to look at it.\n\n"
      "It has gone up two. I wrote it down. I wrote it very small. The Boss says that it's seasonal, and Ulla says that it isn't, and it's the SAME BOOK. I know what it is. I can hear it swallowing. There's something sat down there in the Cistern with its mouth open, and there's a wave standing up in the outflow like a dog at a gate. I'm a clerk. I'm asking you, as a clerk, to please make the number go the other way.",
      bosses("cistern", "The Standing Wave", "The Thirst"),
      "I'll be at the gauge. I'm always at the gauge. Bring me a biscuit.",
      "It's down SIX. I've ruled a line, and I've written it large, and I went over it twice.\n\nThe Boss came and looked, and then Ulla did, and they stood there on either side of me and neither of them said that it proved anything. He'd brought a cake. We ate it off the ledger.", None, POOL="downsix"),
    q("unlearn_heavy", "How to Make Stone Light", "ab_skiffmaster", "dawnspear_wreck", 58, 2,
      "I had a drink bought for me in every port from here to the Reach, on the strength of that engine being dead. I've had to give back about nine of them. Coil Six lit up last night.\n\n"
      "I'm a simple man, I fly a boat. But I've got a daughter who's clever, and she explained it. She says that stone doesn't want to be heavy. It's got to be *told*. That's all that foundry does, it stands there and it shouts at a rock until the rock believes it. The Warheart's the one who does the shouting. She's got a notion that if you shut it up while the mold's still warm, the whole yard'll forget how. I said that I'd ask.",
      bosses("gravity_foundry:_the_keelworks", "Gravity-Wright Iselle Varr", "The Warheart"),
      "She's only ten. I'd be obliged if you didn't tell anyone where the plan came from.",
      "Have a look up there. Do you see it? There's a dreadnought's keel up there, all nine hundred feet of it, floating about like a feather. They're chasing it with ropes.\n\nShe's on my shoulders, and she's laughing so much that I've lost my hat. She says to tell you that you can have the drink back.", None, POOL="featherkeel"),
    q("altani_song", "The Broth She Used to Make", "pt_fc_fish", "flame_crest", 58, 3,
      "Altani taught me this broth. I didn't tell you that. I said that it was the broth she used to make, and I let you think that I'd only had it. I was fourteen, and I burned it, and she ate it anyway. She said that burned was a flavor.\n\n"
      "She's down in that kiln again with her hair full of smoke, saying what the dragon tells her to. I can't do anything about a dragon. I've got a ladle. But I've had this pot on since last night, and I'm going to walk up to the mouth of the hole and take the lid off, and let the wind have it. If there's anything left of her in there, then she'll stop. Only for a second. You'll want to be ready.",
      bosses("black_ordu:_the_kiln_below", "Altani, the Dragon's Voice", "Ghazrath the Patient"),
      "It's burned, but I did it on purpose.",
      "She stopped, didn't she? I was at the top. I heard it all go quiet, and then I heard her say, 'Saule, you've let it catch.'\n\nI've put a bowl on the west side of the fire, where she sat. The dogs know that it isn't for them.", None, POOL="burnedbroth"),
    q("aldous_spade", "A Spade by the Gate", "epl_lh_flight", "lights_hope_chapel", 59, 2,
      "I said that I'd keep a spade ready. I've kept it ready, and I've oiled it, and I've not had to touch it from that day to this. I'd got so used to it being by the door that I'd hung my hat on it.\n\n"
      "All three of the ziggurats are lit. I flew over at dusk and I counted them twice. It's the ones in the street that I mind, they were lying down, all in rows, as neat as I could get them. I did every one of those myself, and I said a word. Now he's gone and got them *up*. I'm a patient man, I've been told so. Go in there and put out those lamps, and tell Maleki that he's made work for me.",
      bosses("stratholme:_service_entrance", "Baroness Anastari", "Maleki the Pallid"),
      "I'll be along behind you with the barrow. You'll hear it, it squeaks.",
      "That's the last of them. I didn't rush.\n\nThere was one who had a daisy in his buttonhole. I'd put that there. It was still on him. He'd got up, and he'd walked about for a month doing what he was told, and he'd kept his hand over it.", None, POOL="daisy"),
    q("ashby_line", "One More Line in the Book", "wpln_pf_clerk", "pale_watch", 60, 3,
      "I closed it. I put the date, and I blotted it, and I put it on the shelf. I'm proud of my work, I don't reopen a book.\n\n"
      "I've had a delivery. It's a ledger, from Hearthglen, in the same binding that I used to order. Somebody's started a new one. It's got the names down the side, and it's got the columns, and whoever's keeping it has a terrible hand. I read one page. Then I went outside for a while. Hale's back in his chair, and Abbendis has the keep. I'd be glad if you could close it from that end. And if you should come across the clerk, then would you give him this? It's only a note. It's got my address on it.",
      bosses("hearthglen:_mardenholde_keep", "High General Abbendis", "Grand Crusader Victor Hale"),
      "He'll be the one with ink on his cuffs. They never give you a decent pen.",
      "It's closed again. I've done it in red, this time.\n\nHe came last night. He's about twenty. He'd walked the whole way with his boots on the wrong feet, and he'd still got my note in his hand. He said, 'I read what I was writing down.' I said, 'I know. Come and sit there. What's your name? No, *I'll* not write it. You tell me it.'", None, POOL="inkcuffs"),
    q("avary_beds", "Empty Beds", "ab_wreck_surgeon", "dawnspear_wreck", 60, 2,
      "I had four empty beds. I'd made them up with the good sheets. I'd walk past them on purpose. I'd nothing to do for eleven days, and I took up *knitting*.\n\n"
      "They're all full again. It isn't burns, it's the other thing. They come back from the Spire with not a mark on them, and they sit where you put them, and if you ask them a question then they give you the answer that they think you want. There's a boy in the end one who's been telling me for three days that he's perfectly loyal. I've said, 'I only asked if you'd like some soup.' Vash is back in that chair. I want her out of it.",
      bosses("ascendant_spire", "Archivist-Censor Mallen Roe", "High Inquisitor Seren Vash"),
      "I'm a doctor, so I won't tell you what I'd like you to do to her. You can imagine it, and so have I.",
      "I told them that she's gone, and I went from bed to bed, and nobody said a thing.\n\nThen I got to the boy. I asked him if he'd like some soup. He looked at me for a long while, and he said, 'No. I hate soup.' I've never been so pleased in all my life. I had to go and hold on to the sink.", None, POOL="hatessoup"),
    q("orla_students", "I Taught Them Both", "ab_unsworn_scholar", "dawnspear_wreck", 60, 5,
      "I've still got Lucan's essays. I kept them all, you do. He could never spell 'parallax'. I'd put a ring round it every time, and he'd come up to my desk at the end, with his ears red, and he'd say, 'Again, Magister?'\n\n"
      "He's back in that Spire, with two guards on him and a machine at the door, being somebody's right hand. I've written him a letter. It took me a week. It doesn't say that I forgive him, because I don't. It says that I know he was seventeen once, and that I was there, and that somebody ought to remember that as well as the other thing. He'll fight you. He was always so sure. But if you can get it into his hand, before the end, then I'd like him to have it.",
      bosses("ascendant_spire:_the_command_spire", "Warmarshal Dravin Kell", "Exarch Lucan Thessaly"),
      "I've put a ring round one of the words. He'll see why.",
      "He read it? He read the whole thing?\n\n[She turns it over. There's one line on the back, in a different hand, and it's spelled right.]\n\nWell. There you are, then. That's full marks, and it's thirty years late, and I'd give anything in the world to be able to take it back to him.", None, POOL="parallax"),
    q("snowmaw", "The Ones Still Coming Home", "ev_tm_envoy", "everlook", 60, 2,
      "They come in the night. You leave a fire going at the edge of the trees, and you don't watch, and in the morning there's one more sitting at it. That's how it's done. We've had nineteen. My own cousin's son was the ninth, and he'd forgotten how to hold a spoon.\n\n"
      "There's been nobody at the fire for a week. I went up as far as the ridge, and I could hear the drum. Snowmaw's up again, and he's calling them *back*. Some of them got up from beside us and they went, with their blankets still on. He was a good chief. I hunted with him. It's the sickness that calls them, and it's only borrowing his voice. Make it give that back.",
      bosses("winterfall_deeps", "Grumbar the Rot-Speaker", "High Chieftain Snowmaw"),
      "If you meet one in a blanket, turn him round. They only need to be pointed.",
      "There were *four* this morning! One of them had brought wood for the fire. That's the first thing that you remember, that you ought to bring something.\n\nMy cousin's son has shown them how to hold the spoon. He was very patient. He'd got it upside down, but he was very patient.", None, POOL="spoon"),
    q("takoda_herd", "Where the Herd Goes, Twice", "mj_tf_kodo_herder", "camp_mojache", 60, 3,
      "They stopped going past. The spirit tender heard them every night, the whole herd, away to the west with my grandmother's kodo in front. You could set your sleep by it. Then on the new moon they got as far as the Burial Grounds, and they stopped, and they've been standing there.\n\n"
      "There's somebody collecting again. I know the name for him, and I don't care to say it. He's got a taste for old bones, and he doesn't ask whose they are. The kodos in the pen have all turned to face that way, and they won't eat. They know their aunties. I can't go down there. I'd only shout.",
      bosses("hollow_below:_the_ancient_burial_grounds", "The Bone Collector", "Spiritcaller Yorga"),
      "If you see one at the front with a notch in her horn, get out of her way. She won't stop for you.",
      "I felt it in my feet. I was lying down, and it came up through the ground, all of them at once, and it went on for the longest time.\n\nThe spirit tender says that there was one who turned aside, and came right up to the pen, and looked them all over. She stood there until every one of them had started to eat.", None, POOL="notchhorn"),
    q("zulden_heart", "Who Made It", "pt_sp_works", "shadowprey_village", 60, 2,
      "I've had that heart on my bench ever since you gave it to me. I turned it over and over. The grain runs the wrong way for anything that ever grew. I said that somebody'd made it, and that I'd give a lot to know who.\n\n"
      "It went cold on Sunday. It'd never gone cold before. So I knew that he'd got up without it, the Stonewarden, and he's down there in the Hidden Depths, walking about with a hole in him. I'm a smith. I can't have that. It's bad *work*. You'll have to lay him down again, he won't hold still for me otherwise, and then I'd like to put it back where it goes. I've polished it. I found the maker's mark. It's a thumb.",
      bosses("hollow_below:_the_hidden_depths", "The Crystal Devourer", "Stonewarden Korgath"),
      "I'll come in behind you with my tools. I've only got the one hammer that's good enough.",
      "It went in like a key. It was warm before I'd got my hand out.\n\nHe didn't get up. He only turned his head, and he looked at my hammer, and then he looked at my thumb. I held it up for him. I don't know if it was the right thing to do. I think that he was pleased with the fit.", None, POOL="thumbmark"),
    q("barrow_sheets", "Getting the Sheets to Match", "mg_barrow_warden", "moonglade", 60, 3,
      "We never did get the sheets to match. I've made my peace with it. There were eighteen cots back where they belonged, all in a row, with somebody snoring in each of them, and I'd begun to think that I might ask for a transfer.\n\n"
      "The Night Nurse is up. She's doing her rounds. She goes from cot to cot and she tucks them in, and she tucks them in a little tighter every time, and there's one who's stopped snoring. And that door's back, at the end of the row, where there's never been a door. I've stood in front of it all night with a broom. There's a light under it. Would you go in there, please, and tell her that it's morning?",
      bosses("barrow_dens", "The Night Nurse", "The Door"),
      "They're not to be woken. Whatever you do, do it on tiptoe.",
      "They're all snoring. I never thought I'd be so fond of it. The one on the end sounds like a saw.\n\nI found her list. She'd got every one of them down, and what they were dreaming. The warden's own cot was on there, that's mine, I only ever sleep in it on Thursdays. She'd put, 'Dreams about sheets. Tuck in well.'", None, POOL="tuckedin"),
]

SPOTS, TOPICS, FIGHTS, BOSSES, TUNE, BOSS_TUNE = {}, {}, {}, {}, {}, {}


def _a(k):
    return ("a", k)


def _w(k):
    return ("w", k)


#: three things each, and between the three there's something for the hitters, the casters and the healers or the tanks
def _three(lv, a, b, c):
    return (lv + 4, [a, b, c])


T, C, V, P = "of the Tiger", "of the Champion", "of the Sorcerer", "of the Prophet"
POOLS = {
    "cup": _three(12, ("Cup That Slid", "off_hand", P, None, H), ("Lip-of-the-World Lamp", "main_hand", V, _w("wand"), I), ("As Flat as a Pond", "waist", C, _a("mail"), S)),
    "porchlamp": _three(17, ("Lamp Left On in the Porch", "off_hand", V, None, I), ("Place by the Door", "ring", P, None, H), ("Late to Supper", "feet", T, _a("leather"), A)),
    "lecture": _three(21, ("The Dean's Gray Hat", "head", V, _a("cloth"), I), ("For Whoever Is Next", "off_hand", P, None, H), ("Proctor's Stamp", "main_hand", C, _w("mace_1h"), S)),
    "lunchkey": _three(23, ("Key Nobody's Used", "neck", V, None, I), ("Nine Weeks in a Corridor", "feet", C, _a("mail"), S), ("Lens, Turned Back Up", "off_hand", P, None, H)),
    "ninegauge": _three(23, ("Ifeoma's Level", "two_hand", V, _w("staff"), I), ("Mother Tarn's Wet Hair", "back", P, _a("cloth"), H), ("The Committee's Decision", "ring", T, None, A)),
    "herbean": _three(24, ("Wish the Size of a Bean", "neck", P, None, H), ("A Penny He Turned Over", "ring", C, None, S), ("Small Print", "off_hand", V, None, I)),
    "whoeverdecided": _three(28, ("Thane's Second Seal", "ring", C, None, S), ("Dunmar's Jam Knife", "main_hand", T, _w("dagger"), A), ("Eleven Yards of Ditch", "feet", P, _a("cloth"), H)),
    "aboutthepie": _three(30, ("The Pie, Described", "neck", P, None, H), ("Tally Foreman's Pencil", "main_hand", V, _w("wand"), I), ("Pressed Plate", "chest", C, _a("mail"), S)),
    "bothways": _three(32, ("Stirred Both Ways", "two_hand", V, _w("staff"), I), ("Trowel for a Small Grave", "main_hand", T, _w("dagger"), A), ("Heart, Gone Out", "neck", P, None, H)),
    "bowl": _three(32, ("Bowl on the Map Table", "off_hand", C, _w("shield"), S), ("Three Plums", "neck", P, None, H), ("Grass Standing Up Straight", "feet", T, _a("leather"), A)),
    "landed": _three(36, ("Black, No Sugar", "off_hand", P, None, H), ("Pruitt's Hat, Back on the Hook", "head", V, _a("cloth"), I), ("Hundred and Twelve, With Crew", "ring", C, None, S)),
    "secondhalf": _three(39, ("Second Half of the Tune", "neck", V, None, I), ("Tull's Other Arm", "main_hand", C, _w("mace_1h"), S), ("One Long Breath", "back", P, _a("cloth"), H)),
    "barley": _three(40, ("With Barley", "neck", P, None, H), ("Sergeant's Helmet, Off", "head", C, _a("mail"), S), ("Fetching Boots", "feet", T, _a("leather"), A)),
    "orange": _three(43, ("Color Called Supper", "off_hand", V, None, I), ("Hesper's Good Blanket", "back", P, _a("cloth"), H), ("Stone From Your Left Boot", "ring", T, None, A)),
    "bluebowl2": _three(46, ("Bowl, Blue Enough", "off_hand", P, None, H), ("Turned the Jam Round", "hands", V, _a("cloth"), I), ("Vat Ladle", "main_hand", C, _w("mace_1h"), S)),
    "visitors": _three(50, ("Resting, Has Visitors", "off_hand", V, None, I), ("Splint Off the Good Leg", "legs", C, _a("mail"), S), ("Bunting", "back", T, _a("cloth"), A)),
    "downsix": _three(53, ("Biscuit for a Clerk", "neck", P, None, H), ("Ruled Twice", "main_hand", V, _w("wand"), I), ("Outflow Waders", "feet", C, _a("mail"), S)),
    "featherkeel": _three(58, ("Nine Hundred Feet of Feather", "two_hand", T, _w("polearm"), A), ("A Ten-Year-Old's Plan", "off_hand", V, None, I), ("Stone That Was Told", "chest", C, _a("plate"), S)),
    "burnedbroth": _three(58, ("Burned Is a Flavor", "main_hand", C, _w("mace_1h"), S), ("Bowl on the West Side", "off_hand", P, None, H), ("Smoke in Her Hair", "head", V, _a("cloth"), I)),
    "daisy": _three(59, ("Daisy in a Buttonhole", "neck", P, None, H), ("Aldous's Oiled Spade", "two_hand", C, _w("axe_2h"), S), ("Third Ziggurat's Wick", "ring", V, None, I)),
    "inkcuffs": _three(60, ("Ink on Your Cuffs", "wrist", V, _a("cloth"), I), ("Closed in Red", "off_hand", P, None, H), ("Hale's Empty Chair", "off_hand", C, _w("shield"), S)),
    "hatessoup": _three(60, ("Avary's Knitting", "back", P, _a("cloth"), H), ("Good Sheets", "chest", V, _a("cloth"), I), ("No, I Hate Soup", "ring", T, None, A)),
    "parallax": _three(60, ("Spelled Right", "neck", V, None, I), ("Magister's Red Ring", "ring", P, None, H), ("Right Hand's Gauntlets", "hands", C, _a("plate"), S)),
    "spoon": _three(60, ("Spoon, Upside Down", "main_hand", T, _w("dagger"), A), ("Blanket That Came Back", "back", P, _a("cloth"), H), ("Snowmaw's Own Voice", "neck", C, None, S)),
    "notchhorn": _three(60, ("Notched Horn", "head", C, _a("mail"), S), ("Felt in Your Feet", "feet", T, _a("leather"), A), ("Somebody's Auntie", "neck", P, None, H)),
    "thumbmark": _three(60, ("Maker's Thumb", "ring", C, None, S), ("The Only Hammer That's Good Enough", "main_hand", C, _w("mace_1h"), S), ("Grain Runs the Wrong Way", "off_hand", V, None, I)),
    "tuckedin": _three(60, ("Unmatched Sheet", "chest", P, _a("cloth"), H), ("Warden's Broom", "two_hand", V, _w("staff"), I), ("Tiptoe", "feet", T, _a("leather"), A)),
}
