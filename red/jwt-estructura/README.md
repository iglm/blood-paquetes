# red_jwt_estructura — Estructura JWT

## Propósito
JWT (RFC 7519): segmentos base64url, tamaño total, sobrecarga y vigencia. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `jwt_segment_chars(bytes)` — ⌈bytes·4/3⌉ sin relleno
- `jwt_total_chars(header_bytes, payload_bytes, signature_bytes)` — tres segmentos + 2 puntos
- `jwt_overhead_percent(token_chars, payload_bytes)` — 100·(token − carga)/carga %
- `jwt_remaining_seconds(exp, now)` — max(0, exp − ahora)
- `jwt_signature_bits(signature_bytes)` — bytes de firma·8 bits

- `codificar_segmento(s)` — base64url real sin relleno (completado en casa 2026-12-30)
- `armar_token(encabezado, carga, firma_b64url)` — tres segmentos con puntos; no firma ni verifica firma
- `es_estructura_valida(token)` — tres segmentos no vacíos

## Ejemplo
`red_jwt_estructura.jwt_segment_chars(36.0)` = 48, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
