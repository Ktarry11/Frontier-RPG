"""Every big star is a choice between things that suit the same job (Kyle, 26 Dec 2026: "its going to be a lot of 'Druid tank vs druid tank' and both options
are good but and a real choice").

Each spec has five: how it hits, what comes of it, its own choice, how it lasts, and what it's made of. A spec with two jobs has four more for the second. The
options are made here out of the spec's own abilities and the rules (combat/laws.py), from the lists below. What was written by hand for a spec
(specs_a, specs_b) is always one of the four. `node(spec, job, part, hand)` -> [(name, payload)].
"""
import zlib

#: the second job, and what's what for the specs whose abilities don't say (classic classes share theirs between trees)
SECOND = {"druid_feral": "tank", "shaman_enhancement": "tank", "mage_frost": "healer", "primalist_grovekeeper": "healer"}
KIT = {
 ("druid_feral", "dps"): "claw shred rake ferocious_bite ravage swipe_cat berserk", ("druid_feral", "tank"): "maul mangle swipe_bear growl barkskin survival_instincts thorns",
 ("druid_balance", "dps"): "starfire wrath moonfire insect_swarm starfall typhoon force_of_nature", ("druid_restoration", "healer"): "rejuvenation regrowth healing_touch wild_growth swiftmend",
 ("shaman_enhancement", "dps"): "stormstrike lava_lash earth_shock flame_shock feral_spirit magma_totem", ("shaman_enhancement", "tank"): "earth_shock stormstrike chain_lightning magma_totem shamanistic_rage stone_summons earth_shield",
 ("shaman_elemental", "dps"): "lightning_bolt lava_burst chain_lightning flame_shock frost_shock thunderstorm", ("shaman_restoration", "healer"): "healing_wave lesser_healing_wave chain_heal riptide earth_shield",
 ("mage_frost", "dps"): "frostbolt ice_lance cone_of_cold blizzard deep_freeze icy_veins", ("mage_frost", "healer"): "icy_penance frostfall frostbolt ice_lance ice_barrier",
 ("mage_fire", "dps"): "fireball pyroblast fire_blast living_bomb blast_wave combustion", ("mage_arcane", "dps"): "arcane_blast arcane_missiles arcane_barrage arcane_explosion arcane_power",
 ("warrior_arms", "dps"): "mortal_strike overpower execute rend cleave bladestorm sweeping_strikes", ("warrior_fury", "dps"): "bloodthirst whirlwind execute heroic_strike cleave recklessness death_wish",
 ("warrior_protection", "tank"): "devastate heroic_strike concussion_blow thunder_clap shockwave taunt shield_wall last_stand", ("paladin_holy", "healer"): "holy_light flash_of_light holy_shock lay_on_hands divine_illumination",
 ("paladin_protection", "tank"): "hammer_of_the_righteous judgement avengers_shield consecration hand_of_reckoning holy_shield divine_shield", ("paladin_retribution", "dps"): "crusader_strike judgement divine_storm hammer_of_wrath exorcism consecration",
 ("priest_holy", "healer"): "heal flash_heal greater_heal renew prayer_of_healing circle_of_healing guardian_spirit", ("priest_discipline", "healer"): "penance flash_heal renew prayer_of_healing power_word_shield pain_suppression",
 ("priest_shadow", "dps"): "mind_blast mind_flay shadow_word_pain vampiric_touch mind_sear dispersion", ("rogue_assassination", "dps"): "mutilate envenom garrote rupture deadly_poison fan_of_knives cold_blood",
 ("rogue_combat", "dps"): "sinister_strike eviscerate riposte rupture fan_of_knives adrenaline_rush killing_spree", ("rogue_subtlety", "dps"): "hemorrhage ambush backstab eviscerate rupture shadow_dance evasion",
 ("warlock_affliction", "dps"): "haunt drain_life corruption unstable_affliction curse_of_agony life_tap shadow_bolt", ("warlock_demonology", "dps"): "shadow_bolt searing_pain immolate corruption metamorphosis demonic_empowerment",
 ("warlock_destruction", "dps"): "chaos_bolt conflagrate searing_pain immolate shadowburn shadow_bolt", ("hunter_beast_mastery", "dps"): "steady_shot arcane_shot multi_shot serpent_sting bestial_wrath",
 ("hunter_marksmanship", "dps"): "aimed_shot steady_shot chimera_shot multi_shot serpent_sting", ("hunter_survival", "dps"): "explosive_shot counterattack arcane_shot multi_shot black_arrow serpent_sting explosive_trap",
 ("primalist_grovekeeper", "healer"): "hand_of_the_earthmother grove_tender sacred_grove primal_pulse blessing_of_neptulon",
}
#: written by hand for the second job
HAND_SECOND = ("Winter Weight", "Bear in the Doorway", "Rock Under the Skin")
NO_PARRY = ("druid_feral", "bloodmage_eternal", "venomancer_fortitude")
HURTS, MENDS = ("damage", "spell_damage", "ranged_damage", "damage_and_heal"), ("heal", "hot", "damage_and_heal")

#: rules anybody who deals damage could want, (name, payload)
AFTER = [
 ("Stay on One", "law:same_target:3"), ("Never the Same Twice", "law:if_change_dmg:9"), ("Again, and Again", "law:if_again_dmg:10"), ("Use All of It", "law:per_kinds_dmg:2"),
 ("Hot Hand", "law:per_crits_dmg:2"), ("Salt in the Cut", "law:afflicted:11"), ("Pile On", "law:if_piled_dmg:14"), ("Every Color", "law:if_prism_dmg:12"),
 ("Quick Start", "law:if_early_dmg:16"), ("Long Way Home", "law:per_turns_dmg:1; g:haste:2"), ("One Left", "law:if_duel_dmg:11"), ("The More the Merrier", "law:per_foes_dmg:4"),
 ("In One Piece", "law:if_hale_dmg:10"), ("Nothing to Lose", "law:if_hurt_dmg:16"), ("Giant Killer", "law:if_boss_dmg:9"), ("Sweeping Up", "law:if_small_dmg:13; law:kill_heal:4"),
 ("Worth the Wait", "law:if_rare_dmg:13"), ("Keep It Simple", "law:if_plain_dmg:11"), ("Light Feet", "law:if_swift_dmg:12"), ("Take Your Time", "law:if_slow_dmg:13"),
 ("Straight Through", "law:overkill:60; g:low_health_damage_pct:5"), ("First Word", "law:if_fresh_foe_dmg:15"), ("Weak Spot", "law:if_marked_dmg:11"), ("On a Roll", "law:reaping:5"),
 ("Third Time", "law:every_third:26"), ("Full Tank", "law:if_brim_dmg:12"), ("Running on Fumes", "law:if_dry_dmg:15"), ("Better Together", "law:per_friends_dmg:2"),
 ("Well Wrapped", "law:if_shielded_dmg:12; law:opening_shield:6"), ("Somebody's Down", "law:if_fallen_dmg:18; law:if_needed_dmg:6")]
LAST = [
 ("Take It Back", "@crit 30 1 > leech 25"), ("Share It Out", "law:mend:8"), ("Second Wind", "law:second_wind:25"), ("Come Prepared", "law:opening_shield:14"),
 ("Hard to Finish", "law:if_hurt_taken:12"), ("Thorny", "law:thorns:18; g:damage_taken_pct:-1"), ("Not Today", "law:death_save:20"), ("Thick Skin", "g:max_health_pct:5; r:stamina:10"),
 ("Duck", "g:dodge:3; @avoid 60 1 > buff dmg 8 2"), ("Cold Head", "law:first_cc:1; g:magic_damage_taken_pct:-3"), ("Good Patient", "g:healing_taken_pct:8"), ("Dug In", "law:per_turns_taken:1"),
 ("Quick to Heal", "r:hp5:14; law:if_mending_taken:6"), ("Not My First", "law:if_early_taken:12")]
MADE = {
 "phys": [("By the Numbers", "g:crit_chance:3"), ("In a Hurry", "g:haste:5"), ("Raw Strength", "r:attack_power:22"), ("Find the Gap", "g:armor_penetration_pct:8"), ("When It Lands", "g:crit_damage_physical:14"),
          ("All Heart", "law:attack_power_from_stamina:9"), ("Never Miss", "g:hit_rating:2; g:physical_damage:3"), ("Old Scars", "law:per_scars_dmg:1; r:stamina:8"), ("Every Muscle", "g:all_stats_pct:3")],
 "spell": [("By the Numbers", "g:crit_chance:3"), ("In a Hurry", "g:haste:5"), ("Raw Power", "r:spell_power:14"), ("Deep Pockets", "g:max_mana_pct:8; law:if_brim_dmg:4"), ("When It Lands", "g:crit_damage_spell:14"),
           ("Quiet Mind", "law:spell_power_from_spirit:10"), ("Body and Mind", "law:spell_power_from_stamina:3; r:stamina:6"), ("Half Price", "g:all_ability_cost_pct:7; law:refund:3"), ("Every Page", "g:all_stats_pct:3")],
 "healer": [("Raw Kindness", "r:healing_power:20"), ("In a Hurry", "g:haste:5"), ("Deep Pockets", "g:max_mana_pct:8"), ("Quiet Mind", "law:healing_power_from_spirit:10"), ("By the Numbers", "g:crit_chance:4"),
            ("Clear Head", "law:healing_power_from_intellect:8"), ("Snail Shell Pendant", "r:mp5:10"), ("Body and Mind", "law:healing_power_from_stamina:4; r:stamina:6"), ("Every Page", "g:all_stats_pct:3")],
 "tank": [("Built Heavy", "r:stamina:18"), ("Plate on Plate", "r:armor:260"), ("Weather Everything", "g:magic_damage_taken_pct:-5"), ("Big Heart", "g:max_health_pct:6"), ("Knit Fast", "r:hp5:22; g:healing_taken_pct:3"),
          ("Hide Like Oak", "law:armor_from_stamina:100"), ("Good Patient", "g:healing_taken_pct:9"), ("Every Muscle", "g:all_stats_pct:3"), ("Angry About It", "law:attack_power_from_stamina:9")],
}
STAY = [
 ("The One That Dodges", "g:dodge:3; @avoid 40 1 > buff dodge 4 2"), ("The One That Soaks", "g:armor_pct:6; law:hardening:1"), ("The One That Hits Back", "law:thorns:25; g:threat_generation_pct:10"),
 ("The One That Won't Fall", "g:max_health_pct:5; law:if_hurt_taken:8"), ("The One That Mends", "law:second_wind:30; r:hp5:14"), ("Crowd in the Doorway", "law:if_crowd_taken:8"), ("Eye to Eye", "law:if_duel_taken:8"),
 ("Learn the Rhythm", "law:per_scars_taken:1"), ("Cold Iron", "g:magic_damage_taken_pct:-6"), ("Brace", "@hurt 25 2 > ward 6"), ("Lean Into It", "@hurt 20 2 > buff taken -8 2"),
 ("Take the Edge Off", "@hurt 20 2 > foe dealt -8 2"), ("Every Hit's a Lesson", "@hurt 25 2 > buff dmg 10 2; g:threat_generation_pct:8")]
PARRY = [("Turn It Aside", "g:parry:3; @avoid 40 1 > leech 40"), ("Answer Every One", "@avoid 50 1 > buff dmg 12 2; g:parry:1")]
KEEP = [
 ("Come Prepared", "law:opening_shield:18"), ("Not Today", "law:death_save:30"), ("Everybody Behind Me", "law:party_taken:2"), ("Settle In", "law:per_turns_taken:1; law:if_early_taken:4"),
 ("Under a Blanket", "law:if_mending_taken:7"), ("Behind the Bubble", "law:if_shielded_taken:9; law:opening_shield:8"), ("Fresh Legs", "law:fresh:9"), ("Look After Them", "law:pulse:2")]
AFTER_HEAL = [
 ("Burn Clean", "law:burn:18"), ("Worst First", "law:triage:18"), ("Layer on Layer", "law:if_tended_heal:11"), ("One for Each", "law:per_hots_heal:2"), ("Nothing Wasted, Ever", "law:overheal_shield:35"),
 ("Song for Everyone", "law:party_heal:4"), ("Steady Drip", "law:pulse:3"), ("Never the Same Twice", "law:if_change_heal:10"), ("Again, and Again", "law:if_again_heal:10"), ("Hurt and Then Help", "law:if_after_hit_heal:16; law:mend:10"),
 ("Warm Hands", "law:per_mended_heal:2"), ("Two Birds", "law:selfish:20; law:if_own_heal:10"), ("Over the Shield", "law:if_warded_heal:12"), ("Worth the Wait", "law:if_rare_heal:14"), ("Keep It Simple", "law:if_plain_heal:10"),
 ("Light Feet", "law:if_swift_heal:12"), ("Take Your Time", "law:if_slow_heal:12"), ("In the Thick of It", "law:per_foes_heal:3"), ("Pass It Along", "@heal 25 1 > spread 25")]
SAVING = [
 ("Lucky Pennies", "@healcrit 100 1 > res mana 2%"), ("Thrift", "g:heal_cost_pct:9"), ("On the House", "law:refund:7"), ("Full Jug", "law:if_brim_heal:10"), ("Last of the Jug", "law:if_dry_heal:16; g:max_mana_pct:3"),
 ("Slow Rain", "r:mp5:12"), ("Come Prepared", "law:opening_shield:14; g:heal_cost_pct:3"), ("Second Wind", "law:second_wind:25; r:mp5:4"), ("Everybody Behind Me", "law:party_taken:2"), ("Fourth One's Free", "law:fourth_free:1")]


class Kit:
    """One spec's abilities for one job, sorted by what they're for."""

    def __init__(self, spec, job, cls, abilities, own):
        self.spec, self.job, self.ab, self.cls = spec, job, abilities, cls
        row = KIT.get((spec, job))
        ids = [f"{cls}_{x}" for x in row.split()] if row else own
        self.missing = [i for i in ids if i not in abilities]
        ids = [i for i in ids if i in abilities]
        self.i = zlib.crc32(f"{spec}/{job}".encode())
        a = lambda i: abilities[i]                          # noqa: E731
        area = lambda i: a(i).get("target_type") in ("enemy_aoe", "party")      # noqa: E731
        self.single = [i for i in ids if a(i)["effect_type"] in HURTS and not area(i)]
        self.wide = [i for i in ids if a(i)["effect_type"] in HURTS and area(i)]
        self.dots = [i for i in ids if a(i)["effect_type"] in ("dot", "spell_dot")]
        self.heals = [i for i in ids if a(i)["effect_type"] in ("heal", "damage_and_heal") and not area(i)]
        self.many = [i for i in ids if a(i)["effect_type"] in ("heal", "hot") and area(i)]
        self.hots = [i for i in ids if a(i)["effect_type"] == "hot" and not area(i)]
        self.buffs = [i for i in ids if a(i)["effect_type"] == "buff" and a(i).get("target_type") in ("self", "ally") and (a(i).get("cooldown") or 0) >= 4]
        self.marks = [i for i in ids if a(i)["effect_type"] == "debuff" and (a(i).get("cooldown") or 0) >= 3]
        self.pets = [i for i in ids if a(i)["effect_type"] == "summon_pet"]
        self.used = set()

    def short(self, i):
        return i[len(self.cls) + 1:]

    def pick(self, row, need=lambda a: True):
        """The next of a list that hasn't been used up yet."""
        ok = [i for i in row if need(self.ab[i])]
        for i in ok:
            if i not in self.used:
                self.used.add(i)
                return i
        return ok[self.i % len(ok)] if ok else None

    def made(self):
        """Everything this job can do with its own abilities: [(name, payload)]."""
        out, nm = [], lambda i: self.ab[i]["name"]          # noqa: E731
        cd = lambda n: lambda a: (a.get("cooldown") or 0) >= n + 1              # noqa: E731
        t = "; g:threat_generation_pct:8" if self.job == "tank" else ""

        def add(row, name, pay, need=lambda a: True):
            i = self.pick(row, need)
            if i:
                out.append((name.format(nm(i)), pay.replace("#", self.short(i)) + t))
        if self.job == "healer":
            add(self.heals, "Fuller {}", "h:#:16")
            add(self.hots, "Longer {}", "l:#:1; h:#:6")
            add(self.many, "Wider {}", "h:#:16")
            add(self.heals, "Luckier {}", "c:#:14")
            add(self.hots, "Stronger {}", "h:#:18")
            add(self.heals + self.many, "Quicker {}", "k:#:1; h:#:6", cd(1))
            add(self.heals, "Cheaper {}", "$:#:20; h:#:4")
            add(self.heals, "{} for Two", "@heal 35 1 # > spread 40")
            add(self.heals + self.hots, "{} That Shields You", "@heal 30 2 # > shield 40; h:#:5")
            add(self.buffs, "Better {}", "p:#:25")
            add(self.buffs, "{}, More Often", "k:#:2", cd(3))
            add(self.single, "{} With a Point", "d:#:20")
            return out
        add(self.single, "Heavier {}", "d:#:12; x:#:15")
        add(self.dots, "Longer {}", "l:#:1; d:#:8")
        add(self.wide, "Wider {}", "d:#:18")
        add(self.single, "Sharper {}", "c:#:9; @crit 35 2 # > buff dmg 7 2")
        add(self.single, "{}, Twice", "@hit 22 1 # > bonus 60")
        add(self.dots, "Deeper {}", "d:#:20")
        add(self.single + self.wide, "Quicker {}", "k:#:1; d:#:6", cd(1))
        add(self.single, "{} That Feeds You", "@hit 30 1 # > leech 35; d:#:5")
        add(self.single, "{} That Opens Them Up", "@hit 30 2 # > foe taken 5 2")
        add(self.buffs, "Longer {}", "l:#:1; p:#:10")
        add(self.buffs, "{}, More Often", "k:#:2", cd(3))
        add(self.single, "Cheaper {}", "$:#:25; d:#:6")
        add(self.marks, "{}, More Often", "k:#:1; g:haste:2", cd(1))
        add(self.wide, "Cheaper {}", "$:#:25; d:#:8")
        if self.pets:
            out.append(("Fiercer Company", "g:pet_damage:14; g:pet_health:10" + t))
        return out


def _turn(row, k, n):
    """n of a list, starting somewhere of this spec's own and stepping, so that no two specs side by side get the same four."""
    step = next(s for s in (7, 5, 3, 1) if len(row) % s or len(row) == 1)
    return [row[(k + j * step) % len(row)] for j in range(min(n, len(row)))]


def nodes(kit, phys, hand):
    """{part: [four options]} for one spec and one job. `hand`: {part: [options written by hand for it]}."""
    k, made = kit.i, kit.made()
    after = {"dps": AFTER, "healer": AFTER_HEAL, "tank": STAY + ([] if kit.spec in NO_PARRY else PARRY)}[kit.job]
    last = {"dps": LAST, "healer": SAVING, "tank": KEEP}[kit.job]
    stuff = MADE[kit.job if kit.job != "dps" else "phys" if phys else "spell"]
    out, spare = {}, [m for m in made]

    def fill(part, row, n=4):
        have = list(hand.get(part, ()))
        for o in row:
            if len(have) >= n:
                break
            if o[0] not in [h[0] for h in have]:
                have.append(o)
        out[part] = have
        return have
    fill("n1", spare + _turn(after, k // 5 + 1, 6))
    left = [m for m in spare if m not in out["n1"]]
    fill("n2", _turn(after, k, 9))
    fill("c", left + [o for o in _turn(after, k // 7 + 3, 14) if o not in out["n2"]])
    fill("m1", ([m for m in left if m not in out["c"]][:1] if kit.job != "dps" else []) + _turn(last, k // 11, 8))
    fill("m2", _turn(stuff, k // 13, 6))
    return out
