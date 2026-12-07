import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec): still framing, <= 2 slow pushes, <= 3 sfx, <= 4 silent notes, <= 2 stickers.
# IRL streams: the streamer fills the picture, so zoom=1.2 (trims the sides) instead of hold() framing (6 Dec note).

# ishowspeed_m08 (VOD 2913223522 "FIRST TO FIND ME WINS $250,000!" @ 2:34:10, IRL NYC vintage shop): a stylist puts a
# screw-through-the-head headband and a white fur coat on Speed for "the premiere"; he asks chat, chat says "hell nah",
# ends on "there's a [bleep] screw on my... it hurts". Faces: @25 (700,370) close-up, @47-59 centre.
FUR = (0.48, 0.40)
P['speed_fur'] = short('ishowspeed_m08', "Speed Let Chat Rate 1 Premiere Outfit 😭 #ishowspeed #shorts",
    '', [[4.3, 8.0], [16.1, 21.0], [24.9, 27.2], [41.0, 43.3], [54.9, 56.2], [71.2, 74.4], [78.3, 81.0], [82.1, 84.0], [86.7, 87.6]],
    notes=[note(4.4, 'PREMIERE FIT TEST 🎬', 'yellow', dur=1.6), note(25.0, 'NOW THE FUR COAT 🧥', 'yellow', dur=1.6),
           note(71.3, 'CHAT VOTES... 🗳️', 'red', dur=1.5)],
    stickers=[emo(80.3, '😭', BR)],
    fxs=[zoomto(79.0, *FUR, z=1.5, dur=1.8)],
    teaser=[78.3, 81.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(80.4, 'wah_wah_wah', 0.3), S(86.9, 'bruh', 0.35)],
    rep={82.6: ''},
    context="Speed tried a fur coat and asked chat *1 QUESTION*", zoom=1.2)

# ishowspeed_m05 (same VOD @ 1:51:50, Brooklyn): Speed walks into "Dog Park Daycare", tells the desk he's there to pick up
# his dog "Tony", the staff come out, then "what daycare is this... Washington Park? oh sorry, wrong one, sorry sir, I'm at
# the wrong dog park". Pauses are street/room noise (-28 dB), chat never mentions music. Faces: @40 (1160,300), @58 (1180,250).
DOG = (0.58, 0.30)
P['speed_dog'] = short('ishowspeed_m05', "Speed Tried to Pick Up 1 Dog Named Tony 😭 #ishowspeed #shorts",
    '', [[21.3, 25.2], [37.7, 38.6], [40.1, 41.0], [44.9, 46.5], [61.4, 62.3], [69.9, 80.4], [82.1, 84.7]],
    notes=[note(21.4, 'SPEED HAS NO DOG 🐶', 'yellow', dur=1.6), note(45.0, 'HIS DOG "TONY" 🐕', 'yellow', dur=1.4),
           note(71.0, 'THE STAFF CAME OUT 👀', 'red', dur=1.6)],
    stickers=[emo(83.0, '💀', BR)],
    fxs=[zoomto(75.4, *DOG, z=1.5, dur=1.8)],
    teaser=[75.2, 78.8], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(75.6, 'oh_no', 0.35), S(83.5, 'bruh', 0.35)],
    context="Speed has no dog but asked for *TONY* anyway", zoom=1.2)

# kaicenat_m01 (VOD 2950148853 "BEAUTIFUL SATURDAY" @ 0:23:00, Fortnite): nobody can hear Kai; he digs through the audio
# settings ("nobody in my chat helped me"), finds it, then asks Ebro "can you hear me?" five times with no answer.
# Kai's cam: small top-left, face (220, 500) of 1920x1080 -> hold framing on the cam cuts; menu cuts stay whole.
KAI = (0.115, 0.465)
P['kai_mic'] = short('kaicenat_m01', "Kai Cenat Asked Ebro 1 Question 5 Times 😭 #kaicenat #shorts",
    '', [[0.0, 1.6], [3.2, 4.5], [5.3, 6.3], [23.1, 26.2], [30.8, 32.5], [33.5, 40.4], [47.6, 48.5], [53.1, 54.0], [55.8, 56.8], [58.8, 59.8], [62.3, 63.4]],
    notes=[note(0.1, 'NOBODY CAN HEAR KAI 🎙️', 'yellow', dur=1.6), note(31.0, 'FOUND IT ✅', 'yellow', dur=1.4),
           note(47.7, 'NOW ASK EBRO 📞', 'red', dur=1.4)],
    stickers=[emo(62.6, '😭', BR)],
    fxs=[hold(0.5, *KAI, z=2.2), hold(3.5, *KAI, z=2.2), hold(5.6, *KAI, z=2.2), hold(35.0, *KAI, z=2.2),
         hold(48.0, *KAI, z=2.2), hold(53.5, *KAI, z=2.2), hold(56.2, *KAI, z=2.2), hold(59.2, *KAI, z=2.2),
         zoomto(62.4, *KAI, z=1.6, dur=1.0)],
    teaser=[53.1, 56.8], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(63.0, 'audience_laughing', 0.3)],
    context="Kai Cenat asked Ebro the same thing *5 TIMES*", zoom=1.0)
save(P)
