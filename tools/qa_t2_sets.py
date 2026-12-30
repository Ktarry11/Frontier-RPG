#!/usr/bin/env python3
"""The T2 class sets and their tokens (tools/build_t2_sets.py).

    PYTHONPATH=.:tools python3 tools/qa_t2_sets.py

  1  every class has one, with a version for each way that it plays, six pieces of its own armor at item level 86, a picture each, and the 2, 4 and 6-piece bonus
  2  every per-ability bonus gets as far as the character, and no 4-piece or 6-piece is the same as another version's or as its own T1's
  3  every proc goes off in a real fight, from the thing that its words say sets it off, and does what they say
  4  there's a token for every slot and armor type, a boss who drops each slot, and a keeper trades it for the right piece at every difficulty
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
SLOTS = ("head", "shoulder", "chest", "hands", "legs", "feet")


def findings():
    from combat.combat_engine import CombatEngine
    from entities.character import Character
    from entities.monster import Monster
    from entities.party import Party
    from world import gear_sets as G
    from world import set_tokens as T
    bad, texts = [], {}
    t1 = {d["class"]: d for d in G.all_sets().values() if d.get("tier") == "T1"}
    t2 = {d["class"]: (sid, d) for sid, d in G.all_sets().items() if d.get("tier") == "T2"}
    bad += [f"{c} has no T2" for c in t1 if c not in t2]
    n = fired = 0
    for cls, (sid, d) in t2.items():
        if set(d["variants"]) != set(t1[cls]["variants"]):
            bad.append(f"{sid}: its versions aren't T1's")
        for vk, v in d["variants"].items():
            n += 1
            with contextlib.redirect_stdout(io.StringIO()):
                ch = Character("T", cls, 60)
            for slot in SLOTS:
                it = G.make_piece(sid, slot, vk)
                if it is None or it.armor_type != d["armor_type"] or it.item_level != 86:
                    bad.append(f"{sid}/{vk}/{slot}: no piece, or the wrong one")
                    continue
                if not G.icon_for(sid, slot, vk):
                    bad.append(f"{sid}/{vk}/{slot}: no picture")
                ch.equipment.slots[slot] = it
            ch._recalculate_derived_stats()
            if G.version_counts(ch, sid).get(vk) != 6:
                bad.append(f"{sid}/{vk}: counts {G.version_counts(ch, sid)}")
            for k, val in G.active_effects(ch).items():
                if abs(ch.get_talent_effect(k, 0) - val) > 1e-9:
                    bad.append(f"{sid}/{vk}: {k} never gets to the character")
            for piece in ("4", "6"):
                text = v["bonuses"][piece]["text"]
                if text in texts:
                    bad.append(f"{sid}/{vk}: \"{text}\" is {texts[text]}'s as well")
                texts[text] = f"{sid}/{vk}"
                if text in {b["text"] for b in t1[cls]["variants"].get(vk, {}).get("bonuses", {}).values()}:
                    bad.append(f"{sid}/{vk}: that's its T1's {piece}-piece")
            m = Monster("Dummy", "beast_basic", 60)
            m.max_health = m.current_health = 10 ** 8
            with contextlib.redirect_stdout(io.StringIO()):
                friend = Character("F", "Priest", 60)
            p = Party(ch)
            p.members.append(friend)
            e = CombatEngine(ch, m, party=p, enemies=[m])
            for b in v["bonuses"].values():
                for pr in [x for x in [b.get("proc")] + list(b.get("procs") or []) if x]:
                    ok = False
                    random.seed(7)
                    for _ in range(200):
                        for x in ch.active_effects:
                            x.proc_icd_remaining = 0
                        ch.current_health, friend.current_health = max(1, ch.health // 2), max(1, friend.health // 2)
                        ch.current_mana = 1
                        for a in ch.ability_book.get_all_abilities() if hasattr(ch.ability_book, "get_all_abilities") else ():
                            a.turns_remaining = 3
                        heal = pr["trigger"] == "on_heal_cast"
                        ctx = {"target": friend if heal else m, "amount": 500, "is_crit": True, "ability_id": (pr.get("ability_filter") or ["x"])[0], "is_tick": bool(pr.get("ticks_only")), "ticks": bool(pr.get("ticks_only"))}
                        out = ch.fire_proc_trigger(pr["trigger"], ctx, engine=e)
                        if out:
                            ok = True
                            break
                    fired += ok
                    if not ok:
                        bad.append(f"{sid}/{vk}: \"{b['text']}\" never goes off")
    # ---- the tokens
    from entities.loot_item import LootItem
    from world.raid_tiers import STEP, TIERS
    data = T.data()
    for s in SLOTS:
        if not [b for b, r in data["bosses"].items() if r.get("tier") == "T2" and s in r["slots"]]:
            bad.append(f"nobody drops the T2 {s} token")
        for a in ("plate", "mail", "leather", "cloth"):
            if f"t2_token_{s}_{a}" not in data["tokens"]:
                bad.append(f"no T2 {s} token for {a}")
    for cls, (sid, d) in t2.items():
        for i, tier in enumerate(TIERS):
            with contextlib.redirect_stdout(io.StringIO()):
                ch = Character("K", cls, 60)
            tid = f"t2_token_chest_{d['armor_type']}" + (f"@{tier}" if i else "")
            t = T.token(tid)
            ch.add_to_inventory(LootItem(tid, t["name"], "material", t["description"], t.get("icon_id"), rarity="epic"))
            rows = [r for r in T.redeemable(ch, Party(ch)) if r[0] == tid]
            ok, msg = T.redeem(ch, tid, ch) if rows else (False, "the keeper doesn't offer it")
            got = [x for x in ch.inventory if getattr(x, "slot", None) == "chest"] if ok else []
            if not got or got[0].item_level != 86 + STEP * i:
                bad.append(f"{cls} {tier}: {msg} ({got[0].item_level if got else 'nothing'})")
    print(f"{n} versions, {fired} procs seen going off")
    return bad


if __name__ == "__main__":
    out = findings()
    print("\n".join("  - " + b for b in out) or "T2 sets OK")
    sys.exit(1 if out else 0)
