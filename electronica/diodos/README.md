# electronica_diodos — Diodos

## Propósito
Ecuación de Shockley, resistencia dinámica, rectificación y rizado. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `diode_shockley_amps(volts, sat_amps, ideality, thermal_volts)` — Is·(exp(V/(n·Vt))−1) A
- `diode_dynamic_ohm(amps, ideality, thermal_volts)` — n·Vt/I Ω
- `diode_power_w(volts, amps)` — V·I W
- `full_wave_avg_v(peak_volts)` — 2·Vpico/π V media onda completa
- `rectifier_ripple_v(load_amps, freq_hz, farads)` — I/(f·C) V rizado aprox.

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_diodos.diode_shockley_amps(0.7, 1e-14, 1.0, 0.02585)` = 0.005759597835889073, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
