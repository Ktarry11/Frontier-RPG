"""The dark in between, filled in, and a good way farther out (27 Dec 2026, Kyle: "just say fuck it and add in an additional 3000+ outwards AND inwards. just go ham").

Every line is a discipline: `name | option = payload | ...`, four to each, written as if it was on the first ring. tools/build_constellation.py (`the_dark`) finds each one a
clear place, makes it as strong as where it ends up, and joins it to what's around it.

  MEETINGS   31, in the order of the ring: a class, and the one that stands across the sky from it. They're near the middle, since that's where the two roads meet.
  INWARD     the rest of the middle: what's left when you've stopped being any class in particular
  OUTWARD    out past the pictures: journeys, trades and weather, and then things that nobody's got a name for yet
  RULED      a name for each of the newer rules (combat/laws.py), four options made out of the rule
"""
MEETINGS = """
The Poisoned Banner | Dip the Blade = @swing 30 1 > foe taken 4 2 | Drink It First = law:if_ailing_dmg:14; law:if_ailing_taken:5 | Let It Work = law:per_dots_dmg:2; r:strength:5 | Shield Wall = law:per_curses_taken:1; g:armor_pct:5
The Tavern Knife | Everybody Down = law:if_wide_dmg:10 | Out the Window = g:dodge:3; @avoid 45 1 > buff haste 12 2 | Bottle and Dagger = law:if_dual_dmg:9 | Who Threw That = law:if_debut_dmg:12
The Hymn for Hunting Monsters | First Verse = law:if_boss_dmg:10 | Second Verse = law:party_dmg:3 | Chorus = law:party_taken:3 | Bring a Torch = g:fire_damage_pct:5; g:holy_damage_pct:5
The Burning Fletcher | Fire Arrows = g:fire_damage_pct:9 | Long Shot = law:if_back_dmg:10 | Ride Them Down = law:if_front_dmg:10 | Out of Reach = law:if_back_taken:8
The Vow to the Wild | The Hound Kneels Too = law:if_pet_dmg:9; g:pet_health:14 | Bread for the Pack = law:mend:8; g:pet_armor:14 | Track and Smite = law:if_marked_dmg:11 | Sleep in the Open = r:hp5:16; g:healing_taken_pct:5
The Mountain in the Chapel | Stone Font = law:armor_from_stamina:110 | Moss on the Altar = law:if_mending_heal:9; law:if_mending_taken:5 | Avalanche Sermon = g:aoe_damage:9; g:holy_damage_pct:4 | Kneel on Gravel = law:thorns:20
The Garden at Noon | Full Sun = g:holy_damage_pct:9 | Dappled Shade = g:hot_star:11 | Sunflowers = law:per_hots_heal:2 | Wild Roses = law:thorns:12; law:per_hots_dmg:1
The Prayer the Wind Took | Louder = law:if_slow_heal:12 | Quieter = law:if_swift_heal:12 | On the Wind = law:if_wide_heal:10 | Into the Ground = law:opening_shield:10; g:spirit_pct:4
Lightning in the Vein | Quick Blood = g:haste:6 | Hot Blood = @crit 30 1 > leech 28 | Bad Blood = g:nature_damage_pct:5; g:shadow_damage_pct:5 | Thin Blood = law:blood_price:16; law:refund:5
The Contract at Low Tide | Sign in Salt = law:per_dots_dmg:2 | Sign in Ink = law:per_curses_dmg:2 | The Sea Collects = law:mend:9 | Small Print, Wet = law:recall:5; g:spell_penetration:6
The Dragon on a Leash | Longer Leash = g:fire_damage_pct:9 | Shorter Leash = law:if_form_dmg:8; law:if_form_taken:4 | No Leash = law:if_early_dmg:16 | Whose Leash = law:if_hurt_dmg:14
The Whispering Library | Read It Aloud = g:shadow_damage_pct:5; g:arcane_damage_pct:5 | Read It Twice = law:if_again_dmg:10 | Shut the Book = g:magic_damage_taken_pct:-5 | It's Reading You = law:per_turns_dmg:1; g:crit_chance:2
Moonlight on the Graves | Up You Get = law:per_pets_dmg:3 | Lie Back Down = law:kill_heal:6; law:reaping:4 | Cold Light = g:frost_damage_pct:5; g:arcane_damage_pct:5 | Walk Softly = law:if_clean_dmg:10
The Hour of Harvest | On Time = law:if_winded_dmg:11 | Early = law:if_fresh_foe_dmg:13 | Late = law:if_weary_dmg:18 | Again = @kill 100 0 > turn all 1
The Carved Mask | Paint It = law:if_prism_dmg:12 | Wear It = law:if_blessed_dmg:10; law:if_blessed_heal:10 | Break It = law:if_debut_dmg:12 | Bury It = law:per_curses_dmg:2
Gears and Venom | Oil the Fangs = g:nature_damage_pct:9 | Wind It Up = law:per_kinds_dmg:2 | Milk the Snake = g:dot_damage:11 | It Bites Back = @hurt 25 1 > bonusnature 140
The Quiet Duel | Draw First = law:first_strike:50 | Draw Last = law:if_late_dmg:12 | Don't Draw = g:parry:3; g:dodge:2 | Bow = law:if_duel_dmg:11
The Drunk and the Inquisitor | Another Round = law:every_third:24 | Another Question = law:if_marked_dmg:11 | Confess = law:selfish:20; law:kill_heal:4 | Sleep It Off = law:second_wind:26
Watchtower Songs | Sung High = law:if_back_dmg:10; law:party_dmg:1 | Sung Low = law:if_front_taken:7 | Signal Fire = law:if_needed_dmg:14 | All's Well = law:if_whole_dmg:9; law:if_whole_heal:9
The Hellhound's Good Boy | Fetch = g:pet_damage:15 | Stay = law:if_pet_taken:7 | Speak = g:fire_damage_pct:5; g:pet_damage:7 | Roll Over = g:pet_health:26; law:mend:4
The Old Stones Take a Vow | Stand = law:per_turns_taken:1; r:stamina:8 | Speak = law:thorns:14; g:holy_damage_pct:4 | Settle = g:block_value_pct:14; g:armor_pct:4 | Remember = law:per_scars_dmg:1
The Bear at the Altar | Let It In = law:if_form_taken:6; law:if_form_heal:6 | Feed It = g:max_health_pct:6 | It Prays = law:if_after_hit_heal:14 | It Doesn't Pray = law:if_after_heal_dmg:14
Sunrise on Four Winds | East = g:holy_damage_pct:5; g:fire_damage_pct:5 | West = g:nature_damage_pct:5; g:frost_damage_pct:5 | North = law:party_taken:3 | South = law:party_heal:4
The Storm Before Mass | The Bells Won't Stop = law:every_fourth:36 | Everybody Inside = law:opening_shield:12; law:party_taken:1 | The Roof Goes = g:aoe_damage:11 | Candles Out = law:if_dry_heal:14; law:if_dry_dmg:14
Red Water | It Comes In = @hit 20 1 > leech 24 | It Goes Out = law:if_brim_dmg:11; law:if_brim_heal:11 | What It Leaves = g:dot_damage:6; g:hot_star:6 | Swim Anyway = law:per_wounds_dmg:1; g:healing_taken_pct:4
The Match and the Contract | Light It = g:fire_damage_pct:5; g:shadow_damage_pct:5 | Read It First = law:afflicted:11 | Burn the Copy = @crit 28 2 > turn all 1 | Keep the Ashes = law:kill_heal:5; law:refund:4
The Scholar Eats a Demon | Raw = law:spell_power_from_stamina:3 | Cooked = g:max_health_pct:4; g:spell_damage:3 | With Salt = law:if_rare_dmg:12 | It Disagrees = law:if_ailing_dmg:14
What the Stars Said Back | Once = law:if_debut_dmg:12; law:if_debut_heal:12 | Twice = law:if_again_dmg:10; law:if_again_heal:10 | Backward = law:recall:6 | Very Quietly = g:shadow_damage_pct:5; g:arcane_damage_pct:5
The Funeral That Ran Backward | Up = law:death_save:26 | Out = law:if_fallen_dmg:18; law:if_fallen_heal:18 | Home = law:second_wind:26 | Breakfast = law:opening_pool:30; g:haste:3
The Rune on the Scythe | Cut Deep = g:crit_damage_pct:9 | Cut Wide = law:if_wide_dmg:10 | Cut Once = law:first_strike:50 | Never Dull = law:per_kinds_dmg:2
The Exploding Doll | Pin It = law:if_marked_dmg:11 | Wind It = law:every_third:24 | Drop It = g:aoe_damage:11 | Give It to Somebody = law:party_dmg:3
"""
INWARD = """
The Room Before the Room | Knock = law:if_debut_dmg:12; law:if_debut_heal:8 | Wait = law:opening_shield:14 | Listen = g:dodge:3; law:if_clean_dmg:5 | Go In = law:if_early_dmg:16
A Chair by the Fire | Sit = r:hp5:24 | Poke It = g:fire_damage_pct:9 | Tell a Story = law:party_heal:4 | Fall Asleep = law:second_wind:28
The Stairs That Only Go Down | One = law:per_wounds_dmg:1; r:stamina:6 | Two = law:per_wounds_taken:1 | Three = law:per_empty_dmg:1; g:haste:2 | All of Them = law:wounded_fury:22
The Mirror With Your Back in It | Turn Round = law:if_after_hit_heal:14; law:if_after_heal_dmg:14 | Don't = law:if_again_dmg:10; law:if_again_heal:10 | Wave = law:recall:6 | Break It = law:if_prism_dmg:13
Seven Locked Drawers | Letters = r:intellect:9; r:mp5:7 | Knives = r:agility:9; r:crit_rating:16 | Keys = g:armor_penetration_pct:9; g:spell_penetration:5 | Teeth = law:reaping:5
The Knot | Pull = law:per_kinds_dmg:2 | Cut = law:overkill:75 | Untie = g:all_ability_cost_pct:7 | Wear It = law:per_gifts_taken:1
Something Under the Floor | Feed It = g:pet_damage:15 | Nail It Shut = g:block:4; g:armor_pct:4 | Talk to It = g:shadow_damage_pct:9 | Go Down = law:if_lone_dmg:10; law:if_lone_taken:5
The Last Dry Match | Now = law:if_dry_dmg:16; law:if_dry_heal:16 | Not Yet = law:if_brim_dmg:12; law:if_brim_heal:12 | Cup Your Hands = law:refund:8 | Light Hers = law:party_dmg:3
The Mercy of Small Rooms | Whisper = law:if_narrow_heal:9 | Bandage = g:low_health_healing_pct:14 | Hold a Hand = law:per_worries_heal:4 | Shut the Curtain = law:if_low_friend_heal:12
Four Hands on One Rope | Heave = law:per_friends_dmg:2 | Hold = law:per_friends_taken:1 | Sing = law:per_friends_heal:3 | Let Go = law:if_fallen_dmg:22
The Second Heart | Beat = law:pulse:3 | Skip = law:recall:6 | Race = g:haste:6; law:if_hurt_dmg:4 | Stop = law:death_save:30
The Cartographer's Mistake | Here = law:if_front_dmg:9; law:if_front_taken:3 | There = law:if_back_dmg:9; law:if_back_heal:9 | Nowhere = g:dodge:4 | Everywhere = g:aoe_damage:11
A Bell With No Tongue | Swing It = g:physical_damage:5; g:hit_rating:1 | Fill It = law:overheal_shield:32 | Melt It = g:fire_damage_pct:5; g:physical_damage:3 | Hang It Anyway = law:every_fourth:36
Bread in the Dark | Break It = law:mend:9 | Share It = law:selfish:22 | Save It = law:if_late_heal:12; law:if_late_dmg:12 | Trade It = law:burn:15
The Weight You Got Used To | Put It Down = g:haste:6 | Keep It = r:stamina:14; g:block_value_pct:8 | Throw It = law:first_strike:52 | Give It Away = law:party_taken:2; law:thorns:8
The Long Hallway | Run = law:if_swift_dmg:12; law:if_swift_heal:12 | Walk = law:per_turns_dmg:1; law:per_turns_heal:1 | Look in Every Door = law:per_kinds_dmg:2; law:per_kinds_heal:2 | Turn Back = law:if_hurt_taken:12
The Unsent Letters | Dear = law:if_tended_heal:10 | Sorry = law:if_after_hit_heal:16 | Yours = law:if_own_heal:18; law:if_own_heal:4 | Burned = law:burn:16
Under One Umbrella | Yours = law:if_shielded_dmg:12; law:if_shielded_heal:8 | Hers = law:party_taken:3 | The Rain's = g:nature_damage_pct:5; g:frost_damage_pct:5 | The Wind's = g:haste:4; g:dodge:2
The Sum of Your Scars | Count Them = law:per_scars_dmg:1; law:per_scars_heal:1 | Hide Them = law:per_scars_taken:1 | Show Them = law:thorns:22 | Earn More = law:if_hurt_dmg:16
Everybody's Grandmother | Eat = g:max_health_pct:6 | Coat = law:opening_shield:14 | Kiss It Better = g:healing_taken_pct:9 | She Fought Too = law:if_weary_dmg:16; law:if_weary_heal:16
The Coin You Kept | Spend It = law:blood_price:18 | Flip It = g:crit_chance:4 | Bite It = r:attack_power:16; r:spell_power:8 | Bury It = law:refund:9
A Door Drawn in Chalk | Push = law:if_spell_after_blade_dmg:16; law:if_spell_after_blade_heal:16 | Pull = law:if_blade_after_spell_dmg:16 | Knock = law:if_debut_dmg:13 | Rub It Out = g:magic_damage_taken_pct:-6
The Weather Inside | Fog = g:dodge:4 | Thunder = @crit 28 1 > splash 26 | Drizzle = g:hot_star:11; r:mp5:5 | Clear = law:if_whole_dmg:10; law:if_whole_heal:10
What the Fire Left | Nails = r:armor:240; law:thorns:8 | A Spoon = law:kill_heal:6 | The Hearth = g:fire_damage_pct:6; r:hp5:10 | You = law:death_save:28
The Borrowed Hour | From Tomorrow = law:if_early_dmg:14; law:if_early_heal:14 | From Yesterday = law:recall:7 | From Somebody = law:if_borrowed_dmg:15; law:if_borrowed_heal:15 | Give It Back = @kill 100 0 > turn all 1
A Song Without the Words | Hum It = law:party_heal:4 | Whistle It = law:party_dmg:3 | Tap It = law:every_third:24 | Forget It = law:if_change_dmg:10; law:if_change_heal:10
The Patient Knife | Wait = law:if_late_dmg:13 | Wait Longer = law:if_weary_dmg:20 | Now = law:if_winded_dmg:12 | Too Late = g:low_health_damage_pct:14
Nobody's Shield | Pick It Up = law:if_board_taken:6; g:block:2 | Polish It = law:if_shielded_dmg:12 | Hand It On = law:party_taken:3 | Hit Them With It = law:if_board_dmg:8; g:threat_generation_pct:8
The Handful of Dirt | From Home = g:all_stats_pct:3 | From the Grave = g:shadow_damage_pct:6; law:reaping:3 | From the Garden = g:hot_star:11 | In the Eye = @hit 18 2 > foe dealt -7 2
Twelve Candles | Light One = g:holy_damage_pct:9 | Light Them All = law:if_wide_heal:11 | Blow Them Out = g:shadow_damage_pct:9 | Count Them = law:every_third:24
The Animal You Were | Teeth = law:if_form_dmg:8; g:crit_chance:1 | Fur = law:if_form_taken:6 | Nose = law:if_marked_dmg:11 | Den = r:hp5:18; law:if_whole_heal:6
The Question on the Wall | Answer It = g:all_damage:5 | Answer It Kindly = g:healing_done_star:6 | Don't Answer = g:damage_taken_pct:-4 | Ask Another = law:recall:7
Low Light | Squint = g:crit_damage_pct:10 | Reach = law:if_narrow_dmg:8 | Trust It = law:if_clean_dmg:11; law:if_clean_heal:11 | Wait for Morning = law:per_turns_taken:1
The Shape of a Hand in the Snow | Fit Yours In = g:frost_damage_pct:9 | Leave It = law:if_lone_heal:12; law:if_lone_dmg:8 | Follow It = law:if_marked_dmg:11 | Warm It = law:mend:9
The Three Bad Years | The First = law:if_hurt_taken:12 | The Second = law:if_dry_dmg:16; law:if_dry_heal:16 | The Third = law:if_fallen_dmg:20; law:if_fallen_taken:8 | The One After = g:healing_taken_pct:6; g:max_health_pct:3
The Tooth in the Bread | Spit It Out = law:first_cc:1; g:haste:2 | Swallow It = r:stamina:12; g:healing_taken_pct:3 | Whose Is It = law:if_debut_dmg:12 | Wear It = r:attack_power:20
The Best Seat in the House | Front Row = law:if_front_dmg:10; law:if_front_heal:10 | The Gods = law:if_back_dmg:10; law:if_back_heal:10 | The Wings = g:dodge:4 | The Stage = law:if_boss_dmg:11
The Middle of the Lake | Swim = g:frost_damage_pct:5; g:nature_damage_pct:5 | Float = law:if_brim_heal:12; law:if_brim_dmg:12 | Sink = law:per_wounds_taken:1 | Drink = g:max_mana_pct:8; r:mp5:5
Every Name You've Answered To | The First = g:all_stats_pct:3 | The Wrong One = law:per_classes_dmg:2; law:per_classes_heal:2 | The Rude One = g:threat_generation_pct:12; law:thorns:12 | The Last = law:death_save:28
The Kindness of Locked Doors | Bolt = law:opening_shield:14 | Chain = g:block_value_pct:18 | Bar = g:physical_damage_taken_pct:-5 | Key Under the Mat = law:if_needed_taken:9; law:if_needed_heal:9
Two Left Feet | Dance Anyway = g:haste:6 | Step on Them = law:if_front_dmg:10 | Sit This Out = law:if_back_heal:11 | Lead = law:party_dmg:3
The Echo Goes First | Hello = law:every_fourth:38 | Hello = law:if_again_heal:12; law:if_again_dmg:8 | Who's There = law:if_early_taken:14 | Goodbye = law:overkill:80
The Tailor's Measure | Taken In = g:crit_chance:2; g:haste:3 | Let Out = g:max_health_pct:6 | Turned Up = law:if_blessed_dmg:10; law:if_blessed_heal:10 | Patched = law:per_gifts_dmg:1; law:per_gifts_heal:1
What Holds the Roof Up | You = g:damage_taken_pct:-4 | Them = law:per_friends_taken:1; law:per_friends_heal:1 | Habit = law:per_turns_taken:1 | Nothing = law:if_hale_dmg:11
The Coal and the Diamond | Pressure = law:per_scars_dmg:1; r:stamina:6 | Time = law:if_weary_dmg:18; law:if_weary_heal:18 | Light = g:crit_damage_pct:10 | Heat = g:fire_damage_pct:9
The Children's Rhyme | One for Sorrow = g:shadow_damage_pct:9 | Two for Joy = g:healing_done_star:6 | Three for a Fight = law:if_crowd_dmg:10 | Four for a Quiet Night = g:hot_star:11
The Stone in Your Shoe | Leave It In = law:per_turns_dmg:1; law:if_hurt_dmg:4 | Take It Out = g:haste:6 | Throw It = @hit 16 1 > bonus 65 | Keep It = r:armor:260
The Hollow Tree Hotel | Room One = g:pet_health:16; g:pet_damage:8 | Room Two = g:hot_star:11 | Room Three = law:if_ailing_taken:8; law:if_ailing_heal:8 | The Roof = law:if_back_dmg:10
The Same Water Twice | First Time = law:if_debut_heal:14; law:if_debut_dmg:8 | Second Time = law:if_again_heal:12; law:if_again_dmg:8 | Upstream = g:max_mana_pct:9 | Downstream = law:mend:9
Hush | Now = law:if_swift_heal:12; law:if_swift_dmg:12 | Later = law:if_rare_heal:12; law:if_rare_dmg:12 | Always = g:threat_generation_pct:-10; g:crit_chance:3 | Never = law:thorns:22
"""
OUTWARD = """
The Ferry to Nowhere Much | Pay the Man = law:refund:9 | Row Yourself = g:haste:6 | Fall In = g:frost_damage_pct:9 | Miss It = law:if_late_dmg:13; law:if_late_heal:13
The Salt Miner's Lunch | Bread = r:stamina:14 | Cheese = r:hp5:22 | Onion = @hurt 25 2 > foe dealt -7 2 | Canary = law:if_early_taken:15
The Kite Eaters | String = law:if_back_dmg:10 | Tail = g:dodge:4 | Wind = g:haste:6 | Teeth = g:crit_damage_pct:10
The Seventh Daughter | Sees = g:crit_chance:4 | Hears = law:first_cc:1; g:dodge:1 | Knows = g:spell_damage:5 | Tells = law:if_marked_dmg:12
The Blind Horse Fair | Buy = g:pet_damage:15 | Sell = law:refund:9 | Steal = law:if_borrowed_dmg:16; law:if_borrowed_heal:16 | Ride = law:if_early_dmg:17
The Ditch Diggers' Union | Dig = g:physical_damage:5 | Lean = law:per_turns_taken:1; r:hp5:6 | Strike = law:per_friends_dmg:2 | Lunch = law:kill_heal:6
The Lighthouse in the Wheat | Keep It Lit = law:if_whole_heal:11; law:if_whole_dmg:7 | Climb = law:if_back_heal:11 | Signal = law:if_needed_dmg:16 | Reap = law:reaping:6
The Widow's Good Coat | Wear It = law:if_shielded_taken:7 | Mend It = law:overheal_shield:34 | Burn It = g:fire_damage_pct:9 | Give It = law:mend:9
The Puppet Who Cut Its Strings | Walk = law:if_lone_dmg:11 | Fall = law:per_wounds_dmg:1; law:per_wounds_heal:1 | Bite = g:crit_chance:2; g:crit_damage_pct:5 | Thank You = law:if_after_heal_dmg:17
The Beggar's Orchestra | Spoons = law:every_third:26 | Bucket = law:thorns:22 | Comb = law:party_heal:4 | Hat = law:refund:9
The Miller's Three Sons | The Strong One = r:strength:12; r:stamina:6 | The Clever One = r:intellect:10; r:spell_power:5 | The Lazy One = g:all_ability_cost_pct:8 | The Cat = g:pet_damage:8; g:dodge:2
The Snow Globe Maker | Shake = g:frost_damage_pct:9 | Set Down = law:if_clean_taken:9 | Drop = g:aoe_damage:11 | Look In = law:if_narrow_dmg:9
The Well-Read Wolf | Page One = law:if_debut_dmg:13 | The Middle = law:per_kinds_dmg:2 | The End = law:if_winded_dmg:12 | The Author = @kill 100 0 > buff dmg 12 2
The Honest Weathervane | North = g:frost_damage_pct:9 | South = g:fire_damage_pct:9 | East = g:holy_damage_pct:9 | Stuck = g:physical_damage:5; g:armor_pct:3
The Travelling Dentist | Pull = law:first_strike:55 | Fill = law:if_low_friend_heal:12 | Polish = g:crit_chance:4 | Next = law:if_change_dmg:10; law:if_change_heal:10
The Upside-Down Umbrella | Catch It = law:selfish:24 | Spill It = law:if_wide_heal:11; law:if_wide_dmg:7 | Sail It = g:haste:6 | Fold It = g:parry:2; g:block:2
The Goose Who Would Be General | Charge = law:if_front_dmg:10; law:if_early_dmg:5 | Honk = g:threat_generation_pct:16; law:party_dmg:1 | Retreat = law:if_hurt_taken:13 | Medals = law:per_gifts_dmg:1; law:per_gifts_taken:1
The Glassblower's Lungs | In = law:if_brim_dmg:13; law:if_brim_heal:13 | Hold = law:if_slow_dmg:13; law:if_slow_heal:13 | Out = g:fire_damage_pct:6; g:aoe_damage:5 | Cough = law:if_ailing_dmg:14
The Night Bus | Upstairs = law:if_back_dmg:10; law:if_back_heal:10 | Downstairs = law:if_front_taken:7 | Wrong Stop = law:recall:7 | Asleep = law:second_wind:30
The Beekeeper's Widow | Veil = g:magic_damage_taken_pct:-6 | Smoke = @hit 20 2 > foe haste -10 2 | Honey = g:healing_done_star:3; g:hot_star:6 | All of Them at Once = law:per_foes_dmg:4
A Hundred Miles of Fence | Post = r:armor:280 | Wire = law:thorns:24 | Gate = law:if_needed_taken:10 | The Other Side = law:if_borrowed_dmg:16; law:if_borrowed_heal:16
The Rainmaker's Debt | Paid = g:nature_damage_pct:9 | Owed = law:blood_price:18; g:max_health_pct:2 | Forgiven = law:refund:9 | Drowned = g:frost_damage_pct:9
The Taxidermist's Dream | Fox = g:dodge:4 | Bear = law:if_form_taken:7; r:stamina:5 | Owl = law:if_clean_dmg:12 | You = law:death_save:30
Snow on the Forge | Hiss = g:fire_damage_pct:5; g:frost_damage_pct:5 | Ring = law:every_fourth:38 | Temper = g:armor_penetration_pct:10 | Quench = law:if_after_heal_dmg:17
The Ladder in the Orchard | Up = law:per_turns_dmg:1; law:per_turns_heal:1 | Down = law:per_wounds_taken:1; r:hp5:4 | Reach = law:if_back_dmg:10 | Shake the Tree = g:aoe_damage:11
The Fisherman's Lie | This Big = law:if_boss_dmg:11 | It Got Away = law:if_winded_dmg:12 | You Should've Seen It = g:crit_damage_pct:10 | Supper = law:kill_heal:7
The Empty Birdcage | Sing = law:party_dmg:3 | Open = g:haste:6 | Shut = g:block:4; law:hardening:1 | Look Up = law:if_lone_dmg:11; law:if_lone_heal:11
The Postman's Dog | Bite = g:pet_damage:15 | Chase = law:if_early_dmg:17 | Wait = law:if_late_dmg:13 | Friends Now = law:if_pet_heal:9; law:if_pet_taken:5
The Clockmaker's Apprentice | Tick = law:every_third:26 | Tock = law:recall:7 | Wind It = law:if_plain_dmg:11; law:if_plain_heal:11 | Smash It = law:first_strike:55
Bones for the Broth | Crack = g:physical_damage:5 | Simmer = g:dot_damage:12 | Season = law:if_blessed_dmg:10; law:if_blessed_heal:10 | Serve = law:party_heal:4
The Sleepwalker's Map | Left Foot = g:dodge:4 | Right Foot = g:haste:6 | Stairs = law:if_hurt_taken:13 | Window = law:second_wind:30
The Pig Who Paid Its Way | Trotter = r:attack_power:18; r:stamina:4 | Snout = law:if_marked_dmg:12 | Ham = g:max_health_pct:6 | Squeal = @hurt 25 2 > buff haste 12 2
The Copper Roof | Rain = g:nature_damage_pct:9 | Green = g:hot_star:12 | Leak = law:mend:9 | Lightning = @crit 28 1 > splash 28
The Quarrel of Ravens | Two = law:if_dual_dmg:9 | Three = law:if_crowd_dmg:11 | Four = law:per_foes_dmg:4 | One = law:if_duel_dmg:12
The Bishop's Bad Knee | Kneel = g:holy_damage_pct:5; g:healing_done_star:3 | Limp = law:per_wounds_heal:1; g:spirit_pct:2 | Complain = law:thorns:20 | Cane = law:if_great_dmg:9
The Winter Wedding | Vow = law:if_whole_dmg:11; law:if_whole_heal:11 | Veil = law:opening_shield:15 | Cake = g:healing_taken_pct:9 | Snowball = g:frost_damage_pct:9
The Baker's Dozenth | One Extra = law:recall:7 | Crust = r:armor:280 | Crumb = law:per_kinds_heal:2; law:per_kinds_dmg:2 | Burnt = g:fire_damage_pct:9
The Last Inn Before the Desert | Water = law:if_brim_dmg:13; law:if_brim_heal:13 | Shade = law:if_back_taken:8 | Stable = g:pet_health:26 | Nothing = law:if_dry_dmg:17; law:if_dry_heal:17
The Old Soldier's Garden | Beans = r:hp5:22 | Roses = law:thorns:22 | Medals = law:per_scars_dmg:1; law:per_scars_taken:1 | Bench = law:if_weary_taken:12
The Smallest Violin | Weep = law:burn:17 | Pluck = law:if_swift_dmg:12; law:if_swift_heal:12 | Bow = law:if_slow_dmg:13; law:if_slow_heal:13 | Snap = @crit 30 1 > bonus 45
The Apothecary's Shelf | Blue Bottle = r:mp5:12 | Red Bottle = r:hp5:22 | Green Bottle = g:nature_damage_pct:9 | Don't Touch = law:per_curses_dmg:2
The Rope Bridge | Hold On = law:if_hurt_taken:13 | Run = law:if_early_dmg:17 | Cut It = law:overkill:85 | Don't Look = law:first_cc:1; g:hit_rating:1
The Hedge Maze | Left = law:if_change_dmg:10; law:if_change_heal:10 | Left Again = law:if_again_dmg:11; law:if_again_heal:11 | Through = g:armor_penetration_pct:10 | Shout = law:party_dmg:3
The Iron Stove | Door = g:fire_damage_pct:9 | Pipe = law:burn:17 | Belly = g:max_health_pct:6 | Legs = r:armor:280
The Tightrope Walker's Lunch | Balance = law:if_spell_after_blade_dmg:17; law:if_blade_after_spell_dmg:17 | Look Down = law:if_clean_dmg:12 | Net = law:death_save:30 | No Net = law:if_hale_dmg:12
The Shepherd's Bad Dream | Count Them = law:per_foes_taken:2; law:per_foes_dmg:2 | One's Missing = law:if_fallen_heal:24; law:if_fallen_dmg:18 | Wolf = law:if_small_dmg:14 | Wake Up = law:second_wind:30
The Paper Boat | Fold = g:dodge:4 | Float = law:if_shielded_dmg:13; law:if_shielded_heal:13 | Sink = law:per_empty_dmg:1; law:per_empty_heal:1 | Another = law:refund:9
The Moon's Bad Side | Craters = law:per_scars_dmg:1; r:stamina:5 | Dust = @hit 18 2 > foe dealt -7 2 | Dark = g:shadow_damage_pct:9 | Cold = g:frost_damage_pct:9
The Cook's Revenge | Salt = @hit 20 1 > foe taken 4 2 | Pepper = g:crit_chance:4 | Knife = law:first_strike:55 | Compliments = law:kill_heal:7
The Harbor With No Sea | Anchor = law:per_turns_taken:1; r:armor:80 | Gulls = g:pet_damage:15 | Rust = law:per_curses_dmg:2 | Wait for It = law:if_weary_dmg:20; law:if_weary_heal:20
The Spare Room | Bed = r:hp5:22 | Window = g:dodge:4 | Dust = law:if_clean_heal:12; law:if_clean_dmg:12 | Whoever's in It = g:pet_health:14; g:pet_damage:8
The Lantern Fish | Lure = law:if_marked_dmg:12 | Light = g:holy_damage_pct:5; g:frost_damage_pct:5 | Teeth = g:crit_damage_pct:10 | Depth = law:per_empty_dmg:1; g:max_mana_pct:3
The Oldest Joke | Set It Up = law:if_debut_dmg:13; law:if_debut_heal:9 | Pause = law:if_slow_dmg:14 | Land It = g:crit_damage_pct:10 | Explain It = law:if_again_dmg:11
The Threadbare Carpet | Beat It = g:physical_damage:5 | Fly It = g:haste:4; g:dodge:2 | Under It = law:if_low_friend_heal:12 | On It = law:if_front_heal:11; law:if_front_dmg:7
The Village That Moved in the Night | Pack = law:opening_pool:36; g:haste:2 | Push = r:strength:12; r:attack_power:8 | Hush = law:if_clean_dmg:12 | Unpack = law:per_kinds_dmg:2; law:per_kinds_heal:2
The Goldsmith's Thumb | Press = g:crit_chance:4 | Weigh = law:if_narrow_dmg:9; law:if_narrow_heal:9 | Bite = law:reaping:6 | Bandage = law:if_mending_dmg:11; law:if_mending_taken:5
The Hill That Hums | Low = law:pulse:3 | Lower = law:if_slow_heal:14; law:if_slow_dmg:14 | Lie Down on It = r:hp5:22 | Hum Back = law:party_heal:4
The Wrong Funeral | Stay = law:per_worries_heal:5 | Leave = g:haste:6 | Cry Anyway = law:burn:17 | Sandwiches = g:max_health_pct:6
The Ice Seller's Summer | Quick = law:if_early_dmg:17; law:if_early_heal:17 | Shade = g:frost_damage_pct:9 | Puddle = law:mend:9 | Change of Trade = law:per_classes_dmg:2; law:per_classes_heal:2
The Third Oar | Pull = law:per_friends_dmg:2; law:per_friends_heal:2 | Steer = g:hit_rating:2; g:crit_chance:2 | Swing It = law:if_great_dmg:9 | Whose Is It = law:if_borrowed_dmg:16; law:if_borrowed_heal:16
The Schoolmaster's Cane | Point = law:if_marked_dmg:12 | Tap = law:every_third:26 | Swish = law:if_swift_dmg:13 | Snap It = g:damage_taken_pct:-4
The Barrel Rider | In = g:block_value_pct:18; g:block:1 | Out = law:if_hurt_dmg:17 | Over = g:aoe_damage:11 | Empty = law:per_empty_dmg:1; g:crit_chance:1
The Fog Merchant | A Little = g:dodge:4 | A Lot = law:party_taken:3 | Yesterday's = law:recall:7 | Free Sample = law:refund:9
The Star That Fell in the Pond | Fish It Out = g:arcane_damage_pct:9 | Leave It = law:if_whole_heal:11; law:if_whole_dmg:7 | Drink = g:max_mana_pct:9 | Wish = law:every_fourth:38
The Tin Soldier's Heart | Melt = g:fire_damage_pct:5; g:healing_done_star:3 | March = law:per_turns_dmg:1; r:stamina:6 | Stand = law:if_front_taken:8 | Lead = law:party_dmg:3
The Locksmith's Daughter | Pick = g:armor_penetration_pct:10; g:spell_penetration:6 | Turn = law:if_change_dmg:10; law:if_change_heal:10 | Swallow the Key = law:opening_shield:15 | Kick = law:first_strike:55
The Honeymoon at the End of the World | Champagne = law:if_blessed_dmg:11; law:if_blessed_heal:11 | View = law:if_back_dmg:10; law:if_back_heal:10 | Hold On = law:death_save:30 | Again = law:recall:7
The Rust Garden | Water It = g:nature_damage_pct:9 | Prune It = law:if_winded_dmg:12 | Sit in It = law:thorns:22 | Eat It = law:if_ailing_dmg:14; law:if_ailing_heal:14
The Ghost's Umbrella Stand | Take One = law:if_shielded_dmg:13 | Leave One = law:mend:9 | It's Still Wet = g:frost_damage_pct:5; g:shadow_damage_pct:5 | Sorry = law:if_after_hit_heal:17
The Crooked Mile | Sixpence = law:refund:9 | Stile = g:dodge:4 | Cat = g:pet_damage:15 | House = law:hardening:2; r:hp5:8
The Dust on the Trumpet | Blow = law:party_dmg:3; law:if_early_dmg:3 | Polish = g:holy_damage_pct:9 | Mute = g:threat_generation_pct:-10; g:crit_damage_pct:8 | March = law:per_friends_dmg:2
The Coldest Kitchen | Knife = law:if_dual_dmg:9 | Pan = law:if_board_dmg:9; law:if_board_taken:4 | Fire = g:fire_damage_pct:5; g:frost_damage_pct:5 | Cook = law:kill_heal:7
The Diver's Last Breath | In = law:if_brim_dmg:13; law:if_brim_heal:13 | Hold = law:per_turns_taken:1 | Pearl = g:crit_damage_pct:10 | Up = law:second_wind:30
The Road That Forgot | Where = law:if_debut_dmg:13; law:if_debut_heal:13 | Who = law:if_lone_dmg:11 | When = law:recall:7 | Why = g:all_damage:3; g:healing_done_star:3
The Queen's Spare Teeth | Gold = r:crit_rating:34; r:attack_power:8 | Bone = r:stamina:14 | Wood = r:spirit:10; r:hp5:8 | Sharp = @crit 32 1 > leech 28
The Mountain's Little Brother | Push = law:if_front_dmg:10; g:threat_generation_pct:6 | Stand = r:armor:280 | Roll = g:aoe_damage:11 | Grow = law:per_turns_taken:1; law:per_turns_dmg:1
The Drum Nobody Hit | Once = law:first_strike:55 | Twice = law:if_again_dmg:11; law:if_again_heal:11 | A Third Time = law:every_third:26 | Put Your Ear on It = law:pulse:3
The Thief Who Left Things | A Knife = g:physical_damage:5; g:crit_chance:1 | A Loaf = law:selfish:22 | A Note = g:spell_damage:5 | The Door Open = law:if_early_heal:17; law:if_early_dmg:12
The Swimming Cathedral | Nave = law:if_wide_heal:11 | Spire = law:if_narrow_dmg:9; law:if_narrow_heal:9 | Crypt = g:shadow_damage_pct:5; g:holy_damage_pct:5 | Bells = law:every_fourth:38
The Hour the Wolves Rest | Now = law:if_clean_dmg:12; law:if_clean_heal:12 | Sleep Beside Them = law:if_pet_taken:7; g:pet_damage:6 | Slip By = g:dodge:4 | Wake Them = law:if_crowd_dmg:11
The Tallest Man in the Room | Look = law:if_small_dmg:14 | Duck = g:dodge:4 | Reach = law:if_wide_dmg:10 | Sit Down = law:if_mending_taken:7; r:hp5:6
The Salt Bride | Tears = law:burn:17 | Veil = g:magic_damage_taken_pct:-6 | Wound = @hit 20 1 > foe taken 4 2 | Sea = g:frost_damage_pct:5; g:nature_damage_pct:5
The Tree With One Leaf | Wait = law:if_weary_dmg:20; law:if_weary_heal:20 | Shake = g:haste:6 | Water = g:hot_star:12 | Let Go = law:if_fallen_dmg:24; law:if_fallen_heal:20
The Carpenter's Ghost | Measure = law:if_debut_dmg:13 | Measure Again = law:if_again_dmg:11 | Cut = g:crit_chance:4 | Sweep Up = law:if_small_dmg:14; law:kill_heal:2
The Weatherman's Apology | Rain = g:nature_damage_pct:5; g:frost_damage_pct:5 | Sun = g:holy_damage_pct:5; g:fire_damage_pct:5 | Neither = g:physical_damage:5 | All Four = law:if_prism_dmg:14
The Merry-Go-Round Horse | Up = law:if_hale_dmg:12; law:if_hale_heal:12 | Down = law:if_hurt_dmg:17; law:if_hurt_heal:17 | Round = law:if_change_dmg:10; law:if_change_heal:10 | Off = g:haste:6
The Man Who Married a River | In Spring = law:mend:9 | In Summer = g:max_mana_pct:9 | In Autumn = g:hot_star:12 | In Winter = law:if_hurt_taken:13
The Unfinished Portrait | Eyes = g:crit_chance:4 | Mouth = law:party_heal:4 | Hands = g:physical_damage:3; g:spell_damage:3 | The Rest of It = law:per_kinds_dmg:2; law:per_kinds_taken:1
Eleven Empty Cups | Wash Them = law:refund:9 | Stack Them = law:per_empty_dmg:1; law:per_empty_heal:1 | Smash Them = g:aoe_damage:11 | Fill One = law:pulse:3
The Bridge Troll's Retirement | Slippers = r:hp5:22 | Toll = law:kill_heal:7 | Goat = g:pet_damage:15 | One More = law:if_boss_dmg:11
The Boy Who Swallowed the Compass | North = law:if_front_dmg:10; law:if_front_taken:3 | South = law:if_back_dmg:10; law:if_back_taken:3 | Spinning = law:if_prism_dmg:14 | Lost = law:if_lone_dmg:11; law:if_lone_taken:5
The Curtain Call | Bow = law:if_winded_dmg:12 | Roses = law:selfish:24 | Encore = law:recall:7 | Trapdoor = law:death_save:30
The Honest Mirror Company | Taller = g:max_health_pct:6 | Thinner = g:dodge:4 | Older = law:if_weary_dmg:20 | As You Are = g:all_stats_pct:3
The Whale's Opinion | Deep = law:if_slow_dmg:14; law:if_slow_heal:14 | Wide = law:if_wide_dmg:10; law:if_wide_heal:10 | Slow = law:per_turns_heal:1; law:per_turns_taken:1 | Sad = law:burn:17
The Sword in the Baby's Crib | Hers = law:if_lone_taken:7; law:if_lone_dmg:7 | Her Mother's = law:if_needed_dmg:17 | Blunt = law:mend:9 | Not Any More = g:crit_damage_pct:10
The Fifth Musketeer | Pistol = law:if_back_dmg:10; g:crit_chance:1 | Hat = g:dodge:4 | Horse = law:if_early_dmg:17 | Forgotten = law:if_fallen_dmg:24; law:if_fallen_taken:8
The Harvest Moon's Shadow | Cut = law:reaping:6 | Bind = @hit 16 2 > foe haste -12 2 | Carry = r:strength:12; r:stamina:6 | Dance = g:haste:6
The Cellar Full of Summers | Open One = law:if_debut_heal:14; law:if_debut_dmg:10 | Share One = law:party_heal:4 | Save One = law:if_late_heal:14; law:if_late_dmg:10 | Drink Them All = law:if_brim_dmg:13; law:if_brim_heal:13
The Hangman's Holiday | Slack = g:haste:6 | Knot = @hit 14 3 > foe haste -15 2 | Drop = law:if_winded_dmg:12 | Fish = law:kill_heal:7
The Mapmaker's Monsters | Here = law:if_boss_dmg:11 | And Here = law:if_crowd_dmg:11 | Friendly = g:pet_damage:15 | Erase It = law:overkill:85
The Longest Word | Say It = law:if_slow_dmg:14; law:if_slow_heal:14 | Spell It = g:spell_damage:5 | Swallow It = law:first_cc:1; g:magic_damage_taken_pct:-3 | Shorten It = g:all_ability_cost_pct:8
The Ditch Between Two Armies | Dig In = law:if_front_taken:8 | Football = law:if_whole_dmg:11; law:if_whole_heal:11 | Wire = law:thorns:24 | Letters Home = law:selfish:24
The Garden Gnome's Revolution | Rake = law:first_strike:55 | Rod = law:if_marked_dmg:12 | Hats = law:per_friends_dmg:2; law:per_friends_taken:1 | At Dawn = law:if_early_dmg:17
The Dead Letter Office | Open It = law:if_borrowed_dmg:16; law:if_borrowed_heal:16 | Deliver It = law:if_fresh_foe_dmg:15 | Return It = law:thorns:24 | Keep It = law:refund:9
The Slowest Arrow | Draw = law:if_slow_dmg:14 | Aim = g:hit_rating:2; g:crit_damage_pct:7 | Loose = law:if_back_dmg:10 | Still Coming = law:if_weary_dmg:20
The Colour of Sundays | Bright = g:holy_damage_pct:9 | Dull = law:if_plain_dmg:12; law:if_plain_heal:12 | Late = law:if_late_heal:14; law:if_late_dmg:12 | Roast = g:max_health_pct:6
The Emperor's Old Clothes | Moths = law:per_dots_dmg:2 | Buttons = law:per_gifts_dmg:1; law:per_gifts_heal:1 | Pockets = law:refund:9 | They Still Fit = g:all_stats_pct:3
"""
FARTHER = """
The Sound of Nobody | Listen = law:if_lone_dmg:12; law:if_lone_heal:12 | Shout = g:aoe_damage:11 | Hum = law:pulse:3 | Join In = g:all_damage:5
The Place Where Maps Are Buried | Dig = law:per_kinds_dmg:2 | Mourn = law:if_fallen_heal:22; law:if_fallen_dmg:22 | Read = law:recall:7 | Walk Over = g:dodge:4
Sky With the Lid Off | Look = g:arcane_damage_pct:9 | Fall Up = g:haste:6 | Hold Something = r:armor:280 | Let Go = law:if_clean_dmg:12
The Thing That Wears the Night | Its Sleeves = law:if_back_taken:8 | Its Hem = g:shadow_damage_pct:9 | Its Buttons = law:per_curses_dmg:2 | Its Lining = g:max_health_pct:6
The Ocean's Attic | Trunk = law:opening_pool:36; r:mp5:4 | Dress = law:if_shielded_heal:13; law:if_shielded_dmg:13 | Bird = g:pet_damage:15 | Leak = g:frost_damage_pct:9
A Door Standing in a Field | Through = law:if_change_dmg:10; law:if_change_heal:10 | Round = g:dodge:4 | Lean = law:per_turns_taken:1 | Take It Home = law:if_board_taken:6; law:if_board_dmg:6
The Giant's Thimble | Wear It = g:block:4 | Fill It = law:if_brim_heal:13; law:if_brim_dmg:13 | Ring It = law:every_fourth:38 | Lose It = law:refund:9
Where the Birds Won't Land | Why = law:per_curses_taken:1; law:per_curses_dmg:1 | Land = law:if_front_dmg:10 | Circle = law:if_back_dmg:10 | Feathers = g:haste:4; g:dodge:2
The Snow That Fell on Purpose | On You = law:if_hurt_taken:13 | On Them = g:frost_damage_pct:9 | On the Dead = law:per_fallen_foes_dmg:3 | On Nobody = law:if_lone_dmg:12
The Tide That Went Out and Kept Going | Follow = law:per_empty_dmg:1; law:per_empty_heal:1 | Wait = law:if_weary_heal:20; law:if_weary_dmg:20 | Shells = law:thorns:22 | Higher Ground = law:if_hale_dmg:12; law:if_hale_heal:12
The House That Dreamed of Walking | Left = r:strength:12; g:haste:2 | Right = r:stamina:14 | Upstairs = law:if_back_heal:11; law:if_back_dmg:11 | Cellar = law:second_wind:30
The Lamplighter's Last Street | One More = law:every_third:26 | Dark One = g:shadow_damage_pct:9 | Oil = law:refund:9 | Home = law:if_whole_heal:11; law:if_whole_dmg:11
The Statue Who Blinked | Did It = law:if_debut_dmg:13 | It Didn't = r:armor:280 | Again = law:if_again_dmg:11 | Run = g:haste:6
Three Moons and a Liar | First = g:frost_damage_pct:9 | Second = g:arcane_damage_pct:9 | Third = g:nature_damage_pct:9 | Him = g:dodge:2; g:crit_chance:2
The Hunger in the Bell Tower | Ring = law:party_dmg:3 | Feed = law:kill_heal:7 | Climb = law:per_turns_dmg:1; g:crit_chance:1 | Bolt the Door = law:opening_shield:15
The City Under the Snowfield | Chimneys = g:fire_damage_pct:5; g:frost_damage_pct:5 | Windows = law:if_marked_dmg:12 | Beds = r:hp5:22 | Lights = law:per_friends_heal:3
The Weaver of Loose Ends | Tie = law:per_kinds_heal:2; law:per_kinds_dmg:2 | Cut = law:overkill:85 | Pull = law:per_dots_dmg:2 | Leave It = law:if_plain_dmg:12; law:if_plain_heal:12
The Animal Behind the Sun | Mane = g:fire_damage_pct:5; g:holy_damage_pct:5 | Paw = law:if_form_dmg:9 | Breath = g:aoe_damage:11 | Asleep = law:if_early_dmg:17
The Grave With Your Name Spelled Wrong | Laugh = law:death_save:30 | Correct It = g:hit_rating:2; g:crit_chance:2 | Lie Down = r:hp5:22 | Leave Flowers = law:mend:9
The Wind's Left Hand | Slap = law:first_strike:55 | Stroke = g:hot_star:12 | Point = law:if_narrow_dmg:9; law:if_narrow_heal:9 | Wave = g:haste:6
A Fire Seen From Far Away | Go = law:if_early_dmg:17; law:if_early_heal:17 | Don't = law:if_back_taken:8 | Whose = law:if_needed_heal:17; law:if_needed_dmg:17 | Yours = g:fire_damage_pct:9
The Library of Rain | Fiction = law:if_prism_dmg:14 | History = law:per_turns_dmg:1; law:per_turns_heal:1 | Poetry = law:party_heal:4 | Overdue = law:if_late_dmg:14; law:if_late_heal:14
The Bottom Step | Sit = law:per_wounds_heal:1; law:per_wounds_dmg:1 | Trip = @hurt 25 2 > ward 6 | Sweep = law:if_small_dmg:14 | It Isn't = law:per_wounds_taken:1
The King of Lost Gloves | Left = law:if_dual_dmg:10 | Right = law:if_great_dmg:10 | Mittens = g:frost_damage_pct:5; g:max_health_pct:3 | Pair = law:if_whole_dmg:11; law:if_whole_heal:11
The Horizon's Other Side | Morning = law:if_hale_dmg:12; law:if_hale_heal:12 | Evening = law:if_winded_dmg:12 | Night = g:shadow_damage_pct:9 | You Again = law:recall:7
The Cloud With Windows | Knock = g:nature_damage_pct:9 | Peek = law:if_clean_dmg:12; law:if_clean_heal:12 | Curtains = g:dodge:4 | Rain = law:if_wide_dmg:10; law:if_wide_heal:10
The Patient Avalanche | A Pebble = law:first_strike:55 | A Rock = law:per_turns_dmg:1; r:armor:80 | A Slope = g:aoe_damage:11 | Quiet = law:if_weary_dmg:20
Every Shadow's Shadow | Thinner = g:dodge:4 | Longer = law:if_late_dmg:14 | Darker = g:shadow_damage_pct:9 | Yours = g:pet_damage:15
The Weight of an Open Hand | Empty = law:per_empty_heal:1; law:per_empty_dmg:1 | Held = law:per_friends_taken:1; law:per_friends_heal:2 | Raised = g:holy_damage_pct:9 | Shut = g:physical_damage:5
The Star That Ate Its Neighbors | Bite = law:per_foes_dmg:4 | Chew = g:dot_damage:12 | Swallow = law:kill_heal:7 | Sorry = law:mend:9
The Silence After the Bell | Hold It = law:if_rare_dmg:14; law:if_rare_heal:14 | Break It = law:if_swift_dmg:13; law:if_swift_heal:13 | Hear It = g:crit_chance:4 | Keep It = g:magic_damage_taken_pct:-6
The Boat Made of Doors | Row = g:haste:6 | Open One = law:if_debut_heal:14; law:if_debut_dmg:14 | Bail = law:refund:9 | Whose Doors = law:per_fallen_foes_dmg:3; law:per_fallen_foes_heal:3
The Orchard on the Moon | Pick = g:arcane_damage_pct:9 | Bite = g:healing_taken_pct:9 | Core = law:opening_shield:15 | Plant = g:hot_star:12
The Animal Trainer's Empty Whip | Crack = law:if_pet_dmg:9; g:pet_damage:6 | Coil = law:if_pet_taken:7; g:pet_health:12 | Drop = law:if_lone_dmg:12 | Kneel = law:mend:9
The Mother of All Potholes | Fall = law:per_wounds_dmg:1; r:stamina:6 | Fill = law:overheal_shield:34 | Name It = law:if_boss_dmg:11 | Wait There = law:if_marked_dmg:12
The Room Full of Hats | Try One = law:if_change_dmg:10; law:if_change_heal:10 | Try All = law:per_classes_dmg:2; law:per_classes_heal:2 | Yours = g:all_stats_pct:3 | It's Breathing = g:pet_damage:15
The Bone Flute | High = law:if_winded_dmg:12 | Low = g:dot_damage:12 | Whose Bone = law:per_fallen_foes_dmg:3; law:kill_heal:3 | Dance = g:haste:6
The Town Drunk's Constellation | The Ladle = law:pulse:3 | The Other Ladle = law:if_again_heal:12; law:if_again_dmg:12 | The Lamppost = law:if_front_taken:8 | The Floor = law:second_wind:30
The Glacier's Grudge | Inch = law:per_turns_dmg:1; g:frost_damage_pct:4 | Mile = law:if_weary_dmg:20; law:if_weary_taken:6 | Crack = g:crit_damage_pct:10 | Forgive = law:if_mending_heal:12; law:if_mending_dmg:9
Somebody Left the Stars On | Turn One Off = law:overkill:85 | Leave Them = g:spell_damage:5; g:max_mana_pct:3 | Who Was It = law:if_debut_dmg:13 | Read by Them = g:crit_chance:4
The Museum of Weather | Hail = g:frost_damage_pct:9 | Drought = law:if_dry_dmg:17; law:if_dry_heal:17 | Flood = law:if_brim_dmg:13; law:if_brim_heal:13 | Gift Shop = law:per_gifts_dmg:1; law:per_gifts_heal:1
The Spider's Good China | Web = @hit 16 2 > foe haste -12 2 | Tea = g:healing_taken_pct:9 | Fangs = g:nature_damage_pct:9 | Eight Cups = law:per_kinds_dmg:2; law:per_kinds_heal:2
The Wolf at the Other Door | This One's Yours = g:pet_damage:15 | Let It In = law:if_hurt_dmg:17 | Back Door = law:if_back_dmg:10 | Both Doors = law:if_duel_dmg:12
The Weight of Yesterday's Rain | Carry It = r:stamina:14 | Pour It = law:mend:9 | Wear It = law:if_ailing_taken:9; law:if_ailing_dmg:9 | Dry Out = g:fire_damage_pct:9
The Saint of Small Repairs | Nail = r:armor:280 | Thread = law:if_low_friend_heal:12 | Glue = law:overheal_shield:34 | Prayer = g:healing_done_star:6
The Night Has Handles | Lift = r:strength:12; r:attack_power:8 | Open = g:shadow_damage_pct:9 | Shut = law:if_clean_taken:9 | Shake = g:aoe_damage:11
Where the Road Keeps Its Teeth | Bite = @crit 32 1 > leech 28 | Grin = law:per_curses_dmg:2 | Milestone = law:per_turns_taken:1; law:per_turns_dmg:1 | Pull One = law:first_strike:55
The Sun's Understudy | Learn It = law:if_debut_heal:14; law:if_debut_dmg:14 | Tonight = g:holy_damage_pct:9 | Stage Fright = law:first_cc:1; g:haste:3 | Break a Leg = law:if_hurt_heal:17; law:if_hurt_dmg:17
The Untied Boat | Drift = law:if_change_dmg:10; law:if_change_heal:10 | Rope = law:per_friends_taken:1; law:per_friends_dmg:1 | Swim for It = law:if_early_dmg:17 | Wave = law:party_heal:4
The Sleep of Reason | Dream = g:arcane_damage_pct:5; g:shadow_damage_pct:5 | Snore = law:thorns:22 | Turn Over = law:recall:7 | Monsters = law:per_pets_dmg:3; law:per_curses_dmg:1
The Lake That Kept Its Face | Look = law:if_whole_dmg:11; law:if_whole_heal:11 | Throw a Stone = g:aoe_damage:11 | Skate = g:haste:6 | Under the Ice = law:if_hurt_taken:13
The Queue at the End of Time | Wait = law:if_weary_dmg:20; law:if_weary_heal:20 | Push In = law:if_early_dmg:17; law:if_early_heal:17 | Chat = law:per_friends_dmg:2; law:per_friends_heal:2 | Next = law:recall:7
The Bird Who Remembered Fire | Nest = law:second_wind:30 | Wing = g:fire_damage_pct:9 | Egg = law:death_save:30 | Ash = law:reaping:6
The Hole in the Middle of the Song | Fall In = law:per_wounds_dmg:1; g:haste:2 | Sing Round It = law:party_dmg:3 | Fill It = law:every_fourth:38 | Listen = g:crit_damage_pct:10
The Quietest Volcano | Wait = law:if_rare_dmg:14 | Smoke = g:fire_damage_pct:5; g:dot_damage:6 | Now = law:if_brim_dmg:13 | Picnic = r:hp5:22
The Knight Who Lived in the Bath | Soap = g:dodge:4 | Towel = law:if_shielded_taken:7; law:opening_shield:4 | Sword = law:if_front_dmg:10 | Plug = law:per_empty_dmg:1; r:mp5:4
The Bread That Baked Itself | Rise = law:per_turns_heal:1; law:per_turns_dmg:1 | Crust = r:armor:280 | Slice = law:mend:9 | It Isn't Bread = g:pet_health:26
The First Light Anybody Lit | Hold It Up = law:party_dmg:3 | Hold It Close = g:max_health_pct:6 | Pass It On = law:selfish:24 | Look Past It = law:if_marked_dmg:12
The Ship in the Desert | Sail = g:haste:6 | Mast = law:if_back_dmg:10; law:if_back_heal:10 | Hold = law:if_brim_dmg:13; law:if_brim_heal:13 | Crew = law:per_fallen_foes_dmg:3; law:per_fallen_foes_heal:3
The Second-Best Swordsman | Practice = law:if_again_dmg:11 | Patience = law:if_late_dmg:14 | Luck = g:crit_chance:4 | Meet the Best = law:if_duel_dmg:12
The Mountain That Apologised | For the Snow = g:frost_damage_pct:9 | For the Rocks = g:aoe_damage:11 | For the View = law:if_back_taken:8 | For the Goats = g:pet_damage:15
The Candle Under the Sea | Breathe = law:if_shielded_dmg:13; law:if_shielded_heal:13 | Read = g:arcane_damage_pct:9 | Drip = g:hot_star:12 | Up = law:second_wind:30
The Sum of All the Other Doors | Left = law:per_schools_dmg:3 | Right = law:per_kinds_dmg:2; law:per_kinds_heal:2 | Behind You = g:dodge:4 | None of Them = law:if_plain_dmg:12; law:if_plain_heal:12
The Rat Who Knew the Way | Follow = law:if_debut_dmg:13; law:if_debut_heal:13 | Cheese = law:kill_heal:7 | Bite = g:nature_damage_pct:9 | Sixty Friends = law:per_foes_dmg:4
The Long Goodbye's Little Sister | Hello = law:if_early_dmg:17; law:if_early_heal:17 | Hug = g:healing_taken_pct:9 | Wave = law:party_heal:4 | Run After It = law:if_winded_dmg:12
The Statue's Shadow at Noon | Small = law:if_small_dmg:14 | Sharp = g:crit_damage_pct:10 | Stand in It = law:if_front_taken:8 | It Moved = g:haste:6
Whatever the Cat Saw | In the Corner = g:shadow_damage_pct:9 | On the Stairs = law:if_marked_dmg:12 | Behind You = law:thorns:22 | Nothing = law:if_clean_dmg:12; law:if_clean_heal:12
The Half-Built Heaven | Scaffold = r:armor:280 | Hammer = g:holy_damage_pct:5; g:physical_damage:3 | Tea Break = r:hp5:22 | No Roof Yet = g:nature_damage_pct:9
The Hourglass Beach | Dig = law:per_turns_dmg:1; law:per_turns_heal:1 | Castle = law:opening_shield:15 | Tide = law:mend:9 | Turn It Over = law:recall:7
The Bear Who Kept a Diary | Monday = law:if_form_dmg:9 | Honey = g:healing_taken_pct:9 | Winter = law:if_weary_taken:12 | Dear Diary = law:per_scars_dmg:1; law:per_scars_heal:1
The Edge of the Tablecloth | Pull = g:aoe_damage:11 | Hide = law:if_back_taken:8 | Crumbs = law:refund:9 | Magic = g:spell_damage:5
The Wrong Side of the Thunder | Before = law:if_early_dmg:17 | After = law:if_after_hit_heal:17; law:if_after_heal_dmg:17 | Inside = g:nature_damage_pct:9 | Under = law:if_hurt_taken:13
The Good Bad Idea | Try It = law:blood_price:18; g:crit_chance:1 | Try It Twice = law:if_again_dmg:11; law:if_again_heal:11 | Tell Nobody = law:if_lone_dmg:12 | Tell Everybody = law:party_dmg:3
The Ten Thousandth Step | Ache = law:per_wounds_dmg:1; r:hp5:6 | Rhythm = law:every_third:26 | Boots = r:armor:280 | One More = law:if_weary_dmg:20; law:if_weary_heal:20
The Violin in the Snowdrift | Tune It = law:party_heal:4 | String = @crit 30 1 > bonus 45 | Bow = law:if_narrow_dmg:9; law:if_narrow_heal:9 | Burn It = g:fire_damage_pct:9
A Very Small God | Pray = g:holy_damage_pct:5; g:healing_done_star:3 | Feed It = g:pet_health:26 | Pocket It = law:death_save:30 | Argue = law:per_crits_dmg:2
The Shipwright's Forest | Oak = r:stamina:14 | Yew = law:if_back_dmg:10 | Willow = law:if_mending_dmg:11; law:if_mending_heal:11 | Axe = law:if_great_dmg:10
The Other Funeral | Theirs = law:reaping:6 | Flowers = g:hot_star:12 | Speech = law:if_slow_dmg:14; law:if_slow_heal:14 | Rain = g:frost_damage_pct:5; g:shadow_damage_pct:5
The Cold Side of the Pillow | Turn It = law:if_change_dmg:10; law:if_change_heal:10 | Sleep = r:hp5:22 | Fight With It = law:if_debut_dmg:13 | Feathers = g:dodge:4
The Bridge That Goes Halfway | Jump = law:first_strike:55 | Build = law:per_turns_taken:1; law:per_turns_dmg:1 | Fish = law:refund:9 | Meet Somebody = law:per_friends_dmg:2; law:per_friends_heal:2
The Blind Beekeeper | Listen = law:first_cc:1; g:crit_chance:2 | Hands = law:if_low_friend_heal:12 | Hive = law:per_pets_dmg:3 | Sting = g:dot_damage:12
The Star With a Handle | Pull = law:if_boss_dmg:11 | Swing = g:physical_damage:5 | Pour = law:burn:17 | Hang It Up = g:max_mana_pct:9
The Soup at the End of the War | Stir = law:if_wide_heal:11; law:if_wide_dmg:7 | Salt = law:party_dmg:3 | Share = law:selfish:24 | Second Bowl = law:if_whole_heal:11; law:if_whole_dmg:11
The House Where It's Always Four O'Clock | Tea = g:healing_taken_pct:9 | Clock = law:recall:7 | Bell = law:every_fourth:38 | Leave = g:haste:6
The Song the Ice Was Singing | High = g:crit_damage_pct:10 | Low = g:frost_damage_pct:9 | Crack = law:overkill:85 | Chorus = law:per_curses_dmg:2; law:per_curses_heal:1
The Unlit Lighthouse | Light It = g:holy_damage_pct:9 | Leave It = g:shadow_damage_pct:9 | Climb It = law:if_back_dmg:10; law:if_back_heal:10 | Sell It = law:refund:9
"""
#: the newer rules, and the plain ones from another side: (name, family)
RULED = [("Not a Mark on Her", "if:clean"), ("The Fourteenth Round", "if:weary"), ("Table for One", "if:lone"), ("All Present and Correct", "if:whole"), ("The First Through the Door", "if:front"), ("The View From the Hill", "if:back"),
         ("Dressed for the Occasion", "if:blessed"), ("There's Always a First Time", "if:debut"), ("Everybody Gets Some", "if:wide"), ("Just the One, Please", "if:narrow"), ("A List of Complaints", "per:curses"), ("Somebody's Mother", "per:worries"),
         ("Notches on the Post", "per:fallen_foes"), ("Down to the Dregs", "per:empty"), ("What's Left of You", "per:wounds"),
         ("Clean Boots", "if:clean"), ("Still Here, Somehow", "if:weary"), ("Nobody's Coming", "if:lone"), ("Everyone's Had Their Supper", "if:whole"), ("Toe to Toe", "if:front"), ("From the Cheap Seats", "if:back"),
         ("Too Many Scarves", "if:blessed"), ("Beginner's Luck", "if:debut"), ("Bring Enough for the Class", "if:wide"), ("Threading the Needle", "if:narrow"), ("The Grudge Ledger", "per:curses"), ("The Waiting Room", "per:worries"),
         ("The Undertaker's Discount", "per:fallen_foes"), ("The Bottom of the Barrel", "per:empty"), ("More Hole Than Sock", "per:wounds")]


def rows(text):
    """[(name, [(option, payload)])]"""
    out = []
    for line in text.strip().splitlines():
        name, *ops = [x.strip() for x in line.split(" | ")]
        got = []
        for o in ops:
            n, _, pay = o.partition(" = ")
            while n in [x[0] for x in got]:                      # an echo's allowed to say the same thing twice
                n += ", Again"
            got.append((n, pay))
        out.append((name, got))
    return out

#: what's at the very end of each arm of the spiral, and there's nothing after it. Written at full size (they're Tier 5's)
TIPS = """
The Last Warrior of Everything | Every Blow You've Ever Landed = law:per_crits_dmg:7; law:per_turns_dmg:4 | Every Blow You've Ever Taken = law:per_scars_dmg:4; law:per_scars_taken:4 | One Clean Swing = law:first_strike:420; g:crit_damage_pct:40 | Still Standing = g:damage_taken_pct:-18; law:per_turns_taken:4
The Lamp That Outlives the House | Everybody's Light = law:party_heal:22; law:party_dmg:14 | Everybody's Roof = law:party_taken:16; law:opening_shield:60 | It Burns Both Ways = law:burn:110; law:mend:60 | It Doesn't Go Out = law:death_save:70; law:pulse:22
The Debt Collector's Own Debt | Compound Interest = law:per_dots_dmg:12; g:dot_damage:30 | Collateral = law:per_pets_dmg:18; g:pet_health:80 | Paid in Blood = law:blood_price:50; @crit 60 1 > leech 60 | Written Off = law:per_curses_dmg:9; law:per_fallen_foes_dmg:9
The Thing the Hunters Hunt | It's Behind Them = law:if_winded_dmg:55; law:reaping:18 | It's Beside Them = law:if_marked_dmg:55; g:crit_chance:14 | It's Above Them = law:if_back_dmg:48; law:if_back_taken:22 | It's You = law:if_lone_dmg:60; law:if_lone_taken:30
The Forest at the End of the Forest | Every Leaf = law:per_hots_heal:12; g:hot_star:30 | Every Root = r:armor:2200; law:thorns:130 | Every Wing = g:haste:26; g:dodge:10 | Every Tooth = law:if_form_dmg:42; law:if_form_heal:42; law:if_form_taken:18
The Answer, in Somebody's Handwriting | It's Simple = law:if_plain_dmg:52; law:if_plain_heal:52 | It Takes a While = law:if_slow_dmg:62; law:if_slow_heal:62 | It's Already Happened = law:recall:25; g:haste:14 | It's All of Them = law:per_schools_dmg:14; law:per_kinds_dmg:6; law:per_kinds_heal:6
"""
#: how many of OUTWARD fill the dark among the rings that are already there; the rest begin the arms
AMONG = 41

#: Kyle, 27 Dec 2026: "make some links in the arms within the galaxy too, but make them like snakes and ladders and only a few". From low on one arm to high on the
#: next one round, in one step. (what it is, its name, what the bottom gives, what the top gives)
CROSSINGS = [
 ("ladder", "The Ladder Somebody Left Out", "law:per_turns_dmg:1; law:per_turns_heal:1; g:haste:4", "law:per_turns_dmg:3; law:per_turns_heal:3; g:haste:10"),
 ("grass snake", "The Long Green Slide", "g:nature_damage_pct:8; g:dodge:2", "g:nature_damage_pct:24; g:dodge:6; g:haste:8"),
 ("railway", "The Last Train Home", "g:crit_chance:3; g:hit_rating:1", "g:crit_chance:8; g:crit_damage_pct:24"),
 ("coral snake", "The Snake in the Striped Pajamas", "g:max_health_pct:4; law:kill_heal:3", "g:max_health_pct:14; law:kill_heal:12; law:reaping:8"),
 ("rope ladder", "The Ladder in the Well", "g:all_stats_pct:2; r:mp5:5; r:hp5:8", "g:all_stats_pct:7; r:mp5:20; r:hp5:40"),
 ("sea serpent", "The Very Old Serpent", "g:damage_taken_pct:-2; law:opening_shield:6", "g:damage_taken_pct:-8; law:opening_shield:30; law:thorns:40"),
 ("bridge", "The Bridge With One Lamp Out", "g:block:2; g:armor_pct:4", "g:block:6; g:armor_pct:12; g:healing_received_pct:12"),
 ("kite", "The Kite That Kept Going", "g:spell_damage:3; g:physical_damage:3", "g:spell_damage:10; g:physical_damage:10; g:haste:6"),
]
