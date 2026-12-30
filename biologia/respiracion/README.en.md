# biologia_respiracion — Respiration

## Purpose
Respiratory physiology: respiratory quotient, Fick, alveolar ventilation and Bohr dead space. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `respiratory_quotient(co2_ml_min, o2_ml_min)` — VCO₂/VO₂
- `fick_vo2_ml_min(cardiac_output_l_min, arterial_o2, venous_o2)` — output·10·(CaO₂−CvO₂) (Fick)
- `alveolar_ventilation(tidal_ml, dead_space_ml, rate_min)` — (tidal − dead space)·rate
- `minute_ventilation(tidal_ml, rate_min)` — tidal·rate
- `bohr_dead_space_fraction(paco2, peco2)` — (PaCO₂−PeCO₂)/PaCO₂ (Bohr)

## Example
`biologia_respiracion.respiratory_quotient(200.0, 250.0)` = 0.8, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
