import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 30 Dec 08:12 UTC run. NO new stream since 28 Dec (Kai/Speed/Fanum/Agent/Ray/Chris offline; top 24 h clips <= 43 views).
# Every Kai/Speed/AMP VOD of the last 3 weeks is at >= 3 claims except Chris' cam of AMP 7 Days DAY 2 (group therapy),
# VOD 2963601026 (20 Dec, 0 claims): the same production feed as Kai/Agent/Fanum day 2, but these bits were never
# posted (checked against the 13 posted day-2 windows: Kai t = Chris t + 720 s). Chat panel: therapy room top-right
# (x1400 w520 h345, blurw.sh), hallway ranking game bottom-right (x1530 y760 w390 h320, blurxy.sh).
# Multi-cam production: no hold() framing (the cut changes cams), zoom 1.0.
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# cdw_6430 (Chris VOD @1:47:10): hallway ranking game, the therapist reads 'Who's the biggest glazer?' -> 'Glazer with
# the Z ... Glazer Zero' -> Agent00 (blue cap) on spot #1: 'I'm not the biggest' x4 -> 'Come on' / 'That's true' ->
# 'Tell me about your story with LeBron' -> 'one time I met LeBron...' -> 'That's not a glaze, that's just a crazy
# story. You actually glazed LeBron. Go ahead, my boy.' Swear @23.8 and slur @44.6 outside every range.
R_GL = [[15.3, 17.7], [19.3, 21.5], [21.9, 23.6], [25.8, 32.4], [46.0, 49.7], [63.4, 72.9]]
REP_GL = clean('cdw_6430', R_GL, {20.8: 'Zero.', 20.5: 'Glazer'})
P['amp_glazer'] = short('cdw_6430', "AMP Called Agent00 the Biggest Glazer 💀 #agent00 #amp #kaicenat #shorts",
    '', R_GL,
    notes=[note(15.4, 'BIGGEST GLAZER?', 'yellow', dur=1.5), note(65.6, 'THE LEBRON STORY', 'red', dur=1.5)],
    stickers=[],
    fxs=[],
    teaser=[26.0, 28.9], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(71.2, 'funny_laugh_2', 0.3)],
    rep=REP_GL,
    context="AMP votes who's the *BIGGEST GLAZER*")

# cdw_3620 (Chris VOD @1:00:20, therapy room): 'Do you have other stories, moments that got under your skin?' -> Chris
# (brown sweater, talking stick): fans think me and Davis are the same people ... 'yo Davis, Davis, Davis' ... 'I have
# a beard, I'm bald. He doesn't have a beard, he has hair' -> therapist: 'Oh, you're African' -> 'What do you think I
# was?'. Swear 'fuck it' @23.9 cut out.
R_CD = [[0.0, 4.0], [9.2, 18.7], [25.9, 36.2], [38.4, 40.3], [43.6, 49.4]]
REP_CD = clean('cdw_3620', R_CD, {12.9: 'AMP.', 13.0: ''})
P['chris_davis'] = short('cdw_3620', "Chris Is Tired of Being Called Davis 😂 #chrisnxtdoor #davis #amp #shorts",
    '', R_CD,
    notes=[note(30.1, '"YO DAVIS!"', 'yellow', dur=1.4), note(35.2, 'BEARD + BALD', 'red', dur=1.4)],
    stickers=[],
    fxs=[],
    teaser=[47.2, 49.4], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(48.6, 'what', 0.3)],
    rep=REP_CD,
    context="Why do fans keep calling Chris *DAVIS?*")

# chrisnxtdoor_m09 (Chris VOD @1:18:20, therapy room): therapist: 'What is something another member did for you behind
# the scenes that meant a lot?' -> 'Davis had ordered Jamaican food and he got me a plate, and it meant so much to me
# ... he didn't have to do that' -> Chris: 'similar situation ... when I came over your house in New York, you and your
# family fed me, and that meant a lot too'. Speaker of the first answer not named (feed cuts between cams).
R_PL = [[9.9, 19.1], [40.3, 48.7], [52.2, 57.4], [72.2, 81.0]]
REP_PL = clean('chrisnxtdoor_m09', R_PL)
P['amp_plate'] = short('chrisnxtdoor_m09', "Davis Got His AMP Brother a Plate 🥹 #davis #amp #kaicenat #shorts",
    '', R_PL,
    notes=[note(42.5, 'JAMAICAN FOOD', 'yellow', dur=1.5), note(74.3, '"YOUR FAMILY FED ME"', 'yellow', dur=1.5)],
    stickers=[],
    fxs=[],
    teaser=[45.6, 48.7], music=('chill/wallpaper.mp3', 0.05, 0),
    sfx=[],
    rep=REP_PL,
    context="What Davis did *BEHIND THE SCENES*")
exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
