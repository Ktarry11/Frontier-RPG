"""Asher on the road: the friend from the Burning Blade Coven, who writes now and then to ask for a hand.

Kyle, 25 Dec 2026: "When you go to assist him he will join your party and force someone on the bench for the duration of the quest. He gets a shit
load stronger as the game progresses. You'll last see him helping to reclaim the fallen bluffs. He won't fight with you but he'll be fucking strong by then."

HOW IT GOES. data/quests/asher_road.json (written by tools/build_asher_road.py) has five meetings, about ten levels apart. Each one's a letter that
starts a quest (data/quests/mail_starters.json), a camp where he's waiting, and work. "with" says which of his quests he comes along for, and where:

  while one of those is in your journal with something left to do, and you're in one of its zones, he's in your party.
      Nobody can send him home, and nobody can change what he wears. If there's no room somebody sits on the bench until he goes.
  leave the zones and he waits. Come back and he's there.
  finish what there was to do and he goes on ahead to the camp, which is where you hand it in.

`sync` works all of that out from the journal every time that it's called (the overworld calls it), so a load, a prestige, a quest that's given up and a
hearthstone all come out right. What it has to remember is TravelManager.asher: {"quest", "benched"}.

He's two levels above you, or a bit more later on, and POWER is how he measures against somebody ordinary in your party.
"""
import json
from pathlib import Path

_PATH = Path(__file__).resolve().parent.parent / "data" / "quests" / "asher_road.json"
_ROAD = None
ART = _PATH.parent.parent.parent / "assets" / "npcs" / "recruits"

#: (level, how hard his own abilities hit against what's written in data/abilities/asher_unique.json). Measured with tools/sim_asher.py.
POWER = ((5, 1.0), (8, 1.0), (17, 0.47), (27, 1.85), (39, 4.0), (52, 4.9), (62, 3.9), (65, 3.9))


def road():
    global _ROAD
    if _ROAD is None:
        try:
            _ROAD = json.loads(_PATH.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            _ROAD = {"with": {}, "there": {}}
    return _ROAD


def power(level):
    pts = POWER
    if level <= pts[0][0]:
        return pts[0][1]
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if level <= b:
            return x + (y - x) * (level - a) / (b - a)
    return pts[-1][1]


def level_beside(level):
    """His level when he's with somebody of this one: two above at fifteen, five above by the end."""
    return min(65, level + 2 + max(0, level - 15) // 14)


# ------------------------------------------------------------------------------------------------ who he is
def build(player_level):
    """Asher as he is by now: his own abilities and his own gear, at his own level."""
    from entities.character import Character
    from world.recruit_manager import RecruitNPC, background_layers_for, get_recruit_manager
    npc = get_recruit_manager().recruits["asher"]
    c = Character(npc.name, npc.char_class, level_beside(player_level))
    c.row, c.locked_spec, c.recruit_id = npc.row, npc.spec, npc.recruit_id
    c.backstory, c.background_sections, c.background_layers = npc.backstory, dict(npc.background_sections), background_layers_for(npc.recruit_id)
    RecruitNPC.build_asher_ability_book(c)
    _dress(c)
    c.current_health, c.current_mana = c.health, c.mana
    return c


#: slot: (name, the level he's got it from). The first ones are what he was wearing in the Coven.
GEAR = (("chest", "Family Breastplate", 1), ("legs", "Family Greaves", 1), ("main_hand", "Judgment's Weight", 1), ("feet", "Good Boots", 10), ("hands", "Work Gloves", 10),
        ("shoulder", "Mended Pauldrons", 20), ("waist", "Belt With One More Hole In It", 20), ("head", "Plain Steel Helm", 30), ("wrist", "Traded-For Bracers", 30),
        ("back", "Road Cloak", 40), ("neck", "Little Brass Whistle", 50))


def _dress(c):
    """Everything he wears is a little better than what's about at his level, and it's always the same names."""
    import random
    from entities.item import Item
    from entities.loot_generator import LootGenerator
    from gear_icons import pick_armor_icon
    gen, lv = LootGenerator(), c.level
    rarity, il = ("rare" if lv < 40 else "epic"), lv + (4 if lv < 40 else 6)
    state = random.getstate()
    try:
        for slot, name, start in GEAR:
            if lv < start:
                continue
            random.seed(f"asher:{slot}:{lv}")
            it = gen.generate_item_for_class("Paladin", il, slot=slot, rarity=rarity, player_level=60, stat_template="str_physical", weapon_type="mace_2h" if slot == "main_hand" else None)
            if it is None:
                continue
            it.name, it.required_level, it.sell_price, it.item_id = name, 1, 0, f"asher_{slot}_{lv}"
            it.icon_id = "gear_inv_hammer_05" if slot == "main_hand" else pick_armor_icon(slot, "plate", seed=f"asher:{slot}") if it.armor_type == "plate" else it.icon_id
            c.equipment.equip(it)
        c.equipment.equip(Item(item_id=f"asher_ring_{lv}", name="Worn Wedding Ring", slot="ring", item_level=1, rarity="common", armor_type=None, weapon_type=None, stat_template=None,
                               primary_stats={}, secondary_stats={}, armor_value=0, required_level=1, sell_price=0, flavor_text="", icon_id=None))
    finally:
        random.setstate(state)
    c._recalculate_derived_stats()


# ------------------------------------------------------------------------------------------------ whether he's with you
def _tm():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def state(tm=None):
    s = getattr(tm or _tm(), "asher", None)
    return s if isinstance(s, dict) else None


def look(level=None):
    """Which of his three looks he's wearing (assets/npcs/recruits/asher_<n>, assets/ui/portraits/asher_<n>.png): what his family gave him in the Valley,
    what he's picked up on the road since, and full plate at 60 (first seen at the foot of the Bluffs). Kyle, 26 Dec 2026: "2 or 3 sprites that change as you see him at higher level"."""
    from world import player_difficulty
    who = getattr(player_difficulty._PARTY, "player", None)
    if level is None:
        level = getattr(who, "level", 1)
    return at_least(1 if level < 12 else 2 if level < 60 else 3)


#: from this many prestiges on he isn't in the Valley or at the foot of the Bluffs any more
GONE = 10


def climbs():
    from world import player_difficulty
    return int(getattr(getattr(player_difficulty._PARTY, "player", None), "prestige_level", 0) or 0)


def _seen():
    """He's shown you the new armor, so he's in it from now on."""
    from world.quest_manager import get_quest_manager
    q = get_quest_manager().quests.get("ash_before_you_go_up")
    return q is not None and q.ever_done


def at_least(n):
    """He never goes back to how he began, once you have: the third look from your first prestige, and the fourth from your tenth."""
    p = climbs()
    if p >= GONE:
        return 4 if (ART / "asher_4" / "down.png").exists() else 3
    return 3 if p or _seen() else n


def picture(art_dir):
    """The folder to draw him from, for the one that a camp or a recruit asks for."""
    tail = str(art_dir).rsplit("asher", 1)[-1].strip("_/")
    return f"assets/npcs/recruits/asher_{at_least(int(tail)) if tail else look()}"


def is_him(c):
    return getattr(c, "recruit_id", None) == "asher"


def wanted(zone_name, qm=None):
    """The quest that he'd be beside you for in this zone, or None."""
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    from world.zone_keys import zone_key
    qm, here = qm or get_quest_manager(), zone_key(zone_name or "")
    for qid, zones in road()["with"].items():
        q = qm.quests.get(qid)
        if q is not None and q.status == QuestStatus.ACTIVE and here in {zone_key(z) for z in zones}:
            return qid
    return None


def gone(foot=False):
    """Whether he's moved on for good from the cave, or from the foot of the Bluffs once what he's got to say there has been said."""
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    q = get_quest_manager().quests.get("ash_the_bottom_of_the_hill")
    return climbs() >= GONE and (not foot or q is None or q.status == QuestStatus.COMPLETED)


def at_camp(npc_id, qm=None):
    """Whether he's standing at this one of his camps just now: from the day his letter's opened until the last of it's handed in, but not while he's out with
    you or waiting for you somewhere on the road. None when it isn't one of his."""
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    quests = road()["there"].get(npc_id)
    if quests is None:
        return None
    qm = qm or get_quest_manager()
    got = [qm.quests[i] for i in quests if i in qm.quests]
    if not got or got[-1].status == QuestStatus.COMPLETED or got[0].status == QuestStatus.NOT_STARTED:
        return False
    return not any(q.status == QuestStatus.ACTIVE and q.quest_id in road()["with"] for q in got)


def sync(party, zone_name, say=None):
    """Bring him in, or see him off. Returns "came", "went" or None."""
    if party is None or getattr(party, "player", None) is None:
        return None
    tm = _tm()
    st, him = state(tm), next((m for m in list(party.members) + list(party.bench) if is_him(m)), None)
    want = wanted(zone_name)
    if want and st and him is not None:
        if st["quest"] != want:
            st["quest"] = want
        if him in party.bench:                                      # nobody sits him down
            party.bench.remove(him)
            _make_room(party, st)
            party.members.append(him)
        return None
    if want and him is None:
        him = build(party.player.level)
        st = tm.asher = {"quest": want, "benched": None}
        sat = _make_room(party, st)
        party.members.append(him)
        if say:
            say(f"Asher's with you." + (f" {sat.name} is on the bench until he goes." if sat is not None else ""))
        return "came"
    if st and not want:
        _off(party, him, st)
        tm.asher = None
        if say and him is not None:
            say("Asher's gone on ahead to the camp." if _done(st["quest"]) else "Asher's holding things here. He'll be waiting when you come back.")
        return "went"
    return None


def _done(qid):
    from world.quest import QuestStatus
    from world.quest_manager import get_quest_manager
    q = get_quest_manager().quests.get(qid)
    return q is not None and q.status in (QuestStatus.READY_TO_TURN_IN, QuestStatus.COMPLETED)


def _make_room(party, st):
    """Somebody sits down for him when the party's full: one of the ones who hit things, the lowest level first, and never you."""
    from combat.party_role import role_of
    if not party.is_full():
        return None
    could = [m for m in party.members if m is not party.player and not is_him(m)]
    if not could:
        return None
    m = min(could, key=lambda c: (role_of(c) != "dps", c.level))
    party.members.remove(m)
    party.bench.append(m)                                           # over the bench's limit if it has to be: it's only till he goes
    st["benched"] = getattr(m, "recruit_id", None) or m.name
    return m


def _off(party, him, st):
    if him is not None:
        party.remove_member(him)
    who = st.get("benched")
    back = next((m for m in party.bench if who and (getattr(m, "recruit_id", None) or m.name) == who), None)
    if back is not None:
        party.activate_member(back)


#: something out of his own pack when a quest's handed in: {quest: [(consumable, how many)]}
GIFTS = {"ash_the_bottom_of_the_hill": [("healing_potion_major", 5), ("mana_potion_major", 5)]}


def gift(quest_id, player):
    from entities.consumable_manager import get_consumable_manager
    for cid, n in GIFTS.get(quest_id, ()):
        c = get_consumable_manager().get_consumable(cid, n)
        if c is not None:
            player.add_consumable(c)
