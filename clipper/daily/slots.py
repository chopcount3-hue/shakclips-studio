#!/usr/bin/env python3
"""Today's US posting slots (America/New_York) as UTC ISO times for vidIQ publishAt. Slots already in the past (or less
than 40 min away) roll to tomorrow, so a late run still schedules everything in the future.
usage: python3 slots.py [YYYY-MM-DD]     -> prints JSON {"shorts": [...3]}
Owner, 3 Dec: "Don't make long form videos from tomorrow, make 3 shorts only" -> 3 Short slots, no long slot."""
import datetime as dt, json, sys
from zoneinfo import ZoneInfo
ET, IST, UTC = ZoneInfo('America/New_York'), ZoneInfo('Asia/Kolkata'), dt.timezone.utc
# Facebook, 10 caption-only clips a day. Owner 19 Dec 11:49 IST: "upload on every timeline for india and usa 5 each".
FB_IN = ['17:00', '18:30', '19:30', '20:30', '22:30']   # IST, Indian evening peak (after the 13:41 IST run has finished)
FB_US = ['11:00', '13:00', '15:00', '18:00', '20:00']   # ET, US day (21:30, 23:30, 01:30, 04:30, 06:30 IST)
SHORTS = ['11:00', '15:00', '18:00']   # ET; US late morning, afternoon and evening (vidIQ free plan: 3 uploads/day = 3 Shorts)
day = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(ET).date()
now = dt.datetime.now(UTC) + dt.timedelta(minutes=40)
def at(hm, tz=ET):
    h, m = map(int, hm.split(':')); t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=tz).astimezone(UTC)
    while t < now: t += dt.timedelta(days=1)
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')
print(json.dumps({'shorts': [at(s) for s in SHORTS], 'et_labels': SHORTS,
                  'fb': [x for x, _ in sorted([(at(s, IST), f'IN {s} IST') for s in FB_IN] + [(at(s), f'US {s} ET') for s in FB_US])],
                  'fb_labels': [l for _, l in sorted([(at(s, IST), f'IN {s} IST') for s in FB_IN] + [(at(s), f'US {s} ET') for s in FB_US])]}, indent=1))
