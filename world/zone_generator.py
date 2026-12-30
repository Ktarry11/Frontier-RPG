"""Every map in the game: which module builds each one, the passes that run over all of them, and the saved world."""


class ZoneGenerator:
    """Two ways of making sure a place can be walked to. The maps themselves are built by tools/handbuilt_*.py."""

    @staticmethod
    def _carve_path(zone, x0, y0, x1, y1, width=2, base="dirt"):
        """A corridor you can always walk down, from one point to the other, cleared square across the way it's going."""
        x, y = x0, y0
        guard = 0
        while (x, y) != (x1, y1) and guard < 4000:
            guard += 1
            # Determine current travel direction so the clear-width
            # applies PERPENDICULAR to it (a real line), not as a
            # blind square in both axes regardless of direction.
            going_horizontal = abs(x1 - x) >= abs(y1 - y) and x != x1
            for w in range(-width, width + 1):
                if going_horizontal:
                    nx, ny = x, y + w
                else:
                    nx, ny = x + w, y
                if 0 <= nx < zone.width and 0 <= ny < zone.height:
                    # Replace any non-walkable base (water, lava, and
                    # structural tiles like "wood") - clearing only the
                    # collision layer isn't enough, since is_walkable()
                    # also consults the base tile type.
                    from world.tiles import is_walkable as _walk
                    if not _walk(zone.base_layer[ny][nx]):
                        zone.set_tile(nx, ny, base, "base")
                    zone.collision_layer[ny][nx] = None
            # Step toward the target, favouring the longer axis first.
            if going_horizontal:
                x += 1 if x1 > x else -1
            elif y != y1:
                y += 1 if y1 > y else -1
            elif x != x1:
                x += 1 if x1 > x else -1

    @staticmethod
    def _carve_landing(zone, px, py, radius=2):
        """Ground you can stand on round a portal, whatever was put there before it."""
        for dy in range(-radius, radius + 1):
            for dx in range(-radius, radius + 1):
                x, y = px + dx, py + dy
                if 0 <= x < zone.width and 0 <= y < zone.height:
                    from world.tiles import is_walkable as _walk
                    if not _walk(zone.base_layer[y][x]):
                        zone.set_tile(x, y, "dirt", "base")
                    zone.collision_layer[y][x] = None


def _firstlight_spire(mod):
    """Firstlight Spire, with its light: a gold bloom off the spire and a few motes in the air
    (docs/archive/environment_effects_art_prompts.md)."""
    z = mod.generate_firstlight_spire()
    z.light = {"layer": "light_sun_bloom", "strength": 0.32, "breathe": 0.15}
    z.particles = {"sprites": ["p_mote_holy", "p_leaf_aspen", "p_leaf_maple"], "count": 8, "size": 0.45,
                   "fall": 16, "wind": 8, "sway": 18, "spin": 40}
    return z


# ---------------------------------------------------------------------------------------------- the saved world
# Kyle, 21 Nov 2026: startup went from about a minute to three, because every launch built all 247 maps from scratch
# (about 100 seconds on this machine; 87 the day before, the difference being the 23 new maps). The world is now built
# once and saved to .cache/; the next launch loads the saved copy in a few seconds. It's rebuilt only when something
# that builds it changes: any .py file in world/ or tools/, any game data file, any tile art, or this module. The key
# is each such file's path, size and modified time, checked again after a build so a file the build itself writes
# doesn't force a rebuild on every launch. FRONTIER_NO_ZONE_CACHE=1 builds fresh and saves nothing.
# 23 Dec 2026: when it IS rebuilt, each map that hasn't changed is read back from its own saved copy (world/map_cache.py).
import os as _os
from pathlib import Path as _Path

_ROOT = _Path(__file__).resolve().parent.parent
_CACHE_DIR = _ROOT / ".cache"
_CACHE_VERSION = 1
#: what the world is built from; data/saves holds the player's own files and never counts
_KEY_DIRS = (("world", (".py",)), ("tools", (".py",)), ("data", (".json",)), ("assets/tiles", None))
_KEY_SKIP = ("data/saves", "data/_saves_qa_backup", "tools/building_sheets")


def _world_key():
    import hashlib
    h = hashlib.sha1(f"v{_CACHE_VERSION}".encode())
    for top in ("config.py",):
        st = (_ROOT / top).stat()
        h.update(f"{top}|{st.st_size}|{st.st_mtime_ns}".encode())
    for rel, exts in _KEY_DIRS:
        base = _ROOT / rel
        for dirpath, dirnames, filenames in _os.walk(base):
            rd = _os.path.relpath(dirpath, _ROOT).replace(_os.sep, "/")
            if rd.startswith(_KEY_SKIP) or "__pycache__" in rd:
                dirnames[:] = []
                continue
            dirnames.sort()
            for fn in sorted(filenames):
                if exts and not fn.endswith(exts):
                    continue
                try:
                    st = _os.stat(_os.path.join(dirpath, fn))
                except OSError:
                    continue
                h.update(f"{rd}/{fn}|{st.st_size}|{st.st_mtime_ns}".encode())
    return h.hexdigest()[:16]


def _load_saved_world(key):
    import pickle
    import zlib
    path = _CACHE_DIR / f"world_{key}.pkl.z"
    if not path.exists():
        return None
    import gc
    was = gc.isenabled()
    gc.disable()                                # see world/ready_world.load: the collector was half the load
    try:
        return pickle.loads(zlib.decompress(path.read_bytes()))
    except Exception as e:                      # a half-written or old file: build fresh instead
        print(f"[world] saved world unreadable ({e}); building fresh")
        return None
    finally:
        if was:
            gc.enable()


def _save_world(key, zones):
    import pickle
    import zlib
    try:
        _CACHE_DIR.mkdir(exist_ok=True)
        tmp = _CACHE_DIR / f"world_{key}.tmp"
        tmp.write_bytes(zlib.compress(pickle.dumps(zones, protocol=5), 1))
        for old in _CACHE_DIR.glob("world_*.pkl.z"):
            old.unlink()
        tmp.replace(_CACHE_DIR / f"world_{key}.pkl.z")
    except Exception as e:
        print(f"[world] couldn't save the built world ({e}); the next launch will build it again")


# ONLY WHAT THE BUILD READS (Kyle, 4 Dec 2026: "Can you check initial frontier load time please?"). The key above
# watched every .py in tools/ and every data file, so a new quest, a callboard notice or a balance number rebuilt all
# the maps on the next launch: about two minutes, after nearly every update. A fresh build now writes down what it
# actually read (the project's own modules it ran, and every data file it opened) to .cache/world_deps.json, and
# the next launch keys on those files and the tile art alone. No list yet, or an unreadable one: the old wide key.
_DEPS_PATH = _CACHE_DIR / "world_deps.json"
#: modules that are the game's screens and state, not the world: loaded before the build, never read by it (the zone
#: manager and its ready-world cache run after the build, and key on their own files: world/ready_world.py)
_DEPS_SKIP_MODS = ("ui.", "core.", "world.ready_world", "world.zone_manager")
#: data folders no map is built from: quests, gear, factions, balance, talk, classes and the trades
_DEPS_SKIP_DATA = tuple(f"data/{d}" for d in (
    "saves", "_saves_qa_backup", "quests", "items", "factions", "atlas", "balance", "banter", "abilities", "talents",
    "training", "races", "reference", "migrations", "collection", "consumables", "loot", "crafting", "professions",
    "blacksmithing", "leatherworking", "enchanting", "jewelcrafting", "runecrafting"))


def _deps_key():
    import hashlib
    import json as _json
    try:
        deps = _json.loads(_DEPS_PATH.read_text(encoding="utf-8"))
        if deps.get("version") != _CACHE_VERSION or not deps.get("files"):
            return None
    except Exception:
        return None
    h = hashlib.sha1(f"deps-v{_CACHE_VERSION}".encode())
    for rel in ["config.py", "world/zone_generator.py"] + sorted(deps["files"]):
        try:
            st = (_ROOT / rel).stat()
        except OSError:
            return None                          # a file the build read is gone: build again
        h.update(f"{rel}|{st.st_size}|{st.st_mtime_ns}".encode())
    # The data the build might have read before the recording started (a table loaded and kept earlier in the
    # launch) still counts: every data file, except the folders that are plainly not maps.
    for top, exts in (("data", (".json",)), ("assets/tiles", None)):
        for dirpath, dirnames, filenames in _os.walk(_ROOT / top):
            rd = _os.path.relpath(dirpath, _ROOT).replace(_os.sep, "/")
            if rd.startswith(_DEPS_SKIP_DATA) or "__pycache__" in rd:
                dirnames[:] = []
                continue
            dirnames.sort()
            for fn in sorted(filenames):
                if exts and not fn.endswith(exts):
                    continue
                try:
                    st = _os.stat(_os.path.join(dirpath, fn))
                except OSError:
                    continue
                h.update(f"{rd}/{fn}|{st.st_size}|{st.st_mtime_ns}".encode())
    return "d" + h.hexdigest()[:15]


def _build_recording_deps():
    """_build_all_zones, writing down every project file it opens and every project module it has loaded."""
    import builtins
    import io
    import json as _json
    import sys as _sys
    opened = set()
    root = str(_ROOT)
    real_open, real_io_open = builtins.open, io.open

    def _note(f):
        try:
            p = _os.path.abspath(_os.fspath(f))
        except TypeError:
            return
        if p.startswith(root) and "/.cache/" not in p and "/data/saves" not in p:
            opened.add(_os.path.relpath(p, root).replace(_os.sep, "/"))

    def _open(file, *a, **k):
        _note(file)
        return real_open(file, *a, **k)

    def _io_open(file, *a, **k):
        _note(file)
        return real_io_open(file, *a, **k)

    builtins.open, io.open = _open, _io_open
    try:
        zones = _build_all_zones()
    finally:
        builtins.open, io.open = real_open, real_io_open
    for name, mod in list(_sys.modules.items()):
        f = getattr(mod, "__file__", None)
        if not f or name.startswith(_DEPS_SKIP_MODS):
            continue
        f = _os.path.abspath(f)
        if f.startswith(root) and f.endswith(".py"):
            opened.add(_os.path.relpath(f, root).replace(_os.sep, "/"))
    files = sorted(x for x in opened if not x.startswith("assets/tiles/") and (_ROOT / x).is_file())
    try:
        _CACHE_DIR.mkdir(exist_ok=True)
        _DEPS_PATH.write_text(_json.dumps({"version": _CACHE_VERSION, "files": files}, indent=0), encoding="utf-8")
    except Exception:
        pass
    return zones


#: True while a launch is building the world rather than loading it
BUILDING = False


def current_key():
    """The saved world's key as things stand, without loading it (world/ready_world.py keys on it)."""
    if _os.environ.get("FRONTIER_NO_ZONE_CACHE"):
        return None
    return _deps_key() or _world_key()


def create_all_zones():
    """Every map in the game: the saved copy when nothing that builds it has changed, otherwise built fresh and
    saved (see the note above)."""
    from world import packed_layers
    packed_layers.install()                 # any saved copy below can have its layers packed
    if _os.environ.get("FRONTIER_NO_ZONE_CACHE"):
        return _build_all_zones()
    key = _deps_key() or _world_key()
    zones = _load_saved_world(key)
    if zones is not None:
        return zones
    print("[world] building the world (this happens once after an update; later launches load it in seconds)")
    global BUILDING
    BUILDING = True                             # the loading screen says so (main.py)
    zones = _build_recording_deps()
    _save_world(_deps_key() or _world_key(), zones)
    return zones


def _build_all_zones():
    """Create all zones: starter + expanded world zones."""
    from tools.handbuilt_broodspiral import generate_the_broodspiral
    from tools.handbuilt_razorfen import generate_razorfen_kraul
    from tools.handbuilt_wailing import generate_wailing_caverns
    from tools.handbuilt_vot import generate_valley_of_trials as generate_valley_of_trials_handbuilt
    from tools.handbuilt_durotar import generate_durotar as generate_durotar_handbuilt
    from tools.handbuilt_echo_isles import generate_echo_isles as generate_echo_isles_handbuilt
    from tools.handbuilt_central_barrens import generate_central_barrens as generate_central_barrens_handbuilt
    from tools.handbuilt_southern_barrens import generate_southern_barrens as generate_southern_barrens_handbuilt
    from tools.handbuilt_northern_barrens import generate_northern_barrens as generate_northern_barrens_handbuilt
    from tools.handbuilt_serenas_hollow import generate_serenas_hollow as generate_serenas_hollow_handbuilt
    from tools.handbuilt_crossroads import generate_crossroads as generate_crossroads_handbuilt
    from tools.handbuilt_camp_taurajo import generate_camp_taurajo as generate_camp_taurajo_handbuilt
    from tools.handbuilt_ratchet import generate_ratchet as generate_ratchet_handbuilt
    from tools import handbuilt_durotar_caves as dcaves      # the Sunken Grotto of the Deep
    from tools import handbuilt_first_caves as first_caves   # Durotar's, Deathknell's and the Echo Isles' caves
    from tools import handbuilt_last_caves as last_caves
    from tools import handbuilt_deep_caves as deep_caves     # the thirteen from the Barrows to the Frostward Descent
    from tools import handbuilt_razor_hill as dcaves_razor
    from tools import handbuilt_orgrimmar as dorg
    from tools import handbuilt_zeppelin_tower as dzep
    from tools import handbuilt_undercity as duc
    from tools import handbuilt_plague_depths as dpd
    from tools import handbuilt_silverpine_north as dspn
    from tools import handbuilt_silverpine_south as dsps
    from tools import handbuilt_sepulcher as dsep
    from tools import handbuilt_widows_lair as dwl
    from tools import handbuilt_ambermill_tower as dat
    from tools import handbuilt_shadowfang_keep as dsfk
    from tools import handbuilt_fenris_isle as dfen
    from tools import handbuilt_bloodmoon_village as dbmv
    from tools import handbuilt_hillsbrad_east as dhbe
    from tools import handbuilt_hillsbrad_west as dhbw
    from tools import handbuilt_tarren_mill as dtm
    from tools import handbuilt_southshore as dss
    from tools import handbuilt_timbermaw_tunnel as dtmt
    from tools import handbuilt_azshara_west as daw
    from tools import handbuilt_azshara_central as dac
    from tools import handbuilt_azshara_east as dae
    from tools import handbuilt_talrendis_landing as dtl
    from tools import handbuilt_dawnhaven_amberleaf as ddha
    from tools import handbuilt_dawnhaven_duskfall as ddhd
    from tools import handbuilt_dawnhaven_dawnrest as ddhr
    from tools import handbuilt_firstlight_spire as dfls
    from tools import handbuilt_deadwind_west as ddww
    from tools import handbuilt_winterspring_west as dwsw
    from tools import handbuilt_wetlands_north as dwln
    from tools import handbuilt_menethil_harbor as dmen
    from tools import handbuilt_wetlands_south as dwls
    from tools import handbuilt_badlands_north as dbln
    from tools import handbuilt_desolace_north as ddn
    from tools import handbuilt_desolace_middle as ddm
    from tools import handbuilt_shadowprey_village as dspv
    from tools import handbuilt_desolace_south as ddsth
    from tools import handbuilt_kargath as dkar
    from tools import handbuilt_badlands_south as dbls
    from tools import handbuilt_gorge_rim as dsgr
    from tools import handbuilt_thorium_point as dthp
    from tools import handbuilt_pearlwatch as dpw
    from tools import handbuilt_sea_pearl_lagoon as dspl
    from tools import handbuilt_sea_outer_reef as dsor
    from tools import handbuilt_sea_sunlit_canopy as dssc
    from tools import handbuilt_sea_kelp_halls as dskh
    from tools import handbuilt_sea_holdfasts as dsho
    from tools import handbuilt_sea_reef_wall as dsrw
    from tools import handbuilt_sea_coral_gardens as dscg
    from tools import handbuilt_sea_brine_marches as dsbm
    from tools import handbuilt_sea_glow_plains as dsgp
    from tools import handbuilt_sea_lantern_trench as dslt
    from tools import handbuilt_sea_bellmoor as dsbl
    from tools import handbuilt_sea_tidelight as dstl
    from tools import handbuilt_sea_lastglow as dslg
    from tools import handbuilt_sea_white_reef as dswr            # the sea's hidden maps (world/hidden_zones.py)
    from tools import handbuilt_sea_bakunawa_cradle as dsbc
    from tools import handbuilt_sea_ryugu_ruin as dsrr
    from tools import handbuilt_sea_taniwha_deep as dstd
    from tools import handbuilt_sea_challenger_deep as dscd
    from tools import handbuilt_the_cauldron as dcau
    from tools import handbuilt_east_steppes as dbse
    from tools import handbuilt_flame_crest as dflc
    from tools import handbuilt_west_steppes as dbsw
    from tools import handbuilt_the_scorch as dbsc
    from tools import handbuilt_winterspring_east as dwse
    from tools import handbuilt_winterspring_north as dwsn
    from tools import handbuilt_winterspring_south as dwss
    from tools import handbuilt_everlook as dever
    from tools import handbuilt_deadwind_east as ddwe
    from tools import handbuilt_ariden_watch as daw_watch
    from tools import handbuilt_moonglade as dmg
    from tools import handbuilt_worldtree_rootwater_isle as dwrw   # THE WORLD TREE (docs/worldtree_brief.md, 19 Nov 2026)
    from tools import handbuilt_worldtree_lower_boughs as dwlb
    from tools import handbuilt_worldtree_great_settlement as dwgs
    from tools.handbuilt_knothollow import generate_knothollow
    from tools import handbuilt_worldtree_middle_boughs as dwmb
    from tools.handbuilt_shriekhollow import generate_shriekhollow
    from tools import handbuilt_worldtree_upper_boughs as dwub
    from tools.handbuilt_stormsplit import generate_stormsplit
    from tools.handbuilt_golem_vault import generate_golem_vault
    from tools.handbuilt_storm_well import generate_storm_well
    from tools.handbuilt_keel import generate_keel
    from tools.handbuilt_hearthdeep import generate_hearthdeep
    from tools.handbuilt_wellspring import generate_wellspring
    from tools.handbuilt_hollow_engine import generate_hollow_engine
    from tools import handbuilt_worldtree_cloudbreak as dwcb
    from tools import handbuilt_worldtree_sunward_crown as dwsc
    from tools import handbuilt_worldtree_lenswatch as dwlw
    from tools import handbuilt_worldtree_spearhold as dwsh
    from tools import handbuilt_worldtree_mossroof as dwmr
    from tools import handbuilt_worldtree_heartwatch as dwhw
    from tools import handbuilt_worldtree_highrest as dwhi
    from tools import handbuilt_worldtree_celestial_expanse as dwce
    from tools import handbuilt_worldtree_halcyon_rest as dwhr
    from tools import handbuilt_caelora_white_expanse as cawe
    from tools import handbuilt_caelora_lumen_reach as calr
    from tools import handbuilt_caelora_shattered_reaches as casr
    from tools import handbuilt_caelora_anchorhold as caah
    from tools import handbuilt_caelora_gilded_canopy as cagc
    from tools import handbuilt_caelora_loftwood as calw
    from tools import handbuilt_caelora_lenswold as calz
    from tools import handbuilt_caelora_lowstair as cals
    from tools import handbuilt_caelora_coffer_ring as cacr
    from tools import handbuilt_caelora_shardcut_north as casn
    from tools import handbuilt_caelora_low_hoist as calh
    from tools import handbuilt_caelora_shardcut_south as cass
    from tools import handbuilt_caelora_crownlands as cacl
    from tools import handbuilt_caelora_tilting_fields as catf
    from tools import handbuilt_caelora_rootdark as card
    from tools import handbuilt_caelora_stonefallen as casf
    from tools import handbuilt_caelora_kindlewatch as cakw
    from tools import handbuilt_caelora_stormbelt as casb
    from tools import handbuilt_caelora_veyrward_march as cavm
    from tools import handbuilt_caelora_wardenrise as cawr
    from tools import handbuilt_caelora_drydock_reach as cadr
    from tools import handbuilt_caelora_ribhold as carb
    from tools import handbuilt_caelora_rodhaven as carh
    from tools import handbuilt_caelora_lanternhang as calh_t
    from tools import handbuilt_caelora_bracewell as cabw
    from tools import handbuilt_caelora_ardenhall as caad
    from tools import handbuilt_worldtree_keelstone as dwkl
    from tools import handbuilt_worldtree_dawnspear_wreck as dwdw
    from tools import handbuilt_worldtree_lastlight as dwll
    from tools import handbuilt_worldtree_anchorfields as dwaf
    from tools import handbuilt_worldtree_aurelion as dwau
    from tools import handbuilt_worldtree_ascendant_bastions as dwab
    from tools import handbuilt_worldtree_fading_firmament as dwff
    from tools import handbuilt_ungoro_basin as dugb           # UN'GORO CRATER (docs/ungoro_brief.md, 21 Dec 2026)
    from tools import handbuilt_ungoro_run as dugr
    from tools import handbuilt_marshals_refuge as dmrf
    from tools import handbuilt_ungoro_understory as dugu
    from tools import handbuilt_ungoro_ridge as dugf
    from tools import handbuilt_caverns_lodge as dcl            # THE CAVERNS OF TIME (docs/caverns_of_time_brief.md, 23 Dec 2026)
    from tools import handbuilt_caverns_shore as dcs, handbuilt_caverns_hills as dch
    from tools import handbuilt_caverns_lantern as dcn, handbuilt_caverns_moonroad as dcm, handbuilt_caverns_quiet as dcq
    from tools import handbuilt_caverns_stopped as dcst, handbuilt_caverns_burning as dcb, handbuilt_caverns_grown as dcg
    from tools import handbuilt_caverns_under as dcu, handbuilt_caverns_redcourt as dcr
    from tools import handbuilt_caverns_firstfire as dcff, handbuilt_caverns_lanternwake as dclm, handbuilt_caverns_openshop as dcos       # its three towns
    from tools import handbuilt_silithus_east as dsie          # SILITHUS (docs/silithus_brief.md, 22 Dec 2026)
    from tools import handbuilt_cenarion_hold as dchd
    from tools import handbuilt_silithus_south as dsis
    from tools import handbuilt_silithus_west as dsiw
    from tools import handbuilt_feralas_high_wilderness as dfhw   # FERALAS (docs/feralas_brief.md, 19 Nov 2026)
    from tools import handbuilt_feralas_forgotten_coast as dffc
    from tools import handbuilt_feralas_twin_colossals as dftc
    from tools import handbuilt_camp_mojache as dcmj
    from tools import handbuilt_eclipsed_taurajo as dect     # MULGORE (docs/mulgore_brief.md, 30 Nov 2026)
    from tools import handbuilt_mulgore_quillboar_ground as dmqg
    from tools import handbuilt_mulgore_narache as dmna       # Mulgore Act 3 (docs/mulgore_act3_plan.md)
    from tools import handbuilt_mulgore_bloodhoof as dmbh     # Mulgore Act 4 (docs/mulgore_act4_plan.md)
    from tools import handbuilt_mulgore_west as dmwe          # Mulgore Act 6 (docs/mulgore_act6_plan.md)
    from tools import handbuilt_mulgore_north as dmno         # Mulgore Act 7 (docs/mulgore_act7_plan.md)
    from tools import handbuilt_feathermoon_stronghold as dfms
    from tools.handbuilt_zukkash_hive import generate_zukkash_hive
    from tools import handbuilt_timbermaw_hold as dth
    from tools import handbuilt_hammerfall as dhf
    from tools import handbuilt_saltspur_landing as dssl
    # ===== TEMPEST ISLE - the last content hole, 52-58, reached by boat from Saltspur =====
    from tools import handbuilt_tempest_shallows as dtsh
    from tools import handbuilt_ashen_reach as dare2
    from tools import handbuilt_cinderwharf as dcw
    from tools import handbuilt_khaz_varun as dkv
    from tools import handbuilt_emberdeep as ded
    from tools import handbuilt_underdark as dud
    from tools import handbuilt_kaels_bastion as dkb
    from tools import handbuilt_deep_bloom as ddb
    from tools import handbuilt_azurelode as dazl
    from tools import handbuilt_durnholde as ddur
    from tools import handbuilt_dun_garok as dgar
    from tools import handbuilt_shadowpine_altar as dsa
    from tools import handbuilt_aspen_wilderness as dasp
    from tools import handbuilt_southern_needles as dsn
    from tools import handbuilt_rocky_pass as drp
    from tools import handbuilt_shimmering_flats as dsf
    from tools import handbuilt_saltwheel as dswl
    from tools import handbuilt_northern_tanaris as dnt
    from tools import handbuilt_steamwheedle_port as dstw
    from tools import handbuilt_fourth_peg as dfpeg
    from tools import handbuilt_abyssal_sands as dabs
    from tools import handbuilt_black_strand as dstrand
    from tools import handbuilt_royal_hive as droyal
    from tools import handbuilt_jaedenar as djae
    from tools import handbuilt_onyxhollow as donyx
    from tools import handbuilt_glittervein as dgv
    from tools import handbuilt_mother_vein as dmv
    from tools import handbuilt_cistern as dcis   # NOT dc - that is a dungeon alias
    from tools import handbuilt_wpl_south as dwpls   # the Plaguelands (docs/plaguelands_design.md)
    from tools import handbuilt_scarlet_monastery as dsm   # the Scarlet Monastery, grounds and four wings
    from tools import handbuilt_wpl_north as dwpln
    from tools import handbuilt_epl_west as deplw
    from tools import handbuilt_epl_east as deple
    from tools import handbuilt_scholomance as dscholo
    from tools import handbuilt_stratholme as dstrat
    from tools import handbuilt_hearthglen as dhearth
    from tools import handbuilt_bulwark as dbulwark
    from tools import handbuilt_pale_watch as dpalewatch
    from tools import handbuilt_lights_hope as dlightshope
    from tools import handbuilt_lashings as dlash
    from tools import handbuilt_return_voyage as drv
    from tools import handbuilt_bloodsail_raider as dbr
    from tools import handbuilt_bloodsail_galleon as dbg
    from tools import handbuilt_freewind_post as dfw
    # ===== ARATHI HIGHLANDS - three zones laid across the game's two content troughs =====
    from tools import handbuilt_arathi_west as darw
    from tools import handbuilt_arathi_central as darc
    from tools import handbuilt_arathi_east as dare
    from tools import handbuilt_arathi_caves as darcv
    from tools import handbuilt_stromgarde_keep as dstro
    from tools import handbuilt_drywhisker_deeps as ddry
    from tools import handbuilt_deathknell as ddk
    from tools.handbuilt_western_tirisfal import generate_western_tirisfal as generate_western_tirisfal_handbuilt
    from tools.handbuilt_eastern_tirisfal import generate_eastern_tirisfal as generate_eastern_tirisfal_handbuilt
    from tools.handbuilt_brill import generate_brill as generate_brill_handbuilt
    from tools import handbuilt_scourge_cave as hscourge
    from tools.handbuilt_blackfathom_deeps import generate_blackfathom_deeps
    from tools.handbuilt_ragefire_chasm import generate_ragefire_chasm
    from tools.handbuilt_ashenvale_west import generate_ashenvale_west
    from tools.handbuilt_ashenvale_east import generate_ashenvale_east
    from tools.handbuilt_felwood_south import generate_felwood_south
    from tools.handbuilt_stonetalon_east import generate_stonetalon_east
    from tools.handbuilt_sun_rock_retreat import generate_sun_rock_retreat
    from tools.handbuilt_stonetalon_west import generate_stonetalon_west
    from tools.handbuilt_emerald_sanctuary import generate_emerald_sanctuary
    from tools.handbuilt_felwood_north import generate_felwood_north
    from tools.handbuilt_astranaar import generate_astranaar as generate_astranaar_handbuilt
    from tools.handbuilt_splintertree import generate_splintertree as generate_splintertree_handbuilt
    from tools.handbuilt_zoram import generate_zoram as generate_zoram_handbuilt
    
    # each map's own saved copy, if nothing it's made from has changed (world/map_cache.py)
    from world.map_cache import MapCache
    _map = MapCache()
    zones = {
        # ===== ORIGINAL STARTER ZONES (unchanged) =====
        "Valley of Trials": _map("Valley of Trials", lambda: generate_valley_of_trials_handbuilt()),  # hand-built (tools/handbuilt_vot.py)
        "Durotar": _map("Durotar", lambda: generate_durotar_handbuilt()),  # hand-built (tools/handbuilt_durotar.py)
        "Razor Hill": _map("Razor Hill", lambda: dcaves_razor.generate_razor_hill()),  # hand-built (tools/handbuilt_razor_hill.py)
        "Echo Isles": _map("Echo Isles", lambda: generate_echo_isles_handbuilt()),  # hand-built (tools/handbuilt_echo_isles.py)
        "Ratchet": _map("Ratchet", lambda: generate_ratchet_handbuilt()),  # hand-built (tools/handbuilt_ratchet.py)
        "Orgrimmar": _map("Orgrimmar", lambda: dorg.generate_orgrimmar()),  # hand-built (tools/handbuilt_orgrimmar.py)
        "Zeppelin Tower": _map("Zeppelin Tower", lambda: dzep.generate("Zeppelin Tower")),  # hand-built cross (tools/handbuilt_zeppelin_tower.py)
        "Undercity Zeppelin Tower": _map("Undercity Zeppelin Tower", lambda: dzep.generate("Undercity Zeppelin Tower")),  # its Tirisfal twin
        
        # ===== TIRISFAL SPLIT (3 zones from 1) + UNDERCITY =====
        "Deathknell": _map("Deathknell", lambda: ddk.generate_deathknell()),  # hand-built (tools/handbuilt_deathknell.py)
        "Eastern Tirisfal": _map("Eastern Tirisfal", lambda: generate_eastern_tirisfal_handbuilt()),  # hand-built (tools/handbuilt_eastern_tirisfal.py)
        "Western Tirisfal": _map("Western Tirisfal", lambda: generate_western_tirisfal_handbuilt()),  # hand-built (tools/handbuilt_western_tirisfal.py)
        "Undercity": _map("Undercity", lambda: duc.generate_undercity()),  # hand-built wheel city (tools/handbuilt_undercity.py)
        
        # ===== BARRENS SPLIT (3 zones from 1) =====
        "Northern Barrens": _map("Northern Barrens", lambda: generate_northern_barrens_handbuilt()),  # hand-built (tools/handbuilt_northern_barrens.py)
        "Central Barrens": _map("Central Barrens", lambda: generate_central_barrens_handbuilt()),  # hand-built (tools/handbuilt_central_barrens.py)
        "Crossroads": _map("Crossroads", lambda: generate_crossroads_handbuilt()),  # hand-built (tools/handbuilt_crossroads.py)
        "Southern Barrens": _map("Southern Barrens", lambda: generate_southern_barrens_handbuilt()),  # hand-built (tools/handbuilt_southern_barrens.py)
        "Camp Taurajo": _map("Camp Taurajo", lambda: generate_camp_taurajo_handbuilt()),  # hand-built (tools/handbuilt_camp_taurajo.py)
        
        # ===== ASHENVALE SPLIT (2 zones) =====
        "Ashenvale West": _map("Ashenvale West", lambda: generate_ashenvale_west()),
        "Ashenvale East": _map("Ashenvale East", lambda: generate_ashenvale_east()),
        "Astranaar": _map("Astranaar", lambda: generate_astranaar_handbuilt()),  # hand-built (tools/handbuilt_astranaar.py)
        "Zoram Strand": _map("Zoram Strand", lambda: generate_zoram_handbuilt()),  # hand-built (tools/handbuilt_zoram.py)
        "Splintertree Post": _map("Splintertree Post", lambda: generate_splintertree_handbuilt()),  # hand-built (tools/handbuilt_splintertree.py)
        # ===== FELWOOD (51-55, claude/felwood_brief.md): north of Ashenvale East =====
        "South Felwood": _map("South Felwood", lambda: generate_felwood_south()),  # hand-built (tools/handbuilt_felwood_south.py)
        # ===== STONETALON (26-32, docs/stonetalon_brief.md): between Ashenvale and the Barrens =====
        "Stonetalon East": _map("Stonetalon East", lambda: generate_stonetalon_east()),  # hand-built (tools/handbuilt_stonetalon_east.py)
        "Sun Rock Retreat": _map("Sun Rock Retreat", lambda: generate_sun_rock_retreat()),  # Stonetalon's town (tools/handbuilt_sun_rock_retreat.py)
        "Stonetalon West": _map("Stonetalon West", lambda: generate_stonetalon_west()),  # hand-built (tools/handbuilt_stonetalon_west.py)
        "Emerald Sanctuary": _map("Emerald Sanctuary", lambda: generate_emerald_sanctuary()),  # the Emerald Reclamation's town (tools/handbuilt_emerald_sanctuary.py)
        "North Felwood": _map("North Felwood", lambda: generate_felwood_north()),  # the demon wastes, 53-55 (tools/handbuilt_felwood_north.py)
        # The Shadow Council's hold on North Felwood's west wall. 52-55, eight bosses, the T0 hands.
        "Jaedenar": _map("Jaedenar", lambda: djae.generate_jaedenar()),
        
        # ===== SILVERPINE SPLIT (2 zones) =====
        "Silverpine North": _map("Silverpine North", lambda: dspn.generate_silverpine_north()),  # hand-built pine woods (tools/handbuilt_silverpine_north.py)
        "Silverpine South": _map("Silverpine South", lambda: dsps.generate_silverpine_south()),  # hand-built (tools/handbuilt_silverpine_south.py)
        "The Sepulcher": _map("The Sepulcher", lambda: dsep.generate_the_sepulcher()),  # hand-built (tools/handbuilt_sepulcher.py)
        
        # ===== BRILL (standalone town, was baked into Western Tirisfal) =====
        "Brill": _map("Brill", lambda: generate_brill_handbuilt()),  # hand-built (tools/handbuilt_brill.py)
        
        # ===== FENRIS ISLE (new zone) =====
        "Fenris Isle": _map("Fenris Isle", lambda: dfen.generate_fenris_isle()),  # hand-built island (tools/handbuilt_fenris_isle.py)
        # Kyle, 17 Nov 2026: "make Bloodmoon village into a tiny hub? Actual map - but small and seperate"
        "Bloodmoon Village": _map("Bloodmoon Village", lambda: dbmv.generate_bloodmoon_village()),  # tools/handbuilt_bloodmoon_village.py

        # ===== HILLSBRAD SPLIT (2 zones) - the first GREEN country after the blight =====
        "Eastern Hillsbrad": _map("Eastern Hillsbrad", lambda: dhbe.generate_hillsbrad_east()),  # hand-built (tools/handbuilt_hillsbrad_east.py)
        "Western Hillsbrad": _map("Western Hillsbrad", lambda: dhbw.generate_hillsbrad_west()),  # hand-built (tools/handbuilt_hillsbrad_west.py)
        "Tarren Mill": _map("Tarren Mill", lambda: dtm.generate_tarren_mill()),  # hand-built mill town (tools/handbuilt_tarren_mill.py)
        # Kyle, 17 Nov 2026: "lets just make southshore an actual town at this point."
        "Southshore": _map("Southshore", lambda: dss.generate_southshore()),  # the Alliance harbour town (tools/handbuilt_southshore.py)
        # Kyle, 17 Nov 2026: "timbermaw is a tunnel bro!" - the Timbermaw's tunnel above North Felwood, no mobs. The
        # Hold itself is in Azshara and comes with it; the tunnel's Winterspring and Moonglade ends are shut till then.
        "Timbermaw Tunnel": _map("Timbermaw Tunnel", lambda: dtmt.generate_timbermaw_tunnel()),  # tools/handbuilt_timbermaw_tunnel.py
        # ===== AZSHARA (52-59, docs/azshara_brief.md, 17 Nov 2026): Zin-Azshari is rising =====
        "West Azshara": _map("West Azshara", lambda: daw.generate_azshara_west()),            # tools/handbuilt_azshara_west.py
        "Talrendis Landing": _map("Talrendis Landing", lambda: dtl.generate_talrendis_landing()),  # the Horde's salvage camp, its own map
        "Timbermaw Hold": _map("Timbermaw Hold", lambda: dth.generate_timbermaw_hold()),        # the Timbermaw's caldera city, off the Ursolan pass
        "Central Azshara": _map("Central Azshara", lambda: dac.generate_azshara_central()),      # tools/handbuilt_azshara_central.py, 54-57
        "East Azshara": _map("East Azshara", lambda: dae.generate_azshara_east()),            # tools/handbuilt_azshara_east.py, the coast, 56-59
        # ===== DAWNHAVEN (1-9, docs/dawnhaven_brief.md, 21 Nov 2026): the blood elves' isle off Azshara =====
        "Amberleaf Glade": _map("Amberleaf Glade", lambda: ddha.generate_amberleaf_glade()),     # tools/handbuilt_dawnhaven_amberleaf.py, 1-6
        "Duskfall Woods": _map("Duskfall Woods", lambda: ddhd.generate_duskfall_woods()),       # tools/handbuilt_dawnhaven_duskfall.py, 5-9
        "Dawnrest": _map("Dawnrest", lambda: ddhr.generate_dawnrest()),                   # the waystation town on the road in, 22 Nov 2026
        "Firstlight Spire": _map("Firstlight Spire", lambda: _firstlight_spire(dfls)),            # the Sunreach Conclave's town, its own map
        # ===== DEADWIND PASS (55-60, docs/deadwind_brief.md, 18 Nov 2026): the leylines tore, and the wheel came through
        "Deadwind West": _map("Deadwind West", lambda: ddww.generate_deadwind_west()),         # tools/handbuilt_deadwind_west.py, 55-57
        "Deadwind East": _map("Deadwind East", lambda: ddwe.generate_deadwind_east()),         # tools/handbuilt_deadwind_east.py, 56-58
        "Ariden's Watch": _map("Ariden's Watch", lambda: daw_watch.generate_ariden_watch()),    # the liquidators' camp, its own map
        # ===== WINTERSPRING (55-60, docs/winterspring_brief.md, 4 Dec 2026): four zones round one huge Everlook
        # ===== THE WETLANDS (30-37, claude/wetlands_plan.md, 8 Dec 2026): North, Menethil Harbor, South
        "Wetlands North": _map("Wetlands North", lambda: dwln.generate_wetlands_north()),       # tools/handbuilt_wetlands_north.py, 30-33
        "Menethil Harbor": _map("Menethil Harbor", lambda: dmen.generate_menethil_harbor()),     # the half-drowned harbour, the Wetlands' one town
        "Wetlands South": _map("Wetlands South", lambda: dwls.generate_wetlands_south()),       # tools/handbuilt_wetlands_south.py, the bayou, 33-37
        "The Lakkari Basin": _map("The Lakkari Basin", lambda: dugb.generate_ungoro_basin()),       # Un'Goro's north and east, 48-50
        "Marshal's Refuge": _map("Marshal's Refuge", lambda: dmrf.generate_marshals_refuge()),     # Un'Goro's one town, in under the north wall
        "The Terror Run": _map("The Terror Run", lambda: dugr.generate_ungoro_run()),            # its west, with Montana in it, 50-52
        "The Understory": _map("The Understory", lambda: dugu.generate_ungoro_understory()),     # the cavern under all of it, 53-55
        "Fire Plume Ridge": _map("Fire Plume Ridge", lambda: dugf.generate_ungoro_ridge()),        # the volcano and the hive, 52-54
        "The Long Lodge": _map("The Long Lodge", lambda: dcl.generate_caverns_lodge()),          # the Caverns' hub, under Tanaris (60)
        "First Fire": _map("First Fire", lambda: dcff.generate()),                               # the towns: the First Morning's,
        "Lanternwake": _map("Lanternwake", lambda: dclm.generate()),                             # the Night Before's
        "The Last Open Shop": _map("The Last Open Shop", lambda: dcos.generate()),               # and Old Orgrimmar's
        "The Unnamed Shore": _map("The Unnamed Shore", lambda: dcs.generate()),                  # the First Morning (60)
        "The Unfinished Hills": _map("The Unfinished Hills", lambda: dch.generate()),
        "The Lantern Provinces": _map("The Lantern Provinces", lambda: dcn.generate()),          # the Night Before (60)
        "The Moon Road": _map("The Moon Road", lambda: dcm.generate()),
        "The Quiet Azeroth": _map("The Quiet Azeroth", lambda: dcq.generate_caverns_quiet()),    # the world without us (60)
        "The Stopped Sea": _map("The Stopped Sea", lambda: dcst.generate()),                     # the last day there is (60)
        "The Long Burning": _map("The Long Burning", lambda: dcb.generate()),                    # the night that went the other way (60)
        "The Grown-Over City": _map("The Grown-Over City", lambda: dcg.generate()),              # Orgrimmar, two hundred years on (60)
        "Under the Drag": _map("Under the Drag", lambda: dcu.generate()),                        # and the city under that (60)
        "The Red Court": _map("The Red Court", lambda: dcr.generate()),                          # hers (60)
        "The Salt Road": _map("The Salt Road", lambda: dsie.generate_silithus_east()),          # Silithus's east, 55-57
        "Cenarion Hold": _map("Cenarion Hold", lambda: dchd.generate_cenarion_hold()),          # Silithus's hub, up on its rock
        "The Drowned Dunes": _map("The Drowned Dunes", lambda: dsis.generate_silithus_south()),     # the piece of the Sahara, 56-58
        "The Hivelands": _map("The Hivelands", lambda: dsiw.generate_silithus_west()),          # the hive's own country, 58-60
        "Desolace North": _map("Desolace North", lambda: ddn.generate_desolace_north()),         # tools/handbuilt_desolace_north.py, the Burning Road, 30-33
        "Desolace Middle": _map("Desolace Middle", lambda: ddm.generate_desolace_middle()),       # tools/handbuilt_desolace_middle.py, the Long Walk, 33-37
        "Desolace South": _map("Desolace South", lambda: ddsth.generate_desolace_south()),       # tools/handbuilt_desolace_south.py, the Sunken Coven, 37-40
        "Shadowprey Village": _map("Shadowprey Village", lambda: dspv.generate_shadowprey_village()),  # Desolace's one town, on the west coast
        "Badlands North": _map("Badlands North", lambda: dbln.generate_badlands_north()),       # tools/handbuilt_badlands_north.py, the doubled land, 35-41
        "Kargath": _map("Kargath", lambda: dkar.generate_kargath()),                     # the Horde's canyon town, the Badlands' one town
        "Thorium Point": _map("Thorium Point", lambda: dthp.generate_thorium_point()),         # the Thorium Brotherhood's town, the Gorge's one town
        "Pearlwatch": _map("Pearlwatch", lambda: dpw.generate_pearlwatch()),                 # the sea's way in: the Deepcallers' stilt village (60)
        "The Pearl Lagoon": _map("The Pearl Lagoon", lambda: dspl.generate_sea_pearl_lagoon()),     # the Shallows: the lagoon floor and the clam beds
        "The Outer Reef": _map("The Outer Reef", lambda: dsor.generate_sea_outer_reef()),         # the Shallows: the wrecks, the spurs, the Drop-off
        "The Sunlit Canopy": _map("The Sunlit Canopy", lambda: dssc.generate_sea_sunlit_canopy()),   # the Kelp Forest: the mats on top of the kelp
        "The Kelp Halls": _map("The Kelp Halls", lambda: dskh.generate_sea_kelp_halls()),         # the Kelp Forest: the halls, the eel-serpent's coil
        "The Holdfasts": _map("The Holdfasts", lambda: dsho.generate_sea_holdfasts()),           # the Kelp Forest: the floor, the Brine Court's outposts
        "The Reef Wall": _map("The Reef Wall", lambda: dsrw.generate_sea_reef_wall()),           # the Deep Coral: the ledges down the great wall
        "The Coral Gardens": _map("The Coral Gardens", lambda: dscg.generate_sea_coral_gardens()),   # the Deep Coral: the Oaren's planted reef
        "The Brine Marches": _map("The Brine Marches", lambda: dsbm.generate_sea_brine_marches()),   # the Deep Coral: the Brine Court's ground, the Throne's door
        "The Glow Plains": _map("The Glow Plains", lambda: dsgp.generate_sea_glow_plains()),       # the Darklight Abyss: the glowfields, the vents, the rift
        "The Lantern Trench": _map("The Lantern Trench", lambda: dslt.generate_sea_lantern_trench()), # the Darklight Abyss: the bottom of the sea, the Lantern's door
        "Bellmoor": _map("Bellmoor", lambda: dsbl.generate_sea_bellmoor()),                 # the Kelp's town: goblin bells moored to the kelp mats
        "Tidelight": _map("Tidelight", lambda: dstl.generate_sea_tidelight()),               # the Coral's town: the Oaren's city
        "Lastglow": _map("Lastglow", lambda: dslg.generate_sea_lastglow()),                 # the Abyss's town: the Oaren's vigil over the trench
        # the sea's hidden maps: a skull zone per depth and the frontier behind the Abyss's (doors: secrets.json)
        "The White Reef": _map("The White Reef", lambda: dswr.generate_sea_white_reef()),
        "The Bakunawa's Cradle": _map("The Bakunawa's Cradle", lambda: dsbc.generate_sea_bakunawa_cradle()),
        "Ryugu's Ruin": _map("Ryugu's Ruin", lambda: dsrr.generate_sea_ryugu_ruin()),
        "The Taniwha's Deep": _map("The Taniwha's Deep", lambda: dstd.generate_sea_taniwha_deep()),
        "The Challenger Deep": _map("The Challenger Deep", lambda: dscd.generate_sea_challenger_deep()),
        "The Gorge Rim": _map("The Gorge Rim", lambda: dsgr.generate_gorge_rim()),
        "The East Steppes": _map("The East Steppes", lambda: dbse.generate_east_steppes()),     # tools/handbuilt_east_steppes.py, the golden half, 51-54
        "Flame Crest": _map("Flame Crest", lambda: dflc.generate_flame_crest()),             # the Horde's ridge fortress, the Steppes' one town
        "The West Steppes": _map("The West Steppes", lambda: dbsw.generate_west_steppes()),     # tools/handbuilt_west_steppes.py, the burning half, 54-57
        "The Scorch": _map("The Scorch", lambda: dbsc.generate_the_scorch()),             # tools/handbuilt_the_scorch.py, the black glass, 58-60
        "The Cauldron": _map("The Cauldron", lambda: dcau.generate_the_cauldron()),           # tools/handbuilt_the_cauldron.py, the Seam's hot side, 48-52             # tools/handbuilt_gorge_rim.py, the Searing Gorge's cold side, 44-48
        "Badlands South": _map("Badlands South", lambda: dbls.generate_badlands_south()),       # tools/handbuilt_badlands_south.py, hoodoos and the Scar, 41-47
        "Winterspring West": _map("Winterspring West", lambda: dwsw.generate_winterspring_west()),  # tools/handbuilt_winterspring_west.py, 55-57
        "Winterspring East": _map("Winterspring East", lambda: dwse.generate_winterspring_east()),  # tools/handbuilt_winterspring_east.py, 56-58
        "Winterspring North": _map("Winterspring North", lambda: dwsn.generate_winterspring_north()),  # tools/handbuilt_winterspring_north.py, 58-60
        "Winterspring South": _map("Winterspring South", lambda: dwss.generate_winterspring_south()),  # tools/handbuilt_winterspring_south.py, 58-60
        "Everlook": _map("Everlook", lambda: dever.generate_everlook()),                    # the goblin boomtown, the one town for all four
        # ===== MOONGLADE (docs/moonglade_brief.md, 18 Nov 2026): a town and hub round Lake Elune'ara, no monsters
        "Moonglade": _map("Moonglade", lambda: dmg.generate_moonglade()),                  # tools/handbuilt_moonglade.py, up the Moonglade passage
        # ===== THE WORLD TREE (42-60, docs/worldtree_brief.md, 19 Nov 2026): the island first =====
        "Rootwater Isle": _map("Rootwater Isle", lambda: dwrw.generate_rootwater_isle()),          # the roots on the reef; boats from Grom'gol and Zoram Strand
        "The Lower Boughs": _map("The Lower Boughs", lambda: dwlb.generate_lower_boughs()),          # the first tier, up the Root Stair (20 Nov 2026)
        "The Knothollow": _map("The Knothollow", lambda: generate_knothollow()),                   # the cave into the trunk off the Lower Boughs' ledge
        "The Great Settlement": _map("The Great Settlement", lambda: dwgs.generate_great_settlement()),  # the Highbough Tribes' city, up the Great Lift
        "The Middle Boughs": _map("The Middle Boughs", lambda: dwmb.generate_middle_boughs()),        # the tree's heart, up the High Lift (20 Nov 2026)
        "Shriekhollow": _map("Shriekhollow", lambda: generate_shriekhollow()),                   # the harpies' hollow off the Middle Boughs' terraces
        "The Upper Boughs": _map("The Upper Boughs", lambda: dwub.generate_upper_boughs()),          # the top of the tree, up the Root Stair (20 Nov 2026)
        "The Stormsplit": _map("The Stormsplit", lambda: generate_stormsplit()),                  # the lightning split off the Upper Boughs' ring
        "The Golem Vault": _map("The Golem Vault", lambda: generate_golem_vault()),                # the Kharad's vault under the Golem Fields
        "The Storm-Well": _map("The Storm-Well", lambda: generate_storm_well()),                  # the vault's second floor, down the Deep Stair
        "The Keel": _map("The Keel", lambda: generate_keel()),                              # the root of the Anchorfields' third anchor
        "The Hearthdeep": _map("The Hearthdeep", lambda: generate_hearthdeep()),                  # the Threefold Forge's roots on the Firmament
        "The Wellspring": _map("The Wellspring", lambda: generate_wellspring()),                  # the Hearthdeep's second floor, where the wellstones grew
        "The Hollow Engine": _map("The Hollow Engine", lambda: generate_hollow_engine()),            # inside the greatest of the Firmament's dead engines
        "The Cloudbreak": _map("The Cloudbreak", lambda: dwcb.generate_cloudbreak()),             # the last branches and the mural (the Crown's cutscene)
        "The Sunward Crown": _map("The Sunward Crown", lambda: dwsc.generate_sunward_crown()),       # the crown and the cloud shelf: first contact (20 Nov 2026)
        "Lenswatch": _map("Lenswatch", lambda: dwlw.generate_lenswatch()),                   # the survey's town off the Crown's cloud (inn, flight)
        "Mossroof": _map("Mossroof", lambda: dwmr.generate_mossroof()),                     # the Lower Boughs' village (inn, flight), 22 Nov 2026
        "Heartwatch": _map("Heartwatch", lambda: dwhw.generate_heartwatch()),                 # the Middle Boughs' hold (inn, flight), 22 Nov 2026
        "Highrest": _map("Highrest", lambda: dwhi.generate_highrest()),                     # the Upper Boughs' camp (inn, wyverns), 22 Nov 2026
        "Spearhold": _map("Spearhold", lambda: dwsh.generate_spearhold()),                   # the trolls' war camp on the Crown (no inn, no flight)
        "The Celestial Expanse": _map("The Celestial Expanse", lambda: dwce.generate_celestial_expanse()),  # islands down the great sky river (20 Nov 2026)
        "Halcyon Rest": _map("Halcyon Rest", lambda: dwhr.generate_halcyon_rest()),               # the Expanse's town (inn, flight), 22 Nov 2026
        "The White Expanse": _map("The White Expanse", lambda: cawe.generate_white_expanse()),         # the Aetherian start zone, 1-6 (28 Nov 2026)
        "Lumen Reach": _map("Lumen Reach", lambda: calr.generate_lumen_reach()),                 # its town (inn, trainers, vendors)
        "The Shattered Reaches": _map("The Shattered Reaches", lambda: casr.generate_shattered_reaches()),  # the Aetherian route's second map, 6-11
        "Anchorhold": _map("Anchorhold", lambda: caah.generate_anchorhold()),                   # its refugee camp (inn, trainers, flight)
        "The Gilded Canopy": _map("The Gilded Canopy", lambda: cagc.generate_gilded_canopy()),         # the route's third map, 10-16, over golden forest
        "Loftwood": _map("Loftwood", lambda: calw.generate_loftwood()),                       # its hanging village in the Sunmother's boughs
        "Lowstair": _map("Lowstair", lambda: cals.generate_lowstair()),                       # its college town on terraces (inn, flight)
        "The Lenswold": _map("The Lenswold", lambda: calz.generate_lenswold()),                   # the route's fourth map, 15-20, the terraced slope
        "The Coffer Ring": _map("The Coffer Ring", lambda: cacr.generate_coffer_ring()),             # the island off the Lenswold, 18-22, the atoll
        "The North Shardcut": _map("The North Shardcut", lambda: casn.generate_shardcut_north()),      # the crystal quarries' long arm, 9-13
        "Low Hoist": _map("Low Hoist", lambda: calh.generate_low_hoist()),                    # the Shardcut's town, at the corner of the L
        "The South Shardcut": _map("The South Shardcut", lambda: cass.generate_shardcut_south()),      # the quarries' short arm, 13-17
        "The Crownlands": _map("The Crownlands", lambda: cacl.generate_crownlands()),               # the route's last map, 18-24, to Aurelion's gate
        "Ardenhall": _map("Ardenhall", lambda: caad.generate_ardenhall()),                     # its town, House Ardenne's estate
        "The Tilting Fields": _map("The Tilting Fields", lambda: catf.generate_tilting_fields()),       # the high road out of Aurelion's west gate, 24-29
        "Bracewell": _map("Bracewell", lambda: cabw.generate_bracewell()),                     # its town, on a slope that's still getting steeper
        "The Rootdark": _map("The Rootdark", lambda: card.generate_rootdark()),                   # the low road: under the islands and into them, 25-31
        "The Stonefallen": _map("The Stonefallen", lambda: casf.generate_stonefallen()),             # the low road on: the giants' islands frozen, 31-38
        "Kindlewatch": _map("Kindlewatch", lambda: cakw.generate_kindlewatch()),                 # the Stonefallen's thaw camp round the furnace
        "The Stormbelt": _map("The Stormbelt", lambda: casb.generate_stormbelt()),                 # the high road on: a hurricane of islands, 29-33
        "Rodhaven": _map("Rodhaven", lambda: carh.generate_rodhaven()),                       # the Stormbelt's canal town
        "The Veyrward March": _map("The Veyrward March", lambda: cavm.generate_veyrward_march()),       # where the two roads meet: the siege line, 36-41
        "Wardenrise": _map("Wardenrise", lambda: cawr.generate_wardenrise()),                   # the March's fortress, built into the wall
        "The Drydock Reach": _map("The Drydock Reach", lambda: cadr.generate_drydock_reach()),        # the Admiralty's shipyards, 40-47
        "Ribhold": _map("Ribhold", lambda: carb.generate_ribhold()),                         # the yard workers' town, inside a hull never launched
        "Lanternhang": _map("Lanternhang", lambda: calh_t.generate_lanternhang()),               # its town, hung off the Mother Root
        "Keelstone": _map("Keelstone", lambda: dwkl.generate_keelstone()),                     # the Anchorfields' town (inn, flight), 22 Nov 2026
        "Dawnspear Wreck": _map("Dawnspear Wreck", lambda: dwdw.generate_dawnspear_wreck()),         # the Bastions' town (inn, flight), 22 Nov 2026
        "Lastlight": _map("Lastlight", lambda: dwll.generate_lastlight()),                     # the Firmament's town (inn, flight), 22 Nov 2026
        "The Anchorfields": _map("The Anchorfields", lambda: dwaf.generate_anchorfields()),          # the engine country, the shattered shelf (20 Nov 2026)
        "The Ascendant Bastions": _map("The Ascendant Bastions", lambda: dwab.generate_ascendant_bastions()),   # the Ascendancy's star fort (21 Nov 2026)
        "The Fading Firmament": _map("The Fading Firmament", lambda: dwff.generate_fading_firmament()),  # the dying heart, the last of the sky (21 Nov 2026)
        "Aurelion": _map("Aurelion", lambda: dwau.generate_aurelion()),                       # the Aetherian capital, rings round the Spire Palace
        # ===== FERALAS (44-49, docs/feralas_brief.md, 19 Nov 2026): three maps down the L, two towns, the hive =====
        "The High Wilderness": _map("The High Wilderness", lambda: dfhw.generate_high_wilderness()),       # the east arm, in from the Aspen Wilderness
        "The Forgotten Coast": _map("The Forgotten Coast", lambda: dffc.generate_forgotten_coast()),       # the corner and the south coast, the Fog Groves
        "The Twin Colossals": _map("The Twin Colossals", lambda: dftc.generate_twin_colossals()),         # the north coast
        "Camp Mojache": _map("Camp Mojache", lambda: dcmj.generate_camp_mojache()),                 # the tauren camp, its own map
        # ===== MULGORE (pure 60, the Fallen Bluff's zone; docs/mulgore_brief.md, 30 Nov 2026) =====
        "Eclipsed Taurajo": _map("Eclipsed Taurajo", lambda: dect.generate_eclipsed_taurajo()),        # Camp T under the eclipse, the war camp
        "The Quillboar Ground": _map("The Quillboar Ground", lambda: dmqg.generate_quillboar_ground()),    # west of the camp: the warped quillboar
        "Narache": _map("Narache", lambda: dmna.generate_narache()),                           # Act 3: Red Cloud Mesa and the Spawning Pits
        "The Bloodhoof Approach": _map("The Bloodhoof Approach", lambda: dmbh.generate_bloodhoof()),          # Act 4: over the gorge, and Bloodhoof
        "Western Mulgore": _map("Western Mulgore", lambda: dmwe.generate_west()),                       # Act 6: the west, the mine and Bael'dun
        "The Fallen Bluff Approach": _map("The Fallen Bluff Approach", lambda: dmno.generate_north()),            # Act 7: the road north, the foot, the rises
        "Feathermoon Stronghold": _map("Feathermoon Stronghold", lambda: dfms.generate_feathermoon_stronghold()),  # the Sentinels' island, by boat
        "The Zukk'ash Hive": _map("The Zukk'ash Hive", lambda: generate_zukkash_hive()),                 # the silithid cave; its tunnel reaches the Dry Deep
        # HAMMERFALL IS ITS OWN ZONE as of 7 Nov. It was nine props on the open moor
        # inside Arathi Central with nineteen NPCs standing in a 34x31 box of it.
        "Hammerfall": _map("Hammerfall", lambda: dhf.generate_hammerfall()),  # hand-built stockade town (tools/handbuilt_hammerfall.py)
        # Ratchet-sized on purpose (Kyle, 7 Nov: "keep saltspur small"): a beachhead,
        # not a port - one jetty and a camp still unpacking.
        "Saltspur Landing": _map("Saltspur Landing", lambda: dssl.generate_saltspur_landing()),
        # ===== TEMPEST ISLE - by boat from Saltspur. 52-55 here, 55-58 in the Ashen Reach.
        "Tempest Shallows": _map("Tempest Shallows", lambda: dtsh.generate_tempest_shallows()),   # 52-55, the landfall
        "The Ashen Reach": _map("The Ashen Reach", lambda: dare2.generate_ashen_reach()),        # 55-58, the working side
        "Cinderwharf": _map("Cinderwharf", lambda: dcw.generate_cinderwharf()),              # the Ashclaim's town
        # The 12-boss city dungeon. Multi-boss, so trash is hand-placed.
        "Khaz Varun, the Black Hollow": _map("Khaz Varun, the Black Hollow", lambda: dkv.generate_khaz_varun()),   # 51-54
        # The 7-boss lava-lake dungeon inside the volcano.
        "The Emberdeep": _map("The Emberdeep", lambda: ded.generate_emberdeep()),                   # 55-58  # tools/handbuilt_saltspur_landing.py

        # ===== THE CRYSTALLINE UNDERDARK CLUSTER - the first home-brew zone =====
        "The Frostward Descent": _map("The Frostward Descent", lambda: deep_caves.generate("The Frostward Descent")),
        "The Crystalline Underdark": _map("The Crystalline Underdark", lambda: dud.generate_underdark()),  # (tools/handbuilt_underdark.py)
        "Kael's Bastion": _map("Kael's Bastion", lambda: dkb.generate_kaels_bastion()),  # (tools/handbuilt_kaels_bastion.py)
        "The Hollow Geode": _map("The Hollow Geode", lambda: deep_caves.generate("The Hollow Geode")),
        "The Deep Bloom": _map("The Deep Bloom", lambda: ddb.generate_deep_bloom()),  # (tools/handbuilt_deep_bloom.py)

        # ===== NORTHERN THOUSAND NEEDLES - the Rockies overlay, and the way south out of Kalimdor =====
        # Terrain is DERIVED from an elevation model, not hand-placed; see claude/aspen_wilderness_design.md
        # before editing. Key must stay exactly this string - portal_manager keys on zone.name.
        "The Aspen Wilderness": _map("The Aspen Wilderness", lambda: dasp.generate_aspen_wilderness()),  # (tools/handbuilt_aspen_wilderness.py)
        # The zone's one cave: a glacier remnant, melting out. Bears and yetis.
        "The Weeping Ice": _map("The Weeping Ice", lambda: deep_caves.generate("The Weeping Ice")),
        # The range's own summit: an outdoor dungeon, 33-36 (tools/handbuilt_rocky_pass.py)
        "Rocky Pass": _map("Rocky Pass", lambda: drp.generate_rocky_pass()),
        # The salt pan east of both, 35-40, and the hive under it with two mouths.
        "The Shimmering Flats": _map("The Shimmering Flats", lambda: dsf.generate_shimmering_flats()),
        "The Undercrust": _map("The Undercrust", lambda: deep_caves.generate("The Undercrust")),
        # Mesa country. Terrain is hand-placed plateaux, NOT derived - see the module docstring
        # for why slope-derived rock is wrong for a range and exactly right for a mesa.
        "Southern Thousand Needles": _map("Southern Thousand Needles", lambda: dsn.generate_southern_needles()),  # (tools/handbuilt_southern_needles.py)
        "The Drowning Floor": _map("The Drowning Floor", lambda: deep_caves.generate("The Drowning Floor")),
        # Three mesa tops over a long drop. The tauren capital-in-exile.
        "Freewind Post": _map("Freewind Post", lambda: dfw.generate_freewind_post()),  # (tools/handbuilt_freewind_post.py)
        # The goblin town on the start line of a dead racetrack. An inn and deliberately no
        # wind rider - Kyle: "This can have an inn but no wind rider." You walk out of Saltwheel.
        "Saltwheel": _map("Saltwheel", lambda: dswl.generate_saltwheel()),  # (tools/handbuilt_saltwheel.py)
        # Zone 1 of 3 in Tanaris and the game's first content above 40. Gadgetzan is ruins and
        # Zul'Farrak is rubble, both per Kyle. (tools/handbuilt_northern_tanaris.py)
        "Northern Tanaris": _map("Northern Tanaris", lambda: dnt.generate_northern_tanaris()),
        # The main town of Tanaris, and where Gadgetzan's people went. Inn AND wind rider -
        # the contrast that makes Saltwheel's missing bird mean something.
        "Steamwheedle Port": _map("Steamwheedle Port", lambda: dstw.generate_steamwheedle_port()),
        # The survey town on the Abyssal Sands (Kyle, 16 Nov 2026: "Lets make Fourth Peg an ACTUAL town").
        "Fourth Peg": _map("Fourth Peg", lambda: dfpeg.generate_fourth_peg()),
        # ===== THE PLAGUELANDS (51-60, docs/plaguelands_design.md): east of Eastern Tirisfal =====
        # Bulwark Gate, Felstone, Dalson's, the Writhing Haunt, Andorhal, Sorrow Hill and Darrowmere.
        "Western Plaguelands South": _map("Western Plaguelands South", lambda: dwpls.generate_wpl_south()),  # (tools/handbuilt_wpl_south.py)
        # Northridge, Gahrron's Withering and Hearthglen's gates, the Scarlet half (53-56)
        "Western Plaguelands North": _map("Western Plaguelands North", lambda: dwpln.generate_wpl_north()),  # (tools/handbuilt_wpl_north.py)
        # Plaguewood, Terrordale, Corin's Crossing and Stratholme's gates (55-58)
        "Eastern Plaguelands West": _map("Eastern Plaguelands West", lambda: deplw.generate_epl_west()),  # (tools/handbuilt_epl_west.py)
        # Light's Hope's gate, Crown Guard Tower, Tyr's Hand, Darrowshire and the far north-east (56-60, NOT pure 60)
        "Eastern Plaguelands East": _map("Eastern Plaguelands East", lambda: deple.generate_epl_east()),  # (tools/handbuilt_epl_east.py)
        # the Plaguelands' towns, each its own map (docs/plaguelands_towns_plan.md)
        "The Bulwark": _map("The Bulwark", lambda: dbulwark.generate_bulwark()),              # (tools/handbuilt_bulwark.py)
        "The Pale Watch": _map("The Pale Watch", lambda: dpalewatch.generate_pale_watch()),      # (tools/handbuilt_pale_watch.py)
        "Light's Hope Chapel": _map("Light's Hope Chapel", lambda: dlightshope.generate_lights_hope()),  # (tools/handbuilt_lights_hope.py)
        # The Plaguelands' dungeons (docs/plaguelands_dungeons_structure.md): Scholomance under Caer Darrow (two
        # floors, 56-60), Stratholme's Scarlet side (one floor, 57-59) and its Scourge side (two, 58-60), and
        # Hearthglen's town and keep (two, 58-60). Content: tools/build_plaguelands_dungeons_content.py
        dscholo.UPPER: _map(dscholo.UPPER, lambda: dscholo.generate_floor(dscholo.UPPER)),
        dscholo.LOWER: _map(dscholo.LOWER, lambda: dscholo.generate_floor(dscholo.LOWER)),
        dstrat.LIVE: _map(dstrat.LIVE, lambda: dstrat.generate(dstrat.LIVE)),
        dstrat.DEAD_1: _map(dstrat.DEAD_1, lambda: dstrat.generate(dstrat.DEAD_1)),
        dstrat.DEAD_2: _map(dstrat.DEAD_2, lambda: dstrat.generate(dstrat.DEAD_2)),
        dhearth.TOWN: _map(dhearth.TOWN, lambda: dhearth.generate(dhearth.TOWN)),
        dhearth.KEEP: _map(dhearth.KEEP, lambda: dhearth.generate(dhearth.KEEP)),
        # The Scarlet Monastery off Eastern Tirisfal's gate: the grounds and the four wings, each its own dungeon
        # (Graveyard 28-32, Library 32-36, Armory 35-39, Cathedral 38-42). tools/handbuilt_scarlet_monastery.py
        dsm.GROUNDS: _map(dsm.GROUNDS, lambda: dsm.generate_grounds()),
        dsm.GRAVEYARD: _map(dsm.GRAVEYARD, lambda: dsm.generate_wing(dsm.GRAVEYARD)),
        dsm.LIBRARY: _map(dsm.LIBRARY, lambda: dsm.generate_wing(dsm.LIBRARY)),
        dsm.ARMORY: _map(dsm.ARMORY, lambda: dsm.generate_wing(dsm.ARMORY)),
        dsm.CATHEDRAL: _map(dsm.CATHEDRAL, lambda: dsm.generate_wing(dsm.CATHEDRAL)),
        # The pirate cove. A CAVE, not a dungeon: fixed_spawns False, boss pinned.
        "The Drownbell": _map("The Drownbell", lambda: deep_caves.generate("The Drownbell")),
        # The void under the Abyssal Sands, reached down six of its sinkholes (Kyle, 13 Nov 2026).
        # A CAVE, not a dungeon: fixed_spawns False, boss and rare pinned.
        "The Dry Deep": _map("The Dry Deep", lambda: deep_caves.generate("The Dry Deep")),
        # The layer under the Dry Deep (Kyle, 13 Nov 2026): black sand, fungi and silithid, 50-53.
        # An OPEN ZONE that happens to have a roof - subzone tables and rares, not a pinned boss.
        "The Black Strand": _map("The Black Strand", lambda: dstrand.generate_black_strand()),
        # The hive the Black Strand's queen was raised in, under her cell. 54-56, five bosses.
        "The Royal Hive": _map("The Royal Hive", lambda: droyal.generate_royal_hive()),
        # The Dark Iron town behind the Strand's gate. An inn and no flight master (Kyle).
        "Onyxhollow": _map("Onyxhollow", lambda: donyx.generate_onyxhollow()),
        "Glittervein": _map("Glittervein", lambda: dgv.generate_glittervein()),
        "The Mother Vein": _map("The Mother Vein", lambda: dmv.generate_mother_vein()),
        "The Cistern": _map("The Cistern", lambda: dcis.generate_cistern()),
        "The Lashings": _map("The Lashings", lambda: dlash.generate_lashings()),
        # Tanaris zone 2: the ground that fell in when the water table dropped.
        "The Abyssal Sands": _map("The Abyssal Sands", lambda: dabs.generate_abyssal_sands()),
        "Azurelode Mine": _map("Azurelode Mine", lambda: dazl.generate_azurelode_mine()),  # drowned silver mine (tools/handbuilt_azurelode.py)
        "Durnholde Keep": _map("Durnholde Keep", lambda: ddur.generate_durnholde_keep()),  # broken-ring keep (tools/handbuilt_durnholde.py)
        "Dun Garok": _map("Dun Garok", lambda: dgar.generate_dun_garok()),  # gauntlet-of-gates dwarf hold (tools/handbuilt_dun_garok.py)
        
        # ===== EXPANSION DUNGEONS =====
        "Ragefire Chasm": _map("Ragefire Chasm", lambda: generate_ragefire_chasm()),  # hand-built (tools/handbuilt_ragefire_chasm.py)
        "Plague Depths": _map("Plague Depths", lambda: dpd.generate_plague_depths()),  # hand-built ladder dungeon (tools/handbuilt_plague_depths.py)
        "Blackfathom Deeps": _map("Blackfathom Deeps", lambda: generate_blackfathom_deeps()),
        "Widow's Lair": _map("Widow's Lair", lambda: dwl.generate_widows_lair()),  # hive cluster (tools/handbuilt_widows_lair.py)
        "Shadowfang Keep": _map("Shadowfang Keep", lambda: dsfk.generate_shadowfang_keep()),  # stepped castle (tools/handbuilt_shadowfang_keep.py)
        "Ambermill Tower": _map("Ambermill Tower", lambda: dat.generate_ambermill_tower()),  # tower climb (tools/handbuilt_ambermill_tower.py)
        "Shadowpine Altar": _map("Shadowpine Altar", lambda: dsa.generate_shadowpine_altar()),  # serpentine ritual caves (tools/handbuilt_shadowpine_altar.py)

        # ===== THE RETURN VOYAGE - the crossing home from Booty Bay, and what is waiting on it =====
        # Reached ONLY by sailing Booty Bay -> Ratchet; the southbound trip is still a direct boat.
        # See tools/handbuilt_return_voyage.py for why that asymmetry is the whole idea.
        "The Crossing": _map("The Crossing", lambda: drv.generate_the_crossing()),           # the hub: our own deck, 4 ways off
        "The Bloodsail Raider": _map("The Bloodsail Raider", lambda: dbr.generate_raider_deck()),    # 38-42 (tools/handbuilt_bloodsail_raider.py)
        "The Raider's Hold": _map("The Raider's Hold", lambda: dbr.generate_raider_hold()),       # 38-42
        "The Bloodsail Anchorage": _map("The Bloodsail Anchorage", lambda: dbg.generate_anchorage()),   # 47-48 (tools/handbuilt_bloodsail_galleon.py)
        "The Galleon's Weather Deck": _map("The Galleon's Weather Deck", lambda: dbg.generate_galleon_deck()),   # 49
        "The Galleon's Hold": _map("The Galleon's Hold", lambda: dbg.generate_galleon_hold()),           # 50
        "The Captain's Cabin": _map("The Captain's Cabin", lambda: dbg.generate_cabin()),                 # 52, the double boss

        # ===== ARATHI HIGHLANDS - through Thoradin's Wall, east out of Eastern Hillsbrad =====
        # Sited on the two troughs tools/audit_content_by_level.py measured: levels 28-30 (quests
        # available fall from 90 at level 24 to 24 at 29) and 38-40 (59 at 36 down to 18 at 40).
        # Keys must stay exactly these strings - portal_manager keys on zone.name.
        "Arathi West": _map("Arathi West", lambda: darw.generate_arathi_west()),        # 28-33, the escarpment
        "Arathi Central": _map("Arathi Central", lambda: darc.generate_arathi_central()),  # 33-37, the basin, the rings, Hammerfall
        "Arathi East": _map("Arathi East", lambda: dare.generate_arathi_east()),        # 37-40, the drowned coast
        # The five caves: one per zone plus the two sea caves. Single-boss, random trash.
        "Boulder'gor": _map("Boulder'gor", lambda: darcv.generate_bouldergor()),
        "Boulderfist Hall": _map("Boulderfist Hall", lambda: darcv.generate_boulderfist_hall()),
        "The Drowned Barrow": _map("The Drowned Barrow", lambda: darcv.generate_drowned_barrow()),
        "Wrackline Hold": _map("Wrackline Hold", lambda: darcv.generate_wrackline_hold()),
        "The Tidewrack": _map("The Tidewrack", lambda: darcv.generate_tidewrack()),
        # The two dungeons. Multi-boss, so hand-placed trash.
        "Stromgarde Keep": _map("Stromgarde Keep", lambda: dstro.generate_stromgarde_keep()),    # 31-34, the Syndicate in the ruin
        "Drywhisker Deeps": _map("Drywhisker Deeps", lambda: ddry.generate_drywhisker_deeps()),   # 37-40, the kobold mine
    }

    # ===== THE CAVES =====
    zones["Sunken Temple Grotto"] = _map("Sunken Temple Grotto", lambda: first_caves.generate("Sunken Temple Grotto"))
    zones["Zalazane's Hollow"] = _map("Zalazane's Hollow", lambda: first_caves.generate("Zalazane's Hollow"))
    zones["Boulder Lode Mine"] = _map("Boulder Lode Mine", lambda: deep_caves.generate("Boulder Lode Mine"))
    zones["Serena's Hollow"] = _map("Serena's Hollow", lambda: generate_serenas_hollow_handbuilt())  # hand-built (tools/handbuilt_serenas_hollow.py)
    from tools.handbuilt_windshear_mine import generate_windshear_mine
    zones["Windshear Mine"] = _map("Windshear Mine", lambda: generate_windshear_mine())  # Stonetalon East's cave (tools/handbuilt_windshear_mine.py)
    from tools.handbuilt_ashvent import generate_ashvent
    zones["The Ashvent"] = _map("The Ashvent", lambda: generate_ashvent())  # Stonetalon West's cave (tools/handbuilt_ashvent.py)
    from tools import handbuilt_plaguelands_caves as plcaves   # the Plaguelands' four caves
    for _cave in plcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: plcaves.generate(_cave))
    from tools import handbuilt_azshara_caves as azcaves     # Azshara's two caves: Haldarr Den, Hetaera's Grotto
    from tools import handbuilt_caelora_caves as cacaves     # the White Expanse's two caves
    for _cave in cacaves.CAVES:
        zones[_cave] = _map(_cave, lambda: cacaves.generate(_cave))
    from tools import handbuilt_caelora_reaches_caves as carc   # the Shattered Reaches' cave and dungeon
    zones[carc.VEIN] = _map(carc.VEIN, lambda: carc.generate_vein())
    zones[carc.DEEP] = _map(carc.DEEP, lambda: carc.generate_deep())
    from tools import handbuilt_caelora_canopy_caves as cacc   # the Gilded Canopy's two caves
    zones[cacc.POOLS_NAME] = _map(cacc.POOLS_NAME, lambda: cacc.generate_pools())
    zones[cacc.HOLLOW] = _map(cacc.HOLLOW, lambda: cacc.generate_hollow())
    from tools import handbuilt_caelora_lenswold_caves as calc   # the Lenswold's two caves
    zones[calc.VAULTS] = _map(calc.VAULTS, lambda: calc.generate_vaults())
    zones[calc.UNDERCROFT] = _map(calc.UNDERCROFT, lambda: calc.generate_undercroft())
    from tools import handbuilt_caelora_coffer_ring_caves as cacrc   # the Coffer Ring's two caves
    zones[cacrc.UNDERHANG] = _map(cacrc.UNDERHANG, lambda: cacrc.generate_underhang())
    zones[cacrc.VAULTS] = _map(cacrc.VAULTS, lambda: cacrc.generate_vaults())
    from tools import handbuilt_caelora_shardcut_caves as cascc   # the Shardcut's two caves
    zones[cascc.WORKINGS] = _map(cascc.WORKINGS, lambda: cascc.generate_workings())
    zones[cascc.HEART] = _map(cascc.HEART, lambda: cascc.generate_heart())
    from tools import handbuilt_caelora_crownlands_caves as caclc   # the Crownlands' two caves
    zones[caclc.GROTTOES] = _map(caclc.GROTTOES, lambda: caclc.generate_grottoes())
    zones[caclc.VAULTS] = _map(caclc.VAULTS, lambda: caclc.generate_vaults())
    from tools import handbuilt_caelora_tilting_fields_caves as catfc   # the Tilting Fields' three caves
    for _cave, _gen in catfc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    from tools import handbuilt_caelora_rootdark_caves as cardc   # the Rootdark's three caves
    from tools import handbuilt_caelora_stonefallen_caves as casfc   # the Stonefallen's three caves
    from tools import handbuilt_caelora_veyrward_march_caves as cavmc   # the March's three caves
    for _cave, _gen in cavmc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    from tools import handbuilt_caelora_drydock_reach_caves as caddc   # the Drydock Reach's three caves
    for _cave, _gen in caddc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    from tools import handbuilt_caelora_stormbelt_caves as casbc    # the Stormbelt's two caves
    for _cave, _gen in casbc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    for _cave, _gen in casfc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    for _cave, _gen in cardc.CAVES.items():
        zones[_cave] = _map(_cave, lambda: _gen())
    from tools import handbuilt_mulgore_survivors_cave as dmsc   # under Narache: the five survivors (Act 3)
    zones[dmsc.NAME] = _map(dmsc.NAME, lambda: dmsc.generate())
    from tools import handbuilt_mulgore_venture_mine as dmvm     # under the western mountains: Gazzik's mine (Act 6)
    zones[dmvm.NAME] = _map(dmvm.NAME, lambda: dmvm.generate())
    from tools import handbuilt_winterspring_caves as wscaves   # Winterspring's three caves
    for _cave in wscaves.CAVES:
        zones[_cave] = _map(_cave, lambda: wscaves.generate(_cave))
    from tools import handbuilt_wetlands_caves as wetcaves      # the Wetlands' two caves (8 Dec 2026)
    for _cave in wetcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: wetcaves.generate(_cave))
    from tools import handbuilt_maraudon as dmara               # Desolace South's dungeon: the mouth and three wings, 44-52
    for _floor in dmara.FLOORS:
        zones[_floor] = _map(_floor, lambda: dmara.generate_floor(_floor))
    from tools import handbuilt_moonglade_deeps as dmgd         # Moonglade's three dungeons, 58-60 and 60 only (23 Dec 2026)
    for _floor in dmgd.FLOORS:
        zones[_floor] = _map(_floor, lambda: dmgd.generate_floor(_floor))
    from tools import handbuilt_silithus_deeps as dsid          # Silithus's two dungeons, 58-60 and 60 only (22 Dec 2026)
    for _floor in dsid.FLOORS:
        zones[_floor] = _map(_floor, lambda: dsid.generate_floor(_floor))
    from tools import handbuilt_ungoro_deeps as dugd            # Un'Goro's two dungeons and three caves, 49-55 (21 Dec 2026)
    for _floor in dugd.FLOORS:
        zones[_floor] = _map(_floor, lambda: dugd.generate_floor(_floor))
    from tools import handbuilt_dire_maul as ddm                # the High Wilderness's dungeon: the mouth, three wings
    for _floor in ddm.FLOORS:                                   # and the evening under the city, 58-60 (21 Dec 2026)
        zones[_floor] = _map(_floor, lambda: ddm.generate_floor(_floor))
    from tools import handbuilt_hollow_below as dhollow         # under the Bone Fields: three layers, 60, heroic only
    for _floor in dhollow.FLOORS:
        zones[_floor] = _map(_floor, lambda: dhollow.generate_floor(_floor))
    from tools import handbuilt_thunder_axe_fortress as dtaf    # Desolace North's dungeon, 34-38 (20 Dec 2026)
    zones[dtaf.NAME] = _map(dtaf.NAME, lambda: dtaf.generate())
    from tools import handbuilt_desolace_caves as descaves      # Desolace's three caves (20 Dec 2026)
    for _cave in descaves.CAVES:
        zones[_cave] = _map(_cave, lambda: descaves.generate(_cave))
    from tools import handbuilt_badlands_caves as badcaves      # the Badlands' two caves (8 Dec 2026)
    for _cave in badcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: badcaves.generate(_cave))
    from tools import handbuilt_searing_gorge_caves as sgcaves  # the Searing Gorge's two caves (8 Dec 2026)
    for _cave in sgcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: sgcaves.generate(_cave))
    from tools import handbuilt_burning_steppes_caves as bscaves  # the Burning Steppes' three caves (8 Dec 2026)
    for _cave in bscaves.CAVES:
        zones[_cave] = _map(_cave, lambda: bscaves.generate(_cave))
    from tools import handbuilt_uldaman as dulda                # Uldaman, the Badlands' dungeon, 40-45, two floors
    for _floor in dulda.FLOORS:
        zones[_floor] = _map(_floor, lambda: dulda.generate_floor(_floor))
    from tools import handbuilt_black_ordu as dordu           # the Burning Steppes' home-brew dungeon, 55-58, two floors
    for _floor in dordu.FLOORS:
        zones[_floor] = _map(_floor, lambda: dordu.generate_floor(_floor))
    from tools import handbuilt_mythic_wings as dmyth       # the eight wings that only open on a mythic run (world/mythic.py)
    for _floor in dmyth.FLOORS:
        zones[_floor] = _map(_floor, lambda: dmyth.generate_floor(_floor))
    from world.homebrew_zones import maps as _homebrew        # the homebrew levelling zones, their dungeons and caves (24 Dec 2026)
    zones.update(_homebrew(_map))
    from tools import handbuilt_caverns_deeps as dcvd        # the Unwound Hours' five dungeons, heroic only, item level 69 (24 Dec 2026)
    for _floor in dcvd.FLOORS:
        zones[_floor] = _map(_floor, lambda: dcvd.generate_floor(_floor))
    from tools import handbuilt_sea_dungeons as dseadg       # the sea's five dungeons, heroic only, item level 69
    for _floor in dseadg.FLOORS:
        zones[_floor] = _map(_floor, lambda: dseadg.generate_floor(_floor))
    from tools import handbuilt_sea_caves as dseacv          # the sea's four caves, level 60
    for _cave in dseacv.CAVES:
        zones[_cave] = _map(_cave, lambda: dseacv.generate(_cave))
    from tools import handbuilt_meridian_athenaeum as dmath     # the Lenswold's dungeon, 18-23, two floors
    from tools import handbuilt_marrow_shaft as dmarrow          # the Rootdark's dungeon, 26-30, five bosses
    zones[dmarrow.NAME] = _map(dmarrow.NAME, lambda: dmarrow.generate())
    from tools import handbuilt_vorgrun_upper as dvgu             # the Stonefallen's dungeon, two wings, 35-39
    zones[dvgu.NAME] = _map(dvgu.NAME, lambda: dvgu.generate())
    from tools import handbuilt_vorgrun_deep as dvgd
    zones[dvgd.NAME] = _map(dvgd.NAME, lambda: dvgd.generate())
    from tools import handbuilt_thunderwell as dthw              # the Stormbelt's dungeon, 31-34, five bosses
    zones[dthw.NAME] = _map(dthw.NAME, lambda: dthw.generate())
    from tools import handbuilt_admiralty_slipways as dadsw       # the Drydock Reach's dungeon, two wings, 43-47
    zones[dadsw.NAME] = _map(dadsw.NAME, lambda: dadsw.generate())
    from tools import handbuilt_admiralty_flagship as dadfs
    zones[dadfs.NAME] = _map(dadfs.NAME, lambda: dadfs.generate())
    from tools import handbuilt_lapidary as dlapi                 # the Shardcut's dungeon, 13-16 (17 Dec 2026)
    zones[dlapi.NAME] = _map(dlapi.NAME, lambda: dlapi.generate())
    from tools import handbuilt_founders_deep as dfdep            # the Crownlands' dungeon, 21-25 (17 Dec 2026)
    zones[dfdep.NAME] = _map(dfdep.NAME, lambda: dfdep.generate())
    from tools import handbuilt_eighth_ring as deighth            # Aurelion's first dungeon, 49-52 (17 Dec 2026)
    zones[deighth.NAME] = _map(deighth.NAME, lambda: deighth.generate())
    from tools import handbuilt_oubliette as doub                # Aurelion's second dungeon, 52-56, two floors (17 Dec 2026)
    for _floor in doub.FLOORS:
        zones[_floor] = _map(_floor, lambda: doub.generate_floor(_floor))
    from tools import handbuilt_spires_root as dsroot            # Aurelion's pure-60 dungeon, three floors (17 Dec 2026)
    for _floor in dsroot.FLOORS:
        zones[_floor] = _map(_floor, lambda: dsroot.generate_floor(_floor))
    from tools import handbuilt_sundered_bastion as dsbast       # the Veyrward March's dungeon, two wings (17 Dec 2026)
    for _wing in dsbast.FLOORS:
        zones[_wing] = _map(_wing, lambda: dsbast.generate_floor(_wing))
    for _floor in dmath.FLOORS:
        zones[_floor] = _map(_floor, lambda: dmath.generate_floor(_floor))
    from tools import handbuilt_dawnhaven_caves as dhcaves   # Dawnhaven's four caves, two in each zone
    for _cave in dhcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: dhcaves.generate(_cave))
    for _cave in azcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: azcaves.generate(_cave))
    from tools.handbuilt_rotroot_deeps import generate_rotroot_deeps
    zones["The Rotroot Deeps"] = _map("The Rotroot Deeps", lambda: generate_rotroot_deeps())   # the dungeon under Timbermaw Hold, 55-58
    from tools import handbuilt_drowned_palace as dpal         # Azshara's last dungeon, 59-60, two floors
    for _floor in dpal.FLOORS:
        zones[_floor] = _map(_floor, lambda: dpal.generate_floor(_floor))
    from tools import handbuilt_gallery_zero as dgz          # the Underdark raid under Kael's Bastion (world/raid.py)
    zones[dgz.NAME] = _map(dgz.NAME, lambda: dgz.generate_floor())
    from tools import handbuilt_sunless_call as dsc          # the Tempest raid off the Ashen Reach's north tip
    for _n in dsc.FLOORS:
        zones[_n] = _map(_n, lambda: dsc.generate_floor(_n))
    from tools import handbuilt_underforge as duf            # the Celestial raid under the Sunward Crown's seal
    for _n in duf.FLOORS:
        zones[_n] = _map(_n, lambda: duf.generate_floor(_n))
    from tools import handbuilt_fallen_bluff as dfb          # the Fallen Bluff, the Mulgore raid (world/raid.py), six maps
    for _n in dfb.FLOORS:
        zones[_n] = _map(_n, lambda: dfb.generate_floor(_n))
    from tools import handbuilt_himmelhval as dhv            # Himmelhval, the first T2 raid (world/raid.py), four maps
    for _n in dhv.FLOORS:
        zones[_n] = _map(_n, lambda: dhv.generate_floor(_n))
    from tools import handbuilt_eighteen_thrones as det     # the Eighteen Thrones, T2's large raid, five maps
    for _n in det.FLOORS:
        zones[_n] = _map(_n, lambda: det.generate_floor(_n))
    from tools import handbuilt_longfall as dlf              # Longfall, the third T2 raid, two maps
    for _n in dlf.FLOORS:
        zones[_n] = _map(_n, lambda: dlf.generate_floor(_n))
    from tools import handbuilt_three_nights as dtn          # the Three Nights, the second T2 raid, three maps
    for _n in dtn.FLOORS:
        zones[_n] = _map(_n, lambda: dtn.generate_floor(_n))
    from tools import handbuilt_winterspring_dungeons as dwsd  # Mazthoril (58-60) and Darkwhisper Gorge (60), two floors each
    for _floor in dwsd.FLOORS:
        zones[_floor] = _map(_floor, lambda: dwsd.generate_floor(_floor))
    from tools import handbuilt_gravity_foundry as dgfo       # the Citadel of Ascent's south gate, 56-58, two floors
    from tools import handbuilt_ascendant_spire as dasp       # and its north gate, 60, two floors
    for _mod in (dgfo, dasp):
        for _floor in _mod.FLOORS:
            zones[_floor] = _map(_floor, lambda: _mod.generate(_floor))
    from tools import handbuilt_deadwind_caves as dwcaves     # Deadwind's two caves: the Widows' Nest, the Drowned Seep
    for _cave in dwcaves.CAVES:
        zones[_cave] = _map(_cave, lambda: dwcaves.generate(_cave))
    from tools import handbuilt_exclusion_zone as exz         # Deadwind's dungeon under the wheel, 57-60, three floors
    for _floor in exz.FLOORS:
        zones[_floor] = _map(_floor, lambda: exz.generate_floor(_floor))
    from tools.handbuilt_eldest_sequoia import generate_eldest_trunk, generate_eldest_crown
    zones["The Eldest Sequoia"] = _map("The Eldest Sequoia", lambda: generate_eldest_trunk())   # Stonetalon's dungeon, map 1: up the trunk
    zones["The Eldest's Crown"] = _map("The Eldest's Crown", lambda: generate_eldest_crown())   # map 2: the branches, open air (tools/bake_eldest_crown.py)
    zones["Howling Barrows"] = _map("Howling Barrows", lambda: deep_caves.generate("Howling Barrows"))
    from tools.handbuilt_groms_rest import generate_groms_rest
    zones["Grom's Rest"] = _map("Grom's Rest", lambda: generate_groms_rest())  # hand-built, 6 bosses (tools/handbuilt_groms_rest.py)
    zones["Moonwell Hollow"] = _map("Moonwell Hollow", lambda: deep_caves.generate("Moonwell Hollow"))
    zones["The Den"] = _map("The Den", lambda: last_caves.generate("The Den"))
    zones["Dustwind Cave"] = _map("Dustwind Cave", lambda: first_caves.generate("Dustwind Cave"))
    zones["Thunder Ridge"] = _map("Thunder Ridge", lambda: first_caves.generate("Thunder Ridge"))
    zones["Burning Blade Coven"] = _map("Burning Blade Coven", lambda: first_caves.generate("Burning Blade Coven"))
    zones["Tiragarde Keep"] = _map("Tiragarde Keep", lambda: first_caves.generate("Tiragarde Keep"))
    zones["Skull Rock"] = _map("Skull Rock", lambda: first_caves.generate("Skull Rock"))
    zones["Night Web's Hollow"] = _map("Night Web's Hollow", lambda: last_caves.generate("Night Web's Hollow"))
    zones["Scarlet Crypt"] = _map("Scarlet Crypt", lambda: first_caves.generate("Scarlet Crypt"))
    zones["Scourge Cave"] = _map("Scourge Cave", lambda: hscourge.generate_scourge_cave())  # hand-built (tools/handbuilt_scourge_cave.py)

    # ===== STRANGLETHORN =====
    # Reached only by transport (zeppelin into Grom'gol, Ratchet boat into Booty Bay) - there is no land
    # route in, because claude/integration_geography.md took the road south away. Three wilderness zones
    # end to end, two towns, three caves and the Gurbashi gauntlet.
    from tools import handbuilt_stranglethorn_north as stvn
    from tools import handbuilt_stranglethorn_central as stvc
    from tools import handbuilt_stranglethorn_south as stvs
    from tools import handbuilt_gromgol as stvg
    from tools import handbuilt_booty_bay as stvb
    zones["Northern Stranglethorn"] = _map("Northern Stranglethorn", lambda: stvn.generate_zone())
    zones["Central Stranglethorn"] = _map("Central Stranglethorn", lambda: stvc.generate_zone())
    zones["Southern Stranglethorn"] = _map("Southern Stranglethorn", lambda: stvs.generate_zone())
    zones["Grom'gol"] = _map("Grom'gol", lambda: stvg.generate_gromgol())
    zones["Booty Bay"] = _map("Booty Bay", lambda: stvb.generate_booty_bay())
    zones["Grom'gol Zeppelin Tower"] = _map("Grom'gol Zeppelin Tower", lambda: dzep.generate("Grom'gol Zeppelin Tower"))
    from tools import handbuilt_gurbashi_arena as stvarena
    zones["Rotvine Hollow"] = _map("Rotvine Hollow", lambda: deep_caves.generate("Rotvine Hollow"))
    zones["Veilfall Cave"] = _map("Veilfall Cave", lambda: deep_caves.generate("Veilfall Cave"))
    zones["The Drowned Shrine"] = _map("The Drowned Shrine", lambda: deep_caves.generate("The Drowned Shrine"))
    zones["Gurbashi Arena"] = _map("Gurbashi Arena", lambda: stvarena.generate_gurbashi_arena())

    zones["Drygulch Ravine"] = _map("Drygulch Ravine", lambda: first_caves.generate("Drygulch Ravine"))
    zones["Sunken Grotto of the Deep"] = _map("Sunken Grotto of the Deep", lambda: dcaves.generate_sunken_grotto_of_the_deep())  # hand-built
    
    # Add the massive pre-designed dungeons
    zones["Wailing Caverns"] = _map("Wailing Caverns", lambda: generate_wailing_caverns())
    zones["Razorfen Kraul"] = _map("Razorfen Kraul", lambda: generate_razorfen_kraul())
    zones["The Broodspiral"] = _map("The Broodspiral", lambda: generate_the_broodspiral())

    # THE HIDDEN ZONES (world/hidden_zones.py): levels under dungeons and maps off the edge of the
    # world, reached only through secret doors (world/secrets.py). Kyle, 14 Nov 2026: "I don't
    # want to see as I want these to be secrets." Built by their own modules so nothing here
    # names them.
    from tools.handbuilt_hidden_layers import generate_all as _hidden_layers
    zones.update(_map("the hidden layers", _hidden_layers))
    try:
        from tools.handbuilt_skull_zones import generate_all as _skull_zones
        zones.update(_map("the skull zones", _skull_zones))
    except ImportError:
        pass

    _map.close()
    if _map.kept:
        print(f"[world] {len(_map.built)} maps built, {_map.kept} read back")

    # No snags underground (world/cave_smoothing.py): every cave whose painting was baked smooth is
    # smoothed the same way here, before anything is placed on its floor.
    from world.cave_smoothing import apply as _smooth_caves
    _smooth_caves(zones)

    # Group pulls: dungeons with fixed trash get 3-4 mob packs (data/dungeons/trash_packs.json, built by
    # tools/build_dungeon_pulls.py; no-op for a dungeon that has no entry).
    from world.dungeon_packs import apply_packs, pad_to_bands
    apply_packs(zones)
    # ...and every dungeon's packs filled to its band's size: 3-4 below level 30, 4-5 from 30 (Kyle, 17 Nov 2026)
    pad_to_bands(zones)
    # Furniture, same seam and for the same reason - see world/dungeon_dressing.py.
    from world.dungeon_dressing import apply_dressing
    apply_dressing(zones)
    from world.reading_houses import put_up
    put_up(zones)

    _mark_portal_tiles(zones)
    return zones


def _mark_portal_tiles(zones):
    """Every registered portal gets a portal tile on the interaction layer.

    Kyle, 2 Nov 2026: "there is no visible portal to arathi highlands from hillsbrand foothill."

    The link was fine - registered both ways and walkable. What was missing was the interaction
    tile, so the renderer had nothing to draw and the player saw bare grass. Ten of the game's
    231 portals were in that state, and they were all in zones built by a handbuilt_* module
    that registers its doors in PortalManager and never calls set_tile for them.

    THE REAL BUG IS THAT THIS WAS EVER TWO LISTS. PortalManager._links decides where you can
    walk through; set_tile decides where you can SEE a door. Nothing forced them to agree, so a
    zone author had to remember both, and ten times somebody did not - which is the same "one
    rule, two implementations" shape as thirteen of the 31 Oct fixes. Deriving the marks from
    the links means a new portal cannot be invisible again: register it and it shows up.

    Only fills gaps. A zone that marks its own tile - a boat berth, a fel gate with its own
    art - keeps whatever it set.
    """
    from world.portal_manager import PortalManager
    from world.secrets import get_secrets
    secrets = get_secrets()
    marked = 0
    for src, doors in PortalManager()._links.items():
        zone = zones.get(src)
        if zone is None:
            continue
        for (x, y) in doors:
            if not (0 <= x < zone.width and 0 <= y < zone.height):
                continue
            if secrets.is_door(src, x, y):
                continue        # world/secrets.py puts a secret door down itself, later, unframed
            if zone.get_tile(x, y, "interaction") in ("portal", "boat"):
                continue
            zone.set_tile(x, y, "portal", "interaction")
            marked += 1
    return marked
