"""One module for each class weapon (tools/build_class_weapons.py), and the few words that they write their objectives in."""


def key(zone):
    return zone.lower().replace(" ", "_").replace("'", "")


def talk(item, label):
    return {"type": "deliver", "target": item, "count": 1, "label": label}


def look(zone, label, spots):
    return {"type": "steps", "zone": key(zone), "zone_name": zone, "label": label, "spots": [{"x": x, "y": y, "r": r, "text": t} for x, y, r, t in spots]}


def kill(name, count, zone):
    return {"type": "kill", "target": name, "count": count, "zone": key(zone)}


def boss_down(name, place, zone=None, heroic=False):
    out = {"type": "kill_boss", "target": name, "count": 1, "label": f"Defeat {name} " + (f"on a heroic run of {place}" if heroic else f"in {place}")}
    if zone:
        out["zone"] = zone
    if heroic:
        out["heroic"] = True
    return out


def fetch(item, count=1):
    return {"type": "fetch", "target": item, "count": count}


def fight(fid, label):
    return {"type": "fight", "target": fid, "count": 1, "label": label}


def who(npc_id, name, zone, x, y, race, gender, art, greeting):
    """Somebody in a chain. art is the folder under assets/npcs."""
    return {"npc_id": f"clw_{npc_id}", "name": name, "zone": key(zone), "zone_name": zone, "x": x, "y": y, "facing": "down", "race": race, "gender": gender, "art_dir": f"assets/npcs/{art}", "greeting": greeting}


def step(cid, n, title, zone, frm, to, asks, do, yes, done):
    """One quest. The first one has nobody to give it (frm None): it starts from what dropped."""
    q = dict(id=f"clw_{cid}_{n}", title=title, zone=zone, to=f"clw_{to}", asks=asks, do=do, yes=yes, done=done)
    if frm:
        q["frm"] = f"clw_{frm}"
    return q


# ------------------------------------------------------------------------------------------------ what a weapon does, with its own numbers
def buff(eid, name, turns, **stats):
    return {"effect_id": f"clw_{eid}", "name": name, "effect_type": "buff", "duration": turns, "stat_mods": stats, "on_target": False}


def ward(eid, name, turns, share, healed=False):
    return {"effect_id": f"clw_{eid}", "name": name, "effect_type": "buff", "duration": turns, "stat_mods": {}, "absorb_pct_max_health": share, "on_target": False, **({"on_healed": True} if healed else {})}


def curse(eid, name, turns, **stats):
    return {"effect_id": f"clw_{eid}", "name": name, "effect_type": "debuff", "duration": turns, "stat_mods": stats, "on_target": True}


def dot(eid, name, turns, school, coef, attack=False):
    return {"effect_id": f"clw_{eid}", "name": name, "effect_type": "dot", "duration": turns, "potency": 0, "damage_school": school, "power_coef": coef, "on_target": True, **({"power": "attack"} if attack else {})}


def hot(eid, name, turns, coef):
    return {"effect_id": f"clw_{eid}", "name": name, "effect_type": "hot", "duration": turns, "heal_total": 0, "heal_power_coef": coef, "on_healed": True, "on_target": False}


def proc(on, chance, icd, describe, *effects, **more):
    out = {"trigger": f"on_{on}", "chance": chance, "icd": icd, "describe": describe, **more}
    if effects:
        out["apply_effect"] = list(effects) if len(effects) > 1 else effects[0]
    return out


def form(fkey, label, name, slot, weapon, identity, icon, primary, secondary, effect, flavor):
    return dict(key=fkey, label=label, name=name, slot=slot, weapon=weapon, identity=identity, icon=icon, primary=primary, secondary=secondary, effect=effect, flavor=flavor)
