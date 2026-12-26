# agentw_480 (Agent00's desktop VOD @0:08:00, top 24 h clip 'cus i can' @540): the mods' slides open on an ornament with
# Duke Dennis' photo: 'Why is Duke Dennis on the ornament? ... you call me the glazer, but you're the glazer' -> 'Why are
# you yelling?' 'Because I'm in a house by myself and I can' (slur @14.7 cut: ranges end 14.2 / start 16.4)
R_GLZ = [[2.7, 14.2], [16.4, 25.1], [27.4, 31.2], [39.6, 48.1]]
P['fb_glazer'] = plain('agentw_480', "Agent00 Found Duke Dennis on His Mods' Christmas Slide 👀", R_GLZ, rep=clean('agentw_480', R_GLZ, {4.9: 'ornament?', 39.3: ''}))
# agent00_m10 (@1:45:20): the mods' last slide: 'Us mods wanted to do something a little different this year ... your gift
# is a bit delayed and hasn't been shipped yet' -> 'Aw, W list' (slur @52.3 cut)
R_MOD = [[22.4, 50.9]]
P['fb_modgift'] = plain('agent00_m10', "Agent00's Mods Turned the Tables With a Gift for Him 🥹", R_MOD, rep=clean('agent00_m10', R_MOD))
# ---- Fanum day-4 VOD 2965103029 (AMP 7 Days DAY 4 'Doug Doug' drive-thru challenge, 21 Dec), chat x1530 w390 h340 blurred
# fanum_m11 (@3:31:25, community clip 'Fanum got arrested on stream'): police stop the car: 'Your tag is three years
# expired' -> 'can I see your ID' -> 'Y'all streamers or something?' 'Yes, sir.' (no officer on camera; slurs @4.2, @55.3 cut)
R_TAG = [[10.7, 14.4], [17.6, 33.2], [38.3, 41.6], [45.0, 48.8]]
P['fb_tag'] = plain('fanum_m11', "Fanum's Car Got Pulled Over for a 3-Year Expired Tag 🚓", R_TAG, rep=clean('fanum_m11', R_TAG))
# fanum_m00 (@0:20:20, 79 community clips): Agent00 and the crew measure their foreheads in fingers: 'This is 10 fingers,
# gang' -> 'how much fingers is mine? One, two, three, four' -> 'I'm an NBA player when I sit next to you'
R_FOR = [[0.0, 10.6], [25.2, 41.0]]
P['fb_forehead'] = plain('fanum_m00', "AMP Measured Their Foreheads in Fingers on Day 4 😂", R_FOR, rep=clean('fanum_m00', R_FOR))
# fanum_m08 (@2:58:00): Fanum and Chris try the challenge drink in a parking lot: 'why is it so bad?' -> 'I can't breathe'
# -> Fanum leans on a van -> 'I wanna go home' (slur @5.6 cut)
R_DRK = [[0.0, 5.3], [7.3, 14.0], [19.2, 23.2], [34.0, 39.6], [58.0, 61.5]]
P['fb_drink'] = plain('fanum_m08', "Fanum Tried the Worst Drink of AMP's Doug Doug Day 🤢", R_DRK, rep=clean('fanum_m08', R_DRK, {21.9: "It's", 22.3: 'a', 22.5: 'hospital.'}))
# fanum_m06 (@1:17:50): donut stop in the car: 'Now the diet starts tomorrow' -> 'Hey, cameraman can eat too! You want this
# jelly doughnut, my boy?' (slurs @14.4, @31.1 cut)
R_DNT = [[21.4, 24.6], [38.1, 46.9]]
P['fb_donut'] = plain('fanum_m06', "Fanum Made Sure the Cameraman Got a Donut Too 🍩", R_DNT, rep=clean('fanum_m06', R_DNT, {44.7: 'I', 44.8: 'eat'}))
# ---- Fanum day-7 VOD 2967891593 (AMP Secret Santa, 24 Dec), fanumw_14775 (@4:06:15): Fanum unwraps his gift: 'Cartier?'
# -> 'Whoa! ... Nah! Nah!' -> Cartier glasses on -> 'Oh my goodness! That's you.' (slurs after 58.8 cut)
R_CRT2 = [[18.0, 23.0], [28.9, 41.6], [47.7, 56.4]]
P['fb_cartier'] = plain('fanumw_14775', "Fanum Opened Cartier Glasses for Secret Santa 😎", R_CRT2, rep=clean('fanumw_14775', R_CRT2, {21.4: 'Cartier', 33.3: 'Cartier?', 34.1: '', 35.9: '', 47.8: 'Hold', 48.4: 'on.', 48.9: '', 49.1: '', 49.3: '', 52.6: "It's", 52.8: 'work!'}))
