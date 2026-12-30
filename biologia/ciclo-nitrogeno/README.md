# biologia_ciclo_nitrogeno — Ciclo del nitrógeno

## Propósito
Nitrógeno en la finca: eficiencia de uso, excedente, mineralización, lixiviación y fijación biológica. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `nitrogen_use_efficiency(yield_kg, n_applied_kg)` — rendimiento/N aplicado
- `n_surplus_kg_ha(inputs, outputs)` — entradas − salidas
- `n_mineralized(pool_kg, rate_day, days)` — reserva·(1−exp(−k·días))
- `leaching_fraction(drainage_mm, precip_mm)` — drenaje/precipitación
- `bnf_kg_ha(biomass_kg_ha, n_fraction, fraction_from_air)` — biomasa·fracción N·fracción del aire (FBN)

## Ejemplo
`biologia_ciclo_nitrogeno.nitrogen_use_efficiency(6000.0, 150.0)` = 40, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
