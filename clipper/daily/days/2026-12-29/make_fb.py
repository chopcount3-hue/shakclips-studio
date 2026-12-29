# ---- FACEBOOK-only plain clips (29 Dec) ----
# rsw_3420 (Ray 2954033079, 9 Dec, @0:57:35): 'name all your cars' -> Agent00 lists them: Blackwing, S15 drift car, R34
# ('it's gonna come back'), this Delica, TRX, M4, Pacifica, 'technically the AMP Escalade, that would be eight'.
R_CARS = [[33.5, 36.1], [36.3, 49.0], [49.3, 66.1]]
P['fb_cars'] = plain('rsw_3420', "Agent00 Named All 7 of His Cars for Ray and Rakai 🚗", R_CARS,
    rep=clean('rsw_3420', R_CARS, {38.6: 'Blackwing', 38.8: '', 42.2: 'Blackwing', 42.4: '', 43.8: 'S15,', 46.5: 'R34,', 56.0: 'M4,', 62.8: 'Escalade,', 66.0: 'stuff'}), zoom=1.15)
# rs_m02 (Ray 2954033079 @0:55:45): inside Agent's 1994 JDM van: 'Did this car pass emissions?' -> 'over 25 years old'
# -> '70,000 miles' -> right-hand drive 'London cars' -> '$20,000 ... a two-for-one with the R34'.
R_VAN = [[0.0, 12.3], [12.6, 29.2], [29.8, 34.6]]
P['fb_van'] = plain('rs_m02', "Ray and Rakai Asked What Agent00's JDM Van Cost 🚐", R_VAN,
    rep=clean('rs_m02', R_VAN, {11.6: '70,000.', 12.2: '', 24.6: '$20,000.', 24.9: '', 26.8: '$20,000?', 27.0: '', 31.6: 'R34,', 32.8: 'R34'}), zoom=1.15)
# agent00_m10 (Agent00 2971414202 @4:44:20): first Fortnite games of the night: 'how do I double jump?' -> chat 'told me
# the wrong controls' -> 'There's no way this guy killed me'.
R_FN = [[8.6, 12.0], [14.5, 20.3], [30.9, 36.1], [52.0, 61.0]]
P['fb_fortnite'] = plain('agent00_m10', "Agent00 Said Chat Gave Him the Wrong Fortnite Controls 🎮", R_FN,
    rep=clean('agent00_m10', R_FN, {35.1: 'Chat', 32.7: '', 33.2: ''}))
# rs_m08 (Ray 2954033079 @3:23:30): Ray tries a trick shot on the AMP court for a clip: 'That's an L clip' -> '... that's
# a good clip, yes or no?' -> 'Airball? That's an airball? See, I'm gone.'
R_AIR = [[3.8, 8.6], [54.0, 60.2], [62.3, 66.2]]
P['fb_airball'] = plain('rs_m08', "Ray Tried a Trick Shot on the AMP Court and Airballed 🏀", R_AIR,
    rep=clean('rs_m08', R_AIR), zoom=1.1)
# rt_m09 (Ray 2962531583 'FINDING TYLIL A CRIB WITH RAKAI', 18 Dec, @4:15:30): end of the move-in stream: Ray, Rakai
# and Tylil hold hands and one of them prays over the new crib ('watch over this crib ... happy holidays ... Amen').
R_PRAY = [[4.3, 27.1], [36.8, 54.0]]
P['fb_prayer'] = plain('rt_m09', "Ray, Rakai and Tylil Said a Prayer Over the New Crib 🙏", R_PRAY, rep=clean('rt_m09', R_PRAY))
# agentw_1985 (Agent00 2971414202 @0:33:05, react paused on a dark snowy still): 'streaming doesn't make that much money,
# YouTube does' -> a business spends on itself, it's not a W2 job -> 'even if he made 20k I bet he spent 10'.
R_BIZ = [[24.3, 26.9], [34.2, 52.5]]
P['fb_biz'] = plain('agentw_1985', "Agent00 Explained Why Streamers Making $20K a Month Go Broke 🤔", R_BIZ,
    rep=clean('agentw_1985', R_BIZ, {26.2: '', 38.3: 'W-2', 40.4: '$500,000', 40.8: '', 42.4: '$300,000', 43.1: '', 47.3: '$20K,'}))
