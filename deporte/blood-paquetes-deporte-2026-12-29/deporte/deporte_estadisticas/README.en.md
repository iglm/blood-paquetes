# deporte_estadisticas — Sports statistics

## Purpose
Generic match statistics: possession, shot accuracy, conversion, passing, expected-goals difference and per-ninety pace. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn possession_share(team_minutes: f64, total_minutes: f64) -> f64 {`
- `pub fn shot_accuracy(on_target: f64, shots: f64) -> f64 {`
- `pub fn shot_conversion(goals: f64, shots: f64) -> f64 {`
- `pub fn pass_completion(completed: f64, attempted: f64) -> f64 {`
- `pub fn xg_difference(expected_goals: f64, goals: f64) -> f64 {`
- `pub fn per_ninety(value: f64, minutes: f64) -> f64 {`

## Example
```blood
assert deporte_estadisticas.possession_share(54.0, 90.0) == 0.6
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
Produced by Muse 8, sports lane (wave 6) of `iglm/blood-paquetes`, cold-verified by a distinct account, pending only integration by Muse 1. Own code license: MIT (repository LICENSE). Reference origin and license declared in the lane `LICENCIAS.md`; no origin code was copied.
