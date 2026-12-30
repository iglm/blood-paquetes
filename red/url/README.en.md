# red_url — URL

## Purpose
URL (RFC 3986): component length, encoding and relative saving. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `url_total_len(scheme_len, host_len, path_len, query_len)` — scheme + :// + host + path + query
- `host_label_count(dots)` — dots + 1 labels
- `path_depth(slashes)` — slashes - 1 segments after root
- `relative_url_saving_percent(absolute_len, relative_len)` — 100*(absolute-relative)/absolute %
- `url_encoded_worst_len(bytes)` — worst case %XX: 3 per byte

## Example
`red_url.url_total_len(5.0, 11.0, 6.0, 0.0)` = 25, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
