import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 26 Dec 08:12 UTC run (day after Christmas). AMP 7 Days is over. Freshest stream: Agent00 2968767792 'GOOD OL' DESKTOP +
# AMP 7 DAYS OVER + HAPPY HOLIDAYS + LAST WEEK OF 2026' (25 Dec 21:33 UTC, 5.4 h, ended ~02:57 UTC 26 Dec): Agent00 at his
# desk reads his Agency mods' Christmas-list slides (Google Slides screen share), cam bottom-left (FACE ~0.184,0.71) on most
# slides, bottom-right on Kay's slide (~0.825,0.64). Chat panel blurred in the source: x1440 w480 h560. Slur-dense stream:
# every range keeps the n-word out (checked with a faster-whisper re-pass on m09).
FL = (0.184, 0.71); FR = (0.825, 0.64)

def clean(f, ranges, rep=None):
    """captions: drop every bleeped word (swears/slurs) inside the ranges, plus the given fixes (exact word starts)"""
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# YT 11:00 ET - agent00_m09 (@1:43:00, laugh 10.0 = the stream's top laugh spike): 'last but definitely least, Pop' ->
# slide: 'Hey man, lemme get $30 for some lunch. Love you gang' -> Pop types live: 'Hollon i forgot doordash got a service
# fee, make that $35. And a house.' -> 'he just added this slide, gang, this was not here' (slurs @53.8, @67.5 cut out)
R_LUN = [[46.5, 48.6], [56.2, 57.3], [58.8, 64.9], [68.4, 74.3], [74.9, 76.5]]
REP_LUN = clean('agent00_m09', R_LUN, {42.6: 'Pop.', 63.1: '', 63.6: 'and', 64.2: 'a', 64.3: 'house.', 61.1: '$35'})
P['agent_lunch'] = short('agent00_m09', "Agent00's Mod Asked Him for $30 Lunch Money on Stream 💀 #agent00 #amp #shorts",
    '', R_LUN,
    notes=[note(47.0, "'$30 FOR SOME LUNCH' 🍔", 'yellow', dur=1.5), note(63.4, 'AND A HOUSE?!', 'red', dur=1.3)],
    stickers=[],
    fxs=[hold(70.0, *FL, z=2.0)],
    teaser=[70.0, 72.3], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(64.4, 'bruh', 0.3)],
    rep=REP_LUN,
    context="Agent00's mod asked for *$30 LUNCH MONEY*")

# YT 15:00 ET - agent00_m03 (@0:44:35, laugh 8.1): a mod's list: 'Your highness?' -> 'A Toyota Prius plus 150k in the
# trunk' -> 'a horse' -> 'Cessna 172' -> Googles it (Cessna page on screen @47) -> 'Is that a car? It's a plane, man. I'm
# not buying you a plane, bro.' (YouTube video playback starts @80: kept out)
R_PLN = [[3.2, 6.2], [12.2, 17.5], [27.6, 28.4], [37.7, 39.6], [42.5, 46.9], [46.9, 53.1]]
REP_PLN = clean('agent00_m03', R_PLN)
P['agent_plane'] = short('agent00_m03', "Agent00's Mod Asked Him for a Cessna 172 for Christmas 😳 #agent00 #amp #shorts",
    '', R_PLN,
    notes=[note(15.9, '$150K IN THE TRUNK', 'yellow', dur=1.4), note(38.2, 'CESSNA 172?', 'yellow', dur=1.3)],
    stickers=[],
    fxs=[hold(4.0, *FL, z=2.0), hold(44.0, *FL, z=2.0)],
    teaser=[47.1, 51.4], music=('funny/pixelland.mp3', 0.06, 0),
    sfx=[S(48.3, 'what', 0.3)],
    rep=REP_PLN,
    context="Agent00's mod asked for a *CESSNA 172*")

# YT 18:00 ET - agent00_m00 (@0:17:10): Kay's list: iPhone Duo, Surface laptop, Coach bag, KitchenAid stand mixer -> 'I
# have to find out what that is' -> 'it's a washer?' -> 'we're gonna get you a whisk, it's the same thing but it's $2' ->
# Ninja Creami: 'the things that make ice cream! That actually is a fire gift idea' (slur @3.1 is outside every range)
R_WSK = [[13.0, 18.4], [19.5, 23.6], [28.2, 31.4], [35.5, 37.4], [47.3, 52.5], [59.7, 61.9], [67.0, 70.9]]
REP_WSK = clean('agent00_m00', R_WSK, {13.8: 'Kay.', 19.7: 'Erin', 36.2: '', 36.4: ''})
P['agent_whisk'] = short('agent00_m00', "Agent00 Googled Every Gift on Kay's Christmas List 😂 #agent00 #amp #shorts",
    '', R_WSK,
    notes=[note(22.5, 'KITCHENAID MIXER', 'yellow', dur=1.3), note(48.2, 'A $2 WHISK', 'red', dur=1.3)],
    stickers=[],
    fxs=[hold(50.5, *FR, z=2.0), hold(60.5, *FR, z=2.0)],
    teaser=[50.1, 52.5], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(52.0, 'ba_dum_tss', 0.25)],
    rep=REP_WSK,
    context="Agent00 Googled every gift on *KAY'S LIST*")

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_lunch'] = plain('agent00_m09', "Agent00's Mod Kept Adding to His $30 Lunch Request 🍔", R_LUN, rep=REP_LUN)
P['fb_plane'] = plain('agent00_m03', "Agent00 Said No to a Cessna 172 for Christmas 😤", R_PLN, rep=REP_PLN)
P['fb_whisk'] = plain('agent00_m00', "Agent00 Offered Kay a $2 Whisk Instead of a KitchenAid 🎄", R_WSK, rep=REP_WSK)
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
