import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec): still framing, <= 2 slow pushes, <= 3 sfx, <= 4 silent notes, <= 2 stickers.
# IRL / full-cam streams today: the streamer fills the picture, so zoom=1.2 (trims the sides) instead of hold() framing.

# ishowspeed_m13 (VOD 2913223522 "FIRST TO FIND ME WINS $250,000!" @ 3:18:00, IRL NYC): Speed in a stairwell asks
# building people to call "Danny", calls Danny himself ("I'm outside your door, waiting 10 minutes"), then
# "I don't even know Danny, I'm tripping". Faces from frame.py: @56 (1180,600), @66 (1000,500), @70 (800,360).
DN = (0.53, 0.46)
P['speed_danny'] = short('ishowspeed_m13', "Speed Kept Calling 1 Guy Named Danny 😭 #ishowspeed #shorts",
    '', [[28.0, 29.8], [34.0, 36.2], [39.5, 43.9], [53.6, 59.4], [61.1, 65.4], [69.6, 77.4]],
    notes=[note(28.1, 'HE NEEDS DANNY 📞', 'yellow', dur=1.6), note(53.7, '10 MINUTES LATER... ⏰', 'yellow', dur=1.8),
           note(70.0, 'WAIT... 🤔', 'red', dur=1.4)],
    stickers=[emo(76.0, '😭', BR)],
    fxs=[zoomto(64.0, *DN, z=1.5, dur=1.4)],
    teaser=[73.3, 77.3], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(74.0, 'bruh', 0.35), S(76.6, 'audience_laughing', 0.3)],
    context="Speed waited outside Danny's door for *10 MINUTES*", zoom=1.2)

# kaicenat_m09 (VOD 2950148853 "BEAUTIFUL SATURDAY" @ 1:26:00, 5 Dec): Kai full cam (face ~ centre). He complains a
# live concert was only ~5 minutes, then "Dante" calls on speaker: "watch your mouth when you talk about me, I'm big dog"
# -> Kai: "why did he just press me like that?". 45.0-55.6 has a slur from the caller: the cut jumps 44.95 -> 55.6.
# Pauses are silent (-65 to -85 dB): no concert music in the used ranges.
KC = (0.5, 0.48)
P['kai_pressed'] = short('kaicenat_m09', "Kai Cenat Didn't Expect 1 Phone Call 😭 #kaicenat #shorts",
    '', [[0.6, 4.4], [14.1, 17.8], [29.2, 31.7], [32.6, 36.2], [37.4, 39.2], [40.0, 44.95], [55.6, 58.0], [70.9, 72.5]],
    notes=[note(0.7, 'THE SHOW WAS 5 MINUTES ⏱️', 'yellow', dur=1.8), note(37.5, 'INCOMING CALL 📞', 'red', dur=1.6)],
    stickers=[emo(57.0, '😭', BR)],
    fxs=[zoomto(55.7, *KC, z=1.5, dur=2.0)],
    teaser=[55.6, 58.0], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(44.6, 'oh_no', 0.35), S(71.5, 'audience_laughing', 0.3)],
    context="Kai said 5 minutes was too short, then *THE CALL*", zoom=1.2)

# ishowspeed_m00 (VOD 2913223522 @ 1:16:10, IRL NYC): Speed hides by an elevator; people come up, he asks which one is
# the winner; a guy who "found" him turns out to work in the building ("they work here?"). 53.3 swear is outside the cuts.
# Woman in the elevator (30-31.5) is normally dressed. Faces: @59 (1100,450), @63-67 (1000,420).
WN = (0.54, 0.40)
P['speed_winner'] = short('ishowspeed_m00', "Speed's $250K Challenge Got CONFUSING 😭 #ishowspeed #shorts",
    '', [[29.6, 36.2], [37.9, 40.3], [41.5, 44.6], [50.4, 51.3], [57.8, 60.0], [61.1, 69.5], [80.8, 82.4]],
    notes=[note(29.8, 'FIRST TO FIND HIM WINS $250K 💰', 'yellow', dur=2.0), note(50.5, 'WHO WON?? 🤔', 'yellow', dur=1.4),
           note(63.2, 'HE WORKS HERE 😭', 'red', dur=1.8)],
    stickers=[emo(81.0, '💀', BR)],
    fxs=[zoomto(64.6, *WN, z=1.5, dur=1.6)],
    teaser=[61.1, 65.4], music=('mystery/investigations.mp3', 0.06, 0),
    sfx=[S(64.7, 'what', 0.35), S(81.6, 'bruh', 0.35)],
    context="Speed's $250K hide and seek had *2 WINNERS?*", zoom=1.2)
save(P)
