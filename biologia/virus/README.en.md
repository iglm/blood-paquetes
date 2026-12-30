# biologia_virus — Viruses

## Purpose
Quantitative virology: log10 viral load, R0, herd immunity threshold, half-life and MOI. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `log10_viral_load(copies_ml)` — log₁₀(copies/mL)
- `basic_reproduction_number(beta_day, infectious_days)` — β·infectious days (R0)
- `herd_immunity_threshold_percent(r0)` — 100·(1−1/R0)
- `viral_half_life_hours(decay_k_hour)` — ln2/k
- `multiplicity_of_infection(pfu, cells)` — PFU/cells (MOI)

## Example
`biologia_virus.log10_viral_load(1000000.0)` = 6, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
