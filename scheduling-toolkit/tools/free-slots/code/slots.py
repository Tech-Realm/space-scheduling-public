#!/usr/bin/env python3
"""Free booking slots from working hours + busy intervals, with buffers, minimum notice and a time zone (zoneinfo).
usage: slots.py <availability.json> [--json]  |  slots.py selftest <availability.json> <expected.json>   (MIT)
availability.json: {tz, days: ["2026-12-08", ...], hours: {"mon": ["09:00","13:00"], ...}, slot_min, buffer_min,
                    min_notice_min, now, busy: [[start_iso_utc, end_iso_utc], ...]}"""
import json
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

DAYS = ["mon", "tue", "wed", "thu", "fri", "sat", "sun"]


def parse_utc(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).astimezone(timezone.utc)


def free_slots(av):
    tz = ZoneInfo(av["tz"])
    step = timedelta(minutes=av["slot_min"])
    buf = timedelta(minutes=av.get("buffer_min", 0))
    earliest = parse_utc(av["now"]) + timedelta(minutes=av.get("min_notice_min", 0))
    busy = [(parse_utc(a) - buf, parse_utc(b) + buf) for a, b in av.get("busy", [])]
    out = []
    for d in av["days"]:
        day = datetime.fromisoformat(d)
        hours = av["hours"].get(DAYS[day.weekday()])
        if not hours:
            continue
        h0, h1 = [datetime.combine(day.date(), datetime.strptime(h, "%H:%M").time(), tz) for h in hours]
        t = h0
        while t + step <= h1:
            s0, s1 = t.astimezone(timezone.utc), (t + step).astimezone(timezone.utc)
            if s0 >= earliest and not any(s0 < b1 and b0 < s1 for b0, b1 in busy):
                out.append(t.isoformat(timespec="minutes"))
            t += step
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["selftest"]:
        got, want = free_slots(json.load(open(a[1]))), json.load(open(a[2]))
        if got != want:
            sys.exit("SLOTS FAIL\n got  %s\n want %s" % (got, want))
        print("SLOTS OK %d free slots" % len(got))
    elif a:
        s = free_slots(json.load(open(a[0])))
        print(json.dumps(s, indent=1) if "--json" in a else "\n".join(s))
    else:
        sys.exit(__doc__)
