# biologia_hongos — Fungi

## Purpose
Fungal growth: colony area, radial growth, spore germination and substrate conversion. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `colony_area_cm2(radius_cm)` — π r²
- `radial_growth_rate(r1_mm, r2_mm, days)` — (r₂−r₁)/days
- `spore_germination_percent(germinated, total)` — 100·germinated/total
- `substrate_conversion_percent(biomass_g, substrate_g)` — 100·biomass/substrate
- `fungal_biomass_ergosterol(ergosterol_mg, factor)` — ergosterol·conversion factor

## Example
`biologia_hongos.colony_area_cm2(4.5)` = 63.6173, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
