#!/usr/bin/env python3
"""Today's US posting slots (America/New_York) as UTC ISO times for vidIQ publishAt. Slots already in the past (or less
than 40 min away) roll to tomorrow, so a late run still schedules everything in the future.
usage: python3 slots.py [YYYY-MM-DD]     -> prints JSON {"shorts": [...3]}
Owner, 3 Dec: "Don't make long form videos from tomorrow, make 3 shorts only" -> 3 Short slots, no long slot."""
import datetime as dt, json, sys
from zoneinfo import ZoneInfo
ET, UTC = ZoneInfo('America/New_York'), dt.timezone.utc
FB = ['08:00', '09:30', '11:00', '12:30', '14:00', '15:30', '17:00', '18:30', '20:00', '21:30']   # ET; 19 Dec 11:32 IST owner: 10 caption-only clips a day on Facebook
SHORTS = ['11:00', '15:00', '18:00']   # ET; US late morning, afternoon and evening (vidIQ free plan: 3 uploads/day = 3 Shorts)
day = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(ET).date()
now = dt.datetime.now(UTC) + dt.timedelta(minutes=40)
def at(hm):
    h, m = map(int, hm.split(':')); t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=ET).astimezone(UTC)
    while t < now: t += dt.timedelta(days=1)
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')
print(json.dumps({'shorts': [at(s) for s in SHORTS], 'et_labels': SHORTS,
                  'fb': [at(s) for s in FB], 'fb_et': FB}, indent=1))
