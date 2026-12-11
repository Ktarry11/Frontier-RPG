#!/usr/bin/env python3
"""The sea's faction dailies (Kyle, 10 Dec 2026: "Faction givers, pay rep"): twelve jobs for each faction, four of
them asked for on any one day (world/faction_dailies.py), each paying 150 standing and a little gold.

    PYTHONPATH=. python3 tools/build_sea_dailies.py

The Deepcallers' work comes from Tide-Captain Mosese Tupou on Pearlwatch's diving platform: the war with the Brine
Court, the lurkers in the wrecks, and gathering runs for the bells. The Oaren's comes from the Warden of the Day's
Watch on Tidelight's Wardens' Ring: tending the gardens, the watch on the trench, and what the city needs gathered.
Writes data/quests/sea_dailies.json. tools/build_sea_factions.py pays the standing (quest_rep capstones).
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

from world.zone_keys import zone_key  # noqa: E402

OUT = ROOT / "data/quests/sea_dailies.json"
REP = 150
GOLD = 15000
DC_GIVER, OA_GIVER = "pw_tide_captain", "td_day_warden"


def K(*pairs):
    """kill objectives: (target, count, map, label)"""
    return [{"type": "kill", "target": t, "count": n, "zone": zone_key(m), "label": lab} for t, n, m, lab in pairs]


def G(mat, n, label):
    return [{"type": "fetch", "target": f"mat:{mat}", "count": n, "label": label}]


#: (quest id, faction, kind, title, map, objectives, description, accept, turn in)
DAILIES = [
    # ------------------------------------------------------------------------------------------- the Deepcallers
    ("sd_dc_scouts_on_the_reef", "deepcallers", "naga", "Scouts on the Reef", "The Outer Reef",
     K(("Brine Court Scout", 8, "The Outer Reef", "Brine Court Scouts on the Outer Reef"),
       ("Brine Court Sea-Witch", 4, "The Outer Reef", "Brine Court Sea-Witches on the Outer Reef")),
     "The Brine Court's sent scouts up onto the Outer Reef again, and they're counting our divers. I've watched them "
     "from the spurs with Kojo, and they don't fight, they just watch and write. The sea-witches go with them to "
     "keep the currents quiet so we don't hear them coming. I'd rather the queen got no letters from the reef "
     "tonight. Thin them out for me, and the divers can work the drop-off without looking over their shoulders.",
     "Take the spurs from the west, where the light's behind you. They look up when they're nervous, so swim low.",
     "Nobody counted our divers today, and Ika dived the drop-off twice before lunch. The Deepcallers owe you a "
     "meal and a little silver, and I've written your name in the tally."),
    ("sd_dc_the_holdfast_line", "deepcallers", "naga", "The Holdfast Line", "The Holdfasts",
     K(("Brine Court Myrmidon", 6, "The Holdfasts", "Brine Court Myrmidons in the Holdfasts"),
       ("Brine Court Siren", 4, "The Holdfasts", "Brine Court Sirens in the Holdfasts")),
     "The myrmidons have pushed their line up the Root-Stair, and the Air-Bell's tethers run right past it. Fizzik "
     "had to cut one loose last night, and he says the bell rang for an hour afterwards. The sirens sing behind the "
     "line, and anyone who listens too long swims toward it. I need that line pushed back down where it was. Kill "
     "the myrmidons, and keep your ears full of something else while you deal with the sirens.",
     "Hum something while you work, anything at all. Pete swears by sea shanties, but he can't carry a tune.",
     "The tethers are safe again, and the bell's stopped ringing on its own. That's a day's wage, and the "
     "Deepcallers won't forget who earned it."),
    ("sd_dc_tidehunters", "deepcallers", "naga", "Hunting the Hunters", "The Holdfasts",
     K(("Brine Court Tidehunter", 8, "The Holdfasts", "Brine Court Tidehunters in the Holdfasts")),
     "The tidehunters have taken to riding the currents up from the floor and picking off anyone alone in the "
     "kelp. Rangi lost a net-boy's catch to them yesterday, and very nearly the net-boy too. They're fast in open "
     "water and slow on the floor, so fight them where the silt is. I've no patience left for hunters who hunt "
     "children. Bring me eight of them, and the kelp's a safer place for a while.",
     "Draw them down into the silt fields, where they can't turn. Don't chase them up into the open.",
     "Eight fewer hunters in the kelp, and the net-boy's back at work with a new knife. That's what this work is "
     "for, and here's what it pays."),
    ("sd_dc_the_royal_guard", "deepcallers", "naga", "The Queen's Own", "The Brine Marches",
     K(("Brine Court Royal Guard", 6, "The Brine Marches", "Royal Guard in the Brine Marches"),
       ("Throne Sentinel", 2, "The Brine Marches", "Throne Sentinels on the Crowned Way")),
     "The queen keeps her royal guard in the Barracks of the Crowned Eel, and lately she's been sending them out. "
     "Malia saw a column of them on the Crowned Way, marching toward the wall like they meant to stay. The sentinels "
     "along the way are older than the Court, and they don't sleep. It's dangerous work, so take friends if you've "
     "got them. Break up the column before it reaches the wall, and Sythara will have to think again.",
     "The sentinels hit hard and slowly, so step back when they wind up. The guard won't give you that chance.",
     "No column on the Crowned Way this evening, only bits of armour drifting in the trenches. Sythara will be "
     "furious, and I'm delighted. Here's your pay, and the tally's got your name in it twice."),
    ("sd_dc_eelmasters", "deepcallers", "naga", "Eels and Their Masters", "The Brine Marches",
     K(("Brine Court Eelmaster", 5, "The Brine Marches", "Brine Court Eelmasters in the Marches"),
       ("Crowned Eel", 5, "The Brine Marches", "Crowned Eels in the Marches")),
     "Every crowned eel in the Marches answers to an eelmaster, and every eelmaster answers to the queen. Totes "
     "says they've been loosing the eels on the Wall-Bell's chains at night, and the eels bite through iron if "
     "they're given long enough. I'd sooner lose an eelmaster than a chain. Kill the masters first if you can, and "
     "the eels get stupid without them. Five of each will keep the chains whole until tomorrow.",
     "The masters carry hooked rods, and the eels follow the rods. Break those and the eels won't know what to do.",
     "The chains held all night, and Totes has stopped muttering at the winch. That's a good day for the Wall-Bell, "
     "and here's your share of it."),
    ("sd_dc_lurkers_in_the_wrecks", "deepcallers", "naga", "What Lives in the Wrecks", "The Outer Reef",
     K(("Wreck Lurker", 6, "The Outer Reef", "Wreck Lurkers in the Brass Graveyard"),
       ("Barnacled Lurker", 4, "The Outer Reef", "Barnacled Lurkers on the Outer Reef")),
     "The lurkers keep crawling back into the Brass Graveyard, and Grindla's salvagers won't go into the holds "
     "while they're there. I don't blame them, because you can hear the whispering through the hulls even from "
     "the boat. Nobody knows what the lurkers are listening to, and I'd rather not find out by accident. Clear the "
     "wrecks for the salvagers today. If you hear anything in the holds, don't answer it.",
     "Work quickly in the holds, and don't stay in any one wreck too long. That's Grindla's rule, and it's a good one.",
     "The salvagers got two loads of brass out before the tide turned, and nobody heard a thing. That's worth paying "
     "for, so here's your wage."),
    ("sd_dc_brinesilver", "deepcallers", "gather", "Silver for the Bells", "The Pearl Lagoon",
     G("ore_brinesilver", 12, "Brinesilver Ore (Mining)"),
     "Every bell we've hung under the sea is held together with brinesilver, and every one of them needs mending. "
     "Fizzik's crew goes through more of it than the goblins can haul up. It's in the lagoon rock and the reef, "
     "green with tarnish, and it's heavy enough to sink a lazy diver. I'll pay for twelve pieces, and the bells will "
     "thank you in their own way. Bring it to me here, and I'll see it goes where it's needed.",
     "Look for the green streaks in the rock. If it's shining, somebody's already been at it.",
     "Twelve pieces of good brinesilver, and Fizzik will be glad of every one. That's your pay, and thank you."),
    ("sd_dc_sharkskin", "deepcallers", "gather", "Hides for the Harness-Makers", "The Reef Wall",
     G("leather_reefshark_hide", 10, "Reefshark Hide (Skinning)"),
     "The harness-makers on Pearlwatch can't cut new straps for the divers without reef shark hide. Kojo's been "
     "bringing in what he can, but he won't hunt more than he needs, and I respect him for it. The sharks on the "
     "Reef Wall are thick this season, though, and they've started following our divers. Ten hides will keep the "
     "harness-makers busy for a week. Skin them clean, because a torn hide's no good to anyone.",
     "Skin them where they fall, before the crabs get to them. The crabs are faster than you'd think.",
     "Ten good hides, cut clean, and the harness-makers are already arguing over them. Here's your pay."),
    ("sd_dc_pearls_for_the_tally", "deepcallers", "gather", "Pearls for the Tally", "The Pearl Lagoon",
     G("gem_lagoon_pearl", 5, "Lagoon Pearls (Mining, from the giant clams)"),
     "Danilo keeps the tally of every pearl that comes up out of the lagoon, and lately the tally's been short. The "
     "divers are spending their days fighting instead of diving, and the clam beds are going untended. I'd like "
     "five good lagoon pearls in the tally box by tonight. Open the giant clams gently, because a cracked shell "
     "doesn't grow back. Danilo will read every one of them, so bring him good ones.",
     "Danilo can tell a hurried pearl from a patient one, so take your time with the clams.",
     "Five lagoon pearls, and Danilo says every one of them was opened kindly. The tally's square again, and "
     "here's your pay."),
    ("sd_dc_ironkelp", "deepcallers", "gather", "Stalks for the Scaffolds", "The Sunlit Canopy",
     G("wood_ironkelp_stalk", 12, "Ironkelp Stalks (Woodcutting)"),
     "Bellmoor's growing faster than anyone planned, and every new platform needs ironkelp for its frame. The stalks "
     "grow as stiff as timber up on the Sunlit Canopy, and they never rot in the water. The Oaren show us which ones "
     "to cut, and they get upset if we cut the wrong ones. I'll pay for twelve good stalks. Cut them low, and the "
     "kelp grows back by the next moon.",
     "Cut close to the holdfast and leave the young fronds. The Weaver will notice if you don't.",
     "Twelve stalks, cut the way the Oaren like, and the scaffolds will go up by the end of the week. That's your "
     "pay, and well earned."),
    ("sd_dc_coral_trout", "deepcallers", "gather", "Supper for the Bells", "The Pearl Lagoon",
     G("fish_coral_trout", 10, "Coral Trout (Fishing)"),
     "There are a lot of mouths to feed in the bells, and Marta's kitchen in Bellmoor runs on coral trout. The "
     "divers have been too busy to fish, and the stores are running low. The trout bite off the reef edge at any "
     "hour, and they're red enough to see from the surface. I'll take ten of them, fresh, and Marta will do the "
     "rest. Nobody fights well on an empty stomach, and that holds just as true down there.",
     "Fish off the reef edge where the water goes blue. The trout like the drop as much as the divers do.",
     "Ten coral trout, and Marta's already got the pot on. The bells eat well tonight, and here's your pay."),
    ("sd_dc_sea_silk", "deepcallers", "gather", "Silk Off the Naga", "The Holdfasts",
     G("cloth_sea_silk", 12, "Sea Silk (from the Brine Court and the deep's other humanoids)"),
     "The Brine Court's naga weave sea silk, and they carry it on them, bolts of it wound round their armour. The "
     "divers have learned to swim in it, because it dries the moment you surface and it never tangles. I'm not "
     "proud of where it comes from, but it's the best cloth under the sea. Bring me twelve lengths of it from the "
     "Court's soldiers. The tailors on Pearlwatch will turn it into something the queen would hate to see us wear.",
     "The naga in the Holdfasts and the Marches carry the most of it. Their scouts barely carry any.",
     "Twelve lengths of sea silk, and the tailors are delighted. I'll make sure the queen hears who's wearing it. "
     "Here's your pay."),
    # --------------------------------------------------------------------------------------------------- the Oaren
    ("sd_oa_thorns_in_the_garden", "oaren", "tending", "Thorns in the Garden", "The Coral Gardens",
     K(("Crown-of-Thorns Devourer", 10, "The Coral Gardens", "Crown-of-Thorns Devourers in the Coral Gardens")),
     "The devourers crawl over the tended beds at night and eat the coral down to white bone. We've tended those "
     "beds for longer than your people have had cities, and it takes a whole season to grow back one branch. I've "
     "been told the Pearl Light's beds lost three rows last night. We don't like to kill, but we like losing the "
     "gardens less. Ten of them will give the beds a few quiet nights to grow.",
     "Turn them over before you strike, because their spines are full of poison. The underside is soft.",
     "The Pearl Light's beds were whole this morning, and the elder's light was very bright at the council. You've "
     "given us something, so we'll give you something back, slowly and gladly."),
    ("sd_oa_pale_growth", "oaren", "tending", "The Pale Growth", "The Coral Gardens",
     K(("Pallid Polyp", 8, "The Coral Gardens", "Pallid Polyps in the Coral Gardens")),
     "The pallid polyps grow where the light never reaches, and now they're growing into the gardens. They glow in "
     "a pattern that isn't ours, and when I look at them for too long my own light starts to copy it. The Light-Mage "
     "says that's the most frightening thing she's ever seen. We have to cut them out before they spread any "
     "further. They're thickest on the Lightless Shelf, south-east of the gardens. Eight of them will slow it, and that's all any of us can do today.",
     "Don't look at their glow while you work. If you find yourself counting, stop and look away.",
     "Eight of the pale ones cut out, and the gardens' light is our own again for now. Thank you for not looking."),
    ("sd_oa_lamp_thieves", "oaren", "tending", "The Lamp Thieves", "The Coral Gardens",
     K(("Garden Octopus", 6, "The Coral Gardens", "Garden Octopuses in the Coral Gardens"),
       ("Bumphead Brute", 4, "The Coral Gardens", "Bumphead Brutes in the Coral Gardens")),
     "The garden octopuses have learned to steal the lamp-pearls out of our light-posts, and they're very clever "
     "about it. They wait for a warden to swim past, and then they're gone with a pearl in each arm. The bumpheads "
     "aren't clever at all, but they smash the beds with their heads looking for food. Between them, the Grove's "
     "had a very hard month. Six of the thieves and four of the brutes will give it some peace.",
     "The octopuses hide in the rubble where the light's poor. Bring your own light, and they'll come to it.",
     "The light-posts are full again, and the beds are standing. The wardens have asked me to tell you they're "
     "grateful, and that they're sorry they didn't catch the octopuses themselves."),
    ("sd_oa_the_cutters_again", "oaren", "tending", "The Cutters Again", "The Coral Gardens",
     K(("Brine Court Coral-Cutter", 8, "The Coral Gardens", "Brine Court Coral-Cutters in the Coral Gardens")),
     "The Brine Court's coral-cutters came back to the gardens last night, with saws and baskets. They cut our "
     "coral and take it down to the Marches to build with, and they don't care what grows back. The wardens drove "
     "them off at dawn, but they'll be back by dark. I've learned that the Court only listens to losses. Eight of "
     "the cutters will make their captains think about it.",
     "They work in pairs, one cutting and one watching. Take the watcher first, and the cutter will run.",
     "Eight cutters fewer, and the Court's baskets went home empty. The gardens are very quiet this evening, "
     "which is how we like them."),
    ("sd_oa_whispers_on_the_ledges", "oaren", "watch", "Whispers on the Ledges", "The Lantern Trench",
     K(("Whisper Wisp", 8, "The Lantern Trench", "Whisper Wisps in the Lantern Trench"),
       ("Whisperspawn", 4, "The Lantern Trench", "Whisperspawn in the Lantern Trench")),
     "Lastglow's wardens hold the trench, but they're tired, and the whispering's louder every night. The wisps "
     "drift up the ledges and the whisperspawn follow them, and they're getting closer to the vigil. Our people "
     "remember things about the trench that we don't say out loud. I'd like you to help the vigil keep its edge "
     "today. Eight wisps and four of the spawn will push the whispering back down for a while.",
     "Keep your light low in the trench. The wisps come toward bright things, and so does whatever they serve.",
     "The vigil says the whispering dropped by nightfall, and the ward held without a single flicker. That's a "
     "great gift, and the Oaren remember gifts."),
    ("sd_oa_the_drowned", "oaren", "watch", "The Drowned Ones", "The Lantern Trench",
     K(("Drowned Thrall", 8, "The Lantern Trench", "Drowned Thralls in the Lantern Trench")),
     "Some of the drowned in the trench were Deepcallers once, and some of them were ours, long ago. They walk "
     "the ledges now with something else behind their eyes, and they don't know their own names. The mourners on "
     "the Steps light a lamp for every one they recognise. I'd rather they had fewer lamps to light. Put eight of "
     "them to rest, gently if you can, and the mourners will sing for them tonight.",
     "Don't wait for them to speak, because they won't say anything you want to hear. Be quick and be kind.",
     "Eight of the drowned are at rest, and the mourners lit eight new lamps on the Steps. They asked me to give "
     "you this, and to tell you they'll remember your light."),
    ("sd_oa_hagfish", "oaren", "watch", "Hagfish and Worse", "The Lantern Trench",
     K(("Trench Hagfish", 8, "The Lantern Trench", "Trench Hagfish in the Lantern Trench"),
       ("Trench Horror", 2, "The Lantern Trench", "Trench Horrors in the Lantern Trench")),
     "The hagfish swarm on the ledges wherever something's died, and something's always dying in the trench now. "
     "They foul the water so badly the wardens can't see their own lights. The horrors come up behind them to eat "
     "whatever the hagfish leave. The Deep-Hunter can't clear them alone, and the vigil can't spare anyone else. "
     "Eight hagfish and two horrors will clear the water for the wardens.",
     "The horrors are slow to turn and very quick to bite. Stay behind them, and stay out of the slime.",
     "The water's clear on the ledges, and the wardens can see each other's lights again. That matters more down "
     "there than you'd think, so thank you."),
    ("sd_oa_siphonophores", "oaren", "watch", "The Long Glowing Ones", "The Glow Plains",
     K(("Darklight Siphonophore", 8, "The Glow Plains", "Darklight Siphonophores on the Glow Plains")),
     "The siphonophores drift over the Glow Plains like ropes of light, and they've started drifting into our "
     "paths. They sting anything that touches them, and our young ones don't know yet to keep away. Two of them "
     "came home from the plains this week with burns along their arms. The siphonophores aren't cruel, but they're "
     "in the wrong place. Eight of them cleared out of the paths will keep our young ones safe.",
     "Cut them in the middle and both halves die. Cut them at the end and you'll have two of them.",
     "The paths across the plains are clear, and the young ones went out again this morning. Their parents asked "
     "me to thank you very slowly, which is the most thanks an Oaren gives."),
    ("sd_oa_staghorn", "oaren", "gather", "Coral for the Terraces", "The Reef Wall",
     G("wood_staghorn_coral", 10, "Staghorn Coral (Woodcutting)"),
     "The Weavers' Terraces are framed in staghorn coral, and the frames are wearing thin. We only take staghorn "
     "that's already fallen or growing where it shouldn't, and that takes patience to find. Our people can't search "
     "the whole Reef Wall the way you can. Bring me ten good branches, and the weavers will be grateful. Please only "
     "take from the wall itself, not from the tended beds.",
     "Take the branches that hang out over the drop. They'd break off in the next storm anyway.",
     "Ten branches, and none of them from the beds. The weavers have already started cutting new frames, and "
     "they asked me to give you this."),
    ("sd_oa_kelpheart", "oaren", "gather", "Kelpheart for the Healers", "The Kelp Halls",
     G("herb_kelpheart", 10, "Kelpheart (Herbalism)"),
     "Our healers make a salve from kelpheart resin, and they've used nearly all of it on the wardens this month. "
     "The giant kelp holds the resin in its core, and you can take it without killing the stalk if you're careful. "
     "The kelp halls are dangerous now, with the coil and the lurkers, and our healers aren't fighters. I'll ask "
     "for ten pieces of it. The wardens who come back hurt will thank you without knowing your name.",
     "Tap the stalk low, near the holdfast, and let the resin come to you. Don't cut it open.",
     "Ten pieces of kelpheart, all taken gently, and the healers are already warming the pots. That's a kind thing "
     "you've done, and here's our thanks for it."),
    ("sd_oa_black_lip", "oaren", "gather", "Dark Pearls for the Light", "The Coral Gardens",
     G("gem_black_lip_pearl", 4, "Black-lip Pearls (Mining, from the black-lip oysters)"),
     "The light-posts in Tidelight each hold a dark pearl at their heart, and the pearl's what holds the light. "
     "Some of them have cracked this year, more than in any year I can remember. We need four new black-lip pearls "
     "to replace them before the city goes dim in places. The oysters grow along the deeper reef, and they close "
     "very tight when they're frightened. Be patient with them, and they'll open.",
     "Wait for the oyster to relax before you open it. A frightened pearl doesn't hold light well.",
     "Four black-lip pearls, all calm and whole. The Lamp-Lighter's already setting them, and the city's a little "
     "brighter tonight because of you."),
    ("sd_oa_darklight_lilies", "oaren", "gather", "Lilies from the Plains", "The Glow Plains",
     G("herb_darklight_lily", 10, "Darklight Lilies (Herbalism)"),
     "The darklight lilies grow on the Glow Plains, and the Light-Mage uses them to feed the Lightwell. It flickered "
     "again last week, and she says the lilies are the only thing that steadies it. They glow brightest just before "
     "they close, so you'll want to pick them quickly. I'll need ten of them for the well tonight. Bring them to me, "
     "and I'll carry them up myself.",
     "Pick them while they're open and glowing. A closed lily's just a weed.",
     "Ten lilies, still glowing, and the well's steady again. The Light-Mage says she owes you a light, and she "
     "doesn't say that to anyone."),
]


def build():
    out = []
    for qid, fid, kind, title, mp, objs, desc, acc, turn in DAILIES:
        giver = DC_GIVER if fid == "deepcallers" else OA_GIVER
        out.append({
            "quest_id": qid, "title": title, "giver_npc_id": giver, "turn_in_npc_id": giver,
            "zone": zone_key(mp), "level_min": 60, "level_max": 60, "description": desc, "objectives": objs,
            "accept_text": acc, "turn_in_text": turn, "repeatable": True, "reward_gold": GOLD, "reward_exp": 0,
            "faction_daily": {"faction": fid, "giver": giver, "kind": kind},
        })
    return out


def problems(qs):
    from tools.build_tempest_quests import voice_problems
    mats = json.loads((ROOT / "data/gathering/materials.json").read_text(encoding="utf-8"))["materials"]
    cre = json.loads((ROOT / "data/creatures/creatures.json").read_text(encoding="utf-8"))["creatures"]
    bad = []
    for q in qs:
        for f in ("description", "accept_text", "turn_in_text"):
            bad += [f"{q['quest_id']} {f}: {p}" for p in voice_problems(q[f])]
        for o in q["objectives"]:
            t = o["target"]
            if o["type"] == "kill" and t not in cre:
                bad.append(f"{q['quest_id']}: no creature {t}")
            if o["type"] == "fetch" and t[4:] not in mats:
                bad.append(f"{q['quest_id']}: no material {t}")
    return bad


def main():
    qs = build()
    bad = problems(qs)
    if bad:
        print("FAILED - fix the data, not the check:")
        for b in bad:
            print("  -", b)
        return 1
    OUT.write_text(json.dumps({"quests": qs}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    by = {}
    for q in qs:
        by[q["faction_daily"]["faction"]] = by.get(q["faction_daily"]["faction"], 0) + 1
    print(f"{len(qs)} sea dailies {by}, {REP} standing each")
    return 0


if __name__ == "__main__":
    sys.exit(main())
