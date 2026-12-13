"""The town's 24 raid leaders (Kyle's RL1 sheet, claude/town_raid_leaders_rl1_prompt.md, 12 Dec 2026).

Writes their creature records into data/creatures/creatures.json and their kits into data/creatures/ability_kits.json.
Safe to run again: it replaces its own entries and touches nothing else.

A raid meets your party at its own level (world/town/raids.py), anywhere from 25 to 60, so every kit here is written
for level 40 ("kit_level": 40) and world/creature_manager.rescale_kit moves it to the level the leader spawns at.
The Stitched Captain is written but held back: he comes out of the Unmapped, and no raid sends him until it exists.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CREATURES = ROOT / "data" / "creatures" / "creatures.json"
KITS = ROOT / "data" / "creatures" / "ability_kits.json"
KIT_LEVEL = 40
BOSS_MULT = 1.5


def hit(name, amount, cd=0, school="physical", mana=0, **extra):
    return dict({"name": name, "kind": "damage", "amount": amount, "cooldown": cd, "mana_cost": mana,
                 "school": school}, **extra)


def aoe(name, amount, cd=4, school="physical", **extra):
    return hit(name, amount, cd, school, is_aoe=True, **extra)


def stun(name, amount, cd=5, school="physical"):
    return hit(name, amount, cd, school, authored_mechanic="stun",
               rider={"effect": "debuff", "duration": 1, "is_stun": True, "stat_mods": {}})


def dot(name, amount, cd=4, school="physical", duration=4, dispel=None):
    d = {"name": name, "kind": "dot", "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school,
         "duration": duration}
    if dispel:
        d["dispel_type"] = dispel
    return d


def buff(name, mods, cd=6, duration=3):
    return {"name": name, "kind": "buff", "amount": 0, "cooldown": cd, "mana_cost": 0, "school": "physical",
            "duration": duration, "stat_mods": mods, "self_only": True}


def weaken(name, mods, cd=5, duration=2):
    return {"name": name, "kind": "debuff", "amount": 0, "cooldown": cd, "mana_cost": 0, "school": "physical",
            "duration": duration, "is_aoe": True, "stat_mods": mods}


def mend(name, amount, cd=6, school="nature"):
    return {"name": name, "kind": "heal", "amount": amount, "cooldown": cd, "mana_cost": 0, "school": school,
            "hp_below": 0.5}


#: name -> (kit id, template, kit)
LEADERS = {
    "Mara Coldhand": ("rl_mara_coldhand", "humanoid_rogue", [
        hit("Hooked Knife", 210), hit("Both Knives", 290, 3), dot("Opened Vein", 48),
        buff("Ring of Stolen Keys", {"agility": 40})]),
    "Old Dace Fennick": ("rl_old_dace_fennick", "humanoid_ranged", [
        hit("Heavy Bolt", 230), aoe("Bolt Through Two", 170), stun("Pinning Shot", 190),
        buff("One Good Eye", {"attack_power": 60})]),
    "Tuskmother Grukka": ("rl_tuskmother_grukka", "humanoid_caster", [
        hit("Thorn Lash", 200, 0, "nature", 30), hit("Stone-Headed Staff", 250, 3),
        dot("Bramble Crown", 45, school="nature", dispel="magic"), mend("Mother's Mending", 260)]),
    "Bristlechief Oggar": ("rl_bristlechief_oggar", "humanoid_warrior", [
        hit("Jagged Axe", 220), hit("Iron Tusk Gore", 320, 4), aoe("Wide Swing", 170, 5),
        buff("Shield of Thorns", {"armor": 180})]),
    "Old Greyjaw": ("rl_old_greyjaw", "beast_large", [
        hit("Old Jaws", 220), aoe("Dragging Chain", 170), stun("Bring Down", 260),
        weaken("Torn Ear Howl", {"agility": -20}, 6)]),
    "Hollowmother": ("rl_hollowmother", "beast_fast", [
        hit("Pale Bite", 210, 0, "frost"), aoe("Frost Breath", 160, 4, "frost"),
        dot("Cold Bite", 45, school="frost", duration=3), buff("Rime on the Fur", {"armor": 150})]),
    "Skraeva Stormshriek": ("rl_skraeva_stormshriek", "humanoid_caster", [
        hit("Talon Spark", 200, 0, "nature", 30), aoe("Stormshriek", 160, 4, "nature"),
        hit("Lightning Rake", 290, 4, "nature"), weaken("Wingbeat Gale", {"agility": -20})]),
    "Widow Kessra": ("rl_widow_kessra", "humanoid_rogue", [
        hit("Hooked Talons", 210), hit("Leering Dive", 300, 4),
        dot("Festering Scratch", 50, school="nature", dispel="poison"), buff("Black Veil", {"agility": 40})]),
    "Gorvul the Gate-Breaker": ("rl_gorvul", "humanoid_warrior", [
        hit("Iron-Bound Log", 260), stun("Battering Ram", 340, 4), aoe("Sweep the Yard", 190, 5),
        weaken("Both Heads Roar", {"attack_power": -40}, 5, 3)]),
    "Mother Mogga": ("rl_mother_mogga", "humanoid_caster", [
        hit("Skull Lantern Flame", 210, 0, "fire", 30), aoe("Boiling Pot", 150, 4, "fire"),
        dot("Burning Brand", 50, school="fire", dispel="magic"), mend("Hearty Stew", 250)]),
    "Glurrga the Deep": ("rl_glurrga", "humanoid_warrior", [
        hit("Whalebone Harpoon", 220), stun("Haul In", 290, 4), aoe("Deep Gurgle", 150, 4, "frost"),
        buff("Barnacle Hide", {"armor": 180})]),
    "Tide-Mother Sshalva": ("rl_tide_mother_sshalva", "humanoid_caster", [
        hit("Tidal Bolt", 210, 0, "frost", 30), hit("Trident Thrust", 240, 3), aoe("Crashing Wave", 170, 4, "frost"),
        mend("Four-Armed Weave", 240, school="frost")]),
    "Ssarvok Riptide": ("rl_ssarvok_riptide", "humanoid_warrior", [
        hit("Coral Glaive", 230), aoe("Riptide Sweep", 180), hit("Breaking Wave", 320, 4),
        buff("Coral Plate", {"armor": 200})]),
    "Kolrah Sunscorch": ("rl_kolrah_sunscorch", "humanoid_warrior", [
        hit("Long Spear", 220), aoe("Trample", 180), stun("Sunscorched Charge", 310, 4),
        buff("Feathered Shield", {"armor": 160})]),
    "Hagga Dustmane": ("rl_hagga_dustmane", "humanoid_ranged", [
        hit("Bone-Tipped Arrow", 220), aoe("Arrow Storm", 160), dot("Barbed Shaft", 48),
        buff("Steady Draw", {"attack_power": 60})]),
    "Old Hoarmaw": ("rl_old_hoarmaw", "beast_large", [
        hit("Tree Trunk", 260), aoe("Ground Shake", 180), hit("Crushing Swing", 330, 5),
        weaken("Frozen Breath", {"agility": -20})]),
    "The Rime King": ("rl_rime_king", "beast_large", [
        hit("Ice-Spiked Fist", 230, 0, "frost"), aoe("Winter's Court", 170, 4, "frost"),
        dot("Frostbite", 48, school="frost"), buff("Crown of Ice", {"armor": 180})]),
    "Horned Vessir": ("rl_horned_vessir", "demon_caster", [
        hit("Curved Blade", 200), hit("Shadow Wisp", 250, 3, "shadow", 30),
        dot("Smouldering Hex", 45, school="shadow", dispel="curse"),
        weaken("Purple Smoke", {"attack_power": -40, "spell_power": -40}, 5, 3)]),
    "The Lady of Thorns": ("rl_lady_of_thorns", "demon_caster", [
        hit("Thorn Staff", 200, 0, "nature", 30), aoe("Grasping Briars", 160, 4, "nature"),
        dot("Dead Flowers", 50, school="nature", dispel="poison"), mend("Cloak of Leaves", 240)]),
    "Grubnash the Deepdigger": ("rl_grubnash", "humanoid_warrior", [
        hit("Two Picks", 230), stun("Pick to the Knee", 280, 4), aoe("Cave In", 180),
        buff("Ore in the Hide", {"armor": 200})]),
    "Maw-of-Stone": ("rl_maw_of_stone", "humanoid_caster", [
        hit("Crystal Shard", 210, 0, "nature", 30), aoe("Crystal Burst", 160, 4, "nature"),
        dot("Grinding Stone", 45), mend("Stone Glow", 240)]),
    "Raggah One-Ear": ("rl_raggah_one_ear", "humanoid_warrior", [
        hit("Chain Flail", 230), aoe("Rusted Pot Swing", 170), dot("Mangy Bite", 45, school="nature", dispel="disease"),
        buff("Frenzy", {"agility": 40})]),
    "The Packmaster": ("rl_packmaster", "humanoid_warrior", [
        hit("Whip Crack", 200), hit("Stolen Blade", 280, 4),
        {"name": "Loose the Hyenas", "kind": "summon", "amount": 0, "cooldown": 6, "mana_cost": 0,
         "school": "physical", "duration": 0, "authored_mechanic": "summon",
         "summon": {"name": "Dustmane Hyena", "template": "beast_fast", "kit": None, "count": 2, "level_offset": -3,
                    "max_alive": 2, "max_casts": 1}},
        buff("Hold the Line", {"armor": 160})]),
    "The Stitched Captain": ("rl_stitched_captain", "undead_warrior", [
        hit("Mismatched Blade", 240), hit("The Wrong Arm", 320, 4), mend("Golden Seam", 240, school="holy"),
        weaken("Broken Banner", {"attack_power": -40}, 5, 3)]),
    # ---- RL2, the Unmapped's other leaders (claude/town_raid_leaders_rl2_prompt.md, Kyle's art 13 Dec 2026)
    "The Gatekeeper of Nowhere": ("rl_gatekeeper_of_nowhere", "humanoid_warrior", [
        hit("Iron Mace", 230), stun("Slammed Door", 230), buff("Barred Window", {"armor": 200}),
        aoe("Wind From Another Sky", 160, 5, "arcane")]),
    "Mirelle of the Two Tides": ("rl_mirelle_two_tides", "humanoid_warrior", [
        hit("Hooked Glaive", 220), aoe("Two Tides", 170, 4, "frost"), dot("Sand in the Wound", 46, 4),
        mend("Low Tide", 230, school="nature")]),
    "The Compass-Eater": ("rl_compass_eater", "beast_fast", [
        hit("Long Claws", 220), hit("Needle Quills", 290, 3), weaken("Every Way at Once", {"hit_rating": -8}, 5),
        aoe("Spinning Needles", 160, 5)]),
    "Old Stitchwife": ("rl_old_stitchwife", "humanoid_caster", [
        hit("Bone Needle", 210, 0, "physical", 20), dot("Gold Thread", 48, 4, "holy", dispel="magic"),
        stun("Sewn Shut", 200, 5, "arcane"), mend("Patch Herself Up", 260, school="holy")]),
    "The Borrowed Bear": ("rl_borrowed_bear", "beast_large", [
        hit("Mismatched Claws", 230), hit("Every Animal's Bite", 320, 4), aoe("Rearing Swipe", 170, 5),
        buff("Borrowed Hide", {"armor": 180})]),
    "The Empty Helm": ("rl_empty_helm", "undead_warrior", [
        hit("Broken Lance", 230), hit("Charge From Nowhere", 310, 4),
        weaken("Violet Mist", {"spell_power": -30, "attack_power": -30}, 5, 3), buff("Nothing Inside", {"armor": 200})]),
    "The Seamlight Lamplighter": ("rl_lamplighter", "humanoid_caster", [
        hit("Lamplighter's Pole", 210, 0, "fire", 20), aoe("Six Lamps", 160, 4, "fire"),
        dot("Wick", 46, 4, "fire", dispel="magic"), stun("Snuffed", 200, 5, "shadow")]),
    "The Wandering Isle": ("rl_wandering_isle", "beast_large", [
        hit("Great Claw", 230), stun("Crushing Pincer", 240), aoe("Falling Earth", 170, 5),
        buff("Shell of Land", {"armor": 220})]),
    "The Seam-Hound": ("rl_seam_hound", "beast_fast", [
        hit("Torn Jaws", 220, 0, "arcane"), hit("Through the Seam", 300, 3, "arcane"),
        dot("Starlight Bleed", 46, 4, "arcane", dispel="magic"), buff("Staple Collar", {"agility": 40})]),
    "The Tollkeeper": ("rl_tollkeeper", "humanoid_warrior", [
        hit("Coin Flail", 230), aoe("Spilled Coins", 170, 4), weaken("The Toll", {"haste": -15}, 5, 3),
        stun("Strongbox Slam", 240)]),
    "Bramble-and-Bone": ("rl_bramble_and_bone", "undead_warrior", [
        hit("Hooked Sickle", 220), dot("Root Grip", 48, 4, "nature", dispel="magic"),
        aoe("Reaping Sweep", 170, 4), mend("Roots Grow Back", 240)]),
    "The Hourglass Warden": ("rl_hourglass_warden", "humanoid_caster", [
        hit("Pendulum", 210, 0, "arcane", 20), weaken("Slow Sand", {"haste": -20}, 5, 3),
        aoe("Spilled Hour", 160, 4, "arcane"), buff("Turned Over", {"spell_power": 60})]),
    "The King of No Kingdom": ("rl_king_of_no_kingdom", "undead_caster", [
        hit("Sceptre", 210, 0, "shadow", 20), dot("Royal Decree", 48, 4, "shadow", dispel="magic"),
        weaken("Kneel", {"attack_power": -40}, 5, 3), mend("Five Crowns", 250, school="shadow")]),
    "The Gilded Golem": ("rl_gilded_golem", "elemental_bruiser", [
        hit("Stone Fist", 240), stun("Cottage Wall", 250), aoe("Golden Seams Crack", 170, 5, "holy"),
        buff("Mortared", {"armor": 240})]),
    "The Weathervane": ("rl_weathervane", "elemental_caster", [
        hit("Iron Beak", 210, 0, "physical", 20), aoe("Turning Wind", 170, 4, "nature"),
        stun("Pointed North", 200, 5, "nature"), weaken("Creak", {"hit_rating": -8}, 5)]),
    "The First Who Followed": ("rl_first_who_followed", "humanoid_rogue", [
        hit("Walking Stick", 200), hit("The Shadow Reaches", 320, 4, "shadow"),
        dot("Long Shadow", 48, 4, "shadow", dispel="magic"), weaken("Followed Home", {"agility": -20}, 6)]),
}


def main():
    cr = json.loads(CREATURES.read_text(encoding="utf-8"))
    kt = json.loads(KITS.read_text(encoding="utf-8"))
    hyena = cr["creatures"].get("Dustmane Hyena", {}).get("ability_kit")
    for name, (kit_id, template, kit) in LEADERS.items():
        old = cr["creatures"].get(name)
        if old is not None and old.get("ability_kit") != kit_id:
            raise SystemExit(f"{name} is already another creature in the game; give this leader another name")
        for a in kit:
            if a.get("kind") == "summon":
                a["summon"]["kit"] = hyena
        kt["kits"][kit_id] = kit
        cr["creatures"][name] = {"template": template, "level_range": [25, 60], "is_boss": True,
                                 "ability_kit": kit_id, "boss_multiplier": BOSS_MULT, "kit_level": KIT_LEVEL}
    CREATURES.write_text(json.dumps(cr, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    KITS.write_text(json.dumps(kt, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(LEADERS)} raid leaders written")


if __name__ == "__main__":
    main()
