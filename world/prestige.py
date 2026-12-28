"""Prestige: back to level 1, with everything else kept, and five more stars to light.

Kyle, 25 Dec 2026: "I want the Prestige to be basically gated. After clearing a heroic dungeon, Atlas sends you a letter to summon you to
Winter Spring to his Cave. He will teach you how to Prestige." "So everything but levels. The story quests in mulgore don't reset." Recruits:
"Each on their own, at 60." The levelling: "a bit faster every time."

WHAT GOES      the level, and the talent points and skills that came with it. Quests can be done again, except Mulgore's story and the
               ones in PRESTIGE_KEEPS_ZONES (world/quest_manager.py). A door that a quest opened stays open (`ever_done`).
WHAT STAYS     everything else: gold, bags, bank, mounts, trades, reputation, friends, the Collection, the Atlas, the town. What you were
               wearing goes in the chest that Atlas keeps for you (`chest`), and it comes back to hand piece by piece as you can wear it.
TAUGHT         once you've finished Atlas's quest (`QUEST`), which his letter starts.
FASTER         XP_A_PRESTIGE more experience for each prestige you've done, up to XP_MOST.
COMPANIONS     everybody with you begins again when you do (Kyle, 26 Dec 2026: "when you prestige they do as well"), and so do the ones at home, who
               keep up with your level from then on. "For recruits you don't use they're never more than 3 prestige below you" (BEHIND, `keep_up`).
               They can do it by themselves too, at 60, one at a time: then they climb it (`climbing`), and asking them back doesn't carry them.
               Nobody who's prestiged earns more than KILL_CAP of a level from one fight.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
XP_A_PRESTIGE, XP_MOST = 25, 150            # 10 and 100 until 27 Dec 2026 (Kyle: "25% more experience per prestige, up to 150% (can be toggled off if wished)")
LEVEL, KILL_CAP, BEHIND = 60, 0.4, 3
QUEST = "pr_look_down"
#: quest files that a prestige leaves alone, besides Mulgore's story: friendships, dailies, trades, the town, and what teaches this
KEEPS_FILES = ("mulgore_", "callboard", "caverns_dailies", "sea_dailies", "recruit_quests", "profession_quests", "specialisations", "town_intro", "harvest_finds",
               "prestige", "climb_", "asher_road")
_KEPT = None


def _qm():
    from world.quest_manager import get_quest_manager
    return get_quest_manager()


def taught():
    q = _qm().quests.get(QUEST)
    return q is not None and q.ever_done


def quicker(party=None):
    """Whether they want the experience that prestiges give (the Difficulty window's switch, Party.prestige_xp)."""
    if party is None:
        from world.player_difficulty import _PARTY as party
    return bool(getattr(party, "prestige_xp", True))


def xp_pct(character):
    if not quicker():
        return 0
    return min(XP_MOST, XP_A_PRESTIGE * int(getattr(character, "prestige_level", 0) or 0))


def kept_quests():
    """The ids that a prestige never resets."""
    global _KEPT
    if _KEPT is None:
        _KEPT = set()
        for f in (ROOT / "data" / "quests").glob("*.json"):
            if f.name.startswith(KEEPS_FILES):
                _KEPT |= {q["quest_id"] for q in json.loads(f.read_text(encoding="utf-8")).get("quests", [])}
    return _KEPT


def by_letter(quest):
    """A quest that a letter started and that's been done. Kyle, 26 Dec 2026: "with prestige I don't think we need the quest start mail to be delivered.
    Not the original ones. But we can have prestige unique ones." So it stays done, its letter doesn't come again, and whatever came after it opens again
    with the person who gives it."""
    from world.quest import QuestStatus
    return quest.status == QuestStatus.COMPLETED and str(quest.giver_npc_id or "").startswith("item:") and quest.quest_id in {r["quest_id"] for r in _letters()}


def _letters():
    from world.quest_mail import rows
    return rows()


def keeps(quest):
    if by_letter(quest):
        return True
    from world.quest_manager import PRESTIGE_KEEPS_ZONES
    slug = {z.lower().replace("'", "").replace(" ", "_") for z in PRESTIGE_KEEPS_ZONES}
    return str(quest.zone or "").lower().replace("'", "").replace(" ", "_") in slug or quest.quest_id in kept_quests() or bool(getattr(quest, "daily", False))


def reset_quests(player=None):
    """Everything that can be done again can be done again. Returns how many."""
    from world.quest import QuestStatus
    n = 0
    for q in _qm().quests.values():
        if q.status == QuestStatus.NOT_STARTED or keeps(q):
            continue
        q.done_before = q.done_before or q.status == QuestStatus.COMPLETED
        q.status = QuestStatus.NOT_STARTED
        n += 1
        for o in q.objectives:
            o.progress = 0
            o.topics_asked = []
    if player is not None:                             # things carried for quests that aren't being done any more
        player.inventory = [i for i in player.inventory if getattr(i, "category", None) != "quest" or getattr(i, "starts_quest_id", None) in kept_quests()]
    return n


def why_not(character, sm=None):
    """None when they can prestige now, else a line saying why not."""
    if not taught():
        return "Nobody's taught you how yet."
    if character.level < LEVEL:
        return f"{character.name} is level {character.level}. It has to be {LEVEL}."
    if getattr(character, "finder_guest", None):
        return f"{character.name} is only here for the dungeon."
    if getattr(character, "tw_saved", None):
        return "Not while you're timewalking."
    try:
        from coop.group import get_groups
        if get_groups().mates():
            return "You're in a group with other players. It's for when you're on your own."
    except Exception:                                               # noqa: BLE001 - no co-op running
        pass
    return None


# ------------------------------------------------------------------------------------------------ the chest
def chest(character):
    c = getattr(character, "prestige_chest", None)
    if not isinstance(c, list):
        c = character.prestige_chest = []
    return c


def _needs(item):
    return int(getattr(item, "required_level", 0) or 0)


def from_chest(character):
    """What they can wear again comes back: onto them if it's better than what's there, and into the bag if it isn't. Returns the names."""
    back, box = [], chest(character)
    for item in sorted(box, key=lambda i: -(getattr(i, "item_level", 0) or 0)):
        if _needs(item) > character.level or getattr(item, "_chest_keep", False):
            continue
        character.inventory.append(item)
        slot = getattr(item, "_chest_slot", None)
        worn = character.equipment.slots.get(slot) if slot else None
        better = worn is None or (getattr(worn, "item_level", 0) or 0) < (getattr(item, "item_level", 0) or 0)
        if better and character.equip_item(item, slot=slot):
            pass
        elif getattr(character, "recruit_id", None):
            character.inventory.remove(item)                        # not in a companion's own pack, where nobody'd look for it: it's in the chest
            item._chest_keep = True
            continue
        elif len(character.inventory) > character.inventory_capacity:
            character.inventory.remove(item)                        # no room: it'll keep till the next level
            continue
        box.remove(item)
        back.append(item.name)
    return back


def _pack_away(character):
    """Everything that's worn and can't be worn at level 1 goes in the chest; what can be stays on."""
    for slot, item in list(character.equipment.slots.items()):
        if item is None or _needs(item) <= 1:
            continue
        character.equipment.slots[slot] = None
        item._chest_slot = slot
        chest(character).append(item)


def _something_to_wear(character):
    """White clothes and a weapon, in the places that are empty now."""
    from entities.starting_gear import grant_starting_gear
    kept = {s: i for s, i in character.equipment.slots.items() if i is not None}
    had = list(character.inventory)
    grant_starting_gear(character)
    white = {i.name for s, i in character.equipment.slots.items() if i is not None and kept.get(s) is not i}
    white |= {getattr(i, "name", None) for i in character.inventory if not any(i is h for h in had)}
    for s, i in kept.items():
        character.equipment.slots[s] = i
    # last time's white clothes don't pile up in the bag (found by the climber monkey: forty pairs of Worn Boots by the eleventh)
    character.inventory = [i for i in had if not (getattr(i, "name", None) in white and getattr(i, "rarity", None) == "common" and _needs(i) <= 1)]


# ------------------------------------------------------------------------------------------------ doing it
def begin_again(character):
    """The level goes and a prestige comes. Character.prestige() is this."""
    if character.level < LEVEL:
        return False
    if hasattr(character, "revert_form") and getattr(character, "current_form", None):
        character.revert_form()
    character.dismiss_pet()
    for tree in character.talent_trees.values():
        for node in tree.nodes.values():
            while node.points_spent > 0:
                node.refund_point()
    _pack_away(character)
    character.prestige_level += 1
    character.level, character.experience = 1, 0
    character.free_sky = True
    _something_to_wear(character)
    character.hotbar_autofilled_ids = set()
    character._apply_level_scaling()
    character._grant_talent_points()
    character._recalculate_derived_stats()
    character._refresh_ability_ranks()
    character._sync_talent_unlocked_abilities()
    character._sync_talent_procs()
    character._prune_unlearned_hotbar()
    character._autofill_hotbar()
    character.current_health, character.current_mana = character.health, character.mana
    return True


def prestige(sm, character, start_id=None):
    """The whole thing, for you or for a companion. -> (ok, line). `start_id`: where you wake up, when it's you (world/start_zones.py)."""
    no = why_not(character, sm)
    if no:
        return False, no
    party = sm.get_party()
    if not begin_again(character):
        return False, "It didn't take."
    if character is not party.player:
        character.climbing = True                                    # by themselves: asking them back later doesn't carry them up it
        return True, f"{character.name} begins again. Prestige {character.prestige_level}."
    reset_quests(character)
    from world import asher
    asher.sync(party, "")                                            # his quests have gone, so he has
    from world.recruit_manager import get_recruit_manager
    get_recruit_manager().recruited_ids.discard("asher")             # and he's outside that cave again
    get_recruit_manager().dismissed_characters.pop("asher", None)
    from world import challenges
    challenges.begin(party)                                          # last climb's are over, and it's level 1: pick again
    _all_of_us(party)
    _home_they_go(party)
    box = getattr(party, "mail", None)
    if box is not None:                                              # a letter that you never followed up can come again, and the rest never do
        done = {r["id"] for r in _letters() if (q := _qm().quests.get(r["quest_id"])) is not None and q.ever_done}
        box.sent_starters = {s for s in box.sent_starters if s in done}
    from world.start_zones import get_start
    st = get_start(start_id)
    tm = _tm()
    tm.town_steps_left = 0                                           # The Claim's yours to go to from the first step
    tm.bind = {"zone": st.zone_name, "x": st.x, "y": st.y, "name": st.label}
    zm = sm._live_zone_manager()
    if zm is not None:
        zm.transition_to_zone(st.zone_name, st.x, st.y, via_portal=False)
    return True, f"Prestige {character.prestige_level}. You've {_left(character)} to spend in the sky."


def _left(character):
    from world.constellation import left
    n = left(character)
    return f"{n} point" + ("" if n == 1 else "s")


def _tm():
    from world.travel_manager import get_travel_manager
    return get_travel_manager()


def _again(character, counts=True):
    """A companion begins again because you have: the same as if they'd done it themselves, whatever level they'd got to."""
    was, before = character.level, character.prestige_level
    if character.level < LEVEL:
        character.level = LEVEL                                      # begin_again wants 60; they get there in your company every time
    begin_again(character)
    if not counts:
        character.prestige_level = before
    character.climbing = False
    return was


def _all_of_us(party):
    """Everybody with you, and everybody at home, begins again beside you."""
    me = party.player
    for m in list(party.members) + list(party.bench):
        if m is me or getattr(m, "recruit_id", None) in (None, "asher") or getattr(m, "finder_guest", None) or getattr(m, "_coop_owner", None):
            continue
        if m.level > 1:
            _again(m)
        keep_up(m, me)
    from world.recruit_manager import get_recruit_manager
    rm = get_recruit_manager()
    for rid, snap in rm.dismissed_characters.items():                # done when they're next asked along (RecruitManager.build_or_restore)
        if rid != "asher" and rid not in rm.recruited_ids and int(snap.get("level") or 1) > 1:
            snap["begin_again"], snap["climbing"] = True, False


def keep_up(character, player=None):
    """A companion's never more than BEHIND prestiges behind you. The stars for the ones they're given are lit for them, and the first change is free."""
    if player is None:
        from world.player_difficulty import _PARTY
        player = getattr(_PARTY, "player", None)
    if player is None or character is player or not getattr(character, "recruit_id", None) or character.recruit_id == "asher":
        return 0
    floor = int(getattr(player, "prestige_level", 0) or 0) - BEHIND
    n = floor - int(getattr(character, "prestige_level", 0) or 0)
    if n <= 0:
        return 0
    character.prestige_level = floor
    character.free_sky = True
    from world.constellation import suggest
    suggest(character)
    return n


def _home_they_go(party):
    """Companions who are far above you now wait at home, with no hard feelings and no break to sit out."""
    from world.bond_manager import get_bond_manager
    from world.recruit_manager import CATCHUP, get_recruit_manager
    bm, rm, gone = get_bond_manager(), get_recruit_manager(), []
    for m in list(party.members) + list(party.bench):
        if m is party.player or m.level - party.player.level <= CATCHUP:
            continue
        b = bm.get(getattr(m, "recruit_id", None))
        if b is not None and b.in_party:
            b.in_party, b.last_with_you = False, bm.deeds
        rm.dismiss(m)
        party.remove_member(m)
        gone.append(m.name)
    return gone
