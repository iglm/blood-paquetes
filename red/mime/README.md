# red_mime — MIME

## Propósito
MIME (RFC 2045/2046): adjuntos base64 con líneas, multipart y quoted-printable. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `mime_base64_bytes(bytes)` — base64 + CRLF cada 76 caracteres
- `multipart_overhead_bytes(parts, boundary_len)` — partes·(límite + 6) + cierre (límite + 8)
- `quoted_printable_worst_bytes(bytes)` — peor caso =XX: 3 bytes por byte
- `mime_overhead_percent(encoded_bytes, raw_bytes)` — 100·(codificado − crudo)/crudo %
- `avg_part_bytes(total_bytes, parts)` — total/partes

## Ejemplo
`red_mime.mime_base64_bytes(57.0)` = 78, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
