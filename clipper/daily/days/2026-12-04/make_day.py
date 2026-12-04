import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# CALM STYLE (owner, 3 Dec): still hold() framing per cut, <= 2 slow pushes, <= 3 sfx, <= 4 silent notes, <= 2 stickers.

# fn_m05 (VOD 2928036561 "REVIEWING MY NEW FORTNITE ICON SKIN" @ 0:42:25): Speed cam top-left; frame.py @5
# face ~ (167, 560) of 1920x1080; hold centre a little higher so the DM text under the cam stays out of frame
SP = (0.087, 0.415)
P['speed_throne'] = short('fn_m05', "Speed Has Done This Since He Was 12 😭 #ishowspeed #fortnite #shorts",
    '', [[1.5, 11.5], [12.5, 16.4], [17.1, 19.5], [28.9, 34.0], [35.3, 39.2]],
    notes=[note(1.6, 'HIS 1V1 OPPONENT 👀', 'yellow', dur=1.6), note(12.6, 'EVERY. SINGLE. DAY. ☀️', 'yellow', dur=1.8),
           note(29.0, 'ONE MINUTE LATER... ⏱️', 'red', dur=1.8), note(35.4, '"ACT LIKE A STREAMER" 😭', 'red', dur=2.2)],
    stickers=[emo(10.5, '👑', BR), emo(37.0, '😭', BL)],
    fxs=[hold(2.0, *SP, z=2.6), hold(13.0, *SP, z=2.6), hold(18.0, *SP, z=2.6), hold(30.0, *SP, z=2.6), hold(36.0, *SP, z=2.6),
         zoomto(10.1, *SP, z=1.6, dur=2.6)],
    teaser=[10.0, 12.4], music=('trap_hiphop/griphop.mp3', 0.06, 0),
    sfx=[S(10.2, 'dun_dun_dunnn', 0.25), S(31.9, 'bruh', 0.4), S(38.2, 'audience_laughing', 0.3)],
    context="Speed said he's been doing this *SINCE HE WAS 12*")

# kaicenat_m06 (VOD 2934866208 "PLAYING GTA 6 FOR THE FIRST TIME" @ 6:43:40): Kai cam left; frame.py @50 -> face (200, 585)
KP = (0.104, 0.54)
P['kai_plane'] = short('kaicenat_m06', "Kai Cenat Had 1 Job: Return the Plane ✈️ #kaicenat #shorts",
    '', [[1.3, 5.2], [8.0, 10.6], [18.6, 23.2], [33.5, 39.5], [44.0, 51.2], [57.5, 61.0]],
    notes=[note(8.1, 'THE JOB: RETURN THE PLANE 🛩️', 'yellow', dur=2.2), note(18.7, '"HOLD IT" x6 😰', 'yellow', dur=2.0),
           note(44.1, 'THAT IS NOT THE HANGAR 😭', 'red', dur=2.4), note(57.6, 'HE STILL GOT PAID 💸', 'yellow', dur=2.2)],
    stickers=[emo(35.5, '😬', BR), emo(50.0, '😭', BL)],
    fxs=[hold(3.0, *KP, z=2.2), hold(20.0, *KP, z=2.2), zoomto(49.8, *KP, z=1.7, dur=2.6)],
    teaser=[47.8, 51.0], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(38.6, 'oh_no', 0.35), S(50.4, 'wah_wah_wah', 0.3)],
    context="Kai Cenat had to *RETURN THE PLANE* to the hangar")

# kaicenat_m07 (same VOD @ 6:54:40): police chase -> crash on the tracks -> FAILED "You lost Yago"; face (200, 573)
# 3.8-6.8 and 7.6-12.8 are the NPC's lines with burned-in swear subtitles: not used. 81-83 = the mission restarts (loops to the start).
KC = (0.104, 0.53)
P['kai_getaway'] = short('kaicenat_m07', "Kai Cenat's Day 1 Getaway Went WRONG 🚔 #kaicenat #shorts",
    '', [[1.0, 3.1], [19.4, 22.0], [28.8, 30.6], [36.9, 38.3], [47.0, 52.6], [53.0, 59.6], [63.1, 64.9], [74.2, 75.0], [78.6, 79.5], [81.0, 83.2]],
    notes=[note(1.1, 'GET HIS PARTNER OUT 🚗', 'yellow', dur=1.9), note(28.9, 'COPS AHEAD 🚨', 'red', dur=1.6),
           note(55.0, 'MISSION FAILED 💀', 'red', dur=2.0), note(81.1, 'TRY #2... 😭', 'yellow', dur=2.0)],
    stickers=[emo(37.2, '😳', BR), emo(64.0, '😭', BL)],
    fxs=[hold(20.0, *KC, z=2.0), hold(63.5, *KC, z=2.4), hold(74.5, *KC, z=2.4), hold(79.0, *KC, z=2.4), zoomto(55.3, *KC, z=1.7, dur=2.8)],
    teaser=[54.8, 57.6], music=('action_epic/cut_and_run.mp3', 0.06, 0),
    sfx=[S(52.7, 'oh_no', 0.35), S(59.2, 'bruh', 0.4)],
    context="Kai Cenat had the cops behind him and *ONE TURN LEFT*")
save(P)
