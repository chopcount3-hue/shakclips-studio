import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.7: {'src_t': t, 'name': n, 'gain': g}
P = {}
# ishowspeed_m15 (VOD 2934870795 "NOT ENDING TILL I FINISH" @ 1:58:55): PS5 home screen, cam top-left; frame.py @6
SP = (0.052, 0.565); JM = (0.130, 0.555)
P['speed_fake'] = short('ishowspeed_m15', "Speed's Chat Said His 49-Hour Stream Was FAKE 😭 #ishowspeed #shorts",
    'FAKE?!', [[0.0, 1.6], [4.8, 9.4], [13.1, 18.6], [21.9, 26.9], [31.9, 33.7]],
    notes=[note(0.05, '49 HOURS AWAKE 😵', 'yellow', 'poink', 0.4, dur=1.5), note(4.9, 'CHAT: "IT\'S PRE-RECORDED" 🤨', 'red', 'what', 0.45, dur=2.0),
           note(7.7, '"THAT\'S THE BEST YOU GOT?"', 'yellow', 'bloop', 0.4, dur=1.6), note(13.2, '"LOOK AT MY FACE"', 'yellow', 'poink', 0.4, dur=1.8),
           note(15.6, '"I\'M DYING IN AGONY" 😭', 'red', 'oh_no', 0.45, dur=2.8), note(22.0, '...BUT STILL ENTERTAINING 💪', 'yellow', 'bloop', 0.4, dur=2.4),
           note(24.6, 'DAY 3 OF THE STREAM ⏱️', 'yellow', 'poink', 0.35, dur=2.1), note(32.0, 'TYPE W 💪', 'red', 'ba_dum_tss', 0.45, dur=1.6)],
    stickers=[emo(1.0, '😵', BR), emo(6.5, '🤨', BL), emo(17.0, '😭', BR), emo(25.5, '💪', BL), emo(33.0, '🏆', BR)],
    fxs=[zoomto(17.0, *SP, z=3.0, dur=1.6), zoomto(0.0, *SP, z=2.6, dur=1.6), zoomto(4.8, *SP, z=2.8, dur=2.6), fx(7.6, 'punch'),
         zoomto(13.1, *SP, z=3.0, dur=5.4), fx(16.0, 'shake'), zoomto(21.9, *SP, z=2.6, dur=2.4), zoomto(31.9, *SP, z=3.0, dur=1.8)],
    teaser=[17.0, 18.6], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(18.0, 'nani', 0.3), S(33.3, 'audience_laughing', 0.3)],
    context="Speed's chat said his 49-hour stream was *PRE-RECORDED*")

# kaicenat_m12 (VOD 2945762113, Kai's Iron Man suit build @ 4:29:45): full-room IRL cam; frame.py @22 and @87
KAI = (0.479, 0.157); KAI2 = (0.469, 0.139)
P['kai_suit'] = short('kaicenat_m12', "Kai Cenat's Chat Roasted His $20K Iron Man Suit 😭 #kaicenat #shorts",
    'LOOK FAT?', [[0.6, 2.9], [12.5, 13.8], [19.1, 21.7], [22.5, 28.2], [28.6, 30.3], [86.3, 87.7]],
    notes=[note(0.7, 'KAI\'S $20,000 IRON MAN SUIT 🤖', 'yellow', 'poink', 0.4, dur=2.1), note(12.55, '"WHY YOU LAUGHING?" 🤨', 'red', 'what', 0.45, dur=1.2),
           note(19.2, 'CHAT WON\'T STOP LAUGHING 😂', 'yellow', 'bloop', 0.4, dur=2.4), note(23.7, '"EVERY TIME I ADD A PIECE"', 'yellow', 'poink', 0.4, dur=1.9),
           note(26.4, '"IT\'S SUPPOSED TO LOOK FIRE" 🔥', 'red', 'bloop', 0.4, dur=1.7), note(28.7, '😭😭😭', 'red', 'oh_no', 0.4, dur=1.5)],
    stickers=[emo(1.6, '🤖', BR), emo(13.0, '🤨', BL), emo(20.6, '😂', BR), emo(27.2, '🔥', BL), emo(29.4, '💀', BR)],
    fxs=[zoomto(86.3, *KAI2, z=2.4, dur=1.4), fx(87.2, 'punch'), zoomto(12.5, *KAI, z=2.6, dur=1.3), zoomto(19.1, *KAI, z=2.4, dur=2.6),
         zoomto(26.4, *KAI, z=2.6, dur=1.8), fx(28.8, 'shake'), zoomto(28.6, *KAI, z=2.8, dur=1.7)],
    teaser=[86.3, 87.7], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(21.3, 'audience_laughing', 0.3), S(87.5, 'ba_dum_tss', 0.4)],
    context="Kai's chat laughed at every piece of his *$20K IRON MAN SUIT*")
save(P)
