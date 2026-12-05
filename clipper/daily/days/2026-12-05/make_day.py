import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec): still hold() framing per cut, <= 2 slow pushes, <= 3 sfx, <= 4 silent notes, <= 2 stickers.

# ishowspeed_m05 (VOD 2921253522 "ONE PIECE IS IN FORTNITE! + Speed Vs. Dele Alli" @ 1:01:40): post-match screen,
# Speed cam bottom-left; frame.py @30 -> face (440, 810) of 1920x1080. A random teammate asks to be friends, Speed says
# he only adds people he wins with, then the teammate tells him God loves him -> Speed: "thank you bro, appreciate that".
SK = (0.229, 0.75)
P['speed_kid'] = short('ishowspeed_m05', "Speed's Teammate Had 1 Thing to Tell Him 😭 #ishowspeed #shorts",
    '', [[9.7, 11.4], [16.7, 19.0], [20.1, 24.0], [26.1, 28.9], [30.1, 35.0], [36.8, 42.9], [43.6, 47.0]],
    notes=[note(9.8, 'HE WANTED TO BE FRIENDS 🤝', 'yellow', dur=1.6), note(20.2, 'SPEED: NO 😬', 'red', dur=1.8),
           note(30.2, 'THEN HE SAID THIS... 🥹', 'yellow', dur=2.0)],
    stickers=[emo(45.6, '🥹', BR)],
    fxs=[hold(10.0, *SK, z=2.0), hold(17.0, *SK, z=2.0), hold(21.0, *SK, z=2.0), hold(27.0, *SK, z=2.0),
         hold(31.0, *SK, z=2.0), hold(38.0, *SK, z=2.0), zoomto(43.8, *SK, z=1.7, dur=2.6)],
    teaser=[45.3, 47.0], music=('chill/slow_jam.mp3', 0.06, 0),
    sfx=[S(21.7, 'bruh', 0.3)],
    context="Speed said no to a random kid, then the kid said *THIS*")

# kaix_m07 (VOD 2936683310 "EXPLORING GTA 6" @ 4:00:25): Kai cam top-left, frame.py @78 -> face (147, 507).
# 0-15 = NPC lines with burned-in swear subtitles (cut). Cyclist lectures Kai at the pump, Kai knocks him off his bike,
# then Kai to chat: "it's not that serious bro". Every used range's subtitles checked: clean.
KX = (0.077, 0.45)
P['kai_cyclist'] = short('kaix_m07', "Kai Cenat Had 1 Cyclist Yelling at Him 🚲 #kaicenat #shorts",
    '', [[16.0, 22.0], [27.6, 31.8], [37.9, 43.2], [47.4, 49.2], [57.5, 63.0], [76.2, 82.1]],
    notes=[note(16.1, 'HE WANTED MORE SPACE 🚲', 'yellow', dur=1.8), note(38.0, 'HE HAS A LAWYER?? ⚖️', 'yellow', dur=2.0),
           note(57.6, 'KAI WENT BACK FOR HIM 😭', 'red', dur=2.0)],
    stickers=[emo(61.5, '💀', BR), emo(80.5, '😭', BL)],
    fxs=[hold(78.0, *KX, z=2.4), zoomto(79.6, *KX, z=1.8, dur=2.4)],
    teaser=[59.6, 62.6], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(61.0, 'bruh', 0.35), S(81.5, 'audience_laughing', 0.3)],
    context="Kai Cenat vs 1 cyclist who wanted *MORE SPACE*")

# ishowspeed_m12 (VOD 2921253522 @ 1:56:55): Speed cam bottom-left, frame.py @60 -> face (373, 800).
# 0-27 = music under the balloon (chat: "mute this music"): not used. 50.6-52.6 = a slur (repeated) on the audio,
# 53.7 "goddamn": the cut jumps 49.9 -> 54.9, 2 s clear of it. 48-50 = he opens the party menu and leaves mid-drop.
SQ = (0.194, 0.73)
P['speed_squad'] = short('ishowspeed_m12', "Speed's Teammates Only Wanted 1 Thing 😭 #ishowspeed #shorts",
    '', [[27.2, 30.0], [30.7, 35.7], [43.2, 45.0], [48.0, 49.9], [54.9, 68.0]],
    notes=[note(27.3, 'HIS LAST GAME 🎮', 'yellow', dur=1.8), note(48.1, 'HE LEFT MID-AIR 🪂', 'red', dur=1.8),
           note(60.4, 'THEY ONLY WANTED TOKENS 🪙', 'yellow', dur=2.2)],
    stickers=[emo(66.6, '😭', BR)],
    fxs=[hold(28.0, *SQ, z=2.0), hold(32.0, *SQ, z=2.0), hold(56.0, *SQ, z=2.2), zoomto(60.3, *SQ, z=1.7, dur=2.6)],
    teaser=[60.3, 63.5], music=('trap_hiphop/griphop.mp3', 0.06, 0),
    sfx=[S(49.0, 'oh_no', 0.35), S(67.0, 'bruh', 0.35)],
    context="Speed LEFT his own squad in the middle of the drop")
save(P)
