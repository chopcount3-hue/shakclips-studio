import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 18 Dec. Trending: AMP "7 DAYS OF CHRISTMAS" starts today 1 pm ET (after this part of the run; slot 3 is taken from it
# later). Speed has no new Twitch VOD (last 2 Dec), so the Speed slot uses an unused window of his Halloween IRL VOD.
# rayasianboy_m11 (VOD 2961573982 @2:24:15, 17 Dec, Ray's '1v1 with 10 hoopers' day, outside a Chinese restaurant):
# a woman asks Ray for food, he takes her order: 'can I have some celery?' -> inside: 'wait, what's celery?'
P['ray_celery'] = short('rayasianboy_m11', "Ray Paid for 1 Stranger's Dinner 😭 #rayasianboy #amp #shorts",
    '', [[21.9, 24.0], [25.8, 27.4], [33.3, 42.3], [44.2, 49.0], [58.8, 65.4]],
    notes=[note(34.6, 'HER ORDER 🍽️', 'yellow', dur=1.4), note(59.3, 'WAIT... 🤔', 'red', dur=1.2)],
    stickers=[emo(64.0, '😭', BR)],
    fxs=[zoomto(59.0, 0.5, 0.38, z=1.5, dur=2.4)],
    teaser=[59.0, 62.6], music=('funny/fluffing_a_duck.mp3', 0.06, 0),
    sfx=[S(65.0, 'funny_laugh_2', 0.3)],
    context="Ray bought 1 stranger food and she asked for *CELERY*", zoom=1.2)
# hw_2990 (VOD 2916135200 @0:49:50, 31 Oct, Speed as Miles Morales in a NYC bar): 'Is everything good down here? I'm
# checking in ... making sure everything's running smooth' -> bar owner: 'that's why we need you in the streets keeping
# everything safe'. Stops before the street scene (a song plays from 81 s).
P['speed_patrol'] = short('hw_2990', "Speed Did 1 Safety Check as Spider-Man 😭 #ishowspeed #spiderman #shorts",
    '', [[3.0, 9.1], [9.7, 12.0], [13.5, 18.6], [19.7, 27.9]],
    notes=[note(4.6, 'SAFETY CHECK 🕷️', 'yellow', dur=1.4), note(22.2, 'WE NEED YOU 🙏', 'red', dur=1.4)],
    stickers=[emo(26.5, '😭', BR)],
    fxs=[zoomto(21.4, 0.62, 0.32, z=1.4, dur=2.4)],
    teaser=[21.2, 24.3], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(24.2, 'ba_dum_tss', 0.3)],
    context="Speed as Spider-Man did 1 *SAFETY CHECK*", zoom=1.2)
save(P)
