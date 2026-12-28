# ---- FACEBOOK-only plain clips (28 Dec) ----
# rc_m03 (Ray 2953316225 'SHOPPING FOR RAKAI FIRST CAR', 8 Dec, @2:05:00): in the car, a crew member preaches 'being early
# means you're on time, being on time means you're late. Snap, snap' -> 'let's lock in' -> gets roasted: 'you threw up on
# your carpet ... you don't know how to clean a carpet. That's 21 years old' -> 'I don't got nothing to say. You killed me'
R_EARLY = [[3.3, 9.6], [15.5, 21.0], [22.4, 23.2], [32.5, 35.9], [39.5, 43.55], [45.2, 56.5], [63.1, 64.6]]
P['fb_early'] = plain('rc_m03', "Ray's Car Got a Speech on Being Early, Then a Roast 😂", R_EARLY, rep=clean('rc_m03', R_EARLY), zoom=1.1)
# rf_m06 (Ray 2951552817 furniture VOD, 7 Dec, @2:17:05): someone kept calling the store on Ray and Rakai -> 'we gotta leave, so
# we can't buy nothing' -> 'every time I'm out, nothing happens ... why do you have to call though? That is corny'
R_STORE = [[3.6, 10.0], [13.3, 17.0], [19.3, 24.0], [29.4, 39.4]]
P['fb_store'] = plain('rf_m06', "Ray and Rakai Had to Leave the Store Without Buying Anything 😬", R_STORE, rep=clean('rf_m06', R_STORE, {33.9: 'out,', 36.1: 'out,'}), zoom=1.1)
# ro_m05 (Ray 2950428392, 5 Dec, @0:46:05): house tour: 'you ain't got no closet?' -> 'he doesn't utilize them' -> 'why does it
# smell like that? That doesn't smell like your armpit' -> 'this is my bathroom, that's his bathroom' (sexual line @70+ cut)
R_BATH = [[0.0, 9.0], [13.8, 17.6], [22.7, 32.0], [33.1, 35.5]]
P['fb_bath'] = plain('ro_m05', "Ray Gave a Tour of His New Crib's Messiest Room 🤢", R_BATH, rep=clean('ro_m05', R_BATH, {12.4: '', 12.6: '', 12.7: ''}), zoom=1.1)
# rf_m09 (Ray 2951552817 furniture VOD, @2:42:20): Ray tries to remember being in his mom's stomach: 'Rakai, what's your first
# memory, bro?' -> 'can I forget how I came out?'
R_WOMB = [[68.1, 72.4], [73.7, 85.0]]
P['fb_womb'] = plain('rf_m09', "Ray Asked Rakai If He Remembers Being Born 🤔", R_WOMB, rep=clean('rf_m09', R_WOMB, {76.3: 'Rakai,'}), zoom=1.1)
# rb_m11 (Ray 2959828521 'BUYING A BUNKBED TODAY', 15 Dec, @3:37:40): in a store parking lot Ray asks a woman if she has a kid who
# plays Lego, gives her the $89 Lego set he just bought for her cousin, she takes a selfie with him (ends before the truck guy)
R_LEGO = [[5.9, 9.0], [15.0, 31.3], [32.7, 49.0]]
P['fb_lego'] = plain('rb_m11', "Ray Gave a Stranger a Lego Set for Her Cousin 🎁", R_LEGO, rep=clean('rb_m11', R_LEGO, {15.4: 'little'}))
# rk_m06 (Ray 2958022782 dog-sitting VOD, 13 Dec, @2:17:50): Ray dog-sits Rakai's puppy Glitch: 'did he pee? ... Chat, is that
# pee, yes or no?'
R_PEE = [[0.6, 7.6], [16.8, 24.2], [27.0, 31.4]]
P['fb_glitch'] = plain('rk_m06', "Ray Asked Chat If Rakai's Puppy Peed in His Car 🐶", R_PEE, rep=clean('rk_m06', R_PEE, {1.2: 'pee?', 1.8: 'pee?', 4.5: 'pee,', 7.2: 'pee,', 17.1: 'pee,', 21.1: 'pee.', 23.5: 'pee,', 28.7: 'pee'}), zoom=1.1)
# rc_m00 (Ray 2953316225 first-car VOD, @0:33:50): Rakai's first car: 'small car, like a Cyber' -> 'I already have a Cyber' ->
# chat suggestions: 'Mercedes, Honda Civic, Tesla, Mini Cooper?' -> 'you keep playing on my cars though'
R_CARS = [[36.9, 40.0], [43.2, 47.6], [76.8, 78.6], [79.2, 89.9]]
P['fb_cars'] = plain('rc_m00', "Chat Picked Rakai's First Car and It Was a Mini Cooper 🚗", R_CARS, rep=clean('rc_m00', R_CARS, {39.5: 'Cybertruck.', 46.0: 'Cybertruck,'}), zoom=1.1)
