import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 2 Jan 2027 08:11 UTC run. Stats: the AMP probe agent_car died (3 @12 h, the 9th AMP/Ray Short in a row), jx_boa got the
# feed test (1,088 @16 h), jx_queens 0 @9 h. So no AMP on YouTube today (Agent00's fresh 'FIRST STREAM OF 2027' VOD is also
# slur-dense: no clip passed). All 3 Shorts from Jynxzi's fresh VOD 2975169735 '[730/1095] CHESS TO 800 ELO' (1 Jan 19:50
# UTC, 5.8 h). Chat overlay blurred in the sources (blurn.sh 1540:0:380:115); jynxzi_m09 also blurs chess.com's game chat.
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# jxw_1030 (VOD @17:10, the VOD's top 24 h clips 'lmao' 1.5k + "jynxzi's real face" 677): his mod HiVis put an AI face filter
# on his cam: 'Can I get a normal face now, please?' -> 'Can I look like a person?' -> 'Hey Jynxzi, nice face reveal' ->
# 'do you realize the dimensions of a human head can't even look like this? My cheeks are wider than my [bleep] skull' ->
# 'you think this is my real face, right? Look at the coffee mug. Is it still real?'. Full cam, face big: whole picture.
R_K1 = [[0.0, 2.9], [3.6, 5.9], [7.9, 9.5], [11.1, 13.2], [13.5, 15.0], [16.1, 19.5], [19.7, 22.0], [23.0, 24.9], [27.7, 31.0], [33.7, 34.6]]
REP_K1 = clean('jxw_1030', R_K1, {8.2: 'can', 13.7: 'Jynxzi,'})
P['jx_face'] = short('jxw_1030', "Jynxzi's First Stream of 2027 Started With an AI Face 😂 #jynxzi #shorts",
    '', R_K1,
    notes=[note(8.3, '"CAN I LOOK LIKE A PERSON?"', 'yellow', dur=1.2), note(29.0, 'LOOK AT THE MUG', 'red', dur=1.5)],
    stickers=[],
    fxs=[],
    teaser=[19.7, 22.6], music=('funny/quirky_dog.mp3', 0.05, 0),
    sfx=[S(22.0, 'funny_laugh_2', 0.3)],
    rep=REP_K1,
    context="Jynxzi's mods put an *AI FILTER* on his face", zoom=1.25)

# jynxzi_m07 (VOD @2:12:15, community clips '??????' 90 + 'loses queen again' 26): 'wait, is this move not just a brilliant?
# Because the knight's pinned' (4 times) -> 'this guy's awareness is horrible' -> hangs his queen -> 'It was a nice winning
# streak while it lasted ... it's only a matter of time before Magnus Blunderson hangs his queen. How do I always do this
# [bleep] though? I swear to God I hang like three queens a day'. Cam bottom-right, face ~(0.86,0.80).
J7 = (0.86, 0.80)
R_K2 = [[5.5, 7.9], [9.4, 10.5], [11.8, 13.3], [19.5, 22.6], [36.3, 39.7], [39.8, 41.4], [52.0, 54.5], [56.3, 58.5], [59.2, 60.0], [61.3, 67.2], [68.3, 71.0]]
REP_K2 = clean('jynxzi_m07', R_K2, {10.0: "knight's", 19.7: "knight's", 21.9: 'knight', 63.0: 'Magnus', 63.4: 'Blunderson', 63.7: ''})
P['jx_brilliant'] = short('jynxzi_m07', "Jynxzi Called It a Brilliant 4 Times, Then Hung His Queen 💀 #jynxzi #chess #shorts",
    '', R_K2,
    notes=[note(6.6, '"A BRILLIANT?"', 'yellow', dur=1.2), note(62.5, '"MAGNUS BLUNDERSON"', 'red', dur=1.5)],
    stickers=[],
    fxs=[hold(53.0, *J7, z=2.2), hold(57.0, *J7, z=2.2), hold(64.0, *J7, z=2.2), hold(69.0, *J7, z=2.2)],
    teaser=[64.0, 67.2], music=('mystery/spy_glass.mp3', 0.05, 0),
    sfx=[S(53.0, 'oh_no', 0.3)],
    rep=REP_K2,
    context="Jynxzi says his move is *A BRILLIANT*")

# jynxzi_m09 (VOD @3:26:10, clip 'lol' 12, chat LUL spike): a rook endgame: 'Oh my god, I gotta be stupid ... I had to block
# the pawn. That's actually unreal' -> 'I need to learn how to play a rook endgame' -> he types 'bro can we plz draw man' ->
# 'I was up three material and I just don't understand' -> 'Please draw bro. I love you, man' -> 'our only hope is to escort
# the pawn ... wait, is he gonna [bleep] this up?'. Cam bottom-right, face ~(0.89,0.80).
J9 = (0.885, 0.80)
R_K3 = [[1.8, 3.2], [12.6, 15.0], [20.8, 21.8], [37.2, 39.1], [46.3, 48.3], [52.6, 54.2], [56.6, 58.4], [63.7, 66.1], [79.0, 82.1], [83.3, 84.5]]
REP_K3 = clean('jynxzi_m09', R_K3)
P['jx_draw'] = short('jynxzi_m09', "Jynxzi Was Up 3 Material and Begged for a Draw 🤯 #jynxzi #chess #shorts",
    '', R_K3,
    notes=[note(47.0, '"CAN WE PLEASE DRAW?"', 'yellow', dur=1.2), note(53.0, 'UP 3 MATERIAL', 'red', dur=1.2)],
    stickers=[],
    fxs=[hold(2.5, *J9, z=2.0), hold(64.5, *J9, z=2.2), hold(57.5, *J9, z=2.0)],
    teaser=[63.7, 66.1], music=('funny/sneaky_snitch.mp3', 0.05, 0),
    sfx=[S(66.0, 'bruh', 0.3)],
    rep=REP_K3,
    context="Jynxzi asks his opponent for *A DRAW*")
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
