"""A friend's mirror of a group fight running in someone else's game (coop/fight.py).

Kyle, 19 Dec 2026, on the first friend's view: "why does it not look like the original game bro?". So the friend
doesn't get a lookalike; they get the real combat screen (ui/screens/combat_screen.py), drawing a real CombatEngine
that this module builds and keeps in step:

  BUILD (on the roster): the friend's own characters are their own objects; everyone else's characters are rebuilt
  from save data; monsters are spawned as the creatures they are. Together they make an ordinary CombatEngine.
  KEEP IN STEP (every snapshot): health, mana, rage, energy and the other resources, the status effects, the turn
  meters, rows, stances, cooldowns, pets, whose turn it is, the threat tables and the log.

The mirror never runs a turn itself: the combat screen doesn't call its update or any monster's AI, and a choice the
friend makes on it goes to the fight host to be done (coop/fight.Fights.act). So everything the friend sees is the
host's fight, drawn by the same code that draws a solo one: the same hotbar rows, party strip, threat, turn order,
tooltips and targeting.
"""


def _monster(cm, e):
    m = None
    try:
        m = cm.spawn_creature(str(e.get("name")), level=int(e.get("lvl") or 1), zone_name=e.get("zone"))
    except Exception:                                        # noqa: BLE001
        m = None
    if m is None:
        from entities.monster import Monster
        try:
            m = Monster(str(e.get("name")), e.get("tpl") or "beast", int(e.get("lvl") or 1))
        except Exception:                                    # noqa: BLE001
            return None
    m.is_boss = bool(e.get("boss"))
    if e.get("mhp"):
        m.max_health = int(e["mhp"])
    return m


def build(sm, guest, msg):
    """The mirror engine for a roster, or None when it can't be built."""
    from combat.combat_engine import CombatEngine
    from core.game_states import GameState
    from entities.character import Character
    from entities.party import Party
    zm = getattr(sm.states.get(GameState.OVERWORLD), "zone_manager", None)
    cm = getattr(zm, "creature_manager", None)
    objs, allies, foes = {}, [], []
    for e in msg.get("who") or []:
        try:
            n = int(e.get("n"))
        except (TypeError, ValueError):
            continue
        side = e.get("side")
        if side == "ally":
            if e.get("slot") is not None:
                try:
                    c = guest.mine[int(e["slot"])]
                except (IndexError, TypeError, ValueError):
                    continue
            elif isinstance(e.get("char"), dict):
                try:
                    c = Character.from_dict(e["char"])
                except Exception as exc:                     # noqa: BLE001
                    print(f"co-op mirror: couldn't rebuild {e.get('char', {}).get('name')}: {exc}")
                    continue
            else:
                continue
            if e.get("slot") is None:
                c._coop_owner = str(e.get("owner") or "")      # someone else's (keeps it out of our saves too)
            c._coop_player = str(e.get("player") or "")
            objs[n] = c
            allies.append(c)
        elif side == "enemy" and cm is not None:
            m = _monster(cm, e)
            if m is not None:
                objs[n] = m
                foes.append(m)
    if not allies or not foes:
        return None
    # level sync: everyone above the group leader's level at it, the same as on the fight host (coop/levelsync.py)
    from coop.levelsync import sync
    try:
        sync(allies, int(msg.get("sync") or 0))
    except (TypeError, ValueError):
        pass
    party = Party(allies[0])
    party.members = allies
    eng = CombatEngine(allies[0], foes[0], party=party, enemies=foes, zone=msg.get("zone"))
    eng._coop_mirror = True
    eng._coop_objs = objs
    eng.pets = []
    eng.combatants = list(eng.allies) + list(eng.enemies)
    return eng


def apply(eng, snap):
    """Set the mirror to a snapshot of the host's fight."""
    from combat.status_effects import StatusEffect
    objs = eng._coop_objs
    pets = []
    for e in snap.get("who") or []:
        n = e.get("n")
        o = objs.get(n)
        if o is None and e.get("side") == "pet":
            o = _pet(objs, e)
            if o is None:
                continue
            objs[n] = o
        if o is None:
            continue
        if e.get("side") == "pet":
            pets.append(o)
        st = e.get("st") or {}
        o.current_health = max(0, int(e.get("hp") or 0))
        if st.get("max_health") is not None and hasattr(o, "max_health") and not hasattr(o, "ability_book"):
            o.max_health = int(st["max_health"])
        for k in ("current_mana", "current_rage", "current_energy", "current_stance"):
            if k in st and hasattr(o, k):
                setattr(o, k, st[k])
        if isinstance(st.get("sec"), dict) and isinstance(getattr(o, "secondary_resources", None), dict):
            o.secondary_resources = dict(st["sec"])
        if "tm" in st:
            o.turn_meter = float(st["tm"] or 0)
        if st.get("row"):
            o.row = st["row"]
        o._enc_place = e.get("place")
        o._looks_like = e.get("looks")
        o._called, o._drawn_big = e.get("called"), bool(e.get("big"))
        effects = []
        for d in st.get("eff") or []:
            try:
                effects.append(StatusEffect.from_dict(d))
            except Exception:                                # noqa: BLE001
                continue
        o.active_effects = effects
        book = getattr(o, "ability_book", None)
        if book is not None and "cd" in st:
            cd = st["cd"] or {}
            for aid, ab in (getattr(book, "abilities", None) or {}).items():
                ab.current_cooldown = int(cd.get(aid, 0) or 0)
    eng.pets = pets
    eng.combatants = list(eng.allies) + pets + list(eng.enemies)
    eng.encounter_warnings = {k: dict(w, target=objs.get(w.get("target")))
                              for k, w in (snap.get("warns") or {}).items()}
    eng.encounter_track = snap.get("track")
    eng.backdrop = snap.get("scene")
    cur = snap.get("cur")
    eng.current_actor = objs.get(cur) if cur is not None else None
    tables = {}
    for en, tab in (snap.get("threat") or {}).items():
        foe = objs.get(int(en))
        if foe is None:
            continue
        tables[foe] = {objs[int(an)]: v for an, v in tab.items() if int(an) in objs}
    eng.threat_tables = tables
    eng._aggro = {objs[int(en)]: objs.get(an) for en, an in (snap.get("aggro") or {}).items() if int(en) in objs}


def _pet(objs, e):
    """A pet the host's fight has that the mirror doesn't yet (summoned mid-fight)."""
    owner = objs.get(e.get("owner_n"))
    if owner is None or not e.get("tid") or not hasattr(owner, "summon_pet"):
        return None
    taken = {id(o) for o in objs.values()}
    have = [p for p in (owner.all_pets if hasattr(owner, "all_pets") else []) if id(p) not in taken and
            getattr(p, "template_id", None) == e["tid"]]
    if have:
        return have[0]                        # the pet that came with the character (a hunter's, say)
    try:
        ok, pet = owner.summon_pet(e["tid"], name=e.get("name"), additional=bool(getattr(owner, "active_pet", None)))
    except Exception:                                        # noqa: BLE001
        return None
    return pet if ok else None


def num_of(eng, obj):
    """The host's number for one of the mirror's combatants."""
    for n, o in eng._coop_objs.items():
        if o is obj:
            return n
    return None
