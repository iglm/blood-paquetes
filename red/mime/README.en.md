# red_mime — MIME

## Purpose
MIME (RFC 2045/2046): base64 attachments with line breaks, multipart and quoted-printable. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `mime_base64_bytes(bytes)` — base64 + CRLF every 76 chars
- `multipart_overhead_bytes(parts, boundary_len)` — parts*(boundary+6) + closing (boundary+8)
- `quoted_printable_worst_bytes(bytes)` — worst case =XX: 3 bytes per byte
- `mime_overhead_percent(encoded_bytes, raw_bytes)` — 100*(encoded-raw)/raw %
- `avg_part_bytes(total_bytes, parts)` — total/parts

## Example
`red_mime.mime_base64_bytes(57.0)` = 78, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
