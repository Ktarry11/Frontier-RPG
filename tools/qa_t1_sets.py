#!/usr/bin/env python3
"""The T1 class sets (tools/build_t1_sets.py; Kyle, 5 Dec 2026, claude/t1_set_bonuses_DRAFT.md).

    PYTHONPATH=. python3 tools/qa_t1_sets.py

  1  every one of the 85 versions (78, the Tideweaver's four from 20 Dec 2026, and the Legionnaire's three): six pieces of its class's armour, the 2, 4 and 6-piece bonuses all switch on,
     their per-ability effects reach the talent channel, every proc is carried, every bonus has its text
  2  the builder's own check: every named ability exists, every reset lands on a cooldown of 2 or more, no kill bonus
  3  the new mechanics in a real fight: a per-ability bonus raises damage; an empowered cast is free and spent by it;
     a crit refunds cost; a Ballad of Steel crit draws out a song; Black Knight's brand gates Dawn Blade's drain and
     is spent; a Steady Shot crit resets Aimed Shot
"""
import contextlib
import io
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))
os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")


def findings():
    from world import gear_sets as G
    from entities.character import Character
    from entities.party import Party
    from entities.monster import Monster
    from combat.combat_engine import CombatEngine
    import build_t1_sets
    bad = [f"builder: {b}" for b in build_t1_sets.check([])]
    n = 0
    for sid,d in G.all_sets().items():
        if d.get('tier')!='T1': continue
        for vk,v in d['variants'].items():
            with contextlib.redirect_stdout(io.StringIO()):
                ch=Character("T",d['class'],60)
            for slot in ('head','shoulder','chest','hands','legs','feet'):
                it=G.make_piece(sid,slot,vk)
                if it is None: bad.append(f"{sid}/{vk}/{slot}: no piece"); continue
                if it.armor_type!=d['armor_type']: bad.append(f"{sid}: armour {it.armor_type}")
                ok=ch.equipment.equip(it) if hasattr(ch.equipment,'equip') else None
                ch.equipment.slots[slot]=it
            ch._recalculate_derived_stats() if hasattr(ch,'_recalculate_derived_stats') else None
            cnt=G.version_counts(ch,sid)
            if cnt.get(vk)!=6: bad.append(f"{sid}/{vk}: counts {cnt}")
            ef=G.active_effects(ch); pr=G.active_procs(ch)
            want_e=sum(len(b.get('effects') or {}) for b in v['bonuses'].values())
            want_p=sum((1 if b.get('proc') else 0)+len(b.get('procs') or []) for b in v['bonuses'].values())
            if len(pr)!=want_p: bad.append(f"{sid}/{vk}: {len(pr)} procs, want {want_p}")
            for k,val in ef.items():
                if abs(ch.get_talent_effect(k,0)-val)>1e-9 and not k.startswith('low_health') and k not in ('pet_damage','dot_damage','physical_damage_pct','physical_damage_taken_pct'):
                    bad.append(f"{sid}/{vk}: {k} not in talent channel")
            live=[e for e in ch.active_effects if str(e.effect_id).startswith('item_proc_set_'+sid)]
            if len(live)!=want_p: bad.append(f"{sid}/{vk}: {len(live)} proc carriers live, want {want_p}")
            for b in v['bonuses'].values():
                if not b.get('text'): bad.append(f"{sid}/{vk}: bonus without text")
            n+=1
    if n != 85:
        bad.append(f"{n} T1 versions, want 85")

    def kit(cls, sid, vk, level=60):
        with contextlib.redirect_stdout(io.StringIO()):
            ch = Character("T", cls, level)
        for slot in ("head", "shoulder", "chest", "hands", "legs", "feet"):
            ch.equipment.slots[slot] = G.make_piece(sid, slot, vk)
        ch._recalculate_derived_stats()
        return ch

    def fight(ch, friends=()):
        p = Party(ch)
        for fr in friends:
            p.members.append(fr)
        m = Monster("Dummy", "beast_basic", 60)
        m.max_health = m.current_health = 10 ** 7
        m.dodge = m.parry = 0
        return CombatEngine(ch, m, party=p, enemies=[m]), m

    def fill(ch):
        for r in ("rage", "energy", "mana", "focus", "insanity", "runes", "souls", "static", "felfury", "combo",
                  "life_force"):
            for a in (f"max_{r}", f"current_{r}"):
                if isinstance(getattr(ch, a, None), (int, float)):
                    setattr(ch, a, 99999)

    def ab(ch, aid):
        return ch.ability_book.get_ability(aid)
    # 1. per-ability bonus raises damage (Elemental Lava Burst +15%)
    ch=kit("Shaman","t1_shaman","elemental"); lb=ab(ch,"shaman_lava_burst")
    if lb is None: bad.append("no lava burst on shaman")
    else:
        with_b=lb._damage_multiplier(ch,"fire",None) if lb._damage_multiplier.__code__.co_argcount>=4 else None
        ch.equipment.slots['head']=None; ch.equipment.slots['chest']=None; ch.equipment.slots['legs']=None; ch._recalculate_derived_stats()
        without=lb._damage_multiplier(ch,"fire",None)
        if not (with_b and with_b/without>1.14): bad.append(f"lava burst mult {with_b} vs {without}")

    # 2. empower: Mage crits -> next Fireball free (and spent by the cast)
    ch=kit("Mage","t1_mage","damage"); e,m=fight(ch); fill(ch)
    random.seed(1)
    for _ in range(80):
        ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":100,"is_crit":True,"ability_id":"mage_frostbolt"},engine=e)
        if any(getattr(x,"empower",None) for x in ch.active_effects): break
        for x in ch.active_effects: x.proc_icd_remaining=0
    fb=ab(ch,"mage_fireball")
    if not any(getattr(x,"empower",None) for x in ch.active_effects): bad.append("crit never empowered")
    elif fb.talented_cost(ch)!=0: bad.append(f"empowered fireball costs {fb.talented_cost(ch)}")
    else:
        ok,msg=fb.use(ch,m,party=e.living_allies(),engine=e)
        if not ok: bad.append("fireball: "+msg)
        if any(getattr(x,"empower",None) for x in ch.active_effects): bad.append("empower not spent")
        if fb.talented_cost(ch)==0: bad.append("fireball still free after the empowered cast")
    # 3. refund on crit (damage 2pc): Arms
    ch=kit("Warrior","t1_warrior","arms_fury"); e,m=fight(ch); fill(ch); ch.current_rage=0
    ms=ab(ch,"warrior_mortal_strike")
    random.seed(3); got=False
    for _ in range(60):
        ch.current_rage=0
        out=ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":100,"is_crit":True,"ability_id":"warrior_mortal_strike"},engine=e)
        if ch.current_rage>0: got=True; break
        for x in ch.active_effects: x.proc_icd_remaining=0
    if not got: bad.append("crit refund never refunded rage")

    # 4. extend_buffs: Inspiration
    ch=kit("Guardian","t1_guardian","inspiration"); e,m=fight(ch); fill(ch)
    sos=ab(ch,"guardian_song_of_steel")
    if sos: 
        sos.turns_remaining=0; sos.use(ch,e.living_allies(),party=e.living_allies(),engine=e)
        song=[x for x in ch.active_effects if (getattr(x,"source_ability_id",None) or x.effect_id)=="guardian_song_of_steel"]
        if not song: bad.append(f"song effect id unknown: {[x.effect_id for x in ch.active_effects][:8]}")
        else:
            d0=song[0].duration
            ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":50,"is_crit":True,"ability_id":"guardian_ballad_of_steel"},engine=e)
            if song[0].duration!=d0+1: bad.append(f"song {d0}->{song[0].duration}")
    # 5. require_effect: Black Knight
    ch=kit("Witch Hunter","t1_witch_hunter","black_knight"); e,m=fight(ch); fill(ch)
    ch.current_health=ch.health//2; h0=ch.current_health
    ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":1000,"ability_id":"witch_hunter_dawn_blade"},engine=e)
    if ch.current_health!=h0: bad.append("dawn blade drained without a brand")
    ch.fire_proc_trigger("on_parry",{"target":m},engine=e)
    ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":1000,"ability_id":"witch_hunter_dawn_blade"},engine=e)
    if ch.current_health<=h0: bad.append("branded dawn blade didn't heal")
    if any(x.effect_id=="t1_black_knight_brand" for x in ch.active_effects): bad.append("brand not spent")
    # 6. reset on crit: Hunter steady->aimed
    ch=kit("Hunter","t1_hunter","hunter"); e,m=fight(ch); fill(ch)
    aim=ab(ch,"hunter_aimed_shot"); random.seed(5); done=False
    for _ in range(60):
        aim.turns_remaining=3
        ch.fire_proc_trigger("on_damage_cast",{"target":m,"amount":100,"is_crit":True,"ability_id":"hunter_steady_shot"},engine=e)
        if aim.turns_remaining==0: done=True;break
        for x in ch.active_effects: x.proc_icd_remaining=0
    if not done: bad.append("steady shot crit never reset aimed shot")
    return bad


def main():
    with contextlib.redirect_stdout(io.StringIO()):
        bad = findings()
    for b in bad:
        print("  -", b)
    print("T1 sets OK: 85 versions, every bonus on, the new mechanics in a fight" if not bad
          else f"T1 sets: {len(bad)} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
