import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 25 Dec 08:12 UTC run (Christmas Day). Trending: AMP 7 DAYS OF CHRISTMAS DAY 7 finale = AMP SECRET SANTA (Kai 2967878539
# 'AMP SECRET SANTA BUYING GIFTS FOR FRIENDS DAY 7/7', Agent00 2967876760 'AMP Secret Santa + DAY 7', Fanum 2967891593
# 'BUYING GIFTS FOR AMP DAY 7', all ended ~00:40 UTC 25 Dec). Kai = Santa hat + black/white sweater; Fanum = FANUM varsity
# jacket; Agent00 = locs + blue cap; Duke = black hoodie with orange cross + sunglasses; Chris = red Santa hat + blue/green
# puffer. Chat panels blurred in the source: Kai x1550 w370 h325, Fanum x1530 w390 h330.

def clean(f, ranges, rep=None):
    """captions: drop every bleeped word (swears/slurs) inside the ranges, plus the given fixes (exact word starts)"""
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# YT 11:00 ET - kaicenat_m05 (Kai's VOD @2:15:05; top 24 h clips 'GUN EXPLODES ON KAI' 572 / 'Kai got scared' 211):
# Kai shows his Secret Santa gift, a snow-globe 'Christmas cannon' ('one of the most creative gifts I have ever seen') ->
# holds the button, it shoots sparks and smoke all over the room -> 'Bro, what was that?' -> reads the label: 'Important:
# do not hold for more than 10 seconds or the cannon will self-destruct' (Kai's slur @83.4 is outside every range)
R_CAN = [[2.0, 4.9], [7.0, 10.9], [22.3, 33.0], [62.6, 65.5], [77.3, 82.3]]
REP_CAN = clean('kaicenat_m05', R_CAN)
P['kai_cannon'] = short('kaicenat_m05', "Kai Cenat's Christmas Gift Self-Destructed on AMP Day 7 😳 #kaicenat #amp #shorts",
    '', R_CAN,
    notes=[note(8.0, 'SECRET SANTA GIFT 🎁', 'yellow', dur=1.4), note(78.0, '10 SECONDS?!', 'red', dur=1.4)],
    stickers=[],
    fxs=[],
    teaser=[26.0, 28.8], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(81.8, 'bruh', 0.3)],
    rep=REP_CAN,
    context="Kai Cenat's Secret Santa gift had *ONE RULE*", zoom=1.1)

# YT 15:00 ET - kaicenat_m15 (Kai's VOD @5:10:15, gift circle outside): Duke opens his gift: 'you love to wrestle, right?
# So we got you front row seats' (AEW Dynamite floor seats, ticket on screen @19.7) -> 'you got a letter in there too' ->
# 'Dear Duke, my future group leader ... You always have my vote. Thank you for your service. Yours truly, Agent' ->
# 'I appreciate it, man. Love you, man.'
R_AEW = [[6.7, 13.0], [16.0, 21.4], [28.7, 30.4], [51.7, 64.1], [68.3, 69.9]]
REP_AEW = clean('kaicenat_m15', R_AEW, {63.7: '00.'})
P['duke_aew'] = short('kaicenat_m15', "Agent00 Got Duke Dennis Floor Seats to AEW 🔥 #agent00 #dukedennis #amp #shorts",
    '', R_AEW,
    notes=[note(19.0, 'AEW FLOOR SEATS 🎟️', 'yellow', dur=1.5), note(52.5, 'A LETTER?', 'yellow', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[51.7, 54.0], music=('funny/pixelland.mp3', 0.06, 0),
    sfx=[S(59.0, 'tadaa', 0.25)],
    rep=REP_AEW,
    context="Duke Dennis opened Agent00's *SECRET SANTA* gift", zoom=1.1)

# YT 18:00 ET - fanum_m11 (Fanum's VOD @4:02:40; community clips 'w Christ' 47, 'W gift', 'its still hot too lol'): the
# Secret Santa reveal: 'So who is it?' -> Chris (red Santa hat) -> 'This smells good ... Is that a turkey?' -> 'Is that what
# I think it is? ... only me and Chris go to [the spot]' -> fresh wings -> 'how is this fresh?' (the restaurant name is
# garbled in both transcripts: blanked)
R_WNG = [[13.1, 21.4], [40.6, 44.2], [53.2, 55.0], [58.4, 62.2], [73.0, 77.0], [79.5, 81.3]]
REP_WNG = clean('fanum_m11', R_WNG, {55.5: '', 59.4: '', 61.7: '', 13.7: 'here.', 19.7: 'This', 19.9: 'one!'})
P['fanum_wings'] = short('fanum_m11', "Chris Brought Fanum Wings From Their Spot on AMP Day 7 😭 #fanum #chrisnxtdoor #amp #shorts",
    '', R_WNG,
    notes=[note(18.0, 'IT WAS CHRIS 🎅', 'yellow', dur=1.4), note(54.0, 'NO WAY 🍗', 'yellow', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[17.3, 20.6], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(76.0, 'funny_laugh_2', 0.25)],
    rep=REP_WNG,
    context="Fanum smelled his gift *BEFORE OPENING IT*", zoom=1.1)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_cannon'] = plain('kaicenat_m05', "Kai Cenat's Secret Santa Gift Went Off in His House 💥", R_CAN, rep=REP_CAN, zoom=1.1)
P['fb_aew'] = plain('kaicenat_m15', "Duke Dennis Got a Letter From His Secret Santa Agent00 🥹", R_AEW, rep=REP_AEW, zoom=1.1)
P['fb_wings'] = plain('fanum_m11', "Fanum's Secret Santa Gift Was Hot Wings From Chris 🍗", R_WNG, rep=REP_WNG, zoom=1.1)
# agent00_m08 (Agent00's VOD @3:57:50, same moment as Kai's m12): how to open gifts: 'Do you want everybody to have
# their gifts in front of me one time?' ... 'one item, one item' ... 'you don't gather with your family and watch your pops
# open all his gifts' (the insult @64.6 is cut)
R_ONE = [[28.3, 35.4], [36.6, 64.4]]
P['fb_onebyone'] = plain('agent00_m08', "AMP Argued Over How to Open Christmas Gifts 😤", R_ONE, rep=clean('agent00_m08', R_ONE), zoom=1.1)
# agent00_m13 (Agent00's VOD @4:43:50): 'Dear Davis, you never asked for credit, but you always sacrificed for the group
# ... the glue that holds us together. Kisses, AJ' -> 'You going courtside ... and it's the Mavs' (ticket @63.4)
R_CRT = [[37.1, 45.5], [57.5, 62.8], [65.8, 74.6]]
P['fb_courtside'] = plain('agent00_m13', "Davis Got Courtside Mavs Tickets for Secret Santa 🏀", R_CRT, rep=clean('agent00_m13', R_CRT, {44.0: 'together.', 74.2: '00.'}), zoom=1.1)
# kaicenat_m07 (Kai's VOD @2:43:35): 'this is the actual gift ... he actually did a painting ... chasing Lucille with a cop
# badge and handcuffs, and there's a map on the back'
R_PNT = [[29.8, 33.6], [43.8, 62.6]]
P['fb_painting'] = plain('kaicenat_m07', "Kai Cenat Got a Hand-Painted Secret Santa Gift 🎨", R_PNT, rep=clean('kaicenat_m07', R_PNT), zoom=1.1)
# kaicenat_m02 (Kai's VOD @0:41:40, jewelry store): 'How many people are in the group?' 'Five of us' -> 'Let me get some
# matching watches' -> 'I'm playing too much GTA 6 ... life is not even the same anymore' (whisper: 'each day six')
R_WAT = [[37.0, 45.6], [49.3, 55.8]]
P['fb_watches'] = plain('kaicenat_m02', "Kai Cenat Went Shopping for 5 Matching Watches 💎", R_WAT, rep=clean('kaicenat_m02', R_WAT, {50.5: 'GTA', 50.6: '6.', 54.1: 'GTA', 54.2: '6,', 54.3: ''}), zoom=1.1)
# fanum_m05 (Fanum's VOD @3:14:30, store): 'I go on FaceTime and I see Agent at his destination, Davis ... Chris ... but Duke
# Dennis and Fanum is still at home putting on cologne' -> 'That's disrespectful.'
R_LATE = [[6.1, 21.9], [23.9, 27.0]]
P['fb_late'] = plain('fanum_m05', "Fanum and Duke Dennis Got Called Out for Being Late 👀", R_LATE, rep=clean('fanum_m05', R_LATE, {12.4: 'Agent'}), zoom=1.1)
# agent00_m06 (Agent00's VOD @2:54:15, fire pit): 'This actually reminds me of a very traumatic experience I had in the
# Arctic ... in the military' -> 'Thank you for your service' -> 'summer camp, I was by the fire and I got asthma'
R_ARC = [[28.4, 41.4], [45.4, 53.2]]
P['fb_arctic'] = plain('agent00_m06', "AMP Lit the Fire Pit and Got Arctic Flashbacks 😂", R_ARC, rep=clean('agent00_m06', R_ARC, {30.9: 'Davis.', 41.2: ''}), zoom=1.1)
# kaicenat_m03 (Kai's VOD @1:20:20, in the car): 'Yo, I need a big favor' -> 'Did you take a shower? ... you gonna have
# the cameraman stink allegations, bro' -> 'so are you about to take off the shirt?' 'I'm gonna just wear the jacket'
R_STK = [[39.2, 42.7], [48.7, 53.5], [58.3, 62.6], [71.0, 77.6]]
P['fb_stink'] = plain('kaicenat_m03', "Kai Cenat Gave His Cameraman Stink Allegations 💀", R_STK, rep=clean('kaicenat_m03', R_STK, {58.7: '', 59.0: '', 59.3: 'the'}), zoom=1.1)
save(P)
