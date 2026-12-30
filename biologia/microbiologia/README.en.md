# biologia_microbiologia — Microbiology

## Purpose
Quantitative microbiology: serial dilutions, log reduction, thermal D-value and load per gram. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `serial_dilution_conc(c0, dilution_factor, steps)` — C₀/factor^steps
- `log_reduction(n0, n1)` — log₁₀(N₀/N₁)
- `percent_reduction(n0, n1)` — 100·(1−N₁/N₀)
- `d_value_at_temp(d_ref_min, t_ref_c, temp_c, z_c)` — Dref·10^((Tref−T)/z)
- `cfu_per_gram(colonies, mass_g, dilution)` — colonies/(mass·dilution)

## Example
`biologia_microbiologia.serial_dilution_conc(1000000.0, 10.0, 3.0)` = 1000, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
