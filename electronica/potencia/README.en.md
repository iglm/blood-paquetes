# electronica_potencia — Power

## Purpose
Apparent, real, reactive, three-phase power and power factor. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `apparent_power_va(volts, amps)` — V*I VA apparent
- `real_power_w(volts, amps, power_factor)` — V*I*pf W real
- `reactive_power_var(apparent_va, real_w)` — sqrt(S^2-P^2) var reactive
- `three_phase_power_w(line_volts, amps, power_factor)` — sqrt(3)*Vline*I*pf W three-phase
- `power_factor_ratio(real_w, apparent_va)` — P/S power factor

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_potencia.apparent_power_va(120.0, 10.0)` = 1200.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
