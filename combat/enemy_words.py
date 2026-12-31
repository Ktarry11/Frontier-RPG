"""How the log says what an enemy did (31 Dec 2026, "would a soft fleshy human say this").

A lot of the creatures' attacks are named for what they do ("Slaps You", "Takes Your Helmet") or for what they say while they do it ("Nobody Followed Me").
"Gull uses Takes Your Helmet on Kyle for 40 damage!" isn't English, so:

    said("Gull", "Takes Your Helmet", "Kyle")     -> "Gull takes Kyle's helmet"
    said("The Doorman", "Nobody Gets In", "Kyle") -> 'The Doorman says "Nobody Gets In" and hits Kyle'
    said("Gull", "Peck", "Kyle")                  -> "Gull uses Peck on Kyle"
"""
import re

#: words that end like a verb and never are one here ("Jaws of the Deep")
_NOUNS = set("""Paws Teeth Horns Claws Bells Jaws Thorns Needles Hands Wings Eyes Roots Bones Ashes Voices Chains Arms Legs Coals Stones Hooves Splinters Others Shards Fists Antlers Tusks Talons Fangs Flames
Spines Embers Bits Feathers Scales Spores Ropes Nails Knives Moths Bubbles Cinders Stars Gears Barbs Vines Crystals Whispers Orders Its His Hers Yours Echoes Tides Shots Notes Pages Words Sins Souls Spirits Shadows
Always This Was As Across Less Glass Press Cross Mess Moss Boss Kiss Hiss Abyss Us Yes Colors Papers Buttons Candles Lanterns Lamps Doors Stairs Walls Trees Branches Fingers Ribs Knuckles Elbows Knees Crumbs Seeds
Pebbles Bricks Tiles Slates Shackles Keys Coins Books Letters Verses Songs Hounds Dogs Rats Crows Birds Bees Wasps Worms Eels Crabs Soldiers Brothers Sisters Friends Neighbors Years Days Nights Hours Minutes Miles
Fathoms Tons Pounds Hundreds Thousands Millions Dozens Guts Gills Suckers Tentacles Pincers Mandibles Quills Bristles Whiskers Riders Wardens Tenders Lungs Riggers Chorus Madness Recruits Bellows Darkness Lads Webs
Whelps Felhounds Ancestors Terms Myrmidons Knights Constructs Marines Zealots Waters Fengus Tools Sideways Leeches Contents Petals Rivets Fares Backwards Cutlass Spurs Sheets Stores Curs Flakes Brass Does""".split())
#: these are either, so they're only a verb with the right word after ("Drops the Lid on You", not "Drops of Acid")
_EITHER = set("""Drops Rings Marks Waves Tears Lights Leaves Sparks Winds Drums Guards Coils Names Boots Bolts Rocks Pins Lashes Flies Spots Sights Rounds Irons Buttons Bolts Tears Hands Eyes""".split())
_OBJECT = r"(the|a|an|you|your|it|itself|its|his|her|him|them|what|where|something|somebody|everything|that|one|another|when|out|up|down|off)\b"


#: a name that's something the enemy says out loud
_SPEECH = re.compile(r"(I|I'll|I've|I'm|I'd|We|We've|We're|We'll|You|You've|You're|You'll|You'd|Don't|Nobody|Come|Do|Did|Is|Are|Who|Who's|What's|Where's|Where|Why|How|Please|Hold|Stay|Sit|Get|Go|Let|Tell|Say|Give|Have|My|That's|There's|"
                     r"Not|Mine|Halt|Hush|Hello|Oh|Yes|No)\b.*( .+|[?!.])$")
_KEEP = {"The", "A", "An", "And", "Of", "To", "In", "On", "At", "With", "For", "From", "By", "It", "Its", "His", "Her", "Their", "Them", "Him"}


def is_deed(name):
    """"Slaps You": a thing it does, already a verb."""
    name = name or ""
    words = name.split()
    if len(words) < 2 or name[-1] in "?!" or name.startswith(("Is It", "Is That", "Is This", "Is He", "Is She")):
        return False
    first = words[0].rstrip(",")
    if first in ("Won't", "Can't", "Doesn't", "Isn't", "Hasn't", "Is", "Has"):
        return True
    if not re.fullmatch(r"[A-Z][a-z]+s", first) or first.endswith("ss"):
        return False
    rest = " ".join(words[1:])
    if first in _EITHER:
        return bool(re.match(_OBJECT, rest, re.I))
    if first in _NOUNS:
        return False
    if words[0].endswith(","):
        return rest.lower().startswith(("and ", "then "))
    # "Thinks Poorly of You", "Goes for the Throat": anything but a plain noun after it ("Pounds Sterling")
    return len(words) > 2 or bool(re.match(_OBJECT + r"|(back|around|round|away|under|over|in|on|again|poorly|twice|right|all|home|loose|still)\b", rest, re.I))


def is_speech(name):
    return bool(_SPEECH.match(name or "")) and len((name or "").split()) >= 2


def _down(name):
    return " ".join(w[0].lower() + w[1:] if w[:1].isupper() and not w.isupper() else w for w in name.split())


def deed(name, target=None):
    """"Takes Your Helmet" -> "takes Kyle's helmet"."""
    text = _down(name)
    if target:
        whose = target + ("'" if target.endswith("s") else "'s")
        for a, b in ((r"\byour own\b", "their own"), (r"\byour\b", whose), (r"\byours\b", whose), (r"\byou're\b", target + " is"), (r"\byou are\b", target + " is"), (r"\byou were\b", target + " was"),
                     (r"\byou've\b", target + " has"), (r"\byou'll\b", target + " will"), (r"\byou have\b", target + " has"), (r"\byou\b", target)):
            text = re.sub(a, b, text)
    return text


def said(caster, name, target=None):
    """The start of a log line: who, what and to whom."""
    if is_deed(name):
        did = deed(name, target)
        return f"{caster} {did}" + (f" and hits {target}" if target and target not in did else "")
    if is_speech(name):
        return f"{caster} says \"{name}\"" + (f" and hits {target}" if target else "")
    return f"{caster} uses {name}" + (f" on {target}" if target else "")
