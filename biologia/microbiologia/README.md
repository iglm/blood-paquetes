# biologia_microbiologia — Microbiología

## Propósito
Microbiología cuantitativa: diluciones seriadas, reducción logarítmica, valor D térmico y carga por gramo. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `serial_dilution_conc(c0, dilution_factor, steps)` — C₀/factor^pasos
- `log_reduction(n0, n1)` — log₁₀(N₀/N₁)
- `percent_reduction(n0, n1)` — 100·(1−N₁/N₀)
- `d_value_at_temp(d_ref_min, t_ref_c, temp_c, z_c)` — Dref·10^((Tref−T)/z)
- `cfu_per_gram(colonies, mass_g, dilution)` — colonias/(masa·dilución)

## Ejemplo
`biologia_microbiologia.serial_dilution_conc(1000000.0, 10.0, 3.0)` = 1000, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
