# red_codigos_http — HTTP status codes

## Purpose
HTTP status classes and rates (RFC 9110) over per-class counts. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `status_class(code)` — floor(code/100) (1 to 5)
- `success_percent(ok, total)` — 100*2xx/total %
- `error_percent(client_errors, server_errors, total)` — 100*(4xx+5xx)/total %
- `server_error_percent(server_errors, total)` — 100*5xx/total %
- `retryable_percent(retryable, total)` — 100*retryable (408, 429, 5xx)/total %

## Example
`red_codigos_http.status_class(200.0)` = 2, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
