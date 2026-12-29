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
