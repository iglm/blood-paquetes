# biologia_bacterias — Bacteria

## Purpose
Bacterial growth: exponential population, generation time, CFU/mL, Monod kinetics and specific rate. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `growth_population(n0, minutes, generation_min)` — N₀·2^(t/g)
- `generation_time_min(n0, n1, minutes)` — t·ln2/ln(N₁/N₀)
- `cfu_per_ml(colonies, volume_ml, dilution)` — colonies/(volume·dilution)
- `monod_rate(mu_max, substrate, ks)` — μmax·S/(Ks+S) (Monod)
- `specific_growth_rate(n0, n1, hours)` — ln(N₁/N₀)/hours

## Example
`biologia_bacterias.growth_population(1000.0, 120.0, 30.0)` = 16000, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
