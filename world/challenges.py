"""Challenges: harder ways to climb from 1 to 60, picked at level 1 and dropped whenever you like.

Kyle, 26 Dec 2026: "at lvl 1 we should have a challenge option to do weird shit. Like...1 to 60 with harder world, or iron man, or solo, or clear
certain Dungeons before a certain level. Or only exp from quests, or only exp from crafting. Or no exp unless it's orange quest." And: "we can
cancel the challenge at any point if it's too hard but can't pick them up past lvl 1. So no one is ever ever locked in. Rewards could be more
prestige points, mounts, titles, unique sprites etc."

Kept with the save (Party.challenges: {"on": {id: {}}, "lost": {id: why}, "kept": {id: how many times}}). Whatever's still on when you reach 60 is
kept: its points go to you and to every companion with you (Character.challenge_points, world/constellation.points), and the achievements read
"kept" (world/achievements.py). Losing or dropping one takes nothing else away.

WHERE EACH ONE'S READ
  experience     `xp` (Party.award_experience, and `craft_xp` in the crafting managers)
  who comes      `no_company` (RecruitManager.block_reason, the dungeon finder)
  the world      world/player_difficulty.get, and world/xp_rate.current: with any challenge on, the Difficulty window's own settings don't count
  what's used    `no_ride`, `no_buy`, `no_wear`, `no_potion`: a reason in words, or None, asked where each of those happens
  losing         `after_fight` (CombatEngine) and `tick` (the overworld, four times a second)
"""
from collections import OrderedDict

LEVEL = 60
C = OrderedDict()


def _c(cid, name, points, text, **kw):
    C[cid] = {"id": cid, "name": name, "points": points, "text": text, **kw}


_c("hard", "The Hard Road", 3, "Monsters in the open world and in dungeons have 50% more health and deal 25% more damage.", clash=("cruel", "grows"), world=(1.5, 1.25), title="the Hard-Bitten")
_c("cruel", "The Cruel Road", 5, "Monsters in the open world and in dungeons have twice the health and deal 50% more damage.", clash=("hard", "grows"), world=(2.0, 1.5), title="Who Took the Cruel Road")
_c("grows", "The World Grows With You", 4, "Monsters in the open world and in dungeons are as much stronger as your party's stars make you. At 120 points each that's twice the health and half again the damage.",
   clash=("hard", "cruel"), world="stars", title="Who Let It Grow")
_c("wipe", "No Second Chances", 2, "It's lost if your whole party is beaten in a fight.", title="the Undefeated")
_c("fall", "Never Fall", 4, "It's lost if you fall in a fight, even once, and even if your party wins.", title="Who Never Fell")
_c("alone", "Alone", 5, "Nobody comes with you.", clash=("pair", "kin"), most=0, title="the Solitary")
_c("pair", "Just the Two of Us", 3, "One companion at a time, and no more.", clash=("alone",), most=1, title="Half of a Pair")
_c("kin", "Birds of a Feather", 2, "Only companions of your own class can come.", clash=("alone",), title="the Clannish")
_c("story", "Storyteller", 2, "Only quests give experience. They give 50% more.", clash=("kill", "craft"), xp={"quest": 1.5}, title="the Teller")
_c("kill", "Nothing but the Fight", 2, "Only winning fights gives experience.", clash=("story", "craft", "orange"), xp={"kill": 1.0}, title="Who Only Fought")
_c("craft", "Maker's Road", 5, "Only crafting and gathering give experience. They give three times as much, to everybody with you.", clash=("story", "kill", "orange"), xp={"craft": 3.0}, title="the Self-Made")
_c("orange", "Orange or Nothing", 3, "Only quests that are orange or red to you give experience. They give twice as much.", clash=("kill", "craft"), xp={"quest": 2.0}, orange=True, title="Who Aimed Too High")
_c("clock", "Against the Clock", 3, "Beat the last boss of each of these on time: {clock}.", title="the Punctual")
_c("thrift", "Earned, Not Bought", 1, "You can't buy anything on the auction house, or gear from a vendor.", title="the Thrifty")
_c("green", "Nothing Fancy", 2, "You can't wear anything better than green.", title="the Plain")
_c("foot", "On Foot", 1, "You can't ride or take a wind rider.", title="the Footsore")
_c("dry", "Dry Throat", 1, "Nobody in your party can use potions, bandages, elixirs or flasks.", title="the Dry")
#: dungeon -> the level you mustn't pass before it's done
CLOCK = OrderedDict([("Ragefire Chasm", 16), ("Wailing Caverns", 22), ("Shadowfang Keep", 26), ("Razorfen Kraul", 33), ("Scarlet Monastery: Cathedral", 43), ("Uldaman", 46), ("Scholomance", 59)])
C["clock"]["text"] = C["clock"]["text"].format(clock=", ".join(f"{d.split(': ')[-1]} by level {n}" for d, n in CLOCK.items()))


# ------------------------------------------------------------------------------------------------ whose they are
def party():
    from world import player_difficulty
    return player_difficulty._PARTY


def state(p=None):
    p = p or party()
    if p is None:
        return {"on": {}, "lost": {}, "kept": {}}
    s = getattr(p, "challenges", None)
    if not isinstance(s, dict):
        s = p.challenges = {}
    for k in ("on", "lost", "kept"):
        if not isinstance(s.get(k), dict):
            s[k] = {}
    return s


def on(cid, p=None):
    return cid in state(p)["on"]


def active(p=None):
    return [C[c] for c in state(p)["on"] if c in C]


def can_pick(p=None):
    """Only at level 1, before you've got anywhere."""
    p = p or party()
    return p is not None and p.player.level == 1


def _companions(p):
    return [m for m in list(p.members) + list(p.bench) if m is not p.player and not getattr(m, "_coop_owner", None) and getattr(m, "recruit_id", None) != "asher"]


def why_not(cid, p=None):
    """Why this one can't be picked now, or None."""
    p, c = p or party(), C[cid]
    if not can_pick(p):
        return "Challenges can only be picked at level 1."
    for x in c.get("clash", ()):
        if on(x, p):
            return f"It doesn't go with {C[x]['name']}."
    if "most" in c and len(_companions(p)) > c["most"]:
        return "Say goodbye to your companions first." if not c["most"] else "Say goodbye to all but one of your companions first."
    if cid == "kin" and any(m.char_class != p.player.char_class for m in _companions(p)):
        return f"Everybody with you has to be a {p.player.char_class} first."
    if cid == "green" and any(_too_fancy(i) for i in p.player.equipment.slots.values() if i):
        return "Take off anything better than green first."
    return None


def pick(cid, p=None):
    """-> (ok, line)."""
    no = why_not(cid, p)
    if no:
        return False, no
    s = state(p)
    s["on"][cid] = {}
    s["lost"].pop(cid, None)
    return True, f"{C[cid]['name']} is on. You can drop it whenever you like."


def drop(cid, p=None):
    """Give one up. Nothing's lost but the challenge. At level 1 it's as if it had never been picked."""
    s = state(p)
    if cid not in s["on"]:
        return False, ""
    s["on"].pop(cid)
    if not can_pick(p):
        s["lost"][cid] = "You dropped it."
    return True, f"{C[cid]['name']} is off."


def lose(cid, why, p=None):
    s = state(p)
    if s["on"].pop(cid, None) is None:
        return None
    s["lost"][cid] = why
    line = f"Challenge lost: {C[cid]['name']}. {why}"
    NEWS.append(line)
    return line


#: lines for the overworld to show (tick returns and clears them)
NEWS = []


def begin(p=None):
    """A new climb: what was lost last time is forgotten."""
    s = state(p)
    s["on"], s["lost"] = {}, {}


# ------------------------------------------------------------------------------------------------ what they change
def _any_xp(p):
    return [c for c in active(p) if c.get("xp")]


def xp(p, amount, source, quest=None):
    """What an amount of experience comes to. `source`: quest, kill, craft or other."""
    if p is None or not state(p)["on"]:
        return amount
    rules = _any_xp(p)
    if not rules:
        return amount
    m = 1.0
    for c in rules:
        if source not in c["xp"]:
            return 0
        if c.get("orange") and not _orange(p, quest):
            return 0
        m = max(m, c["xp"][source])
    return int(round(amount * m))


def craft_xp(character, amount):
    """The same for something made or gathered, which the crafting managers give straight to one person."""
    p = party()
    if p is None or character is not p.player:
        return amount
    from world.world_buff import times as this_week
    n = xp(p, int(round(amount * this_week("craft"))), "craft")
    if on("craft", p):                                              # or your companions would never get past level 1
        for m in _companions(p):
            m.gain_experience(n)
    return n


def _orange(p, quest):
    """Whether the quest was orange or red to you when it was handed in, by the journal's own colors (combat/difficulty.py)."""
    from combat.difficulty import band_for, party_average_level
    return quest is not None and band_for(quest.quest_level, party_average_level(p, fallback=p.player.level)) in ("orange", "red")


def world_floor(cat, what, p=None):
    """What a harder world sets a kind of place to, or None (world/player_difficulty.get)."""
    p = p or party()
    if p is None or cat not in ("open", "dungeon"):
        return None
    row = [c["world"] for c in active(p) if "world" in c]
    if row == ["stars"]:
        from world.quest_fights import star_strength
        return star_strength()[what]
    return max(r[0 if what == "health" else 1] for r in row) if row else None


def no_company(p, char_class, joining=1):
    """Why somebody of this class can't come along, or None."""
    if p is None or not state(p)["on"]:
        return None
    n = len(_companions(p))
    for c in active(p):
        if "most" in c and n + joining > c["most"]:
            return f"You're doing {c['name']}: {c['text'][0].lower()}{c['text'][1:]}"
    if on("kin", p) and char_class != p.player.char_class:
        return "You're doing Birds of a Feather: only companions of your own class can come."
    return None


def no_ride():
    return "You're doing On Foot: you can't ride or take a wind rider." if on("foot") else None


def no_buy(gear=False, auction=False):
    return "You're doing Earned, Not Bought: nothing from the auction house, and no gear from vendors." if (gear or auction) and on("thrift") else None


def _too_fancy(item):
    return str(getattr(item, "rarity", "common")) in ("rare", "epic", "legendary", "artifact") and getattr(item, "slot", "") not in ("bag", "tabard", "shirt")


def no_wear(character, item):
    p = party()
    if p is None or character is not p.player or not on("green", p) or not _too_fancy(item):
        return None
    return "You're doing Nothing Fancy: you can't wear anything better than green."


def no_potion(kind):
    if kind in ("meal", "drink", "food", "revive", "bandage") or not on("dry"):
        return None
    return "You're doing Dry Throat: nobody in your party can use that."


# ------------------------------------------------------------------------------------------------ losing them, and keeping them
def after_fight(p, won):
    """From the end of every fight (CombatEngine._check_end)."""
    if p is None or not state(p)["on"]:
        return
    if not won:
        lose("wipe", "Your party was beaten.", p)
    if not p.player.is_alive() or getattr(p.player, "_fell_this_fight", False):
        lose("fall", "You fell in a fight.", p)


def note_fall(p, character):
    if p is not None and character is getattr(p, "player", None) and on("fall", p):
        lose("fall", "You fell in a fight.", p)


def _last_boss(dungeon):
    from world import atlas, mythic
    d = next((x for x in atlas.catalogue() if x["run"] == dungeon), None)
    if d is None:
        return None
    return mythic.final_boss(dungeon) if d.get("mythic") else (d.get("bosses") or [None])[-1]


def note_boss(p, name):
    """A boss has been beaten: for the clock, which counts this climb's and not an old one's."""
    if p is None or not on("clock", p):
        return
    for d in CLOCK:
        if _last_boss(d) == name:
            state(p)["on"]["clock"][d] = p.player.level


def clock_left(p=None):
    """[(dungeon, by level, done)]."""
    got = state(p)["on"].get("clock") or {}
    return [(d, n, d in got) for d, n in CLOCK.items()]


def tick(p):
    """Anything that's been lost, and everything that's kept at 60. -> lines to show."""
    if p is None:
        return []
    s = state(p)
    if s["on"]:
        n = len(_companions(p))
        for c in active(p):
            if "most" in c and n > c["most"]:
                lose(c["id"], "Too many people came along.", p)
        if on("kin", p) and any(m.char_class != p.player.char_class for m in _companions(p)):
            lose("kin", "Somebody of another class came along.", p)
        if on("clock", p):
            late = next((d for d, by, done in clock_left(p) if not done and p.player.level > by), None)
            if late:
                lose("clock", f"{late} wasn't done by level {CLOCK[late]}.", p)
        if p.player.level >= LEVEL:
            finish(p)
    out, NEWS[:] = list(NEWS), []
    return out


def finish(p):
    """Level 60 with something still on: it's kept."""
    s = state(p)
    got = [c for c in active(p)]
    if not got:
        return 0
    n = sum(c["points"] for c in got)
    for m in [p.player] + _companions(p):
        if m is p.player or getattr(m, "recruit_id", None):
            m.challenge_points = int(getattr(m, "challenge_points", 0) or 0) + n
    for c in got:
        s["kept"][c["id"]] = int(s["kept"].get(c["id"], 0)) + 1
    s["most"] = max(int(s.get("most", 0) or 0), len(got))
    s["on"] = {}
    names = ", ".join(c["name"] for c in got)
    NEWS.append(f"Challenge{'s' if len(got) > 1 else ''} kept: {names}. {n} point{'s' if n != 1 else ''} for the sky.")
    return n
