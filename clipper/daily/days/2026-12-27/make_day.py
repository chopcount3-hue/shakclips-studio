import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 27 Dec 08:12 UTC run (Sunday). No new stream since 26 Dec 03:00 UTC (Kai/Fanum/Agent/Ray/Speed all offline, trending board
# empty: top 24 h clips <= 86 views). variety_check (claims per VOD) blocks every AMP day-7 VOD (Kai 7, Agent 5 claims), so
# today's Shorts come from Ray's VODs (breakout name, few claims).
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out
RAYDESK = (0.125, 0.22)   # Ray's cam box top-left in his OBS/desktop scenes

# rayl_m01 (Ray 2966362135 'SECRET SANTA AND LIE DETECTOR', 23 Dec, @0:11:15, top 7-day clip 'prod' 2.9k): Ray fires his
# whole production ('Manny, you are fired ... every production, you are fired'), tells an 'AI' to run his stream ('go to IRL
# toolkit and switch to ... first ingest'): it opens Google, then the wrong camera -> 'what are you talking about?' ->
# 'I should ban all my mods'. Copies: 35k 'Ray Fired His Moderator For Ai', 1.8k, rest < 110.
R_RAY = [[5.6, 8.2], [12.3, 16.1], [18.0, 21.4], [23.5, 29.6], [30.6, 33.1], [43.4, 44.6], [47.8, 52.0]]
REP_RAY = clean('rayl_m01', R_RAY, {24.0: 'IRL', 28.1: '', 18.4: 'AI.'})
P['ray_ai'] = short('rayl_m01', "Ray Fired His Whole Production for an AI 🤖 #rayasianboy #amp #shorts",
    '', R_RAY,
    notes=[note(19.0, "THE 'AI' RUNS HIS STREAM NOW", 'yellow', dur=1.5), note(31.0, 'WRONG CAMERA', 'red', dur=1.3)],
    stickers=[],
    fxs=[hold(19.0, *RAYDESK, z=2.2), hold(25.0, *RAYDESK, z=2.2), hold(44.0, *RAYDESK, z=2.2)],
    teaser=[47.8, 49.9], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(31.2, 'bruh', 0.3)],
    rep=REP_RAY,
    context="Ray fired his whole *PRODUCTION* for an AI")
P['fb_rayai'] = plain('rayl_m01', "Ray Fired His Whole Production for an AI 🤖", R_RAY, rep=REP_RAY)
exec(open('/home/claude/gtaday/make_more.py').read()) if os.path.exists('/home/claude/gtaday/make_more.py') else None
save(P)
