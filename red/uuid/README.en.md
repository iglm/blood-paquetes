# red_uuid — UUID

## Purpose
UUID (RFC 9562): v4 entropy, birthday collision and text overhead. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `uuid_v4_entropy_bits()` — 122 random bits in v4
- `uuid_collision_probability(count)` — 1-exp(-n(n-1)/(2*2^122))
- `uuid_text_overhead_percent()` — 100*(36-16)/16 % text vs binary
- `uuid_hex_digits()` — 32 hex digits
- `uuid_expected_collisions(count)` — n^2/(2*2^122)

- `es_valido(s)` — real 8-4-4-4-12 hex format over text (completed at home 2026-12-30)
- `version(s)` / `variante_rfc(s)` — version digit and RFC variant
- `formatear(hex32)` — inserts hyphens; does not generate UUIDs (needs host randomness)

## Example
`red_uuid.uuid_v4_entropy_bits()` = 122, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
