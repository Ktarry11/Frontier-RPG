"""
The Searing Gorge's quests (44-52): Thorium Point, the Gorge Rim, the Cauldron and their two caves. Read by
tools/build_searing_gorge_quests.py, which holds them to every rule before anything is written. The brief is
claude/badlands_gorge_steppes_brief.md, the writing bar docs/quest_writing_standard.md.

Kyle's standing rules: about 30 a zone and more, about 70% given in the town, nobody giving more than four, first
person, five sentences and up, no escorts, chains in and out, a drop-started quest.

THE THREADS:
  THE SEAM. Dr. Sigrun Hallsdottir's drilling crew out of Krafla, the steam fields, the glacier that came down with
    them, and the crack in the Cauldron floor that's a little wider every morning.
  THE BROTHERHOOD. Thane Hagra Coalbeard and the Dark Irons who walked out on the Firelord; the loyalists in the Slag
    Works and the Firelord's Camp; the Blackrock orcs at the mountain's gate.
  THE PITS. The slave pits on the rim, Brannagh who carried slag for the loyalists, Hemmi who was taken off his farm
    the week he arrived, and the Slave Tunnels under the pits.

IN: from the Badlands, up the Gorge Pass. OUT: the Cauldron's east end, toward the Burning Steppes.

GUARDS: no hidden door or seller is named or pointed at; no rare has a quest built round it; no quest changes the
world; no escorts.
"""
from tools.build_durotar_quests import kill
from tools.moonglade_quests import CYCLE

TP, RIM, CAU = "thorium_point", "gorge_rim", "cauldron"
TUNNELS, BELOW = "slave_tunnels", "seam_below"

# ---- Thorium Point (the hub)
THANE, FORGE, BRANNAGH = "tp_thane", "tp_forgemaster", "tp_deserter"
SIGRUN, GUNNAR, ELIN, FENNA = "tp_sigrun", "tp_driller", "tp_volcanologist", "tp_lookout"
WORKS, HERBS, HIDE, CLOTH, FISH, WOOD = "pt_tp_works", "pt_tp_herbs", "pt_tp_hide", "pt_tp_cloth", "pt_tp_fish", \
    "pt_tp_wood"
NORTH_GUARD, SOUTH_GUARD = "tp_north_guard", "tp_south_guard"
HUB_GIVERS = {THANE, FORGE, BRANNAGH, SIGRUN, GUNNAR, ELIN, FENNA, WORKS, HERBS, HIDE, CLOTH, FISH, WOOD,
              NORTH_GUARD, SOUTH_GUARD}
# ---- out in the zones
PASS, VENTS, HEMMI = "gr_pass_lookout", "gr_vent_crew", "gr_escaped_slave"
CREW, SCOUT = "ca_vent_team", "ca_brotherhood_scout"
RIM_PEOPLE, CAU_PEOPLE = (PASS, VENTS, HEMMI), (CREW, SCOUT)

#: every quest pays the Thorium Brotherhood
FACTION_BY_GIVER = {g: "thorium_brotherhood" for g in HUB_GIVERS | set(RIM_PEOPLE) | set(CAU_PEOPLE)}

# ---- places (each one is checked walkable from its map's way in)
STEAM_HEART, GLACIER_FOOT = (100, 108), (40, 44)
SEAM_FORD, BLACKROCK_GATE = (84, 118), (96, 147)


def k(target, n, zone):
    return kill(target, n, zone=zone)


def boss(target, zone):
    return {"type": "kill_boss", "target": target, "count": 1, "zone": zone}


def explore(xy, label, zone, radius=5):
    return dict(type="explore", target=zone, target_x=xy[0], target_y=xy[1], radius=radius, label=label)


def fetch(item, n, label):
    return dict(type="fetch", target=item, count=n, label=label)


def deliver(item, label, n=1):
    return dict(type="deliver", target=item, count=n, label=label)


def gather(mat, n, label):
    return dict(type="gather", target=mat, count=n, label=label)


def carry(item_id, name, desc):
    return {"on_accept": [dict(item_id=item_id, name=name, description=desc, count=1)]}


#: creature -> [(item_id, name, description[, chance])], three in four unless a chance is given
FETCH_DROPS = {
    "Mossrock Elemental": [("sgq_moss_core", "Mossrock Core", "A fist of black basalt wrapped in a thick green "
                            "moss that's still damp, though nothing up here ever rains.")],
    "Searing Lava Spider": [("sgq_lava_silk", "Searing Spider Silk", "A coil of silk that glows a dull orange and "
                             "stays warm in the hand for an hour after it's cut.")],
    "Glacier Yeti": [("sgq_yeti_pelt", "Glacier Yeti Pelt", "A heavy white pelt with ice still caught in the fur. "
                      "It smells of wet dog and cold stone.")],
    "Glacier Ram": [("sgq_ram_haunch", "Glacier Ram Haunch", "A lean haunch off a mountain ram, dark and tough. "
                     "Birgir says it's better than lamb if you smoke it.")],
    "Dark Iron Slaver": [("sgq_shackle_key", "Slaver's Shackle Key", "An iron key on a greasy cord, stamped with a "
                          "number that matches a row in the pits.", 0.6)],
    "Firewatch Rifleman": [("sgq_blasting_powder", "Firewatch Blasting Powder", "A sealed horn of black powder, "
                            "packed tight and dry. Durn wants every grain of it.")],
    "Dark Iron Taskmaster": [("sgq_hemmis_knife", "Hemmi's Knife", "A plain folding knife with a wooden handle and "
                              "a farm's name burned into it in small letters.", 0.4)],
    "Magma Hound": [("sgq_magma_hide", "Magma Hound Hide", "A black hide that cracks along the seams to show a red "
                     "glow underneath. Gruff swears it doesn't burn.")],
    "Seam Ash Elemental": [("sgq_ash_sample", "Seam Ash Sample", "A jar of grey ash so fine it moves like water "
                            "when you tilt it.")],
    "Flamekeeper Priest": [("sgq_sermon_scroll", "Flamekeeper Sermon", "A scorched scroll of sermons to the "
                            "Firelord. Most of it is about what the faithful should be ready to give.", 0.6)],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Loyalist Slagcaller": [("sgq_loyalist_letter", "A Loyalist's Letter", "A letter folded small and kept dry "
                             "under a breastplate. It's addressed to someone called Brannagh.", 0.10)],
}
STARTER_IDS = {"sgq_loyalist_letter": "sgq_a_loyalists_letter"}
FACTION_BY_STARTER = {"sgq_a_loyalists_letter": "thorium_brotherhood"}

_cyc = [131]


def _fits(r, prefix, lo, hi):
    import build_searing_gorge_quests as B
    q = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=lo, level_max=hi, _prefix=prefix, _rewards=r)
    return not B.author_rewards(q, set())[3]


def R(prefix=None, lo=None, hi=None):
    r = None
    for _ in range(len(CYCLE)):
        r = list(CYCLE[_cyc[0] % len(CYCLE)])
        _cyc[0] += 1
        if prefix is None or _fits(r, prefix, lo, hi):
            return r
    return r


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, nxt=None, zone=TP, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q


def build():
    _cyc[0] = 131
    out = []
    a = out.append

    # =================================================================== THE GORGE RIM (44-48)
    a(Q("sgq_up_from_the_pass", "Up From the Pass", PASS, 44, 44, "Passwarden's",
        "You came up the pass from the Badlands, so you've seen the black sand and the steam. The Thane put me on "
        "this rock to count who comes up and who goes down, and lately it's more of the second. The slavers have "
        "been out past the pits in daylight, which they never used to dare. Somebody at Thorium Point needs to "
        "hear that today, not when my relief turns up. Carry my count west along the rim to Thane Hagra Coalbeard, "
        "and you'll find the only walls in the Gorge that don't belong to the Firelord.",
        [deliver("sgq_pass_count", "The lookout's count taken to Thane Hagra")],
        "Stay on the road past the moss fields, and don't stop to look at the vents. They look back.",
        "Slavers in daylight, and a long list of them too. Dagna's got good eyes and a short temper, and I trust "
        "both. Sit down, because I've work for you.",
        zone=RIM, turn_in_npc_id=THANE,
        grant_items=carry("sgq_pass_count", "Dagna's Count", "A slate covered in scratched tallies, with the word "
                          "slavers underlined three times.")))
    a(Q("sgq_buzzards_over_the_road", "Buzzards Over the Road", NORTH_GUARD, 44, 45, "Gatewarden's",
        "Every cart that comes up the north road has buzzards over it and lizards under it by the time it reaches "
        "my gate. The lizards bite the mules' ankles, and when a mule goes down the buzzards are on it before the "
        "driver's got his boots out of the stirrups. We lost a thorium cart that way on Tuesday. Out here a lost "
        "cart means a forge goes cold for a week. Walk the north road and put down the Gorge Buzzards and the "
        "Basalt Lizards that hunt it.",
        [k("Gorge Buzzard", 10, RIM), k("Basalt Lizard", 8, RIM)],
        "The lizards look like rocks until they move, so don't sit down on anything.",
        "Two carts came up this morning with every mule still standing. The drivers actually said thank you, which "
        "has never happened at this gate."))
    a(Q("sgq_moss_on_the_lava", "Moss on the Lava", HERBS, 44, 45, "Mossgrown",
        "Back home the moss takes a hundred years to cover a lava field, and here it covers one in a summer. The "
        "elementals east of the road are made of it, rock and moss walking together, and their cores are the "
        "richest growth I've ever seen. My grandmother made a salve from Icelandic moss for burns, and the dwarves "
        "here burn themselves every day. If I can grow it in the bath house, nobody here goes without. Bring me "
        "the cores out of the Mossrock Elementals in the Moss Fields.",
        [fetch("sgq_moss_core", 6, "Mossrock Cores")],
        "Keep the moss damp if you can. A dry core won't take.",
        "These are beautiful, and still wet. I'll have a bed of it growing by the hot pool before the week's out, "
        "and a jar of salve for every forge."))
    a(Q("sgq_the_moss_walks", "The Moss Walks", ELIN, 44, 45, "Lichenward",
        "Moss doesn't walk where I come from, and I'd like to keep believing it doesn't. The elementals in the "
        "Moss Fields have started drifting onto the road, slow as anything, and they flatten whatever's in the "
        "way. Last week that was one of my survey stakes, and the week before it was a mule. My instruments say "
        "they're drawn to the heat coming up through the rim, and the rim's getting hotter. Go into the Moss "
        "Fields and break up the Mossrock Elementals before they reach the road.",
        [k("Mossrock Elemental", 10, RIM)],
        "They're slow, but they hit like a landslide. Don't stand in front of one.",
        "The road's clear and my stakes are standing. I've written down that the moss walks, and I've stopped "
        "apologising for it.", nxt="sgq_the_seam"))
    a(Q("sgq_spider_silk", "Spider Silk", CLOTH, 45, 46, "Sparkspun",
        "The lava spiders on the rim spin a silk that comes out glowing and doesn't burn when it cools. Weave it "
        "with the Icelanders' wool and you get a cloth that'll turn a spark from a forge, and every smith here "
        "needs an apron like that. My last apron caught fire twice in one morning, and I'm tired of beating myself "
        "out. The spiders hunt along the Thorium Road and out into the steam fields. Bring me the silk off the "
        "Searing Lava Spiders.",
        [fetch("sgq_lava_silk", 6, "Searing Spider Silk")],
        "Cut it close to the spinneret, or it unravels before you've got it home.",
        "Look at it shine. I'll have aprons on the whole Forge Terrace inside a fortnight, mine first."))
    a(Q("sgq_reading_the_vents", "Reading the Vents", VENTS, 45, 45, "Ventreader's",
        "My job's to read the vents in the steam fields every morning, and the vents have started reading me. "
        "There are elementals made of steam out there now, and they come up out of the fumaroles when the pressure "
        "gets high. I lost a gauge to one yesterday, and nearly a hand. Sigrun wants the readings from the middle "
        "of the field, where the big vents are. Get out into the heart of the Steam Fields, and put down the "
        "Fumarole Steamwalkers that come up at you while you're there.",
        [explore(STEAM_HEART, "The heart of the Steam Fields", RIM), k("Fumarole Steamwalker", 8, RIM)],
        "The ground's thin over the vents. Step on the black crust, not the yellow.",
        "That's the reading I couldn't get. The pressure's higher than anything we saw at Krafla, and Sigrun's "
        "going to want a word with both of us.", zone=RIM))
    a(Q("sgq_pressure", "Pressure", GUNNAR, 45, 46, "Wellcapper's",
        "Back home we capped a well by drilling down two kilometres and putting a valve on it. Here the heat comes "
        "up through the bath house floor, and the steam fields east of us are one big uncapped well. The "
        "Steamwalkers come up out of the vents when the pressure gets too high, and the spiders follow them for "
        "the warmth. If we can keep them down, the pressure has somewhere to go besides up through my bath house. "
        "Go into the Steam Fields and put down the Fumarole Steamwalkers and the Searing Lava Spiders.",
        [k("Fumarole Steamwalker", 10, RIM), k("Searing Lava Spider", 6, RIM)],
        "The steam'll cook you through your boots if you stand still, so don't.",
        "The floor of the bath house went cool this morning, for the first time since we got here. The dwarves "
        "are calling it a miracle, and I'm calling it pressure."))
    a(Q("sgq_the_glacier_tongue", "The Glacier Tongue", SIGRUN, 46, 46, "Icebound",
        "When the ground opened at Krafla, it didn't just bring us. A piece of Vatnajokull came down with us, ice "
        "and meltwater and all, and it's lying across the north-west of the rim like it's always been there. "
        "Ice next to lava is home for me, and here it looks wrong in a way I can't put a number on. The meltwater "
        "runs downhill into the Gorge, and the yetis on the ice came through with it. Go out to the foot of the "
        "Glacier Tongue and tell me what you see there.",
        [explore(GLACIER_FOOT, "The foot of the Glacier Tongue", RIM)],
        "It's colder than you'd think from here. Take a coat, or come back fast.",
        "The meltwater's walking, then. You've seen the elementals for yourself, and my notes stop sounding mad "
        "when someone else has seen them too.", nxt="sgq_meltwater"))
    a(Q("sgq_meltwater", "Meltwater", SIGRUN, 46, 47, "Glacierborn",
        "My instruments put the glacier's melt at four times what it ought to be, and it's not just running "
        "downhill. Some of it's standing up and walking, and the elementals it makes come down off the ice toward "
        "the warm ground. Wherever they reach the lava, the steam goes up like a bomb, and two of the dwarves' "
        "vent crews have been scalded that way. We can't stop the glacier melting, but we can stop it walking. Go "
        "back up the Glacier Tongue and put down the Meltwater Elementals before they reach the lava.",
        [k("Meltwater Elemental", 10, RIM)],
        "They're cold enough to stop your heart if you let them touch you. Don't let them.",
        "No new steam blasts on the rim since yesterday. I've told the vent crews they can go back to work, and "
        "they've told me they'll believe it when they see it."))
    a(Q("sgq_yeti_hides", "Yeti Hides", HIDE, 46, 47, "Frostfur",
        "The yetis came down with the glacier, and their hides are the warmest thing I've ever had my hands on. "
        "Up here the days burn and the nights freeze, and half the Brotherhood sleeps under slag-sacks. A yeti "
        "pelt keeps you warm at night and doesn't scorch in the day, and that's every pelt I can get. The beasts "
        "are big, and they don't share the ice. Bring me the pelts off the Glacier Yetis on the Glacier Tongue.",
        [fetch("sgq_yeti_pelt", 6, "Glacier Yeti Pelts")],
        "They throw ice before they close in, so you'll want your head down.",
        "Now that's a pelt. Six dwarves are going to sleep warm tonight, and they won't know who to thank, so I'll "
        "tell them."))
    a(Q("sgq_ram_on_the_spit", "Ram on the Spit", FISH, 46, 47, "Hearthfed",
        "The rams came over with the glacier, same as everything else up there, and they're the best meat in the "
        "Gorge. My father smoked lamb every autumn over birch, and I'm going to smoke ram over thorium slag, "
        "because that's what we've got. The Brotherhood eats boiled lizard more nights than they'll admit. I'd "
        "like to feed them something better before the cold sets in. Bring me the haunches off the Glacier Rams "
        "on the Glacier Tongue.",
        [fetch("sgq_ram_haunch", 6, "Glacier Ram Haunches")],
        "They charge before they think, so step aside and they'll hit the rock.",
        "These'll do beautifully. Come back tomorrow night and you'll eat with us, which is more than I can say "
        "for most people who bring me meat."))
    a(Q("sgq_the_slave_pits", "The Slave Pits", BRANNAGH, 46, 47, "Chainbreaker",
        "A month ago I was one of the ones carrying slag out of those pits, and I know every whip down there by "
        "name. The slavers bring in anyone they can catch, Brotherhood deserters and orcs and the Icelanders "
        "who wandered too far, and they work them till they drop. The Thane won't send me back down. She says I "
        "haven't the stomach yet, and she's right. Go into the Slag Pits and put down the Dark Iron Slavers and "
        "the Dark Iron Taskmasters who run them.",
        [k("Dark Iron Slaver", 10, RIM), k("Dark Iron Taskmaster", 6, RIM)],
        "The taskmasters stand up high and throw slag, so they're the ones to go for first.",
        "The whips are quiet. Nobody's going to be carrying slag today, and that's the first day since I can "
        "remember.", nxt="sgq_the_keys"))
    a(Q("sgq_the_keys", "The Keys", BRANNAGH, 47, 47, "Keybearer's",
        "Every slaver in the pits carries a key on a cord, and each one opens a row of shackles. While they're "
        "carrying them, nobody walks out of there, and I want every one of those keys in my hands. Once we've "
        "got them, the Thane's people can go down at night and open the rows. You've already shown the slavers "
        "you mean business, and the ones left are scared. Bring me the shackle keys off the Dark Iron Slavers.",
        [fetch("sgq_shackle_key", 5, "Slaver's Shackle Keys")],
        "Only the ones in charge of a row have them. It's the greasy cord round the neck you're after.",
        "That's five rows. I'm going down with the Thane's people tonight to open them myself, whatever she says about "
        "my stomach."))
    a(Q("sgq_the_golems_in_the_pits", "The Golems in the Pits", HEMMI, 46, 47, "Farmhand's",
        "My name's Hemmi, and I had a farm under Hekla until the ground opened and dropped me here. The Dark "
        "Irons had me in shackles before I'd worked out which way was north. The worst of it wasn't the whips, "
        "it was the golems, because they carry the slag down to the pits and they don't stop for anybody in the "
        "way. I watched one walk straight over a man who'd fallen. Go back into the Slag Pits and break the Pit "
        "Slag Golems before they do it again.",
        [k("Pit Slag Golem", 6, RIM)],
        "They're slow to turn. Get behind them.",
        "They're down, then. I'll stop hearing them at night soon, I think, and that's more than I hoped for.",
        zone=RIM))
    a(Q("sgq_hemmis_knife", "Hemmi's Knife", HEMMI, 47, 47, "Homesteader's",
        "When they took me they took everything I had on me, and that wasn't much. The thing I miss is my "
        "knife, because my grandfather made it and burned the farm's name into the handle. One of the "
        "taskmasters took it off me, and I saw him using it to cut his bread. I'd know it anywhere, and so would "
        "you if you saw it. Get it back for me off the Dark Iron Taskmasters in the pits.",
        [fetch("sgq_hemmis_knife", 1, "Hemmi's knife")],
        "Look at the handle. It's a small farm name, but it's there.",
        "That's it, the very one. You don't know what this means, and I can't explain it without crying, so I "
        "won't try.", zone=RIM))
    a(Q("sgq_the_watch_on_the_ridge", "The Watch on the Ridge", FENNA, 47, 48, "Ridgewatch",
        "From my overlook I can see right along Firewatch Ridge, and there's a loyalist watch posted on it day "
        "and night. They've got riflemen up there who can hit a mule at four hundred paces. Every caravan that "
        "goes north along the rim has to go round them, and every one that doesn't, doesn't come home. The Thane "
        "says the ridge is ours by right, and I'd settle for it being nobody's. Go up onto Firewatch Ridge and "
        "put down every Firewatch Sentry and Firewatch Rifleman you find up there.",
        [k("Firewatch Sentry", 10, RIM), k("Firewatch Rifleman", 8, RIM)],
        "Keep the rocks between you and the riflemen till you're close, or you won't get close.",
        "The ridge is dark tonight, for the first time in a month. Our carts can go north in the morning, and "
        "I'll be watching every one of them."))
    a(Q("sgq_powder_for_the_forge", "Powder for the Forge", FORGE, 47, 48, "Blastwright's",
        "The loyalist riflemen on Firewatch Ridge carry the best blasting powder in the Gorge, and I want it. "
        "We're cutting a new shaft under the forge terrace, and the rock there's harder than an oath. One good "
        "horn of powder will save my miners a week of picks. The riflemen won't hand it over, but I don't think "
        "they'll be needing it. Bring me the powder off the Firewatch Riflemen on the ridge.",
        [fetch("sgq_blasting_powder", 6, "Firewatch Blasting Powder")],
        "Keep it dry and keep it away from the vents. I'm not joking about the vents.",
        "Sealed and dry, every horn. We'll be through that rock by Friday, and I'll name the shaft after you if "
        "you like."))
    a(Q("sgq_ore_off_the_rim", "Ore Off the Rim", WORKS, 45, 46, "Oreheart",
        "The rim's rich with mithril, richer than anywhere I've worked, and the veins come right up to the "
        "surface. Every smith on the Forge Terrace is waiting on it, and we're down to scraps. The loyalists used "
        "to keep the veins for themselves, but they've pulled back to the Cauldron. That leaves the rim to "
        "anybody with a pick and the nerve to use it. Mine the mithril out of the veins on the rim and bring it to "
        "me.",
        [gather("ore_mithril", 8, "Mithril mined")],
        "Watch for steam when you break a vein, because it'll come up sudden.",
        "That's good ore, clean and heavy. The forges will be lit all night, and nobody will be complaining "
        "about scraps."))
    # ---- the Slave Tunnels (46-48), given in town
    a(Q("sgq_the_tunnels_under_the_pits", "The Tunnels Under the Pits", NORTH_GUARD, 46, 47, "Tunnelward",
        "Under the slave pits there's a run of tunnels where they keep the ones who've tried to escape. We send "
        "scouts down every few days, and they come back with the same report. The slavers down there are "
        "worse than the ones up top, and the overseers are worse again. Brannagh won't talk about the tunnels at "
        "all, and that tells me enough. Go down into the Slave Tunnels and put down the Tunnel Slavers and the "
        "Tunnel Overseers.",
        [k("Tunnel Slaver", 8, TUNNELS), k("Tunnel Overseer", 6, TUNNELS)],
        "The way down's in the pits. Take a friend, because it's dark and close.",
        "My scouts can get in and out now without losing anybody, which is new. Brannagh asked me what you'd "
        "done, and then she went and sat on her own for a while."))
    a(Q("sgq_the_chainmistress", "The Chainmistress", BRANNAGH, 47, 47, "Shacklebane",
        "The Chainmistress is the one who decides who goes into the tunnels, and how long they stay. She "
        "chained me to a wall for three days for dropping a sack, and I watched her do worse to others. There's "
        "a golem down there too, fed on slag until it's bigger than the doors it walks through. She uses it to "
        "remind people. Go down into the Slave Tunnels and finish The Chainmistress and the Slag-Fed Golem.",
        [boss("The Chainmistress", TUNNELS), boss("Slag-Fed Golem", TUNNELS)],
        "Take a party, and don't let her get a chain round you.",
        "So she's gone. I keep waiting to feel something big, and it's just quiet, which I think is better."))
    a(Q("sgq_overseer_maltorius", "Overseer Maltorius", THANE, 48, 48, "Thane's",
        "Overseer Maltorius was my cousin's son before he took the Firelord's brand, and now he runs the slave "
        "trade on the rim. Every chain in the pits goes back to him, and every slaver gets paid out of his purse. "
        "He sits at the bottom of the Slave Tunnels, behind his chainmistress and his golems, and counts. As long "
        "as he's counting, the pits will fill up again however many times we empty them. Go down into the Slave "
        "Tunnels and finish Overseer Maltorius.",
        [boss("Overseer Maltorius", TUNNELS)],
        "Take a party, because he'll call his whips and he won't fight fair.",
        "My cousin would have wanted it done, and I'm sorry it was you who had to do it. The pits are ours now, "
        "and nobody's going to fill them again.", requires_quests=["sgq_the_slave_pits"]))

    # =================================================================== THE CAULDRON (48-52)
    a(Q("sgq_down_into_the_cauldron", "Down Into the Cauldron", SOUTH_GUARD, 48, 49, "Cauldronguard",
        "Past my gate the road goes down the Thorium Descent into the Cauldron, and everything down there's "
        "hungry. The lava spiders hunt the descent, and the magma hounds come up out of the crust to see what "
        "the spiders left. We've had three supply runs turned back this month. Out here a turned-back run means "
        "a cold forge. Go down the Thorium Descent and put down the Cauldron Lava Spiders and the Magma Hounds "
        "on it.",
        [k("Cauldron Lava Spider", 10, CAU), k("Magma Hound", 8, CAU)],
        "The hounds hunt in pairs, so when you've seen one, look for the other.",
        "The last run went down and came back without a scratch. The driver said the descent was so quiet he "
        "nearly fell asleep, and I told him not to get used to it."))
    a(Q("sgq_magma_hide", "Magma Hide", HIDE, 48, 49, "Emberhide",
        "Magma hounds have a hide that cracks open to show the fire underneath, and it doesn't burn. Make an "
        "apron or a pair of gloves from it and you can hold a crucible like it's a mug of ale. The smiths on the "
        "Forge Terrace would sell their mothers for a pair. My mother's safe, but I'd like the hides. Bring me the "
        "hides off the Magma Hounds in the Cauldron.",
        [fetch("sgq_magma_hide", 6, "Magma Hound Hides")],
        "Let them cool for a minute before you skin them, or you'll lose your fingers.",
        "Warm still, and not a scorch on them. Durn's going to cry when he gets his gloves, and I'm going to "
        "watch."))
    a(Q("sgq_the_black_crust", "The Black Crust", CREW, 48, 49, "Crustwalker's",
        "We're the forward vent team, and our job's to measure the crust between here and the Seam. The crust "
        "has started walking, because the elementals out on the Black Crust are made of it. They come up out of "
        "the ground right under our feet, and Einar's leg's in a splint because of it. We can't measure ground "
        "that gets up and hits us. Go out onto the Black Crust and put down the Basalt Shamblers.",
        [k("Basalt Shambler", 10, CAU)],
        "They crack before they rise, so if the ground cracks under you, don't stay on it.",
        "The crust's lying still for once. Einar says thank you, and he's asked if you'd like to sign his "
        "splint.", zone=CAU))
    a(Q("sgq_the_seam", "The Seam", ELIN, 49, 49, "Seamwalker's",
        "Every morning I measure the Seam from the overlook, and every morning it's a little wider. The dwarves "
        "call it the Firelord pushing through. My instruments don't have a column for that, but they agree "
        "something's pushing. I need someone to stand on the ford across it and tell me what they feel, because "
        "my instruments can't feel. Go down into the Cauldron and stand at the ford over the Seam.",
        [explore(SEAM_FORD, "The ford over the Seam", CAU)],
        "The ford's cooled lava, and it's safe if you're quick. Don't stop in the middle.",
        "Hot underfoot and humming, you say, like a forge with the bellows going. I'll write that down, and then "
        "I'll go and lie down for a while.", nxt="sgq_what_comes_up"))
    a(Q("sgq_what_comes_up", "What Comes Up", ELIN, 49, 51, "Riftborn",
        "I've watched the Seam for a month, and it doesn't just widen, it lets things through. Fire elementals come up out of it every night, and "
        "molten ones that are bigger and slower, and they spread out across the Cauldron. The loyalists think "
        "they're gifts from the Firelord, and they might be right. Whatever they are, they're burning everything "
        "they touch. Go back into the Seam and put down the Seam Elementals and the Molten Elementals coming up "
        "out of it.",
        [k("Seam Elemental", 8, CAU), k("Molten Elemental", 6, CAU)],
        "The molten ones go up like a volcano when they die, so don't be standing next to one.",
        "Fewer of them last night than the night before. The Seam's still wider, but at least what comes out of "
        "it's not walking about."))
    a(Q("sgq_ash_samples", "Ash Samples", CREW, 49, 51, "Ashsifter's",
        "The ash out of the Seam is like nothing I've ever seen, and I've sampled every eruption in Iceland "
        "since I was nineteen. It's finer than flour and it moves on its own. Sigrun wants a jar of it from the "
        "elementals themselves, because those are where it's freshest. We can't get near them without Einar's "
        "other leg going too. Bring me the ash out of the Seam Ash Elementals.",
        [fetch("sgq_ash_sample", 6, "Seam Ash Samples")],
        "Breathe through cloth when you're close to them. The ash gets in your lungs.",
        "Look at it move in the jar. Sigrun's going to keep me up all night with this, and I can't say I mind.",
        zone=CAU))
    a(Q("sgq_the_slag_works", "The Slag Works", THANE, 49, 50, "Hammerfall",
        "When we walked out on the Firelord, half the clan stayed behind and kept on smelting for him. The Slag "
        "Works is theirs now, and they pour iron for the Firelord's camp and the Blackrock orcs at the gate. Every "
        "blade that comes out of there will end up in a Brotherhood back. My own sister's in there, still "
        "smelting, and I'd rather she wasn't. Go into the Slag Works and put down the Loyalist Smelters and the "
        "Loyalist Slagcallers.",
        [k("Loyalist Smelter", 10, CAU), k("Loyalist Slagcaller", 8, CAU)],
        "The slagcallers throw molten iron, so don't give them room to throw it.",
        "The Works went cold this morning, which I've never seen. My sister wasn't among them, and I'll take "
        "that.", nxt="sgq_the_firelords_camp"))
    a(Q("sgq_the_crawlers", "The Crawlers", FORGE, 49, 50, "Slagbreaker",
        "The loyalists breed crawlers in the Slag Works to eat the waste from the furnaces. They're big as carts "
        "and their shells are hard as cast iron, and now they're wandering out of the Works and into our "
        "mines. One of them came through the end of my new shaft and ate the props, and the roof came down. Nobody "
        "died, but it was close. Go into the Slag Works and put down the Slag Crawlers.",
        [k("Slag Crawler", 8, CAU)],
        "Their bellies are softer than their shells, so aim low and you'll get through.",
        "My miners are back in the shaft, and they're singing, which they only do when they're happy. Thank "
        "you."))
    a(Q("sgq_the_firelords_camp", "The Firelord's Camp", THANE, 50, 51, "Brotherhood",
        "The loyalists answer to the Firelord's camp in the west of the Cauldron, where his priests and his "
        "zealots and his guards sit round the fire. Every order that goes to the Works comes from that camp. The "
        "priests preach every night that we're traitors, and the zealots go out and try to prove it. If the camp "
        "falls, the loyalists will have to decide what they believe without someone shouting at them. Go into "
        "the Firelord's Camp and put down the Firelord's Zealots, the Flamekeeper Priests and the Firesworn "
        "Guards.",
        [k("Firelord's Zealot", 10, CAU), k("Flamekeeper Priest", 8, CAU), k("Firesworn Guard", 4, CAU)],
        "Whoever you're fighting, if there's a priest near them, he's the one to drop first.",
        "The fire's out in the camp. Three loyalists came up the descent this morning with their hands open, and "
        "asked to join us."))
    a(Q("sgq_the_sermons", "The Sermons", SCOUT, 50, 51, "Hearsayer's",
        "The Flamekeeper priests write their sermons down and carry them, and I'd give a lot to read one. The "
        "Thane thinks they're just shouting, and I think there's more to it. Every week the sermons change, "
        "and every week the loyalists do something different after. If I can read what they're being told, I "
        "can tell the Thane what's coming. Bring me the sermons off the Flamekeeper Priests in the Firelord's "
        "Camp.",
        [fetch("sgq_sermon_scroll", 5, "Flamekeeper Sermons")],
        "Not every priest carries one, so you'll have to check their belts.",
        "This one's all about what the faithful should give. I don't like the sound of that at all, and I'm "
        "taking it to the Thane tonight.", zone=CAU))
    a(Q("sgq_the_cinder_rise", "The Cinder Rise", SCOUT, 50, 52, "Cinderwatch",
        "I watch the Cinder Rise for the Thane, and the Rise is where the elementals go to burn. There are "
        "cinder elementals out there that make the air too hot to breathe, and infernos taller than a wall. "
        "They're spreading toward the Blackrock Gate, and once they're there the orcs will have a fire wall "
        "between us and the mountain. We can't let that happen. Go up onto the Cinder Rise and put down the "
        "Cinder Elementals and the Rising Infernos.",
        [k("Cinder Elemental", 10, CAU), k("Rising Inferno", 6, CAU)],
        "The infernos pull everything into their heat. Don't stand still near them.",
        "The air on the Rise is cooler than it was. I can see the gate again, and that's what the Thane needs.",
        zone=CAU))
    a(Q("sgq_the_door_in_the_mountain", "The Door in the Mountain", FENNA, 51, 51, "Gatesight",
        "Blackrock Mountain sits at the end of the Cauldron like a fist, and the gate into it's been shut since "
        "before my grandmother was born. The orcs guard it now, and the loyalists bring them iron. From the "
        "overlook I can see the gate, but I can't see what's behind it. The Thane wants to know if it's still "
        "shut, and so do I. Go down to the Blackrock Gate and see it with your own eyes.",
        [explore(BLACKROCK_GATE, "The Blackrock Gate", CAU)],
        "The orcs are thick round the gate. Look and come back, and don't stop to argue with them.",
        "Shut, then, with the portcullis down and the orcs in front of it. Whatever's behind it stays put for "
        "now, and that's all the Thane needed.", nxt="sgq_the_blackrock_gate"))
    a(Q("sgq_the_blackrock_gate", "The Blackrock Gate", FENNA, 51, 52, "Blackwarden's",
        "The orcs at the Blackrock Gate don't just guard it. They raid our supply runs on the descent, and "
        "they've started calling more of their kin down from the mountain. A warcaller came down last week, and "
        "now there are twice as many of them as there were. If they keep coming, we'll have to fight them on "
        "our own walls. Go down to the Blackrock Gate and put down every Blackrock Gate Sentry and Blackrock "
        "Warcaller you find there.",
        [k("Blackrock Gate Sentry", 10, CAU), k("Blackrock Warcaller", 6, CAU)],
        "The warcallers make the sentries fight harder, so don't let them shout for long.",
        "The gate's quiet. They'll be back, because orcs always come back, but not this week."))
    # ---- the Seam Below (50-52), given in town
    a(Q("sgq_the_seam_below", "The Seam Below", SIGRUN, 51, 52, "Rifthearted",
        "Under the Cauldron there's a ring of lava tubes round the bottom of the Seam, and the loyalists' high "
        "priest lives down there. Lathoric the Black feeds the Seam, and he's made something to feed it with, an "
        "obsidian thing his people call Obsidion. My instruments go mad every time his ceremonies start. If "
        "anything's pushing the Seam wider, it's what's going on down there. Go down into the Seam Below and "
        "finish Lathoric the Black and Obsidion.",
        [boss("Lathoric the Black", BELOW), boss("Obsidion", BELOW)],
        "Take a party with you, because it's a long way round before you're at the bottom.",
        "My instruments have been still since this morning. The Seam's no narrower, but it's stopped growing, "
        "and I can sleep.", requires_quests=["sgq_what_comes_up"]))
    a(Q("sgq_the_emberwyrm", "The Emberwyrm", GUNNAR, 51, 51, "Wyrmcapper's",
        "We tried to drill a test well into the lava tubes under the Cauldron, and something came up the well "
        "and took the drill. The Brotherhood says it's the Emberwyrm, and that it lives in the tubes and eats "
        "anything that gets too near. The cultists down there feed it, and it guards them in return. I'd like my "
        "drill back, but mostly I'd like it to stop coming up the well. Go down into the Seam Below, put down the "
        "Seam Cultists, and finish the Emberwyrm.",
        [k("Seam Cultist", 8, BELOW), boss("Emberwyrm", BELOW)],
        "Take a party, and don't stand in front of it when it breathes.",
        "The well's quiet. We're going to cap it anyway, because I'm not going near it again."))
    # ---- the trades
    a(Q("sgq_firebloom", "Firebloom", HERBS, 48, 49, "Bloomtender's",
        "Firebloom grows in the Cauldron where nothing else will, right up against the lava. I've been making "
        "a burn salve from moss, and firebloom makes it twice as strong. Nobody here can get near enough to the "
        "lava to pick it, and I'm not going to try. You've already shown you can walk in the Cauldron without "
        "turning into a cinder. Gather firebloom in the Cauldron and bring it back to me.",
        [gather("herb_firebloom", 8, "Firebloom gathered")],
        "It's the red flowers by the lava. Don't lean over to pick them.",
        "Bright as anything. Every forge on the terrace will have a jar of the good salve by the end of the "
        "week."))
    a(Q("sgq_thorium_from_the_cauldron", "Thorium From the Cauldron", WORKS, 51, 52, "Thoriumhand",
        "The Brotherhood's named for thorium, and for the last month we've not had any to work. The veins are "
        "in the Cauldron, where the loyalists can see them, and the loyalists don't share. You've already "
        "cleared the descent and the Works, so the veins are open to us now. Every smith on the terrace is "
        "waiting on it. Mine the thorium out of the veins in the Cauldron and bring it back to me.",
        [gather("ore_thorium", 6, "Thorium mined")],
        "The veins glow a little green. You'll know them when you see them.",
        "Real thorium, and plenty of it. The Brotherhood's living up to its name again, and the forges are "
        "singing."))
    a(Q("sgq_bloodwood_for_the_props", "Bloodwood for the Props", WOOD, 46, 47, "Propwright's",
        "There's no tree for a day's walk from here, except for the bloodwood that grows in the hot ground. It's "
        "twisted and red and hard as iron, and it's the only thing that'll hold a mine roof in this heat. Durn's "
        "new shaft needs props, and we've used every scrap of timber we brought. A shaft without props is a "
        "grave with a door. Cut bloodwood on the rim and bring it back to me.",
        [gather("wood_bloodwood_tree", 8, "Bloodwood cut")],
        "It's tough, so take a good axe. A blunt one will just bounce.",
        "That'll hold a roof for a hundred years. The shaft will be safe, and I'll stop having nightmares about "
        "it."))
    # ---- the golden "!"
    a(Q("sgq_a_loyalists_letter", "A Loyalist's Letter", "item:sgq_loyalist_letter", 49, 50, "Letterbearer's",
        "The letter was folded small and kept dry under the slagcaller's breastplate. It's addressed to Brannagh, "
        "and it's from someone who still smelts in the Works and signs himself only as her brother. He says he "
        "thinks of walking out every day, and that the priests watch him too closely to try. At the end he asks "
        "her to forgive him for staying. Brannagh Slagwick at Thorium Point is the one this letter was meant "
        "for.",
        [deliver("sgq_loyalist_letter", "The letter taken to Brannagh Slagwick")],
        "Brannagh's in Thorium Point, on the Forge Terrace. She'll want to read this herself.",
        "That's his hand, I'd know it anywhere. He's alive, and he wants to come out, and I'm going to tell the "
        "Thane we're going to get him.", turn_in_npc_id=BRANNAGH))
    # a quest's zone is where its giver stands
    for q in out:
        g = q["giver_npc_id"]
        q["zone"] = RIM if g in RIM_PEOPLE else CAU if g in CAU_PEOPLE or g.startswith("item:") else TP
    return out
