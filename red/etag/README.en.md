# red_etag — ETag

## Purpose
ETag (RFC 9110): validator size, 304 revalidation and bandwidth saving. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `etag_header_bytes(tag_len, weak)` — tag + quotes + W/ if weak
- `revalidation_saving_percent(full_bytes, not_modified_bytes)` — 100*(full - 304)/full %
- `bandwidth_saved_bytes(requests, full_bytes, not_modified_bytes)` — requests*(full - 304)
- `etag_entropy_bits(hex_chars)` — hex chars*4 bits
- `not_modified_percent(not_modified, total)` — 100*304/total %

## Example
`red_etag.etag_header_bytes(32.0, 0.0)` = 34, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
