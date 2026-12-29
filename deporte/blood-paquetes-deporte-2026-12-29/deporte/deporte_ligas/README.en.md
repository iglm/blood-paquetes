# deporte_ligas — Leagues: points

## Purpose
Generic league accounting with the declared common 3-1-0 system: points, per-match pace, unbeaten matches and reachable maximum. Another system is recomputed outside. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn league_points(wins: f64, draws: f64) -> f64 {`
- `pub fn points_per_match(points: f64, matches: f64) -> f64 {`
- `pub fn win_ratio(wins: f64, matches: f64) -> f64 {`
- `pub fn unbeaten_matches(wins: f64, draws: f64) -> f64 {`
- `pub fn max_points_remaining(matches_left: f64) -> f64 {`
- `pub fn points_gap(leader_points: f64, team_points: f64) -> f64 {`

## Example
```blood
assert deporte_ligas.league_points(10.0, 5.0) == 35.0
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
