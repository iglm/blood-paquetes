# red_tiempos_espera — Timeouts

## Purpose
TCP timeouts (Jacobson/Karels, RFC 6298): SRTT, variation, RTO and exponential tail. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `srtt_update(srtt, sample)` — (7/8)*SRTT + (1/8)*sample
- `rttvar_update(rttvar, srtt, sample)` — (3/4)*RTTVAR + (1/4)*|SRTT-sample|
- `rto(srtt, rttvar)` — SRTT + 4*RTTVAR
- `deadline_remaining(deadline, now)` — max(0, deadline - now)
- `exponential_timeout_probability(timeout, mean_latency)` — exp(-timeout/mean) exponential tail

## Example
`red_tiempos_espera.srtt_update(100.0, 180.0)` = 110.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
