# electronica_led — LEDs

## Purpose
Series resistor, power, efficacy, max series count and PWM average current. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `led_series_resistor_ohm(supply_v, forward_v, amps)` — (Vs-Vf)/I ohm
- `led_resistor_power_w(supply_v, forward_v, amps)` — (Vs-Vf)*I W
- `led_efficacy_lm_w(lumens, watts)` — lm/W efficacy
- `led_max_series(supply_v, forward_v, margin_v)` — floor((Vs-margin)/Vf) LEDs in series
- `led_pwm_avg_amps(peak_amps, duty)` — Ipeak*duty average A

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_led.led_series_resistor_ohm(5.0, 2.0, 0.02)` = 150.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
