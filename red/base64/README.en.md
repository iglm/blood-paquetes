# red_base64 — Base64

## Purpose
Base64 encoding (RFC 4648): encoded length, padding, groups and overhead. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `b64_encoded_len(bytes)` — ceil(n/3)*4 chars
- `b64_padding_count(bytes)` — (3 - n mod 3) mod 3 pad chars
- `b64_decoded_max_len(chars)` — floor(c/4)*3 max bytes
- `b64_overhead_percent(bytes)` — 100*(encoded-n)/n %
- `b64_data_chars(bytes)` — encoded - padding

- `codificar(s)` — real Base64 over text: `codificar("cafe")` = `Y2FmZQ==` (completed at home 2026-12-30)
- `decodificar(s)` — real inverse, error on invalid symbol

## Example
`red_base64.b64_encoded_len(3.0)` = 4, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
