# electronica_inductores — Inductors

## Purpose
Reactance, energy, parallel inductance, L/R constant and Q. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `inductor_reactance_ohm(freq_hz, henries)` — 2*pi*f*L ohm
- `inductor_energy_j(henries, amps)` — 0.5*L*I^2 J
- `inductor_parallel_h(l1, l2)` — L1*L2/(L1+L2) H
- `lr_time_constant_s(henries, ohms)` — L/R s
- `inductor_q(freq_hz, henries, ohms)` — 2*pi*f*L/R Q factor

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_inductores.inductor_reactance_ohm(60.0, 0.1)` = 37.69911184307752, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
