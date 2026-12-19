import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 19 Dec 08:13 UTC run. YouTube 11:00 ET (the day's only new Short; kai_pray + amp_duke are the other two uploads).
# rayasianboy_m07 (Ray's VOD 2962531583 'FINDING TYLIL A CRIB WITH RAKAI', 18 Dec @2:52:20; Ray's top 24 h clip
# 'Ray x rakai x tylil'): Rakai drives his Lambo in circles in a parking lot, Ray begs 'let me out, please', Rakai:
# 'why you opening a car while I'm driving?', Ray gets out: 'Rakai cannot drive... I almost got killed, we almost dead'.
# Slurs at 50.5 / 60.3 / 63.8 / 65.1 and 'get my gun' at 32.8 are outside every range; 'fucking' 74.3 bleeped + dropped.
RANGES_LAMBO = [[2.8, 4.5], [11.9, 16.3], [16.4, 18.4], [18.9, 21.1], [24.2, 27.4], [67.0, 69.0], [72.9, 75.6], [83.1, 86.4]]
REP_LAMBO = {68.1: 'Rakai', 72.9: '', 73.0: '', 73.3: 'Rakai', 74.3: ''}
P['ray_lambo'] = short('rayasianboy_m07', "Ray Begged Rakai to Let Him Out of the Lambo 😬 #rayasianboy #rakai #amp #shorts",
    '', RANGES_LAMBO,
    notes=[note(13.3, 'WHILE DRIVING 🚗', 'yellow', dur=1.3), note(68.2, 'RAKAI 🚗', 'red', dur=1.0)],
    stickers=[emo(85.0, '😬', BR)],
    fxs=[zoomto(84.0, 0.5, 0.45, z=1.3, dur=2.4)],
    teaser=[0.0, 2.0], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(83.6, 'oh_no', 0.3)],
    rep=REP_LAMBO, context="Ray rode with Rakai in his *LAMBO*", zoom=1.2)
# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_ray_lambo'] = plain('rayasianboy_m07', "Ray Begged Rakai to Let Him Out of the Lambo 😬",
    [[0.0, 4.5], [11.9, 21.1], [24.2, 27.4], [67.0, 69.0], [72.9, 75.6], [83.1, 86.4]], rep=REP_LAMBO, zoom=1.2)
# fanum_m07 (Fanum's VOD 2962303528 @2:47:15, AMP 7 Days day 1, restaurant table): nobody asked Fanum what he wanted,
# so he 'blesses' the crew: 'continue being the best version of yourself ... because you f- need it'. Ends before 54.1.
P['fb_fanum_bless'] = plain('fanum_m07', "'You Would've Known If You Asked' Fanum's Petty Blessing 😂",
    [[28.0, 31.4], [32.2, 43.5], [44.4, 53.7]], rep={53.1: ''}, zoom=1.2)
# fanum_m13 (same VOD @5:58:25, night, the yard): Fanum's recap: 'P. Davis, renowned as the world's greatest group
# leader, has failed today. He has disappeared when things got tough.' Insults to the camera man after 52 s are left out.
P['fb_fanum_davis'] = plain('fanum_m13', "Fanum Announced Davis Failed as AMP's Group Leader 💀",
    [[16.0, 26.0], [28.1, 40.1], [41.1, 45.2]], rep={26.7: '', 26.9: 'Fanum.', 28.2: '', 43.5: 'handle'}, zoom=1.3)
# chrisnxtdoor_m09 (Chris's VOD 2962330479 @1:11:15, AMP 7 Days day 1, Home Depot): a fan in IShowSpeed's new shoes
# hits a backflip into a split in the store aisle; Chris: 'those are new Speeds ... flipping on crazy stuff'.
P['fb_chris_flip'] = plain('chrisnxtdoor_m09', "A Fan Hit a Backflip Into a Split at Home Depot for AMP 🤯",
    [[4.1, 30.1]], rep={22.2: 'new', 22.3: 'Speeds.'}, zoom=1.2)
# chrisnxtdoor_m07 (same VOD @1:01:35, Home Depot): Chris and a crew member mix up their drinks: 'which one's yours?'
P['fb_chris_drinks'] = plain('chrisnxtdoor_m07', "Chris Lost Track of Whose Drink Was Whose on AMP Day 1 👀",
    [[17.1, 46.0]], zoom=1.2)
# ishowspeed_m10 (Speed's VOD 2908755591 'BUYING THE NEW iPHONE DUO! + HITTING 62 MILLION SUBSCRIBERS', 23 Oct @1:33:25):
# fans at the SUV window: 'you hit 62 million? how do you feel?' -> Speed: 'in the beginning of the stream, bro'.
P['fb_speed_62m'] = plain('ishowspeed_m10', "Fans Asked Speed How It Feels to Hit 62 Million 🔥",
    [[35.1, 35.9], [43.3, 47.5], [48.2, 50.5], [51.3, 54.4], [55.0, 59.3]],
    rep={35.4: '62', 43.6: '62', 45.0: '62', 47.2: '62', 53.2: '62', 55.4: '62'}, zoom=1.0)
save(P)
