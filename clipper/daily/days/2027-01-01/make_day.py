import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 1 Jan 2027 08:11 UTC run. The 31 Dec creator probe worked: Jynxzi/CaseOh Shorts got the ~1k feed test while the AMP/Ray
# Shorts stay dead. Fresh streams: Jynxzi 2974260911 '[730/730] 2 YEARS OF DAILY STREAMS - JYNXZI vs HIKARU NAKAMURA'
# (31 Dec 18:55 UTC, 5.0 h, the 10-queens match; Hikaru voice only) and Agent00 2974310338 'I KNOW I SAID NO NEW CARS... BUT
# THIS ONE IS SPECIAL' (31 Dec 20:01 UTC, 2.1 h). Experiment: 2 Jynxzi x Hikaru Shorts vs 1 fresh Agent00 (AMP) Short.
# Chat panels blurred in the sources (blurn.sh): Jynxzi top-right 1500:0:420:110, Agent00 IRL top-right 1440:0:480:230.
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# jynxzi_m05 (VOD @1:45:45): after another loss to Hikaru: 'my endgame defense is locked down, Hikaru' -> 'Hikaru, you're so
# good, bro' -> 'when I play against 700 players I kind of know what they're thinking ... with you it's like ... you're like a
# boa constrictor, bro, you just slowly tighten the grip around my throat until I have no breathing room' -> Hikaru: 'when you
# push that pawn I knew you were gonna lose the game ... you gave my knights the oxygen'. Cam BR, face ~(0.86,0.70).
J5_FACE = (0.86, 0.70)
R_K1 = [[28.1, 30.9], [44.1, 47.0], [49.5, 51.9], [52.5, 55.9], [56.2, 58.4], [58.6, 60.3], [62.9, 65.7], [69.7, 72.0], [79.2, 81.0], [81.5, 83.0]]
REP_K1 = clean('jynxzi_m05', R_K1, {44.1: 'Hikaru,', 82.1: 'knights', 73.2: 'knight'})
P['jx_boa'] = short('jynxzi_m05', "Jynxzi Lost to Hikaru at 661 Elo and Laughed 😅 #jynxzi #hikaru #chess #shorts",
    '', R_K1,
    notes=[note(50.0, 'VS 700 ELO PLAYERS', 'yellow', dur=1.5), note(59.2, '"A BOA CONSTRICTOR"', 'red', dur=1.5)],
    stickers=[],
    fxs=[hold(59.5, *J5_FACE, z=1.9), hold(63.5, *J5_FACE, z=1.9), hold(45.5, *J5_FACE, z=1.9), hold(53.5, *J5_FACE, z=1.9)],
    teaser=[58.6, 60.3], music=('mystery/investigations.mp3', 0.05, 0),
    sfx=[S(65.4, 'funny_laugh_2', 0.3)],
    rep=REP_K1,
    context="Jynxzi asks Hikaru why he *KEEPS LOSING*")

# agent00_m00 (VOD @0:02:30, the VOD's top clip 'wtf' 312): parking garage, 'I know I said I wasn't gonna buy any more cars
# ... I technically have not bought anything ... the car I've been given the glory to drive is not even viable in America'
# -> the car drives up to him -> 'You can't even get this here, brother ... the most luxurious car I've ever driven' -> 'it is
# legal to drive here, it's just not legal to own'. Whole picture (no webcam); Agent centre ~(0.50,0.45).
A_FACE = (0.50, 0.42)
R_K2 = [[35.6, 38.3], [41.0, 42.9], [48.9, 51.3], [52.7, 55.8], [57.6, 60.9], [61.0, 62.9], [63.0, 65.8], [66.2, 69.9], [76.7, 79.0]]
REP_K2 = clean('agent00_m00', R_K2, {58.2: '', 57.6: '', 57.8: '', 58.0: ''})
P['agent_car'] = short('agent00_m00', "Why Can't Agent00 Buy His Own New Car? 🤯 #agent00 #amp #shorts",
    '', R_K2,
    notes=[note(41.5, 'HAS NOT BOUGHT IT', 'yellow', dur=1.5), note(77.2, 'LEGAL TO DRIVE, NOT TO OWN', 'red', dur=1.6)],
    stickers=[],
    fxs=[hold(37.0, *A_FACE, z=1.6), hold(50.0, *A_FACE, z=1.6)],
    teaser=[57.6, 60.9], music=('trap_hiphop/laser_groove.mp3', 0.06, 0),
    sfx=[S(59.0, 'what', 0.3)],
    rep=REP_K2,
    context="Agent00 broke his own *CAR RULE*")

# jynxzi_m04 (VOD @1:33:55, community clip '7 queens and still checkmated'): 'I'm still up material' -> Hikaru: 'good job,
# good move' -> 'tempoing the rook ... ooh la la' -> 'Is this it? Oops. Oh my god ... I didn't spend enough time to think'
# (jumps out of his chair) -> Hikaru: 'go back to move 16 ... you could have moved your king up one square to attack the rook'.
J4_FACE = (0.87, 0.82)
R_K3 = [[0.0, 2.9], [16.4, 18.8], [21.1, 22.5], [28.0, 28.9], [39.6, 41.0], [42.8, 44.4], [46.0, 50.0], [51.4, 53.4], [56.4, 57.7], [59.6, 63.3]]
REP_K3 = clean('jynxzi_m04', R_K3, {58.9: 'rook', 60.9: '16.'})
P['jx_queens'] = short('jynxzi_m04', "Jynxzi Had 7 Queens. Hikaru Still Won. 😬 #jynxzi #hikaru #chess #shorts",
    '', R_K3,
    notes=[note(0.5, 'STILL UP MATERIAL', 'yellow', dur=1.5), note(43.0, '"IS THIS IT?"', 'red', dur=1.4)],
    stickers=[],
    fxs=[hold(47.0, *J4_FACE, z=1.8), hold(52.0, *J4_FACE, z=1.9)],
    teaser=[46.0, 48.9], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(44.0, 'oh_no', 0.3)],
    rep=REP_K3,
    context="Jynxzi has *7 QUEENS* vs Hikaru")
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
