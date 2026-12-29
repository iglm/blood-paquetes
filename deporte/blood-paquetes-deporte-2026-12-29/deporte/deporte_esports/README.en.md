# deporte_esports — Esports: tournaments

## Purpose
Generic esports tournament structure: wins to take a series, maps, KDA and prize share as a parameter. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn series_wins_needed(best_of: f64) -> f64 {`
- `pub fn map_win_ratio(maps_won: f64, maps_played: f64) -> f64 {`
- `pub fn round_difference(rounds_won: f64, rounds_lost: f64) -> f64 {`
- `pub fn kda_ratio(kills: f64, deaths: f64, assists: f64) -> f64 {`
- `pub fn prize_share_amount(prize_pool: f64, share: f64) -> f64 {`
- `pub fn win_streak_ratio(streak_wins: f64, matches: f64) -> f64 {`

## Example
```blood
assert deporte_esports.series_wins_needed(5.0) == 3.0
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
