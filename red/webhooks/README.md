# red_webhooks — Webhooks

## Propósito
Webhooks: entrega, firma HMAC, reintentos y cartas muertas. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `webhook_delivery_percent(delivered, sent)` — 100·entregados/enviados %
- `hmac_sha256_hex_len()` — 32 bytes SHA-256 en 64 hex
- `webhook_expected_attempts(p)` — 1/p intentos esperados por entrega
- `webhook_dead_letter_percent(dead, sent)` — 100·cartas muertas/enviados %
- `webhook_payload_overhead_percent(envelope_bytes, payload_bytes)` — 100·envoltura/(envoltura + carga) %

## Ejemplo
`red_webhooks.webhook_delivery_percent(970.0, 1000.0)` = 97.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
