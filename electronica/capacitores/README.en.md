# electronica_capacitores — Capacitors

## Purpose
Reactance, energy, charge, series capacitance and RC time constant. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `capacitor_reactance_ohm(freq_hz, farads)` — 1/(2*pi*f*C) ohm
- `capacitor_energy_j(farads, volts)` — 0.5*C*V^2 J
- `capacitor_charge_c(farads, volts)` — C*V coulombs
- `capacitor_series_f(c1, c2)` — C1*C2/(C1+C2) F
- `rc_time_constant_s(ohms, farads)` — R*C s

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_capacitores.capacitor_reactance_ohm(60.0, 1e-05)` = 265.25823848649225, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
