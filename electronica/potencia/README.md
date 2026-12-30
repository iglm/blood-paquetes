# electronica_potencia — Potencia

## Propósito
Potencia aparente, activa, reactiva, trifásica y factor de potencia. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `apparent_power_va(volts, amps)` — V·I VA aparente
- `real_power_w(volts, amps, power_factor)` — V·I·fp W activa
- `reactive_power_var(apparent_va, real_w)` — √(S²−P²) var reactiva
- `three_phase_power_w(line_volts, amps, power_factor)` — √3·Vlínea·I·fp W trifásica
- `power_factor_ratio(real_w, apparent_va)` — P/S factor de potencia

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_potencia.apparent_power_va(120.0, 10.0)` = 1200.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
