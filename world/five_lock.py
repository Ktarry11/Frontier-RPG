"""The five's lock: their romance only runs in a game where it's been switched on by hand.

Kyle, 11 Dec 2026: "we need to find a way to ensure that other players don't stumble into the group....how will we
keep them unique to me and not have my friend accidentally get into a town relationship". Before this, the only
gate was all four (Kourosh, Kesten, Faris and Tarek) being in the party, so anyone who recruited them got it.

THE SWITCH. Kyle chose "a random small barrel (or a torch, something that blends in) in the top left district of
Org that we need to actively click on". It's one barrel stack in a quiet nook of the Valley of Wisdom, drawn as a
plain prop: no name, no marker, not on the map. Standing on it and pressing Space flips the switch for that
character, both ways. The words it gives back are ordinary barrel words, so nobody who stumbles on it learns
anything; only Kyle knows which line means on.

THE BARREL ISN'T IN data/npcs/ambient_npcs.json on purpose: about 180 builder tools rewrite that file, and one of
them has already dropped an NPC that lived there by hand. world/ambient_npc_manager.py adds BARREL after loading.

WHAT THE LOCK COVERS (world/group_dynamics.py asks unlocked() at each of these):
  - the five's story scenes ("the_five") and their small chats ("the_five_chat");
  - the guest chats with them ("five_guest") and the bench lines toward them ("bench_five", "at_bench");
  - the four flirting only within the five. Locked, they're normal recruits (Kyle: "Normal recruits") and admire
    whoever their orientation points at, the same as anyone else.
The town (claude/unmapped_town_design.md) reads the same switch: their group home scenes need it too.

Saved per character, in GroupDynamics' own save ("five_unlocked"), so a new character starts locked.
"""

BARREL = {
    "npc_id": "owisdom_barrel_stack_nook",
    "name": "Barrels",
    "zone": "Orgrimmar",
    "x": 15,
    "y": 15,
    "greeting": "A stack of old barrels against the courtyard wall.",
    "facing": "down",
    "race": "orc",
    "appearance_variant": 0,
    "prop": "assets/tiles/stranglethorn/props/stv_barrel_stack_orc.png",
    "hidden": True,
    "toggles_five": True,
}

#: What the barrel says. Plain on purpose: these mean nothing to anyone but Kyle.
SAID_ON = "You knock on the barrels. One of them knocks back."
SAID_OFF = "You knock on the barrels. They sound empty."


def _gd():
    from world.bond_manager import get_bond_manager
    return get_bond_manager().rel.groups


def unlocked():
    """True when the five's romance is switched on for this character."""
    try:
        return bool(getattr(_gd(), "five_unlocked", False))
    except Exception:                                   # noqa: BLE001
        return False


def toggle():
    """Flip the switch and return the line the barrel gives back."""
    gd = _gd()
    gd.five_unlocked = not bool(getattr(gd, "five_unlocked", False))
    return SAID_ON if gd.five_unlocked else SAID_OFF
