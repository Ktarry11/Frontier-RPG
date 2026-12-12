"""What each class is, in a line, for the character creation preview.

Kyle, 11 Dec 2026: "it's a big box showing only HP and Mana. With 30 classes, a one-line role and fantasy summary
would help a lot... Otherwise new players will be picking blind." Each entry is (roles, summary): the roles its
specialisations can fill (data/talents/<class>_*.json), then what it feels like to play.
"""

BLURBS = {
    "Warrior": ("Tank, Melee damage",
                "Plate and steel. Crush one target with a two-hander, rage with a weapon in each hand, or hold "
                "every enemy's eye behind a shield."),
    "Rogue": ("Melee damage",
              "Poisons, blades and shadows. Build up combo points and spend them on finishers that end fights "
              "before they start."),
    "Hunter": ("Ranged damage",
               "A bow or a gun and a loyal beast at your side, with traps waiting for anything that gets too close."),
    "Mage": ("Ranged damage",
             "Arcane, fire and frost. Big spells from the back row, and the control to keep enemies off you."),
    "Warlock": ("Ranged damage",
                "Curses, demons and shadowflame. Slow, certain damage, with a demon fighting at your side."),
    "Priest": ("Healer, Ranged damage",
               "Shields and the Light keep the party standing, or the mind becomes a weapon in the shadows."),
    "Druid": ("Healer, Ranged damage, Melee damage",
              "A shapeshifter. Fight with the sun and moon, with claws and hide, or with slow green healing."),
    "Shaman": ("Healer, Ranged damage, Melee damage",
               "Totems and the elements. Lightning from range, a weapon wreathed in storm, or the healing tide."),
    "Paladin": ("Tank, Healer, Melee damage",
                "A holy warrior in plate. Shield the party, heal it, or bring the Light down at the end of a hammer."),
    "Stormbringer": ("Ranged damage, Support",
                     "A storm caller. Bank static and break it on one target, drown the field in frost and flood, "
                     "or carry the whole party on the wind."),
    "Tinker": ("Ranged damage, Healer, Melee damage",
               "An engineer. Napalm from range, field repairs for the party, or a powered Mechsuit with a construct "
               "at your side."),
    "Venomancer": ("Tank, Melee damage, Ranged damage, Healer",
                   "Poison and chitin. Tank in beetle form, stalk in spider form, rot enemies from range, or heal "
                   "with Shadra's grace."),
    "Primalist": ("Tank, Healer, Ranged damage, Melee damage",
                  "Earth and the wild. Call stone from range, heal with every hammer blow, tank as a stone-clad "
                  "thane, or hunt with a beast at your heel."),
    "Runemaster": ("Melee damage, Ranged damage",
                   "A rune carver. Weave the elements into your weapon, chain glyphs into arcane bursts, or swing an "
                   "elemental runeblade with both hands."),
    "Cultist": ("Tank, Melee damage, Ranged damage, Healer",
                "Touched by the void. Build Insanity and spend it as a shadow tank, a void bruiser, a ranged caster "
                "or a healer who heals by harming."),
    "Starcaller": ("Tank, Healer, Ranged damage, Melee damage",
                   "Blessed by the moon. Guard the party with starlight, heal with it, loose arcane arrows, or cut "
                   "through enemies up close."),
    "Sun Cleric": ("Healer, Ranged damage, Tank, Melee damage",
                   "A bearer of the sun. Bless and heal your allies, sear enemies from range, hold the line behind a "
                   "shield, or fight with fists of light."),
    "Guardian": ("Tank, Melee damage, Support",
                 "Shield and song. Hold the line, duel with sword and spear, or lead the party with battle ballads."),
    "Witch Hunter": ("Melee damage, Ranged damage",
                     "A monster hunter. Brand foes with a greatsword, fight with two burning blades, fire one perfect "
                     "crossbow bolt, or hunt with a musket and a pack of hounds."),
    "Templar": ("Tank, Melee damage",
                "Bound by oath. Strike with holy fervour, tank with a warstaff, or call holy fire down with every "
                "blow."),
    "Reaper": ("Tank, Melee damage",
               "A harvester of souls. Tank by turning parries into souls, finish off the wounded with a two-hander, "
               "or spend souls with a blade in each hand."),
    "Witch Doctor": ("Healer, Ranged damage",
                     "Voodoo and brews. Heal with thrown potions, hunt with bow and serpent, or hex enemies with "
                     "effigies."),
    "Ranger": ("Ranged damage, Melee damage, Support",
               "A wilderness fighter. Long shots with a bow, dirty work up close with blades, or horns and falcons "
               "that make the whole party hit harder."),
    "Pyromancer": ("Ranged damage, Healer",
                   "Burns everything. Stack fire and detonate it, cast spells that echo like a dragon's, or heal with "
                   "phoenix flame."),
    "Necromancer": ("Ranged damage",
                    "A master of the dead. Raise an army to do the work, spread plague, or kill with cold that feeds "
                    "on itself."),
    "Knight of Xoroth": ("Tank, Melee damage",
                         "A demon knight. Tank behind a swarm of imps, butcher with brimstone, or fight with "
                         "shadowflame drawn from your own mind."),
    "Felsworn": ("Ranged damage, Melee damage, Tank",
                 "Sworn to fel. Rain down shadowflame, cut with two glaives, or tank as a demon that grows stronger "
                 "every time it's hit."),
    "Chronomancer": ("Ranged damage, Healer",
                     "A bender of time. Fire a wand empowered by strange devices, rot a target across a dozen turns, "
                     "or heal by undoing the wound."),
    "Bloodmage": ("Melee damage, Tank, Healer, Ranged damage",
                  "Blood magic. Bleed enemies up close, refuse to die as a tank, heal by hurting, or cast spells paid "
                  "for from your own veins."),
    "Barbarian": ("Melee damage, Support, Ranged damage",
                  "Big weapons and a bigger temper. Crush with critical strikes, rally the warband, or throw spears "
                  "and axes from range."),
}


def blurb(class_name):
    return BLURBS.get(class_name, ("", ""))
