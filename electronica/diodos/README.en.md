# electronica_diodos — Diodes

## Purpose
Shockley equation, dynamic resistance, rectification and ripple. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `diode_shockley_amps(volts, sat_amps, ideality, thermal_volts)` — Is*(exp(V/(n*Vt))-1) A
- `diode_dynamic_ohm(amps, ideality, thermal_volts)` — n*Vt/I ohm
- `diode_power_w(volts, amps)` — V*I W
- `full_wave_avg_v(peak_volts)` — 2*Vpeak/pi V full-wave average
- `rectifier_ripple_v(load_amps, freq_hz, farads)` — I/(f*C) V approx ripple

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_diodos.diode_shockley_amps(0.7, 1e-14, 1.0, 0.02585)` = 0.005759597835889073, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
