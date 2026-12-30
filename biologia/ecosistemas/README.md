# biologia_ecosistemas — Ecosistemas

## Propósito
Producción y descomposición: producción primaria neta, hojarasca, vida media y recambio. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `net_primary_production(gpp, autotrophic_respiration)` — GPP − respiración autótrofa
- `npp_gpp_percent(npp, gpp)` — 100·NPP/GPP
- `litter_mass_remaining(m0, k_year, years)` — M₀·exp(−k·años) (Olson)
- `litter_half_life_years(k_year)` — ln2/k
- `standing_crop_turnover(npp, biomass)` — NPP/biomasa en pie

## Ejemplo
`biologia_ecosistemas.net_primary_production(1800.0, 900.0)` = 900, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
