# biologia_virus — Virus

## Propósito
Virología cuantitativa: carga viral log₁₀, R₀, umbral de inmunidad de grupo, vida media y MOI. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `log10_viral_load(copies_ml)` — log₁₀(copias/mL)
- `basic_reproduction_number(beta_day, infectious_days)` — β·días infecciosos (R₀)
- `herd_immunity_threshold_percent(r0)` — 100·(1−1/R₀)
- `viral_half_life_hours(decay_k_hour)` — ln2/k
- `multiplicity_of_infection(pfu, cells)` — UFP/células (MOI)

## Ejemplo
`biologia_virus.log10_viral_load(1000000.0)` = 6, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
