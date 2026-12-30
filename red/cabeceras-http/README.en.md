# red_cabeceras_http — HTTP headers

## Purpose
HTTP header sizing (RFC 9110): line, block, average, overhead and HPACK saving. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `header_line_bytes(name_len, value_len)` — name + value + 4 (colon, space, CRLF)
- `headers_block_bytes(lines_bytes, count)` — lines + final CRLF
- `avg_header_bytes(block_bytes, count)` — block / header count
- `headers_overhead_percent(block_bytes, body_bytes)` — 100*block/(block+body) %
- `hpack_saving_percent(literal_bytes, indexed_bytes)` — 100*(literal-indexed)/literal % (HPACK, RFC 7541)

## Example
`red_cabeceras_http.header_line_bytes(4.0, 9.0)` = 17, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
