"""QA for the Unmapped's affixes (world/unmapped/affixes.py, combat/encounters/unmapped.py): the rolling rules, then
every affix staged in a real CombatEngine, checked for what it does (and that a cleanse ends Parasites and the rot,
healing reduction cuts Overgrowth, and area attacks still reach a phased enemy). Prints "affixes: OK".

    SDL_VIDEODRIVER=dummy python3 tools/qa_unmapped_affixes.py
"""
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

FAILS = []


def mx(c):
    v = getattr(c, "max_health", None)
    return v if v is not None else c.health


def check(ok, what):
    if not ok:
        FAILS.append(what)
        print("FAIL", what)


class _Ab:
    """A stand-in ability: just what the rule reads."""
    def __init__(self, name, rt="mana", cost=50, ability_id="qa_ab"):
        from combat.abilities import ResourceType
        self.name, self.ability_id = name, ability_id
        self.resource_type = {"mana": ResourceType.MANA, "energy": ResourceType.ENERGY,
                              "rage": ResourceType.RAGE}[rt]
        self.effect_type = "damage"
        self._cost = cost
        self.turns_remaining, self.cooldown = 0, 0

    def talented_cost(self, caster):
        return self._cost


class _Rng(random.Random):
    """random() always `value`, so a chance either always or never happens."""
    def __init__(self, value):
        super().__init__(1)
        self.value = value

    def random(self):
        return self.value


def _fight(affixes, n_enemies=3, boss=False, rng=None, curses=None, blessings=None, loadout=None, recruit=False,
           prep=None):
    """A fight inside a depth: a 60 party of three against Unmapped trash (or a boss)."""
    from combat.encounters import unmapped as U
    from combat.combat_engine import CombatEngine
    from entities.character import Character
    from entities.party import Party
    from world.creature_manager import CreatureManager
    from world.unmapped.run import dress
    U.FORCE = list(affixes)
    U.FORCE_CURSES = list(curses or [])
    U.FORCE_BLESSINGS = list(blessings or [])
    U.FORCE_LOADOUT = dict(loadout or {})
    hero = Character("Hero", "Warrior", level=60)
    party = Party(hero)
    for name, cls in (("Ilsa", "Priest"), ("Orrin", "Mage")):
        c = Character(name, cls, level=60)
        if recruit:
            c.recruit_id = "qa_" + name.lower()
        party.add_member(c)
    for m in party.members:
        m.current_health = mx(m)
        if getattr(m, "mana", 0):
            m.current_mana = m.mana
    cm = _fight.cm = getattr(_fight, "cm", None) or CreatureManager()
    foes = []
    names = ["Cinder Hound", "Ash Wraith", "Magma Elemental"]
    for i in range(n_enemies):
        m = cm.spawn_creature(names[i % 3], 60)
        if boss and i == 0:
            m.is_boss = True
        dress(m, {"power": 1.0, "elite": 0, "affixes": affixes})
        from world.difficulty import apply_health
        apply_health(m)
        foes.append(m)
    if prep is not None:
        prep(foes)
    eng = CombatEngine(hero, foes[0], party=party, enemies=foes)
    rule = next(s for s in eng._encounters if isinstance(s, U.UnmappedRule))
    if rng is not None:
        rule.rng = rng
    U.FORCE = None
    U.FORCE_CURSES = None
    U.FORCE_BLESSINGS = None
    U.FORCE_LOADOUT = None
    return eng, rule, party.members, foes


def _kill(eng, rule, enemy, actor=None):
    enemy.current_health = 0
    rule.after_turn(actor or eng.allies[1])


def _rolling():
    from world.unmapped import affixes as A
    check(len(A.AFFIXES) == 25, f"{len(A.AFFIXES)} affixes, not 25")
    tiers = {}
    for aid in A.AFFIXES:
        tiers[A.tier(aid)] = tiers.get(A.tier(aid), 0) + 1
    check(tiers == {"mild": 6, "nasty": 8, "vicious": 6, "seam": 5}, f"tier counts are {tiers}")
    check(A.slots_open("60", 4) == 0 and A.slots_open("60", 5) == 1 and A.slots_open("60", 200) == 5,
          "the 60 track's slots open at the wrong depths")
    check(A.slots_open("levelling", 1000) == 4, "the levelling track has a 5th slot")
    check([d for d, _ in A.SLOTS["levelling"]] == [5, 20, 45, 70], "the levelling slots aren't at 5, 20, 45, 70")
    rng = random.Random(4)
    for _ in range(300):
        got = A.roll_open("60", 200, rng)
        check(len(got) == 5 and len(set(got)) == 5, f"a depth 200 start rolled {got}")
        check(A.tier(got[4]) == "seam", "the 5th slot drew from outside the Seam-touched pool")
        check(all(A.tier(a) != "seam" for a in got[:4]), "a Seam-touched affix rolled before the 5th slot")
        check(A.tier(got[0]) == "mild", "slot 1 drew from outside Mild")
        check(not any(frozenset((a, b)) in A.CLASHES for a in got for b in got if a != b),
              f"clashing affixes rolled together: {got}")
        if FAILS:
            return
    check(A.roll_open("60", 4, rng) == [], "a run below depth 5 has an affix")
    # PLAIN WORDS (Kyle, 13 Dec 2026): what happens, never how to beat it, and no 1-2 word sentences
    import re
    for aid, (nm, _t, text) in A.AFFIXES.items():
        for sent in re.split(r"(?<=[.!?])\s+", text):
            check(len(sent.split()) >= 3, f"{nm}: a short sentence, '{sent}'")
        for tell in ("focus", "kill ", "save ", "rotate", "lead with", "cleanse it", "spread", "commit", "ride it",
                     "keep everyone", "finish them", "hit them together", "expect"):
            check(tell not in text.lower(), f"{nm}: its text tells you how to beat it ('{tell}')")


def _doors():
    """At the depth a slot opens, each door offers a different affix for it; going through adds it."""
    from world.unmapped import affixes as A, run as R

    class _C:
        pass
    run = R.Run("60", 4, 60)
    run.clip = {"zone": "Durotar"}
    run.boss = None
    doors = run.roll_doors(random.Random(2))
    offers = [d.get("affix") for d in doors]
    check(all(offers) and len(set(offers)) == len(doors), f"the doors to depth 5 offer {offers}")
    check(all(A.tier(a) == "mild" for a in offers if a), "the doors to depth 5 offered a non-Mild affix")
    run.depth = 6
    doors = run.roll_doors(random.Random(2))
    check(not any(d.get("affix") for d in doors), "doors offered an affix where no slot opens")


def _affix_fights():
    from combat.encounters import unmapped as U

    # ---- Fortified and Tyrannical: made at the depth
    eng, rule, allies, foes = _fight(["fortified"])
    from world.difficulty import factor
    check(abs(factor(foes[0], "health") / factor(_fight(["tyrannical"])[3][0], "health") - 1.30) < 0.01,
          "Fortified doesn't give trash 30% more health")
    eng, rule, allies, foes = _fight(["tyrannical"], boss=True)
    check(getattr(foes[0], "_unmapped_damage", 1) == 1.15 and getattr(foes[1], "_unmapped_damage", None) is None,
          "Tyrannical touched trash, or missed the boss")

    # ---- Overgrowth, and healing reduction against it
    eng, rule, allies, foes = _fight(["overgrowth"])
    for f in foes:
        f.current_health = mx(f) // 2
    top = max(foes, key=lambda f: f.current_health)
    before = top.current_health
    for _ in range(3):
        rule._new_round()
    check(top.current_health - before == int(mx(top) * 0.05), "Overgrowth didn't regrow 5% every 3 rounds")
    rule.badge(top, "qa_mortal", "Mortal Strike", 9, stat_mods={"healing_taken_pct": -50})
    before = top.current_health
    for _ in range(3):
        rule._new_round()
    check(0 < top.current_health - before < int(mx(top) * 0.05) * 0.6,
          "healing reduction doesn't cut Overgrowth's regrowth")

    # ---- Predator's Instinct
    eng, rule, allies, foes = _fight(["predators_instinct"])
    top = max(allies, key=lambda a: a.current_health)
    check(rule.effect(top, "um_hunted") is not None, "whoever has the most health isn't marked Hunted")
    rule.monster_turn(foes[0])
    start = top.current_health
    top.current_health -= 1000
    rule.after_turn(foes[0])
    check(start - top.current_health == 1200, f"Predator's Instinct added {start - top.current_health - 1000}, "
                                               f"not 200")

    # ---- Desperate Measures
    eng, rule, allies, foes = _fight(["desperate_measures"])
    m = foes[0]
    dmg0 = m.damage_output_multiplier
    m.current_health = int(mx(m) * 0.25)
    rule.after_turn(allies[0])
    check(rule.effect(m, "um_desperate") is not None, "a monster under 30% isn't desperate")
    check(abs(m.damage_output_multiplier / dmg0 - 1.25) < 0.01, "a desperate monster doesn't deal 25% more")
    check(rule.effect(foes[1], "um_desperate") is None, "a healthy monster went desperate")

    # ---- Bursting
    eng, rule, allies, foes = _fight(["bursting"])
    _kill(eng, rule, foes[0])
    _kill(eng, rule, foes[1])
    b = rule.effect(allies[0], "um_burst")
    check(b is not None and getattr(b, "_stacks", 0) == 2, "two trash deaths didn't leave Burst x2 on the party")
    check(b is not None and b.potency == int(mx(allies[0]) * 0.03 * 2), "Burst x2 isn't 6% of health a turn")

    # ---- Sanguine Rot, and a cleanse against it
    eng, rule, allies, foes = _fight(["sanguine_rot"])
    foes[1].current_health = mx(foes[1]) // 2
    _kill(eng, rule, foes[0])
    rot = rule.effect(allies[0], "um_rot")
    check(rot is not None and rot.dispel_type is not None, "the rot isn't on the party, or can't be cleansed")
    before = foes[1].current_health
    rule._new_round()
    check(foes[1].current_health - before == int(mx(foes[1]) * 0.05), "the rot didn't heal enemies 5%")
    allies[0].dispel_effect(rot.dispel_type)
    check(rule.effect(allies[0], "um_rot") is None, "a cleanse doesn't take the rot off")

    # ---- Sea-Pressure
    eng, rule, allies, foes = _fight(["sea_pressure"])
    caster = allies[2]
    pricey = U.UnmappedRule._priciest(caster)
    check(pricey is not None and caster._unmapped_cost_up == {pricey.ability_id: 0.25}, "Sea-Pressure didn't pick the most "
                                                                                    "expensive ability")
    if pricey is not None:
        with_p = pricey.talented_cost(caster)
        caster._unmapped_cost_up = None
        without = pricey.talented_cost(caster)
        check(abs(with_p / max(1, without) - 1.25) < 0.02, f"Sea-Pressure costs {with_p} against {without}")
    rule.end(True)
    check(not getattr(allies[2], "_unmapped_cost_up", None), "Sea-Pressure outlasted the fight")

    # ---- Mulgore Dark: rises once, at 30%
    eng, rule, allies, foes = _fight(["mulgore_dark"], rng=_Rng(0.0))
    _kill(eng, rule, foes[0])
    check(foes[0].current_health == int(mx(foes[0]) * 0.30), "a Mulgore Dark enemy didn't rise at 30%")
    _kill(eng, rule, foes[0])
    check(not foes[0].is_alive(), "a Mulgore Dark enemy rose twice")
    eng, rule, allies, foes = _fight(["mulgore_dark"], rng=_Rng(0.99))
    _kill(eng, rule, foes[0])
    check(not foes[0].is_alive(), "Mulgore Dark raised an enemy at the 80% chance it stays down")

    # ---- Mimicry
    eng, rule, allies, foes = _fight(["mimicry"])
    mark = rule.mark
    check(mark is not None and rule.effect(mark, "um_mimic_mark") is not None, "nobody carries the Mimic's Mark")
    user = allies[2]
    rule._snap()
    mark.current_health -= 800
    rule.on_ability(user, _Ab("Fireball"), mark, True)
    hp = user.current_health
    used = rule.monster_turn(mark)
    check(used and hp - user.current_health == 400, "the marked enemy didn't throw Fireball back at half")

    # ---- The Last Laugh
    eng, rule, allies, foes = _fight(["last_laugh"])
    _kill(eng, rule, foes[0])
    check(rule.effect(foes[2], "um_last_laugh") is None, "the Last Laugh came with two still standing")
    _kill(eng, rule, foes[1])
    check(rule.effect(foes[2], "um_last_laugh") is not None, "the last one standing isn't laughing")

    # ---- Reprisal: once per enemy
    eng, rule, allies, foes = _fight(["reprisal"])
    user = allies[0]
    rule._snap()
    foes[0].current_health -= 1000
    hp = user.current_health
    rule.on_ability(user, _Ab("Mortal Strike", "rage", 0), foes[0], True)
    check(hp - user.current_health == 200, "Reprisal didn't hit back for 20%")
    foes[0].current_health -= 1000
    hp = user.current_health
    rule.on_ability(user, _Ab("Mortal Strike", "rage", 0), foes[0], True)
    check(hp == user.current_health, "Reprisal hit back twice")

    # ---- Blood Price
    eng, rule, allies, foes = _fight(["blood_price"])
    c = allies[2]
    rule._snap()
    hp = c.current_health
    rule.on_ability(c, _Ab("Frostbolt", "mana", 40), foes[0], True)
    check(hp - c.current_health == int(mx(c) * 0.02), "Blood Price didn't cost 2% health")
    hp = c.current_health
    rule.on_ability(c, _Ab("Battle Shout", "rage", 10), None, True)
    check(hp == c.current_health, "Blood Price charged for a rage ability")

    # ---- Parasites: bursts and jumps; a cleanse ends it
    eng, rule, allies, foes = _fight(["parasites"])
    p = rule.parasite["ally"]
    check(rule.effect(p, "um_parasite") is not None, "nobody starts infected")
    hp = p.current_health
    for _ in range(3):
        rule.after_turn(p)
    check(hp - p.current_health == int(mx(p) * 0.15), "the parasite didn't burst for 15%")
    q = rule.parasite["ally"] if rule.parasite else None
    check(q is not None and q is not p, "the parasite didn't jump to someone else")
    if q is not None:
        q.dispel_effect("disease")
        rule.after_turn(q)
        check(rule.parasite is None, "cleansing the disease didn't end the parasite")

    # ---- The Collector
    eng, rule, allies, foes = _fight(["collector"])
    d0 = foes[2].damage_output_multiplier
    _kill(eng, rule, foes[0])
    _kill(eng, rule, foes[1])
    check(abs(foes[2].damage_output_multiplier / d0 - 1.10) < 0.01, "two deaths didn't give the survivor +10%")

    # ---- Gravebound
    eng, rule, allies, foes = _fight(["gravebound"])
    strong = max(foes[1:], key=lambda f: f.current_health)
    top = strong.max_health
    _kill(eng, rule, foes[0])
    check(strong.max_health - top == int(foes[0].max_health * 0.15), "Gravebound didn't pass on 15%")
    top = strong.max_health
    _kill(eng, rule, [f for f in foes[1:] if f is not strong][0])
    check(strong.max_health == top, "Gravebound passed strength on twice")

    # ---- Soulbound
    eng, rule, allies, foes = _fight(["soulbound"])
    a, b = sorted(foes, key=lambda f: -mx(f))[:2]
    hb = b.current_health
    dealt = a.take_damage(2000, "fire")
    check(abs((hb - b.current_health) - dealt / 0.75 * 0.25) <= 2, "Soulbound didn't share 25%")

    # ---- The Witness: and leading with something harmless
    eng, rule, allies, foes = _fight(["witness"])
    rule._snap()
    foes[0].current_health -= 1200
    rule.on_ability(allies[0], _Ab("Execute", "rage", 0), foes[0], True)
    rule.on_ability(allies[1], _Ab("Power Word: Fortitude", "mana", 0), allies[1], True)
    check(rule.monster_turn(foes[1]) is False, "the Witness threw something back in the first round")
    rule.round = 2
    hp0, hp1 = allies[0].current_health, allies[1].current_health
    rule.monster_turn(foes[1])
    rule.monster_turn(foes[1])
    check(hp0 - allies[0].current_health == 600, "the Witness didn't throw Execute back at half")
    check(hp1 == allies[1].current_health, "a harmless opener hurt someone when it came back")

    # ---- Dread
    eng, rule, allies, foes = _fight(["dread"])
    for f in foes:
        f.current_health = mx(f) // 2
    before = foes[0].current_health
    allies[2].current_health = 0
    rule.after_turn(foes[1])
    check(foes[0].current_health - before == int(mx(foes[0]) * 0.10), "Dread didn't heal enemies 10%")

    # ---- Phasing: single-target attacks can't pick it; area attacks and damage over time still land
    eng, rule, allies, foes = _fight(["phasing"])
    rule._new_round()
    ph = rule.phased
    check(ph is not None and rule.effect(ph, "um_phased") is not None, "nobody phased out")
    if ph is not None:
        book = allies[2].ability_book
        single = next((a for a in book.abilities.values() if getattr(a, "target_type", None) == "enemy"), None)
        area = next((a for a in book.abilities.values() if getattr(a, "target_type", None) == "enemy_aoe"), None)
        ok, why = eng.execute_ability(allies[2], single.ability_id, ph)
        check(not ok and "phased out" in why, "a single-target attack hit a phased enemy")
        hp = ph.current_health
        check(ph.take_damage(500, "fire") > 1 and ph.current_health < hp, "damage over time can't reach a phased "
                                                                           "enemy")
        if area is not None:
            ok, why = eng.execute_ability(allies[2], area.ability_id, ph)
            check(ok or "phased" not in str(why), "an area attack was refused against a phased enemy")
    rule._new_round()
    check(rule.phased is not ph, "the same enemy phased out twice running")
    eng, rule, allies, foes = _fight(["phasing"], n_enemies=1, boss=True)
    rule._new_round()
    check(rule.phased is None, "a lone enemy phased out")

    # ---- Time Skip
    eng, rule, allies, foes = _fight(["time_skip"])
    ab = next(iter(allies[0].ability_book.abilities.values()))
    ab.turns_remaining = 3
    foes[0].abilities[0].turns_remaining = 3
    for _ in range(5):
        rule._new_round()
    check(ab.turns_remaining == 2 and foes[0].abilities[0].turns_remaining == 2,
          "Time Skip didn't move both sides' cooldowns a turn")

    # ---- The Unending
    eng, rule, allies, foes = _fight(["unending"])
    foes[1].current_health = mx(foes[1]) // 5
    before = foes[1].current_health
    for _ in range(5):
        rule._new_round()
    check(foes[1].current_health - before == int(mx(foes[1]) * 0.10), "the Unending didn't restore 10%")

    # ---- Fractured Time
    eng, rule, allies, foes = _fight(["fractured_time"], rng=random.Random(5))
    everyone = list(allies) + list(foes)
    for i, c in enumerate(everyone):
        c.turn_meter = float(i * 10)
    before = sorted(c.turn_meter for c in everyone)
    for _ in range(4):
        rule._new_round()
    check(sorted(c.turn_meter for c in everyone) == before and
          [c.turn_meter for c in everyone] != [float(i * 10) for i in range(len(everyone))],
          "Fractured Time didn't shuffle the turn meters")

    # ---- Unstable Magic
    eng, rule, allies, foes = _fight(["unstable_magic"])
    n = len(eng.combat_log)
    for _ in range(3):
        rule.on_ability(allies[2], _Ab("Frostbolt", "mana", 30), foes[0], True)
    check(any("Unstable Magic" in line for line in eng.combat_log[n:]), "three spells didn't set off a surge")

    # ---- every fight with affixes off has no rule at all
    from combat.combat_engine import CombatEngine
    from entities.character import Character
    from world.creature_manager import CreatureManager
    plain = CreatureManager().spawn_creature("Mottled Boar", 20)
    e2 = CombatEngine(Character("Plain", "Warrior", level=20), plain)
    check(not any(isinstance(s, U.UnmappedRule) for s in e2._encounters), "the affix rule ran outside the Unmapped")


def _curse_and_blessing_fights():
    """U3: what curses and found blessings do in a fight (combat/encounters/unmapped.py)."""
    from combat.encounters import unmapped as U
    from entities.character import Character
    base = Character("Base", "Warrior", level=60).health

    # Thin Air and Withering: less maximum health in the fight, back after it
    eng, rule, allies, foes = _fight([], curses=["thin_air"])
    check(abs(allies[0].health / base - 0.90) < 0.02, f"Thin Air left {allies[0].health} of {base} health")
    rule.end(True)
    check(allies[0].health == base, "Thin Air's cut outlasted the fight")
    # Deep Lungs: more
    eng, rule, allies, foes = _fight([], blessings=["deep_lungs"])
    check(abs(allies[0].health / base - 1.10) < 0.02, "Deep Lungs didn't give 10% more health")
    rule.end(True)
    # No Quarter and Quiet Mending
    eng, rule, allies, foes = _fight([], curses=["no_quarter"], blessings=["quiet_mending"])
    e = rule.effect(allies[0], "um_run")
    check(e is not None and e.stat_mods.get("healing_taken_pct") == 0, "No Quarter and Quiet Mending don't add up")
    # Borrowed Edge and Iron Skin
    eng, rule, allies, foes = _fight([], blessings=["borrowed_edge", "iron_skin"])
    e = rule.effect(allies[1], "um_run")
    check(e is not None and e.stat_mods.get("damage_dealt_pct") == 8 and e.stat_mods.get("damage_taken_pct") == -0.08,
          "Borrowed Edge or Iron Skin isn't on the party")
    # Head Start
    eng, rule, allies, foes = _fight([], blessings=["running_start"])
    check(all(getattr(a, "turn_meter", 0) >= 25 for a in allies), "Running Start didn't put the party ahead")
    # Mute Steel, the Broken Oath, Empty Pockets
    eng, rule, allies, foes = _fight([], curses=["mute_steel", "broken_oath", "empty_pockets"])
    check(all(a._procs_muted for a in allies), "Mute Steel didn't mute the party's procs")
    ok, why = eng.execute_ability(allies[1], "personal_anything", foes[0])
    check(not ok and "Broken Oath" in why, "the Broken Oath let a personal ability through")
    check(getattr(eng, "_unmapped_no_consumables", False), "Empty Pockets didn't stop consumables")
    rule.end(True)
    check(not allies[0]._procs_muted and not getattr(eng, "_unmapped_no_consumables", False),
          "Mute Steel or Empty Pockets outlasted the fight")
    # Hollow Party
    eng, rule, allies, foes = _fight([], curses=["hollow_party"])
    hollow = [a for a in allies if all(ab.turns_remaining == ab.cooldown for ab in a.ability_book.abilities.values()
                                       if (ab.cooldown or 0) > 0)
              and any((ab.cooldown or 0) > 0 for ab in a.ability_book.abilities.values())]
    check(len(hollow) >= 1, "nobody started the fight with everything on cooldown")
    # Slow Hands
    eng, rule, allies, foes = _fight([], curses=["slow_hands"])
    ab = next(a for a in allies[0].ability_book.abilities.values() if (a.cooldown or 0) > 0)
    ab.turns_remaining = ab.cooldown
    rule._snap()
    rule.on_ability(allies[0], ab, foes[0], True)
    check(ab.turns_remaining == ab.cooldown + 2, "Slow Hands didn't add 2 turns")
    # The Red Thread
    eng, rule, allies, foes = _fight([], curses=["red_thread"])
    rule._snap()
    foes[0].current_health -= 900
    rule.on_ability(allies[2], _Ab("Fireball"), foes[0], True)
    check(rule.thread is allies[2] and rule.effect(allies[2], "um_red_thread") is not None,
          "the Red Thread didn't mark whoever dealt the most")
    rule.monster_turn(foes[1])
    hp = allies[2].current_health
    allies[2].current_health -= 500
    rule.after_turn(foes[1])
    check(hp - allies[2].current_health == 600, "the Red Thread didn't add 20%")
    # The Empty Throne
    eng, rule, allies, foes = _fight([], boss=True, curses=["empty_throne"])
    check(rule.throne is not None and rule.throne in rule.on, "the Empty Throne gave the boss fight no affix")
    eng, rule, allies, foes = _fight([], curses=["empty_throne"])
    check(rule.throne is None, "the Empty Throne touched a fight without a boss")
    # Second Breath, once
    eng, rule, allies, foes = _fight([], blessings=["second_breath"])
    allies[2].current_health = 0
    rule.after_turn(foes[0])
    check(allies[2].current_health == int(mx(allies[2]) * 0.30), "Second Breath didn't bring them back at 30%")
    allies[1].current_health = 0
    rule.after_turn(foes[0])
    check(allies[1].current_health == 0, "Second Breath worked twice in one depth")
    # Bloodwarm
    eng, rule, allies, foes = _fight([], blessings=["bloodwarm"])
    allies[0].current_health = mx(allies[0]) // 2
    hp = allies[0].current_health
    _kill(eng, rule, foes[0])
    check(allies[0].current_health - hp == int(mx(allies[0]) * 0.03), "Bloodwarm didn't heal 3% on a kill")


def _twist_fights():
    """U5: warped bosses and the Nemesis (world/unmapped/run.py WARPS, combat/encounters/unmapped.py)."""
    import random as _r
    from world.unmapped import run as R

    def warp(w, nemesis=False):
        def prep(foes):
            foes[0]._warp = w
            foes[0]._nemesis = nemesis
        return _fight([], n_enemies=1, boss=True, prep=prep)

    for w in R.WARPS:
        for line in (R.WARPS[w][1],):
            check(line.endswith(".") and len(line.split()) > 3, f"warp {w}: its text isn't a plain sentence")
    eng, rule, allies, foes = warp("doubled")
    copies = [e for e in eng.enemies if getattr(e, "_warp_copy", False)]
    check(len(copies) == 1 and copies[0].max_health == foes[0].max_health // 2,
          "Doubled didn't bring a second one at half health")
    eng, rule, allies, foes = warp("quickened")
    check(rule.effect(foes[0], "um_warp_quick") is not None, "Quickened didn't speed the boss up")
    eng, rule, allies, foes = warp("restless")
    b = foes[0]
    b.current_health = mx(b) // 2
    before = b.current_health
    rule.after_turn(b)
    check(b.current_health - before == int(mx(b) * 0.03), "Restless didn't heal 3% after its turn")
    eng, rule, allies, foes = warp("mirrored")
    mage = allies[2]
    from types import SimpleNamespace as _NS
    spell = _NS(name="Fireball", resource_type=_NS(value="mana"), effect_type="spell_damage", ability_id="qa_fb",
                stat_mods={}, is_stun=False)
    rule._snap()
    foes[0].current_health -= 500
    hp0 = mage.current_health
    rule.on_ability(mage, spell, foes[0], True)
    check(hp0 - mage.current_health == 100, f"Mirrored sent back {hp0 - mage.current_health}, not a fifth of 500")
    eng, rule, allies, foes = warp(None, nemesis=True)
    check(rule.effect(foes[0], "um_nemesis") is not None, "the Nemesis carries no tag")
    for _ in range(3):
        rule.after_turn(foes[0])
    t = rule.grudge
    check(t is not None, "the Nemesis never picked a grudge")
    if t is not None:
        rule.after_turn(foes[0])
        check(rule.grudge is None and any("The grudge lands on" in line for line in eng.combat_log),
              "the grudge never landed")
    # doors: a checkpoint brings a Nemesis back, and only world bosses come warped
    from world.unmapped.bosses import candidates
    originals = {n for n, _h, o in candidates() if o}
    run = R.Run("60", 9, 60)
    run.beaten = ["Skul"]
    doors = run.roll_doors(_r.Random(4))
    check(sum(1 for d in doors if d.get("nemesis") and d["boss"] == "Skul") == 1, "no Nemesis door at a checkpoint")
    warped, orig_warped = 0, 0
    run.depth = 60
    for i in range(80):
        for d in run.roll_doors(_r.Random(i)):
            if d.get("warp"):
                warped += 1
                orig_warped += d["boss"] in originals
    check(warped > 20 and not orig_warped, f"{warped} warped doors in 80 rolls, {orig_warped} of them originals")
    # Convergence: two scalable affixes at every 50th depth, both harder
    check(R.converge_pair(["bursting", "fortified", "phasing"], 49) == [], "a Convergence away from a 50th depth")
    pair = R.converge_pair(["bursting", "fortified", "phasing"], 50, _r.Random(1))
    check(sorted(pair) == ["bursting", "fortified"], f"Convergence picked {pair}")
    check(R.converge_pair(["phasing", "bursting"], 100) == [], "Convergence with only one affix that can converge")
    from combat.encounters import unmapped as U
    U.FORCE_CONVERGED = ["bursting", "overgrowth"]
    eng, rule, allies, foes = _fight(["bursting", "overgrowth"])
    U.FORCE_CONVERGED = None
    check(abs(rule.k("bursting") - U.CONVERGE) < 1e-9 and rule.k("collector") == 1.0,
          "a converged affix doesn't hit harder, or an unconverged one does")
    check(any("Convergence" in line for line in eng.combat_log), "the fight never says it's a Convergence")
    check(R.warp_chance(5) == 0 and R.warp_chance(10) == R.WARP_BASE and R.warp_chance(500) == R.WARP_CAP,
          "the warp chance isn't 0 before depth 10, rising to a cap")


def _loadout_fights():
    """U4: the Outpost blessings in a fight (world/unmapped/loadout.py, combat/encounters/unmapped.py)."""
    from world.unmapped import loadout as LO
    check(len(LO.BLESSINGS) >= 75, f"only {len(LO.BLESSINGS)} Outpost blessings")
    import re
    for bid in LO.BLESSINGS:
        for rank in (1, 10):
            t = LO.text(bid, rank)
            check("{" not in t, f"{bid}: its text didn't fill in")
            for sent in re.split(r"(?<=[.!?:])\s+", t):
                check(len(sent.split()) >= 2, f"{bid}: a short sentence, '{sent}'")
    check(abs(LO.value("whetstone_oil", 1) - 2) < 1e-9 and abs(LO.value("whetstone_oil", 10) - 12) < 1e-9,
          "rank 1 and rank 10 aren't the blessing's two ends")
    # stats on every party member, at the rank's value
    eng, rule, allies, foes = _fight([], loadout={"whetstone_oil": 10, "prism_cloak": 1, "stubborn_hide": 10,
                                                 "quick_feet": 10})
    e = rule.effect(allies[1], "um_loadout")
    check(e is not None and abs(e.stat_mods.get("attack_power_pct", 0) - 12) < 1e-6, "Whetstone Oil isn't +12% at "
                                                                                      "rank 10")
    check(e is not None and e.stat_mods.get("shadow_resistance") == 2, "Prism Cloak didn't add to every resistance")
    check(e is not None and abs(e.stat_mods.get("damage_taken_pct", 0) + 0.06) < 1e-9, "Stubborn Hide isn't 6% at "
                                                                                        "rank 10")
    check(e is not None and abs(e.stat_mods.get("dodge", 0) - 10) < 1e-9, "Quick Feet isn't +10% dodge at rank 10")
    rule.end(True)
    check(rule.effect(allies[1], "um_loadout") is None, "the Outpost blessings outlasted the fight")
    # Keen Edge reaches the crit damage
    eng, rule, allies, foes = _fight([], loadout={"keen_edge": 10})
    ab = next(iter(allies[0].ability_book.abilities.values()))
    check(abs(ab._crit_damage_bonus(allies[0], "physical") - 0.30) < 1e-6, "Keen Edge didn't add 30% crit damage")
    # Opening Volley, Giant's Bane, Chaff Cutter, Executioner's Mark, Wildfire Oil
    eng, rule, allies, foes = _fight([], boss=True, loadout={"opening_volley": 10, "giants_bane": 10,
                                                              "chaff_cutter": 10, "executioners_mark": 10})
    rule._snap()
    hp = foes[0].current_health
    foes[0].current_health -= 1000
    rule.on_ability(allies[0], _Ab("Strike", "rage", 0), foes[0], True)
    check(hp - foes[0].current_health == 1000 + 600 + 150, "Opening Volley and Giant's Bane didn't add up on a boss")
    rule._snap()
    hp = foes[1].current_health
    foes[1].current_health -= 1000
    rule.on_ability(allies[0], _Ab("Strike", "rage", 0), foes[1], True)
    check(hp - foes[1].current_health == 1200, "Chaff Cutter didn't add 20% on normal enemies, or Opening Volley "
                                               "came twice")
    foes[2].current_health = int(mx(foes[2]) * 0.2)
    rule._snap()
    hp = foes[2].current_health
    foes[2].current_health -= 100
    rule.on_ability(allies[0], _Ab("Strike", "rage", 0), foes[2], True)
    check(hp - foes[2].current_health == 100 + 25 + 20, "Executioner's Mark didn't add 25% below 25% health")
    # Festering Ink and Slow Bloom strengthen what you put on, once
    from combat.status_effects import StatusEffect, EffectType
    eng, rule, allies, foes = _fight([], loadout={"festering_ink": 10, "slow_bloom": 10})
    rule._snap()
    foes[0].apply_status_effect(StatusEffect("qa_dot", "QA Dot", EffectType.DOT, 3, potency=100,
                                             source_name=allies[2].name, real_time_seconds=None))
    allies[0].apply_status_effect(StatusEffect("qa_hot", "QA Hot", EffectType.HOT, 3, potency=100,
                                               source_name=allies[2].name, real_time_seconds=None))
    rule.on_ability(allies[2], _Ab("Corruption"), foes[0], True)
    rule.on_ability(allies[2], _Ab("Corruption"), foes[0], True)
    dot = rule.effect(foes[0], "qa_dot")
    hot = rule.effect(allies[0], "qa_hot")
    check(dot is not None and dot.potency == 120, f"Festering Ink made the dot {getattr(dot, 'potency', None)}, not "
                                                  f"120 once")
    check(hot is not None and hot.potency == 120, "Slow Bloom didn't strengthen the heal over time")
    # Last Light
    eng, rule, allies, foes = _fight([], loadout={"last_light": 10})
    allies[0].current_health = int(mx(allies[0]) * 0.2)
    rule._snap()
    hp = allies[0].current_health
    allies[0].current_health += 200
    rule.on_ability(allies[1], _Ab("Heal"), allies[0], True)
    check(allies[0].current_health - hp == 300, "Last Light didn't make a low heal 50% bigger")
    # Quickstep Tincture, Head Start
    eng, rule, allies, foes = _fight([], loadout={"quickstep_tincture": 10})
    check(all(getattr(a, "turn_meter", 0) >= 50 for a in allies), "Quickstep Tincture didn't put the party ahead")
    # Short Fuse and Echo Strike, forced
    eng, rule, allies, foes = _fight([], loadout={"short_fuse": 10, "echo_strike": 10}, rng=_Rng(0.0))
    ab = _Ab("Mortal Strike", "rage", 0)
    ab.turns_remaining, ab.cooldown = 5, 5
    rule._snap()
    rule.on_ability(allies[0], ab, foes[0], True)
    check(ab.turns_remaining == 4, "Short Fuse didn't bring a cooldown back a turn early")
    ab2 = _Ab("Heroic Strike", "rage", 0)
    ab2.turns_remaining, ab2.cooldown = 0, 0
    rule._snap()
    hp = foes[0].current_health
    foes[0].current_health -= 400
    rule.on_ability(allies[0], ab2, foes[0], True)
    check(hp - foes[0].current_health == 600, "Echo Strike didn't hit again at half strength")
    # Last Stand, Rallying Cry, Shared Burden
    eng, rule, allies, foes = _fight([], loadout={"last_stand": 10, "rallying_cry": 10, "shared_burden": 10})
    for a in allies:
        a.current_health = int(mx(a) * 0.15)
    rule.after_turn(foes[0])
    check(rule.effect(allies[0], "um_last_stand") is not None, "Last Stand didn't come on below 20%")
    check(rule.effect(allies[0], "um_rally") is not None, "Rallying Cry didn't come on below half")
    check(sum(1 for a in allies if rule.effect(a, "um_burden") is not None) == 1, "Shared Burden isn't on just one")
    # Deep Reserves
    eng, rule, allies, foes = _fight([], loadout={"deep_reserves": 10})
    allies[1].current_mana = 1
    rule.after_turn(foes[0])
    check(allies[1].current_mana >= int(allies[1].mana * 0.40), "Deep Reserves didn't refill a low caster")
    # Guardian Spirit, Second Wind, Called Back
    eng, rule, allies, foes = _fight([], loadout={"guardian_spirit": 10}, rng=_Rng(0.0))
    allies[2].current_health = 0
    rule.after_turn(foes[0])
    check(allies[2].current_health == 1, "Guardian Spirit didn't leave them at 1 health")
    eng, rule, allies, foes = _fight([], loadout={"second_wind": 10})
    allies[2].current_health = 0
    rule.after_turn(foes[0])
    check(allies[2].current_health == int(mx(allies[2]) * 0.50), "Second Wind didn't revive at 50%")
    allies[1].current_health = 0
    rule.after_turn(foes[0])
    check(allies[1].current_health == 0, "Second Wind worked twice")
    eng, rule, allies, foes = _fight([], loadout={"called_back": 10}, recruit=True)
    allies[2].current_health = 0
    rule.end(True)
    check(allies[2].current_health == int(mx(allies[2]) * 0.40), "Called Back didn't bring a recruit back")
    # Bloodless Clearing and Field Dressing
    eng, rule, allies, foes = _fight([], loadout={"bloodless_clearing": 10, "field_dressing": 10})
    allies[0].current_health = 10
    rule.end(True)
    check(allies[0].current_health == 10 + int(mx(allies[0]) * 0.32), "winning didn't restore 32% with both")
    # Grave Keeper's Seal
    eng, rule, allies, foes = _fight(["mulgore_dark"], loadout={"grave_keepers_seal": 10}, rng=_Rng(0.0))
    _kill(eng, rule, foes[0])
    check(foes[0].current_health == max(1, int(mx(foes[0]) * 0.30 * 0.40)), "Grave Keeper's Seal didn't weaken the "
                                                                            "rise")
    # the wards
    eng, rule, allies, foes = _fight(["bursting"], loadout={"burst_ward": 10})
    _kill(eng, rule, foes[0])
    b = rule.effect(allies[0], "um_burst")
    check(b is not None and b.potency == max(1, int(mx(allies[0]) * 0.03 * 0.40)), "Burst Ward didn't cut Bursting")
    eng, rule, allies, foes = _fight(["reprisal"], loadout={"thornless_grip": 10})
    rule._snap()
    foes[0].current_health -= 1000
    hp = allies[0].current_health
    rule.on_ability(allies[0], _Ab("Strike", "rage", 0), foes[0], True)
    check(hp - allies[0].current_health == 80, "Thornless Grip didn't cut Reprisal")
    # recruits: Shoulder to Shoulder, Steady Company
    eng, rule, allies, foes = _fight([], loadout={"shoulder_to_shoulder": 10, "steady_company": 10}, recruit=True)
    e = rule.effect(allies[0], "um_loadout")
    check(e is not None and abs(e.stat_mods.get("damage_dealt_pct", 0) - 6) < 1e-6, "Shoulder to Shoulder didn't "
                                                                                      "count two recruits")
    e2 = rule.effect(allies[1], "um_loadout")
    check(e2 is not None and abs(e2.stat_mods.get("damage_taken_pct", 0) + 0.08) < 1e-9, "Steady Company didn't "
                                                                                          "cover a recruit")
    check(abs(e.stat_mods.get("damage_taken_pct", 0)) < 1e-9, "Steady Company covered someone who isn't a recruit")
    # Fat Purse
    eng, rule, allies, foes = _fight([], loadout={"fat_purse": 10})
    check(abs(eng.coin_find_multiplier() - 1.40) < 1e-6, "Fat Purse didn't add 40% gold")


def findings():
    """For the full gate (tools/qa_quest_overhaul.py)."""
    return _findings_here()


def _findings_here():
    FAILS.clear()
    import pygame
    pygame.init()
    if pygame.display.get_surface() is None:
        pygame.display.set_mode((1280, 720))
    try:
        _rolling()
        _doors()
        _affix_fights()
        _curse_and_blessing_fights()
        _loadout_fights()
        _twist_fights()
    except Exception as e:                  # noqa: BLE001
        import traceback
        traceback.print_exc()
        check(False, f"the affix QA crashed: {e}")
    return list(FAILS)


if __name__ == "__main__":
    bad = _findings_here()
    print("affixes: OK" if not bad else f"affixes: {len(bad)} FAILED")
