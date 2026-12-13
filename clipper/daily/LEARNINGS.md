# Shak Replay – editing playbook that improves every day

Read this whole file BEFORE picking clips or writing plans. Every daily run ends by updating it (see RUNBOOK_GTA.md step 9).
Keep "Current rules" short (at most 15 bullets). A rule gets here only after 3+ videos back it up; delete rules the data stops
supporting. Everything not proven yet is an experiment.

## Current rules (apply every day)
1. English streamers first (US audience pays the highest RPM). Non-English only if the moment needs no words.
2. Payoff first: open every Short with a 2.5-3 s teaser of the best moment (the rage line, the fail, the reaction), then rewind.
3. Cut to the dialogue: keep the lines that tell the story; land at 15-20 s (length test closed 27 Nov: 17 s 978 vs 22 s 229) (24 Nov: Speed 18 s 3,044 views and 88.8% viewed;
   Jshrobz 24 s 1,072, DarkViper 20 s 972 vs Dunc 33 s 634, ohnePixel 31 s 9). Longer only when the back-and-forth needs it.
4. Something new on screen at least every 3 s (note, emoji, face zoom, punch, shake, cut): the originality check allows 4 s max.
5. 'Fit' style since 25 Nov (owner): whole stream picture on its blurred copy, fixed white title box, captions below,
   fast face zooms (zoomto) on reactions. No branded frame.
6. Title = streamer NAMES first + what happened + 1 emoji, under 60 characters, then #<streamer> hashtags + #shorts. Never put
   the punchline in the title, never make a game the topic. (Name test 23 Nov: named Shorts got feed pushes, the unnamed one 9 views.)
7. Kai Cenat / IShowSpeed / AMP stream moments (owner, 25 Nov), found from chat laugh/hype spikes + community clips
   (streams.py). Skip a moment that 3+ channels (or one 100k+ copy) already posted.
8. Ad-safe only: no sexual content or nudity, real violence or slurs; bleep strong swears (lib.bleeps does it from the transcript).
12. Owner, 12 Dec: "upload latest and trending videos of ishowspeed and kai cenat, your videos don't go viral". Data to 12 Dec:
    Speed Shorts = 6 of the top 8 (8-25k views, even from weeks-old streams); Kai/Agent00 Shorts ~1k (huge competition:
    a Kai clip only wins if it is the trending event and posted fast). Daily: 1 trending-event Short + >= 1 Speed Short
    (RUNBOOK 'TRENDING FIRST', streams.py trending, trending.txt).
11. Owner, 3 Dec: "your shorts are not good don't make this much camera movements and sfx is very much" -> calm style:
    still `hold` framing per cut, <= 2 slow pushes (<= 1.8x), no shake/punch/flash, <= 3 sfx, silent notes, <= 4 notes,
    <= 2 stickers (lib.calm() enforces it). The 1 Dec Speed Short had 6 zooms at 2.6-3x, a punch, a shake and 13 sfx in 19 s.
10. Owner, 3 Dec: "Don't make long form videos from tomorrow make 3 shorts only" -> 3 Shorts a day (11:00, 15:00, 18:00 ET),
    no long video, no thumbnail.
9. (Paused since 3 Dec) Long videos (owner, 26 Nov): NO voiceover. Silent title card before every moment + captions, labels, slow-mo replays,
   flash/shake, owner SFX, music bed (RUNBOOK step 6). Thumbnails: 'scene' style in 4K (thumb_scene.py --4k, step 6b).
12. Speed-with-people moments (6 Dec, confirmed 7 Dec with 7 videos): every Speed Short past 2.5k has Speed reacting to ANOTHER person or chat talking to him (danny 18k @16 h, kid 19k, squad 9.1k, ending 15k, crash 16k, fake 4.2k); Speed alone with the game/NPCs stalls at 1-1.5k (froze, epic, throne).
13. IRL Speed (8 Dec, 4 videos; 9 Dec): Speed's IRL streams with real people are a first-class source (danny 24k @64 h, dog 15k @33 h, winner 2.5k, fur 2.3k: all above the Kai band). The two breakouts are Speed BLUFFING / messing with a stranger (calls an unknown 'Danny', asks a daycare for a dog he doesn't have); a stranger styling him (fur) stays ~2k. Look for Speed's never-used IRL Twitch VODs with `pick --days 75` (--days 40 misses late-Oct ones).
10. Speed first (29 Nov, confirmed 1 Dec with 5 videos): Speed-centred moments are the only breakouts, with or without Kai
   (speed_crash 16,000 @88 h, speed_ending 11,000 @40 h and speed_car 6,900 @33 h = Speed SOLO, speed_save 3,000);
   Kai-only moments stall at 0.8-1.8k (kai_bag 1,800, kai_wasted 1,300, kai_chase 832 @57 h).

## Sunday reviews
### /yt-audit 2026-12-13 (ONE fix)
- Fix: speed of reaction to the week's event. The one Kai breakout of the channel (kai_glove 10.1k @12 h) is the week's trending event posted within ~2 days; every old-VOD Short this week sat at 1.1-1.9k (speed_sniper, kai_rules, agent_vanback, speed_tiger). This week the 11:00 ET slot always goes to the newest trending event (streams.py trending first, moments + pull of the newest VOD before anything else), even when its headline moments are farmed: take the side bits whose copies stay < 20k.
- Working, keep: (1) a second person who TALKS (guest, stranger, family) in every Short; (2) calm style + names first + 1 number + 😭 (title.py 94-100 every day); (3) 11/15/18 ET spacing.
- Not yet: no longer Shorts (today's 31-34 s are the cast's back-and-forth: watch if they lose to 20-25 s), no new layout, no long video (paused by owner). Comment triage still blocked (yt-dlp comments bot wall).
### /yt-plan week of 14-20 Dec (3 Shorts/day, vidIQ free limit)
| day | 11:00 ET | 15:00 ET | 18:00 ET | source |
|---|---|---|---|---|
| Mon 14 | newest trending event (Doomsday premiere week: Kai said he'll be at the premiere Monday) | Speed (newest Twitch VOD or unused IRL window) | trending event side bit / AMP with a guest | streams.py trending -> pick --days 4 |
| Tue 15-Thu 17 | Kai premiere / Doomsday-release stream if any | Speed with people | AMP crew IRL with a guest | trending.txt = DOOMSDAY, PREMIERE, AVENGERS |
| Fri 18-Sun 20 | follow the trending board | Speed | best of the week's events | vidIQ credits return 18 Dec: use vidiq_outliers + keyword_research once |
- Cost: ~1 h run time per day (one pull call for all windows). Avengers VOD 2956741889 still has m00/m01 (Funko Pop: 2.2M copy), m09 (Feige chair swap: 75k copy) and m04/m06 (Kai alone, Twitch recap) unused.
### /yt-audit 2026-12-06 (ONE fix)
- Fix: the 15:00 ET Kai-solo slot. 6 Kai-solo Shorts in a row sit at 0.8-1.3k (suit 1.3k, plane 974, getaway 1.1k, cyclist 1.0k, chase 836, bag 1.8k) while 9 of the last 12 Speed Shorts beat them. This week the middle slot goes to Kai ONLY when the moment is Kai with another person (a caller, a guest, Speed); otherwise it is a 3rd Speed moment from a different stream. Title packaging is not the problem: title.py scores 94-100 on all of them.
- Working, keep: (1) Speed + another person reacting (rule 12); (2) calm style: no loss vs energetic, and the two biggest 16 h reads came after it; (3) 11/15/18 ET spacing: no Short starved since 22 Nov.
- Not yet: no new layout (zoom=1.2 IRL fit is one test, not a change), no title-format change, no longs (paused). Last 10 titles all use "1 ___" or an all-caps verb + 😭: fine while numbers hold, but vary the number word next week if a 1-k band appears.
- Comments: yt-dlp --write-comments returned nothing (bot wall), so triage was skipped again.
### /yt-plan week of 7-13 Dec (3 Shorts/day, vidIQ free limit)
| day | 11:00 ET | 15:00 ET | 18:00 ET | source |
|---|---|---|---|---|
| Mon 7 | Speed IRL (2913223522 m08 fur-coat try-on / m01 "should I prank him") | Kai + another person (2950148853 m01 call, m05 kid caller with strict minor check) | Speed (2921253522 unused or new VOD) | streams.py pick --days 4 first |
| Tue 8-Wed 9 | follow the IRL vs game read | Kai only with a guest/caller | Speed with people | new Speed Twitch VODs via pick --days 40 |
| Thu-Sun | newest Kai/Speed VOD first; Speed-with-people moments | | | streams_done.json |
- Cost: ~1.5 h of run time per day. If sources run dry, Speed's older Twitch VODs (pick --days 60) before Fanum/Agent00.
### /yt-audit 2026-11-29 (ONE fix)
- Fix: the long videos. 9 longs, 0-3 views each, while Shorts get 1k-14k. Titles are fine (98/100 on title.py), so it is not wording: the long never gets a first viewer.
  This week: build each long around the stream that the best Short of the last 2 days came from, and in that Short's pinned comment (owner posts it) point to the long. The Shorts audience is the only audience we have.
- Working, keep: (1) names-first 15-20 s fit Shorts get the ~1k feed test every time; (2) Speed-misfortune moments break out (speed_crash 14k); (3) the 11:00/18:00 ET Short spacing (no Short starved since 22 Nov).
- Not yet: no third Short instead of the long (owner's call), no new layout tests, no extra hashtags: change one thing at a time.
- Last 10 titles: 6 of 10 were "$1M Race" titles from one stream; same shape every day = the channel reads as one stream. New streams each week.
### /yt-plan week of 30 Nov - 6 Dec (capacity: 3 uploads/day, vidIQ free limit)
| day | format | working title | promise | what exists |
|---|---|---|---|---|
| Mon 30 | 2 Shorts + long | new Kai/Speed VOD if any, else Speed "NOT ENDING TILL I FINISH" (2934870795) | Speed's misfortune moments | VOD on Twitch |
| Tue 1 | 2 Shorts + long | best new Kai/Speed collab/marathon VOD (pick --days 4) | the collab's biggest argument | streams.py pick |
| Wed 2 | 2 Shorts + long | Speed solo vs Kai+Speed winner of 29 Nov test | follow the numbers | stats.csv |
| Thu-Sun | 2 Shorts + long daily | newest stream first; Fanum/Agent00 only with a strict slur check | names + one event | streams_done.json |
- Cost: ~2.5 h of run time per day. If a day goes wrong, drop the long first (it has no reach yet), never a Short.

## Experiments (one new variable per day; record the result here)
| started | variable | variants | how judged | result |
|---|---|---|---|---|
| 2026-11-21 | baseline | squeex_trick: crash teaser + 5 ranges, 26 s, funny music | views and avg % viewed at 48 h | 1073 views / 16 likes @40 h (avg % not available) |
| 2026-11-21 (run 2) | streamer name in Short title | A: name first ("Speed...", "CaseOh...") vs B: no name ("This streamer...") | views at 24/48 h, A vs B average | CLOSED 23 Nov (~39 h): A speed_save 1506 vs B pixel_crash 9 (squeex, no name, 1073). A wins -> rule 6 |
| 2026-11-22 | Short length | A: 18-25 s (jshrobz_crash 23 s) vs B: 32-40 s (dunc_bike 32 s); both name-first titles, both framed | views + avg % viewed at 24/48 h | CLOSED 24 Nov: A jshrobz 1072 @39 h vs B dunc 634 @32 h. A (18-25 s) wins |
| 2026-11-23 | Short title form | A: question ("Why Did DarkViperAU Say 'It's My Bad'...?" 20 s) vs B: statement ("MoistCr1TiKaL Found the PERFECT Hiding Spot..." 27 s); both name-first, framed | views at 24/48 h | CLOSED 25 Nov: A ~1,000 @40 h (flat) vs B 924 @33 h. Tie: title form doesn't move the ~1k feed test; keep either |
| 2026-11-24 | music bed | A: funny/trap music at 0.07 vs B: no music (game audio + owner SFX); both 15-24 s, name-first, framed, shorts_creators | views + avg % at 24/48 h | CLOSED 26 Nov: A caseoh_plane ~1,000 @40 h vs B jynxzi_logo 43 @33 h (never got the feed test). A wins: keep the music bed at 0.05-0.08 |
| 2026-11-25 | Short length inside 15-24 s | A: 14-17 s (jynxzi_brake 17 s) vs B: 20-24 s (agent00_sf90 22 s); both music bed 0.07, name-first statement titles, framed | views at 24/48 h | CLOSED 27 Nov: A jynxzi_brake 978 @40 h vs B agent00_sf90 229 @33 h. A (14-17 s) wins; kai_wasted (16 s) 920 @9 h agrees |
| 2026-11-26 | 'fit' style (stream moments, blurred bg + title box + face zooms) vs the old framed GTA Shorts | kai_speed_rage (29 s, Kai+Speed $1M race) + 2nd fit Short; baseline = framed Shorts' ~1k @24 h | views at 24/48 h vs ~1k baseline | early 27 Nov: kai_speed_rage 1,100 @16 h, kai_wasted 920 @9 h (fastest 9 h read yet; framed B-side agent00 was 190 @9 h). Fit ≥ framed so far; CLOSED 28 Nov: kai_speed_rage 1,200 @40 h, kai_wasted ~1,000 @33 h, speed_crash 4,100 @16 h, kai_bag 1,200 @9 h. Fit ≥ framed (4 of 4 got the feed test, one 4x breakout): keep fit (rule 5) |
| 2026-11-27 | new stream / creator in the fit style | A: Kai+Speed interaction, both cams (speed_crash, 20.6 s) vs B: Kai solo win (kai_bag, 20.4 s); both fit, same stream | views at 24/48 h | CLOSED 29 Nov: A speed_crash 14,000 @40 h (channel record, ~9x) vs B kai_bag 1,600 @33 h. A wins -> rule 10 (Speed misfortune first) |
| 2026-11-28 | Short title wording (viral swipe structure) | A: two big names + one ALL-CAPS verb + 😭 ("Kai Cenat & Speed ...") vs B: one name + plain statement; both Kai+Speed both-cam interaction moments, fit, 15-20 s | views at 24/48 h | CLOSED 1 Dec: A speed_early 1,600 @64 h vs B kai_chase 832 @57 h. A ~2x, but neither broke the ~1-2k band: wording helps a little, the streamer decides |
| 2026-11-29 | Speed SOLO stream (no Kai on call) | A: speed_ending (Speed argues about his bad ending, talk-driven, 19.0 s) vs B: speed_car (friend wrecks his car while he's in the bathroom, situation-driven, 19.2 s); both Speed's 52-h marathon finale VOD, fit, ALL-CAPS-word titles | views at 24/48 h vs the ~1k feed test and the Kai+Speed Shorts | CLOSED 1 Dec: A speed_ending 11,000 @40 h vs B speed_car 6,900 @33 h. BOTH broke out (6-10x the Kai Shorts). Speed solo carries it; talk-driven slightly ahead. Rule 10 extended |
| 2026-12-01 | freshness vs Speed | A: Speed solo from an 11-day-old VOD (2934870795 "NOT ENDING TILL I FINISH") vs B: Kai's newest stream (2945762113, <12 h old, non-GTA, holiday stream); both fit, names first, 15-20 s | views at 24/48 h | early 2 Dec (owner re-uploads after the voice-lag fix): A speed_fake 1uEqFCQs3Wo 3,400 @~16 h vs B kai_suit b1OXiO5oQtc 994 @~9 h. Speed ahead; final read 3 Dec; CLOSED 3 Dec: A speed_fake 3,800 @~40 h vs B kai_suit 1,300 @~33 h. A ~3x: Speed's name beats freshness (rule 10 holds) |
| 2026-12-02 | how the setback is shown (both Speed solo, same 11-day-old VOD) | A: speed_froze, in-game story setback set up by NPC lines + Speed's reaction (17.6 s) vs B: speed_notend, Speed talking to chat about the fake ending (15.6 s); both fit, ALL-CAPS-word titles | views at 24/48 h |early 3 Dec: A speed_froze 1,500 @16 h vs B speed_notend 1,100 @9 h (both got the feed test, neither broke out yet); final read 4 Dec ; CLOSED 4 Dec: A speed_froze 1,500 @40 h (flat) vs B speed_notend 2,400 @33 h. B wins: Speed talking straight to chat beats an in-game setback told by NPC lines |
| 2026-12-03 | Speed on screen vs Speed OFF screen | A: speed_epic (Speed on cam, playful bit: fake-calls "Stephanie from Epic Games" for his friend's skin, 19.2 s, fresh non-GTA source: his Fortnite icon-skin stream 2928036561) vs B: speed_friend (Speed is in the bathroom, his friend accidentally plays the 48-h save and backs away hands up, 16.7 s); both fit, Speed's name first, ALL-CAPS word | views at 24/48 h | early 4 Dec: A speed_epic 1,100 @16 h vs B speed_friend 1,000 @9 h (B ahead per hour); CLOSED 5 Dec: A speed_epic 1,100 @40 h vs B speed_friend 1,000 @33 h, both flat. Tie: neither on- nor off-screen broke the ~1k band; what moves Speed past it is a talk-driven setback (notend 2.8k, fake 4.1k) |
| 2026-12-04 | CALM style day 1 (owner, 3 Dec: still hold framing, <= 2 slow pushes, <= 3 sfx) + first 15:00 ET Short | A: speed_throne (Speed talk-driven brag, 27.5 s) vs B: kai_plane (30.8 s) + kai_getaway (28.4 s), Kai solo fails from his never-clipped 3.2M first-time stream; all calm, 27-31 s | views at 24/48 h vs the energetic-style baseline at the same age (Speed 1-4k, Kai 1-1.8k) | early 5 Dec: speed_throne 1,100 @16 h, kai_plane 921 @12 h, kai_getaway 1,000 @9 h: all got the feed test; calm is NOT worse than energetic so far (same ~1k band); final read 6 Dec ; CLOSED 6 Dec: speed_throne 1,300 @40 h, kai_plane 974 @36 h, kai_getaway 1,100 @33 h (same band as energetic), and the 5 Dec calm Speed Shorts broke out (kid 9.7k @16 h, squad 3.8k @9 h). Calm costs nothing: keep rule 11 |
| 2026-12-05 | Speed moment EMOTION (both calm, talk-driven, same fresh non-GTA VOD 2921253522) | A: speed_kid (a random kid teammate tells Speed "God loves you" after Speed refuses to add him, feel-good, 26.6 s) vs B: speed_squad (Speed leaves his trolling squad mid-drop on his "last game", rage/misfortune, 27.6 s); control kai_cyclist (Kai solo, NPC-driven, 31.5 s) | views at 24/48 h | early 6 Dec: A speed_kid 9,700 @16 h (best 16 h read ever, 2.4x speed_crash's 4.1k) vs B speed_squad 3,800 @9 h (also a breakout); control kai_cyclist 1,000 @12 h. Both Speed emotions break out; feel-good ahead per hour (~600/h vs ~420/h). Final read 7 Dec ; CLOSED 7 Dec: A speed_kid 19,000 @40 h vs B speed_squad 9,100 @33 h (control kai_cyclist 1,100 @36 h). Both break out; feel-good keeps a ~2x lead. Emotion matters less than Speed + another person: rule 12 |
| 2026-12-06 | IRL Speed (NYC $250K find-me stream 2913223522, real people, no game) vs the game-stream Speed baseline | A: speed_danny (Speed calls a 'Danny' he admits he doesn't know, 30.1 s) + speed_winner (who really found him: a guy who works in the building, 29.3 s); control kai_pressed (Kai solo full cam, fresh 5 Dec stream, caller presses him, 26.6 s); all calm, zoom=1.2 instead of hold framing | views at 24/48 h vs game-stream Speed (1-10k) | early 7 Dec: A speed_danny 18,000 @16 h (best 16 h read ever, ~2x speed_kid's 9.7k) and speed_winner 1,400 @9 h; control kai_pressed 1,200 @12 h. IRL Speed can beat the game streams; final read 8 Dec ; CLOSED 8 Dec: A speed_danny 24,000 @40 h + speed_winner 2,500 @33 h vs control kai_pressed 1,200 @36 h. IRL Speed with strangers >= game Speed (danny beats speed_kid's 20k at a younger age) -> rule 13 |
| 2026-12-07 | IRL Speed: WHICH kind of stranger moment (same NYC VOD 2913223522, both calm, zoom=1.2) | A: speed_fur (fit check with a stylist, chat votes 'hell nah', 25.7 s) vs B: speed_dog (Speed bluffs a dog daycare: 'here to pick up my dog Tony', 24.7 s); control kai_mic (Kai + Ebro on voice chat who never answers, 24.0 s) | views at 24/48 h | early 8 Dec: A speed_fur 2,100 @16 h vs B speed_dog 1,400 @9 h (per hour ~130 vs ~155: even); control kai_mic 1,100 @12 h. Neither near danny's 18k @16 h; final read 9 Dec ; CLOSED 9 Dec: B speed_dog 15,000 @33 h (2nd wave) vs A speed_fur 2,300 @40 h; control kai_mic 1,500 @36 h. B wins ~6x: Speed bluffing strangers > strangers doing something to Speed (rule 13) |
| 2026-12-08 | IRL Speed at NIGHT with his crew (never-used haunted-house VOD 2911712860, night-vision) : which bit | A: speed_door (pure scare: he bolts and begs 'somebody close that door', 28.5 s) vs B: speed_ghost (talk-driven: interrogates a 'ghost' through a medium's headphones, dark picture, 30.7 s) + speed_jeffy (Jeffy puppet asks the ghost bell 1 question, ends on the stream's real CONNECTION LOST, 29.6 s); no Kai (no Kai-with-guest moment available) | views at 24/48 h | early 9 Dec: A speed_door 1,100 @16 h vs B speed_ghost 1,000 @12 h + speed_jeffy 1,700 @9 h (jeffy fastest per hour, ~190/h). All in the feed-test band so far; final read 10 Dec ; CLOSED 10 Dec (RSS exact views): B speed_jeffy 2,586 @33 h vs A speed_door 1,129 @40 h and B speed_ghost 1,123 @36 h. The talk bit with ANOTHER character (Jeffy) wins ~2.3x; a pure scare and a dark one-sided interview stay at the ~1.1k feed test |
| 2026-12-09 | Speed + STRANGER vs Speed + his CREW (same haunted-house VOD 2911712860, calm, zoom=1.2) | A: speed_mask (Speed confronts a masked figure in the yard: 'who are you? are you a fan?', 23.2 s) + B: speed_tour (the house guide's ghost stories, Speed 'let's get out of here' x3, 24.5 s) vs control speed_cramp (Speed + crew: cramp vs 'spiritual reaction', 27.5 s) | views at 24/48 h | early 10 Dec (RSS): A speed_tour 2,376 @16 h + speed_mask 1,387 @9 h vs control speed_cramp 1,543 @12 h. Per hour tour ~150/h, mask ~155/h, cramp ~130/h: stranger slightly ahead; final read 11 Dec ; CLOSED 11 Dec (RSS): A speed_tour 3,124 @40 h + speed_mask 1,770 @33 h vs control speed_cramp 1,848 @36 h. The talking stranger (guide) wins ~1.7x; a silent/masked stranger = the crew. What counts is a second person who TALKS to Speed |
| 2026-12-10 | AMP / Kai with ANOTHER person from <1-day-old streams vs an old-VOD Speed control (Speed IRL sources mined out) | A: agent_van (Agent00 shows Ray his smoking 1994 Japanese van, IRL, 9 Dec stream, 31.1 s) + B: kai_mom (Kai's mom calls crying after the Kai x Avengers news, 9 Dec stream, 31.7 s) vs control speed_sniper (Speed vs a stream sniper in Fortnite, 6 Nov VOD, 26.2 s); all calm | views at 24/48 h vs the Kai band (1.1-1.5k) and Speed game band (1-2.5k) | early 11 Dec (RSS): A agent_van 1,808 @12 h (~150/h, fastest of the day) + B kai_mom 1,116 @9 h (~124/h) vs control speed_sniper 1,085 @16 h (~68/h). Fresh AMP/Kai-with-another-person beat the old-VOD Speed game control per hour; final read 12 Dec ; CLOSED 12 Dec (RSS): A agent_van 2,472 @36 h vs B kai_mom 1,182 @33 h vs control speed_sniper 1,146 @40 h. Fresh AMP crew IRL with another person wins ~2x; Kai + family stays in the Kai band; old-VOD Speed game = floor |
| 2026-12-11 | AMP SEQUEL vs AMP standalone (both Agent00 2953966437, 9 Dec, IRL with Ray) | A: agent_tourney (Valkyrae on speaker in the van: tournament is for players who are 'garbage, brand new', Ray chimes in, 30.9 s) vs B: agent_vanback (sequel to agent_van: Ray drives Agent's new van live on his own stream, 17.0 s); control kai_rules (Kai + mom again: movie-night rule, mom says 'DC Nation', 33.1 s) | views at 24/48 h vs agent_van 1.8k @12 h | early 12 Dec (RSS): A agent_tourney 2,143 @16 h (~134/h) vs B agent_vanback 1,142 @9 h (~127/h); control kai_rules 1,446 @12 h (~120/h). Sequel = standalone per hour so far; final read 13 Dec ; CLOSED 13 Dec (RSS): A agent_tourney 2,676 @40 h vs B agent_vanback 1,880 @33 h; control kai_rules 1,804 @36 h. Standalone wins ~1.4x; a sequel rides on the first video's audience but does not beat a fresh bit |
| 2026-12-12 | TRENDING FIRST day 1 (owner, 12 Dec): a never-used Speed IRL VOD tied to the Marvel/Spider-Man week vs the trending Kai Marvel event | A: speed_tiger (Speed as Spider-Man + a kid's Tiger King story, 25.8 s) + B: speed_gwen (Speed + Spider-Gwen 'who is me?', 24.4 s), Speed Halloween Spider-Man VOD 2916135200 (31 Oct) vs T: kai_glove (Kai tries a prop maker's magnet glove, Marvel marathon 2954743322, week's #3 clip, 20.6 s) | views at 24/48 h vs Kai band (1.1-1.5k) and Speed IRL band (2-3k) | early 13 Dec (RSS): T kai_glove 10,138 @12 h (~845/h: best Kai Short ever, ~7x the Kai band, 360 likes) vs A speed_tiger 1,431 @16 h; B speed_gwen IYOQtRF91wc NOT in the RSS feed at 08:12 UTC (check it went public). The trending event beats old-VOD Speed by far; final read 14 Dec |
| 2026-12-13 | TRENDING day 2: same event 1 day later, which packaging | A: kai_xmen (Kai does the X-Men line for James Marsden + the cast, 33.5 s, copies <= 18k, Kai's name first) vs B: kai_pedro (Pedro Pascal shows Kai the hole Paul Rudd 'bit' in his shirt, 31.2 s, copies <= 6.2k, GUEST's name first); control speed_walt (Speed as Spider-Man meets a Walter White fan, old Halloween VOD, 24.9 s) | views at 24/48 h vs kai_glove 10k @12 h | pending |

Ideas queue (pick the top one when no experiment is running):
- long-video thumbnail words: emotion ("NOT READY") vs dare ("TRUST ME BRO") vs question ("WHY?!"); circle vs no circle
- hook_size 80 vs 104 (on 21 Nov the hook label looked small on the cam half of the split layout)
- upload spacing: 3+ h between Shorts vs 1 h (pixel_crash went out 1 h after speed_save and got 9 views)

## Craft notes (defects found in review and how they were fixed)
- 2026-12-13: a trending event gets farmed within 12 h: Avengers stream copies RDJ ending 4.2M/2.9M/366k, Mackie memes 4.2M/963k, 'shut up' 1M, Funko Pop 2.2M, Feige chair swap 75k/32k. Side bits with only small copies: Cyclops line (max 18k), Pedro's shirt (6.2k), Ant-Man 'not as small' (9.8k). Search the guest's name + 'kai cenat' for each cast member to find them.
- 2026-12-13: the cast segment's best bits straddle window edges (m13 ends as the Cyclops line starts; m14 ends mid Pedro story): hand-added kaiw_8625 / kaiw_9530 to cands.json and pulled them in one extra pull.py call (~1 min each). Whisper wrote James Marsden's 'Cyclops' as 'Sideclops' and 'Chat lock in' as 'check lock-in': fixed with rep.
- 2026-12-13: Kai's Avengers set: chat panel x1550-1920 y0-270 + viewer counter to y320; Speed's Halloween IRL panel x1620-1920 y0-300. One ffmpeg crop+boxblur(1540,0,380x330) covers both ($WORK/blur.sh pattern).
- 2026-12-12: Speed's Halloween Spider-Man IRL VOD 2916135200 is heavily farmed on YouTube: 'I'm Miles Morales, not Speed' (110k copy), Spider-Woman restaurant (27k + 19k), Biggie Smalls actor (62k + 27k), all rejected; dance battle copies are small (max 2.9k) but the battle plays with music (copyright risk) -> not used. Its scripted actor scenes end in staged knockdowns (m01/m02/m12/m13: a man lying on the sidewalk): keep ranges off them. m09 is Twitch-muted (-91 dB). Kept: m04 kid Tiger King story, m11 Gwen 'who is me'.
- 2026-12-12: Kai's Marvel marathon windows (2955651728 m01/m07/m10/m15) are film playback (copyright): only the gadget-maker segment of 2954743322 (26720-27170) has Kai talking with a guest. Speed's 'traumatized' 25k clip (2934967396 @11390) is the GTA 6 ending cutscene: gore + 'make babies' line -> rejected. Agent00 2955293844 'stealing my dream car' windows are slur-dense -> rejected.
- 2026-12-12: whisper heard 'Miles Morales' as 'Mountaineer Ellis' (m06): rep it if that window is ever used.
- 2026-12-12: the run spent ~5 h of wall time (many sequential pulls); the publish only just beat the 16:00 UTC slot. Pull every candidate window in ONE pull.py call right after the moments runs.
- 2026-12-11: added rayasianboy (Ray, AMP-tagged, 5k+ live) to stream_creators.txt; his 9 Dec car-shopping VOD 2954033079 had weak chat scores and the pulled windows were sexual talk (m03) or politics (m08/m09): rejected. Kai's Marvel VOD 2954743322 windows are ALL film playback (copyright) except m03 (Marvel logo + his old skit video): rejected. Fanum 2955266711: Rakai's Lambo reveal windows sparse/slur-dense.
- 2026-12-11: copy check: every Rakai Lamborghini moment (no license 482k/382k, 'didn't pop' 110k, 'how he felt in the Urus' 247k) is farmed out within hours: skip the headline moment of a crew IRL day and take the side bits (Valkyrae call 2 copies at ~1.1k, van-back 1.1k/1.8k).
- 2026-12-11: the 😭 sticker at BL landed on Ray's face in the picture-in-picture shot: removed it (0 stickers still PASS). In screen-in-screen layouts check where the second person's face sits before placing a sticker.
- 2026-12-11: speakerphone gap again (kaiw_1178 0-30 s empty in pull's transcript): re-transcribed the span separately (scratch tx30.py: ffmpeg -ss/-t -> faster-whisper on an array). Do this for every phone-call window.
- 2026-12-10: yt-dlp lost YouTube data today: flat channel listings have no view_count and ytsearch returns 0 entries (bot wall). Free replacements in `yt_free.py`: `stats <channel_id>` = the channel RSS feed (last 15 uploads, EXACT views + likes; better than the rounded flat list), `search "<q>"` = the results page (videos + Shorts with view counts and age). viral_collect.py falls back to them automatically.
- 2026-12-10: copy check with yt_free search: clip farms now post 3-8 Shorts of EVERY notable moment within hours (Speed/Dele controller 8 copies, Expedia winner call 8, friends-spelled-wrong 7, Kai SHIELD ID 5, Agent's van 3). Rejected the moments with 2k+ copies; took the ones whose copies are all small (van: 4, 2, 397 views; sniper: 1 copy at 3 views; Kai mom: max 2.4k). The '3+ channels' rule no longer separates anything: judge by the copies' views.
- 2026-12-10: pull.py's transcript of kaicenat_m00 drifted ~30 s after the mom's speakerphone started (words at 62 s really at 31 s) and dropped 36-59 s entirely. Re-transcribed with faster-whisper small.en on a numpy array (av.open in this venv rejects metadata_errors=, so pass audio as an array), and the 36-64 s span separately (a full pass skipped it again). Phone-call audio: always spot-check the transcript gap against the sheet.
- 2026-12-10: IRL/full-cam streams with a burned-in Twitch chat panel (Agent00 x1440-1920 y0-310, Kai x1520-1920 y0-290): boxblur the panel in the SOURCE clip (ffmpeg crop+boxblur+overlay, audio copy; start times unchanged) so viewers' slurs never show. Agent00's stream audio is slur-dense: every used range has >= 1.5 s margin.
- 2026-12-10: rejects: Agent00 2953966437 m07 (sexual talk), m08 (sexual talk + slurs), m14 (slur + ableist word), m02/m12 (slurs), m00/m04 (solo talk); Speed 2921253522 m19 (Expedia winner call: 8 copies), m18 (Dele Alli controller: 8+ copies), m01 (friends spelled wrong: 7 copies), m09 (token odds: copied), m16 (no talk); Kai 2954217358 m10 (SHIELD ID: 5 copies, sparse talk), later windows = films playing (copyright). Fanum 2950521457 moments run, not pulled (GTA story, non-Speed).
- 2026-12-09: haunted-house 2911712860 rejects: m08/m09 (Omegle-style random chat with a girl who looks like a minor: 'how old are you?'), m02 (Annabelle doll asked 'Messi or Ronaldo?': no Ronaldo), m06 (Jamal bursts into the Ouija session: the Ouija scene has 3 copies: Speedy Boykins 51k, SpeedClips 3.8k, StreamHeat 916), m05 (Ouija + Jeffy lines, Ronaldo talk), m03 (slur), m12 (same 'scare' as the used door Short). m11's 'Knife.' line @74.5 cut (menacing), slur @42.8 kept 2 s outside the range. The VOD is now nearly mined out (left: m12 scare, m05/m06 Ouija = copied).
- 2026-12-09: titles must not invent a time: the cam clock shows 17:18 and the stream started ~7 pm ET, so '2 AM' titles (title.py scored them 100) were dropped. Whisper heard 'cramp' as cre/crepe/crew: fixed with rep.
- 2026-12-08: haunted-house VOD 2911712860 rejects: m07 (Omegle-style random chat: a stranger in a hospital bed, health info + possibly a minor), m03/m05 (Jeffy puppet's sexual lines: 'hot honeys', 'paranormal titties'), m11 (too dark to read), m00 (Ballon d'Or talk), m13 (sparse talk); NYC 2913223522 m10 (shirtless under an open coat, like m09) -> that VOD is now mined out. Night-vision IR makes Speed look light-skinned: confirm it's him by the Portugal 'galp' shirt and him saying 'chat'.
- 2026-12-08: copy check on an older famous IRL stream: compilations cover it (Speed's own YT upload 2.5M, Live Speedy 7.9M, Speedy Boykins 'Jeffy surprises Speed at the Warren House' 480k = the Jeffy arrival m03). Took moments with no single-moment copy over 10k (door 0-view + 9.8k 'runs away' Short, ghost interview 0, ghost bell 0).
- 2026-12-07: re-running streams.py moments drops used windows and RENUMBERS the rest (old m08 stayed m08, old m01 became m00, Kai m02->m03): match windows by start time against the previous moments_<vod>.md, never by name. IRL stairwell shots can point up a skirt (spd m13 @76): Read every sheet frame, not just the faces.
- 2026-12-07: title.py: pass --thumb with ONLY the red title-box words ('1 QUESTION'); passing the whole box flags every title as a duplicate (80/100).
- 2026-12-06: titlebox shows a literal '*' when punctuation follows the closing star ("*2 WINNERS*?" -> "WINNERS*?"); put the punctuation INSIDE the stars ("*2 WINNERS?*"). frame_style handles it, titlebox.py does not.
- 2026-12-06: IRL streams (camera moves, streamer fills the frame): hold() at a fixed face point would crop him out as the camera pans; used zoom=1.2 for the whole Short and one zoomto on the payoff instead. yt-dlp lives in /home/claude/venvs/*/bin (not on PATH): export PATH before the stats/search calls.
- 2026-12-05: streams.py moments on Kai's 47.7-h marathon 2932305259 ran ~25 min and came back with 0 chat messages (only community clips scored). For 40 h+ VODs skip chat scoring: hand-pick windows from community clips instead.
- 2026-12-05: Speed m12 has a teammate saying a slur 4x at 50.6-52.6 right after the best beat; Whisper timings can drift, so the cut keeps 0.7 s margin before (49.9) and 2.3 s after (54.9). Chat said "mute this music" for the balloon section (0-27, loud with no speech): ranges start at 27.2.
- 2026-12-05: chat "why naruto sad song?" in Speed m05 pointed at music AFTER the kid moment; volumedetect on the speech pauses (-40 dB at 35-37 s vs -27 dB after 52 s) confirmed the used ranges (<= 47 s) are music-free. Measure pause loudness whenever chat mentions a song.
- 2026-12-04: Speed's Fortnite cam (2928036561, first ~25 s of fn_m05) sits on a DM panel ("...i am a incel", "fatty"); hold() framing at the 2.6 cap does not crop it out (the whole 460 px cam + the panel under it stay in frame) and the captions sit right on it, so blurring the output would blur the captions. Fix: boxblur the panel in the SOURCE clip (crop=620:220:0:640, enable lt(t,26)), keep audio copy, re-render. Check every on-screen DM/chat panel on the review sheet.
- 2026-12-04: Kai's first-time VOD 2934866208 has Twitch-muted windows (m00, m04, m13: -91 dB, empty transcript) and m15 is slur-dense NPC dialogue: run volumedetect on every pulled window before reading it. Its NPC lines (Yago) have burned-in swear subtitles: cut around them (m07 3.8-12.8).
- 2026-12-04: rejected for ad-safety: marathon 2932319814 m08 (shower/bed nudity cutscene), m03 (sexual club scene), m05 (scooter theft, 135k copy + mocking a woman's weight); 2934870795 spd_m14 (NPC ledge scene: "what did I say about killing yourself"), spd_m01 (GTA trailer music); Fortnite fn_m00 (CR7 talk: no Ronaldo), fn_m06 (item-shop countdown, music risk), fn_m09 (Discord DMs on screen: private info).
- 2026-12-03: Speed's fan-art windows (2928036561 m01/m02) show a "Ronaldo 7" drawing and Speed spitting at a Ronaldo photo (owner: no Ronaldo content), and a fan-art page with strangers' photos; the transcript gave no hint and the long's 30 s spot-check caught it after a 10-min render. Read the sheet of every fan-art / react window BEFORE planning ranges.
- 2026-12-03: thumb_scene.py arrow to/from are SOURCE pixels (same space as crop), not output pixels: [700,500] with crop x=560 put the arrow at the left edge.
- 2026-12-03: chat search for song|music|shazam in each window's chat.json flagged fn_m06 (item-shop countdown with music) -> dropped. Quick and worth doing for every non-GTA window.
- 2026-12-03: streams.py moments on the 47.5-h marathon spent >10 min downloading chat; instead add known windows from an earlier days/<date>/moments_<vod>.md by hand (unique names mar_mXX) to cands.json.
- 2026-12-03: posts.csv row with an unquoted comma in the title ("$20,000") broke csv parsing; quote titles that contain commas.
- 2026-12-02: two streams.py moments runs on two VODs of the SAME streamer both name windows ishowspeed_mXX, so cands.json held duplicate names. Renamed the 2nd VOD's windows to spd_mXX before pull.py. Rename right after the second run finishes.
- 2026-12-02: Speed's Niko Bellic cutscene (870795 m13) has a fully nude NPC on screen; transcripts and chat gave no hint. Always Read the sheet before taking a window, even a famous moment.
- 2026-12-02: first scene thumbnail put Speed's face cutout over the crashed car and the arrow tip on his headphones. Fix: crop so the action sits right of x≈900 (output px) when face_side is left, and aim the arrow at the action's far side.
- 2026-12-02: a 10-min foreground longform run was killed while writing the trailer; always nohup it (as the 21 Nov note says) and poll.
- 2026-12-01 VOICE LAG (owner: "the shorts you uploaded have voice issues lag"). Two causes, both measured with a
  flash+beep test and fixed: (1) edit.py joined the cuts by stream copy, keeping every cut's AAC priming, so the voice slid
  ~30 ms later per cut (117 ms after 5 cuts); concat() now decodes and re-joins. (2) Twitch window downloads start the
  picture ~1 s after the sound, and a cut starting in that first second threw every later cut ~350 ms out of sync
  (11/27-12/01 Shorts whose first range starts < 1.0 s); pull.py now aligns each clip (avsync.align_av). After any change
  to pull.py, avsync.py, edit.py or render.py run `python3 $D/av_sync_test.py` (must print PASS).
- 2026-12-01: the 🫡 emoji rendered as a grey blob (sticker) in the fit Short; swapped for 💪. Check every new emoji on the review sheet.
- 2026-12-01: IRL stream frames contain a real person, so the 4K scene thumbnail must NOT be AI-upscaled: thumb_scene.py now takes "no_ai": true (plain LANCZOS to 4K). Also moved the arrow tip off Kai's face (first try covered it).
- 2026-12-01: IRL streams: read chat for "song/music/AC DC" in each window (chat.json) before using it; chat asking for music = none playing, "the song is bad" = music audible. Donation media alerts can show film clips (Iron Man at m12 ~59 s): keep ranges away.
- 2026-11-29: speed_car's opening range [14,16] showed the supercar tiny and undamaged, so the "WRECKED CAR" title box had no proof on screen. Moved it to [2.2,4.4] (the crash/smoke) and dropped the NPC subtitle words there with rep. Put the proof of the title box on screen in the first 5 s.
- 2026-11-29: Whisper heard "it's insured" as "it's answer"; fixed with rep in the Short and REP in make_long.py. Read odd caption words against what is happening.
- 2026-11-29: thumbnail frame came from 1 s before the long's moment started; added a 3.6 s moment (the crash) to the long so the thumbnail really happens in the video.
- 2026-11-28: Kai's VOD 2939504732 opens (0:18 h) on Kai watching the Avengers: Doomsday trailer (YouTube player, film audio) until ~7 s into window m03, and m02 is him watching Marvel content: copyrighted film on screen. Dropped m02 from the long and started m03 at 8.4 s. Check the first seconds of every just-chatting window for a video player.
- 2026-11-28: a bleeped swear still showed as a CAPTION word ("FUCKIN'") in the fit Short: lib.bleeps mutes audio only. Fix: rep={round(start,1): ''} for every bleeped word; check the review sheet's caption words.
- 2026-11-28: thumb_scene crop must start below the race HUD (y ≥ 330 on Kai's stream; the timer + $1M bar sit at y≈190-310, x<400).
- 2026-11-27: longform 'fx' times are MOMENT-RELATIVE (seconds after the moment's start), not source times: make_long.py's M() now takes source times and subtracts a.
- 2026-11-27: scene thumb crop at x=260 left the race HUD (timer + $1M bar) beside the face; Kai's stream HUD ends at x≈300, start the crop at x≥310.
- 2026-11-27: running two streams.py moments in parallel is fine (cands.json merges), but a 3rd run on an older VOD RENUMBERS its windows: add hand-picked windows as unique names (kaiw_<a>) in cands.json.
- 2026-11-27: YouTube search (yt-dlp ytsearch + /results page) returned 403 all run, so /yt-viral and copy checks were skipped. Channel /shorts listings still work.
- 2026-11-26: owner photo cutout (ishowspeed-rage): the stream's timer box sat on his shoulder; removing it left a step that
  showed as a white box in the thumbnail corner. Crop the cutout flat at the bottom instead of notching it. A silent line in
  longform made the whole mix NaN (loudness of silence = -inf): fixed, silent cards now skip the voice stem and the music duck.
- 2026-11-26: Kai's stream goes BLACK/WHITE for ~10 s after "wasted" (respawn): in the fit style that is a black screen with tiny cams. Keep those ranges
  <= 2 s each and push zoomto z=3.0 into the reacting face. Re-running streams.py moments renumbers windows (m04 moved to 1:27): always take `a` from cands.json.
- 2026-11-26: speaker attribution: Whisper mixes Kai + Speed (call audio). Read the race-tracker HUD (top-left: SPEED $xK / KAI $yK) to know who is ahead before writing who-said-what narration.
- 2026-11-26: thumbnail on a red 'wasted' frame: red accent words vanished; yellow accent reads at 160 px. host.sh needs ABSOLUTE paths.
- 2026-11-25: note/sticker/fx times are SOURCE times (like ranges), not output times: 4 notes placed in cut gaps silently vanished. Place every note inside a range.
- 2026-11-25: lib.fixed rep keys are round(start, 1): {7.86: ...} did nothing, {7.9: ...} works.
- 2026-11-25: cut-out cams (Jynxzi, Agent00) need ~120 px headroom in the top box or the notes sit on the eyes; Jynxzi [1150,470,770,513], Agent00 [1110,640,540,360].
- 2026-11-25 thumbnail: a night explosion frame (jynxzi_17 heli) read as a brown blur even at full size; a daytime near-miss crop (2.7x zoom, ring on the biker) read clearly at 160 px. Prefer daylight frames.
- 2026-11-25: caseoh__11 dropped: chat + the clip show his chase ends by killing the woman in the other car (pole through the windshield). Read chat text on the grid frame before locking a clip.
- 2026-11-24 (owner feedback, 2nd): split panel also "not catchy": two small busy panels, no GTA 6 cue, no clear photo. New default thumb_hero.py: one sharp bright frame full-bleed + GTA 6 badge + ring + 2 huge words (long_v4).
- 2026-11-24 (owner feedback): "thumbnails are not catchy". The single dark night frame (Kai skunk ape, KAI FOUND BIGFOOT?!) read
  as a brown blob at small size. New default: thumb_split.py, two bright moments side by side (biggest name + most-viewed clip),
  huge 2-word hook at the bottom. Always compare 4 nearby frames and take the sharpest, brightest one.
- 2026-11-24: boxes were written from the frame.py grid's DISPLAY pixels (1440 wide) instead of its 1920 labels, so CaseOh's cam
  window showed only beanie + beard. Fix: always read the yellow/cyan label numbers, never the image pixel position.
- 2026-11-24: cut-out (no-border) webcams like Jynxzi's sit right under the notes: notes at y=0.175 covered his eyes. With a
  1-line context title use y=0.135, and give the top box ~60 px headroom above the headphones.
- 2026-11-24: Whisper heard the game's NPC line + Jynxzi's yell as "Keep the A6!" -> dropped those words with rep={...: ''}.
- 2026-11-24 thumbnail: Kai's cam sits left of the subject; crop must start right of the cam (x>=340) or a pink cam edge shows.
- 2026-11-23: context `*this exit*...` rendered "EXIT*..." (frame_style only saw a star at the very end of a word). Fixed: star
  spans can cover several words and may be followed by punctuation. frame_style caches PNGs in $WORK/frames_style: delete it after a change.
- 2026-11-23: thumb.py read crop/circle as source px, so a 720p clip (ishowspeed_01) gave a broken thumbnail. Fixed: grab()
  scales every frame to 1920x1080 first. Always check the clip's resolution when a thumbnail looks off.
- 2026-11-23: moist cam box ran 40 px below the webcam and showed pool water in the cam window. Read the cam's bottom edge, not the overlay.
- 2026-11-23: thumbnail ring r=250 cut the words ("THEY HID" touched the ring); r~175 on the subject keeps words and ring apart.
- 2026-11-21 (owner feedback): "you are not using the sfx i gave you, you are using bot type sfx" -> the owner's pack
  (sfx/user, 148 safe sounds) is now first in every edit; the synthetic sfx/made sounds are only a fallback.
- 2026-11-21 (owner request): every webcam Short uses the branded frame (frame_style.py) with a context title bar that
  says what the video is about. Punch-ins and shakes happen inside the windows so the frame never moves.
- 2026-11-21: sparse speech clip (squeex) -> captions only on 4 words; carried it with 7 notes + 6 stickers. Choose clips
  with more talking when possible: captions are what keeps people watching with sound off.

- 2026-11-21b: burned-in Twitch captions / NPC subtitles show swears and crude lines even when the audio is bleeped
  (zoreee_10 "asshole", zoreee_07 crude NPC line). Fix: cut those ranges instead of bleeping, and check the sheet text, not just the transcript.
- 2026-11-21b: a 1.5 s note just before a cut ran on top of the next note. Fix: dur=0.7 for notes placed < 1.5 s before a range end.
- 2026-11-22: the frame's context title wraps to 2 lines and the notes at y=0.12 covered line 2. Fix: notes at y=0.175 in
  framed Shorts (make_day.py wraps note() with that default). Check the first review frame for this every day.
- 2026-11-22: longform.py masks swear captions but does NOT bleep the audio of moments. Fix: run bleep_clips.py on the day's
  long-video clips and point plan['clips'] at the *_bl.mp4 copies.
- 2026-11-21b: longform.py needs soundfile + pyloudnorm in the cbx venv (missing on a fresh workspace); setup_gta.sh now installs them with uv.
  The long render takes ~8 min and fit100 ~10 min, so run both with nohup and poll.

## Daily log (newest first; 3-6 lines per day: what was posted, top/bottom performer and why, what changes tomorrow)
### 2026-12-13 (08:13 UTC daily run, Sunday; TRENDING FIRST day 2)
- Stats (RSS, exact): kai_glove MYUF7iPxHoA 10,138 @12 h (trending Kai x Marvel: best Kai Short ever, ~7x the Kai band); speed_tiger 1,431 @16 h; speed_gwen IYOQtRF91wc not in the RSS feed yet (vidIQ says the upload completed; feed lag?). Sequel test CLOSED: agent_tourney 2,676 @40 h vs agent_vanback 1,880 @33 h, kai_rules 1,804 @36 h.
- Main lesson: the trending event is the lever: a 2-day-old Marvel-week Kai moment with only small copies beat every Speed Short of the last 6 days. Old VODs (even Speed) sit at 1.1-1.9k.
- Trending board: Kai 'MEETING THE AVENGERS ON STREAM' (2956741889, 12 Dec, 2.8M): RDJ ends the stream 112k clip (YT copies 4.2M/2.9M), Feige 20k; Speed offline (last Twitch 2 Dec). trending.txt = AVENGERS, MARVEL, DOWNEY, FEIGE.
- /yt-viral (11 channels, RSS): The cool kids club 'iShowSpeed getting mad for 10 minutes straight' 840x and 'FUNNIEST ISHOWSPEED MOMENTS' 196x, NeverMissClip 'clips that made Micah Richards famous' 32x, SpeedUniverse 'iShowSpeed reacts to Fan Art.. ft. Jamal' 25x, Kai Cenat Live 'Watching Every Marvel Movie On Stream (PART 2)' 14x. Shared: one name + one plain emotion/event; Marvel week again.
- Posted (all published via vidIQ, scheduled): kai_xmen 3Y0tWCE8HkA 11:00 ET, speed_walt _UFSA6UbJbU 15:00 ET, kai_pedro DSc7xsSHwao 18:00 ET. Comment triage not run (yt-dlp comments bot wall). Sunday audit + plan above.
- Tomorrow: final read of trending day 1 (glove vs tiger/gwen) + first read of day 2; check speed_gwen is public; Doomsday premiere (Kai said Monday) = next trending event.
### 2026-12-12 (08:13 UTC daily run; TRENDING FIRST day 1)
- Stats (RSS, exact): 10 Dec test CLOSED: agent_van 2,472 @36 h vs kai_mom 1,182 @33 h vs speed_sniper 1,146 @40 h. First read 11 Dec: agent_tourney 2,143 @16 h, kai_rules 1,446 @12 h, agent_vanback 1,142 @9 h. speed_jeffy 3,845, speed_tour 3,233, speed_dog 17,702.
- Main lesson: no breakout since speed_dog (7 Dec). Fresh AMP crew Shorts reach 2-2.5k, Kai + family stays ~1.2-1.4k; the only 15k+ Shorts are still Speed IRL with a stranger. Owner (12 Dec): 'upload latest and trending ... your videos don't go viral' -> RUNBOOK 'TRENDING FIRST'.
- Trending board: Kai LIVE 'KAI X AVENGERS STREAM' (cast arrives 12 Dec 12 pm ET, after this run); top 7d clips: Kai 'marvel announcement' 74k, 'THUMB' 19k (gadget maker), Speed 'speed is traumatized' 25k (GTA ending: gore, rejected), Speed Spider-Man dance battle 6k. trending.txt = AVENGERS, MARVEL, SPIDER.
- /yt-viral (11 channels, RSS): Hoàng Dũng Tv 'Best Of FUNNIEST Moments From Tota, Ray & Nina' 728x, 'Tota, Ray & Nina Take Over Chinatown NYC' 249x, SpeedClipsTV 'IShowSpeed Plays SHREK HORROR HOTEL 2' 93x, NeverMissClip 'clips that made Micah Richards famous' 31x, SpeedUniverse 'iShowSpeed reacts to Fan Art.. ft. Jamal' 25x; Kai Cenat Live 'Watching Every Marvel Movie On Stream (PART 2)' 23x (17M). Shared: names + one plain event; the Marvel marathon is the week's biggest thing.
- Posted (all published via vidIQ, scheduled): speed_tiger nL9QU8pyGzk 11:00 ET, kai_glove MYUF7iPxHoA 15:00 ET (trending Kai x Marvel), speed_gwen IYOQtRF91wc 18:00 ET. Comment triage not run (yt-dlp comments bot wall).
- Tomorrow: the Kai x Avengers cast stream (12 Dec, 12 pm ET) is THE trending event: run moments on Kai's newest VOD first (non-film windows with the cast talking), copy-check fast (farms post within hours). Final read of sequel vs standalone + first read of trending day 1.
### 2026-12-11 (08:13 UTC daily run)
- Stats (RSS, exact): stranger vs crew CLOSED: speed_tour 3,124 @40 h vs speed_cramp 1,848 @36 h, speed_mask 1,770 @33 h. First read 10 Dec: agent_van 1,808 @12 h, kai_mom 1,116 @9 h, speed_sniper 1,085 @16 h. speed_jeffy 3,660, speed_dog 17,639, speed_danny 24,897.
- Main lesson: with Speed's Twitch VODs mined out, the fresh AMP IRL Short (Agent00 + Ray) is the fastest per hour (~150/h) and the old-VOD Speed game Short the slowest (~68/h): freshness + a second person now beats Speed's name on stale VODs.
- /yt-viral (11 channels, RSS): Hoàng Dũng Tv 'Best Of FUNNIEST Moments From Tota, Ray & Nina' 728x and 'Tota, Ray & Nina Take Over Chinatown NYC' 249x, SpeedClipsTV 'IShowSpeed Plays SHREK HORROR HOTEL 2' 92x, NeverMissClip 'clips that made Micah Richards famous' 31x, SpeedUniverse 'iShowSpeed reacts to Fan Art.. ft. Jamal' 25x. Shared: crew names (Ray again) + one plain event; no clever wording.
- Streams: pick --days 4 = Kai Marvel x2 (films), Agent00 2953966437 (used 1), Fanum, + Ray (added). Took 2 hand-added Agent windows + Kai's mom call continuation. Rejects in Craft notes.
- Posted (all published via vidIQ, scheduled): agent_tourney oFd0Xi2mVM4 11:00 ET, kai_rules t1L9-TJZJko 15:00 ET, agent_vanback -MIflMhPoCQ 18:00 ET. Comment triage not run (yt-dlp comments bot wall).
- Tomorrow: final read of AMP/Kai-family vs Speed control + first read of sequel vs standalone. Kai x Avengers cast on stream 12 Dec 12 pm ET: top source for 13 Dec. Agent's 2953966437 still has m01/m05/m10 unpulled; Ray 2953316225 (Rakai's first car, Madi birthday) never run.
### 2026-12-10 (08:13 UTC daily run)
- Stats (YouTube RSS feed, EXACT): haunted trio CLOSED: speed_jeffy 2,586 @33 h vs speed_door 1,129 @40 h, speed_ghost 1,123 @36 h (talk bit with another character wins ~2.3x). First read of 9 Dec: speed_tour 2,376 @16 h, speed_cramp 1,543 @12 h, speed_mask 1,387 @9 h. speed_dog 17,546 @57 h, speed_danny 25,033, speed_kid 20,791, speed_squad 10,246; kai_mic 1,641, speed_fur 2,589, speed_winner 2,593.
- Main lesson: every Speed Short with a second person in the bit (Jeffy, the guide, a stranger) lands 1.4-2.6k; the solo scare (door) and the one-sided dark interview (ghost) sit at the ~1.1k floor. Breakouts (danny, dog) still need Speed BLUFFING a stranger.
- /yt-viral (RSS fallback, 11 channels): Hoàng Dũng Tv 'Best Of FUNNIEST Moments From Tota, Ray & Nina' 727x, SpeedClipsTV 'IShowSpeed Plays SHREK HORROR HOTEL 2☠️' 91x, NeverMissClip 'clips that made Micah Richards famous' 31x, SpeedUniverse 'iShowSpeed reacts to Fan Art.. ft. Jamal' 25x, Live Speedy 'I just launched my shoe brand..' 22x. Shared: a name + one plain event, no clever wording; Speed horror again.
- Streams: pick --days 4 = Agent00 2953966437 (car shopping with Rakai, 9 Dec) + Kai 2954217358 (Marvel marathon, 9 Dec, Kai x Avengers deal); pick --days 150 = no new Speed VOD (Twitch keeps ~60 days; Speed's VODs are mined). Took Speed's last unused 2921253522 window with talk.
- Copy check (yt_free search, views visible again): every big moment has 3-8 farm copies within hours; took the three whose copies are all small (see Craft notes).
- Posted (all published via vidIQ, scheduled): speed_sniper uy3mh2BE3Y0 11:00 ET, agent_van ykRvMUff7vM 15:00 ET (first AMP-only Short), kai_mom 1pqpQ7P-RIM 18:00 ET. Comment triage not run (yt-dlp comments bot wall).
- Tomorrow: final read of stranger vs crew (tour/mask vs cramp) + first read of AMP/Kai-family vs Speed control. Sources: Kai's Marvel stream continues (Avengers on stream 12 Dec 12 pm ET = Kai + cast: top priority on 13 Dec), Agent00's next stream, Speed's YouTube-only streams can't be pulled.
### 2026-12-09 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_dog omjiaOMHI6c 15,000 @33 h (2nd wave; was 1.4k @9 h) vs speed_fur 2,300 @40 h -> 7 Dec test CLOSED, bluffing strangers wins; kai_mic 1,500 @36 h. Haunted trio first read: jeffy 1,700 @9 h, door 1,100 @16 h, ghost 1,000 @12 h. speed_danny 24,000 @64 h, speed_winner 2,500 @57 h.
- Main lesson: Speed's two biggest IRL Shorts (danny 24k, dog 15k) are both Speed BLUFFING or messing with a stranger; strangers doing something to him (fur stylist) stay ~2k. Breakouts can come late (dog jumped 10x between 9 h and 33 h).
- /yt-viral (4 channels, Concludely/ChiraGrind/SpeedClipsTV/SpeedUniverse): SpeedUniverse 'Bro Eats Anything 😭😂' 138x, SpeedClipsTV 'ISHOWSPEED REACT TO CALISTHENIC STRENGTH 💪' 33x, ChiraGrind Jynxzi GTA marathon 16x, SpeedClipsTV 'Throwback to IShowSpeed Hilarious Jumpscare🤣' 9x, Concludely 'Blueface runs into a Transformer...' 5x. Shared: one name/'Bro' + one plain behaviour + 1 emoji. Jumpscare Speed works for others too.
- Streams: pick --days 4 = Kai 2950148853 (mined out) + Fanum/Agent00/chrisnxtdoor; pick --days 90 found no new Speed IRL VOD (only 2920442556 'RONALDO RETIRED': no Ronaldo). Re-ran moments on haunted house 2911712860 and pulled its 10 unused windows; 7 rejected (Craft notes). No Kai-with-guest moment -> 3 Speed Shorts again.
- Copy check (yt-dlp search): masked figure 0 direct copies (one 37k 'Gets CHASED By The Spirit Of Death' may be another stream), guide tour 0, cramp 0 -> OK; Ouija/Jamal dropped (3 copies).
- Posted (all published via vidIQ, scheduled): speed_tour 8gcZSqlPgZI 11:00 ET, speed_cramp i0UuYrj4WRU 15:00 ET, speed_mask yiMiol5-BfA 18:00 ET. Comment triage not run (yt-dlp comments bot wall).
- Tomorrow: final read of the haunted trio + first read of stranger vs crew. Sources are dry: haunted house + NYC + Kai 5 Dec are mined out. Next: Speed's other Twitch VODs older than 90 days (pick --days 150), Kai's never-used GTA 4 marathon 2924282282 (hand-pick from community clips, Kai only with a guest), then Fanum 2950521457 with a strict slur check.
### 2026-12-08 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_danny HKyytsxumRI 24,000 @40 h (2nd wave, channel record), speed_winner 2,500 @33 h, kai_pressed 1,200 @36 h -> IRL test CLOSED, rule 13. speed_fur 2,100 @16 h, speed_dog 1,400 @9 h, kai_mic 1,100 @12 h. speed_kid 20,000 @64 h, speed_squad 9,700 @57 h, kai_cyclist 1,100 @60 h.
- Main lesson: IRL Speed + real people keeps every Short above the Kai band; the breakout (danny) was a strange stranger interaction, the fit check/dog bluff are solid but normal (1.4-2.1k). Kai stays 1.1-1.2k even with a caller/guest.
- /yt-viral (5 channels, SpeedClipsTV returned 0): top 5 unchanged for the 7th day (NeverMissClip 20 Vs 1 238x, 'Bro Eats Anything' 138x, Tota 105x, Speed & mom 68x, 'Bro met MESSI everywhere' 52x); ChiraGrind Jynxzi marathon 16x, SIGMA SPEEDY 'Bro won Accidentally' 9x, Concludely Blueface 6x. Shared: Speed/'Bro' + one plain behaviour + 😭/💀.
- Streams: pick --days 4 = Kai 2950148853 (mined out) + Fanum/Agent00/chrisnxtdoor. pick --days 75 found Speed's never-used IRL 2911712860 'SPENDING THE NIGHT IN THE WORLD'S SCARIEST HAUNTED HOUSE' (26 Oct, 366k). No Kai moment with a guest -> the middle slot went to a 3rd Speed moment (audit fix). Rejects in Craft notes.
- Posted (all published via vidIQ, scheduled): speed_door fNstshMvDVo 11:00 ET, speed_ghost 8EBbUEd4-6g 15:00 ET, speed_jeffy fWURYae4yOM 18:00 ET. Comment triage skipped (yt-dlp comments bot wall).
- Tomorrow: final read of fur vs dog + first read of the haunted-house trio (scare vs talk bits). 2911712860 still has m01/m02/m04/m06/m08/m09/m14 unpulled (chat 'DEGLOVED' spam in m01/m02/m06/m08: check for gore talk). Look for Speed's other IRL Twitch VODs (pick --days 90) and any new Kai/Speed VOD first.
### 2026-12-07 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_danny HKyytsxumRI 18,000 @16 h (IRL, best 16 h read ever), speed_winner 1,400 @9 h, kai_pressed 1,200 @12 h; speed_kid 19,000 @40 h vs speed_squad 9,100 @33 h -> 5 Dec emotion test CLOSED (both break out, feel-good ~2x). kai_cyclist 1,100, calm day-1 Shorts flat at 1.0-1.3k.
- Main lesson: IRL Speed with real strangers is the strongest source yet (danny 18k); the 'Speed + another person' rule now has 7 videos behind it. Kai alone/with a caller stays 1.1-1.3k.
- /yt-viral (5 channels): top 5 unchanged (NeverMissClip 20 Vs 1 238x, "Bro Eats Anything 😭😂" 138x, Tota 105x, Speed & mom 68x, SpeedClipsTV calisthenics 33x); new: Concludely "Blueface Crashed out on Ashley..." 19x, ChiraGrind "Jynxzi Announces GTA 5 & GTA 6 Marathon! 👀🔥" 16x. Shared: one name/"Bro" + one plain behaviour + 😭/💀. The niche top list is stale for the 5th day.
- Streams: pick --days 4 = only Kai 2950148853 (used) + Fanum/Agent00/chrisnxtdoor. Re-ran moments on 2913223522 (Speed IRL NYC) and 2950148853. Rejected: spd m13 (upskirt camera angle on the stairs + a 6-year-old), m09 (shirtless fit, kept out), m01 (winner reveal: copied), m00 (prank setup only); kai m03 (slur-dense: 'Sonny' rant), m06 (cutscene, no talk), m05 (song), m08/m10/m13 (films), m07 (NPC talk).
- Copy check (yt-dlp search): fur coat 0 copies, dog daycare 0, Kai mic/Ebro 0 (one 333-view generic 'kai cenat bad microphone') -> all OK. yt-dlp comments still hit the bot wall: comment triage skipped.
- Posted (all published via vidIQ, scheduled): speed_fur x9wO3J9z1N0 11:00 ET, kai_mic 4g1xvrkEQ0E 15:00 ET, speed_dog omjiaOMHI6c 18:00 ET.
- Tomorrow: final read of IRL Speed (danny vs winner) + first read of fur vs dog. 2913223522 still has m10 (suit shopping), m15 (stream end), m00 (prank setup); 2950148853 is mined out. Run pick --days 40 for Speed's other IRL Twitch VODs (IRL > game now).
### 2026-12-06 (08:13 UTC daily run, Sunday)
- Stats (yt-dlp flat list): speed_kid DvtrQreuq8I 9,700 @16 h (best 16 h read ever), speed_squad Vjlt58TZ8nw 3,800 @9 h, kai_cyclist 1,000 @12 h; calm day 1 closed (throne 1,300 @40 h, plane 974, getaway 1,100). speed_ending 15,000, speed_crash 16,000, speed_fake 4,200. Longs still 0-3.
- Main lesson: Speed reacting to another person is the engine (kid 9.7k, squad 3.8k); the calm style is no handicap. Kai solo stays at ~1k (audit fix: Kai slot only with a guest/caller).
- /yt-viral (6 channels): same top 5 (NeverMissClip 20 Vs 1 238x, "Bro Eats Anything 😭😂" 138x, Tota ranking 105x, Speed & mom 68x, "Bro met MESSI everywhere 💀" 52x); SpeedClipsTV calisthenics 33x, Concludely "Blueface Crashed out..." 17x. Shared: Speed/"Bro" + one plain behaviour + 💀/😭.
- Streams: pick --days 4 found Kai's NEW 2950148853 "BEAUTIFUL SATURDAY" (5 Dec, 1.15M); pick --days 40 found Speed's never-used IRL 2913223522 "FIRST TO FIND ME WINS $250,000!" (28 Oct, 799k, non-GTA). Rejected: spd m02 (winner reveal: Live Speedy 588k + 3 copies), m06/m04/m07 (slurs), m11 (singing), m03/m14 weak; kai m04 (song), m07/m11/m13 (watching films: Spider-Man clips), m00 (Christmas song), m10 weak.
- Copy check (yt-dlp search): Danny 0 copies; wrong-winner 0 (one 0-view "Speed Verifies the $250K Winner"); Kai press 1 copy at 0 views -> all OK.
- Posted (all published via vidIQ, scheduled): speed_danny HKyytsxumRI 11:00 ET, kai_pressed uHsC-JbVx5A 15:00 ET, speed_winner TTIUpGKUDF4 18:00 ET.
- Tomorrow: final read of feel-good vs setback (kid vs squad) + first read of IRL Speed. 2913223522 still has m01/m05/m08/m09/m10/m12/m15 (m01 = prank setup before the copied reveal); 2950148853 has m01/m03/m05/m08/m12-m15.
### 2026-12-05 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_epic 1,100 @40 h vs speed_friend 1,000 @33 h -> 3 Dec test CLOSED (tie, both flat). Calm day 1: speed_throne 1,100 @16 h, kai_plane 921 @12 h, kai_getaway 1,000 @9 h (all in the normal band). speed_notend 2,800 @57 h, speed_froze 1,500 @64 h, speed_fake 4,100, speed_ending 15,000. Longs aDKDTxuM6zk / WT-JearIuG4 still 0.
- Main lesson: the calm style did not cost views (every Short still gets the ~1k feed test); the only Speed Shorts past 2k are Speed TALKING about a setback that happened to him (notend, fake, ending). Today tests feel-good vs setback with both talk-driven.
- /yt-viral (6 channels): top 5 unchanged (NeverMissClip 20 Vs 1 238x, "Bro Eats Anything 😭😂" 138x, Tota ranking 105x, Speed & mom 68x, "Bro met MESSI everywhere 💀" 52x); new: SpeedClipsTV "ISHOWSPEED REACT TO CALISTHENIC STRENGTH 💪" 33x, SIGMA SPEEDY "Bro won Accidentally 💀" 9x, "Bro tried race Speed 💀" 6.7x. Shared: Speed/"Bro" + one plain behaviour + 💀/😭.
- Streams: pick --days 4 = no Kai/Speed VOD again (Agent00/Fanum/chrisnxtdoor). pick --days 30 found two never-used ones: Speed 2921253522 "ONE PIECE IS IN FORTNITE + Speed vs Dele Alli" (6 Nov, 555k, non-GTA) and Kai 2936683310 "EXPLORING GTA 6" (21 Nov). Kai's 22.7M marathon 2932305259: chat replay returned 0 messages (only 37 community clips) -> not usable via chat scores.
- Rejected: spd m03 (token find: 488k + 678k copies), m00 (reacts to TikToks incl. a kid's face video), m02/m06/m07/m08/m10 (slurs or swear-dense), m04 (squad roasts him: a 678k "didn't know how important the token was" copy may be this moment), m01 (skin reveal, copied); kaix m05 (strip club), m13 (muted), m01 (fight, no talk), m11/m03 (NPC swear dialogue).
- Copy check (yt-dlp search): kid teammate 0 copies; squad/leave 0; Kai cyclist 2 tiny copies (0 and 1 views) -> all OK.
- Posted (all published via vidIQ, scheduled): speed_kid DvtrQreuq8I 11:00 ET, kai_cyclist mcT1ovgkGPo 15:00 ET, speed_squad Vjlt58TZ8nw 18:00 ET.
- Tomorrow: final calm-style read + first read of feel-good vs setback. 2921253522 has m09/m11/m13-m15 unused (low talk); 2936683310 has m00/m02-m04/m06/m08-m10/m12/m14/m15 unpulled. Kai's marathon needs hand-picked windows from its community clips (CAR STOLEN 271, jason heli jump 100) with a copy check.
### 2026-12-04 (08:13 UTC daily run; first 3-Shorts day, first CALM-style day)
- Stats (yt-dlp flat list): speed_notend 2,400 @33 h vs speed_froze 1,500 @40 h -> 2 Dec test CLOSED, Speed talking to chat wins. speed_epic 1,100 @16 h, speed_friend 1,000 @9 h; speed_fake 4,000 @64 h, kai_suit 1,300 @57 h, speed_ending 14,000 @112 h, speed_car 8,000 @105 h. Longs: aDKDTxuM6zk 0 @12 h, WT-JearIuG4 0 @36 h (the paused longs never found a viewer).
- Main lesson: talk-driven Speed (straight to chat / camera) keeps beating story-driven setbacks; every Speed Short gets 1-4k, Kai-only stays ~1.3k.
- /yt-viral (6 channels): NeverMissClip "Speed & Kai Cenat Most Viewed 20 Vs 1 Clips" 238x, SpeedUniverse "Bro Eats Anything 😭😂" 138x, "Ranking Tota Most Popular Clips Ever" 105x, "IShowSpeed And His Mom Saddest Moments" 68x, SIGMA SPEEDY "Bro met MESSI everywhere 💀" 52x. Shared: Speed (or "Bro") + one plain behaviour + 😭/💀 (same list as 1-2 Dec: the niche's top is stale).
- Streams: pick --days 4 = still no new Kai/Speed VOD (Agent00, Fanum, chrisnxtdoor). Mined Kai's never-used first-time stream 2934866208 (3.2M views; 3 windows muted, most others slurs/NPC swears) + hand-added Speed windows (2934870795, 2932319814, 2928036561): 11 of 16 pulled windows rejected (see Craft notes). Fanum 2947672435 moments run but not pulled (Kai/Speed first).
- Copy check (yt-dlp search): Speed throne speech 0 copies; Kai chase 0; Kai plane 2 tiny copies (2 views each) -> OK.
- Posted (all published via vidIQ, scheduled): speed_throne xMRqzAga9ts 11:00 ET, kai_plane kAX_gODpAxw 15:00 ET, kai_getaway UPwbTaWoUos 18:00 ET. No long, no thumbnail.
- Tomorrow: final read of on/off-screen (epic vs friend) + first read of calm style. Speed sources are nearly mined out: run streams.py pick first; if still no Kai/Speed VOD, try Fanum 2947672435 (m01/m03/m06) with a strict slur + volume check, or Speed's other Twitch VODs via pick --days 30.
### 2026-12-03 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_fake 3,800 @40 h vs kai_suit 1,300 @33 h -> freshness test CLOSED, Speed wins again. speed_froze 1,500 @16 h, speed_notend 1,100 @9 h; speed_ending 14,000 @88 h, speed_car 8,000 @81 h, speed_crash 16,000 @136 h. Longs: WT-JearIuG4 0 @12 h, PfgBlBqxGrw 1 @60 h (14 longs, all 0-3 views).
- Main lesson: every Speed Short gets 1-4k, Kai-only ~1k; the two 7-16k breakouts were both Speed misfortunes with a clear on-screen event. The long still gets no first viewer.
- /yt-viral (6 channels): AMPYRG "Kai Cenat gave Davis $50,000+ 🎁😱" 17x, "Duke Dennis is TOO CLEAN 😭" 13.6x, Kai Cenat Live "Kai Cenat & Tyla Win The Award..." 10x, AMPYRG "When Kai Cenat SHOOK Nicki Minaj 😭" 8.8x, "LeBron James called Kai Cenat WHAT?! 😭" 8.3x. Shared: big name + a second famous name or a $ figure + one event word + 😭.
- Streams: pick --days 4 = no Kai/Speed VOD again. Speed's GTA VODs are nearly mined out (unused windows sexual/nude, menus, or copied: the scooter theft has a 135k copy). pick --days 20 found Speed's unused Fortnite icon-skin stream 2928036561 (13 Nov, 726k views, non-GTA): Short A + the whole long. Short B = 2934870795 window @4135.
- Copy check (yt-dlp search): Epic call 1 copy -> OK; friend/headphones 0 copies -> OK; V-bucks moment ~6 tiny copies -> not a Short (used in the long only); scooter 135k copy -> dropped.
- Posted (all published via vidIQ, scheduled): speed_epic BXQ1b2oJS8Q (A, 19.2 s) 11:00 ET, long aDKDTxuM6zk "IShowSpeed Got His Own Fortnite Skin: Top 7 Moments" (5:43, 7 ranked moments, -14.2 LUFS, 94 MB, no voiceover; 4K scene thumb = Pirate Speedy skin + arrow + Speed rage photo, no GTA title: not a GTA stream) 15:00 ET, speed_friend SDimTVzS6YA (B, 16.7 s) 18:00 ET.
- Long is 5:43 (target 6-9): two windows had to come out after the spot-check (Ronaldo photo fan art, strangers' photos); a non-GTA long with search demand ("ishowspeed fortnite skin": Speed's own upload 2.6M) is today's test of whether a long can find a first viewer.
- Tomorrow: final read of froze vs notend + first read of on- vs off-screen. 2928036561 still has m03/m04/m12 (slurs: rejected), m00/m05/m09 unused; new Kai/Speed VOD check first.
### 2026-12-02 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_ending 14,000 @64 h, speed_car 7,900 @57 h, speed_crash 16,000 @112 h; owner re-uploads (voice-lag fix) speed_fake 1uEqFCQs3Wo 3,400 @~16 h, kai_suit b1OXiO5oQtc 994 @~9 h (posts.csv ids updated).
  Longs: PfgBlBqxGrw (Iron Man search test) 1 @12 h, e84nxEwUdWI 0 @60 h: a fresh search topic did not give the long a first viewer either.
- Main lesson: Speed keeps winning even from an 11-day-old VOD (3.4k vs Kai's fresh stream ~1k). Freshness matters less than Speed's name.
- /yt-viral (6 channels): same top 5 as 1 Dec (NeverMissClip "Speed & Kai Cenat Most Viewed 20 Vs 1 Clips" 238x, SpeedUniverse "Bro Eats Anything 😭😂" 138x, "Ranking Tota..." 105x, "IShowSpeed And His Mom Saddest Moments" 68x, SIGMA SPEEDY "Bro met MESSI everywhere 💀" 52x). Shared: Speed + one plain behaviour + 😭/💀, short.
- Streams: pick --days 4 had no Kai/Speed VOD (Agent00, chrisnxtdoor, Fanum only). Used Speed's 2934870795 (2 Shorts) + Speed's 47.5 h launch marathon 2932319814 (20M views, first use) for the long.
  Rejected: 870795 m02 (trailer music), m12 (slur from his friend), m13/m14 (nude NPC in the Niko cutscene + drug lines), m09 (chat: music in the final-chapter intro), m05 (audio is NPC talk); marathon m04/m18 (sexual), m07 (chat: song audible), m16 (swears), m20.
- Copy check (yt-dlp search): "Speed stayed up 48 hours... for nothing?" has 1 copy at 0 views; fake-ending moment 0 copies -> both OK.
- Posted (all published via vidIQ, scheduled): speed_froze YUZLRMROiGM (A, 17.6 s) 11:00 ET, long WT-JearIuG4 "IShowSpeed's 48-Hour Marathon: Top 6 Funniest Moments" (6:02, 6 ranked moments, -14.3 LUFS, 95 MB, no voiceover; 4K scene thumb = car wrapped round a pole + Speed rage photo + GTA VI) 15:00 ET, speed_notend 75S_9SdmNtY (B, 15.6 s) 18:00 ET.
- Tomorrow: final read of freshness test (speed_fake vs kai_suit) + first read of A/B; marathon 2932319814 still has ~15 unused windows (m00/m01 stream start, m08/m12-m15/m17 hype) and 2934870795 has m00/m01/m06/m07/m15.
### 2026-12-01 (08:13 UTC daily run; the 30 Nov run left no commit, so no posts on 30 Nov)
- Stats (yt-dlp flat list): speed_ending 6317i6rNyEw 11,000 @40 h (2nd best ever), speed_car QxOuD0GZ25g 6,900 @33 h, speed_crash 16,000 @88 h, kai_bag 1,800 @81 h, speed_early 1,600 @64 h, kai_chase 832 @57 h.
  Longs: e84nxEwUdWI 0 @36 h, hsqrftBQubs 0 @60 h (11 longs, all 0-3 views).
- Main lesson: Speed SOLO breaks out too (both 29 Nov Speed-solo Shorts 7-11k); Speed's name is the engine, Kai alone stays at ~1-2k. Closed both open tests; rule 10 extended.
- /yt-viral (6 channels): NeverMissClip "Speed & Kai Cenat Most Viewed 20 Vs 1 Clips" 238x, SpeedUniverse "Bro Eats Anything 😭😂" 138x, "Ranking Tota Most Popular Clips Ever" 105x,
  "IShowSpeed And His Mom Saddest Moments" 68x, CutPro "Kai Cenat Fails The Easiest Gta V Mission! 😂😂" 41x. Shared: Speed (or "Bro") + one plain behaviour word + 😭/😂, short.
- Streams: pick --days 4 = Agent00 x2, Fanum, and Kai's NEW IRL stream 2945762113 ("Building the Iron Man Suit", 5.6 h, 30 Nov; VOD title now "Offline"). Speed's unused 2934870795 "NOT ENDING TILL I FINISH" via --days 12.
  Rejected: Kai m13 (sexual talk), m07 (innuendo), m10/m11 (Christmas party with dancing = music risk), m00/m03 (song audible per chat), m04 (furniture sponsor read); Speed m02 (GTA trailer music), m13 (burned-in NPC swear subtitles), m10/m11 (hot tub).
- Copy check (yt-dlp search): the suit reveal itself has copies (one "$20,000 War Machine" clip + Kai's own videos), so the Shorts took less-clipped moments: the chat-roast window (0 copies) and Speed's "pre-recorded" rant (0 copies).
- Posted (all published via vidIQ, scheduled): speed_fake BvcbYaKuML4 (A, 19.1 s) 11:00 ET, long PfgBlBqxGrw "Kai Cenat Became Iron Man for $20,000" (7:26, 7 ranked moments, -14.3 LUFS, 95 MB, no voiceover; 4K scene thumb = suit lit in the dark with the mask open + arrow + KAI CENAT chip) 15:00 ET, kai_suit 5-SPw1lYM4A (B, 16.0 s) 18:00 ET.
- Long follows a FRESH search topic ("kai cenat iron man suit": Kai's own suit videos have 0.9-1.9M) instead of the audit's "long from the best Short's stream": a test of whether search can give the long its first viewers. Pin a link to it under the Kai Short.
- Tomorrow: first read of A vs B (freshness vs Speed); 36-60 h read of the long. Kai's suit VOD still has m03/m05/m10/m11 (rejected) only; Speed 2934870795 has 15 unused windows.
### 2026-11-29 (08:13 UTC daily run, Sunday)
- Stats (yt-dlp flat list): speed_crash FZMYAyY0RU4 14,000 @40 h (channel record, 2nd wave), kai_bag 1,600 @33 h, speed_early 1,200 @16 h, kai_chase 303 @9 h, kai_wasted 1,300 @57 h. Longs: 0-3 views (all 9 dead, hsqrftBQubs 0 @12 h).
- Main lesson: Speed's misfortune is the engine (speed_crash 9x kai_bag). Promoted rule 10. Today tests whether Speed ALONE (no Kai) carries it.
- /yt-viral (6 clip channels): NeverMissClip "Speed & Kai Cenat Most Viewed 20 Vs 1 Clips" 238x, "IShowSpeed And His Mom Saddest Moments" 68x, SIGMA SPEEDY "Bro met MESSI everywhere 💀" 52x,
  CutPro "Kai Cenat Fails The Easiest Gta V Mission! 😂😂" 36x, SIGMA SPEEDY "Bro won Accidentally 💀" 9x. Shared: Speed/Kai name (or "Bro") + one fail/win word + 💀/😂, under 45 chars.
- No Kai/Speed VOD in 4 days (Kai last streamed 24 Nov; $1M race used up). Took Speed's Twitch "GTA 6 FINALE" VOD 2934967396 (20 Nov, 2.0M views, 52 h marathon end) via pick --days 10.
  Kai's finale (2935613960) rejected: top windows are torture/gore (m02 bank bodies, m05 execution scene), m18 has a slur. Speed m07 (someone calls him an "ape") and m14 (strip club) rejected.
- Copy check (yt-dlp search works): bad-ending moment has 2 tiny copies (3 and 0 views) -> OK; car moment 0 copies; the save-wipe story (m11/m13) has a 170k copy -> dropped from the long.
- Posted (all published via vidIQ, scheduled): speed_ending 6317i6rNyEw (A, 19.0 s) 11:00 ET, long e84nxEwUdWI "IShowSpeed Stayed Awake 52 Hours: 7 Funniest Moments" (6:10, 7 ranked moments, -14.2 LUFS, 94 MB, no voiceover, 4K scene thumb = his friend's supercar crash + Speed rage photo + GTA VI) 15:00 ET, speed_car QxOuD0GZ25g (B, 19.2 s) 18:00 ET.
- Not checked by ear: copyrighted music in the moments (no listening possible); stream had no music widget on screen.
- Tomorrow: final read of A vs B title test (speed_early vs kai_chase) + first read of Speed-solo Shorts; streams.py pick --days 4 again (Kai/Speed new VOD?); if none, Speed's other Twitch VODs (2934870795 "NOT ENDING TILL I FINISH").
### 2026-11-28 (08:13 UTC daily run)
- Stats (yt-dlp flat list): speed_crash FZMYAyY0RU4 4,100 @16 h = best 16 h read the channel has had (Speed's PlayStation dies mid-race, both cams, 20.6 s); kai_bag 1,200 @9 h;
  kai_speed_rage 1,200 @40 h, kai_wasted ~1,000 @33 h. Longs still 1-3 views (YsXTldZpwyw 2 @12 h): no-voiceover changed nothing yet. Fit experiment closed (keep fit).
- Main lesson: a Speed-centred FAIL with both cams reacting (Speed's misfortune + Kai laughing) beats a Kai-only win ~3x at the same age. Pick Speed-misfortune moments first.
- /yt-viral worked again (viral_collect via channel listings): top outliers Zylok "Kai Cenat & IShowSpeed Got The Same GTA 6 Ending! 💔" 109x (13M), AMPYRG "Kai Cenat gave Davis $50,000+ 🎁😱" 17x,
  "Duke Dennis is TOO CLEAN 😭" 13.6x, Zylok "Cameraman Forgot Duke Dennis From The Trench! 😭" 10x, Kai Live "Kai Cenat & Tyla Win..." 9x. Shared structure: big name(s) + one concrete event + 😭/💔.
- No new Kai/Speed VOD in 4 days (pick: Fanum/Agent00 only; Kai's last VOD is the $1M race). Re-ran moments on 2939504732 with --top 30: 30 windows, none overlapping the 19 used. Today = Part 3 of the race.
- Experiment: Short title wording, two names + ALL-CAPS verb + 😭 (A) vs one name + plain statement (B).
- Posted (all published via vidIQ, scheduled): speed_early -LvSDgcI890 (A, 17.1 s, Kai full-cam pre-race, 11:00 ET), long hsqrftBQubs "Kai Cenat & IShowSpeed $1M Race Funny Moments Part 3"
  (6:05, 8 ranked moments, no voiceover, -14.2 LUFS, 95 MB; 4K scene thumb = Kai's cop car flipping into a wall + Speed rage photo + GTA VI, 15:00 ET), kai_chase 532Es0v2MeU (B, 18.7 s, 18:00 ET).
- Copy check (yt-dlp ytsearch works again): 0 copies of the "Speed started early" moment; 1 tiny copy (3 views) of the cop-car chase. The race now has 26 used windows: tomorrow needs a NEW stream.
- Tomorrow: final read of speed_crash vs kai_bag + first read of A vs B; streams.py pick --days 4 for any new Kai/Speed VOD; else try Fanum/AMP with a strict slur check.
### 2026-11-27 (08:13 UTC daily run)
- Stats (yt-dlp flat list): kai_speed_rage 1,100 @16 h, kai_wasted 920 @9 h (best 9 h read the channel has had), long SptxAKRE5Pk 2 views @12 h (5 longs, all ≤ 3 views).
  jynxzi_brake 978 @40 h vs agent00_sf90 229 @33 h -> length test closed, 14-17 s wins. Main lesson: Kai+Speed names in the fit style get the feed test fastest; long-form still gets no reach.
- /yt-viral skipped: YouTube search returned HTTP 403 (yt-dlp ytsearch + results page) this run, so no outlier list today; reused the 26 Nov structure (famous name + all-caps verb + 😭).
- Streams: Agent00 "BACK AT THE AMP HOUSE" (2940606444) pulled + read, then REJECTED: slurs in most windows, a music track (m01), reacts to other people's videos (reused-content risk), running over pedestrians (m13).
  Fanum Thanksgiving (2941603560) = W-spam, transcripts swear-heavy: skipped. So everything came from Kai vs Speed $1M race (2939504732) unused windows (now 19 used).
- Posted (all published via vidIQ, scheduled): speed_crash FZMYAyY0RU4 (A, 20.6 s, 11:00 ET), long YsXTldZpwyw "Kai Cenat vs IShowSpeed $1M Race: Top 8 Moments Part 2"
  (7:05, first NO-voiceover long: silent cards + replays, -14.1 LUFS, 95 MB; 4K scene thumb with Speed rage photo + GTA VI title, 15:00 ET), kai_bag zhN7gcUtSOY (B, 20.4 s, 18:00 ET).
- Experiment: Kai+Speed both-cam interaction (A) vs Kai solo win (B). Hookscore rated every title box WEAK (≤ 40) even after a rewrite: the heuristic dislikes name-first boxes; kept names first.
- Tomorrow: 48 h read of the fit Shorts; is the no-voiceover long any different from the 1-3-view narrated longs? Find a NEW Kai/Speed stream (the $1M race is nearly used up; streams.py pick --days 4).
### 2026-11-26 (08:13 UTC daily run)
- Stats (yt-dlp flat list): jynxzi_brake 968 @16 h (got the feed test), agent00_sf90 190 @9 h, jynxzi_logo 43 @33 h (dead, no music), caseoh_plane ~1k @40 h.
  Longs still 1-3 views (all 4 dead). Speed-named Shorts remain the only breakouts (speed_save 3k; the owner's older Speed uploads 25k-30k).
- Closed music test: music bed wins (caseoh ~1k vs no-music 43). Length test 14-17 s vs 20-24 s: early lead for 17 s; final read 27 Nov.
- Trend check (yt-dlp search): Kai+Speed winners are "Everytime Speed and Kai Arguing" (1.3M), "Kai Cenat BEATS iShowSpeed ... (Minecraft Marathon)" (62k):
  both names + a conflict verb + the stream in brackets. Kai's own "I Raced IShowSpeed To $1,000,000" has 1.8M: that stream is well known.
- Posted (all published via vidIQ, scheduled): kai_speed_rage 6OemWYp-1lM (backlog, 29 s, 11:00 ET), long SptxAKRE5Pk "Kai Cenat & IShowSpeed's $1M Race
  Got OUT OF HAND (Best Moments)" (7 ranked moments from ONE stream, 6:37, 27% narration, thumb KAI LOST $524K?!, 15:00 ET), kai_wasted r2kBvPc57h4 (16 s, 18:00 ET).
- Experiment: fit style vs the framed ~1k baseline. First single-stream long video (story arc: broke -> $186K -> abducted -> $524K -> wasted -> dies again).
- Tomorrow: 24 h read of both fit Shorts vs ~1k; 2939504732 still has m00/m03/m08/m09/m10/m11/m15 unused, but try a fresh stream (Fanum/Agent00 AMP) first.
### 2026-11-25 (owner chat, 23:40 IST)
- Owner: stop GTA-only; clip Kai Cenat / Speed marathon, Mafiathon and AMP streams by chat hype; no frame, 'fit' + blurred
  background. Built streams.py (chat replay + community clips -> 90 s windows), VOD-window pull, titlebox.py, zoomto.
- First stream: Kai vs Speed "first to make a million" (VOD 2939504732): 16 moments. Made kai_speed_rage (Speed raging
  "shut up bro", Kai "you don't have any money bro"), 29 s, PASS, staged as READY in posts.csv for 26 Nov.
- 2-day review (24 Nov): MIXED. Shorts ~1k feed test, Speed 3k breakout; long videos 1-2 views; +1 sub.
### 2026-11-25 (08:12 UTC daily run)
- Stats: vidIQ credits 0 (until 18 Dec) and yt-dlp video pages hit the bot wall, but the yt-dlp FLAT channel listing (/channel/<id>/shorts, /videos) still gives view counts (rounded to ~1k above 999). Logged in stats.csv.
  Best: speed_save ~3,000 @87 h. Moist 924 @33 h, DarkViper ~1,000 @40 h, caseoh_plane 997 @16 h, jynxzi_logo 37 @9 h. Longs: 2, 1, 1 views (all dead).
  Main lesson: every named Short gets the same ~1k feed test regardless of title form; only Speed-tier names + a clear payoff break past it. Long-form gets no reach at all yet.
- Clip pool: 7-day shorts_creators clips are again mostly sexual/nudity cutscenes (Speed 00/02/03/04/05, Kai 01/07/08/10/12, Nickmercs, Ironmouse rejected), Fanum = podcast only, Agent00 25 = gore finale.
- Posted (all published via vidIQ, scheduled): jynxzi_brake Sl-2pJZ5fmo (A 17 s, 11:00 ET), long WacC1Iy7l-I "GTA 6 Funny Moments Today (Jynxzi, Agent00, Hasan, NickEh30)" (7 moments, 5:01, 34% narration, thumb JYNXZI ALMOST HIT HIM?!, 15:00 ET), agent00_sf90 stwyw0lMdk8 (B 22 s, 18:00 ET).
- Competition check: yt-dlp YouTube search page (sorted by date) still works for titles; 0 Short copies for all three picks (days/2026-11-25/competition.md).
- Experiment: Short length 14-17 s vs 20-24 s (both with the music bed). Tomorrow: final music read (caseoh vs jynxzi_logo) + first length read.
### 2026-11-24 (08:15 UTC daily run)
- Stats: reused the 06:42 UTC read (stats.csv); vidIQ credits are 0 until 18 Dec, so no stats/search/keyword calls today (uploads + publish are free).
  Best: speed_save 3,044 @62 h (18 s, 88.8% viewed, 2nd wave). Worst Short: dunc_bike 634 @32 h (33 s). Longs 2 and 1 views.
  Main lesson: short (15-24 s) Speed-tier Shorts are the only ones that break the ~1k feed test.
- Owner's standing order is still 2 Shorts + 1 long (the review's "3rd Short instead of the long" needs the owner's OK), so a long goes out today.
- Competition check done with yt-dlp flat YouTube search (free; titles only, no view counts). Keyword volume: reused 23 Nov data.
- Experiment: music bed (A) vs no music, game audio + SFX only (B), both 15-24 s, name-first statement titles.
- Posted (all published via vidIQ, scheduled): caseoh_plane TUuMsKNKtp8 (A music, 23 s, 11:00 ET), long IycsEF38kwI "GTA 6 Funny Moments Today
  (Kai Cenat, CaseOh, Jynxzi, Speed)" (8 moments, 5:35, 31% narration, thumb "KAI FOUND BIGFOOT?!", 15:00 ET), jynxzi_logo 4McG7ZPu0hI (B no music, 17 s, 18:00 ET).
- Clip pool: most of the 7-day shorts_creators clips are sexual cutscenes (Speed 4 of 5, Kai 4 of 5, Jynxzi 3 of 5): only ~1 in 3 is usable.
- Tomorrow: 48 h read of the title-form test (DarkViper vs Moist); first read of music vs no music; ask owner about long -> 3rd Short.
### 2026-11-24 (06:42 UTC, 2-day trial review -> review_2day.md)
- Verdict MIXED. Every named Short gets a ~1k feed test in 16 h (Squeex 1,089, Jshrobz 1,072, DarkViper 972); only Speed (18 s, 88.8% viewed) broke out: 3,044, with a 2nd wave on day 3.
- Long videos dead: q7Wck99d2gc 2 views @35 h, AfYP7wzr1S8 (custom thumb) 1 view @11 h. CTR unknown (extension not connected). Subs 13 -> 14 (+1). ~5.9k channel views in 48 h.
- Frame vs plain: same ~1k at 16 h, no lift yet. Popular vs mid-size: popular slightly faster early, too young to call. Length: 24 s Jshrobz 1,072 vs 33 s Dunc 634 -> shorter wins (close the length experiment: A).
- Change: replace the daily long with a 3rd Short; keep 15-24 s, name-first, popular creators; connect the vidIQ extension. vidIQ credits ran out mid-run (video_stats failed): limit daily credit-using calls.
### 2026-11-23 (08:13 UTC run)
- Stats (~39 h): speed_save 1506 / 12 likes (best), squeex_trick 1073 / 16, pixel_crash 9. Early: jshrobz_crash 1029 @16 h (best vph 64),
  dunc_bike 416 @9 h, long q7Wck99d2gc only 2 views @12 h (new channel's long-form gets no browse push yet: it needs search terms + time).
  Analytics API still returns no rows (retention unknown). Main lesson: name-first titles get the Shorts-feed test; the unnamed one died.
- Trend check: winners are 12-25 s, "<Streamer> Finds/Caused X in GTA 6" (Lacy hidden feature 37k, Kai Cenat kid 8k, "50 hours to beat GTA 6" 37k).
- Competition: popular clips (Speed alien, Jerma dog, xQc crash, Cohh quad) got 8-10 copies in ~12 h. Took big names' LOW-view clips instead.
- Posted (all published via vidIQ, scheduled): darkviper_exit lF0D7XGFWIA (A question title, 20 s, 11:00 ET), long "GTA 6 Moments That Broke Streamers Today" (8 moments, kw "gta 6 moments" vol 83 / comp 45,
  15:00 ET, AfYP7wzr1S8, thumbnail "THEY HID THIS?!" on the Speed alien), moist_pool 7ztXHQU5P_8 (B statement title, 27 s, 18:00 ET).
- Experiment: question vs statement Short title. Tomorrow: final length read (jshrobz vs dunc) and first read of the long video at ~36 h.
### 2026-11-22 (08:15 UTC run)
- Early numbers (~15 h live, not yet the 20 h minimum): squeex_trick 1045 views / 16 likes, speed_save 1081 / 11, pixel_crash 9 / 0.
  pixel_crash barely got a Shorts-feed test. Likely causes: posted 1 h after speed_save (3 Shorts in 2 h), the only no-name
  vague title ("He Promised..."), slowest open (31 s). Lesson: space Shorts 3+ h apart (slots now 11:00 / 18:00 ET) and name the streamer.
- Trend check: winners right now are "<Streamer> did X in GTA 6" story titles, ranking compilations, and 16-30 s cuts;
  NickEh30 and N3on are rising, Speed/Kai are saturated.
- Competition check skipped Joe Bartolozzi pigeon (13 copies), LIRIK CJ reflection (5), Fuslie twig arm (9), WoolieVersus cage bug (4).
  Passed: jshrobz swamp crash (0 copies) and Dunc bicycle (1 copy, 0 views). Mid-size streamers' viral clips get copied within hours too:
  the check matters for everyone, not just mega.txt.
- Posted (scheduled, all published via vidIQ): jshrobz_crash ENfy0l9ex7Y (A, 23 s, 11:00 ET), long q7Wck99d2gc "GTA 6 Funniest Moments" (8 moments, 5:34, 33% narration, 15:00 ET), dunc_bike IC9wWhPVwqk (B, 32 s, 18:00 ET).
- Experiment: Short length A (18-25 s) vs B (32-40 s). Tomorrow: final 48 h read of name-in-title test; try a NickEh30 / N3on angle if a clip passes the check.
### 2026-11-21 (evening, owner chat)
- vidIQ FREE plan = 3 YouTube uploads/day (resets 08:00 UTC). Owner chose 2 Shorts + 1 long per day.
- Posted today: squeex_trick (F8slF5RBDgQ), speed_save (SliXXblB6N4, 12 PM ET), pixel_crash (N3u2G_4TOIU, 1 PM ET).
  The other 4 drafts were dropped (old style). Tomorrow = first day in the new frame with the owner's SFX.
### 2026-11-21 (run 2, 10:50 UTC)
- No stats yet: squeex_trick is scheduled 16:00 UTC today, so nothing has been live 20 h. stats.csv stays empty; first real read tomorrow.
- Trend check (vidIQ trending Shorts, "gta 6 streamer", last 3 days): winners name a big streamer + a "FIRST streamer to..." claim
  (Speed backflip 82k in 20 h, N3on 23k in 7 h, Speed beat story 44k-122k). Winners are short: 8-29 s. Ranking compilations also work.
- Experiment today: streamer name in the Short title (A) vs no name (B).
- Setup note: clipper/setup.sh failed because TwitchDownloaderCLI 1.56.5 `--version` exits 1; fixed (checks the binary instead).
- Made: speed_save (A), pixel_crash (B), lacy_furry (A), zoreee_glitch (B), zoreee_bike (B) + long (4:47, 7 moments, 40 % narration).
  NOT PUBLISHED: vidiq_social_post_publish requires the owner to approve each finished draft, and an unattended run can't give that.
  All 6 are left as vidIQ drafts (postIds in posts.csv). The owner was notified; posting needs their reply in the session.
- Clip pool was thin on ad-safe moments (CaseOh bridge/body clips, Speed gore cutscene, CaseOh nude cutscene, bilzo slur all rejected),
  so ZoReee got 2 Shorts (rule "different streamers" broken once on purpose; spaced 2.5 h apart).
- Tomorrow: if the drafts went out, read squeex_trick (first real numbers) plus A vs B. Try to find 5 different streamers.
### 2026-11-21
- First upload: squeex_trick (F8slF5RBDgQ), scheduled 11:00 ET. No data yet.
