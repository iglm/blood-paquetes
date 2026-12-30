# electronica_fusibles — Fusibles

## Propósito
I²t, reducción por temperatura, tiempo de fusión y disipación. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `fuse_i2t(amps, seconds)` — I²·t A²s
- `fuse_derated_amps(rating_amps, derate_factor)` — nominal·factor de reducción A
- `fuse_blow_time_s(i2t, amps)` — I²t/I² s
- `fuse_load_percent(load_amps, rating_amps)` — 100·carga/nominal %
- `fuse_dissipation_w(amps, ohms)` — I²·R W

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_fusibles.fuse_i2t(10.0, 0.1)` = 10.0, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
