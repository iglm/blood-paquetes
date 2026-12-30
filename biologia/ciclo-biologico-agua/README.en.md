# biologia_ciclo_biologico_agua — Biological water cycle

## Purpose
Water balance: runoff coefficient, residence time, Tetens vapour pressure and deficit. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `runoff_coefficient(runoff_mm, precip_mm)` — runoff/precipitation
- `residence_time_days(volume_m3, flow_m3_day)` — volume/flow
- `saturation_vapor_pressure_kpa(temp_c)` — 0.6108·exp(17.27T/(T+237.3)) (Tetens)
- `vapor_pressure_deficit_kpa(temp_c, rh_pct)` — SVP·(1−RH/100)
- `water_use_efficiency(biomass_kg, water_m3)` — biomass/water

## Example
`biologia_ciclo_biologico_agua.runoff_coefficient(180.0, 1200.0)` = 0.15, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
