"""
Every faction's shoulder inscriptions and leg wraps. Kyle, 11 Dec 2026: "Shoulder enchants and legs can be from rep,
one use items. All around similar strength. Blue at revered and purple at exhaulted", then "For ALL factions".

Each quartermaster sells ten scrolls at Revered (blue) and ten at Exalted (purple): five roles, on the shoulders and on
the legs. A scroll is used up when it's read onto the gear (world/enchanting.apply), and it needs the standing it's
sold at (world/rep_items.py).

ROLES. Every faction covers the same five, so nobody is pigeonholed: a fighter's (attack power at the core, so
strength and agility both use it), a caster's (spell power, or two schools a class casts together), a healer's, a
tank's (stamina at the core, nothing a bear or a shieldless tank can't use) and a hybrid's (attack power and spell
power together). Kyle, then: "They should all be different right. Don't cheap out." So each faction names its own
roles, mixes its own stats on the shoulders and again on the legs, and writes its own line on the scroll (DESIGNS).

NUMBERS. The formula every enchantment is held to (tools/qa_enchanting.py): level 60 x 0.36 x 1.3 x the slot's share.
Shoulders keep their share of 0.5 (14 points); legs take 0.65 (18 points). The Exalted purple is 1.3 times the
Revered blue. Every faction's scroll is worth the same points; only the mix differs.

The Argent Dawn's four classic inscriptions (tools/plaguelands_inscriptions.py) are its Revered Vengeance, Discipline,
Faith and Warding shoulders, restatted here to the same numbers. The Pale Flame keeps its four hybrids beside these.

    PYTHONPATH=. python3 tools/faction_enchants.py

install() is idempotent. plaguelands_inscriptions.install() calls it, so tools/build_enchanting.py and
tools/build_plaguelands_rewards.py keep these. The shelves are written by many builders; tools/qa_faction_enchants.py
(in the gate) fails if a rebuild drops them, and rerunning this puts them back.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENCH = ROOT / "data/enchanting/enchants.json"
MATS = ROOT / "data/gathering/materials.json"
FACS = ROOT / "data/factions/factions.json"

LEVEL = 60
ARMOR_SCALE = 8         # armour on an enchantment is priced 8x cheaper (world/enchanting.ENCHANT_ARMOR_SCALE)
SHARES = {"shoulder": 0.5, "legs": 0.65}
EPIC = 1.3
#: (slot, quality) -> price in copper. Legs carry more points than shoulders, so they cost a step more.
PRICE = {("shoulder", "rare"): 200000, ("shoulder", "epic"): 400000,     # 20 gold, 40 gold
         ("legs", "rare"): 250000, ("legs", "epic"): 500000}             # 25 gold, 50 gold
SELL = {"rare": 2500, "epic": 5000}

#: role -> (default title word, hybrid). Each faction names its own and mixes its own stats (DESIGNS).
ROLES = {
    "vengeance": ("Vengeance", False),      # fighters: attack power at the core, so strength and agility both use it
    "discipline": ("Discipline", False),    # casters: spell power, or two schools a class casts together
    "faith": ("Faith", False),              # healers: healing at the core
    "warding": ("Warding", False),          # tanks: stamina at the core, nothing a bear or a shieldless tank can't use
    "concord": ("Concord", True),           # hybrids: attack power and spell power together
}
#: stat shorthand in DESIGNS
ABBR = {"ap": "attack_power", "str": "strength", "agi": "agility", "sta": "stamina", "int": "intellect",
        "spi": "spirit", "sp": "spell_power", "hp": "healing_power", "mp5": "mp5", "hit": "hit_rating",
        "crit": "crit_chance_physical", "scrit": "crit_chance_spell", "haste": "haste", "pen": "spell_penetration",
        "def": "defense_rating", "dodge": "dodge_rating", "armor": "armor", "fire": "fire_spell_power",
        "frost": "frost_spell_power", "arcane": "arcane_spell_power", "shadow": "shadow_spell_power",
        "nature": "nature_spell_power", "holy": "holy_spell_power"}
#: faction -> (the word its scrolls carry, its line on every scroll,
#:             {role: (title, shoulder mix, legs mix)}). A mix's weights are its shares of the points.
#: Kyle, 11 Dec 2026: "They should all be different right. Don't cheap out." Same points everywhere ("All around
#: similar strength"); the stats, the names and the words are each faction's own. Two-school casters only.
DESIGNS = {
    "crimson_codex": ("Crimson", "Written in a hand that's still arguing with itself.", {
        "vengeance": ("Bloodquill", "ap3 crit1", "ap3 hit1 sta1"),
        "discipline": ("Marginalia", "arcane1 fire1 int1", "sp3 scrit1 pen1"),
        "faith": ("Rubric", "hp3 int1", "hp3 mp5 1 spi1"),
        "warding": ("Bound Spine", "sta2 def2 armor1", "sta2 dodge1 def1"),
        "concord": ("Illumination", "ap1 sp1 int1", "ap2 sp2 haste1")}),
    "orgrimmar": ("Orgrimmar", "Stamped in red clay by a quartermaster who's seen everything.", {
        "vengeance": ("Red Stone", "ap2 sta1 crit1", "ap3 haste1"),
        "discipline": ("Spirit-Fire", "fire1 nature1 int1", "sp3 hit1"),
        "faith": ("Far Seer", "hp3 spi1", "hp3 mp5 1 sta1"),
        "warding": ("Timber Wall", "sta3 armor1", "sta2 def2 dodge1"),
        "concord": ("Warsong", "ap2 sp1 sta1", "ap1 sp1 str1 int1")}),
    "darkspear_tribe": ("Darkspear", "Smells faintly of the islands, and of whoever tried to take them.", {
        "vengeance": ("Headhunter", "ap2 hit1", "ap2 agi1 crit1"),
        "discipline": ("Hex", "shadow1 nature1 scrit1", "sp2 haste1 int1"),
        "faith": ("Loa's Breath", "hp2 haste1", "hp3 spi1 int1"),
        "warding": ("Echo Isle", "sta2 dodge2", "sta2 def1 dodge1 armor1"),
        "concord": ("Shadow Hunter", "ap1 sp1 haste1", "ap2 sp1 agi1 int1")}),
    "the_forsaken": ("Forsaken", "The ink is an apothecary's, and you'd rather not ask what's in it.", {
        "vengeance": ("Deathstalker", "ap2 crit1", "ap2 hit1 haste1"),
        "discipline": ("Apothecary", "shadow1 frost1 int1", "sp2 pen1 scrit1"),
        "faith": ("Grim Mercy", "hp2 int1 mp5 1", "hp3 spi1 sta1"),
        "warding": ("Grave-Cold", "sta2 def1 armor1", "sta3 dodge1"),
        "concord": ("Royal Will", "ap1 sp1 sta1 int1", "ap1 sp1 sta1 hit1")}),
    "steamwheedle_cartel": ("Cartel", "Comes with a receipt, and the receipt has terms.", {
        "vengeance": ("Hired Gun", "ap2 hit1 sta1", "ap3 crit1"),
        "discipline": ("Dividend", "sp2 haste1", "sp2 int1 spi1"),
        "faith": ("Insurance", "hp2 sta1 mp5 1", "hp3 haste1"),
        "warding": ("Liability", "sta2 armor2", "sta2 def1 dodge1 hit1"),
        "concord": ("Middleman", "ap1 sp1 crit1", "ap1 sp1 int1 agi1")}),
    "thunder_bluff": ("Earthmother", "Blessed on the mesa, by people who still call it home.", {
        "vengeance": ("Plainsrunner", "ap2 sta2", "ap3 haste1"),
        "discipline": ("Mesa Storm", "nature1 arcane1 int1", "sp2 scrit1 hit1"),
        "faith": ("Mulgore Rain", "hp2 spi2", "hp3 mp5 1"),
        "warding": ("Bloodhoof", "sta3 dodge1", "sta2 armor1 def2"),
        "concord": ("Sunwalker", "ap1 sp1 str1 int1", "ap1 sp1 sta1 haste1")}),
    "booty_bay_authority": ("Harbour", "Port Authority seal, three signatures, one of them forged.", {
        "vengeance": ("Cutlass", "ap2 crit1", "ap2 agi1 hit1"),
        "discipline": ("Lighthouse", "fire1 arcane1 scrit1", "sp3 int1"),
        "faith": ("Harbour Surgeon", "hp3 mp5 1", "hp2 int1 haste1"),
        "warding": ("Breakwater", "sta2 def1 dodge1", "sta3 armor1"),
        "concord": ("Port Authority", "ap1 sp1 hit1", "ap2 sp2 sta1")}),
    "the_ashclaim": ("Ashclaim", "Still warm from the forge, and legally somebody else's.", {
        "vengeance": ("Forgeclaim", "ap2 str1", "ap2 crit1 sta1"),
        "discipline": ("Slagfire", "fire1 shadow1 int1", "sp2 haste1 pen1"),
        "faith": ("Ember Mender", "hp2 int1 spi1", "hp3 sta1"),
        "warding": ("Anvil", "sta2 armor1 def1", "sta2 def2 dodge1"),
        "concord": ("Deed-Holder", "ap2 sp1 str1", "ap1 sp1 crit1 sta1")}),
    "emerald_reclamation": ("Emerald", "Pressed from a leaf off a grove the Legion doesn't have any more.", {
        "vengeance": ("Groveguard", "ap2 agi1", "ap2 haste1 sta1"),
        "discipline": ("Purge", "fire1 nature1 scrit1", "sp2 int1 hit1"),
        "faith": ("Sapling", "hp2 mp5 1", "hp2 spi1 int1"),
        "warding": ("Treant Bark", "sta2 armor2", "sta2 dodge1 def1"),
        "concord": ("Reclaimer", "ap1 sp1 agi1 int1", "ap1 sp1 haste1")}),
    "pale_flame": ("Pale", "It stays warm, and it doesn't burn the thinking dead.", {
        "vengeance": ("Pale Blade", "ap2 crit1", "ap2 hit1 sta1"),
        "discipline": ("Pale Pyre", "holy1 fire1 int1", "sp2 scrit1 spi1"),
        "faith": ("Pale Candle", "hp3 int1", "hp2 mp5 1 haste1"),
        "warding": ("Pale Bastion", "sta2 def2", "sta2 armor1 dodge1"),
        "concord": ("Pale Oath", "ap1 sp1 sta1 crit1", "ap1 sp1 int1 haste1")}),
    "argent_dawn": ("Argent", "Light's Hope doesn't ask who you used to be, and neither does this.", {
        "vengeance": ("Vengeance", "ap2 sta1", "ap2 crit1 hit1"),
        "discipline": ("Discipline", "sp2 int1", "holy1 shadow1 scrit1"),
        "faith": ("Faith", "hp3 mp5 1", "hp2 int1 spi1"),
        "warding": ("Warding", "sta2 armor1 def1", "sta3 def1"),
        "concord": ("Valor", "ap1 sp1 str1 int1", "ap1 sp1 sta1 crit1")}),
    "timbermaw_hold": ("Timbermaw", "Smells of pine and honey and a cousin you mean to bring home.", {
        "vengeance": ("Deadwood Bane", "ap2 str1 sta1", "ap2 haste1 hit1"),
        "discipline": ("Totem-Fire", "nature1 frost1 int1", "sp2 spi1 scrit1"),
        "faith": ("Hold Mender", "hp2 sta1 spi1", "hp3 haste1"),
        "warding": ("Furbolg Hide", "sta2 dodge1 armor1", "sta2 dodge2"),
        "concord": ("Den Mother", "ap1 sp1 agi1 int1", "ap1 sp1 sta1 hit1")}),
    "sunreach_conclave": ("Sunreach", "Lit at Firstlight Spire, and meant for the coast they lost.", {
        "vengeance": ("Spellbreaker", "ap2 hit1", "ap2 crit1 haste1"),
        "discipline": ("Firstlight", "arcane1 fire1 haste1", "sp2 int1 scrit1"),
        "faith": ("Dawnlight", "hp2 haste1", "hp2 int1 mp5 1"),
        "warding": ("Spire Ward", "sta2 def1 hit1", "sta2 armor1 dodge1"),
        "concord": ("Blood Knight", "ap1 sp1 str1 int1", "ap1 sp2 haste1 int1")}),
    "the_liquidators": ("Liquidator", "Checked with a counter before it left the pass. It clicks a little.", {
        "vengeance": ("Hazmat", "ap2 sta2", "ap2 crit1 hit1"),
        "discipline": ("Half-Life", "shadow1 nature1 pen1", "sp2 haste1 int1"),
        "faith": ("Decon", "hp2 sta1 mp5 1", "hp2 spi1 haste1"),
        "warding": ("Lead-Lined", "sta2 armor2", "sta3 def1 dodge1"),
        "concord": ("Containment", "ap1 sp1 sta2", "ap1 sp1 hit1 int1")}),
    "cenarion_circle": ("Cenarion", "Moonglade's dew, for whoever's still keeping the sick lands.", {
        "vengeance": ("Claw of Cenarius", "ap2 agi1", "ap2 haste1 crit1"),
        "discipline": ("Moonfire", "arcane1 nature1 int1", "sp2 spi1 hit1"),
        "faith": ("Glade", "hp2 spi2", "hp2 int1 mp5 1"),
        "warding": ("Ursoc", "sta2 armor1 dodge1", "sta3 def1"),
        "concord": ("Shapeshifter", "ap1 sp1 agi1 int1", "ap1 sp1 sta1 haste1")}),
    "the_wakened": ("Wakened", "You'll swear the writing moved while you weren't looking.", {
        "vengeance": ("Dreamwalker", "ap2 haste1", "ap2 hit1 sta1"),
        "discipline": ("Waking Dream", "nature1 shadow1 scrit1", "sp2 int1 spi1"),
        "faith": ("Lucid", "hp2 spi1 int1", "hp2 haste1 mp5 1"),
        "warding": ("Sleepless", "sta2 dodge1 def1", "sta2 armor2"),
        "concord": ("Half-Asleep", "ap1 sp1 spi1 sta1", "ap1 sp1 crit1 int1")}),
    "feathermoon_sentinels": ("Feathermoon", "Sealed with a Sentinel's feather, older than the merge.", {
        "vengeance": ("Sentinel's Arrow", "ap2 hit1 agi1", "ap2 crit1 sta1"),
        "discipline": ("Moonwell", "frost1 arcane1 int1", "sp2 hit1 haste1"),
        "faith": ("Priestess", "hp3 int1", "hp2 mp5 1 spi1"),
        "warding": ("Glaive Wall", "sta2 def1 dodge1", "sta2 armor1 def1"),
        "concord": ("Huntress", "ap1 sp1 agi1 hit1", "ap1 sp1 sta1 int1")}),
    "highbough_tribes": ("Highbough", "Carved into bark from the Great Settlement, high up the Tree.", {
        "vengeance": ("Canopy Spear", "ap2 crit1", "ap3 sta1"),
        "discipline": ("Sky-Root", "nature1 frost1 scrit1", "sp2 int1 spi1"),
        "faith": ("Sap of the Tree", "hp2 sta1 spi1", "hp2 haste1 int1"),
        "warding": ("Heartwood", "sta3 armor1", "sta2 dodge1 def1"),
        "concord": ("Climber", "ap1 sp1 haste1 sta1", "ap1 sp1 agi1 int1")}),
    "aetherians": ("Aetherian", "Annotated by the House of the Patient Lens, in three colours.", {
        "vengeance": ("Cloudstrider", "ap2 haste1 hit1", "ap2 crit1 sta1"),
        "discipline": ("Patient Lens", "sp2 hit1", "arcane1 frost1 scrit1"),
        "faith": ("Upper Air", "hp2 int1 haste1", "hp2 spi1 mp5 1"),
        "warding": ("Skyward", "sta2 def2 hit1", "sta2 dodge1 armor1"),
        "concord": ("Scholar-Knight", "ap1 sp1 int1 crit1", "ap1 sp1 sta2")}),
    "everlook": ("Everlook", "Kept by the stove so the ink doesn't freeze.", {
        "vengeance": ("Trapper", "ap2 agi1", "ap2 hit1 haste1"),
        "discipline": ("Frostfire Lantern", "frost1 fire1 int1", "sp2 scrit1 sta1"),
        "faith": ("Hearth", "hp2 sta2", "hp2 mp5 1 int1"),
        "warding": ("Everlook Guard", "sta2 armor1 dodge1", "sta2 def2"),
        "concord": ("Boomtown", "ap1 sp1 sta1 haste1", "ap1 sp1 crit1 agi1")}),
    "unbroken_horn": ("Unbroken", "Sworn at Eclipsed Taurajo, for the climb up the bluff.", {
        "vengeance": ("Up the Bluff", "ap2 crit1", "ap2 str1 haste1"),
        "discipline": ("Eclipse", "shadow1 holy1 scrit1", "sp2 int1 haste1"),
        "faith": ("Gloomwalker's Mercy", "hp2 mp5 1", "hp2 sta1 haste1"),
        "warding": ("Taurajo Wall", "sta2 def1 armor1", "sta3 dodge1 def1"),
        "concord": ("Sworn", "ap1 sp1 str1 int1", "ap1 sp1 sta1 hit1")}),
    "thorium_brotherhood": ("Thorium", "Etched by a Brotherhood smith, checked by an Icelandic engineer.", {
        "vengeance": ("Thorium Edge", "ap2 hit1 sta1", "ap2 crit1 haste1"),
        "discipline": ("Vent", "fire1 frost1 haste1", "sp2 pen1 int1"),
        "faith": ("Steam Poultice", "hp2 mp5 1 sta1", "hp2 int1 scrit1"),
        "warding": ("Thorium Plate", "sta2 armor2", "sta2 def1 armor1"),
        "concord": ("Engineer", "ap1 sp1 hit1 sta1", "ap1 sp1 haste1 int1")}),
    "nine_banners": ("Banner", "Stitched with horsehair, and blessed under an eagle.", {
        "vengeance": ("Eagle Rider", "ap2 haste1", "ap2 agi1 crit1"),
        "discipline": ("Steppe Fire", "fire1 nature1 haste1", "sp2 int1 hit1"),
        "faith": ("Shaman's Drum", "hp2 spi1 sta1", "hp2 mp5 1 haste1"),
        "warding": ("Felt Wall", "sta2 dodge1 def1", "sta2 armor1 hit1"),
        "concord": ("Khan's Will", "ap1 sp1 agi1 int1", "ap1 sp1 crit1 sta1")}),
    "deepcallers": ("Deepcaller", "Rung under the sea before it was sold. It hums when you're near water.", {
        "vengeance": ("Diver's Knife", "ap2 hit1", "ap2 haste1 sta1"),
        "discipline": ("Bell-Tone", "arcane1 frost1 int1", "sp2 scrit1 haste1"),
        "faith": ("Diver's Breath", "hp2 mp5 1", "hp2 spi2"),
        "warding": ("Salvage Plate", "sta2 armor1 def1", "sta2 dodge2"),
        "concord": ("Bellhanger", "ap1 sp1 haste1 int1", "ap1 sp1 sta1 agi1")}),
    "oaren": ("Oaren", "It glows softly in the dark, the way the Oaren talk.", {
        "vengeance": ("Coral Spine", "ap3 crit1", "ap2 hit1 sta1"),
        "discipline": ("Speaks-in-Light", "holy1 arcane1 int1", "sp2 haste1 spi1"),
        "faith": ("Garden Tender", "hp2 spi1 int1", "hp3 mp5 1"),
        "warding": ("Trench Watch", "sta2 def1 dodge1 armor1", "sta3 armor1"),
        "concord": ("Slow Tide", "ap1 sp1 sta1 spi1", "ap1 sp1 haste1 hit1")}),
}
WORDS = {fid: d[0] for fid, d in DESIGNS.items()}
#: the Argent Dawn's existing scrolls stand in for these
ARGENT = {"vengeance": "inscription_argent_vengeance", "discipline": "inscription_argent_discipline",
          "faith": "inscription_argent_faith", "warding": "inscription_argent_warding"}
#: (slot, role) -> scroll icon (scrolls share icons, picked so the roles read apart)
ICONS = {
    ("shoulder", "vengeance"): "enchant_scroll_bracer_str_greater",
    ("shoulder", "discipline"): "enchant_scroll_bracer_int_greater",
    ("shoulder", "faith"): "enchant_scroll_bracer_heal_greater",
    ("shoulder", "warding"): "enchant_scroll_bracer_sta_greater",
    ("shoulder", "concord"): "enchant_scroll_bracer_valor_greater",
    ("legs", "vengeance"): "enchant_scroll_gloves_str_greater",
    ("legs", "discipline"): "enchant_scroll_gloves_sp_greater",
    ("legs", "faith"): "enchant_scroll_gloves_heal_greater",
    ("legs", "warding"): "enchant_scroll_boots_sta_greater",
    ("legs", "concord"): "enchant_scroll_gloves_battlemage_greater",
}


def _costs():
    import sys
    sys.path.insert(0, str(ROOT))
    from world.jewelcrafting import stat_costs
    return dict(stat_costs())


def mix(fid, slot, role):
    """{stat: share of the points} for this faction's scroll."""
    raw = DESIGNS[fid][2][role][1 if slot == "shoulder" else 2].replace("mp5 ", "mp5:").split()
    out = {}
    for tok in raw:
        if tok.startswith("mp5:"):
            k, w = "mp5", float(tok[4:])
        else:
            n = len(tok.rstrip("0123456789"))
            k, w = tok[:n], float(tok[n:])
        out[ABBR[k]] = out.get(ABBR[k], 0) + w
    tot = sum(out.values())
    return {k: w / tot for k, w in out.items()}


def stats_for(fid, slot, role, quality, costs=None):
    """Whole-number stats worth the slot's points, split by the faction's mix."""
    costs = dict(costs or _costs())
    costs["armor"] = costs.get("armor", 1.0) / ARMOR_SCALE
    pts = LEVEL * 0.36 * 1.3 * SHARES[slot] * (EPIC if quality == "epic" else 1.0)
    return {k: max(1, round(pts * share / costs.get(k, 1.0))) for k, share in mix(fid, slot, role).items()}


def scroll_id(fid, slot, role, quality):
    if fid == "argent_dawn" and slot == "shoulder" and quality == "rare" and role in ARGENT:
        return ARGENT[role]
    base = "inscription" if slot == "shoulder" else "legwrap"
    return f"{base}_{fid}_{role}" + ("_greater" if quality == "epic" else "")


def title(fid, role):
    """The faction's own name for the role (DESIGNS)."""
    return DESIGNS[fid][2][role][0]


def scroll_name(fid, slot, role, quality):
    t = title(fid, role)
    what = f"{WORDS[fid]} {t}" if fid == "argent_dawn" else t
    greater = "Greater " if quality == "epic" else ""
    return f"{greater}Inscription of {what}" if slot == "shoulder" else f"{greater}Runic Legwrap of {what}"


def rows():
    """[(faction, slot, role, quality, id)] for every scroll."""
    return [(fid, slot, role, q, scroll_id(fid, slot, role, q))
            for fid in WORDS for q in ("rare", "epic") for slot in SHARES for role in ROLES]


def shelf_ids(fid, tier):
    q = "rare" if tier == "revered" else "epic"
    return [scroll_id(fid, s, r, q) for s in SHARES for r in ROLES]


def install():
    """Upsert the groups, every faction's scrolls and their shelf entries. -> number of scrolls."""
    costs = _costs()
    d = json.loads(ENCH.read_text(encoding="utf-8"))
    d["groups"]["shoulder"] = {"label": "Shoulder", "share": SHARES["shoulder"]}
    d["groups"]["legs"] = {"label": "Legs", "share": SHARES["legs"]}
    md = json.loads(MATS.read_text(encoding="utf-8"))
    mats = md["materials"]
    fd = json.loads(FACS.read_text(encoding="utf-8"))
    n = 0
    for (fid, slot, role, q, sid) in rows():
        name = scroll_name(fid, slot, role, q)
        hybrid = ROLES[role][1]
        d["enchants"][sid] = {
            "name": name, "title": title(fid, role),
            "group": slot, "family": f"rep_{fid}_{slot}_{role}", "tier": 6 if q == "epic" else 5,
            "rank": 2 if q == "epic" else 1, "level": LEVEL, "skill": 1, "stats": stats_for(fid, slot, role, q, costs),
            "hybrid": hybrid, "faction": fid, "quality": q}
        tier = "exalted" if q == "epic" else "revered"
        where = "shoulders" if slot == "shoulder" else "legs"
        f = fd["factions"][fid]
        mats[sid] = {"name": d["enchants"][sid]["name"], "material_type": "enchant_scroll",
                     "profession": "enchanting", "tier": "endgame", "rarity": q,
                     "description": f"{DESIGNS[fid][1]} {f['name']} sells this to those it holds {tier.title()}. "
                                    f"Read it onto your {where} with the Enchant button in your bags; the scroll "
                                    f"is used up.",
                     "stack_limit": 20, "sell_price": SELL[q], "vendor_price": PRICE[(slot, q)],
                     "icon_id": ICONS[(slot, role)]}
        n += 1
    for fid in WORDS:
        stock = fd["factions"][fid].setdefault("rewards", {}).setdefault("vendor_stock", {})
        qm = next(iter(stock))
        for tier in ("revered", "exalted"):
            shelf = stock[qm].setdefault(tier, [])
            shelf += [i for i in shelf_ids(fid, tier) if i not in shelf]
    ENCH.write_text(json.dumps(d, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    MATS.write_text(json.dumps(md, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    FACS.write_text(json.dumps(fd, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return n


if __name__ == "__main__":
    print(f"faction enchants: {install()} scrolls across {len(WORDS)} factions")
