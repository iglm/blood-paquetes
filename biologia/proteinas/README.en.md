# biologia_proteinas — Proteins

## Purpose
Proteins and enzymes: Beer-Lambert, peptide mass, Henderson-Hasselbalch, Michaelis-Menten and specific activity. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `protein_conc_a280(absorbance, extinction, path_cm)` — A/(ε·l) (Beer-Lambert)
- `peptide_mass_da(sum_aa_mass, residue_count)` — Σ amino acids − (n−1)·18.015 (water lost)
- `fraction_deprotonated(pka, ph)` — 1/(1+10^(pKa−pH)) (Henderson-Hasselbalch)
- `enzyme_rate_mm(vmax, substrate, km)` — Vmax·S/(Km+S) (Michaelis-Menten)
- `specific_activity(units, protein_mg)` — units/mg protein

## Example
`biologia_proteinas.protein_conc_a280(0.85, 1.0, 1.0)` = 0.85, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
