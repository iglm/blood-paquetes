# red_cabeceras_http — Cabeceras HTTP

## Propósito
Tamaño de cabeceras HTTP (RFC 9110): línea, bloque, media, sobrecarga y ahorro HPACK. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `header_line_bytes(name_len, value_len)` — nombre + valor + 4 (dos puntos, espacio y CRLF)
- `headers_block_bytes(lines_bytes, count)` — líneas + CRLF final del bloque
- `avg_header_bytes(block_bytes, count)` — bloque / número de cabeceras
- `headers_overhead_percent(block_bytes, body_bytes)` — 100·bloque/(bloque + cuerpo) %
- `hpack_saving_percent(literal_bytes, indexed_bytes)` — 100·(literal − indexado)/literal % (HPACK, RFC 7541)

## Ejemplo
`red_cabeceras_http.header_line_bytes(4.0, 9.0)` = 17, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
