# electronica_cables_calibres — Cables y calibres

## Propósito
Resistencia del cobre, caída de tensión y diámetro AWG. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `awg_diameter_mm(awg)` — 0,127·92^((36−AWG)/39) mm
- `awg_area_mm2(awg)` — π·d²/4 mm²
- `copper_resistance_ohm(length_m, area_mm2)` — ρ·L/A Ω, ρ=0,0175 Ω·mm²/m
- `cable_voltage_drop_v(amps, length_m, area_mm2)` — 2·I·ρ·L/A V (ida y vuelta)
- `cable_drop_percent(amps, length_m, area_mm2, supply_volts)` — 100·caída/V %

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_cables_calibres.awg_diameter_mm(12.0)` = 2.052525388493948, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
