# biologia_genetica_mendeliana — Genética mendeliana

## Propósito
Herencia mendeliana: descendencia recesiva/dominante, chi-cuadrado, recombinación y distancia de Haldane. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `recessive_offspring_percent(p_mother, p_father)` — 100·p(madre)·p(padre)
- `dominant_offspring_percent(p_mother, p_father)` — 100·(1−p(madre)·p(padre))
- `chi_square_two(o1, e1, o2, e2)` — Σ(O−E)²/E (2 clases)
- `recombination_percent(recombinants, total)` — 100·recombinantes/total
- `haldane_map_distance_cm(r)` — −50·ln(1−2r) cM (Haldane)

## Ejemplo
`biologia_genetica_mendeliana.recessive_offspring_percent(0.5, 0.5)` = 25, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
