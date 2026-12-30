# electronica_motores — Motores

## Propósito
Par, velocidad síncrona, deslizamiento, eficiencia y corriente. Código original de la casa; fórmulas estándar del dominio citadas en cada función, sin copiar código de ninguna fuente.

## Funciones
- `motor_torque_nm(watts, rpm)` — P·60/(2π·rpm) N·m
- `motor_sync_rpm(freq_hz, poles)` — 120·f/polos rpm síncrona
- `motor_slip_percent(sync_rpm, rotor_rpm)` — 100·(ns−nr)/ns % deslizamiento
- `motor_shaft_power_w(torque_nm, rpm)` — par·2π·rpm/60 W
- `motor_current_a(watts, volts, power_factor, efficiency)` — P/(V·fp·eficiencia) A monofásico

## Estructura
- `package.blood` — versión 0.1.0, `caps: []`, sin dependencias.
- `lib.blood` — las 5 funciones públicas con guarda de dominio.
- `lib_tests.blood` — pruebas con valores conocidos llamando cada función.
- `README.md` y `README.en.md` — par bilingüe.

## Ejemplo
`electronica_motores.motor_torque_nm(750.0, 1500.0)` = 4.7746482927568605, verificado en `lib_tests.blood` con valores conocidos.

## Uso
```sh
blood check
blood test
blood lint
```
Probado con Blood 0.0.26 (prealfa); sin dependencias y sin capacidades de anfitrión (`caps: []`). Entradas fuera de dominio devuelven `Error.Invalid`.

## Estado
Reparación de la categoría electronica de `iglm/blood-paquetes` (antes plantilla identidad), producida por Muse 8 el 2026-12-30, pendiente de verificación en frío de cuenta distinta e integración de Muse 1, único que sube a GitHub. Licencia del código propio: MIT (LICENSE del repositorio). Subconjunto educativo de referencia general, no diseño certificado de instalaciones.
