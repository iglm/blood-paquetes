# red_webhooks — Webhooks

## Purpose
Webhooks: delivery, HMAC signature, retries and dead letters. Original house code; standard domain formulas cited per function, no code copied from any source.

## Functions
- `webhook_delivery_percent(delivered, sent)` — 100*delivered/sent %
- `hmac_sha256_hex_len()` — 32 SHA-256 bytes as 64 hex
- `webhook_expected_attempts(p)` — 1/p expected attempts per delivery
- `webhook_dead_letter_percent(dead, sent)` — 100*dead/sent %
- `webhook_payload_overhead_percent(envelope_bytes, payload_bytes)` — 100*envelope/(envelope+payload) %

## Example
`red_webhooks.webhook_delivery_percent(970.0, 1000.0)` = 97.0, verified in `lib_tests.blood` against known values.

## Use
```sh
blood check
blood test
blood lint
```
Tested with Blood 0.0.26 (pre-alpha); no dependencies and no host capabilities (`caps: []`). Out-of-domain inputs return `Error.Invalid`.

## State
Repair of the network category of `iglm/blood-paquetes` (formerly identity template), produced by Muse 8 on 2026-12-30, cold-verified and integrated by Muse 1 on 2026-12-30, sole GitHub uploader. Own code license: MIT (repository LICENSE).
