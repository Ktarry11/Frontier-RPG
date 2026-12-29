"""What a piece of gear is to whoever's looking at it (ui/gear_fit.weigh): an upgrade, a sidegrade, or something they could only wear, spec by spec.
Kyle, 29 Dec 2026: "a warrior tank with sword and board, can technically use a 2H axe, would that show as an upgrade?" and "we can do sidegrades too".

    PYTHONPATH=. python3 tools/qa_gear_fit.py
"""
import sys

from entities.character import Character
from entities.item import Item
from ui import gear_fit

bad = []


def gear(slot, ilvl, tmpl, weapon=None, armor=None, block=0, **second):
    return Item(item_id=f"t_{slot}_{ilvl}_{tmpl}_{weapon}_{len(second)}", name="T", slot=slot, item_level=ilvl, rarity="rare", armor_type=armor, weapon_type=weapon,
                stat_template=tmpl, primary_stats={"stamina": 5}, secondary_stats=second, block_value=block, required_level=1)


def who(cls, spec, *worn, role=None):
    c = Character("T", cls, 60)
    c.locked_spec, c.party_role = spec, role
    for slot in list(c.equipment.slots):
        c.equipment.slots[slot] = None
    for slot, item in worn:
        c.equipment.slots[slot] = item
    return c


def check(what, c, item, want):
    got = (gear_fit.weigh(c, item) or ("no",))[0]
    if got != want:
        bad.append(f"{what}: said {got}, should say {want}")


S, A, I = "str_physical", "agi_physical", "int_caster"


def sword(n, t=S, **k):
    return gear("main_hand", n, t, "sword_1h", "weapon", **k)


def axe2(n):
    return gear("main_hand", n, S, "axe_2h", "weapon")


def shield(n):
    return gear("off_hand", n, S, "shield", "shield", block=40)


def staff(n):
    return gear("main_hand", n, I, "staff", "weapon")


def tome(n):
    return gear("off_hand", n, I, "tome")


board = (("main_hand", sword(60)), ("off_hand", shield(60)))
prot, arms = who("Warrior", "warrior_protection", *board), who("Warrior", "warrior_arms", ("main_hand", axe2(60)))
fury = who("Warrior", "warrior_fury", ("main_hand", sword(60)), ("off_hand", sword(58)))
check("a better two-handed axe for a sword and shield tank", prot, axe2(80), "side")
check("a much worse two-handed axe for the same tank", prot, axe2(50), "can")
check("a sword for a sword and shield tank", prot, sword(62), "up")
check("a sword that's one level behind, with other stats on it", prot, sword(59, hit_rating=9), "side")
check("the same sword he's got", prot, sword(60), "can")
check("a sword that's a long way behind", prot, sword(50, hit_rating=9), "can")
check("a shield for the same tank", prot, shield(62), "up")
check("a two-hander for an Arms warrior", arms, axe2(62), "up")
check("a one-hander for an Arms warrior", arms, sword(80), "side")
check("a shield for an Arms warrior", arms, shield(80), "side")
check("a sword better than the off hand's, for Fury", fury, sword(59), "up")
check("a two-hander for Fury with two swords", fury, axe2(80), "side")
check("a second sword for Fury with one", who("Warrior", "warrior_fury", ("main_hand", sword(60))), sword(40), "up")
check("a better two-hander for a Protection warrior who's chosen to hold one", who("Warrior", "warrior_protection", ("main_hand", axe2(60))), axe2(62), "up")
check("an axe for an Arms warrior who's been set to tank with a shield", who("Warrior", "warrior_arms", *board, role="tank"), axe2(80), "side")
check("an axe for a warrior with no spec and a sword and shield", who("Warrior", None, *board), axe2(62), "up")
check("an axe for a warrior with nothing in his hands", who("Warrior", "warrior_arms"), axe2(5), "up")
plain, tanky = gear("chest", 65, S, armor="plate"), gear("chest", 60, S, armor="plate", defense_rating=20)
tank = who("Warrior", "warrior_protection", ("chest", tanky))
check("a plain chest for a tank in a tank's chest", tank, plain, "side")
check("the same once it's far ahead", tank, gear("chest", 71, S, armor="plate"), "up")
check("mail for a tank in plate", tank, gear("chest", 80, S, armor="mail"), "can")
check("a tank's chest for Fury in a plain one", who("Warrior", "warrior_fury", ("chest", plain)), gear("chest", 70, S, armor="plate", defense_rating=20), "side")
check("a tank's chest for a tank", who("Warrior", "warrior_protection"), tanky, "up")
check("an agility mail chest for an Enhancement shaman", who("Shaman", "shaman_enhancement"), gear("chest", 60, A, armor="mail"), "up")
check("a caster's mail chest for an Enhancement shaman", who("Shaman", "shaman_enhancement"), gear("chest", 60, I, armor="mail"), "can")
check("an agility chest for a Balance druid", who("Druid", "druid_balance"), gear("chest", 60, A, armor="leather"), "can")
check("an agility chest for a Feral druid", who("Druid", "druid_feral"), gear("chest", 60, A, armor="leather"), "up")
check("a sword of intellect for a warrior", prot, sword(90, I), "can")
check("plate for a priest", who("Priest", "priest_holy"), plain, "no")
ring = gear("ring", 60, I, healing_power=30)
check("a healer's ring for a Shadow priest with two others", who("Priest", "priest_shadow", ("ring1", gear("ring", 58, I)), ("ring2", gear("ring", 58, I))), ring, "side")
check("a healer's ring for a Holy priest", who("Priest", "priest_holy"), ring, "up")
mace = gear("main_hand", 60, I, "mace_1h", "weapon")
check("a tome for a mage with a staff", who("Mage", "mage_frost", ("main_hand", staff(60))), tome(60), "side")
check("a staff that beats only one of a Holy priest's two pieces", who("Priest", "priest_holy", ("main_hand", mace), ("off_hand", tome(70))), staff(65), "can")
check("a staff that beats both", who("Priest", "priest_holy", ("main_hand", mace), ("off_hand", tome(60))), staff(65), "up")
if gear_fit.who_wants(axe2(80), [prot])[1] or not gear_fit.sidegrades(axe2(80), [prot]):
    bad.append("the vendor's arrow and the roll card don't agree with weigh()")
for b in bad:
    print("FAIL", b)
print("clean" if not bad else f"{len(bad)} wrong")
sys.exit(bool(bad))
