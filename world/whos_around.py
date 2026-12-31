"""Who's Around: a /who for the zone you're in and the ones that it opens onto (the Party screen's last tab).

Kyle, 30 Dec 2026: "It'd be like the wow version of a /who inside the zone youre in and up to one zone linked to your zone", "Only mention the map and never more than 1 zone away. Keep it simple".

Everybody who's standing there is on it, whatever their level. Nobody's on it who's somewhere hidden or shut, or somewhere that needs more prestige than you've got, and the page never says that it's left anybody out. Asher finds you
himself.
"""
from functools import lru_cache

ROLES = ("tank", "healer", "dps")


@lru_cache(maxsize=1)
def _next_to():
    from world.atlas import _links
    out = {}
    for zone, doors in _links().items():
        out.setdefault(zone, set()).update(d[0] for d in doors.values())
    return out


def role_of(recruit):
    from world.spec_gear_needs import SPEC_GEAR
    first = (SPEC_GEAR.get(recruit.spec) or (None, None, "dps"))[2].split("/")[0]
    return first if first in ("tank", "healer") else "dps"


def _spec_name(recruit):
    slug, spec = recruit.char_class.lower().replace(" ", "_"), recruit.spec or ""
    return (spec[len(slug):] if spec.startswith(slug) else spec).strip("_").replace("_", " ").title()


def everybody(player, party, zone):
    """[{"id", "name", "class", "spec", "role", "level", "zone", "needs"}], the ones in this zone first. `needs` is the level you've got to be before they'll come, or None."""
    from world.hidden_zones import is_hidden
    from world.recruit_manager import CATCHUP, get_recruit_manager
    from world.zone_gates import min_prestige, sealed
    rm, prestige, out = get_recruit_manager(), int(getattr(player, "prestige_level", 0) or 0), []
    with_you = {getattr(m, "recruit_id", None) for m in list(getattr(party, "members", ()) or ()) + list(getattr(party, "bench", ()) or ())}
    for where in [zone] + sorted(_next_to().get(zone, set()) - {zone}):
        if where != zone and (is_hidden(where) or sealed(where) or min_prestige(where) > prestige):
            continue
        for r in sorted(rm.get_recruits_in_zone(where), key=lambda r: r.name):
            if r.recruit_id in with_you or r.recruit_id == "asher":
                continue
            level = rm.join_level(r, player.level)
            out.append({"id": r.recruit_id, "name": r.name, "class": r.char_class, "spec": _spec_name(r), "role": role_of(r), "level": level, "zone": where, "needs": level - CATCHUP if level - CATCHUP > player.level else None})
    return out
