# biologia_adn — ADN

## Propósito
Composición y amplificación del ADN: contenido GC, temperatura de fusión, copias por PCR, cobertura de secuenciación y razón de purinas. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `gc_percent(g, c, a, t)` — 100·(G+C)/(A+T+G+C)
- `melting_temp_gc(gc_count, length)` — 64,9 + 41·(GC − 16,4)/longitud (fórmula GC básica)
- `pcr_copies(cycles, efficiency)` — (1+eficiencia)^ciclos
- `sequencing_coverage(reads, read_len, genome_len)` — lecturas·longitud/genoma (cobertura Lander-Waterman)
- `purine_ratio(a, g, c, t)` — (A+G)/(C+T)

## Ejemplo
`biologia_adn.gc_percent(30.0, 20.0, 25.0, 25.0)` = 50, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
