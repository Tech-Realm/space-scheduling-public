<!-- lp:generated:start -->
# Scheduling (public packs): pack index

Space `scheduling-public` · category enterprise · visibility public-approved · owner waleed

## enterprise

### booking-without-double-booking 1.0.0

Take bookings for a person or room with no double-booking, then export confirmed ones to .ics and CSV

Goal: Take bookings for a person or room with no double-booking, then export confirmed ones to .ics and CSV. Our reference flow (`code/refflow.py`, stdlib sqlite) proves the records, allowed moves, numbers and export; the same rules carry over to the self-hosted app.

- path: `booking-without-double-booking/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 2/2 via stdlib-reference · reliability 7/7

### free-slots 1.0.0

List free booking slots from working hours, busy times, buffers and minimum notice in the right time zone

Goal: List free booking slots from working hours, busy times, buffers and minimum notice in the right time zone.

- path: `free-slots/`
- keys: none
- tools: python3, docker
- tested with: claude-opus-4
- checks: L2 test-verified · 1/1 via stdlib · reliability 7/7
<!-- lp:generated:end -->
