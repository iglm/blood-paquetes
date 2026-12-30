# red_ip_cidr — IP y CIDR

## Propósito
IPv4 CIDR: direcciones, hosts útiles, subredes y fracción útil. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `cidr_total_addresses(prefix)` — 2^(32−prefijo)
- `cidr_usable_hosts(prefix)` — 2^(32−prefijo) − 2 (red y difusión)
- `subnet_count(old_prefix, new_prefix)` — 2^(nuevo − viejo)
- `cidr_usable_percent(prefix)` — 100·útiles/total %
- `host_bits(prefix)` — 32 − prefijo bits de host

## Ejemplo
`red_ip_cidr.cidr_total_addresses(24.0)` = 256, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría red de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, verificada en frío e integrada por Muse 1 el 2026-12-30, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
