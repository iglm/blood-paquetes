# biologia_clasificacion_animales — Animal classification

## Purpose
Animal diversity and allometry: endemism, species per genus, Kleiber metabolism and heart rate. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `endemic_percent(endemic, total)` — 100·endemic/total
- `species_per_genus(species, genera)` — species/genera
- `kleiber_bmr_w(mass_kg)` — 3.4·mass^0.75 (Kleiber)
- `heart_rate_bpm(mass_kg)` — 241·mass^−0.25
- `brain_body_percent(brain_g, body_g)` — 100·brain/body

## Example
`biologia_clasificacion_animales.endemic_percent(35.0, 200.0)` = 17.5, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
