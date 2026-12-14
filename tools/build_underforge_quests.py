#!/usr/bin/env python3
"""The Underforge's unlock chain: seven quests from Aurelion that open the crack in the Sunken Seal. Idempotent.

    PYTHONPATH=. python3 tools/build_underforge_quests.py

Kyle (claude/raid_tier1_design.md): the Celestial raid's chain opens once Aurelion is unlocked, and the raid sits behind
the crack in the Sunken Seal. It starts where Aurelion's own story stops: First Speaker Aldren Sorvaine has opened the
Council Hall to the ground (auq_a_voice_in_the_hall), and the first thing the ground hears is what the council would
rather it didn't. The last quest, uf_the_seal_of_the_first_house, is the raid's unlock_quest in data/raids/raids.json.

THE CHAIN, all level 60:
  1 uf_the_light_under_the_seal  the First Speaker: the seal's light has changed, and he wants Archivist Elyon Sarre in
                                 Lenswatch to have the council's writ to look into it, and you to carry it
  2 uf_hammers_under_the_stone   Elyon: go to the Sunken Seal and listen at the crack. You hear hammers
  3 uf_a_record_cut_out          Elyon: the hammers keep a smith's time Lenswatch has no record of, and one record in the
                                 Hall of Memory has been cut out. A note for Councillor Idrel Marrowell
  4 uf_the_censors_pages         Idrel: the record wasn't burned, it was taken. The Ascendancy's Archivist-Censor, Mallen
                                 Roe, carried the pages off to the Ascendant Spire. Bring them to Ilaren Vey
  5 uf_the_gate_rune             Ilaren: the pages name the First House, struck from every record, and the Kharad who
                                 sealed its forge with the smiths inside. Their gate-rune is the seal's key, and the
                                 Ascendancy took it for its Gravity Foundry. Foundry-Master Cassor Vane has it
  6 uf_ash_for_the_storm         Leandro Arrieta (open once the note's delivered): whoever goes under the seal will be
                                 walking into a storm, and the Earthborn have a trick for that. Storm-charged ash, from
                                 the Forge-Ash Wisps on the Ascendant Bastions
  7 uf_the_seal_of_the_first_house  Ilaren, once 5 and 6 are done: take the gate-rune to the seal and press it to the
                                 crack

Nobody in it knows why the alliance broke or what the Engine was for. The council knows the First House was theirs, and
would rather you didn't say so out loud.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

OUT = ROOT / "data/quests/underforge.json"
DROPS = ROOT / "data/creatures/quest_drops.json"
ICONS = ROOT / "data/items/quest_item_icons.json"

AU, LW, SC = "aurelion", "lenswatch", "the_sunward_crown"
GF, AS, AB = "the_gravity_foundry", "the_ascendant_spire", "the_ascendant_bastions"
SPEAKER, SARRE, IDREL, ILAREN, LEANDRO = ("au_first_speaker", "sc_seal_watcher", "au_councillor_memory",
                                          "au_ilaren", "au_leandro")
XP, GOLD = 5800, 24000
SEAL = (178, 64)

#: quest items that drop: id -> (name, description, icon, dropped by, chance)
ITEMS = {
    "uf_struck_pages": ("The Struck Pages", "Eleven pages cut out of a bound record with a fine blade. The Hall of "
                        "Memory's stamp is on every one of them, and every one has been marked, in red, \"never "
                        "written\".", "qi_page", "Archivist-Censor Mallen Roe", 1.0),
    "uf_kharad_gate_rune": ("Kharad Gate-Rune", "A slab of granite the size of a tile, cut with one rune that's "
                            "deeper than the stone is thick. It's heavy, and it gets heavier the further you carry it "
                            "from the Crown.", "qi_tablet", "Foundry-Master Cassor Vane", 1.0),
    "uf_storm_charged_ash": ("Storm-Charged Ash", "Grey ash that clings to your fingers and crackles when you rub it. "
                             "It smells of a forge after rain.", "vt_ash", "Forge-Ash Wisp", 0.6),
}
#: quest items handed over when a quest's taken: id -> (name, description, icon)
GIVEN = {
    "uf_council_writ": ("The Council's Writ", "A writ under the First Speaker's seal, giving the bearer leave to look "
                        "into the Sunken Seal on the council's behalf. It's been signed by every councillor, and one "
                        "of the signatures is very small.", "qi_ward_seal"),
    "uf_sarres_note": ("Archivist Sarre's Note", "Two pages in Elyon Sarre's tidy hand, with a list of every record "
                       "he checked, and a gap in it where one should be.", "qi_papers"),
}


def kill(target, n, zone):
    return dict(type="kill", target=target, count=n, zone=zone)


def fetch(item, n):
    return dict(type="fetch", target=item, count=n)


def boss(target, zone):
    return dict(type="kill_boss", target=target, count=1, zone=zone)


def explore(zone, x, y, radius, label):
    return dict(type="explore", target=zone, target_x=x, target_y=y, radius=radius, label=label)


def deliver(item, label):
    return dict(type="deliver", target=item, count=1, label=label)


def given(iid):
    name, desc, _icon = GIVEN[iid]
    return {"on_accept": [{"item_id": iid, "name": name, "description": desc, "count": 1}]}


def Q(qid, title, giver, zone, desc, objs, accept, done, nxt=None, gold=GOLD, **extra):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=60, level_max=60,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             reward_exp=XP, reward_gold=gold)
    q.update(extra)
    return q


def quests():
    A = []
    A.append(Q(
        "uf_the_light_under_the_seal", "The Light Under the Seal", SPEAKER, AU,
        "First Speaker Aldren Sorvaine has had a report from the Crown. The light under the cracked Sunken Seal has "
        "changed colour, from gold to a hard storm blue. The council has written a writ for Archivist Elyon Sarre in "
        "Lenswatch to look into it, and the Speaker would like it carried by someone the council can't be accused of "
        "choosing.",
        [deliver("uf_council_writ", "The Council's Writ handed to Archivist Elyon Sarre in Lenswatch")],
        "Take this to Elyon Sarre, in Lenswatch. He watched the seal crack, and he hasn't stopped watching it since.\n\n"
        "I'll tell you why it's you carrying it. Half the council wants the seal looked into and the other half wants "
        "it bricked over, and both halves would read anything I sent as a move against them. Nobody can say that "
        "about you. You don't belong to any of us. Some days I think that's the most useful thing about you.",
        "From the council? With every name on it? Well. They must be frightened.\n\nThey should be. The light under "
        "the seal was gold when it cracked. It's been blue for nine days now, and it's brighter at night than in the "
        "day. I've been writing it all down, and nobody's asked to read it until now.",
        nxt="uf_hammers_under_the_stone", gold=GOLD // 2, turn_in_npc_id=SARRE, grant_items=given("uf_council_writ"),
        requires_quests=["auq_a_voice_in_the_hall"]))
    A.append(Q(
        "uf_hammers_under_the_stone", "Hammers Under the Stone", SARRE, LW,
        "Elyon Sarre won't go near the Sunken Seal any more. The last time he knelt at the crack, he heard something "
        "under it, and he'd like someone else to listen before he writes down what he thinks it was.",
        [explore(SC, SEAL[0], SEAL[1], 3, "Listen at the crack in the Sunken Seal")],
        "The Sunken Seal, on the Crown, in its moat of open sky. Kneel by the crack and put your ear to the stone. "
        "Don't look into the light. Just listen, and come back and tell me what you heard.\n\nI won't tell you what "
        "I heard. If you hear the same thing without me telling you, I'll know I didn't imagine it.",
        "Hammers. You heard hammers.\n\nSo did I. Four strokes and a rest, four and a rest, like a smith keeping "
        "time. Nobody's swung a hammer under that seal since before Aurelion was built, and something down there is "
        "still keeping time.",
        nxt="uf_a_record_cut_out", requires_quests=["uf_the_light_under_the_seal"]))
    A.append(Q(
        "uf_a_record_cut_out", "A Record Cut Out", SARRE, LW,
        "Elyon Sarre has checked the rhythm of the hammers against every smithing record Lenswatch keeps, and found "
        "nothing. He's also found that the Hall of Memory in Aurelion has a record missing from the oldest shelf, and "
        "the index says it was never there. He'd like Councillor Idrel Marrowell to see his note.",
        [deliver("uf_sarres_note", "Archivist Sarre's Note handed to Councillor Idrel Marrowell in Aurelion")],
        "Councillor Marrowell keeps the Hall of Memory, in the Council Ring in Aurelion. Give her this.\n\nEvery "
        "record we have is numbered, and the numbers run without a gap. Except one. On the oldest shelf, between the "
        "founding of the second house and the founding of the third, the numbers skip. The index says there was no "
        "first house. Houses don't start counting at two.",
        "Elyon's always been thorough. I'd hoped he'd be thorough about something else.\n\nHe's right. There was a "
        "first house. Every keeper of this hall is told so on the day they take the keys, and told never to say it. "
        "I've kept that promise for thirty years. I'm going to break it now, because whatever's under that seal "
        "doesn't care what we promised.",
        nxt="uf_the_censors_pages", grant_items=given("uf_sarres_note"), turn_in_npc_id=IDREL,
        requires_quests=["uf_hammers_under_the_stone"]))
    A.append(Q(
        "uf_the_censors_pages", "The Censor's Pages", IDREL, AU,
        "The First House's record wasn't burned. Councillor Idrel Marrowell knows that much, because the keepers' "
        "own ledger says it was taken: lent out under a council seal to the Ascendancy's archivists, and never "
        "brought back. The Ascendancy's Archivist-Censor, Mallen Roe, keeps everything he's told to burn in the "
        "Ascendant Spire, and burns it slowly.",
        [boss("Archivist-Censor Mallen Roe", AS), fetch("uf_struck_pages", 1)],
        "The Ascendant Spire, at the heart of the Citadel of Ascent. Mallen Roe keeps the Inquisitorium's archive, and "
        "the pages will be wherever he keeps the things he hasn't got round to burning yet.\n\nDon't bring them to "
        "me. Take them to Ilaren Vey. He's a scholar of the split house, and the split house never forgot the way the "
        "rest of us were taught to. He'll read them, and he'll tell you the truth about what's in them, which is "
        "more than I trust myself to do.",
        "You've brought me the struck pages. Idrel sent you, didn't she? She's the only one on the council brave "
        "enough to.\n\nGive me a moment with them.\n\nThere was a First House. It was the greatest of us, and the "
        "oldest, and it built things nobody else could. Then it built one thing too many, and the other houses "
        "struck its name from every record, and pretended they'd always been the first.",
        nxt="uf_the_gate_rune", turn_in_npc_id=ILAREN, requires_quests=["uf_a_record_cut_out"]))
    A.append(Q(
        "uf_the_gate_rune", "The Gate-Rune", ILAREN, AU,
        "The struck pages tell Ilaren Vey how the First House ended. It built a forge under the Crown and a weapon in "
        "it, out of living storm, and the Kharad who lived above sealed the forge shut with the smiths still inside. "
        "The seal opens to one thing, the Kharad gate-rune, and the pages say the Ascendancy carried it off when it "
        "first surveyed the Crown. Foundry-Master Cassor Vane has it in the Gravity Foundry.",
        [boss("Foundry-Master Cassor Vane", GF), fetch("uf_kharad_gate_rune", 1)],
        "The Gravity Foundry, at the south gate of the Citadel of Ascent. Cassor Vane builds the Ascendancy's gravity "
        "engines, and the pages say he learned to from a First House plan carved on the back of that rune. He won't "
        "have thrown it away. Engineers never throw anything away.\n\nI'll tell you the part of the pages that "
        "frightens me. The Kharad didn't seal the forge to keep the smiths in. They sealed it to keep the weapon in, "
        "and the smiths wouldn't leave it.",
        "That's the rune. I can feel it from here, like standing too close to a fire.\n\nThe Kharad cut it into the "
        "seal's gate when they shut it, and cut it out again when the work was done, so nobody could follow them. "
        "The Ascendancy found it, and used it to learn how to make stone heavy. Of course they did.",
        requires_quests=["uf_the_censors_pages"]))
    A.append(Q(
        "uf_ash_for_the_storm", "Ash for the Storm", LEANDRO, AU,
        "Leandro Arrieta has heard what's under the seal. If there's a storm down there, whoever goes in will be "
        "walking through it, and the Earthborn at Lenswatch learned a trick their first winter on the Crown: ash from "
        "the Forge-Ash Wisps holds a charge, and rubbed into cloth and leather it draws lightning off you instead of "
        "into you.",
        [fetch("uf_storm_charged_ash", 8)],
        "The Forge-Ash Wisps on the Ascendant Bastions, round the Bastion of Ascent and its causeway. When they go "
        "out they leave a little pile of ash behind, and the good ash crackles. Bring me eight handfuls.\n\nWe didn't "
        "know any of this when we came up here. We were struck by lightning a lot, the first winter. Somebody noticed "
        "the ones who'd been cleaning out the Ascendancy's forges got hit less, and after that we all volunteered for "
        "the forges.",
        "That's good ash. Feel it pull at your fingers.\n\nI'll have it rubbed into a coat for everyone who's going "
        "down, by morning. It won't stop a storm. It'll make the storm think twice about which of you it wants, and "
        "down there, I'd guess that's worth a great deal.",
        requires_quests=["uf_a_record_cut_out"]))
    A.append(Q(
        "uf_the_seal_of_the_first_house", "The Seal of the First House", ILAREN, AU,
        "With the gate-rune in your pack and Leandro's coats ready, Ilaren Vey can send you under the seal. The rune "
        "goes back where the Kharad cut it from, in the crack in the Sunken Seal, and the seal should remember it.",
        [explore(SC, SEAL[0], SEAL[1], 2, "Press the gate-rune to the crack in the Sunken Seal")],
        "Take the rune to the Sunken Seal and press it into the crack, where the light's brightest. The seal should "
        "know it. Then come back and tell me it opened, and I'll tell the council, and watch their faces.\n\nI'll "
        "be honest with you. The pages don't say what the weapon was for, or who it was meant to be used on. They "
        "only say it was never finished, and that it was hungry. I'd like to know which part of that worries me "
        "more.",
        "It opened. The council will have heard it in the Hall, I should think.\n\nThe way down is yours now, and "
        "whoever you take with you. The Kharad sealed that forge with their own wardens standing guard over it, and "
        "the pages say they never came back up either. Be careful what you wake down there. Some of it's been "
        "waiting longer than my people have had names.",
        gold=GOLD * 3 // 2, requires_quests=["uf_the_gate_rune", "uf_ash_for_the_storm"]))
    return A


def build():
    doc = {"quests": quests(), "items": [{"item_id": iid, "name": v[0]} for iid, v in GIVEN.items()]}
    OUT.write_text(json.dumps(doc, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    drops = json.loads(DROPS.read_text(encoding="utf-8"))
    for iid, (name, desc, _icon, creature, chance) in ITEMS.items():
        rows = [r for r in drops["drops"].get(creature, []) if r.get("item_id") != iid]
        rows.append({"item_id": iid, "name": name, "category": "quest", "description": desc, "chance": chance})
        drops["drops"][creature] = rows
    DROPS.write_text(json.dumps(drops, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    icons = json.loads(ICONS.read_text(encoding="utf-8"))
    icons["icons"].update({iid: v[2] for iid, v in ITEMS.items()})
    icons["icons"].update({iid: v[2] for iid, v in GIVEN.items()})
    icons["icons"] = dict(sorted(icons["icons"].items()))
    ICONS.write_text(json.dumps(icons, indent=1, ensure_ascii=False), encoding="utf-8")     # its own layout
    print(f"Underforge chain: {len(quests())} quests written")


if __name__ == "__main__":
    build()
