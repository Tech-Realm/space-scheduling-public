# Evidence: free-slots

Recorded by `lp pack check` in the TechRealm sandbox (lp 1.0.7). Re-run it yourself: `logicpacks pack check free-slots`.

## Checks

```yaml
checks:
  - {"name": "slots", "run": "python3 code/slots.py selftest outcome/fixtures/availability.json outcome/fixtures/expected.json", "expect_stdout": "SLOTS OK"}
rubric:
  - "The outcome works for a real user: List free booking slots from working hours, busy times, buffers and minimum notice in the right time zone"
```

## Version 1.0.0: 7 of 7 recorded runs passed

| when | route | inputs | env | result | secs |
|---|---|---|---|---|---|
| 2026-12-04T00:29:56 | stdlib | default | darwin-a8f040c2 | PASS | 0.06 |
| 2026-12-04T18:00:39 | stdlib | default | darwin-a8f040c2 | PASS | 0.31 |
| 2026-12-04T18:00:39 | stdlib | default | darwin-a8f040c2 | PASS | 0.14 |
| 2026-12-04T18:00:39 | stdlib | default | darwin-a8f040c2 | PASS | 0.2 |
| 2026-12-04T18:13:43 | stdlib | default | darwin-a8f040c2 | PASS | 0.17 |
| 2026-12-04T18:13:43 | stdlib | default | darwin-a8f040c2 | PASS | 0.07 |
| 2026-12-04T18:13:43 | stdlib | default | darwin-a8f040c2 | PASS | 0.18 |

## Inputs (fixtures)

- `outcome/fixtures/availability.json`
- `outcome/fixtures/expected.json`

