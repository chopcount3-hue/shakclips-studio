import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 12 Dec, TRENDING FIRST day 1. Sources: Speed's HALLOWEEN SPIDER-MAN SPEED-VERSE IRL stream
# (VOD 2916135200, 31 Oct, Speed as Miles Morales in NYC, never used) and Kai's Marvel marathon 2954743322 (10 Dec, the
# Avengers-gadget maker segment: the week's #3 Twitch clip 'THUMB' 19k). Burned-in chat panels boxblurred in the SOURCE.

# ishowspeed_m04 (@0:31:10): trick-or-treaters chant 'Sloppy Halloween', then a kid in a bowler hat tells Speed his
# Tiger King story ('a German man ... destroyed all the world and said ooh ooh ooh') -> Speed: 'Where did you see
# this dude at?' 'I saw a dude in the sky.' -> Speed: 'Alright kids, peace out! If you ever need help, call me, okay?'
# Copy check: 'kid told Speed the wildest story' copies at 5 / 13 / 22 views -> OK. IRL: zoom=1.2, no push on the kid.
P['speed_tiger'] = short('ishowspeed_m04', "Speed Asked 1 Kid Where He Saw the Tiger King 😭 #ishowspeed #shorts",
    '', [[31.9, 37.3], [41.6, 49.1], [49.8, 55.5], [58.6, 61.9]],
    notes=[note(32.0, 'THE KID\'S STORY 🐯', 'yellow', dur=1.5), note(49.9, 'SPEED HAD 1 QUESTION 👀', 'red', dur=1.5)],
    stickers=[emo(48.0, '😭', BR)],
    fxs=[],
    teaser=[45.0, 49.1], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(53.4, 'audience_laughing', 0.3)],
    context="Speed's Halloween stopped for 1 kid's *TIGER KING* story", zoom=1.2)

# kaiw_26810 (VOD 2954743322 @7:26:50): Marvel prop maker Braden Smith puts a magnet glove on Kai and floats a metal
# disc over his hand: 'Hold this as straight up as you can' 'Oh, I feel it' -> 'Chat, there's no strings for
# anything.' 'Can you hold it like sideways?' 'I wish, I wish.' -> 'it's gonna be the thumbnail' -> 'My gosh, bro,
# this is crazy.' Copy check: glove copies 1.9k / 1.1k / 387 / 11 (all small) -> OK. Two people + gadget: whole picture.
P['kai_glove'] = short('kaiw_26810', "Kai Cenat Tried a Real Magnet Glove on Stream 😭 #kaicenat #shorts",
    '', [[0.1, 5.0], [13.3, 19.2], [39.8, 42.2], [52.2, 56.0]],
    notes=[note(0.2, 'REAL MAGNET GLOVE 🧲', 'yellow', dur=1.5), note(13.4, 'NO STRINGS 👀', 'red', dur=1.4)],
    stickers=[emo(55.0, '😭', BR)],
    fxs=[zoomto(53.0, 0.38, 0.35, z=1.4, dur=2.4)],
    teaser=[52.2, 56.0], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(4.0, 'what', 0.3)],
    context="Kai Cenat's Marvel guest brought *1 GLOVE*")

# ishowspeed_m11 (@1:19:40): Speed walks with Spider-Gwen, starving: 'If I don't eat ... I'm gonna pass out' 'I need some
# grub, man. I need some pizza, chat.' 'Make grub, coming through.' -> Gwen: 'It's me.' 'Who is me? Who is me?' 'I don't
# know.' 'Who is me? It is making me mad. Who is me, bro?' -> 'I'm Miles Morales!' (crowd chants it).
# Copy check: no copy of this bit (Gwen copies are the restaurant scene). IRL: zoom=1.2.
P['speed_gwen'] = short('ishowspeed_m11', "Speed Was Starving and Spider-Gwen Asked 1 Thing 😭 #ishowspeed #shorts",
    '', [[0.6, 4.0], [10.3, 14.1], [19.4, 23.5], [24.9, 31.9], [35.0, 36.3]],
    notes=[note(0.7, 'SPEED IS STARVING 🍕', 'yellow', dur=1.5), note(25.0, 'THEN GWEN ASKED... 👀', 'red', dur=1.5)],
    stickers=[emo(31.0, '😭', BR)],
    fxs=[],
    teaser=[26.9, 31.9], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(30.8, 'bruh', 0.3)],
    context="Speed needed food and Gwen kept asking *1 QUESTION*", zoom=1.2)
save(P)
