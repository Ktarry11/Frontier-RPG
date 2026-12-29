"""EVERY WAY TO PLAY EVERY CLASS. This is the list. Anything that's made "for each class and spec" (class weapons, set versions, raid loot, sims) reads it from here.

Kyle, 29 Dec 2026: "Update your spec list. I keep telling you." The three or four talent trees of a class aren't all of it. Three trees hold a second build that Kyle made:

    Enhancement Tank    in the Shaman's Enhancement tree: Earthen Guardian, agility and mail
    Cryotherapist       in the Frost Mage's tree: the Cryotherapy stance, and Frostbolts that heal
    Feral (Cat)         in the Druid's Feral tree, which the lists have as the bear

A new one goes in EXTRA, and tools/qa_builds.py then fails until everything has it.
"""
#: build: the tree it's in, its name, its job, and what it holds where that isn't what the tree's own build does
EXTRA = {
    "shaman_enhancement_tank": dict(spec="shaman_enhancement", label="Enhancement Tank", role="tank"),
    "mage_cryotherapist": dict(spec="mage_frost", label="Cryotherapist", role="healer"),
    "druid_feral_cat": dict(spec="druid_feral", label="Feral (Cat)", role="melee_dps"),
}
#: a tree's own build, when the tree's name isn't enough
LABEL = {"druid_feral": "Feral (Bear)"}


def builds():
    """{build: {"class", "spec", "label", "role"}}, all of them."""
    from entities.proficiency import _load_class_armor_map
    from world.spec_gear_needs import SPEC_GEAR
    classes = sorted(_load_class_armor_map(), key=len, reverse=True)
    out = {}
    for spec, row in SPEC_GEAR.items():
        cls = next(c for c in classes if spec.startswith(c.lower().replace(" ", "_") + "_"))
        tail = spec[len(cls) + 1:]
        out[spec] = {"class": cls, "spec": spec, "label": LABEL.get(spec) or tail.replace("_", " ").title(), "role": row[2].split("/")[0]}
    for key, d in EXTRA.items():
        out[key] = {"class": out[d["spec"]]["class"], **d}
    return out


def of_class(cls):
    return {k: v for k, v in builds().items() if v["class"] == cls}
