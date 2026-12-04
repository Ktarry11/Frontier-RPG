"""A proc's tooltip line with the numbers it really delivers.

Flat proc payloads (damage_flat, heal_flat, smart_heal) are multiplied by the world curve at the WEARER'S level
(combat/status_effects.py, 15 Nov 2026), but the item's "describe" text was written with the base number - an
Arcanite Dragonling Core said "160 fire damage" and scorched for ~460 at 60. This puts the real number in.
"""
import re

_FLAT_KEYS = ("damage_flat", "heal_flat")


def describe(proc, level=None, wearer=None):
    """The line as the player reads it: the real flat numbers at their level, the chance as a percentage and the
    internal cooldown (Kyle, 30 Nov 2026: "We also need percentages in the description on the trinket and an internal
    cooldown within them"). Read off the proc itself, so the text can never disagree with what it does."""
    text = (proc or {}).get("describe") or ""
    if not text:
        return text
    if level is not None:
        try:
            from combat.world_curve import world_scale
            ws = world_scale(level)
        except Exception:                                      # noqa: BLE001
            ws = None
        for key in _FLAT_KEYS if ws else ():
            base = proc.get(key)
            if isinstance(base, (int, float)) and base > 0:
                real = int(round(base * ws))
                # and the wearer's own power, when the proc takes some (status_effects.proc_power, 4 Dec 2026)
                if wearer is not None:
                    from combat.status_effects import proc_power
                    real += proc_power(wearer, proc, heal=(key == "heal_flat"))
                if real != int(base):
                    # a number that ends the sentence ("heal for 220.") scales too: only a decimal or a % stops it
                    text = re.sub(rf"(?<![\d.]){int(base)}(?!\d|%|\.\d)", str(real), text, count=1)
    if (proc.get("damage_flat") or proc.get("heal_flat")) and proc.get("power") != "none":
        trig = proc.get("trigger")
        if proc.get("power"):
            kind = proc["power"]
        elif proc.get("damage_flat"):
            kind = "attack" if ((proc.get("school") or "physical") == "physical" or trig == "on_weapon_swing") \
                else "spell"
        else:
            from combat.status_effects import _FIGHTER_TRIGGERS
            kind = "health" if trig in _FIGHTER_TRIGGERS else "healing"
        what = {"spell": "spell power", "attack": "attack power", "healing": "healing power",
                "health": "maximum health", "best": "spell or attack power"}.get(kind, "power")
        if "grows with" not in text.lower():
            text = text.rstrip() + f" Grows with your {what}."
    return with_odds(text, proc)


def with_odds(text, proc):
    """Put the chance and the cooldown into a proc's line: "a chance" becomes "a 10% chance", and "(Once every 5
    turns.)" goes on the end. A line that already says its own percentage chance or cooldown is left to say it."""
    chance, icd = proc.get("chance"), proc.get("icd")
    if isinstance(chance, (int, float)) and 0 < chance < 100 and not re.search(r"\d+% chance", text):
        pct = f"{chance:g}%"
        new = re.sub(r"\ba chance\b", f"a {pct} chance", text, count=1)
        text = new if new != text else text.rstrip(".") + f" ({pct} chance)."
    if isinstance(icd, (int, float)) and icd > 0 and not re.search(r"once every", text, re.I):
        text = text.rstrip() + (" (Once every turn.)" if icd == 1 else f" (Once every {icd:g} turns.)")
    return text
