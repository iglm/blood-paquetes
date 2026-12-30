# biologia_fotosintesis — Photosynthesis

## Purpose
Light response and carboxylation: rectangular hyperbola, compensation point and Rubisco Michaelis. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `gross_photosynthesis(amax, alpha, par)` — Amax·α·PAR/(Amax+α·PAR)
- `net_photosynthesis(amax, alpha, par, rd)` — gross − Rd
- `light_compensation_point(rd, alpha, amax)` — Rd·Amax/(α·(Amax−Rd))
- `photosynthetic_wue(assimilation, transpiration)` — assimilation/transpiration
- `rubisco_carboxylation(vcmax, ci, gamma_star, km)` — Vcmax·(Ci−Γ*)/(Ci+Km)

## Example
`biologia_fotosintesis.gross_photosynthesis(25.0, 0.05, 1000.0)` = 16.6667, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
