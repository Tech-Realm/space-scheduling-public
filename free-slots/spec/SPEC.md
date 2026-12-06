# free-slots

## Goal

List free booking slots from working hours, busy times, buffers and minimum notice in the right time zone.

## Steps

1. Fill `availability.json`: time zone, days, working hours per weekday, slot length, buffer, minimum notice, busy intervals (UTC, from the calendar).
2. `python3 code/slots.py availability.json` lists free slot starts in local time.
3. Check with the fixture: `python3 code/slots.py selftest ...`.

## Edge cases

- DST zones: zoneinfo handles the shift; never add fixed offsets by hand.
- Busy times come from CalDAV/Google free-busy; refresh before offering slots.

## Don'ts

- Don't offer slots inside the minimum notice window.

## Check

`lp pack check scheduling/free-slots` runs outcome/checks.yaml.
