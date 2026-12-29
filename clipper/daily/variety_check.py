#!/usr/bin/env python3
"""18 Dec fix (owner: "make good videos, views are low"). Run for EVERY Short before drafting it; it must print PASS.

  python3 variety_check.py --title "Speed Gave a Stranger His Car Keys 💀 #ishowspeed #shorts" --vod 2961573982

FAILS when:
  - the title uses the worn-out "1 <thing>" template (22 of 22 titles 10-18 Dec did, and views flattened at 1-3k);
  - the title's emoji is the same as the previous posted Short's (all 22 used 😭);
  - the stream (VOD) already gave 3 Shorts (the Avengers stream gave 9: the first 3 got 21k / 11.8k / 6k, the next 6 got 1.2-3.7k).
"""
import argparse, csv, json, os, re, sys

D = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument('--title', required=True)
ap.add_argument('--vod', required=True, help='Twitch VOD id the moment comes from')
ap.add_argument('--max-per-stream', type=int, default=3, help='3 for YouTube Shorts; Facebook clips use 5')
a = ap.parse_args()

EMOJI = re.compile('[\U0001F300-\U0001FAFF\u2600-\u27BF]')
def emojis(t): return EMOJI.findall(t.split('#')[0])

problems = []
head = a.title.split('#')[0]
if re.search(r'(^|\s)1\s+[A-Za-z]', head):
    problems.append('title uses the "1 <thing>" template: say the actual thing ("Speed Gave a Stranger His Car Keys")')

# 29 Dec: the only two Shorts with a teen age in the title ('Rakai Turned 18' 8 views @12 h, 'Caller Was 16' 29 @9 h)
# never got the ~1k feed test. Any age under 21 in the packaging reads as a minor: keep ages out.
if re.search(r'\b(turn(?:s|ed)?|was|is|age[ds]?|aged)\s+(1[0-9]|20|[1-9])\b|\b(1[0-9]|20|[1-9])\s*-?\s*(year|yr)s?\s*-?\s*old\b|\b(teen|minor|kid|child)\b', head, re.I):
    problems.append('title gives an age under 21 or a minor word (29 Dec: both such Shorts got no feed test): leave ages out')

rows = [r for r in csv.DictReader(open(os.path.join(D, 'posts.csv'))) if r.get('kind') == 'short' and r.get('video_id')]
if rows:
    prev = emojis(rows[-1]['title'])
    mine = emojis(a.title)
    if not mine:
        problems.append('title has no emoji (use exactly 1)')
    elif prev and mine[0] == prev[0]:
        problems.append(f'same emoji as the last Short ({prev[0]}): rotate (💀 😳 🤯 😂 🔥 😬 👀 🫨 ...)')

done = json.load(open(os.path.join(D, 'streams_done.json')))
used = len(done.get(a.vod, []))
if used >= a.max_per_stream:
    problems.append(f'stream {a.vod} already gave {used} clips: max {a.max_per_stream} clips per stream, move to a newer stream')

if problems:
    print('FAIL\n- ' + '\n- '.join(problems)); sys.exit(1)
print('PASS')
