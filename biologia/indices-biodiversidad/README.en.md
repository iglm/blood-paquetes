# biologia_indices_biodiversidad — Biodiversity indices

## Purpose
Diversity indices over species counts: Shannon, Simpson, richness, Pielou evenness and Margalef. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `shannon_index(counts)` — H = −Σ p·ln p (Shannon)
- `simpson_index(counts)` — 1 − Σ p² (Simpson)
- `species_richness(counts)` — species with count > 0
- `pielou_evenness(counts)` — J = H/ln S (Pielou)
- `margalef_index(counts)` — (S−1)/ln N (Margalef)

## Example
`shannon_index([10, 20, 30, 40])` = 1.27985, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
