# biologia_anatomia_plantas — Anatomía de plantas

## Propósito
Rasgos foliares y vasculares: área foliar específica, densidad estomática, conductividad de vasos y área del tallo. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `specific_leaf_area(area_cm2, dry_mass_g)` — área/masa seca (SLA)
- `leaf_mass_per_area(dry_mass_g, area_m2)` — masa seca/área (LMA)
- `stomatal_density(count, area_mm2)` — estomas/área
- `vessel_conductivity(radius_um, length_mm)` — r⁴/longitud (Hagen-Poiseuille, proporcional)
- `stem_cross_area_cm2(diameter_cm)` — π·(d/2)²

## Ejemplo
`biologia_anatomia_plantas.specific_leaf_area(120.0, 0.6)` = 200, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría biología de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio).
