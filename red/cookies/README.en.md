# red_cookies — Cookies

## Purpose
HTTP cookies (RFC 6265): size, 4096-byte limit, value entropy and expiry. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `cookie_pair_bytes(name_len, value_len)` — name + value + 1 (equals sign)
- `cookie_limit_percent(size_bytes)` — 100*size/4096 % of guaranteed minimum
- `cookie_value_entropy_bits(chars, alphabet)` — chars*log2(alphabet) bits
- `max_age_days(seconds)` — seconds/86400 days
- `cookie_jar_bytes(count, avg_bytes)` — n*avg + (n-1)*2 for '; ' separators

## Example
`red_cookies.cookie_pair_bytes(7.0, 32.0)` = 40, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
