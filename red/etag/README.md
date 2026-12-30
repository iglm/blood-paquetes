# red_etag — ETag

## Propósito
ETag (RFC 9110): validador, revalidación 304 y ahorro de ancho de banda. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `etag_header_bytes(tag_len, weak)` — etiqueta + comillas + W/ si débil
- `revalidation_saving_percent(full_bytes, not_modified_bytes)` — 100·(completa − 304)/completa %
- `bandwidth_saved_bytes(requests, full_bytes, not_modified_bytes)` — peticiones·(completa − 304)
- `etag_entropy_bits(hex_chars)` — caracteres hex·4 bits
- `not_modified_percent(not_modified, total)` — 100·304/total %

## Ejemplo
`red_etag.etag_header_bytes(32.0, 0.0)` = 34, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
