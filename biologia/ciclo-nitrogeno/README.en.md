# biologia_ciclo_nitrogeno — Nitrogen cycle

## Purpose
Farm nitrogen: use efficiency, surplus, mineralisation, leaching and biological fixation. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `nitrogen_use_efficiency(yield_kg, n_applied_kg)` — yield/N applied
- `n_surplus_kg_ha(inputs, outputs)` — inputs − outputs
- `n_mineralized(pool_kg, rate_day, days)` — pool·(1−exp(−k·days))
- `leaching_fraction(drainage_mm, precip_mm)` — drainage/precipitation
- `bnf_kg_ha(biomass_kg_ha, n_fraction, fraction_from_air)` — biomass·N fraction·fraction from air (BNF)

## Example
`biologia_ciclo_nitrogeno.nitrogen_use_efficiency(6000.0, 150.0)` = 40, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
