# electronica_reles — Relés

## Propósito
Bobina, carga de contacto, energía de supresión y margen de actuación. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `relay_coil_amps(volts, coil_ohms)` — V/Rbobina A
- `relay_coil_power_w(volts, coil_ohms)` — V²/Rbobina W
- `relay_contact_load_percent(load_amps, rating_amps)` — 100·carga/nominal contacto %
- `relay_suppression_energy_j(henries, amps)` — ½·L·I² J a suprimir
- `relay_operate_margin_percent(applied_v, pickup_v)` — 100·(Vaplicada/Vactuación−1) %

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_reles.relay_coil_amps(12.0, 400.0)` = 0.03, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
