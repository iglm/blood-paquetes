# electronica_capacitores — Capacitores

## Propósito
Reactancia, energía, carga, serie y constante de tiempo RC. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `capacitor_reactance_ohm(freq_hz, farads)` — 1/(2πfC) Ω
- `capacitor_energy_j(farads, volts)` — ½·C·V² J
- `capacitor_charge_c(farads, volts)` — C·V culombios
- `capacitor_series_f(c1, c2)` — C1·C2/(C1+C2) F
- `rc_time_constant_s(ohms, farads)` — R·C s

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_capacitores.capacitor_reactance_ohm(60.0, 1e-05)` = 265.25823848649225, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
