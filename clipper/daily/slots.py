#!/usr/bin/env python3
"""Today's US posting slots (America/New_York) as UTC ISO times for vidIQ publishAt. Slots already in the past (or less
than 40 min away) roll to tomorrow, so a late run still schedules everything in the future.
usage: python3 slots.py [YYYY-MM-DD]     -> prints JSON {"shorts": [...3]}
Owner, 3 Dec: "Don't make long form videos from tomorrow, make 3 shorts only" -> 3 Short slots, no long slot."""
import datetime as dt, json, sys
from zoneinfo import ZoneInfo
ET, UTC = ZoneInfo('America/New_York'), dt.timezone.utc
FB_EXTRA = ['13:00', '20:00']   # ET; 19 Dec owner: Facebook page gets 2 extra clips a day (5 total)
SHORTS = ['11:00', '15:00', '18:00']   # ET; US late morning, afternoon and evening (vidIQ free plan: 3 uploads/day = 3 Shorts)
day = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.datetime.now(ET).date()
now = dt.datetime.now(UTC) + dt.timedelta(minutes=40)
def at(hm):
    h, m = map(int, hm.split(':')); t = dt.datetime(day.year, day.month, day.day, h, m, tzinfo=ET).astimezone(UTC)
    while t < now: t += dt.timedelta(days=1)
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')
print(json.dumps({'shorts': [at(s) for s in SHORTS], 'et_labels': SHORTS,
                  'fb_extra': [at(s) for s in FB_EXTRA], 'fb_extra_et': FB_EXTRA}, indent=1))
