# biologia_evolucion — Evolución

## Propósito
Genética de poblaciones: Hardy-Weinberg, selección, balance mutación-selección y deriva. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `hw_heterozygote_freq(p)` — 2p(1−p) (Hardy-Weinberg)
- `hw_homozygote_freq(p)` — p² (Hardy-Weinberg)
- `allele_after_selection(p, w_a, w_b)` — p·wA/(p·wA+q·wB)
- `mutation_selection_balance(mu, s)` — √(μ/s) (recesivo)
- `drift_variance(p, ne)` — p(1−p)/(2Ne)

## Ejemplo
`biologia_evolucion.hw_heterozygote_freq(0.6)` = 0.48, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
