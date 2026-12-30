# biologia_adn — DNA

## Purpose
DNA composition and amplification: GC content, melting temperature, PCR copies, sequencing coverage and purine ratio. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `gc_percent(g, c, a, t)` — 100·(G+C)/(A+T+G+C)
- `melting_temp_gc(gc_count, length)` — 64.9 + 41·(GC − 16.4)/length (basic GC formula)
- `pcr_copies(cycles, efficiency)` — (1+efficiency)^cycles
- `sequencing_coverage(reads, read_len, genome_len)` — reads·length/genome (Lander-Waterman coverage)
- `purine_ratio(a, g, c, t)` — (A+G)/(C+T)

## Example
`biologia_adn.gc_percent(30.0, 20.0, 25.0, 25.0)` = 50, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the biology category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, pending cold verification by a distinct account and integration by Muse 1, sole GitHub uploader. Own code license: MIT (repository LICENSE).
