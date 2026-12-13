import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec). 13 Dec, TRENDING FIRST day 2. Trending event = Kai's 'MEETING THE AVENGERS ON STREAM'
# (VOD 2956741889, 12 Dec, 2.7 h, 2.8M Twitch views; the Avengers: Doomsday cast in one room). The headline moments
# (RDJ ends the stream 4.2M copy, Mackie memes 4.2M, 'shut up' 1M, Funko Pop 2.2M, Feige chair swap 75k) are farmed:
# took two cast moments whose copies stay small (Cyclops line <= 18k, Pedro's shirt <= 6.2k). Speed = his never-used
# Walter White bit from the Spider-Man Halloween IRL VOD 2916135200. Chat panels boxblurred in the SOURCE (x1540+, y<330).

# kaiw_8625 (VOD @2:23:45): Kai, in his Doctor Doom costume, greets James Marsden ('Cyclops, how you feeling?') ->
# 'You wanna try the line?' 'Go for it... this is your acting audition' -> 'How about just only you?' -> 'Chat lock in'
# -> Kai: 'To me, my X-Men' -> the cast laughs / stands up. Whole picture (the cast is the point), 1 push on Kai.
P['kai_xmen'] = short('kaiw_8625', "Kai Cenat Tried 1 X-Men Line in Front of the Cast 😭 #kaicenat #avengers #shorts",
    '', [[8.2, 11.0], [12.0, 17.9], [24.0, 29.6], [33.6, 46.0]],
    notes=[note(12.1, 'HIS ACTING AUDITION 🎬', 'yellow', dur=1.5), note(33.7, 'THE LINE 👀', 'red', dur=1.4)],
    stickers=[emo(44.0, '😭', BR)],
    fxs=[zoomto(40.0, 0.80, 0.55, z=1.4, dur=2.4)],
    teaser=[35.0, 42.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(39.4, 'audience_laughing', 0.3)],
    rep={8.3: 'Cyclops,', 26.0: 'Chat', 27.1: 'chat', 35.3: 'Chat,'},
    context="Kai Cenat tried 1 Marvel line with the *AVENGERS* watching")

# ishowspeed_m04 (VOD 2916135200 @0:38:10): Speed as Miles Morales walks NYC on Halloween; a man dressed as Walter White
# asks for a picture -> 'Chat, this is Breaking Bad. What the hell are you doing here?' -> selfie -> 'Chat, bro, look,
# just like Breaking Bad.' Copy check: only 'Spider-Man Meets Breaking Bad' (14 views). IRL: zoom=1.2, no push.
P['speed_walt'] = short('ishowspeed_m04', "Speed Found 1 Walter White in New York 😭 #ishowspeed #shorts",
    '', [[57.8, 62.3], [63.6, 70.4], [72.0, 72.8], [75.0, 79.2], [83.3, 88.3]],
    notes=[note(57.9, 'WHO IS THAT? 👀', 'yellow', dur=1.5), note(83.4, 'BREAKING BAD 🧪', 'red', dur=1.4)],
    stickers=[emo(68.0, '😭', BR)],
    fxs=[],
    teaser=[63.6, 67.4], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(66.0, 'what', 0.3)],
    rep={57.9: 'Breaking', 58.3: 'Bad', 58.8: '', 61.7: 'picture,', 63.7: 'Chat,', 83.4: 'Chat,'},
    context="Speed as Spider-Man met 1 *BREAKING BAD* fan", zoom=1.2)

# kaiw_9530 (VOD @2:38:50): Kai asks Pedro Pascal what happened to his shirt -> 'I got bit.' 'By what?' 'By Paul.' ->
# 'He was in his small Ant phase and he was eating away at my shirt. Like a moth in a sweater.' -> Kai: 'two and a half
# Captain Americas in the room! This is crazy!' Copy check: 1 copy at 6.2k. Whole picture, 1 push on Pedro.
P['kai_pedro'] = short('kaiw_9530', "Pedro Pascal Showed Kai Cenat 1 Hole 😭 #kaicenat #pedropascal #shorts",
    '', [[9.0, 14.3], [15.9, 29.0], [66.8, 74.5]],
    notes=[note(9.1, "PEDRO'S SHIRT 👕", 'yellow', dur=1.5), note(67.0, '2.5 CAPTAIN AMERICAS 🛡️', 'red', dur=1.5)],
    stickers=[emo(27.5, '😭', BR)],
    fxs=[zoomto(19.0, 0.47, 0.47, z=1.5, dur=2.4)],
    teaser=[16.0, 21.3], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(27.6, 'funny_laugh_2', 0.3)],
    rep={23.1: 'Ant', 23.4: 'phase'},
    context="Kai Cenat noticed 1 hole in Pedro Pascal's *SHIRT*")
save(P)
