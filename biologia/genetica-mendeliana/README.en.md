# biologia_genetica_mendeliana — Mendelian genetics

## Purpose
Mendelian inheritance: recessive/dominant offspring, chi-square, recombination and Haldane distance. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `recessive_offspring_percent(p_mother, p_father)` — 100·p(mother)·p(father)
- `dominant_offspring_percent(p_mother, p_father)` — 100·(1−p(mother)·p(father))
- `chi_square_two(o1, e1, o2, e2)` — Σ(O−E)²/E (2 classes)
- `recombination_percent(recombinants, total)` — 100·recombinants/total
- `haldane_map_distance_cm(r)` — −50·ln(1−2r) cM (Haldane)

## Example
`biologia_genetica_mendeliana.recessive_offspring_percent(0.5, 0.5)` = 25, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
