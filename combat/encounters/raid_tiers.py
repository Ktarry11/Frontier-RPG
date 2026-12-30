"""What the raids' bosses learn on their harder difficulties (world/raid_tiers.py, docs/raid_tiers_brief.md). Kyle, 26 Dec 2026: "Just adjust numbers, new skills and test them thoroughly".

UNTAMED and UNBOUND: every boss has one new ability (LEARNED). It asks for something that the boss's own fight doesn't, and it comes on top of the boss's turn, never instead of it.
UNBOUND: the last boss of a raid doesn't stop when it should (LAST). The first time it falls it gets up again, with some of its health back and one thing on its mind, and every turn after that is worse.

Every number is a share of a set hit, as in the raids' own scripts, and the difficulty's own factor is on top of it (data/raids/tiers.json).
"""
from combat.encounters.base import unwarn, warn
from combat.encounters.patterns import M, Patterned
from combat.encounters.raid import RaidBoss


def _vuln(name, **kw):
    return M("vuln", name, **{**dict(every=2, first=1, per=0.05, cap=5, power=1.1, spill=0.3), **kw})


def _doom(name, **kw):
    return M("doom", name, **{**dict(every=6, first=3, at="other", turns=3, power=0.6, spill=0.3, dispel="magic", school="shadow"), **kw})


def _slow(name, **kw):
    return M("slow", name, **{**dict(every=6, first=3, at="healer", power=35, turns=4, dispel="magic"), **kw})


def _steal(name, **kw):
    return M("steal", name, **{**dict(every=6, first=4, turns=2), **kw})


def _row(name, **kw):
    return M("row", name, **{**dict(every=6, first=4, turns=2, power=0.45), **kw})


def _soak(name, **kw):
    return M("soak", name, **{**dict(every=7, first=5, turns=2, power=1.4), **kw})


def _absorb(name, **kw):
    return M("absorb", name, **{**dict(every=7, first=4, fill=0.2, turns=4, burst=0.35, school="shadow"), **kw})


def _spread(name, **kw):
    return M("spread", name, **{**dict(every=5, first=2, power=0.045, dispel="magic", school="shadow"), **kw})


def _reflect(name, **kw):
    return M("reflect", name, **{**dict(every=7, first=4, turns=2, power=0.12), **kw})


def _wall(name, **kw):
    return M("wall", name, **{**dict(every=7, first=4, power=-0.4, turns=2, thorns=0.05), **kw})


def _stack(name, **kw):
    return M("stack", name, **{**dict(every=4, first=2, at="tank", cap=5, power=0.03, dispel="magic"), **kw})


LEARNED = {
    # ---------------------------------------------------------------- Gallery Zero
    "Doorwatch Colossus": _vuln("Leans on You"),
    "Overseer Sannoreth": _doom("Your Shift's Up", school="arcane"),
    "The Counterpart": _steal("Moves When You Move"),
    "The Hinge": _slow("Rust in the Joints", dispel="magic", school="arcane"),
    # ---------------------------------------------------------------- the Sunless Call
    "The Chorus of Nine": _steal("Takes the Breath Before Yours"),
    "Tidewarden Ssarath": _doom("Marked for the Edge", school="frost"),
    "The Drowning Hand": _vuln("Finger by Finger"),
    "High Tidecaller Ysandra": _absorb("Filled With the Sea", school="frost"),
    "Shadow of Tethys": _spread("Somebody Else's Sorrow", school="shadow"),
    # ---------------------------------------------------------------- the Underforge
    "Skarnvald, the Gate-Thane": _slow("Old as the Gate", school="nature"),
    "Skald-Chief Vey'thrar": _row("The Verse Nobody Sings", school="nature"),
    "The Foundry Sentinel": _doom("Stamped for Scrap", school="fire"),
    "Calyx, the Living Crucible": _vuln("Softens the Metal"),
    "Corvane the Grafted": _spread("The Graft Takes", school="arcane"),
    "Lancer Prime Kaedris": _steal("First Off the Line"),
    "Forgemaster Ilvane Ostra": _row("Sparks Off the Anvil", school="fire"),
    "Thrundvar, the Engine That Hungers": _absorb("Swallows It Whole", school="nature"),
    # ---------------------------------------------------------------- the Fallen Bluff
    "The Lift-Warden": _doom("Somebody in the Cage Knows You"),
    "The Hungering Pack": _vuln("Tastes the Best Bit"),
    "Skorrag the Tanner": _soak("Hangs You Up to Dry"),
    "Nahari, the Huntress Who Rises": _slow("Barbed and Poisoned", dispel="poison", school="nature"),
    "Oroken, the Strung Shaman": _vuln("The Chains Go Tight"),
    "The Vision-Drinker": _doom("The Bit Where You Die", school="arcane"),
    "The Mourning Mother": _absorb("Won't Put You Down"),
    "The Choir of Elders": _slow("All of Them Talking at Once", school="nature"),
    "The Ancestor-Engine": _steal("Your Name Comes Round"),
    "Neyani Gloomwalker, the Unbloomed": _soak("Every Bud at Once", school="nature"),
    "The Totem of Mouths": _spread("Passing It Along"),
    "Vorghast, the Butcher of the Bluff": _doom("Next in the Queue", school="physical"),
    "Ixaveth, Mother of Hooks": _absorb("Sewn Up Neatly"),
    "Cairne Bloodhoof, Unmade": _steal("Finishes Your Sentence"),
    # ---------------------------------------------------------------- Himmelhval, the first of tier 2
    "Hrafnir Ironhook": _doom("Marked With Chalk", school="physical", dispel=None),
    "Harvestmaster Ulfgrim": _steal("Watches Your Hands"),
    "Sligra, the Lamprey Queen": _slow("Numb Around the Bite", dispel="poison", school="nature"),
    "Jarnkett, the Chain Colossus": _soak("The Whole Weight of Him"),
    "Blodvarr, the Red Tide": _absorb("Drowned Standing Up", school="frost"),
    "Perlind, the Pearl Warden": _spread("Moonburn", school="holy"),
    "Vargrind, the Iron Warden": _vuln("Stripped Thread"),
    "The Heart of Himmelhval": _soak("Every Light on the Reef", school="nature"),
    # ---------------------------------------------------------------- Longfall
    "Gholm Shellbreaker": _slow("Up to Your Knees in Silt", school="physical"),
    "Moragh the Lurker": _doom("She's Had a Taste", school="physical", dispel="bleed"),
    "Velissa Blacktide": _steal("Does You, Doing Her"),
    "Uthgar, King of the Deep": _absorb("What Falls Is Mine", school="frost"),
    # ---------------------------------------------------------------- the Three Nights
    "Haldan, the Forge King": _wall("Leather Apron"),
    "The Kings' Champions": _doom("Whose Turn Next", school="physical", dispel=None),
    "High King Eystein": _slow("Out of Respect"),
    "Nidgrim, the House-Eater": _absorb("Still Got the Door Key In"),
    "Aurvald, the Lantern King": _vuln("Spots in Front of Your Eyes"),
    "Morkvind, the Night Lord": _steal("Your Own Shadow's Got Up"),
    "Vigmar, the Last Giant": _soak("The Ground Goes Too"),
    "Himmelhval, the Broken Chain": _spread("Ringing in the Bones", school="nature"),
    # ---------------------------------------------------------------- the sea's seven, out by the Far Shores
    "Grandmother Coil": _slow("Wound Round You", dispel="poison", school="nature"),
    "The Pale Shark": _doom("She's Picked You Out", school="physical", dispel="bleed"),
    "The Lure": _vuln("A Little Closer"),
    "The Trench Ghost": _absorb("Drinks the Lamplight", school="shadow"),
    "The Walking Hill": _wall("Pulls Its Head In"),
    "The Bell Mother": _doom("The Note That Stays in Your Ears", school="holy"),
    "The Boiling Fist": _vuln("Finds the Dent"),
    # ---------------------------------------------------------------- the Unwound Hours' seven
    "The First Animal": _absorb("Wants to Be Held", school="nature"),
    "The Last Wave": _vuln("Takes the Sand From Under You"),
    "Lord Aelthas of the Lanterns": _steal("May I Have This One"),
    "The Governor of Kalimdor": _slow("In Triplicate", school="arcane"),
    "The Farseer Who Noticed": _doom("He Can't Hear You Either", school="nature"),
    "The Last Warchief": _wall("Behind the Old Shield"),
    "Morrigan's Champion": _absorb("Paid in Advance"),
}

#: how much of its health it gets back, what's said as it gets up and what's said at the end, what it's called, and what each turn does to everybody: a share of a set hit, and how
#: much more every turn after
LAST = {
    "Uthgar, King of the Deep": dict(health=0.15, name="Down Comes the Sky", school="frost", power=0.10, more=0.03,
                                     up="He's down, and the chain's gone. Then there's a jerk, a long way up, and it all comes back through the roof at once, and he's caught hold of the end. \"*Mine,*\" says Uthgar, and he pulls with everything that he's got left.",
                                     job="he's pulling the whole of it down on top of you: make him let go"),
    "Himmelhval, the Broken Chain": dict(health=0.14, name="She Can't Hear It", school="nature", power=0.10, more=0.03,
                                         up="The light's there, right down at the bottom of the north, and it's going as fast as it can. But she's got her eyes shut. She's singing too loudly to hear anything at all, and she isn't ever going to stop.",
                                         job="she hasn't seen the light yet: hold on until she does"),
    "The Hinge": dict(health=0.18, name="The Door on Its Back", school="arcane", power=0.10, more=0.035,
                      up="The Hinge goes down, and the door that it's been holding up all this time comes down on top of it. Then the door moves. It gets up with the whole of it on its back.",
                      job="the door's open and there's nobody holding it: finish it"),
    "Shadow of Tethys": dict(health=0.18, name="Nobody's Crown", school="frost", power=0.10, more=0.035,
                             up="He's on his knees. He takes the crown off by himself this time, and he looks at it, and he puts it down very carefully on the sand. The whole of the sea leans in to see.",
                             job="there isn't a crown to break this time: finish him"),
    "Thrundvar, the Engine That Hungers": dict(health=0.16, name="The Heart Goes On Without It", school="nature", power=0.11, more=0.035,
                                               up="The engine stops. Everything in the Storm Heart stops. Then the heart comes up out of the wreck of it, all on its own, and it's still hungry.",
                                               job="it's eating the room: finish it"),
    "Cairne Bloodhoof, Unmade": dict(health=0.14, name="The Kettle's On", school="shadow", power=0.10, more=0.03,
                                     up="It's quiet. You've turned round to go. \"You'll stay for one,\" says Cairne, behind you, and there are four of him, and they've all got the kettle.",
                                     job="all four of him at once: finish him"),
    "The Heart of Himmelhval": dict(health=0.15, name="She's Dreaming", school="nature", power=0.10, more=0.03,
                                    up="It goes quiet, and you wait for the beat. It doesn't come, and it doesn't come. Then the whole of the room lights up from the inside, blue and green and gold, and she's fast asleep, and she thinks that you're the harpoons.",
                                    job="she doesn't know that it's you: hold on, and bring her down gently"),
    "Grandmother Coil": dict(health=0.15, name="She Was Only Shedding", school="nature", power=0.10, more=0.035,
                             up="Grandmother Coil sinks into her bed and lies still. Then the skin splits from end to end, and what comes up out of it is bright green, and wet, and a good deal younger.",
                             job="she's quicker without the old skin: finish her"),
    "The Pale Shark": dict(health=0.15, name="Still Swimming", school="physical", power=0.10, more=0.035,
                           up="She rolls over and drifts down, white side up. She stops an inch off the sand. Nobody's told her tail, and it's started again.",
                           job="she can't stop now, so you'll have to stop her"),
    "The Lure": dict(health=0.15, name="The Rest of It", school="arcane", power=0.10, more=0.035,
                     up="The light goes out. The plains are black from one end to the other. Then something under the sand opens its eye, and you see how long the stalk was.",
                     job="that was only the lamp, and this is what was holding it"),
    "The Trench Ghost": dict(health=0.15, name="Both Sides of the Ledge", school="frost", power=0.10, more=0.035,
                             up="It falls off the ledge, down past the last of the lamps, and you listen for it to land. It doesn't land. It comes up behind you.",
                             job="the cold's coming off it in sheets: finish it"),
    "The Walking Hill": dict(health=0.16, name="It Gets Up and Walks", school="nature", power=0.10, more=0.035,
                             up="The Walking Hill lies down, and the ground settles, and the silt starts to fall. It was only getting its feet under it.",
                             job="every step shakes the sea floor: finish it before it gets where it's going"),
    "The Bell Mother": dict(health=0.15, name="The Last Note Goes On", school="holy", power=0.10, more=0.035,
                            up="She folds up like a dropped cloth, and the ringing should've stopped with her. It gets louder. All the clams are open, and she's lifting off the sand on the sound of it.",
                            job="the note's climbing: finish her while you can still hear"),
    "The Boiling Fist": dict(health=0.15, name="The Other Arm", school="fire", power=0.11, more=0.035,
                             up="It drops into the mud with its arm broken. The keepers cheer. Then it lifts the other one, which they'd kept tied down, and you can see why.",
                             job="the water's boiling round it: finish it"),
    "The First Animal": dict(health=0.15, name="It Doesn't Know How to Stop", school="shadow", power=0.10, more=0.035,
                             up="It lies down, and it turns round, and it can't get comfortable. The red comes up in it again, all the way to its eyes. It's more frightened than you are.",
                             job="it's nearly over for it: help it lie down"),
    "The Last Wave": dict(health=0.15, name="There's Another Behind It", school="frost", power=0.10, more=0.035,
                          up="It breaks, and it runs out flat across the stopped sea. Then all of that water draws back again past your knees, and you look up.",
                          job="the tide's coming in for good: finish it"),
    "Lord Aelthas of the Lanterns": dict(health=0.15, name="One More for the Road", school="shadow", power=0.10, more=0.035,
                                         up="He sits down on the step, and he's old. Then he finds a glass that somebody left there, and it's still full. \"Oh, go on, then,\" says Lord Aelthas.",
                                         job="it won't last him long, and he's drinking from all of you: finish him"),
    "The Governor of Kalimdor": dict(health=0.15, name="Overtime", school="fire", power=0.10, more=0.035,
                                     up="\"Oh, well done,\" says the Governor, from the floor. Then a bell goes, somewhere in the building, and he looks at the clock and sighs, and he gets up again. \"I'm so sorry. It isn't five.\"",
                                     job="he'd like you to hurry: finish him"),
    "The Farseer Who Noticed": dict(health=0.15, name="LOUDER", school="nature", power=0.10, more=0.035,
                                    up="\"I heard that,\" says the farseer, and he sits down in the road. You wait. His face changes. \"No,\" he says. \"No, it's gone again. Do it AGAIN!\"",
                                    job="he only wants to hear something: finish him"),
    "The Last Warchief": dict(health=0.16, name="Court of Appeal", school="shadow", power=0.10, more=0.035,
                              up="He goes down like a wall. Then the ivy lets go of the throne, all of it at once, and it's got him by the arms, and it stands him up. \"COURT,\" says the Last Warchief, \"ISN'T FINISHED.\"",
                              job="the city's holding him up: finish him"),
    "Morrigan's Champion": dict(health=0.18, name="Get Up", school="shadow", power=0.10, more=0.03,
                                up="The strings go slack, and he's on his knees, and his hand's flat on the floor. \"There,\" says the King. Somewhere above you a glass is put down on a table. Every string goes tight.",
                                job="he's asking you not to stop: finish him"),
}


class Learned(RaidBoss):
    """The boss's new ability, and the end that isn't one. It runs beside the raid's own script (RaidBoss.monster_turn gives it its go) and never touches the boss's kit."""
    PHASES, PHASE_LINES, OPEN, SHORT = (), (), "", {}

    def __init__(self, engine, monster, last=False):
        self.MECHS = [LEARNED[monster.name]] if monster.name in LEARNED else []
        self.last = LAST.get(monster.name) if last else None
        super().__init__(engine, monster)
        self.risen = 0
        if self.last:
            self.NORMAL = {"back": self.last["health"], "power": self.last["power"], "more": self.last["more"]}
            self.ATLAS = ((self.last["name"], "The first time it falls, it gets up again with {pct:back} of its health. From then on everyone takes {dmg:power} "
                           + self.last["school"].capitalize() + " damage every turn, and {dmg:more} more each turn after."),)

    def scale_kit(self):
        pass

    def start(self):
        self.short = None
        Patterned.start(self)

    def monster_turn(self, monster):
        return False

    def go(self):
        """Its share of the boss's turn: after whatever the boss's own script did with it."""
        self.turns += 1
        if self.risen:
            each = self.set_damage(self.last["power"] + self.last["more"] * (self.risen - 1))
            for a in list(self.allies()):
                self.hit(a, each, self.last["school"])
            self.risen += 1
            warn(self.engine, "raid_last", f"{self.last['name']}: worse every turn. Finish it")
        Patterned.boss_turn(self)

    def not_over(self):
        if self.last is None or self.risen or self.boss.is_alive():
            return False
        self.boss.current_health = max(1, int(self.boss.max_health * self.last["health"]))
        self.boss.is_defeated = False
        self.risen = 1
        from world import atlas
        atlas.on_mechanic(self.engine, self.boss, self.last["name"])
        self.say(self.last["up"])
        warn(self.engine, "raid_last", f"{self.last['name']}: {self.last['job']}")
        return True

    def end(self, victory):
        unwarn(self.engine, "raid_last")


def learned_for(engine, monster):
    from world.raid_tiers import index
    i = index(getattr(monster, "_raid_tier", "normal"))
    if i < 2 or getattr(monster, "is_summoned", False) or not (monster.name in LEARNED or monster.name in LAST):
        return None
    return Learned(engine, monster, last=i >= 3)
