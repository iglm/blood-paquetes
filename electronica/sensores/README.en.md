# electronica_sensores — Sensors

## Purpose
Beta thermistor, RTD, divider, ADC resolution and quantization error. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `thermistor_ohm(r0, beta, temp_k, t0_k)` — R0*exp(B*(1/T-1/T0)) ohm thermistor
- `rtd_ohm(r0, alpha, delta_c)` — R0*(1+alpha*dT) ohm RTD
- `sensor_divider_v(supply_v, r_fixed, r_sensor)` — V*Rsensor/(Rfixed+Rsensor) divider
- `adc_lsb_v(vref, bits)` — Vref/2^bits V per LSB
- `adc_quant_error_v(vref, bits)` — 0.5*Vref/2^bits V max quantization error

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_sensores.thermistor_ohm(10000.0, 3950.0, 298.15, 298.15)` = 10000.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
