# biologia_ecosistemas — Ecosystems

## Purpose
Production and decomposition: net primary production, litter decay, half-life and turnover. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `net_primary_production(gpp, autotrophic_respiration)` — GPP − autotrophic respiration
- `npp_gpp_percent(npp, gpp)` — 100·NPP/GPP
- `litter_mass_remaining(m0, k_year, years)` — M₀·exp(−k·years) (Olson)
- `litter_half_life_years(k_year)` — ln2/k
- `standing_crop_turnover(npp, biomass)` — NPP/standing biomass

## Example
`biologia_ecosistemas.net_primary_production(1800.0, 900.0)` = 900, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
