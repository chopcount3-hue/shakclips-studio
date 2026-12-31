# ---- FACEBOOK-only plain clips (31 Dec) ----
P['fb_jx_blind'] = plain('jynxzi_m07', "GothamChess Turned Around and Named Every Piece on Jynxzi's Board 😳", R_K1, rep=REP_K1)
P['fb_jx_zug'] = plain('jynxzi_m04', "Jynxzi Asked GothamChess If 'Tempo the Zugzwang' Is Real 💀", R_K2, rep=REP_K2)
P['fb_case_friends'] = plain('caseoh__m06', "CaseOh Told Every Friend Who Ran 'Never Talking to You Again' 😂", R_K3, rep=REP_K3)
# jynxzi_m14 (VOD @3:44:55, the VOD's top clip 'LOL jynxzi mad' 2.9k): walks into a Fried Liver, rages ('most kindergarten
# move ever'), 'let's rage queue, let's lose 700 again'. Swears bleeped + blanked.
R_RAGE = [[35.7, 55.0], [57.5, 61.1], [63.2, 68.6], [72.1, 79.3]]
P['fb_jx_rage'] = plain('jynxzi_m14', "Jynxzi Fell for the Fried Liver Again and Lost It 😤", R_RAGE,
    rep=clean('jynxzi_m14', R_RAGE, {66.6: '', 38.2: '', 76.4: 'rage', 76.5: 'queue.', 80.5: 'queue'}), extra_bleep=[[66.5, 67.1], [38.1, 38.5]])
# jynxzi_m11 (VOD @3:20:45, top clip 'magnus blunderson strikes again' 270): 'Desperado ... then we win the rook' -> 'Wow,
# that's high-level chess' -> 'nice, trapped' -> 'I just tried to do the craziest play ever and then I hung a piece'.
R_HL = [[33.8, 45.3], [66.7, 70.1], [82.0, 85.6]]
P['fb_jx_hung'] = plain('jynxzi_m11', "Jynxzi Called It High-Level Chess, Then Hung a Piece 🤦", R_HL,
    rep=clean('jynxzi_m11', R_HL, {44.6: '-level', 45.0: 'chess.'}))
# jynxzi_m15 (VOD @4:00:45, end of stream): 'our opponent has blundered the game, we're back' -> 'and I trapped my queen' ->
# 'earlier this morning I was 724, now I'm 690' -> 'hardstuck 700 to 680'.
R_ELO = [[22.1, 31.2], [37.5, 38.4], [56.7, 61.5], [74.1, 80.5]]
P['fb_jx_elo'] = plain('jynxzi_m15', "Jynxzi Started the Day at 724 Elo and Ended at 690 📉", R_ELO,
    rep=clean('jynxzi_m15', R_ELO, {78.5: 'hardstuck'}))
# caseoh__m10 (VOD @3:45:45, top clip '"OH you mean this' 847 + 'pizza stuck'): pizza game, pepperoni instead of ham ->
# 'give that one to the stray cats' -> 'the pizza toss is frying me. Oh, you mean this?'
R_PZ = [[0.0, 8.0], [17.5, 24.3], [25.4, 26.6], [28.3, 32.5], [42.9, 45.3]]
P['fb_case_pizza'] = plain('caseoh__m10', "CaseOh Put Pepperoni on a Ham Pizza and Fed It to the Cats 🍕", R_PZ,
    rep=clean('caseoh__m10', R_PZ))
# caseoh__m05 (VOD @3:07:30): 'Marcus, shut up. I hate all of y'all. Y'all left me to die' -> the lights -> 'He went around and
# turned them off. Living room, hall, porch. Same order as my dad, every night.' (game story)
R_LT = [[2.3, 8.3], [12.0, 14.0], [22.3, 23.8], [25.5, 33.0]]
P['fb_case_lights'] = plain('caseoh__m05', "CaseOh Figured Out Who Kept Turning Off the Lights 👀", R_LT,
    rep=clean('caseoh__m05', R_LT))
# caseoh__m07 (VOD @3:10:40): 'Chat, worst friend group in any game ever' -> upstairs hatch was shut -> 'It had a bed, a lamp,
# a phone ... How long was he living up here? ... a speaker magnet, a big one'.
R_AT = [[13.6, 23.3], [39.7, 45.4], [70.4, 71.4], [75.1, 82.7], [85.1, 86.8]]
P['fb_case_attic'] = plain('caseoh__m07', "CaseOh Found Out Someone Was Living Upstairs 😱", R_AT,
    rep=clean('caseoh__m07', R_AT))
# caseoh__m00 (VOD @1:10:10, trivia game): a 'My Fair Lady' squeaky-instrument video he can't unsee: 'it has over a million
# views on YouTube ... he goes like, my fair lady, and he starts squeaking ... I wish I'd have never seen it'.
R_FL = [[0.0, 12.3], [24.9, 28.3], [56.6, 62.9], [66.5, 75.0]]
P['fb_case_fairlady'] = plain('caseoh__m00', "CaseOh Still Can't Unsee the 'My Fair Lady' Video 😭", R_FL,
    rep=clean('caseoh__m00', R_FL))
