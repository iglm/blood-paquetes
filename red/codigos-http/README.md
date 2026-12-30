# red_codigos_http — Códigos HTTP

## Propósito
Clases y tasas de códigos de estado HTTP (RFC 9110) sobre conteos por clase. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `status_class(code)` — ⌊código/100⌋ (1 a 5)
- `success_percent(ok, total)` — 100·2xx/total %
- `error_percent(client_errors, server_errors, total)` — 100·(4xx + 5xx)/total %
- `server_error_percent(server_errors, total)` — 100·5xx/total %
- `retryable_percent(retryable, total)` — 100·reintentables (408, 429, 5xx)/total %

## Ejemplo
`red_codigos_http.status_class(200.0)` = 2, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
