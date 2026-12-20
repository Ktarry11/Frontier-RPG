"""Your own house (claude/unmapped_town_design.md 3.6; Kyle's answers, 12 Dec 2026).

THE TIERS. Your house is one building in town that grows in place: your first tent, then a cabin, then a house, then
the manor (TIERS). Upgrading pays for the next tier's building and puts it up over market days where the old one
stood. The furniture and the walls you'd set out inside stay where they were in the room, and the room grows round
them (Kyle: "Upgrade in place"). Each tier caps how many working rooms the house has (ROOM_CAP: tent 2, cabin 4,
house 8, manor 14).

ROOMS ARE MADE BY FURNITURE (Kyle: "By its furniture"). Set a bed in it and you've a bedroom; a cooking hearth makes a
kitchen; a chest makes a cellar; and so on (ROLE_OF). One piece of each kind does the job, and every bed after the
first is a guest room. Walls are yours to draw. If the house has more rooms than its tier allows, the ones set out
first work, and the rest wait for a bigger house.

WHAT EACH ROOM DOES (stand in front of its piece and press Space):
  * bedroom: sleep. Everyone wakes whole, and anyone below 60 wakes rested (rested exp, Kyle's pick): kill exp counts
    double until the rest is used up. One night's sleep a market day gives NIGHT_REST of a level, up to REST_CAP.
  * guest rooms: recruits in the party stay over. With a guest room the night always ends in a talk if one's ready
    (world/group_dynamics.on_inn_rest, forced), and each guest, up to one a room, gets the rest's trust.
  * cellar: storage reached only at home, its own tabs (CELLAR_TABS by tier), kept with the town.
  * kitchen: cooking at home. workshop: a forge or smelter is a forge, a carpenter's bench or lathe is a sawmill, and
    any other station opens your trades.
  * trophy hall: your achievements. wardrobe: your looks. stable yard: your mounts. study: your mail. library: the
    Dungeon Atlas.
"""
from world.town.state import get_town

TIERS = ["first_tent", "cabin", "house", "manor"]
ROOM_CAP = {"first_tent": 2, "cabin": 4, "house": 8, "manor": 14}
CELLAR_TABS = {"first_tent": 1, "cabin": 1, "house": 2, "manor": 3}
#: rested exp from one night's sleep, and the most anyone can hold, in levels' worth of exp (my call: WoW gives 5% a
#: day up to 150%, but a night here is a deliberate trip home, so it's worth more)
NIGHT_REST = 0.3
REST_CAP = 1.5

ROOMS = ["bedroom", "kitchen", "cellar", "workshop", "trophy hall", "wardrobe", "stable yard", "study", "library",
         "guest room"]
ROLE_OF = {}
for _pid in ("ip_bed_single", "ip_bed_double", "ip_bed_canopy", "ip_bed_bunk", "ip_bed_fur", "ip_hammock",
             "ip_guest_bed", "ip_cot", "ip_adobe_bed", "ip_stilted_bed", "ip_frost_bed", "ip_orcish_bed",
             "ip_elven_bed"):
    ROLE_OF[_pid] = "bedroom"
for _pid in ("ip_cook_hearth", "ip_cook_range", "ip_great_hearth"):
    ROLE_OF[_pid] = "kitchen"
for _pid in ("ip_chest", "ip_bank_chest", "ip_trunk", "ip_strongbox", "ip_deposit_chest", "ip_chest_small"):
    ROLE_OF[_pid] = "cellar"
for _pid in ("ip_forge", "ip_anvil", "ip_smelter", "ip_alchemy_table", "ip_cauldron", "ip_loom", "ip_spinning_wheel",
             "ip_sewing_table", "ip_tanning_frame", "ip_leather_bench", "ip_carpenter_bench", "ip_lathe",
             "ip_engineer_bench", "ip_jeweller_bench", "ip_enchant_table", "ip_rune_altar"):
    ROLE_OF[_pid] = "workshop"
for _pid in ("ip_trophy_cabinet", "ip_dragon_skull", "ip_armour_display", "ip_weapon_mount", "ip_shard_case"):
    ROLE_OF[_pid] = "trophy hall"
for _pid in ("ip_wardrobe", "ip_wardrobe_grand", "ip_adobe_wardrobe", "ip_stilted_wardrobe", "ip_frost_wardrobe",
             "ip_orcish_wardrobe", "ip_elven_wardrobe", "ip_tailor_dummy"):
    ROLE_OF[_pid] = "wardrobe"
for _pid in ("ip_saddle_stand", "ip_feed_trough"):
    ROLE_OF[_pid] = "stable yard"
ROLE_OF["ip_desk"] = "study"
for _pid in ("ip_bookcase", "ip_book_stall"):
    ROLE_OF[_pid] = "library"
#: the workshop pieces that stand in for a forge or a sawmill (world/zone_manager.get_forge_at_location)
FORGE = {"ip_forge", "ip_anvil", "ip_smelter"}
SAWMILL = {"ip_carpenter_bench", "ip_lathe"}
#: a workshop's other stations open their own trade's tab (ui/screens/professions_screen.CRAFT_TABS)
TRADE_TAB = {"ip_alchemy_table": "alchemy", "ip_cauldron": "alchemy", "ip_loom": "tailoring",
             "ip_spinning_wheel": "tailoring", "ip_sewing_table": "tailoring", "ip_tanning_frame": "leatherworking",
             "ip_leather_bench": "leatherworking", "ip_engineer_bench": "engineering",
             "ip_jeweller_bench": "jewelcrafting", "ip_enchant_table": "enchanting", "ip_rune_altar": "runecrafting"}

LINES = {
    "bedroom": "Your own bed. Sleep here and everyone wakes whole.",
    "kitchen": "Your kitchen. Cook here, the same as at any fire.",
    "cellar": "Your cellar, where your things keep safe at home.",
    "workshop": "Your workshop, with your tools where you left them.",
    "trophy hall": "Everything you've earned, out where you can see it.",
    "wardrobe": "Every look you've collected, hung up and ready.",
    "stable yard": "Your mounts, fed and brushed.",
    "study": "Your writing desk, with the post stacked on the corner.",
    "library": "Your shelves, and the notes you've kept on every dungeon.",
}


# ---------------------------------------------------------------------- which building is your house
def house(state=None):
    """Your house's placed record: the one you've named as it, else your first tent, else your manor (None if you've
    none of them)."""
    t = state or get_town()
    by = {r["uid"]: r for r in t.placed}
    rec = by.get(t.house_uid)
    if rec is not None and rec["item"] in TIERS:
        return rec
    for want in ("first_tent", "manor"):
        rec = next((r for r in t.placed if r["item"] == want), None)
        if rec is not None:
            t.house_uid = rec["uid"]
            return rec
    return None


def is_house(rec, state=None):
    h = house(state)
    return h is not None and rec is not None and rec["uid"] == h["uid"]


def tier(rec):
    return TIERS.index(rec["item"]) if rec and rec["item"] in TIERS else -1


def next_tier(rec):
    i = tier(rec)
    return TIERS[i + 1] if 0 <= i < len(TIERS) - 1 else None


# ---------------------------------------------------------------------- upgrading in place
def upgrade_cost(rec):
    from world.town import economy as E
    nxt = next_tier(rec)
    return E.build_cost(nxt) if nxt else None


def why_not_upgrade(rec, state=None):
    """None if the house can go up a tier now, else a short reason."""
    t = state or get_town()
    from world.town.works import status
    nxt = next_tier(rec)
    if nxt is None:
        return "Your house is as big as it gets."
    if status(rec) != "done":
        return "Wait for the work on it to finish first."
    if nxt == "manor" and any(r["item"] == "manor" and r["uid"] != rec["uid"] for r in t.placed):
        return "You've a manor standing already."
    from world.town.build import why_not
    trial = dict(rec, item=nxt)
    bad = why_not(t, trial, ignore=(rec["uid"],))
    if bad:
        return f"There isn't room for it to grow here ({bad}). Move it somewhere roomier first."
    return None


def upgrade(rec, wallet, at=None, state=None):
    """Pay for the next tier and put it up where the house stands, keeping what's inside. Returns (ok, message)."""
    t = state or get_town()
    bad = why_not_upgrade(rec, t)
    if bad:
        return False, bad
    from world.town import interiors as R
    from world.town.works import now, start
    from world.town.catalog import get as item
    nxt = next_tier(rec)
    old_floors = R.floors(rec)
    for f in range(old_floors):
        R.ensure_own(rec, t, f)
        if R.room_key(rec, f) not in t.interior_walls:
            t.interior_walls[R.room_key(rec, f)] = [list(w) for w in R.walls(rec, t, f)]
    old = R.frame(rec)
    trial = dict(rec, item=nxt)
    if not start(trial, wallet, now() if at is None else at):
        cost = upgrade_cost(rec) or {}
        short = wallet.short(cost.get("gold", 0), cost.get("goods"), cost.get("fragments", 0)) if wallet else None
        return False, f"You still need {short}." if short else "You can't pay for it yet."
    new = R.frame(trial)
    dx, dy = new[2] - old[2], new[3] - old[3]
    for f in range(old_floors):
        key = R.room_key(rec, f)
        st = R.stairs(trial, f) if f or R.floors(trial) > 1 else None
        kept = []
        for p in t.interiors.get(key, []):
            q = dict(p, x=p["x"] + dx, y=p["y"] + dy)
            kept.append(q)
        t.interiors[key] = kept
        t.interior_walls[key] = [[x + dx, y + dy] for x, y in t.interior_walls.get(key, [])]
        if st is not None:                  # nothing may stand on the new stairs
            t.interiors[key] = [p for p in kept if not (set(R.prop_base(p)) & {R.stairs_tile(trial, f)})]
    rec["item"] = nxt
    if trial.get("done_at") is not None:
        rec["done_at"] = trial["done_at"]
    t.house_uid = rec["uid"]
    return True, f"Work has started on your {(item(nxt) or {}).get('name', nxt).lower()}. Everything inside stays put."


# ---------------------------------------------------------------------- rooms
def rooms(rec=None, state=None):
    """[(room, piece, works)] for the house, in the order the pieces were set out: one of each room, then a guest room
    for every bed after the first. `works` is False past the tier's cap."""
    t = state or get_town()
    rec = rec or house(t)
    if rec is None:
        return []
    from world.town import interiors as R
    seen, out = set(), []
    for f in range(R.floors(rec)):
        for p in sorted(R.furniture(rec, t, f), key=lambda q: q.get("id", 0)):
            role = ROLE_OF.get(p["prop"])
            if role is None:
                continue
            if role == "bedroom" and "bedroom" in seen:
                role = "guest room"
            elif role in seen and role != "guest room":
                continue
            seen.add(role)
            out.append((role, dict(p, floor=f), True))
    cap = ROOM_CAP.get(rec["item"], 0)
    return [(r, p, i < cap) for i, (r, p, _w) in enumerate(out)]


def working(state=None):
    return [(r, p) for r, p, w in rooms(state=state) if w]


def guest_rooms(state=None):
    return sum(1 for r, _p in working(state) if r == "guest room")


def _front(rec, p, state):
    """A floor tile in front of (or beside) a piece you can stand on, else None."""
    from world.town import interiors as R
    tm = R.build(rec, state, p.get("floor", 0))
    ax, ay, w, h = R.prop_box(p)
    got = _fronts(rec, p, state)
    return got[0] if got else None


def _fronts(rec, p, state=None):
    """Every open tile you can use a piece from: along the front of it, and beside it (Kyle, 18 Dec 2026: "you need to
    click the bed from under it....weird")."""
    from world.town import interiors as R
    tm = R.build(rec, state or get_town(), p.get("floor", 0))
    ax, ay, w, h = R.prop_box(p)
    near = [(p["x"], p["y"] + 1)] + [(x, p["y"] + 1) for x in range(ax - 1, ax + w + 1)] + \
        [(ax - 1, y) for y in range(ay, p["y"] + 1)] + [(ax + w, y) for y in range(ay, p["y"] + 1)]
    out = []
    for xy in near:
        if xy not in out and tm.is_walkable(*xy) and xy not in tm.exit_tiles:
            out.append(xy)
    return out


def npcs(state=None):
    """Your house's working rooms as invisible spots to use: stand in front of the piece and press Space."""
    t = state or get_town()
    rec = house(t)
    from world.town import interiors as R
    if rec is None or not R.enterable(rec):
        return []
    out = []
    for role, p in working(t):
        if role == "guest room":
            continue
        for i, xy in enumerate(_fronts(rec, p, t)):
            out.append({"npc_id": f"town_house_{role.replace(' ', '_')}" + (f"_{i}" if i else ""),
                        "name": role.title(), "zone": R.zone_name(rec["uid"], p.get("floor", 0)), "x": xy[0],
                        "y": xy[1], "greeting": LINES[role], "house_room": role, "house_piece": p["prop"],
                        "invisible": True})
    return out


def station_at(zone, x, y, kind):
    """A forge ("forge") or sawmill ("sawmill") in your house's workshop within a tile of (x, y), else None."""
    t = get_town()
    rec = house(t)
    if rec is None or not str(zone).startswith("Frontier Claim: inside "):
        return None
    from world.town import interiors as R
    want = FORGE if kind == "forge" else SAWMILL
    for role, p in working(t):
        if role != "workshop" or p["prop"] not in want:
            continue
        if R.zone_name(rec["uid"], p.get("floor", 0)) != zone:
            continue
        ax, ay, w, h = R.prop_box(p)
        if ax - 1 <= x <= ax + w and p["y"] - 1 <= y <= p["y"] + 1:
            return p
    return None


# ---------------------------------------------------------------------- sleeping
def rest_cap(member):
    from config import get_exp_needed_for_level
    return int(get_exp_needed_for_level(member.level) * REST_CAP)


def sleep(party, extra=(), state=None, day=None):
    """A night in your own bed. Returns the line to show."""
    t = state or get_town()
    from world.town.works import now
    day = int(now() // 24) if day is None else day
    party.rest_at_inn(extra=list(extra))
    rested_now = day != t.slept_day
    gained = []
    if rested_now:
        t.slept_day = day
        from config import get_exp_needed_for_level
        for m in list(getattr(party, "members", [])) + list(extra):
            if m is None or getattr(m, "level", 60) >= 60:
                continue
            before = int(getattr(m, "rested_xp", 0) or 0)
            m.rested_xp = min(rest_cap(m), before + int(get_exp_needed_for_level(m.level) * NIGHT_REST))
            if m.rested_xp > before:
                gained.append(m)
    talk = False
    guests = guest_rooms(t)
    try:
        from world.bond_manager import get_bond_manager
        from world.banter_manager import get_banter_manager
        bm = get_bond_manager()
        members = bm._members(party)
        ids = [m.recruit_id for m in members]
        if guests and ids:
            for m in members[:guests]:
                b = bm.get(m.recruit_id)
                if b is not None:
                    bm._trust(b, bm_gain("rest"))
            bm.rel.groups.force_rest_scene = True
        talk = bool(ids) and bm.rel.groups.on_rest(ids) if guests else bool(ids) and bm.rel.groups.on_inn_rest(ids)
        if talk:
            get_banter_manager().since_scene = 1e9
    except Exception:                                   # noqa: BLE001
        pass
    bits = ["You sleep in your own bed, and everyone wakes whole."]
    if gained:
        bits.append("You wake rested, so the next stretch of fighting teaches you twice as much.")
    elif not rested_now:
        bits.append("You've had your night's rest today already.")
    if talk:
        bits.append("Over breakfast in the guest rooms, the talk starts before the bread's even cut.")
    return " ".join(bits)


def bm_gain(cause):
    from world.bond_manager import GAIN
    return GAIN.get(cause, 0)


def spend_rested(member, amount):
    """Kill exp with rest behind it: returns the bonus (up to `amount` more), taken from the member's rest."""
    pool = int(getattr(member, "rested_xp", 0) or 0)
    if pool <= 0 or amount <= 0 or getattr(member, "level", 60) >= 60:
        return 0
    bonus = min(pool, int(amount))
    member.rested_xp = pool - bonus
    return bonus


# ---------------------------------------------------------------------- the cellar
def cellar(state=None):
    """Your cellar: a Bank of CELLAR_TABS tabs for the house's tier, kept with the town. Nothing can be bought for it.
    Always your own town's cellar, never the one in a friend's house you're looking round."""
    from world.town.state import own_town
    t = state or own_town()
    rec = house(t)
    want = CELLAR_TABS.get(rec["item"], 1) if rec else 1
    bank = _CellarBank.from_dict(t.cellar) if t.cellar else _CellarBank(tabs_owned=want)
    while len(bank.tabs) < want:
        bank.tabs.append([None] * len(bank.tabs[0]))
        bank.tabs_owned = len(bank.tabs)
    return bank


def save_cellar(bank, state=None):
    from world.town.state import own_town
    (state or own_town()).cellar = bank.to_dict()


from entities.bank import Bank as _Bank          # noqa: E402


class _CellarBank(_Bank):
    """The bank's shape, but its tabs come with the house, never for sale."""

    def next_tab_price(self):
        return None

    def buy_tab(self, party):
        return False, "Your cellar grows with your house."

    def tab_name(self, index):
        return f"Cellar {index + 1}"
