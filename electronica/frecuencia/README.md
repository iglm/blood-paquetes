# electronica_frecuencia — Frecuencia

## Propósito
Periodo, frecuencia angular, longitud de onda, batido y factor Q. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `period_s(freq_hz)` — 1/f s
- `angular_freq_rad_s(freq_hz)` — 2πf rad/s
- `wavelength_m(freq_hz)` — c/f m
- `beat_freq_hz(f1, f2)` — |f1−f2| Hz batido
- `q_factor(center_hz, bandwidth_hz)` — f0/ancho de banda

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_frecuencia.period_s(60.0)` = 0.016666666666666666, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
