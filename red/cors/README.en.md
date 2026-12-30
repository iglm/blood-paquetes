# red_cors — CORS

## Purpose
CORS: amortized preflight, overhead, preflight cache and allowed origins. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `amortized_preflight_bytes(preflight_bytes, requests)` — preflight bytes / requests reusing it
- `preflight_overhead_percent(preflight_bytes, request_bytes, requests)` — 100*(preflight/requests)/request %
- `preflight_cache_hours(max_age_seconds)` — Access-Control-Max-Age/3600 hours
- `allowed_origin_percent(allowed, seen)` — 100*allowed/seen origins %
- `cors_requests_with_preflight(requests, cache_hits)` — requests + uncached preflights

## Example
`red_cors.amortized_preflight_bytes(600.0, 10.0)` = 60.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
