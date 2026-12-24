#!/usr/bin/env python3
"""Skill text says what the skill does and how much, and nothing else.

    python3 tools/plain_skill_words.py            # check
    python3 tools/plain_skill_words.py --write    # put these words in

Kyle, 23 Dec 2026: "We don't need clever writing like "pass a turn and it's gone" a properly explained skill doesn't need
that as it's obvious." The skills below had a line of mood where the explanation should be. Their numbers aren't written here:
the tooltip works those out from the skill and the character (Ability.get_tooltip_lines).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TANK = " Threat generated x3, damage dealt -15%. Stays on until you cast it again."
TAUNT = "Taunt. Forces an enemy to attack you."

WORDS = {
    "barbarian": {
        "Maiming Spear": "Lowers an enemy's Attack Power for 2 turns.",
        "Javelin Toss": "Deals damage to an enemy from range.",
        "War Cry": "Increases your party's Attack Power and haste for 4 turns.",
        "Outrage": "Increases your haste and critical strike chance by 20% for 3 turns. You take 10% more damage while it lasts.",
        "Ancestral Keg": "Heals the whole party each turn for 4 turns.",
        "Drunken Frenzy": "Increases your damage by 15% for 3 turns."},
    "bloodmage": {
        "Bloodbolt": "Deals Shadow damage.", "Bloodmoon Blast": "Deals Shadow damage.",
        "Taldaram's Torment": "Deals Shadow damage each turn for 4 turns.",
        "Bloodbond": "Increases your party's Stamina.", "Finger of Death": "Deals heavy Shadow damage.",
        "Apotheosis": "You take 20% less damage and receive 20% more healing for 3 turns.",
        "Scarlet Delirium": "Deals Shadow damage to up to 5 enemies each turn for 3 turns.",
        "Blood Summons": TAUNT},
    "chronomancer": {
        "Accelerated Recovery": "Heals an ally each turn for 5 turns.", "Chromatic Shard": "Deals Arcane damage.",
        "Aeon of Protection": "Increases your healing and lowers the damage you take. Only one Aeon at a time.",
        "Borrowed Moments": "Increases your party's mana per turn.", "Gift of the Timeways": "Heals an ally."},
    "cultist": {
        "Wrath of the Black Empire": "Deals Shadow damage.", "Twilight Domain": "Tank stance." + TANK},
    "felsworn": {
        "Fel Fireball": "Deals Fire and Shadow damage.",
        "Hateforged Barrier": "Shields you, absorbing damage for 3 turns.",
        "Cripple": "Lowers an enemy's haste for 3 turns.",
        "Annihilan Strike": "Strikes with both weapons, dealing Physical damage.",
        "Bane of Frailty": "Lowers an enemy's armor for 3 turns.", "Bane of Chaos": "Deals Shadow damage each turn for 3 turns.",
        "Felbrand": "Increases your party's Strength.", "Tyrant's Mantle": "Tank stance." + TANK},
    "guardian": {
        "Ram": "Deals damage with your shield.", "Brace": "Increases your chance to block for 2 turns.",
        "Raise Shield": "You take 40% less damage for 2 turns.",
        "Tower Formation": "Increases your armor and block and lowers your haste. Only one Formation at a time.",
        "Formation of the Line": "You take 10% less Physical damage. Only one Formation at a time.",
        "Shield Challenge": TAUNT, "Reprisal": "Deals damage.", "Centurion Strike": "Deals heavy damage.",
        "Marching Song": "Increases your party's Strength and Agility.", "Bulwark Stance": "Tank stance." + TANK},
    "knight_of_xoroth": {
        "Shieldgore": "Deals Fire damage. Double threat while you're tanking.", "Seeking Flame": "Deals Fire damage.",
        "Hellfire Ward": "Increases your party's Fire Resistance.", "Aura of Dread": "Tank stance." + TANK, "Dread Challenge": TAUNT},
    "mage": {
        "Combustion": "Increases your spell critical strike chance by 20% for 3 turns.",
        "Cold Snap": "Resets the cooldowns of all your abilities.",
        "Mana Shield": "Shields you, absorbing damage."},
    "necromancer": {"Lichfrost": "Deals Frost damage.", "Grave Wisdom": "Increases your party's Intellect."},
    "paladin": {
        "Judgement": "Consumes your active Seal and deals Holy damage, plus that Seal's own Judgement bonus. Needs an active Seal. Double "
                     "threat while you're tanking.",
        "Redemption": "Heals an ally for a large amount.", "Lay on Hands": "Heals an ally for a very large amount. Costs no Mana.",
        "Righteous Fury": "Tank stance." + TANK,
        "Aura Mastery": "The party takes 20% less magic damage for 2 turns.",
        "Divine Sacrifice": "The party takes 15% less damage for 2 turns."},
    "primalist": {
        "Heart of the Mountain": "Greatly increases the threat you cause for 2 turns.",
        "Earthen Avatar": "Increases your damage and haste and lowers the damage you take for 3 turns.",
        "Stoneheart": "Tank stance." + TANK, "Mountain's Challenge": TAUNT},
    "ranger": {"Crippling Shot": "Lowers an enemy's haste for 2 turns.", "Farstrider's Mark": "Increases your party's Agility."},
    "reaper": {
        "Withering Touch": "Lowers an enemy's armor and makes it take more magic damage for 3 turns.",
        "Dominion": "Tank stance." + TANK, "Marked for the Harvest": TAUNT,
        "Masochistic Rage": "Increases your damage by 20% for 3 turns."},
    "rogue": {
        "Kick": "Interrupts an enemy and lowers its spell hit chance for 1 turn.", "Shiv": "Deals damage.",
        "Cutthroat's Edge": "Increases your party's Agility.", "Hunger for Blood": "Increases your damage by 15% for 3 turns.",
        "Riposte": "Deals damage. The target deals 20% less damage for 2 turns.",
        "Ghostly Strike": "Deals damage and increases your dodge by 15% for 2 turns.",
        "Premeditation": "Gives you 2 combo points.",
        "Shadowstep": "You act again at once, and your next strike deals 20% more damage.",
        "Shadow Dance": "For 3 turns, Ambush, Cheap Shot and Garrote have no cooldown."},
    "runemaster": {"Glyphic Ruin": "Spends your runes to deal damage."},
    "shaman": {
        "Reincarnation": "Heals you for a large amount.", "Stone Summons": TAUNT + " Earthen Guardian only.",
        "Mana Tide Totem": "Water totem. Restores Mana to the whole party."},
    "starcaller": {"Lunar Authority": "Tank stance." + TANK, "Moonwell's Blessing": "Increases your party's mana per turn."},
    "stormbringer": {
        "Whirlwind Aegis": "Increases your armor and haste. Only one Aegis at a time.",
        "Crushing Pressure": "The target takes 5% more damage from every source. Only one Pressure spell at a time.",
        "Shocking Aegis": "Increases your spell critical strike chance and lowers the chance that you're critically hit. Only one Aegis at a time.",
        "Stabilizing Pressure": "Increases your haste. Only one Pressure spell at a time.",
        "Tempest Aegis": "Increases your Nature and Frost Resistance. Only one Aegis at a time.",
        "Static Lock": "The target deals 8% less damage for 2 turns."},
    "sun_cleric": {
        "Valkyr's Calling": "Deals Holy damage to every enemy near the target.", "Seraph's Vigil": "Tank stance." + TANK},
    "templar": {
        "Temple Guardian": "Heals the whole party.", "Blade of Faith": "Deals Holy damage each turn for 5 turns. Consumes 3 Oaths.",
        "Interdict": "Lowers an enemy's spell hit chance by 70% for 2 turns.",
        "Libram of Grace": "Heals the whole party each turn for 3 turns.", "Testament of Fortitude": "Heals you each turn for 3 turns.",
        "Force of Golganneth": "Deals Holy damage to up to 5 enemies each turn for 3 turns.",
        "Barrier of Light": "The party receives 30% more healing for 3 turns.",
        "Tome of Light": "Shields you, absorbing damage for 3 turns.",
        "Righteous Tempest": "Deals Physical damage to up to 5 enemies each turn for 3 turns. Consumes 4 Oaths.",
        "Testament of Strength": "Increases your damage by 25% for 3 turns. Titanstrike can be used at any health while it lasts.",
        "Templar's Oath": "Increases your party's Stamina and armor.", "Oath of the Wall": "Tank stance." + TANK,
        "Mend Ward": "Heals an ally.", "Oath of Challenge": TAUNT},
    "tinker": {
        "Sticky Bomb": "Deals Fire damage to every enemy in a row for 2 turns.",
        "Piercing Augmentation": "Increases your armor penetration and spell penetration. Only one augment or round at a time.",
        "Bomb Toss": "Deals Fire damage each turn for 3 turns.",
        "Magic Augmentation": "Your attacks ignore 15% of the target's armor. Only one augment or round at a time.",
        "Nanobot Reconstruction": "Heals an ally each turn for 6 turns. One ally at a time.",
        "Stim Rounds": "Repair Shot also heals up to 2 more allies for 30% as much. Only one augment or round at a time.",
        "Mechsuit: Combustion": "Deals Fire damage to an enemy and those near it. Shares a cooldown with other Mechsuit abilities.",
        "Arcane Bionics": "The party takes less magic damage and receives more healing for 5 turns."},
    "witch_doctor": {
        "Base: Crystal Water": "Shields the party, absorbing damage, and lowers the magic damage they take for 3 turns. Only one Base at a time.",
        "Spirit Fetish": "Increases your party's Spirit and mana per turn."},
    "witch_hunter": {
        "Pommel Smash": "Deals damage.", "Pavise": "Shields you, absorbing damage for 3 turns.",
        "Hunter's Ward": "Increases your party's Shadow Resistance.", "Black Knight's Vigil": "Tank stance." + TANK},
}


def main():
    bad, n = [], 0
    for cls, words in WORDS.items():
        path = ROOT / "data/abilities" / f"{cls}.json"
        raw = path.read_text(encoding="utf-8")
        data = json.loads(raw)
        have = {}
        for a in data["abilities"]:
            if a["name"] in words:
                if "--write" in sys.argv:
                    a["description"] = words[a["name"]]
                have[a["name"]] = a["description"]
        if "--write" in sys.argv:
            path.write_text(json.dumps(data, indent=2, ensure_ascii="\\u" in raw) + ("\n" if raw.endswith("\n") else ""), encoding="utf-8")
        for name, text in words.items():
            n += 1
            if have.get(name) != text:
                bad.append(f"{cls}: {name}: " + ("no such skill" if name not in have else have[name][:80]))
    print("\n".join("  FAIL " + b for b in bad) or f"skill words OK: {n} skills say what they do.")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
