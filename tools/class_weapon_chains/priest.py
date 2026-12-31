"""The Priest's: Solenne and Nocturne. Two sisters and one staff, a healer and the one that they called a murderer, and the thing that she was really hunting."""
from tools.class_weapon_chains import boss_down, fetch, fight, kill, look, talk

ID, CLASS, TITLE = "priest", "Priest", "Two Sisters"
LH, ET, WP, EE, WW, WE = "Light's Hope Chapel", "Eastern Tirisfal", "Western Plaguelands South", "Eastern Plaguelands East", "Winterspring West", "Winterspring West"

START = {"item_id": "clwq_dark_staff", "name": "Darkened Staff", "icon": "cb_cinder_script",
         "description": "One side of it's white wood and the other's black, and the two halves have grown together. There used to be a light at the top."}
PEOPLE = [
    {"npc_id": "clw_corisande", "name": "Night Sister Corisande", "zone": "lights_hope_chapel", "zone_name": LH, "x": 26, "y": 49, "facing": "down", "race": "human", "gender": "female", "art_dir": "assets/npcs/human/female/earth_w17",
     "greeting": "Keep your voice down, if you would. The end bed's only just gone off to sleep."},
    {"npc_id": "clw_caddoc", "name": "Brother Caddoc", "zone": "eastern_tirisfal", "zone_name": ET, "x": 63, "y": 61, "facing": "down", "race": "undead", "gender": "male", "art_dir": "assets/npcs/forsaken/forsaken_m9",
     "greeting": "I was a priest here when I was alive. Nobody's told me to stop."},
]


def _light(g):
    v = round(62 * g)
    return {"trigger": "on_heal_cast", "chance": 16, "icd": 4, "splash_heal": {"pct": .25, "max_targets": 3},
            "apply_effect": {"effect_id": "clw_first_light", "name": "First Light", "effect_type": "buff", "duration": 3, "stat_mods": {"healing_power": v}, "on_target": False},
            "describe": f"Your heals have a chance to bring First Light: up to 3 other allies are healed for 25% as much, and you gain {v} healing power for 3 turns."}


def _vow(g):
    return {"trigger": "on_heal_cast", "chance": 15, "icd": 4, "apply_effect": {"effect_id": "clw_unbroken_vow", "name": "Unbroken Vow", "effect_type": "buff", "duration": 3, "stat_mods": {},
                                                                              "absorb_pct_max_health": .09, "on_healed": True, "on_target": False},
            "describe": "Your heals have a chance to swear the Unbroken Vow over the ally you healed: a ward that absorbs 9% of their maximum health for 3 turns."}


def _dark(g):
    return {"trigger": "on_damage_cast", "chance": 16, "icd": 5, "leech_pct": .25,
            "apply_effect": {"effect_id": "clw_long_dark", "name": "The Long Dark", "effect_type": "dot", "duration": 5, "potency": 0, "damage_school": "shadow", "power_coef": 1.15, "on_target": True},
            "describe": "Your damaging spells have a chance to call down the Long Dark: Shadow damage over 5 turns equal to 115% of your spell power, and 25% of the spell's damage comes back to you as health."}


FORMS = [
    dict(key="first_light", label="Holy", name="Solenne, Staff of First Light", slot="main_hand", weapon="staff", identity="healer", icon=("gear_epic_staff_1", .125, .95, 1.12),
         primary={"intellect": 76, "spirit": 70, "stamina": 30}, secondary={"healing_power": 288}, effect=_light,
         flavor="She used to put it in the window at night, so that people would know which house to come to."),
    dict(key="unbroken_vow", label="Discipline", name="Solenne, the Unbroken Vow", slot="main_hand", weapon="staff", identity="healer", icon=("gear_epic_staff_1", .55, .75, 1.15),
         primary={"intellect": 100, "spirit": 38, "stamina": 44}, secondary={"healing_power": 262, "crit_chance_spell": 30}, effect=_vow,
         flavor="Nobody dies alone tonight. She said it every evening for eleven years, and she kept to it."),
    dict(key="long_dark", label="Shadow", name="Nocturne, Herald of the Long Dark", slot="main_hand", weapon="staff", identity="caster", icon=("gear_epic_staff_1", .76, 1.25, .82),
         primary={"intellect": 102, "stamina": 44}, secondary={"spell_power": 260, "crit_chance_spell": 42, "haste": 32}, effect=_dark,
         flavor="She went into the dark so often that it learned to walk behind her."),
]

QUESTS = [
    dict(id="clw_priest_1", title="The Darkened Staff", zone=LH, to="clw_corisande",
         asks="It's a priest's staff, and it's really two of them. One half's white and the other half's black, and they've been joined so well that you can't find the seam. The Light won't stay in it. When you try, you can feel something on the other side, holding its breath.\n\nThe mark of the infirmary at Light's Hope is burned into the foot of it.",
         do=[talk("clwq_dark_staff", "Take the darkened staff to the infirmary at Light's Hope Chapel")],
         yes="It's lighter than it looks, and it's cold on the one side.",
         done="Where did you find this?\n\nThat belonged to Solenne, and she trained me. She kept the night ward before I did, and she stayed at Darrowshire when the plague came, when all of the rest of us ran.\n\nThe white half's Solenne. The black half's her sister, Nocturne, and you won't hear anybody say that name in here. They found her kneeling over Solenne's body with her hands around that staff. She'd killed forty people in their beds that winter. That's what the Church said, and so they hunted her, and they cut her name out of the stone."),
    dict(id="clw_priest_2", title="A Name Scratched Off a Grave", zone=ET, frm="clw_corisande", to="clw_caddoc",
         asks="I'll tell you what's always bothered me. I knew them both. Solenne sat with the dying and kept them warm. Nocturne sat on the other side of the bed, and she'd close her eyes and go in after them, down into the bad dreams, and lead them back up. I saw her do it. She'd come out shaking. Why would somebody like that start killing people?\n\nThey were raised at a chapel at Faol's Rest, in Tirisfal. Go and see what's left of it. There might be somebody there who remembers.",
         do=[look(ET, "Search the graves at Faol's Rest, in Eastern Tirisfal", [
             (61, 57, 4, "There's a roll of names cut in the chapel wall, everybody who took their vows here. Under Solenne's there's a deep square hole where somebody's taken a chisel to the stone."),
             (66, 63, 4, "Somebody's been bringing two candles to this wall every night, for a very long time. There's one stub under Solenne's name. The other's under the hole."),
             (63, 57, 4, "The last name on the roll belongs to the teacher who signed for them both. \"Morvane, Confessor of this House.\" The frost hasn't touched his, and there's not a speck of moss on it.")])],
         yes="If there's a grave for her, would you clear the leaves off it? Don't tell anybody that I asked.",
         done="I light them, one for each of them. They were always very strict with me about being fair.\n\nI was one of the forty. I had the plague, and I was in the fourth bed from the door. I died there, and later on I got up again, as people did. So I was there, and I'm the only witness that nobody's ever asked. I've waited nineteen years for somebody to come and ask me.\n\nShe didn't kill me. She was holding on to my hand. She was trying to pull me away from somebody else."),
    dict(id="clw_priest_3", title="What the Dying Saw", zone=WP, frm="clw_caddoc", to="clw_caddoc",
         asks="There was a man at the foot of the bed. He was dressed as a priest. When I breathed out, he breathed in.\n\nI told that to the Scarlet inquisitors, and they set me on fire, so I stopped telling people. But I wasn't the only one that it happened to. He worked his way east that winter, from farm to farm. There are ghosts in the Western Plaguelands who are still lying in those beds. Go and ask them what they saw. They'll talk to a priest.",
         do=[look(WP, "Speak with the ghosts at Felstone Field, Dalson's Tears and the Writhing Haunt, in the Western Plaguelands", [
             (39, 44, 6, "An old farmer's sitting on a bed that isn't there. \"The woman in black told me to hold on to her,\" he says. \"I'd have done it, too. But the Confessor said that I could let go. He said it so kindly.\""),
             (89, 38, 6, "A girl looks up at you. \"He's got a hole in him,\" she whispers. \"It's where his breath ought to be. He puts other people's in it, and it never stays.\""),
             (145, 62, 6, "There's a woman here with a baby in her arms. \"She fought him for the little one,\" she says. \"I heard her screaming at him. She was calling him Father. He used to be her teacher.\"")])],
         yes="Sit down with them, and let them get to it in their own time. They've got plenty.",
         done="It was Father Morvane, then.\n\nHe taught all of us. He taught me how to hold somebody's hand. He was dying himself, that last year, of something in the lungs, and then in the autumn he wasn't, and we all said that it was a miracle.\n\nShe worked it out. She went after him by herself, because who'd have believed it? Every house that she got to, she got there a bit too late, and all that anybody ever saw was a woman in black beside a dead body."),
    dict(id="clw_priest_4", title="The Doctor's Ledger", zone="Scholomance", frm="clw_caddoc", to="clw_caddoc",
         asks="Now we need proof. A Forsaken's word won't move the Church, and neither will a ghost's.\n\nMorvane couldn't have done that for nineteen years without help. He'd need the dying brought to him, and there's a doctor in Scholomance, called Krastinov, who's never short of them. He writes everything down. If he's been selling to Morvane, then it's in his ledger, with a date and a price.\n\nHe only brings the ledger out when the whole school's awake and there's business to be done.",
         do=[boss_down("Doctor Theolen Krastinov", "Scholomance", "scholomance", heroic=True), fetch("clwq_ledger")],
         yes="Don't look in the side rooms. I mean it.",
         done="It's all here. \"To Father M., eleven of them, near the end, as requested.\" It goes on like that for pages and pages.\n\nThe last entry's from this month. He's asked for a particular one. \"Emmet Harrow of Darrowshire. Don't move him. I'll come for him myself.\"\n\nI know that name. He was the baby."),
    dict(id="clw_priest_5", title="The Hollow Choir", zone=EE, frm="clw_caddoc", to="clw_corisande",
         asks="Listen to me. Emmet Harrow was dying in his mother's arms, nineteen years ago, and Morvane had already started on him. Nocturne pulled him back. He's the only one that she ever managed to save. It cost her everything that she had left, and it meant that a breath that Morvane believed was his got away.\n\nHe'll have gone to Solenne's grave first. She's buried at Darrowshire, and her half of the staff's light was buried with her. He's got a choir of hollow people who do his digging. Take your friends and stop them. Then go straight to Corisande.",
         do=[fight("clw_hollow_choir", "Drive the Hollow Choir away from Solenne's grave at Darrowshire, in the Eastern Plaguelands")],
         yes="They were people that he's finished with. They'll be singing. Try not to listen to the words.",
         done="You've got her light. I can see it through your fingers.\n\nCaddoc's letter came an hour before you did. I've read it four times. I was twenty, and I was at the trial, and I heard them say that she'd killed Solenne, and I didn't stand up. I knew her, and I didn't stand up.\n\nI've got Emmet Harrow in the end bed. He came in on Tuesday with a cough. He's a farmer. He's worried about his cabbages."),
    dict(id="clw_priest_6", title="Where Nocturne Went", zone=WW, frm="clw_corisande", to="clw_corisande",
         asks="We've got half of the staff's light. The other half was Nocturne's, and nobody knows where she died. But she wrote to me, once. It was years after. It only said, \"It's snowing, and they've been kind to me.\" There was a pressed flower in it that only grows in Winterspring.\n\nThe night elves have a village there, called Starfall. Ask them about a woman in black. And be careful in the ruins by the lake. If she hid something, then I think that's where she'd have put it.",
         do=[look(WW, "Ask after Nocturne at Starfall Village, and then search the Ruins of Kel'Theril, in Winterspring West", [
             (60, 46, 6, "The village elder remembers her. \"She came over the mountains with no coat on. She sat with our sick for six winters, and she never told us her name. When she was dying she asked for the window to be left open. She said that somebody was meant to be looking for a light.\""),
             (93, 66, 6, "There's a cairn among the broken pillars, and it's facing south, toward Darrowshire. You kneel down beside it. The dark under the stones is very quiet and very old, and it isn't unfriendly. When you hold out the staff, it gets up and comes to you.")]),
             kill("Winterspring Screecher", 8, WW)],
         yes="Tell her that I'm sorry. I know that she can't hear it. Tell her all the same.",
         done="She gave them six winters. She'd been called a murderer in every town in Lordaeron, and she walked to the top of the world, and she sat down next to somebody who was sick.\n\nThe Church has had the ledger for a week. They've written back. They're going to put her name back on the wall at Faol's Rest, and Caddoc's asked if he can do the cutting."),
    dict(id="clw_priest_7", title="The Light That Drowned", zone="The Sunless Call", frm="clw_corisande", to="clw_corisande",
         asks="Both halves are there now, and they won't wake up, as if they're waiting for something. Solenne used to say that you can't light a lamp in a lit room.\n\nUnder the sea there's a place called the Sunless Call, where they sing to something in the deep. There's a hand down there that drags people under, and it's kept every last thing that they saw. If there's a light anywhere that's been to the bottom of the dark and hasn't gone out, then that's where it'll be. Bring it up.",
         do=[boss_down("The Drowning Hand", "The Sunless Call"), fetch("clwq_drowned_light")],
         yes="Come back up. All of you. I'm tired of losing people to that man.",
         done="It's so small.\n\nPut it in the top, there. Do you see that? The white side's shining, and the black side's shining as well, and I didn't know that black could.\n\nEmmet's gotten worse. He went home last night, he walked out in his nightshirt. He told the orderly that somebody very kind had been calling him from the foot of the bed."),
    dict(id="clw_priest_8", title="Nobody Dies Alone Tonight", zone=EE, frm="clw_corisande", to="clw_corisande",
         asks="He's at Darrowshire, in the house that he was born in, in the same bed. He'll live if he gets through the night, but Morvane's going to be there. That breath is the only one that's ever got away from him, and he's been holding his own for nineteen years, waiting to have it back.\n\nHis hollow ones will come first. Keep them off Emmet, and keep Emmet going. When Morvane starts to breathe in, stop him, whatever it takes. Hit him, silence him, knock him down. If he finishes that breath then he'll be stronger, and Emmet will be nearly gone.\n\nSolenne would have stayed by the bed. Nocturne would have gone for his throat. You've got both of them with you. You've got your friends as well, and that's more than she ever had.",
         do=[fight("clw_long_night", "Protect Emmet Harrow through the night at Darrowshire, in the Eastern Plaguelands")],
         yes="Put the staff where he can see it.",
         done="He's eating soup. He's eating soup and he's complaining about it.\n\nThey let me go up to Faol's Rest. It's a good clean piece of cutting. SOLENNE, and then underneath it, NOCTURNE, in the same size, and there were two candles. Caddoc didn't say anything. I don't think that he could.\n\nThe staff's yours. When you're mending somebody it'll be Solenne, and you can have her gentle, or you can have her stubborn. When there's something that has to be stopped then it'll be Nocturne, and the dark will come when you call it, because it knows that you were kind to her.\n\nI've got the night ward. Will you stay for a bit? There's somebody new in the fourth bed from the door."),
]

DROPS = {
    "Doctor Theolen Krastinov": ("clwq_ledger", "Krastinov's Ledger", "Names, dates and prices, in beautiful handwriting.", 1.0, "qi_ledger"),
    "The Drowning Hand": ("clwq_drowned_light", "Light From the Deep", "It's no bigger than a grain of wheat, and it won't go out.", 1.0, "qi_lantern"),
}
CREATURES = {
    "Father Morvane, the Last Breath": ("humanoid_caster", 61, 2.4, "ps_scourge_necromancer", "boss", "shadow", ["Stolen Whisper", "Emptied Lungs", "Nineteen Winters"], "Confessor's Hand"),
    "Canoness Maelis the Hollow": ("humanoid_caster", 60, 2.2, "scholo_boss_ghost_lady", "boss", "shadow", ["Hollow Note", "Dirge of the Emptied", "The Choir Swells"], "Shrill Descant"),
    "Hollow Chorister": ("humanoid_caster", 60, 1.0, "wraith_1", "caster", "shadow", ["Thin Song", "Chord of Dread", "Lingering Hum"], None),
    "Hollow Gravedigger": ("humanoid_warrior", 60, 1.0, "wraith_3", "warrior", "shadow", ["Cold Spade", "Turned Earth", "Shrouded"], None),
}
#: (health, damage) of its own, on top of the fight's (tools/sim_trials.py)
TUNE = {"Canoness Maelis the Hollow": (1.8, 2.1), "Father Morvane, the Last Breath": (1.9, 3.4)}
FIGHTS = [
    dict(id="clw_hollow_choir", zone=EE, at=(34, 126), radius=5, level=60, where="Solenne's grave at Darrowshire", tune={"health": 2.5, "damage": 6.0},
         waves=[["Hollow Gravedigger", "Hollow Gravedigger", "Hollow Chorister"], ["Hollow Chorister", "Hollow Gravedigger", "Hollow Chorister", "Hollow Gravedigger"], ["Canoness Maelis the Hollow", "Hollow Chorister"]],
         intro="They're singing, all of them, in the churchyard in the rain. There isn't any breath in it. The spades go on without stopping.",
         between=["The song drops by one voice at a time, and the rest of them close up to fill the gap.", "The spades have stopped. A tall woman steps out from behind the headstone, and she lifts her arms like somebody leading a hymn."],
         won="It's quiet, and there's only the rain. At the bottom of the open grave there's a small white light, still burning."),
    dict(id="clw_long_night", zone=EE, at=(28, 130), radius=4, level=60, trial="vigil", where="Emmet Harrow's house at Darrowshire", tune={"health": 2.5, "damage": 3.0},
         guest={"name": "Emmet Harrow", "class": "Warrior", "health": 1.0, "starts": .8}, waves=[["Hollow Chorister", "Hollow Gravedigger"]],
         comes=[["Hollow Gravedigger", "Hollow Chorister"], ["Hollow Gravedigger", "Hollow Chorister", "Hollow Gravedigger"]], boss="Father Morvane, the Last Breath",
         intro="You set the staff by the window. Emmet Harrow's asleep, and he's very pale. Outside, somebody's started to hum.",
         won="Morvane breathes out, and he goes on breathing out. Hundreds of voices go past you and up through the hole in the roof. When it's over there's an empty robe on the floor, and it's morning, and Emmet Harrow wants to know who you all are.",
         trial_words={"title": "The Long Night", "asleep": "Fast Asleep", "lost": "Emmet Harrow's chest goes down, and it doesn't come up again.",
                      "hours": ["It's midnight, and there are more of them on the stairs.", "It's two o'clock. The window's gone white with frost, on the inside.", "It's four o'clock. The humming stops. An old priest is standing at the foot of the bed, and he's smiling."],
                      "boss_says": "\"Let go, my son,\" says Father Morvane. \"It's all right. You can let go now.\"",
                      "breath": "The Last Breath", "drawn": "Morvane breathes in, and Emmet's lips turn blue!", "stopped": "Morvane chokes on it, and Emmet takes a breath of his own."}),
]
