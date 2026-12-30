# red_query_strings — Query strings

## Purpose
Query strings (RFC 3986): percent-encoding, parameters and overhead. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `percent_encoded_worst_len(bytes)` — worst case %XX: 3 per byte
- `query_param_count(separators)` — & separators + 1 parameters
- `avg_param_bytes(query_len, params)` — (length - separators)/parameters
- `encoding_overhead_percent(encoded_len, raw_len)` — 100*(encoded-raw)/raw %
- `url_with_query_len(base_len, query_len)` — base + ? + query

## Example
`red_query_strings.percent_encoded_worst_len(10.0)` = 30, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
