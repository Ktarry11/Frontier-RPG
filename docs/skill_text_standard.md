# How skills, talents and passives are written

Kyle, 23 Dec 2026: "You're born with this so nothing to cast? Bro why are you explaining a passive like that lol", "Also values. Like what %
increase?" and "We don't need clever writing like "pass a turn and it's gone" a properly explained skill doesn't need that as it's obvious."

- Say what it does and how much. Stop there.
- No mood, no jokes, no picture of what it looks like. "Deals Frost damage to every enemy in a row." The name and the icon are the flavour.
- Every effect has its number: a percentage, an amount, how many turns, how many stacks. "A little", "a short time" and "harder" aren't numbers.
- Never explain that a passive is a passive, or anything else the screen already says (its cost, its cooldown, that it's instant).
- Never say what a skill or a class doesn't do.
- Numbers that come from the code are read from the code: `{}` in `data/class_passives.json`, `Ability.get_tooltip_lines` for skills,
  `combat/proc_text.talent_lines` for talents that fire. A number typed into a sentence goes out of date.
- Conditions go first when they stop you using it: "Only at low tide (2 or less)."
- Digits, not words: "3 turns", "2 enemies".

Quests, people and items are the other way round: `docs/quest_writing_standard.md`.
