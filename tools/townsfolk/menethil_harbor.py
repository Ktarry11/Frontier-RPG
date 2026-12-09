"""Menethil Harbor's people: the half-drowned harbour town of the Wetlands (8 Dec 2026, claude/wetlands_plan.md).

The old harbour's humans and dwarves, the bayou families from south Louisiana who came through with their own water and
moved some of their people up into the Drowned Row, and the few orcs at the Horde's post. None of them gives a quest,
sells or trains. Azerothian humans carry "_az_" in the id, the families "_earth".
"""
M, F = "male", "female"

PEOPLE = [
    # ---- the Harbour
    ("mh_tf_az_net_wife", "Agnes Corwin", "human", F, "The Harbour",
     "Pell's been on that net since before the sun came up. I bring him his dinner out here because he won't leave it, and he eats it with one hand and ties knots with the other."),
    ("mh_tf_dwarf_pilot", "Haldin Tidebeard", "dwarf", M, "The Harbour",
     "Forty years piloting boats in and out of this harbour, and I knew every rock in the bay. Then the bay got deeper overnight, and now I don't know any of them."),
    ("mh_tf_earth_shrimper", "Luc Thibodeaux", "human", M, "The Harbour",
     "Back in Dulac my shrimp boat was the prettiest on the bayou. Lost the boat, kept the nets, and the harbourmaster lets me work off the south pier for a share of the catch."),
    ("mh_tf_az_fishwife", "Nell Barrow", "human", F, "The Harbour",
     "Fish used to be cheap in Menethil. Now half the town fishes, so it's cheaper still, and I can't sell a herring to save my life."),
    # ---- Keep Hill
    ("mh_tf_az_recruit", "Private Colm Hale", "human", M, "Keep Hill",
     "The sergeant signed me up the week before the water came. They told me I'd be guarding a harbour, and nobody said I'd be guarding it from inside it."),
    ("mh_tf_az_chaplain", "Brother Aldous Penn", "human", M, "Keep Hill",
     "The chapel bell still rings every evening. The families come up the hill to hear it, though their prayers sound a little different from ours."),
    ("mh_tf_dwarf_mason", "Grenna Coalhand", "dwarf", F, "Keep Hill",
     "Every spring I patch the keep's foundations, and every spring the water finds a new way in. Dwarven stone doesn't crack, but the mortar the humans used certainly does."),
    # ---- Deepwater Square
    ("mh_tf_az_baker", "Hester Lunn", "human", F, "Deepwater Square",
     "My flour comes in on the boat from Grom'gol now, and it's half weevils by the time it lands. The bread's still good if you don't look too close."),
    ("mh_tf_earth_fiddler", "Dewey Arceneaux", "human", M, "Deepwater Square",
     "I played fiddle at every fais do-do from Houma to Thibodaux. I brought the fiddle through with me, and Maudie lets me play at the tavern for supper."),
    ("mh_tf_az_old_sailor", "Old Jory Swan", "human", M, "Deepwater Square",
     "Thirty times I sailed to Theramore and back. Nobody's sailed there since the world changed, and I'd give my good leg to know what's left of it."),
    ("mh_tf_dwarf_merchant", "Brodi Fernbottle", "dwarf", M, "Deepwater Square",
     "Three years ago I came down from the Loch with a cart of ale to sell. The road home flooded the next morning, so I opened a stall instead."),
    # ---- the Drowned Row
    ("mh_tf_earth_grandmere", "Mawmaw Delphine Guidry", "human", F, "The Drowned Row",
     "Josette's my granddaughter, and she's too busy taking care of everybody to take care of herself. Somebody's got to feed her, and that's me."),
    ("mh_tf_earth_boy", "T-Paul Landry", "human", M, "The Drowned Row",
     "My grandpa says this is still Louisiana. I don't think so, 'cause there weren't dwarves in Louisiana, but I don't tell him that."),
    ("mh_tf_earth_trapper", "Rene Boudreaux", "human", M, "The Drowned Row",
     "Back home it was nutria in the traps. There's something out here a lot like nutria, only bigger and meaner, and the pelts sell, so I'm not complaining."),
    ("mh_tf_az_washerwoman", "Bess Tolliver", "human", F, "The Drowned Row",
     "My whole life I've lived on this street. When the water came, the families helped us build the boardwalks, and I didn't even know their names yet."),
    # ---- the Horde Post
    ("mh_tf_orc_rider", "Rider Gashka", "orc", F, "The Horde Post",
     "My wind rider hates the damp more than I do. She sulks in the roost all day and only cheers up when there's a fish in it for her."),
    ("mh_tf_orc_peon", "Peon Drub", "orc", M, "The Horde Post",
     "The envoy wants the post kept tidy for when the Dragonmaw come to talk. I've swept it every day for a year, and they haven't come to talk once."),
    # ---- the gates
    ("mh_tf_az_carter", "Wat Ormsby", "human", M, "The East Gate",
     "The old road up to the Thandol Span is open about one day in three. On that day I haul goods up it, and on the other two I sit here and wait."),
    ("mh_tf_earth_guide", "Odette Arceneaux", "human", F, "The South Gate",
     "I'm waiting on my cousins to come up from the landing. If you're heading down into the bayou, stay on the boardwalks and keep your eyes on the water."),
]
