# red_dns_basico — Basic DNS

## Purpose
DNS (RFC 1035): wire-format name, query size, amplification and TTL. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `wire_name_len(label_bytes, label_count)` — label bytes + one length byte per label + root
- `dns_query_bytes(wire_name)` — 12 header + name + 4 type/class
- `amplification_factor(response_bytes, query_bytes)` — response/query (amplification factor)
- `ttl_hours(ttl_seconds)` — TTL/3600 hours
- `compression_saving_bytes(name_len, occurrences)` — (n-1)*(name - 2-byte pointer)

## Example
`red_dns_basico.wire_name_len(10.0, 3.0)` = 14, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
