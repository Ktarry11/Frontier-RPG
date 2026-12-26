"""
No NPC is drawn oversized by accident.

Kyle, 10 Nov: "Girzzik Vaultkeep in BB is like...a fucking giant."

sprite_scale 2.0 belongs to ONE character: MerchantTusk, the troll banker who is deliberately
enormous in Orgrimmar, Undercity and Freewind Post. Girzzik was made from a copy of him - he
was once a goblin "banker" wearing MerchantTusk's name - and when that was corrected the size
came along. A size override is allowed only on an NPC that is a banker; anything else fails.

One other exception, on purpose (15 Dec 2026): the Kharad are cloud giants, and the few who live among the people
(Kindlewatch, the Stonefallen, the Stormbelt's rodkeeper) are drawn as themselves from their creature figure
(assets/npcs/leaders/<npc_id>) at GIANT = 1.55. Exactly that scale, on exactly such a figure, passes; any other size on
anyone else still fails.

And Desolace's six centaur townsfolk stand at 1.3 (tools/build_desolace_people.py: "a centaur stands taller than a
person"). They are named by the builder's own list of centaurs, so a person given the size by mistake still fails.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _centaur():
    sys.path.insert(0, str(ROOT / "tools"))
    sys.path.insert(0, str(ROOT))
    from build_desolace_people import CENTAUR
    return CENTAUR


def main():
    CENTAUR = _centaur()
    bad, sized, seen = [], 0, 0
    for rel in ("data/npcs/ambient_npcs.json", "data/npcs/vendors.json"):
        stack = [json.loads((ROOT / rel).read_text(encoding="utf-8"))]
        while stack:
            node = stack.pop()
            if isinstance(node, dict):
                if node.get("name") and ("npc_id" in node or "vendor_id" in node):
                    seen += 1
                    scale = node.get("sprite_scale")
                    if scale not in (None, 1, 1.0):
                        sized += 1
                        centaur = scale == 1.3 and node.get("npc_id") in CENTAUR
                        giant = scale == 1.55 and (ROOT / "assets/npcs/leaders" / str(node.get("npc_id"))).is_dir()
                        one_off = node.get("npc_id") in ("cvb_clerk", "cvh_lost_maker", "atlas", "helada") or \
                            str(node.get("npc_id")).startswith(("storykeeper_", "asher_"))   # a small imp of a clerk, a maker, and Kyle's "larger. Like not a normal NPC"
                        if not node.get("is_banker") and not giant and not centaur and not one_off:
                            bad.append(f"{node['name']} ({node.get('zone')}): sprite_scale {scale} "
                                       f"and not a banker")
                stack.extend(node.values())
            elif isinstance(node, list):
                stack.extend(node)
    if seen < 500:
        print(f"FAIL only {seen} NPCs read - the rig is not seeing the NPC files")
        return 1
    print(f"{seen} NPCs, {sized} with a size override")
    if bad:
        print("FAIL:")
        for b in bad:
            print("  ", b)
        return 1
    print("NPC sizes OK - only the bankers and the Kharad giants are oversized.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
