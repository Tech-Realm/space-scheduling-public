# booking-without-double-booking

## Goal

Take bookings for a person or room with no double-booking, then export confirmed ones to .ics and CSV. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

## Steps

1. A booking holds a resource for [start, end); back-to-back is fine, overlap is rejected.
2. Cancelled bookings free the slot.
3. Export confirmed bookings as iCalendar (`bookings.ics`) and CSV.

## Edge cases

- Store times in UTC; show them in the viewer's zone.
- End must be after start.

## Don'ts

- Don't put client phone numbers in the event title.

## Check

`lp pack check scheduling/booking-without-double-booking` runs outcome/checks.yaml.
