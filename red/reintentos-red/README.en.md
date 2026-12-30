# red_reintentos_red — Network retries

## Purpose
Retries with exponential backoff, cap, total wait and success probability. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `backoff_delay(base, attempt)` — base*2^attempt
- `capped_backoff_delay(base, attempt, cap)` — min(cap, base*2^attempt)
- `total_backoff_wait(base, attempts)` — base*(2^n-1) geometric series
- `retry_success_probability(p, attempts)` — 1-(1-p)^n
- `expected_attempts(p)` — 1/p expected attempts

## Example
`red_reintentos_red.backoff_delay(100.0, 3.0)` = 800, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
