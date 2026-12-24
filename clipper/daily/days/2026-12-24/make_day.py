import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 24 Dec 08:12 UTC run (Christmas Eve). Trending: AMP 7 DAYS OF CHRISTMAS DAY 6 'THROWING THE BIGGEST CHRISTMAS PARTY
# EVER' (Kai 2967135881), Agent00 2967133750 'AMP HOLIDAY PARTY 2026', Fanum 2967148618 'i got a REAL job' (all ended
# ~03:30 UTC 24 Dec). Kai = Santa hat + black Christmas sweater; Davis = navy dress uniform ('Dictator Davis');
# Agent00 = locs + black cap. Chat panels blurred in the source clips: Kai x1650 w270 h195, Agent x1440 w480 h295.

def clean(f, ranges, rep=None):
    """captions: drop every bleeped word (swears/slurs) inside the ranges, plus the given fixes (exact word starts)"""
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# YT 11:00 ET - kaiw_5120 (Kai's VOD @1:25:20; the day's top 24 h clip 'he not lil uzi vert' @5162): Kai is handing out
# party invites and begs the lit-up Christmas tree: 'Please allow me to find some people to bring to this party ... I
# need help' -> a stranger walks up -> 'I'm 21.' '21, we got a party going out tonight at 8pm' -> 'Damn, it's that easy!'
# x3 -> 'you might have leaked the paper' 'I did?' (Kai's slur @54.2 is outside every range)
R_TREE = [[34.4, 41.35], [42.35, 44.2], [48.85, 50.9], [52.1, 53.2], [58.7, 66.0], [67.85, 72.45], [73.1, 76.0]]
REP_TREE = clean('kaiw_5120', R_TREE, {63.14: '', 63.34: ''})
P['kai_tree'] = short('kaiw_5120', "Kai Cenat Prayed to a Christmas Tree on AMP Day 6 😳 #kaicenat #amp #shorts",
    '', R_TREE,
    notes=[note(34.6, 'PLEASE 🙏', 'yellow', dur=1.2), note(52.2, 'A GUEST?! 🎄', 'yellow', dur=1.0), note(69.3, 'THAT EASY?!', 'red', dur=1.3)],
    stickers=[],
    fxs=[],
    teaser=[69.15, 72.45], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(72.0, 'tadaa', 0.25)],
    rep=REP_TREE,
    context="Kai Cenat needs *PARTY GUESTS* for tonight", zoom=1.15)

# YT 15:00 ET - agent00_m05 (Agent00's VOD @1:28:55, Kroger run; community clip 'humbling dictator davis'): Davis gets on
# the cart: 'You sure about this?' 'I am positive.' -> he hits the floor: 'Oh, my [bleep] shins!' -> 'My tooth, is it
# chipped?' 'No.' 'Good, thank God.'
R_CART = [[47.6, 58.3], [69.9, 76.8], [82.6, 83.6]]
REP_CART = clean('agent00_m05', R_CART)
P['davis_cart'] = short('agent00_m05', "Agent00 Let Davis Ride a Shopping Cart 💀 #agent00 #amp #kaicenat #shorts",
    '', R_CART,
    notes=[note(51.5, 'POSITIVE? 🛒', 'yellow', dur=1.4), note(70.5, 'TOOTH CHECK 🦷', 'yellow', dur=1.4)],
    stickers=[],
    fxs=[],
    teaser=[55.7, 58.2], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(55.0, 'bruh', 0.3)],
    rep=REP_CART,
    context="Davis was *POSITIVE* he could ride it", zoom=1.1)

# YT 18:00 ET - kaicenat_m07 (Kai's VOD @1:49:00, community clips 'Duke former job' / 'Soldier says he served with
# Duke'): a soldier in uniform: 'I just got off work, I heard you was having a party' 'Thank you for your service,
# brother' x2 -> 'You know Duke Dennis? He was in the Army too' 'Yeah, that was back like World War II' 'I didn't know.'
# 'Listen, I was there.'
R_SOL = [[35.4, 42.7], [44.35, 52.5]]
REP_SOL = clean('kaicenat_m07', R_SOL, {36.67: 'off', 36.83: 'work.'})
P['kai_soldier'] = short('kaicenat_m07', "Kai Cenat Asked a Soldier About Duke Dennis on Day 6 😂 #kaicenat #dukedennis #amp #shorts",
    '', R_SOL,
    notes=[note(38.1, 'REAL SOLDIER', 'yellow', dur=1.4), note(44.5, 'DUKE DENNIS?', 'yellow', dur=1.3)],
    stickers=[],
    fxs=[],
    teaser=[47.7, 52.45], music=('funny/pixelland.mp3', 0.06, 0),
    sfx=[S(52.3, 'funny_laugh_2', 0.25)],
    rep=REP_SOL,
    context="Kai Cenat is *INVITING STRANGERS* to his party", zoom=1.15)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_tree'] = plain('kaiw_5120', "Kai Cenat Prayed to a Christmas Tree for Party Guests 😳", R_TREE, rep=REP_TREE, zoom=1.15)
P['fb_cart'] = plain('agent00_m05', "Davis Tried to Ride a Shopping Cart at Kroger 💀", R_CART, rep=REP_CART, zoom=1.1)
P['fb_soldier'] = plain('kaicenat_m07', "Kai Cenat Told a Soldier About Duke Dennis' Army Days 🤣", R_SOL, rep=REP_SOL, zoom=1.15)
# kaicenat_m04 (Kai's VOD @1:12:40, street, before the restaurant with kids): 'Send out some invitations for my party'
# 'Oh, you want to come?' 'I mean, if you're inviting us ... I didn't know if it's an exclusive thing' ... 'I'm Matthew'
R_INV = [[0.8, 29.6]]
P['fb_invite'] = plain('kaicenat_m04', "Kai Cenat Invited a Stranger Named Matthew to AMP's Party 🎄", R_INV, rep=clean('kaicenat_m04', R_INV), zoom=1.15)
# kaicenat_m02 (Kai's VOD @0:46:20, in the car on a call about where to hand out flyers): 'they say you know the spots'
# -> 'Walmart's a good way' -> 'McDonald's, because people gonna be hungry' -> Kai: 'get off my phone, he talking about
# going to McDonald's to promote a party'
R_MCD = [[34.7, 41.0], [46.3, 62.0], [64.8, 75.5]]
P['fb_mcd'] = plain('kaicenat_m02', "Kai Cenat Was Told to Promote His Party at McDonald's 🍟", R_MCD, rep=clean('kaicenat_m02', R_MCD), zoom=1.1)
# fanum_m00 (Fanum's VOD @0:07:20, in a SECURITY jacket): party rules: free entry, fellas $10, a child doing the most at
# the gate $25, parking $500 ('you might as well just come in an Uber') (slur @32.4 cut; chat panel + in-room chat TV blurred)
R_RUL = [[17.0, 24.6], [28.3, 30.2], [35.3, 45.2], [57.7, 65.3], [67.3, 88.6]]
P['fb_rules'] = plain('fanum_m00', "Fanum Made Parking $500 at AMP's Christmas Party 💸", R_RUL, rep=clean('fanum_m00', R_RUL), zoom=1.1)
# fanum_m13 (Fanum's VOD @4:04:35, outside the party with a nerf blaster): 'who searched you?' 'What's your name?' 'I
# don't know.' 'You don't know your name?' ... 'I'm head of security right here, man.'
R_SEC = [[0.7, 24.4]]
P['fb_security'] = plain('fanum_m13', "Fanum Was Head of Security at AMP's Party 🚨", R_SEC, rep=clean('fanum_m13', R_SEC), zoom=1.1)
# agent00_m12 (Agent00's VOD @5:05:30): 'today we helped put together a party in two hours under your discretion ...
# All hands to the Leader Davis ... come enjoy the party, put down your badge'
R_BAD = [[14.3, 37.4]]
P['fb_badge'] = plain('agent00_m12', "AMP Asked Dictator Davis to Put Down His Badge 👀", R_BAD, rep=clean('agent00_m12', R_BAD, {23.42: 'the', 23.52: 'Leader'}), zoom=1.1)
# agent00_m03 (Agent00's VOD @0:34:25): Davis serves food: 'my food is almost prepped and ready to go' 'Are these
# empanadas?' 'Yes.' -> 'Just like any other dictator, you like to starve your people!' 'Damn! Can I have another one?'
R_EMP = [[56.6, 64.0], [75.9, 81.5]]
P['fb_empanada'] = plain('agent00_m03', "Davis Got Called a Dictator Over Empanadas 😭", R_EMP, rep=clean('agent00_m03', R_EMP), zoom=1.1)
# agent00_m04 (Agent00's VOD @0:49:35, outside): 'My bad, Supreme Leader. Had to make sure the compound is secured' 'Are you
# shooting at my civilians?' ... 'Supreme leader, sir' (slurs @22.5/@23.7 cut, garbled 39.6-42 cut)
R_SUP = [[24.6, 39.4], [43.3, 45.3]]
P['fb_supreme'] = plain('agent00_m04', "Davis Became AMP's Supreme Leader on Day 6 🫡", R_SUP, rep=clean('agent00_m04', R_SUP), zoom=1.1)
save(P)
