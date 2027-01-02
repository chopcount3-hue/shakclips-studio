# ---- FACEBOOK-only plain clips (2 Jan 2027) ----
# Agent00's fresh 'FIRST STREAM OF 2027' (2975154849) windows m01/m02/m04/m10/m13/m15 were all rejected (slurs on almost every
# line, sexual talk in m02/m04), so the 10 are Jynxzi 5 (fresh VOD) + CaseOh 5 (three older VODs with room).
P['fb_jx_face'] = plain('jxw_1030', "Jynxzi Begged His Mods to Turn Off the AI Face Filter 😭", R_K1, rep=REP_K1, zoom=1.25)
P['fb_jx_brilliant'] = plain('jynxzi_m07', "Jynxzi Was Sure It Was a Brilliant, Then His Queen Was Gone 😳", R_K2, rep=REP_K2)
P['fb_jx_draw'] = plain('jynxzi_m09', "Jynxzi Told His Chess Opponent 'I Love You, Man' to Get a Draw 🙏", R_K3, rep=REP_K3)
# jynxzi_m06 (VOD @1:17:35, chat laugh peak 11.7): 'I didn't blunder my TikTok account, bro ... this app has no security' ->
# 'Yo, if this camera shuts off one more goddamn time!' -> the camera cuts to black / Elgato 'NO SIGNAL' -> HiVis: 'I guess
# some could say your TikTok got checkmated'.
R_CAM = [[21.5, 25.0], [30.8, 32.1], [44.6, 48.2], [54.2, 59.5]]
P['fb_jx_camera'] = plain('jynxzi_m06', "Jynxzi Warned His Camera, Then It Shut Off Again 😤", R_CAM, rep=clean('jynxzi_m06', R_CAM, {54.8: 'Hi-Vis,', 54.9: ''}))
# jynxzi_m01 (VOD @15:50, clip 'No filter'): before jxw_1030: 'let me talk to you man-to-man' -> 'can we leave the trolling in
# 2026? ... now you're going hand-in-hand with AI' -> 'Skydive, remove this camera' -> 'you can't mute my stream' -> the
# stream drops to 'Connection lost, be back soon!'.
R_MODS = [[0.0, 2.7], [3.4, 4.4], [5.9, 12.3], [12.7, 15.8], [16.5, 22.5], [23.4, 24.7], [34.8, 40.5], [56.2, 59.6], [69.5, 77.0]]
P['fb_jx_mods'] = plain('jynxzi_m01', "Jynxzi Tried to Talk to His Mod Man-to-Man About the AI Filter 💀", R_MODS,
    rep=clean('jynxzi_m01', R_MODS, {6.8: 'Yo, Hi-Vis.', 7.1: '', 13.4: '', 13.6: "how's", 58.1: 'Hi-Vis,', 58.3: '', 58.6: 'Hi-Vis,', 59.1: ''}), zoom=1.2)
# cw540_2946 (CaseOh 2971825540 @49:26, top 7-day clip 'case fridge incident' 5.1k): IRL kitchen, the fridge door alarm beeps:
# 'You've been open? I paid the electricity bill. Quit crying in my ear ... Shut up, I'm doing a fridge tour.'
R_FR = [[0.8, 10.2], [13.6, 15.5], [22.7, 24.3]]
P['fb_case_fridge'] = plain('cw540_2946', "CaseOh Told His Fridge to Quit Crying in His Ear 🧊", R_FR, rep=clean('cw540_2946', R_FR))
# cw707_7822 (CaseOh 2970871707 @2:10:22, top clip 'forester' 9.3k): a Christmas-tree horror game: 'at least I found a nice
# Christmas tree. Hopefully the Forester won't get angry. We're dead. The Forester is gonna come kill us' -> 'Forester,
# Christmas tree lover. We got some explaining to do. Is he gonna run over here?'
R_FO = [[0.0, 10.0], [68.0, 92.0]]
P['fb_case_forester'] = plain('cw707_7822', "CaseOh Took the Christmas Tree and Now the Forester Is Coming 🎄", R_FO, rep=clean('cw707_7822', R_FO))
# c30_m04 (CaseOh 2972785726 @1:58:25, chat laugh/hype peak 20.7): a night-shift horror game hands him a flashlight and a
# walkie-talkie: 'That means we're gonna need it ... they're about to throw something crazy at me. I already know it.'
R_FL = [[18.3, 24.0], [26.0, 55.0]]
P['fb_case_flashlight'] = plain('c30_m04', "CaseOh Got a Flashlight and a Walkie-Talkie and Knew It Was Over 🔦", R_FL, rep=clean('c30_m04', R_FL))
# c30_m07 (same VOD @3:08:50, clip 'CaseOh X JJK' 61): the elevator game: 'Did I just see that correctly? What was that?' ->
# 'My name Kayso, I'm the new elevator guy. Anybody need a lift? Ain't nobody here?'
R_EV = [[103.4, 109.0], [111.7, 119.0]]
P['fb_case_elevator'] = plain('c30_m07', "CaseOh Is the New Elevator Guy and Nobody Needs a Lift 🛗", R_EV, rep=clean('c30_m07', R_EV, {112.2: 'CaseOh,'}))
# cw707_6845 (CaseOh 2970871707 @1:53:45, clip 'I guess we just cool with it' 6.5k): the farmhouse: 'Well, hello there, you old
# fart ... Who's a stinky boy, huh? Not me' -> 'Wow. So tiny ... I don't like you. I thought you was cute at first.'
R_HO = [[92.5, 95.5], [100.3, 104.0], [106.3, 118.0]]
P['fb_case_cute'] = plain('cw707_6845', "CaseOh Thought the Cat Was Cute at First 🐱", R_HO, rep=clean('cw707_6845', R_HO))
