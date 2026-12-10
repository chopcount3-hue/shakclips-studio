#!/usr/bin/env python3
"""Free YouTube reads without yt-dlp (added 10 Dec 2026: yt-dlp's flat listings lost view_count and ytsearch returned 0).
- channel_rss(channel_id): the channel's last 15 uploads with EXACT views + likes (YouTube RSS feed).
- search(query, recent=False): results page (ytInitialData): videos + Shorts with title, channel, channel id, views text.
usage: python3 yt_free.py stats <channel_id>      |  python3 yt_free.py search "<query>" [--recent]"""
import json, re, sys, urllib.parse, urllib.request

UA = {'User-Agent': 'Mozilla/5.0', 'Accept-Language': 'en-US,en;q=0.9'}

def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40).read().decode('utf-8', 'replace')

def channel_rss(cid):
    t = get(f'https://www.youtube.com/feeds/videos.xml?channel_id={cid}')
    ch = (re.search(r'<author>\s*<name>(.*?)</name>', t, re.S) or [None, cid])[1]
    rows = []
    for e in re.findall(r'<entry>(.*?)</entry>', t, re.S):
        g = lambda p: (re.search(p, e, re.S) or [None, None])[1]
        rows.append({'channel': ch, 'id': g(r'<yt:videoId>(.*?)<'), 'title': g(r'<title>(.*?)</title>'),
                     'published': g(r'<published>(.*?)<'), 'views': int(g(r'views="(\d+)"') or 0),
                     'likes': int(g(r'starRating count="(\d+)"') or 0),
                     'url': 'https://www.youtube.com/watch?v=' + (g(r'<yt:videoId>(.*?)<') or '')})
    return rows

def channel_id(handle):
    m = re.search(r'"externalId":"(UC[\w-]{22})"', get(f'https://www.youtube.com/@{handle.lstrip("@")}'))
    return m and m.group(1)

def _walk(o, out):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == 'videoRenderer':
                r = v.get('ownerText', {}).get('runs', [{}])[0]
                out.append({'kind': 'video', 'id': v.get('videoId'), 'title': ''.join(x['text'] for x in v['title']['runs']),
                            'channel': r.get('text'), 'channel_id': r.get('navigationEndpoint', {}).get('browseEndpoint', {}).get('browseId'),
                            'views': v.get('viewCountText', {}).get('simpleText'), 'age': v.get('publishedTimeText', {}).get('simpleText')})
            elif k == 'shortsLockupViewModel':
                ov = v.get('overlayMetadata', {}); acc = v.get('accessibilityText') or ''
                m = re.search(r', ([\d.,]+(?: thousand| million)?) views?, (.*?) - play Short$', acc)
                out.append({'kind': 'short', 'id': v.get('onTap', {}).get('innertubeCommand', {}).get('reelWatchEndpoint', {}).get('videoId'),
                            'title': ov.get('primaryText', {}).get('content'), 'views': m and m.group(1),
                            'channel': None, 'channel_id': None, 'age': m and m.group(2)})
            else:
                _walk(v, out)
    elif isinstance(o, list):
        for x in o: _walk(x, out)

def search(q, recent=False):
    url = 'https://www.youtube.com/results?search_query=' + urllib.parse.quote_plus(q) + ('&sp=EgIIBA%253D%253D' if recent else '')
    m = re.search(r'var ytInitialData = (\{.*?\});</script>', get(url), re.S)
    out = []
    if m: _walk(json.loads(m.group(1)), out)
    return out

if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['stats']:
        for r in channel_rss(a[1]): print(r['id'], r['published'][:16], r['views'], r['likes'], r['title'])
    elif a[:1] == ['search']:
        for r in search(a[1], '--recent' in a)[:int(a[a.index('--n') + 1]) if '--n' in a else None]: print(r['kind'], r['id'], r['views'], r['age'], r['channel'], '|', r['title'])
    else: print(__doc__)
