# rk_m02 (Ray 2958022782 'SMACK OR FACTS WITH RAKAI + TAKING CARE OF RAKAI DOG', 13 Dec, @0:25:05, laugh 6.6): Ray takes a
# kids' reading-level test (Readee app) on stream; the app reads his results: 'We placed your reader at the first grade
# level ... below 3rd grade ... 12 of 13 words ... one of five were right'. The app's child-name field says 'GAY' on every
# result screen: every screen-share second is blurred in the source except Ray's cam (rk_m02.mp4.orig.mp4 = original).
# Copies: max 4.6k (DuttyClipperz), 2.3k, 1.9k, 1.6k, 1.4k, rest < 200.
RKCAM = (0.12, 0.41)
R_READ = [[14.2, 15.8], [23.8, 28.2], [46.3, 49.6], [50.9, 53.9], [60.5, 66.5], [66.7, 71.4], [73.1, 76.7]]
REP_READ = clean('rk_m02', R_READ, {45.9: '', 46.2: ''})
P['ray_read'] = short('rk_m02', "Can Ray Pass a 3rd Grade Reading Test? 📚 #rayasianboy #amp #shorts",
    '', R_READ,
    notes=[note(48.4, '1ST GRADE LEVEL', 'red', dur=1.5), note(69.3, '12 OF 13 WORDS', 'yellow', dur=1.3)],
    stickers=[],
    fxs=[hold(15.0, *RKCAM, z=2.4), hold(48.0, *RKCAM, z=2.4), hold(52.0, *RKCAM, z=2.4)],
    teaser=[60.5, 63.0], music=('funny/quirky_dog.mp3', 0.06, 0),
    sfx=[S(49.6, 'wah_wah_wah', 0.25)],
    rep=REP_READ,
    context="Ray took a kids' *READING TEST* on stream")
P['fb_read'] = plain('rk_m02', "Ray Took a Reading Test Made for Kids 📚", R_READ, rep=REP_READ)
# rk_m05 (same Ray VOD 2958022782, @2:02:15, laugh 2.4): Ray dog-sits Rakai's puppy Glitch in the car, gives him treats,
# then asks chat 'should I eat this? yes or no?' -> tries the dog treat -> 'Yo!' (grimace, spits) -> 'This was nasty, bro.
# What you be eating, Glitch?' (40-82 s re-transcribed with faster-whisper: first pass merged it into one segment).
# Copies: 3.1k 'Ray Tried Rakai's Puppy Treat… Chat Said No' (the Glitch dog-sitting bits run 33-74k this week).
R_TRT = [[26.6, 28.6], [29.8, 34.0], [38.0, 39.6], [41.4, 42.2], [45.1, 46.3], [49.8, 50.9], [53.9, 59.5], [73.6, 75.3], [76.1, 78.0]]
REP_TRT = clean('rk_m05', R_TRT, {39.1: '', 39.2: 'Smell', 39.4: 'good.'})
P['ray_treat'] = short('rk_m05', "Ray Tried Rakai's Dog Treat While Dog-Sitting Glitch 🤢 #rayasianboy #rakai #amp #shorts",
    '', R_TRT,
    notes=[note(30.2, "RAKAI'S PUPPY GLITCH 🐶", 'yellow', dur=1.5), note(45.3, 'CHAT VOTES: YES OR NO?', 'yellow', dur=1.3)],
    stickers=[],
    fxs=[],
    teaser=[56.0, 58.6], music=('funny/sneaky_snitch.mp3', 0.06, 0),
    sfx=[S(56.2, 'bruh', 0.3)],
    rep=REP_TRT, zoom=1.15,
    context="Ray is dog-sitting *RAKAI'S PUPPY*")
P['fb_treat'] = plain('rk_m05', "Ray Tried Rakai's Dog Treat While Dog-Sitting Glitch 🤢", R_TRT, rep=REP_TRT, zoom=1.15)
# ---- FACEBOOK-only plain clips ----
# rk_m03 (Ray 2958022782 @0:31:20): neighbors complained about the noise -> 'They can't tell us to leave, bro. Right, chat?'
# -> 'new segment: we're gonna rev our engine in front of the neighbors' -> 'if I rev the engine they could not send me to jail, right?'
R_ENG = [[16.5, 24.0], [28.2, 34.4], [47.9, 59.0], [83.1, 89.0]]
P['fb_engine'] = plain('rk_m03', "Ray Wants to Rev His Car in Front of His Neighbors 😤", R_ENG, rep=clean('rk_m03', R_ENG, {50.2: 'rev', 57.4: 'rev', 83.5: 'rev', 85.4: 'rev'}))
# ag6_m06 (Agent00 2967133750 'AMP HOLIDAY PARTY 2026', 23 Dec, @3:00:30): Agent00 asks for 'just one' chocolate snack, then
# reads the label: 'six grams of fat, 10 grams of carbs and one entire gram of protein. Look, it's chocolate, that's good for you'
R_CHO = [[13.6, 31.0]]
P['fb_choc'] = plain('ag6_m06', "Agent00 Read the Label Before Taking Just One Chocolate 🍫", R_CHO, rep=clean('ag6_m06', R_CHO), zoom=1.1)
# fan6_m15 (Fanum 2967148618 'i got a REAL job', 23 Dec, @5:01:35): Fanum, the party's 'security', signs off by the pool: 'I did
# my job though. I secured the area ... we didn't even need backup ... we did wonderful' (slur @47.8, violent lyric @70.7 cut)
R_SEC = [[36.3, 44.6], [55.3, 70.5]]
P['fb_secure'] = plain('fan6_m15', "Fanum Gave a Speech After Working Security at AMP's Party 🫡", R_SEC, rep=clean('fan6_m15', R_SEC), zoom=1.1)
# rh_m04 (Ray 2961573982 'PLAYING 1v1 WITH 10 HOOPER', 17 Dec, @1:08:10, clip 'Ray wnats to get cracked'): Ray's back hurts
# mid-1v1: 'J.T., you can't help me crack my back?' -> JT lifts him -> 'wrong way, wrong way' -> 'a little better'
R_CRK = [[12.0, 19.2], [21.7, 39.6], [43.6, 47.2], [59.0, 63.0]]
P['fb_crack'] = plain('rh_m04', "Ray Asked JT to Crack His Back Mid-1v1 😩", R_CRK, rep=clean('rh_m04', R_CRK, {27.7: 'JT,'}), zoom=1.1)
# rh_m06 (same VOD @1:29:25, clip 'Ray cooks defender but misses open lay up'): Ray vs a bigger hooper, score 2-2 -> 4-2
R_HOOP = [[17.0, 58.0]]
P['fb_hoop'] = plain('rh_m06', "Ray Took a 4-2 Lead in His 1v1 Against a Hooper 🏀", R_HOOP, rep=clean('rh_m06', R_HOOP))
# kb_13610 (Kai 2959980078 BIRTHDAY STREAM, 16 Dec, @3:46:50): Kai opens a gift: Michael Jackson's handwritten lyrics, screams,
# then reads the card: 'I knew you would appreciate getting a glimpse into Michael's creative process ... even someone as big as
# MJ still longed for a sense of normalcy ... you always find moments where you can just be Kai.' (lyrics never read aloud)
R_MJ = [[29.3, 37.0], [50.0, 62.0], [66.5, 101.5]]
P['fb_mj'] = plain('kb_13610', "Kai Cenat Got Michael Jackson's Handwritten Lyrics for His Birthday 😭", R_MJ, rep=clean('kb_13610', R_MJ, {0.0: ''}))
# rayl_1050 (Ray lie-detector VOD @0:17:30, clip 'AI mod' 818): the 'AI' keeps opening the wrong things: 'No, no, no ... God is
# crazy' -> 'AI, go on OBS, press react, then go to a new Chrome and then press Twitter' (the dashboard + chat are blurred)
R_AI2 = [[45.1, 51.5], [60.8, 64.0], [69.9, 87.0]]
P['fb_ai2'] = plain('rayl_1050', "Ray Kept Giving His AI Mod Orders and It Kept Missing 👀", R_AI2, rep=clean('rayl_1050', R_AI2))
