# biologia_ciclo_carbono — Ciclo del carbono

## Propósito
Reservas y flujos de carbono: stock, tiempo de recambio, secuestro, producción neta y CO₂e. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `carbon_stock_t_ha(biomass_t_ha, carbon_fraction)` — biomasa·fracción de carbono
- `carbon_turnover_years(pool_t, flux_t_year)` — reserva/flujo
- `sequestration_rate(stock_start, stock_end, years)` — (stock final − inicial)/años
- `net_ecosystem_production(gpp, respiration)` — GPP − respiración total
- `co2_equivalent(gas_mass_t, gwp)` — masa·potencial de calentamiento (CO₂e)

## Ejemplo
`biologia_ciclo_carbono.carbon_stock_t_ha(120.0, 0.47)` = 56.4, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
