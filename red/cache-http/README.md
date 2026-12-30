# red_cache_http — Caché HTTP

## Propósito
Edad y frescura de caché HTTP (RFC 9111): edad aparente, corregida, actual, aciertos y TTL restante. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `apparent_age(response_time, date_value)` — max(0, tiempo de respuesta − fecha)
- `corrected_initial_age(apparent, age_value, response_delay)` — max(aparente, Age + retardo de respuesta)
- `current_age(corrected_initial, now, response_time)` — inicial corregida + tiempo residente
- `cache_hit_percent(hits, misses)` — 100·aciertos/(aciertos + fallos) %
- `ttl_remaining_percent(max_age, age)` — 100·max(0, max-age − edad)/max-age %

## Ejemplo
`red_cache_http.apparent_age(100.0, 90.0)` = 10, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
