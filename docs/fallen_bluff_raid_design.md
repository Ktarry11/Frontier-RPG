# The Fallen Bluff: the raid design

Kyle, 23 Dec 2026: "then we need 100/10 peak raid design bro! No half ass boring shit".

**Status: a design for Kyle to read. Nothing here is built.** Mulgore is the place he said to talk through first ("Do
not just assume, we will talk....especially with this"), so building starts when he's happy with it.

**Second version, the same day.** The first one built whole fights out of a trick. Kyle: "Some of the fallen bluff
abilities feel a bit off. Like the healing killing, or healing to damage etc. A small section, sure. But not a whole
fight etc. Gimmicks are fun in small phases. Like a phase where we must do x or y, not a whole fight like that." Every
boss below is now a proper fight first, with its trick kept to a short phase.

**Third version, that evening.** Kyle: "But what do these abilities do ... But damage? Heal? ... Needs more....something
concrete", and "Keep in mind this is scaled for peak T1 raiding. The players should have ilvl 69-75 gear." So every
ability has its numbers, under **What everything does**. The other three raids and the leviathans have been remade first
(`docs/raid_standard.md`), and this one's set as a step above them.

## What's already settled (Kyle's calls, not up for redesign)

- Fourteen bosses for a party of five: Hunter Rise 3, Spirit Rise 3, Elder Rise 3, Central 5. Cairne is last, and only
  once the other thirteen are dead.
- Weekly lockout, wipes keep progress, trash between bosses with its own drops.
- Three items a boss at item level 75. Cairne drops 78. Six-piece tokens from Cairne, the Hunter Rise's last boss and
  the Spirit Rise's last boss.
- The horn Torvah gives you opens it. The dead keep rising, so it's never over.
- The mesas are gone. You fight on bluffs the demons raised in their place.
- All fourteen bosses are already drawn (`assets/creatures/fb_*`), Cairne in four forms.

## The bar

**The fight comes first.** You play your class. The tank tanks, the healer heals, the damage does damage, and the boss
hits hard enough, in enough different ways, that doing it well is the challenge.

**The gimmick is a phase.** Each boss has one short stretch, two to four turns, once or twice in the fight, where you
have to do one particular thing. It's warned, it's clear, and then the fight goes on. All of a boss's gimmick turns
together are about a quarter of the fight at most.

**Nobody's job gets taken off them.** A phase can ask you for something extra. It can't leave a healer unable to heal or
a class unable to play for more than a turn or two.

And from the audits: the answer isn't something you'd have done anyway, missing it hurts the party and not one person,
and every class can take part whatever school it uses.

## The shape of the raid

You come up on the broken lifts, at night, with the black sun straight overhead. **The Lift-Warden** is waiting at the
top. Kill it and three bridges open, one to each rise, and you can take them in any order. When all three are quiet the
stair to **the High Rise** opens: the Totem, the Butcher and the Mother of Hooks. After them there's one door left.

**The order you choose matters.** The eclipse feeds whatever is still standing. The rise you leave until last is
**Darkened**: its three bosses hit harder and use their phase once more (Neyani's still only happens once), and each
drops one more item for it. Every week you decide
which three you want to fight at their worst, and the extra loot is the same whichever you pick, so nobody is punished
for choosing.

| Map | What makes it worth walking into |
|---|---|
| **The Landing** | The lift platform hanging off its last two chains, with all of Mulgore dark below you. The three bridges leave from here |
| **The Hunter Rise** | A hunting ground where you're the game. Trophies on every post, and the later ones have your kind of armour on |
| **The Spirit Rise** | The Pools of Vision underneath, drained. You walk along the bottom of them, past where the water used to be |
| **The Elder Rise** | One dead tree has grown through every lodge on the rise. You go in at its roots and come out in its crown |
| **The High Rise** | The old great lodge, turned inside out: the hides are on the outside, the beams curve in like ribs |
| **The Black Sun** | One round of rock and nothing else. No walls, no trash. The sun is close enough to touch |

---

**How to read the numbers.** At item level 75 a tank has about 27,000 health and everybody else about 12,000 to 14,000. Bracing
halves a warned hit. Every boss also swings at the tank every turn. They're starting points: the sims set the real ones,
the way they did for the other three raids.

# THE LANDING

## 1. The Lift-Warden
*A dead kodo with the great elevator's cage grown into its back.*

- **The fight.** A big, honest opener. Gore is the tank hit, warned a turn ahead. Stampede runs through the front row.
  The dead in the cage throw hooks at the back row, and every hook left in somebody bleeds until it's cleansed or healed
  through.
- **The phase: Going Up** (at two thirds and at one third, three turns each). It scoops two of you into the cage. Up
  there you break the chain before it reaches the top. The other three hold the kodo. Then everyone's back down.
- **The end.** The cage is torn loose and swings over the whole party every third turn.

**What everything does.** Health about 480,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Gore | Every 4 turns, 17,000 to the tank, warned 2 turns ahead | A defensive or a shield halves it |
| Stampede | Every 5 turns, 9,000 to the front row, warned | Brace |
| Cage Hooks | Every 4 turns, a bleed on somebody in the back row: 900 a turn, stacks to 4 | Cleanse it |
| Swinging Cage | Below 33%, every 3 turns, 28,000 split across everyone | Every defensive used makes it smaller |
| **Going Up** | At 66% and 33%, 3 turns. Two of you break a chain with 24,000 health | Win: 30% more damage taken for 2 turns. Lose: 10,000 to the two in the cage |

---

# THE HUNTER RISE

## 2. The Hungering Pack
*Wolves, kodo and plainstriders grown into one animal.*

- **The fight.** Three heads worth fearing, each with its own turn: the Wolf goes for whoever's weakest, the Kodo
  tramples the front row, the Lion pounces on the back row and bleeds them. Blood Frenzy builds the longer it goes.
- **The phase: The Kill** (at half, three turns). It drags somebody down and starts to feed. Everyone hits the head
  that's holding them until it lets go.
- **The end.** The head you hit most is dead. The other two share its turns, so the last quarter is quicker, and it's a
  little different depending on which one you took.

**What everything does.** Health about 520,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Wolf | Every 5 turns, 8,000 to whoever has the least health, double under half health | Keep everyone up |
| Kodo | Every 5 turns, 9,000 to the front row, warned | Brace |
| Lion | Every 4 turns, 5,000 to one person in the back row and a bleed for 900 a turn | Cleanse it |
| Blood Frenzy | 5% more damage every 3 turns, up to 40% | Finish it |
| **The Kill** | At 50%, 3 turns. Holds one person and does 4,000 a turn to them | Do 26,000 to the head that has them |

## 3. Skorrag the Tanner
*A thin demon in a coat of other people's hides.*

- **The fight.** Fast and nasty. Flensing Knife stacks a wound on the tank that takes armour off with every cut, so
  somebody has to help. He throws tanning acid down a row, and hangs a hook on the healer that has to come off.
- **The phase: Measured For It** (twice, three turns each). He takes one person's hide and wears it, and he's much
  harder to hurt while he does. Tear it off him. He goes for whoever had the last shield or guard on them, so a sharp
  group can choose who.
- **The end.** He stops being careful. The knives come out in both hands and the wounds stack twice as fast.

**What everything does.** Health about 460,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Flensing Knife | Every 2 turns, 5% of the tank's armor off, up to 8 times. At 8 he hits for 20,000 | Somebody else shields or guards the tank |
| Tanning Acid | Every 5 turns, 8,500 to a row, warned | Brace |
| Hide Hook | Every 6 turns, on the healer: 1,000 a turn and 40% less haste | Dispel it |
| **Measured For It** | At 66% and 33%, 3 turns. He takes 80% less damage inside a hide with 32,000 health | Win: 30% more damage taken for 2 turns. Lose: whoever's hide it is loses a fifth of their health for the fight |

## 4. Nahari, the Huntress Who Rises *(the token: legs)*
*She's been killed a hundred times and she's sick of it.*

- **The fight.** A duel with a hunter. Aimed shots, warned, at one person at a time. Snares that hold somebody for a turn
  unless they're freed. Two hounds that have to be picked up by the tank before they reach the healer. She marks one of
  you, and everything she does hurts them more until the mark moves.
- **She gets up.** Twice in the fight she dies. Two turns later she's back at part health with something new: first the
  hounds, then the knife.
- **The phase: Remembers You** (each time she gets up, three turns). She hunts whoever landed the killing blow, and
  only them. Keep that person alive and she loses the scent. So it's worth thinking about who finishes her.
- **The end.** The third time she stays down, and she thanks whoever did it.

**What everything does.** Health about 420,000, then 40% of it twice.

| Ability | What it does | What you do about it |
|---|---|---|
| Aimed Shot | Every 3 turns, 9,500 to one person, warned | Brace |
| Snare | Every 6 turns, holds somebody for 1 turn | Dispel it |
| Two Hounds | 30,000 health each, 3,000 a turn to whoever they're on | Taunt them |
| Hunter's Mark | One person takes 25% more damage. It moves every 4 turns | Shield whoever has it |
| **Remembers You** | 3 turns after she gets up, 6,000 a turn to whoever killed her | Keep them alive and she takes 30% more damage for 2 turns |

---

# THE SPIRIT RISE

## 5. Oroken, the Strung Shaman
*Hung in the air on chains from four totems.*

- **The fight.** A shaman gone wrong, and the raid's caster fight. Chain lightning that jumps along a row. A Healing Rain
  on himself that has to be interrupted. A shock on the tank. One of the four totems wakes at a time and changes what he
  leans on: fire burns, water slows, earth hits like a truck, air speeds him up. Kill the totem and it stops.
- **The phase: The World Turned Over** (once, at half, two turns). The totems tip, and for two turns **healing him hurts
  him.** That's all it does. Your own heals still work on your friends, and your damage still works on him. It's a burst
  window with the healer invited: one big heal thrown at the boss, or two, and then it's back to normal.
- **The end.** The last two totems wake together.

**What everything does.** Health about 500,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Chain Lightning | Every 4 turns, 8,500 to one person, then half to the next in the row, then half again | Brace |
| Healing Rain | Every 6 turns, a 2-turn cast. Heals him 5% | Interrupt it |
| Earth Shock | Every 4 turns, 16,000 to the tank, warned | A defensive |
| Four totems | One wakes every 6 turns, 25,000 health. Fire: 900 a turn to everyone. Water: 30% less haste. Earth: he hits 25% harder. Air: he acts faster | Kill it |
| **The World Turned Over** | At 50%, 2 turns. Healing done to him hits him for double. Nothing else changes | A bonus. There's no price for skipping it |

## 6. The Vision-Drinker
*It drank the Pools of Vision, and it hasn't stopped seeing.*

- **The fight.** Gross and heavy. Gaze sweeps a row, warned, and stuns whoever isn't braced for it. Eyes drop off it and
  float round the party, each one casting until it's popped. It drinks from somebody's mana or strength, and that has to
  be dispelled.
- **The phase: It's Already Seen This** (twice, one round each). It says what each of you is about to do. Do something
  else for that one turn. Everyone who does breaks an eye and it takes more damage for a while. Everyone who doesn't
  feeds a blast on the party. One turn of thinking, and you're back to playing.
- **The end.** Every eye opens at once and the Gaze comes every other turn.

**What everything does.** Health about 560,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Gaze | Every 5 turns, 8,000 to a row and a 1-turn stun, warned | Bracing stops the stun |
| Loose Eyes | Two every 6 turns, 14,000 health, 2,000 a turn each | Pop them |
| Long Drink | Every 5 turns, takes 15% of somebody's mana, or their strength | Dispel it |
| **It's Already Seen This** | At 66% and 33%, 1 round. It names a move for each of you | Each one who does something else: 8% more damage taken for 3 turns. Each one who doesn't: 2,500 to everyone |

## 7. The Mourning Mother *(the token: feet)*
*She's crying. She has a great many arms, and she only wants to hold you.*

- **The fight.** The raid's healing fight. Her weeping hurts everyone a little, every turn, and it grows. She slams with
  the big arms, and the tank has to be ready. Hands come up out of the ground and hold people, and a hand is something
  you can kill. The dead she's kept come out of her cloak in pairs.
- **The phase: Come Here** (twice, three turns each). She pulls one person inside the cloak. In there it's one enemy, on
  your own, built so any class can beat it, healers and tanks included. Win and she's hurt by it. The four outside keep
  going a man down.
- **The end.** She stops weeping, and every hand comes out at once.

**What everything does.** Health about 580,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Weeping | Every turn, 700 to everyone, and 70 more each turn | Coming Here resets it |
| Great Arms | Every 4 turns, 18,000 to the tank, warned | A defensive |
| Hands | Every 6 turns, hold 2 people. 13,000 health each | Kill the hand |
| The Kept | Two dead every 8 turns, 25,000 health | Kill them |
| **Come Here** | At 66% and 33%, 3 turns. One person alone against one enemy worth three of their own best hits | Win: 6% of her health gone and Weeping starts again. Lose: 9,000 to them |

---

# THE ELDER RISE

## 8. The Choir of Elders
*Four old druids in one robe.*

- **The fight.** Four heads and four kinds of trouble: one throws moonfire, one roots people, one mends the rest, one
  claws the tank. It's about interrupts and what's worth one. Letting the mender through is slow death. Letting the
  roots through is a quick one.
- **The phase: The Old Song** (at two thirds and one third, four turns). They sing together, one note a turn. Break any
  one note before the fourth and it falls apart. If the fourth sounds, it hits like a wall.
- **The end.** One of the four remembers himself. For the last quarter he's mending you and not them.

**What everything does.** Health about 150,000 each.

| Ability | What it does | What you do about it |
|---|---|---|
| Moonfire | Every 3 turns, 5,000 to one person and 800 a turn for 4 turns | Dispel it |
| Roots | Every 5 turns, a 2-turn cast. Holds 2 people for 2 turns | Interrupt it first |
| Mending | Every 4 turns, a 2-turn cast. Heals all four for 5% | Interrupt it second |
| Claws | Every 4 turns, 15,000 to the tank, warned | A defensive |
| **The Old Song** | At 66% and 33%, 4 turns, one note a turn | Interrupt any one of the four. If the last one sounds, 11,000 to everyone |

## 9. The Ancestor-Engine
*A wheel with the tauren dead bound to its spokes.*

- **The fight.** The big machine fight. It crushes whoever's in front, throws loose chains down the back row, and lets
  bound ancestors off the wheel to fight you. Put an ancestor down quickly and gently and it goes free. Leave it and the
  wheel takes it back and gets stronger.
- **The phase: The Wheel** (twice, three turns each). It spins and slows, and you can see what it's about to stop on.
  Anyone can spend their turn to push it one more notch. Three of the spokes are bad, one is very bad, and one gives the
  whole party its breath back.
- **The end.** A spoke snaps, and it hits harder and wilder.

**What everything does.** Health about 600,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Crush | Every 4 turns, 19,000 to the tank, warned | A defensive |
| Loose Chains | Every 5 turns, 8,500 to the back row, warned | Brace |
| Bound Ancestor | One every 6 turns, 28,000 health | Kill it in 3 turns or the Engine hits 10% harder for good |
| **The Wheel** | At 66% and 33%, 3 turns. It stops on 1 of 5 spokes. Any attack on the wheel moves it one | Three do 7,000 to everyone, one does 12,000, one heals everyone for 40% |

## 10. Neyani Gloomwalker, the Unbloomed
*Roots, bone and a tauren girl.*

- **The fight.** A druid's fight, sad and dangerous. Roots spread across a row and have to be burned back. Thorns grow in
  the tank and burst if they're left. Buds open on her and heal her unless they're cut.
- **The phase: Choose** (once, at half). She lifts two of you off the ground and asks which one you want back. You pick,
  by name, on the screen. The other is held in the roots for three turns while the rest of you tear them free. It
  happens one time, and people will remember it.
- **The end.** She blooms, briefly, and it's the hardest she hits all fight.
- She never says why she does this, and neither does anyone else. A player who reaches Exalted with the Unbroken Horn
  finds out, and then remembers this fight. **Nothing in the raid says more than that**, because the Horn's story is
  held behind its reputation.

**What everything does.** Health about 560,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Creeping Roots | Every 5 turns, 8,500 to a row, warned, and holds one of them | Dispel it |
| Thorns | Every 3 turns, a stack on the tank. At 4 they burst for 18,000 and 5,000 to the front row | Dispel them |
| Buds | Two every 6 turns, 15,000 health. Each heals her 1.5% a turn | Cut them |
| **Choose** | Once, at 50%, 3 turns. The one you didn't pick takes 2,500 a turn behind 30,000 health of roots | Tear them free and she takes 30% more damage for 2 turns |

---

# THE HIGH RISE

## 11. The Totem of Mouths
*A totem pole of tauren faces, and all of them are awake.*

- **The fight.** Loud. Each mouth has a scream of its own: one frightens, one silences, one hurts everybody, one calls
  the risen in. They take turns, and you can see whose turn is next, so it's about saving the right answer for the right
  mouth. Its arms grab at the front row all the while.
- **The phase: Say It Again** (twice, three turns each). The mouths go quiet and listen, and then they shout back the
  damage you did. For three turns it stores all of it, and on the fourth it hits the party with a quarter of what it
  stored, split five ways. Hold back, heal up and put shields on, and the hit's small and it takes 30% more damage for
  three turns after.
- **The end.** Two mouths scream at a time.

**What everything does.** Health about 620,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Fear, Silence, Pain and the Call | One mouth a turn, in an order you can see. Holds 1 person; silences casters for 1 turn; 5,000 to everyone; calls 2 dead with 20,000 health | Dispel, interrupt, brace, kill |
| Grabbing Arms | Every 5 turns, 9,000 to the front row, warned | Brace |
| **Say It Again** | At 66% and 33%, 3 turns, then the hit. If the party does its usual 90,000, that's 22,500, or 4,500 each. Save your cooldowns for it and it can double | Hold back: 30% more damage taken for 3 turns |

## 12. Vorghast, the Butcher of the Bluff
*An apron, a cleaver the size of a door, and a rack on his back.*

- **The fight.** The raid's straight-up brawl, with no clever part. Cleave through the front row. A meat-hook that drags
  somebody out of the back. Bleeds that never quite stop. He gets angrier the longer you take. Gear, cooldowns and
  nerve.
- **The phase: The Rack** (twice, three turns each). He cuts a piece off somebody, hangs it up with their name on it, and
  they're missing some of their health until they get it back. *Kyle's Cut.* Smash the rack before he eats it and it's
  returned. If he eats it, he heals, and it comes back after the fight.
- **The end.** He puts the cleaver down and uses his hands.

**What everything does.** Health about 680,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Cleave | Every 4 turns, 20,000 to the tank, warned, and 8,000 to the rest of the front row | A defensive stops the 8,000 |
| Meat-Hook | Every 5 turns, pulls somebody into the front row for 2 turns, 6,000 and a bleed for 1,000 a turn | Cleanse it |
| Losing His Temper | 6% more damage every 4 turns, no limit | Be quick |
| **The Rack** | At 66% and 33%, 3 turns. Takes a quarter of somebody's health and hangs it on a rack with 38,000 health | Smash it and they get it back. If he eats it he heals 6% |

## 13. Ixaveth, Mother of Hooks
*She never raises her voice.*

- **The fight.** Cold, precise, and the hardest before the last. Hooks go into people and have to come out. She swaps
  somebody in the front row with somebody in the back. A slow, warned execution on the tank, and a lash for whoever did
  the most since she last looked. Her handmaids mend her and have to die first.
- **The phase: The Chain** (twice, three turns each). She runs a chain through two pairs of you. While it's on, what
  hurts one hurts the other. Break it, or get both of them through it alive.
- **The end.** She takes a chain in each hand and pulls, and the whole party moves with it every other turn.

**What everything does.** Health about 640,000.

| Ability | What it does | What you do about it |
|---|---|---|
| Hooks | Every 3 turns, 1,000 a turn to one person, up to 3 people at once | Dispel them |
| Change Places | Every 6 turns, swaps one person from each row for 2 turns | Shield whoever's in front |
| Slow Knife | Every 6 turns, 26,000 to the tank, warned 3 turns ahead | A defensive, or somebody else's shield |
| Eyes On You | Every 5 turns, 9,000 to whoever's done the most damage since the last one, warned | Brace |
| Handmaids | Two every 8 turns, 22,000 health. Each heals her 2% a turn | Kill them |
| **The Chain** | At 66% and 33%, 3 turns. Two pairs share 40% of what either one takes. Each chain has 18,000 health | Break both and she takes 30% more damage for 2 turns |

---

# THE BLACK SUN

## 14. Cairne Bloodhoof, Unmade *(the token: head)*
*He held on for three years.*

The longest fight in the game, in four parts. Each one plays like a boss of its own.

**Cairne, Chained.** He's fighting you because he can't stop, and he hates it. The old chieftain's own moves: the
runespear, War Stomp, a cleave across the front. They're the heaviest honest hits in the raid. **He calls them out before
they land.** "Get your shield up, brave." It's the warning bar, in his voice.

**At three quarters: Splitting.** A second set of arms and a second voice. Double strikes, shadow on everyone, and the
first of the light going. Twice in this part both voices call out the next blow and they disagree. One's him. He's the
one who calls you *brave*. Listen to the right one, brace the right person, and carry on.

**At half: Two of Him.** They come apart, and **Cairne is on your side.** He stands in your front row and hits the thing
wearing his body harder than any of you can. Your healer has one more to look after. If he's still standing at the end
of it you go into the last part stronger. If he falls, it's harder. He walks back into it himself, because that's the
only way to finish this.

**At a quarter: Unmade.** The eclipse opens in his chest. The light goes a little more each turn and there's no waiting
it out. Everything you've got. Three times, the rises answer it: one turn of the wheel, one hand out of the dark, one
note of the song.

**The last of it.** With almost nothing left he gets hold of the sun and stops it, for one round. Nothing in the fight
moves but you. All five of you get a turn, and he says one word.

Then it's quiet. You take what you came for, and you walk back to the stair, and behind you he gets up.

**What everything does.** Health about 1,000,000 over four parts.

| Ability | What it does | What you do about it |
|---|---|---|
| Runespear | Every 4 turns, 21,000 to the tank. He calls it out 2 turns ahead | A defensive |
| War Stomp | Every 6 turns, 9,000 to everyone and a 1-turn stun on anyone who isn't braced | Brace |
| Two Voices (75%) | Twice, both voices name who's hit next. 14,000 to the real one | Brace the one he calls brave |
| Two of Him (50%) | He fights beside you with 60,000 health. The other one hits him for 6,000 a turn | If he lives, you all deal 15% more damage in the last part |
| Unmade (25%) | The light: 600 to everyone every turn, and 300 more each turn | Finish it |
| The last of it (3%) | He stops the sun. One free turn each | Take it |

---

# What it needs built

Most of every fight runs on what the game already has. The phases need five new pieces, and they're there for later
raids too.

| Piece | Used by |
|---|---|
| **Two places at once**, for a few turns | Lift-Warden, Mourning Mother |
| **A turn spent on the room**: push the wheel, smash the rack | Ancestor-Engine, Butcher |
| **One choice in the middle of a fight** | Neyani |
| **What's coming, drawn on screen**: whose mouth is next, where the wheel stops, how far along the song is | Choir, Engine, Totem |
| **A boss who fights for you** | Cairne |

The practice party in the sims has to learn every phase, or the numbers mean nothing. Targets are the other raids': a
step above them. A careful party at item level 69 can beat the Lift-Warden and not much else, the rises want 72, the High
Rise and Cairne want 75, and a party that ignores its phases loses.

**Art:** the bosses are done. It needs ground and props for the rises, about a dozen kinds of trash, and a painted
backdrop for each map. We have a lot of Mulgore already, so the ask would be small.

**Order:** the five pieces first, tested on their own. Then the Landing and the Hunter Rise, playable end to end. Then
Spirit, Elder, the High Rise, and Cairne on his own at the end with all the time he needs. Loot (168 boss items and 14
trash epics) is written rise by rise as they go in.

# For Kyle to decide

1. **The Darkened rise** (whatever you leave until last is harder and drops more): in or out?
2. **Neyani's choice and Cairne fighting beside you.** These are the two big story swings. Too much, or exactly it?
3. **Names.** Skorrag, Nahari, Oroken, Vorghast and Ixaveth are new. The rest keep the names on your sheets.
4. **Difficulty.** Is Cairne something your group beats in the first few weeks, or something you're still wiping on in
   the second month?
