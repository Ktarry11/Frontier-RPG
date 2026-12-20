"""STRANGE PLOTS (claude/unmapped_town_design.md 3.1, Kyle: "Unmapped depth milestones opening strange plots"; Kyle,
confirmed: floating ground, seam-glass and deep-root, "one about every 15 depths").

Kyle, 13 Dec 2026, of the first version that opened a chunk where the game chose and stood fixed props on it: "But
then wouldn't that ruin someone's town?", then "That's a lot better bro" of this one:

  * every PLOT_EVERY depths of your level-60 record earns a CLAIM, never a plot in a spot the game picks;
  * you spend a claim with build mode's land tool on any wild chunk touching your land: it opens at once, free and
    already cleared, with nothing on it;
  * each claim also gives you its kind's pieces (floating ground, seam-glass or deep-root) as free decor under
    Trophies, to place, move or leave in the bag like anything else.

Kept with the town's Unmapped records (world/unmapped/run.records): "plots" {"cx,cy": kind} for the claims spent, and
"claims_told" for the town news. Depth records are never reset by prestige, so claims and plots stay too.
"""
PLOT_EVERY = 15

#: kind -> (name, what it is, [(decor id, name, sprite, tiles tall)])
KINDS = {
    "floating": ("Floating Ground", "ground with stones hanging in the air over it",
                 [("sp_floating_stones", "Floating Ground Stones", "assets/props/town/um_decor_floating_stones.png", 1.5),
                  ("sp_floating_shard", "Floating Ground Shard", "assets/props/town/um_decor_bound_shard.png", 3.0)]),
    "seam_glass": ("Seam-Glass", "ground with violet glass growing out of it",
                   [("sp_seam_glass_shard", "Seam-Glass Shard", "assets/props/town/um_decor_seam_shard.png", 2.0),
                    ("sp_seam_glass_cage", "Seam-Glass Cage", "assets/props/town/um_decor_caged_glass.png", 2.5)]),
    "deep_root": ("Deep-Root", "ground where old roots come up through the soil",
                  [("sp_deep_root_tree", "Deep-Root Tree", "assets/props/town/um_decor_upside_tree.png", 3.5),
                   ("sp_deep_root_elder", "Deep-Root Elder", "assets/props/town/tn_crimson_elder.png", 9.0)]),
}
ORDER = ["floating", "seam_glass", "deep_root"]


def _rec(state=None):
    from world.unmapped.run import records
    r = records(state)
    r.setdefault("plots", {})
    r.setdefault("claims_told", 0)
    return r


def plots(state=None):
    return _rec(state)["plots"]


def earned(state=None):
    """How many claims your level-60 record has earned."""
    from world.unmapped.run import records
    return int(records(state)["best"].get("60", 0)) // PLOT_EVERY


def claims(state=None):
    """Claims earned and not yet spent."""
    return max(0, earned(state) - len(plots(state)))


def kind_of_claim(n):
    """The kind of the nth claim earned (0-based): they take turns."""
    return ORDER[n % len(ORDER)]


def kinds_earned(state=None):
    return {kind_of_claim(i) for i in range(earned(state))}


def settle(state=None):
    """Say in the town news when a new claim has been earned. Opens nothing. Returns the lines to say."""
    from world.town.state import own_town as get_town      # always your own town (a friend's is only ever looked at)
    t = state or get_town()
    if not t.founded:
        return []
    r = _rec(t)
    said = []
    while r["claims_told"] < earned(t):
        name, what, _decor = KINDS[kind_of_claim(r["claims_told"])]
        r["claims_told"] += 1
        said.append(f"Something has come through from the Unmapped with you: a claim on a strange plot of {name}, "
                    f"{what}. Open it with the land tool in build mode, on any wild ground next to your town. Its "
                    f"pieces are in your Trophies to place where you like.")
    return said


def use_claim(state, cx, cy):
    """Open a wild chunk with a claim: free, at once, nothing on it. None on success, else why not."""
    from world.town.works import can_clear
    if claims(state) <= 0:
        return "you've no strange plot claims"
    why = can_clear(state, cx, cy)
    if why:
        return why
    key = f"{cx},{cy}"
    plots(state)[key] = kind_of_claim(len(plots(state)))
    state.chunks.add((cx, cy))
    state.clearing.pop(key, None)
    return None


def decor_items(state=None):
    """Town catalog entries for the decor your claims have earned (Trophies, free once earned)."""
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    out = {}
    for kind, (_name, _what, decor) in KINDS.items():
        for did, name, sprite, h in decor:
            if (root / sprite).exists():
                out[did] = {"id": did, "name": name, "sprite": sprite, "height": h, "solid": 0.3,
                            "tab": "trophies", "style": None, "mirror": True, "strange_plot": kind}
    return out
