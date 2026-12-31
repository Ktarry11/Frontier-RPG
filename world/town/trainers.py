"""Trainers who come to your town as it grows (Kyle, 12 Dec 2026: "class and profession trainers can be added slowly
with enough town rank").

  * rank CLASS_RANK: a trainer for every class (like a capital's, trains_class "*"), by the town hall, or by the
    waystone until there's a hall;
  * each profession's trainer comes at its rank in PROFESSIONS, and only once that profession's hall stands
    (world/town/halls.hall_kinds; blacksmithing's is the smithy). They stand by their hall.

They're ordinary trainers once they're here: world/training_manager.trainers() and the profession trainer list take
their ids from REGISTRY, so training works exactly as it does in a capital. Nobody walks.
"""
from world.town.state import get_town

CLASS_RANK = 3
#: profession -> (rank it comes at, trainer's name, gender, greeting)
PROFESSIONS = {
    "mining": (4, "Dagny Stonehollow", "female",
               "There's ore under every step you take out here. I'll teach you where to dig and how to get it out."),
    "herbalism": (4, "Fennick Larch", "male",
                  "Half the plants round your town don't grow anywhere else. Let me show you which ones are worth "
                  "picking."),
    "woodcutting": (4, "Brom Hackett", "male",
                    "Swing from the hips, not the shoulders. Come on and I'll show you properly."),
    "skinning": (4, "Ilsa Marrow", "female",
                 "A clean skin's worth three torn ones. I'll teach you to take it off the right way."),
    "fishing": (4, "Old Corwin Pike", "male",
                "Patience is most of it, and the rest is knowing where they're biting. I can teach you both."),
    "blacksmithing": (5, "Hilde Ashforge", "female",
                      "Keep your hammer honest and your fire hot. I'll teach you the rest at the anvil."),
    "alchemy": (5, "Merrick Vane", "male",
                "Measure carefully and never sniff anything twice. Those are my two rules, and I've got plenty more."),
    "tailoring": (5, "Odette Linwood", "female",
                  "A straight seam takes years to learn, and I've got the patience if you have."),
    "leatherworking": (5, "Garrett Thong", "male",
                       "Good leather has a memory. Treat it well and it'll hold its shape for life."),
    "woodworking": (5, "Tobin Whitlock", "male",
                    "Every board has a grain, and you work with it or it fights you. I'll show you how to tell."),
    "cooking": (5, "Maud Pennywhistle", "female",
                "Anyone can boil a pot. I'll teach you to make something people come back for."),
    "first_aid": (5, "Nurse Orla Tansy", "female",
                  "Half of it's knowing where to sleep, and the other half's knowing how to stop the bleeding. Sit down and I'll show you both."),
    "engineering": (6, "Wendel Cogsworth", "male",
                    "If it ticks, whirs or explodes, I can teach you to build it. Mind your eyebrows."),
    "jewelcrafting": (6, "Isolde Brightwater", "female",
                      "A stone's beauty is hidden until somebody cuts it right. Let me teach you to find it."),
    "enchanting": (6, "Aldric Moonvale", "male",
                   "Magic wants to be woven into things. I'll teach you to give it somewhere to live."),
    "runecrafting": (6, "Sabine Karst", "female",
                     "Runes are a language the world understands. I'll teach you to speak a little of it."),
}
CLASS_TRAINER = ("Captain Halden Rook", "male",
                 "I've taught soldiers, spellcasters and stranger folk besides. Whatever you fight with, I can help "
                 "you get better at it.")
SPOTS = [(-2, 2), (2, 2), (-3, 1), (3, 1), (0, 3), (-1, 3), (1, 3), (-4, 2), (4, 2)]
LOOK = {"male": 7, "female": 5}

#: npc id -> what they teach, for world/training_manager.trainers()
REGISTRY = {"class_trainers": {"town_trainer_class": "*"},
            "profession_trainers": {f"town_trainer_{p}": [p] for p in PROFESSIONS}}


def _look(gender, seed):
    from world.race_registry import townsfolk_looks
    looks = townsfolk_looks("human", gender, "town_" + ("m" if gender == "male" else "w")) or [LOOK[gender]]
    return looks[seed % len(looks)]


def _halls(profession, t):
    from world.town.halls import hall_kinds
    from world.town.catalog import kind_of
    from world.town.works import status
    kinds = hall_kinds(profession)
    return sorted((r for r in t.placed if kind_of(r["item"]) in kinds and status(r) == "done"), key=lambda r: r["uid"])


def here(state=None):
    """[(npc id, name, gender, greeting, building record)] for every trainer in town now."""
    t = state or get_town()
    if not t.founded:
        return []
    from world.town.rank import rank
    r = rank(t)
    out = []
    if r >= CLASS_RANK:
        from world.town.catalog import kind_of
        from world.town.works import status
        halls = sorted((p for p in t.placed if kind_of(p["item"]) == "town_hall" and status(p) == "done"),
                       key=lambda p: p["uid"])
        if halls:
            spot = halls[0]
        else:
            from world.town.festival import square
            spot = square()
        out.append(("town_trainer_class",) + CLASS_TRAINER + (spot,))
    for prof, (need, name, gender, greet) in PROFESSIONS.items():
        if r >= need:
            halls = _halls(prof, t)
            if halls:
                out.append((f"town_trainer_{prof}", name, gender, greet, halls[0]))
    return out


def people(taken):
    """Ambient-NPC records for the trainers, each on a free tile round their building (`taken` is updated)."""
    t = get_town()
    from world.town.townsfolk import _spot
    from world.town.town_map import TOWN_ZONE
    out = []
    for i, (nid, name, gender, greet, rec) in enumerate(here(t)):
        s = _spot(t, rec, SPOTS, taken)
        if s is None:
            continue
        d = {"npc_id": nid, "name": name, "zone": TOWN_ZONE, "x": s[0], "y": s[1], "facing": "down",
             "greeting": greet, "race": "human", "gender": gender, "appearance_variant": _look(gender, i * 5 + 3)}
        if nid == "town_trainer_class":
            d["trains_class"] = "*"
        else:
            d["trains_profession"] = list(REGISTRY["profession_trainers"][nid])
        out.append(d)
    return out


def news(state=None):
    """New trainers since the town was last told: a line each. Kept in the town's state (trainers_told)."""
    t = state or get_town()
    told = set(getattr(t, "trainers_told", []) or [])
    said = []
    for nid, name, _g, _greet, _rec in here(t):
        if nid in told:
            continue
        told.add(nid)
        if nid == "town_trainer_class":
            said.append(f"{name} has come to train fighters of every kind. You'll find them by the "
                        f"{'town hall' if _rec['uid'] != -1 else 'waystone'}.")
        else:
            prof = nid[len("town_trainer_"):]
            said.append(f"{name} has come to teach {prof}, and you'll find them by the hall.")
    t.trainers_told = sorted(told)
    return said
