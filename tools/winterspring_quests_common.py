"""
Winterspring's quest kit: the map keys, the people, the places, the quest drops and the quest builder Q. The quests
themselves are in tools/winterspring_quests_*.py, put together by tools/winterspring_quests.py and built by
tools/build_winterspring_quests.py. The plan is docs/winterspring_quest_plan.md.
"""
from tools.build_durotar_quests import kill  # noqa: F401
from tools.moonglade_quests import CYCLE

# ---- the maps (the key the game passes on a kill: the map's name lowercased, spaces to underscores, no apostrophes)
EV = "everlook"
WW, WE, WN, WS = "winterspring_west", "winterspring_east", "winterspring_north", "winterspring_south"
GROTTO, THISTLE, DEEPS = "the_frostfire_grotto", "the_ice_thistle_caves", "the_winterfall_deeps"
MAZ, MAZ_LAIR = "mazthoril", "mazthoril:_the_deep_lair"
DWG, RIFT = "darkwhisper_gorge", "darkwhisper_gorge:_the_rift"

# ---- Everlook (the hub: every quest given here counts toward the 70%)
HRUK, RUSK, ILANA, SHAELA = "ev_tm_envoy", "ev_rusk", "ev_ilana", "ev_shaela"
GRIZZLE, GABBY, PIP, WICKET = "ev_grizzle", "ev_crier", "ev_pip", "ev_wicket"
VIZZLE, QUILL, NIXA, DAZZLE, FIZZWICK = "ev_vizzle", "ev_postmaster", "ev_nixa", "ev_dazzle", "ev_innkeeper"
SILAS, TAZZ, MIZZY, KRANK = "ev_silas", "ev_tazz", "ev_mizzy", "ev_krank"
ROSALIE, BUD, KARIN, ANAIS = "ev_rosalie", "ev_bud", "ev_karin", "ev_anais"
SPROKKIT, NETTLE = "ev_west_guard", "ev_east_guard"
HUB_GIVERS = {HRUK, RUSK, ILANA, SHAELA, GRIZZLE, GABBY, PIP, WICKET, VIZZLE, QUILL, NIXA, DAZZLE, FIZZWICK, SILAS,
              TAZZ, MIZZY, KRANK, ROSALIE, BUD, KARIN, ANAIS, SPROKKIT, NETTLE}

# ---- out in the four zones
RUUK, GHALA, ILYARA, THALONIUS, SABINE = "ws_tm_ruuk", "ws_tm_ghala", "ws_sf_ilyara", "ws_sf_thalonius", \
    "ws_springs_sabine"
BURR, MAELIS, JUNE, RYN = "ws_e_tm_burr", "ws_e_owl_maelis", "ws_e_muskeg_june", "ws_e_watcher_ryn"
MATTIE, ORRIN, ESKE = "ws_n_trap_mattie", "ws_n_tm_orrin", "ws_n_glacier_eske"
TOMAS, VAEL, ISE, AERIS = "ws_s_tomas", "ws_s_kirin_vael", "ws_s_watcher_ise", "ws_s_hyjal_aeris"
# ---- Moonglade (the one quest that leaves the region)
RABINE = "mg_rabine"

#: who pays: Everlook's own, the Watchers (the town's guests and its guard) and the transplants out in the zones pay
#: Everlook; the Timbermaw pay Timbermaw Hold; Starfall's, Owl Wing's and the border's druids pay the Cenarion Circle
FACTION_BY_GIVER = {g: "everlook" for g in HUB_GIVERS | {SABINE, JUNE, RYN, MATTIE, ESKE, TOMAS, VAEL, ISE}}
FACTION_BY_GIVER.update({g: "timbermaw_hold" for g in (HRUK, RUUK, GHALA, BURR, ORRIN)})
FACTION_BY_GIVER.update({g: "cenarion_circle" for g in (ILYARA, THALONIUS, MAELIS, AERIS)})

# ---- places (walkable from each map's way in: tools/build_winterspring_quests.py checks every one)
# Winterspring West
KEL_RUINS, KEL_RUINS_S, KEL_SHORE, KEL_EAST = (93, 63), (95, 70), (77, 82), (118, 92)
HOLLOW_EDGE, BARRENS_N, BARRENS = (122, 64), (32, 68), (39, 92)
# Winterspring East
OWL_NESTS, MUSKEG_HEART, MUSKEG_WEST, KETTLE = (78, 38), (98, 110), (71, 110), (94, 112)
VILLAGE_LOOK, CREEK, HILLS_N, GORGE_DEEP, GORGE_MOUTH = (150, 42), (150, 75), (150, 125), (104, 165), (100, 150)
# Winterspring North
ROCK_S, TRAPLINE, FLATS, FLATS_E = (45, 60), (55, 99), (104, 98), (130, 108)
SNOUT, GLACIER_TOP, TARN, SLUMPS, EAST_DOOR = (130, 40), (150, 20), (140, 30), (167, 89), (156, 152)
# Winterspring South
MORAINE, MORAINE_W, FOOT, RUN = (100, 37), (60, 35), (104, 86), (172, 95)
BORDER, BORDER_E, APPROACH = (28, 160), (45, 150), (128, 145)
# Everlook
EV_TOWER, EV_SKYWARD, EV_WORKS = (64, 64), (126, 40), (126, 96)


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
    "Winterfall Mystic": [("wsq_rot_fetish", "Rot-Stained Fetish", "A Winterfall fetish of bone and braided fur, "
                           "soaked through with something dark that smells of wet roots.")],
    "Shardtooth Bear": [("wsq_shardtooth_pelt", "Shardtooth Pelt", "A heavy white pelt with a coat so thick your hand "
                         "disappears into it. Vizzle wants them unscorched and unholed.")],
    "Winterfall Runner": [("wsq_tainted_firewater", "Tainted Firewater", "A clay jug of Winterfall firewater. It's gone "
                           "black at the bottom, and it moves when the jug's still.")],
    "Frostfire Chimaera": [("wsq_chimaera_flank", "Chimaera Flank", "A slab of chimaera flank, still steaming from the "
                            "springs. Fizzwick swears it tastes like goat.")],
    "Kel'Theril Ward-Construct": [("wsq_highborne_relic", "Highborne Ward-Plate", "A curved plate of pale elven metal "
                                   "cut with runes that still glow faintly when it's cold.")],
    "Glacial River Wolf": [("wsq_river_wolf_pelt", "River Wolf Pelt", "A grey pelt from a glacial river wolf, dense "
                            "and oily, made for swimming ice water.")],
    "Frostsaber Stalker": [("wsq_frostsaber_pelt", "Frostsaber Pelt", "A striped frostsaber pelt, silver on white. "
                            "Somewhere a night elf would be very upset to see it.")],
    "Thawed Woolly Mammoth": [("wsq_mammoth_tusk", "Thawed Mammoth Tusk", "A length of mammoth ivory, stained brown "
                               "where it lay in the frozen ground.", 0.6),
                              ("wsq_mammoth_wool", "Hank of Mammoth Wool", "A long hank of coarse red-brown mammoth "
                               "wool with a soft undercoat as fine as down.")],
    "Muskeg Toad": [("wsq_toad_legs", "Muskeg Toad Legs", "A pair of fat toad legs, cold and very slippery. "
                     "Fizzwick says goblins pay double for them in Booty Bay.")],
    "Icefall Yeti": [("wsq_yeti_ribs", "Rack of Yeti Ribs", "A rack of yeti ribs, heavy enough to need both hands "
                      "and a strong back.")],
    "Meltwater Elemental": [("wsq_meltwater_essence", "Meltwater Essence", "A flask of water from the heart of a "
                             "meltwater elemental. It stays liquid however cold you let it get.")],
    "Gorge Infernal": [("wsq_infernal_cinder", "Infernal Cinder", "A lump of fel-burnt stone that's still glowing. "
                        "Tazz wants it for his boilers, and it'll burn through a bag if you let it.")],
    "Thicket Wisp": [("wsq_wisp_light", "Bottled Wisp Light", "A stoppered flask with a wisp's light caught in it. "
                      "It drifts to whichever side of the glass you're standing on.")],
    "Hyjal Border Wisp": [("wsq_border_seed", "Hyjal Border Seed", "A seed the size of a thumb that's already "
                           "split and sending out a white root. It's growing in your bag.")],
    "Glacier Revenant": [("wsq_glacier_relic", "Glacier-Pressed Relic", "Something the glacier ground up and spat "
                          "out: a buckle, a blade, a stone with carving on it. Krank buys them all.")],
    "Mazthoril Drake": [("wsq_drake_scale", "Blue Drake Scale", "A blue scale the size of a dinner plate, so cold it "
                         "frosts your gloves.")],
    "Moraine Stone Elemental": [("wsq_gold_stone", "Gold-Flecked Stone", "A fist of moraine rock with bright flecks "
                                 "of gold caught in it. Bud would call it colour.")],
    "Winterfall Ursa": [("wsq_rot_sample", "Rot Sample", "A sealed jar holding a scraping of the rot from a Winterfall "
                         "ursa's hide. It's darker than it was when you scraped it.")],
    "Darkwhisper Felguard": [("wsq_fel_ichor", "Fel Ichor", "A flask of the green blood that runs in a felguard. It "
                              "eats at the cork.")],
    "Darkwhisper Imp": [("wsq_imp_goods", "Imp-Stolen Goods", "A bundle of things an imp carried out of somebody's "
                         "pack: a spoon, a pocket watch, half a sandwich, a customs stamp.")],
}
#: the golden "!": a dropped item that starts its own quest
STARTER_DROPS = {
    "Lingering Highborne": [("wsq_highborne_locket", "A Highborne Locket", "A silver locket with a lock of white hair "
                             "inside, and a name in old Darnassian round the rim. It's addressed, in a fine hand, to "
                             "someone in Nighthaven.", 0.08)],
    "Winterfall Rot-Tender": [("wsq_bark_letter", "A Letter in Bark", "A strip of birch bark scratched with Furbolg "
                               "signs. The last of them is the Timbermaw's mark, scratched out.", 0.10)],
    "Mazthoril Dragonspawn": [("wsq_egg_shard", "A Frozen Eggshell Shard", "A curved blue shard of dragon eggshell, "
                               "thick as a shield and frozen right through.", 0.08)],
    "Darkwhisper Felguard": [("wsq_ward_stone", "A Broken Ward-Stone", "A palm-sized chip of grey stone with a "
                              "Watcher's ward cut into it. The ward still flickers, weakly.", 0.06)],
}
STARTER_IDS = {"wsq_highborne_locket": "wq_a_highborne_locket", "wsq_bark_letter": "wq_a_letter_in_bark",
               "wsq_egg_shard": "wq_a_frozen_eggshell", "wsq_ward_stone": "wq_a_broken_ward_stone"}
FACTION_BY_STARTER = {"wq_a_highborne_locket": "cenarion_circle", "wq_a_letter_in_bark": "timbermaw_hold",
                      "wq_a_frozen_eggshell": "everlook", "wq_a_broken_ward_stone": "everlook"}

_cyc = [151]


def _fits(r, prefix, lo, hi):
    import build_winterspring_quests as B
    q = dict(quest_id="probe", objectives=[{"type": "kill"}], level_min=lo, level_max=hi, _prefix=prefix, _rewards=r)
    return not B.author_rewards(q, set())[3]


def R(prefix=None, lo=None, hi=None):
    """The next reward triple off the shared cycle (tools/moonglade_quests.CYCLE), past any that fails the item audit."""
    r = None
    for _ in range(len(CYCLE)):
        r = list(CYCLE[_cyc[0] % len(CYCLE)])
        _cyc[0] += 1
        if prefix is None or _fits(r, prefix, lo, hi):
            return r
    return r


def Q(qid, title, giver, lo, hi, prefix, desc, objs, accept, done, nxt=None, zone=EV, rewards=None, **engine):
    q = dict(quest_id=qid, title=title, giver_npc_id=giver, zone=zone, level_min=lo, level_max=hi,
             description=desc, objectives=objs, accept_text=accept, turn_in_text=done, next_quest_id=nxt,
             _prefix=prefix, _rewards=rewards or R(prefix, lo, hi))
    q.update({kk: vv for kk, vv in engine.items() if vv})
    return q
