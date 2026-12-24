#!/usr/bin/env python3
"""The Caverns of Time's three towns: First Fire, Lanternwake and the Last Open Shop, and everybody who lives in them. Idempotent.

    PYTHONPATH=. python3 tools/build_caverns_towns.py

docs/caverns_of_time_brief.md. Each is a map of its own with an inn, a shop that sells what its age makes, a smith or a trade, a mailbox and people with
something on their minds. The writing of the files is tools/build_shadowprey.py's. Everyone stands where their map's NPC_POSITIONS say.

FIRST FIRE is people who came through the first door and didn't go home. LANTERNMERE's got one more evening and doesn't know, and nobody may tell them, the
player included. THE LAST OPEN SHOP is two hundred years after everyone left, and it's doing very nicely.
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT), str(ROOT / "tools")]

from tools import build_shadowprey as BS  # noqa: E402
from tools import handbuilt_caverns_firstfire as FF, handbuilt_caverns_lanternwake as LM, handbuilt_caverns_openshop as OS  # noqa: E402
from world.zone_keys import zone_key  # noqa: E402

M, F = "male", "female"
_INN = ["cook_flour", "cook_honey", "cook_spice", "cook_mushroom", "cook_fruit", "cook_roots", "cook_water", "salt"]
_BOX = "assets/tiles/market/props/mailbox_orc.png"
TOWNS = [
    dict(map=FF, inn="cft_innkeeper", box=("mailbox_cft_innkeeper", (44, 72), _BOX, "First Fire's mailbox. Nobody's written anything yet, so it's full of nice stones."), vendors={
        "cft_innkeeper": ("Hearthkeeper Mawuna", "tauren", F, 24, "down", 62, False, ["cvc_meal_fern_stew", "cvc_drink_violet_cordial", "drink_starfall_wine", *_INN],
                          "It's the first inn. I didn't know that it was going to be, I only had more skins than I needed and it was raining. Lie down wherever there's a space. I can bind your hearth here, and then you'll always know where the middle is."),
        "cft_shop": ("Barrow Pettifer", "human", M, 47, "down", 62, False, ["healing_potion_sovereign", "mana_potion_sovereign", "starleaf_arrows", "starleaf_bolts", "beast_lure", "parchment", "cvc_meal_yesterdays_loaf"],
                     "I had to explain what a shop was. I put everything out on a table, and they came and thanked me, and they took it all away. It's going better now. I've got them to bring me things back."),
        "cft_smith": ("Stonebiter Ragga", "dwarf", F, 14, "left", 62, True, ["whetstone", "flux_medium", "coal"],
                      "I'm trying to go slow. If I show them how to do steel then there'll have been steel, all the way back, and I don't know what that does. So I'm teaching them hinges. Nobody ever got hurt by a hinge."),
    }, people={
        "cft_firekeeper": ("Ilo", "human", M, 61, "down", "I am the one who watches it. He said that it does not need watching. I said that I would do it anyway, and he laughed, and then he stopped laughing. He comes and sits here sometimes."),
        "cft_potter": ("Sefa of the Round Hands", "tauren", F, 30, "down", "I've made something that holds water! You take the mud, and you push your thumb in the middle, and you put it by the fire. I've made nine. I don't know what anybody's going to want with nine."),
        "cft_gardener": ("Wilhelmina Tuck", "gnome", F, 12, "up", "I put a seed in the ground, on purpose, and I stood there. They all came to watch. It took five days, and when it came up there was a lady who cried. I've never had a turnip go down so well."),
        "cft_boat": ("Tolu Reedfoot", "troll", M, 33, "left", "De log float, and I float on de log. I been out to where you can't see de fire no more. Den I come back quick. Tomorrow I'm gonna go out to where you can't see it, and wait a bit."),
        "cft_teller": ("Grandmother Osk", "orc", F, 38, "up", "I tell them stories. There weren't any, so I've been giving them mine, and I change the names. Last night one of them told me one that I'd never heard. I had to go and stand outside for a while."),
        "cft_painter": ("Perrault Dunmore", "human", M, 58, "right", "I came down here to paint the first morning, and there's a wall in that cave with a hand on it. It's red, and it's blown on with a straw. I've got forty years of training. I put my brushes away."),
        "cft_dog": ("Mila", "human", F, 59, "right", "That one followed me home. He has teeth, and he growls, and he puts his head on my foot. I give him the bones and he watches the dark for me. I think that we have both got a very good bargain."),
        "cft_hunter": ("Marksman Yevanna Croft", "human", F, 57, "left", "I'm meant to be on my way to the hills. I've been meant to be on my way for eight days. There's soup, and there's nobody here who's ever been told that they can't do something."),
    }),
    dict(map=LM, inn="cln_innkeeper", box=("mailbox_cln_innkeeper", (62, 64), _BOX, "Lanternwake's mailbox, with a paper lantern tied to the lid. It's stuffed with invitations for tomorrow."), vendors={
        "cln_innkeeper": ("Innkeeper Ysaline Duskwater", "night_elf", F, 6, "down", 62, False, ["drink_starfall_wine", "high_table_feast", "cvc_drink_violet_cordial", "cvc_meal_sunset_smelt", *_INN],
                          "Every bed's taken, and there's a man asleep in the bath, but we'll find you a corner. It's the festival! I can bind your hearth here if you'd like. Then you can come back for the next one."),
        "cln_paper": ("Papermaker Thessaly Fenwick", "night_elf", F, 8, "down", 62, False, ["parchment", "healing_potion_sovereign", "mana_potion_sovereign", "starleaf_arrows", "starleaf_bolts"],
                      "I've sold four thousand of them since breakfast, and my thumbs have gone. You write your wish on the side. Do you know what most people put? It's 'the same again, please'."),
        "cln_cakes": ("Confectioner Orlan Sweetwater", "night_elf", M, 9, "down", 62, False, ["cvc_meal_yesterdays_loaf", "cvc_meal_fern_stew", "cook_honey", "cook_flour", "cook_cheese", "cook_ale"],
                      "They're shaped like the moon, and they're hollow, and there's a bit of paper inside to tell your fortune. I've stopped putting the paper in. They were all coming out the same, and I didn't write them."),
        "cln_silk": ("Silkseller Amarisse", "night_elf", F, 10, "right", 62, True, [], "It's evening silk, it's got the stars woven in, and I can only do tonight's. I've got a customer who wants tomorrow's. I told her to come back in the morning."),
    }, people={
        "cln_boat": ("Lanternman Cael", "night_elf", M, 5, "up", "I set them off down the tassel, one at a time, so that they don't bunch up. They go right out to the big lake. I've always wondered where they get to. I'm going to follow one tomorrow, I've got the day off."),
        "cln_wick": ("Lamplighter Sorelle", "night_elf", F, 12, "up", "There are two hundred and eleven lamps on the ribs, and I do them all myself. If they're all lit at once, then from the hill it looks like the whole lake's on fire. My mother used to hold me up to see it."),
        "cln_fiddler": ("Fiddler Ravel Thornbough", "night_elf", M, 6, "down", "I only know eleven tunes, and I've played every one of them nine times. Nobody's noticed yet, and they keep on asking me for one more. I'll play till the sun comes up, if they want me to."),
        "cln_mayor": ("Mayor Ellisandre Lightfoot", "night_elf", F, 13, "down", "We dug it for a bet. The next town said that we'd never get the ribs straight. I'm having them over tomorrow for lunch, to look at it, and I've written a speech, and it isn't gracious at all."),
        "cln_bride": ("Neria", "night_elf", F, 14, "left", "I'm getting married in the morning! He's across the water, look, over there, and we're not supposed to talk until then. So we've both come out to the end of our own rib, and we're waving."),
        "cln_groom": ("Jorath", "night_elf", M, 8, "right", "That's her in the white, and she's been waving for an hour. I've got the ring in my pocket, and I keep on checking that it's there. I'm not nervous. It's only that it's such a long time until the morning."),
        "cln_old": ("Old Verrith", "night_elf", M, 10, "left", "This'll be my nine hundredth. I ought to have got tired of it. You'd think so, wouldn't you? I came down to the water, and I thought, 'Oh, look at that,' the same as I always do."),
        "cln_hunter": ("Pathfinder Lucan Ferrow", "human", M, 62, "right", "I've been stationed here for a year, and it's been one night. I've danced with everybody in this town. I know all their names. When the bell goes for midnight I walk out of that gate and I don't turn round, and then I come back in."),
        "cln_guard": ("Sentinel Aveline", "night_elf", F, 15, "right", "There's a lot of traffic on the road for this time of night, and it's all soldiers, and it's all going the one way. I asked an officer. She said that it's for the fireworks."),
    }),
    dict(map=OS, inn="cos_innkeeper", box=("mailbox_cos_innkeeper", (44, 70), _BOX, "The mailbox behind the Last Open Shop. There's no post any more, so people leave each other vegetables in it."), vendors={
        "cos_innkeeper": ("Innkeeper Murga Two-Kettles", "orc", F, 30, "down", 62, False, ["cvc_meal_yesterdays_loaf", "cvc_meal_fern_stew", "cvc_drink_violet_cordial", "high_table_feast", *_INN],
                          "It was a barracks, and it slept two hundred, and now there's me and nine beds with curtains. I put the kettle on when I hear the shop bell. It hadn't gone for eleven years. I can bind your hearth here, and I hope that you'll let me."),
        "cos_grocer": ("Greengrocer Zuk'jin", "troll", M, 29, "down", 62, False, ["healing_potion_sovereign", "mana_potion_sovereign", "starleaf_arrows", "starleaf_bolts", "cook_fruit", "cook_roots", "cook_mushroom"],
                      "Everyt'ing grow here, mon. I drop a bean and I got to run. My great-grandmama say dis whole place was red dust, and dey fought a war about it. I look at her, and I look at my beans."),
        "cos_smith": ("Tinker-Smith Darga", "orc", M, 41, "right", 62, True, ["whetstone", "flux_medium", "coal"],
                      "I've never made a sword. I've mended a few, for walls. I do ploughs and pans, and I did the weathercock. My grandfather made axes in this same forge, and he told me that he'd have given anything to be asked for a pan."),
    }, people={
        "cos_washer": ("Auntie Belg", "orc", F, 33, "right", "You hang the wash on the oak, because it gets the wind. It was the auction house, they say. There were hundreds of people in there, all shouting numbers. I've stood in it with my pegs in my mouth, and I can't picture it."),
        "cos_climber": ("Nimble Ukka", "troll", F, 28, "up", "I live upstairs, and you got to go up de tree to get to my door. De stairs fell in before I was born. Dere's a branch comes right in at my window, and I put my cup on it."),
        "cos_boat": ("Shipwright Hesk", "orc", M, 37, "left", "It's a boat. There's supposed to be a sea out there. Nobody's been, and it's in all of the songs. She'll hold eight. I've got two so far, and one of them's only coming because I am."),
        "cos_beans": ("Old Farro", "tauren", M, 36, "down", "My people came down from the bluff when it was only me and my sister left who could manage the ropes. Good soil here. It's soot, mostly, from the forges. All that iron they made, and look what it was for."),
        "cos_mayor": ("Speaker Ulmaga", "orc", F, 36, "down", "We don't have a warchief. We've got a meeting. It's on the first of the month, and there's cake, and if you want to be in charge of something then you have to bring the cake. It's worked for ninety years."),
        "cos_drummer": ("Drummer Tok", "troll", M, 31, "down", "Dey found dis drum in de hall, big as a cart, and it's got a word on de side. Nobody can read it. I hit it every evenin' so de people in de fields know to come home for supper."),
        "cos_wolf": ("Rulgha and Her Wolf", "orc", F, 27, "down", "He's a very old wolf. He came in out of the hills, and he lay down in front of the oven as if he'd always lived here. Your lot used to ride them into battle, didn't you? He'd like that. He'd be asleep before you got there."),
        "cos_reader": ("Reader Mishka", "gnome", F, 9, "down", "I'm the only one who can read the old signs. They ask me what they say, and I tell them. That one says 'All Sales Final'. I said that it was a poem, and they've been very moved by it."),
        "cos_hunter": ("Tracker Amadi Brandt", "human", M, 60, "up", "Everybody thinks that there's one old man in there and he's lonely. He's not lonely. He just likes to see your face when you come out of the back door."),
    }),
]


def main():
    bad, made, moved, n = [], 0, 0, 0
    vd, ad = BS.load("data/npcs/vendors.json")["vendors"], BS.load("data/npcs/ambient_npcs.json")["npcs"]
    goods = {c["consumable_id"] for v in BS.load("data/consumables/consumable_types.json").values() if isinstance(v, list) for c in v}
    ids = {k for t in TOWNS for k in (*t["vendors"], *t["people"])}
    taken = {r["name"] for r in vd if r["vendor_id"] not in ids} | {r["name"] for r in ad if r["npc_id"] not in ids}
    for t in TOWNS:
        bad += [f"{v[0]} is already somebody" for v in (*t["vendors"].values(), *t["people"].values()) if v[0] in taken]
        bad += [f"{k} sells {s}, which isn't anything" for k, v in t["vendors"].items() for s in v[7] if s.startswith("cvc_") and s not in goods]
    for t in TOWNS:
        BS.SP, BS.HOME = t["map"], zone_key(t["map"].NAME)
        BS.SERVICES, BS.FLIGHT_NODES, BS.CLASS_TRAINER, BS.TRAINERS, BS.BANKER = {t["inn"]: ["inn"]}, [], "ct_long_lodge", {}, None
        BS.MAILBOX, BS.VENDORS, BS.AMBIENT = t["box"], t["vendors"], t["people"]
        BS.people(bad)
    bad = [b for b in bad if not any(k in b for k in STILTED)]
    if bad:
        print("FAILED - fix the data, not the check:\n  - " + "\n  - ".join(bad))
        return 1
    for t in TOWNS:
        BS.SP, BS.HOME = t["map"], zone_key(t["map"].NAME)
        BS.SERVICES, BS.MAILBOX, BS.VENDORS, BS.AMBIENT = {t["inn"]: ["inn"]}, t["box"], t["vendors"], t["people"]
        a, b = BS.write_people()
        made, moved, n = made + a, moved + b, n + len(t["vendors"]) + len(t["people"])
    print(f"the Caverns' towns: {made} created, {moved} moved ({n} people and three mailboxes)")
    return 0


#: the first people don't use contractions: nobody had thought of them (as Unn, at the Lodge)
STILTED = ("cft_firekeeper", "cft_dog")

if __name__ == "__main__":
    sys.exit(main())
