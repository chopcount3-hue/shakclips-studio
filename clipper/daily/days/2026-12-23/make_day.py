import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 23 Dec 08:13 UTC run. Trending: AMP 7 DAYS OF CHRISTMAS DAY 5 'BUYING MY VIEWERS GIFTS' (Kai 2966107028, Fanum
# 2966134429; VODs ended ~01:40 UTC 23 Dec) + Ray 2966362135 'SECRET SANTA AND LIE DETECTOR' (ended ~04:50 UTC).
# Fanum = braids + black tee with a Biggie print. Chat panels blurred in the source clips: Kai x1640 w280 h200,
# Fanum x1540 w380 h260, Ray x1550 w370 h270 (blurw.sh).

def clean(f, ranges, rep=None):
    """captions: drop every bleeped word (swears/slurs) inside the ranges, plus the given fixes (exact word starts)"""
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# YT 11:00 ET - fanum_m10 (Fanum's VOD @3:27:20): AMP's group-leader vote: 'Back to back ties, the election is
# canceled ... So who stays in power?' 'He's out. He's power hungry.' 'I got election fraud on God' -> the winner jumps,
# the room chants -> Fanum: 'He's a [bleep] dictator' x3, 'He's corrupted. I don't want him here.' (slur @10.2 cut)
R_DIC = [[4.6, 9.2], [16.0, 16.98], [18.8, 21.1], [23.4, 25.5], [40.0, 45.0], [76.9, 85.6]]
REP_DIC = clean('fanum_m10', R_DIC + [[79.0, 83.5]], {24.94: 'God.', 25.76: ''})
P['fanum_dictator'] = short('fanum_m10', "Fanum Called Election Fraud on AMP Day 5 💀 #fanum #kaicenat #amp #shorts",
    '', R_DIC,
    notes=[note(5.0, '2ND TIE 🗳️', 'yellow', dur=1.3), note(40.5, 'NEW LEADER 👑', 'yellow', dur=1.4), note(77.3, 'DICTATOR?!', 'red', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[79.0, 83.5], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(83.4, 'bruh')],
    rep=REP_DIC,
    context="Fanum vs AMP's group leader vote: *2 TIES*", zoom=1.15)

# YT 15:00 ET - fanumw_7230 (Fanum's VOD @2:00:30, Walmart): Fanum knocks a display over: 'Oh, my bad, dog. Sorry, bro.
# It was a genuine accident' 'Chat, it was an accident' -> 'That's on me. Appreciate that' -> Kai: 'You break it, you
# buy it?' Fanum: 'I didn't break, I just tumbled over.' -> 'Just knocking shit over.'
R_WAL = [[10.8, 14.1], [16.3, 19.7], [26.3, 30.4], [74.3, 76.0], [86.9, 87.8], [95.3, 99.2], [113.9, 115.0]]
REP_WAL = clean('fanumw_7230', R_WAL, {75.88: '', 95.92: 'break', 96.4: 'it,', 96.54: 'you buy it?', 98.74: '', 99.08: ''})
P['fanum_walmart'] = short('fanumw_7230', "Fanum Knocked Over a Walmart Display on AMP Day 5 😳 #fanum #kaicenat #amp #shorts",
    '', R_WAL,
    notes=[note(11.2, 'OOPS 💥', 'red', dur=1.2), note(95.5, 'KAI CENAT:', 'yellow', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[95.3, 98.3], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(98.3, 'wah_wah_wah', 0.25)],
    rep=REP_WAL,
    context="Fanum knocked over a *WALMART DISPLAY*", zoom=1.15)

# YT 18:00 ET - rayasianboy_m05 (Ray's VOD @2:30:45, lie detector with an examiner): 'you can pick AMP over us, yeah'
# 'Yes.' 'Truthful.' -> 'Do you think Nike is better than Adidas?' '[bleep] no.' 'Truthful.' -> 'Do you think you
# could beat Neon in a boxing match?' 'Yes.' ... 'That's a lie.' (ends before the couch cutaway at 79 s)
R_LIE = [[10.75, 13.3], [18.4, 19.3], [24.5, 27.6], [34.6, 35.4], [61.2, 66.3], [69.5, 71.0]]
REP_LIE = clean('rayasianboy_m05', R_LIE + [[68.6, 71.0]], {10.82: 'Oh,', 64.49: 'boxing', 64.65: '', 64.79: 'match?'})
P['ray_lie'] = short('rayasianboy_m05', "Ray Answered 3 Questions on a Lie Detector 😂 #rayasianboy #amp #shorts",
    '', R_LIE,
    notes=[note(18.5, 'TRUTHFUL ✅', 'yellow', dur=0.8), note(61.4, 'QUESTION 3', 'yellow', dur=1.2), note(69.6, 'LIE ❌', 'red', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[68.6, 71.0], music=('funny/pixelland.mp3', 0.06, 0),
    sfx=[S(70.4, 'funny_laugh_2', 0.25)],
    rep=REP_LIE,
    context="Ray's *LIE DETECTOR* test about Neon", zoom=1.1)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_dictator'] = plain('fanum_m10', "Fanum Said AMP's Group Leader Vote Was Rigged 💀", R_DIC, rep=REP_DIC, zoom=1.15)
P['fb_walmart'] = plain('fanumw_7230', "Fanum Knocked Over a Walmart Display 😳", R_WAL, rep=REP_WAL, zoom=1.15)
P['fb_lie'] = plain('rayasianboy_m05', "Ray Took a Lie Detector Test About Neon 😂", R_LIE, rep=REP_LIE, zoom=1.1)
# kaiw_14350 (Kai's VOD @3:59:10, right after the vote): 'It was a dictatorship' x3 -> 'That means you voted for Chris?'
# 'Are you serious?' 'I voted for Duke' ... 'I voted for Duke and then I voted for Chris' 'I could give Chris a chance'
R_VOT = [[9.3, 14.05], [73.6, 90.0]]
P['fb_voted'] = plain('kaiw_14350', "AMP Found Out Who Voted for Chris 👀", R_VOT, rep=clean('kaiw_14350', R_VOT))
# fanum_m02 (Fanum's VOD @0:22:40): 'today we'll be raffling off Kai's Lamborghini for a day or mine for a day ... spam
# red for the red Lamborghini and purple for the purple Lamborghini' (cops rant after 56 s cut)
R_LAM = [[35.7, 56.0]]
P['fb_lambo'] = plain('fanum_m02', "Fanum Raffled Off a Day in Kai Cenat's Lamborghini 🏎️", R_LAM, rep=clean('fanum_m02', R_LAM))
# kaicenat_m00 (Kai's VOD @0:21:15): YouTube-chat giveaway: 'type in me' -> 'the winner of this Nintendo Switch goes to
# Billy Brown ... everybody say W Billy'
R_SWI = [[22.8, 27.2], [32.5, 59.5]]
P['fb_switch'] = plain('kaicenat_m00', "Kai Cenat Gave Away a Nintendo Switch to Chat 🎮", R_SWI, rep=clean('kaicenat_m00', R_SWI, {51.74: 'god'}))
# kaicenat_m06 (Kai's VOD @1:27:10, AMP basketball): Fanum hits the floor guarding (chat: 'THIS YOUR COMP LMFAO')
R_FLO = [[44.0, 68.0]]
P['fb_floor'] = plain('kaicenat_m06', "Fanum Hit the Floor in AMP's Christmas Basketball Game 🤯", R_FLO, rep=clean('kaicenat_m06', R_FLO))
# fanum_m01 (Fanum's VOD @0:13:45, gifts for viewers): 'A Lambo truck, a Cybertruck, and an extra car' 'you're violent,
# bro' 'that's not crazy, that's insane ... you give people a gift, you don't ask' (slurs @49.7/@57.2 cut)
R_WIS = [[51.7, 56.9], [58.85, 61.7], [62.8, 78.3]]
P['fb_wishlist'] = plain('fanum_m01', "Fanum Got Asked for a Lambo Truck AND a Cybertruck 😭", R_WIS, rep=clean('fanum_m01', R_WIS, {54.45: 'Lambo', 72.91: '', 73.09: '', 73.29: '', 73.47: '', 75.81: 'subs', 75.51: ''}))
# kaiw_11070 (Kai's VOD @3:04:30, in the van): 'Oh, I completely forgot! Got two pictures' ... 'this is the most patient
# person alive' 'What's your name?' 'Noah.' 'Noah, have a beautiful day, bro.'
R_PAT = [[3.3, 27.3]]
P['fb_patient'] = plain('kaiw_11070', "Kai Cenat Forgot a Fan Was Waiting for a Picture 😳", R_PAT, rep=clean('kaiw_11070', R_PAT))
# kaicenat_m07 (Kai's VOD @1:29:20, basketball): 'Yo, Davis, I really need you to lock in' x4 ... 'Shoot it!'
R_LCK = [[15.4, 31.8], [35.4, 36.2]]
P['fb_lockin'] = plain('kaicenat_m07', "Kai Cenat Begged Davis to Lock In 🏀", R_LCK, rep=clean('kaicenat_m07', R_LCK))
save(P)
