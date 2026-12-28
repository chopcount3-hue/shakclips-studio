import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
import os
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 28 Dec 08:12 UTC run. 3rd day with NO new stream (Kai/Speed/Fanum/Agent/Ray/Chris offline; top 24 h clips <= 91 views).
# variety_check blocks every recent VOD (3+ claims), so all moments come from Ray's NEVER-USED early-December VODs
# (Ray = breakout name: lambo 24k, celery 10.7k; ray_ai 118/h at 9 h yesterday) with Rakai / a caller as the second person.
def clean(f, ranges, rep=None):
    out = {}
    for w in words(f):
        if SWEAR.match(w['w'].strip(" ,.!?'\"")) and any(a <= w['s'] < b for a, b in ranges): out[round(w['s'], 1)] = ''
    for s, v in (rep or {}).items(): out[round(s, 1)] = v
    return out

# rf_m07 (Ray 2951552817 'BUYING FURNITURE FOR THE NEW CRIB WITH RAKAI', 7 Dec, @2:26:20, laugh 2.4): outside the store,
# Ray (red onesie) + a friend in a Santa suit give Rakai a wrapped present 'the elves made': a painted portrait of him.
# Rakai: 'I appreciate the gift bro but that's not me' -> 'Why the teeth? Why the teeth?' (slur @79.1 cut, swear @54.3 cut).
# Copies: none of this moment ('Ray's Christmas Gift from Rakai' 10.6k is the reverse gift).
R_SAN = [[2.2, 5.4], [24.4, 27.2], [29.5, 33.6], [48.6, 53.5], [55.3, 58.7], [67.8, 70.2], [76.7, 78.6]]
REP_SAN = clean('rf_m07', R_SAN, {32.6: 'naughty', 33.4: 'naughty'})
P['ray_santa'] = short('rf_m07', "Ray Told Rakai the Elves Made His Gift 😂 #rayasianboy #rakai #amp #shorts",
    '', R_SAN,
    notes=[note(49.5, 'THE GIFT 🎁', 'yellow', dur=1.4), note(68.0, "'THAT'S NOT ME'", 'red', dur=1.4)],
    stickers=[],
    fxs=[],
    teaser=[76.7, 78.6], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(77.0, 'funny_laugh_2', 0.3)],
    rep=REP_SAN, zoom=1.15,
    context="Ray's 'elves' made Rakai a *CHRISTMAS GIFT*")
P['fb_santa'] = plain('rf_m07', "Rakai Got a Christmas Painting of Himself From Ray 😂", R_SAN, rep=REP_SAN, zoom=1.15)

# ro_m12 (Ray 2950428392, 5 Dec, @3:24:00, laugh 3.2): Rakai: 'I'm 18 now' -> he did the DMV test -> 'what car you think my
# first car?' -> Ray: 'I see you in a small car ... a smart car' -> Googles smart cars on stream -> 'wait, they actually sell
# these? how much? it's like 10k'. (Weeks later Rakai bought a Lambo: his Lambo Shorts run 0.4-8.8M.) Copies: 6.1k.
R_SMT = [[7.9, 9.6], [20.4, 24.7], [37.4, 39.3], [41.6, 47.2], [59.9, 63.8], [66.5, 68.8], [70.8, 76.0]]
REP_SMT = clean('ro_m12', R_SMT, {37.6: 'should', 39.8: '', 40.1: '', 23.0: 'DMV.', 23.9: 'DMV?'})
P['ray_smart'] = short('ro_m12', "Rakai Turned 18 and Ray Picked Him a Smart Car 💀 #rayasianboy #rakai #amp #shorts",
    '', R_SMT,
    notes=[note(42.5, 'A SMART CAR 🚗', 'yellow', dur=1.4), note(74.3, '$10K?', 'red', dur=1.3)],
    stickers=[],
    fxs=[],
    teaser=[42.6, 45.4], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(43.3, 'bruh', 0.3)],
    rep=REP_SMT, zoom=1.15,
    context="Rakai is 18 and needs a *FIRST CAR*")
P['fb_smart'] = plain('ro_m12', "Rakai Turned 18 and Ray Picked Him a Smart Car 💀", R_SMT, rep=REP_SMT, zoom=1.15)

# rq_m08 (Ray 2956053949 'RQG CONTROVERSIAL HOT TAKES' hotline stream, 11 Dec, @1:50:00, chat 'WW AUNTIE'): a caller who
# sounds like a kid: 'I'm from the Bronx ... I'm 50' -> she watches Ray and Kai -> 'I thought you 16' -> 'my son's 26' ->
# 'you might be the oldest fan' -> her husband: 'why are you watching these kids?' 'I don't care, they make me laugh'.
# The phone widget (caller avatar) and the chat panel are blurred in the source. Copies: 2k, 144, 118.
RQ = (0.42, 0.70)
R_AUN = [[0.0, 6.0], [9.6, 13.6], [19.6, 22.9], [29.3, 32.6], [37.3, 41.2], [43.9, 45.3], [66.3, 72.6]]
REP_AUN = clean('rq_m08', R_AUN, {26.9: '', 27.1: 'block.', 43.3: "I'm", 43.6: 'done.', 44.6: 'oldest', 44.8: 'fan,', 54.0: '', 64.4: ''})
P['ray_auntie'] = short('rq_m08', "Ray Thought His 50-Year-Old Caller Was 16 😳 #rayasianboy #kaicenat #amp #shorts",
    '', R_AUN,
    notes=[note(11.0, "SHE'S 50", 'yellow', dur=1.4), note(40.2, "HER SON IS 26", 'red', dur=1.3)],
    stickers=[],
    fxs=[hold(11.0, *RQ, z=1.7), hold(40.0, *RQ, z=1.7)],
    teaser=[39.6, 41.2], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(40.4, 'what', 0.3)],
    rep=REP_AUN,
    context="Ray's hotline caller sounds like a *KID*")
P['fb_auntie'] = plain('rq_m08', "Ray Thought His 50-Year-Old Caller Was 16 😳", R_AUN, rep=REP_AUN)

exec(open('/home/claude/gtaday/make_fb.py').read()) if os.path.exists('/home/claude/gtaday/make_fb.py') else None
save(P)
