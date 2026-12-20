import sys; sys.path.insert(0, '/home/claude/studio/clipper/daily')
from lib import *
S = lambda t, n, g=0.4: {'src_t': t, 'name': n, 'gain': g}
P = {}
# 20 Dec 08:12 UTC run. Trending: AMP 7 DAYS OF CHRISTMAS DAY 2 ('AMP THERAPY + BATTLE RAP + WAFFLE HOUSE'), VODs ended
# ~06:40 UTC (Kai 2963591977, Agent00 2963591971, Fanum 2963598404, Chris 2963601026). Chat is shared across the cams.
# Chat panels blurred in the source clips: Kai x1640-1920 y0-270, Agent00 x1470-1920 y0-290 (blurw.sh).

# YT 11:00 ET - kaicenat_m01 (Kai's VOD @0:55:40, AMP group therapy with a therapist): 'Can Kai step over...' ->
# 'Yeah Kai, step outside.' 'What? Oh!' 'We don't scream here' ... 'she is the leader of the session' -> 'For how long?'
# 'A minute or something' 'get some fresh air' -> Kai (green sweater) gets up and walks out (87-90).
R_KICK = [[59.1, 68.9], [74.8, 76.9], [77.4, 80.3], [82.3, 83.3], [85.3, 89.9]]
P['kai_kicked'] = short('kaicenat_m01', "Kai Cenat Got Kicked Out of Therapy on AMP Day 2 😳 #kaicenat #amp #shorts",
    '', R_KICK,
    notes=[note(60.2, 'GROUP THERAPY 🛋️', 'yellow', dur=1.4), note(78.0, 'SHE IS THE LEADER 👩‍⚕️', 'red', dur=1.3)],
    stickers=[emo(88.4, '😳', BR)],
    fxs=[zoomto(87.0, 0.3, 0.6, z=1.3, dur=2.6)],
    teaser=[62.9, 65.3], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(64.6, 'what', 0.3)],
    context="Kai Cenat's first *THERAPY SESSION* with AMP", zoom=1.2)

# YT 15:00 ET - agent00_m08 (Agent00's VOD 2963591971 @2:03:00, end of the therapy): the crew interlocks hands with the
# therapist (Ellie) and chants 'I love us' x4 -> 'I feel better. That felt way better.' 'Phenomenal, thank you so much
# for that session.' Slurs start at 64 s: every range ends by 36.2.
R_LOVE = [[3.2, 7.0], [7.1, 17.0], [30.8, 36.2]]
P['amp_iloveus'] = short('agent00_m08', "AMP Said 'I Love Us' 4 Times in Group Therapy 🥹 #amp #kaicenat #agent00 #shorts",
    '', R_LOVE,
    notes=[note(4.0, 'HOLD HANDS 🤝', 'yellow', dur=1.4), note(31.2, 'THAT FELT BETTER 🙌', 'yellow', dur=1.4)],
    stickers=[emo(15.2, '🥹', BR)],
    fxs=[zoomto(13.0, 0.5, 0.4, z=1.3, dur=2.4)],
    teaser=[9.3, 11.9], music=('chill/wallpaper.mp3', 0.06, 0),
    sfx=[S(16.2, 'audience_laughing', 0.3)],
    rep={36.6: 'Ellie,'},
    context="AMP tried *GROUP THERAPY* for the first time", zoom=1.2)

# YT 18:00 ET - kaicenat_m07 (Kai's VOD @2:42:40, the van on the way to the AMP vs Core game; top 24 h clip '???' 1.5k
# + Fanum's 'ron kai calling you out' 2.2k): the crew rates Core's players: 'Lacy... their best player', 'Ron is
# useless', 'Silky is just a bag of potatoes', 'what happens when you take away shooting from a good shooter? Nothing.'
# 'fucking' at 41.0 and 60.8 are outside the ranges / bleeped + dropped.
R_CORE = [[18.6, 21.2], [23.2, 26.0], [30.3, 32.0], [32.1, 33.3], [35.9, 40.4], [55.9, 59.6]]
REP_CORE = {18.6: "Lacy's,", 19.0: "Lacy's", 23.2: "Marlon's", 23.9: "Lacy's", 26.0: 'Adapt', 26.5: '',
            30.3: 'Silky', 56.5: 'Lacy', 59.3: 'pointer.', 60.8: ''}
P['amp_core'] = short('kaicenat_m07', "AMP Called Core's Ron Useless on Day 2 💀 #amp #kaicenat #shorts",
    '', R_CORE,
    notes=[note(19.0, 'SCOUTING CORE 🏀', 'yellow', dur=1.4), note(36.2, 'NOTHING 😭', 'red', dur=1.2)],
    stickers=[],
    fxs=[],
    teaser=[24.6, 26.0], music=('funny/run_amok.mp3', 0.06, 0),
    sfx=[S(39.0, 'ba_dum_tss', 0.3)],
    rep=REP_CORE,
    context="What AMP really thinks of *CORE*", zoom=1.2)

# ---- FACEBOOK plain clips (lib.plain: picture + captions + bleeps only) ----
P['fb_kai_kicked'] = plain('kaicenat_m01', "Kai Cenat Got Kicked Out of AMP's Group Therapy 😳",
    [[59.1, 68.9], [74.8, 80.3], [82.3, 89.9]], zoom=1.2)
P['fb_amp_iloveus'] = plain('agent00_m08', "AMP Held Hands and Chanted 'I Love Us' in Therapy 🥹",
    [[3.2, 17.0], [30.8, 36.2]], rep={36.6: 'Ellie,'}, zoom=1.2)
P['fb_amp_core'] = plain('kaicenat_m07', "AMP Called Core's Ron 'Useless' Before Their Game 💀",
    [[16.7, 26.0], [30.3, 40.4], [55.9, 59.6]], rep={**REP_CORE, 16.7: "Marlon's,", 17.0: "Marlon's"}, zoom=1.2)
# kaicenat_m03 (Kai's VOD @1:25:10, therapy): '...sometimes I just be wanting to see his soft side ... Duke, like, what's
# your favorite ice cream? ... he's so macho ... he's the most soft guy in this room' -> 'Why won't you tell us?' -> 'I like
# butter pecan ice cream.' 'Me too.'
P['fb_duke_soft'] = plain('kaicenat_m03', "AMP Wanted to See Duke Dennis' Soft Side in Therapy 🍦",
    [[35.1, 59.5], [77.4, 81.5], [84.9, 89.0]], rep={86.5: 'pecan'}, zoom=1.2)
# agentw_1860 (Agent00's VOD @0:31:00, start of the therapy): the therapist's rules: 'no name calling, no cursing, if
# it's possible' 'I know you guys are talking for a living, right? But don't talk over each other' -> talking stick ->
# 'Wait, I have like a feelings pillow. Can I bring it?'
P['fb_therapy_rules'] = plain('agentw_1860', "AMP's Therapist Said No Cursing, Then Came the Feelings Pillow 😂",
    [[51.4, 57.2], [57.7, 63.3], [63.9, 65.3], [66.3, 69.0], [69.5, 82.6]], zoom=1.2)
# agent00_m11 (Agent00's VOD @3:38:30, Waffle House): a reporter with a notepad interviews the crew at their table
# ('Streamer University was a hit ... a big part of why you're getting ...?', 'Atlanta or LA?'). Slur at 76.9 left out.
P['fb_reporter'] = plain('agent00_m11', "A Reporter Interviewed AMP Mid-Meal at Waffle House 😳",
    [[1.3, 19.0], [54.2, 63.3]], rep={1.3: 'Streamer University 1', 11.1: 'Streamer University?', 11.7: 'Streamer University'}, zoom=1.0)
# kaicenat_m08 (Kai's VOD @3:00:15, Waffle House): the crew teases one of them for flirting with the therapist: 'She
# smiled more when she talked to you, bro.' Slur at 7.6 is cut out (gap 7.0-8.3).
P['fb_flirt'] = plain('kaicenat_m08', "AMP Said the Therapist Smiled More at One of Them 👀",
    [[1.9, 7.0], [8.3, 10.9], [12.4, 15.5], [17.3, 26.6]], zoom=1.2)
# agent00_m03 (Agent00's VOD @1:28:25, therapy): opening up: 'we live in a house together ... sometimes you don't want
# to open up to your family ... once you open up, that feels good ... sometimes let someone be there for you.'
P['fb_open_up'] = plain('fanum_m04', "AMP Kept Giving the Same Advice in Group Therapy 😂",
    [[30.8, 36.0], [42.4, 50.0], [52.2, 59.5], [61.1, 71.5], [75.9, 81.5]], zoom=1.2)   # Fanum's cam (VOD 2963598404 @1:19:40): the same line 3 times, then 'that's her trigger'
# agent00_m01 (Agent00's VOD @1:20:55, therapy): 'Oh my God, you guys are good clients ... I'm so proud of you guys.'
# 'Is it usually like this?' 'No, you usually fight.' -> 'Who in the group is the hardest to get to open up?'
P['fb_good_clients'] = plain('agent00_m01', "AMP's Therapist Called Them Her Best Clients 😂",
    [[50.0, 67.6], [77.0, 89.5]], rep={53.8: ''}, zoom=1.2)
# agent00_m06 (Agent00's VOD @1:48:50, therapy: 'who is the dirtiest?'): the crew argues about one roommate's carpet,
# then the camera man cuts in: 'Camera man can talk? I'm sorry, I have to pitch in. I lived with him.' Slur at 61.2 left out.
P['fb_cameraman'] = plain('agent00_m06', "AMP's Cameraman Joined Group Therapy to Expose His Roommate 😂",
    [[22.0, 30.1], [36.7, 41.2], [44.1, 54.0]], zoom=1.2)
save(P)
