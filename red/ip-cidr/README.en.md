# red_ip_cidr — IP and CIDR

## Purpose
IPv4 CIDR: addresses, usable hosts, subnets and usable share. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `cidr_total_addresses(prefix)` — 2^(32-prefix)
- `cidr_usable_hosts(prefix)` — 2^(32-prefix) - 2 (network and broadcast)
- `subnet_count(old_prefix, new_prefix)` — 2^(new - old)
- `cidr_usable_percent(prefix)` — 100*usable/total %
- `host_bits(prefix)` — 32 - prefix host bits

## Example
`red_ip_cidr.cidr_total_addresses(24.0)` = 256, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
