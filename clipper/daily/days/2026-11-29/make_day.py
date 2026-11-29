import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.7: {'src_t': t, 'name': n, 'gain': g}
P = {}
# ishowspeed_m10 (VOD 2934967396 @ 3:21:25): frame.py @10 and @60 -> Speed left, friend (Jamal) right in the top-left cam
SP = (0.066, 0.565); JM = (0.150, 0.530)
P['speed_ending'] = short('ishowspeed_m10', "Speed Got the BAD ENDING After 52 Hours Awake 😭 #ishowspeed #shorts",
    'BAD ENDING', [[18.5, 23.2], [29.9, 33.2], [54.3, 57.8], [58.7, 61.4], [65.6, 67.9]],
    notes=[note(18.6, 'HIS FRIEND: "YOU GOT THE BAD ENDING"', 'yellow', 'poink', 0.4, dur=2.0), note(21.7, 'SPEED: "WHY?!" 😳', 'red', 'what', 0.45, dur=1.4),
           note(30.0, 'GOOD ENDING = SAVE $2,000,000 💰', 'yellow', 'cash_register', 0.4, dur=2.6), note(54.4, '...AND A LOW CRIMINAL RECORD 🚔', 'yellow', 'bloop', 0.4, dur=2.4),
           note(58.8, 'SPEED: "IT WAS LOW!"', 'red', 'oh_no', 0.45, dur=1.3), note(60.6, 'IT WAS NOT 💀', 'red', 'ba_dum_tss', 0.45, dur=0.8),
           note(65.7, '"FOR GTA, BRO" 😭', 'yellow', 'poink', 0.4, dur=2.0)],
    stickers=[emo(22.2, '😳', BR), emo(31.6, '💰', BL), emo(56.2, '🚔', BR), emo(60.9, '💀', BL), emo(66.6, '😭', BR)],
    fxs=[zoomto(18.6, *JM, z=2.8, dur=2.2), zoomto(21.6, *SP, z=3.0, dur=1.6), zoomto(30.0, *JM, z=2.6, dur=2.2), fx(32.6, 'punch'),
         zoomto(54.4, *JM, z=2.6, dur=2.0), zoomto(58.8, *SP, z=3.0, dur=1.6), fx(61.0, 'shake'), zoomto(65.6, *SP, z=2.8, dur=2.2)],
    teaser=[58.6, 61.4], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(22.6, 'nani', 0.35), S(67.0, 'audience_laughing', 0.3)],
    context="Speed found out why he got the *BAD ENDING* after 52 hours")

# ishowspeed_m04 (VOD 2934967396 @ 1:18:25): friend plays alone (frame @30), Speed back at ~41 s (frame @50)
JA = (0.090, 0.556); SP2 = (0.073, 0.519); JM2 = (0.177, 0.506)
P['speed_car'] = short('ishowspeed_m04', "Speed Came Back From the Bathroom to a WRECKED Car 😭 #ishowspeed #shorts",
    'WRECKED', [[2.2, 4.4], [27.8, 31.0], [33.3, 35.3], [41.0, 42.0], [45.7, 50.2], [74.2, 77.6]],
    notes=[note(2.3, "SPEED'S SUPERCAR 💥", 'red', 'bamboo_hit', 0.45, dur=1.8), note(27.9, 'SPEED WAS IN THE BATHROOM 🚽', 'yellow', 'poink', 0.4, dur=1.6),
           note(29.6, 'HIS FRIEND: "IT\'S INSURED!"', 'yellow', 'bloop', 0.4, dur=1.3), note(33.4, '"IT\'S OKAY, IT\'S OKAY" 😅', 'yellow', 'poink', 0.4, dur=1.8),
           note(41.05, 'SPEED IS BACK 👀', 'red', 'dun_dun_dunnn', 0.4, dur=0.9), note(45.8, '"I KNOW THIS DUDE, BRO"', 'red', 'what', 0.4, dur=1.2),
           note(47.2, 'EVERY. SINGLE. TIME. 😭', 'red', 'ba_dum_tss', 0.4, dur=2.6), note(74.3, '"IT FIXES ITSELF... RIGHT?"', 'yellow', 'bloop', 0.4, dur=2.0)],
    stickers=[emo(3.2, '💥', BR), emo(30.2, '🛡️', BL), emo(34.4, '😅', BR), emo(49.0, '😭', BL), emo(76.4, '🤨', BR)],
    fxs=[fx(2.3, 'punch'), zoomto(3.3, 0.55, 0.65, z=1.6, dur=1.1), zoomto(27.9, *JA, z=2.8, dur=2.8), zoomto(33.4, *JA, z=2.6, dur=1.8), zoomto(41.0, *SP2, z=3.0, dur=1.0),
         zoomto(45.7, *SP2, z=3.0, dur=4.6), fx(48.4, 'shake'), zoomto(74.2, *SP2, z=2.8, dur=3.4)],
    teaser=[47.0, 50.2], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(42.0, 'oh_no', 0.35), S(50.0, 'audience_laughing', 0.3)],
    extra_bleep=[[48.22, 48.78]], rep={2.0: '', 2.1: '', 2.3: '', 3.0: '', 3.1: '', 3.2: '', 3.5: '', 4.0: '', 4.2: '', 48.3: '', 28.3: 'insured.', 29.3: 'insured', 30.3: 'insured'},
    context="Speed came back from the bathroom to a *WRECKED CAR*")
save(P)
