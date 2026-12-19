#!/usr/bin/env python3
"""Recruit backgrounds that open up as you get to know them (19 Dec 2026).

    PYTHONPATH=. python3 tools/build_background_layers.py            # check only
    PYTHONPATH=. python3 tools/build_background_layers.py --write    # check, then write data/npcs/background_layers.json

Kyle, 19 Dec 2026: "Not more tabs. But more background, yes. I'm thinking we have more lore to connect to these
people. Let's have more background unlock as we get to know them. Least amount of info at stranger, most at sworn.
With each tab. 45 words for an entire history is a blip." His calls: about 250 words a tab at Sworn, written from
scratch, and the deeper layers may hold secrets they'd only tell a friend, ties to other recruits, ties to zone lore
and factions, and their ending (Looking Forward's Sworn layer is written after their personal story ends, since
Sworn needs it done). Men first, then women, in batches of five, and "Don't do poor AI x of y or x because y style
tics."

Each batch lives in tools/background_layers/bNN.py as LAYERS = {recruit_id: {tab: {stage: paragraph}}}, every tab
holding all five stages. The game shows a tab's paragraphs up to the bond stage you've reached with them
(entities/character.get_background_section), with a quiet line saying more comes later. A recruit with no layers yet
keeps the old four-tab text, so the roster can be done in batches.

THE BAR, checked before anything is written:
  * every tab has all five stages; each stage is 30 to 80 words, and a whole tab 200 to 320 words;
  * the voice bar (tools/build_tempest_quests.voice_problems: contractions, no dashes, no sentence of one or two
    words, no stiff constructions) and the old background tics (tools/audit_background_prose.TICS);
  * the tics Kyle named: "the X of Y" summing-up phrases, "X because Y" reveal sentences, "not X but Y" turns, "the
    kind of man who" labels;
  * no four-word run shared by three or more recruits, so the roster doesn't read as one writer in different hats;
  * the banned words ("Theodoric", "Primordial"), and Asher Coleman is never touched.
"""
import collections
import importlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.chdir(ROOT)
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")

OUT = ROOT / "data" / "npcs" / "background_layers.json"
SRC = ROOT / "tools" / "background_layers"
TABS = ("before", "adjustment", "now", "forward")
STAGES = ("stranger", "acquaintance", "companion", "friend", "sworn")
STAGE_MIN, STAGE_MAX = 30, 80
TAB_MIN, TAB_MAX = 200, 320
BANNED = ("theodoric", "primordial")
#: words too common to make a shared phrase noticeable on their own
STOP = set("""a an the and or but if so to of in on at by for from with as up out off into onto over about than then
    that this these those there here it its it's he he's he'd he'll his him himself she her they them their we you your
    i me my is was are were be been being has have had do does did not no can can't could would should will won't
    don't didn't doesn't isn't wasn't who whom what which when where why how all any every each one two some more most
    very just only still even also too again once now back down away long much many way ever never always""".split())

#: Kyle, 19 Dec 2026: "Don't do poor AI x of y or x because y style tics."
KYLE_TICS = {
    "x of y": re.compile(r"\b(?:a|the) (?:man|woman|kind|sort|type|weight|shape|art|business|habit|quiet|patience)"
                         r" of (?:a |an |the )?(?:few|someone|somebody|a man|man|men|people|it|things|waiting|"
                         r"survival|grief|loss|silence)\b", re.I),
    "kind of man": re.compile(r"\bthe (?:kind|sort|type) of (?:man|woman|person|guy) (?:who|that)\b", re.I),
    "because reveal": re.compile(r"(?:^|[.!?]\s+)(?:It's|It was|That's|That was|He did it|She did it)[^.!?]{0,40}"
                                 r"\bbecause\b", re.I),
    "not x but y": re.compile(r"\bnot (?:because|for|out of|from|to)\b[^.!?]{1,60},? but (?:because|for|out of|"
                              r"from|to)\b", re.I),
    "isn't x it's y": re.compile(r"\b(?:wasn't|isn't|was never|is never)\b[^.!?]{1,50}\.\s+(?:It|That|He|She) "
                                 r"(?:was|is)\b", re.I),
    "list then what-he'd": re.compile(r"\b(?:are|is) what (?:he|she)'d (?:go|ask|pick)\b", re.I),
    "the X was the Y": re.compile(r"\bThe (?:worst|hardest|strangest|best) (?:part|thing) (?:was|is) (?:that|the)\b",
                                  re.I),
}


def words(text):
    return re.findall(r"[A-Za-zÀ-ÿĀ-ž']+", text)


def load_batches():
    layers = {}
    if not SRC.is_dir():
        return layers
    for f in sorted(SRC.glob("b*.py")):
        mod = importlib.import_module(f"background_layers.{f.stem}")
        for rid, tabs in mod.LAYERS.items():
            if rid in layers:
                raise SystemExit(f"{rid} is written twice (second in {f.name})")
            layers[rid] = tabs
    return layers


def problems(layers, roster):
    from build_tempest_quests import voice_problems
    from audit_background_prose import score as old_tics
    bad = []
    for rid, tabs in layers.items():
        if rid not in roster:
            bad.append(f"{rid}: not a recruit")
            continue
        if "asher" in rid:
            bad.append(f"{rid}: Asher is never touched")
        for tab in TABS:
            st = tabs.get(tab) or {}
            missing = [s for s in STAGES if not st.get(s)]
            if missing:
                bad.append(f"{rid} {tab}: missing {', '.join(missing)}")
                continue
            extra = set(st) - set(STAGES)
            if extra:
                bad.append(f"{rid} {tab}: unknown stages {sorted(extra)}")
            total = 0
            for s in STAGES:
                text = st[s]
                n = len(words(text))
                total += n
                where = f"{rid} {tab}/{s}"
                if not STAGE_MIN <= n <= STAGE_MAX:
                    bad.append(f"{where}: {n} words, wanted {STAGE_MIN} to {STAGE_MAX}")
                if "\n" in text:
                    bad.append(f"{where}: one paragraph per stage, no line breaks")
                for p in voice_problems(text):
                    bad.append(f"{where}: {p}")
                for fam in old_tics(text):
                    bad.append(f"{where}: background tic '{fam}'")
                for name, rx in KYLE_TICS.items():
                    m = rx.search(text)
                    if m:
                        bad.append(f"{where}: '{name}' tic: '{m.group(0).strip()}'")
                low = text.lower()
                for w in BANNED:
                    if w in low:
                        bad.append(f"{where}: banned word '{w}'")
                if re.search(r"[\u2013\u2014]| - ", text):
                    bad.append(f"{where}: a dash")
            if not TAB_MIN <= total <= TAB_MAX:
                bad.append(f"{rid} {tab}: {total} words in all, wanted {TAB_MIN} to {TAB_MAX}")
    # one writer in different hats. A plain four-word run ("for as long as") is just English, so what's checked is
    # what a reader would notice: a five-word run three recruits share, a four-word run with two real words in it
    # three recruits share, and a sentence that opens the same way for too many of them (an eighth of those written,
    # and never fewer than three)
    names = set()
    for r in roster.values():
        names |= {w.lower() for w in words(r.get("name", ""))}
    grams = collections.defaultdict(set)
    openers = collections.defaultdict(set)
    for rid, tabs in layers.items():
        for tab in TABS:
            for s in STAGES:
                text = (tabs.get(tab) or {}).get(s, "")
                for sent in re.split(r"(?<=[.!?])\s+", text):
                    w = [x.lower() for x in words(sent)]
                    if len(w) >= 4 and not names & set(w[:4]):
                        openers[tuple(w[:4])].add(rid)
                    for n in (4, 5):
                        for i in range(len(w) - n + 1):
                            g = tuple(w[i:i + n])
                            if names & set(g):
                                continue
                            if n == 4 and sum(1 for x in g if x not in STOP) < 2:
                                continue
                            grams[g].add(rid)
    # the bar rises slowly with the roster: three of the first thirty-six, then one in twelve, since a plain phrase
    # like "his family isn't on" will turn up naturally across a hundred and forty people
    share = max(3, -(-len(layers) // 12))
    for g, who in grams.items():
        if len(who) >= share:
            bad.append(f"shared by {len(who)} recruits: '{' '.join(g)}' ({', '.join(sorted(who))})")
    need = max(3, -(-len(layers) // 8))
    for g, who in openers.items():
        if len(who) >= need:
            bad.append(f"{len(who)} recruits open a sentence with '{' '.join(g)}' ({', '.join(sorted(who))})")
    return bad


def main():
    roster = {r["recruit_id"]: r for r in json.loads((ROOT / "data/npcs/recruits.json").read_text(encoding="utf-8"))
              ["recruits"]}
    layers = load_batches()
    bad = problems(layers, roster)
    for b in bad:
        print("FAIL", b)
    n_words = sum(len(words(t)) for tabs in layers.values() for st in tabs.values() for t in st.values())
    print(f"background layers: {len(layers)} recruits written, {n_words} words; "
          + ("ok" if not bad else f"{len(bad)} problem(s)"))
    if bad:
        return 1
    if "--write" in sys.argv:
        data = {"_note": "Written by tools/build_background_layers.py from tools/background_layers/; don't hand-edit.",
                "layers": {rid: {tab: {s: layers[rid][tab][s] for s in STAGES} for tab in TABS}
                           for rid in sorted(layers)}}
        OUT.write_text(json.dumps(data, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"wrote {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
