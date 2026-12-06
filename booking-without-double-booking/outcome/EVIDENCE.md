# Evidence: booking-without-double-booking

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check booking-without-double-booking`.

## Checks

```yaml
checks:
  - {"name": "reference-flow", "run": "python3 code/refflow.py scenario code/schema.json outcome/fixtures/scenario.json --out outcome/out", "expect_stdout": "FLOW OK"}
  - {"name": "export-readable", "run": "python3 -c \"import glob,os;fs=glob.glob('outcome/out/*.csv')+glob.glob('outcome/out/*.json');assert fs and all(os.path.getsize(f)>20 for f in fs);print('EXPORTS',len(fs))\"", "expect_regex": "EXPORTS [1-9]"}
rubric:
  - "The outcome works for a real user: Take bookings for a person or room with no double-booking, then export confirmed ones to .ics and CSV"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:55 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.26 |
| 2026-12-04T18:00:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.68 |
| 2026-12-04T18:00:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.27 |
| 2026-12-04T18:00:39 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.23 |
| 2026-12-04T18:13:43 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.3 |
| 2026-12-04T18:13:43 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.28 |
| 2026-12-04T18:13:43 | stdlib-reference | default | darwin-a8f040c2 | PASS | 0.36 |

## Inputs (fixtures)

- `outcome/fixtures/scenario.json`

