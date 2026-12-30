# red_cache_http — HTTP cache

## Purpose
HTTP cache age and freshness (RFC 9111): apparent, corrected and current age, hit ratio and remaining TTL. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `apparent_age(response_time, date_value)` — max(0, response time - date value)
- `corrected_initial_age(apparent, age_value, response_delay)` — max(apparent, Age + response delay)
- `current_age(corrected_initial, now, response_time)` — corrected initial + resident time
- `cache_hit_percent(hits, misses)` — 100*hits/(hits+misses) %
- `ttl_remaining_percent(max_age, age)` — 100*max(0,max-age-age)/max-age %

## Example
`red_cache_http.apparent_age(100.0, 90.0)` = 10, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
