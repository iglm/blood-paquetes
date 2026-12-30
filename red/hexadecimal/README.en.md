# red_hexadecimal — Hexadecimal

## Purpose
Hexadecimal: length, bytes, bits and maximum value. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `hex_len(bytes)` — 2 chars per byte
- `hex_decoded_bytes(chars)` — floor(chars/2) bytes
- `hex_chars_for_bits(bits)` — ceil(bits/4) chars
- `hex_max_value(chars)` — 16^chars - 1
- `hex_overhead_percent(bytes)` — 100*(2n-n)/n %

- `codificar(s)` — real hex over text: `codificar("cafe")` = `63616665` (completed at home 2026-12-30)
- `decodificar(s)` — real inverse, error on odd length or invalid symbol

## Example
`red_hexadecimal.hex_len(16.0)` = 32, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
