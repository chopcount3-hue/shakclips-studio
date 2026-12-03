import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.7: {'src_t': t, 'name': n, 'gain': g}
P = {}
# fn_m14 (VOD 2928036561 "REVIEWING MY NEW FORTNITE ICON SKIN" @ 2:27:00): Speed cam bottom-left; frame.py @30
SP = (0.146, 0.92)
P['speed_epic'] = short('fn_m14', "Speed CALLED Epic Games With 1 Request 😭 #ishowspeed #fortnite #shorts",
    'STEPHANIE?', [[21.1, 23.1], [28.0, 30.0], [38.5, 40.2], [44.1, 45.6], [53.3, 55.7], [58.5, 64.0], [71.4, 73.0]],
    notes=[note(21.2, 'FIRST WIN IN HIS OWN SKIN 🏆', 'yellow', 'poink', 0.4, dur=1.8), note(28.1, '"STEPHANIE FROM EPIC GAMES" 📞', 'red', 'what', 0.45, dur=1.8),
           note(38.6, 'THE PITCH 🗣️', 'yellow', 'bloop', 0.4, dur=1.5), note(44.2, 'A SKIN FOR HIS FRIEND?? 👀', 'yellow', 'poink', 0.4, dur=1.3),
           note(53.4, 'WAIT... 🤨', 'red', 'nani', 0.4, dur=2.0), note(59.4, '"THERE\'S NO STEPHANIE" 💀', 'red', 'poink', 0.45, dur=2.2),
           note(71.5, 'CAUGHT 😭', 'yellow', 'bloop', 0.4, dur=1.4)],
    stickers=[emo(22.0, '🏆', BR), emo(29.0, '📞', BL), emo(45.0, '👀', BR), emo(54.5, '🤨', BL), emo(62.5, '💀', BR), emo(72.2, '😭', BL)],
    fxs=[zoomto(61.3, *SP, z=2.6, dur=2.3), zoomto(21.1, *SP, z=2.4, dur=2.0), zoomto(28.0, *SP, z=2.8, dur=2.0), fx(28.4, 'punch'),
         zoomto(44.1, *SP, z=2.6, dur=1.5), zoomto(62.0, *SP, z=2.8, dur=2.0), zoomto(71.4, *SP, z=3.0, dur=1.6), fx(71.8, 'shake')],
    teaser=[61.3, 64.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(29.0, 'dun_dun_dunnn', 0.25), S(55.2, 'what', 0.3), S(63.6, 'ba_dum_tss', 0.35), S(72.6, 'audience_laughing', 0.3)],
    rep={53.3: 'Why', 53.8: 'would', 53.9: 'you', 54.0: 'say', 54.2: '', 32.2: 'Stable', 32.4: 'Ron'},
    context="Speed got 1 win and *CALLED EPIC GAMES* for his friend")

# spd_m08 (VOD 2934870795 "NOT ENDING TILL I FINISH" @ 1:08:55): Speed is in the bathroom, his friend on cam top-left; frame.py @60
FR = (0.111, 0.556)
P['speed_friend'] = short('spd_m08', "Speed's Friend TOUCHED His 48-Hour Save 😭 #ishowspeed #shorts",
    'HANDS UP', [[0.0, 1.6], [19.0, 20.3], [31.8, 33.6], [37.7, 38.8], [39.8, 41.5], [45.8, 48.0], [58.2, 62.2]],
    notes=[note(0.05, 'SPEED IS IN THE BATHROOM 🚽', 'yellow', 'poink', 0.4, dur=1.5), note(19.05, 'HIS FRIEND PRESSED PLAY 😳', 'red', 'oh_no', 0.45, dur=1.2),
           note(31.9, 'CHAT: "STOP!!" 🚨', 'red', 'what', 0.45, dur=1.6), note(37.8, 'PAUSED ⏸️', 'yellow', 'bloop', 0.4, dur=1.0),
           note(39.9, 'SLOWLY... 🎧', 'yellow', 'poink', 0.4, dur=1.5), note(45.9, 'HEADPHONES DOWN 😭', 'yellow', 'bloop', 0.4, dur=2.0),
           note(58.3, '"DON\'T SHOOT, CHAT" 🙌', 'red', 'poink', 0.45, dur=3.0)],
    stickers=[emo(0.6, '🚽', BR), emo(19.5, '😳', BL), emo(32.5, '🚨', BR), emo(40.5, '🎧', BL), emo(47.0, '😭', BR), emo(60.8, '🙌', BL)],
    fxs=[zoomto(59.0, *FR, z=2.8, dur=3.0), zoomto(0.0, *FR, z=2.4, dur=1.6), fx(19.2, 'punch'), zoomto(31.8, *FR, z=2.8, dur=1.8),
         zoomto(39.8, *FR, z=2.6, dur=1.7), zoomto(45.8, *FR, z=3.0, dur=2.2), zoomto(58.2, *FR, z=3.0, dur=4.0), fx(60.4, 'shake')],
    teaser=[59.0, 62.2], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(20.0, 'dun_dun_dunnn', 0.25), S(33.3, 'wrong', 0.3), S(47.6, 'bruh', 0.35), S(61.8, 'audience_laughing', 0.3)],
    context="Speed left the room and his friend *TOUCHED HIS SAVE*")
save(P)
