import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). IRL night-vision stream: zoom=1.2, no hold framing (camera moves).
# Source: VOD 2911712860 IShowSpeed "SPENDING THE NIGHT IN THE WORLD'S SCARIEST HAUNTED HOUSE" (26 Oct, never used).

# hh_m12 (@2:14:15): Speed explores alone, hears something by the EXIT door, bolts through the house into the kitchen
# where his crew sits, and keeps begging "somebody close that door" ("chat, I'm tripping"). Slur at 14.2 cut out (range
# starts 42.0); "what the fuck" @47.4 bleeped + caption blanked.
P['speed_door'] = short('hh_m12', "Speed Begged 1 Thing in the Haunted House 😭 #ishowspeed #shorts",
    '', [[42.0, 48.2], [50.0, 59.0], [61.0, 64.1], [68.8, 72.8], [83.2, 87.2]],
    notes=[note(42.1, 'SPEED ALONE IN THE DARK 🏚️', 'yellow', dur=1.6), note(50.2, 'HE RAN 🏃', 'red', dur=1.3),
           note(83.3, 'CHAT... 👀', 'yellow', dur=1.3)],
    stickers=[emo(85.9, '😭', BR)],
    fxs=[],
    teaser=[56.6, 59.0], music=('mystery/investigations.mp3', 0.06, 0),
    sfx=[S(47.4, 'dun_dun_dunnn', 0.3), S(86.6, 'bruh', 0.35)],
    rep={47.5: '', 47.6: ''},
    context="Speed heard something in the *HAUNTED HOUSE*", zoom=1.2)

# hh_m10 (@1:58:30): a medium wears noise headphones and says what the "ghost" tells her; Speed interrogates it:
# "Did you die in your sleep?" x4, "how many times did you sleep a month?", answer "it's really hard... life hard".
P['speed_ghost'] = short('hh_m10', "Speed Asked a Ghost 1 Question 4 Times 😭 #ishowspeed #shorts",
    '', [[2.7, 6.7], [7.7, 9.0], [11.6, 13.6], [15.1, 16.4], [18.0, 19.4], [22.0, 23.1], [25.6, 26.8], [49.8, 54.2], [56.6, 59.0], [60.3, 61.2], [62.7, 69.1], [70.7, 71.6]],
    notes=[note(2.8, 'SPEED vs THE GHOST 👻', 'yellow', dur=1.6), note(15.2, 'QUESTION #1 🎙️', 'yellow', dur=1.2),
           note(56.7, 'THE GHOST ANSWERED 😳', 'red', dur=1.5)],
    stickers=[emo(68.0, '💀', BR)],
    fxs=[],
    teaser=[62.7, 66.2], music=('mystery/spy_glass.mp3', 0.06, 0),
    sfx=[S(57.0, 'dun_dun_dunnn', 0.3), S(69.0, 'audience_laughing', 0.3)],
    context="Speed asked the ghost the same thing *4 TIMES*", zoom=1.2)

# hh_m15 (@2:21:50): Jeffy (the SML puppet, held by a friend) joins Speed at the haunted bed with a ghost bell box; Jeffy
# asks the ghost "what is the best color apple?" ("Jeffy don't"), answer "green apple" (Speed's catchphrase); then the
# stream really cuts to CONNECTION LOST (silent bars). Camera on a tripod: Speed's face (760, 470) of 1920x1080.
FACE = (0.40, 0.44)
P['speed_jeffy'] = short('hh_m15', "Speed Let Jeffy Ask the Ghost 1 Question 😭 #ishowspeed #shorts",
    '', [[3.9, 7.2], [18.2, 19.7], [25.9, 29.0], [32.2, 49.2]],
    notes=[note(4.0, 'JEFFY SHOWED UP 🧸', 'yellow', dur=1.5), note(32.3, 'ASKING THE GHOST 🔔', 'yellow', dur=1.4),
           note(46.6, 'CONNECTION LOST 👻', 'red', dur=2.2)],
    stickers=[emo(45.3, '🍏', BR)],
    fxs=[zoomto(41.2, *FACE, z=1.5, dur=1.6)],
    teaser=[41.1, 46.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(45.2, 'ba_dum_tss', 0.35), S(46.8, 'oh_no', 0.3)],
    context="Speed and Jeffy asked a ghost *1 QUESTION*", zoom=1.2)
save(P)
