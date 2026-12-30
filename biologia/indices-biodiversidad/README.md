# biologia_indices_biodiversidad — Índices de biodiversidad

## Propósito
Índices de diversidad sobre conteos por especie: Shannon, Simpson, riqueza, equidad de Pielou y Margalef. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `shannon_index(counts)` — H = −Σ p·ln p (Shannon)
- `simpson_index(counts)` — 1 − Σ p² (Simpson)
- `species_richness(counts)` — especies con conteo > 0
- `pielou_evenness(counts)` — J = H/ln S (Pielou)
- `margalef_index(counts)` — (S−1)/ln N (Margalef)

## Ejemplo
`shannon_index([10, 20, 30, 40])` = 1.27985, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
