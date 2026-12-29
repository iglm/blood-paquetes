# deporte_torneos — Tournaments: brackets

## Purpose
Generic knockout bracket structure: single-elimination matches, byes from the draw size, two-leg aggregate and tiebreak need. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn single_elimination_matches(teams: f64) -> f64 {`
- `pub fn bracket_byes(draw_size: f64, teams: f64) -> f64 {`
- `pub fn two_leg_aggregate(first_leg: f64, second_leg: f64) -> f64 {`
- `pub fn aggregate_margin(aggregate_a: f64, aggregate_b: f64) -> f64 {`
- `pub fn needs_tiebreak(aggregate_a: f64, aggregate_b: f64) -> bool {`
- `pub fn matches_per_round(teams_in_round: f64) -> f64 {`

## Example
```blood
assert deporte_torneos.single_elimination_matches(16.0) == 15.0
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
