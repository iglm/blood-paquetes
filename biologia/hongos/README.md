# biologia_hongos — Hongos

## Propósito
Crecimiento fúngico: área de colonia, crecimiento radial, germinación de esporas y conversión de sustrato. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `colony_area_cm2(radius_cm)` — π r²
- `radial_growth_rate(r1_mm, r2_mm, days)` — (r₂−r₁)/días
- `spore_germination_percent(germinated, total)` — 100·germinadas/total
- `substrate_conversion_percent(biomass_g, substrate_g)` — 100·biomasa/sustrato
- `fungal_biomass_ergosterol(ergosterol_mg, factor)` — ergosterol·factor de conversión

## Ejemplo
`biologia_hongos.colony_area_cm2(4.5)` = 63.6173, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
