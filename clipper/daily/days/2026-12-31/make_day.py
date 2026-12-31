import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 31 Dec 08:12 UTC run. NO Kai/Speed/AMP stream since 28 Dec, and every recent Kai/Speed/AMP VOD is at >= 3 claims; the
# never-used windows left (Ray bunkbed/crib, Kai 5 Dec, Fanum day 6/7, Ray Secret Santa) were pulled and rejected (solo
# drives, sexual lie-detector questions, swear-dense arguments, film playback, a dark chaotic chase). RUNBOOK fallback:
# shorts_creators.txt (owner 23 Nov list) -> two FRESH streams: Jynxzi x GothamChess (2973405040, ended ~00:25 UTC today,
# the week's chess event: copies 368k/415k within 9 h) and CaseOh 'LOSING MY MIND' (2973745947, ended ~07:10 UTC).
# Chat panels blurred in the sources (blurn.sh): Jynxzi top-right 1480:0:440:115 + over-cam 1600:590:320:110, CaseOh
# top-left 0:0:430:132.
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# jynxzi_m07 (VOD @1:54:25): Jynxzi can't solve a position: 'sweet mother of Neptune, Levy, I can't do this' -> Levy: 'you
# want me to try?' -> looks 5 s, turns his back to the camera -> Jynxzi quizzes squares (h6: 'yes, a black knight') ->
# 'Yo, how is this humanly possible?' -> 'and now for my final act' -> Levy recites the whole black side. Layout 1 (0-28 s)
# Jynxzi's own board + cam BR; layout 2 Gotham's stream view: Levy cam (back turned) top-right, Jynxzi cam BR face ~(0.87,0.76).
J_FACE = (0.87, 0.76)
R_K1 = [[5.5, 8.9], [10.6, 14.2], [20.6, 25.9], [54.2, 60.2], [60.3, 62.8], [75.2, 85.0]]
REP_K1 = clean('jynxzi_m07', R_K1, {6.8: 'Levy,', 2.3: '', 3.0: ''})
P['jx_blind'] = short('jynxzi_m07', "GothamChess Memorized Jynxzi's Board in 5 Seconds 😳 #jynxzi #gothamchess #chess #shorts",
    '', R_K1,
    notes=[note(21.5, 'LOOKS FOR 5 SECONDS', 'yellow', dur=1.5), note(77.0, '"MY FINAL ACT"', 'red', dur=1.4)],
    stickers=[],
    fxs=[hold(61.5, *J_FACE, z=2.0)],
    teaser=[60.3, 62.8], music=('mystery/investigations.mp3', 0.05, 0),
    sfx=[S(84.4, 'audience_laughing', 0.3)],
    rep=REP_K1,
    context="Jynxzi tests GothamChess *BLINDFOLDED*")

# jynxzi_m04 (VOD @1:35:05, GothamChess classroom, Levy voice only, Jynxzi cam BR face ~(0.844,0.843)): Jynxzi: 'Levy,
# if I ever say Tempo the Zugzang, that's not possible, right?' -> Levy: 'Correct, and Zugzang is like the name of a
# Swedish guy' -> 'Oh, it's not even German?' -> 'Zugzang is not a thing. Zugzwang is a thing.' / 'Zugzang is a thing.'
# -> 'tempo of the Zugzwang, never say that again ... my professional advice would be never say that again'.
J4_FACE = (0.844, 0.843)
R_K2 = [[42.4, 49.9], [50.0, 54.9], [55.9, 57.1], [58.9, 63.8], [63.9, 72.1]]
REP_K2 = clean('jynxzi_m04', R_K2, {42.5: 'Levy,', 45.9: 'Zugzang,'})
P['jx_zug'] = short('jynxzi_m04', "Jynxzi (700 Elo) Said 'Tempo the Zugzwang' to GothamChess 💀 #jynxzi #gothamchess #chess #shorts",
    '', R_K2,
    notes=[note(45.2, '"TEMPO THE ZUGZANG"', 'yellow', dur=1.5), note(53.3, 'A SWEDISH GUY?', 'red', dur=1.4)],
    stickers=[],
    fxs=[hold(66.0, *J4_FACE, z=2.2), hold(56.3, *J4_FACE, z=2.2)],
    teaser=[63.9, 67.2], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(71.6, 'bruh', 0.3)],
    rep=REP_K2,
    context="Jynxzi asks Levy about his *CHESS WORD*")

# caseoh__m06 (VOD @3:09:00, home-intruder story game): after the intruder night his NPC friends ran; CaseOh walks past each:
# 'never talking to you again' x5 -> 'Mr. Doyle, I appreciate you for trying to get in the house ... The rest of y'all,
# I wouldn't come to your funeral just to pee on your grave. I hate all of y'all ... Y'all left me to die.' Cam top-left,
# face ~(0.10,0.30).
C_FACE = (0.10, 0.30)
R_K3 = [[27.4, 36.5], [36.8, 46.0], [46.7, 52.8]]
REP_K3 = clean('caseoh__m06', R_K3, {36.9: 'Mr.'})
P['case_friends'] = short('caseoh__m06', "CaseOh Ended Every Friendship in 10 Seconds 😂 #caseoh #caseohgames #shorts",
    '', R_K3,
    notes=[note(28.2, 'THE FRIENDS WHO RAN', 'yellow', dur=1.5), note(37.4, 'ONLY MR. DOYLE STAYED', 'yellow', dur=1.5)],
    stickers=[],
    fxs=[hold(44.0, *C_FACE, z=2.2)],
    teaser=[43.2, 45.8], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(45.6, 'funny_laugh_2', 0.3)],
    rep=REP_K3,
    context="CaseOh's friends *RAN AWAY* from the intruder")
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
