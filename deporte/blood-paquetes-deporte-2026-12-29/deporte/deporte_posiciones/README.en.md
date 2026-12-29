# deporte_posiciones — Positions

## Purpose
Generic line distribution in a team: line totals, outfield players, each line's share and validity of a ten-outfield formation. Original house code. Generic structures and parameters: no personal data, no individual medical or nutrition advice and no frozen competition rules; always verify the current source.

## Functions
- `pub fn formation_outfield_total(defenders: f64, midfielders: f64, forwards: f64) -> f64 {`
- `pub fn outfield_players(total_players: f64, goalkeepers: f64) -> f64 {`
- `pub fn line_share(line_players: f64, outfield_total: f64) -> f64 {`
- `pub fn is_valid_formation(defenders: f64, midfielders: f64, forwards: f64) -> bool {`
- `pub fn defensive_ratio(defenders: f64, forwards: f64) -> f64 {`
- `pub fn average_line_size(outfield_total: f64, lines: f64) -> f64 {`

## Example
```blood
assert deporte_posiciones.formation_outfield_total(4.0, 4.0, 2.0) == 10.0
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
