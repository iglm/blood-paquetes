# electronica_voltaje_corriente — Voltaje y corriente

## Propósito
Valores RMS y medios, factor de cresta, densidad de corriente y efecto pelicular. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `rms_from_peak_v(peak_v)` — Vpico/√2 V RMS senoidal
- `rectified_avg_v(peak_v)` — 2·Vpico/π V media rectificada
- `crest_factor(peak_v, rms_v)` — Vpico/Vrms factor de cresta
- `current_density_a_mm2(amps, area_mm2)` — I/A A/mm² densidad
- `skin_depth_mm(freq_hz, resistivity_ohm_m)` — 1000·√(ρ/(πfμ0)) mm efecto pelicular

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_voltaje_corriente.rms_from_peak_v(170.0)` = 120.20815280171307, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
