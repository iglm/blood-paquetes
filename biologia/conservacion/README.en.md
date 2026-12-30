# biologia_conservacion — Conservation

## Purpose
Population conservation: growth, effective size, habitat loss, species-area and inbreeding. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `population_growth_rate(n0, n1, years)` — (N₁/N₀)^(1/years) − 1
- `effective_population_size(males, females)` — 4·Nm·Nf/(Nm+Nf)
- `habitat_loss_percent(initial_ha, current_ha)` — 100·(initial−current)/initial
- `species_area_expected(c, area, z)` — c·area^z (species-area)
- `inbreeding_increase(ne)` — 1/(2Ne) (ΔF per generation)

## Example
`biologia_conservacion.population_growth_rate(100.0, 150.0, 10.0)` = 0.0413797, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
