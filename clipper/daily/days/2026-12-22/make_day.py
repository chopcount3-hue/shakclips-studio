import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.3: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 22 Dec 08:12 UTC run. Trending: AMP 7 DAYS OF CHRISTMAS DAY 4 = 'EXTREME DOUG DOUG CHALLENGE' / '3V3 FAST FOOD DRIVE
# THRU CHALLENGE' (Kai 2965099067, Agent00 2965097994, Fanum 2965103029), VODs ended ~22:30 UTC 21 Dec.
# Team KDA = Kai (red tracksuit), Duke Dennis (driver, grey beanie + shades), Agent00 (locs + blue cap).
# Team DFC (Fanum's team) got pulled over by 5 cop cars near the end ('AMP GETS PULLED OVER' = top 24 h clip, 2.7k).
# Chat panels blurred in the source clips: Kai x1640-1920 y0-200, Agent00 x1480-1920 y0-190 (blurw.sh).

# YT 11:00 ET - agent00_m14 (Agent00's VOD @4:04:45, cops behind them): 'Who is it?' 'Cause Fanum's there' ... 'Now five
# though' 'This is insane' -> Kai: 'Let's pray for them ... Lord, I pray that they are very safe, I pray that nobody goes to
# jail tonight, I pray they get off with the warning ... a big group hug and just stop the Doug Doug' 'Amen' -> 'I just
# prayed that we stopped the Doug Doug'.
REP_PRAY = {15.6: '', 15.8: '', 16.0: '', 16.2: '', 50.5: 'Doug Doug,', 59.7: 'Doug Doug,', 44.0: '', 44.8: '',
            45.0: '', 45.1: '', 45.2: ''}
R_PRAY = [[14.8, 15.5], [16.9, 17.6], [24.9, 25.9], [28.8, 30.5], [32.2, 33.0], [38.1, 43.6], [45.8, 54.9], [57.9, 60.4]]
P['kai_pray_cops'] = short('agent00_m14', "Kai Cenat Led a Prayer as 5 Cop Cars Stopped AMP 🙏 #kaicenat #fanum #amp #shorts",
    '', R_PRAY,
    notes=[note(25.0, '5 COP CARS 🚓', 'red', dur=1.0), note(38.3, 'THE PRAYER 🙏', 'yellow', dur=1.4)],
    stickers=[],
    fxs=[zoomto(47.0, 0.33, 0.55, z=1.3, dur=2.4)],
    teaser=[40.6, 43.6], music=('chill/wallpaper.mp3', 0.06, 0),
    sfx=[S(54.2, 'audience_laughing', 0.25)],
    rep=REP_PRAY,
    context="Kai Cenat *PRAYED* for Fanum's team on AMP Day 4", zoom=1.0)

# YT 15:00 ET - kaicenat_m09 (Kai's VOD @2:26:15, drive-thru): 'Duke, I want you to do a really good job at not conversing
# for a long time' ... 'you don't say no to anybody' 'Your shades are right there' 'so I don't have to make eye contact'
# ... 'I'm a real standoffish' 'No no no ... Just stop saying yes to everything' -> 'Hey Duke, would you like to round up
# to the nearest dollar?' 'No.' -> 'Can we order whatever the person in front of us just ordered?' Slur at 27.7 cut.
REP_NO = {32.3: 'standoffish.', 32.6: '', 33.1: ''}
R_NO = [[9.6, 15.3], [19.6, 21.2], [21.3, 25.9], [28.2, 30.2], [31.7, 33.2], [33.3, 36.0], [37.9, 41.0], [57.3, 60.8]]
P['duke_say_no'] = short('kaicenat_m09', "Duke Dennis Was Banned From Saying Yes 💀 #dukedennis #kaicenat #amp #shorts",
    '', R_NO,
    notes=[note(34.9, 'SAY NO 🙅', 'yellow', dur=1.1), note(40.0, 'NO. ✅', 'red', dur=1.0)],
    stickers=[],
    fxs=[],
    teaser=[37.9, 41.0], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(40.2, 'ba_dum_tss')],
    rep=REP_NO,
    context="Kai Cenat's rule for Duke Dennis: *STOP SAYING YES*", zoom=1.15)

# YT 18:00 ET - kaicenat_m04 (Kai's VOD @0:33:10, in the van): Agent00: 'we're gonna work together as a team today ... I
# am not going to get mad at you' -> Kai: 'look down the barrel with that camera right there' 'I will not get mad today'
# 'Now look at this camera and say it' (x3) -> 'Hey, you're a competitor.' ('Nessie' = unclear word, dropped.)
REP_MAD = {28.2: ''}
R_MAD = [[20.4, 23.0], [23.5, 28.1], [28.5, 39.2], [39.5, 41.6]]
P['agent_not_mad'] = short('kaicenat_m04', "Kai Cenat Made Agent00 Say It 3 Times 😬 #kaicenat #agent00 #amp #shorts",
    '', R_MAD,
    notes=[note(32.6, 'SAY IT 🎥', 'yellow', dur=1.2), note(38.2, 'TAKE 3', 'red', dur=1.0)],
    stickers=[],
    fxs=[zoomto(36.0, 0.62, 0.45, z=1.3, dur=2.4)],
    teaser=[35.8, 39.2], music=('funny/pixelland.mp3', 0.06, 0),
    sfx=[S(39.6, 'funny_laugh_2', 0.25)],
    rep=REP_MAD,
    context="Kai Cenat made Agent00 *SWEAR* he won't get mad", zoom=1.0)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_pray_cops'] = plain('agent00_m14', "Kai Cenat Prayed Nobody From AMP Goes to Jail 🙏", R_PRAY, rep=REP_PRAY)
P['fb_say_no'] = plain('kaicenat_m09', "Duke Dennis Had to Practice Saying No at the Drive-Thru 💀", R_NO, rep=REP_NO, zoom=1.15)
P['fb_not_mad'] = plain('kaicenat_m04', "Kai Cenat Made Agent00 Promise 'I Will Not Get Mad Today' 😬", R_MAD, rep=REP_MAD)
# agent00_m02 (Agent00's VOD @1:30:45, Krispy Kreme drive-thru): receipt -> 'three glaze...' -> Agent00 eats a whole donut
# in one bite -> 'you didn't have to do that, bro' 'Can't see. Can't see.' (sexual joke 49-54 cut)
P['fb_donut'] = plain('agent00_m02', "Agent00 Ate a Whole Donut in One Bite 😳",
    [[34.2, 37.3], [39.7, 47.3], [54.2, 59.0]], rep={43.3: 'Christmas'})
# agent00_m13 (Agent00's VOD @3:42:25): Duke: 'I'm gonna go for a jog' 'What is he doing?' 'He's trying to burn it'
# 'Imagine pulling up to Chick-fil-A and seeing Duke Dennis doing a jog' + Duke jogging outside.
P['fb_jog'] = plain('agent00_m13', "Duke Dennis Went for a Jog in the Middle of the Food Challenge 🏃",
    [[10.8, 12.6], [16.2, 22.3], [28.8, 32.1], [52.0, 60.0], [79.0, 84.0]], rep={32.2: '', 32.4: '', 49.5: '', 50.0: '', 50.5: '', 50.6: '', 50.8: '', 51.0: '', 51.2: '', 51.4: '', 51.6: '', 53.5: '', 53.6: '', 53.9: '', 54.1: '', 54.4: '', 56.8: '', 59.8: '', 60.5: '', 60.6: '', 60.7: '', 60.8: ''})
# kaicenat_m10 (Kai's VOD @2:53:25): eating the order of the car in front: 'the concoction was disgusting ... extra
# onions, extra pickle, extra mustard ... the cheese saved this one' ... 'if I can't finish this...'
P['fb_concoction'] = plain('kaicenat_m10', "AMP Had to Eat the Car in Front's Burger Order 🤢",
    [[0.0, 18.2], [18.4, 21.0]], rep={0.0: 'Yo,'})
# kaicenat_m01 (Kai's VOD @0:11:25): Kai before the challenge: 'I'll tell you how to eat today, I'm gonna show you how
# great I am ... Muhammad Ali' -> 'the one-on-one ISO matchup of the century: Agent and Chris'. (slur at 49.5 cut)
P['fb_ali'] = plain('kaicenat_m01', "Kai Cenat Went Full Muhammad Ali Before the Food Challenge 🥊",
    [[56.3, 72.2], [77.4, 88.1]])
# kaicenat_m06 (Kai's VOD @1:05:10): 'Hey production, can we just make sure this feels like a TV show?' ... 'they like
# hearing your voice, but they also like seeing your face' ... 'They say you look like a red Sharpie with black ink.'
P['fb_sharpie'] = plain('kaicenat_m06', "Chat Said Kai Cenat Looks Like a Red Sharpie 😭",
    [[12.7, 25.0], [30.1, 49.9]])
# agent00_m09 (Agent00's VOD @2:48:40): the car-in-front order is a 3-bun Krystal burger: 'there's no way I'm not eating
# this' ... 'I've never seen a burger this big ... three pieces of bread on this' (slur at 75.2 cut)
P['fb_burger'] = plain('agent00_m09', "AMP Got Stuck With a 3-Bun Burger 🍔",
    [[31.2, 36.4], [64.8, 70.1], [76.9, 79.6], [79.7, 81.45], [83.2, 88.4]], rep={81.5: ''})
# agent00_m06 (Agent00's VOD @2:10:50): 'Yo chat, who's the most attractive superhero?' 'Gotta be Spider-Man' ...
# 'everybody might spam Thor' ... 'Invisible Woman' ... Storm. (slurs 44-58 cut)
P['fb_superhero'] = plain('agent00_m06', "AMP Asked Chat Who the Most Attractive Superhero Is 🦸",
    [[35.1, 43.0], [58.65, 78.2]], rep={58.6: ''})
save(P)
