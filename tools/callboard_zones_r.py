"""
Callboard dailies, batch R: Thunvald's far north (tools/callboard_zones_n.py has the short hands).
Sotviken and Hjarteslag.

They're written so that they're true before and after each country's story, and none of them says how it comes out. Nobody in Lysby says that
anything's running low, and nobody in Ankerfast says what the hills are.
"""
from tools.callboard_content import ZONES
from tools.callboard_zones_n import _ODD, page

_ODD.update({"Lamplight Watchman": "Lamplight Watchmen", "Cloudveil Jelly": "Cloudveil Jellies", "Loose Thunder": "claps of Loose Thunder"})

# =====================================================================================================================
# SOTVIKEN
# =====================================================================================================================
kills, run, gather, wanted = page("cb_sot_", "Sotviken")
ZONES["sotviken"] = dict(name="Sotviken", sets=[
    [
        wanted("fatwing", "Wanted: Old Fatwing",
               "There's gravy on it, and there's half of a very large footprint: that's the third weathercock he's sat on this year. He's up there now. I can see his behind. I've got a tray of pies to get across the square, and I've been standing in this doorway since eleven, and every time that I put my foot out I can hear him *shuffle*. Signed, Magda Warm-Windows, the Lantern.",
               "Old Fatwing", "on the Tenter Fields", "Bring some friends, and spread out. He can only land on one of you.",
               "I got the whole tray across, and I didn't run, I *strolled*. There's a large pouch under the board, and there's a pie on top of it."),
        kills("quay_night", "Things That Come Up the Side",
              "It's in chalk, on the back of a slate, and there's a tally down the edge: they climb up out of the cloud when the big ships have gone out, and they go through the ropes. I've had four moorings cut this week. The gulls come down after them to see what's dropped, and then it's a riot. I can't count barrels in a riot. Signed, Johanna Counts-Them-In, the White Basin.",
              [("Quay Reaver", 7, "round the White Basin"), ("Harvest Gull", 5, "over the White Basin"), ("Hunting Hook", 2, "on the Ropewalk"), ("Rosehorn Hare", 2, "on the Lamp Road")],
              "Stay away from the edge when they've got hold of something, because they'll pull.", "There were four ships in, and there were four ships still there this morning. I've marked you up. Marks are under the board."),
        kills("wander_off", "They've Been at the Washing",
              "It's written on a seed packet, and there's a petal stuck to it that's got teeth marks round the edge: I've got fourteen beds, and three of them have gone for a walk. They don't mean it. They only want something to climb. But there's a lady on Weavers' Street who's had one in her *bath*. The hares go in after they've gone, and they eat the roots. Signed, Mathilde Thorn-Tamer, the Red Gardens.",
              [("Bloodrose Walker", 7, "in the Red Gardens"), ("Rosehorn Hare", 5, "in the Red Gardens"), ("Harvest Gull", 2, "over the Lamp Road"), ("Renderer's Hound", 2, "by the Sweepings")],
              "Cut them low, and they'll come up again nicely in the spring.", "They've all stopped where I've put them, and there's one that's pretending that it never went. Marks are under the board, and mind the thorns."),
        gather("clean_feather", "It Wants a Good Stiff Quill",
               "It's in the most beautiful hand you've ever seen, and there's a blot right in the middle: I write all of the invitations. I do the menus. I'd a pen that I'd had since I was a girl, and I leaned on it. There's nothing that'll take a point like a gull's wing feather, one of the long ones from the front. They won't part with it. Signed, Augusta Good-Evening, Lysby.",
               6, "Long Gull Quill", "Long Gull Quills from Harvest Gulls", "It's as long as you are, and it's white right up to the tip.", ["Harvest Gull"],
               "The long ones are at the front of the wing. The ones at the back are only for show.", "Look at that! Look at the *tail* on that G! I've written you a thank-you. It's the envelope under the board, with the marks in it."),
        run("three_views", "What Do You Look At?",
            "There's soot all round the outside, and somebody's drawn a small ladder in one corner: I'm always up close to things. I only ever see them from about a foot away. I'd like to know what it's like for somebody who's just out for a walk. Would you go and stand in these, and look at whatever you'd look at, and come and tell me what it was? Signed, Ebba Lights-the-Way, Lysby.",
            [("The Lamp Road", "Look at whatever you like on the Lamp Road"), ("The Red Gardens", "Look at whatever you like in the Red Gardens"), ("The Old Slip", "Look at whatever you like at the Old Slip")],
            "You mustn't try to pick a good one. It's got to be what you really looked at.", "You looked at the *moss*? I've never seen any moss! I'm going down there tomorrow. Marks are under the board."),
    ],
    [
        wanted("first_rose", "Wanted: The First Rose",
               "It smells wonderful, and you've read it twice before you notice: she's the oldest thing in the garden, and she's got very set in her ways. She's got a tendril round the gatepost. She's got another one round the gate. I went to cut her back in the spring, and she took the shears off me and she put them in a tree. I can't reach them. Signed, Mathilde Thorn-Tamer, the Red Gardens.",
               "The First Rose", "in the Red Gardens", "Go in a group, and don't any of you stop to smell anything.",
               "She's gone right down to the root, and she's sulking. She'll be up again. I've got my shears back! There's a large pouch under the board."),
        kills("rock_clear", "I Can't Teach With Those About",
              "The writing's gone right off the edge of the page and on to the board: I've got a dozen youngsters who come up here to throw. There's a lot of old iron up on that rock that's got ideas of its own. It comes swinging in at head height, and it's *their* head height, and that's a good deal higher than yours. I'd like to get through one morning with nobody ducking. Signed, Birger Threw-the-Ninth, the Throwers' Rock.",
              [("Hunting Hook", 8, "on the Throwers' Rock"), ("Bloodrose Walker", 3, "in the Red Gardens"), ("Harvest Gull", 3, "over the Tenter Fields"), ("Lamplight Watchman", 2, "on the Ropewalk")],
              "Step inside of the swing. It's got nothing to hit you with, in there.", "We had the whole morning, and there was only the one bruise, and that was mine. Marks are under the board."),
        kills("ash_dogs", "Who Let the Dogs Out?",
              "It's a big plain hand, and there's a paw print burned into one corner: they're off the Works, and they were good dogs. They got into something that they shouldn't have. Now they're out on the heaps all night, setting fire to things, and they've had my broom. I've only got the three streets left to do, and I can hear them round the next corner. Signed, Emil Up-Before-Everybody, the Sweepings.",
              [("Renderer's Hound", 8, "at the Try-Works and the Sweepings"), ("Bloodrose Walker", 3, "by the Sweepings"), ("Quay Reaver", 3, "on the Tenter Fields"), ("Rosehorn Hare", 2, "on the Lamp Road")],
              "They go for a broom. You could throw them a broom.", "I did all nine streets, and I was home by six, and I *slept*. Marks are under the board, and I've swept round it."),
        gather("tenter_claw", "They're Better Than the Pegs",
               "It's silver, this one, and it keeps trying to come off the board: I use pegs, and the reavers bite them through. So I had a good look at what they bite them through *with*. It's as long as my arm, and it's got a hook on the end of it, and it never slips. If I pegged the cloth down with those then I'd like to see one of them try it. Signed, Klara Stretches-the-Sky, the Tenter Fields.",
               6, "Quay Reaver Pincer", "Quay Reaver Pincers from Quay Reavers", "It's blue on the outside, and it's shut tight.", ["Quay Reaver"],
               "Get the big one, off the right-hand side. The left one's only for eating soup.", "One of them came up last night, and it saw what I'd got the cloth pinned with, and it went straight back down. Marks are under the board, and hold on to it."),
        run("half_a_mile", "What's at the Other End?",
            "It starts very neatly at the top and it gets farther and farther away from you: I go backward for a living. I've told a good many people what's behind them, and nobody's ever told me what's behind *me*. I'd like it if somebody would walk it the right way round. Go from the one end to the other, and out as far as the Slip. I'd like to hear about it in order. Signed, Ulrik Walks-Backward, the Ropewalk.",
            [("The Throwers' Rock", "Start from the Throwers' Rock"), ("The Ropewalk", "Walk along the Ropewalk"), ("The Old Slip", "Finish up at the Old Slip")],
            "Don't you run it. I'll know if you've missed anything, I can hear it in your voice.", "There's a *bench*? How long has there been a bench? I must've gone past that bench ten thousand times. Marks are under the board, on your left. I mean on your right."),
    ],
    [
        wanted("ghost_ship", "Wanted: The Ghost Skimmer",
               "There's frost on it, and it's the middle of the day: it doesn't answer a hail. It's got a bell on it that rings by itself. It came in alongside the Red Widow last night, and it gave her a shove, and it went off into the white again, and there was nobody at the tiller. I don't mind a wreck. I mind one that *steers*. Signed, Johanna Counts-Them-In, the White Basin.",
               "The Ghost Skimmer", "in the White Basin", "You'll want five of you, and warm gloves.",
               "The bell's stopped. I've been listening out for it all evening, and I nearly miss it. There's a large pouch under the board."),
        kills("password", "What's the Word Tonight?",
              "It's been written by somebody who's got very cross: I live here! I've lived here for fifty years! I went out in my slippers to put the cat out, and there was a great tall lad with a shield, and he said, 'Halt in the name of the Light.' I said, 'I'm in my *nightgown*.' And the hooks were coming down the street after the pair of us. He didn't have an answer for that. Signed, Frida Two-Doors-Down, Lysby.",
              [("Lamplight Watchman", 7, "on the Ropewalk and at the Try-Works"), ("Hunting Hook", 5, "on the Ropewalk"), ("Quay Reaver", 2, "round the White Basin"), ("Harvest Gull", 2, "over the White Basin")],
              "If one of them asks you for the word, it's 'cat.' I've made up my mind.", "I walked to the end of the road and back in my slippers, and there wasn't a soul. The cat's still out. Marks are under the board."),
        kills("lamp_road_hares", "They've Got Up on Their Hind Legs",
              "It's a trader's hand, quick and slanted, and there's a hoof mark through the date: it's the last mile that does it. You've come all the way up from Nordglim, and you can see the lights, and you've got your song ready. Then there's a hare in the road that's as tall as your horse, and it's got *roses* on it. I've lost a wheel and a whole crate of buttons. Signed, Ragna Button-Cart, the Lamp Road.",
              [("Rosehorn Hare", 9, "on the Lamp Road"), ("Harvest Gull", 4, "over the Lamp Road"), ("Renderer's Hound", 2, "at the Try-Works"), ("Bloodrose Walker", 1, "that's got as far as the road")],
              "They jump before they gore. You've got about as long as it takes to say 'Oh.'", "I came down that hill at a trot with my hat on the back of my head, and I did all of the verses. Marks are under the board, and have a button."),
        gather("hook_ring", "A Good Bit of Iron Going to Waste",
               "There's a black thumbprint, and a scorch, and a very small drawing of a gate: I'm making something that isn't sharp. I've not done it before. It's a gate for the gardens, and I'd like it to have a bit of a curl to it. There's good iron in those hooks. I made it, so I ought to know. I only want the shank, you can leave the rest up there for the rust. Signed, Brita Barb-Setter, Lysby.",
               6, "Straight Iron Shank", "Straight Iron Shanks from Hunting Hooks", "It's got a maker's mark on it, and there's not a speck of rust.", ["Hunting Hook"],
               "Wait until it's stopped moving. Then wait a bit more.", "I've put a bird on the top of it. I don't know what came over me. Marks are under the board, go and have a look at the gate."),
        run("professional_interest", "A Matter of Professional Interest",
            "It's an old-fashioned hand, very upright, and the ink's gone brown already: I kept a light, in life. I'm told that my opinion of the arrangements here would be valued. I find that my knees aren't what they were, and they weren't my knees to begin with. I'd be obliged if you'd go and stand in each of these after dusk, and tell me if you could find your way *home* from it. Signed, Alaric Dimwell, Lysby.",
            [("The White Basin", "See if you could find your way home from the White Basin"), ("The Throwers' Rock", "See if you could find your way home from the Throwers' Rock"), ("The Tenter Fields", "See if you could find your way home from the Tenter Fields")],
            "Take your time. One always knows straight away, but one ought to look.", "I see, yes. That's rather what I'd thought. I've made a note of it. Marks are under the board, and good night to you."),
    ],
])

# =====================================================================================================================
# HJARTESLAG
# =====================================================================================================================
kills, run, gather, wanted = page("cb_hja_", "Hjarteslag")
ZONES["hjarteslag"] = dict(name="Hjarteslag", sets=[
    [
        wanted("skarvind", "Wanted: Skarvind",
               "One corner's missing, and there's a hole through the rest of it as wide as a talon: he's had the sign off my roof. It was a good sign. It had a barrel on it, and a bit of lightning, and my mother painted it. He's sitting up on the high wind with it in his claws, and he's *looking* at it. I think that he thinks it's a picture of him. Signed, Gyda Thunder-in-the-Cellar, Ankerfast.",
               "Skarvind", "over the Rib Road", "Get some friends together, and leave anything that's made of iron at home. No, bring your swords. I don't know.",
               "He dropped it! It's only got the one dent, and it's given the barrel a bit of character. There's a large pouch under the board."),
        kills("links_walk", "I'd Like to Get to the End of It",
              "There are two hundred and forty small ticks down the side, and they stop at ninety-one: I walk it there and I walk it back. That's the job. It's a good job. But there are long pale things hanging off the south side by their teeth, and they let go when you're over them. I've got to ninety-one, three days running, and I've had to turn round. Signed, Grim Two-Hundred-and-Forty, the Great Links.",
              [("Sky Lamprey", 7, "on the Great Links"), ("Pearl Ray", 4, "over the Pale Downs"), ("Lantern Mite", 3, "on the Gold Meres"), ("Chainguard", 2, "on the Great Links")],
              "Tap it with your heel as you go. If it goes 'tunk' then there's something hanging on it.", "Two hundred and forty, and back again, and they're all sound. Marks are under the board, next to ninety-two."),
        kills("reef_mites", "Something's Eating the Lights",
              "It's been written by the light of something blue: there's a bit of the reef that used to come on first. I'd set my supper by it. I went over to look, and it's been chewed right down, and there were six of them sitting in a ring with their mouths going. They're ever so pretty. I wish that they'd be pretty somewhere *else*. Signed, Ylfa Barefoot-on-the-Reef, the Lantern Reef.",
              [("Lantern Mite", 8, "on the Lantern Reef"), ("Cloudveil Jelly", 4, "on the Lantern Reef"), ("Pearl Ray", 3, "over the Breathing Hill"), ("Sky Lamprey", 1, "too near the reef")],
              "If you take your shoes off then you can feel which way they've gone.", "It came on, right on time! I'd not even got the pan hot. Marks are under the board, and they glow a bit."),
        gather("ray_barb", "I Want One That Won't Snap",
               "It's greasy, and you can see right through it to the notice underneath: I put a new pin in the winch every month, and every month it goes. I've tried oak, and I've tried iron. Then I sat down on one of these by mistake. I'm not going to tell you where it went in. It took two people to get it out, and it hadn't got a mark on it. Signed, Kolbein Grease-and-Rope, Ankerfast.",
               6, "Pearl Ray Tail-Barb", "Pearl Ray Tail-Barbs from Pearl Rays", "It's white and it's as hard as a nail, and it bends without breaking.", ["Pearl Ray"],
               "They come out of the sun at you. Stand with your back to it.", "I've had that winch going all day, and there's not been a squeak out of it. Marks are under the board. I'd put them in your pocket, and not your back pocket."),
        run("soft_walk", "Would You Look In on Three Places?",
            "It's a gentle sort of a hand, and it's been held down by a smooth white stone: I can't get about as I used to, and I like to know how everywhere's getting on. You needn't bring me anything back. You only need to stand there for the length of a slow breath, and listen, and then come away again quietly. Put your feet down as if somebody's asleep. Signed, Old Honu Cloudhoof, the Gold Meres.",
            [("The Breathing Hill", "Listen for a while on the Breathing Hill"), ("The Rib Road", "Listen for a while on the Rib Road"), ("The Sleeping Fin", "Listen for a while on the Sleeping Fin")],
            "There's no hurry. There's never been any hurry about it.", "Yes, that's how it sounded to me, too. Thank you, little one. Marks are under the board. I've put a stone on them."),
    ],
    [
        wanted("barnacleback", "Wanted: Old Barnacleback",
               "It's gone stiff with salt, and somebody's drawn a crab on it, and they've run out of paper for the claws: I had a picnic on him. It was a very nice spot, with a view. I'd got the cloth down, and I'd got the eggs out, and then the whole hill stood up. I was on it for half a mile. I've still got the eggs. Signed, Ylfa Barefoot-on-the-Reef, the Lantern Reef.",
               "Old Barnacleback", "on the Lantern Reef", "Get a good strong group, and give the ground a kick before you sit on it.",
               "I've been back, and I put my cloth down, and it *stayed* down. There's a large pouch under the board, and there's an egg."),
        kills("thunder_loose", "It Got Into the Choir Stalls",
              "There's a number at the start of every line, and none of them are in the right order: we sing the count at dusk, and we like it to be quiet. There's thunder that's come loose, and it walks about up there on two legs, and it's got no idea of *time*. It comes in on the wrong beat. It did it all the way through the evening office, and the young ones got the giggles. Signed, Sister Eirun of the Count, the Drumfield.",
              [("Loose Thunder", 8, "on the Drumfield"), ("Chainguard", 3, "on the Drumfield"), ("Sky Lamprey", 3, "on the Rib Road"), ("Pearl Ray", 2, "over the Rib Road")],
              "Take your buckles off. It'll go for the buckles.", "It was quiet tonight, and we got to the end of it, and we all came in together. Marks are under the board. There are more than two of them. I've not counted."),
        kills("downs_grazing", "They Won't Leave the Downs Alone",
              "It's been signed at the bottom by eleven people, and one of them's a horse: there's a bit of good grass on the Pale Downs, and we take the ponies over on a fine day. The lampreys used to stay on the underneath. They come right up on top, now, and they're as long as a cart, and they've been after the *ponies*. Signed, Ingrid Rides-Across, Ankerfast.",
              [("Sky Lamprey", 6, "on the Pale Downs"), ("Pearl Ray", 5, "over the Pale Downs"), ("Cloudveil Jelly", 3, "on the Breathing Hill"), ("Lantern Mite", 2, "by the Gold Meres")],
              "They don't like it if you stamp. The ponies worked that out.", "They were out until sundown, and they rolled. You've never seen anybody roll like it. Marks are under the board, and one of them's been licked."),
        gather("jelly_water", "It's for Burns",
               "It's a priest's hand, and there's a small damp ring on it that's still cold: people come to us with all kinds of hurts, and there's a lot of lightning about up here. There's a water that you get out of a jelly's bell. It's as clear as glass, and it takes the sting out before you've finished saying 'ouch.' We never have enough of it. Signed, Saelith Dawnmender, the Quiet Camp.",
               6, "Flask of Bell-Water", "Flasks of Bell-Water from Cloudveil Jellies", "It's so cold that the flask's got frost on it.", ["Cloudveil Jelly"],
               "Hold the flask underneath, and tip the jelly, and don't put your fingers in.", "There was a Chainguard in here with both of his hands burned, and he's gone off *whistling*. Marks are under the board, and thank you."),
        run("best_updraft", "Rate My Updrafts",
            "There's a graph on it, and there's a coffee ring that's been labeled as if it's part of the graph: it's for science! I've got a chart of every good place to fall off, and it's only got my scores on it, so it isn't rigorous. I need an independent faller. You don't have to jump. You've just got to stand there with your arms out and see how it makes you *feel*. Signed, Pip Fizzlewind, the Sleeping Fin.",
            [("The Lantern Reef", "Put your arms out on the Lantern Reef"), ("The Sleeping Fin", "Put your arms out on the Sleeping Fin"), ("The Great Links", "Put your arms out on the Great Links")],
            "It's marks out of ten! You can use half marks, but you've got to have a reason!", "You gave the Links a *seven*? I gave the Links a seven! That means it's reproducible! Marks are under the board. I mean the other sort of marks."),
    ],
    [
        wanted("aurelisk", "Wanted: Aurelisk, the Golden Ray",
               "It's got a good many crossings out, and there's a blot at the end that might not be ink: I don't want her hurt. I want to say that first. She's gold, and she's got a whole storm stuck in her, and it makes her mean. It comes back whenever there's a lot of lightning about. If you can knock it out of her then she's herself again for days. Signed, Pip Fizzlewind, the Sleeping Fin.",
               "Aurelisk, the Golden Ray", "by the Sleeping Fin", "Take a group, and stop as soon as she blinks. *Please* stop as soon as she blinks.",
               "She did a roll! She did it right over my head, she got my hat! There's a large pouch under the board, from both of us."),
        kills("cut_road", "They Take Up the Whole Path",
              "It's red at the edges, and you'd rather not think about it: I've got to get a cart from the Cut to the Links every day, and there's the one path. They come off shift, and they walk eight abreast, and they've still got the knives on. If you say, 'Excuse me,' then they hear, 'Come here.' There's a Chainguard at each end who thinks that it's funny. Signed, Asmund Push-Cart, the Red Cut.",
              [("Red Cutter", 8, "at the Red Cut"), ("Chainguard", 4, "at the Red Cut and on the Great Links"), ("Lantern Mite", 2, "on the Gold Meres"), ("Cloudveil Jelly", 2, "on the Breathing Hill")],
              "They swing low. You're about the right height to go under it.", "I went straight down the middle, and I rang my bell. I've had that bell for a year, and I'd never *rung* it. Marks are under the board."),
        kills("fin_landing", "Clear the Landing Strip",
              "Somebody's done a diagram, with arrows, and a small stick person with her arms up: I come in from the left, and I touch down by the sock, and I've got to have forty yards. There are jellies on thirty of them. I hit one on Friday, and I couldn't feel my nose until Sunday. The rays think it's a game, so they join in. Signed, Pip Fizzlewind, the Sleeping Fin.",
              [("Cloudveil Jelly", 8, "on the Sleeping Fin"), ("Pearl Ray", 5, "over the Sleeping Fin"), ("Sky Lamprey", 2, "on the Rib Road"), ("Loose Thunder", 1, "that's wandered off the Drumfield")],
              "They drift with the wind, so start at the end that it's coming from!", "I came in, and I touched down by the sock, and I *stopped*! I've never stopped before! Marks are under the board, by the arrow."),
        gather("thunder_flake", "I've Run Out of Lightning",
               "The paper's gone brown in the shape of a hammer: I use it at the forge, and I've been getting it off the roof. It's a poor sort of lightning. It's all been used. There's that loose thunder up on the Drumfield, and when you knock it down it leaves a flake behind, as white as a tooth, and it's *fresh*. One of those would close me a link by itself. Signed, Hervor, the forge, Ankerfast.",
               6, "Flake of Fresh Thunder", "Flakes of Fresh Thunder from Loose Thunder", "It's white, and it's heavy for its size, and it grumbles.", ["Loose Thunder"],
               "Use the tongs. If you haven't got any tongs then I'd not bother coming.", "One tap, and it closed like an eye! I've not had a weld like that since I was a girl. Marks are under the board, and they're warm."),
        run("honest_rock", "Is It Rock, or Is It No'?",
            "There's a wee sketch o' a hammer, an' it's been crossed oot: I'm a geologist, an' I'm havin' a crisis. I need tae ken what's stone up here an' what isnae, an' I cannae trust ma own judgment. Would ye go tae each o' these, an' knock on the ground wi' yer knuckles, an' tell me if it says 'tock'? If it says anythin' else then I dinnae want tae know. Signed, Durgan Scutestone, the Rib Road.",
            [("The Drumfield", "Knock on the ground at the Drumfield"), ("The Rib Road", "Knock on the ground on the Rib Road"), ("The Pale Downs", "Knock on the ground on the Pale Downs")],
            "Do it gently, mind. Ye'd no' like it if somebody did it tae you.", "It said *what*? Aye, that's what I got, an' all. Marks are under the board. I'm goin' tae have a wee lie-down."),
    ],
])
