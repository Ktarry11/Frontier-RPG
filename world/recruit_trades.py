"""The trades that recruits already have when you meet them (Kyle, 31 Dec 2026).

"They can arrive with 1 main profession and maybe 1 secondary profession. You can make them learn other ones but they'll never discard their main profession. Also craftsman codex won't work on them. Players still need to
level up the recruits professions like anything else." And: "low levels like Ama could start with first aid and tailoring, but since she's like level 7, her skills would be low."

Who has what is data/npcs/recruit_trades.json, by who they were on Earth. How good they are goes by the level they join at: MAIN points a level in the main one and SECOND in the other, which is a bit behind somebody who's
kept at it, and never past what the trainers would've sold them. They know the trainers' recipes up to there. After that it's up to you.
"""
import json
from pathlib import Path

PATH = Path(__file__).resolve().parent.parent / "data" / "npcs" / "recruit_trades.json"
MAIN, SECOND = 4, 3
SLOTS = 3                      # a codex is read by whoever buys it, and that's always you
_DATA = None


def trades():
    global _DATA
    if _DATA is None:
        try:
            _DATA = json.loads(PATH.read_text(encoding="utf-8"))["trades"]
        except (OSError, ValueError, KeyError):
            _DATA = {}
    return _DATA


def of(recruit_id):
    """(main, secondary or None), or (None, None) for somebody who hasn't got one."""
    return tuple(trades().get(recruit_id or "") or (None, None))


def main_of(character):
    return of(getattr(character, "recruit_id", None))[0]


def start(level, a_level):
    """(skill, tier) for somebody joining at this level."""
    from world.profession_manager import tiers
    skill, tier = max(1, int(level) * a_level), 0
    for i, t in enumerate(tiers()):
        if level >= t["required_level"] and t["cap"] <= 300:
            tier = i
            if skill <= t["cap"]:
                break
    return min(skill, tiers()[tier]["cap"]), tier


def settle(character):
    """Give a recruit what they came with, once. Safe to call on anybody, any number of times."""
    main, second = of(getattr(character, "recruit_id", None))
    if main is None or getattr(character, "trades_given", False):
        return False
    from world.recipe_manager import shut, trainer_recipe_book
    for trade, a_level in ((main, MAIN), (second, SECOND)):
        if trade is None:
            continue
        skill, tier = start(character.level, a_level)
        if trade not in character.known_professions:
            character.known_professions.append(trade)          # it's theirs, whatever you've taught them since
        character.profession_skills[trade] = max(skill, character.profession_skills.get(trade, 0))
        character.profession_tiers[trade] = max(tier, character.profession_tiers.get(trade, 0))
        for rid, r in trainer_recipe_book(trade).items():
            if r.get("source", "trainer") == "trainer" and not r.get("specialisation") and r.get("skill_required", 0) <= skill and not shut(r):
                character.known_recipes.add(rid)
    character.trades_given = True
    return True


def blurb(recruit_id, level):
    """"Tailoring 28, Survival 21": what they'd bring, for their card before you take them."""
    from world.party_trades import label
    main, second = of(recruit_id)
    return ", ".join(f"{label(t)} {start(level, n)[0]}" for t, n in ((main, MAIN), (second, SECOND)) if t)
