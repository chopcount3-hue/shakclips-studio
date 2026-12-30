# ---- FACEBOOK-only plain clips (30 Dec) ----
P['fb_glazer'] = plain('cdw_6430', "AMP Voted on Who's the Biggest Glazer and Agent00 Lost 😂", R_GL, rep=REP_GL)
P['fb_chris_davis'] = plain('cdw_3620', "Chris Says Fans Keep Calling Him Davis 🤦", R_CD, rep=REP_CD)
P['fb_plate'] = plain('chrisnxtdoor_m09', "Davis Got His AMP Brother a Plate of Jamaican Food 🥹", R_PL, rep=REP_PL)
# chrisnxtdoor_m10 (Chris VOD @1:21:15): 'How do you handle the competitiveness of six creators under one roof?' ->
# 'It's not a competition to me, these are my brothers ... one wins, we all win' -> therapist: 'I never knew you guys
# before, so who has the most ...' -> 'do you guys check each other's followers?' -> 'It feels like day one'.
R_FOL = [[0.0, 10.9], [16.0, 31.9], [37.4, 42.8], [51.5, 59.4], [60.7, 70.3]]
P['fb_followers'] = plain('chrisnxtdoor_m10', "AMP's Therapist Asked Who Has the Most Followers 👀", R_FOL,
    rep=clean('chrisnxtdoor_m10', R_FOL, {8.6: "own"}))
# cdw_3540 (Chris VOD @0:59:00): after a roast she can't follow, the therapist: 'I totally don't understand half of what
# he said ... I came to America 2010, I didn't speak English ... especially a curse word or slang'.
R_ENG = [[12.8, 18.3], [22.6, 34.7]]
P['fb_english'] = plain('cdw_3540', "AMP's Therapist Admitted She Didn't Understand Half of It 😂", R_ENG,
    rep=clean('cdw_3540', R_ENG))
# c1_m09 (Chris 2962330479 AMP 7 Days DAY 1 @1:14:25, Home Depot): Chris was told to guard the wood ('don't tell me to
# protect the wood') -> 'I'm here to protect the wood' / Agent00: 'You ordered takeout?' -> 'You know how mad Fanum is
# gonna be when I tell him this?' -> 'I haven't snitched on you, bro ... he gonna kill me'. (Chris told this story the
# next day in therapy.) Swear @39.7 bleeped.
R_TO = [[0.0, 7.3], [26.4, 36.5], [38.0, 41.9], [46.9, 58.1]]
P['fb_takeout'] = plain('c1_m09', "Chris Was Supposed to Guard the Wood and Ordered Takeout 😂", R_TO,
    rep=clean('c1_m09', R_TO, {38.8: 'Fanum'}))
