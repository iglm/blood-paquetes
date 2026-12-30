# red_tiempos_espera — Tiempos de espera

## Propósito
Tiempos de espera TCP (Jacobson/Karels, RFC 6298): SRTT, variación, RTO y cola exponencial. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `srtt_update(srtt, sample)` — (7/8)·SRTT + (1/8)·muestra
- `rttvar_update(rttvar, srtt, sample)` — (3/4)·RTTVAR + (1/4)·|SRTT − muestra|
- `rto(srtt, rttvar)` — SRTT + 4·RTTVAR
- `deadline_remaining(deadline, now)` — max(0, plazo − ahora)
- `exponential_timeout_probability(timeout, mean_latency)` — exp(−timeout/media) cola exponencial

## Ejemplo
`red_tiempos_espera.srtt_update(100.0, 180.0)` = 110.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
