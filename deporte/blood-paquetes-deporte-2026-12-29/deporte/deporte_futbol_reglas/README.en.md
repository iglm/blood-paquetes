# deporte_futbol_reglas — Football: rules

## Purpose
Generic numeric structure of a football match: regulation minutes, added time, remaining players and goal margin. Each competition's concrete rules enter as parameters. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn regulation_minutes(half_minutes: f64, halves: f64) -> f64 {`
- `pub fn total_match_minutes(regulation: f64, added: f64) -> f64 {`
- `pub fn players_remaining(starters: f64, sent_off: f64) -> f64 {`
- `pub fn is_full_side(players: f64) -> bool {`
- `pub fn goal_margin(goals_for: f64, goals_against: f64) -> f64 {`
- `pub fn minutes_per_goal(minutes: f64, goals: f64) -> f64 {`

## Example
```blood
assert deporte_futbol_reglas.regulation_minutes(45.0, 2.0) == 90.0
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
