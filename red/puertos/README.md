# red_puertos — Puertos

## Propósito
Puertos TCP/UDP: rangos IANA y probabilidad de colisión efímera. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `port_range_size(low, high)` — alto − bajo + 1
- `well_known_percent()` — 100·1024/65536 % bien conocidos
- `ephemeral_collision_probability(draws, range_size)` — 1 − exp(−n(n−1)/(2·rango)) cumpleaños
- `expected_port_collisions(draws, range_size)` — n²/(2·rango)
- `port_class(port)` — 0 bien conocido, 1 registrado, 2 dinámico

## Ejemplo
`red_puertos.port_range_size(49152.0, 65535.0)` = 16384, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
