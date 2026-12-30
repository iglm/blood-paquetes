# biologia_cadena_alimentaria — Cadena alimentaria

## Propósito
Flujo de energía trófica: eficiencias de transferencia, asimilación y producción, y energía por nivel. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `transfer_efficiency_pct(production, prev_production)` — 100·producción/producción nivel anterior
- `energy_at_level(e0, efficiency, levels)` — E₀·eficiencia^niveles
- `assimilation_efficiency_pct(assimilated, ingested)` — 100·asimilado/ingerido
- `net_production_efficiency_pct(production, assimilated)` — 100·producción/asimilado
- `trophic_levels_supported(e0, min_energy, efficiency)` — ln(Emin/E₀)/ln(eficiencia)

## Ejemplo
`biologia_cadena_alimentaria.transfer_efficiency_pct(120.0, 1000.0)` = 12, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
