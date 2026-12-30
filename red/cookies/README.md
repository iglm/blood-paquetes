# red_cookies — Cookies

## Propósito
Cookies HTTP (RFC 6265): tamaño, límite de 4096 bytes, entropía del valor y caducidad. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `cookie_pair_bytes(name_len, value_len)` — nombre + valor + 1 (signo =)
- `cookie_limit_percent(size_bytes)` — 100·tamaño/4096 % del mínimo garantizado
- `cookie_value_entropy_bits(chars, alphabet)` — caracteres·log2(alfabeto) bits
- `max_age_days(seconds)` — segundos/86400 días
- `cookie_jar_bytes(count, avg_bytes)` — n·media + (n−1)·2 de separador «; »

## Ejemplo
`red_cookies.cookie_pair_bytes(7.0, 32.0)` = 40, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
