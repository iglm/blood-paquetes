# red_reintentos_red — Reintentos de red

## Propósito
Reintentos con backoff exponencial, tope, espera total y probabilidad de éxito. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `backoff_delay(base, attempt)` — base·2^intento
- `capped_backoff_delay(base, attempt, cap)` — min(tope, base·2^intento)
- `total_backoff_wait(base, attempts)` — base·(2^n − 1) serie geométrica
- `retry_success_probability(p, attempts)` — 1 − (1−p)^n
- `expected_attempts(p)` — 1/p intentos esperados

## Ejemplo
`red_reintentos_red.backoff_delay(100.0, 3.0)` = 800, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
