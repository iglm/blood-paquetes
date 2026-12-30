# red_jwt_estructura — JWT structure

## Purpose
JWT (RFC 7519): base64url segments, total size, overhead and lifetime. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `jwt_segment_chars(bytes)` — ceil(bytes*4/3) without padding
- `jwt_total_chars(header_bytes, payload_bytes, signature_bytes)` — three segments + 2 dots
- `jwt_overhead_percent(token_chars, payload_bytes)` — 100*(token-payload)/payload %
- `jwt_remaining_seconds(exp, now)` — max(0, exp - now)
- `jwt_signature_bits(signature_bytes)` — signature bytes*8 bits

- `codificar_segmento(s)` — real base64url without padding (completed at home 2026-12-30)
- `armar_token(encabezado, carga, firma_b64url)` — three dotted segments; does not sign or verify
- `es_estructura_valida(token)` — three non-empty segments

## Example
`red_jwt_estructura.jwt_segment_chars(36.0)` = 48, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
