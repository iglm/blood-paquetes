# red_cors — CORS

## Propósito
CORS: preflight amortizado, sobrecarga, caché de preflight y orígenes permitidos. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `amortized_preflight_bytes(preflight_bytes, requests)` — bytes de preflight / peticiones que lo reutilizan
- `preflight_overhead_percent(preflight_bytes, request_bytes, requests)` — 100·(preflight/peticiones)/petición %
- `preflight_cache_hours(max_age_seconds)` — Access-Control-Max-Age/3600 horas
- `allowed_origin_percent(allowed, seen)` — 100·orígenes permitidos/vistos %
- `cors_requests_with_preflight(requests, cache_hits)` — peticiones + preflights no cacheados

## Ejemplo
`red_cors.amortized_preflight_bytes(600.0, 10.0)` = 60.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
