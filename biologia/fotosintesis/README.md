# biologia_fotosintesis — Fotosíntesis

## Propósito
Respuesta a la luz y carboxilación: hipérbola rectangular, punto de compensación y Michaelis de Rubisco. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `gross_photosynthesis(amax, alpha, par)` — Amax·α·PAR/(Amax+α·PAR)
- `net_photosynthesis(amax, alpha, par, rd)` — bruta − Rd
- `light_compensation_point(rd, alpha, amax)` — Rd·Amax/(α·(Amax−Rd))
- `photosynthetic_wue(assimilation, transpiration)` — asimilación/transpiración
- `rubisco_carboxylation(vcmax, ci, gamma_star, km)` — Vcmax·(Ci−Γ*)/(Ci+Km)

## Ejemplo
`biologia_fotosintesis.gross_photosynthesis(25.0, 0.05, 1000.0)` = 16.6667, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
