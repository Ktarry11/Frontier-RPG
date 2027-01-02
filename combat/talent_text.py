"""What a talent does, said once (24 Dec 2026). Kyle, with a picture of Blood Craze giving its chance four times over: "How can we deal with
this redundancy".

    lines(node, character) -> ["33/67/100% chance when struck: heals 73 a turn for 3 turns (once a turn at most)."]

Every rank's number sits in the sentence, in order, the way a rank list reads: 5/10/15%. A talent that fires says what the skill engine
says about it (combat/proc_text.talent_lines) and its own sentence is left out, because it's the same thing in other words. A talent
that just adds something has the number in its sentence written out for each rank, whether the sentence gave it "per rank" or as
the total: 695 did one and 514 the other, and nobody could tell which they were reading (Kyle, 6 Nov).
"""
import re

NUM = r"(\d+(?:\.\d+)?)"
SLASHED = re.compile(r"\d+(?:\.\d+)?(?:/\d+(?:\.\d+)?)+%?")


def _n(value):
    return f"{round(value, 1):g}"


def ladder(per_rank, ranks, unit="", most=None):
    steps = [min(per_rank * i, most) if most else per_rank * i for i in range(1, ranks + 1)]
    if unit == "%" and 98.5 <= steps[-1] < 100:
        steps[-1] = 100                                     # three 33s are a sure thing, the way the game rolls it
    return "/".join(_n(round(s) if unit == "%" and float(per_rank) > 20 else s) for s in steps) + unit


def magnitudes(node):
    """Each numeric effect's size for one rank, in the units a player reads (0.02 is 2%)."""
    out = set()
    for v in (node.effects or {}).values():
        if isinstance(v, (int, float)) and not isinstance(v, bool) and v:
            v = abs(v)
            out.add(round(v * 100 if v < 1.0 else v, 2))
    return out


def sentence(node):
    """The talent's own sentence with every rank's number in it. -> (text, was anything written out)"""
    text, ranks = node.description or "", node.max_points or 1
    if ranks < 2 or not text:
        return text, False
    done = [0]
    told = re.search(NUM + r"%([^%]*?), per rank \([\d.]+% at \d+ ranks\)", text)      # "17% of ..., per rank (51% at 3 ranks)"
    if told:
        text = text[:told.start()] + ladder(float(told[1]), ranks, "%") + told[2] + text[told.end():]
        return text, True

    def spread(m):
        done[0] += 1
        words = re.sub(r"\bturn\b", "turns", m[3]) if not m[2] else m[3]
        return ladder(float(m[1]), ranks, m[2]) + words
    new = re.sub(NUM + r"(%?)((?:\s+[\w'’]+){0,6}?),?\s+(?:per|a|each) (?:rank|point)\b", spread, text)
    if done[0]:
        return new, True
    sizes = magnitudes(node)

    def total(m):
        n = float(m[1])
        for one in sizes:
            if abs(one * ranks - n) <= max(.11, n * .055 if one * ranks > 15 else 0):
                done[0] += 1
                return ladder(one, ranks, m[2])
        return m[0]

    def single(m):                                          # the sentence gave one rank's number and didn't say so
        for one in sizes:
            if abs(one - float(m[1])) <= .01:
                done[0] += 1
                return ladder(one, ranks, m[2])
        return m[0]
    new = re.sub(NUM + r"(%)", total, text)
    if not done[0]:
        new = re.sub(r"(?<=by )" + NUM + r"()(?=[.,]|\s+(?:turn|Rage|Energy|Mana|Armor|Hit|Stamina))", total, text)
    if not done[0] and not isinstance(getattr(node, "proc", None), dict):
        new = re.sub(NUM + r"(%)", single, text)
    return new, bool(done[0])


def fires(node, character):
    """The line for a talent that sets something off, tidied: its own name isn't said again, and the chance is each rank's."""
    from combat.proc_text import talent_lines
    out = []
    ranks = node.max_points or 1
    for line in talent_lines(node, character):
        def odds(m):
            one = float(m[1])
            if one >= 98.5:
                return ""
            return ladder(one, ranks, "%", 100) + " chance"
        line = re.sub(r"^" + NUM + r"% chance per rank \([^)]*\)", odds, line).strip()
        line = re.sub(r"(?<=[:;] )" + re.escape(node.name) + ": ", "", line)          # not the skill of the same name before the colon
        from combat.talent_words import proc_sentence
        line = proc_sentence(line, node.name)
        out.append(line[:1].upper() + line[1:])
    return out


def lines(node, character):
    from combat.abilities import get_class_abilities
    from combat.talent_words import say
    own, wrote = sentence(node)
    said = fires(node, character)
    # straight from the code (30 Dec 2026), or its own sentence when there are no words for what it does
    plain = say(node.effects, node.max_points or 1, getattr(get_class_abilities(character.char_class), "abilities", {}))
    if plain is not None and (plain or said):
        return ([plain] if plain else []) + said
    if not said or (node.max_points or 1) == 1:
        return [own] if own else []
    if not any(isinstance(v, (int, float)) and not isinstance(v, bool) and v for v in (node.effects or {}).values()):
        return said
    # it adds something and sets something off: keep the half of the sentence that the line below doesn't say again
    keep = []
    for part in re.split(r"(?<=\.)\s+|, and (?=[a-zA-Z])| and (?=gives it )", own.rstrip()):
        if SLASHED.search(part) and not re.search(r"for \d+ turn|% chance", part):
            keep.append(part.rstrip(" ,.") + ".")
    if not keep:
        return said if not own or "% chance" in own else [own] + said
    return [" ".join(k[:1].upper() + k[1:] for k in keep)] + said


def besides(node, character):
    """What a talent that teaches a skill does on top of teaching it (30 Dec 2026: 60-odd of them raise something too, and only the skill's card was shown)."""
    from combat.abilities import get_class_abilities
    from combat.talent_words import say
    rest = {k: v for k, v in (node.effects or {}).items() if k != "unlock_ability"}
    plain = say(rest, node.max_points or 1, getattr(get_class_abilities(character.char_class), "abilities", {}))
    return ([plain] if plain else []) + fires(node, character)


def affects(node, character):
    """Which spells a talent works on, when its own line only names a family of them ("your blood spells"). Kyle, 27 Dec 2026: "when referencing a
    skill, we should say what unless its general". '' when every one of them is already named, or there's nothing to say."""
    from combat.abilities import get_class_abilities
    book = getattr(get_class_abilities(character.char_class), "abilities", {})
    ids = []
    proc = getattr(node, "proc", None)
    keys = list(node.effects or {})
    for key in keys:
        if key.startswith("ability_"):
            hit = [a for a in book if key[8:].startswith(a + "_")]
            if hit:
                ids.append(max(hit, key=len))
    if isinstance(proc, dict):
        ids += [a for a in (proc.get("ability_filter") or []) if a in book]
    sets_off = [a for a in ((proc or {}).get("ability_filter") or []) if a in book] if isinstance(proc, dict) else []
    if sets_off:
        ids = sets_off                                      # its other half names its own
    names = list(dict.fromkeys(book[a].name for a in ids))

    def said(name, text=" ".join(" ".join(lines(node, character)).lower().replace("the ", "").split())):
        short = name.split(": ")[-1].lower().replace("the ", "").rstrip("!")
        return short in text
    if not names or all(said(n) for n in names):
        return ""
    return "Works on " + (names[0] if len(names) == 1 else ", ".join(names[:-1]) + " and " + names[-1]) + "."


def skills_named(node, character):
    """The skills of its own class a talent is about, as the book has them: the ones its line names, and the ones its effects or trigger work on."""
    text = " ".join([*lines(node, character), affects(node, character)])
    named = []
    for a in sorted((a for a in character.ability_book.get_all_abilities() if a.ranks and a.name != "Attack"), key=lambda a: -len(a.name)):
        text, n = re.subn(r"\b" + re.escape(a.name) + r"(?!\w)", "#", text)      # the longest first, so "Greater Heal" isn't a "Heal" as well
        if n:
            named.append(a)
    return named


def not_yet(node, character):
    """"Storm Temper is learned at level 14." for a talent whose skills aren't yours yet, or ''. William, 1 Jan 2027: "At level 15 I get a talent for
    storm temper but at level 17 I still don't have that temper". Nothing once one of the skills it names is yours."""
    if (node.effects or {}).get("unlock_ability"):
        return ""
    named = skills_named(node, character)
    if not named or any(a.is_learned or a.requires_talent for a in named):
        return ""
    first = min(named, key=lambda a: a.ranks[0]["level_req"])
    level = first.ranks[0]["level_req"]
    return f"{first.name} is learned at level {level}." if level > character.level else ""
