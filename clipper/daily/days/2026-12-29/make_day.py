import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 29 Dec 08:11 UTC run. One fresh VOD: Agent00 2971414202 '2027 GOALS + ELITE REACTS + COZY WINTER DESKTOP + GAMING'
# (28 Dec 19:01 UTC, ended ~00:45 UTC). Its 'duke' bit is the top 24 h clip (copies 1.2M / 292k within 11 h: farmed,
# kept: 14 Dec data says a farmed moment of the day's event is no handicap). Most other windows are reacts to other
# creators' vlogs (reused content: rejected). 2nd source: Ray's never-used 9 Dec VOD 2954033079 'CAR SHOPPING WITH
# RAKAI AND AGENT' (Ray + Rakai + Agent00 on camera in Agent's van).
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# agentdk = agentw_2110 (VOD @2110-2240) + agentw_2225 from 15 s (@2240-2310), joined (clip 1 is 129.9 s).
# Agent00 (desk, small cam bottom-right x1370-1920 y590-900) calls Duke Dennis three times: Saudi Arabia -> 'I bet. Say
# that.' -> Ethiopia -> 'I bet, say that' -> the Maldives ('an hour flight from there, you might hit all three') ->
# 'I bet, that's perfect, that's a good itinerary'. Slurs @54.2/@58.2/@64.1/@179.1 outside every range.
DK = (0.857, 0.69)
R_DK = [[9.6, 14.0], [32.6, 34.1], [41.4, 45.9], [48.8, 52.8], [90.7, 95.25], [105.3, 108.6], [116.6, 118.8],
        [131.75, 136.6], [138.7, 141.6], [157.9, 161.2], [174.5, 175.95]]
REP_DK = clean('agentdk', R_DK, {45.1: '', 117.7: 'Maldives,'})
P['agent_duke'] = short('agentdk', "Agent00 Proved Duke Dennis Can't Say No 😂 #agent00 #dukedennis #amp #shorts",
    '', R_DK,
    notes=[note(41.5, 'TRIP #1: SAUDI ARABIA', 'yellow', dur=1.6), note(90.8, 'TRIP #2: ETHIOPIA', 'yellow', dur=1.6),
           note(116.7, 'TRIP #3: THE MALDIVES', 'red', dur=1.6)],
    stickers=[],
    fxs=[hold(r[0] + 0.05, *DK, z=2.0) for r in R_DK],
    teaser=[48.8, 50.3], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(49.0, 'what', 0.3), S(158.2, 'funny_laugh_2', 0.3)],
    rep=REP_DK,
    context="Can Duke Dennis say *NO* to Agent00?")
P['fb_duke'] = plain('agentdk', "Agent00 Called Duke Dennis 3 Times to Prove He Never Says No 🤣", R_DK, rep=REP_DK)

# rsw_3420 (Ray 2954033079, 9 Dec, @0:57:00): in Agent00's van. Ray (middle) -> Agent00 (right): 'So you got seven cars,
# right? Why get seven cars you can't drive all at the same time?' -> Agent: 'why have seven games on Steam ...' -> later
# 'We know you have the Ferrari' 'I sold the Ferrari' 'Why?' -> hybrid issues, 'shit the bed after five laps' -> a chip
# in the windshield -> '$7,000 to ship a windshield from Italy in two weeks' -> Rakai (left): 'why you buy the Ferrari
# and the Rolls Royce and then sell it?'. Copies: 18 / 15 / 6 / 2 views.
R_FER = [[1.0, 6.7], [10.2, 15.9], [76.1, 79.4], [79.8, 87.2], [91.5, 96.2], [97.1, 102.1], [105.5, 111.7]]
REP_FER = clean('rsw_3420', R_FER, {98.9: '$7,000', 99.1: ''})
P['agent_ferrari'] = short('rsw_3420', "Agent00's Ferrari Broke After 5 Laps 💀 #agent00 #rayasianboy #rakai #amp #shorts",
    '', R_FER,
    notes=[note(76.2, 'THE FERRARI', 'yellow', dur=1.4), note(98.9, '$7,000 WINDSHIELD', 'red', dur=1.6)],
    stickers=[],
    fxs=[zoomto(98.0, 0.80, 0.50, z=1.5, dur=2.4)],
    teaser=[98.8, 102.0], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(99.0, 'cash_register', 0.3)],
    rep=REP_FER, zoom=1.15,
    context="Ray asks Agent00 about his *7 CARS*")
P['fb_ferrari'] = plain('rsw_3420', "Agent00 Paid $7,000 to Ship a Ferrari Windshield From Italy 💸", R_FER, rep=REP_FER, zoom=1.15)

# agent00_m09 Cinna FaceTime: rendered, then DROPPED in review: in the used ranges Cinna is voice only and the picture
# is Fortnite with a tiny cam (no second person on camera, rule 14). Replaced by the crib prayer.
# rt_m09 (Ray 2962531583 'FINDING TYLIL A CRIB WITH RAKAI', 18 Dec, @4:15:30, end of a 7.3 h stream): Ray (white tee),
# Rakai and Tylil hold hands; a prayer over the new crib, the chat and the holidays -> 'Amen, chat, amen'. Copies: none found.
R_PR = [[4.3, 12.7], [13.3, 18.4], [23.3, 27.0], [36.8, 46.6], [48.7, 54.6]]
P['ray_prayer'] = short('rt_m09', "Ray Ended a 7-Hour Stream With a Prayer 🙏 #rayasianboy #rakai #amp #shorts",
    '', R_PR,
    notes=[note(13.4, 'WATCH OVER THIS CRIB', 'yellow', dur=1.5), note(36.9, 'AND THE CHAT 🙏', 'yellow', dur=1.4),
           note(44.7, 'FINISH THE YEAR STRONG', 'red', dur=1.5)],
    stickers=[],
    fxs=[zoomto(50.5, 0.55, 0.35, z=1.4, dur=2.6)],
    teaser=[51.6, 54.6], music=('chill/wallpaper.mp3', 0.05, 0),
    sfx=[],
    rep=clean('rt_m09', R_PR),
    context="How Ray's crew ended *7 HOURS* live")
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
