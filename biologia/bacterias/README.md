# biologia_bacterias — Bacterias

## Propósito
Crecimiento bacteriano: población exponencial, tiempo de generación, UFC/mL, cinética de Monod y tasa específica. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `growth_population(n0, minutes, generation_min)` — N₀·2^(t/g)
- `generation_time_min(n0, n1, minutes)` — t·ln2/ln(N₁/N₀)
- `cfu_per_ml(colonies, volume_ml, dilution)` — colonias/(volumen·dilución)
- `monod_rate(mu_max, substrate, ks)` — μmax·S/(Ks+S) (Monod)
- `specific_growth_rate(n0, n1, hours)` — ln(N₁/N₀)/horas

## Ejemplo
`biologia_bacterias.growth_population(1000.0, 120.0, 30.0)` = 16000, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
