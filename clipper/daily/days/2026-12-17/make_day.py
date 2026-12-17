import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 17 Dec: no new Kai/Speed VOD since the birthday stream (16 Dec); Kai's announcement is
# 17 Dec 12 pm ET (after this run). Avengers: Doomsday opens 18 Dec -> Kai's birthday-stream hat/Russos bit (Doomsday
# directors). Speed = never-used windows of the iPhone Duo IRL VOD 2908755591 (23 Oct). Chat panels boxblurred in SOURCE.

# kb_1670 (VOD 2959980078 @0:27:50): Kai shows the hat the whole Avengers cast signed ('one of one, I'm going to frame
# it'), ran into the Russos ('how do y'all do what y'all do?' / 'how do YOU do what you do?'), forgot to get them to
# sign the hat. Copies: 'same hat' 8.5k, 'whole cast signed' 1.8k, Russos glaze-off 2.4k.
P['kai_hat'] = short('kb_1670', "Kai Cenat Got 1 Hat Signed by the Avengers Cast 😭 #kaicenat #avengers #shorts",
    '', [[6.2, 12.0], [21.7, 26.0], [27.2, 29.9], [32.2, 34.0], [49.2, 55.1], [56.4, 60.4], [79.1, 86.6]],
    notes=[note(10.6, 'ENTIRE CAST ✍️', 'yellow', dur=1.4), note(33.0, 'THE RUSSOS 🎬', 'yellow', dur=1.0), note(82.0, 'NO SIGNATURE 🚫', 'red', dur=1.4)],
    stickers=[emo(84.5, '😭', BR)],
    fxs=[zoomto(80.2, 0.46, 0.45, z=1.5, dur=2.4)],
    teaser=[80.9, 83.4], music=('chill/chillin_hard.mp3', 0.06, 0),
    sfx=[S(83.2, 'bruh', 0.3)],
    rep={85.4: 'RUSSOS', 85.6: ''},
    context="Kai Cenat got 1 hat signed by the *AVENGERS CAST*", zoom=1.3)

# spi_5025 (VOD 2908755591 @1:23:45, New Haven, in the SUV): 'Jamal got my iPhone!' -> 'bro you got my iPhone?' ->
# 'say on your own God you lost my Duo!' -> 'you know I got that big on me' -> 'put this back in the box'. Copies 3.1k/2.3k (1 month old).
P['speed_jamal'] = short('spi_5025', "Speed Thought Jamal Lost His 1 iPhone Duo 😭 #ishowspeed #shorts",
    '', [[63.5, 76.2], [79.1, 88.2]],
    notes=[note(64.6, 'JAMAL 📱', 'yellow', dur=1.4), note(74.3, 'LOST IT? 📱', 'red', dur=1.4)],
    stickers=[emo(81.0, '😭', BR)],
    fxs=[],
    teaser=[73.9, 76.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(75.4, 'what', 0.3)],
    rep={68.7: ''},
    context="Speed thought Jamal lost his new *iPHONE DUO*", zoom=1.2)

# spi_7110 (VOD 2908755591 @1:58:30, Sally's pizza): Speed will give the iPhone Duo to anyone subscribed and asks table
# after table 'are you subbed to my YouTube channel?' -> 'I'm not subbed' / 'he JUST subbed, I seen him' -> 'I am not,
# but I'm gonna be now.' Copies 1.4-1.5k (1 month old).
P['speed_subbed'] = short('spi_7110', "Speed Asked Every Table 1 Question for a Free iPhone 😭 #ishowspeed #shorts",
    '', [[38.6, 44.3], [46.6, 50.0], [53.7, 58.8], [62.5, 64.0], [71.7, 74.2], [82.7, 87.2]],
    notes=[note(40.4, 'FREE iPHONE DUO 📱', 'yellow', dur=1.5), note(54.4, 'JUST SUBBED 👀', 'red', dur=1.4)],
    stickers=[emo(86.5, '😭', BR)],
    fxs=[],
    teaser=[84.8, 87.0], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(86.4, 'funny_laugh_2', 0.3)],
    context="Speed's free iPhone Duo needed 1 *SUBSCRIBER*", zoom=1.2)
save(P)
