#!/usr/bin/env python3
"""A raid boss that dies in the middle of its short phase takes the phase with it (30 Dec 2026).

    PYTHONPATH=.:tools python3 tools/qa_short_ends.py

The Mourning Mother could bleed out while somebody was in her cloak, and then that one person had to finish off what was in there with them, by themselves, at five times her health. Every raid boss with a short phase is
killed in the middle of one here, and nobody may be left in another place, with nothing left standing that the phase brought in.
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


def findings():
    import fit_raids as F
    import sim_endgame as SE
    from combat import encounters as enc
    from combat.combat_engine import CombatEngine
    from combat.encounters.raid import RaidBoss
    from entities.party import Party
    bad, n = [], 0
    rig = F.Rig()
    with contextlib.redirect_stdout(io.StringIO()):
        party = [rig.RG.make(s, r, 75, rig.gen) for r, s in SE.PARTY]
    for zone, rows in F.RAIDS.values():
        for names in rows:
            random.seed(7)
            for c in party:
                c.current_health, c.active_effects, c._enc_place = c.health, [], None
            with contextlib.redirect_stdout(io.StringIO()):
                foes = [rig.cm.spawn_creature(x, level=60) for x in names]
                for m in foes:
                    m.spawn_zone = zone or "The Sunlit Canopy"
                p = Party(party[0])
                for c in party[1:]:
                    p.add_member(c)
                eng = CombatEngine(party[0], foes[0], party=p, enemies=foes)
            for s in [s for s in enc._scripts(eng) if isinstance(s, RaidBoss) and getattr(s, "SHORT", None)]:
                with contextlib.redirect_stdout(io.StringIO()):
                    try:
                        s.phase = 2
                        s.start_short()
                    except Exception as exc:                            # noqa: BLE001
                        bad.append(f"{names[0]}: the phase won't start by itself ({type(exc).__name__}: {exc})")
                        continue
                    if s.short is None:
                        continue
                    n += 1
                    s.boss.current_health = 0
                    enc.after_turn(eng, party[0])
                left = [e.name for e in s.adds("short")] if not s.boss.is_alive() else []
                away = [c.name for c in eng.combatants if getattr(c, "_enc_place", None) and c.is_alive() and not s.boss.is_alive()]
                if s.short is not None and not s.boss.is_alive():
                    bad.append(f"{names[0]}: {s.SHORT.get('name')} is still going with nobody running it")
                if left or away:
                    bad.append(f"{names[0]}: it's dead, and there's still {', '.join(left + away)}")
    return bad, n


if __name__ == "__main__":
    out, n = findings()
    print("\n".join(out) or f"{n} raid bosses killed in the middle of something, and every fight was over: OK")
    sys.exit(1 if out or n < 30 else 0)
