"""Cutscenes: the shots, where they trigger, and who has seen them. The game's first is the Crown (docs/crown_cutscene.md).

Kyle, 20 Nov 2026: "at the end of the ascent there is a mural, and when we get close it triggers. The mural has the 3
races on it, we go to touch it and it crumbles. Golden light floods into the room and we step out onto the crown of the
world tree and look over, we see a tiny STV as we are so high up, then we turn and see the countless islands and the
capital city."

HOW IT RUNS. A cutscene has its shots (ui/screens/cutscene_screen.py plays them), the tiles that trigger it, and where it
puts you when it ends. ZoneManager.move_player asks on_step() after every step; the first time a character steps on a
trigger tile the cutscene is marked seen (saved with the character, like found secrets) and handed to the overworld,
which plays it. Escape skips.

WHERE IT ENDS. The Crown's cutscene ends on the Sunward Crown, at the Mural Gate (tools/handbuilt_worldtree_sunward_
crown.py). After that the broken mural is the way through, both ways.

PROPS THAT CHANGE. A landmark can carry "cutscene_hide" (drawn until a cutscene is seen) or "cutscene_show" (drawn only
after): the Cloudbreak's mural, whole and then broken open (ui/tilemap_renderer.py asks shown()).
"""

#: cutscene id -> its shots and where it leaves you. A shot: (image, seconds, start rect, end rect, extras), the rects
#: being the part of the painting on screen as (x, y, w, h) fractions; extras: "shake", "flood_in" (light floods to white
#: over the end of the shot), "flood_out" (white fades down from the start), "text".
CS = "assets/ui/cutscenes/crown/"
ML = "assets/ui/cutscenes/mulgore_lookout/"
MA = "assets/ui/cutscenes/mulgore_across/"
TV = "assets/ui/cutscenes/thunvald/"
CUTSCENES = {
    "crown": dict(
        shots=[
            (CS + "cs1_chamber.png", 4.0, (0.0, 0.0, 1.0, 1.0), (0.08, 0.06, 0.84, 0.84), {}),
            (CS + "cs2_touch.png", 3.0, (0.04, 0.04, 0.92, 0.92), (0.08, 0.08, 0.84, 0.84), {}),
            (CS + "cs3_crumble.png", 3.0, (0.06, 0.06, 0.88, 0.88), (0.08, 0.08, 0.84, 0.84),
             {"shake": True, "flood_in": 1.4}),
            (CS + "cs4_crown.png", 4.0, (0.05, 0.05, 0.9, 0.9), (0.0, 0.0, 1.0, 1.0), {"flood_out": 1.6}),
            (CS + "cs5_looking_down.png", 5.0, (0.1, 0.0, 0.8, 0.8), (0.1, 0.2, 0.8, 0.8), {}),
            (CS + "cs6_islands.png", 7.0, (0.0, 0.12, 0.75, 0.75), (0.25, 0.12, 0.75, 0.75), {}),
        ],
        then=("The Sunward Crown", 100, 169),         # the Mural Gate: south of the gate, facing the Lookdown
    ),
    # MULGORE'S LOOKOUT (docs/mulgore_act2_plan.md, The Lookout): Keiko's ledge on the Torn Edge. The chasm, Bloodhoof's
    # fires on the far side, and the bluffs under the black sun. No destination: you're left standing on the ledge.
    "mulgore_lookout": dict(
        shots=[
            (ML + "ml1_the_ledge.png", 4.0, (0.0, 0.1, 0.9, 0.9), (0.1, 0.0, 0.9, 0.9), {}),
            (ML + "ml2_the_chasm.png", 5.0, (0.05, 0.0, 0.9, 0.9), (0.05, 0.1, 0.9, 0.9), {}),
            (ML + "ml3_bloodhoof_fires.png", 5.0, (0.0, 0.0, 1.0, 1.0), (0.2, 0.15, 0.7, 0.7), {}),
            (ML + "ml4_the_bluffs.png", 6.0, (0.1, 0.25, 0.8, 0.75), (0.0, 0.0, 1.0, 1.0), {}),
        ],
        then=None,
    ),
    # MULGORE, ACROSS (docs/mulgore_act3_plan.md, quest 19, the end of Act 3): Ottavin's engine lowers the bridge, the
    # army crosses the gorge with one figure walking out ahead, steps off onto the far side, and sees Bloodhoof held by
    # the demons. Kyle's four frames, 5 Dec 2026. The trigger is registered with Act 3's quests (not built yet).
    "mulgore_across": dict(
        shots=[
            (MA + "ma1_the_engine.png", 5.0, (0.0, 0.05, 0.85, 0.85), (0.15, 0.1, 0.85, 0.85), {}),
            (MA + "ma2_the_crossing.png", 6.0, (0.0, 0.1, 0.8, 0.8), (0.2, 0.1, 0.8, 0.8), {}),
            (MA + "ma3_the_far_side.png", 5.0, (0.1, 0.1, 0.8, 0.8), (0.05, 0.05, 0.9, 0.9), {}),
            (MA + "ma4_bloodhoof.png", 7.0, (0.0, 0.3, 0.7, 0.7), (0.0, 0.0, 1.0, 1.0), {}),
        ],
        then=None,
    ),
    # THUNVALD'S THREE WAYS IN (docs/thunvald_cutscene_prompts.md; Kyle, 27 Dec 2026: "I want cutscenes for each"). Each plays the first time that you go that way, and it leaves you where the door does.
    "thunvald_hook": dict(
        shots=[
            (TV + "th1_the_skiff.webp", 6.0, (0.0, 0.04, 0.8, 0.8), (0.2, 0.14, 0.8, 0.8), {}),
            (TV + "th2_the_hook.webp", 7.0, (0.14, 0.38, 0.6, 0.6), (0.0, 0.0, 1.0, 1.0), {}),
            (TV + "th3_hauled.webp", 4.5, (0.1, 0.16, 0.8, 0.8), (0.1, 0.0, 0.8, 0.8), {"shake": True}),
            (TV + "th4_the_rail.webp", 8.0, (0.34, 0.42, 0.55, 0.55), (0.0, 0.05, 1.0, 0.84), {}),
        ],
        then=None,
    ),
    "thunvald_zeppelin": dict(
        shots=[
            (TV + "tz1_casting_off.webp", 6.0, (0.0, 0.0, 0.8, 0.8), (0.2, 0.0, 0.8, 0.8), {}),
            (TV + "tz2_the_storm.webp", 5.5, (0.0, 0.12, 0.72, 0.72), (0.0, 0.0, 1.0, 1.0), {"shake": True}),
            (TV + "tz3_going_down.webp", 4.5, (0.1, 0.0, 0.85, 0.85), (0.15, 0.1, 0.85, 0.85), {"shake": True, "flood_in": 1.0}),
            (TV + "tz4_the_field.webp", 9.0, (0.16, 0.44, 0.62, 0.52), (0.0, 0.0, 1.0, 0.84), {"flood_out": 1.4}),
        ],
        then=None,
    ),
    "thunvald_stair": dict(
        shots=[
            (TV + "ts1_the_first_step.webp", 6.5, (0.2, 0.42, 0.6, 0.52), (0.0, 0.04, 1.0, 0.84), {}),
            (TV + "ts2_above_the_cloud.webp", 6.0, (0.0, 0.16, 0.82, 0.82), (0.18, 0.02, 0.82, 0.82), {}),
            (TV + "ts3_the_pines.webp", 6.5, (0.18, 0.32, 0.66, 0.66), (0.14, 0.0, 0.8, 0.8), {}),
            (TV + "ts4_the_gate.webp", 8.0, (0.0, 0.08, 1.0, 0.84), (0.21, 0.33, 0.6, 0.52), {}),
        ],
        then=None,
    ),
}
#: a cutscene for going through a door, the first time: (from, to) -> its id. on_arrive() plays it.
WAYS_IN = {("Aurelion", "Skarhavn"): "thunvald_hook", ("Durotar", "Sunnavang"): "thunvald_zeppelin", ("Hinterlands West", "Barskog"): "thunvald_stair"}

#: cutscene id -> the Collection keepsake that plays it again (docs/crown_cutscene.md, "Watching it again"): the account
#: learns it the first time any character sees the cutscene
KEEPSAKES = {"crown": "keepsake_mural_shard",
             "mulgore_lookout": "keepsake_lookout_map",      # Keiko's Map Page (Kyle, 5 Dec 2026)
             "mulgore_across": "keepsake_first_span_bolt",
             "thunvald_hook": "keepsake_small_lantern", "thunvald_zeppelin": "keepsake_ear_of_barley", "thunvald_stair": "keepsake_pine_scale"}   # A Bolt from the First Span (Act 3, 5 Dec 2026)


def _learn_keepsake(cid, commit=True):
    kid = KEEPSAKES.get(cid)
    if not kid:
        return
    try:
        from world import collection as C
        C.grant(kid, commit=commit)
    except Exception:
        pass


#: zone -> [(cutscene id, trigger tiles)]: filled by the maps that hold them (tools/handbuilt_worldtree_cloudbreak.py)
TRIGGERS = {}


def register_trigger(zone, cutscene, tiles, during_quest=None):
    """during_quest: the trigger only fires while that quest is in progress (Mulgore's lookout fires on The Lookout)."""
    TRIGGERS.setdefault(zone, []).append((cutscene, set(map(tuple, tiles))))
    if during_quest:
        DURING[cutscene] = during_quest


#: cutscene id -> the quest that has to be in progress for its trigger to fire
DURING = {}


def _ready(cid):
    """A cutscene plays only once every frame it needs is on disk; until then its trigger stays armed (Mulgore's
    lookout was wired before Kyle painted it, and its quest finishes either way)."""
    import os
    cs = CUTSCENES.get(cid)
    return bool(cs) and all(os.path.exists(shot[0]) for shot in cs["shots"])


def _quest_open(qid):
    try:
        from world.quest_manager import get_quest_manager
        from world.quest import QuestStatus
        q = get_quest_manager().quests.get(qid)
    except Exception:
        return False
    return q is not None and q.status in (QuestStatus.ACTIVE, QuestStatus.READY_TO_TURN_IN)


class CutsceneManager:
    def __init__(self):
        self.seen = set()
        self.pending = None

    def on_step(self, zone_name, x, y):
        """The player stepped on (x, y). Returns a cutscene id the first time one of its trigger tiles is stepped on."""
        for cid, tiles in TRIGGERS.get(zone_name, ()):
            if (x, y) in tiles and cid not in self.seen:
                if not _ready(cid) or (cid in DURING and not _quest_open(DURING[cid])):
                    continue
                self.seen.add(cid)
                _learn_keepsake(cid)
                return cid
        return None

    def on_arrive(self, came_from, zone_name):
        """You've just gone through a door. Returns a cutscene id the first time that it's one of WAYS_IN, once its paintings are there."""
        cid = WAYS_IN.get((came_from, zone_name))
        if not cid or cid in self.seen or not _ready(cid):
            return None
        self.seen.add(cid)
        _learn_keepsake(cid)
        return cid

    def shown(self, lm):
        hide = lm.get("cutscene_hide")
        if hide and hide in self.seen:
            return False
        show = lm.get("cutscene_show")
        return not show or show in self.seen

    def destination(self, cid, zones):
        """(zone, x, y) to put the player when the cutscene ends, or None to leave them where they are."""
        to, x, y = CUTSCENES[cid].get("then") or (None, None, None)
        if not to or to not in zones:
            return None
        if x is None:
            try:
                from world.portal_manager import get_portal_manager
                arr = getattr(get_portal_manager(), "arrival_for", None)
                spot = arr(to) if arr else None
            except Exception:
                spot = None
            if not spot:
                return None
            x, y = spot
        return (to, x, y)

    # ------------------------------------------------------------------ save
    def to_dict(self):
        return {"seen": sorted(self.seen)}

    def load_dict(self, data):
        self.seen = set((data or {}).get("seen") or [])
        self.pending = None
        for cid in self.seen:              # a character who saw it before the keepsake existed still earns it
            _learn_keepsake(cid, commit=False)


_cutscenes = None


def get_cutscenes():
    global _cutscenes
    if _cutscenes is None:
        _cutscenes = CutsceneManager()
    return _cutscenes
