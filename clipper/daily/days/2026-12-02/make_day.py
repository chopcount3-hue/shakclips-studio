import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.7: {'src_t': t, 'name': n, 'gain': g}
P = {}
# ishowspeed_m03 (VOD 2934870795 "NOT ENDING TILL I FINISH" @ 0:20:40): cam top-left; frame.py @70
SP = (0.052, 0.44)
P['speed_froze'] = short('ishowspeed_m03', "Speed Stayed Up 48 Hours and It All Got FROZEN 😭 #ishowspeed #shorts",
    'FROZEN', [[19.3, 23.1], [24.4, 25.8], [62.6, 66.9], [68.8, 74.3]],
    notes=[note(19.4, 'THE LAST MISSION?? 👀', 'yellow', 'poink', 0.4, dur=1.8), note(21.6, 'HOUR 47 OF THE STREAM ⏱️', 'yellow', 'bloop', 0.35, dur=1.4),
           note(24.45, '"THEY FROZE ALL OUR ACCOUNTS" 🥶', 'red', 'what', 0.45, dur=1.3), note(62.7, 'ALL THE MONEY: GONE 💸', 'red', 'bloop', 0.4, dur=2.0),
           note(65.0, '"IT\'S BEEN FOR NOTHING"', 'yellow', 'poink', 0.4, dur=1.8), note(69.0, 'SPEED REALIZES... 😳', 'yellow', 'bloop', 0.4, dur=2.2),
           note(72.1, '48 HOURS AWAKE 😵', 'red', 'oh_no', 0.4, dur=2.1)],
    stickers=[emo(20.4, '👀', BR), emo(25.0, '🥶', BL), emo(64.0, '💸', BR), emo(70.2, '😳', BL), emo(73.4, '😭', BR)],
    fxs=[zoomto(71.4, *SP, z=2.8, dur=2.8), zoomto(19.3, *SP, z=2.4, dur=2.2), fx(24.9, 'punch'), zoomto(25.0, *SP, z=2.8, dur=0.8),
         zoomto(64.6, *SP, z=2.6, dur=2.2), zoomto(68.8, *SP, z=3.0, dur=2.4), fx(73.6, 'shake')],
    teaser=[71.4, 74.2], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(25.4, 'oh_no', 0.3), S(66.4, 'bruh', 0.35), S(74.0, 'wah_wah_wah', 0.3)],
    rep={22.4: 'Oh,', 22.8: ''},
    context="Speed's 48-hour grind got *FROZEN* at the last mission")

# ishowspeed_m08 (same VOD @ 0:57:15): cam top-left; frame.py @60
SP2 = (0.050, 0.46)
P['speed_notend'] = short('ishowspeed_m08', "Speed Was SURE He Beat the Game After 48 Hours 😭 #ishowspeed #shorts",
    'THE END?', [[39.3, 41.6], [42.8, 43.8], [46.9, 50.1], [51.8, 56.3], [71.7, 72.7], [83.4, 84.9]],
    notes=[note(39.4, 'DAY 3, HOUR 48 ⏱️', 'yellow', 'poink', 0.4, dur=2.1), note(42.85, '"SO IT\'S NOT THE ENDING?" 🤨', 'red', 'what', 0.45, dur=0.9),
           note(48.5, 'SPEED HAS TO SIT DOWN 😵', 'yellow', 'bloop', 0.4, dur=1.5), note(52.0, '"THEY HAD ME THINKING..."', 'yellow', 'poink', 0.4, dur=1.8),
           note(55.2, 'HEART RATE 📈', 'red', 'bloop', 0.4, dur=1.0), note(71.75, '"CHAT, AM I STUPID?" 💀', 'red', 'poink', 0.4, dur=0.9),
           note(83.5, 'WHO ELSE THOUGHT IT? 👇', 'yellow', 'bloop', 0.4, dur=1.3)],
    stickers=[emo(40.5, '⏱️', BR), emo(43.2, '🤨', BL), emo(49.3, '😵', BR), emo(54.0, '😭', BL), emo(72.1, '💀', BR), emo(84.2, '👇', BL)],
    fxs=[zoomto(61.2, *SP2, z=2.8, dur=2.3), zoomto(42.8, *SP2, z=2.6, dur=1.0), zoomto(46.9, *SP2, z=2.4, dur=3.2), fx(52.0, 'punch'),
         zoomto(53.0, *SP2, z=2.8, dur=3.3), zoomto(71.7, *SP2, z=3.0, dur=1.0), fx(72.2, 'shake'), zoomto(83.4, *SP2, z=2.6, dur=1.5)],
    teaser=[61.2, 63.5], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(43.6, 'nani', 0.3), S(50.0, 'dun_dun_dunnn', 0.25), S(72.6, 'ba_dum_tss', 0.35)],
    context="Speed was sure this was *THE ENDING* after 48 hours")
save(P)
