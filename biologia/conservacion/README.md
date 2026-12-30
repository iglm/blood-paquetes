# biologia_conservacion — Conservación

## Propósito
Conservación de poblaciones: crecimiento, tamaño efectivo, pérdida de hábitat, especie-área y endogamia. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `population_growth_rate(n0, n1, years)` — (N₁/N₀)^(1/años) − 1
- `effective_population_size(males, females)` — 4·Nm·Nf/(Nm+Nf)
- `habitat_loss_percent(initial_ha, current_ha)` — 100·(inicial−actual)/inicial
- `species_area_expected(c, area, z)` — c·área^z (especie-área)
- `inbreeding_increase(ne)` — 1/(2Ne) (ΔF por generación)

## Ejemplo
`biologia_conservacion.population_growth_rate(100.0, 150.0, 10.0)` = 0.0413797, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
