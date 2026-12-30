# electronica_motores — Motors

## Purpose
Torque, synchronous speed, slip, efficiency and current. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `motor_torque_nm(watts, rpm)` — P*60/(2*pi*rpm) N*m
- `motor_sync_rpm(freq_hz, poles)` — 120*f/poles synchronous rpm
- `motor_slip_percent(sync_rpm, rotor_rpm)` — 100*(ns-nr)/ns % slip
- `motor_shaft_power_w(torque_nm, rpm)` — torque*2*pi*rpm/60 W
- `motor_current_a(watts, volts, power_factor, efficiency)` — P/(V*pf*efficiency) A single-phase

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_motores.motor_torque_nm(750.0, 1500.0)` = 4.7746482927568605, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
