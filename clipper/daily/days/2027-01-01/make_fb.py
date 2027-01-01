# ---- FACEBOOK-only plain clips (1 Jan 2027) ----
P['fb_jx_boa'] = plain('jynxzi_m05', "Jynxzi Told Hikaru He Plays Like a Boa Constrictor 🐍", R_K1, rep=REP_K1)
P['fb_jx_queens'] = plain('jynxzi_m04', "Jynxzi Had 7 Queens Against Hikaru and Still Got Checkmated 😳", R_K3, rep=REP_K3)
P['fb_agent_car'] = plain('agent00_m00', "Agent00 Drove a Car That's Legal to Drive but Not to Own in America 🚗", R_K2, rep=REP_K2)
# jynxzi_m06 (VOD @2:19:30, chat laugh peak 14.4): Hikaru's advice after a blunder game: 'take five minutes and go vape,
# whatever' -> Jynxzi: 'people are going to think I actually vape' -> Hikaru: 'oh, sorry, I thought that was a thing ...
# your chat says you always take a break to vape, I didn't know it was a joke. Sorry ... my bad, sorry about that, sorry man'.
R_VP = [[37.6, 39.0], [43.6, 47.7], [55.5, 58.9], [59.2, 60.0], [62.1, 63.9], [64.2, 66.0], [67.4, 70.2], [74.9, 79.4]]
P['fb_jx_vape'] = plain('jynxzi_m06', "Hikaru Told Jynxzi to Go Take a Vape Break, Then Said Sorry 5 Times 😅", R_VP,
    rep=clean('jynxzi_m06', R_VP, {65.8: 'Hikaru?'}))
# jynxzi_m02 (VOD @1:07:15, start of the 10-queens match): 'Yo, clip this, screenshot it' -> 'I'm very excited for this match'
# -> Hikaru: 'you have chances. I'm not feeling great about your chances, but you have chances' -> 'so you're actually genuinely
# confident you'll win with a 56 material deficit?'
R_10Q = [[60.0, 64.0], [69.4, 72.0], [72.8, 77.2], [78.1, 84.5]]
P['fb_jx_10q'] = plain('jynxzi_m02', "Hikaru Gave Jynxzi 10 Queens and Still Asked If He Was Confident 👀", R_10Q,
    rep=clean('jynxzi_m02', R_10Q, {68.5: '', 68.8: '', 69.1: ''}))
# agent00_m04 (VOD @0:40:15, clip 'WOAHHHH' 36): the car's steering wheel controls a racing game on the dash screen and the
# air suspension moves the whole car with the game: 'at this point they're just showing off, and I'm not mad at it'.
R_GM = [[0.8, 6.9], [20.2, 26.9], [40.2, 53.6], [54.3, 59.3], [61.5, 67.5], [72.1, 74.0]]
P['fb_agent_game'] = plain('agent00_m04', "Agent00's New Car Moves With the Video Game He's Playing on the Dash 🎮", R_GM,
    rep=clean('agent00_m04', R_GM))
# agent00_m11 (VOD @2:04:10, end of his last stream of 2026, clips 'w motivation' 15 + 'Stay Motivated' 4): 'You will never
# need their approval ... next year, if you want to go to the moon, put that down ... write it down and then spend the entire
# year chasing it ... dig deeper, lock in and keep chasing it'. Swears bleeped + blanked.
R_MO = [[3.2, 9.9], [11.4, 16.3], [16.5, 24.3], [24.3, 29.0], [30.1, 36.9]]
P['fb_agent_goals'] = plain('agent00_m11', "Agent00's Advice for 2027: Write It Down and Chase It All Year 🔥", R_MO,
    rep=clean('agent00_m11', R_MO))
# c30_w11790 (CaseOh 30 Dec VOD 2972785726 @3:16:30, top 7-day clip 'woman elevator' 8.0k): a horror elevator game, an NPC
# woman has the whole corridor to get in and stops mid-stride: 'I literally waited ... left her to die? ... he had plenty of
# time' -> the replay: 'look how much time she has ... she was home free and she stopped mid stride'. 47-70 s (his Twitch
# dashboard) not used.
R_EL = [[14.0, 24.5], [25.6, 29.2], [40.5, 46.0], [75.0, 88.5]]
P['fb_case_elevator'] = plain('c30_w11790', "CaseOh Waited for Her and She Still Missed the Elevator 😤", R_EL,
    rep=clean('c30_w11790', R_EL, {26.9: 'conscience,'}))
# c30_m09 (same VOD @4:04:30, clip "don't speak too soon" 165): The Christmas Shift ending: 'Santa at the window ... second
# floor. He's either super tall or he got a ladder or he can float' -> 'He followed you home ... he's in the house, we're
# dead' -> 'Oh, there's no one there' -> 'Don't speak too soon' -> Santa behind him.
R_SA = [[11.7, 23.0], [25.4, 29.0], [30.3, 41.0], [43.4, 48.2]]
P['fb_case_santa'] = plain('c30_m09', "CaseOh Said 'There's No One There' and Santa Was Right Behind Him 🎅", R_SA,
    rep=clean('c30_m09', R_SA))
# jynxzi_m13 (VOD @3:59:00, clip 20 views): a won endgame: 'we're gonna create a bastion with the bishop and activate our
# king ... now it's over ... beautiful boys' -> stalemate: 'this is absolutely insane, how is it always a stalemate ... that
# game was totally over'. Swear bleeped + blanked.
R_ST = [[11.9, 16.0], [20.4, 22.0], [23.1, 26.0], [30.0, 31.0], [57.5, 72.6]]
P['fb_jx_stalemate'] = plain('jynxzi_m13', "Jynxzi Lost a Won Endgame to a Stalemate 🤦", R_ST,
    rep=clean('jynxzi_m13', R_ST, {71.5: 'high', 71.7: 'fives'}), extra_bleep=[[58.5, 59.0]])
