# biologia_cadena_alimentaria — Food chain

## Purpose
Trophic energy flow: transfer, assimilation and production efficiencies, and energy per level. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `transfer_efficiency_pct(production, prev_production)` — 100·production/previous level production
- `energy_at_level(e0, efficiency, levels)` — E₀·efficiency^levels
- `assimilation_efficiency_pct(assimilated, ingested)` — 100·assimilated/ingested
- `net_production_efficiency_pct(production, assimilated)` — 100·production/assimilated
- `trophic_levels_supported(e0, min_energy, efficiency)` — ln(Emin/E₀)/ln(efficiency)

## Example
`biologia_cadena_alimentaria.transfer_efficiency_pct(120.0, 1000.0)` = 12, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
