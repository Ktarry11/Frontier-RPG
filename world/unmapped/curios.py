"""THE UNMAPPED OUTPOST's curios (Kyle, 13 Dec 2026): the rarer things Charted Fragments buy besides blessings.
Gear never comes from here ("I'd like all gear to come from running the unmapped"). The top ones are locked until
you've been deep enough (your deepest depth on either track), so they show you've been there.

    titles   shown with your name once you pick one in the Collection (world/collection.titled_name)
    forms    a look you can wear on the map (Collection forms), from the Unmapped's own originals
    mounts   ridden like any Collection mount; on sale once their art is in (sheet UM3)
    decor    town props for the build menu's Trophies tab; on sale once their art is in (sheet UM4)
    seal     the Waymaker's Seal: carried into a run, it saves one piece of unbanked gear when the run ends without
             banking it, then it's used up. You can hold one at a time.

Titles, forms and mounts are Collection entries (merged into world/collection.data, like achievement titles), so
they're learned once for every character. Decor and the seal are kept with your town's Unmapped records.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent

# (id, kind, name, price, depth, blurb, effect)
_T = [
    ("um_title_mapless", "the Mapless", "{name} the Mapless", 500, 0),
    ("um_title_doorpicker", "the Doorpicker", "{name} the Doorpicker", 700, 10),
    ("um_title_seamwalker", "Seamwalker", "{name}, Seamwalker", 900, 25),
    ("um_title_torn_map", "of the Torn Map", "{name} of the Torn Map", 1100, 40),
    ("um_title_stitched", "the Stitched", "{name} the Stitched", 1300, 60),
    ("um_title_edge", "Who Walked Off the Edge", "{name}, Who Walked Off the Edge", 1500, 80),
    ("um_title_uncharted", "the Uncharted", "{name} the Uncharted", 1700, 120),
    ("um_title_kept_walking", "Who Kept Walking", "{name}, Who Kept Walking", 2000, 150),
]
#: forms from the originals' own art (assets/creatures/um_*.png), the strange ones and the torn-land ones
_F = [
    ("um_form_kettleback", "Kettleback", "um_kettleback", 1500, 30,
     "A vast old tortoise with a ruined village on its shell, chimneys still smoking."),
    ("um_form_nest_of_wolves", "Nest of Wolves", "um_nest_of_wolves", 2000, 50,
     "Three wolves grown into one, each head bursting out of the last one's mouth."),
    ("um_form_many_doored_man", "The Many-Doored Man", "um_many_doored_man", 2500, 75,
     "A gaunt giant whose chest is a cluster of small doors, each opening on a different place."),
    ("um_form_stitched_stag", "The Stitched Stag", "um_stitched_stag", 3000, 100,
     "A colossal stag sewn together down its spine from two animals out of two different worlds."),
    ("um_form_mirror_twins", "The Mirror Twins", "um_mirror_twins", 4000, 150,
     "Two figures joined palm to palm through a broken mirror frame."),
]
#: mounts (sheet UM3, claude/unmapped_curios_art_prompts.md)
_M = [
    ("um_mount_gate_glass_stag", "Gate-Glass Stag", 5000, 25,
     "A pale stag whose antlers are grown from the same violet glass as the gate, humming faintly when it runs."),
    ("um_mount_seam_wolf", "Seam-Stitched Wolf", 6000, 50,
     "A great grey wolf stitched down the middle with bright thread, one half a little darker than the other."),
    ("um_mount_driftstone_ram", "Driftstone Ram", 7000, 75,
     "A heavy ram with small stones drifting round its horns that never quite fall."),
    ("um_mount_torn_sky_raptor", "Torn-Sky Raptor", 8000, 100,
     "A long-legged raptor whose feathers show a different sky at every edge."),
    ("um_mount_unmapped_nightmare", "Unmapped Nightmare", 9000, 150,
     "A black horse with a mane of torn map paper that blows in a wind nobody else feels."),
    ("um_mount_cartographers_kodo", "Cartographer's Kodo", 10000, 200,
     "An old kodo hung with compasses that all point somewhere different, and maps that are never finished."),
    # Kyle's own extra sheet (UM6, 13 Dec 2026: "I took the liberty to add more curios and more mounts for fun")
    ("um_mount_seamlit_hart", "Seamlit Hart", 5500, 30,
     "A hart made of the same violet glass as the gate. You can see the light moving inside it."),
    ("um_mount_fault_veined_bear", "Fault-Veined Bear", 6500, 60,
     "A great bear of stone with violet light in the cracks. Crystals grow out of its back."),
    ("um_mount_far_sky_gryphon", "Far-Sky Gryphon", 7500, 90,
     "A gryphon whose wing feathers are the colour of a sky somewhere else."),
    ("um_mount_driftwater_steed", "Driftwater Steed", 8500, 125,
     "A black horse whose mane and tail move like water that's falling upward."),
    ("um_mount_starwing_drake", "Starwing Drake", 9500, 175,
     "A dark drake whose wings hold a night sky full of stars, even at noon."),
    ("um_mount_little_kettleback", "Little Kettleback", 10000, 250,
     "A tortoise with violet crystals and a lantern on its shell. It looks a lot like something you've met."),
]
#: town decor (sheet UM4): (id, name, price, depth, height in tiles)
_D = [
    ("um_decor_gate_glass_lamp", "Gate-Glass Lamp", 300, 0, 2.0),
    ("um_decor_floating_stones", "Floating Stones", 400, 0, 1.5),
    ("um_decor_torn_map_table", "Torn Map Table", 500, 10, 1.5),
    ("um_decor_compass_stone", "The Compass That Points Nowhere", 600, 15, 1.5),
    ("um_decor_stitched_banner", "Stitched Banner", 500, 10, 2.5),
    ("um_decor_door_in_nothing", "A Door in Nothing", 900, 30, 3.0),
    ("um_decor_seam_shard", "Seam Shard", 700, 20, 2.0),
    ("um_decor_mile_marker", "Mile Marker to Nowhere", 400, 5, 2.0),
    ("um_decor_kettle_chimney", "Kettleback's Chimney", 1000, 40, 2.5),
    ("um_decor_lost_lights", "Jar of Lost Lights", 600, 15, 1.2),
    ("um_decor_upside_tree", "The Upside-Down Tree", 1200, 60, 3.5),
    ("um_decor_two_sky_window", "Window onto Another Sky", 1500, 80, 3.0),
    # Kyle's own extra sheet (UM5, 13 Dec 2026)
    ("um_decor_armillary", "Turning Armillary", 700, 20, 2.5),
    ("um_decor_broken_ring", "Ring of Broken Stones", 1400, 70, 3.0),
    ("um_decor_hooded_statue", "Statue of a Stranger", 1100, 50, 3.0),
    ("um_decor_violet_hourglass", "Hourglass of Violet Sand", 800, 25, 2.5),
    ("um_decor_bound_shard", "The Bound Shard", 1300, 60, 3.0),
    ("um_decor_night_globe", "Globe of the Other Night", 900, 35, 2.5),
    ("um_decor_telescope", "Telescope Pointed Elsewhere", 600, 15, 2.0),
    ("um_decor_caged_glass", "Caged Gate-Glass", 800, 30, 2.5),
    ("um_decor_glass_strongbox", "Gate-Glass Strongbox", 500, 10, 1.3),
    ("um_decor_wellspring", "Wellspring of Elsewhere", 1500, 90, 2.5),
    ("um_decor_glass_bonsai", "Glass-Leaf Bonsai", 600, 15, 2.0),
    ("um_decor_hanging_lantern", "Hanging Gate-Glass Lantern", 500, 5, 2.5),
]

SEAL_ID = "um_waymakers_seal"
SEAL_PRICE = 750
SEAL_DEPTH = 10
SEAL_MAX = 1

DECOR_DIR = "assets/props/town/"


def collectables():
    """Collection entries for the titles, forms and mounts (merged into world/collection.data)."""
    out = []
    for cid, name, shown, price, depth in _T:
        out.append({"id": cid, "name": f"Title: {name}", "kind": "title", "price": 0, "rarity": "rare",
                    "blurb": f"Shown with your name: {shown.replace('{name}', 'You')}. Bought at the Unmapped "
                             f"Outpost.", "effect": {"title": shown}, "icon_id": "col_title_rare",
                    "art": "col_title_rare", "needs_art": False, "found_only": True, "source": "unmapped_outpost"})
    for cid, name, sprite, price, depth, blurb in _F:
        out.append({"id": cid, "name": f"Charm of {name}", "kind": "form", "price": 0, "rarity": "epic",
                    "blurb": blurb, "effect": {"form_id": cid, "form_name": name,
                                               "sprite": f"assets/creatures/{sprite}.png", "worn_by": []},
                    "icon_id": "col_charm_murloc", "art": cid, "needs_art": False, "found_only": True,
                    "source": "unmapped_outpost"})
    for cid, name, price, depth, blurb in _M:
        out.append({"id": cid, "name": f"Reins of the {name}", "kind": "mount", "price": 0, "rarity": "epic",
                    "blurb": blurb, "effect": {"mount_id": cid, "mount_name": name, "tier": 2},
                    "icon_id": "col_reins_kodo", "art": cid, "needs_art": True, "found_only": True,
                    "source": "unmapped_outpost"})
    return out


def shelf():
    """Everything the Outpost sells besides blessings: [{id, kind, name, price, depth, blurb}]."""
    out = []
    for cid, name, shown, price, depth in _T:
        out.append({"id": cid, "kind": "title", "name": f"Title: {name}", "price": price, "depth": depth,
                    "blurb": f"Shown with your name: {shown.replace('{name}', 'You')}."})
    for cid, name, _s, price, depth, blurb in _F:
        out.append({"id": cid, "kind": "form", "name": f"Charm of {name}", "price": price, "depth": depth,
                    "blurb": blurb + " You can wear its look on the map."})
    for cid, name, price, depth, blurb in _M:
        out.append({"id": cid, "kind": "mount", "name": f"Reins of the {name}", "price": price, "depth": depth,
                    "blurb": blurb})
    for cid, name, price, depth, _h in _D:
        out.append({"id": cid, "kind": "decor", "name": name, "price": price, "depth": depth,
                    "blurb": "Something for your town, for the Trophies tab of the build menu."})
    out.append({"id": SEAL_ID, "kind": "seal", "name": "Waymaker's Seal", "price": SEAL_PRICE, "depth": SEAL_DEPTH,
                "blurb": "Carry it into a run. If the run ends before your gear is banked, it saves the best piece "
                         "you were carrying, then it's used up. You can hold one at a time."})
    return out


def get(cid):
    return next((c for c in shelf() if c["id"] == cid), None)


def deepest(state=None):
    from world.unmapped.run import records
    return max(records(state)["best"].values() or [0])


def art_ready(c):
    if c["kind"] == "mount":
        from world.collection import art_ready as _ar
        return _ar(c["id"])
    if c["kind"] == "decor":
        return (ROOT / f"{DECOR_DIR}{c['id']}.png").exists()
    if c["kind"] == "form":
        e = next((x for x in collectables() if x["id"] == c["id"]), None)
        return bool(e) and (ROOT / e["effect"]["sprite"]).exists()
    return True


def on_sale():
    """What the Outpost shows: everything whose art is in."""
    return [c for c in shelf() if art_ready(c)]


def _records(state=None):
    from world.unmapped.run import records
    r = records(state)
    r.setdefault("curios", [])
    r.setdefault("seals", 0)
    return r


def owned(cid, state=None):
    c = get(cid)
    if c is None:
        return False
    if c["kind"] in ("title", "form", "mount"):
        from world.collection import learned
        return learned(cid)
    if c["kind"] == "seal":
        return _records(state)["seals"] >= SEAL_MAX
    return cid in _records(state)["curios"]


def decor_owned(cid, state=None):
    return cid in _records(state)["curios"]


def seals(state=None):
    return int(_records(state)["seals"])


def use_seal(state=None):
    r = _records(state)
    if r["seals"] <= 0:
        return False
    r["seals"] -= 1
    return True


def buy(cid, wallet, state=None):
    """Buy one. Returns a line to show."""
    c = get(cid)
    if c is None:
        return "That isn't sold here."
    if owned(cid, state):
        return "You already have that." if c["kind"] != "seal" else "You can only carry one seal at a time."
    if deepest(state) < c["depth"]:
        return f"That's only sold to those who've reached depth {c['depth']}."
    if not art_ready(c):
        return "That isn't in yet."
    if not wallet.pay(fragments=c["price"]):
        return f"That costs {c['price']:,} Charted Fragments. You have {wallet.count('charted_fragment'):,}."
    if c["kind"] in ("title", "form", "mount"):
        from world.collection import grant
        grant(cid)
    elif c["kind"] == "seal":
        _records(state)["seals"] += 1
    else:
        _records(state)["curios"].append(cid)
    return f"You bought {c['name']} for {c['price']:,} Charted Fragments."


def decor_items():
    """Town catalog entries for the decor whose art is in (world/town/catalog.items)."""
    out = {}
    for cid, name, _price, _depth, height in _D:
        path = f"{DECOR_DIR}{cid}.png"
        if (ROOT / path).exists():
            out[cid] = {"id": cid, "name": name, "sprite": path, "height": height, "solid": 0.3, "tab": "trophies",
                        "style": None, "mirror": True, "curio": True}
    return out
