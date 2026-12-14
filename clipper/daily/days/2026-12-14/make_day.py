import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 14 Dec, TRENDING FIRST day 3. Kai has not streamed since the Avengers stream
# (VOD 2956741889, 12 Dec); Speed is streaming IRL in China on YouTube only. Trending board top 24 h clip for Kai =
# 'Chris Evans knows about streaming' (still being clipped 2 days later). Test today: COPY SATURATION of the same event
# (Evans bit: 1.4M copy + 4 small) vs (Feige chair swap: max 36k copy); Speed = never-used iPhone Duo IRL VOD 2908755591.
# Chat panels boxblurred in the SOURCE (x1540+, y<330). Rejected today: see LEARNINGS craft notes.

# kaiw_9405 (VOD @2:36:45): Kai tells the cast 'for those who don't know what streaming is...' -> Chris Evans: 'is that
# what you said? I feel like that was directed to me.' -> Kai: 'Bro, do you know what streaming is?' -> 'I'm a streamer.'
# -> Kai: 'Steve Rogers in the flesh' -> 'Ant-Man, you're not as small as I thought'. Whole picture, 1 push on Evans.
P['kai_evans'] = short('kaiw_9405', "Chris Evans Thought Kai Cenat Meant Him 😭 #kaicenat #chrisevans #shorts",
    '', [[44.3, 51.0], [51.1, 66.0], [73.8, 78.1]],
    notes=[note(51.3, 'CHRIS EVANS 👀', 'yellow', dur=1.5), note(74.0, 'ANT-MAN 🐜', 'red', dur=1.4)],
    stickers=[emo(62.5, '😭', BR)],
    fxs=[zoomto(55.4, 0.23, 0.55, z=1.5, dur=2.4)],
    teaser=[52.9, 58.2], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(57.9, 'audience_laughing', 0.3)],
    context="Chris Evans thought Kai Cenat meant *HIM*")

# spd_m07 (VOD 2908755591 @1:25:20, 23 Oct, iPhone Duo IRL, NYC): Speed in the car, fans crowd the window -> 'that's
# Chucky!' -> a fan pushes a Chucky doll in: 'I love you Speed! Let me sign Chucky!' -> another: 'Sign my head!' ->
# 'Speed! Speed! Speed!'. Copy check: 5 copies, all < 50 views. IRL: zoom=1.2, no push.
P['speed_chucky'] = short('spd_m07', "Speed Signed 1 Chucky Doll Through the Window 😭 #ishowspeed #shorts",
    '', [[14.9, 24.2], [25.6, 33.0], [36.0, 42.3]],
    notes=[note(16.1, 'CHUCKY?! 👀', 'yellow', dur=1.5), note(28.0, 'SIGN MY HEAD ✍️', 'red', dur=1.5)],
    stickers=[emo(38.0, '😭', BR)],
    fxs=[],
    teaser=[27.9, 31.2], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(31.6, 'funny_laugh_2', 0.3)],
    rep={26.7: '', 27.9: 'Sign', 28.8: 'Sign', 30.6: 'sign', 41.6: 'sign'},
    context="Speed's fan only wanted 1 thing: *SIGN MY HEAD*", zoom=1.2)

# kaiw_5215 (VOD @1:27:00): Kai (Doctor Doom costume, low gaming chair) welcomes Marvel Studios' Kevin Feige ('I'm
# literally living my childhood dream') -> Feige on the tall director's chair: 'why am I so much higher? why don't you
# sit here?' -> Kai: 'you want to switch?' -> they swap -> Feige: 'much better... you're Lord Doom'. Copies: 36k, 3.4k,
# 2k. Whole picture, 1 push on Kai's reaction.
P['kai_feige'] = short('kaiw_5215', "Kevin Feige Swapped 1 Chair With Kai Cenat 😭 #kaicenat #marvel #shorts",
    '', [[7.0, 12.6], [50.3, 53.1], [55.5, 76.7], [78.0, 79.6]],
    notes=[note(7.1, "MARVEL'S BOSS 🎬", 'yellow', dur=1.5), note(78.1, 'LORD DOOM 👑', 'red', dur=1.4)],
    stickers=[emo(73.5, '😭', BR)],
    fxs=[zoomto(62.2, 0.72, 0.50, z=1.4, dur=2.4)],
    teaser=[58.9, 63.6], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(75.6, 'funny_laugh_2', 0.3)],
    rep={78.1: "You're", 78.5: 'Lord', 79.0: 'Doom,'},
    context="Kevin Feige swapped 1 *CHAIR* with Kai Cenat")
save(P)
