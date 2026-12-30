# electronica_voltaje_corriente — Voltage and current

## Purpose
RMS and average values, crest factor, current density and skin depth. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `rms_from_peak_v(peak_v)` — Vpeak/sqrt(2) sine RMS V
- `rectified_avg_v(peak_v)` — 2*Vpeak/pi rectified average V
- `crest_factor(peak_v, rms_v)` — Vpeak/Vrms crest factor
- `current_density_a_mm2(amps, area_mm2)` — I/A A/mm2 density
- `skin_depth_mm(freq_hz, resistivity_ohm_m)` — 1000*sqrt(rho/(pi*f*mu0)) mm skin depth

## Structure
- `package.blood` — version 0.1.0, `caps: []`, no dependencies.
- `lib.blood` — the 5 public functions with domain guards.
- `lib_tests.blood` — known-value tests calling every function.
- `README.md` and `README.en.md` — bilingual pair.

## Example
`electronica_voltaje_corriente.rms_from_peak_v(170.0)` = 120.20815280171307, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the electronica category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE). Educational reference subset, not certified installation design.
