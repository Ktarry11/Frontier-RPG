#!/usr/bin/env python3
"""The recruits' own recipes (tools/signature_list.py, world/signatures.py): all 1,280 can be made, by the one person and nobody else, they do what they say, and nothing in the world sells one.

    PYTHONPATH=.:tools python3 tools/qa_signatures.py [folder for pictures]
"""
import contextlib
import io
import json
import os
import re
import sys
from pathlib import Path

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]


def used(o, S, *types):
    c = S.consumable(o.get("consumable_id")) or {}
    return c.get("consumable_type") in types


#: what each trade can turn out
MAKES = {
    "blacksmithing": lambda o, S: o["kind"] in ("armor", "weapon") and (o.get("armor_type") in ("plate", "mail") or o.get("weapon_type") in ("sword_1h", "sword_2h", "mace_1h", "mace_2h", "axe_1h", "axe_2h", "dagger", "fist_weapon", "polearm", "shield")),
    "leatherworking": lambda o, S: o["kind"] == "armor" and (o["armor_type"] in ("leather", "mail") or o["slot"] == "back") or (S.enchant(o.get("material_id")) or {}).get("group") == "armor_kit",
    "tailoring": lambda o, S: o["kind"] == "armor" and o["armor_type"] == "cloth" or (S.enchant(o.get("material_id")) or {}).get("group") == "legs",
    "woodworking": lambda o, S: o["kind"] == "fixed" or o.get("weapon_type") in ("staff", "wand", "bow", "crossbow", "polearm", "shield", "tome", "libram", "totem", "idol"),
    "engineering": lambda o, S: o["kind"] == "fixed" or o.get("weapon_type") in ("gun", "crossbow") or o.get("slot") in ("head", "hands", "waist") or used(o, S, "explosive", "status_potion"),
    "jewelcrafting": lambda o, S: o["kind"] == "fixed" or o.get("slot") in ("ring", "neck") or S.gem(o.get("material_id")) is not None,
    "enchanting": lambda o, S: (S.enchant(o.get("material_id")) or {"group": "legs"})["group"] not in ("legs", "armor_kit"),
    "runecrafting": lambda o, S: S.rune(o.get("material_id")) is not None,
    "alchemy": lambda o, S: used(o, S, "elixir", "status_potion", "explosive", "mana_potion"),
    "cooking": lambda o, S: used(o, S, "meal", "drink"),
    "first_aid": lambda o, S: used(o, S, "bandage", "tent", "status_potion")}


def icon(i):
    return any((ROOT / f"assets/icons/{d}/{i}.png").is_file() for d in ("materials", "gear", "consumables")) or any((ROOT / "assets/gathering_nodes").rglob(f"{i}.png"))


def main():
    bad, wears = [], {}

    def check(ok, what):
        if not ok:
            bad.append(what)
    with contextlib.redirect_stdout(io.StringIO()):
        import pygame
        pygame.init()
        screen = pygame.display.set_mode((1280, 720))
        from entities.character import Character
        from entities.consumable_manager import get_consumable_manager
        from entities.party import Party
        from world import party_trades as T
        from world import recruit_trades as RT
        from world import signatures as S
        from world.crafting_manager import get_crafting_manager
        from world.gathering_manager import get_gathering_node_manager
        from world.recruit_manager import get_recruit_manager
        cm, gm, cons, rm = get_crafting_manager(), get_gathering_node_manager(), get_consumable_manager(), get_recruit_manager()
        me = Character("Hero", "Shaman", 60)
        party = Party(me)
    recipes = S.data()["recipes"]
    check(len(recipes) == 8 * len(RT.trades()), f"{len(recipes)} recipes for {len(RT.trades())} people")
    names = [r["name"] for r in recipes.values()]
    check(len(set(names)) == len(names), "two have the same name")
    ordinary = {r["name"] for d in json.loads((ROOT / "data/crafting/recipes.json").read_text(encoding="utf-8"))["professions"].values() for r in d["recipes"].values()} | {c["name"] for c in cons.consumables_db.values()}
    check(not set(names) & ordinary, f"already something else's name: {sorted(set(names) & ordinary)}")
    check(not any(str(k).startswith("sig_") for k in cons.consumables_db), "a signature's on the list that shops go through")
    from world.recipe_manager import _load_all_recipes
    check(not any(k.startswith("sig_") for k in _load_all_recipes()), "a signature's in the ordinary recipe book")
    kinds = {}
    from entities.loot_generator import LootGenerator
    gen = LootGenerator()
    pieces = [gen.generate_armor_piece(slot=x, armor_type="plate", stat_template="str_physical", item_level=50, rarity="rare") for x in ("chest", "legs", "hands", "feet", "wrist", "back")] + [gen.generate_armor_piece(slot="ring", armor_type="accessory", stat_template="int_caster", item_level=60, rarity="rare")] + [gen.generate_weapon(slot=a, weapon_type=b, stat_template="int_caster", item_level=50, rarity="rare") for a, b in (("main_hand", "mace_2h"), ("off_hand", "tome"), ("main_hand", "sword_1h"))]
    for rid in RT.trades():
        with contextlib.redirect_stdout(io.StringIO()):
            who = Character(rm.recruits[rid].name, rm.recruits[rid].char_class, 60)
        who.recruit_id = rid
        RT.settle(who)
        trade = S.trade_of(who)
        for sid, r in S.of(who).items():
            need = r["skill_required"]
            who.profession_skills[trade] = need - 1
            check(not who.knows_recipe(sid), f"{sid} is known too soon")
            who.profession_tiers[trade] = 3
            who.gain_profession_skill(trade, 1)
            check(who.knows_recipe(sid) and S.NEWS and r["name"] in S.NEWS.pop(), f"{sid} isn't thought up at {need}")
            me.materials[:], me.consumables[:], me.inventory[:] = [], [], []
            for mid, n in [*r["inputs"].items(), *([(r["tool"], 1)] if r.get("tool") else [])]:
                m = gm.make_material_instance(mid)
                m.quantity = n
                me.add_material(m)
            check(not me.knows_recipe(sid) and not cm.can_craft(me, trade, sid), f"{sid}: you can make it yourself")
            hands = T.of(who, me)
            check(cm.can_craft(hands, trade, sid), f"{sid} can't be made")
            ok, said, thing = cm.craft(hands, trade, sid)
            check(ok and thing is not None and all(m.material_id in (sid, r.get("tool")) for m in me.materials), f"{sid}: {said}")
            if not ok:
                continue
            out, made = r["output"], r["trade"]
            kinds[out["kind"]] = kinds.get(out["kind"], 0) + 1
            check(MAKES[made](out, S), f"{sid} ({r['name']}): that isn't {made}")
            if out["kind"] in ("fixed", "armor", "weapon"):
                check(thing.item_level <= 60 and thing.rarity in ("uncommon", "rare") and thing in me.inventory and thing.name == r["name"], f"{sid} is a bad piece")
                relic = getattr(thing, "weapon_type", None) in ("totem", "idol", "libram") and thing.item_level >= 42      # a relic does something from 40 on
                check(bool(thing.proc) == (out["kind"] == "fixed" or r["skill_required"] == 300 or relic), f"{sid} proc")
                from entities.item_budget import budget_ratio
                got = budget_ratio(out["item"])
                check(got is None or out["kind"] == "fixed" or got <= 1.12, f"{sid} spends {got} of its budget")
                from entities.proficiency import can_equip
                can = can_equip(who, thing)
                wears.setdefault(rid, []).append(bool(can[0] if isinstance(can, tuple) else can))
                continue
            if out["kind"] == "material":
                m = next((m for m in me.materials if m.material_id == sid), None)
                check(m is not None and m.name == r["name"] and icon(m.icon_id), f"{sid} isn't in your bags, or has no picture")
                if m is None:
                    continue
                again = type(m).from_dict(m.to_dict()) if hasattr(type(m), "from_dict") else m
                check(again.material_id == sid, f"{sid} doesn't survive a save")
                if S.enchant(sid):
                    from world import enchanting as E
                    e = S.enchant(sid)
                    piece = next((i for i in pieces if E.fits(i, sid)), None)
                    check(piece is not None, f"{sid} goes on nothing")
                    if piece:
                        ok, said = E.apply(me, piece, sid)[:2]
                        check(ok and piece.enchant_id == sid and (E.stats(piece) or E.proc(piece)), f"{sid}: {said}")
                elif S.rune(sid):
                    from world import runes as R
                    me.soul_runes = [None] * 4
                    ok, said = R.imprint(me, me, 0, sid)
                    eff = R.effects(me)
                    check(ok and all(abs(eff.get(k, 0) - v) < .001 for k, v in S.rune(sid)["effects"].items()), f"{sid}: {said} {eff}")
                    me.soul_runes = [None] * 4
                else:
                    from world import jewelcrafting as J
                    check(J.is_cut_gem(sid) and J.cut(sid)["stats"], f"{sid} is no gem")
                continue
            d = S.consumable(sid)
            got = next((c for c in me.consumables if c.consumable_id == sid), None)
            check(got is not None and got.quantity >= r["count"], f"{sid} isn't in your bags")
            if d["consumable_type"] in ("tent", "bandage", "mana_potion"):
                if d["consumable_type"] == "bandage":
                    with contextlib.redirect_stdout(io.StringIO()):
                        hurt = Character("Hurt", "Shaman", 60)
                    hurt.current_health = 1
                    check(got.use(hurt) and hurt.current_health > 1, f"{sid} heals nothing")
                elif d["consumable_type"] == "tent":
                    check((ROOT / d["picture"]).is_file(), f"{sid} has nothing to stand up")
                check(type(got).from_dict(got.to_dict()).consumable_id == sid, f"{sid} doesn't survive a save")
                continue
            check((ROOT / f"assets/icons/consumables/{sid}.png").is_file(), f"{sid} has no picture")
            kinds[d["consumable_type"]] = kinds.get(d["consumable_type"], 0) + 1
            with contextlib.redirect_stdout(io.StringIO()):
                user = Character("User", "Shaman", 60)
                foe = Character("Foe", "Warrior", 60)
            fight = d["consumable_type"] in ("status_potion", "explosive")
            full = foe.current_health
            check(got.use(user, [], enemies=[foe]) if fight else got.use(user), f"{sid} can't be used")
            for _ in range(8):                                  # somebody can dodge one
                if d["consumable_type"] == "explosive" and foe.current_health == full:
                    user.consumable_cooldown, got.quantity = 0, 3
                    got.use(user, [], enemies=[foe])
            if d["consumable_type"] == "explosive":
                check(foe.current_health < full, f"{sid} hurts nobody")
            elif d.get("stat_bonuses"):
                on = {**(user.get_active_buff_stats() if hasattr(user, "get_active_buff_stats") else {})}
                check(all(on.get(k, 0) >= v for k, v in d["stat_bonuses"].items()), f"{sid} gives {on}, and it says {d['stat_bonuses']}")
            else:
                check(any(e.effect_id == sid for e in user.active_effects), f"{sid} does nothing")
            for n in re.findall(r"\d[\d,]*", d["description"].split(". ")[0]):
                check(int(n.replace(",", "")) > 0, f"{sid} says {n}")
            again = type(got).from_dict(got.to_dict())
            check(again is not None and again.consumable_id == sid, f"{sid} doesn't survive a save")
    # the page
    with contextlib.redirect_stdout(io.StringIO()):
        from shot_screen import StubSM
        from ui.screens.professions_screen import ProfessionsScreen
        ama = rm.recruits["ama_priest"].build_character(7)
        party.members.append(ama)
        scr = ProfessionsScreen(StubSM(me, party))
        check("signature" not in dict(scr._tab_list()), "you've got a Signature page")
        scr.subject = ama
        scr.active_tab = "signature"
        scr.render(screen)
        check("signature" in dict(scr._tab_list()) and not scr.craft_recipe_rects, "Ama at 28 has something of her own already")
        ama.profession_tiers["tailoring"], ama.profession_skills["tailoring"] = 3, 280
        scr.render(screen)
        check(len(scr.craft_recipe_rects) == 7, f"Ama at 280 has {len(scr.craft_recipe_rects)}")
        if len(sys.argv) > 1:
            pygame.image.save(screen, f"{sys.argv[1]}/signature.png")
    none = [k for k, v in wears.items() if not any(v)]
    if none:
        print(f"makes gear, and none of it for themselves: {none}")
    for b in bad[:40]:
        print("  -", b)
    print(f"signatures: {len(recipes)} made, {kinds}, {'OK' if not bad else f'FAIL ({len(bad)})'}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
