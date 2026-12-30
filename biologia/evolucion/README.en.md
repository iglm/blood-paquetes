# biologia_evolucion — Evolution

## Purpose
Population genetics: Hardy-Weinberg, selection, mutation-selection balance and drift. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `hw_heterozygote_freq(p)` — 2p(1−p) (Hardy-Weinberg)
- `hw_homozygote_freq(p)` — p² (Hardy-Weinberg)
- `allele_after_selection(p, w_a, w_b)` — p·wA/(p·wA+q·wB)
- `mutation_selection_balance(mu, s)` — √(μ/s) (recessive)
- `drift_variance(p, ne)` — p(1−p)/(2Ne)

## Example
`biologia_evolucion.hw_heterozygote_freq(0.6)` = 0.48, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
