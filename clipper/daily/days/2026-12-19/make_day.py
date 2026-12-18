import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 19 Dec (run fired 18 Dec 19:00 UTC). Trending: AMP 7 DAYS OF CHRISTMAS day 1 (live since 18:30 UTC on Kai, Fanum, Agent00).
# kaicenat_m03 (VOD 2962301983 @0:30:10, Kai 'BUILDING A TREEHOUSE WITH AMP AGAIN DAY 1/7'): Kai offers Davis 50 gifted
# subs to jump in the pool ('100 and I'll do it' - '50'), Davis sprints and jumps in, climbs out, runs back soaked;
# Kai: 'scammer gets scammed... should I scam him?' (ends the Short; loops into the offer).
P['kai_pool'] = short('kaicenat_m03', "Kai Cenat Offered Davis 50 Subs to Jump in the Pool 🥶 #kaicenat #amp #shorts",
    '', [[34.9, 39.3], [39.9, 41.2], [42.5, 44.7], [46.8, 53.5], [57.5, 60.8], [83.3, 86.1]],
    notes=[note(36.0, '50 GIFTED SUBS 🎁', 'yellow', dur=1.4), note(51.8, 'IN DECEMBER 🥶', 'red', dur=1.4),
           note(85.0, 'SCAM HIM? 🤔', 'yellow', dur=1.0)],
    stickers=[emo(59.8, '🥶', BR)],
    fxs=[zoomto(58.6, 0.5, 0.45, z=1.4, dur=2.2)],
    teaser=[49.0, 51.6], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(58.8, 'funny_laugh_2', 0.3)],
    rep={35.8: 'subs.', 42.9: '50!'},
    context="Kai Cenat: 50 subs for a *FREEZING POOL*", zoom=1.2)
# kaicenat_m12 (same VOD @1:14:05, outside a strip mall): Davis just lost the 'group leader' job (Fanum), quits 'because
# it was good for the plot'; Kai asks a passer-by to say one positive thing about Davis -> '...said who's Davis?',
# Davis runs off across the parking lot, the crew folds laughing. Slurs at 5.6 / 8.8 / 53.2 are bleeped + dropped.
P['davis_leader'] = short('kaicenat_m12', "Davis Quit as AMP's Group Leader Before They Even Started 😂 #kaicenat #amp #shorts",
    '', [[3.3, 7.9], [8.3, 9.9], [12.3, 13.0], [42.6, 44.4], [47.2, 49.2], [52.9, 57.2]],
    notes=[note(6.4, 'FOR THE PLOT 🎬', 'yellow', dur=1.3), note(43.0, 'SAY SOMETHING NICE 🙏', 'yellow', dur=1.2),
           note(47.6, 'HE RAN 🏃', 'red', dur=1.2)],
    stickers=[emo(55.6, '😂', BR)],
    fxs=[zoomto(54.6, 0.55, 0.45, z=1.3, dur=2.2)],
    teaser=[53.0, 55.6], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(53.9, 'audience_laughing', 0.3)],
    rep={5.6: '', 8.8: '', 53.2: ''},
    context="Davis quit as AMP's *GROUP LEADER*", zoom=1.2)
# f2_2350 (Fanum's VOD 2962303528 @0:39:10, patio table): Duke Dennis is late, the crew plans how to 'hold him
# accountable', takes turns: '...you're next, what are you gonna say?' -> 'Happy Veterans Day' -> 'Duke was in the military, right?'
P['amp_duke'] = short('f2_2350', "Duke Dennis Was Late to AMP's 7 Days of Christmas 💀 #amp #dukedennis #fanum #shorts",
    '', [[4.3, 9.1], [9.4, 11.0], [15.8, 17.7], [18.8, 24.4], [40.8, 43.8], [44.6, 46.9], [57.4, 59.4]],
    notes=[note(10.0, 'DUKE IS LATE ⏰', 'yellow', dur=1.2), note(41.6, 'YOUR TURN 🎤', 'yellow', dur=1.2),
           note(58.0, 'IN THE MILITARY?', 'red', dur=1.2)],
    stickers=[emo(46.0, '💀', BR)],
    fxs=[], teaser=[44.6, 46.9], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(45.6, 'ba_dum_tss', 0.3)],
    rep={23.2: '', 23.3: '', 41.5: 'Fanum,', 58.5: 'Duke'},
    context="AMP's plan to *CONFRONT* Duke Dennis", zoom=1.2)
# FACEBOOK ONLY 1: agent00_m08 (Agent00's VOD 2962299820 @0:45:40, same table, ~6 min later): the crew acts out Duke's
# excuses ('work, you know', 'they pushed my flight back nine times') -> 'Duke, why were you late?' -> 'he's not Kevin Hart'.
P['fb_duke_excuse'] = short('agent00_m08', "'They Pushed My Flight Back 9 Times' AMP as Duke Dennis 😳 #amp #dukedennis",
    '', [[21.7, 23.6], [24.2, 25.1], [28.4, 32.1], [42.4, 45.0], [48.5, 50.2], [55.2, 62.8], [62.9, 63.5], [66.6, 71.5]],
    notes=[note(22.0, "DUKE'S EXCUSE? ✈️", 'yellow', dur=1.2), note(57.5, '9 TIMES ✈️', 'yellow', dur=1.2),
           note(70.8, 'NOT KEVIN HART 😂', 'red', dur=1.0)],
    stickers=[emo(61.5, '😳', BR)],
    fxs=[], teaser=[66.6, 69.9], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(63.0, 'funny_laugh_2', 0.3)],
    rep={22.5: 'late,', 49.8: 'late,', 69.1: '', 70.5: ''},
    context="AMP acted out *DUKE DENNIS'* excuse", zoom=1.2)
# FACEBOOK ONLY 2: k2_4905 (Kai's VOD 2962301983 @1:21:45, Home Depot lumber aisle): Kai vents to a kid fan ('I'm the bad
# guy, right?', 'Fanum doing his own thing, Agent..., Chris...') until Fanum walks up: 'everything he's saying is a complete lie'.
P['fb_kai_vent'] = short('k2_4905', "Kai Cenat Vented to a Random Kid About AMP 👀 #kaicenat #amp",
    '', [[9.8, 13.9], [17.1, 20.9], [33.7, 38.0], [44.9, 46.2], [58.2, 62.5], [73.1, 76.4], [84.2, 87.6]],
    notes=[note(34.2, 'THE BAD GUY? 🤔', 'yellow', dur=1.2), note(73.4, 'FANUM 👀', 'red', dur=1.2)],
    stickers=[emo(86.8, '👀', BR)],
    fxs=[zoomto(74.0, 0.55, 0.45, z=1.3, dur=2.2)], teaser=[73.1, 75.3], music=('funny/scheming_weasel_faster_version.mp3', 0.06, 0),
    sfx=[S(75.4, 'bruh', 0.3)],
    rep={58.3: ''},
    context="Kai Cenat vented to a *KID FAN*", zoom=1.2)
save(P)
