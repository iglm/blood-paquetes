# red_puertos — Ports

## Purpose
TCP/UDP ports: IANA ranges and ephemeral collision probability. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `port_range_size(low, high)` — high - low + 1
- `well_known_percent()` — 100*1024/65536 % well-known
- `ephemeral_collision_probability(draws, range_size)` — 1-exp(-n(n-1)/(2*range)) birthday
- `expected_port_collisions(draws, range_size)` — n^2/(2*range)
- `port_class(port)` — 0 well-known, 1 registered, 2 dynamic

## Example
`red_puertos.port_range_size(49152.0, 65535.0)` = 16384, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
