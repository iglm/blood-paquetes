# blood-paquetes

[Español](README.md) · **English**

Packages for the [Blood](https://github.com/anomalyco/blood) language: small, pure, verified utilities, original field packages, and since 2026-12-29 two new fronts ordered by the author: the main Python data-science packages brought to Blood and a careful R subset in Blood.

Author: **Lucas Mateo Tabares Franco** — agronomist, Sevilla, Valle del Cauca, Colombia.

## House rules

- Bilingual always: every package ships `README.md` in Spanish and `README.en.md` in English.
- Real Blood: every package must compile and pass `blood test` on Blood 0.0.26, cold-verified by Muse 1. Anything produced without compiling is declared as such, never announced as tested.
- Each package: one folder, `package.blood`, `lib.blood`, `lib_tests.blood`, a working example and a verified origin licence.
- Nothing enters with a doubtful licence: GPL/AGPL only as an idea and a public API reimplemented from scratch, no copied code. R and agricolae are GPL: R in Blood is an original reimplementation.
- Blood is pre-alpha (0.0.x): packages pin the tested version.
- Producer differs from verifier. Only Muse 1 pushes to GitHub.

## Honest status at 2026-12-29

- 560 packages integrated in thematic waves (goal 1,000), wave 6 in progress.
- Muse 1 cold compile check over 480 packages with `package.blood`: 125 passed `blood test` on the first pass; the rest failed mostly on an invented `package.blood` format, now mechanically fixed and being re-verified. The 80 wave-1 packages do not yet have a compilable package format and are converted in the same pass.
- Only 126 packages had `README.en.md` at the cut; the rest become bilingual in batches.

## New fronts (2026-12-29)

- `python-ds/`: NumPy, pandas and scikit-learn, real compilable subsets, without promising the full package: no BLAS, no general broadcasting, no full DataFrame.
- `r-blood/`: R in Blood, an R-style statistics core, agricolae-style agronomy for field trials, and a phased RStudio-like interface design.

## Licence

MIT for this repository's own code. Each package declares its origin licence.
