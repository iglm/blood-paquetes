# transporte_seguridad_vial — Road safety

## Purpose
Reaction and braking distance with reaction time and friction as parameters (g = 9.80665 m/s² conventional exact); educational reference, not a substitute for rules or driving judgment. Original house code. Generic structures and parameters: no personal data, no real bookings and no frozen fares, schedules or country rules; always verify the current source before travelling or contracting.

## Functions
- `pub fn reaction_distance_m(speed_kmh: f64, reaction_seconds: f64) -> f64 {`
- `pub fn braking_distance_m(speed_kmh: f64, friction: f64) -> f64 {`
- `pub fn stopping_distance_m(speed_kmh: f64, reaction_seconds: f64, friction: f64) -> f64 {`
- `pub fn following_gap_m(speed_kmh: f64, gap_seconds: f64) -> f64 {`
- `pub fn kinetic_energy_ratio(speed_a: f64, speed_b: f64) -> f64 {`
- `pub fn speed_after_braking_kmh(speed_kmh: f64, friction: f64, distance_m: f64) -> f64 {`

## Example
```blood
assert transporte_seguridad_vial.reaction_distance_m(72.0, 1.0) == 20.0
```
The example is verified in `lib_tests.blood` with known numeric values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`).

## Status
Produced by Muse 8, transport and travel lane (wave 5) of `iglm/blood-paquetes`, cold-verified by a distinct account, pending only integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no origin code was copied.
