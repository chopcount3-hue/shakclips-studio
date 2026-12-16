import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 16 Dec, TRENDING FIRST: Kai's BIRTHDAY STREAM (VOD 2959980078, 16 Dec 01:31 UTC, <12 h old,
# 1.2M views; Kai turns 25). Trending board top 24 h clip = 'rdj' (Kai retells what RDJ told him, 3.5k). Copies: RDJ
# 'where you from, kid?' max 3.4k; CB's Spider-Man gift max 9.4k. Speed = unused window of iPhone Duo IRL VOD 2908755591
# (23 Oct), 0 copies. Chat panels boxblurred in the SOURCE (x1540+, y<330). Rejects: see LEARNINGS craft notes.

# kaicenat_m01 (VOD @0:22:15): Kai: 'RDJ put me to the side... I felt like I was talking to Tony Stark. He said, where
# are you from, kid?' -> 'I'm from the Bronx' -> 'He said Queens' (Peter Parker's borough) -> 'you have done something
# that is forever gonna change... cinema'. Whole picture at 1.3, 1 push on 'Queens'.
P['kai_rdj'] = short('kaicenat_m01', "Robert Downey Jr Asked Kai Cenat 1 Question 😭 #kaicenat #rdj #shorts",
    '', [[44.3, 50.7], [51.6, 55.7], [72.9, 79.3], [79.4, 89.8]],
    notes=[note(44.6, 'ROBERT DOWNEY JR 🎬', 'yellow', dur=1.5), note(76.0, 'QUEENS 🕷️', 'red', dur=1.4)],
    stickers=[emo(84.0, '😭', BR)],
    fxs=[zoomto(75.9, 0.49, 0.50, z=1.6, dur=2.4)],
    teaser=[75.5, 78.4], music=('chill/chillin_hard.mp3', 0.06, 0),
    sfx=[S(76.5, 'audience_laughing', 0.3)],
    rep={74.3: 'from', 74.4: ''},
    context='RDJ asked Kai Cenat "where you from, *KID?"*', zoom=1.3)

# spi_5460 (VOD 2908755591 @1:31:00, 23 Oct, iPhone Duo IRL, New Haven): fan at the car window: 'I got picked... I
# was the one that sent you rock paper scissors' -> Speed: 'you was already in there, bro' -> fan: 'you remember me, I
# got picked right here' -> Speed: 'you never got picked, you was already in there' -> 'God bless you'. 0 copies.
P['speed_picked'] = short('spi_5460', "Speed Caught 1 Fan Lying About Getting Picked 😭 #ishowspeed #shorts",
    '', [[22.6, 35.0], [45.6, 53.7], [87.0, 89.5]],
    notes=[note(25.2, 'ROCK PAPER SCISSORS ✊', 'yellow', dur=1.5), note(49.5, 'NEVER PICKED 🚫', 'red', dur=1.4)],
    stickers=[emo(32.5, '😭', BR)],
    fxs=[],
    teaser=[49.4, 51.4], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(51.3, 'funny_laugh_2', 0.3)],
    rep={50.1: 'picked.', 52.8: ''},
    context="Speed's fan swore he got *PICKED*", zoom=1.2)

# kaicenat_m09 (VOD @3:40:25): his friend from the team: 'a few gifts from the team... I know you love Spider-Man. I
# just did the Avengers, so I got you a little something' -> Kai pulls out a KID-SIZE Spider-Man suit, chases him
# round the room, comes back holding it up. Copies max 9.4k. Whole picture, no push.
P['kai_spidey'] = short('kaicenat_m09', "Kai Cenat Turned 25 and Got 1 Spider-Man Suit 😭 #kaicenat #spiderman #shorts",
    '', [[27.8, 31.1], [31.9, 42.9], [44.5, 55.0], [61.0, 68.8]],
    notes=[note(32.4, 'SPIDER-MAN 🕷️', 'yellow', dur=1.4), note(46.3, 'KID SIZE 👕', 'red', dur=1.5)],
    stickers=[emo(66.0, '😭', BR)],
    fxs=[],
    teaser=[64.6, 67.8], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(47.0, 'audience_laughing', 0.3)],
    context='Kai Cenat did the Avengers so his friend got him *1 SUIT*')
save(P)
